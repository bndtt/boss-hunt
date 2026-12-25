#!/bin/sh
# Builds the playable place where Studio's sandbox can open it.
cd "$(dirname "$0")/.." && for f in $(find src -name '*.luau' -not -path '*/meshes/*'); do tools/bin/luau-compile --binary "$f" >/dev/null || exit 1; done && rojo build -o "$HOME/Documents/BossHunt/BossHunt.rbxl"
