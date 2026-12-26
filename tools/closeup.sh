#!/bin/sh
# tools/closeup.sh out.png creatures_savanna2.py GrandMaestro "0 30 -60 0 28 -16" ...: one creature from any side, large (camera x y z, looking at x y z)
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
o=$1; shift
nice -n 19 systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0 blender -b --factory-startup --python-exit-code 1 -P tools/closeup.py -- "$PWD/.tmp/close" "$@" 2>&1 | grep -i "rror\|line "
magick montage $(ls .tmp/close_*.png) -tile 2x -geometry +3+3 "$o"; rm -f .tmp/close_*.png
