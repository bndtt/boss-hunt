"""The souls of Leviathan Trench. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_trench.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from trench_kit import *
from trench_kit import _t, _shape
SK, SKL, SKD = _t('#1c2c5c', '#4c78b0'), _t('#34548c', '#84b0d8'), _t('#101838', '#30447c')
def at_seg(a, nm, at):
    """Moves a finished segment of shatter() to its place."""
    for n in nm:
        a.segs[n]['pivot'] = tuple(Vector(a.segs[n]['pivot']) + at)
        for L in a.segs[n]['mats'].values():
            for sh in L:
                for v in sh.bm.verts: v.co += B(at)
                sh.color = (lambda p, n_, f=sh.color: f(tuple(Vector(p) - at), n_))

# ---- the five creatures: a pearl that lies there far too easily. Nine lights wait along the lip of what is under it
s = Asset('SoulFalsePearl'); C0 = Vector((0, 1.0, -.2)); PEA = _t('#5c9cac', '#e4f8f0')
shatter(s, ball((0, 0, 0), 2.65, W, sub=3).bm, 18, 5, lambda p, n, i: mix(PEA(p, n), rgb('#b88cd0'), .16 * (i % 3)), '#a8f4e4', .9); at_seg(s, list(s.segs), C0)
s.seg('core', tuple(C0)); s.add('core', ball(tuple(C0), 1.6, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
RZ = lambda a, r_, y: Vector((math.sin(a) * r_, y, -math.cos(a) * r_ * .92))
s.add('d1', lathe([(.02, -5.0), (2.4, -5.0), (3.9, -4.0), (4.6, -2.7), (4.7, -2.0), (4.1, -1.8), (3.4, -2.6), (.02, -3.4)], lambda p, n: (GUMS if math.hypot(p[0], p[2]) < 4.05 and p[1] > -3.6 else SK)(p, n), 20, (0, 0, 0), None, 34))
SQ = [P3('#1c2c5c', '#4c78b0', '#94c0e0'), P3('#142048', '#34548c', '#6c98c8'), P3('#144450', '#2c8c94', '#78d0c0')]
for row, (y, r_) in enumerate(((-3.0, 4.35), (-3.8, 3.8), (-4.5, 2.9))): n = 18 - 3 * row; s.add('d1', locks([(RZ((j + .5 * (row % 2)) / n * math.tau, r_, y), Vector((math.sin((j + .5 * (row % 2)) / n * math.tau) * .5, -1, -math.cos((j + .5 * (row % 2)) / n * math.tau) * .5)), Vector((math.sin((j + .5 * (row % 2)) / n * math.tau), 0, -math.cos((j + .5 * (row % 2)) / n * math.tau))), 1.7, 1.4, -.06, (j * 3 + row) % 3, .26) for j in range(n)], SQ))
for i in range(14): # teeth, the long ones to both sides of what they guard
    a = (i + .5) / 14 * math.tau; f = abs(math.sin(a)); L = 1.9 + 2.7 * f + (.5 if i % 2 else 0); p = RZ(a, 4.35, -1.95); o_ = Vector((math.sin(a), 0, -math.cos(a) * .92)); s.add('d1', fang(p, UP + o_ * .28, L, .42, GLASS, o_ * -1.1, 6, 6), 'c')
for i, a in enumerate([(-1) ** k * 17 * ((k + 1) // 2) for k in range(9)]): a = math.radians(a); p = RZ(a, 4.86, -2.55); o_ = Vector((math.sin(a), .1, -math.cos(a))); nm = f'f{i + 1}'; s.seg(nm, tuple(p)); O, t_ = lens(p + o_ * .06, o_, .5, .7, 7); s.add('d1', _shape([facing([q + (q - p) * .5 - o_ * .12, O[(k + 1) % 7] + (O[(k + 1) % 7] - p) * .5 - o_ * .12, p + o_ * .22], o_) for k, q in enumerate(O)], PIT)); s.add(nm, _shape([facing([q, O[(k + 1) % 7], t_], o_) for k, q in enumerate(O)], W), 'g')
s.add('d1', tube([(0, -3.2, 3.9), (0, .8, 5.2), (0, 4.8, 4.2), (0, 6.6, .8), (0, 5.4, -2.0)], [.62, .42, .3, .22, .16], SKL, 7, 16, 1, (1, 0, 0))); s.add('d1', lathe([(.02, 1.0), (.5, .7), (.75, .1), (.55, -.5), (.02, -1.0)], W, 7, (0, 4.7, -2.3), None, 30), 'g'); s.add('d1', locks([(Vector((math.cos(a) * .3, 5.3, -2.3 + math.sin(a) * .3)), (math.cos(a), -.5, math.sin(a)), (math.cos(a), .6, math.sin(a)), 1.8, .55, -.3, i % 3, .3) for i, a in enumerate([k / 6 * math.tau for k in range(6)])], SQ))
for i in range(6): # snow that never reached the ground
    a = i / 6 * math.tau; c = Vector((math.sin(a) * 6.6, -1.5 + 2.4 * (i % 3), math.cos(a) * 6.6)); s.add('d2', rock(tuple(c), (.8, .8, .8), _t('#8cacb8', '#e4f4f4'), i, 7))
resize(s, list(s.segs), .84, (0, 0, 0), (0, -.1, 0))

# ---- the Leviathan: his head, and the nine lights are his eyes
t = Asset('SoulLeviathan'); C1 = Vector((0, -1.7, -2.0)); SEA = _t('#0c8c84', '#8cf0d0')
shatter(t, ball((0, 0, 0), 2.3, W, sub=3).bm, 18, 7, lambda p, n, i: mix(SEA(p, n), rgb('#1454a0'), .2 * (i % 3)), '#b0fce8', .8); at_seg(t, list(t.segs), C1)
t.seg('core', tuple(C1)); t.add('core', ball(tuple(C1), 1.4, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
HM, HA, HS = rot(-4, 0, 0), Vector((0, 1.0, 1.6)), .80; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda T, mt='m': [t.add('d1', at_h(x), q) for y, q in (T if isinstance(T, list) else [(T, mt)]) for x in (y, mirror(y))]; X = lambda sh, mt='m': t.add('d1', at_h(sh), mt)
LH = [[(0, 1.2, -7.4), (.6, 1.05, -7.3), (1.15, .6, -7.1), (1.35, 0, -6.9), (1.15, -.55, -6.8), (0, .2, -6.8)], [(0, 2.2, -6.2), (.95, 2.0, -6.0), (1.9, 1.2, -5.7), (2.2, .2, -5.5), (1.95, -.75, -5.4), (0, .8, -5.4)], [(0, 2.8, -3.7), (1.3, 2.7, -3.6), (2.8, 2.1, -3.4), (3.6, .5, -3.2), (3.3, -1.0, -3.1), (0, 1.8, -3.1)], [(0, 3.7, -1.6), (1.7, 3.6, -1.5), (3.4, 2.9, -1.3), (4.5, .7, -1.1), (4.0, -1.3, -1.0), (0, 1.8, -1.0)], [(0, 4.0, 1.6), (1.9, 3.8, 1.6), (3.8, 2.8, 1.8), (4.8, .5, 1.9), (4.2, -1.9, 1.9), (0, -1.0, 1.7)]]
FLH = _t('#3c1c50', '#7c3c88'); X(carved(LH, [SK, SKL, SKD, FLH], lambda i, j: 3 if j == 4 else 2 if j == 3 else 1 if j == 0 else 0, 20))
for i, (z, y, w_) in enumerate(((-6.9, 1.75, .8), (-5.4, 2.5, 1.1), (-3.6, 3.3, 1.35), (-1.7, 4.05, 1.7))): X(carved([[(0, y - .3, z - 1.0), (w_ * .3, y - .4, z - .9), (0, y - .8, z - .8)], [(0, y + .35, z), (w_, y - .25, z + .1), (0, y - .6, z)], [(0, y + 1.1, z + 1.3), (w_ * .8, y + .2, z + 1.2), (0, y - .2, z + 1.0)]], [_t('#24405c', '#7ca4b8'), SKL], lambda a, j, i=i: i % 2, 22))
H(tube([(.8, 1.3, -7.0), (2.0, 1.95, -5.6), (3.0, 2.75, -4.0), (4.1, 3.8, -2.2), (5.0, 5.6, -.2)], [.14, .42, .52, .56, .05], SKL, 6, 11, .8, (0, 1, 0), 22))
for x, z, L in ((.4, -6.9, 1.4), (1.2, -6.5, 3.2), (1.9, -5.2, 1.6), (2.5, -3.9, 2.1), (3.1, -2.6, 1.4)): H(fang((x, -.5, z), (.08, -1, -.05), L, .32 if L > 2 else .25, GLASS, (0, 0, .3), 5, 4), 'c')
JL = Limb([(4.0, -1.6, 1.2), (5.4, -4.0, -.4), (5.4, -5.9, -2.8), (4.0, -6.9, -5.0), (2.2, -6.8, -6.8)], [1.4, 1.5, 1.2, .9, .1], (0, 1, 0), 1.1, 9); H(skin_(JL, 0, 1, 7, SK, 9)); H(scales(JL, .02, .9, 7, 6, 1.6, lambda i, j: 2 if (i * 2 + j) % 7 == 0 else (i + j) % 2, SQ, -96, 74, .18, 5))
for u, L in ((.36, 1.7), (.52, 2.6), (.68, 1.6), (.84, 3.4)): p = JL.pos(u); v_ = Vector((-.2, 1, -.05)); H(fang(p + v_ * JL.r(u) * .8, v_, L, .32 if L > 2 else .25, GLASS, (0, 0, .3), 5, 4), 'c')
U = [.12 + .2 * i for i in range(5)]; H(fin([JL.pos(u) + Vector((-.4, -.4, 0)) for u in U], [Vector((0, JL.pos(u).y - 1.1 * math.sin(math.pi * (.15 + .7 * i / 4)), JL.pos(u).z + .3)) for i, u in enumerate(U)], (MB('#3c1c50', '#7c3488', '#a45ca0'), MB('#0c1c40', '#1c5c84', '#48b8ac')), SKL, .18, 0, (0, -.3, 0), 3, .06, side=(0, 1, 0)))
HRN = lambda p0, L: (lambda p, n: mix(_t('#94805c', '#f4e4b8')(p, n), _t('#24303c', '#5c7480')(p, n), smooth(0, 1, (Vector(p) - Vector(p0)).length / L * 1.5 - .25)))
for P, r0 in (([(1.2, 3.6, .8), (2.4, 5.4, 1.8), (3.2, 7.2, 1.8), (2.8, 8.8, .6)], .8), ([(2.8, 3.0, 1.0), (5.2, 4.6, 2.0), (7.0, 6.0, 1.8), (7.8, 8.0, .4)], .95), ([(4.2, 1.2, 1.2), (6.8, 1.6, 2.0), (8.8, 2.4, 1.2), (9.6, 4.4, -.6)], .95)):
    L = Limb(P, [r0, r0 * .85, r0 * .55, .04], (0, 0, 1), 1, 8); H(tube(P, [r0, r0 * .85, r0 * .55, .04], HRN(P[0], (Vector(P[-1]) - Vector(P[0])).length), 8, 10, 1, (0, 0, 1), 34)); [H(ring(L.r(u) * 1.04, r0 * .13, _t('#5c4c38', '#b09868'), tuple(L.pos(u)), turn_to(L.frame(u)[0]), 8, 4, 30)) for u in (.1, .22, .34)]
EY = [(0, 1.95, -6.35, .5, 0)] + [(q * x, y, z, r_, q * yw) for x, y, z, r_, yw in ((2.3, 1.05, -5.15, .5, -38), (2.95, 1.5, -3.85, .62, -34), (3.6, 2.05, -2.35, .74, -30), (4.25, 2.8, -.8, .56, -30)) for q in (1, -1)]
for i, (x, y, z, r_, yw) in enumerate(EY): # the ninth sits in the middle of his brow
    m = HM @ rot(0, yw, 0); c = Vector((x, y + (.75 if not i else 0), z + (.35 if not i else 0))); X(ball(tuple(c), r_ * 1.16, PIT, None, 2), 'c'); X(ring(r_ * 1.1, r_ * .28, SKD, tuple(c + rot(0, yw, 0) @ Vector((0, 0, -.3 * r_))), rot(0, yw, 0) @ rot(90, 0, 0), 9, 5, 24)); c2 = HA + HM @ (c * HS); nm = f'f{i + 1}'; t.seg(nm, tuple(c2)); t.add(nm, lathe([(.02, 1.42), (.6, 1.2), (.88, .85), (.02, .4)], W, 9, (0, 0, 0), None, 30), 'g'); sh = t.segs[nm]['mats']['g'][-1]
    for v in sh.bm.verts: v.co = B(c2 + m @ rot(-90, 0, 0) @ (Vector(R(v.co)) * r_ * HS))
for i in range(5): a = i / 5 * math.tau; c = Vector((math.sin(a) * 7.4, 2.0 * math.sin(i * 2.4), math.cos(a) * 7.4)); t.add('d2', locks([(c + Vector((0, .3 * k, 0)), (math.cos(a) * .6, 1 - .5 * k, -math.sin(a) * .6), (math.sin(a), 0, math.cos(a)), 2.0, 1.3, .1, (i + k) % 3, .3) for k in range(2)], SQ))
resize(t, list(t.segs), .72, (0, 0, 0), (0, -.1, .6))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_trench.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_trench_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
