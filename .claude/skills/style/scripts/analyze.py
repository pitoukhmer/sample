#!/usr/bin/env python3
"""Sample a reference video and write the raw facts a style preset is built from.

Usage: analyze.py <video> <out_dir>
Writes: analysis.json (duration, size, cuts, shot lengths, palette),
        sheet-N.jpg contact sheets (2 fps) for Claude to read frame by frame.
"""
import json, re, subprocess, sys
from pathlib import Path

from PIL import Image


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def main():
    video, out = sys.argv[1], Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)

    probe = json.loads(run(["ffprobe", "-v", "error", "-select_streams", "v:0",
                            "-show_entries", "stream=width,height,r_frame_rate:format=duration",
                            "-of", "json", video]).stdout)
    s = probe["streams"][0]
    duration = float(probe["format"]["duration"])

    # Hard cuts and big layout changes.
    log = run(["ffmpeg", "-loglevel", "info", "-i", video, "-vf",
               "select='gt(scene,0.1)',showinfo", "-f", "null", "-"]).stderr
    cuts = [round(float(t), 2) for t in re.findall(r"pts_time:([0-9.]+)", log)]
    edges = [0.0] + cuts + [round(duration, 2)]
    shots = [round(b - a, 2) for a, b in zip(edges, edges[1:])]

    # Contact sheets: 2 frames per second, 36 frames per sheet.
    run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf",
         "fps=2,scale=240:-1,tile=9x4", str(out / "sheet-%d.jpg")])

    # Dominant colours across the whole video.
    strip = out / "_strip.png"
    run(["ffmpeg", "-v", "error", "-y", "-i", video, "-vf",
         "fps=1,scale=64:-1,tile=60x1", "-frames:v", "1", str(strip)])
    img = Image.open(strip).convert("RGB").quantize(8, method=Image.Quantize.MEDIANCUT)
    pal = img.getpalette()[:24]
    total = img.width * img.height
    palette = sorted(
        ({"hex": "#%02x%02x%02x" % tuple(pal[i * 3:i * 3 + 3]), "share": round(n / total, 3)}
         for n, i in img.getcolors()), key=lambda c: -c["share"])
    strip.unlink()

    json.dump({
        "source": Path(video).name,
        "width": s["width"], "height": s["height"], "fps": s["r_frame_rate"],
        "duration": round(duration, 2),
        "cuts": cuts,
        "shot_lengths": shots,
        "avg_shot": round(sum(shots) / len(shots), 2),
        "palette": palette,
    }, open(out / "analysis.json", "w"), indent=2)
    print(open(out / "analysis.json").read())


if __name__ == "__main__":
    main()
