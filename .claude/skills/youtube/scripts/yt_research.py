#!/usr/bin/env python3
"""YouTube research tool for the /youtube skill. Standard library only.

Two data sources, picked automatically:
  1. YouTube Data API v3 (recommended, exact numbers) when YOUTUBE_API_KEY is set.
     In a Claude cloud session where the key is saved as a network secret for
     www.googleapis.com, pass --source api and the proxy supplies the real key.
  2. Public channel pages (no key, rounded numbers, may be blocked on some networks).
Force one with --source api|web.

  yt_research.py channel @handle [--max 60] [--details 5] [--out DIR]
  yt_research.py search "query" [--max 20] [--out DIR]
  yt_research.py video VIDEO_ID_OR_URL

`channel` writes <out>/channel.json and <out>/report.md and prints the report.
"""
import argparse
import json
import math
import os
import re
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter

UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")
HEADERS = {
    "User-Agent": UA,
    "Accept-Language": "en-US,en;q=0.9",
    "Cookie": "SOCS=CAI; CONSENT=YES+1",
}
BASE = "https://www.youtube.com"
STOPWORDS = set(
    "a an the and or but of in on at to for from with by is are was were be i my me "
    "you your we our it its this that these those how why what when who as not no so "
    "if than then into out up down over after before vs".split()
)


class FetchError(Exception):
    pass


def http(url, data=None, tries=3):
    body = None
    headers = dict(HEADERS)
    if data is not None:
        body = json.dumps(data).encode()
        headers["Content-Type"] = "application/json"
    last = None
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, data=body, headers=headers)
            with urllib.request.urlopen(req, timeout=40) as resp:
                return resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            last = e
            if e.code in (403, 404):
                break
        except Exception as e:  # network hiccup: retry with backoff
            last = e
        time.sleep(2 * (attempt + 1))
    raise FetchError(f"could not fetch {url}: {last}")


def extract_json(html, marker):
    """Pull the JSON object that follows `marker` using brace matching."""
    i = html.find(marker)
    if i < 0:
        return None
    i = html.find("{", i)
    depth, in_str, esc = 0, False, False
    for j in range(i, len(html)):
        c = html[j]
        if in_str:
            if esc:
                esc = False
            elif c == "\\":
                esc = True
            elif c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                try:
                    return json.loads(html[i:j + 1])
                except ValueError:
                    return None
    return None


def walk(obj, keys):
    """Yield (key, value) for every occurrence of the given keys, depth first."""
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in keys:
                yield k, v
            yield from walk(v, keys)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk(v, keys)


def text_of(node):
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if "content" in node:
        return node["content"] or ""
    if "simpleText" in node:
        return node["simpleText"]
    if "runs" in node:
        return "".join(r.get("text", "") for r in node["runs"])
    return ""


def parse_count(s):
    """'18K' / '5.3M views' / '1,234 views' / 'No views' -> int (or None)."""
    if not s:
        return None
    s = s.lower().replace(",", "").strip()
    if s.startswith("no "):
        return 0
    m = re.search(r"([\d.]+)\s*([kmb])?", s)
    if not m:
        return None
    n = float(m.group(1))
    n *= {"k": 1e3, "m": 1e6, "b": 1e9}.get(m.group(2), 1)
    return int(n)


AGE_UNITS = {
    "second": 1 / 86400, "sec": 1 / 86400, "minute": 1 / 1440, "min": 1 / 1440,
    "hour": 1 / 24, "hr": 1 / 24, "h": 1 / 24, "day": 1, "d": 1,
    "week": 7, "wk": 7, "w": 7, "month": 30.4, "mo": 30.4,
    "year": 365, "yr": 365, "y": 365,
}


def parse_age_days(s):
    """'2w ago' / '3 months ago' / 'Streamed 1 year ago' -> approx days."""
    if not s:
        return None
    m = re.search(r"(\d+)\s*([a-z]+)", s.lower())
    if not m:
        return None
    unit = m.group(2)
    mult = AGE_UNITS.get(unit) or AGE_UNITS.get(unit.rstrip("s"))
    if mult is None:
        return None
    return max(round(int(m.group(1)) * mult, 2), 0.04)


def parse_duration(s):
    if not s or not re.match(r"^\d+(:\d+)+$", s.strip()):
        return None
    sec = 0
    for part in s.strip().split(":"):
        sec = sec * 60 + int(part)
    return sec


