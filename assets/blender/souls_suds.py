"""The souls of Sudsea. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_suds.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from weather_kit import *
from suds_kit import *
from suds_kit import _t
def table(tab, y):
    for (r0, y0), (r1, y1) in zip(tab, tab[1:]):
        if y0 <= y <= y1: return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return tab[-1][0]
def fine(sh, cuts=1): bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh

# ---- the five creatures: a scallop of soap, too good to be used, so nobody ever has
s = Asset('SoulSoapShell'); H0 = Vector((0, -3.5, 0)); RIBS = 9; SPAN = 164; rows = []; NA, NV = 54, 9
def lens(a): # one slice through the shell, from the hinge to the rim and back again
    u = a / SPAN + .5; rb = .5 + .5 * math.cos((u * RIBS - .5) * math.tau); R_ = 6.3 * (1 + .035 * rb) * (1 - .06 * abs(2 * u - 1) ** 3); d = Vector((math.sin(math.radians(a)), math.cos(math.radians(a)), 0)); f, k = [], []
    for j in range(NV + 1): v = j / NV; h = 2.15 * math.sin(math.pi * (.1 + .84 * v)) ** .8 * (1 - .22 * abs(2 * u - 1) ** 2); p = H0 + d * (.45 + v * R_); f.append(p + Vector((0, 0, -h * (.86 + .2 * rb)))); k.append(p + Vector((0, 0, h * (.66 + .14 * rb))))
    return f + k[::-1]
rows = [lens(-SPAN / 2 + SPAN * i / NA) for i in range(NA + 1)]; G = [[q for q in r] for r in rows]; n_ = len(G[0]); F = [[G[i][j], G[i][(j + 1) % n_], G[i + 1][(j + 1) % n_], G[i + 1][j]] for i in range(NA) for j in range(n_)] + [G[0], G[-1]]
SB = surf(F, W, 50); bmesh.ops.recalc_face_normals(SB.bm, faces=SB.bm.faces)
if SB.bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(SB.bm, faces=SB.bm.faces)
def pearly(p, n, i): d = Vector(p) - H0; a = math.degrees(math.atan2(d.x, d.y)); rb = .5 + .5 * math.cos(((a / SPAN + .5) * RIBS - .5) * math.tau); v = d.length / 6.8; c = mix(rgb('#c83c78'), rgb('#ffb49c'), smooth(.15, .95, v)); c = mix(c, rgb('#b88cf0'), .5 * smooth(.55, 0, v)); return mix(tuple(x * .72 for x in c), tuple(min(1, x * 1.06) for x in c), .25 + .6 * rb + .25 * n[1] - .1 * n[2])
shatter(s, SB.bm, 16, 11, pearly, '#ffe0ec', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.3, 0), (2.4, 2.2, 1.2), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
q = random.Random(3); HP = [(-3.6, -4.3, .1, 1.25), (-2.2, -4.5, -1.0, 1.4), (-.7, -4.7, -1.5, 1.4), (.9, -4.6, -1.4, 1.45), (2.3, -4.5, -.9, 1.35), (3.7, -4.3, .2, 1.2), (2.2, -4.5, 1.3, 1.4), (0, -4.6, 1.7, 1.5), (-2.2, -4.5, 1.3, 1.4), (0, -4.7, 0, 1.6)]
s.add('d1', suds(HP, .24, 900, FOAMB, FOAM, 1)); adds(s, 'd1', fizz([(-4.4, -3.4, -.5, .42), (-2.9, -3.2, -1.7, .5), (1.6, -3.3, -2.3, .55), (3.2, -3.1, -1.4, .4), (4.5, -3.5, -.2, .5), (-.6, -3.4, -2.6, .38), (2.6, -3.0, 1.8, .5), (-2.4, -3.0, 1.9, .55), (.4, -3.1, 2.8, .45)], 2, 2))
for i in range(9): # nine pearls round the rim
    a = math.radians(-100 + 25 * i); c = Vector((math.sin(a) * 6.2, -.9 + math.cos(a) * 5.5, 0)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); s.add(nm, ball(tuple(c), .62 if i % 2 else .8, W, None, 2), 'g')
for x, y, z, r in ((-5.2, 5.2, .4, .75), (5.4, 4.9, -.4, .95), (6.3, -4.6, .2, .6), (-6.3, -4.4, -.3, .7)): put(s, 'd2', bubble((x, y, z), r))
resize(s, list(s.segs), .9, (0, 0, 0), (0, .5, 0))

# ---- The Rubber Duchess: the egg she came out of. It had its hair done too
t = Asset('SoulDuchess'); EP = [(.02, -4.3), (1.5, -4.05), (2.6, -3.2), (3.25, -1.9), (3.4, -.6), (3.2, .9), (2.6, 2.2), (1.7, 3.1), (.7, 3.55), (.02, 3.6)]
def rubber(p, n, i): return mix(rgb('#c87804'), rgb('#ffe044'), .5 + .42 * n[1] - .16 * n[2])
shatter(t, fine(lathe(EP, W, 18, (0, 0, 0), None, 70)).bm, 17, 5, rubber, '#fff2b0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, -.4, 0), (2.0, 2.4, 2.0), W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
WG = [(0, 3.7, .3, (2.7, 1.5, 2.6)), (0, 5.1, .4, (2.4, 1.6, 2.2)), (0, 6.3, .4, (1.6, 1.0, 1.5)), (1.5, 4.1, -1.2, 1.25), (-1.5, 4.1, -1.2, 1.25), (0, 4.4, -1.7, 1.25), (1.8, 5.2, -.2, 1.15), (-1.8, 5.2, -.2, 1.15), (.9, 5.7, -1.2, 1.05), (-1.0, 5.6, -1.2, 1.1), (1.4, 5.0, 1.3, 1.2), (-1.4, 5.0, 1.3, 1.2), (0, 4.0, 1.9, 1.4)]
t.add('d1', suds(WG, .22, 1100, None, FOAM, 1)); adds(t, 'd1', fizz([(1.9, 6.0, -1.1, .3), (-1.4, 6.6, -.8, .34), (-2.6, 4.6, -1.0, .36), (2.7, 4.3, -1.1, .3), (.3, 5.6, -2.2, .3), (1.6, 6.4, .9, .34), (-2.3, 5.9, .8, .3)], 5, 2))
t.add('d1', tube([(math.sin(a) * 2.95, 2.85, -math.cos(a) * 2.95) for a in [i / 24 * math.tau for i in range(25)]], [.3] * 4, CORAL, 6, 40, 1, (0, 1, 0)))
for q_ in (1, -1):
    t.add('d1', plate([(0, .22), (q_ * .7, .92), (q_ * 1.6, .86), (q_ * 1.7, -.32), (q_ * .8, -.72), (0, -.22)][::q_], .6, CORAL, rot(10, 0, 0), (0, 3.1, -3.25), .35))
    for x, y, r, L, c in ((3.75, 2.5, 1.12, 2.6, LILA), (4.05, .55, .92, 2.2, CORAL), (3.85, -1.05, .74, 1.8, LILA)): adds(t, 'd1', roll((q_ * x, y, -.3), r, L, rot(0, -q_ * 12, 0) @ rot(0, 0, 0 if q_ > 0 else 180), c, 12))
t.add('d1', ball((0, 3.12, -3.5), (.45, .5, .4), CORALD, None, 2))
HU = [(-1.75, .7, .1), (-1.4, 0, .5), (-.5, -.36, .68), (.6, -.36, .68), (1.35, -.1, .56), (1.7, .35, .42)]; S0 = Vector((0, 7.35, .2)); RW = [[S0 + Vector((x * w, y, z)) for x, y in ((-1, .9 if i in (0, 5) else .68), (-.86, k + (.68 - k) * .35), (0, k), (.86, k + (.68 - k) * .35), (1, .9 if i in (0, 5) else .68))] for i, (z, k, w) in enumerate(HU)]
SH = surf(outward([[RW[i][j], RW[i][j + 1], RW[i + 1][j + 1], RW[i + 1][j]] for i in range(5) for j in range(4)], tuple(S0 + Vector((0, .4, 0)))) + [f for f in outward([[RW[i][0], RW[i][4], RW[i + 1][4], RW[i + 1][0]] for i in range(5)], tuple(S0 - Vector((0, 3, 0))))], RASP, 40); t.add('d1', SH)
t.add('d1', rod(S0 + Vector((0, .3, 0)), S0 + Vector((0, 3.1, 0)), .1, PATENT, 5))
for y0, y1, w in ((.9, 1.9, 1.25), (2.0, 2.75, .85)): adds(t, 'd1', towel(lambda u, v, y0=y0, y1=y1, w=w: S0 + Vector(((u - .5) * 2 * w, y1 + (y0 - y1) * v, -.42 * math.sin(math.pi * v) - .12)), [(0, .34, CORAL), (.34, .66, IVOR), (.66, 1, CORAL)], 4, .04, 0, None, 0, 1))
BS = [(math.cos(a) * 2.9, -4.7, math.sin(a) * 2.9, 1.3 + .15 * (i % 2)) for i, a in enumerate([j / 9 * math.tau for j in range(9)])]; t.add('d1', suds(BS + [(0, -4.9, 0, 1.6)], .26, 700, FOAMB, FOAM, 1)); adds(t, 'd1', fizz([(3.6, -3.7, -1.6, .4), (-3.4, -3.6, -1.8, .46), (1.4, -3.7, -3.6, .4), (-2.0, -3.8, 3.4, .4), (3.4, -3.6, 1.9, .42)], 7, 2))
for i in range(9): # her pearls
    a = math.radians(-72 + 18 * i); y = -.7 - 1.55 * math.cos(a) ** 1.4; r = table([(r_, h_) for r_, h_ in EP], y) + .36; c = Vector((math.sin(a) * r, y, -math.cos(a) * r)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, ball(tuple(c), .4 + .2 * math.cos(a), W, None, 2), 'g')
for x, y, z, r in ((-5.3, 4.4, .6, .8), (5.5, 5.4, 0, 1.0), (5.2, -3.6, -.6, .66), (-5.4, -2.9, -.3, .9)): put(t, 'd2', bubble((x, y, z), r))
resize(t, list(t.segs), .8, (0, 0, 0), (0, -.9, 0))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_suds.png', (0, 8, -46), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
fresh(); s.to_scene((7, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_suds_back.png', (4, 14, 44), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
