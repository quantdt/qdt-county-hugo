"""Write the QDT County content pack from tools/content_data.py.

Usage (from the root of the repository):
    python tools/make_content.py          # Markdown and data files; keeps the PDF files that exist
    python tools/make_content.py --pdf    # also print the sample PDF files (needs Microsoft Edge or Chrome)

The Markdown and data files are the same each time. The PDF files contain the
time when the browser printed them, so print them again only after a change.
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import content_data as D  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
DATA = ROOT / "data"
SEAL = (ROOT / "brand" / "seal" / "seal.svg").resolve().as_uri()
MAP = (ROOT / "brand" / "map" / "county-map.svg").resolve().as_uri()
HOLIDAYS = {dt.date.fromisoformat(d) for d in D.HOLIDAYS}
DEPT = {d[0]: d for d in D.DEPARTMENTS}
STAFF = {s[0]: s for s in D.STAFF}
SCHEDULE_ADOPTED = "2026-06-18"
TODAY = dt.date(2026, 12, 30)  # the date of the content pack, so the output is the same each time
COMMISSION = ["A. Brennan (Chair)", "M. Ortiz (Vice Chair)", "J. Kowalski", "L. Freeman", "R. Sato"]


# ----------------------------------------------------------------- helpers

def yaml_value(v) -> str:
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if isinstance(v, (dt.date, dt.datetime)):
        return v.isoformat()
    if isinstance(v, list):
        return json.dumps(v, ensure_ascii=False)
    return json.dumps(str(v), ensure_ascii=False)


def front_matter(fields: dict) -> str:
    lines = ["---"]
    for k, v in fields.items():
        if v is None:
            continue
        if isinstance(v, dict):
            lines.append(f"{k}:")
            for k2, v2 in v.items():
                lines.append(f"  {k2}: {yaml_value(v2)}")
        else:
            lines.append(f"{k}: {yaml_value(v)}")
    lines.append("---")
    return "\n".join(lines) + "\n"


def write(path: Path, fields: dict, body: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    text = front_matter(fields) + ("\n" + body.strip() + "\n" if body.strip() else "")
    path.write_text(text, encoding="utf-8", newline="\n")


def working_days(start: dt.date, n: int) -> dt.date:
    """The date n working days after start (n > 0) or before start (n < 0)."""
    step = 1 if n > 0 else -1
    d, left = start, abs(n)
    while left:
        d += dt.timedelta(days=step)
        if d.weekday() < 5 and d not in HOLIDAYS:
            left -= 1
    return d


def nth_weekday(year: int, month: int, weekday: int, n: int) -> dt.date:
    d = dt.date(year, month, 1)
    while d.weekday() != weekday:
        d += dt.timedelta(days=1)
    return d + dt.timedelta(weeks=n - 1)


def long_date(d: dt.date) -> str:
    return f"{d.strftime('%B')} {d.day}, {d.year}"


def phone(ext: str) -> str:
    return f"(434) 555-{ext}"


def email(local: str) -> str:
    return f"{local}@qdtcounty.example"


def tz(d: dt.date) -> str:
    """The offset of Eastern Time on a date (daylight time from the second Sunday of March)."""
    start = nth_weekday(d.year, 3, 6, 2)
    end = nth_weekday(d.year, 11, 6, 1)
    return "-04:00" if start <= d < end else "-05:00"


# ------------------------------------------------------------------ meetings

BOARD_PLAN = {  # month index (0 = July 2026): items as (kind, title)
    0: [("business", "Agreement with the volunteer fire companies"), ("business", "Budget amendment for the convenience centers")],
    1: [("business", "Resolution to support the broadband grant application"), ("business", "Appointment to the Planning Commission")],
    2: [("business", "Audit firm for the Fiscal Year 2027 audit")],
    3: [("business", "Report on the comprehensive plan update")],
    4: [("business", "Roof repair at the County Administration Building")],
    5: [("business", "Contract for the new radio system for emergency services"), ("business", "Changes to the fee schedule")],
    6: [("hearing", "Special use permit for the Mill Creek solar facility")],
    7: [("hearing", "Courthouse water system rates"), ("business", "Plan for the Fiscal Year 2028 budget")],
}
PLANNING_PLAN = {
    0: [("hearing", "Rezoning request: 12 acres on Pine Ridge Road")],
    1: [("business", "Subdivision plat: River Bend lots 1 to 4")],
    2: [("business", "Changes to the rules for signs")],
    3: [("business", "Comprehensive plan: community workshop results")],
    4: [("hearing", "Special use permit for the Mill Creek solar facility"), ("business", "Rules for short-term rentals")],
    5: [("business", "Comprehensive plan: draft chapter on farms and forests"), ("business", "Subdivision plat: Fields Road family division")],
    6: [("hearing", "Changes to the rules for accessory buildings"), ("hearing", "Changes to the zoning ordinance: farm stands")],
}
ITEM_TEXT = {t: s for t, _, s in D.BOARD_ITEMS} | {t: s for t, s in D.PLANNING_ITEMS}


def meetings() -> list[dict]:
    out = []
    for body, weekday, nth, loc, plan, folder in (
            ("Board of Supervisors", 3, 3, D.LOCATION_BOARD, BOARD_PLAN, "board-of-supervisors"),
            ("Planning Commission", 1, 2, D.LOCATION_PLANNING, PLANNING_PLAN, "planning-commission")):
        dates = []
        for k in range(12):
            y, m = (2026, 7 + k) if k < 6 else (2027, k - 5)
            dates.append(nth_weekday(y, m, weekday, nth))
        for k, d in enumerate(dates):
            items = plan.get(k, [])
            past = d < TODAY
            nxt = dates[k + 1] if k + 1 < len(dates) else None
            has_agenda = bool(items)
            approved = nxt if (past and nxt and nxt < TODAY) else None
            out.append({
                "body": body, "folder": f"{d.isoformat()}-{folder}", "date": d, "location": loc, "items": items,
                "k": k, "prev": dates[k - 1] if k else None,
                "notice_posted": working_days(d, -7),
                "agenda_posted": working_days(d, -5) if has_agenda else None,
                "minutes_approved": approved,
                "minutes_posted": working_days(approved, 1) if approved else None,
                "has_agenda": has_agenda, "has_packet": has_agenda,
                "has_minutes": approved is not None,
            })
    return sorted(out, key=lambda m: m["date"])


def members(body: str) -> list[str]:
    if body == "Board of Supervisors":
        return [f"{STAFF[s][1]}, {STAFF[s][4]} District" for s in
                ("jordan-alder", "morgan-ashby", "casey-brookfield", "taylor-rowan", "riley-hartwell")]
    return COMMISSION


def agenda_items(m: dict) -> list[tuple[str, str, str]]:
    """(number, title, note) for the agenda."""
    rows = [("1", "Call to order", ""), ("2", "Approval of the agenda", "")]
    if m["prev"]:
        rows.append(("3", f"Approval of the minutes of {long_date(m['prev'])}", ""))
    rows.append((str(len(rows) + 1), "Public comment", "Each speaker has three minutes."))
    hearings = [t for kind, t in m["items"] if kind == "hearing"]
    business = [t for kind, t in m["items"] if kind == "business"]
    for t in hearings:
        rows.append((str(len(rows) + 1), f"Public hearing: {t}", ITEM_TEXT.get(t, "")))
    for t in business:
        rows.append((str(len(rows) + 1), t, ITEM_TEXT.get(t, "")))
    if m["body"] == "Board of Supervisors":
        rows.append((str(len(rows) + 1), "Report of the County Administrator", ""))
    else:
        rows.append((str(len(rows) + 1), "Report of the Director of Planning and Zoning", ""))
    rows.append((str(len(rows) + 1), "Adjournment", ""))
    return rows


# --------------------------------------------------------------- PDF pages

CSS = """
@page {
  size: Letter; margin: 0.9in 0.8in 0.9in 0.8in;
  @top-center { content: "SAMPLE: FICTIONAL COUNTY. NOT A REAL GOVERNMENT DOCUMENT."; font: 700 9pt "Segoe UI", Arial, sans-serif; color: #A4161A; }
  @bottom-left { content: "QDT County, Virginia, is a fictional county. All the people, meetings, documents and numbers are invented."; font: 8pt "Segoe UI", Arial, sans-serif; color: #4A5568; }
  @bottom-right { content: "Page " counter(page) " of " counter(pages); font: 8pt "Segoe UI", Arial, sans-serif; color: #4A5568; }
}
body { font-family: "Public Sans", "Segoe UI", Arial, sans-serif; color: #1B2533; font-size: 11pt; line-height: 1.45; }
header { display: flex; align-items: center; gap: 14pt; border-bottom: 2pt solid #1F4E3D; padding-bottom: 8pt; margin-bottom: 14pt; }
header img { width: 58pt; height: 58pt; }
header .org { font-size: 10pt; color: #4A5568; }
header .county { font-size: 15pt; font-weight: 700; color: #1F4E3D; }
h1 { font-size: 17pt; color: #1F4E3D; margin: 0 0 4pt; }
h2 { font-size: 12.5pt; color: #1F4E3D; margin: 16pt 0 4pt; break-after: avoid-page; }
.keep, table, .sign { break-inside: avoid; }
.meta { color: #4A5568; margin: 0 0 12pt; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; }
th, td { border: 0.75pt solid #9AA5B1; padding: 5pt 7pt; text-align: left; vertical-align: top; }
th { background: #F2F5F1; }
td.blank { height: 26pt; }
td.num, th.num { text-align: right; }
.sign { margin-top: 26pt; display: flex; gap: 40pt; }
.sign div { flex: 1; border-top: 0.75pt solid #1B2533; padding-top: 3pt; font-size: 9.5pt; }
.break { break-before: page; }
.note { font-size: 9.5pt; color: #4A5568; }
"""


def page(title: str, org: str, inner: str) -> str:
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title>'
            f"<style>{CSS}</style></head><body>"
            f'<header><img src="{SEAL}" alt="Seal of QDT County, Virginia"><div><div class="county">QDT County, Virginia</div>'
            f'<div class="org">{html.escape(org)}</div></div></header>'
            f"<p class=\"note\">Sample document for a demonstration. QDT County is not a real place.</p>{inner}</body></html>")


def esc(s: str) -> str:
    return html.escape(s)


def meeting_head(m: dict, kind: str) -> str:
    d = m["date"]
    return (f"<h1>{esc(m['body'])}: {kind}</h1>"
            f'<p class="meta">Regular meeting, {long_date(d)}, at 7:00 p.m.<br>{esc(m["location"])}</p>')


def agenda_html(m: dict) -> str:
    rows = "".join(f"<tr><td>{n}</td><td>{esc(t)}</td><td>{esc(note)}</td></tr>" for n, t, note in agenda_items(m))
    inner = (meeting_head(m, "agenda") +
             '<table><thead><tr><th scope="col">Item</th><th scope="col">Subject</th><th scope="col">Note</th></tr></thead>'
             f"<tbody>{rows}</tbody></table>"
             "<p>The meeting is open to the public. If you need help to take part in the meeting, call the County "
             "Administrator at (434) 555-0101 at least two business days before the meeting.</p>")
    org = "Board of Supervisors" if m["body"] == "Board of Supervisors" else "Planning Commission"
    return page(f"{m['body']} agenda, {long_date(m['date'])}", org, inner)


def packet_html(m: dict) -> str:
    parts = [meeting_head(m, "meeting packet"), "<h2>Contents</h2><ol>"]
    reports = [t for _, t in m["items"]]
    parts.append("<li>Agenda</li>" + "".join(f"<li>Staff report: {esc(t)}</li>" for t in reports) + "</ol>")
    rows = "".join(f"<tr><td>{n}</td><td>{esc(t)}</td></tr>" for n, t, _ in agenda_items(m))
    parts.append('<h2>Agenda</h2><table><thead><tr><th scope="col">Item</th><th scope="col">Subject</th></tr></thead>'
                 f"<tbody>{rows}</tbody></table>")
    for kind, t in m["items"]:
        parts.append(f'<h2 class="break">Staff report: {esc(t)}</h2>'
                     f"<p><strong>Summary.</strong> {esc(ITEM_TEXT.get(t, ''))}</p>"
                     "<p><strong>Background.</strong> Staff examined the request, the costs and the effects on the "
                     "residents of the County. The details are in the attachments of the original file.</p>"
                     f"<p><strong>Public hearing.</strong> {'The County published the notice of the hearing in the newspaper and on the website.' if kind == 'hearing' else 'This item needs no public hearing.'}</p>"
                     "<p><strong>Recommendation.</strong> Staff recommends approval.</p>"
                     '<table><thead><tr><th scope="col">Option</th><th scope="col">Result</th></tr></thead><tbody>'
                     "<tr><td>Approve</td><td>Staff starts the work in the next month.</td></tr>"
                     "<tr><td>Approve with changes</td><td>Staff prepares the changes for the next meeting.</td></tr>"
                     "<tr><td>Deny</td><td>The current situation does not change.</td></tr></tbody></table>")
    org = "Board of Supervisors" if m["body"] == "Board of Supervisors" else "Planning Commission"
    return page(f"{m['body']} packet, {long_date(m['date'])}", org, "".join(parts))


def minutes_html(m: dict) -> str:
    who = members(m["body"])
    absent = who[-1] if m["k"] % 4 == 2 else None
    present = [w for w in who if w != absent]
    count = len(present)
    first, second = present[0], present[1]
    parts = [meeting_head(m, "minutes"),
             f"<p><strong>Present:</strong> {esc('; '.join(present)).replace(';', ',')}.</p>",
             f"<p><strong>Absent:</strong> {esc(absent) if absent else 'None'}.</p>",
             "<h2>1. Call to order</h2><p>The chair called the meeting to order at 7:00 p.m.</p>",
             f"<h2>2. Approval of the agenda</h2><p>The members approved the agenda, {count} to 0.</p>"]
    n = 3
    if m["prev"]:
        parts.append(f"<h2>{n}. Approval of the minutes</h2><p>The members approved the minutes of {long_date(m['prev'])}, {count} to 0.</p>")
        n += 1
    parts.append(f"<h2>{n}. Public comment</h2><p>Two residents spoke. One resident asked about road repairs. "
                 "One resident thanked the volunteer fire companies.</p>")
    n += 1
    for kind, t in m["items"]:
        vote_for = count - 1 if "solar" in t.lower() else count
        vote = f"{vote_for} to {count - vote_for}"
        label = f"Public hearing: {t}" if kind == "hearing" else t
        hearing = "The chair opened the public hearing. Three residents spoke. The chair closed the hearing. " if kind == "hearing" else ""
        parts.append(f"<h2>{n}. {esc(label)}</h2><p>{hearing}{esc(ITEM_TEXT.get(t, ''))} "
                     f"{esc(first.split(',')[0].split(' (')[0])} moved to approve the item. "
                     f"{esc(second.split(',')[0].split(' (')[0])} seconded the motion. The motion passed, {vote}.</p>")
        n += 1
    parts.append(f"<h2>{n}. Reports</h2><p>Staff gave the monthly report.</p>")
    parts.append(f"<h2>{n + 1}. Adjournment</h2><p>The meeting ended at 8:15 p.m.</p>")
    if m["minutes_approved"]:
        parts.append(f'<p class="note">The members approved these minutes on {long_date(m["minutes_approved"])}.</p>')
    org = "Board of Supervisors" if m["body"] == "Board of Supervisors" else "Planning Commission"
    return page(f"{m['body']} minutes, {long_date(m['date'])}", org, "".join(parts))


def document_html(doc: tuple) -> str:
    slug, title, kind, dept, date, summary = doc
    d = DEPT[dept]
    head = (f"<h1>{esc(title)}</h1><p class=\"meta\">{esc(d[1])} · {long_date(dt.date.fromisoformat(date))}</p>"
            f"<p>{esc(summary)}</p>")
    contact = (f'<div class="keep"><h2>Contact</h2><p>{esc(d[1])}, County Administration Building, 100 Courthouse Square, '
               f"QDT Courthouse, Virginia 00000. Telephone {phone(d[5])}. Email {email(dept)}.</p></div>")
    if kind == "Form":
        rows = "".join(f'<tr><th scope="row">{esc(f)}</th><td class="blank"></td></tr>' for f in D.FORM_FIELDS[slug])
        body = ('<h2>Your information</h2><table><thead><tr><th scope="col">Information</th>'
                f'<th scope="col">Your answer</th></tr></thead><tbody>{rows}</tbody></table>'
                "<h2>Instructions</h2><ol><li>Complete all the fields.</li><li>Sign and date the form.</li>"
                f"<li>Give the form to {esc(d[1])}, or send it by mail or email.</li></ol>"
                '<div class="sign"><div>Signature</div><div>Date</div></div>')
    elif kind in ("Budget", "Report"):
        figs = [("General government", 1_420_000), ("Public safety", 3_180_000), ("Social services", 2_050_000),
                ("Parks and recreation", 410_000), ("Solid waste", 1_130_000), ("Schools (County share)", 9_870_000)]
        if kind == "Report":
            figs = [("Requests that staff completed", 1_284), ("Permits issued", 312), ("Calls for help", 6_905),
                    ("Visits to the convenience centers", 88_410), ("Program participants", 2_116)]
        total = sum(v for _, v in figs)
        fmt = (lambda v: f"${v:,.0f}") if kind == "Budget" else (lambda v: f"{v:,.0f}")
        rows = "".join(f'<tr><td>{esc(a)}</td><td class="num">{fmt(v)}</td></tr>' for a, v in figs)
        if kind == "Budget":
            rows += f'<tr><th scope="row">Total</th><td class="num"><strong>{fmt(total)}</strong></td></tr>'
        heading = "Expenses by area" if kind == "Budget" else "Main results"
        col = "Amount" if kind == "Budget" else "Number"
        body = (f'<h2>{heading}</h2><table><thead><tr><th scope="col">Area</th><th scope="col" class="num">{col}</th></tr>'
                f"</thead><tbody>{rows}</tbody></table>"
                "<p>All the numbers in this sample are invented.</p>")
    elif kind == "Fee schedule":
        fees = [("Zoning permit", "$50"), ("Building permit, new home", "$0.30 for each square foot"),
                ("Building permit, deck or shed", "$75"), ("Inspection after a failed inspection", "$50"),
                ("Park shelter, half day", "$40"), ("Community room, half day", "$60"), ("Copies, each page", "$0.25")]
        rows = "".join(f'<tr><td>{esc(a)}</td><td class="num">{esc(b)}</td></tr>' for a, b in fees)
        body = ('<h2>Fees</h2><table><thead><tr><th scope="col">Service</th><th scope="col" class="num">Fee</th></tr></thead>'
                f"<tbody>{rows}</tbody></table><p>The fees start on January 1, 2027.</p>")
    elif kind == "Map":
        body = (f'<h2>Districts</h2><img src="{MAP}" style="width:82%;display:block;margin:0 auto" alt="Map of QDT County with its five districts: '
                'Courthouse in the center, Mill in the north, Fields in the east, River in the south and Pine in the west.">'
                "<p>Each district elects one member of the Board of Supervisors.</p>")
    elif kind == "Ordinance":
        body = ("<h2>Article 1. General rules</h2><p><strong>Section 1-1. Purpose.</strong> This ordinance protects the "
                "health, safety and welfare of the residents of the County.</p><p><strong>Section 1-2. Scope.</strong> "
                "This ordinance applies to all the land in the County outside the towns.</p>"
                "<h2>Article 2. Districts</h2><table><thead><tr><th scope=\"col\">District</th><th scope=\"col\">Main use</th>"
                "<th scope=\"col\">Smallest lot</th></tr></thead><tbody><tr><td>A-1 Agricultural</td><td>Farms and forests</td>"
                "<td>2 acres</td></tr><tr><td>R-1 Residential</td><td>Homes</td><td>1 acre</td></tr><tr><td>B-1 Business</td>"
                "<td>Stores and offices</td><td>0.5 acre</td></tr><tr><td>M-1 Industrial</td><td>Plants and warehouses</td>"
                "<td>2 acres</td></tr></tbody></table><h2>Article 3. Permits</h2><p><strong>Section 3-1.</strong> "
                "Get a zoning permit before you build or change the use of land.</p>")
    elif kind == "Policy":
        body = ("<h2>Rules</h2><ol><li>The rules apply to all the people who use the service.</li>"
                "<li>Staff answer questions and requests within five business days.</li>"
                "<li>The County Administrator can make exceptions in writing.</li>"
                "<li>The Board of Supervisors examines this policy each year.</li></ol>")
    elif kind == "Plan":
        body = ("<h2>Goals</h2><ol><li>Keep the services that residents need.</li><li>Protect farms, forests and water.</li>"
                "<li>Keep the costs low for taxpayers.</li><li>Tell residents about the progress each year.</li></ol>"
                '<h2>Actions</h2><table><thead><tr><th scope="col">Action</th><th scope="col">Year</th></tr></thead><tbody>'
                "<tr><td>Study the needs</td><td>2027</td></tr><tr><td>Get grants and bids</td><td>2028</td></tr>"
                "<tr><td>Complete the work</td><td>2029 to 2030</td></tr></tbody></table>")
    else:  # Guide
        body = ("<h2>What you need</h2><ul><li>Your name, address and telephone number</li>"
                "<li>The documents that the program asks for</li></ul><h2>Steps</h2><ol>"
                f"<li>Read this guide.</li><li>Contact {esc(d[1])} with your questions.</li>"
                "<li>Complete the form, and give it to the office.</li><li>Staff tell you the result.</li></ol>")
    return page(title, d[1], head + body + contact)


def browser() -> str:
    for p in (r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
              r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""):
        if p and Path(p).exists():
            return p
    sys.exit("No Edge or Chrome found for the PDF files.")


def print_pdf(markup: str, out: Path, exe: str, tmp: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    src = tmp / (out.stem + ".html")
    src.write_text(markup, encoding="utf-8")
    subprocess.run([exe, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--export-tagged-pdf",
                    f"--user-data-dir={tmp / 'profile'}", f"--print-to-pdf={out}", src.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def pdf_pages(path: Path) -> int | None:
    if not path.exists():
        return None
    from pypdf import PdfReader
    return len(PdfReader(str(path)).pages)


# ------------------------------------------------------------------- writers

def write_data() -> None:
    DATA.mkdir(exist_ok=True)
    (DATA / "site.json").write_text(json.dumps(D.SITE, indent=2) + "\n", encoding="utf-8", newline="\n")
    tasks = [{"label": a, "url": b, "icon": c} for a, b, c in D.TOP_TASKS]
    (DATA / "top_tasks.json").write_text(json.dumps(tasks, indent=2) + "\n", encoding="utf-8", newline="\n")
    menu = [{"label": a, "url": b, "items": [{"label": x, "url": y} for x, y in items]} for a, b, items in D.MENU]
    (DATA / "menu.json").write_text(json.dumps(menu, indent=2) + "\n", encoding="utf-8", newline="\n")
    (DATA / "holidays.json").write_text(json.dumps(D.HOLIDAYS, indent=2) + "\n", encoding="utf-8", newline="\n")


def write_sections() -> None:
    sections = {
        "alerts": ("Alerts", "Alerts of the County.", {"render": "never", "list": "local"}),
        "staff": ("Staff directory", "The staff contacts of the County.", {"render": "never", "list": "local"}),
        "departments": ("Departments", "The departments and constitutional officers of the County.", None),
        "meetings": ("Agendas and minutes", "The meetings of the Board of Supervisors and the Planning Commission.", None),
        "documents": ("Document center", "Forms, plans, reports, ordinances and policies of the County.", None),
        "events": ("Events", "Events in QDT County.", None),
        "news": ("News and notices", "News, press releases and public notices of the County.", None),
        "jobs": ("Jobs", "Jobs with QDT County.", None),
    }
    for folder, (title, summary, build) in sections.items():
        fields = {"title": title, "summary": summary}
        if build:
            fields["build"] = build
        write(CONTENT / folder / "_index.md", fields)
    write(CONTENT / "_index.md", {"title": "QDT County, Virginia", "summary": D.SITE["notice"]})


def write_pages() -> None:
    for path, title, summary, body, weight in D.PAGES:
        write(CONTENT / path, {"title": title, "summary": summary, "weight": weight}, body)


def write_departments() -> None:
    for slug, title, kind, icon, head, ext, hours, summary, body, services in D.DEPARTMENTS:
        write(CONTENT / "departments" / slug / "index.md", {
            "title": title, "office_type": kind, "summary": summary, "icon": icon, "services": services,
            "phone": phone(ext), "email": email(slug), "address": "County Administration Building, 100 Courthouse Square",
            "hours": hours, "head": head}, body)


def write_staff() -> None:
    for slug, name, role, dept, district, ext in D.STAFF:
        local = slug.replace("-", ".")
        write(CONTENT / "staff" / f"{slug}.md", {
            "title": name, "role": role, "department": dept, "district": district or None,
            "phone": phone(ext), "email": email(local), "build": {"render": "never", "list": "local"}})


def write_meetings(make_pdf: bool, exe: str | None, tmp: Path | None) -> int:
    count = 0
    for m in meetings():
        folder = CONTENT / "meetings" / m["folder"]
        files = {}
        for kind, has, maker in (("agenda", m["has_agenda"], agenda_html), ("packet", m["has_packet"], packet_html),
                                 ("minutes", m["has_minutes"], minutes_html)):
            target = folder / f"{kind}.pdf"
            if has and make_pdf:
                print_pdf(maker(m), target, exe, tmp)
                count += 1
            files[kind] = f"{kind}.pdf" if has else ""
        d = m["date"]
        items = [("Public hearing: " + t) if k == "hearing" else t for k, t in m["items"]]
        summary = (f"Regular meeting of the {m['body']}." + (f" Main items: {'. '.join(items)}." if items else ""))
        write(folder / "index.md", {
            "title": f"{m['body']} regular meeting", "body": m["body"],
            "date": f"{d.isoformat()}T19:00:00{tz(d)}", "publishDate": SCHEDULE_ADOPTED,
            "location": m["location"], "summary": summary,
            "notice_posted": m["notice_posted"], "agenda_posted": m["agenda_posted"],
            "agenda": files["agenda"], "packet": files["packet"], "minutes": files["minutes"],
            "minutes_approved": m["minutes_approved"], "minutes_posted": m["minutes_posted"], "video": "",
            "items": items})
    return count


def write_documents(make_pdf: bool, exe: str | None, tmp: Path | None) -> int:
    count = 0
    for doc in D.DOCUMENTS:
        slug, title, kind, dept, date, summary = doc
        folder = CONTENT / "documents" / slug
        pdf = folder / f"{slug}.pdf"
        if make_pdf:
            print_pdf(document_html(doc), pdf, exe, tmp)
            count += 1
        write(folder / "index.md", {
            "title": title, "doc_type": kind, "department": dept, "date": date, "file": f"{slug}.pdf",
            "pages": pdf_pages(pdf), "summary": summary})
    return count


def write_events() -> None:
    for slug, title, start, end, loc, dept, cost, summary in D.EVENTS:
        write(CONTENT / "events" / f"{slug}.md", {
            "title": title, "date": start, "end": end, "publishDate": "2026-12-01", "location": loc,
            "department": dept, "cost": cost, "summary": summary}, summary)


def write_news() -> None:
    for slug, title, kind, date, dept, summary, body, expiry, publish in D.NEWS:
        write(CONTENT / "news" / f"{slug}.md", {
            "title": title, "news_type": kind, "date": date, "publishDate": publish or None, "expiryDate": expiry or None,
            "department": dept, "summary": summary}, body)


def write_jobs() -> None:
    for slug, title, dept, kind, pay, closes, summary, duties in D.JOBS:
        body = summary + "\n\nMain duties:\n\n" + "\n".join(f"- {x}" for x in duties) + (
            f"\n\nApply by {long_date(dt.date.fromisoformat(closes))}. The application form is at the County "
            "Administration office. This job is invented for the demonstration.")
        write(CONTENT / "jobs" / f"{slug}.md", {
            "title": title, "department": dept, "job_type": kind, "pay": pay, "closes": closes,
            "date": "2026-12-15", "expiryDate": f"{closes}T23:59:00{tz(dt.date.fromisoformat(closes))}",
            "summary": summary}, body)


def write_alerts() -> None:
    for slug, title, level, start, end, link in D.ALERTS:
        write(CONTENT / "alerts" / f"{slug}.md", {
            "title": title, "level": level, "link": link, "date": start, "publishDate": start, "expiryDate": end,
            "build": {"render": "never", "list": "local"}})


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pdf", action="store_true", help="also print the sample PDF files")
    args = ap.parse_args()
    exe = browser() if args.pdf else None
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t) if args.pdf else None
        write_data()
        write_sections()
        write_pages()
        write_departments()
        write_staff()
        n = write_meetings(args.pdf, exe, tmp)
        n += write_documents(args.pdf, exe, tmp)
        write_events()
        write_news()
        write_jobs()
        write_alerts()
    print(f"Wrote the content pack to {CONTENT} and {DATA}" + (f", with {n} PDF files" if args.pdf else ""))


if __name__ == "__main__":
    main()