def video_from_lockup(v):
    if v.get("contentType") not in (None, "LOCKUP_CONTENT_TYPE_VIDEO"):
        return None
    meta = v.get("metadata", {}).get("lockupMetadataViewModel", {})
    parts = []
    for row in meta.get("metadata", {}).get("contentMetadataViewModel", {}).get("metadataRows", []):
        for p in row.get("metadataParts", []):
            parts.append(text_of(p.get("text")))
    views = age = channel = None
    for p in parts:
        if "ago" in p:
            age = p
        elif re.match(r"^[\d.,]+\s*[KMB]?(\s+views?)?$", p.strip(), re.I) or p.lower().startswith("no views"):
            views = p
        elif channel is None:
            channel = p
    dur = None
    for _, b in walk(v.get("contentImage", {}), {"thumbnailBadgeViewModel"}):
        dur = dur or parse_duration(b.get("text", ""))
    return {
        "id": v.get("contentId"),
        "title": text_of(meta.get("title")),
        "views": parse_count(views),
        "age_text": age,
        "age_days": parse_age_days(age),
        "duration_sec": dur,
        "channel": channel,
    }


def video_from_renderer(v):
    age = text_of(v.get("publishedTimeText"))
    owner = text_of(v.get("ownerText") or v.get("longBylineText"))
    return {
        "id": v.get("videoId"),
        "title": text_of(v.get("title")),
        "views": parse_count(text_of(v.get("viewCountText"))),
        "age_text": age or None,
        "age_days": parse_age_days(age),
        "duration_sec": parse_duration(text_of(v.get("lengthText"))),
        "channel": owner or None,
    }


def collect_videos(data):
    out = []
    for k, v in walk(data, {"lockupViewModel", "videoRenderer"}):
        vid = video_from_lockup(v) if k == "lockupViewModel" else video_from_renderer(v)
        if vid and vid["id"] and vid["title"]:
            out.append(vid)
    return out


def next_token(data):
    # On a full page only the main content paginates; header panels carry their own tokens.
    scope = data.get("contents", data) if isinstance(data, dict) else data
    for _, v in walk(scope, {"continuationItemRenderer"}):
        tok = v.get("continuationEndpoint", {}).get("continuationCommand", {}).get("token")
        if tok:
            return tok
    return None


def browse(token, client_version):
    payload = {
        "context": {"client": {"clientName": "WEB", "clientVersion": client_version,
                               "hl": "en", "gl": "US"}},
        "continuation": token,
    }
    return json.loads(http(f"{BASE}/youtubei/v1/browse?prettyPrint=false", payload))


def paginate(first_page, client_version, limit):
    """Collect up to `limit` unique videos starting from a page/response."""
    videos, seen = [], set()
    page = first_page
    for _ in range(40):
        for v in collect_videos(page):
            if v["id"] not in seen:
                seen.add(v["id"])
                videos.append(v)
        tok = next_token(page)
        if len(videos) >= limit or not tok:
            break
        page = browse(tok, client_version)
    return videos[:limit]


def normalize_channel(arg):
    arg = arg.strip()
    if arg.startswith("http"):
        path = urllib.parse.urlparse(arg).path.strip("/")
        path = re.sub(r"/(videos|shorts|streams|featured|about|playlists)$", "", path)
        return path
    if re.match(r"^UC[\w-]{22}$", arg):
        return f"channel/{arg}"
    return arg if arg.startswith("@") else "@" + arg


def fetch_rss(channel_id):
    """Latest ~15 uploads with exact dates and exact view counts."""
    try:
        xml = http(f"{BASE}/feeds/videos.xml?channel_id={channel_id}", tries=2)
    except FetchError:
        return {}
    out = {}
    for entry in re.findall(r"<entry>(.*?)</entry>", xml, re.S):
        vid = re.search(r"<yt:videoId>([^<]+)", entry)
        pub = re.search(r"<published>([^<]+)", entry)
        views = re.search(r'<media:statistics views="(\d+)"', entry)
        if vid:
            out[vid.group(1)] = {
                "published": pub.group(1) if pub else None,
                "views_exact": int(views.group(1)) if views else None,
            }
    return out


def video_id_of(arg):
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", arg)
    return m.group(1) if m else arg


