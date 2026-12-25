#!/bin/sh
# tools/sheet.sh out.png Name ...: one sheet with the front and back pictures of these creatures
o=$(realpath -m "$1"); shift; cd "$(dirname "$0")/../assets/preview" || exit 1
L=""; for n in "$@"; do L="$L $n.png"; [ -f "${n}_back.png" ] && L="$L ${n}_back.png"; done
magick montage $L -tile 2x -geometry 700x+3+3 "$o"
