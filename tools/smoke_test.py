"""Test the live site after each release. The post-release workflow runs it, and
deploys the previous good build again if it fails.

Usage: python tools/smoke_test.py --url https://quantdt.github.io/qdt-county-hugo/
"""
from __future__ import annotations

import argparse
import re
import sys
import time
import urllib.error
import urllib.request

CHECKS = [  # path, text that the page must contain
    ("", "How can we help you today?"),
    ("meetings/", "Agendas and minutes"),
    ("departments/", "Departments"),
    ("documents/", "Document center"),
    ("news/", "News and notices"),
    ("site-search/", "qdt-search-results"),
    ("admin/", "decap-cms.js"),
    ("admin/undo/", "Undo a change"),
]


def fetch(url: str) -> tuple[int, bytes]:
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "qdt-smoke-test"}), timeout=30) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, b""
    except urllib.error.URLError:
        return 0, b""


def run(base: str) -> list[str]:
    errors = []
    for path, text in CHECKS:
        status, body = fetch(base + path)
        if status != 200 or text.encode() not in body:
            errors.append(f"{base + path}: status {status}, or the text {text!r} is missing")
    status, body = fetch(base + "meetings/")
    pdf = re.search(rb'href="?([^" >]+\.pdf)', body)
    if not pdf:
        errors.append("The meetings page has no PDF link")
    else:
        link = pdf.group(1).decode()
        url = link if link.startswith("http") else base.split("/", 3)[0] + "//" + base.split("/", 3)[2] + link
        status, data = fetch(url)
        if status != 200 or not data.startswith(b"%PDF"):
            errors.append(f"{url}: the PDF file is not available (status {status})")
    return errors


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--url", default="https://quantdt.github.io/qdt-county-hugo/")
    ap.add_argument("--tries", type=int, default=6, help="GitHub Pages can need a few minutes for a new release")
    args = ap.parse_args()
    base = args.url.rstrip("/") + "/"
    errors: list[str] = []
    for attempt in range(args.tries):
        errors = run(base)
        if not errors:
            print(f"Live site test: all {len(CHECKS) + 1} checks passed.")
            return 0
        time.sleep(30)
    for e in errors:
        print(f"::error::{e}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
