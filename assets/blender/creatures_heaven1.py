"""The Heavenly Palace's first three creatures.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_heaven1.py [-- look CloudRam]
   With "look" as the first name, only pictures are made (several sides on a pale sky, in .tmp/look) and no game file is touched.
   "pose=<file.json>" after it bends the model the way MOVES does, see tools/pose_dump.luau."""
import sys, json, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures.py').read_text(); exec(compile(_src[:_src.index('out = {}')], 'creatures.py', 'exec'))
out = {}
def both(a, seg, sh, mat='m'): a.add(seg, sh, mat); a.add(seg, mirror(sh), mat)
def ramp(*cs): cs = [rgb(c) for c in cs]; return lambda t: (lambda x, i: mix(cs[i], cs[i + 1], x - i))(max(0, min(.9999, t)) * (len(cs) - 1), int(max(0, min(.9999, t)) * (len(cs) - 1)))
def bolt(L, w, color, m=None, at=(0, 0, 0), thick=.22):
    """A lightning flash hanging down from `at`."""
    return plate([(-.10 * w, 0), (.55 * w, 0), (.20 * w, -.36 * L), (.62 * w, -.34 * L), (.10 * w, -.68 * L), (.42 * w, -.66 * L), (-.30 * w, -L), (-.16 * w, -.60 * L), (-.50 * w, -.62 * L), (-.22 * w, -.30 * L), (-.58 * w, -.30 * L)], thick, color, m, at, 0, center=(0, -.5 * L))
FLASH, SKY, GOLD = '#ffe23c', '#36c8ff', '#ffc02e'
gold2 = lambda p, n: mix(rgb('#8f4a08'), rgb('#ffd24a'), .45 + .5 * n[1] + .25 * n[0] - .1 * n[2])

# ------------------------------------------------------------------ Cloud Ram: its wool is a thundercloud, and it strikes out of the belly
c = Asset('CloudRam').seg('body', (0, 4.6, .2)).seg('head', (0, 5.9, -2.6), 'body').seg('jaw', (0, 5.0, -4.3), 'head').seg('tail', (0, 5.4, 3.3), 'body').seg('boltA', (.3, 3.6, -.4), 'body').seg('boltB', (-.4, 3.6, 1.3), 'body')
c.seg2('legF', (1.25, 3.7, -1.5), 'body').seg2('shinF', (1.3, 1.9, -1.45), 'legF').seg2('legB', (1.2, 3.7, 1.9), 'body').seg2('shinB', (1.25, 1.9, 2.15), 'legB')
storm = ramp('#2b2466', '#4a45a0', '#8a8fe0', '#dbe2ff', '#f7f8ff')
wool = lambda p, n: storm(.40 + .36 * n[1] + .055 * (p[1] - 5.2) + .05 * n[0])
face = lambda p, n: mix(rgb('#191a44'), rgb('#4b55a6'), .45 + .5 * n[1] + .15 * n[0]); leg_ = lambda p, n: mix(rgb('#16163c'), rgb('#434a98'), .4 + .3 * n[0] - .3 * n[2] + .12 * p[1])
rnd = random.Random(12); puffs = [ball((0, 5.3, .3), (2.1, 1.7, 2.9), wool)]
for i in range(9):
    a = i / 9 * math.tau; puffs.append(ball((math.sin(a) * 1.75, 5.05 + .15 * (i % 2), .4 + math.cos(a) * 2.45), rnd.uniform(1.1, 1.35), wool))
