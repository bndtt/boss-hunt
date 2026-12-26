#!/bin/sh
# tools/region_souls.sh <region number> <creature> <boss> out.jpg: both souls of a locked region while they open, at the
# highest rarity. Studio must be in Edit mode; the region is locked again afterwards. Two minutes.
[ "$LOCK_STUDIO" ] || exec sh "$(dirname "$0")/lock.sh" STUDIO "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
python3 tools/studio.py info 2>&1 | grep -q 'Mode: Edit' || { echo "Studio is not in Edit mode"; exit 1; }
sh tools/studio_open.sh "$1"
timeout 80 python3 tools/show.py .tmp/so1.png "open $2 7 1" 1.4 2.6 --keep 2>&1 | tail -1
timeout 70 python3 tools/show.py .tmp/so2.png "open $3 7 1" 1.4 2.6 2>&1 | tail -1
python3 tools/studio.py stop >/dev/null 2>&1; sleep 3; sh tools/studio_open.sh 5
# the first moment only gives the soul time to load; of each sheet the right half is kept, without the label below and the black bars
v=$(($(magick identify -format %h .tmp/so1.png) - 29))
magick .tmp/so1.png .tmp/so2.png -crop "898x$((v * 81 / 100))+912+$((4 + v * 94 / 1000))" +repage +append -resize 1800x -quality 88 "$4"
