#!/bin/sh
# The real modules for tests/music.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/music.luau src/client/Game/Music.luau src/shared/*.luau
