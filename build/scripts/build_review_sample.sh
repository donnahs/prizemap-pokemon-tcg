#!/usr/bin/env bash
# Generate a review sample only. Never overwrite an existing output.
set -euo pipefail
root=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/../.." && pwd)
source_pdf="$root/build/output/prize-map-starter-v1.pdf"
if [[ $# != 1 || "$1" != *.pdf ]]; then
  printf 'Usage: %s OUTPUT.pdf\n' "$0" >&2
  exit 2
fi
output=$(realpath -m -- "$1")
if [[ -e "$1" || -L "$1" || -e "$output" ]]; then
  printf 'Refusing to overwrite: %s\n' "$1" >&2
  exit 2
fi
for tool in qpdf pdftotext; do command -v "$tool" >/dev/null; done
[[ $(qpdf --show-npages "$source_pdf") == 26 ]]
# Fail if the source layout changes instead of silently sampling a wrong page.
for item in '4:QUICK LOG' '10:STANDARD LOG' '20:MISPLAY JOURNAL'; do
  page=${item%%:*}; label=${item#*:}
  text=$(pdftotext -f "$page" -l "$page" "$source_pdf" -)
  [[ "$text" == *"$label"* ]] || { printf 'Page %s missing %s\n' "$page" "$label" >&2; exit 1; }
done
stage=$(mktemp -d -- "$(dirname -- "$output")/.prize-map-sample.XXXXXX")
trap 'rm -f -- "$stage/sample.pdf"; rmdir -- "$stage"' EXIT
qpdf --deterministic-id --empty --pages "$source_pdf" 1,4,10,20 -- "$stage/sample.pdf"
qpdf --check "$stage/sample.pdf" >/dev/null
[[ $(qpdf --show-npages "$stage/sample.pdf") == 4 ]]
ln -T -- "$stage/sample.pdf" "$output"
