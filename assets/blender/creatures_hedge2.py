"""The Hedge Fund's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_hedge2.py [-- look back Yewnicorn]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from hedge_kit import *
from hedge_kit import _t, _shape
out = {}
BG = (.62, .72, .84)

# ------------------------------------------------------------------ Lawn Moa: extinct for six hundred years. Nobody has told it, because the lawn has never looked better
m_ = Asset('LawnMoa').seg('body', (0, 9.4, 1.6)).seg('neck', (0, 11.6, -2.6), 'body').seg('head', (0, 5.6, -8.4), 'neck').seg('mower', (0, 1.6, -10.8)).seg('reel', (0, 1.6, -10.8), 'mower').seg('wheels', (0, 1.6, -10.8), 'mower').seg('cutA', (0, 2.6, -10.2), 'mower').seg('cutB', (0, 2.6, -10.2), 'mower').seg('tail', (0, 12.2, 6.6), 'body').seg2('leg', (2.3, 8.8, 1.2)).seg2('shin', (2.5, 5.6, 2.6), 'leg')
CB, RB = Vector((0, 11.4, 1.9)), Vector((4.3, 4.4, 5.7)); core = blob([ball(tuple(CB), tuple(RB * .93), GRASSD, None, 3), ball((0, 12.4, -2.4), (2.6, 2.5, 2.2), GRASSD)], .4, 420, 2); m_.add('body', core)
q_ = random.Random(6); UP_ = Vector((0, 1, 0))
def thatch(sg, n, lo, hi, L, r, seed, keep=lambda d: True, cols=(GRASS, GRASS, GRASSG, GRASSD)): # long grass that has never been cut, lying over itself like thatch
    q = random.Random(seed); k = 0
    for i in range(n):
        y = hi - (hi - lo) * (i + .5) / n; s = math.sqrt(max(0, 1 - y * y)); a = i * 2.39996 + q.uniform(-.2, .2); d = Vector((math.cos(a) * s, y, math.sin(a) * s))
        if not keep(d): continue
        p = CB + Vector((d.x * RB.x, d.y * RB.y, d.z * RB.z)); nr = Vector((d.x / RB.x, d.y / RB.y, d.z / RB.z)).normalized(); t = Vector((d.x * .8, -1.0, d.z * .8 + .25)); t = (t - nr * t.dot(nr)).normalized(); ln = L * q.uniform(.8, 1.2); e = p + t * ln + nr * (.45 + .3 * q.random()); e.y = max(e.y, 5.4)
        m_.add(sg, lock(tuple(p - nr * .15), tuple(e), r * q.uniform(.85, 1.2), cols[(i * 7 + int(q.random() * 2)) % len(cols)], nr * .75, 4, 3, .45, tuple(nr), .05)); k += 1
thatch('body', 190, -.5, .97, 3.7, .78, 3)
for i in range(9): a = math.radians(-50 + i * 12.5); m_.add('tail', lock((math.sin(a) * .8, 13.2, 6.4), (math.sin(a) * 4.2, 11.2 + math.cos(a) * 3.6 * (1 - .1 * (i % 2)), 10.4), .6, (GRASS, GRASSG, GRASS)[i % 3], (0, 1.6, .3), 4, 4, .5, (0, 1, 0), .05))
NK = Limb([(0, 12.6, -2.2), (0, 13.6, -5.0), (0, 12.6, -7.6), (0, 9.6, -8.6), (0, 7.2, -8.3), (0, 5.8, -8.7)], [2.3, 1.75, 1.35, 1.1, 1.0, 1.05], (1, 0, 0), 1.0, 12)
nk = tube(NK.path[::12], [2.3, 1.75, 1.35, 1.1, 1.0, 1.05], LAWNL.base, 12, 14, 1, (1, 0, 0)); adds(m_, 'neck', clip(nk, BOXG, 170, .62, 4, rim=0))
for i in range(13): a = i / 13 * math.tau; t, sd, o = NK.frame(.12); d = sd * math.cos(a) + o * math.sin(a); p = NK.pos(.1) + d * 1.6; m_.add('neck', lock(tuple(p), tuple(p + d * 1.5 - t * 1.7 + Vector((0, -.8, 0))), .62, (GRASS, GRASSG)[i % 2], d * .5, 4, 3, .5, tuple(d), .05))
hd = blob([ball((0, 5.5, -8.9), (1.35, 1.15, 1.5), BOXG.base), ball((0, 5.1, -9.9), (1.05, .72, .9), BOXG.base)], .15, 560, 2); adds(m_, 'head', clip(hd, BOXG, 60, .45, 5, rim=0, keep=lambda p: p[1] > 5.6))
for k in range(5): m_.add('head', lock((0, 6.4, -8.8 + k * .3), ((k - 2) * .55, 8.1 - abs(k - 2) * .25, -8.6 + k * .5), .26, (GRASS, ENAM, GRASS, ENAM, GRASS)[k], (0, .2, -.2), 4, 3, .5, (1, 0, 0), .05))
for s_, sg in ((1, 'R'), (-1, 'L')):
    put(m_, 'head', eye((s_ * 1.02, 5.95, -9.55), .52, rot(-6, -s_ * 38, 0), (0, -.25), '#fff4dc', INKG)); m_.add('head', tube([(s_ * .45, 6.45, -10.15), (s_ * 1.05, 6.62, -9.95), (s_ * 1.6, 6.4, -9.35)], [.1, .22, .1], GRASSD, 5, 5)) # concentrating
    P = lambda x, y, z: (s_ * x, y, z); th = blob([ball(P(2.2, 8.6, 1.4), (1.9, 2.5, 2.3), GRASSD), tube([P(2.3, 7.6, 1.5), P(2.5, 5.7, 2.5)], [1.6, 1.05], GRASSG, 10, 3)], .24, 380, 2); m_.add('leg' + sg, th)
    for i in range(11): a = i / 11 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); p = Vector(P(2.25, 7.9, 1.6)) + d * 1.5; m_.add('leg' + sg, lock(tuple(p), tuple(Vector(P(2.5, 5.3, 2.4)) + d * 1.45), .5, (GRASS, GRASSG)[i % 2], d * .4, 4, 3, .5, tuple(d), .05))
    K, F_ = Vector(P(2.5, 5.7, 2.6)), Vector(P(2.5, .75, .9)); dn = (F_ - K); mm = turn_to(-dn); H_ = dn.length / 3 # its shins are flower pots, one inside the next
    for i in range(3): m_.add('shin' + sg, pot(tuple(F_ - dn * (i / 3)), 1.12, H_ * 1.12, (CLAYP, CLAYPD, CLAYP)[i], mm, 11, True, False))
    m_.add('shin' + sg, ball(tuple(F_ + Vector((0, -.05, 0))), (1.15, .66, 1.2), CLAYPD, None, 2))
    for k in (-1, 0, 1): e = F_ + Vector((k * 1.25, -.42, -2.5 + abs(k) * .5)); m_.add('shin' + sg, tube([tuple(F_ + Vector((k * .4, -.1, -.4))), tuple(F_ + Vector((k * .9, -.12, -1.5 + abs(k) * .3))), tuple(e)], [.58, .5, .4], CLAYP, 7, 4)); m_.add('shin' + sg, tube([tuple(e + Vector((0, .1, .1))), tuple(e + Vector((k * .12, .05, -.6))), tuple(e + Vector((k * .16, -.24, -1.05)))], [.34, .24, .03], CREAM, 5, 3))
    # the mower
    m_.add('wheels', lathe([(1.02, -.32), (1.5, -.36), (1.6, -.2), (1.6, .2), (1.5, .36), (1.02, .32), (1.02, -.32)], ENAM, 18, P(3.75, 1.6, -10.8), rot(0, 0, 90), 35)); m_.add('wheels', lathe([(.02, -.44), (.36, -.4), (.36, .4), (.02, .44)], GILD, 8, P(3.75, 1.6, -10.8), rot(0, 0, 90), 30))
    for k in range(6): a = k / 6 * math.tau; m_.add('wheels', strut(P(3.75, 1.6 + math.cos(a) * .3, -10.8 + math.sin(a) * .3), P(3.75, 1.6 + math.cos(a) * 1.1, -10.8 + math.sin(a) * 1.1), .24, CREAM))
    m_.add('mower', plate([(-1.5, -.6), (-1.1, -1.05), (1.5, -1.15), (1.9, -.5), (1.2, .9), (.2, 1.5), (-.9, 1.1)], .34, ENAM, rot(0, 90, 0), P(3.15, 1.75, -10.6), .3)); m_.add('mower', rod(P(3.1, 2.5, -10.3), P(1.3, 4.7, -10.35), .2, WOOD, 6)); 
m_.add('mower', rod((-1.9, 4.7, -10.35), (1.9, 4.7, -10.35), .27, WOOD, 7)); [m_.add('mower', ball((s_ * 1.95, 4.7, -10.35), .36, GILD, None, 1)) for s_ in (1, -1)]; m_.add('mower', lathe([(.02, -2.9), (.42, -2.9), (.42, 2.9), (.02, 2.9)], WOOD, 9, (0, .5, -9.3), rot(0, 0, 90), 30)); m_.add('mower', box((0, 2.85, -10.2), (6.3, .3, 1.1), ENAM, rot(-18, 0, 0), .08)); m_.add('mower', box((0, .42, -10.2), (6.2, .16, .7), IRON))
for i in range(6): # blades that wind round the axle
    F = []
    for k in range(8):
        a0, a1 = [i / 6 * math.tau + (k + e) / 8 * 1.25 for e in (0, 1)]; x0, x1 = [-2.95 + 5.9 * (k + e) / 8 for e in (0, 1)]; Q = lambda x, a, r: Vector((x, 1.6 + math.cos(a) * r, -10.8 + math.sin(a) * r)); q0 = [Q(x0, a0, .62), Q(x1, a1, .62), Q(x1, a1, 1.36), Q(x0, a0, 1.36)]; o = Vector((0, -math.sin((a0 + a1) / 2), math.cos((a0 + a1) / 2))) * .05; F += [[v + o for v in q0], [v - o for v in q0][::-1]]
        if (F[-2][1] - F[-2][0]).cross(F[-2][2] - F[-2][1]).dot(o) < 0: F[-2:] = [F[-2][::-1], F[-1][::-1]]
    m_.add('reel', _shape(F, IRON), 'c')
m_.add('reel', rod((-3.0, 1.6, -10.8), (3.0, 1.6, -10.8), .2, GILDD, 6)); [m_.add('reel', lathe([(.02, -.06), (.8, -.06), (.8, .06), (.02, .06)], ENAMD, 10, (x, 1.6, -10.8), rot(0, 0, 90), 30)) for x in (-2.95, -1, 1, 2.95)]
for sg, sd in (('cutA', 1), ('cutB', 2)):
    q = random.Random(sd); F = []
    for i in range(16): c = Vector((q.uniform(-2.8, 2.8), 2.7 + q.uniform(0, 1.7), -11.3 + q.uniform(-1.5, .9))); d = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized() * .42; s = d.cross(Vector((q.gauss(0, 1), 1, .2))).normalized() * .13; F += [[c - d, c + s, c + d, c - s], [c - d * .98, c - s * .98 + d * .02, c + d * .98, c + s * .98]]
    m_.add(sg, _shape(F, (LAWNL.tips[0], LAWND.tips[1])[sd - 1]))
resize(m_, list(m_.order), 1.1, (0, 0, 0), (0, 0, 0)); out['LawnMoa'] = m_

# ------------------------------------------------------------------ Yewnicorn: grew where nobody goes. The horn still opens; it does its own mane, and nobody else may
u = Asset('Yewnicorn').seg('body', (0, 12.2, .4)).seg('neck', (0, 13.6, -3.6), 'body').seg('head', (0, 19.2, -6.8), 'neck').seg2('horn', (0, 23.0, -9.3), 'head').seg2('ear', (.75, 21.0, -6.6), 'head').seg('tail', (0, 14.2, 6.0), 'body').seg('train', (0, 9.8, 9.6), 'tail').seg2('legF', (1.35, 11.4, -3.4)).seg2('shinF', (1.45, 6.6, -3.9), 'legF').seg2('legB', (1.5, 11.6, 4.0)).seg2('shinB', (1.6, 6.4, 5.4), 'legB')
bd = blob([ball((0, 12.3, -3.0), (2.25, 2.85, 2.7), YEW.base), ball((0, 12.2, .6), (2.1, 2.2, 3.4), YEW.base), ball((0, 12.7, 4.0), (2.35, 2.55, 2.6), YEW.base), ball((0, 13.4, -3.9), (1.7, 2.2, 1.9), YEW.base)], .24, 1500, 3); adds(u, 'body', clip(bd, YEW, 290, .62, 1, rim=0, tilt=(20, 50)))
NC = Limb([(0, 13.0, -3.2), (0, 15.2, -5.2), (0, 17.6, -6.4), (0, 19.6, -6.7)], [2.25, 1.85, 1.45, 1.25], (1, 0, 0), .82, 12)
nk = tube(NC.path[::16], [2.3, 1.95, 1.6, 1.45, 1.3], YEW.base, 12, 10, 1.18, (1, 0, 0)); adds(u, 'neck', clip(nk, YEW, 130, .58, 2, rim=0, tilt=(20, 50)))
hd = blob([ball((0, 20.0, -7.1), (1.24, 1.46, 1.45), YEW.base), tube([(0, 20.2, -7.6), (0, 18.8, -9.7), (0, 17.3, -11.5)], [1.16, .8, .56], YEW.base, 11, 6), ball((0, 17.15, -11.5), (.6, .56, .55), YEW.base)], .15, 900, 2); adds(u, 'head', clip(hd, YEW, 110, .46, 3, rim=0, tilt=(20, 50), keep=lambda p: p[2] > -9.6 and p[1] > 18.6))
for s_, sg in ((1, 'R'), (-1, 'L')):
    P = lambda x, y, z: (s_ * x, y, z)
    u.add('head', ball(P(1.1, 19.95, -8.35), (.26, .56, .54), INKG, rot(0, 0, s_ * 8), 2), 'c'); u.add('head', ball(P(1.32, 20.15, -8.6), .13, '#ffffff', None, 1), 'g'); u.add('head', tube([P(.95, 20.5, -9.0), P(1.36, 20.62, -8.4), P(1.42, 20.3, -7.7), P(1.62, 20.35, -7.3)], [.06, .15, .13, .03], IVY.base, 5, 7)); u.add('head', ball(P(.4, 17.4, -11.9), (.12, .18, .1), INKG, None, 1))
    u.add('ear' + sg, lathe([(.02, -.2), (.42, .2), (.5, .8), (.3, 1.6), (.02, 2.2)], YEW.base, 8, P(.8, 20.9, -6.7), rot(-8, 0, -s_ * 16), 50)); u.add('ear' + sg, plate([(0, 0), (.24, .5), (.18, 1.0), (0, 1.5), (-.18, 1.0), (-.24, .5)], .1, ROSEWD, rot(-8, 0, -s_ * 16), P(.86, 21.2, -7.18)))
    put(u, 'horn' + sg, shears((0, 23.0, -9.3), 10.4, rot(-30, 0, 0), 1.6, GILD, CORAL, s_, .085, .46))
    # legs: a clipped cone, a bare stem, a ball and a gilded shoe - four little standard trees
    for F0, hip, knee, foot, r in (('F', (1.35, 11.6, -3.2), (1.45, 6.7, -3.9), (1.45, .0, -3.6), 1.42), ('B', (1.5, 11.9, 4.0), (1.6, 6.5, 5.4), (1.6, 0, 4.6), 1.75)):
        h, k, f = Vector(P(*hip)), Vector(P(*knee)), Vector(P(*foot)); L_, S_ = 'leg' + F0 + sg, 'shin' + F0 + sg
        th = blob([ball(tuple(h), (r * .86, r * 1.25, r * 1.1), YEW.base), tube([tuple(h - Vector((0, .6, 0))), tuple(h.lerp(k, .55)), tuple(k)], [r * .95, r * .66, .6], YEW.base, 10, 5)], .2, 420, 2); adds(u, L_, clip(th, YEW, 90, .5, 5 + s_, rim=0, tilt=(20, 50)))
        u.add(L_, ball(tuple(k), .66, YEW.base, None, 2)); b = Vector((f.x, 2.5, f.z + .1)); u.add(S_, tube([tuple(k), tuple(k.lerp(b, .5) + Vector((0, 0, .18))), tuple(b)], [.42, .34, .36], BARK, 8, 4)); pb = ball(tuple(b), (.98, .9, .98), YEW.base, None, 2); adds(u, S_, clip(pb, YEW, 44, .42, 7, rim=0)); u.add(S_, lathe([(.02, 0), (.95, 0), (.98, .3), (.66, 1.35), (.62, 1.7), (.02, 1.75)], GILD, 12, tuple(f), None, 30), 'c')
    # nothing of it shines but the shoes and the horn
q = random.Random(9)
for i in range(27): # the mane: roses down the crest, white at the top, coral where it ends
    v = (i + .5) / 27; w_ = 1 - v * .98; t, sd, o = NC.frame(w_); back = Vector((1, 0, 0)).cross(t).normalized(); back = back if back.z > 0 else -back; s_ = (-1, 1, 0)[i % 3]; p = NC.pos(w_) + back * (NC.r(w_) * (.75 if s_ else 1.12) + .2) + Vector((s_ * (.85 + .35 * v), 0, 0)); d = (back + Vector((s_ * 1.1, .55, 0))).normalized(); u.add('neck', rose(tuple(p), q.uniform(.95, 1.25), tuple(d), ROSW if v < .45 or (v < .75 and i % 2) else ROSC, 3, q.uniform(0, 6)))
for (x, y, z, r) in ((0, 21.3, -7.4, .8), (.7, 21.1, -7.9, .62), (-.72, 20.95, -8.0, .66), (.1, 20.9, -8.9, .5), (0, 21.6, -6.5, .85)): u.add('head', rose((x, y, z), r, (x * .8, .9, -.35), ROSW, 4))
for i in range(15): # and a wreath, for coming first in a race that nobody else knew about
    a = i / 15 * math.tau; d = Vector((math.cos(a), -.25 * math.sin(a), math.sin(a))).normalized(); p = Vector((0, 13.9, -4.3)) + Vector((math.cos(a) * 2.15, math.sin(a) * 1.55, math.sin(a) * 2.35)); u.add('neck', rose(tuple(p), q.uniform(.78, .98), tuple(d), (ROSC, ROSC, ROSL)[i % 3], 3, q.uniform(0, 6)))
mn = tube([tuple(NC.pos(w_) + Vector((0, .3, 1.0 + .5 * (1 - w_)))) for w_ in (0, .33, .66, 1)], [1.3, 1.1, .9, .7], IVY.base, 7, 6, 1, (1, 0, 0)); u.add('neck', leaves(mn, 130, .95, IVY, 5, 0, (25, 65), .4))
for sg, pts, rs, n, v0 in (('tail', [(0, 14.2, 5.6), (0, 15.6, 7.6), (0, 14.0, 9.4), (0, 9.8, 10.0)], [.6, 1.1, 1.35, 1.45], 26, 0), ('train', [(0, 10.6, 9.9), (0, 7.4, 10.3), (0, 4.2, 11.4), (0, 1.6, 13.4)], [1.45, 1.5, 1.2, .3], 28, .5)):
    T_ = Limb(pts, rs, (1, 0, 0), 1.0, 9); tb = tube(pts, [r * .8 for r in rs], IVY.base, 9, 8, 1, (1, 0, 0)); u.add(sg, tb); u.add(sg, leaves(tb, 90, .95, IVY, 6, 0, (25, 65), .4))
    for i in range(n):
        v = (i + .5) / n; a = i * 2.39996; t, sd, o = T_.frame(v); d = sd * math.cos(a) + o * math.sin(a); w = v0 + v * .5; u.add(sg, rose(tuple(T_.pos(v) + d * T_.r(v) * .78), q.uniform(.78, 1.05) * (1 - .35 * max(0, w - .6)), tuple(d + t * .2), ROSW if w < .3 or (w < .62 and i % 2) else ROSC, 3, q.uniform(0, 6)))
resize(u, list(u.order), .84, (0, 0, 0), (0, 0, 0)); out['Yewnicorn'] = u

_b = pathlib.Path(__file__).parent / 'creatures_hedge_boss.py'
if _b.exists(): exec(compile(_b.read_text(), 'creatures_hedge_boss.py', 'exec'))
finish(out, dict(LawnMoa=19, Yewnicorn=25, DeadEnd=80), sys.argv, BG)
