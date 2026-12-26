#!/bin/sh
# Draws one finishing scene as a sheet of pictures, without Studio:
#   sh tools/storyboard.sh <weapon> <creature> <full|short|windup> [first] [every] [out.png]
cd "$(dirname "$0")/.." || exit 1
out=${6:-.tmp/$1-$2-$3.png}
mkdir -p "$(dirname "$out")"
log=$(mktemp)
trap 'rm -f "$log"' EXIT
nice -n 19 sh tests/with.sh tests/storyboard.luau \
	src/client/fx/*.luau src/client/fx/strikes/*.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/Config.luau \
	src/shared/Rules.luau src/shared/Layout.luau src/shared/Tune.luau src/client/fx/meshes/*.luau \
	-- "$1" "$2" "$3" "${4:-0.1}" "${5:-0.3}" >"$log" || { grep -v '^part' "$log" | head -30; exit 1; }
grep '^error' "$log" | head -5
nice -n 19 python3 tools/storyboard.py "$log" "$out"
