# Test report: QDT County website, Hugo version

- **Date:** December 30, 2026
- **Site:** <https://quantdt.github.io/qdt-county-hugo/>
- **Scope:** the live site on GitHub Pages, after the release of the home page with Design B, "Familiar cards". QDT County is a fictional county.

## Accessibility (WCAG 2 AA)

pa11y-ci 5.0.0 with two engines, axe and HTML_CodeSniffer, examined each page of the live site. It also examined the home page at widths of 320, 412, 768 and 1366 pixels, and the meetings page at a width of 320 pixels.

| Check | Result |
| --- | --- |
| Pages and screen sizes | 166 (161 pages, the home page at 4 widths and the meetings page at 320 pixels) |
| Errors | 0 |

The automatic checks help the manual review. They do not replace it. The editor (Decap CMS) is a third-party application. The checks examine its login screen only.

## Keyboard tests

| Test | Result |
| --- | --- |
| The first Tab goes to the skip link, and the link is visible | Pass |
| After the skip link, the next Tab goes into the main content | Pass |
| Each of the first 25 Tab stops of the home page shows a focus outline | Pass |
| Enter on the menu button opens the menu, and Tab goes into it | Pass |
| Escape closes the menu, and the focus goes back to the button | Pass |
| Type "trash" in the search box and press Enter: the search page shows results | Pass (5 results) |
| Arrow Down in the document filter shows one type of document | Pass |

## Speed on a slow 4G connection

The test used a phone screen (412 by 823 pixels) and a slow 4G connection (150 ms delay, 1.6 Mbit/s). The CPU was 4 times slower, and the cache was off. Each value is the median of 3 loads.

| Page | Largest Contentful Paint | Data | Requests |
| --- | --- | --- | --- |
| `/` | 1.7 s | 135 KB | 12 |
| `/meetings/` | 1.3 s | 94 KB | 11 |
| `/documents/` | 1.3 s | 95 KB | 11 |
| `/news/` | 1.4 s | 95 KB | 11 |

The target is less than 2.5 seconds. Each page meets it. The home page has a landscape image and serif titles, so it has more data than the first home page (70 KB). The images below the first screen load only when the visitor scrolls to them.

## Attack tests of the search

The test opened the search page of the live site with each entry in `tests/attack-entries.txt` (32 entries) and `tests/normal-entries.txt` (12 entries).

| Test | Result |
| --- | --- |
| The search refuses each attack entry, and the page shows a short message | 32 of 32 |
| No script runs from an entry (no dialog, no inline script, no event attribute) | Pass |
| The search accepts each normal entry | 12 of 12 (11 with results) |
| Content Security Policy violations during the tests | 0 |

## Other checks of the build

- Each build passes the content check and the search guard test.
- Each build passes the link check (0 broken links) and the page weight check. The check adds the sizes of all the images and fonts of the home page before compression: 264 KB, and the budget is 300 KB.
- No page links to the source code. The link check stops the build if a page links to a QDT repository.
- After the release, the **Release check** workflow tested the live site: 9 of 9 checks passed.

## How to run the tests again

```text
node tools/live_tests.js --site https://quantdt.github.io/qdt-county-hugo/ --kind <hugo|wordpress> --out live-report.json
```

The script is in the `qdt-county-hugo` repository. It needs Node.js and the path of Chrome or Edge in `CHROME_PATH`.
