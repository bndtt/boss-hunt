#!/bin/sh
# sh tests/locked.sh: which models server/Locked keeps from the players, with today's open regions
cd "$(dirname "$0")/.." || exit 1
set --
for f in src/client/fx/Palette.luau src/client/fx/regions/*.luau src/server/Locked.server.luau src/shared/Config.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.server$||')" "$(cat "$f")"
done
exec tools/bin/luau tests/locked.luau -a "$(ls src/client/fx/meshes)" "$@"
