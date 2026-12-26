#!/bin/sh
# sh tests/with.sh tests/walk.luau src/client/fx/*.luau ... [-- words ...]: runs a test with source files in its hand.
# The standalone Luau has no file access, and Linux allows 128 KB for one argument and 2 MB for all of them. So the files go into
# one module, in a folder of this run's own, and the test takes them with require("./handed")(...): the words first, then name,
# source, name, source ... In a mesh file the data becomes one letter: only names and sizes matter to a test.
cd "$(dirname "$0")/.." || exit 1
test=$1; shift
mkdir -p .tmp
# left behind by a run that was killed
for d in .tmp/handed.*; do kill -0 "${d##*.}" 2>/dev/null || { rm -f "$d/sources.luau"; rmdir "$d"; } 2>/dev/null; done
dir=.tmp/handed.$$
trap 'rm -f "$dir/sources.luau"; rmdir "$dir"' EXIT
trap 'exit 130' INT TERM HUP
mkdir "$dir" || exit 1
{
	echo "return {"
	while [ $# -gt 0 ] && [ "$1" != -- ]; do
		[ -r "$1" ] || { echo "with.sh: no file $1" >&2; exit 1; }
		case $1 in
		src/client/fx/meshes/*) text=$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$1") ;;
		*) text=$(cat "$1") ;;
		esac
		name=${1#src/} name=${name%.luau} name=${name%.client} name=${name%.server}
		printf '"%s", [=========[\n%s]=========],\n' "$name" "$text"
		shift
	done
	echo "}"
} > "$dir/sources.luau"
[ $# = 0 ] || shift
tools/bin/luau "$test" -a "../$dir/sources" "$@"
