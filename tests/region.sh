#!/bin/sh
# sh tests/region.sh Heaven [closed|open|dump]
cd "$(dirname "$0")/.." || exit 1
id=$1; mode=${2:-open}
set -- "$id" "$mode"
for f in src/client/fx/*.luau src/client/fx/regions/*.luau src/shared/regions/*.luau src/shared/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
exec tools/bin/luau tests/region.luau -a "$@"
