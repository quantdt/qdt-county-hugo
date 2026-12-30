#!/usr/bin/env bash
# Builds the site into _site, with the release checks. If a check fails, the build
# stops, and the live site keeps its last good version.
set -euo pipefail

BASE_URL="${BASE_URL:-https://quantdt.github.io/qdt-county-hugo/}"
BASE_PATH="/qdt-county-hugo/"

# 1. Content: FOIA dates, files, references, fictional telephone numbers and emails.
python tools/check_content.py
# 2. The search guard, with the lists of attack entries and normal entries.
node tools/test_guard.js
# 3. The editor files (Decap CMS settings, the content for the test back end, the undo history).
python tools/make_cms.py
# 4. The site.
rm -rf _site
hugo --minify --baseURL "$BASE_URL" --destination _site
# 5. Each internal link and file of the built site.
MSYS_NO_PATHCONV=1 python tools/check_links.py --site _site --base "$BASE_PATH"
# 6. The static search index.
npx --no-install pagefind --site _site
# 7. The page weight of the home page (less than 300 KB, with all its images and fonts).
MSYS_NO_PATHCONV=1 python tools/check_weight.py --site _site --base "$BASE_PATH" --budget-kb 300
touch _site/.nojekyll
