#!/usr/bin/env python3
"""Offline tests for yt_research.py. Run: python3 test_yt_research.py"""
import io
import json
import os
import sys
import tempfile
import time
import unittest
from contextlib import redirect_stdout
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_research as y  # noqa: E402


def lockup(vid, title, views, age, dur):
    return {"lockupViewModel": {
        "contentImage": {"thumbnailViewModel": {"overlays": [
            {"thumbnailBadgeViewModel": {"text": dur}}]}},
        "metadata": {"lockupMetadataViewModel": {
            "title": {"content": title},
            "metadata": {"contentMetadataViewModel": {"metadataRows": [{"metadataParts": [
                {"text": {"content": views}}, {"text": {"content": age}}]}]}}}},
        "contentId": vid,
        "contentType": "LOCKUP_CONTENT_TYPE_VIDEO",
    }}


def cont(token):
    return {"continuationItemRenderer": {"continuationEndpoint": {"continuationCommand": {"token": token}}}}


PAGE1 = [lockup("aaaaaaaaaa1", "Trapped In A Mall 1 Year", "67K", "2mo ago", "10:58"),
         lockup("aaaaaaaaaa2", "Trapped In A Mall 1 Year (Part 2)", "39K", "1mo ago", "8:31"),
         lockup("aaaaaaaaaa3", "I Lived In A Mall | Day 1", "5.4M", "1mo ago", "48:48"),
         lockup("aaaaaaaaaa4", "Why I Left", "No views", "3 hours ago", "1:02:03")]
PAGE2 = [lockup("aaaaaaaaaa5", "Trapped In A School 1 Year", "1,204 views", "3 weeks ago", "12:00")]
POPULAR = [PAGE1[2], PAGE1[0]]

INITIAL = {
    "metadata": {"channelMetadataRenderer": {
        "title": "Demo Channel", "description": "Demo.", "externalId": "UC" + "x" * 22,
        "channelUrl": "https://www.youtube.com/channel/UC" + "x" * 22}},
    "header": {"pageHeaderRenderer": {
        "rows": [{"text": {"content": "46.4K subscribers"}}, {"text": {"content": "101 videos"}}],
        # header panels carry their own continuation tokens; these must not drive pagination
        "panel": cont("HEADER_TOKEN")}},
    "contents": {"grid": PAGE1 + [cont("PAGE2_TOKEN")],
                 "chips": [{"chipViewModel": {"text": "Popular", "tapCommand": {"innertubeCommand": {
                     "continuationCommand": {"token": "POPULAR_TOKEN"}}}}}]},
}
HTML = ('<html><script>var ytInitialData = ' + json.dumps(INITIAL) +
        ';</script>"INNERTUBE_CLIENT_VERSION":"2.0"</html>')
RSS = ('<feed><entry><yt:videoId>aaaaaaaaaa1</yt:videoId><published>2026-10-10T00:00:00+00:00</published>'
       '<media:statistics views="67123"/></entry></feed>')


def fake_http(url, data=None, tries=3):
    if data is not None:
        token = data["continuation"]
        if token == "PAGE2_TOKEN":
            return json.dumps({"onResponseReceivedActions": [{"items": PAGE2}]})
        if token == "POPULAR_TOKEN":
            return json.dumps({"onResponseReceivedActions": [{"items": POPULAR}]})
        raise AssertionError(f"unexpected continuation {token}")
    if "/feeds/videos.xml" in url:
        return RSS
    if "/results?" in url:
        return HTML
    if url.endswith("/@missing/videos"):
        raise y.FetchError("could not fetch: HTTP Error 404")
    if url.endswith("/videos"):
        return HTML
    raise AssertionError(f"unexpected url {url}")


NOW = time.time()


def iso(days_ago):
    return time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(NOW - days_ago * 86400))


API_VIDEOS = {
    f"v{i:02d}": {"id": f"v{i:02d}",
                  "snippet": {"title": t, "publishedAt": iso(age), "channelTitle": "Demo Channel",
                              "tags": ["mall", "story"], "description": "First line\nSecond line"},
                  "statistics": {"viewCount": str(views), "likeCount": "10", "commentCount": "2"},
                  "contentDetails": {"duration": dur}}
    for i, (t, age, views, dur) in enumerate([
        ("Trapped In A Mall 1 Year", 3, 1000, "PT10M58S"),
        ("Trapped In A Mall 1 Year (Part 2)", 10, 1200, "PT8M31S"),
        ("I Lived In A Mall | Day 1", 20, 90000, "PT48M48S"),
        ("Trapped In A School 1 Year", 30, 800, "PT1H2M3S"),
        ("Trapped In A Zoo 1 Year", 40, 1100, "PT12M"),
    ])
}


