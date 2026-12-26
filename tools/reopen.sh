#!/bin/sh
# Rebuilds and reopens the Boss Hunt place in Studio. Refuses if the open Studio belongs to another project.
[ "$LOCK_STUDIO" ] || exec sh "$(dirname "$0")/lock.sh" STUDIO "$0" "$@"
cd "$(dirname "$0")/.." || exit 1
title=$(hyprctl clients -j | python3 -c "import json,sys; print(next((c['title'] for c in json.load(sys.stdin) if 'Roblox Studio' in c['title']),''))")
case "$title" in ""|*BossHunt*) ;; *) echo "Studio has something else open: $title"; exit 1;; esac
tools/build.sh || exit 1
id=$(flatpak ps --columns=instance,application | awk '$2=="org.vinegarhq.Vinegar"{print $1}')
[ -n "$id" ] && flatpak kill "$id" && sleep 4
setsid flatpak run --command=vinegar --file-forwarding org.vinegarhq.Vinegar @@u "$HOME/Documents/BossHunt/BossHunt.rbxl" @@ >/dev/null 2>&1 &
for i in $(seq 1 30); do sleep 3; timeout 40 python3 tools/studio.py info 2>/dev/null | grep -q "Mode: Edit" && echo ready && exit 0; done
echo "Studio did not open the place"; exit 1