for x, y, z, r_ in ((0, 6.75, -1.5, 1.35), (.95, 6.5, -.3, 1.2), (-.95, 6.55, .1, 1.25), (.2, 7.0, .8, 1.3), (.9, 6.3, 1.7, 1.15), (-.85, 6.35, 1.9, 1.1), (1.7, 5.9, .9, .95), (-1.75, 5.9, -.5, .95), (1.75, 5.9, -.9, .9), (-1.7, 5.85, 1.2, .9), (0, 6.2, 2.7, 1.05), (0, 5.6, -2.5, 1.35), (.9, 4.3, -1.0, .9), (-.9, 4.2, .3, .95), (.9, 4.2, 1.6, .9), (0, 4.15, -.1, .95), (0, 4.75, -2.35, 1.35), (2.0, 5.45, .35, 1.05), (-2.0, 5.45, .35, 1.05)): puffs.append(ball((x, y, z), r_, wool))
c.add('body', blob(puffs, .17, 2300, relax=1, soft=.12, hard=80))
curl = [(3.02 - .02 * i, 5.5 + math.cos(q) * r_, .35 + math.sin(q) * r_) for i, (q, r_) in enumerate((math.radians(-60 + i * 50), .95 * (1 - i / 14)) for i in range(12))]
both(c, 'body', tube([(2.7, 5.25, -1.55), (2.9, 5.75, -1.05)] + curl, [.03, .15, .16, .15, .13, .1], SKY, 6, 40, 1, (1, 0, 0)), 'g')
for nm, x, z, s_, ry in (('boltA', .3, -.6, 3.3, 40), ('boltB', -.4, 1.25, 2.9, -52)): c.add(nm, bolt(s_, 1.35, FLASH, rot(0, ry, 0), (x, 4.0, z), .3), 'g')
c.add('head', blob([ball((0, 6.35, -3.5), (1.15, 1.1, 1.2), face), tube([(0, 6.1, -4.0), (0, 5.55, -4.9), (0, 5.2, -5.5)], [1.0, .82, .62], face, 11, 6, .92), ball((.62, 6.15, -4.1), (.45, .42, .6), face), ball((-.62, 6.15, -4.1), (.45, .42, .6), face)], .12, 900, soft=.2))
c.add('head', blob([ball((0, 7.35, -3.5), (.95, .7, .9), wool), ball((.6, 7.15, -3.0), .7, wool), ball((-.6, 7.15, -3.0), .7, wool), ball((0, 7.05, -4.2), .6, wool), ball((0, 7.9, -3.2), .55, wool), ball((.35, 6.85, -4.5), .33, wool), ball((-.3, 6.8, -4.55), .3, wool)], .11, 700, relax=1, soft=.1))
RIB = 15; TH = [math.radians(8 + i * 27) for i in range(RIB)]
hp = [(.45, 7.0, -3.75)] + [(1.0 + 1.75 * (i / (RIB - 1)) ** 1.25, 6.75 + math.cos(t) * (1.75 - .95 * i / (RIB - 1)), -2.75 + math.sin(t) * (1.75 - .95 * i / (RIB - 1))) for i, t in enumerate(TH)]
hr = [(.66 * (1 - .8 * (i / 44) ** 1.7)) * (1.0 if i % 3 else .84) for i in range(45)]
horn_c = lambda p, n: mix(rgb('#9c560c'), rgb('#ffd95c'), .45 + .45 * n[1] + .3 * abs(n[0]))
for k in (1, -1):
    f_ = (lambda s: s) if k > 0 else mirror
    c.add('head', f_(tube(hp[:-2], hr[:39], horn_c, 8, 40, 1, (1, 0, 0), 32))); c.add('head', f_(tube(hp[-4:], [.36, .3, .2, .02], FLASH, 8, 9, 1, (1, 0, 0))), 'g')
    c.add('head', f_(eye(.72, 6.32, -4.72, 1.0, .74, 16, SKY, -34)), 'g'); c.add('head', f_(ball((.27, 5.4, -5.52), (.12, .09, .1), '#0b0c26', sub=1)))
    c.add('head', f_(spike((1.0, 5.75, -3.5), (2.6, 4.75, -3.5), .42, face, (0, .3, 0), .5))); c.add('head', f_(plate([(-.55, 0), (.5, .16), (.42, .34), (-.4, .2)], .3, '#0f1034', rot(0, -34, 14), (.72, 6.72, -4.72))))
