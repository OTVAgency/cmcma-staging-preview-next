#!/usr/bin/env bash
# Build a launch-ready copy of the static site (no staging banners, indexable, live forms).
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${ROOT}/_launch-dist"
ALLOW_PLACEHOLDERS=0

for arg in "$@"; do
  case "$arg" in
    --allow-placeholders) ALLOW_PLACEHOLDERS=1 ;;
    -h|--help)
      echo "Usage: $0 [--allow-placeholders]"
      exit 0
      ;;
  esac
done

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
done < <(find "${ROOT}" -maxdepth 1 -type f \( -name '*.html' -o -name '*.css' -o -name '*.js' -o -name '*.txt' -o -name '*.php' \) -print0)

copy_item 'assets'
copy_item 'config'
copy_item 'inquiry.php'
copy_item 'robots.txt'

if [[ "${ALLOW_PLACEHOLDERS}" -eq 1 ]]; then
  python3 "${ROOT}/scripts/launch-postprocess.py" --out "${OUT}" --allow-placeholders
else
  python3 "${ROOT}/scripts/launch-postprocess.py" --out "${OUT}"
fi

echo "Launch build written to ${OUT}"