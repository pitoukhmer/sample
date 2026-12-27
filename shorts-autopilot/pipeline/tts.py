"""Voiceover for each scene, with per-word timings for karaoke captions.

Engines:
  pitou   Pitou AI Voice (tts.pitouai.com). Used when PITOU_TTS_KEY is set.
          Voices come from PITOU_VOICE_YOU / PITOU_VOICE_HOST (profile names).
  edge    Microsoft Edge neural voices via the free `edge-tts` package.
  espeak  espeak-ng (robotic, offline), last-resort fallback.
"auto" tries them in that order.
"""
import asyncio
import json
import os
import shutil
import subprocess
import urllib.request
from pathlib import Path

VOICES = {
    "en": {"you": "en-US-AndrewNeural", "host": "en-US-AvaNeural"},
    "km": {"you": "km-KH-PisethNeural", "host": "km-KH-SreymomNeural"},
}
PITOU_URL = os.environ.get("PITOU_TTS_URL", "https://tts.pitouai.com")
# Pitou AI Voice profile names per language. Khmer: the mascot speaks with the
# "Pitou  AB" voice (two spaces in the profile name) and the viewer character
# with the deep "Narrator" voice. Override with PITOU_VOICE_<YOU|HOST>[_KM].
PITOU_VOICES = {
    "en": {"you": os.environ.get("PITOU_VOICE_YOU", "Jot Narrator"),
           "host": os.environ.get("PITOU_VOICE_HOST", "HH_ScrollStopper_VO_EN")},
    "km": {"you": os.environ.get("PITOU_VOICE_YOU_KM", "Narrator"),
           "host": os.environ.get("PITOU_VOICE_HOST_KM", "Pitou  AB")},
}
ESPEAK = {"you": ("en-us+m3", 175), "host": ("en-us+f3", 165)}


def _duration(path: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def _even_words(text: str, dur: float, lead: float = 0.05):
    """Spread words across the clip by character length (used when no word timings)."""
    words = text.split()
    total = sum(len(w) + 1 for w in words) or 1
    t, out = lead, []
    span = max(dur - lead - 0.1, 0.1)
    for w in words:
        d = span * (len(w) + 1) / total
        out.append({"word": w, "start": round(t, 3), "end": round(t + d, 3)})
        t += d
    return out


def _pitou(text: str, voice: str, raw: Path, wav: Path):
    """Pitou AI Voice: text in, WAV back. Trims the silence at both ends."""
    req = urllib.request.Request(
        f"{PITOU_URL}/api/tts",
        data=json.dumps({"text": text, "voice": voice}).encode(),
        headers={"X-API-Key": os.environ["PITOU_TTS_KEY"], "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=300) as r:
        raw.write_bytes(r.read())
    trim = "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(raw), "-af",
                    f"{trim},areverse,{trim},areverse,loudnorm=I=-16:TP=-1.5",
                    "-ar", "44100", "-ac", "1", str(wav)], check=True)


async def _edge(text: str, voice: str, mp3: Path):
    import edge_tts

    try:
        comm = edge_tts.Communicate(text, voice, rate="+8%", boundary="WordBoundary")
    except TypeError:  # older edge-tts without the boundary option
        comm = edge_tts.Communicate(text, voice, rate="+8%")
    words = []
    with open(mp3, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                s = chunk["offset"] / 1e7
                words.append({"word": chunk["text"], "start": round(s, 3),
                              "end": round(s + chunk["duration"] / 1e7, 3)})
    return words


def synth(text: str, speaker: str, lang: str, out_base: Path, engine: str = "auto"):
    """Write out_base.wav and return (wav_path, duration_s, words)."""
    wav = out_base.with_suffix(".wav")
    meta = out_base.with_suffix(".json")
    voice = PITOU_VOICES[lang][speaker] if os.environ.get("PITOU_TTS_KEY") or engine == "pitou" else speaker
    key = f"{engine}|{lang}|{voice}|{text}"
    if meta.exists() and wav.exists():  # same line, same voice: reuse the audio, redo the timing
        cached = json.loads(meta.read_text())
        if cached.get("key") == key:
            words = cached["words"]
            if lang != "km" and not cached.get("edge"):
                from align import align_words
                words = align_words(text, wav)
            return wav, cached["dur"], words
    words, from_edge = None, False
    if engine == "pitou" or (engine == "auto" and os.environ.get("PITOU_TTS_KEY")):
        try:
            _pitou(text, PITOU_VOICES[lang][speaker], out_base.with_suffix(".raw.wav"), wav)
            words = []
        except Exception as e:
            if engine == "pitou":
                raise
            print(f"  Pitou AI Voice failed ({type(e).__name__}: {e}); trying edge-tts")
    if words is None and engine in ("auto", "edge"):
        try:
            mp3 = out_base.with_suffix(".mp3")
            words = asyncio.run(_edge(text, VOICES[lang][speaker], mp3))
            from_edge = bool(words)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(mp3), "-ar", "44100", "-ac", "1", str(wav)], check=True)
        except Exception as e:  # network blocked, voice missing, etc.
            if engine == "edge":
                raise
            print(f"  edge-tts unavailable ({type(e).__name__}); falling back to espeak-ng")
            words = None
    if words is None:
        if not shutil.which("espeak-ng"):
            raise SystemExit("No TTS engine: install edge-tts (needs internet) or espeak-ng.")
        v, rate = ESPEAK[speaker]
        subprocess.run(["espeak-ng", "-v", v, "-s", str(rate), "-w", str(wav), text], check=True)
        words = []
    dur = _duration(wav)
    if lang == "km":  # Khmer has no spaces; captions use the English subtitle instead
        words = []
    elif not words:  # engine gave no word timings: take them from the audio
        from align import align_words
        words = align_words(text, wav)
    meta.write_text(json.dumps({"key": key, "dur": dur, "words": words, "edge": from_edge}, ensure_ascii=False))
    return wav, dur, words


if __name__ == "__main__":
    import sys
    w, d, ws = synth(sys.argv[1], "host", "en", Path("/tmp/tts_test"))
    print(w, d, json.dumps(ws)[:300])
