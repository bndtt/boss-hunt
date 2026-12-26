#!/bin/sh
# tools/lineup.sh <theme> [r g b]: assets/preview/<theme>_creatures.jpg, the five creatures and the boss once each, large. Blender only.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
t=$1; shift; d=$(mktemp -d)
nice -n 19 systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0 blender -b --factory-startup --python-exit-code 1 -P tools/lineup.py -- "$t" "$d" "$@" 2>&1 | grep -i "rror\|line "
magick montage "$d"/[0-5].png -tile 3x2 -geometry 640x+3+3 -quality 90 "assets/preview/${t}_creatures.jpg"; rm -rf "$d"