def fetch_video_web(video_id):
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([\w-]{11})", video_id)
    video_id = m.group(1) if m else video_id
    html = http(f"{BASE}/watch?v={video_id}")
    pr = extract_json(html, "ytInitialPlayerResponse = ") or {}
    d = pr.get("videoDetails", {})
    micro = pr.get("microformat", {}).get("playerMicroformatRenderer", {})
    return {
        "id": video_id,
        "title": d.get("title"),
        "channel": d.get("author"),
        "views_exact": int(d["viewCount"]) if d.get("viewCount") else None,
        "duration_sec": int(d["lengthSeconds"]) if d.get("lengthSeconds") else None,
        "published": micro.get("publishDate"),
        "category": micro.get("category"),
        "tags": d.get("keywords", []),
        "description": d.get("shortDescription", ""),
    }


def fetch_channel_web(arg, max_videos=60, details=0):
    path = normalize_channel(arg)
    html = http(f"{BASE}/{path}/videos")
    data = extract_json(html, "var ytInitialData = ")
    if not data:
        raise FetchError("channel page had no readable data (blocked or consent wall)")
    meta = data.get("metadata", {}).get("channelMetadataRenderer")
    if not meta:
        raise FetchError(f"no channel found for '{arg}'")
    ver = re.search(r'"INNERTUBE_CLIENT_VERSION":"([^"]+)"', html)
    client_version = ver.group(1) if ver else "2.20240101.00.00"

    header_text = [text_of(v) for _, v in walk(data.get("header", {}), {"text"}) if isinstance(v, dict)]
    subs = next((t for t in header_text if "subscriber" in t), None)
    count = next((t for t in header_text if re.search(r"\bvideos?$", t)), None)
    if not subs:
        m = re.search(r'"([\d.,]+[KMB]? subscribers?)"', html)
        subs = m.group(1) if m else None
    if not count:
        m = re.search(r'"([\d.,]+[KMB]? videos?)"', html)
        count = m.group(1) if m else None

    latest = paginate(data, client_version, max_videos)

    popular = []
    for _, chip in walk(data, {"chipViewModel"}):
        if chip.get("text") == "Popular":
            tok = (chip.get("tapCommand", {}).get("innertubeCommand", {})
                   .get("continuationCommand", {}).get("token"))
            if tok:
                try:
                    popular = paginate(browse(tok, client_version), client_version, min(max_videos, 30))
                except FetchError:
                    popular = []
            break

    rss = fetch_rss(meta["externalId"])
    for v in latest + popular:
        v["channel"] = None
        if v["id"] in rss:
            v.update({k: val for k, val in rss[v["id"]].items() if val is not None})
            if v.get("views_exact") is not None:
                v["views"] = v["views_exact"]

    channel = {
        "handle": normalize_channel(arg),
        "id": meta["externalId"],
        "title": meta.get("title"),
        "description": meta.get("description", ""),
        "url": meta.get("channelUrl") or f"{BASE}/{path}",
        "subscribers_text": subs,
        "subscribers": parse_count(subs),
        "video_count_text": count,
        "video_count": parse_count(count),
        "fetched_at": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
        "source": "web",
        "latest": latest,
        "popular": popular,
        "detailed": [],
    }
    channel["analysis"] = analyze(channel)

    if details:
        ids = [o["id"] for o in channel["analysis"]["outliers"][:details]]
        for vid in ids:
            try:
                channel["detailed"].append(fetch_video_web(vid))
            except FetchError as e:
                print(f"warning: video details unavailable from this network ({e})", file=sys.stderr)
                break
    return channel


