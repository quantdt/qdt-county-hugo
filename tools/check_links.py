"""Check the links of the built site: each internal link, image, script, style and
PDF file must exist in _site. A release check: the build stops on a broken link.

Usage: python tools/check_links.py --site _site --base /qdt-county-hugo/
"""
from __future__ import annotations

import argparse
import re
import sys
import urllib.parse
from html.parser import HTMLParser
from pathlib import Path


class Refs(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.refs: list[str] = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src"):
            if a.get(key) and not (tag == "link" and a.get("rel") in ("preconnect", "dns-prefetch")):
                self.refs.append(a[key])


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--site", default="_site")
    ap.add_argument("--base", default="/qdt-county-hugo/")
    args = ap.parse_args()
    site = Path(args.site)
    base = "/" + args.base.strip("/") + "/"
    broken: list[str] = []
    pages = 0
    for page in sorted(site.rglob("*.html")):
        if "admin" in page.relative_to(site).parts:
            continue
        pages += 1
        parser = Refs()
        parser.feed(page.read_text(encoding="utf-8"))
        rel_page = "/" + page.relative_to(site).as_posix()
        for ref in parser.refs:
            parts = urllib.parse.urlsplit(ref)
            if parts.scheme in ("http", "https", "mailto", "tel", "data") or ref.startswith("#") or not parts.path:
                continue
            path = urllib.parse.unquote(urllib.parse.urljoin(base + rel_page.lstrip("/"), parts.path))
            if not path.startswith(base):
                broken.append(f"{rel_page}: {ref} (outside {base})")
                continue
            target = site / path[len(base):]
            if path.endswith("/"):
                target = target / "index.html"
            if not target.exists():
                broken.append(f"{rel_page}: {ref}")
    for b in broken:
        print(f"::error::Broken link {b}")
    print(f"Link check: {pages} pages, {len(broken)} broken links.")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
