#!/bin/sh
# tools/turn.sh take|give <name>, or who: whose turn it is to land, that is to change shared files and bring them into main.
# `take` waits up to nine minutes. Nobody can take the turn away from the other one.
d=$(dirname "$(git -C "$(dirname "$0")" rev-parse --path-format=absolute --git-common-dir)")/.tmp/locks
mkdir -p "$d"; f=$d/landing
owner() { cut -d' ' -f1 "$f" 2>/dev/null; }
case "$1 $2" in
"take "?*)
	t=$(mktemp "$d/.turn.XXXXXX"); trap 'rm -f "$t"' EXIT
	i=0
	while :; do
		echo "$2 since $(date '+%F %H:%M:%S')" > "$t"
		ln "$t" "$f" 2>/dev/null && echo "your turn, $2" && exit 0
		[ "$(owner)" = "$2" ] && echo "already your turn: $(cat "$f")" && exit 0
		[ $i -ge 108 ] && echo "not yet: $(cat "$f" 2>/dev/null)" && exit 1
		i=$((i + 1)); sleep 5
	done ;;
"give "?*)
	[ -f "$f" ] || { echo "nobody has the turn"; exit 0; }
	[ "$(owner)" = "$2" ] || { echo "not yours: $(cat "$f")"; exit 1; }
	rm "$f" && echo "given back" ;;
"who ") cat "$f" 2>/dev/null || echo "nobody" ;;
*) echo "tools/turn.sh take|give <name>, or who"; exit 2 ;;
esac