def analyze(channel):
    latest = [v for v in channel["latest"] if v["views"] is not None]
    views = [v["views"] for v in latest]
    median = statistics.median(views) if views else 0
    subs = channel.get("subscribers") or 0

    every = {}
    for v in channel["popular"] + channel["latest"]:
        if v["views"] is not None:
            every[v["id"]] = v
    for v in every.values():
        v["outlier"] = round(v["views"] / median, 2) if median else None
        age = v.get("age_days")
        v["views_per_day"] = round(v["views"] / age) if age else None

    ranked = sorted(every.values(), key=lambda v: v["views"], reverse=True)
    outliers = [v for v in ranked if v["outlier"] and v["outlier"] >= 2][:15]
    if not outliers:
        outliers = ranked[:5]
    flops = sorted(
        [v for v in latest if v["outlier"] is not None and (v.get("age_days") or 0) >= 14],
        key=lambda v: v["outlier"],
    )[:5]
    rising = sorted(
        [v for v in latest if v.get("views_per_day") and (v.get("age_days") or 999) <= 45],
        key=lambda v: v["views_per_day"], reverse=True,
    )[:5]

    ages = sorted(v["age_days"] for v in latest if v.get("age_days"))
    cadence = None
    if len(ages) >= 4:
        window = ages[min(len(ages), 12) - 1]
        cadence = round(min(len(ages), 12) / max(window, 1) * 7, 2)

    durs = [v["duration_sec"] for v in latest if v.get("duration_sec")]
    top_durs = [v["duration_sec"] for v in outliers if v.get("duration_sec")]

    def grams(videos, n):
        c = Counter()
        for v in videos:
            words = re.findall(r"[^\W_]+(?:'[^\W_]+)?", v["title"].lower())
            for i in range(len(words) - n + 1):
                g = words[i:i + n]
                if n == 1 and (g[0] in STOPWORDS or len(g[0]) < 3):
                    continue
                if n > 1 and all(w in STOPWORDS for w in g):
                    continue
                c[" ".join(g)] += 1
        return [(g, k) for g, k in c.most_common(12) if k >= 2]

    pool = list(every.values())
    titles = [v["title"] for v in pool]

    def share(pred):
        return round(100 * sum(1 for t in titles if pred(t)) / len(titles)) if titles else 0

    return {
        "sample_size": len(latest),
        "median_views": int(median),
        "mean_views": int(statistics.mean(views)) if views else 0,
        "views_to_subs": round(median / subs, 2) if subs else None,
        "uploads_per_week": cadence,
        "median_duration_sec": int(statistics.median(durs)) if durs else None,
        "outlier_median_duration_sec": int(statistics.median(top_durs)) if top_durs else None,
        "outliers": outliers,
        "flops": flops,
        "rising": rising,
        "title_words": grams(pool, 1),
        "title_bigrams": grams(pool, 2),
        "title_trigrams": grams(pool, 3),
        "title_stats": {
            "avg_chars": round(statistics.mean(len(t) for t in titles)) if titles else 0,
            "pct_with_number": share(lambda t: bool(re.search(r"\d", t))),
            "pct_first_person": share(lambda t: bool(re.search(r"\b(I|My|We)\b", t))),
            "pct_question": share(lambda t: "?" in t),
            "pct_caps_word": share(lambda t: bool(re.search(r"\b[A-Z]{3,}\b", t))),
            "pct_parenthetical": share(lambda t: bool(re.search(r"[(\[]", t))),
        },
    }


def fmt_n(n):
    if n is None:
        return "?"
    for div, suf in ((1e9, "B"), (1e6, "M"), (1e3, "K")):
        if n >= div:
            return f"{n / div:.1f}".rstrip("0").rstrip(".") + suf
    return str(int(n))


def fmt_dur(s):
    if not s:
        return "?"
    h, rem = divmod(int(s), 3600)
    m, sec = divmod(rem, 60)
    return f"{h}:{m:02d}:{sec:02d}" if h else f"{m}:{sec:02d}"


def cell(s):
    return (s or "").replace("|", "/").replace("\n", " ")


def video_table(videos):
    rows = ["| # | Title | Views | Outlier | Age | Length | Views/day |",
            "|---|---|---|---|---|---|---|"]
    for i, v in enumerate(videos, 1):
        rows.append(
            f"| {i} | [{cell(v['title'])}](https://youtu.be/{v['id']}) | {fmt_n(v['views'])} | "
            f"{v.get('outlier') if v.get('outlier') is not None else '?'}x | {v.get('age_text') or '?'} | "
            f"{fmt_dur(v.get('duration_sec'))} | {fmt_n(v.get('views_per_day'))} |"
        )
    return "\n".join(rows)


