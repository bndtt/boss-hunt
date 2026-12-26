#!/bin/sh
# tools/region_moods.sh <region number> <view> out.png "mood" ...: opens a locked region in Studio, tries moods live on one view
# (written as in tools/region_mood.py) and locks it again. Studio must be in Edit mode. Two minutes.
[ "$LOCK_STUDIO" ] || exec sh "$(dirname "$0")/lock.sh" STUDIO "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
python3 tools/studio.py info 2>&1 | grep -q 'Mode: Edit' || { echo "Studio is not in Edit mode"; exit 1; }
n=$1; v=$2; o=$3; shift 3
sh tools/studio_open.sh "$n"
timeout 120 python3 tools/region_shots.py .tmp/_first.png "$n" "$v" 2>&1 | tail -1
timeout 170 python3 tools/region_mood.py "$o" "$n" "$v" "$@" 2>&1 | tail -1
python3 tools/studio.py stop >/dev/null 2>&1; sleep 3; sh tools/studio_open.sh 5
