"""Lava scenery and its boss gate. Same slots and sizes as the Forest's pieces.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_lava.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'scenery.py').read_text(); exec(compile(_src[:_src.index("S = Asset('Scenery')")], 'scenery.py', 'exec'))
from parts import spike
S = Asset('LavaScenery'); rnd = random.Random(8)
bas = lambda p, n: mix(mix(rgb('#241a30'), rgb('#75608a'), .5 + .5 * n[1] + .12 * n[0]), rgb('#ff7a2c'), .45 * smooth(-.35, -.95, n[1])); bas2 = two('#1a1322', '#54435f'); glass = lambda p, n: mix(rgb('#1a1030'), rgb('#9a6cff'), .35 + .45 * n[1] + .35 * n[0]); HOT, MID, RED = '#ffa62e', '#ff7a14', '#ff4316'
FALL = '#e2500c'  # lava in the open: neon brightens it
def seg(n): S.seg(n, (0, 0, 0)); return n
def hexes(nm, spots, col=bas, tilt=0):
    for i, (x, z, r, h) in enumerate(spots): S.add(nm, lathe([(r, -1), (r, h - .25), (r * .82, h)], col, 6, (x, 0, z), rot(tilt * math.sin(i), i * 17, tilt * math.cos(i)), hard=12))
seg('basalt1'); hexes('basalt1', [(0, 0, 2.0, 12), (3.1, .6, 1.8, 8.5), (-3.0, .8, 1.9, 9.6), (1.4, 2.8, 1.8, 6.4), (-1.6, -2.8, 1.8, 7), (4.6, -2, 1.5, 4.2), (-5, -1.4, 1.5, 4.8)], tilt=2)
seg('basalt2'); hexes('basalt2', [(0, 0, 1.9, 5.4), (3.0, .8, 1.8, 3.6), (-2.9, .5, 1.8, 4.2), (.8, 2.9, 1.7, 2.6), (-1.2, -2.8, 1.6, 3)], tilt=2)
for nm, H, sd in (('dead1', 15, 1), ('dead2', 11, 2)):
    seg(nm); r = random.Random(sd); char = lambda p, n: mix(rgb('#1a1220'), rgb('#5a4556'), .5 + .4 * n[1] + .2 * math.sin(p[1] * 3)); S.add(nm, tube([(0, -.6, 0), (.5, H * .3, .3), (-.3, H * .62, 0), (.4, H, .2)], [1.4, .95, .7, .1], char, 9, 14))
    for i in range(6):
        a = i * 2.4 + sd; y0 = H * (.36 + .1 * i); L = r.uniform(3.4, 5.2) * (1.1 - i * .09); e_ = (math.cos(a) * L, y0 + L * .75, math.sin(a) * L); S.add(nm, tube([(0, y0, 0), (math.cos(a) * L * .5, y0 + L * .2, math.sin(a) * L * .5), e_], [.42, .3, .05], char, 6, 7))
        S.add(nm, blob([ball(e_, (1.9, 1.3, 1.9), W_ if False else MID), ball((e_[0] * .7, e_[1] + .6, e_[2] * .7), (1.5, 1.1, 1.5), MID)], .5, 90) if False else ball(e_, (1.7, 1.15, 1.7), lambda p, n: mix(rgb('#c22a1c'), rgb('#ffb03c'), .5 + .5 * n[1]), sub=2, hard=20)); S.add(nm, ball((e_[0] * .72, e_[1] + .7, e_[2] * .72), (1.3, .9, 1.3), lambda p, n: mix(rgb('#e0421c'), rgb('#ffd24a'), .5 + .5 * n[1]), sub=2, hard=20))
seg('vent'); S.add('vent', lathe([(5.4, 0), (4.2, 1.6), (2.7, 3.8), (1.8, 5.4), (1.2, 5.2), (.9, 4.4), (.02, 4.2)], bas, 10, hard=12, wob=lambda a, h: 1 + .09 * math.sin(a * 3 + h))); S.add('vent', lathe([(1.25, 4.7), (.8, 5.3), (.02, 5.6)], HOT, 8), 'g')
for i in range(4): a = i / 4 * math.tau + .5; c, s_ = math.cos(a), math.sin(a); S.add('vent', tube([(c * 1.5, 5.3, s_ * 1.5), (c * 2.6, 4.1, s_ * 2.6), (c * 4.0, 2.0, s_ * 4.0), (c * 5.3, .3, s_ * 5.3)], [.35, .42, .36, .2], HOT if i % 2 else MID, 6, 9, .6), 'g')
seg('crystal')
for x, z, h, t, a in ((0, 0, 7.5, 0, 0), (1.6, .4, 5.0, -22, 30), (-1.5, .6, 5.6, 20, 80), (.6, -1.5, 4.0, 14, 140), (-.8, 1.7, 3.4, -18, 200)): S.add('crystal', lathe([(.6, -.6), (.95, h * .62), (.02, h)], glass, 6, (x, 0, z), rot(t * .5, a, t), hard=12), 'c')
seg('ashgrass')
for i in range(10): a = i / 10 * math.tau; L = rnd.uniform(1.4, 2.6); S.add('ashgrass', tube([(math.cos(a) * .3, 0, math.sin(a) * .3), (math.cos(a) * .7, L * .7, math.sin(a) * .7), (math.cos(a) * 1.4, L, math.sin(a) * 1.4)], [.2, .17, .01], lambda p, n: mix(rgb('#3a2a3c'), rgb('#ff7a3c'), smooth(.7, 2.4, p[1])), 4, 4, .4))
seg('fireflower')
for x, z, h in ((0, 0, 2.6), (1.3, .5, 1.9), (-1.1, .7, 1.6)):
    S.add('fireflower', tube([(x, 0, z), (x * 1.1, h * .6, z), (x * 1.15, h, z)], [.14, .11, .1], '#3a2a3c', 5, 4))
    for i in range(5): a = i / 5 * math.tau; S.add('fireflower', spike((x * 1.15, h, z), (x * 1.15 + math.cos(a) * .85, h + .75, z + math.sin(a) * .85), .3, two('#d0241c', '#ffb03c'), (0, -.1, 0), .4))
    S.add('fireflower', ball((x * 1.15, h + .25, z), .26, HOT, sub=1), 'g')
seg('skull'); bo = two('#a08a7c', '#fff4dc'); S.add('skull', blob([ball((0, 2.6, .6), (2.5, 2.2, 2.6), bo), tube([(0, 2.2, -1), (0, 1.7, -3.4), (0, 1.5, -5)], [1.9, 1.4, 1.0], bo, 10, 6, .75)], .35, 420))
for q in (1, -1): S.add('skull', ball((q * 1.25, 2.9, -1.35), (.75, .85, .5), '#1a0f1c', sub=2)); S.add('skull', tube([(q * 1.7, 4.0, 1.2), (q * 3.6, 5.2, 2.4), (q * 4.0, 7.2, 2.0)], [.7, .5, .03], bo, 7, 9)); [S.add('skull', tube([(q * .85, 1.0, -4.3 + i * 1.2), (q * .9, .1, -4.4 + i * 1.2)], [.26, .02], bo, 5, 3)) for i in range(3)]
seg('firepot'); S.add('firepot', lathe([(1.4, 0), (1.5, .6), (.6, 1.2), (.55, 3.2), (1.2, 3.7), (2.0, 4.6), (2.1, 5.2), (1.6, 5.1)], bas2, 7, hard=15)); S.add('firepot', ring(2.05, .16, gold, (0, 5.1, 0), None, 14, 5)); S.add('firepot', tube([(0, 4.7, 0), (.35, 6.4, 0), (-.1, 7.8, 0), (.25, 8.9, 0)], [1.3, 1.15, .6, .02], MID, 7, 8), 'g'); S.add('firepot', tube([(.1, 4.8, -.3), (.1, 5.9, -.5), (0, 7.0, -.3)], [.8, .65, .02], HOT, 6, 6), 'g')
for i in range(3): a = i / 3 * math.tau; S.add('firepot', spike((math.cos(a) * 1.9, 4.5, math.sin(a) * 1.9), (math.cos(a) * 2.9, 6.0, math.sin(a) * 2.9), .3, bas2, (0, -.2, 0), .6))
for nm, sd in (('cliffL1', 1), ('cliffL2', 2)):
    seg(nm); r = random.Random(70 + sd); sp = []
    for i in range(15): x = -21 + i * 3 + r.uniform(-.5, .5); sp.append((x, r.uniform(-1, 3), r.uniform(2.5, 3.4), r.uniform(20, 48) if i % 3 else r.uniform(34, 54)))
    for i in range(9): sp.append((-19 + i * 4.8, -4 + r.uniform(-1, 1), r.uniform(2.1, 2.8), r.uniform(6, 18)))
    hexes(nm, sp)
    for x in (-10, 9): S.add(nm, tube([(x, 24, -2.4), (x + .8, 16, -4.6), (x - .4, 8, -6.4), (x, 0, -7.4)], [.9, 1.15, 1.3, 1.9], FALL, 7, 12, .45, (0, 0, 1)), 'g')
seg('ledgeL'); r = random.Random(5); hexes('ledgeL', [(-14.4 + i * 2.62, r.uniform(-.3, .3), 1.62, 6.15 + r.uniform(-.15, .1)) for i in range(12)])
for x in (-7, 6.4): S.add('ledgeL', tube([(x, 6.3, -.6), (x + .2, 5.4, -1.7), (x, 2.6, -1.8), (x, .1, -2.2)], [.5, .62, .6, .9], FALL, 6, 9, .5, (0, 0, 1)), 'g')
seg('volcano'); vc = lambda p, n: mix(rgb('#241a34'), rgb('#6a4a72'), .5 + .3 * n[1] - .35 * n[0] + .08 * math.sin(p[1] * .2)); S.add('volcano', lathe([(150, 0), (96, 42), (56, 96), (34, 142), (27, 140), (20, 128), (.1, 124)], vc, 13, hard=12, wob=lambda a, h: 1 + .07 * math.sin(a * 5 + h * .05))); S.add('volcano', lathe([(27, 134), (14, 142), (.1, 145)], HOT, 11), 'g')
for i in range(6): a = i / 6 * math.tau + .35; c, s_ = math.cos(a), math.sin(a); S.add('volcano', tube([(c * 30, 141, s_ * 30), (c * 45, 119, s_ * 45), (c * 68, 82, s_ * 68), (c * 104, 40, s_ * 104)], [4, 5, 5, 2.5], MID if i % 2 else HOT, 6, 12, .5), 'g')

# ---- the Volcano Dragon's gate: his forebear's skull over iron doors that run with fire
g = Asset('LavaGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); hr = lambda p, n: mix(rgb('#2a1a2c'), rgb('#ffd98a'), smooth(46, 66, p[1])); iron = two('#1c1626', '#6a5a78')
for q in (-1, 1):
    r = random.Random(3)
    for i in range(9): x = 15.6 + (i % 3) * 4.6 + r.uniform(-.4, .4); z = -3 + (i // 3) * 4; h = 40 - (i % 3) * 7 - (2 - i // 3) * 5 + r.uniform(-2, 2); g.add('frame', lathe([(2.9, 0), (2.9, h - .5), (2.3, h)], bas, 6, (x * q, 0, z), rot(0, i * 13, 0), hard=12))
    g.add('frame', tube([(18 * q, 33, -5.2), (17.4 * q, 22, -6.6), (18.8 * q, 11, -7.0), (18 * q, 0, -8)], [1.1, 1.4, 1.5, 2.2], MID, 7, 14, .5, (0, 0, 1)), 'g')
    g.add('frame', tube([(6.5 * q, 47, 0), (15 * q, 51, 1.5), (22 * q, 58, 1), (22.5 * q, 69, -4)], [2.9, 2.5, 1.7, .1], hr, 9, 16)); g.add('frame', tube([(7.5 * q, 44, .5), (18 * q, 44, 2), (26 * q, 49, 1)], [2.1, 1.5, .1], hr, 8, 11))
bn = two('#8a7468', '#fff2d8'); g.add('frame', box((0, 34.6, 0), (32, 8.4, 6), iron, None, .8)); g.add('frame', box((0, 39.3, -.2), (36, 1.6, 8), gold, None, .4))
g.add('frame', blob([ball((0, 46, -1.5), (8.2, 6.4, 5.6), bn), tube([(0, 44.4, -5), (0, 42.6, -9.6), (0, 41.6, -12.4)], [6.0, 4.4, 3.3], bn, 12, 7, .72), ball((4.6, 47.6, -4.8), (2.6, 1.7, 2.6), bn), ball((-4.6, 47.6, -4.8), (2.6, 1.7, 2.6), bn)], .85, 900))
for q in (1, -1):
    ey = [(-2.2, -.6), (-.4, 1.2), (2.3, 1.9), (1.9, -.5), (0, -1.3)]; m1 = rot(4, -30, 6); z_ = plate(ey, 1.2, '#1a0c14', m1, (4.4, 45.4, -7.2)); g.add('frame', z_ if q > 0 else mirror(z_)); z_ = plate([(a * .55, b * .55) for a, b in ey], 1.0, HOT, m1, (4.55, 45.4, -7.65)); g.add('frame', z_ if q > 0 else mirror(z_), 'g'); g.add('frame', ball((q * 1.3, 43.2, -15.0), (.6, .8, .5), '#1a0c14', sub=1))
    for i in range(4): g.add('frame', tube([(q * (2.4 + i * .85), 40.8, -13.2 + i * 2.3), (q * (2.5 + i * .9), 36.4 + i * .4, -13.8 + i * 2.2)], [.95, .05], '#fff6e0', 7, 4))
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.2), iron, None, .4))
    for yy in (2.5, 15, 27.5): g.add(sg, box((6.6 * q, yy, -.6), (12.9, 1.7, 2.6), gold if yy != 15 else bas2, None, .3)); [g.add(sg, ball(((1.6 + i * 3.3) * q, yy, -2.0), .5, gold, sub=1, hard=15)) for i in range(4)]
    g.add(sg, tube([(.4 * q, 28, -1.3), (3.2 * q, 22, -1.4), (1.6 * q, 16, -1.4), (5.4 * q, 9, -1.4), (3.6 * q, 2, -1.3)], [.2, .62, .5, .62, .2], HOT, 6, 16, .6), 'g'); g.add(sg, tube([(3.2 * q, 22, -1.4), (7.2 * q, 20, -1.4), (11 * q, 24, -1.3)], [.4, .42, .1], MID, 6, 8, .6), 'g'); g.add(sg, tube([(5.4 * q, 9, -1.4), (9 * q, 10.5, -1.4), (11.4 * q, 6, -1.3)], [.4, .42, .1], MID, 6, 8, .6), 'g')
g.seg('socket', (0, 0, 0)); g.add('socket', lathe([(2.7, -.7), (2.9, 0), (2.5, .7), (2.1, .45), (.02, .4)], iron, 12, m=rot(-90, 0, 0), hard=22)); g.seg('socketGlow', (0, 0, 0)); g.add('socketGlow', ring(2.45, .3, '#ffffff', (0, 0, -.75), rot(90, 0, 0), 24, 5), 'g')

look = 'look' in sys.argv
for a in (S, g): a.bake(); (None if look else a.export())
def sheet(a, names, path, gap, cam, look_, size=(1900, 760), lens=40):
    fresh(); x = 0
    for n in names:
        ms = [m for m in a.meshes if m['seg'] == n]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
    render(ROOT / f'assets/preview/{path}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, look_, 0), lens=lens, size=size, bg=(.35, .3, .42))
sheet(S, ['basalt1', 'basalt2', 'dead1', 'dead2', 'vent', 'crystal', 'firepot', 'skull'], 'lava1', 2, (0, 20, -1.15), 7); sheet(S, ['ashgrass', 'fireflower', 'ledgeL'], 'lava2', 1.5, (0, 12, -1.1), 2); sheet(S, ['cliffL1', 'cliffL2'], 'lava3', 4, (0, 40, -1.15), 18)
fresh(); f = Asset('x'); f.meshes = [m for m in g.meshes if not m['seg'].startswith('socket')]; f.to_scene(); render(ROOT / 'assets/preview/gate_lava.png', (22, 22, -112), (0, 32, 0), lens=42, size=(1300, 1100), bg=(.35, .3, .42))
