#!/bin/sh
# One heavy job and one user of Studio at a time, over all worktrees. The scripts call this themselves in their first line:
#   [ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/lock.sh" HEAVY "$0" "$@"
# The variable tells scripts started from inside that the lock is already theirs. studio.py does the same in Python.
k=$1; shift
d=$(dirname "$(git -C "$(dirname "$0")" rev-parse --path-format=absolute --git-common-dir)")/.tmp/locks
mkdir -p "$d"; f=$d/$(echo "$k" | tr A-Z a-z).lock
flock -n "$f" true || echo "waiting for the $k lock: $(cat "$f")" >&2
export "LOCK_$k=1"
# -o: programs that stay open afterwards (Studio) must not keep the lock
exec flock -o -w 540 -E 75 "$f" sh -c 'echo "$(basename "$(git rev-parse --show-toplevel)"), $(date +%H:%M:%S), $2" > "$1"; shift; exec sh "$@"' lock "$f" "$@"
