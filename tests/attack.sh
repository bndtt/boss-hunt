#!/bin/sh
# The real server scripts for tests/attack.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/attack.luau \
	src/server/*.luau src/shared/Config.luau src/shared/Attachments.luau src/shared/Daily.luau src/shared/Rules.luau \
	src/shared/Layout.luau src/shared/DevSpecs.luau
