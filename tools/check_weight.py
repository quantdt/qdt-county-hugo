"""Check the page weight of the home page: the HTML and each file that it loads
(styles, scripts, fonts and images) must be less than the budget. A release check.

The check adds the sizes of the files before compression. It counts each image of
the page (also the images that load only when the visitor scrolls to them) and
each font of the styles, but not the italic font. The home page has no italic text.

Usage: python tools/check_weight.py --site _site --base /qdt-county-hugo/ --budget-kb 300
"""
from __future__ import annotations

import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default="_site")
    ap.add_argument("--base", default="/qdt-county-hugo/")
    ap.add_argument("--budget-kb", type=int, default=300)
    args = ap.parse_args()
    site = Path(args.site)
    base = "/" + args.base.strip("/") + "/"
    home = site / "index.html"
    html = home.read_text(encoding="utf-8")
    files = {home.resolve()}
    refs: list[str] = []

    class Refs(HTMLParser):
        def handle_starttag(self, tag, attrs):
            a = dict(attrs)
            if tag in ("link", "script", "img", "source"):
                for key in ("href", "src"):
                    if a.get(key):
                        refs.append(a[key].split("?")[0].split("#")[0])

    Refs(convert_charrefs=True).feed(html)
    for ref in refs:
        if ref.startswith(base) and not ref.endswith("/"):
            p = (site / ref[len(base):]).resolve()
            if p.is_file() and p.suffix in (".css", ".js", ".woff2", ".svg", ".png", ".webp", ".ico"):
                files.add(p)
    for css in [f for f in files if f.suffix == ".css"]:
        for ref in re.findall(r"url\(['\"]?([^'\")]+)", css.read_text(encoding="utf-8")):
            p = (css.parent / ref).resolve()
            if p.is_file() and p.name.endswith("normal.woff2"):
                files.add(p)
    total = sum(f.stat().st_size for f in files)
    kb = total / 1024
    for f in sorted(files, key=lambda x: -x.stat().st_size):
        print(f"  {f.stat().st_size / 1024:7.1f} KB  {f.relative_to(site.resolve()).as_posix()}")
    print(f"Home page weight: {kb:.0f} KB (budget {args.budget_kb} KB).")
    if kb > args.budget_kb:
        print(f"::error::The home page is {kb:.0f} KB, more than the budget of {args.budget_kb} KB")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
