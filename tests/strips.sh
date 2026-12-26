#!/bin/sh
# Pose numbers for tools/walkstrips.py: "sh tests/strips.sh all" or one species.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/../tools/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
ulimit -s 24576 # Linux allows arguments of a quarter of the stack in all: 2 MB by default, and since region 38 that is not enough
set -- "${1:-all}"
for f in src/client/fx/*.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/Config.luau src/shared/Rules.luau src/shared/Layout.luau src/shared/Tune.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
exec tools/bin/luau tests/strips.luau -a "$@"
