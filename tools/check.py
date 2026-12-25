"""Runs tools/checks/<name>.luau in the running game and prints its report.   python3 tools/check.py forest_run [--fresh]
   --fresh restarts Play first, for checks that need a new session. Starts Play if it is off; leaves it running."""
import re, sys, time, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent)); import studio
name, fresh = sys.argv[1], '--fresh' in sys.argv
with studio.Studio() as s:
    editing = 'Edit' in str(s.info.get('mode'))
    if fresh and not editing: s.play(False); time.sleep(3); editing = True
    since = studio.newest_log().stat().st_size
    if editing: s.play(True); time.sleep(6)
    for _ in range(80):
        try:
            if s.lua('return tostring(workspace:GetAttribute("ShowState"))') in ('ready', 'done'): break
        except RuntimeError: pass
        time.sleep(1)
    code = (pathlib.Path(__file__).parent / 'checks' / f'{name}.luau').read_text()
    # "--use Name = file" runs the file on disk instead of the copy in Studio, so a check works before live sync
    root = pathlib.Path(__file__).parent.parent
    code = re.sub(r'^--use (\w+) = (\S+)$', lambda m: f'local {m[1]} = (function()\n{(root / m[2]).read_text().replace("--!strict", "")}\nend)()', code, flags=re.M)
    for a in sys.argv[2:]:
        if '=' in a: k, v = a.split('=', 1); code = code.replace(f'${k}', v)
    print(s.lua(code))
    noise = ('sabuiltin', "isn't defined", 'cloud_')
    errs = [l[-300:] for l in studio.errors(since) if not any(n in l for n in noise)]
    print('--- log'); print('\n'.join(errs[-25:]))
