#!/bin/sh
# Photographs the world without Studio: tools/world_view.sh <out.png> "x y z  x y z" [lens] [farm gold per plot, e.g. 0,60,900]
# The first point is the eye, the second is looked at; more views after a ";" become out2.png, out3.png. Light and materials only resemble Roblox.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
out=$1 view=$2 lens=${3:-22} farms=${4:-0,60,900,1200,20,300,2000,0}
set --
for f in src/client/fx/*.luau src/shared/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*Scenery*.luau src/client/fx/meshes/Landmarks*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
mkdir -p .tmp
tools/bin/luau tools/world_dump.luau -a "$farms" "$@" > .tmp/world.txt || exit 1
grep -A8 ERROR .tmp/world.txt
exec blender -b --factory-startup --python-exit-code 1 -P assets/blender/world_view.py -- .tmp/world.txt "$out" "$view" "$lens"
