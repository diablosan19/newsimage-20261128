// Entry program for the make.fun news-image-20261128 competition.
// Copies the pre-rendered front-page image to the output directory and
// verifies it is a well-formed PNG before finishing. Standard library only.
import { copyFileSync, existsSync, readFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  console.error("MAKEFUN_OUTPUT_DIR is not set");
  process.exit(1);
}

const src = new URL("./entry.png", import.meta.url);
if (!existsSync(src)) {
  console.error("entry.png is missing from the repository");
  process.exit(1);
}

const bytes = readFileSync(src);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 8 || !bytes.subarray(0, 8).equals(pngMagic)) {
  console.error("entry.png does not start with PNG magic bytes");
  process.exit(1);
}
if (bytes.length > 1048576) {
  console.error("entry.png is larger than the 1 MiB limit");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(src, join(outDir, "entry.png"));
console.log("entry.png written (" + bytes.length + " bytes)");
