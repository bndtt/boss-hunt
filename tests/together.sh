#!/bin/sh
# The real server and the client modules that show other players for tests/together.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/together.luau src/server/*.luau src/shared/*.luau src/client/Game/*.luau
