#!/bin/sh
# Hands the real server scripts to tests/daily_server.luau, as tests/fx.sh does: the standalone Luau has no file access.
cd "$(dirname "$0")/.." || exit 1
set --
for f in src/server/*.luau src/shared/Config.luau src/shared/Rules.luau src/shared/Attachments.luau src/shared/Daily.luau src/shared/Layout.luau src/shared/DevSpecs.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.server$||')" "$(cat "$f")"
done
exec tools/bin/luau tests/daily_server.luau -a "$@"
