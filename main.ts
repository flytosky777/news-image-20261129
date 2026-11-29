// The World in One Day — 29 November 2026 (Node 22, standard library only).
// The front page is drawn by build_frontpage.py into entry.png beside this
// file; this program copies that image to the output directory unchanged.
// Run it twice and the two outputs are byte for byte identical.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(
  new URL("./entry.png", import.meta.url),
  join(outDir, "entry.png"),
);
