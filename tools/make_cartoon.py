#!/usr/bin/env python3
"""Draw the KASS-mtv daily cartoon from a scene file.

Usage:
  python3 -I tools/make_cartoon.py cartoons/2026-12-27.py --out images/2026-12-27-cartoon.png

The scene file uses tools/cartoon_kit.py (see cartoons/README.md) and sets
TITLE and PANELS. The picture is 1080 x 1350 (good for the website,
Facebook and WhatsApp). Needs Node.js with Playwright (Chromium).
"""

import argparse
import os
import runpy
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import cartoon_kit  # noqa: E402

JS = r"""
const {chromium} = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1350}, deviceScaleFactor: 1});
  await p.goto('file://' + process.argv[2]);
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(300);
  await p.screenshot({path: process.argv[3]});
  await b.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("scene")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()

    scene = runpy.run_path(a.scene, init_globals={"kit": cartoon_kit})
    title = str(scene.get("TITLE", "")).strip()
    panels = scene.get("PANELS")
    if not title or len(title) > 32:
        sys.exit("STOP: TITLE must be 1-32 characters")
    if not isinstance(panels, (list, tuple)) or len(panels) not in (1, 2):
        sys.exit("STOP: PANELS must be a list of 1 or 2 (label, svg) pairs")

    html = cartoon_kit.page(title, list(panels), os.path.join(HERE, "fonts"))
    out = os.path.abspath(a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        page = os.path.join(tmp, "cartoon.html")
        js = os.path.join(tmp, "render.js")
        with open(page, "w", encoding="utf-8") as f:
            f.write(html)
        with open(js, "w") as f:
            f.write(JS)
        r = subprocess.run(["node", js, page, out], capture_output=True, text=True)
        if r.returncode != 0:
            sys.exit("STOP: drawing failed: " + (r.stderr or r.stdout)[-800:])
    print("Cartoon:", os.path.relpath(out, os.path.dirname(HERE)))


if __name__ == "__main__":
    main()
