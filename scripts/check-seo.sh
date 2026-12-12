#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
hugo_bin="${HUGO:-hugo}"
production="${1:-$tmp/production}"
if [ "$#" -eq 0 ]; then
  "$hugo_bin" --environment production --minify --destination "$production"
fi
"$hugo_bin" --environment development --minify --destination "$tmp/development"
"$hugo_bin" --environment production --baseURL https://preview.invalid/ --minify --destination "$tmp/preview"
python3 scripts/check_seo.py "$production" "$tmp/development" "$tmp/preview"
