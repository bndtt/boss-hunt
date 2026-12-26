#!/bin/sh
# Pose numbers for tools/walkstrips.py: "sh tests/strips.sh all" or one species.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/../tools/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/strips.luau \
	src/client/fx/*.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/Config.luau \
	src/shared/Rules.luau src/shared/Layout.luau src/shared/Tune.luau src/client/fx/meshes/*.luau -- "${1:-all}"
