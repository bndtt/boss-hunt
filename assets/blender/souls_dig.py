"""The souls of the Big Dig. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_dig.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from dig_kit import *
from dig_kit import _t, _shape

# ---- the five creatures: the only house on the whole site that was ever finished. The ribbon is still on
s = Asset('SoulHandover'); bm = bmesh.new(); WX, WZ = 3.5, 2.9
def rect(y, w, d, r): return [(x * (w - r) + math.sin(a) * r, y, z * (d - r) - math.cos(a) * r) for x, z, a0 in ((1, -1, 0), (1, 1, 90), (-1, 1, 180), (-1, -1, 270)) for a in [math.radians(a0 + k * 30) for k in range(4)]]
RG = [rect(-3.7, WX - .15, WZ - .15, .7), rect(-2.2, WX, WZ, .7), rect(-.4, WX, WZ, .7), rect(1.2, WX, WZ, .7), rect(1.05, WX + .75, WZ + .75, .5), rect(1.45, WX + .8, WZ + .8, .5), rect(3.0, WX * .62, WZ + .55, .4), rect(4.5, .34, WZ + .35, .3)]
V = [[bm.verts.new(B(p)) for p in r] for r in RG]
for a_, b_ in zip(V, V[1:]): [bm.faces.new((a_[j], a_[(j + 1) % 16], b_[(j + 1) % 16], b_[j])) for j in range(16)]
bm.faces.new(V[0]); bm.faces.new(V[-1]); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
MINTW, ROOF = _t('#4ca89c', '#c4f0dc'), _t('#a42c24', '#ff8058')
def col(p, n, i=0): return ROOF(p, n) if p[1] > 1.1 or (p[1] > .95 and n[1] < -.4) else MINTW(p, n)
shatter(s, bm, 17, 4, col, '#fff0c0', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.8, 0), (2.2, 2.0, 1.9), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
# its plot: a slice of garden
s.add('d1', lathe([(.02, -6.2), (2.6, -6.0), (4.6, -5.0), (5.3, -4.4), (5.3, -4.15), (.02, -4.15)], CLAY, 18, (0, 0, 0), Matrix.Diagonal((1.04, 1, .92)), 20)); s.add('d1', lathe([(5.36, -4.4), (5.45, -4.1), (5.1, -3.82), (.02, -3.8)], _t('#4c8c1c', '#b4e04c'), 18, (0, 0, 0), Matrix.Diagonal((1.04, 1, .92)), 40))
s.add('d1', plate([(-.7, 0), (.7, 0), (.95, -1.6), (-.95, -1.6)], .16, CREAM, rot(90, 0, 0), (0, -3.72, -3.1))); s.add('d1', box((0, -2.55, -3.28), (1.5, 2.5, .3), MACH, None, .1), 'c'); s.add('d1', ball((-.5, -2.6, -3.5), .13, BRASS, None, 1), 'c'); s.add('d1', box((0, -1.05, -3.5), (2.2, .24, .9), ROOF, rot(-14, 0, 0), .06))
s.add('d1', box((1.9, 4.3, .8), (.95, 2.4, .95), CLAY, None, .06)); s.add('d1', box((1.9, 5.5, .8), (1.25, .3, 1.25), CREAM, None, .06)); adds(s, 'd1', [puffs([(1.9, 6.4, .8, .5), (2.4, 7.1, .7, .7), (2.0, 7.9, .8, .55)], .16, 220, CREAM, None, 1)])
for x, z_, r in ((-3.4, -2.9, .8), (3.5, -2.7, .72), (-4.3, .6, .7), (4.4, 1.0, .66)): s.add('d1', blob([ball((x, -3.4, z_), r, _t('#2c7020', '#8ccc44'), None, 2), ball((x + .4, -3.1, z_ + .1), r * .7, _t('#2c7020', '#8ccc44'), None, 2)], .15, 150, 1)); [s.add('d1', ball((x + a * r * .7, -3.1 + b * .4, z_ - r * .8), .17, PINK, None, 1)) for a, b in ((-.6, .2), (.3, .7), (.9, -.1))]
RB = _t('#a01c3c', '#ff5c74') # the ribbon of the opening day
s.add('d1', surf([f for f in outward([[(q * a, y0, z0), (q * b, y0, z1), (q * b, y1, z1), (q * a, y1, z0)] for q in (1, -1) for a, b, z0, z1 in ((.0, 2.9, -3.42, -3.42), (2.9, 4.02, -3.42, -2.5), (4.02, 4.02, -2.5, 2.5)) for y0, y1 in ((-.72, .1),)], (0, -.3, 0))], RB, 30), 'c')
for q in (1, -1): s.add('d1', plate([(0, .3), (q * 1.2, 1.3), (q * 2.3, 1.15), (q * 2.35, -.5), (q * 1.2, -.9), (0, -.3)], .7, RB, rot(6, 0, 0), (0, -.3, -3.75), .35), 'c'); s.add('d1', plate([(0, 0), (q * .8, -.3), (q * 1.9, -2.0), (q * 1.25, -1.95), (q * .95, -2.4)], .22, _t('#741430', '#d43c58'), rot(4, 0, 0), (0, -.4, -3.66)))
s.add('d1', ball((0, -.3, -4.0), (.52, .56, .46), RB, None, 2), 'c')
WN = [((-2.15, -2.1, -3.2), 0, .95, 1.15), ((2.15, -2.1, -3.2), 0, .95, 1.15), ((-1.75, 1.1 + .85, -3.75), 0, .7, .8), ((1.75, 1.1 + .85, -3.75), 0, .7, .8), ((0, 2.75, -3.8), 0, 1.15, 1.15), ((3.8, -1.75, -1.3), 90, .95, 1.15), ((3.8, -1.75, 1.3), 90, .95, 1.15), ((-3.8, -1.75, -1.3), -90, .95, 1.15), ((-3.8, -1.75, 1.3), -90, .95, 1.15)]
s.add('d1', plate([(-2.7, 1.3), (2.7, 1.3), (0, 4.35)], .3, MINTW, None, (0, 0, -3.52))) # the gable
for i, (c, yaw, w, h) in enumerate(WN): # nine windows, and one after the other somebody comes home
    m = rot(0, -yaw, 0); nm = f'f{i + 1}'; s.seg(nm, c)
    if i == 4: s.add(nm, lathe([(.02, -.12), (.62, -.12), (.62, .12), (.02, .12)], W, 14, c, rot(90, 0, 0), 30), 'g'); s.add('d1', ring(.74, .14, CREAM, c, rot(90, 0, 0), 14, 4)); continue
    s.add(nm, box(c, (w, h, .22), W, m), 'g'); [s.add('d1', box(tuple(Vector(c) + m @ Vector((x * w / 2 * 1.1, y * h / 2 * 1.1, -.04))), ((.18, h * 1.24, .36) if x else (w * 1.24, .18, .36)), CREAM, m)) for x, y in ((1, 0), (-1, 0), (0, 1), (0, -1))]; s.add('d1', box(tuple(Vector(c) + m @ Vector((0, 0, -.14))), (.1, h, .1), CREAM, m))
for i in range(5): a = i / 5 * math.tau + .3; c = Vector((math.sin(a) * 6.9, -3.6 + .5 * (i % 2), math.cos(a) * 6.9)); adds(s, 'd2', cone(tuple(c), .62, ORNG, CREAM, 8, rot(8 * (i % 3 - 1), a * 57, 6)))
resize(s, list(s.segs), .84, (0, 0, 0), (0, .1, 0))

# ---- the Hydraulic Hydra: its favourite toy, and nobody else may hold it
t = Asset('SoulHydra'); STEELB = _t('#1c2438', '#7888a4')
def dull(p, n, i): return mix(STEELB(p, n), rgb('#5c6c88'), .12 * (i % 3))
shatter(t, ball((0, 0, 0), 3.5, W, None, 3).bm, 18, 9, dull, '#ffd070', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 2.3, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
adds(t, 'd1', [lathe([(1.0, -6.9), (1.7, -6.7), (1.9, -5.9), (1.5, -5.0), (.9, -4.5), (.02, -4.4)], TARL, 14, (0, 0, 0), None, 30), lathe([(1.75, -6.5), (2.0, -6.4), (2.0, -5.9), (1.8, -5.8)], ORNG, 14, (0, 0, 0), None, 30)])
for i, c in enumerate((MACH, LIME, PINK, SKYB, ORNG)): # one finger from each of its heads
    a = math.radians(i * 72 + 36 + 180); o_ = Vector((math.sin(a), 0, math.cos(a))); sd = Vector((o_.z, 0, -o_.x)); P = [o_ * 1.2 + Vector((0, -5.6, 0)), o_ * 3.9 + Vector((0, -5.0, 0)), o_ * 5.2 + Vector((0, -2.2, 0)), o_ * 4.9 + Vector((0, .6, 0))]
    t.add('d1', girder(P, [1.5, 1.7, 1.6, 1.2], [.8, 1.1, 1.0, .7], c, 8, tuple(sd)), 'c'); t.add('d1', girder([P[3] - Vector((0, .3, 0)), o_ * 4.0 + Vector((0, 2.3, 0))], [1.3, .3], [.75, .2], STEEL, 2, tuple(sd)), 'c'); put(t, 'd1', pin(tuple(P[1] + o_ * .1), .55, 2.3, TARL, Matrix((sd, Vector((0, 1, 0)), sd.cross(Vector((0, 1, 0))))).transposed(), 8)); put(t, 'd1', piston(o_ * 2.0 + Vector((0, -6.5, 0)), P[2] + o_ * .7 - Vector((0, .5, 0)), .26, TARL, .55, 6))
t.add('d1', lathe([(1.5, 3.9), (1.7, 3.7), (1.2, 4.6), (.9, 5.0), (.02, 5.1)], TARL, 12, (0, 0, 0), None, 30)); L_ = [Vector((0, 5.3 + i * 1.0, 0)) for i in range(3)]
for i, c in enumerate(L_): t.add('d1', ring(.62, .2, STEEL, tuple(c), rot(0, 90 * (i % 2), 0) @ rot(90, 0, 0), 12, 5), 'c')
for i in range(9): # nine work lamps on a rail
    a = math.radians(-104 + 26 * i); c = Vector((math.sin(a) * 6.3, .3 + math.cos(a) * 6.0, .4)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c + Vector((0, 0, -.3))), (.56, .56, .42) if i % 2 else (.76, .76, .5), W, None, 2), 'g'); t.add('d1', lathe([(.02, .1), (.8 if i % 2 else 1.0, .1), (.62 if i % 2 else .8, .8), (.02, .9)], TARL, 10, tuple(c), rot(90, 0, 0), 30)); t.add('d1', faced(tuple(c - Vector((0, 0, -.06))), .62 if i % 2 else .8, GLASSL, None, 12, .1)) # the glass, as long as it is dark
t.add('d1', tube([(math.sin(a) * 6.3, .3 + math.cos(a) * 6.0, .9) for a in [math.radians(-108 + 216 * k / 12) for k in range(13)]], [.24] * 4, MACH, 6, 24, 1, V3), 'c')
for i in range(6): a = i / 6 * math.tau; c = Vector((math.sin(a) * 6.8, -2.8 + 1.1 * (i % 2), math.cos(a) * 6.8)); s_ = .75 + .3 * (i % 3) / 2; t.add('d2', rock(tuple(c), (s_ * 1.3, s_, s_ * 1.1), (CLAY, OCHRE, CONC)[i % 3], i, 9))
resize(t, list(t.segs), .82, (0, 0, 0), (0, -.1, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_dig.png', (0, 8, -46), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
fresh(); s.to_scene((7, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_dig_back.png', (-14, 14, 42), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
