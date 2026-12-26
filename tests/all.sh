#!/bin/sh
# sh tests/all.sh [n]: every test, one line each; takes about three minutes. With a number: on a copy in .tmp/copy with that
# many regions open. Above 5 the tests that count on five regions, or on a weapon per region, fail until those exist.
[ "$LOCK_HEAVY" ] || exec sh "$(dirname "$0")/../tools/lock.sh" HEAVY "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
if [ -n "$1" ]; then
	rm -rf .tmp/copy && mkdir -p .tmp/copy && cp -r src tests tools docs .tmp/copy/ && cd .tmp/copy || exit 1
	sed -i "s/^local OPEN = [0-9]*/local OPEN = $1/" src/shared/Config.luau
fi
for t in run dev save world attachments daily combined new_regions; do printf '%s: ' "$t"; nice -n 19 tools/bin/luau "tests/$t.luau" 2>&1 | tail -1; done
for t in locked attack client daily fx layout music pad store together underwater walk; do printf '%s: ' "$t"; nice -n 19 sh "tests/$t.sh" 2>&1 | tail -1; done
