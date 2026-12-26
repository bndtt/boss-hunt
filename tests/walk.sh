#!/bin/sh
# As tests/fx.sh, for tests/walk.luau. "sh tests/walk.sh poses" also prints every creature's poses.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/../tools/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/walk.luau \
	src/client/fx/*.luau src/client/Game/Wander.luau src/client/Game/Data.luau src/client/Game/Fx.luau \
	src/client/Game/Safety.luau src/shared/*.luau src/client/fx/meshes/*.luau -- "${1:-test}"
