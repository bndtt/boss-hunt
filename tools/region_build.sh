#!/bin/sh
# tools/region_build.sh <Region> <file tag> [night]: exports scenery_<tag>.py, checks it open and closed, and draws eight
# pictures of the whole region without Studio: .tmp/<tag>.png
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
mkdir -p .tmp
B="nice -n 19 systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0 blender -b --factory-startup --python-exit-code 1 -P"
$B "assets/blender/scenery_$2.py" 2>&1 | grep -i "rror\|file(s)\|line "
sh tests/region.sh "$1" open && sh tests/region.sh "$1" closed || exit 1
sh tests/region.sh "$1" dump > ".tmp/$2.txt"
$B assets/blender/region_view.py -- ".tmp/$2.txt" "$2" "$3" 2>&1 | grep "triangles\|rror"
P=assets/preview/$2
magick montage "${P}_step1.png" "${P}_step2.png" "${P}_step3.png" "${P}_step4.png" "${P}_step5.png" "${P}_gate.png" "${P}_arena.png" "${P}_over.png" -tile 2x -geometry 990x+4+4 ".tmp/$2.png"
