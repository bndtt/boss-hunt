"""Ragnarok's two strongest and the boss.   sh tools/blender.sh creatures_ragna2.py [-- look back Eightstorm]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from ragna_kit import *
from ragna_kit import _t, _shape
out = {}
BG = (.012, .055, .065)

# ------------------------------------------------------------------ Eightstorm: the war horse of the end of the world. Six hooves on the ground, two in the air, and the northern lights caught in its mane
e = Asset('Eightstorm').seg('body', (0, 15, 0)).seg('neck', (0, 19.0, -4.6), 'body').seg('head', (0, 26.6, -10.0), 'neck').seg('jaw', (0, 24.4, -10.2), 'head').seg('mane', (0, 24.6, -5.6), 'neck').seg('maneB', (0, 20.0, -1.6), 'body').seg('tail', (0, 17.6, 8.4), 'body').seg('tailB', (0, 15.2, 13.0), 'tail')
def coat(lo, hi, y0=7.0, y1=13.0): # storm grey, darker towards the hooves
    a, b, c, d = rgb(lo), rgb(hi), rgb('#28304c'), rgb('#54648c'); return lambda p, n: mix(mix(c, d, .5 + .44 * n[1] - .14 * n[2]), mix(a, b, .52 + .42 * n[1] - .14 * n[2]), smooth(y0, y1, p[1] + .5 * math.sin(p[2] * 1.7 + p[0])))
CT = coat('#4c5a74', '#a4b0c0'); CTF = _t('#4c5a74', '#a4b0c0'); CTD = _t('#2c3854', '#647490'); LEGD = _t('#28304c', '#5c6c94'); GLO = '#18b478'
AUR = [lambda p, n, u: mix(mix(rgb('#0c9c7c'), rgb('#18c48c'), min(1, u * 2)), rgb('#7c3cd8'), smooth(.45, 1, u)), lambda p, n, u: mix(mix(rgb('#0c7c9c'), rgb('#14b4a4'), min(1, u * 2)), rgb('#5838c8'), smooth(.4, 1, u)), lambda p, n, u: mix(mix(rgb('#34bc74'), rgb('#6cdc94'), min(1, u * 2)), rgb('#14949c'), smooth(.4, 1, u))]
AUM = [lambda p, n, u: mix(rgb('#0a6c64'), mix(rgb('#1cb48c'), rgb('#6c40c4'), smooth(.45, 1, u)), min(1, .3 + u * 1.6 + .2 * n[1])), lambda p, n, u: mix(rgb('#0c4c78'), mix(rgb('#1c90b0'), rgb('#5838b8'), smooth(.4, 1, u)), min(1, .3 + u * 1.6 + .2 * n[1])), AUR[2]]
AUR[2] = lambda p, n, u: mix(mix(rgb('#109c68'), rgb('#18b480'), min(1, u * 2)), rgb('#0c6c94'), smooth(.4, 1, u))
bd = blob([ball((0, 16.6, -4.6), (4.7, 5.0, 4.2), CT), ball((2.2, 15.4, -7.0), (2.5, 3.2, 2.2), CT), ball((-2.2, 15.4, -7.0), (2.5, 3.2, 2.2), CT), ball((0, 15.4, .4), (3.9, 3.7, 5.0), CT), ball((0, 15.6, 5.4), (4.2, 4.0, 3.8), CT), ball((2.7, 14.8, 6.0), (2.4, 3.6, 3.0), CT), ball((-2.7, 14.8, 6.0), (2.4, 3.6, 3.0), CT), ball((0, 20.0, -3.2), (2.5, 2.0, 3.0), CT)], .42, 1200, 3); e.add('body', bd)
# the neck: arched like a bow, chin to its chest
NK = Limb([(0, 17.6, -4.2), (0, 22.4, -5.0), (0, 26.2, -7.0), (0, 26.6, -10.4)], [4.7, 3.9, 3.0, 2.0], (1, 0, 0), 1.0, 14)
def neckp(u, a, k=1.0): t, sd, o = NK.frame(u); r = NK.r(u) * k; return NK.pos(u) + sd * math.cos(a) * r * 1.12 + o * math.sin(a) * r * .74
e.add('neck', loft([[neckp(i / 9, j / 14 * math.tau) for j in range(14)] for i in range(10)], CTF, 50))
for i in range(6): # plates over its crest, their edges hanging down on both sides
    u0 = .1 + i * .145; F_ = []; n = 8
    for j in range(n):
        a0, a1 = [math.radians(-112 + 224 * (j + q) / n) for q in (0, 1)]; F_.append(facing([neckp(u0, a0, 1.16), neckp(u0, a1, 1.16), neckp(u0 + .17, a1, 1.08), neckp(u0 + .17, a0, 1.08)], neckp(u0, (a0 + a1) / 2) - NK.pos(u0))); F_.append(facing([neckp(u0, a0, 1.16), neckp(u0, a1, 1.16), neckp(u0, a1, .96), neckp(u0, a0, .96)], NK.pos(u0 - .1) - NK.pos(u0)))
    e.add('neck', _shape(F_, (IRON, IRONL)[i % 2]), 'c')
# the head: short, deep and hard, modelled lying along -z and then bent down
HM, HA, HS = rot(-50, 0, 0), Vector((0, 26.4, -10.6)), 1.95; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(e, 'head', at_h(sh), mt); X = lambda sh, mt='m': e.add('head', at_h(sh), mt)
HR = [[(0, .62, -5.0), (.46, .56, -5.0), (.72, .1, -5.0), (.5, -.42, -4.85), (0, -.46, -4.8)], [(0, .98, -4.4), (.74, .86, -4.35), (1.08, .1, -4.3), (.84, -.6, -4.1), (0, -.62, -4.1)], [(0, .96, -3.5), (.66, .86, -3.45), (.9, .16, -3.4), (.78, -.52, -3.3), (0, -.55, -3.3)], [(0, 1.3, -2.3), (.86, 1.2, -2.25), (1.14, .3, -2.2), (1.06, -.66, -2.1), (0, -.7, -2.1)],
      [(0, 1.7, -1.2), (1.2, 1.6, -1.15), (1.36, .5, -1.1), (1.42, -1.2, -1.0), (0, -1.3, -1.0)], [(0, 1.7, 0), (1.2, 1.5, 0), (1.46, .3, .1), (1.5, -1.75, .1), (0, -1.85, .1)], [(0, 1.3, 1.2), (.9, 1.1, 1.2), (1.1, 0, 1.2), (.95, -1.2, 1.1), (0, -1.3, 1.1)]]
X(carved(HR, [CTF, CTD, LEGD], lambda i, j: 2 if i < 2 else 1 if j == 3 else 0, 26, (2, 0)))
e.add('jaw', at_h(carved([[(0, -.62, -4.6), (.5, -.58, -4.5), (.44, -1.05, -4.4), (0, -1.15, -4.3)], [(0, -.62, -3.5), (.66, -.54, -3.4), (.58, -1.2, -3.3), (0, -1.3, -3.2)], [(0, -.64, -1.9), (.94, -.5, -1.8), (.84, -1.3, -1.7), (0, -1.4, -1.6)]], [LEGD], None, 28))); e.add('jaw', at_h(ball((0, -.62, -3.6), (.5, .26, 1.0), '#14b48c', None, 1)), 'g')
H(plate([(-.2, -.06), (.08, -.16), (.22, .06), (0, .17)], .3, GLO, rot(0, -30, 0) @ rot(0, 0, 24), (.52, .36, -4.92)), 'g') # it breathes light
CH = [[(0, 1.16, -4.0), (.34, 1.08, -3.9), (.26, .8, -3.8)], [(0, 1.3, -3.0), (.62, 1.2, -2.9), (.7, .7, -2.8)], [(0, 1.8, -1.9), (.95, 1.6, -1.8), (1.0, 1.2, -1.6)], [(0, 2.2, -.7), (1.2, 1.9, -.6), (1.25, 1.4, -.5)], [(0, 2.0, .7), (.7, 1.75, .7), (.6, 1.4, .7)]]
X(carved([[*q, (0, q[-1][1], q[-1][2])] for q in CH], [IRON, GOLD], lambda i, j: 0 if j == 0 else 1, 22), 'c'); X(rune(4, lambda x, y: (x, 2.12 - .08 * abs(x), -1.0 + y), .5, .15, .1, GLO, (0, 1, -.1)), 'g')
# an iron brow that comes down over the eyes, and under it the glare
H(tube([(.62, 1.5, -3.0), (1.16, 1.8, -1.9), (1.75, 2.1, -.9), (2.3, 2.5, .6), (2.7, 3.1, 2.5)], [.2, .58, .6, .42, .03], IRONL, 6, 11, .62, (0, 1, 0), 24))
m = rot(0, -42, 0) @ rot(30, 0, 0) @ rot(0, 0, 30); C = Vector((1.3, 1.02, -2.15)); H(plate([(-.72, -.12), (-.1, -.42), (.62, -.28), (.86, .18), (0, .34)], .3, INK, m, tuple(C))); H(plate([(-.56, -.1), (-.06, -.32), (.5, -.2), (.7, .12), (0, .14)], .3, '#18c080', m, tuple(C + m @ Vector((0, 0, -.14)))), 'g')
H(locks([((.7, 1.5, .5), (.3, 1, .35), (0, .2, -1), 1.7, .7, .02, 0, .5)], [lambda p, n, u: CTF(p, n)]))
# chest plate, shoulder and flank plates
CP = [[(0, 20.2, -8.0), (1.8, 20.0, -7.7), (3.4, 19.4, -6.8), (4.0, 18.8, -6.0)], [(0, 17.8, -9.6), (2.3, 17.6, -9.3), (4.4, 17.2, -8.0), (5.2, 16.8, -6.0)], [(0, 14.8, -9.7), (2.2, 14.6, -9.4), (4.3, 14.6, -8.0), (5.1, 14.8, -5.8)], [(0, 11.4, -8.0), (.9, 12.0, -8.2), (3.0, 12.8, -7.4), (4.2, 13.4, -5.8)]]
for sgn in (1, -1): e.add('body', grid([[(p[0] * sgn, p[1], p[2]) for p in r] for r in CP], IRON, 24, around=(0, 16, 0)), 'c')
for L_ in ([CP[0][i] for i in range(4)], [CP[3][0], CP[3][1], CP[3][2], CP[3][3], CP[2][3], CP[1][3]]): both2(e, 'body', tube([Vector(p) + Vector((0, 0, -.08)) for p in L_], [.28] * 4, GOLD, 5, 2 * len(L_)), 'c')
e.add('body', rune(4, lambda x, y: (x, 16.4 + y, -9.95 + abs(x) * .14), 1.7, .13, .12, GLO), 'g')
for i, (x, y, z) in enumerate(((3.6, 20.2, -5.6), (4.7, 18.6, -5.2), (5.3, 16.6, -4.8))): both2(e, 'body', spike((x, y, z), (.8, .5, -.5), 2.2 - .3 * i, .5, STEEL), 'c')
for sh in lames((2.6, 17.0, -4.4), (3.0, 3.9, 2.9), (-70, 62), (66, -8), 3): both2(e, 'body', sh, 'c')
for sh in lames((2.4, 15.7, 6.0), (2.9, 4.1, 3.5), (-66, 66), (74, 4), 4): both2(e, 'body', sh, 'c')
# mane and tail: the northern lights
def lights(sg, P, n, L, wd, seed, dirf, side=.4, wing=(-1, 0, 1)):
    q = random.Random(seed); A = []
    for i in range(n):
        u = i / (n - 1); p, t = P.pos(u), P.frame(u)[0]
        for s in wing: d = Vector(dirf(u)) + Vector((s * side + q.uniform(-.1, .1), q.uniform(-.1, .1) - abs(s) * .12, 0)); A.append((p + Vector((s * .5, 0, 0)), d, Vector((s * .8, .7, -.6)), L(u) * q.uniform(.8, 1.15) * (1.15 - .12 * abs(s)), wd * q.uniform(.85, 1.2), q.uniform(-.24, .06), (i + s) % 3, .4))
    e.add(sg, locks([a for a in A if a[6] != 2], AUM)); e.add(sg, locks([a for a in A if a[6] == 2], AUR), 'g') # all of it glowing would burn out to white
CR = Limb([(0, 29.4, -9.4), (0, 28.8, -6.0), (0, 26.0, -3.6), (0, 23.0, -2.2)], [1] * 4, (1, 0, 0)); CR2 = Limb([(0, 22.6, -1.8), (0, 21.2, -.2), (0, 19.6, 1.8)], [1] * 3, (1, 0, 0))
lights('mane', CR, 9, lambda u: 6.8 + 2.4 * math.sin(u * 3), 1.9, 3, lambda u: (0, .95 - .35 * u, .8), .78, (-2, -1, 0, 1, 2)); lights('maneB', CR2, 5, lambda u: 6.0 - 2 * u, 1.6, 4, lambda u: (0, .55 - .2 * u, 1), .5)
T1, T2 = Limb([(0, 18.2, 8.2), (0, 19.0, 10.6), (0, 16.6, 13.2)], [1] * 3, (1, 0, 0)), Limb([(0, 16.0, 12.8), (0, 13.4, 14.8)], [1] * 2, (1, 0, 0))
lights('tail', T1, 7, lambda u: 5.8 + 2 * u, 1.8, 5, lambda u: (0, .5 - 1.0 * u, 1), .4); lights('tailB', T2, 5, lambda u: 7 - 1.5 * u, 1.7, 6, lambda u: (0, -.5 - .2 * u, .8), .4)
# eight legs, each pair further out than the one before, so that they can be counted from ahead; the first pair never comes down
for nm, h, kn, an, k in (('A', (2.5, 16.0, -6.6), (3.0, 14.2, -12.2), (2.4, 9.0, -11.0), 1.4), ('B', (3.6, 15.0, -4.0), (5.4, 8.4, -6.6), (6.0, 2.5, -4.6), 1.45), ('C', (3.6, 14.2, 2.4), (9.0, 8.6, 4.6), (11.0, 2.5, 2.6), 1.35), ('D', (2.6, 14.6, 6.6), (3.6, 8.4, 9.4), (3.9, 2.5, 7.0), 1.45)):
    h, kn, an = Vector(h), Vector(kn), Vector(an); up_ = nm == 'A'; fr = nm in 'AB'; ft = Vector((an.x, 0, an.z - .7)); C1, C2 = (CTF, coat('#4c5a74', '#a4b0c0', 10, 15)) if up_ else (CT, CT); e.seg2('leg' + nm, tuple(h)).seg2('shin' + nm, tuple(kn), 'leg' + nm)
    e.add2('leg' + nm, blob([ball(tuple(h + UP * .2), (1.4 * k, 2.1 * k, 1.6 * k), C1), tube([h, h.lerp(kn, .5) + Vector((.1, 0, -.15 if fr else .3)), kn], [1.5 * k, 1.05 * k, .7 * k], C1, 10, 6), ball(tuple(kn), .8 * k, C1)], .24, 230, 2))
    e.add2('shin' + nm, tube([kn + (kn - an).normalized() * .3, kn.lerp(an, .4), kn.lerp(an, .85), an], [.76 * k, .56 * k, .48 * k, .64 * k], C2, 9, 6))
    M = rot(-68, 0, 0) if up_ else I3; HB = an + M @ Vector((0, -2.5, -.7)); W = lambda x, y, z, HB=HB, M=M: tuple(HB + M @ Vector((x, y, z))); e.add2('shin' + nm, tube([an, W(0, 1.2, .1)], [.64 * k, .66 * k], LEGD, 9, 2))
    e.add2('shin' + nm, lathe([(.02, 0), (1.1 * k, 0), (1.02 * k, .6), (.74 * k, 1.5), (.02, 1.5)], IRONL, 10, tuple(HB), M, 30)); e.add2('shin' + nm, ring(.84 * k, .16, GOLD, W(0, 1.45, .05), M, 10, 4), 'c')
    e.add2('shin' + nm, locks([(an + Vector((math.cos(a) * .5, .1, math.sin(a) * .5 + .1)), (math.cos(a) * .55, -.5 if i % 2 else .5, math.sin(a) * .55 + .75), (math.cos(a), .4, math.sin(a)), 2.5, 1.0, -.1, i % 3) for i, a in enumerate((-.6, .3, 1.2, 2.0, 2.9, 3.8))], AUR), 'g')
    d = (an - kn).normalized(); GU = carved([[(0, .9, -.5), (.1, .8, -.4), (0, .7, -.2)], [(0, .1, -1.05), (.82, 0, -.3), (0, -.1, -.1)], [(0, -1.4, -.85), (.56, -1.5, -.3), (0, -1.5, -.1)], [(0, -2.8, -.66), (.06, -2.8, -.5), (0, -2.8, -.45)]], [STEEL], None, 22); mm = rot(math.degrees(math.atan2(-d.z, -d.y)), 0, 0); e.add2('shin' + nm, moved(GU, mm, kn, k), 'c')
out['Eightstorm'] = e

# ------------------------------------------------------------------ Rootwyrm: it has gnawed at the world tree for so long that the roots grow out of its head
w = Asset('Rootwyrm').seg('body', (0, 6, 6)).seg('neckA', (0, 15.5, -1.6), 'body').seg('neckB', (0, 21.6, -1.0), 'neckA').seg('head', (0, 26.2, -4.2), 'neckB').seg('jaw', (0, 25.4, -5.4), 'head').seg('coilA', (0, 4.2, 9.0), 'body').seg('coilB', (0, 4.0, 19.0), 'coilA').seg('tail', (0, 2.8, 28.0), 'coilB')
SCV = [P3('#38185c', '#6c3ca4', '#a878d8'), P3('#2c1450', '#54308c', '#8458bc'), P3('#4c2074', '#8c50bc', '#d098ec')]; SKV, SKVD = _t('#2c1450', '#6c3ca4'), _t('#1e1038', '#482878'); BEL = _t('#8c6c4c', '#f0d8a8'); BELD = _t('#6c5040', '#c8a880')
TRK = Limb([(0, 25.6, -3.4), (0, 22.2, -.6), (0, 17.6, -1.0), (0, 12.4, -2.8), (0, 7.6, 1.6), (0, 4.4, 7.6), (0, 3.8, 10.4)], [1.9, 2.2, 2.9, 4.2, 3.5, 2.9, 2.6], (1, 0, 0), 1, 14)
def skin_(L, u0, u1, n=6, k=1.0, col=SKV, seg=14): return loft([[L.pos(u0 + (u1 - u0) * i / n) + L.frame(u0 + (u1 - u0) * i / n)[1] * math.cos(j / seg * math.tau) * L.r(u0 + (u1 - u0) * i / n) * k + L.frame(u0 + (u1 - u0) * i / n)[2] * math.sin(j / seg * math.tau) * L.r(u0 + (u1 - u0) * i / n) * k for j in range(seg)] for i in range(n + 1)], col, 50)
def belly(L, u0, u1, n, a=62, at=180, k=1.05): # plates across its front, each over the next; with up = x, 0 degrees is its back
    F = [[], []]
    for i in range(n):
        v0, v1 = u0 + (u1 - u0) * i / n, u0 + (u1 - u0) * (i + 1.12) / n
        for j in range(5):
            A = [math.radians(at - a + 2 * a * (j + q) / 5) for q in (0, 1)]; W = lambda v, b, kk: (lambda f: L.pos(v) + (f[1] * math.cos(b) + f[2] * math.sin(b)) * L.r(v) * kk)(L.frame(v)); c = L.pos((v0 + v1) / 2); nrm = W(v0, (A[0] + A[1]) / 2, 1) - L.pos(v0)
            F[0].append(facing([W(v0, A[0], k + .1), W(v0, A[1], k + .1), W(v1, A[1], k), W(v1, A[0], k)], nrm)); F[1].append(facing([W(v0, A[0], k + .1), W(v0, A[1], k + .1), W(v0, A[1], k - .1), W(v0, A[0], k - .1)], L.pos(v0) - L.pos(v1)))
    return [_shape(F[0], BEL), _shape(F[1], BELD)]
for sg, u0, u1, rows, bl in (('neckB', 0, .2, 5, 4), ('neckA', .17, .4, 6, 5), ('body', .36, 1, 12, 12)):
    w.add(sg, skin_(TRK, u0, u1, 9 if sg == 'body' else 4)); adds(w, sg, belly(TRK, u0 + .015, u1 - (.12 if sg == 'body' else .0), bl, 58)); w.add(sg, scales(TRK, u0 + .01, u1 - .02, rows, 9, 2.3 if sg != 'neckB' else 1.6, lambda i, j: 2 if (i + j) % 5 == 0 else (i + j) % 2, SCV, -122, 122, .22, 3))
C1 = Limb([(0, 4.4, 7.0), (0, 3.6, 10.6), (2.6, 6.6, 14.4), (2.2, 6.4, 17.4), (0, 3.4, 20.6)], [2.9, 2.7, 2.6, 2.4, 2.2], (1, 0, 0), 1, 12); C2 = Limb([(.4, 4.0, 19.4), (-1.2, 2.6, 22.4), (-3.0, 2.8, 25.4), (-.8, 2.3, 28.8)], [2.2, 2.0, 1.8, 1.5], (1, 0, 0), 1, 12); C3 = Limb([(-1.0, 2.4, 28.2), (1.4, 1.9, 31.0), (3.4, 3.4, 34.0), (3.0, 7.0, 36.6)], [1.5, 1.2, .8, .2], (1, 0, 0), 1, 10)
for sg, L, rows, per, sz in (('coilA', C1, 9, 10, 2.1), ('coilB', C2, 7, 9, 1.8), ('tail', C3, 8, 7, 1.4)):
    w.add(sg, skin_(L, 0, 1, 7, 1, SKV, 12)); w.add(sg, scales(L, .02, .95, rows, per, sz, lambda i, j: 2 if (i + j) % 5 == 0 else (i + j) % 2, SCV, -118, 118, .22, 5))
# thorns of root wood down its back
def thorns(sg, L, us, sz):
    for i, u in enumerate(us): t, n, o = L.frame(u); p = L.pos(u) + n * L.r(u) * .8; k = sz(i); w.add(sg, tube([p, p + n * k * .55 + t * k * .1, p + n * k + t * k * .55], [k * .2, k * .15, .02], (BARKL, BARK)[i % 2], 5, 4, .7, (1, 0, 0), 28))
thorns('neckB', TRK, (.03, .09, .15), lambda i: 2.4 + .4 * i); thorns('neckA', TRK, (.21, .28, .35), lambda i: 3.6 + .3 * i); thorns('body', TRK, (.42, .5, .58, .67, .76, .86), lambda i: 4.6 - .4 * i)
for sg, L, us, z0 in (('coilA', C1, (.2, .36, .52, .68, .85), 2.6), ('coilB', C2, (.2, .45, .7), 2.0), ('tail', C3, (.05, .3, .55), 1.5)): thorns(sg, L, us, lambda i: z0)
w.add('tail', blaze((2.95, 6.4, 36.4), 4.4, .9, 7, (EMB, EMBL, EMBD), (0, 0, 1.0), 3), 'g')
# the head
HM, HA, HS = rot(-13, 0, 0), Vector((0, 26.2, -4.4)), 1.46; at_h = lambda sh: moved(sh, HM, HA, HS); H = lambda sh, mt='m': both2(w, 'head', at_h(sh), mt); X = lambda sh, mt='m': w.add('head', at_h(sh), mt)
DR = [[(0, .75, -7.6), (.5, .7, -7.5), (.74, .25, -7.5), (.6, -.2, -7.3), (0, -.25, -7.2)], [(0, 1.35, -6.8), (.8, 1.25, -6.6), (1.1, .45, -6.6), (.95, -.4, -6.4), (0, -.3, -6.4)], [(0, 1.1, -5.2), (.72, 1.02, -5.1), (1.12, .4, -5.1), (1.15, -.35, -5.0), (0, -.3, -5.0)], [(0, 1.5, -3.6), (.95, 1.42, -3.5), (1.5, .6, -3.5), (1.75, -.35, -3.4), (0, -.3, -3.4)], [(0, 2.4, -2.1), (1.5, 2.35, -2.0), (2.05, 1.1, -1.9), (2.5, -.3, -1.8), (0, -.3, -1.8)], [(0, 2.9, -.2), (1.75, 2.7, -.1), (2.5, 1.2, 0), (2.8, -.6, .2), (0, -.7, .2)], [(0, 2.5, 1.8), (1.3, 2.2, 1.9), (2.0, .7, 1.9), (2.0, -1.0, 1.9), (0, -1.2, 1.9)]]
X(carved(DR, [SKV, _t('#54308c', '#a470d4'), _t('#5c1c2c', '#a0444c')], lambda i, j: 2 if j == 3 else 1 if j == 0 else 0, 24)); H(ball((.55, .95, -7.05), (.2, .2, .3), INK, None, 1))
JM = rot(-20, 0, 0); at_j = lambda sh: at_h(moved(sh, JM, (0, 0, 0), 1, (0, -.4, .4))); J = lambda sh, mt='m': both2(w, 'jaw', at_j(sh), mt)
w.add('jaw', at_j(carved([[(0, -.5, -7.0), (.45, -.45, -6.9), (.5, -.8, -6.8), (0, -1.0, -6.6)], [(0, -.6, -5.8), (.95, -.5, -5.6), (.95, -1.1, -5.5), (0, -1.45, -5.4)], [(0, -.6, -3.4), (1.4, -.45, -3.3), (1.35, -1.25, -3.2), (0, -1.65, -3.1)], [(0, -.5, -.6), (2.2, -.3, -.4), (2.0, -1.4, -.4), (0, -1.9, -.4)]], [SKVD, _t('#5c1c2c', '#a0444c')], lambda i, j: 1 if j == 0 else 0, 26))); w.add('jaw', at_j(ball((0, -.5, -3.0), (.9, .3, 2.6), EMB, None, 1)), 'g')
FG = _t('#a89070', '#fff0d0')
for x, z, L in ((.55, -7.0, 1.5), (.95, -6.0, 1.0), (1.05, -5.0, 1.3), (1.4, -4.0, .8), (1.7, -3.2, .9)): H(claw((x, -.2, z), (.06, -1, -.05), L, .24, FG, 0))
for x, z, L in ((.4, -6.7, 1.7), (.85, -5.6, .9), (1.1, -4.5, 1.1), (1.4, -3.4, .8)): J(claw((x, -.55, z), (.1, 1, -.05), L, .22, FG, 0))
m = rot(0, -44, 0) @ rot(0, 0, 24); C = Vector((1.8, 1.55, -2.35)); H(plate([(-.8, -.1), (-.1, -.4), (.7, -.3), (.95, .16), (0, .3)], .3, INK, m, tuple(C))); H(plate([(-.6, -.06), (-.06, -.28), (.52, -.2), (.7, .1), (0, .18)], .3, '#c8d810', m, tuple(C + m @ Vector((0, 0, -.14)))), 'g'); H(box(tuple(C + m @ Vector((.02, -.04, -.32))), (.12, .4, .06), INK, m)); H(tube([(.6, 1.75, -4.0), (1.5, 2.2, -2.9), (2.3, 2.7, -1.4), (2.6, 3.3, .2)], [.16, .5, .46, .05], SKVD, 6, 8, .8))
# roots for antlers, burning at their ends
RT = [([(1.0, 2.5, -.6), (2.6, 4.6, .6), (5.0, 5.4, 1.6), (7.0, 7.6, 1.4), (7.4, 11.0, .2)], [.95, .85, .7, .5, .08]), ([(4.4, 5.2, 1.4), (6.2, 4.6, .8), (8.4, 5.4, -.2), (9.8, 7.6, -.8)], [.6, .5, .36, .06]), ([(2.7, 4.6, .7), (2.8, 7.2, 1.2), (4.0, 9.6, .8), (3.6, 12.4, .4)], [.6, .5, .36, .06]), ([(6.9, 7.4, 1.4), (8.6, 8.8, 1.6), (9.4, 11.2, 1.0)], [.4, .3, .05]), ([(2.0, 1.6, 1.0), (4.4, 1.4, 2.0), (6.6, 2.4, 2.0), (8.2, 1.8, 1.4)], [.7, .55, .36, .05])]
RT = [([(x * 1.08, 1.6 + (y - 1.6) * .66, z) for x, y, z in P], [q * 1.12 for q in R_]) for P, R_ in RT]
for i, (P, R_) in enumerate(RT): H(gnarl(P, R_, (BARKL, BARK)[i % 2], 7, 4 * len(P) - 4, .14, 1.6)); H(cracks(P, R_, 3 if i else 6, 3 + i, EMB, .34), 'g'); p1, p0 = Vector(P[-1]), Vector(P[-2]); H(blaze(tuple(p1 - (p1 - p0) * .22), 2.3, .5, 5, (EMB, EMBL, EMBD), tuple((p1 - p0) * .12), i), 'g')
H(locks([((2.4, .8, 1.2), (1, .2, .8), (0, .8, -.6), 3.4, 1.4, .06, 2), ((2.4, -.2, 1.2), (1, -.25, .8), (0, .8, -.6), 3.0, 1.3, .06, 0), ((2.0, -.9, 1.0), (.8, -.8, .8), (0, .6, -.6), 2.4, 1.1, .06, 1), ((1.9, 1.7, 1.4), (.8, .5, .9), (0, .8, -.6), 3.0, 1.2, .06, 1)], SCV))
# two arms, and it drags the rest of itself along on them
sh_, el, hd = Vector((3.6, 12.6, -2.4)), Vector((8.0, 8.4, 1.0)), Vector((8.4, 1.8, -5.0)); w.seg2('leg', tuple(sh_)).seg2('shin', tuple(el), 'leg')
AU, AF = Limb([sh_ - Vector((1.2, -.4, 0)), sh_.lerp(el, .5) + Vector((.2, .8, .2)), el], [2.9, 2.2, 1.6], V3), Limb([el, el.lerp(hd, .45) + Vector((.5, .2, .4)), hd], [1.7, 1.8, 1.0], V3)
w.add2('leg', skin_(AU, 0, 1, 5, 1, SKV, 11)); w.add2('leg', ball(tuple(el), 1.66, SKV, None, 2)); w.add2('leg', scales(AU, .04, .95, 5, 8, 2.1, lambda i, j: 2 if (i + j) % 5 == 0 else (i + j) % 2, SCV, -180, 180, .2, 6)); w.add2('shin', skin_(AF, 0, 1, 5, 1, SKV, 10)); w.add2('shin', scales(AF, .02, .86, 6, 7, 1.7, lambda i, j: 2 if (i + j) % 5 == 0 else (i + j) % 2, SCV, -180, 180, .2, 8)); w.add2('leg', tube([el + Vector((0, 0, .6)), el + Vector((.6, .8, 2.4)), el + Vector((.8, 2.6, 4.0))], [.8, .5, .03], BARKL, 6, 5, 1, (1, 0, 0), 28))
w.add2('shin', blob([ball((8.4, 1.4, -5.6), (1.9, 1.3, 1.9), SKV)], .3, 90, 1))
for dx, dz, k in ((-1.5, -1.3, .9), (-.5, -1.9, 1.05), (.6, -1.9, 1.05), (1.6, -1.2, .95), (-1.7, .5, .8)): b_ = Vector((8.4 + dx * .8, 1.3, -5.6 + dz * .7)); d = Vector((dx * .5, 0, dz)).normalized(); w.add2('shin', tube([b_, b_ + d * 1.6 * k + UP * .5, b_ + d * 2.7 * k - UP * .5], [.75 * k, .6 * k, .5 * k], SKVD, 7, 4)); w.add2('shin', tube([b_ + d * 2.3 * k + UP * .1, b_ + d * 3.7 * k + UP * .3, b_ + d * 4.8 * k - UP * 1.2], [.5 * k, .4 * k, .03], FG, 6, 5, 1, (1, 0, .01)), 'c')
out['Rootwyrm'] = w

bossf = pathlib.Path(__file__).parent / 'creatures_ragna_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_ragna_boss.py', 'exec'))
SIZES = dict(Eightstorm=33, Rootwyrm=32, Fenrir=66)
if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], SIZES[nm], 'fhqs')
    sys.exit()
finish(out, SIZES, sys.argv, BG)
