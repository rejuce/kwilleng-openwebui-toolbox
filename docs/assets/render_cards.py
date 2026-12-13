#!/usr/bin/env python3
"""Render the showcase cards in cards.html to PNG with headless Chromium.

Each block in cards.html (hero, skills, tools, foot) becomes its own PNG so the
README can link individual cards as well as the combined sheet.

Method: cards.html is read once and inlined into a temporary copy per element
with a small script appended that removes every sibling of the target block.
Inlining (rather than fetch) keeps this working under file:// , where headless
Chromium refuses cross-file fetches unless --allow-file-access-from-files is set.

Usage:
    python3 docs/assets/render_cards.py     # writes docs/assets/img/*.png
"""

from __future__ import annotations

import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
HTML = HERE / "cards.html"
OUT = HERE / "img"
WIDTH = 1600
ELEMENTS = ["hero", "skills", "tools", "foot"]

# Removes every body child except the target block, then reports what it did so
# a silent failure is visible in the rendered PNG instead of a blank canvas.
ISOLATE = """
<script>
(function () {
  var id = %(target)s;
  var el = document.getElementById(id);
  if (!el) {
    document.body.innerHTML =
      '<pre style="color:#dc3545;font:16px monospace">RENDER ERROR: missing #' + id + '</pre>';
    return;
  }
  Array.prototype.slice.call(document.body.children).forEach(function (n) {
    if (n !== el) n.remove();
  });
})();
</script>
"""


def find_chromium() -> str:
    for name in ("chromium", "chromium-browser", "google-chrome"):
        found = shutil.which(name)
        if found:
            return found
    sys.exit("error: no chromium/chrome binary found on PATH")


def isolate(source: str, element_id: str) -> str:
    """Return cards.html content with siblings of element_id stripped."""
    marker = "</body>"
    if marker not in source:
        sys.exit(f"error: {HTML.name} has no </body> to inject into")
    return source.replace(marker, ISOLATE % {"target": f"'{element_id}'"} + marker, 1)


def capture(binary: str, page_html: str, name: str) -> pathlib.Path:
    wrapper = HERE / f"._wrap_{name}.html"
    target = OUT / f"{name}.png"
    wrapper.write_text(page_html, encoding="utf-8")
    try:
        proc = subprocess.run(
            [
                binary,
                "--headless",
                "--no-sandbox",
                "--disable-gpu",
                "--hide-scrollbars",
                "--allow-file-access-from-files",
                "--force-device-scale-factor=1",
                f"--window-size={WIDTH},2400",
                "--virtual-time-budget=4000",
                f"--screenshot={target}",
                wrapper.as_uri(),
            ],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if not target.exists():
            raise RuntimeError(proc.stderr.strip()[-400:] or "no output written")
    finally:
        wrapper.unlink(missing_ok=True)
    return target


def trim(path: pathlib.Path) -> tuple[int, int]:
    """Crop the uniform padding Chromium leaves below a short block."""
    from PIL import Image

    im = Image.open(path).convert("RGB")
    w, h = im.size
    edge = im.getpixel((w // 2, h - 1))
    y = h - 1
    while y > 0 and im.getpixel((w // 2, y)) == edge:
        y -= 1
    if y < h - 1:
        im.crop((0, 0, w, min(h, y + 2))).save(path)
        im = Image.open(path)
    return im.size


def main() -> int:
    if not HTML.exists():
        sys.exit(f"error: missing {HTML}")
    OUT.mkdir(parents=True, exist_ok=True)
    binary = find_chromium()
    source = HTML.read_text(encoding="utf-8")

    for element_id in ELEMENTS:
        target = capture(binary, isolate(source, element_id), element_id)
        size = trim(target)
        print(f"rendered {target.relative_to(HERE.parent.parent)} "
              f"{size[0]}x{size[1]} ({target.stat().st_size // 1024} KB)")

    # Combined sheet: the untouched page, full height.
    full = capture(binary, source, "showcase-full")
    print(f"rendered {full.relative_to(HERE.parent.parent)} "
          f"{trim(full)[0]}x{trim(full)[1]} ({full.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