def channel_report(ch):
    a = ch["analysis"]
    ts = a["title_stats"]
    lines = [
        f"# Channel data: {ch['title']} ({ch['handle']})",
        "",
        (f"Fetched {ch['fetched_at']} from the YouTube Data API. Numbers are exact."
         if ch.get("source") == "api" else
         f"Fetched {ch['fetched_at']} from public pages. View counts on older videos are rounded "
         "by YouTube (for example 18K), ages are approximate, so treat ratios as estimates."),
        "",
        "## Snapshot",
        "",
        f"- Subscribers: {ch['subscribers_text'] or '?'}",
        f"- Videos: {ch['video_count_text'] or '?'}",
        f"- Sample: latest {a['sample_size']} videos, plus top {len(ch['popular'])} by views",
        f"- Median views (latest): {fmt_n(a['median_views'])}, mean {fmt_n(a['mean_views'])}",
        f"- Median views / subscribers: {a['views_to_subs'] if a['views_to_subs'] is not None else '?'}",
        f"- Upload pace: about {a['uploads_per_week'] if a['uploads_per_week'] is not None else '?'} per week",
        f"- Median length: {fmt_dur(a['median_duration_sec'])} (outliers: {fmt_dur(a['outlier_median_duration_sec'])})",
        "",
        "## Outliers (views at 2x the channel median or more)",
        "",
        video_table(a["outliers"]),
        "",
        "## Rising now (last 45 days, by views per day)",
        "",
        video_table(a["rising"]) if a["rising"] else "No videos in the last 45 days.",
        "",
        "## Underperformers (older than 2 weeks, lowest vs median)",
        "",
        video_table(a["flops"]) if a["flops"] else "Not enough data.",
        "",
        "## Title patterns",
        "",
        f"- Average title length: {ts['avg_chars']} characters",
        f"- With a number: {ts['pct_with_number']}%, first person: {ts['pct_first_person']}%, "
        f"question: {ts['pct_question']}%, ALL CAPS word: {ts['pct_caps_word']}%, "
        f"bracket tag: {ts['pct_parenthetical']}%",
        "- Repeated words: " + (", ".join(f"{g} ({k})" for g, k in a["title_words"]) or "none"),
        "- Repeated 2-word phrases: " + (", ".join(f"{g} ({k})" for g, k in a["title_bigrams"]) or "none"),
        "- Repeated 3-word phrases: " + (", ".join(f"{g} ({k})" for g, k in a["title_trigrams"]) or "none"),
        "",
        f"## Latest {len(ch['latest'])} uploads",
        "",
        video_table(ch["latest"]),
    ]
    if ch["detailed"]:
        lines += ["", "## Top outliers in detail", ""]
        for d in ch["detailed"]:
            desc = (d.get("description") or "").strip().split("\n")
            lines += [
                f"### {d['title']}",
                "",
                f"- Exact views: {d['views_exact']:,}" if d.get("views_exact") is not None else "- Exact views: ?",
                f"- Published: {d.get('published') or '?'}, length {fmt_dur(d.get('duration_sec'))}, "
                f"category {d.get('category') or '?'}",
                "- Tags: " + (", ".join(d.get("tags") or []) or "none set"),
                "- Description opening: " + cell(" ".join(desc[:3]))[:400],
                "",
            ]
    if ch.get("description"):
        lines += ["", "## Channel description", "", ch["description"].strip()]
    return "\n".join(lines) + "\n"


def search_web(query, max_results=20):
    html = http(f"{BASE}/results?search_query={urllib.parse.quote_plus(query)}")
    data = extract_json(html, "var ytInitialData = ")
    if not data:
        raise FetchError("search page had no readable data")
    vids, seen = [], set()
    for v in collect_videos(data):
        if v["id"] in seen or v["views"] is None:
            continue
        seen.add(v["id"])
        v["views_per_day"] = round(v["views"] / v["age_days"]) if v.get("age_days") else None
        vids.append(v)
    return vids[:max_results]


def search_report(query, vids):
    views = [v["views"] for v in vids]
    recent = [v for v in vids if (v.get("age_days") or 9999) <= 180]
    lines = [
        f"# Search demand: \"{query}\"",
        "",
        f"- Results sampled: {len(vids)}",
        f"- Median views: {fmt_n(int(statistics.median(views))) if views else '?'}, "
        f"top {fmt_n(max(views)) if views else '?'}",
        f"- Published in the last 6 months: {len(recent)} of {len(vids)}",
        f"- Distinct channels: {len({v['channel'] for v in vids if v['channel']})}",
        "",
        "| # | Title | Channel | Views | Age | Length | Views/day |",
        "|---|---|---|---|---|---|---|",
    ]
    for i, v in enumerate(vids, 1):
        lines.append(
            f"| {i} | [{cell(v['title'])}](https://youtu.be/{v['id']}) | {cell(v['channel'])} | "
            f"{fmt_n(v['views'])} | {v.get('age_text') or '?'} | {fmt_dur(v.get('duration_sec'))} | "
            f"{fmt_n(v.get('views_per_day'))} |"
        )
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- Data API v3

