#!/bin/sh
# For the main chat while builders work: usage, whose turn it is, last commits and newest files of both, screens.
cd "$(dirname "$(git -C "$(dirname "$0")" rev-parse --path-format=absolute --git-common-dir)")/.tmp/wt" || exit 1
date '+%F %H:%M:%S'; cat "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/usage-latest.json"; echo
for w in worlds worlds2; do
	[ -d $w ] || continue
	[ "$first" ] || { first=1; echo "turn: $(sh $w/tools/turn.sh who)"; git -C $w log --oneline -1 main; }
	echo "== $w"; git -C $w log -2 --format='%h %ar %s'
	find $w -path '*/.git/*' -prune -o -type f -mmin -60 -printf '%TH:%TM %p\n' | sort | tail -2
done
pgrep -af 'blender -b|bin/luau' | cut -c1-120 | head -4
screens() { hyprctl monitors -j | python3 -c "import json,sys; print([(m['name'],m['dpmsStatus']) for m in json.load(sys.stdin)])"; }
screens
# Only the virtual Remote screen, never a desk monitor: it falls asleep after a while, and Studio photos need it lit
case "$(screens)" in *"'HEADLESS-IPAD', False"*) hyprctl dispatch 'hl.dsp.dpms({ action = "enable", monitor = "HEADLESS-IPAD" })' >/dev/null && echo "Remote screen was asleep: woken" ;; esac
