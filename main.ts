// fridge-3am-20261211: "One Image: The Fridge at 3 A.M."
// The image is drawn deterministically by tools/draw_fridge.py (Pillow,
// flat vector-style shapes) and shipped as entry.png beside this file:
// the leftovers' 3 a.m. meeting — a pickle jar chairs the meeting from
// the top of a little table while jam, mustard, milk and carrots listen,
// a bitten cake watches from the shelf, and the wall clock reads 3:00.
// This program (Node 22, standard library only) validates the shipped
// image and copies it to the output directory. Outside the grader's
// container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });

// Validate the shipped image before copying: whole PNG, at most 1 MiB,
// at most 1024x1024 px (the competition gate).
const src = new URL('./entry.png', import.meta.url);
const bytes = readFileSync(src);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(pngMagic)) {
  throw new Error('entry.png is not a PNG');
}
if (statSync(src).size > 1048576) {
  throw new Error('entry.png exceeds 1 MiB');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 gate`);
}

// Copy the validated image into place (never remove /output: the grader
// mounts it, so we only overwrite the single file inside it).
copyFileSync(src, join(outDir, 'entry.png'));
console.log(
  `wrote ${join(outDir, 'entry.png')} (${bytes.length} bytes, ${width}x${height})`,
);
