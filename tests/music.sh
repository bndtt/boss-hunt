#!/bin/sh
cd "$(dirname "$0")/.." || exit 1
set --
for f in src/client/Game/Music.luau src/shared/Layout.luau src/shared/Tune.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||')" "$(cat "$f")"
done
exec tools/bin/luau tests/music.luau -a "$@"
