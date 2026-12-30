#!/usr/bin/env bash
# Installs the build tools: a fixed version of Hugo (extended), after a check
# of its SHA-256 checksum, and the Node.js packages of the site.
set -euo pipefail

HUGO_VERSION="0.161.1"
HUGO_SHA256="9b82cf3211b2321f189a005dd157e6f4bd5c65f2bf5e9eefd2f5e0803c12103c"
file="hugo_extended_${HUGO_VERSION}_linux-amd64.tar.gz"
dir="${RUNNER_TEMP:-/tmp}/hugo"

mkdir -p "$dir"
curl -fsSL -o "$dir/$file" "https://github.com/gohugoio/hugo/releases/download/v${HUGO_VERSION}/${file}"
echo "${HUGO_SHA256}  $dir/$file" | sha256sum -c -
tar -xzf "$dir/$file" -C "$dir" hugo
"$dir/hugo" version

# Later steps of the workflow find Hugo on the PATH.
if [ -n "${GITHUB_PATH:-}" ]; then
  echo "$dir" >> "$GITHUB_PATH"
fi

if [ -f package-lock.json ]; then
  npm ci --no-audit --no-fund
fi

# The content check (tools/check_content.py) reads the front matter with PyYAML.
python -m pip install --quiet -r requirements.txt
