# QDT County website: Hugo version

A model website for a fictional rural county in Virginia. It shows the work of a county website contract: the design, the content, a content management system (CMS) for staff, accessibility, hosting and backups. This version uses Hugo, a static site generator, and Decap CMS, an open-source CMS.

> This is a demonstration site for a fictional county. It is not the website of a government. QDT County is not a real place. All the people, meetings, documents and numbers are invented.

## Live demo

<https://quantdt.github.io/qdt-county-hugo/>

The site is under construction. The first release is planned for January 2027.

## What it shows

- **Familiar cards:** The home page keeps the patterns of a typical rural county site. It has a landscape image with a large search box, icon cards for the top tasks and date cards for the meetings and events. It also has a community bulletin and image cards for the main sections. The alerts, the top tasks and the next meetings are near the top. Staff change the cards and the text on the **Home page** screen of the editor.
- **Page templates:** Departments, the Board of Supervisors, meetings with agendas and minutes, documents, events, jobs, news and a staff directory.
- **CMS for staff:** Decap CMS runs in the browser. Staff edit content in forms, and they cannot change the page layout. **Try the editor** opens the CMS with a test back end, so a visitor needs no account.
- **Staff can reverse their own errors:** An **Undo a change** page lists the latest changes, and restores an earlier version.
- **Search:** A static search index (Pagefind). The search runs in the browser, so it has no database. Each query must pass checks for attack patterns.
- **Release checks:** The build stops on an error in the content, a broken link, a failed attack test or a heavy home page. After each release, a test of the live site can deploy the previous good build again.
- **Virginia FOIA dates:** Each meeting shows the last date for its notice and for its minutes.
- **Standards:** Automatic accessibility checks (WCAG 2 AA, with axe and HTML_CodeSniffer) in each build, a software bill of materials (SBOM) and a secret scan. The documents use ASD-STE100 Simplified Technical English.

## Shared brand and content

This repository holds the brand of QDT County and the sample content:

- `brand/`: the design tokens, the asset list and the generated seal, logos, icons and images
- `content/`: the sample content, as Hugo content files, with the sample PDF files
- `data/`: the county settings, the top tasks, the menu and the holidays for the FOIA dates
- `site-data/home.json`: the settings of the home page of this version (not shared)

`docs/content-model.md` gives the content types and their fields. `tools/make_assets.py` makes the brand assets, and `tools/make_content.py` makes the content pack. `tools/check_content.py` checks the content in each build, for example the FOIA dates of the meetings.

The WordPress version of the site ([qdt-county-wordpress](https://github.com/quantdt/qdt-county-wordpress)) uses the same files. Each version of the shared files has a Git tag, for example `shared-v1`.

## Data sources

None. All the content is invented for a fictional county.

## Stack

Hugo (extended), Decap CMS, Pagefind, Python (the asset, content and editor scripts), GitHub Actions and GitHub Pages.

| Folder | Contents |
| --- | --- |
| `layouts/` | The templates of Design B (Familiar cards) |
| `assets/` | The styles and the scripts, with the search guard |
| `static/admin/` | The Decap CMS editor and the **Undo a change** page |
| `site-content/` | Pages of the Hugo site only, for example the search page |
| `tools/` | The build, the release checks and the generators |
| `tests/` | Lists of attack entries and normal entries for the search guard |

To build the site on your computer:

1. Install Hugo extended 0.161.1, Node.js 24, Python 3.12 and Git. On Windows, use Git Bash.
2. Run `npm ci` and `python -m pip install -r requirements.txt`.
3. Run `bash tools/build.sh`. The site is in `_site`.
4. Serve the folder `_site` at the path `/qdt-county-hugo/`.

## Editor

**Try the editor** opens Decap CMS at `/admin/`. The demonstration uses a test back end, so a visitor needs no account, and the changes stay in the browser. Select **Login** to open the editor.

For a county, `python tools/make_cms.py --backend github --repo <owner/name> --auth <sign-in address>` makes the settings for the GitHub back end. Then each save is a commit with the name of the editor. The **Undo a change** page reads these commits and restores an earlier version of a file as a new commit.

## Release checks

`tools/build.sh` stops the build if a check fails. Then the live site keeps its last good version.

1. The content check: the FOIA dates of the meetings, the files, the references, and fictional telephone numbers and email addresses.
2. The search guard test with the lists in `tests/`.
3. The link check: each internal link and file of the built site.
4. The page weight of the home page: less than 300 KB, with all its images and fonts.
5. The accessibility check of the Pages workflow (WCAG 2 AA).

After each release, the **Release check** workflow tests the live site. If the test fails, the workflow deploys the previous good build again.

## Updates

The workflow builds the site at each change and each night. The nightly build keeps the lists of the next meetings current.

## License

Apache 2.0. See `LICENSE` and `NOTICE`.
