#!/usr/bin/env python3
"""Fit a video script to a real voice recording.

Usage: voice_sync.py <recording> <video.json> <clean_audio_out.m4a>

1. Cleans the recording: trims silence at both ends, removes low rumble and
   steady background hiss, evens out loudness to -14 LUFS (social media level),
   saves it as AAC .m4a.
2. Finds the pauses between spoken lines. video.json must have "voiceLines":
   a list of lines, each {"chunks": [caption text, ...], "scene": n (optional),
   "anchor": [element ids] (optional)}. With N lines, the N-1 longest pauses
   are taken as the line breaks.
3. Rewrites captions, scene start/end and element times in video.json.
"""
import json, re, subprocess, sys


def ff(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", *a], capture_output=True, text=True)


def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                 "-of", "csv=p=0", path], capture_output=True, text=True).stdout)


def main():
    rec, vj, out = sys.argv[1:4]
    clean = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.1,"
             "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.25,areverse,"
             "highpass=f=80,afftdn=nf=-25,loudnorm=I=-14:TP=-1.5:LRA=11")
    r = ff("-y", "-i", rec, "-af", clean, "-ar", "44100", "-ac", "1", "-c:a", "aac", "-b:a", "128k", out)
    if r.returncode:
        sys.exit(r.stderr[-800:])
    total = dur(out)

    d = json.load(open(vj))
    lines = d["voiceLines"]
    log = ff("-i", out, "-af", "silencedetect=noise=-38dB:d=0.18", "-f", "null", "-").stderr
    st = [float(x) for x in re.findall(r"silence_start: ([0-9.]+)", log)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", log)]
    gaps = [(b - a, a, b) for a, b in zip(st, en) if a > 0.3 and b < total - 0.3]
    need = len(lines) - 1
    if len(gaps) < need:
        sys.exit(f"Found {len(gaps)} pauses but the script has {len(lines)} lines. "
                 "Pause a little longer between lines, or merge lines in voiceLines.")
    cut = sorted(sorted(gaps, reverse=True)[:need], key=lambda g: g[1])
    spans, t0 = [], 0.0
    for _, a, b in cut:
        spans.append((t0, a)); t0 = b
    spans.append((t0, total))

    caps, line_start = [], []
    for (a, b), ln in zip(spans, lines):
        line_start.append(round(a, 2))
        w = [max(len(c), 1) for c in ln["chunks"]]
        t = a
        for c, n in zip(ln["chunks"], w):
            caps.append({"t": round(t, 2), "text": c}); t += (b - a) * n / sum(w)

    end = round(total + 0.4, 2)
    starts = {ln["scene"]: line_start[i] for i, ln in enumerate(lines) if "scene" in ln}
    order = sorted(starts)
    for k, sc in enumerate(d["scenes"]):
        n0 = starts.get(k, sc["start"]); n1 = starts[order[order.index(k) + 1]] if k in starts and order.index(k) + 1 < len(order) else end
        o0, o1 = sc["start"], sc["end"]; f = (n1 - n0) / (o1 - o0)
        for e in sc["elements"]:
            e["at"] = round(n0 + (e["at"] - o0) * f, 2)
            if e.get("type") == "terminal":
                for j, l in enumerate(e.get("lines", [])):
                    l["at"] = round((n1 - n0) * (0.5 + 0.2 * j), 2)
        sc["start"], sc["end"] = round(n0, 2), round(n1, 2)
    for i, ln in enumerate(lines):
        for eid in ln.get("anchor", []):
            for sc in d["scenes"]:
                for e in sc["elements"]:
                    if e.get("id") == eid:
                        a, b = spans[i]
                        e["at"] = round(a, 2)
                        if e["type"] == "chips":
                            e["stagger"] = round((b - a) / max(len(e["items"]), 1), 2)
    d["captions"], d["duration"] = caps, end
    d["_note"] = "Timed to the recorded voice by voice_sync.py: line breaks from pauses, words spread by length inside each line."
    json.dump(d, open(vj, "w"), indent=2, ensure_ascii=False)
    print(f"clean audio {total:.2f}s, video {end}s")
    for (a, b), ln in zip(spans, lines):
        print(f"  {a:5.2f}-{b:5.2f}  {' / '.join(ln['chunks'])}")


if __name__ == "__main__":
    main()
