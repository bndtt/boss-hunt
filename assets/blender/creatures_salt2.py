"""Saltlick Observatory's two strongest, and its boss out of creatures_salt_boss.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_salt2.py [-- look back Lladder]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from salt_kit import *
from salt_kit import _t
out = {}
BG = (.10, .16, .30)

# ------------------------------------------------------------------ Lladder: hangs the stars back up, and lets you know what it thinks of your height
l = Asset('Lladder').seg('body', (0, 10, 0)).seg('neckA', (0, 11.6, -3.4), 'body').seg('neckB', (0, 15, -4.6), 'neckA').seg('head', (0, 23.2, -5.6), 'neckB').seg('jaw', (0, 23.0, -6.8), 'head').seg('star', (1.0, 22.6, -8.4), 'head').seg2('ear', (.75, 25.2, -5.4), 'head').seg2('lid', (1.05, 24.0, -6.6), 'head').seg('tail', (0, 11.6, 6.0), 'body').seg2('bag', (3.2, 10.8, 1.6), 'body')
for F_, z in (('F', -2.6), ('B', 4.4)): l.seg2('leg' + F_, (1.85, 8.6, z)).seg2('shin' + F_, (1.95, 4.4, z + (.25 if F_ == 'F' else .8)), 'leg' + F_)
SKL = _t('#7c4c40', '#d8a080')
q_ = random.Random(7); FL = []
for i in range(64): # curls, all of one skin
    a, b = q_.uniform(0, math.tau), q_.uniform(-.9, 1.0); c = math.sqrt(1 - b * b * .8); FL.append(ball((math.cos(a) * 3.0 * c, 10.2 + b * 2.8, .9 + math.sin(a) * 5.2 * c), q_.uniform(.7, 1.0), WOL, None, 1))
WB = blob([ball((0, 10.2, -1.2), (2.75, 2.9, 3.2), WOL, None, 3), ball((0, 10.3, 2.8), (2.75, 2.85, 3.0), WOL, None, 3)] + FL, .24, 3000, 0, .35, 80); l.add('body', WB)
for q, sg in ((1, 'R'), (-1, 'L')):
    for F_, z in (('F', -2.6), ('B', 4.4)):
        k = z + (.25 if F_ == 'F' else .8); l.add('leg' + F_ + sg, blob([tube([(q * 1.7, 9.2, z), (q * 1.9, 7.0, z + .1), (q * 1.95, 5.2, k)], [1.35, 1.15, .7], WOL, 10, 6, 1, V3)] + [ball((q * 1.92 + math.cos(a) * (.85 - .1 * j), 7.9 - 1.05 * j, z + .1 * j + math.sin(a) * (.9 - .1 * j)), .66, WOL, None, 1) for j in range(3) for a in [j * .8 + i * math.tau / 5 for i in range(5)]], .2, 520, 0, .35, 80)); l.add('leg' + F_ + sg, ball((q * 1.95, 4.6, k), .62, SKL, None, 2))
        l.add('shin' + F_ + sg, tube([(q * 1.95, 4.6, k), (q * 1.95, 2.6, k - .1), (q * 1.95, .8, z + .1)], [.6, .42, .48], SKL, 8, 6, 1, V3)); [l.add('shin' + F_ + sg, tube([(q * 1.95 + x, .95, z), (q * 1.95 + x * 1.1, .4, z - .4), (q * 1.95 + x, .0, z - .75)], [.36, .42, .3], INKN, 7, 4, .9, V3)) for x in (-.28, .28)]
# the neck: two ladders, and the upper one slides
N0, N1 = Vector((0, 10.4, -3.1)), Vector((0, 19.4, -4.9)); ND = (N1 - N0).normalized(); NF = Vector((0, ND.z, -ND.y)) # NF = out of the front of it
M0, M1 = N0 + ND * 3.4 + NF * .62, N0 + ND * 12.6 + NF * .62
adds(l, 'neckA', ladder(N0, N1, 2.5, 7, .26, WOD, COP)); adds(l, 'neckB', ladder(M0, M1, 1.75, 8, .22, BRS, WOD), 'm')
for q in (1, -1): l.add('neckA', box(tuple(N1 + Vector((q * 1.25, 0, 0)) + NF * .3), (.5, .9, 1.1), BRSD, turn_to(ND), .1)); l.add('neckB', box(tuple(M0 + Vector((q * .95, .2, 0)) - NF * .3), (.5, .8, 1.0), BRSD, turn_to(ND), .1)) # the guides
l.add('neckA', lathe([(.6, -.16), (.72, -.16), (.56, 0), (.72, .16), (.6, .16), (.02, .16)], BRS, 12, tuple(N1 + ND * .45 + NF * .1), rot(0, 0, 90), 30), 'c'); l.add('neckA', rod(N1 + ND * .45 + Vector((-1.3, 0, 0)), N1 + ND * .45 + Vector((1.3, 0, 0)), .14, BRSD, 5)); l.add('neckA', tube([N1 + ND * .5 - NF * .5, N0 + ND * 4.4 - NF * .5 + Vector((.12, 0, 0)), N0 + ND * 1.6 - NF * .45], [.09] * 3, IVO, 4, 6, 1, V3)) # the rope that pulls it up
RF = [ball((math.cos(a) * 1.65, 11.0 + .35 * math.sin(a * 3), -3.4 + math.sin(a) * 1.5), .95, WOL, None, 1) for a in [i / 9 * math.tau for i in range(9)]] + [ball((0, 10.8, -3.2), (1.7, 1.0, 1.6), WOL, None, 2)]; l.add('body', blob(RF, .25, 560, 1, .35, 80)) # a collar of wool round its foot
HC = Vector((0, 23.7, -6.0)); WF = [ball(tuple(HC + Vector((math.cos(a) * .95, -1.05 + .2 * math.sin(a * 2), .5 + math.sin(a) * .95))), .72, WOL, None, 1) for a in [i / 7 * math.tau for i in range(7)]] + [ball(tuple(HC + Vector((0, -1.0, .5))), 1.0, WOL, None, 2)]; l.add('neckB', blob(WF, .2, 420, 1, .35, 80))
l.add('head', blob([ball(tuple(HC + Vector((0, .1, .3))), (1.25, 1.2, 1.45), WOL, None, 3), ball(tuple(HC + Vector((0, -.35, -1.7))), (.82, .68, 1.35), SKL, None, 2), ball(tuple(HC + Vector((0, -.28, -2.7))), (.78, .62, .6), _t('#a07060', '#f0c4a4'), None, 2)], .15, 720, 2))
l.add('head', blob([ball(tuple(HC + Vector(v)), r, WOL, None, 1) for v, r in (((0, 1.45, .2), .85), ((.55, 1.3, -.35), .6), ((-.55, 1.3, -.35), .6), ((0, 1.3, -.85), .62), ((.3, 1.95, .1), .6), ((-.35, 1.9, .3), .6))], .17, 360, 1, .35, 80))
l.add('jaw', blob([ball(tuple(HC + Vector((0, -.95, -2.1))), (.58, .3, 1.05), SKL, None, 2)], .13, 160, 1)); l.add('head', tube([HC + Vector((-.3, -.05, -3.22)), HC + Vector((0, -.2, -3.32)), HC + Vector((.3, -.05, -3.22))], [.07, .1, .07], INKN, 4, 4)); l.add('head', tube([HC + Vector((0, -.2, -3.3)), HC + Vector((0, -.62, -3.26))], [.05, .04], INKN, 4, 1))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(0, -q * 56, 0); e = HC + Vector((q * .98, .22, -.78)); l.add('head', ball(tuple(e), (.44, .46, .3), INKN, m, 2), 'c'); l.add('head', ball(tuple(e + m @ Vector((-q * .12, .02, -.26))), .11, '#ffffff', None, 1), 'g')
    l.add('lid' + sg, ball(tuple(e + Vector((0, .2, 0))), (.52, .36, .38), _t('#6c4c64', '#b88c94'), m, 2)); l.segs['lid' + sg]['pivot'] = tuple(e)
    for i in range(4): x = (-.36 + .26 * i); p = e + m @ Vector((x, .1, -.32)); l.add('lid' + sg, tube([p, p + m @ Vector((x * .5, -.12, -.36)), p + m @ Vector((x * .9, .12, -.62))], [.08, .06, .02], INKN, 4, 3))
    l.add('ear' + sg, tube([HC + Vector((q * .7, 1.2, .5)), HC + Vector((q * 1.25, 2.3, .6)), HC + Vector((q * .95, 3.5, .5))], [.36, .46, .05], WOL, 7, 7, .6, V3)); l.add('ear' + sg, tube([HC + Vector((q * .75, 1.5, .25)), HC + Vector((q * 1.22, 2.3, .32)), HC + Vector((q * 1.0, 3.1, .3))], [.18, .28, .04], _t('#b86c6c', '#f4b0a4'), 6, 6, .5, V3))
MO = HC + Vector((.72, -.72, -2.6)); l.segs['star']['pivot'] = tuple(MO); l.add('star', tube([MO, MO + Vector((.5, -.5, 0)), MO + Vector((.5, -1.9, 0))], [.07] * 3, IVO, 4, 5, 1, V3)); put(l, 'star', mended(tuple(MO + Vector((.5, -3.6, 0))), 1.85, rot(0, 14, 0), 3))
# a blanket with a border of triangles, and what it carries
SB_ = lambda u, v, k=0: (lambda a: Vector((math.sin(a) * (3.45 + k), 10.0 + math.cos(a) * (3.5 + k), -.9 + 5.0 * v)))(math.radians(-104 + 208 * u))
def cloth(v0, v1, col, nu=14, k=0): l.add('body', grid([[SB_(i / nu, v0 + (v1 - v0) * j / 2, k) for i in range(nu + 1)] for j in range(3)], col, 60, None, (0, 10, 1.6)))
for v0, v1, c in ((0, .1, MUS), (.1, .16, PLUM), (.34, .4, PLUM), (.4, .6, COR), (.6, .66, PLUM), (.84, .9, PLUM), (.9, 1, MUS)): cloth(v0, v1, c)
for v0, v1 in ((.16, .34), (.66, .84)):
    for col, flip in ((TEA, 0), (IVO, 1)): n = 16; F = [[SB_((i + flip * .5) / n, v0 if not flip else v1, .0), SB_((i + 1 + flip * .5) / n, v0 if not flip else v1, .0), SB_((i + .5 + flip * .5) / n, v1 if not flip else v0, .0)] for i in range(n - flip)]; l.add('body', surf(outward(F, (0, 10, 1.6)), col, 60))
for v in (0, 1): l.add('body', tube([SB_(i / 12, v, .02) for i in range(13)], [.16] * 3, MUSD, 4, 14, 1, V3))
for q, sg in ((1, 'R'), (-1, 'L')):
    bc = Vector((q * 4.35, 8.0, 1.6)); WK = lambda p, n: mix(rgb('#7c4a20'), rgb('#e0a860'), .5 + .3 * n[1] - .12 * n[2] + .2 * (1 if (int(math.floor(p[1] * 2.6)) + int(math.floor(math.atan2(p[2] - 1.6, p[0] - q * 4.35) * 3.8))) % 2 else -1))
    l.add('bag' + sg, lathe([(.02, -1.4), (.95, -1.4), (1.3, -.6), (1.38, .5), (1.3, 1.3), (1.1, 1.3), (1.0, .7), (.02, .7)], WK, 18, tuple(bc), None, 40)); l.add('bag' + sg, ring(1.32, .17, LEA, tuple(bc + Vector((0, 1.32, 0))), None, 16, 5)); l.add('bag' + sg, tube([SB_(.5 + q * .28, .5, .1), bc + Vector((-q * .5, 1.9, 0)), bc + Vector((-q * .2, 1.2, 0))], [.18] * 3, LEAD, 5, 5, 1, V3))
    for x, z, r, od, tz in ((0, -.45, 1.15, 1, 20), (q * .25, .55, .95, None, -24)): put(l, 'bag' + sg, mended(tuple(bc + Vector((x, 1.75, z))), r, rot(0, q * 40 + z * 30, tz), od, 0, True, .3, False))
l.add('tail', blob([ball((0, 11.9, 6.0), (.8, .8, .9), WOL), ball((0, 11.5, 6.9), (.75, .95, .75), WOL), ball((0, 10.7, 7.2), (.6, .8, .55), WOL)], .2, 240, 1))
resize(l, ['head', 'jaw', 'star', 'earR', 'earL', 'lidR', 'lidL'], 1.22, tuple(HC + Vector((0, -1.0, .4))), tuple(HC + Vector((0, -.75, .3)))); out['Lladder'] = l

# ------------------------------------------------------------------ Nightjar: somebody has to keep the night somewhere during the day
n = Asset('Nightjar').seg('body', (0, 11, 0)).seg('stars', (0, 11, 0), 'body').seg('head', (0, 16.6, .2), 'body').seg('jaw', (0, 17.0, .4), 'head').seg('lidj', (0, 19.2, .4), 'head').seg('label', (0, 14.6, -3.9), 'body').seg('tail', (0, 7.2, 3.4), 'body').seg('foot', (0, 5.0, -.4), 'body').seg('star', (0, 4.0, -.4), 'foot').seg2('wing', (4.0, 13.4, .6), 'body').seg2('tip', (10.6, 19.4, .6), 'wing')
def JC(p, nn): # turquoise at the bottom, violet, and at the top the deepest blue there is. Of the height alone: a mesh has 255 colours
    y = p[1]; c = mix(rgb('#38a8b0'), rgb('#5c3ca4'), smooth(5.4, 9.2, y)); return mix(c, rgb('#17164e'), smooth(8.6, 13.2, y))
n.add('body', lathe([(.02, 4.7), (3.0, 4.7), (4.0, 5.0), (4.65, 5.8), (4.9, 6.9), (4.95, 8), (4.95, 9), (4.95, 10), (4.95, 11), (4.9, 12.4), (4.6, 13.4), (3.9, 14.1), (3.5, 14.5), (3.45, 16.0), (3.0, 16.0), (2.8, 15.2), (.02, 15.0)], JC, 30, (0, 0, 0), None, 50), 'c')
n.add('body', lathe([(3.05, 4.3), (3.9, 4.42), (4.35, 4.95), (4.0, 5.15), (.02, 5.15)], _t('#3c98a4', '#b4f0ec'), 26, (0, 0, 0), None, 50), 'c')
for y in (14.75, 15.4): n.add('body', ring(3.62, .2, BRSL, (0, y, 0), None, 26, 5), 'c')
for yaw, w_, y0, y1 in ((-38, 9, 7.0, 12.6), (-52, 4, 8.2, 11.6), (146, 9, 7.0, 12.6)): # the light on the glass
    P = [[(lambda a, r: Vector((math.sin(a) * r, y0 + (y1 - y0) * j / 4, -math.cos(a) * r)))(math.radians(yaw + w_ * (i - .5)), 5.12 - (.12 if j in (0, 4) else 0)) for i in (0, 1)] for j in range(5)]; n.add('body', grid(P, _t('#7ca0d8', '#d0ecff'), 60, None, (0, 9.8, 0)))
rs = random.Random(12); ON = lambda a, y, r=5.0: (Vector((math.sin(a) * r, y, -math.cos(a) * r)), rot(0, -math.degrees(a), 0))
for i in range(15): # the stars it has caught so far
    a, y = i / 15 * math.tau + rs.uniform(-.12, .12), 7.3 + (i * 5 % 9) * .58 + rs.uniform(-.2, .2); p, m = ON(a, y, 5.0); r = rs.choice([.42, .55, .8, .62]); [n.add('stars', x, 'g') for x in fstar(tuple(p), r, m @ rot(0, 0, rs.uniform(-20, 20)), .3, .46, '#f0b83c', '#d88c1c', None, back=False)]
for i in range(52): a = i / 52 * math.tau; y = 9.8 + 2.5 * math.sin(a * 2 + .6) + rs.gauss(0, .5) if i % 3 else rs.uniform(6.6, 13.0); p, m = ON(a, y, 4.98); n.add('stars', octa(tuple(p), rs.choice([.09, .12, .16]), rs.choice(['#c8b8f0', '#a8d8e8', '#f0d090']), 1.2), 'g')
# feathers the colour of the last quarter of an hour before dark
FEA, FEB, FEC, FED = _t('#4c3474', '#ac90cc'), _t('#342860', '#7464ac'), _t('#a87468', '#f8d4b0'), _t('#74486c', '#d0a0a8')
def HF(p, nn): c = FEA(p, nn); c = mix(c, FEC(p, nn), .75 * smooth(.35, .7, math.sin(p[0] * 2.6) * math.sin(p[1] * 2.2 + p[2] * 2.4))); return mix(c, FEB(p, nn), .5 * smooth(.2, -.5, nn[1]))
n.add('head', blob([ball((0, 17.7, .1), (3.05, 1.7, 2.9), HF, None, 3), ball((0, 17.1, -1.7), (2.55, .85, 2.1), HF, None, 2), tube([(0, 16.0, .4), (0, 17.4, .3)], [2.6, 2.7], HF, 14, 2, 1, V3)], .24, 1200, 2))
n.add('head', tube([(0, 17.25, -3.3), (0, 17.3, -4.2), (0, 16.8, -4.75)], [.6, .4, .08], INKN, 8, 5, .7, (1, 0, 0)), 'c')
n.add('jaw', blob([ball((0, 16.2, -1.0), (2.5, .5, 2.6), FED, None, 2)], .2, 340, 1)); n.add('jaw', ball((0, 16.42, -1.1), (2.15, .4, 2.2), _t('#8c2440', '#f07880'), None, 2)); n.add('head', ball((0, 16.75, -1.2), (2.2, .3, 2.1), _t('#6c1c38', '#c84c60'), None, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    m = rot(6, -q * 40, 0); e = Vector((q * 1.85, 18.05, -2.0)); n.add('head', ball(tuple(e), (1.02, .98, .55), _t('#b8660c', '#ffc840'), m, 2), 'c'); n.add('head', ball(tuple(e + m @ Vector((0, 0, -.28))), (.72, .72, .4), INKN, m, 2), 'c'); [n.add('head', x, 'g') for x in fstar(tuple(e + m @ Vector((q * .2, .24, -.68))), .27, m, .2, .46, '#fff0c0', '#f0d080', None, back=False)]
    n.add('head', tube([(q * .6, 18.6, -3.0), (q * 1.8, 19.15, -2.6), (q * 3.1, 18.7, -1.3)], [.16, .36, .14], FEC, 6, 6)); 
    for i in range(5): p = Vector((q * (1.0 + .38 * i), 17.0, -3.45 + .16 * i * i * .55)); n.add('head', tube([p, p + Vector((q * (.5 + .16 * i), -.1, -.7)), p + Vector((q * (1.2 + .2 * i), .25, -1.1 + .1 * i))], [.09, .06, .015], INKN, 4, 4)) # whiskers
# the lid: it has never managed to screw it on properly
LM = rot(5, 0, -9); LP = lambda x, y, z: Vector((0, 19.2, .3)) + LM @ Vector((x, y, z))
n.add('lidj', lathe([(3.5, 0), (3.95, .05), (4.0, .9), (3.75, 1.25), (3.1, 1.42), (.02, 1.5)], BRS, 36, tuple(LP(0, 0, 0)), LM, 35, lambda a, h: 1 + (.022 if int(round(a / math.tau * 36)) % 2 else -.022) * (.02 < h < 1.0)), 'c'); n.add('lidj', lathe([(3.5, .02), (3.0, .1), (.02, .1)], BRSD, 24, tuple(LP(0, -.06, 0)), LM, 35))
for i in range(5): a = i / 5 * math.tau + .3; n.add('lidj', lathe([(.34, 0), (.34, .05), (.02, .05)], INKN, 8, tuple(LP(math.sin(a) * 1.9, 1.42, math.cos(a) * 1.9)), LM, 30)) # air holes, all the same
for x in fstar(tuple(LP(0, 1.75, 0)), 1.0, LM @ rot(90, 0, 0), .24, .46, COR, CORD, None): n.add('lidj', x)
# the label
LB = Vector((0, 14.4, -3.8)); lm = rot(10, 0, 5); n.segs['label']['pivot'] = tuple(LB); n.add('label', ring(3.72, .1, IVO, (0, 14.15, 0), rot(3, 0, 0), 24, 4)); LQ = lambda x, y, z=0: tuple(LB + Vector((0, -.2, -1.4)) + lm @ Vector((x, y, z)))
n.add('label', plate([(-1.15, -.5), (-.6, 0), (.6, 0), (1.15, -.5), (1.15, -3.0), (-1.15, -3.0)][::-1], .16, PAPR, lm, LQ(0, 0), 0)); [n.add('label', x) for x in fstar(LQ(0, -1.85, -.1), .82, lm, .12, .46, NIT, NITD, None, back=False)]; n.add('label', ring(.2, .07, BRS, LQ(0, -.38, -.08), lm @ rot(90, 0, 0), 8, 3))
def feather(root, ang, L, w, col, lift, back=.35, tipc=None):
    d = Vector((math.sin(math.radians(ang)), -math.cos(math.radians(ang)) * math.cos(back), math.cos(math.radians(ang)) * math.sin(back))).normalized(); N = Vector((0, -math.sin(back), -math.cos(back))); N = (N - d * N.dot(d)).normalized(); m = Matrix(((-d).cross(N), -d, N)).transposed()
    if m.determinant() < 0: m = Matrix((N.cross(-d), -d, N)).transposed()
    c = (lambda p, nn, r=Vector(root), d=d, L=L: (tipc or FEC)(p, nn) if .62 < (Vector(p) - r).dot(d) / L < .8 else col(p, nn)) if tipc else col
    o = [plate([(x * w, -y * L) for x, y in ((-.34, -.02), (-.5, .4), (-.5, .62), (-.5, .8), (-.3, .95), (0, 1.0), (.3, .95), (.5, .8), (.5, .62), (.5, .4), (.34, -.02))], .16, col, m, tuple(root + N * lift))]
    if tipc: o.append(plate([(x * w, -y * L) for x, y in ((-.46, .6), (0, .66), (.46, .6), (.46, .75), (0, .81), (-.46, .75))], .22, tipc, m, tuple(root + N * lift)))
    return o
WG = Limb([(3.9, 13.2, .6), (7.4, 17.6, 1.0), (10.6, 19.4, .6), (14.6, 18.9, .4), (18.8, 16.9, 1.0)], [1.5, 1.15, .95, .7, .2], V3)
def wput(sg, sh, mt='m'): n.add(sg, sh, mt); n.add(sg[:-1] + 'L', mirror(sh), mt)
for i in range(15):
    u = (i + .4) / 14.6; sg = 'wingR' if u < .47 else 'tipR'; L = 6.6 + 3.2 * math.sin(min(1, u * 1.15) * math.pi / 2) - 3.2 * max(0, u - .82) * 5; an = -10 + 62 * max(0, u - .1) ** 1.2
    for x in feather(WG.pos(u), an, L, 1.75, (FEB, FEA)[i % 2], .1 * (i % 2), .32, IVO if 8 <= i <= 12 else (FEC if i % 2 else FED)): wput(sg, x)
for i in range(12):
    u = (i + .4) / 11.7; sg = 'wingR' if u < .47 else 'tipR'
    for lift in (.34, -.3):
        for x in feather(WG.pos(u), -8 + 56 * max(0, u - .1) ** 1.2, 4.0 - .9 * u, 1.75, (FED, FEA)[i % 2], lift, .32): wput(sg, x)
for i in range(10):
    u = (i + .4) / 9.8; sg = 'wingR' if u < .47 else 'tipR'
    for lift in (.56, -.5):
        for x in feather(WG.pos(u), -6 + 50 * max(0, u - .1) ** 1.2, 2.2 - .5 * u, 1.7, (FEC, FED)[i % 2], lift, .32): wput(sg, x)
for sg, a, b in (('wingR', 0, .5), ('tipR', .46, 1)): wput(sg, tube([tuple(WG.pos(a + (b - a) * i / 6)) for i in range(7)], [WG.r(a + (b - a) * i / 6) * .86 for i in range(7)], lambda p, nn: mix(FEC(p, nn), FED(p, nn), .8 * smooth(.35, .7, math.sin(p[0] * 2.1 + p[1] * 1.3))), 9, 9, 1, V3))
for nm in ('R', 'L'): n.segs['tip' + nm]['pivot'] = (WG.pos(.47).x * (1 if nm == 'R' else -1), WG.pos(.47).y, WG.pos(.47).z)
for i in range(7):
    a = (i - 3) * 17
    for x in feather(Vector((math.sin(math.radians(a)) * 1.6, 7.6, 4.3)), a, 8.6 - .5 * abs(i - 3), 1.9, (FEA, FEB)[i % 2], .11 * (i % 2), .72, FEC): n.add('tail', x)
n.add('tail', ball((0, 8.0, 4.4), (1.9, 1.3, .9), HF, None, 2))
for q in (1, -1): n.add('foot', tube([(q * 1.3, 4.7, -.2), (q * 1.1, 3.9, -.7), (q * .35, 3.55, -.5)], [.42, .26, .2], FED, 6, 5)); [n.add('foot', tube([(q * .4, 3.6, -.5 + z), (q * .1, 3.75, -.5 + z * 1.6), (-q * .25, 3.4, -.5 + z * 1.5)], [.17, .15, .04], FEC, 5, 4)) for z in (-.3, 0, .3)]
put(n, 'star', [(tube([(0, 3.7, -.5), (0, 2.9, -.5)], [.07, .07], IVO, 4, 1, 1, V3), 'm')] + mended((0, 1.5, -.5), 1.9, rot(0, -12, 0), 3)); n.segs['star']['pivot'] = (0, 3.6, -.5)
out['Nightjar'] = n
bossf = pathlib.Path(__file__).parent / 'creatures_salt_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_salt_boss.py', 'exec'))
finish(out, dict(Lladder=27, Nightjar=22, Telescopine=64), sys.argv, BG)