c.add('head', bolt(1.1, .62, FLASH, rot(-34, 0, 0), (0, 6.62, -4.88), .14), 'g')
c.add('jaw', tube([(0, 5.1, -4.3), (0, 4.85, -5.0), (0, 4.85, -5.5)], [.6, .52, .34], face, 9, 5, .5)); c.add('jaw', blob([ball((0, 4.45, -5.0), .42, wool), ball((0, 4.0, -4.95), .32, wool), ball((.12, 3.65, -4.85), .2, wool)], .09, 200, relax=1, soft=.1))
c.add('body', ring(1.78, .17, gold2, (0, 5.4, -2.65), rot(-50, 0, 0), 22, 6)); c.add('body', ball((0, 3.7, -3.85), (.46, .5, .46), gold2)); c.add('body', ball((0, 3.3, -3.95), .17, SKY, sub=1), 'g')
c.add('tail', blob([ball((0, 5.5, 3.6), .72, wool), ball((0, 5.95, 4.15), .62, wool), ball((0, 5.4, 4.3), .5, wool)], .11, 260, relax=1, soft=.1))
for a, s, z, kz in (('legF', 'shinF', -1.5, 0), ('legB', 'shinB', 1.9, .3)):
    c.add2(a, tube([(1.2, 4.3, z), (1.3, 3.0, z), (1.3, 1.8, z + kz * .8)], [.8, .6, .46], leg_, 9, 6, 1, (0, 0, 1))); c.add2(a, blob([ball((1.4, 3.85, z), .92, wool), ball((1.75, 3.5, z - .35), .6, wool), ball((1.7, 3.5, z + .45), .6, wool)], .13, 260, relax=1, soft=.1))
    c.add2(s, tube([(1.3, 2.0, z + kz * .8), (1.3, 1.1, z + kz * .5), (1.3, .6, z)], [.48, .37, .42], leg_, 9, 5, 1, (0, 0, 1))); c.add2(s, lathe([(.44, 1.0), (.5, .85), (.6, .1), (.58, 0), (.02, 0)], gold2, 9, (1.3, 0, z - .08)))
    c.add2(s, blob([ball((1.3 + math.sin(q) * .5, 1.05 + .08 * (j % 2), z + math.cos(q) * .5), .36, wool) for j, q in enumerate([i / 6 * math.tau for i in range(6)])], .1, 180, relax=1, soft=.1))
out['CloudRam'] = c

# ------------------------------------------------------------------ pictures and export
def posed(a, pose):
    """The same chain Mesh.puppet uses: each segment turns about its pivot, inside its parent."""
    M = {}
    for sn in a.order:
        g = a.segs[sn]; pv = Matrix.Translation(Vector(g['pivot'])); own = pv @ Matrix(pose.get(sn, Matrix.Identity(4))) @ pv.inverted(); M[sn] = (M[g['parent']] if g['parent'] else Matrix.Identity(4)) @ own
    for m_ in a.meshes: k = np.array(M[m_['seg']]); m_['V'] = m_['V'] @ k[:3, :3].T + k[:3, 3] + np.array([0, pose.get('bob', 0), 0])
def clear_stage():
    for o in list(bpy.context.scene.collection.objects):
        if o.type in ('LIGHT', 'CAMERA') or o.name.startswith('g'): bpy.data.objects.remove(o)
names = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
look = 'look' in names; pose = next((json.loads(pathlib.Path(q[5:]).read_text()) for q in names if q.startswith('pose=')), None); names = [q for q in names if q != 'look' and not q.startswith('pose=')] or list(out)
H = dict(CloudRam=10, JadeRabbit=12.5, StormCrane=16); L = ROOT / '.tmp/look'; L.mkdir(parents=True, exist_ok=True)
for q in names:
    fresh(); a = out[q].bake(); hh = H[q]
    if not look: a.export()
    P = np.concatenate([m_['V'] for m_ in a.meshes]); print(q, a.tris(), 'tris', len(a.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1))
    if pose:
        rest = [m_['V'] for m_ in a.meshes]
        for i, ps in enumerate(pose[q]):
            fresh()
            for m_, v_ in zip(a.meshes, rest): m_['V'] = v_
            posed(a, ps); a.to_scene(); render(L / f'{q}_pose{i}.png', (hh * 1.5, hh * .7, -hh * 1.3), (0, hh * .46, 0), lens=48, size=(420, 420), bg=(.62, .76, .95))
        continue
    a.to_scene()
    if look:
        for i, (x, y, z) in enumerate(((.85, .8, -1.8), (0, .55, -2), (2, .5, 0), (-1.1, 1.0, 1.6))): clear_stage(); render(L / f'{q}_{i}.png', (hh * x, hh * y, hh * z), (0, hh * .46, 0), lens=48, size=(640, 640), bg=(.62, .76, .95))
    else: render(ROOT / f'assets/preview/{q}.png', (hh * .85, hh * .8, -hh * 1.8), (0, hh * .46, 0), lens=48, size=(900, 900))
