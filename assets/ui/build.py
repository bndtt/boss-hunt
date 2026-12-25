"""Draws the palace-style interface art and packs it into src/client/ui/art/*.luau, so nothing is uploaded.
   python3 assets/ui/build.py      (after assets/blender/icons.py if an icon changed)      Contact sheet: assets/preview/ui.png"""
import base64, pathlib, subprocess, tempfile
HERE = pathlib.Path(__file__).resolve().parent; ROOT = HERE.parents[1]; OUT = ROOT / 'src/client/ui/art'; TMP = pathlib.Path(tempfile.mkdtemp())
SCALE = 2  # pixels drawn per design pixel

# ---- frames, stretched as nine slices: w x h, a ledge under them, corner = how much of each side never stretches
W, H, LEDGE, CORNER = 72, 72, 5, 24
def frame(top, mid, low, dark, glow, trim='#ffd76a', gold=('#ffeaa0', '#e39a24', '#9c5410', '#ffd35c')):
    g = ''.join(f'<stop offset="{o}" stop-color="{c}"/>' for o, c in zip((0, .45, .62, 1), gold))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H + LEDGE}"><defs>
<linearGradient id="g" x2="0" y2="1">{g}</linearGradient><linearGradient id="b" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset=".55" stop-color="{mid}"/><stop offset="1" stop-color="{low}"/></linearGradient>
<linearGradient id="s" x2="0" y2="1"><stop offset="0" stop-color="{glow}" stop-opacity=".42"/><stop offset="1" stop-color="{glow}" stop-opacity="0"/></linearGradient></defs>
<rect y="{LEDGE}" width="{W}" height="{H}" rx="14" fill="#1c0716"/><rect width="{W}" height="{H}" rx="14" fill="url(#g)"/>
<rect x="3" y="3" width="{W - 6}" height="{H - 6}" rx="11" fill="{dark}"/><rect x="5" y="5" width="{W - 10}" height="{H - 10}" rx="9.5" fill="url(#b)"/>
<rect x="5" y="5" width="{W - 10}" height="17" rx="9.5" fill="url(#s)"/><rect x="5.8" y="5.8" width="{W - 11.6}" height="{H - 11.6}" rx="8.8" fill="none" stroke="{trim}" stroke-opacity=".55" stroke-width="1.5"/></svg>'''
SVG = {
    'red': frame('#8c1c38', '#5a1230', '#2c0a24', '#24081c', '#ff7a7a', '#d9962c'),
    'jade': frame('#18a083', '#0c6a62', '#07383d', '#04282b', '#9fffe0'),
    'gold': frame('#ffb52e', '#df7f1e', '#93400f', '#5a2408', '#fff3b8', '#ffe9a0'),
    'night': frame('#3a3f8c', '#292a66', '#171640', '#0d0c2a', '#9fb0ff'),
    # the same frame without colour, tinted in the game
    'dim': frame('#4a4560', '#353148', '#211e30', '#14121e', '#c8c4e0', '#a49cc0', ('#c9c3dc', '#8d86a8', '#5c5676', '#a8a1c0')),
    'well': '''<svg xmlns="http://www.w3.org/2000/svg" width="36" height="36"><rect width="36" height="36" rx="10" fill="#e6a93c"/><rect x="2" y="2" width="32" height="32" rx="8" fill="#1c0717"/></svg>''',
    'fret': '''<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20"><path d="M1.5 19V1.5H19M6 14V6h8v5h-3.5" fill="none" stroke="#ffd76a" stroke-width="2.4"/></svg>''',
    'tassel': '''<svg xmlns="http://www.w3.org/2000/svg" width="16" height="34"><path d="M8 0V10" stroke="#ffd35c" stroke-width="3"/><path d="M4 16h8l2 17-3-2-3 3-3-3-3 2z" fill="#ff4a45" stroke="#24081c" stroke-width="1.5"/><circle cx="8" cy="11.5" r="4.5" fill="#28d8a8" stroke="#24081c" stroke-width="1.5"/></svg>''',
    'roof': '''<svg xmlns="http://www.w3.org/2000/svg" width="400" height="53" viewBox="0 0 400 53"><defs><linearGradient id="r" x2="0" y2="1"><stop offset="0" stop-color="#8b97ff"/><stop offset=".55" stop-color="#4a55b8"/><stop offset="1" stop-color="#262c6e"/></linearGradient></defs>
<path d="M3 25C30 47 70 37 104 13L122 6H278L296 13C330 37 370 47 397 25C394 47 380 52 362 52H38C20 52 6 47 3 25Z" fill="#0b0a26"/><path d="M3 22C30 44 70 34 104 10L122 3H278L296 10C330 34 370 44 397 22C394 44 380 49 362 49H38C20 49 6 44 3 22Z" fill="url(#r)" stroke="#141338" stroke-width="3"/>'''
        + ''.join(f'<path d="M{200 + (v - 200) * .72} 6L{v} 48" stroke="#1d2260" stroke-width="2.4" opacity=".65"/>' for v in range(60, 345, 25))
        + '''<path d="M118 5H282" stroke="#ffd35c" stroke-width="7" stroke-linecap="round"/><path d="M36 48H364" stroke="#ffc83c" stroke-width="5"/><circle cx="7" cy="21" r="5.5" fill="#ffd35c" stroke="#7a3c08" stroke-width="2"/><circle cx="393" cy="21" r="5.5" fill="#ffd35c" stroke="#7a3c08" stroke-width="2"/></svg>''',
}
SLICE = {k: (CORNER, CORNER, W - CORNER, H - CORNER) for k in ('red', 'jade', 'gold', 'night', 'dim')} | {'well': (12, 12, 24, 24)}
run = lambda *a, **k: subprocess.run(a, check=True, capture_output=True, **k).stdout
art = {}
for n, svg in SVG.items():
    f = TMP / f'{n}.svg'; f.write_text(svg); png = TMP / f'{n}.png'
    run('rsvg-convert', '-z', str(SCALE), '-o', str(png), str(f)); art[n] = png