def fake_api(resource, **params):
    if resource == "channels":
        if params.get("forHandle") == "@missing":
            return {"items": []}
        assert params.get("forHandle") == "@demo" or params.get("id")
        return {"items": [{"id": "UC" + "x" * 22,
                           "snippet": {"title": "Demo Channel", "description": "Demo.", "customUrl": "@demo"},
                           "statistics": {"subscriberCount": "46400", "videoCount": "5", "viewCount": "94100"},
                           "contentDetails": {"relatedPlaylists": {"uploads": "UU" + "x" * 22}}}]}
    if resource == "playlistItems":
        ids = list(API_VIDEOS)
        if params.get("pageToken") == "P2":
            return {"items": [{"contentDetails": {"videoId": i}} for i in ids[3:]]}
        return {"items": [{"contentDetails": {"videoId": i}} for i in ids[:3]], "nextPageToken": "P2"}
    if resource == "videos":
        return {"items": [API_VIDEOS[i] for i in params["id"].split(",") if i in API_VIDEOS]}
    if resource == "search":
        return {"items": [{"id": {"videoId": "v02"}}, {"id": {"videoId": "v00"}}]}
    raise AssertionError(resource)


class Parsers(unittest.TestCase):
    def test_counts(self):
        self.assertEqual(y.parse_count("18K"), 18000)
        self.assertEqual(y.parse_count("5.4M views"), 5400000)
        self.assertEqual(y.parse_count("1,204 views"), 1204)
        self.assertEqual(y.parse_count("No views"), 0)
        self.assertEqual(y.parse_count("46.4K subscribers"), 46400)
        self.assertIsNone(y.parse_count(None))

    def test_ages(self):
        self.assertEqual(y.parse_age_days("2w ago"), 14)
        self.assertEqual(y.parse_age_days("1mo ago"), 30.4)
        self.assertEqual(y.parse_age_days("3 weeks ago"), 21)
        self.assertEqual(y.parse_age_days("Streamed 2 years ago"), 730)
        self.assertAlmostEqual(y.parse_age_days("3 hours ago"), 0.12, places=2)
        self.assertIsNone(y.parse_age_days("LIVE"))

    def test_durations(self):
        self.assertEqual(y.parse_duration("12:34"), 754)
        self.assertEqual(y.parse_duration("1:02:03"), 3723)
        self.assertIsNone(y.parse_duration("LIVE"))
        self.assertEqual(y.iso_duration("PT1H2M3S"), 3723)
        self.assertEqual(y.iso_duration("PT45S"), 45)
        self.assertEqual(y.fmt_dur(3723), "1:02:03")

    def test_channel_arg(self):
        self.assertEqual(y.normalize_channel("demo"), "@demo")
        self.assertEqual(y.normalize_channel("@demo"), "@demo")
        self.assertEqual(y.normalize_channel("https://www.youtube.com/@Demo/videos"), "@Demo")
        self.assertEqual(y.normalize_channel("UC" + "x" * 22), "channel/UC" + "x" * 22)
        self.assertEqual(y.video_id_of("https://youtu.be/abcdefghijk?t=3"), "abcdefghijk")
        self.assertEqual(y.video_id_of("https://www.youtube.com/watch?v=abcdefghijk"), "abcdefghijk")

    def test_extract_json_handles_braces_in_strings(self):
        html = 'x var ytInitialData = {"a": "}{\\"", "b": {"c": 1}};</script>'
        self.assertEqual(y.extract_json(html, "var ytInitialData = "), {"a": '}{"', "b": {"c": 1}})


