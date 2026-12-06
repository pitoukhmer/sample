#!/usr/bin/env node
// Render a preset + script to MP4 with the preinstalled Chromium and ffmpeg.
// Usage: render.mjs <preset_dir> <video.json> <out.mp4> [--face talking_head.mp4 | --audio voiceover.mp3]
// With --audio, a voiceover file is laid under a graphics-only video.
// With --face, your camera footage (and its audio) fills the bottom slot during "split" scenes.
import { createRequire } from 'node:module';
import { spawnSync } from 'node:child_process';
import { readFileSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import path from 'node:path';

const { chromium } = createRequire(import.meta.url)('playwright');
const [preset, scriptPath, out, ...rest] = process.argv.slice(2);
if (!out) { console.error('usage: render.mjs <preset_dir> <video.json> <out.mp4> [--face file]'); process.exit(1); }
const face = rest[0] === '--face' ? rest[1] : null;
const audio = rest[0] === '--audio' ? rest[1] : null;
const data = JSON.parse(readFileSync(scriptPath, 'utf8'));
data.colors = JSON.parse(readFileSync(path.join(preset, 'colors.json'), 'utf8'));
data.hideFacePlaceholder = !!face;
const fps = data.fps || 30, total = Math.round(data.duration * fps);
const dir = mkdtempSync(path.join(tmpdir(), 'style-'));

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 720, height: 1280 } });
await page.goto('file://' + path.resolve(preset, 'template.html'));
await page.evaluate(d => window.setup(d), data);
await page.evaluate(() => document.fonts.ready);
for (let i = 0; i < total; i++) {
  await page.evaluate(t => window.renderAt(t), i / fps);
  await page.screenshot({ path: path.join(dir, `f${String(i).padStart(5, '0')}.jpg`), quality: 92, type: 'jpeg' });
}
await browser.close();

const args = ['-v', 'error', '-y', '-framerate', String(fps), '-i', path.join(dir, 'f%05d.jpg')];
if (face) {
  const on = data.scenes.filter(s => s.layout === 'split').map(s => `between(t,${s.start},${s.end})`).join('+');
  args.push('-i', face, '-filter_complex',
    `[1:v]scale=720:717:force_original_aspect_ratio=increase,crop=720:717[f];[0:v][f]overlay=0:563:enable='${on}'[v]`,
    '-map', '[v]', '-map', '1:a?', '-t', String(data.duration));
}
if (audio) args.push('-i', audio, '-map', '0:v', '-map', '1:a', '-t', String(data.duration));
args.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-c:a', 'aac', out);
const r = spawnSync('ffmpeg', args, { stdio: 'inherit' });
rmSync(dir, { recursive: true, force: true });
process.exit(r.status ?? 1);
