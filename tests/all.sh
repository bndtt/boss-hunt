#!/bin/sh
# sh tests/all.sh [n]: every test, one line each, about three minutes; exit code 1 if one of them fails. With a number: on a copy
# in .tmp/copy with that many regions open. Above 5 the tests that count on five regions, or on a weapon per region, fail until
# those exist.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/../tools/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
if [ -n "$1" ]; then
	rm -rf .tmp/copy && mkdir -p .tmp/copy && cp -r src tests tools docs .tmp/copy/ && cd .tmp/copy || exit 1
	sed -i "s/^local OPEN = [0-9]*/local OPEN = $1/" src/shared/Config.luau
fi
bad=0
line() {
	name=$1; shift
	out=$(nice -n 19 "$@" 2>&1) || bad=1
	printf '%s: %s\n' "$name" "$(printf '%s\n' "$out" | tail -1)"
}
for t in run dev save world attachments daily combined new_regions; do line $t tools/bin/luau "tests/$t.luau"; done
for t in locked attack client daily fx layout meshpack music pad store together underwater walk; do line $t sh "tests/$t.sh"; done
exit $bad
