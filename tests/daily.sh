#!/bin/sh
# The real server scripts for tests/daily_server.luau.
cd "$(dirname "$0")/.." || exit 1
exec sh tests/with.sh tests/daily_server.luau \
	src/server/*.luau src/shared/Config.luau src/shared/Rules.luau src/shared/Attachments.luau src/shared/Daily.luau \
	src/shared/Layout.luau src/shared/DevSpecs.luau
