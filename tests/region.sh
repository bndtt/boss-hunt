#!/bin/sh
# sh tests/region.sh Heaven [closed|open|dump]
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/region.luau \
	src/client/fx/*.luau src/client/fx/regions/*.luau src/shared/regions/*.luau src/shared/*.luau \
	src/client/fx/meshes/*.luau -- "$1" "${2:-open}"
