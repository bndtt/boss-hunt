#!/bin/sh
# Hands the real server and the client modules that show other players to tests/together.luau, as tests/attack.sh does.
cd "$(dirname "$0")/.." || exit 1
set --
for f in src/server/*.luau src/shared/*.luau src/client/Game/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.server$||')" "$(cat "$f")"
done
exec tools/bin/luau tests/together.luau -a "$@"
