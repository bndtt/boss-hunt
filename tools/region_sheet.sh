#!/bin/sh
# tools/region_sheet.sh <theme> x.png y.png [bar]: assets/preview/studio_<theme>.jpg (eight photos: gate, five steps, boss twice) and
# studio_<theme>_boss.jpg. x.png = all views of region_studio.sh, y.png = its views "arena,gate,step1,herd".
# bar = rows to cut off the top of every photo: 52 while Studio shows its device bar above the game, otherwise 0.
cd "$(dirname "$0")/.." || exit 1
t=$1; d=$(mktemp -d); b=${4:-0}
magick "$2" -crop 2x4@ +repage "$d/x%d.png"; magick "$3" -crop 2x2@ +repage "$d/y%d.png"
for f in "$d"/*.png; do magick "$f" -gravity North -chop "0x$b" "$f"; done
magick montage "$d"/y1.png "$d"/y3.png "$d"/x[2-7].png -tile 2x -geometry 750x+3+3 -quality 90 "assets/preview/studio_$t.jpg"
magick "$d/x7.png" -quality 90 "assets/preview/studio_${t}_boss.jpg"; rm -rf "$d"