API = "https://www.googleapis.com/youtube/v3"


def api_key():
    # "proxy" is a placeholder: a Claude cloud environment with the key saved as a
    # network secret for www.googleapis.com swaps in the real key on the way out.
    return os.environ.get("YOUTUBE_API_KEY", "").strip() or "proxy"


def has_api_key():
    return bool(os.environ.get("YOUTUBE_API_KEY", "").strip())


def api_get(resource, **params):
    url = f"{API}/{resource}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"X-Goog-Api-Key": api_key(), "Accept": "application/json"})
    last = None
    for attempt in range(3):
        try:
            with urllib.request.urlopen(req, timeout=40) as resp:
                return json.loads(resp.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            detail = e.read().decode("utf-8", "replace")
            try:
                detail = json.loads(detail)["error"]["message"]
            except Exception:
                detail = detail[:200]
            if e.code < 500:
                hint = "" if has_api_key() else " (no YOUTUBE_API_KEY set; see youtube-studio/README.md)"
                raise FetchError(f"YouTube Data API {e.code}: {detail}{hint}")
            last = f"{e.code}: {detail}"
        except Exception as e:
            last = e
        time.sleep(2 * (attempt + 1))
    raise FetchError(f"YouTube Data API unreachable: {last}")


def iso_duration(s):
    m = re.match(r"^P(?:(\d+)D)?(?:T(?:(\d+)H)?(?:(\d+)M)?(?:(\d+)S)?)?$", s or "")
    if not m:
        return None
    d, h, mi, sec = (int(x) if x else 0 for x in m.groups())
    return d * 86400 + h * 3600 + mi * 60 + sec


def age_from_iso(published, now=None):
    try:
        t = time.strptime(published[:19], "%Y-%m-%dT%H:%M:%S")
    except (ValueError, TypeError):
        return None, None
    import calendar
    days = max(((now or time.time()) - calendar.timegm(t)) / 86400, 0.04)
    if days < 1:
        text = f"{max(int(days * 24), 1)}h ago"
    elif days < 60:
        text = f"{int(days)}d ago"
    elif days < 730:
        text = f"{int(days / 30.4)}mo ago"
    else:
        text = f"{int(days / 365)}y ago"
    return round(days, 2), text


def api_videos(ids):
    """Full records for a list of video ids (50 per request)."""
    out = []
    for i in range(0, len(ids), 50):
        data = api_get("videos", part="snippet,statistics,contentDetails", id=",".join(ids[i:i + 50]),
                       maxResults=50)
        for it in data.get("items", []):
            sn, st = it.get("snippet", {}), it.get("statistics", {})
            age_days, age_text = age_from_iso(sn.get("publishedAt"))
            views = int(st["viewCount"]) if "viewCount" in st else None
            out.append({
                "id": it["id"],
                "title": sn.get("title", ""),
                "views": views,
                "views_exact": views,
                "likes": int(st["likeCount"]) if "likeCount" in st else None,
                "comments": int(st["commentCount"]) if "commentCount" in st else None,
                "age_text": age_text,
                "age_days": age_days,
                "published": sn.get("publishedAt"),
                "duration_sec": iso_duration(it.get("contentDetails", {}).get("duration")),
                "channel": sn.get("channelTitle"),
                "tags": sn.get("tags", []),
                "description": sn.get("description", ""),
                "category": sn.get("categoryId"),
            })
    order = {v: i for i, v in enumerate(ids)}
    return sorted(out, key=lambda v: order.get(v["id"], 0))


def fetch_channel_api(arg, max_videos=60, details=0):
    path = normalize_channel(arg)
    params = {"part": "snippet,statistics,contentDetails"}
    if path.startswith("channel/"):
        params["id"] = path.split("/", 1)[1]
    elif path.startswith("@"):
        params["forHandle"] = path
    else:
        params["forUsername"] = path.split("/")[-1]
    items = api_get("channels", **params).get("items", [])
    if not items:
        raise FetchError(f"no channel found for '{arg}'")
    c = items[0]
    sn, st = c.get("snippet", {}), c.get("statistics", {})
    uploads = c["contentDetails"]["relatedPlaylists"]["uploads"]

    # The API has no "sort by views" for uploads, so read a deeper slice and rank it here.
    depth = max(max_videos, 200)
    ids, token = [], None
    while len(ids) < depth:
        page = api_get("playlistItems", part="contentDetails", playlistId=uploads, maxResults=50,
                       **({"pageToken": token} if token else {}))
        ids += [it["contentDetails"]["videoId"] for it in page.get("items", [])]
        token = page.get("nextPageToken")
        if not token:
            break
    everything = api_videos(ids[:depth])
    latest = everything[:max_videos]
    popular = sorted([dict(v) for v in everything if v["views"] is not None],
                     key=lambda v: v["views"], reverse=True)[:30]

    subs = int(st["subscriberCount"]) if st.get("subscriberCount") and not st.get("hiddenSubscriberCount") else None
    count = int(st["videoCount"]) if st.get("videoCount") else None
    channel = {
        "handle": sn.get("customUrl") or path,
        "id": c["id"],
        "title": sn.get("title"),
        "description": sn.get("description", ""),
        "url": f"{BASE}/channel/{c['id']}",
        "subscribers_text": f"{fmt_n(subs)} subscribers" if subs is not None else None,
        "subscribers": subs,
        "video_count_text": f"{count} videos" if count is not None else None,
        "video_count": count,
        "total_views": int(st["viewCount"]) if st.get("viewCount") else None,
        "fetched_at": time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime()),
        "source": "api",
        "latest": latest,
        "popular": popular,
        "detailed": [],
    }
    channel["analysis"] = analyze(channel)
    by_id = {v["id"]: v for v in everything}
    for o in channel["analysis"]["outliers"][:details]:
        if o["id"] in by_id:
            channel["detailed"].append(by_id[o["id"]])
    return channel


