#!/bin/sh
# The Underwater Palace's own data and its water, in a fake Roblox. How sources are handed over: see fx.sh.
cd "$(dirname "$0")/.." || exit 1
set --
for f in src/client/fx/*.luau src/client/fx/regions/*.luau src/shared/regions/*.luau src/shared/*.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/Underwater*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
exec tools/bin/luau tests/underwater.luau -a "$@"
