#!/bin/sh
# sh tests/meshpack.sh [all]: the game's own code unpacks real models to exactly the bytes they had. Without "all" the largest and
# the smallest meshes; with it every mesh there is, a quarter of a minute.
cd "$(dirname "$0")/.." || exit 1
exec python3 tests/meshpack.py "$@"