class WebSource(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(y, "http", fake_http)
        p.start()
        self.addCleanup(p.stop)
        e = mock.patch.dict(os.environ, {"YOUTUBE_API_KEY": ""})
        e.start()
        self.addCleanup(e.stop)

    def test_channel(self):
        ch = y.fetch_channel("@demo", max_videos=10)
        self.assertEqual(ch["source"], "web")
        self.assertEqual(ch["subscribers"], 46400)
        self.assertEqual(ch["video_count"], 101)
        # 4 on page one + 1 from the grid continuation, never the header token
        self.assertEqual([v["id"][-1] for v in ch["latest"]], ["1", "2", "3", "4", "5"])
        self.assertEqual(len(ch["popular"]), 2)
        first = ch["latest"][0]
        self.assertEqual(first["views"], 67123)  # exact count from the feed wins
        self.assertEqual(first["duration_sec"], 658)
        self.assertEqual(ch["latest"][3]["views"], 0)
        self.assertEqual(ch["latest"][3]["duration_sec"], 3723)
        a = ch["analysis"]
        self.assertEqual(a["median_views"], 39000)
        self.assertEqual(a["outliers"][0]["id"], "aaaaaaaaaa3")
        self.assertGreater(a["outliers"][0]["outlier"], 100)
        self.assertIn(("trapped in", 3), a["title_bigrams"])
        report = y.channel_report(ch)
        self.assertIn("46.4K subscribers", report)
        self.assertIn("I Lived In A Mall / Day 1", report)  # pipes cannot break the table

    def test_limit(self):
        self.assertEqual(len(y.fetch_channel("@demo", max_videos=2)["latest"]), 2)

    def test_search(self):
        vids = y.search("mall")
        self.assertEqual(len(vids), 4)
        self.assertIn("Median views", y.search_report("mall", vids))

    def test_cli_writes_files_and_fails_cleanly(self):
        with tempfile.TemporaryDirectory() as d:
            with redirect_stdout(io.StringIO()):
                self.assertEqual(y.main(["channel", "@demo", "--out", d]), 0)
                self.assertEqual(y.main(["search", "mall", "--out", d]), 0)
            self.assertTrue(os.path.exists(os.path.join(d, "report.md")))
            with open(os.path.join(d, "channel.json"), encoding="utf-8") as f:
                saved = json.load(f)
            self.assertEqual(saved["title"], "Demo Channel")
            self.assertTrue(os.path.exists(os.path.join(d, "search-mall.md")))
        with redirect_stdout(io.StringIO()), mock.patch("sys.stderr", io.StringIO()):
            self.assertEqual(y.main(["channel", "@missing"]), 2)
            with mock.patch.object(y, "api_get", side_effect=y.FetchError("YouTube Data API 400: bad key")):
                self.assertEqual(y.main(["channel", "@demo", "--source", "api"]), 2)


class ApiSource(unittest.TestCase):
    def setUp(self):
        for p in (mock.patch.object(y, "api_get", fake_api),
                  mock.patch.object(y, "http", side_effect=AssertionError("web must not be used")),
                  mock.patch.dict(os.environ, {"YOUTUBE_API_KEY": "test"})):
            p.start()
            self.addCleanup(p.stop)

    def test_channel(self):
        ch = y.fetch_channel("@demo", max_videos=4, details=1)
        self.assertEqual(ch["source"], "api")
        self.assertEqual(ch["subscribers"], 46400)
        self.assertEqual([v["id"] for v in ch["latest"]], ["v00", "v01", "v02", "v03"])
        self.assertEqual(ch["popular"][0]["id"], "v02")
        self.assertEqual(len(ch["popular"]), 5)  # ranks the deeper slice, not only --max
        v = ch["latest"][3]
        self.assertEqual(v["duration_sec"], 3723)
        self.assertEqual(v["age_text"], "30d ago")
        a = ch["analysis"]
        self.assertEqual(a["median_views"], 1100)
        self.assertEqual(a["outliers"][0]["id"], "v02")
        self.assertEqual(ch["detailed"][0]["tags"], ["mall", "story"])
        report = y.channel_report(ch)
        self.assertIn("Numbers are exact", report)
        self.assertIn("Tags: mall, story", report)
        self.assertIn("Exact views: 90,000", report)

    def test_missing_channel(self):
        with self.assertRaises(y.FetchError):
            y.fetch_channel("@missing")

    def test_search_and_video(self):
        vids = y.search("mall")
        self.assertEqual([v["id"] for v in vids], ["v02", "v00"])
        self.assertEqual(vids[0]["views_per_day"], 4500)
        self.assertEqual(y.fetch_video("v02")["id"], "v02")


if __name__ == "__main__":
    unittest.main(verbosity=1)
