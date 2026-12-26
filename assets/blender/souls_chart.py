"""The souls of the region Off the Map. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_chart.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from chart_kit import *
from chart_kit import _shape
def star_(at, r, m=None): return plate([(math.sin(i * math.pi / 4) * r * (.3 if i % 2 else 1), math.cos(i * math.pi / 4) * r * (.3 if i % 2 else 1)) for i in range(8)][::-1], .3 * r, W, m, at, .5)

# ---- the five creatures: an island that isn't on any map
s = Asset('SoulUncharted'); n = 22; q_ = random.Random(3); A = [(q_.uniform(0, 6.28), q_.uniform(.5, 1)) for _ in range(4)]
LV = [(-4.6, .9, TEALD), (-3.8, 1.9, TEALD), (-3.0, 2.8, TEAL), (-2.2, 3.55, TEAL), (-1.4, 4.1, AQUA), (-.6, 4.3, MOSS), (.2, 3.75, MOSSL), (1.0, 3.0, OCHRE), (1.8, 2.3, TERRA), (2.6, 1.6, OX), (3.4, .95, PARCHL), (4.2, 0, PARCHL)]
def rim(k, r): return [(math.sin(i / n * math.tau) * r * (1 + .1 * sum(b * math.sin(i / n * math.tau * (j + 2) + p + k * .12) for j, (p, b) in enumerate(A))), -math.cos(i / n * math.tau) * r * .92 * (1 + .1 * sum(b * math.sin(i / n * math.tau * (j + 2) + p + k * .12) for j, (p, b) in enumerate(A)))) for i in range(n)]
bm = bmesh.new(); V = []
for k, (y, r, c) in enumerate(LV[:-1]):
    for yy in (y, LV[k + 1][0]): V.append([bm.verts.new(B((x, yy, z))) for x, z in rim(k, r)])
for a_, b_ in zip(V, V[1:]): [bm.faces.new((a_[j], a_[(j + 1) % n], b_[(j + 1) % n], b_[j])) for j in range(n)]
bm.faces.new(V[0]); bm.faces.new(V[-1]); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
def col(p, nn, i=0):
    y = p[1] - (.02 if nn[1] > .5 else -.02 if nn[1] < -.5 else 0); k = max([j for j, l in enumerate(LV[:-1]) if l[0] <= y] or [0]); return t_(LV[k][2])(p, nn)
shatter(s, bm, 17, 5, col, '#fff0c0', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.4, 0), 1.9, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd2', sea_ring((0, -2.5, 0), 5.5, 5.2, 2.5, 9, TEAL, PARCHL, 0, .22, .09, .16, .14, 26, 4)) # the sea it lies in
adds(s, 'd1', rose((0, 1.0, -4.7), 2.7, rot(8, 0, 0), ((GOLD, OXD), (AQUA, TEALD)), (PARCHL, UMBER), .16, .22)); s.add('d1', ring(1.0, .16, t_(GOLD), (0, 1.0, -5.2), rot(98, 0, 0), 14, 4))
adds(s, 'd1', [plate([(0, 0), (0, 1.3), (1.8, .7)], .12, t_(OX), None, (.05, 5.5, 0)), tube([(0, 4.0, 0), (0, 6.9, 0)], [.1, .08], t_(GOLD), 5, 1, 1, V3)] + tree((-1.9, 1.9, -1.0), 2.4, .85, MOSS, 2, UMBER, 7, 3) + tree((2.3, 1.4, -.6), 2.1, .75, MOSS, 3, UMBER, 7, 3) + tree((-2.7, 1.2, .3), 1.9, .7, MOSSD, 5, UMBER, 7, 3))
for i in range(9): # nine stars to steer by
    a = math.radians(-100 + 25 * i); c = Vector((math.sin(a) * 6.5, .7 + math.cos(a) * 6.4, .3)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, star_(tuple(c), .95 if i % 2 == 0 else .68, rot(0, 0, 0)), 'g')
resize(s, list(s.segs), .9, (0, 0, 0), (0, -.4, 0))

# ---- the Anonymoose: a blank, well guarded
t = Asset('SoulAnonymoose'); EG = on_lathe([(.7, -3.0), (2.3, -2.3), (3.05, -.7), (2.95, 1.0), (2.1, 2.7), (.7, 3.7)], (0, .9, 0)); EP = [(.02, -3.1), (1.4, -2.85), (2.3, -2.3), (3.0, -.9), (2.98, .6), (2.5, 2.0), (1.5, 3.2), (.02, 3.75)]
shatter(t, lathe(EP, INK, 16, (0, .9, 0)).bm, 16, 8, lambda p, n, i: t_(PARCHL)(p, n), '#fff0c0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, .9, 0), 1.85, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0)); adds(t, 'd2', [ring(r, .07, t_(GOLD), (0, .9 + y, 0), None, 24, 3) for y, r in ((-1.7, 2.95), (-.4, 3.42), (.9, 3.3), (2.2, 2.7))] + [tube([(math.sin(a) * (r + .3), .9 + y, -math.cos(a) * (r + .3)) for r, y in EP[1:-1]], [.07] * 3, t_(GOLD), 3, 9, 1, (math.cos(a), 0, math.sin(a)), 80) for a in [math.radians(k * 45 + 22) for k in range(8)]])
for i, (d, r, cs) in enumerate((((.45, -.42, -1), .95, [MOSS, OCHRE]), ((-.5, -.12, -1), .7, [AQUA, TEAL]))): [t.add('d1', x) for x in country(lambda x, y, M=on_ball((0, .9, 0), 3.42, d, i): (M(x, y)[0], M(x, y)[1]), coast(i + 60, r, 14, .34), cs, .1, .12, INKP, 2, .5)]
FACE, MUZ, BONEA = ('#4c1420', '#a8404a'), ('#9c6c44', '#ecc898'), ('#94703c', '#e8cc94')
t.add('d1', blob([ball((0, -3.5, -.6), (2.1, 1.7, 2.2), t_(FACE)), ball((0, -4.2, -2.6), (1.7, 1.4, 1.9), t_(FACE)), ball((0, -5.0, -4.1), (1.75, 1.35, 1.5), t_(MUZ))], .2, 640, 3))
AO = [(0, -2.2), (5, -3.6), (11, -4.6), (18, -4.2), (25, -1.6), (30.5, 2.4), (37.4, 5.6), (31.6, 7.0), (31.6, 9.4), (38.0, 14.8), (30.6, 13.2), (29.6, 15.0), (33.4, 22.6), (26.0, 17.2), (24.0, 18.2), (25.2, 26.6), (19.6, 19.0), (17.2, 19.0), (16.0, 26.0), (12.4, 17.4), (10.6, 15.8), (7.4, 21.0), (6.0, 11.6), (3.0, 5.4), (0, 3.0)]; k_ = .165; TIPS = [(37.4, 5.6), (38.0, 14.8), (25.2, 26.6), (7.4, 21.0)]
AMs = rot(0, -8, 0) @ rot(8, 0, 0) @ rot(0, 0, 33); ARs = Vector((1.6, -2.7, -.5)); AP = lambda x, y, z=0: ARs + AMs @ Vector((x * k_, y * k_, z)); un = AMs @ Vector((0, 0, -1)); FLs = lambda x, y: (AP(x, y, -.2), un); tips = []
for q in (1, -1):
    f_ = (lambda sh: sh) if q > 0 else mirror; t.add('d1', f_(plate([(x * k_, y * k_) for x, y in AO], .42, t_(BONEA), AMs, tuple(ARs), .16))); t.add('d1', f_(tube([(.9, -3.3, -.5), tuple(AP(1, 0)), tuple(AP(7, 2))], [.5, .48, .3], t_(BONEA), 8, 4, 1, V3)))
    SO = [(p.x, p.y) for p in catmull([(x, y, 0) for x, y in ((6.5, -1.8), (18, -2.8), (28.6, 3.0), (28.2, 13), (17.6, 16.6), (8.8, 11), (6.5, -1.8))], 20)[:-1]]
    [t.add('d1', f_(x)) for x in (lay(FLs, grow(SO, .8), GOLD, .08, 9, .2), lay(FLs, SO, TEAL, .16, 9, .2)) ]; FL2 = lambda x, y: (AP(x, y, -.36), un)
    [t.add('d1', f_(x)) for sd, x0, y0, r, cs in (((3, 13, 7, 4.8, [MOSS, OCHRE]), (8, 23, 7, 3.8, [ROSE, TERRA])) if q > 0 else ((21, 14, 8, 5.0, [OCHRE, OX]), (27, 23.5, 6, 3.6, [MOSSL, MOSS]))) for x in country(FL2, shifted(coast(sd, r, 16, .3), x0, y0), cs, .12, .7, INKP, 9, .55)]
    t.add('d1', ball((q * .8, -4.5, -5.35), (.38, .48, .28), INK, rot(0, -q * 26, q * 18), 1)); m = rot(0, -q * 44, 0); p = Vector((q * 1.45, -3.0, -2.5)); t.add('d1', ball(tuple(p), (.52, .48, .34), '#e8a020', m, 2)); t.add('d1', ball(tuple(p + m @ Vector((0, 0, -.24))), (.25, .32, .18), INK, m, 1)); t.add('d1', tube([(q * 1.0, -2.75, -3.4), (q * 1.7, -2.4, -2.6), (q * 2.0, -2.7, -1.6)], [.16, .38, .12], t_(OXD), 6, 5, .7)); t.add('d1', tube([(q * 1.6, -3.1, .2), (q * 2.9, -3.3, .2), (q * 4.0, -4.1, .1)], [.35, .75, .05], t_(FACE), 7, 5, .45, V3))
    tips += [(q, AP(*x)) for x in TIPS]
tips = sorted([Vector((q * p.x, p.y, p.z)) for q, p in tips], key=lambda p: p.x); tips = tips[:4] + [Vector((0, 6.2, -.2))] + tips[4:]
for i, c in enumerate(tips): nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, star_(tuple(c + Vector((0, 0, -.25))), 1.15 if i == 4 else .85), 'g')
resize(t, list(t.segs), .95, (0, 0, 0), (0, -.3, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((9, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_chart.png', (0, 8, -46), (0, 5, 0), lens=44, size=(1300, 760), ground=False)
fresh(); s.to_scene((9, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_chart_back.png', (4, 14, 44), (0, 5, 0), lens=44, size=(1300, 760), ground=False)
