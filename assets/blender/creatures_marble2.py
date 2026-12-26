"""The Marble Run's two strongest and its boss.   sh tools/blender.sh creatures_marble2.py [-- look back Buckshot]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from marble_kit import *
from marble_kit import _t, _shape
out = {}
BG = (.66, .8, .86)
both = lambda q, v: (q * v[0], v[1], v[2])

# ------------------------------------------------------------------ Buckshot: a roebuck with a slingshot on its head. Hits everything but what it aims at
from mathutils.bvhtree import BVHTree
BCK, BCKD, WHT = _t('#a83c14', '#ff9450'), _t('#6c2418', '#c05c34'), _t('#c4a47c', '#fbecd0')
c = Asset('Buckshot').seg('body', (0, 9.2, 0)).seg('neck', (0, 10.0, -3.4), 'body').seg('head', (0, 13.4, -5.2), 'neck').seg('sling', (0, 19.6, -5.3), 'head').seg('shot', (0, 17.7, -1.9), 'head').seg('tail', (0, 10.4, 5.4), 'body').seg2('ear', (1.35, 14.4, -5.0), 'head')
for a, h, k in (('F', (1.3, 8.6, -3.2), (1.4, 4.7, -2.7)), ('B', (1.4, 8.9, 3.9), (1.6, 5.2, 4.9))): c.seg2('leg' + a, h).seg2('shin' + a, k, 'leg' + a)
bd = blob([tube([(0, 9.4, -4.2), (0, 9.5, -2.2), (0, 9.7, .6), (0, 9.9, 3.2), (0, 9.7, 5.2)], [1.6, 2.0, 1.85, 2.05, 1.35], BCK, 14, 12, 1, (1, 0, 0)), ball((0, 8.5, .2), (1.45, 1.35, 3.6), WHT), ball((0, 9.7, 4.9), (1.35, 1.35, 1.1), WHT)], .19, 1000, 2, .15); c.add('body', bd)
nk = blob([tube([(0, 9.6, -3.2), (0, 11.4, -4.3), (0, 13.4, -5.2)], [1.75, 1.3, 1.1], BCK, 12, 7, 1, (1, 0, 0)), ball((0, 10.7, -4.9), (.95, 1.7, .9), WHT)], .18, 460, 2, .15); c.add('neck', nk); adds(c, 'neck', turned([(1.28, -.3), (1.5, -.26), (1.5, .26), (1.28, .3)], [(0, SKYB)], 16, (0, 12.0, -4.6), rot(-28, 0, 0), 30)); put(c, 'neck', [(x, 'c') for x in bell_((0, 11.3, -5.95), .62, rot(-6, 0, 0), 10)])
c.add('head', blob([ball((0, 14.1, -5.7), (1.4, 1.35, 1.5), BCK), tube([(0, 13.9, -6.2), (0, 13.3, -7.9), (0, 13.05, -8.8)], [1.15, .78, .66], BCK, 12, 5, 1, (1, 0, 0)), ball((0, 12.95, -8.3), (.66, .5, .8), WHT)], .13, 760, 2, .1)); c.add('head', ball((0, 13.45, -9.3), (.44, .32, .24), INKM, None, 2), 'c'); c.add('head', tube([(-.42, 12.95, -9.1), (0, 12.8, -9.3), (.42, 12.95, -9.1)], [.04, .08, .04], INKM, 4, 5))
tr = BVHTree.FromBMesh(bd.bm)
def spot(o, d, r): # white spots, painted on; they lie on the skin
    h = tr.ray_cast(B(o), B(d).normalized())
    if h[0]: p, nn = Vector(R(h[0])), Vector(R(h[1])); c.add('body', lathe([(.02, 0), (r, 0), (r * .8, .07), (.02, .09)], WHT, 9, tuple(p), turn_to(nn), 20))
for q, s in ((1, 'R'), (-1, 'L')):
    for y, z, r in ((10.9, -2.0, .36), (10.2, -.6, .32), (11.1, .4, .38), (10.1, 1.4, .34), (11.2, 2.5, .36), (10.2, 3.2, .34), (9.6, -2.6, .3)): spot((q * 6, y + .5, z), (-q, -.12, 0), r)
    put(c, 'head', bead(both(q, (1.16, 14.3, -6.5)), .4, rot(0, -q * 50, 0))); c.add('head', tube([both(q, (.86, 14.86, -7.05)), both(q, (1.32, 14.86, -6.6)), both(q, (1.6, 14.6, -6.0))], [.05, .12, .05], INKM, 4, 5)); c.add('head', ball(both(q, (.5, 13.4, -9.05)), .1, INKM, None, 1))
    er = lambda k, col, dz=0: plate([(q * x * k, y * k) for x, y in ((-.42, 0), (.42, 0), (.85, 1.3), (.5, 2.5), (0, 3.0), (-.5, 2.4), (-.8, 1.3))][::q], .3 if k == 1 else .1, col, rot(8, q * 26, -q * 62), tuple(Vector(both(q, (1.2, 14.5, -5.0))) + rot(8, q * 26, -q * 62) @ Vector((0, .25 * (k < 1), dz))), .2); c.add('ear' + s, er(1, BCK)); c.add('ear' + s, er(.72, PINKW, -.16))
    # the fork
    c.add('head', tube([both(q, (.5, 15.0, -5.4)), both(q, (.9, 16.2, -5.4)), both(q, (2.7, 17.4, -5.5)), both(q, (3.2, 19.6, -5.6))], [.55, .5, .46, .4], WALNUT, 9, 10, 1, V3)); c.add('head', tube([both(q, (1.9, 16.7, -5.5)), both(q, (2.2, 17.2, -6.6)), both(q, (2.3, 18.2, -7.0))], [.32, .26, .08], WALNUT, 7, 5)); adds(c, 'head', turned([(.02, 0), (.58, 0), (.62, .3), (.62, .8), (.5, 1.0), (.02, 1.05)], [(0, SUNY)], 11, both(q, (3.2, 19.3, -5.6)), None, 30)); c.add('head', ball(both(q, (3.22, 20.6, -5.6)), .42, TOM, None, 2))
    A0_ = Vector(both(q, (3.2, 19.6, -5.3))); PC = Vector((0, 17.7, -1.7)); c.add('sling', bar(tuple(A0_), tuple(PC + Vector((q * .75, 0, 0))),   .2, TOM, .72))
    for a, H, K, F_ in (('F', (1.3, 9.0, -3.3), (1.4, 4.7, -2.7), (1.4, .9, -3.2)), ('B', (1.4, 9.4, 3.8), (1.6, 5.2, 4.9), (1.6, .9, 3.9))):
        H, K, F_ = both(q, H), both(q, K), both(q, F_); b_ = a == 'B'; c.add('leg' + a + s, ball(H, (1.15, 1.35, 1.45) if b_ else (.92, 1.1, 1.05), BCK, None, 2)); c.add('leg' + a + s, tube([H, tuple(Vector(H).lerp(Vector(K), .5) + Vector((q * .12, 0, -.45 if b_ else .1))), K], [1.2 if b_ else .9, .82 if b_ else .64, .46], BCK, 10, 5, 1, V3)); c.add('leg' + a + s, peg(tuple(Vector(H) + Vector((q * 1.02, -.3, 0))), .36, (q, 0, 0), SUNY, .2, 10))
        c.add('shin' + a + s, ball(K, .56, SKYB, None, 2)); c.add('shin' + a + s, tube([K, F_], [.42, .38], BCK, 8, 2, 1, V3)); adds(c, 'shin' + a + s, turned([(.02, 0), (.74, 0), (.52, .95), (.6, 1.0), (.6, 1.35), (.4, 1.4)], [(0, INKM), (2, WHT)], 10, (F_[0], 0, F_[2]), None, 40))
SD = (PC - Vector((0, 19.6, -5.3))).normalized(); SM = turn_to(SD); adds(c, 'sling', turned([(.02, -.9), (.8, -.6), (1.15, .1), (1.02, .16), (.7, -.4), (.02, -.65)], [(0, LEATH), (3, WALNUTD)], 12, tuple(PC + Vector((0, .15, 0))), rot(-12, 0, 0), 40))
put(c, 'shot', marble((0, 18.5, -1.75), 1.28, 'sun', shine=False)); c.segs['shot']['pivot'] = (0, 18.5, -1.75)
c.add('tail', blob([ball((0, 10.7, 5.9), (.75, .95, .6), WHT), ball((0, 11.3, 6.4), (.5, .8, .45), WHT)], .16, 170, 1)); out['Buckshot'] = c

# ------------------------------------------------------------------ Nautiloop: its shell is one long shaving of wood, and marbles roll through it to the middle and are never seen again
CEN, R0, FALL, TURNS, A0 = Vector((0, 13.0, 3.0)), 8.8, .53, 1.75, 24
def rad(u): return R0 * FALL ** (u * TURNS)
def onsp(u, k=0.0, x=0.0): a = math.radians(A0) + u * TURNS * math.tau; r = rad(u) + k; return CEN + Vector((x, math.sin(a) * r, -math.cos(a) * r))
n = Asset('Nautiloop').seg('shell', tuple(CEN)).seg('head', (0, 10.4, -3.4), 'shell').seg('armA', (0, 9.6, -5.6), 'head').seg('armB', (0, 9.0, -5.2), 'head').seg('armC', (0, 8.6, -4.4), 'head')
CRM, FLM = _t('#c0a47c', '#fbecd0'), _t('#b4341c', '#ff8458')
def ribbon(th, wf, cols, N=85):
    """The shell: one strip along the spiral, a little round on its outside. The points on its back lie a step further on than those at the sides, so its stripes run in arrows, like the flames of a nautilus."""
    pts, F = [], []
    for i in range(N):
        w_ = wf(i / (N - 1)) / 2; row = [(0, -.5, -1), (0, .5, -1), (1, .5, -.5), (1, .5, .5), (0, .5, 1), (0, -.5, 1)]
        for on, o_, x in row: u = min(1, max(0, i + 1.7 * on * (0 < i < N - 1)) / (N - 1)); pts.append(onsp(u, o_ * th + .2 * w_ * on, x * w_))
    C_ = lambda i, j: (2, 0, 0, 0, 2, 1)[j] if j in (0, 4, 5) or i < 9 or i % 7 > 2 else 3
    for i in range(N - 1):
        for j in range(6): F.append(([i * 6 + j, i * 6 + (j + 1) % 6, i * 6 + 6 + (j + 1) % 6, i * 6 + 6 + j], C_(i, j)))
    F += [(list(range(6)), 2), ([(N - 1) * 6 + x for x in range(5, -1, -1)], 2)]; s = skin(pts, F, [lambda p, nn, k, c=c: c(p, nn) for c in cols], None, 50)
    if s.bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(s.bm, faces=s.bm.faces); s.bm.normal_update()
    return s
n.add('shell', ribbon(.55, lambda u: 4.7 - 2.1 * u ** .6, (CRM, BEECH, TOM, FLM)))
hub = rad(1) - .1; adds(n, 'shell', turned([(.02, -1.6), (hub * .5, -1.6), (hub * .5, -1.45), (hub, -1.3), (hub, 1.3), (hub * .5, 1.45), (hub * .5, 1.6), (.02, 1.6)], [(0, SUNY), (2, TOM), (5, SUNY)], 18, tuple(CEN), rot(0, 0, 90), 30))
for i, k in enumerate(('blue', 'sun', 'violet', 'green', 'rose', 'sea', 'red')): u = .06 + i * .13; n.seg(f'm{i}', tuple(onsp(u, -1.45)), 'shell'); put(n, f'm{i}', marble(tuple(onsp(u, -1.45)), 1.15, k, rot(10, 0, 74), True, shine=False))
HOOD, SKN, SKND = _t('#8c2c24', '#e87850'), _t('#c86c50', '#ffc4a0'), _t('#a4442c', '#f0906c')
def hoodc(p, nn): return mix(HOOD(p, nn), CRM(p, nn), smooth(.2, .3, noise.noise(Vector(p) * 1.15 + Vector((3, 1, 5)))))
n.add('head', blob([ball((0, 11.9, -3.2), (2.35, 1.5, 3.1), hoodc, rot(24, 0, 0)), ball((0, 10.5, -2.6), (2.25, 1.9, 2.4), SKN), ball((0, 9.7, -4.4), (1.9, 1.5, 1.5), SKN)], .2, 1000, 2, .15))
for q in (1, -1):
    m = rot(6, -q * 52, 0); e = Vector((q * 1.95, 10.75, -4.6)); n.add('head', ball(tuple(e), (1.02, 1.02, .6), SUNY, m, 2), 'c'); n.add('head', ball(tuple(e + m @ Vector((0, 0, -.42))), (.74, .74, .3), CRM, m, 2)); n.add('head', ball(tuple(e + m @ Vector((0, -.06, -.7))), (.34, .3, .1), INKM, m, 2), 'c'); n.add('head', ball(tuple(e + m @ Vector((0, .42, -.12))), (1.12, .74, .72), HOOD, m, 2)) # looks as if it had seen a great many marbles
adds(n, 'head', funnel((0, 9.2, -3.0), 1.2, 2.9, SUNY, TOM, BEECHD, 12, .4, rot(146, 0, 0)))
rnd = random.Random(8)
for g_, y0, z0, cnt, L, dy in (('armA', 9.9, -5.5, 5, 6.6, .1), ('armB', 9.2, -5.4, 6, 7.4, -.55), ('armC', 8.7, -4.8, 5, 6.0, -1.0)):
    for i in range(cnt):
        x = (i / (cnt - 1) - .5) * 2; l = L * (1 - .2 * abs(x)) * rnd.uniform(.88, 1.08); p0 = Vector((x * 1.35, y0 - .1 * x * x, z0 + .5 * abs(x))); d = Vector((x * .62, dy, -.85)).normalized(); p1 = p0 + d * l * .4 + Vector((0, .25, 0)); p2 = p0 + d * l * .78 + Vector((x * .5, -1.1, 0)); p3 = p2 + Vector((x * .9, -.5 - .3 * (i % 2), -.9)); p4 = p3 + Vector((x * .15, .85, -.7))
        n.add(g_, tube([p0, p1, p2, p3, p4], [.4, .32, .25, .2, .1], SKN if i % 2 else SKND, 6, 11, 1, (.2, 0, 1))); n.add(g_, ball(tuple(p4), .24, SUNY if i % 2 else CRM, None, 1))
for k_ in ('head', 'armA', 'armB', 'armC'): # under the lip of the shell
    for L_ in n.segs[k_]['mats'].values():
        for sh in L_:
            f0 = sh.color; bmesh.ops.translate(sh.bm, verts=sh.bm.verts, vec=B((0, 1.7, -1.5))); sh.color = (lambda f0: lambda p, nn: f0((p[0], p[1] - 1.7, p[2] + 1.5), nn))(f0)
    n.segs[k_]['pivot'] = tuple(Vector(n.segs[k_]['pivot']) + Vector((0, 1.7, -1.5)))
out['Nautiloop'] = n
exec(compile((pathlib.Path(__file__).parent / 'creatures_marble_boss.py').read_text(), 'creatures_marble_boss.py', 'exec'))
finish(out, dict(Buckshot=21, Nautiloop=22, Rampage=66), sys.argv, BG)
