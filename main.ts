// make.fun news-image-20261203 entry (Node 22, standard library only).
// The poster is drawn ahead of time by draw_poster.py and shipped as
// entry.png; this program checks it against the gate's limits and copies
// it to the grader's output directory.
//
// Local run:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
const png = readFileSync(src);

const PNG_MAGIC = "89504e470d0a1a0a";
if (png.subarray(0, 8).toString("hex") !== PNG_MAGIC) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}
if (png.length > 1048576) {
  console.error(`entry.png is ${png.length} bytes (gate max 1048576)`);
  process.exit(1);
}
// PNG IHDR: width at byte 16, height at byte 20.
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width > 1024 || height > 1024 || width < 1 || height < 1) {
  console.error(`entry.png is ${width}x${height} pixels (gate max 1024x1024)`);
  process.exit(1);
}

copyFileSync(src, join(outDir, "entry.png"));
console.log(`copied entry.png (${width}x${height}, ${png.length} bytes) to ${outDir}`);
