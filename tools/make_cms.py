"""Make the generated files of the Decap CMS editor (static/admin/).

Usage: python tools/make_cms.py [--backend test-repo|github] [--repo owner/name]

- static/admin/config.yml: the collections and fields (docs/content-model.md)
- static/admin/repo-files.js: the content for the test back end, so that the
  demonstration editor shows the real QDT County content with no account
- static/admin/undo-history.json: the sample history of the Undo a change page

With --backend github, the editor signs in with GitHub and commits to the
county repository. The test back end keeps all changes in the browser.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
HOME = ROOT / "site-data" / "home.json"  # the settings of the home page (Hugo version only)
ADMIN = ROOT / "static" / "admin"

DEPT = {"label": "Department", "name": "department", "widget": "relation", "collection": "departments",
        "search_fields": ["title"], "value_field": "{{slug}}", "display_fields": ["title"], "required": False}
DATE = {"widget": "datetime", "format": "YYYY-MM-DD", "date_format": "YYYY-MM-DD", "time_format": False}
DATETIME = {"widget": "datetime", "format": "YYYY-MM-DDTHH:mm:ssZ"}
FOLDERS = ("alerts", "staff", "departments", "meetings", "documents", "events", "news", "jobs")
HIDDEN_LOCAL = {"label": "Build", "name": "build", "widget": "hidden", "default": {"render": "never", "list": "local"}}


def f(label, name, widget="string", **kw):
    d = {"label": label, "name": name, "widget": widget}
    d.update(kw)
    return d


def collections() -> list[dict]:
    phone = {"pattern": [r"^\(\d{3}\) 555-01\d\d$", "Use a fictional number: (434) 555-01xx"]}
    email = {"pattern": [r"^[a-z0-9.-]+@qdtcounty\.example$", "Use an address at qdtcounty.example"]}
    pages = []
    for p in sorted(CONTENT.rglob("*.md")):
        rel = p.relative_to(CONTENT)
        if rel.parts[0] in ("alerts", "staff", "departments", "meetings", "documents", "events", "news", "jobs"):
            continue
        fm = yaml.safe_load(p.read_text(encoding="utf-8").split("---")[1]) or {}
        name = rel.as_posix().replace("/", "-").replace(".md", "").replace("_index", "index")
        pages.append({"label": fm.get("title", name), "name": name, "file": f"content/{rel.as_posix()}", "fields": [
            f("Title", "title"), f("Summary", "summary", "text", required=False),
            f("Order in the menu", "weight", "number", required=False), f("Text", "body", "markdown")]})
    return [
        {"name": "alerts", "label": "Alerts", "label_singular": "Alert", "folder": "content/alerts", "create": True,
         "slug": "{{slug}}",
         "summary": "{{level}}: {{title}}", "fields": [
             f("Alert text", "title", "text", hint="One or two sentences."),
             f("Level", "level", "select", options=["info", "warning", "emergency"], default="info"),
             f("Link to more information", "link", required=False, hint="For example: /news/name-of-the-item/"),
             dict(DATETIME, label="Start", name="publishDate"), dict(DATETIME, label="End", name="expiryDate",
                                                                    hint="The alert leaves the site at this time."),
             dict(DATETIME, label="Date", name="date", widget="hidden"), HIDDEN_LOCAL]},
        {"name": "news", "label": "News and notices", "label_singular": "News item", "folder": "content/news",
         "create": True, "slug": "{{slug}}",
         "sortable_fields": ["date", "title"], "summary": "{{news_type}}: {{title}}", "fields": [
             f("Headline", "title"), f("Type", "news_type", "select", options=["news", "notice", "press release"]),
             dict(DATE, label="Date", name="date"),
             dict(DATETIME, label="Publication time (optional)", name="publishDate", required=False),
             dict(DATETIME, label="End date (for a public notice)", name="expiryDate", required=False), DEPT,
             f("Summary for the lists", "summary", "text"), f("Text", "body", "markdown")]},
        {"name": "meetings", "label": "Meetings", "label_singular": "Meeting", "folder": "content/meetings",
         "path": "{{slug}}/index", "create": True,
         "slug": "{{year}}-{{month}}-{{day}}-{{slug}}",
         "summary": "{{body}}, {{date}}", "fields": [
             f("Title", "title", default="Board of Supervisors regular meeting"),
             f("Public body", "body", "select", options=["Board of Supervisors", "Planning Commission"]),
             dict(DATETIME, label="Date and time", name="date"),
             dict(DATE, label="Shown on the site from", name="publishDate"),
             f("Location", "location"), f("Summary", "summary", "text"),
             dict(DATE, label="Date the notice was posted", name="notice_posted",
                  hint="Virginia FOIA: at least 3 working days before the meeting. The build checks this date."),
             dict(DATE, label="Date the agenda was posted", name="agenda_posted", required=False),
             f("Agenda (PDF)", "agenda", "file", required=False), f("Packet (PDF)", "packet", "file", required=False),
             f("Approved minutes (PDF)", "minutes", "file", required=False),
             dict(DATE, label="Date the minutes were approved", name="minutes_approved", required=False),
             dict(DATE, label="Date the minutes were posted", name="minutes_posted", required=False,
                  hint="Virginia FOIA: within 7 working days of the approval."),
             f("Video address", "video", required=False), f("Main items", "items", "list", required=False)]},
        {"name": "events", "label": "Events", "label_singular": "Event", "folder": "content/events", "create": True,
         "slug": "{{slug}}", "fields": [
             f("Name of the event", "title"), dict(DATETIME, label="Start", name="date"),
             dict(DATETIME, label="End", name="end"), dict(DATE, label="Shown on the site from", name="publishDate"),
             f("Place", "location"), DEPT, f("Cost", "cost", default="Free"), f("Summary", "summary", "text"),
             f("Text", "body", "markdown")]},
        {"name": "jobs", "label": "Jobs", "label_singular": "Job", "folder": "content/jobs", "create": True,
         "slug": "{{slug}}", "fields": [
             f("Job title", "title"), DEPT, f("Type", "job_type", "select", options=["Full time", "Part time"]),
             f("Pay", "pay"), dict(DATE, label="Last day to apply", name="closes"),
             dict(DATE, label="Date", name="date"),
             dict(DATETIME, label="End date on the site", name="expiryDate", hint="Usually the end of the last day to apply."),
             f("Summary", "summary", "text"), f("Text", "body", "markdown")]},
        {"name": "departments", "label": "Departments", "label_singular": "Department", "folder": "content/departments",
         "path": "{{slug}}/index", "create": True, "slug": "{{slug}}",
         "fields": [
             f("Name", "title"), f("Office type", "office_type", "select", options=["department", "constitutional officer"]),
             f("Summary", "summary", "text"), f("Icon", "icon", hint="The name of an icon in brand/icons, for example taxes."),
             f("Services", "services", "list"), dict(f("Telephone", "phone"), **phone), dict(f("Email", "email"), **email),
             f("Address", "address"), f("Hours", "hours"),
             f("Head (file name of the staff contact)", "head"), f("Text", "body", "markdown")]},
        {"name": "documents", "label": "Documents", "label_singular": "Document", "folder": "content/documents",
         "path": "{{slug}}/index", "create": True, "slug": "{{slug}}", "fields": [
             f("Title", "title"),
             f("Type", "doc_type", "select", options=["Budget", "Fee schedule", "Form", "Guide", "Map", "Ordinance", "Plan", "Policy", "Report"]),
             DEPT, dict(DATE, label="Date of the document", name="date"), f("File (PDF)", "file", "file"),
             f("Number of pages", "pages", "number", required=False), f("Summary", "summary", "text")]},
        {"name": "staff", "label": "Staff directory", "label_singular": "Staff contact", "folder": "content/staff",
         "create": True, "slug": "{{slug}}", "fields": [
             f("Name", "title"), f("Job title or office", "role"), DEPT,
             f("District (Board members only)", "district", required=False),
             dict(f("Telephone", "phone"), **phone), dict(f("Email", "email"), **email), HIDDEN_LOCAL]},
        {"name": "pages", "label": "Pages", "label_singular": "Page", "files": pages},
        {"name": "home", "label": "Home page", "files": [home_page()]},
    ]


def home_page() -> dict:
    """The Home page screen: the hero text, the cards and the boxes of the home page (site-data/home.json)."""
    link = f("Link", "url", hint="A page of the site, for example /residents/permits/")
    icon = f("Icon", "icon", hint="The name of an icon in brand/icons, for example taxes.")
    image = f("Image", "image", "image", hint="A wide image of 1600 x 600 pixels, in WebP format and less than 120 KB. The image is decorative.")
    groups = ["Residents", "Government", "Business", "Visit", "About"]
    return {"label": "Home page", "name": "home", "file": "site-data/home.json", "fields": [
        {"label": "Hero", "name": "hero", "widget": "object", "collapsed": False, "fields": [
            f("Small heading", "eyebrow"), f("Title", "title"), f("Text", "lead", "text"), image]},
        {"label": "Popular links (below the search box)", "name": "popular", "widget": "list", "max": 5, "label_singular": "popular link",
         "summary": "{{fields.label}}", "fields": [f("Label", "label"), link]},
        {"label": "Top task cards", "name": "cards", "widget": "list", "min": 4, "max": 12, "label_singular": "card",
         "summary": "{{fields.label}}", "fields": [f("Label", "label"), f("Text (one short line)", "text"), link, icon]},
        {"label": "Regular public meetings", "name": "regular_meetings", "widget": "list", "label_singular": "public body",
         "summary": "{{fields.name}}", "fields": [f("Public body", "name"), f("When", "when")]},
        {"label": "Featured item (blue box)", "name": "feature", "widget": "object", "fields": [
            f("Title", "title"), f("Text", "text", "text"), f("Button text", "link_label"), link, icon,
            dict(DATE, label="Show until (optional)", name="until", required=False,
                 hint="After this date, the box goes off the home page.")]},
        {"label": "Alert sign-up box (yellow box)", "name": "alert_box", "widget": "object", "fields": [
            f("Title", "title"), f("Text", "text", "text"), f("Button text", "link_label"), link]},
        {"label": "Community bulletin", "name": "bulletin", "widget": "list", "max": 9, "label_singular": "bulletin card",
         "summary": "{{fields.tag}}: {{fields.title}}", "fields": [
             f("Small heading", "tag"), f("Title", "title"), f("Text", "text", "text"), f("Link text", "link_label"), link]},
        {"label": "Explore cards", "name": "explore", "widget": "list", "max": 3, "label_singular": "explore card", "summary": "{{fields.menu}}", "fields": [
            f("Menu group", "menu", "select", options=groups, hint="The card shows the first six links of this menu group."),
            image, f("Text", "text", "text"), f("Text of the last link", "more")]},
        {"label": "About the County (green band)", "name": "about", "widget": "object", "fields": [
            f("Small heading", "eyebrow"), f("Title", "title"), f("Text", "text", "text"),
            {"label": "Numbers", "name": "stats", "widget": "list", "max": 4, "label_singular": "number", "summary": "{{fields.value}} {{fields.label}}",
             "fields": [f("Number", "value"), f("Label", "label")]}]},
    ]}


def tree_add(tree: dict, parts: list[str], text: str) -> None:
    for part in parts[:-1]:
        tree = tree.setdefault(part, {})
    tree[parts[-1]] = {"content": text}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--backend", default="qdt-test-repo", choices=["qdt-test-repo", "github"])
    ap.add_argument("--repo", default="", help="owner/name of the county repository (GitHub back end)")
    ap.add_argument("--auth", default="", help="the address of the sign-in function (GitHub back end)")
    args = ap.parse_args()
    backend = {"name": args.backend}
    if args.backend == "github":
        backend.update({"repo": args.repo, "branch": "main", "base_url": args.auth, "squash_merges": True})
    config = {
        "backend": backend,
        "publish_mode": "editorial_workflow",
        "site_url": "https://quantdt.github.io/qdt-county-hugo/",
        "display_url": "https://quantdt.github.io/qdt-county-hugo/",
        "logo_url": "../brand/logo/logo.svg",
        "logo": {"src": "../brand/logo/logo.svg", "show_in_header": True},
        "media_folder": "static/uploads",
        "public_folder": "/uploads",
        "locale": "en",
        "collections": collections(),
    }
    ADMIN.mkdir(parents=True, exist_ok=True)
    (ADMIN / "config.yml").write_text(
        "# Made by tools/make_cms.py. Do not edit. See docs/content-model.md.\n"
        + yaml.safe_dump(config, sort_keys=False, allow_unicode=True, width=120), encoding="utf-8", newline="\n")

    tree: dict = {}
    for p in sorted(CONTENT.rglob("*.md")):
        rel = p.relative_to(ROOT)
        if p.name == "_index.md" and rel.parts[1] in FOLDERS:
            continue  # a section page is not an entry of a folder collection
        tree_add(tree, list(rel.parts), p.read_text(encoding="utf-8"))
    tree_add(tree, ["site-data", "home.json"], HOME.read_text(encoding="utf-8"))
    # The test back end finds a folder collection by its full folder path, one key, for example "content/news".
    for folder in FOLDERS:
        tree[f"content/{folder}"] = tree.get("content", {}).get(folder, {})
    (ADMIN / "repo-files.js").write_text(
        "/* Made by tools/make_cms.py: the content for the test back end of Decap CMS. */\n"
        "window.repoFiles = " + json.dumps(tree, ensure_ascii=False) + ";\n", encoding="utf-8", newline="\n")

    (ADMIN / "undo-history.json").write_text(json.dumps(history(), indent=1, ensure_ascii=False) + "\n",
                                             encoding="utf-8", newline="\n")
    print(f"Wrote config.yml ({args.backend}), repo-files.js and undo-history.json in {ADMIN}")


def history() -> list[dict]:
    """A sample history for the demonstration: each change has the text before and after it."""
    def read(rel):
        return (CONTENT / rel).read_text(encoding="utf-8")
    alert = read("alerts/mill-creek-bridge.md")
    meeting = read("meetings/2027-01-21-board-of-supervisors/index.md")
    news = read("news/dog-licenses-2027.md")
    return [
        {"when": "2026-12-29T16:42:00-05:00", "who": "Demo department author", "file": "content/news/dog-licenses-2027.md",
         "title": "2027 dog licenses are on sale", "change": "Edited",
         "before": news.replace("$10", "$8"), "after": news},
        {"when": "2026-12-29T11:05:00-05:00", "who": "Avery Lindell", "file": "content/meetings/2027-01-21-board-of-supervisors/index.md",
         "title": "Board of Supervisors meeting, January 21, 2027", "change": "Edited",
         "before": meeting.replace("T19:00:00", "T18:00:00"), "after": meeting},
        {"when": "2026-12-28T15:20:00-05:00", "who": "Chris Vance", "file": "content/alerts/mill-creek-bridge.md",
         "title": "Mill Creek Road bridge work", "change": "Edited",
         "before": alert.replace("June 30, 2027", "March 31, 2027"), "after": alert},
        {"when": "2026-12-28T09:12:00-05:00", "who": "Demo department author", "file": "content/events/spring-cleanup-week.md",
         "title": "Spring cleanup week", "change": "Deleted",
         "before": read("events/spring-cleanup-week.md"), "after": ""},
    ]


if __name__ == "__main__":
    main()
