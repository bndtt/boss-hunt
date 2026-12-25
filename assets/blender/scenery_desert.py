"""Desert scenery and its boss gate. Same slots and sizes as the Forest's pieces in scenery.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_desert.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'scenery.py').read_text(); exec(compile(_src[:_src.index("S = Asset('Scenery')")], 'scenery.py', 'exec'))
from parts import spike
S = Asset('DesertScenery'); rnd = random.Random(5)
red = lambda p, n: mix(mix(rgb('#a8502c'), rgb('#f0a05a'), .5 + .45 * n[1] + .16 * math.sin(p[1] * .55)), rgb('#ffe0a0'), .75 * smooth(.6, .9, n[1]))
sst = lambda p, n: mix(rgb('#b57a40'), rgb('#ffe2a4'), .5 + .45 * n[1] + .14 * n[0]); lap = two('#152a80', '#4a80ff'); turq = '#5ff5e0'
def seg(n): S.seg(n, (0, 0, 0)); return n

for nm, H, lean, sd in (('palm1', 21, 4.5, 1), ('palm2', 15, -3, 2)):
    seg(nm); P = [(0, -.5, 0), (lean * .1, H * .35, .4), (lean * .45, H * .7, .2), (lean, H, 0)]; r = random.Random(sd)
    S.add(nm, tube(P, [1.25, .85, .7, .62], lambda p, n: mix(rgb('#7a4a2a'), rgb('#d79a5a'), .5 + .3 * n[1] + .4 * math.sin(p[1] * 4)), 9, 18))
    for i in range(9):
        a = i / 9 * math.tau + r.uniform(-.2, .2); L = r.uniform(7, 9) * H / 20; d = (math.cos(a), math.sin(a)); lift = 2.4 if i % 2 else 1.0
        S.add(nm, tube([(lean, H, 0), (lean + d[0] * L * .4, H + lift, d[1] * L * .4), (lean + d[0] * L * .8, H + lift * .1, d[1] * L * .8), (lean + d[0] * L, H - L * .38, d[1] * L)], [.4, 1.45, 1.2, .05], lambda p, n, h=H: mix(rgb('#1d7a52'), rgb('#a6ec6a'), .5 + .5 * n[1]), 5, 8, .22))
    for i in range(3): a = i * 2.1; S.add(nm, ball((lean + math.cos(a) * .9, H - .8, math.sin(a) * .9), .62, two('#8a4a1c', '#ffb04a'), sub=2))
seg('obelisk'); S.add('obelisk', box((0, .7, 0), (5.4, 1.4, 5.4), sst, None, .2)); S.add('obelisk', lathe([(2.5, 1.4), (1.85, 16)], lambda p, n: mix(sst(p, n), lap(p, n), .85 if abs(math.sin(p[1] * 1.15)) > .93 else 0), 4, m=rot(0, 45, 0), hard=15)); S.add('obelisk', lathe([(1.85, 16), (.02, 19)], gold, 4, m=rot(0, 45, 0), hard=15))
for y in (4.5, 8, 11.5): S.add('obelisk', ring(.62, .13, '#ffffff', (0, y, -1.55 + (y - 4.5) * .035), rot(86, 0, 0), 10, 4), 'g'); 
flute = lambda p, n: mix(sst(p, n), rgb('#8f5a30'), .35 * (.5 + .5 * math.sin(math.atan2(p[2], p[0]) * 12)))
seg('column'); S.add('column', box((0, .6, 0), (4.6, 1.2, 4.6), sst, None, .2)); S.add('column', lathe([(1.7, 1.2), (1.45, 7), (1.4, 12)], flute, 16)); S.add('column', lathe([(1.4, 12), (1.7, 12.6), (2.6, 14.6), (2.7, 15)], lambda p, n: mix(lap(p, n), gold(p, n), .5 + .5 * math.sin(math.atan2(p[2], p[0]) * 8)), 16)); S.add('column', box((0, 15.6, 0), (4.8, 1.2, 4.8), sst, None, .2))
seg('broken'); S.add('broken', box((0, .6, 0), (4.6, 1.2, 4.6), sst, None, .2)); S.add('broken', lathe([(1.7, 1.2), (1.5, 6.2)], flute, 16)); S.add('broken', rock((.1, 6.6, 0), (3.2, 1.8, 3.1), sst, 4, 14)); S.add('broken', lathe([(1.4, -2), (1.4, 2)], flute, 14, (4.2, 1.35, 1.2), rot(90, 34, 0), 30))
seg('ruin'); 
for x, h in ((-6, 9.5), (6, 12)): S.add('ruin', box((x, h / 2, 0), (3.6, h, 3.4), sst, None, .3, .92))
S.add('ruin', box((-.6, 10.6, 0), (15, 2.2, 3.8), sst, rot(0, 0, 9), .3)); S.add('ruin', box((0, 8.9, -1.85), (2.6, 2.6, .4), gold, rot(0, 0, 45), .15)); S.add('ruin', ball((0, 8.9, -2.0), (.8, .8, .4), turq, sub=2), 'g'); S.add('ruin', rock((-9.4, 1.2, 1), (4, 2.6, 3.4), sst, 9)); S.add('ruin', rock((2.0, .8, -3), (2.6, 1.8, 2.2), sst, 10))
seg('cactus'); cg = lambda p, n: mix(rgb('#12694a'), rgb('#7fe08a'), .5 + .3 * n[1] + .25 * math.sin(math.atan2(p[2], p[0]) * 8)); S.add('cactus', tube([(0, -.3, 0), (0, 4, 0), (0, 8.4, 0), (0, 9.4, 0)], [1.25, 1.35, 1.2, .3], cg, 12, 12))
S.add('cactus', tube([(.8, 3.6, 0), (2.8, 3.8, 0), (3.4, 5.2, 0), (3.4, 7.2, 0), (3.4, 7.8, 0)], [.8, .85, .85, .75, .2], cg, 10, 14)); S.add('cactus', tube([(-.8, 5, 0), (-2.5, 5.1, .2), (-3, 6.2, .3), (-3, 7.4, .3)], [.68, .7, .68, .15], cg, 10, 12))
for q in ((0, 9.5, 0), (3.4, 7.9, 0)): 
    for i in range(6): a = i / 6 * math.tau; S.add('cactus', spike(q, (q[0] + math.cos(a) * 1.1, q[1] + .75, q[2] + math.sin(a) * 1.1), .34, '#ff5a9a', (0, .1, 0), .4))
    S.add('cactus', ball((q[0], q[1] + .25, q[2]), .4, '#ffe36a', sub=1))
seg('drygrass')
for i in range(11): a = i / 11 * math.tau; L = rnd.uniform(1.7, 3.0); S.add('drygrass', tube([(math.cos(a) * .3, 0, math.sin(a) * .3), (math.cos(a) * .8, L * .7, math.sin(a) * .8), (math.cos(a) * 1.7, L, math.sin(a) * 1.7)], [.2, .17, .01], two('#b8742c', '#ffe07a'), 4, 4, .4))
seg('bloom')
for x, z, h in ((0, 0, 2.2), (1.2, .5, 1.6), (-1, .7, 1.4)):
    S.add('bloom', tube([(x, 0, z), (x * 1.1, h * .6, z), (x * 1.15, h, z)], [.12, .1, .1], '#2f9a5a', 5, 4))
    for i in range(6): a = i / 6 * math.tau; S.add('bloom', ball((x * 1.15 + math.cos(a) * .48, h + .1, z + math.sin(a) * .48), (.4, .16, .4), '#4a80ff' if h > 1.5 else '#ff6fa8', sub=1))
    S.add('bloom', ball((x * 1.15, h + .22, z), .27, '#ffe36a', sub=1))
seg('pot'); jar = lambda p, n: mix(two('#a8482c', '#ff9a5a')(p, n), lap(p, n), .9 if .9 < p[1] < 1.5 or 2.2 < p[1] < 2.45 else 0)
S.add('pot', lathe([(.7, 0), (1.35, 1.0), (1.5, 1.8), (1.0, 2.8), (.72, 3.2), (.95, 3.6), (.7, 3.6), (.55, 3.1)], jar, 14)); S.add('pot', lathe([(.5, 0), (.95, .8), (.9, 1.4), (.5, 1.9), (.66, 2.2), (.4, 2.1)], jar, 12, (2.3, 0, .6)))
seg('bones'); bo = two('#cdb58a', '#fffbe8')
for i in range(5): z = -3 + i * 1.6; h = 3.6 - abs(i - 1.6) * .6; [S.add('bones', tube([(0, .4, z), (q * 1.9, h * .75, z + .2), (q * 1.5, h, z + .3), (q * .5, h + .2, z + .3)], [.32, .3, .22, .05], bo, 6, 9)) for q in (1, -1)]
S.add('bones', tube([(0, .4, -4), (0, .55, 0), (0, .3, 4.6)], [.42, .4, .1], bo, 7, 8)); S.add('bones', blob([ball((0, 1.0, -5.6), (1.25, 1.0, 1.4), bo), ball((0, .7, -7), (.8, .6, .9), bo)], .2, 260)); [S.add('bones', ball((q * .72, 1.25, -6.35), (.36, .42, .3), '#2a1530', sub=1)) for q in (1, -1)]
seg('rockD1'); S.add('rockD1', rock((0, 1.7, 0), (6.5, 4.4, 5.4), red, 2, 18)); S.add('rockD1', rock((3.4, .9, 1.2), (3.6, 2.4, 3.2), red, 3)); seg('rockD2'); S.add('rockD2', rock((0, 3.6, 0), (4.6, 8.2, 4.4), red, 6, 18)); S.add('rockD2', rock((-2.5, 1.5, .8), (4, 3.8, 3.6), red, 7))
seg('brazier'); S.add('brazier', lathe([(1.5, 0), (1.3, .7), (.6, 1.1), (.5, 3.4), (1.1, 3.9)], sst, 8, hard=20)); S.add('brazier', lathe([(.7, 3.9), (1.9, 4.9), (2.0, 5.3), (1.5, 5.2)], gold, 10, hard=20)); S.add('brazier', tube([(0, 4.8, 0), (.3, 6.4, 0), (-.1, 7.6, 0), (.2, 8.5, 0)], [1.2, 1.05, .55, .02], '#ffb63c', 7, 7), 'g'); S.add('brazier', tube([(.5, 4.9, .3), (.95, 6.2, .3), (.8, 7.1, .2)], [.6, .45, .02], '#ff7a2c', 6, 5), 'g'); S.add('brazier', tube([(-.6, 4.9, -.2), (-1.0, 6.0, -.2), (-.8, 6.8, -.1)], [.55, .4, .02], '#ff7a2c', 6, 5), 'g')
for nm, sd in (('cliffD1', 1), ('cliffD2', 2)):
    seg(nm); r = random.Random(40 + sd); layer = lambda p, n: mix(red(p, n), rgb('#7f3420'), .42 if abs(math.sin(p[1] * .19 + .4)) > .93 else 0)
    for i in range(6): x = -17 + i * 6.8 + r.uniform(-1, 1); h = r.uniform(26, 46) if i % 2 else r.uniform(17, 30); S.add(nm, rock((x, h / 2 - 2, r.uniform(-2, 3)), (r.uniform(9, 12), h, r.uniform(9, 12)), layer, sd * 20 + i, 22))
    for i in range(3): x = -12 + i * 12; S.add(nm, rock((x, 4, -6), (9, r.uniform(9, 14), 7), layer, sd * 20 + 10 + i, 16))
seg('ledgeD'); r = random.Random(3)
for i in range(6): x = -13.5 + i * 5.4; S.add('ledgeD', box((x, 3.0 + r.uniform(-.1, .1), r.uniform(-.2, .2)), (5.3, 6.4, r.uniform(3.2, 3.8)), (lambda k_: lambda p, n: mix(sst(p, n), lap(p, n), .85 if 4.3 < p[1] < 5.1 else 0) if k_ % 2 else sst(p, n))(i), None, .25))
seg('pyramid'); pc = lambda p, n: mix(mix(rgb('#8a5a7a'), rgb('#e8a870'), .5 + .3 * n[1] - .35 * n[0]), rgb('#ffd98a'), .5 * (math.sin(p[1] * .55) > .6)); S.add('pyramid', lathe([(150, 0), (18, 118)], pc, 4, m=rot(0, 45, 0), hard=15)); S.add('pyramid', lathe([(18, 118), (.1, 136)], gold, 4, m=rot(0, 45, 0), hard=15))

# ---- the Sand Colossus' gate: a painted temple front, five sockets over stone doors
g = Asset('DesertGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0)); pai = lambda p, n: mix(sst(p, n), lap(p, n), .85 if abs(math.sin(p[1] * .42)) > .95 else 0)
for q in (-1, 1):
    g.add('frame', lathe([(12.4, 0), (9.6, 40)], pai, 4, (22.5 * q, 0, 1), rot(0, 45, 0), 15)); g.add('frame', box((22.5 * q, 41, 1), (16.5, 2.4, 16.5), gold, None, .4)); g.add('frame', box((22.5 * q, 43.4, 1), (15, 2.6, 15), sst, None, .4))
    g.add('frame', lathe([(2.4, 0), (1.7, 17), (.02, 21)], sst, 4, (22.5 * q, 44.6, 1), rot(0, 45, 0), 15)); g.add('frame', ball((22.5 * q, 66.5, 1), 1.3, turq, sub=2, hard=15), 'g')
    # a seated jackal in relief on each tower
    k = two('#15132e', '#4b4590'); g.add('frame', blob([ball((22.5 * q, 13, -8.2), (3.0, 5.0, 1.8), k), ball((22.5 * q, 20, -8.4), (2.1, 2.2, 1.9), k), tube([(22.5 * q, 19.8, -9.4), (22.5 * q, 19.0, -11.6), (22.5 * q, 18.8, -12.8)], [1.5, 1.0, .6], k, 9, 5)], .45, 420)); g.add('frame', ring(2.5, .5, gold, (22.5 * q, 17, -8.2), rot(8, 0, 0), 18, 5))
    for e in (-1, 1): g.add('frame', plate([(-.75, 0), (.8, 0), (.2 * e, 5.2)], .8, k, rot(-6, 0, -7 * e), (22.5 * q + e * 1.15, 21.2, -8.2))); g.add('frame', plate([(-.6, -.15), (.6, .2), (.7, .7), (-.4, .35)] if e > 0 else [(.6, -.15), (-.6, .2), (-.7, .7), (.4, .35)], .4, turq, None, (22.5 * q + e * .95, 20.4, -10.2)), 'g')
    g.add('frame', box((13.9 * q, 16, -1), (2.4, 32, 6), pai, None, .3))
g.add('frame', box((0, 34.4, 0), (31, 8.6, 6), sst, None, .6)); g.add('frame', box((0, 39.4, -.3), (35, 1.8, 8), gold, None, .4)); g.add('frame', box((0, 24.0, -1.2), (31, 1.2, 4.6), lap, None, .3))
g.add('frame', ball((0, 45.6, -1.5), (4.0, 4.0, 1.7), '#ffdf6a', sub=3, hard=20), 'g'); g.add('frame', ring(4.8, .6, gold, (0, 45.6, -1.5), rot(90, 0, 0), 28, 5))
for q in (1, -1):
    for i in range(6): L = 17 - i * 1.7; w_ = plate([(-.9, 0), (.9, 0), (1.5, L * .7), (0, L), (-1.4, L * .75)], .9, [gold, lap, two('#0b8f94', '#7ffbea')][i % 3], rot(0, 0, -(66 + i * 7.5)), (4.4, 46.8 - i * 1.15, -1.2 + i * .12), .5); g.add('frame', w_ if q > 0 else mirror(w_))
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.2), sst, None, .4))
    for yy in (3, 27): g.add(sg, box((6.6 * q, yy, -.5), (12.9, 1.8, 2.6), gold, None, .3))
    for i in range(4): g.add(sg, box((6.6 * q, 7.4 + i * 5.1, -1.25), (9.6, 3.4, .5), lap if i % 2 else two('#a8482c', '#ff9a5a'), None, .15))
    hf = [(0, 5.2), (1.8, 4.6), (3.4, 2.9), (4.2, 0), (3.4, -2.9), (1.8, -4.6), (0, -5.2)]; g.add(sg, plate([(a * q, b) for a, b in hf], .8, gold, None, (.15 * q, 15, -1.7))); g.add(sg, plate([(a * .55 * q, b * .55) for a, b in hf], .7, turq, None, (.15 * q, 15, -2.1)), 'g')
g.seg('socket', (0, 0, 0)); g.add('socket', lathe([(2.7, -.7), (2.9, 0), (2.5, .7), (2.1, .45), (.02, .4)], two('#6b4426', '#e0b070'), 12, m=rot(-90, 0, 0), hard=22)); g.seg('socketGlow', (0, 0, 0)); g.add('socketGlow', ring(2.45, .3, '#ffffff', (0, 0, -.75), rot(90, 0, 0), 24, 5), 'g')

look = 'look' in sys.argv
for a in (S, g): a.bake(); (None if look else a.export())
def sheet(a, names, path, gap, cam, look_, size=(1900, 760), lens=40):
    fresh(); x = 0
    for n in names:
        ms = [m for m in a.meshes if m['seg'] == n]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
    render(ROOT / f'assets/preview/{path}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, look_, 0), lens=lens, size=size, bg=(.35, .45, .62))
sheet(S, ['palm1', 'palm2', 'obelisk', 'column', 'broken', 'ruin', 'cactus', 'brazier', 'rockD2'], 'desert1', 2, (0, 22, -.95), 8); sheet(S, ['drygrass', 'bloom', 'pot', 'bones', 'rockD1', 'ledgeD'], 'desert2', 1.5, (0, 12, -.95), 2); sheet(S, ['cliffD1', 'cliffD2'], 'desert3', 4, (0, 40, -1.1), 16)
fresh(); f = Asset('x'); f.meshes = [m for m in g.meshes if not m['seg'].startswith('socket')]; f.to_scene(); render(ROOT / 'assets/preview/gate_desert.png', (22, 22, -105), (0, 30, 0), lens=42, size=(1300, 1100), bg=(.35, .45, .62))
