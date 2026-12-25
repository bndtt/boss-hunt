#!/bin/sh
# Draws one finishing scene as a sheet of pictures, without Studio:
#   sh tools/storyboard.sh <weapon> <creature> <full|short|windup> [first] [every] [out.png]
cd "$(dirname "$0")/.." || exit 1
out=${6:-.tmp/$1-$2-$3.png}
mkdir -p "$(dirname "$out")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
set -- "$1" "$2" "$3" "${4:-0.1}" "${5:-0.3}"
for f in src/client/fx/*.luau src/client/fx/strikes/*.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/Config.luau src/shared/Rules.luau src/shared/Layout.luau src/shared/Tune.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
nice -n 19 tools/bin/luau tests/storyboard.luau -a "$@" >"$log" || { cat "$log" | grep -v '^part' | head -30; exit 1; }
grep '^error' "$log" | head -5
nice -n 19 python3 tools/storyboard.py "$log" "$out"
