#!/bin/sh
# The real modules for tests/client.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/client.luau \
	src/client/Main.client.luau src/client/Game/*.luau src/client/ui/*.luau src/shared/*.luau
