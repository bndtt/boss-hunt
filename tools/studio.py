"""Talk to the Studio window that has a Boss Hunt place open (run Luau, start/stop Play, screenshots). No publishing, no input."""
import argparse, fcntl, json, os, pathlib, queue, re, subprocess, sys, threading, time, tomllib
CONFIG = pathlib.Path('/home/artemis/.codex-account-b/config.toml')
VERSIONS = pathlib.Path('/home/artemis/.var/app/org.vinegarhq.Vinegar/data/vinegar/versions')
LOGS = pathlib.Path('/home/artemis/.var/app/org.vinegarhq.Vinegar/data/vinegar/appdata/Roblox/logs')
ALLOWED = {'list_roblox_studios', 'get_studio_state', 'execute_luau', 'start_stop_play'}

def wait_for_studio(limit=540):
    """Two builders, one Studio window: whoever imports this module keeps the lock until its script ends (see tools/lock.sh)."""
    if os.environ.get('LOCK_STUDIO'): return
    git = subprocess.check_output(['git', 'rev-parse', '--path-format=absolute', '--git-common-dir'], text=True, cwd=pathlib.Path(__file__).parent)
    path = pathlib.Path(git.strip()).parent / '.tmp/locks/studio.lock'; path.parent.mkdir(parents=True, exist_ok=True)
    f = open(path, 'a+'); end = time.monotonic() + limit; told = False
    while True:
        try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB); break
        except BlockingIOError:
            if not told: told = True; print('waiting for the STUDIO lock:', path.read_text().strip(), file=sys.stderr)
            if time.monotonic() > end: raise SystemExit('Studio is still in use by the other builder')
            time.sleep(1)
    f.truncate(0); f.write(f'{pathlib.Path(__file__).parents[1].name}, {time.strftime("%H:%M:%S")}, {" ".join(sys.argv)[:80]}\n'); f.flush()
    return f
LOCK = wait_for_studio()

class Studio:
    def __enter__(self):
        c = tomllib.loads(CONFIG.read_text())['mcp_servers']['roblox_studio']
        # Studio updates itself into a new version folder, so the one written in the config goes stale.
        now = max(VERSIONS.glob('version-*/StudioMCP.exe'), key=lambda p: p.stat().st_mtime).parent.name
        self.p = subprocess.Popen([c['command'], *(re.sub(r'version-[0-9a-f]+', now, a) for a in c['args'])], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, text=True)
        self.q, self.n = queue.Queue(), 0
        def reader():
            for line in self.p.stdout:
                try: self.q.put(json.loads(line))
                except json.JSONDecodeError: pass
        threading.Thread(target=reader, daemon=True).start()
        self.rpc('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'bosshunt', 'version': '1'}})
        self.rpc('notifications/initialized', notify=True)
        rows = []
        for _ in range(60):
            rows = self.call('list_roblox_studios', {}, False).get('studios', [])
            if rows: break
            time.sleep(.5)
        if len(rows) != 1: raise SystemExit(f'expected one Studio, found {rows}')
        self.info = rows[0]; self.sid = rows[0]['id']
        if 'benchmark' in json.dumps(rows[0]).lower(): raise SystemExit('Studio has Benchmark Bonanza open; not touching it')
        return self
    def __exit__(self, *a):
        try: self.p.stdin.close(); self.p.wait(timeout=3)
        except Exception: self.p.kill()
    def rpc(self, method, params=None, notify=False):
        self.n += 1; i = self.n; o = {'jsonrpc': '2.0', 'method': method}
        if not notify: o['id'] = i
        if params is not None: o['params'] = params
        self.p.stdin.write(json.dumps(o) + '\n'); self.p.stdin.flush()
        if notify: return
        end = time.monotonic() + 65
        while time.monotonic() < end:
            try: r = self.q.get(timeout=max(.01, end - time.monotonic()))
            except queue.Empty: break
            if r.get('id') == i:
                if 'error' in r: raise RuntimeError(r['error'])
                return r.get('result', {})
        raise TimeoutError(method)
    def call(self, name, args=None, target=True):
        if name not in ALLOWED: raise ValueError(name)
        args = dict(args or {})
        if target: args['studio_id'] = self.sid
        r = self.rpc('tools/call', {'name': name, 'arguments': args})
        t = '\n'.join(c.get('text', '') for c in r.get('content', []) if c.get('type') == 'text')
        if r.get('isError'): raise RuntimeError(t)
        try: return json.loads(t)
        except json.JSONDecodeError: return t
    def lua(self, code, mode='Client'): return self.call('execute_luau', {'code': code, 'datamodel_type': mode})
    def play(self, on): return self.call('start_stop_play', {'is_start': on})

def window():
    for c in json.loads(subprocess.check_output(['hyprctl', 'clients', '-j'])):
        if c['title'].endswith('Roblox Studio') and c['class'] != 'kitty' and c['size'][0] > 600: return c
def trim(path):
    """On the virtual screen Studio leaves a black strip below its status bar or to its right; without them every script's crop fits again."""
    w, h = map(int, subprocess.check_output(['magick', 'identify', '-format', '%w %h', path]).split())
    rows = subprocess.check_output(['magick', path, '-colorspace', 'gray', '-resize', f'1x{h}!', '-depth', '8', 'gray:-'])
    low = max((y for y, v in enumerate(rows) if v > 2), default=h - 1) + 1
    cols = subprocess.check_output(['magick', path, '-colorspace', 'gray', '-resize', f'{w}x1!', '-depth', '8', 'gray:-'])
    right = max((x for x, v in enumerate(cols) if v > 2), default=w - 1) + 1
    if h - low > 4 or w - right > 4: subprocess.run(['magick', path, '-crop', f'{right}x{low}+0+0', '+repage', path], check=True)
def shot(path):
    if not any(m.get('dpmsStatus') and not m.get('disabled') for m in json.loads(subprocess.check_output(['hyprctl', 'monitors', '-j']))):
        raise SystemExit('no lit monitor: no screenshot')
    w = window()
    if not w: raise SystemExit('no Studio window')
    good = 0
    for _ in range(6):  # grim sometimes crashes on a window capture
        good += subprocess.run(['grim', '-T', str(w['stableId']), path], timeout=20).returncode == 0; time.sleep(.05)
        if good == 2: return trim(path)
    raise SystemExit('grim could not capture the Studio window')
def newest_log(): return max(LOGS.glob('*_Studio_*_last.log'), key=lambda p: p.stat().st_mtime)
def errors(since=0):
    t = newest_log().read_bytes()[since:].decode(errors='replace')
    return [l[-400:] for l in t.splitlines() if re.search(r'FLog::(CreatorWarning|CreatorError|Output)', l) and re.search(r'BossHunt|memory budget|Stack|Script', l) and 'CLI' not in l]

if __name__ == '__main__':
    a = argparse.ArgumentParser(); a.add_argument('do', choices=['info', 'lua', 'play', 'stop', 'shot', 'errors']); a.add_argument('arg', nargs='?'); a.add_argument('--mode', default='Client'); a = a.parse_args()
    if a.do == 'shot': shot(a.arg)
    elif a.do == 'errors': print('\n'.join(errors()[-40:]))
    else:
        with Studio() as s:
            if a.do == 'info': print(s.info, s.call('get_studio_state'))
            elif a.do == 'lua': print(s.lua(pathlib.Path(a.arg).read_text(), a.mode))
            else: print(s.play(a.do == 'play'))
