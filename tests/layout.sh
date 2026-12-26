#!/bin/sh
# The real modules for tests/layout.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/layout.luau src/client/ui/*.luau src/shared/*.luau
