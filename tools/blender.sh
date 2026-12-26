#!/bin/sh
# tools/blender.sh creatures_storm1.py [-- look back Name ...]: runs one file of assets/blender with little memory and low priority
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
f=$1; shift
nice -n 19 systemd-run --user --scope -q -p MemoryMax=6G -p MemorySwapMax=0 blender -b --factory-startup --python-exit-code 1 -P "assets/blender/$f" "$@" 2>&1 | grep -v 'Saved:\|^Fra\|^Time\|^Blender\|^$\|Read prefs\|quit' | tail -60
