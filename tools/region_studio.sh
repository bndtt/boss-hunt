#!/bin/sh
# tools/region_studio.sh <region number> out.png [views]: opens a locked region in Studio, photographs it and locks it again.
# Only when Studio is in Edit mode: it never touches a game Artemis started.
[ "$LOCK_STUDIO" ] || exec sh "$(dirname "$0")/lock.sh" STUDIO "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
python3 tools/studio.py info 2>&1 | grep -q 'Mode: Edit' || { echo "Studio is not in Edit mode"; exit 1; }
sh tools/studio_open.sh "$1" && timeout 560 python3 tools/region_shots.py "$2" "$1" "${3:-gate,step1,step2,step3,step4,step5,boss,side}" 2>&1 | tail -12
python3 tools/studio.py stop >/dev/null 2>&1; sleep 3; sh tools/studio_open.sh 5
