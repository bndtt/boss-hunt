#!/bin/sh
# sh tests/region.sh Heaven [closed|open|dump]
cd "$(dirname "$0")/.." || exit 1
ulimit -s 24576 # Linux allows arguments of a quarter of the stack in all: 2 MB by default, and since region 38 that is not enough
id=$1; mode=${2:-open}
set -- "$id" "$mode"
for f in src/client/fx/*.luau src/client/fx/regions/*.luau src/shared/regions/*.luau src/shared/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
exec tools/bin/luau tests/region.luau -a "$@"
