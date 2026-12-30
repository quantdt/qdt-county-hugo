#!/usr/bin/env bash
# Builds the site into _site. The templates use relative links, so the
# accessibility check can serve the site on the runner at the base path.
set -euo pipefail

BASE_URL="${BASE_URL:-https://quantdt.github.io/qdt-county-hugo/}"

# Stop the build if the content has an error, so the live site keeps its last good version.
python tools/check_content.py
hugo --minify --baseURL "$BASE_URL" --destination _site

# The static search index (Pagefind), after the site has pages to index.
if [ -f package-lock.json ] && [ -d node_modules/pagefind ]; then
  npx --no-install pagefind --site _site
fi
