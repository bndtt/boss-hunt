"""Every creature of a region once, large, at a slight angle:  sh tools/lineup.sh <theme> [r g b of the background]"""
import sys, pathlib; A = sys.argv[sys.argv.index('--') + 1:]; D = pathlib.Path(__file__).resolve().parents[1] / 'assets/blender'; sys.path.insert(0, str(D)); sys.dont_write_bytecode = True
theme, tmp, *bg = A; bg = tuple(float(x) for x in bg) or (.42, .66, .78); i = 0
for part in '12':
    f = D / f'creatures_{theme}{part}.py'; s = f.read_text(); s = s[:s.rindex('\nfinish(')]; env = {'__file__': str(f), '__name__': 'x'}; exec(compile(s, f.name, 'exec'), env); np = env['np']
    for name, a in env['out'].items():
        # what floats round a creature must not make it small in its own picture
        a.bake(); P = np.concatenate([m['V'] for m in a.meshes if len(m['V']) > 30]); lo, hi = np.percentile(P, 1.5, 0), np.percentile(P, 98.5, 0); hi[1] = np.percentile(P[:, 1], 99.8); c = (lo + hi) / 2; w, h, d = hi - lo; long = i < 5 and d > w * 1.9; k = max(h * 1.18, (w * .92 + d * (.62 if long else .4)) / 1.12); up = .8 if w > h * 1.7 else .3; side = 1.06 if long or i == 5 and d > w * 1.3 else .62; env['fresh'](); a.to_scene()
        env['render'](f'{tmp}/{i}.png', (c[0] + k * side, c[1] + k * up, c[2] - d * .3 - k * (2.04 - side)), (c[0], c[1], c[2]), lens=46, size=(900, 800), bg=bg); i += 1
