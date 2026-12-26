#!/bin/sh
# sh tests/locked.sh: which models server/Locked keeps from the players, with today's open regions
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/locked.luau \
	src/client/fx/Palette.luau src/client/fx/regions/*.luau src/server/Locked.server.luau src/shared/Config.luau -- "$(ls src/client/fx/meshes)"
