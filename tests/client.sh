#!/bin/sh
# Hands the real modules to tests/client.luau as arguments, a name and then the source: Luau has no file access.
cd "$(dirname "$0")/.." || exit 1
set --
for f in src/client/Main.client.luau src/client/Game/*.luau src/client/ui/*.luau src/shared/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
exec tools/bin/luau tests/client.luau -a "$@"
