#!/bin/sh
# tools/try.sh creatures_kaiju1.py Name ...: four large pictures of each creature (front, head, at an angle, side) in .tmp/t_<Name>.jpg
cd "$(dirname "$0")/.." || exit 1
f=$1; shift
sh tools/blender.sh "$f" -- try "$@"
for n in "$@"; do magick montage .tmp/look_${n}_[fhqs].png -tile 2x2 -geometry 760x760+3+3 -quality 88 ".tmp/t_$n.jpg"; done
