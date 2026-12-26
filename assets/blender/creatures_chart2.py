"""Off the Map, its two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_chart2.py [-- look back Anonymoose]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from chart_kit import *
from chart_kit import _shape, _n
out = {}
BG = (.62, .60, .55)

# ------------------------------------------------------------------ Narwhere: the needle always points. Nobody knows what at
a = Asset('Narwhere').seg('body', (0, 13.0, 0)).seg('rear', (0, 12.0, 3.6), 'body').seg('fluke', (0, 7.6, 10.2), 'rear').seg('tusk', (0, 14.6, -6.6), 'body').seg('spout', (0, 17.0, -2.6), 'body').seg2('flip', (2.5, 11.6, -2.4), 'body').seg('seaA', (0, 0, 0)).seg('seaB', (0, 0, 0)).seg('seaC', (0, 0, 0))
BN = Limb([(0, 13.7, -7.4), (0, 14.1, -6.2), (0, 14.3, -3.0), (0, 13.6, .6), (0, 11.4, 4.8), (0, 8.8, 8.4), (0, 7.4, 11.2)], [.15, 2.05, 3.3, 3.45, 2.6, 1.45, .75], (1, 0, 0))
def hide(u0, u1, nu, nv=22):
    S = on_limb(BN, u0, u1); low = lambda i, j: (S((j + .5) / nv, (i + .5) / nu) - BN.pos(u0 + (u1 - u0) * (i + .5) / nu)).y < -.28 * BN.r(u0 + (u1 - u0) * (i + .5) / nu)
    return engraved(swap(S), nu, nv, lambda i, j: PARCHL if low(i, j) else TEAL, lambda p, n: mix(rgb('#0a2c3c'), rgb('#7cc4bc'), smooth(-.5, -.1, n[1])), lambda u, v: .3 * min(1, 5 * u, 5 * (1 - u)) if low(int(u * nu - .01), int(v * nv)) else .34 * min(1, 4 * u + .2), False, tuple(BN.pos((u0 + u1) / 2)), None, 70)
a.add('body', hide(0, .6, 10)); a.add('rear', hide(.56, 1, 7))
TS = Vector((0, 14.7, -6.6)); TD = Vector((0, .5, -.87)).normalized(); mt = turn_to(TD, (1, 0, 0)); face = Matrix((Vector((1, 0, 0)), Vector((0, .87, .5)).normalized(), -TD)).transposed()
tk = lambda r0, r1, u0, u1, c: tube([TS + TD * (u0 + (u1 - u0) * k / 4) for k in range(5)], [r0, r1], t_(c), 8, 14, 1, (1, 0, 0), 80, (u1 - u0) * .75, .17)
a.add('tusk', tk(.78, .42, -.6, 7.4, GOLD)); a.add('tusk', tk(.44, .04, 7.2, 12.6, OX)); [a.add('tusk', s) for s in rose(TS + TD * .75, 3.5, face, ((GOLD, OXD), (AQUA, TEALD)), (PARCHL, UMBER), .13, .24)]; a.add('tusk', ring(1.15, .24, t_(GOLD), tuple(TS + TD * .75), mt, 14, 5))
for q in (1, -1): # two spouts, as whales have on every old chart
    a.add('spout', along_lines(Limb([(q * .2, 16.6, -2.6), (q * .6, 18.6, -2.5), (q * 1.9, 20.6, -2.3), (q * 3.6, 20.8, -2.1), (q * 4.3, 19.6, -2.0), (q * 3.7, 18.9, -2.0)], [.3, .5, .72, .66, .5, .16], V3), 4, 9, AQUA, PARCHL, .3))
    sg = 'R' if q > 0 else 'L'
    a.add('body', ball((q * 2.42, 13.9, -5.2), (.3, .38, .4), INK, None, 2)); a.add('body', ball((q * 2.62, 14.05, -5.42), .1, '#ffffff', None, 1), 'g'); a.add('body', tube([(q * 2.35, 14.45, -5.75), (q * 2.72, 14.5, -5.2), (q * 2.7, 14.3, -4.6)], [.1, .2, .08], t_(TEALD), 5, 5)); a.add('body', tube([(q * .5, 12.6, -7.35), (q * 1.7, 12.75, -6.3), (q * 2.3, 13.3, -5.7)], [.07, .11, .05], INKP[0], 4, 6))
    a.add('flip' + sg, tube([(q * 2.3, 11.8, -2.6), (q * 4.2, 10.2, -1.8), (q * 5.4, 8.4, .1)], [.75, 1.25, .12], t_(TEAL), 8, 7, .3, (0, .5, -1)))
    a.add('fluke', tube([(0, 7.3, 11.0), (q * 1.9, 7.5, 12.0), (q * 3.9, 8.0, 14.2), (q * 4.9, 8.5, 16.4)], [1.0, 1.35, 1.1, .08], t_(TEAL), 8, 8, .26, (0, 1, 0)))
a.add('fluke', ball((0, 7.4, 11.4), (1.0, .7, 1.5), t_(TEAL), None, 2))
for sg, rx, rz, h, n, c_, a0 in (('seaA', 8.4, 10.6, 4.4, 8, AQUA, 0), ('seaB', 6.4, 8.6, 6.4, 7, TEAL, 20), ('seaC', 4.2, 6.2, 8.0, 5, TEALD, 50)): adds(a, sg, sea_ring((0, -.1, 1.6), rx, rz, h, n, c_, PARCHL, a0, .16, .12, .26, .16, 26, n))
resize(a, ['body', 'rear', 'fluke', 'tusk', 'spout', 'flipR', 'flipL'], 1.0, (0, 0, 0), (0, -1.2, 0))
out['Narwhere'] = a

# ------------------------------------------------------------------ Cartogiraffe: wears every country it has measured, and walks on its dividers
c = Asset('Cartogiraffe').seg('body', (0, 14.2, .6)).seg('neckA', (0, 15.6, -3.2), 'body').seg('neckB', (0, 20.6, -4.9), 'neckA').seg('head', (0, 25.6, -6.2), 'neckB').seg('jaw', (0, 25.0, -7.6), 'head').seg2('ear', (1.1, 26.9, -6.0), 'head').seg('tail', (0, 14.8, 6.0), 'body').seg('brush', (0, 9.4, 7.6), 'tail').seg2('legF', (.7, 13.4, -4.4)).seg2('legB', (.7, 13.2, 5.6))
VEL, SEAM = PARCH, ('#8a5c34', '#c89860')
BG_ = Limb([(0, 13.7, 7.2), (0, 14.1, 5.4), (0, 14.3, 2.2), (0, 14.6, -1.4), (0, 14.7, -4.2), (0, 14.6, -5.4)], [1.2, 2.75, 3.2, 3.5, 2.9, 1.4], (0, 1, 0)); NG = Limb([(0, 13.8, -2.2), (0, 17.0, -3.8), (0, 20.8, -5.0), (0, 24.4, -6.0), (0, 26.0, -6.3)], [2.75, 1.95, 1.45, 1.2, 1.2], (1, 0, 0))
c.add('body', engraved(on_limb(BG_, 0, 1), 16, 12, VEL, SEAM, lambda u, v: .16)); c.add('neckA', engraved(on_limb(NG, 0, .56), 13, 8, VEL, SEAM, lambda u, v: .16)); c.add('neckB', engraved(on_limb(NG, .54, 1), 12, 7, VEL, SEAM, lambda u, v: .16))
TINT = [[MOSS, OCHRE], [OX, ROSE], [AQUA, PARCHL], [OCHRE, TERRA], [TEAL, AQUA], [ROSE, OX], [MOSSL, MOSS]]
def lands(sg, LB, spots, r_, U0, off=0):
    S = on_limb(LB, 0, 1); V = sum((LB.path[i + 1] - LB.path[i]).length for i in range(96)); s_ = 1 if (S(.1, .5) - LB.pos(.5)).dot(_n(S, .1, .5)) > 0 else -1
    for i, (u, v, r) in enumerate(spots): R1 = LB.r(v); [c.add(sg, x) for x in country(on_skin(S, u, v, math.tau * R1, V, s_), coast(i * 7 + off, r * r_ * 1.16, 17, .36), TINT[(i + off) % 7], .09, .16, INKP, 1.5, .5)]
lands('body', BG_, [(.02, .3, 1.5), (.2, .22, 1.3), (.35, .36, 1.2), (.82, .24, 1.35), (.66, .38, 1.2), (.15, .5, 1.55), (.86, .54, 1.5), (.0, .62, 1.1), (.3, .66, 1.45), (.7, .68, 1.45), (.14, .8, 1.25), (.86, .82, 1.2), (.5, .52, 1.2)], 1.0, U0=1)
lands('neckA', NG, [(.25, .2, 1.15), (.75, .22, 1.2), (.5, .3, 1.0), (.02, .3, .95), (.22, .42, .95), (.78, .45, .95), (.5, .5, .8), (.0, .5, .7)], 1.0, 1, 3)
lands('neckB', NG, [(.25, .64, .8), (.75, .67, .8), (.5, .7, .68), (.02, .7, .6), (.26, .82, .66), (.74, .85, .66), (.5, .87, .5)], 1.0, 1, 5)
for i in range(9): u = .16 + .8 * i / 8; p = NG.pos(u); t, s, o = NG.frame(u); b_ = o if o.z > 0 else -o; c.add('neckA' if u < .55 else 'neckB', tube([p + b_ * NG.r(u) * .8, p + b_ * (NG.r(u) + .95) + t * .5], [.55, .06], t_(OXD), 5, 1, .5, (1, 0, 0))) # mane
c.add('head', blob([ball((0, 26.6, -6.6), (1.4, 1.35, 1.6), t_(VEL)), ball((0, 25.9, -8.6), (.95, .85, 1.7), t_(VEL)), ball((0, 25.6, -10.2), (1.0, .72, .85), t_(ROSE)), ball((0, 25.6, -6.2), (1.2, 1.2, 1.2), t_(VEL))], .13, 640, 3)); c.add('jaw', blob([ball((0, 24.9, -9.3), (.78, .4, 1.3), t_(PARCHL)), ball((0, 25.0, -7.9), (.8, .5, 1.0), t_(PARCHL))], .12, 170, 2))
for q in (1, -1):
    sg = 'R' if q > 0 else 'L'
    c.add('head', ball((q * 1.12, 26.8, -7.5), (.42, .5, .42), INK, None, 2)); c.add('head', ball((q * 1.38, 26.95, -7.78), .11, '#ffffff', None, 1), 'g'); c.add('head', ball((q * 1.1, 27.05, -7.45), (.52, .42, .56), t_(ROSE), rot(0, 0, -q * 14), 2)); c.add('head', tube([(q * 1.3, 26.95, -7.9), (q * 1.8, 26.75, -7.95), (q * 2.1, 26.95, -7.9)], [.1, .09, .02], INK, 4, 3)); c.add('head', ball((q * .5, 25.85, -10.95), (.14, .2, .12), INK, None, 1))
    c.add('head', tube([(q * .62, 27.6, -6.2), (q * .85, 29.3, -6.0)], [.26, .2], t_(STEEL), 6, 1, 1, V3)); c.add('head', ball((q * .88, 29.8, -5.95), .68, t_(OX), None, 2)) # two pins. Somebody has stuck them in: you are here
    c.add('ear' + sg, tube([(q * 1.0, 27.0, -5.9), (q * 2.2, 27.3, -5.8), (q * 3.3, 26.7, -5.9)], [.3, .62, .05], t_(VEL), 7, 5, .4, V3))
    for F_, z, zf in (('F', -4.6, -3.6), ('B', 5.8, 5.2)): # the dividers
        T, K, E = Vector((q * .55, 13.6, z)), Vector((q * 2.75, 5.4, zf + (z - zf) * .4)), Vector((q * 4.1, 0, zf)); d = (E - T).normalized(); W_ = Vector((0, 0, 1)); s_ = d.cross(W_).normalized(); lg = 'leg' + F_ + sg
        g_ = lambda u, v, T=T, K=K, d=d: T.lerp(K, v) + (Vector((1, 0, 0)) * math.sin(u * math.tau) * lerp_list([1.15, .95, .72, .68], v) - W_ * math.cos(u * math.tau) * lerp_list([1.0, .85, .66, .62], v)); c.add(lg, engraved(g_, 8, 7, GOLD, ('#5c3010', '#a06020'), lambda u, v: .16, True, tuple(T.lerp(K, .5)), None, 50))
        c.add(lg, lathe([(.02, -.5), (.95, -.5), (1.05, 0), (.95, .5), (.02, .5)], t_(GOLD), 12, tuple(K), turn_to(d), 30)); c.add(lg, tube([K, K.lerp(E, .4), E], [.55, .4, .05], t_(STEEL), 8, 4, 1, V3)); c.add(lg, lathe([(.02, 0), (.42, 0), (.42, .55), (.02, .6)], t_(OX), 8, tuple(K + Vector((q * .8, 0, 0))), rot(0, 0, -q * 90), 30))
for z, s in ((-5.5, -1), (6.9, 1)): c.add('body', lathe([(.02, -.9), (1.75, -.9), (1.95, -.6), (1.95, .3), (1.5, .5), (1.4, .75), (.02, .75)], t_(GOLD), 18, (0, 13.6, z), rot(90 * s, 0, 0), 30)); c.add('body', bar((-.95, 13.6, z + s * .85), (.95, 13.6, z + s * .85), .34, t_(('#5c3010', '#a06020')), .2))
c.add('tail', tube([(0, 15.2, 6.4), (0, 14.4, 8.0), (0, 11.6, 8.2), (0, 9.4, 7.6)], [.42, .3, .24, .22], t_(VEL), 6, 8, 1, (1, 0, 0))); c.add('brush', lathe([(.24, .1), (.34, -.2), (.34, -.9), (.5, -1.2), (.55, -1.9), (.36, -2.9), (.02, -3.8)], lambda p, n: t_(GOLD)(p, n) if p[1] > 8.4 else t_(UMBER)(p, n) if p[1] > 7.4 else t_(AQUA)(p, n), 9, (0, 9.4, 7.6), None, 30)) # always a little colour on it
out['Cartogiraffe'] = c

# ------------------------------------------------------------------ The Anonymoose: nobody ever found out what it is called, because it eats the page
b = Asset('Anonymoose').seg('blank', (0, 0, 0)).seg('body', (0, 32, 6)).seg('neck', (0, 37, -9), 'body').seg('head', (0, 42, -17), 'neck').seg('jaw', (0, 37.4, -23), 'head').seg('sheet', (0, 34.4, -31), 'jaw').seg('bell', (0, 32.5, -19), 'neck').seg2('ear', (4.4, 45.6, -17), 'head').seg2('ant', (3.2, 47.6, -18), 'head').seg2('fallA', (13, 46.6, -20), 'ant').seg2('fallB', (22, 48, -20), 'ant').seg('tail', (0, 36, 27), 'body').seg('gulls', (0, 66, -8))
LX = dict(F=8.8, B=7.4)
for F_, z in (('F', -7), ('B', 19)): b.seg2('leg' + F_, (LX[F_] - .4, 26, z)).seg2('shin' + F_, (LX[F_], 13.2, z + (-1.6 if F_ == 'F' else 2.2)), 'leg' + F_)
LAND = [OXD, OXD, OXD, OX, OX, OX, TERRA, TERRA, OCHRE, OCHRE, PARCH, PARCHL]
bod = blob([ball((0, 33.5, -3), (10.2, 11.2, 11), INK), ball((0, 43.2, -1), (5.6, 7.2, 9), INK), ball((0, 32, 9), (9.4, 9.6, 12), INK), ball((0, 32.4, 19), (8.4, 8.8, 8.6), INK), ball((0, 38, 12), (5, 5, 11), INK)], .8, 2600, 5)
[b.add('body', s) for s in slices(bod, 2.35, lambda k, y: LAND[min(11, k)], 2.3, None, None, .42, GOLD, 34)]
nk_ = blob([ball((0, 36.5, -11), (6.6, 8, 7), INK), ball((0, 40, -15.5), (5.0, 6.0, 5.4), INK)], .7, 1000, 4); [b.add('neck', s) for s in slices(nk_, 2.35, lambda k, y: LAND[min(11, k + 3)], 2.2, None, None, .4, GOLD, 26)]
SEA = [TEALD, TEALD, TEALD, TEAL, TEAL, TEAL]
for F_, z in (('F', -7), ('B', 19)):
    zk = z + (-1.6 if F_ == 'F' else 2.2); th = tube([(LX[F_] - 1.8, 30, z + (0 if F_ == 'F' else -1)), (LX[F_] - .4, 21, (z + zk) / 2), (LX[F_], 12.6, zk)], [5.2, 3.9, 2.5], INK, 14, 12, 1, V3); sh = tube([(LX[F_], 13.8, zk), (LX[F_] + .1, 8, (z + zk) / 2 - (.4 if F_ == 'B' else 0)), (LX[F_] + .1, 2.2, z)], [2.6, 2.1, 2.5], INK, 14, 10, 1, V3)
    for s in slices(th, 2.4, lambda k, y: [TEAL, AQUA, AQUA, OXD, OXD, OXD, OXD, OXD][min(7, k)], 1.9, None, None, .36, GOLD, 18): b.add2('leg' + F_, s)
    for s in slices(sh, 2.4, lambda k, y: SEA[min(5, k + 1)], 1.8, None, None, .34, GOLD, 12): b.add2('shin' + F_, s)
    for d in (1.35, -1.35): b.add2('shin' + F_, tube([(LX[F_] + .1 + d, 3.2, z + .4), (LX[F_] + .1 + d * 1.2, 1.7, z - 1.2), (LX[F_] + .1 + d * 1.35, .75, z - 3.2)], [1.7, 1.75, .7], t_(INKP), 9, 5, 1, (1, 0, 0)))
FACE, MUZ, SNO = ('#4c1420', '#a8404a'), ('#9c6c44', '#ecc898'), ('#7c3a30', '#d08464')
b.add('head', blob([ball((0, 43.4, -19), (5.0, 4.8, 5.6), t_(FACE)), ball((0, 41.2, -25), (3.9, 3.9, 6.0), t_(FACE)), ball((0, 39.2, -30.2), (3.9, 3.5, 4.8), t_(SNO)), ball((0, 37.4, -33.4), (4.9, 3.0, 3.3), t_(SNO)), ball((0, 35.3, -33.2), (4.2, 1.9, 2.9), t_(MUZ)), ball((3.2, 45.2, -20.6), (1.9, 1.5, 2.6), t_(FACE)), ball((-3.2, 45.2, -20.6), (1.9, 1.5, 2.6), t_(FACE)), ball((0, 46.4, -17.6), (4.4, 2.2, 3.4), t_(FACE))], .42, 1900, 3))
b.add('jaw', blob([ball((0, 36.2, -26), (3.0, 1.8, 4.4), t_(FACE)), ball((0, 34.6, -30.4), (3.2, 1.4, 2.8), t_(MUZ))], .4, 420, 2))
for q in (1, -1):
    sg = 'R' if q > 0 else 'L'
    b.add('head', ball((q * 2.75, 38.1, -35.7), (.95, 1.45, .8), INK, rot(0, -q * 34, q * 34), 2)); m = rot(0, -q * 50, 0); p = Vector((q * 3.9, 44.0, -23.0)); b.add('head', ball(tuple(p), (1.15, 1.05, .7), '#e8a020', m, 2)); b.add('head', ball(tuple(p + m @ Vector((0, 0, -.5))), (.6, .72, .4), INK, m, 1)); b.add('head', ball(tuple(p + m @ Vector((.2, .35, -.85))), .2, '#ffffff', None, 1), 'g'); b.add('head', tube([(q * 3.0, 44.6, -25.0), (q * 4.7, 45.6, -22.8), (q * 5.2, 45.0, -20.0)], [.4, .95, .3], t_(OXD), 7, 6, .7))
    b.add('ear' + sg, tube([(q * 4.2, 45.6, -16.8), (q * 7.6, 45.4, -16.4), (q * 11.0, 43.0, -16.6)], [.9, 2.1, .1], t_(FACE), 9, 7, .45, V3)); b.add('ear' + sg, tube([(q * 5.0, 45.4, -17.5), (q * 7.8, 45.0, -17.5), (q * 10.0, 43.3, -17.2)], [.4, 1.3, .1], t_(ROSE), 7, 5, .4, V3))
# the antlers: what it has picked up so far, seas included
BONEA = ('#94703c', '#e8cc94'); AO = [(0, -2.2), (5, -3.6), (11, -4.6), (18, -4.2), (25, -1.6), (30.5, 2.4), (37.4, 5.6), (31.6, 7.0), (31.6, 9.4), (38.0, 14.8), (30.6, 13.2), (29.6, 15.0), (33.4, 22.6), (26.0, 17.2), (24.0, 18.2), (25.2, 26.6), (19.6, 19.0), (17.2, 19.0), (16.0, 26.0), (12.4, 17.4), (10.6, 15.8), (7.4, 21.0), (6.0, 11.6), (3.0, 5.4), (0, 3.0)]
AM = rot(0, -12, 0) @ rot(21, 0, 0) @ rot(0, 0, 6); AR = Vector((3.4, 46.4, -18.4)); AP = lambda x, y, z=0: AR + AM @ Vector((x, y, z)); UPA = AM @ Vector((0, 0, -1))
def dish(x, y): k = max(0, 1 - ((x - 18) / 17) ** 2 - ((y - 6) / 13) ** 2); return AP(x, y, 1.1 * k), UPA
b.add2('ant', plate(AO, 2.0, t_(BONEA), AM, tuple(AR), .16)); b.add2('ant', tube([(1.2, 45.6, -18), (4.0, 46.8, -18.4), tuple(AP(4, 1)), tuple(AP(9, 3))], [2.0, 1.9, 1.9, 1.2], t_(BONEA), 9, 7, 1, V3))
for tip, base_ in (((37.4, 5.6), (33, 5.4)), ((38.0, 14.8), (34.4, 12.7)), ((33.4, 22.6), (31, 18.4)), ((25.2, 26.6), (24, 22)), ((16.0, 26.0), (15.4, 21.8)), ((7.4, 21.0), (7.6, 17.2))): b.add2('ant', tube([AP(*base_), AP(*[t + (t - b_) * .12 for t, b_ in zip(tip, base_)])], [1.05, .05], t_(GOLD), 7, 2, 1, V3))
SO = [(6.5, -1.8), (11, -3.0), (18, -2.8), (24, -.6), (28.6, 3.0), (29.6, 8), (28.2, 13), (23.6, 15.8), (17.6, 16.6), (12.4, 14.6), (8.8, 11), (6.6, 5)]
def smoothO(O, n): return [(p.x, p.y) for p in catmull([(x, y, 0) for x, y in O + O[:1]], n)[:-1]]
SO = smoothO(SO, 30); b.add2('ant', lay(lambda x, y: (AP(x, y), UPA), grow(SO, .55), GOLD, 1.35, 5, 1.0)); b.add2('ant', lay(lambda x, y: (AP(x, y), UPA), SO, TEAL, 1.6, 5, 1.0))
for y0, x0, x1 in ((-1.4, 9.5, 21), (1.2, 7.6, 26.4), (3.8, 7.2, 28.8), (6.4, 7.6, 29.2), (9.0, 8.4, 29.0), (11.6, 10.4, 28.2), (14.0, 13.0, 25.6)): b.add2('ant', tube([AP(x0 + (x1 - x0) * k / 10, y0 + .35 * math.sin(k * 2.4 + y0), -1.62) for k in range(11)], [.05, .16, .16, .05], t_(('#5cb8ac', '#c8f0dc')), 3, 11, 1, tuple(UPA), 80))
FL = lambda x, y: (AP(x, y, -1.6), UPA)
def isle(seed, x, y, r, cs, sx=1, sg='antR', q=1): return country(FL, shifted(coast(seed, r, 22, .3, sx), x, y), cs, .42, .3, INKP, 3.2, .6)
ups = lambda x, y, z=-2.4: AP(x, y, z)
R_ = isle(3, 12.6, 6.6, 4.6, [MOSS, MOSSL, OCHRE], .85) + isle(8, 23.6, 6.4, 3.9, [ROSE, TERRA], 1.0) + isle(5, 18.4, 12.6, 2.3, [OCHRE], 1.2) + isle(6, 18.2, -.2, 1.9, [MOSS], 1.5) + peak(ups(11.4, 7.2), 5.4, 2.3, PARCHL, OCHRE, 1, 1.5, 4) + peak(ups(14.2, 6.0), 3.9, 1.8, PARCHL, OCHRE, 2, 1.2, 3) + tree(ups(13.6, 2.8), 3.4, 1.2, MOSS, 1, UMBER, 7, 3) + tree(ups(9.6, 4.0), 3.0, 1.1, MOSS, 2, UMBER, 7, 3)
LT = ups(24.2, 6.4); R_ += [lathe([(1.25 - .13 * i, 1.5 * i), (1.12 - .13 * i, 1.5 * i + 1.52)], t_(PARCHL if i % 2 else OX), 9, tuple(LT), None, 30) for i in range(4)] + [lathe([(.95, 0), (.95, .3), (.02, .3)], t_(INKP), 9, tuple(LT + Vector((0, 6, 0))), None, 30), lathe([(1.0, 0), (.02, 1.3)], t_(OX), 8, tuple(LT + Vector((0, 7.5, 0))), None, 30)]; b.add('antR', lathe([(.6, 0), (.6, 1.3)], '#e89018', 8, tuple(LT + Vector((0, 6.2, 0))), None, 30), 'g') # its lighthouse is still lit
L_ = isle(21, 14.6, 8.2, 5.0, [OCHRE, TERRA, OX], .9) + isle(24, 24.4, 9.4, 3.4, [MOSSL, MOSS], .9) + isle(27, 20.2, 1.0, 2.5, [MOSS, OCHRE], 1.4) + isle(29, 10.0, .4, 1.6, [ROSE], 1.2) + peak(ups(14.0, 7.6), 6.4, 2.7, ROSE, OX, 5, 1.8, 5) + tree(ups(24.6, 8.6), 3.6, 1.3, MOSS, 4, UMBER, 7, 3) + tree(ups(26.2, 10.4), 3.0, 1.1, MOSS, 5, UMBER, 7, 3)
SH = ups(19.4, 5.2, -2.0); shp = [tube([SH + Vector((-2.4, .9, -.3)), SH + Vector((-1.2, 0, -.4)), SH + Vector((1.2, 0, -.4)), SH + Vector((2.6, 1.2, -.3))], [.35, .8, .85, .4], t_(UMBER), 7, 6, 1, V3)] + [rod(SH + Vector((x, .4, -.4)), SH + Vector((x, h_, -.4)), .13, t_(UMBER), 5) for x, h_ in ((-1.1, 4.4), (.8, 5.2))] + [plate([(-1.2, 0), (1.2, 0), (.95, 1.0), (1.05, 2.1), (-1.05, 2.1), (-.9, 1.0)], .3, t_(PARCHL), None, tuple(SH + Vector((x, y, -.75)))) for x, y in ((-1.1, 1.3), (.8, 1.5))] + [plate([(-.8, 0), (.8, 0), (.65, 1.3), (-.65, 1.3)], .3, t_(OX), None, tuple(SH + Vector((.8, 3.7, -.75))))]
[b.add('antR', s) for s in R_]; [b.add('antL', mirror(s)) for s in L_ + shp]
for nm, x, w_, L in (('fallA', 11.6, 1.5, 24), ('fallB', 20.4, 1.25, 20)): # and the sea runs out at the bottom
    for dx, kl, kw, cc in ((-1.05, .8, .85, TEAL), (.95, .9, .8, AQUA), (0, 1.0, 1.0, AQUA)):
        t0 = AP(x + dx * w_, -2.6, -1.5); o0 = AP(x + dx * w_, -4.2, -2.9 - .3 * (dx == 0)); F_ = Limb([t0, o0, o0 + Vector((dx * .3, -L * kl * .3, -.9)), o0 + Vector((dx * .7, -L * kl * .68, -1.0)), o0 + Vector((dx * .5, -L * kl, -.6))], [w_ * kw * .8, w_ * kw, w_ * kw * .95, w_ * kw * .7, .08], V3, .5); b.add2(nm, along_lines(F_, 4, 8, cc, PARCHL, .2))
    o0 = AP(x, -4.2, -2.9); b.segs[nm + 'R']['pivot'] = tuple(o0); b.segs[nm + 'L']['pivot'] = (-o0.x, o0.y, o0.z)
    t0 = AP(x, -3.0, -1.7); o0 = AP(x, -4.4, -2.9); F_ = Limb([t0, o0, o0 + Vector((0, -L * .3, -.9)), o0 + Vector((0, -L * .68, -1.0)), o0 + Vector((0, -L, -.6))], [w_ * .8, w_, w_ * 1.0, w_ * .86, .2], (1, 0, 0), .4); F_.up = Vector((0, 0, 1)); b.add2(nm, along_lines(F_, 5, 9, AQUA, PARCHL, .3)); b.segs[nm + 'R']['pivot'] = tuple(o0); b.segs[nm + 'L']['pivot'] = (-o0.x, o0.y, o0.z)
# the page
PG = lambda u, v: Vector((-6.4 + 12.8 * u + .5 * math.sin(v * 5) - 6.5 * v, 35.0 + 2.2 * (u - .5) * v - 15.5 * v, -32.2 - 1.5 * math.sin(v * 3.1) + 1.7 * math.sin(u * 4.6 + v * 2.4) * (.25 + v) + 1.4 * (2 * u - 1) ** 2))
q_ = random.Random(4); ED = [q_.uniform(-.07, .09) for _ in range(13)]
def page(u, v): return PG(.5 + (u - .5) * (.45 + .55 * smooth(0, .3, v)), v * (1 + ED[int(u * 12)] if v > .9 else 1))
b.add('sheet', engraved(page, 12, 9, PARCHL, SEAM, lambda u, v: .07, False, None, (0, 0, -1), 60)); b.add('sheet', engraved(lambda u, v: page(u, v) + Vector((0, 0, .16)), 12, 3, PARCH, SEAM, lambda u, v: .0, False, None, (0, 0, 1), 60))
MP = lambda x, y: (page(max(0, min(1, x / 12)), max(0, min(1, y / 15))), Vector((0, 0, -1)))
for sd, x, y, r, cs in ((41, 4.0, 9.6, 2.7, [MOSS, OCHRE]), (44, 9.0, 6.8, 1.9, [AQUA, TEAL]), (47, 8.4, 12.0, 1.5, [ROSE])): [b.add('sheet', s) for s in country(MP, shifted(coast(sd, r, 16, .34), x, y), cs, .14, .2, INKP, 1.6, .5)]
for k in range(6): p, n = MP(4.6 + .75 * k, 9.2 + 1.3 * math.sin(k * .9)); b.add('sheet', ball(tuple(p + n * .42), (.3, .22, .12), t_(OX), None, 1))
b.add('sheet', plate([(-1, -.75), (-.75, -1), (0, -.28), (.75, -1), (1, -.75), (.28, 0), (1, .75), (.75, 1), (0, .28), (-.75, 1), (-1, .75), (-.28, 0)], .2, t_(OX), None, tuple(MP(9.4, 10.0)[0] + Vector((0, 0, -.5))))) # there was something to be had there
# what others call a dewlap is a bell in a moose
b.add('bell', tube([(0, 34.5, -18.6), (0, 32.0, -19.2), (0, 29.6, -19.6)], [2.6, 1.7, .7], t_(FACE), 9, 5, 1, V3)); b.add('bell', ring(1.0, .3, t_(GOLD), (0, 29.4, -19.6), rot(90, 0, 0), 12, 5)); b.add('bell', lathe([(.4, 0), (1.5, -.5), (2.0, -2.2), (2.5, -4.2), (3.6, -5.4), (3.5, -5.9), (2.9, -5.6), (1.6, -3.6), (.02, -1.2)], t_(GOLD), 18, (0, 28.6, -19.6), None, 40)); b.add('bell', ball((0, 22.9, -19.6), 1.0, t_(UMBER), None, 2))
b.add('tail', tube([(0, 36.4, 26), (0, 36.0, 29), (0, 32.4, 30)], [1.4, 2.0, .2], t_(OXD), 8, 5, .8, (1, 0, 0)))
for i, (sd, x, z, r) in enumerate(((2, 2, -6, 17), (5, -17, 11, 10), (7, 16, 15, 9.5), (9, -19, -13, 6.5), (12, 21, -12, 5.6))): O = shifted(coast(sd, r, 30 if r > 12 else 20, .22), x, z); b.add('blank', lay(on_flat((0, .05 + .03 * i, 0)), grow(O, .5), GOLD, .16, 30, .2)); b.add('blank', lay(on_flat((0, .05 + .03 * i, 0)), O, ('#d8c8a4', '#f4e8cc'), .3, 30, .2)) # where it has been, there is nothing any more
for i in range(6): an = i / 6 * math.tau; b.add('gulls', gull((math.sin(an) * (12 + 3 * (i % 2)), 66 + 2.2 * math.sin(i * 2.1), -8 - math.cos(an) * 9), 4.6, rot(0, 0, 9 * (-1) ** i), INKP[0]))
out['Anonymoose'] = b
finish(out, dict(Narwhere=21, Cartogiraffe=30, Anonymoose=72), sys.argv, BG)
