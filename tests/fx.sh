#!/bin/sh
# The real modules for tests/fx.luau. sh tests/fx.sh tests/power.luau runs another test file the same way.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh "${1:-tests/fx.luau}" \
	src/client/fx/*.luau src/client/fx/strikes/*.luau src/client/fx/worldbosses/*.luau src/client/fx/regions/*.luau \
	src/shared/regions/*.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/Config.luau \
	src/shared/Rules.luau src/shared/Layout.luau src/shared/Tune.luau src/shared/SoundBank.luau \
	src/client/fx/meshes/*.luau
