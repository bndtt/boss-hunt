#!/bin/sh
# Ends with one line as soon as 5h usage is at 90% or the week at 98%, or the reading is 45 minutes old
while :; do o=$(python3 - "${CLAUDE_CONFIG_DIR:-$HOME/.claude}/usage-latest.json" <<'E'
import json,sys,time
d=json.load(open(sys.argv[1])); now=time.time()
f=d['five_pct'] if d['five_resets_at']>now else 0
w=d['week_pct'] if d['week_resets_at']>now else 0
t=lambda k: time.strftime('%F %H:%M',time.localtime(d[k]))
if f>=90 or w>=98: print(f"STOP: 5h {f}% resets {t('five_resets_at')}, week {w}% resets {t('week_resets_at')}")
elif now-d['written_at']>2700: print(f"STALE for 45 min: 5h {f}%, week {w}%")
E
); [ -n "$o" ] && echo "$o" && exit 0; sleep 60; done
