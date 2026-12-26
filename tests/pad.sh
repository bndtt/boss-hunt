#!/bin/sh
# The real modules for tests/pad.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/pad.luau \
	src/client/ui/*.luau src/client/Game/StrikeControl.luau src/client/Game/Flow.luau src/client/Game/Travel.luau \
	src/shared/*.luau
