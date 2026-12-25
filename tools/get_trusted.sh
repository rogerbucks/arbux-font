#!/bin/sh
# Published fonts that are not system packages, for checking only (docs/overseas-scripts.md). They go to build/trusted/, which is never committed.
# Usage: tools/get_trusted.sh font script [font script ...], as in: tools/get_trusted.sh anek-odia oriya baloo-bhaina-2 oriya
set -e
out="$(cd "$(dirname "$0")/.." && pwd)/build/trusted"; mkdir -p "$out"
while [ $# -gt 1 ]; do
  tmp=$(mktemp -d); (cd "$tmp" && npm pack --silent "@fontsource/$1" >/dev/null && tar xzf ./*.tgz)
  python3 -c "import sys; from fontTools.ttLib import TTFont; f = TTFont(sys.argv[1]); f.flavor = None; f.save(sys.argv[2])" "$tmp/package/files/$1-$2-400-normal.woff2" "$out/$1.ttf"
  rm -r "$tmp"; echo "$out/$1.ttf"; shift 2
done