for f in sorted((HERE / 'icons').glob('*.png')):
    png = TMP / f'{f.stem}.png'; run('magick', str(f), '-trim', '+repage', '-background', 'none', '-gravity', 'center', *(('-modulate', '122,118') if f.stem == 'coin' else ()), '-resize', '140x140', '-extent', '144x144', str(png)); art[f.stem] = png
OUT.mkdir(parents=True, exist_ok=True)
for old in OUT.glob('*.luau'): old.unlink()
for n, png in art.items():
    w, h = map(int, run('magick', 'identify', '-format', '%w %h', str(png)).split())
    # colour is kept under see-through edges, or they would darken when the picture is scaled
    p = str(png); raw = run('magick', p, '(', p, '-blur', '0x3', '-alpha', 'off', ')', '-compose', 'DstOver', '-composite', p, '-compose', 'CopyOpacity', '-composite', '-depth', '8', 'rgba:-'); z = run('zstd', '-19', '-c', '--no-check', f'--stream-size={len(raw)}', input=raw)
    s = ', slice = { %d, %d, %d, %d }' % tuple(v * SCALE for v in SLICE[n]) if n in SLICE else ''
    (OUT / f'{n}.luau').write_text(f'-- made by assets/ui/build.py\nreturn {{ w = {w}, h = {h}{s}, data = "{base64.b64encode(z).decode()}" }}\n')
    print(f'{n:8} {w}x{h} {(OUT / f"{n}.luau").stat().st_size // 1024} KB')
subprocess.run(['magick', 'montage', *map(str, art.values()), '-background', '#4a7a5a', '-geometry', '200x200>+8+8', '-tile', '6x', str(ROOT / 'assets/preview/ui.png')], check=True)