def search_api(query, max_results=20):
    data = api_get("search", part="snippet", type="video", q=query, maxResults=min(max_results, 50))
    ids = [it["id"]["videoId"] for it in data.get("items", []) if it.get("id", {}).get("videoId")]
    vids = api_videos(ids)
    for v in vids:
        v["views_per_day"] = round(v["views"] / v["age_days"]) if v.get("age_days") and v["views"] is not None else None
    return [v for v in vids if v["views"] is not None]


def pick_source(requested):
    if requested in ("api", "web"):
        return requested
    return "api" if has_api_key() else "web"


def fetch_channel(arg, max_videos=60, details=0, source="auto"):
    fn = fetch_channel_api if pick_source(source) == "api" else fetch_channel_web
    return fn(arg, max_videos, details)


def search(query, max_results=20, source="auto"):
    fn = search_api if pick_source(source) == "api" else search_web
    return fn(query, max_results)


def fetch_video(arg, source="auto"):
    vid = video_id_of(arg)
    if pick_source(source) == "api":
        found = api_videos([vid])
        if not found:
            raise FetchError(f"no video found for '{arg}'")
        return found[0]
    return fetch_video_web(vid)


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:60] or "query"


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("channel", help="analyze a channel's uploads")
    c.add_argument("channel", help="@handle, channel URL or UC... id")
    c.add_argument("--max", type=int, default=60, help="latest videos to sample")
    c.add_argument("--details", type=int, default=0, help="fetch tags/description for the top N outliers")
    c.add_argument("--out", help="directory for channel.json and report.md")
    s = sub.add_parser("search", help="sample search results for a topic")
    s.add_argument("query")
    s.add_argument("--max", type=int, default=20)
    s.add_argument("--out", help="directory for search-<query>.md/.json")
    v = sub.add_parser("video", help="details for one video")
    v.add_argument("video")
    for sp in (c, s, v):
        sp.add_argument("--source", choices=["auto", "api", "web"], default="auto",
                        help="data source (default: api when YOUTUBE_API_KEY is set, else web)")
    args = p.parse_args(argv)

    try:
        if args.cmd == "channel":
            ch = fetch_channel(args.channel, args.max, args.details, args.source)
            report = channel_report(ch)
            if args.out:
                write(os.path.join(args.out, "channel.json"), json.dumps(ch, indent=1, ensure_ascii=False))
                write(os.path.join(args.out, "report.md"), report)
            print(report)
        elif args.cmd == "search":
            vids = search(args.query, args.max, args.source)
            report = search_report(args.query, vids)
            if args.out:
                base = os.path.join(args.out, "search-" + slug(args.query))
                write(base + ".json", json.dumps(vids, indent=1, ensure_ascii=False))
                write(base + ".md", report)
            print(report)
        else:
            print(json.dumps(fetch_video(args.video, args.source), indent=1, ensure_ascii=False))
    except FetchError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
