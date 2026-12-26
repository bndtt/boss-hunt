#!/bin/sh
# tools/studio_open.sh <n>: how many regions the place in Studio has, to look at closed ones. Edit mode only; changes no
# file. Put it back with 5 when done.
[ "$LOCK_STUDIO" ] || exec sh "$(dirname "$0")/lock.sh" STUDIO "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
f=$(mktemp --suffix=.luau)
cat > "$f" <<L
local config = game.ReplicatedStorage.BossHunt.Shared.Config
config.Source = config.Source:gsub("local OPEN = %d+", "local OPEN = $1")
return config.Source:match("local OPEN = %d+")
L
python3 tools/studio.py --mode Edit lua "$f" | tail -1
rm -f "$f"
