#!/usr/bin/env bash
# Build a launch-ready copy of the static site (no staging banners, indexable, live forms).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${ROOT}/_launch-dist"

rm -rf "${OUT}"
mkdir -p "${OUT}"

copy_item() {
  local rel="$1"
  if [[ -e "${ROOT}/${rel}" ]]; then
    mkdir -p "${OUT}/$(dirname "${rel}")"
    cp -a "${ROOT}/${rel}" "${OUT}/${rel}"
  fi
}

while IFS= read -r -d '' f; do
  rel="${f#"${ROOT}/"}"
  copy_item "${rel}"
done < <(find "${ROOT}" -maxdepth 1 -type f \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.txt' -o -name '*.php' -o -name 'inquiry.php' \) -print0)

copy_item 'assets'
copy_item 'config'
copy_item 'inquiry.php'
copy_item 'robots.txt'

python3 - "${OUT}" <<'PY'
import re
import sys
from pathlib import Path

out = Path(sys.argv[1])

staging_banner = re.compile(
    r'<div class="staging-banner"[^>]*>.*?</div>\s*',
    re.DOTALL,
)
draft_banner = re.compile(
    r'<p class="draft-banner"[^>]*>.*?</p>\s*',
    re.DOTALL,
)
preview_note = re.compile(
    r'<p class="form-preview-note"[^>]*>.*?</p>\s*',
    re.DOTALL,
)
noindex = re.compile(
    r'<meta content="noindex,nofollow,noarchive" name="robots"/>\s*',
    re.IGNORECASE,
)

for html in out.glob('*.html'):
    text = html.read_text(encoding='utf-8')
    text = staging_banner.sub('', text)
    text = draft_banner.sub('', text)
    text = preview_note.sub('', text)
    text = noindex.sub('', text)
    html.write_text(text, encoding='utf-8')

(out / 'robots.txt').write_text(
    'User-agent: *\nAllow: /\n',
    encoding='utf-8',
)
PY

echo "Launch build written to ${OUT}"