# Media workflow and capability record (MED-001)

## What this environment can do (tested 2026-12-20)
ffmpeg 6.1.1 and ffprobe are installed. I can inspect uploaded video, detect silence, cut, reframe to 9:16 or 16:9, normalise loudness, mix music you supply, burn English captions, export H.264/AAC MP4 and produce a QC report with duration, dimensions, codecs and loudness.

## What it cannot do yet
- **Khmer captions cannot be burned in.** No Khmer font is installed and the font sources tried (apt packages, GitHub) are blocked by the network policy. Fix: upload a Khmer font file (for example Noto Sans Khmer or Kantumruy Pro, .ttf) to `07_MEDIA/fonts/`. Until then I deliver Khmer captions as a separate .srt for the platform's own caption tool.
- No speech-to-text model is installed, so caption text comes from the script or from you, and I time it against the audio by silence detection. I will say so in each QC report.
- No licensed music library. I use only music you supply with rights, or leave the track clean for platform audio.
- I cannot judge Khmer pronunciation or caption accuracy against speech. A native speaker signs that line of the QC report.

## Folder contract
`07_MEDIA/inbox/<Content_ID>/` raw files from you. `07_MEDIA/exports/<Content_ID>/` gets: `vertical.mp4`, optional `horizontal.mp4`, `captions_en.srt`, `captions_kh.srt`, `thumbnail.jpg`, `caption_text.md`, `EDL.md` (timestamped edit decision list), `QC_REPORT.md`, and the ffmpeg command file so the edit is reproducible.

## Edit steps per video
1. Probe every clip; reject unusable ones with the reason.
2. Pick the hook: the first 2 seconds must show the result or the problem.
3. Remove dead space (silence over 0.6 s unless it is a demonstration).
4. Reframe 1080x1920, keep hands and product inside the centre 80%.
5. Audio: high-pass, light compression, loudness to about -14 LUFS, true peak under -1 dB.
6. Captions from the approved script; product model and CTA labels; nothing over the bottom 15% where platform UI sits.
7. Export H.264 high, yuv420p, AAC 128k+, faststart.
8. QC: duration, dimensions, codecs, audio present, loudness, black or frozen frames, caption timing, text clipping checked on extracted frames, file plays start to end.

## QC report fields
`Content_ID | Source files | Duration | WxH | Video codec | Audio codec | LUFS | True peak | Captions EN checked by | Captions KH checked by (native) | Text clipping frames checked | Music rights | Claims checked against SKU tab | Result PASS/HOLD | Notes`

No video has been edited yet because none has been uploaded.
