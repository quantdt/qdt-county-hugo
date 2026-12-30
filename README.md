# QDT County website: Hugo version

A model website for a fictional rural county in Virginia. It shows the work of a county website contract: the design, the content, a content management system (CMS) for staff, accessibility, hosting and backups. This version uses Hugo, a static site generator, and Decap CMS, an open-source CMS.

> This is a demonstration site for a fictional county. It is not the website of a government. QDT County is not a real place. All the people, meetings, documents and numbers are invented.

## Live demo

<https://quantdt.github.io/qdt-county-hugo/>

The site is under construction. The first release is planned for January 2027.

## What it shows

- **Tasks first:** The home page shows the alerts, the top tasks, the next meetings and the latest news on the first screen. The design uses patterns from county websites that won national awards.
- **Page templates:** Departments, the Board of Supervisors, meetings with agendas and minutes, documents, events, jobs, news and a staff directory.
- **CMS for staff:** Decap CMS runs in the browser. Staff edit content in forms, and they cannot change the page layout. **Try the editor** opens the CMS with a test back end, so a visitor needs no account.
- **Staff can reverse their own errors:** An **Undo a change** page lists the latest changes, and restores an earlier version.
- **Search:** A static search index (Pagefind). The search runs in the browser, so it has no database. Each query must pass checks for attack patterns.
- **Virginia FOIA dates:** Each meeting shows the last date for its notice and for its minutes.
- **Standards:** Automatic accessibility checks (WCAG 2 AA, with axe and HTML_CodeSniffer) in each build, a software bill of materials (SBOM) and a secret scan. The documents use ASD-STE100 Simplified Technical English.

## Shared brand and content

This repository holds the brand of QDT County and the sample content:

- `brand/`: the design tokens, the asset list and the generated seal, logos, icons and images
- `content/`: the sample content, as Hugo content files, with the sample PDF files
- `data/`: the county settings, the top tasks, the menu and the holidays for the FOIA dates

`docs/content-model.md` gives the content types and their fields. `tools/make_assets.py` makes the brand assets, and `tools/make_content.py` makes the content pack. `tools/check_content.py` checks the content in each build, for example the FOIA dates of the meetings.

The WordPress version of the site ([qdt-county-wordpress](https://github.com/quantdt/qdt-county-wordpress)) uses the same files. Each version of the shared files has a Git tag, for example `shared-v1`.

## Data sources

None. All the content is invented for a fictional county.

## Stack

Hugo (extended), Decap CMS, Pagefind, Python (the asset script), GitHub Actions and GitHub Pages.

To run the site on your computer:

1. Install Hugo extended 0.161.1.
2. In the folder of the repository, run `hugo server`.
3. Open the address that Hugo shows.

## Updates

The workflow builds the site at each change and each night. The nightly build keeps the lists of the next meetings current.

## License

Apache 2.0. See `LICENSE` and `NOTICE`.
