#!/bin/sh
# The Underwater Palace's own data and its water, in a fake Roblox.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/underwater.luau \
	src/client/fx/*.luau src/client/fx/regions/*.luau src/shared/regions/*.luau src/shared/*.luau \
	src/client/fx/meshes/Underwater*.luau
