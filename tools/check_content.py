"""Check the QDT County content before each build.

The build stops if a check fails, so an error in the content never reaches the
live site. The checks:
- Each meeting notice is posted at least 3 working days before the meeting
  (Code of Virginia § 2.2-3707).
- Approved minutes are posted within 7 working days of their approval
  (Code of Virginia § 2.2-3707.2).
- Each file that an item names is in the folder of the item.
- Each department and staff reference exists.
- Alerts have a valid level and an end time after the start time.
- Telephone numbers use the 555-01xx range, and email addresses use qdtcounty.example,
  so that the demonstration never shows a real number or address.

Usage: python tools/check_content.py   (exit status 1 if a check fails)
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
HOLIDAYS = {dt.date.fromisoformat(d) for d in json.loads((ROOT / "data" / "holidays.json").read_text(encoding="utf-8"))}
PHONE = re.compile(r"^\(\d{3}\) 555-01\d\d$")
EMAIL = re.compile(r"^[a-z0-9.-]+@qdtcounty\.example$")
errors: list[str] = []


def front(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        return {}
    end = text.index("\n---", 3)
    return yaml.safe_load(text[3:end]) or {}


def as_date(v) -> dt.date | None:
    if v in (None, ""):
        return None
    if isinstance(v, dt.datetime):
        return v.date()
    if isinstance(v, dt.date):
        return v
    return dt.datetime.fromisoformat(str(v)).date()


def working_days_between(a: dt.date, b: dt.date) -> int:
    """The number of working days after a, up to and including b."""
    n, d = 0, a
    while d < b:
        d += dt.timedelta(days=1)
        if d.weekday() < 5 and d not in HOLIDAYS:
            n += 1
    return n


def fail(path: Path, msg: str) -> None:
    errors.append(f"{path.relative_to(ROOT).as_posix()}: {msg}")


def main() -> int:
    depts = {p.parent.name for p in (CONTENT / "departments").glob("*/index.md")}
    staff = {p.stem for p in (CONTENT / "staff").glob("*.md") if p.name != "_index.md"}
    for path in sorted(CONTENT.rglob("*.md")):
        fm = front(path)
        rel = path.relative_to(CONTENT).parts
        section = rel[0] if len(rel) > 1 else ""
        if path.name == "_index.md":
            continue
        if not fm.get("title"):
            fail(path, "the title is missing")
        for key in ("phone",):
            if fm.get(key) and not PHONE.match(str(fm[key])):
                fail(path, f"the telephone number {fm[key]} is not in the 555-01xx range for fiction")
        if fm.get("email") and not EMAIL.match(str(fm["email"])):
            fail(path, f"the email address {fm['email']} does not use qdtcounty.example")
        if fm.get("department") and fm["department"] not in depts:
            fail(path, f"the department {fm['department']} does not exist")
        if section == "departments" and fm.get("head") not in staff:
            fail(path, f"the head {fm.get('head')} is not in the staff directory")
        if section == "meetings":
            date = as_date(fm.get("date"))
            notice = as_date(fm.get("notice_posted"))
            if not notice or working_days_between(notice, date) < 3:
                fail(path, "the notice is not posted at least 3 working days before the meeting")
            for key in ("agenda", "packet", "minutes"):
                if fm.get(key) and not (path.parent / fm[key]).is_file():
                    fail(path, f"the file {fm[key]} is missing")
            approved, posted = as_date(fm.get("minutes_approved")), as_date(fm.get("minutes_posted"))
            if fm.get("minutes"):
                if not approved or not posted:
                    fail(path, "minutes need an approval date and a posted date")
                elif working_days_between(approved, posted) > 7:
                    fail(path, "the minutes are posted more than 7 working days after their approval")
        if section == "documents":
            if not fm.get("file") or not (path.parent / fm["file"]).is_file():
                fail(path, f"the file {fm.get('file')} is missing")
        if section == "alerts":
            if fm.get("level") not in ("info", "warning", "emergency"):
                fail(path, f"the level {fm.get('level')} is not info, warning or emergency")
            start, end = fm.get("publishDate"), fm.get("expiryDate")
            if not start or not end or str(end) <= str(start):
                fail(path, "an alert needs an end time after its start time")
        if section == "jobs" and not fm.get("expiryDate"):
            fail(path, "a job needs an end date (expiryDate)")
    for e in errors:
        print(f"::error::{e}" if "GITHUB_ACTIONS" in __import__("os").environ else f"error: {e}")
    print(f"Content check: {len(errors)} errors.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
