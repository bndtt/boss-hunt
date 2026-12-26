#!/bin/sh
# sh tests/fx.sh tests/power.luau runs another test file the same way.
# The standalone Luau has no file access, so the real modules are handed to tests/fx.luau as arguments: a name, then the
# source. Mesh data is replaced by one letter: only names and sizes matter here.
cd "$(dirname "$0")/.." || exit 1
ulimit -s 24576 # Linux allows arguments of a quarter of the stack in all: 2 MB by default, and since region 38 that is not enough
test=$1
set --
for f in src/client/fx/*.luau src/client/fx/strikes/*.luau src/client/fx/worldbosses/*.luau src/client/fx/regions/*.luau src/shared/regions/*.luau src/client/Game/Fx.luau src/client/Game/Safety.luau src/shared/Config.luau src/shared/Rules.luau src/shared/Layout.luau src/shared/Tune.luau src/shared/SoundBank.luau; do
	set -- "$@" "$(echo "$f" | sed 's|^src/||; s|\.luau$||; s|\.client$||')" "$(cat "$f")"
done
for f in src/client/fx/meshes/*.luau; do
	set -- "$@" "client/fx/meshes/$(basename "$f" .luau)" "$(sed -E 's|"[A-Za-z0-9+/=]{60,}"|"A"|g' "$f")"
done
exec tools/bin/luau "${test:-tests/fx.luau}" -a "$@"
