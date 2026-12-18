#!/usr/bin/env sh
# Assemble the single-page site from the section files in src/.
# Sections are concatenated in file-name order (byte order), so the numeric
# prefixes decide where each section appears on the page.
set -eu
cd "$(dirname "$0")/.."
mkdir -p public
LC_ALL=C ls src/*.html | xargs cat > public/index.html
echo "Built public/index.html ($(wc -c < public/index.html) bytes)"
