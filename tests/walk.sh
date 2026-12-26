#!/bin/sh
# As tests/fx.sh: hands the real modules to tests/walk.luau. "sh tests/walk.sh poses" also prints every creature's poses.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/../tools/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
ulimit -s 24576 # Linux allows arguments of a quarter of the stack in all: 2 MB by default, and since region 38 that is not enough
set -- "${1:-test}"
for f in src/client/fx/*.luau src/client/Game/Wander.luau src/client/Game/Data.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
exec tools/bin/luau tests/walk.luau -a "$@"
