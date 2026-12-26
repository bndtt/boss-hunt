"""The Night Post's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_post1.py [-- look back SnailMail]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from post_kit import *
from post_kit import _t, _open
out = {}

# ------------------------------------------------------------------ Snail Mail: carries a whole roll of stamps for a letter it has not dared to post yet
b = Asset('SnailMail').seg('foot', (0, .6, 1)).seg('neck', (0, 2.2, -4.4), 'foot').seg('head', (0, 6.0, -7.2), 'neck').seg2('stalk', (.9, 7.0, -7.6), 'head').seg('roll', (0, 6.2, 1.0), 'foot').seg('trailA', (0, .4, 7.4)).seg('trailB', (0, .3, 12.2), 'trailA')
SK, SOLE = _t('#1c6a64', '#84dcb8'), _t('#c89c74', '#ffe6c0', .3); SPOT = _t('#3c9c84', '#b8f4cc')
def skin(p, n): return mix(SOLE(p, n), SK(p, n), smooth(.5, 1.1, p[1] + .16 * math.sin(p[2] * 2.2)))
b.add('foot', blob([tube([(0, .9, -7.2), (0, 1.1, -3), (0, 1.2, 2), (0, .8, 6), (0, .4, 9.4)], [1.7, 2.1, 2.3, 1.5, .3], skin, 14, 14, .56, V3 if False else (0, 1, 0)), ball((0, 1.7, .8), (2.0, 1.2, 3.0), skin)], .24, 620, 3))
b.add('neck', blob([tube([(0, 1.1, -3.4), (0, 2.2, -6.0), (0, 4.6, -7.2), (0, 6.2, -7.5)], [1.9, 1.75, 1.35, 1.4], skin, 12, 10, 1, (1, 0, 0))], .22, 420, 3))
b.add('head', blob([ball((0, 6.2, -7.6), (1.55, 1.35, 1.6), SK), ball((0, 5.6, -8.4), (1.2, .85, 1.1), SK)] + [ball((q * .85, 7.0, -7.7), .5, SK) for q in (1, -1)], .16, 420, 3))
b.add('head', tube([(-.62, 5.5, -9.36), (0, 5.24, -9.52), (.62, 5.5, -9.36)], [.05, .1, .05], INKC, 5, 6)); [b.add('head', ball((q * 1.12, 5.72, -8.98), (.34, .24, .16), ROSES, rot(0, q * -40, 0), 1)) for q in (1, -1)]
for q, sg in ((1, 'R'), (-1, 'L')): # two round-headed pins
    b.add('stalk' + sg, tube([(q * .85, 7.0, -7.7), (q * 1.35, 8.6, -8.0), (q * 1.75, 10.0, -8.5)], [.42, .27, .24], SK, 7, 6)); b.add('stalk' + sg, ball((q * 1.8, 10.5, -8.6), .82, INKC, None, 2)); b.add('stalk' + sg, ball((q * 1.6, 10.86, -9.24), .24, '#ffffff', None, 1)); b.add('stalk' + sg, ring(.4, .13, BRASS, (q * 1.7, 9.8, -8.42), rot(-18, 0, q * -14), 8, 4))
[b.add('foot', ball((q * 1.96, 1.5 - .1 * abs(z), z * 1.6 - .4), (.12, .2, .3), SPOT, None, 1)) for q in (1, -1) for z in (-3, -2, 2, 3)]
# the roll: one strip of stamps, three and a half times round itself
CY, CZ, RO, PITCH, TURNS, A0 = 6.7, 1.0, 4.9, 1.04, 3.2, math.radians(24); KIND = ('moon', 'fish', 'flower', 'bird', 'boat', 'key', 'peak', 'heart', 'whale', 'house')
def coil(a): r = RO - PITCH * (a - A0) / math.tau; return r, Vector((0, CY + r * math.sin(a), CZ + r * math.cos(a)))
def strip_(path, half, th, up, tooth=.2, cap=True):
    """A perforated band: path = middle line, up = outer side at each point."""
    rows = []
    for i, (p, u) in enumerate(zip(path, up)): w = half - (0 if i > 78 else tooth if i % 2 else 0) - (.12 if i > 78 else 0); rows.append([p + Vector((-w, 0, 0)) + u * th / 2, p + Vector((w, 0, 0)) + u * th / 2, p + Vector((w, 0, 0)) - u * th / 2, p + Vector((-w, 0, 0)) - u * th / 2])
    return loft(rows, PAPER, 30)
def stampon(sg, mid, N, along_, kind, half, L):
    """One printed stamp on the strip: its colour and its picture."""
    bg, pics = PICS[kind]; m = face(N, along_); P = P_(mid, m); k = half * 1.12
    b.add(sg, mark(rect(-half * .76, -L * .4, half * .76, L * .4), tuple(P(0, 0, -.05)), m, 1, bg)); [b.add(sg, mark([(x * k, y * k * 1.05) for x, y in o], tuple(P(0, 0, -.09 - .035 * i)), m, 1, c)) for i, (o, c) in enumerate(pics)]
n = 0; a = A0; PT, UPS = [], []
while a < A0 + TURNS * math.tau: r, p = coil(a); PT.append(p); UPS.append((p - Vector((0, CY, CZ))).normalized()); a += (.42 if a < A0 + math.tau * 1.02 else .62) / r
b.add('roll', strip_(PT, 2.35, .5, UPS)); b.add('roll', lathe([(.02, -1.75), (RO - .5, -1.75), (RO - .5, 1.75), (.02, 1.75)], '#3c2a3c', 24, (0, CY, CZ), rot(0, 0, 90)))
b.add('roll', lathe([(1.35, -2.5), (1.35, 2.5), (.8, 2.5), (.8, -2.5), (1.35, -2.5)], KRAFT, 14, (0, CY, CZ), rot(0, 0, 90), 40)); [b.add('roll', lathe([(.02, 0), (.7, 0), (.6, .3), (.02, .35)], BRASS, 10, (q * 2.0, CY, CZ), rot(0, 0, -90 * q), 40)) for q in (1, -1)]
LS = math.tau * RO / 9
def bent(o, a0, k, lift, col):
    """A picture that follows the curve of the roll."""
    if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(o, o[1:] + o[:1])) < 0: o = o[::-1]
    def at(x, y): a = a0 - y * k / RO; p = coil(a)[1]; return p + (p - Vector((0, CY, CZ))).normalized() * lift + Vector((x * k, 0, 0))
    q = [at(x, y) for x, y in o]; sh = sheet([q], col); return sh if sum(f.normal.dot(B(coil(a0)[1] - Vector((0, CY, CZ)))) for f in sh.bm.faces) > 0 else sheet([q[::-1]], col)
for i in range(9): # printed face by face: flat facets, so that a stamp stays a stamp
    a = A0 + (i + .5) * math.tau / 9; r, p = coil(a); N = UPS[0] * 0 + (p - Vector((0, CY, CZ))).normalized(); T_ = Vector((0, -math.cos(a), math.sin(a)))
    rows = [[Vector((x, 0, 0)) + coil(a + (j / 5 - .5) * LS * .82 / r)[1] + (coil(a + (j / 5 - .5) * LS * .82 / r)[1] - Vector((0, CY, CZ))).normalized() * .3 for x in (-1.72, 1.72)] for j in range(6)]; b.add('roll', grid(rows, PICS[KIND[i]][0], 60, None, (0, CY, CZ))); k = 2.75; [b.add('roll', bent(o, a, k, .4 + .05 * j, c)) for j, (o, c) in enumerate(PICS[KIND[i]][1])]
# and what has come off it already
TR = catmull([coil(A0)[1], (0, 5.6, 6.5), (0, 2.6, 7.4), (0, .7, 8.8), (0, .22, 11.0), (0, .5, 13.0), (0, .22, 15.0), (0, .9, 17.6)], 48)
def upn(i): t = (TR[min(i + 1, 48)] - TR[max(i - 1, 0)]).normalized(); return Vector((0, t.z, -t.y))
for sg, i0, i1 in (('roll', 0, 22), ('trailA', 22, 36), ('trailB', 36, 48)):
    b.add(sg, strip_([TR[i] + (Vector((0, .02, 0)) if sg == 'trailB' else Vector()) for i in range(i0, i1 + 1)], 2.35, .22, [upn(i) for i in range(i0, i1 + 1)]))
run, due, n = 0, 1.9, 0
for k in range(1, 47):
    run += (TR[k] - TR[k - 1]).length
    if run >= due and (k < 21 or 23 < k < 34 or 37 < k): due += LS; n += 1; stampon('roll' if k < 22 else 'trailA' if k < 36 else 'trailB', tuple(TR[k] + upn(k) * .14), upn(k), TR[k - 1] - TR[k + 1], KIND[(n * 3 + 1) % 10], 2.2, 3.1)
out['SnailMail'] = b

# ------------------------------------------------------------------ P.S.: a letter, and what it nearly forgot to say. The big one has the lantern, the small one has the big one
b = Asset('PostScript').seg('dear', (-2.4, 5.2, 0)).seg('eyes', (-2.4, 9.2, -1.2), 'dear').seg('armR', (2.3, 8.2, 0), 'dear').seg('armL', (-7.1, 8.2, 0), 'dear').seg('lamp', (-10.2, 7.5, -1.6), 'armL').seg2('leg', (2.0, 5.0, 0)).seg('tiny', (7.0, 2.4, .2)).seg('look', (7.0, 4.3, -.8), 'tiny').seg('hand', (4.8, 4.6, .2), 'tiny').seg('wave', (9.2, 4.4, .2), 'tiny').seg('toeR', (7.9, 2.2, .2)).seg('toeL', (6.1, 2.2, .2))
for nm in ('legR', 'legL'): b.segs[nm]['pivot'] = (b.segs[nm]['pivot'][0] - 2.4, 5.0, 0)
def envelope(sg, c, w, h, d, m, bars, sealr):
    P = P_(c, m); z = -d / 2; b.add(sg, box(c, (w, h, d), PAPER, m, .34 * d, 1.0, 50)); k = .83
    b.add(sg, plate([(-w / 2 * k, h / 2 * k), (0, -h * .1), (w / 2 * k, h / 2 * k)], .16, PAPER2, m, tuple(P(0, 0, z - .02)), 0, 20)); adds(b, sg, [mark([(q * w * .42, -h * .4), (q * w * .39, -h * .43), (q * w * .02, -h * .08), (q * w * .05, -h * .05)], tuple(P(0, 0, z - .02)), m, 1, PAPER3) for q in (1, -1)])
    adds(b, sg, rim(tuple(P(0, 0, z - .015)), w, h, m, .07 * w, *bars) + rim(tuple(P(0, 0, d / 2 + .015)), w, h, m @ rot(0, 180, 0), .07 * w, *bars) + wax(tuple(P(0, -h * .06, z - .1)), sealr, m, 'h', WAX, 14, w)); mb = m @ rot(0, 180, 0)
    adds(b, sg, smudge(tuple(P(-.06 * w, .02 * h, d / 2 + .02)), .5 * w, mb, INKL, 1) + stamp_(tuple(P(-.27 * w, .17 * h, d / 2 + .03)), .22 * w, .28 * w, mb, 'house', None, 4, 5)); return P
M1, M2 = rot(-3, 0, 2), rot(-6, 0, -5); C1, C2 = (-2.4, 8.6, 0), (7.0, 4.2, .2); PB, PS = envelope('dear', C1, 9.6, 7.0, 2.0, M1, (9, 6), 1.15), envelope('tiny', C2, 4.8, 3.6, 1.3, M2, (7, 4), .62)
for q in (1, -1):
    e = PB(q * 2.05, 1.05, -1.14); b.add('eyes', ball(tuple(e), (.5, .78, .16), INKC, M1, 2)); b.add('eyes', ball(tuple(PB(q * 2.05 - .16, 1.36, -1.3)), (.17, .2, .07), '#ffffff', M1, 1)); b.add('eyes', tube([PB(q * 1.35, 2.16, -1.12), PB(q * 2.1, 2.44, -1.14), PB(q * 2.8, 2.06, -1.12)], [.07, .13, .05], INKC, 5, 5))
    b.add('dear', ball(tuple(PB(q * 3.15, -.25, -1.06)), (.55, .36, .08), ROSES, M1, 1)); b.add('look', ball(tuple(PS(q * 1.05, .62, -.76)), (.36, .5, .12), INKC, M2, 2)); b.add('look', ball(tuple(PS(q * 1.05 - .1, .84, -.87)), (.13, .15, .05), '#ffffff', M2, 1)); b.add('tiny', ball(tuple(PS(q * 1.6, -.12, -.7)), (.3, .2, .06), ROSES, M2, 1))
b.add('dear', tube([PB(-.95, -1.95, -1.06), PB(0, -2.42, -1.08), PB(.95, -1.95, -1.06)], [.07, .14, .07], INKC, 5, 6)); b.add('look', ball(tuple(PS(0, -1.12, -.7)), (.2, .24, .08), INKC, M2, 1))
CORD, MIT, SHOE, TROU = _t('#a8743c', '#f4cc88'), _t('#a81828', '#ff5a4c'), _t('#5c2c18', '#b87040'), _t('#26346c', '#5c78d0')
b.add('armR', tube([PB(4.7, -.3, 0), (3.6, 7.2, -.5), (4.6, 5.8, -.3)], [.42, .4, .4], CORD, 7, 7)); b.add('armR', ball((4.75, 5.4, -.3), (.8, .74, .7), MIT, None, 2)); b.add('hand', tube([PS(-2.3, .1, 0), (4.5, 4.5, -.2), (4.75, 5.1, -.3)], [.3, .28, .28], CORD, 6, 5)); b.add('hand', ball((4.8, 5.0, -.75), .42, MIT, None, 1)); b.add('wave', tube([PS(2.3, .1, 0), (10.1, 3.9, -.1), (10.7, 3.0, -.3)], [.3, .28, .28], CORD, 6, 5)); b.add('wave', ball((10.8, 2.7, -.3), .5, MIT, None, 1))
b.add('armL', tube([PB(-4.7, -.3, 0), (-8.6, 7.7, -.5), (-10.0, 8.5, -1.5)], [.42, .4, .4], CORD, 7, 7)); b.add('armL', ball((-10.2, 8.6, -1.6), (.8, .76, .76), MIT, None, 2)); LM, LG = lantern((-10.2, 7.5, -1.6), 1.6, 4.0, GLOW2, BRASS, 6); adds(b, 'lamp', LM); adds(b, 'lamp', LG, 'g')
for q, sg in ((1, 'R'), (-1, 'L')):
    x = -2.4 + q * 2.0; b.add('leg' + sg, tube([(x, 5.6, 0), (x, 3.2, -.12), (x, 1.0, .1)], [.72, .66, .6], TROU, 8, 5, 1, V3)); b.add('leg' + sg, ball((x, .62, -.6), (.95, .62, 1.5), SHOE, None, 2)); b.add('leg' + sg, ball((x, .22, -.62), (1.04, .22, 1.62), PAPER3, None, 1)); b.add('leg' + sg, ring(.68, .14, STRR, (x, 1.5, .02), None, 9, 4))
    x = 7.0 + q * .9; b.add('toe' + sg, tube([(x, 2.6, .2), (x, 1.5, .1), (x, .6, .2)], [.42, .4, .36], TROU, 7, 4, 1, V3)); b.add('toe' + sg, ball((x, .4, -.2), (.6, .4, .95), SHOE, None, 1)); b.add('toe' + sg, ring(.42, .09, STRR, (x, .95, .15), None, 8, 3))
out['PostScript'] = b

# ------------------------------------------------------------------ Seal of Approval: it has looked at you and it approves. Nobody knows what of
b = Asset('SealApproval').seg('body', (0, 2.6, 2.6)).seg('chest', (0, 4.4, -.6), 'body').seg('head', (0, 9.2, -3.0), 'chest').seg('sig', (0, 12.4, -6.2), 'head').seg2('brow', (.9, 11.8, -5.2), 'head').seg2('flip', (2.7, 4.2, -1.6)).seg('tailA', (0, 2.4, 6.0), 'body').seg('tailB', (0, 2.0, 9.4), 'tailA').seg2('fin', (.7, 2.4, 11.4), 'tailB').seg('pool', (0, .1, 0))
def waxy(lo, hi, sh='#ffc4b4'):
    f, s, L1, L2 = _t(lo, hi, .42), rgb(sh), Vector((-.42, .74, -.52)).normalized(), Vector((.6, .66, -.3)).normalized()
    return lambda p, n: mix(f(p, n), s, .85 * smooth(.94, .985, Vector(n).dot(L1)) + .4 * smooth(.96, .99, Vector(n).dot(L2)))
RW, RW2 = waxy('#7a0a1c', '#ec3038'), waxy('#560818', '#c0202e')
b.add('body', blob([tube([(0, 3.4, -2.4), (0, 3.3, 1), (0, 2.9, 4), (0, 2.5, 7)], [2.7, 3.1, 2.6, 1.8], RW, 16, 10, .9, (0, 1, 0)), ball((0, 2.6, -1.4), (3.0, 2.4, 2.8), RW), ball((0, 4.6, -1.2), (2.75, 2.2, 2.5), RW)], .26, 760, 5))
b.add('chest', blob([tube([(0, 4.0, -.4), (0, 5.8, -1.8), (0, 8.2, -3.0), (0, 9.8, -3.5)], [2.2, 2.8, 2.1, 1.7], RW, 16, 10, 1, (1, 0, 0)), ball((0, 5.4, -2.2), (2.7, 2.6, 2.2), RW)], .26, 700, 4))
b.add('head', blob([ball((0, 10.4, -3.8), (2.05, 1.9, 2.2), RW), tube([(0, 10.4, -4.4), (0, 11.0, -6.6)], [1.5, .9], RW, 12, 4), ball((.62, 10.9, -6.2), (.85, .72, .8), RW), ball((-.62, 10.9, -6.2), (.85, .72, .8), RW), ball((0, 10.1, -5.7), (.8, .5, .9), RW2)], .17, 820, 3))
b.add('head', ball((0, 11.55, -6.85), (.62, .46, .42), INKC, None, 1)); b.add('head', tube([(-.8, 10.25, -6.3), (0, 10.0, -6.75), (.8, 10.25, -6.3)], [.05, .1, .05], '#3c0410', 5, 6))
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('head', ball((q * 1.38, 10.95, -5.1), (.42, .56, .42), INKC, rot(0, q * -34, 0), 2)); b.add('head', ball((q * 1.36 - .14, 11.24, -5.5), .15, '#ffffff', None, 1)); b.add('brow' + sg, tube([(q * .85, 11.85, -5.1), (q * 1.4, 12.05, -4.75), (q * 1.95, 11.75, -4.2)], [.1, .2, .07], RW2, 5, 5))
    [b.add('head', tube([(q * .9, 10.9 - .22 * i, -6.6), (q * 2.2, 11.1 - .5 * i, -6.9), (q * 3.2, 10.7 - .75 * i, -6.5)], [.06, .05, .02], BRASS, 3, 5)) for i in range(3)]
    fl = [(q * 2.4, 4.4, -1.8), (q * 3.9, 3.0, -2.2), (q * 4.9, 1.1, -3.2), (q * 5.9, .5, -4.9)]; b.add('flip' + sg, blob([tube(fl, [1.35, 1.4, 1.35, .7], RW2, 12, 10, .42, (q * -.4, .5, -.9)), ball((q * 2.6, 4.0, -1.6), (1.1, 1.3, 1.4), RW)], .2, 420, 2)); adds(b, 'flip' + sg, [ball((q * (4.6 + .5 * i), .42, -5.0 + .75 * i), (.36, .4, .5), RW2, None, 1) for i in range(3)])
    b.add('fin' + sg, blob([tube([(q * .5, 2.2, 11.0), (q * 1.8, 3.4, 12.8), (q * 3.0, 5.2, 14.0)], [.7, 1.2, .5], RW2, 10, 7, .36, (0, .6, -.8))], .18, 260, 2))
b.add('tailA', blob([tube([(0, 2.6, 5.2), (0, 2.2, 8), (0, 2.0, 10)], [1.7, 1.62, 1.15], RW, 13, 6, .9, (0, 1, 0))], .24, 280, 2)); b.add('tailB', blob([tube([(0, 2.1, 9.2), (0, 2.1, 10.6), (0, 2.5, 11.8)], [1.3, 1.0, .8], RW, 11, 5, .8, (0, 1, 0))], .2, 200, 2))
# the seal on the seal
NC = Vector((0, .34, -1)).normalized(); MC = face(NC); CC = Vector((0, 5.9, -4.45)); adds(b, 'chest', wax(tuple(CC), 2.35, MC, None, waxy('#8a1020', '#ff4a44'), 24, 2.0, .26))
CHECK = [(-.62, .04), (-.34, .32), (-.12, .06), (.5, .74), (.78, .5), (-.1, -.5)]; b.add('chest', plate([(x * 1.75, y * 1.75 - .12) for x, y in CHECK][::-1], .5, _t('#c88a4c', '#fff0c8', .3), MC, tuple(CC + NC * .5), .3, 40))
[b.add('chest', ball(tuple(CC + MC @ Vector((math.cos(a) * 1.55, math.sin(a) * 1.55, -.42))), .13, WAXL, None, 1)) for a in [i / 16 * math.tau for i in range(16)]]
# the hand stamp it balances
SG = rot(8, 0, -7); PG = P_((0, 11.95, -6.7), SG); adds(b, 'sig', [lathe([(.02, 0), (1.55, 0), (1.7, .16), (1.7, .56), (1.5, .74), (.6, .9), (.5, 1.3), (.66, 1.44), (.02, 1.5)], BRASS, 18, tuple(PG(0, 0, 0)), SG, 40), lathe([(.02, 1.4), (.62, 1.42), (.46, 1.9), (.5, 2.5), (.95, 3.5), (1.12, 4.2), (.95, 4.8), (.5, 5.15), (.02, 5.2)], WOODP, 14, tuple(PG(0, 0, 0)), SG, 60), ring(.62, .12, BRASS, tuple(PG(0, 1.5, 0)), SG, 12, 5), ring(.84, .09, BRASS, tuple(PG(0, 3.3, 0)), SG, 12, 4)])
# it sits where a seal belongs: on the flap of a letter, and the letter is its sledge
LW, LL = 13.6, 18.6; LM_ = rot(90, 0, 0); PL = P_((0, .34, 1.4), LM_); b.add('pool', box((0, .34, 1.4), (LW, .5, LL), PAPER, None, .12)); zt = -.27
b.add('pool', plate([(-LW * .42, LL * .43), (0, -LL * .1), (LW * .42, LL * .43)], .14, PAPER2, LM_, tuple(PL(0, 0, zt)), 0, 20)); adds(b, 'pool', [mark([(q * LW * .42, -LL * .42), (q * LW * .395, -LL * .435), (q * LW * .02, -LL * .08), (q * LW * .05, -LL * .06)], tuple(PL(0, 0, zt)), LM_, 1, PAPER3) for q in (1, -1)] + rim(tuple(PL(0, 0, zt - .01)), LW, LL, LM_, .92, 11, 13))
PW = lambda a, y: 1 + .09 * math.sin(3 * a + 1) + .05 * math.sin(7 * a); b.add('pool', _open(lathe([(4.7, .5), (4.75, .8), (4.4, 1.2), (3.6, 1.36), (2.0, 1.4), (.02, 1.4)], RW2, 26, (0, 0, -.2), None, 60, PW)))
out['SealApproval'] = b
finish(out, dict(SnailMail=13, PostScript=14, SealApproval=18), sys.argv, (.13, .16, .32))
