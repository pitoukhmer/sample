"""Lip-sync and caption timing taken from the audio itself.

mouth_frames()  one mouth shape per video frame (0 closed, 1 half, 2 open),
                from the loudness of the voice at that instant.
align_words()   when each script word is spoken. Uses Whisper word timestamps
                if faster-whisper is installed, otherwise spreads the words
                over the voiced parts of the clip (pauses are skipped).
"""
import difflib
import os
import re
import wave
from pathlib import Path

import numpy as np

_model = None


def load(wav: Path):
    with wave.open(str(wav)) as w:
        sr = w.getframerate()
        a = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768
        if w.getnchannels() > 1:
            a = a.reshape(-1, w.getnchannels()).mean(axis=1)
    return a, sr


def envelope(a, sr, fps):
    """RMS loudness per video frame, scaled so normal speech peaks near 1."""
    hop = sr / fps
    n = int(np.ceil(len(a) / hop))
    win = int(sr * 0.045)
    env = np.zeros(n, dtype=np.float32)
    for i in range(n):
        c = int((i + 0.5) * hop)
        seg = a[max(c - win // 2, 0): c + win // 2]
        env[i] = np.sqrt(np.mean(seg ** 2)) if len(seg) else 0.0
    ref = np.percentile(env, 95) or 1.0
    return np.clip(env / ref, 0, 1.5)


def mouth_frames(wav: Path, fps: int):
    a, sr = load(wav)
    env = envelope(a, sr, fps)
    shape = np.where(env > 0.55, 2, np.where(env > 0.14, 1, 0))
    # A syllable is a rise in loudness: make sure the mouth visibly closes a little
    # between syllables, and never show a shape for a single frame (it reads as jitter).
    for i in range(1, len(shape) - 1):
        if shape[i - 1] == shape[i + 1] != shape[i]:
            shape[i] = shape[i - 1]
    for i in range(1, len(shape) - 1):
        if shape[i] == 2 and env[i] < env[i - 1] and env[i] < env[i + 1]:
            shape[i] = 1  # dip between two syllables
    # Hold every shape for at least two frames (~66 ms).
    out = shape.tolist()
    i = 0
    while i < len(out):
        j = i
        while j < len(out) and out[j] == out[i]:
            j += 1
        if j - i == 1 and 0 < i and j < len(out):
            out[i] = out[i - 1] if abs(out[i - 1] - out[i]) <= abs(out[j] - out[i]) else out[j]
        i = j
    return out


def _norm(w: str) -> str:
    return re.sub(r"[^a-z0-9]", "", w.lower())


def _whisper_words(wav: Path):
    global _model
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return None
    try:
        if _model is None:
            _model = WhisperModel(os.environ.get("WHISPER_MODEL", "small"), device="cpu", compute_type="int8")
        a, sr = load(wav)
        if sr != 16000:  # whisper wants 16 kHz
            idx = np.linspace(0, len(a) - 1, int(len(a) * 16000 / sr))
            a = np.interp(idx, np.arange(len(a)), a).astype(np.float32)
        segs, _ = _model.transcribe(a, language="en", word_timestamps=True)
        return [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    except Exception as e:  # model missing / offline: use the fallback
        print(f"  whisper alignment unavailable ({type(e).__name__}); using loudness-based timing")
        return None


def _voiced_spread(words, wav: Path):
    """Fallback: give each word a share of the voiced time, by its length."""
    a, sr = load(wav)
    env = envelope(a, sr, 100)
    voiced = np.flatnonzero(env > 0.1) / 100.0
    if len(voiced) == 0:
        voiced = np.arange(len(env)) / 100.0
    total = sum(len(w) + 1 for w in words)
    out, k = [], 0
    for w in words:
        n = max(int(round(len(voiced) * (len(w) + 1) / total)), 1)
        chunk = voiced[k:k + n] if k < len(voiced) else voiced[-1:]
        out.append({"word": w, "start": round(float(chunk[0]), 3), "end": round(float(chunk[-1]) + 0.01, 3)})
        k += n
    return out


def align_words(text: str, wav: Path):
    words = text.split()
    heard = _whisper_words(wav)
    if not heard:
        return _voiced_spread(words, wav)
    a, sr = load(wav)
    dur = len(a) / sr
    times = [None] * len(words)
    sm = difflib.SequenceMatcher(a=[_norm(w) for w in words], b=[_norm(h[0]) for h in heard], autojunk=False)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size):
            times[blk.a + j] = (heard[blk.b + j][1], heard[blk.b + j][2])
    # Words Whisper heard differently: share the gap between their matched neighbours.
    i = 0
    while i < len(words):
        if times[i] is not None:
            i += 1
            continue
        j = i
        while j < len(words) and times[j] is None:
            j += 1
        t0 = times[i - 1][1] if i > 0 else 0.0
        t1 = times[j][0] if j < len(words) else dur
        step = max(t1 - t0, 0.05 * (j - i)) / (j - i)
        for k in range(i, j):
            times[k] = (t0 + (k - i) * step, t0 + (k - i + 1) * step)
        i = j
    return [{"word": w, "start": round(max(s, 0), 3), "end": round(min(max(e, s + 0.04), dur), 3)}
            for w, (s, e) in zip(words, times)]
