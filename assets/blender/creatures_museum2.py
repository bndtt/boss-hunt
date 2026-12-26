"""After Hours, the two strongest: thick strokes, bold outlines; and the boss out of creatures_museum_boss.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_museum2.py [-- look back PopEasel]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from museum_kit import *
from museum_kit import _t, _shape
out = {}
BG = (.10, .20, .42)

# ------------------------------------------------------------------ Primate Collection: an orangutan in strokes as thick as your arm. He collects pictures. Of bananas
o = Asset('PrimateCollection').seg('body', (0, 8.6, 1.2)).seg('head', (0, 13.6, -3.0), 'body').seg('jaw', (0, 12.9, -5.0), 'head').seg('pic', (0, 11.2, -4.6), 'body').seg2('legF', (4.0, 12.0, -1.8)).seg2('shinF', (6.5, 6.9, -3.0), 'legF').seg2('legB', (2.3, 5.8, 2.2)).seg2('shinB', (3.7, 3.3, -.4), 'legB').seg('picR', (7.0, 9.8, -3.4), 'legFR').seg('picL', (-7.0, 9.8, -3.4), 'legFL')
UND = '#6c2414'
STK = [_t('#d8780c', '#ffd458'), _t('#cc5c08', '#ffac38'), _t('#b04008', '#f88424'), _t('#8c2c0c', '#d85c1c'), _t('#641c18', '#a83c20'), _t('#28348c', '#5c78d8'), _t('#8c2c5c', '#e07084')]
EYES_ = [Vector((3.6, 11.4, -.6)), Vector((-3.6, 11.4, -.6)), Vector((3.4, 6.6, 2.6)), Vector((-3.4, 6.6, 2.6)), Vector((0, 10.5, 4.4))] # the paint turns round these
def flow(p, n):
    v = Vector((0, -1, -.12)); 
    for i, c in enumerate(EYES_):
        d = p - c; k = 2.6 * math.exp(-(d.length / 3.0) ** 2); v += n.cross(d).normalized() * k * (1, -1, -1, 1, 1)[i]
    return v
def tone_(p, n, q): # rings of light and dark round each eye of the storm; blue where it is in the shade
    d = min((p - c).length for c in EYES_); k = .46 - .34 * n.y + .10 * n.z + .24 * math.sin(d * 2.5) + q.gauss(0, .07)
    return 5 if (n.y < -.2 and q.random() < .4) or q.random() < .035 else 6 if q.random() < .05 else max(0, min(4, int(k * 5)))
BO = blob([ball((0, 10.4, -1.4), (4.3, 3.6, 3.5), UND, None, 3), ball((0, 8.0, .8), (4.1, 3.8, 3.7), UND, None, 3), ball((0, 6.4, 2.4), (3.4, 2.6, 2.7), UND, None, 3), ball((3.0, 12.0, -1.6), (2.0, 1.7, 1.9), UND, None, 2), ball((-3.0, 12.0, -1.6), (2.0, 1.7, 1.9), UND, None, 2)], .4, 760, 4)
o.add('body', BO); adds(o, 'body', strokes(BO, flow, STK, tone_, (3.8, 5.6), .72, .3, 4, .86, 3))
for i, (c, r, w_, ry) in enumerate(((Vector((4.3, 11.9, -.9)), 1.7, .42, 78), (Vector((4.25, 6.9, 2.7)), 1.75, .44, 100))): # and where it turns, it is thickest
    [both2(o, 'body', swirl(tuple(c + Vector((.1 * j, 0, 0))), r * k, 1.9, w_, .5, STK[t], rot(0, -ry, 40 + 180 * j), 13)) for j, (k, t) in enumerate(((1.0, 0), (.72, 2)))]
DN = lambda p, n: Vector((p.x * .05, -1, .25 * math.sin(p.y * 1.3)))
def limb_(sg, P, R0, sd, L=(2.6, 3.8)): sh = tube(P, R0, UND, 10, 5, 1, V3); o.add2(sg, sh); [o.add2(sg, x) for x in strokes(sh, DN, STK, lambda p, n, q: 5 if q.random() < .07 else max(0, min(4, int((.45 - .36 * n.y + .1 * n.z + .22 * math.sin(p.y * 1.9 + p.x) + q.gauss(0, .08)) * 5))), L, .62, .26, 3, .86, sd)]
def lockc(sg, p, d, L, w, c, curl=1.0): # a long lock whose end rolls up
    p, d = Vector(p), Vector(d).normalized(); s = d.cross(Vector((0, .2, 1))).normalized() * curl; o.add2(sg, tube([p, p + d * L * .4 + s * L * .06, p + d * L * .78 - s * L * .04, p + d * L * .98 + s * L * .1, p + d * L * .88 + s * L * .26, p + d * L * .74 + s * L * .18], [w * .7, w, w * .9, w * .7, w * .5, w * .15], c, 5, 8, .6, V3, 60))
limb_('legF', [(3.4, 12.6, -1.6), (5.4, 10.4, -2.0), (6.6, 7.0, -2.8)], [1.9, 2.0, 1.55], 5); limb_('shinF', [(6.5, 7.6, -2.9), (6.7, 4.6, -3.4), (6.4, 1.6, -3.8)], [1.6, 1.6, 1.15], 6)
limb_('legB', [(2.2, 6.4, 2.2), (3.2, 4.9, .7), (3.7, 3.2, -.3)], [1.9, 1.7, 1.2], 7); limb_('shinB', [(3.7, 3.7, -.3), (3.8, 2.1, .5), (3.7, .9, 1.2)], [1.25, 1.05, .8], 8, (1.6, 2.3))
for i, (p, d, L) in enumerate((((4.6, 10.4, -1.0), (.1, -1, .15), 4.8), ((5.6, 9.0, -1.2), (.25, -1, .2), 4.6), ((6.6, 7.8, -1.8), (.35, -1, .3), 4.0), ((5.0, 9.6, -2.6), (-.2, -1, -.05), 4.4))): lockc('legF', p, d, L, .5, STK[(1, 2, 0, 3)[i]], 1 if i % 2 else -1)
for i, (p, d, L) in enumerate((((7.2, 5.8, -2.2), (.3, -1, .3), 4.0), ((7.6, 4.4, -3.0), (.35, -1, .1), 3.2), ((5.9, 5.2, -2.6), (-.35, -1, .2), 3.6))): lockc('shinF', p, d, L, .46, STK[(2, 0, 1)[i]], -1 if i % 2 else 1)
SK, SKL = _t('#3c2028', '#8c5c54'), _t('#7c4c3c', '#d8a07c')
for i in range(4): x = 5.5 + .56 * i; o.add2('shinF', tube([(x, 1.5, -3.9), (x + .02, 1.1, -4.9), (x, .42, -4.9), (x, .3, -4.1)], [.42, .4, .38, .3], SK, 7, 6, 1, (1, 0, 0)))
o.add2('shinF', ball((6.35, 1.3, -3.8), (1.15, .8, .9), SK, None, 2)); o.add2('shinB', blob([ball((3.7, .6, .7), (.95, .6, 1.5), SK, None, 2)] + [tube([(3.05 + .42 * i, .6, -.4), (3.0 + .46 * i, .5, -1.4), (3.0 + .46 * i, .25, -1.9)], [.32, .32, .22], SK, 6, 4, 1, (1, 0, 0)) for i in range(4)], .16, 320, 1))
# the head: a wide plate of a face, small eyes, a very satisfied mouth
HC = Vector((0, 14.3, -4.0)); HA = blob([ball(tuple(HC + Vector((0, .5, .8))), (2.5, 2.4, 2.2), UND, None, 3), ball(tuple(HC + Vector((0, -1.2, .8))), (2.6, 1.8, 1.8), UND, None, 2)], .3, 420, 3); o.add('head', HA); adds(o, 'head', strokes(HA, lambda p, n: Vector((p.x * .5, .8 if p.y > HC.y + .6 else -.9, .5)), STK, lambda p, n, q: max(0, min(4, int((.42 - .3 * n.y + q.gauss(0, .16)) * 5))), (2.2, 3.2), .66, .28, 3, .86, 9, keep=lambda p, n: p.z > HC.z - .9))
FP = blob([ball(tuple(HC + Vector((q * 1.95, -.1, -.5))), (1.75, 2.55, .75), SK, rot(0, -q * 14, q * 10), 3) for q in (1, -1)] + [ball(tuple(HC + Vector((0, .5, -.85))), (1.5, 1.5, .8), SK, None, 2)], .2, 460, 2); o.add('head', FP)
o.add('head', blob([ball(tuple(HC + Vector((0, -1.15, -1.5))), (1.55, 1.15, 1.15), SKL, None, 3), ball(tuple(HC + Vector((0, .1, -1.35))), (.55, .9, .55), SKL, None, 2)], .17, 420, 2)); o.add('jaw', blob([ball(tuple(HC + Vector((0, -2.0, -1.35))), (1.3, .62, .95), SKL, None, 2)], .15, 200, 1))
o.add('head', tube([HC + Vector((x, y, z)) for x, y, z in ((-1.35, -1.25, -2.1), (-.7, -1.66, -2.52), (0, -1.76, -2.66), (.7, -1.66, -2.52), (1.35, -1.25, -2.1))], [.05, .11, .12, .11, .05], INKB, 5, 8))
for q in (1, -1):
    e = HC + Vector((q * .62, .55, -1.55)); o.add('head', ball(tuple(e), (.4, .4, .28), _t('#c4700c', '#ffc038'), None, 2), 'c'); o.add('head', ball(tuple(e + Vector((0, 0, -.2))), (.24, .26, .14), INKB, None, 2), 'c'); o.add('head', ball(tuple(e + Vector((.1, .12, -.32))), .07, '#ffffff', None, 1), 'g'); o.add('head', ball(tuple(e + Vector((0, .3, .02))), (.55, .26, .34), SK, rot(0, 0, -q * 10), 2)); o.add('head', ball(tuple(HC + Vector((q * .26, -.62, -2.42))), (.16, .12, .12), INKB, None, 1))
for i, (x, y, dx, dy, c) in enumerate(((0, 2.4, .1, 3.2, 0), (.9, 2.3, .8, 2.7, 1), (-.9, 2.3, -.8, 2.8, 2), (1.7, 1.8, 1.7, 1.9, 2), (-1.7, 1.8, -1.7, 1.9, 1))): p = HC + Vector((x * .8, y * .8, .2)); d = Vector((dx, dy, -.3)); q = (1 if x >= 0 else -1); s_ = Vector((d.y, -d.x, 0)).normalized() * q; o.add('head', tube([p, p + d * .45, p + d * .86 + s_ * .2, p + d + s_ * .7, p + d * .74 + s_ * .95, p + d * .62 + s_ * .55], [.5, .55, .46, .36, .26, .08], STK[c], 5, 8, .6, V3, 60)) # the hair stands up in waves
for i, x in enumerate((-1.5, -.75, 0, .75, 1.5)): p = HC + Vector((x, -2.3 + .2 * abs(x), -1.0)); q = 1 if x >= 0 else -1; o.add('jaw' if abs(x) < 1 else 'head', tube([p, p + Vector((x * .2, -1.0, -.4)), p + Vector((x * .3, -2.1 + .3 * abs(x), -.1)), p + Vector((x * .3 + q * .5, -2.3 + .3 * abs(x), -.15)), p + Vector((x * .3 + q * .55, -1.8 + .3 * abs(x), -.2))], [.42, .48, .36, .24, .06], STK[(2, 1, 0, 1, 3)[i]], 5, 7, .6, V3, 60)) # and so does the beard, downwards
def banana(sg, at, w, h, k, m, bg, pose=0): # the pride of the house
    at = Vector(at); W = lambda x, y, z: at + m @ Vector((x, y, z)); adds(o, sg, moulding(w, h, [(0, .1, GLDL), (.12 * k, .3 * k, GLDD), (.4 * k, .5 * k, GLD), (.75 * k, .5 * k, GLDL), (k, .3 * k, GLD), (k, -.1, GLDD), (0, -.1, GLDD)], at, m)); [o.add(sg, shell(W(x * (w / 2 + .3 * k), y * (h / 2 + .3 * k), -.45 * k), m @ Vector((x, y, 0)), m @ Vector((0, 0, -1)), k * 1.15, GLDL, 5)) for x in (-1, 1) for y in (-1, 1)]
    o.add(sg, box(tuple(W(0, 0, .1)), (w + .1, h + .1, .2), bg, m)); c = _t('#d08c08', '#ffe04c'); t = rot(0, 0, pose); B_ = lambda x, y: W(*(t @ Vector((x * h, y * h, -.12)))); o.add(sg, tube([B_(-.34, .3), B_(-.28, .02), B_(-.05, -.2), B_(.25, -.22), B_(.36, -.12)], [.05 * h, .12 * h, .15 * h, .12 * h, .04 * h], c, 6, 8, .6, tuple(m @ Vector((0, 0, 1))), 60)); o.add(sg, tube([B_(-.34, .3), B_(-.36, .42)], [.05 * h, .04 * h], _t('#5c4010', '#a87c28'), 5, 1, 1, tuple(m @ Vector((0, 0, 1)))))
mp = rot(-14, 0, 4); banana('pic', (0, 8.9, -5.9), 3.6, 2.9, .72, mp, _t('#1c3478', '#3c64bc')); [o.add('pic', tube([(q * 1.9, 10.6, -5.5), (q * 2.6, 12.2, -4.4), (q * 2.6, 13.3, -2.4)], [.12] * 3, VEL, 5, 6, 1, V3)) for q in (1, -1)]
banana('picR', (7.6, 7.6, -5.3), 2.1, 2.5, .5, rot(-4, -14, -6), _t('#8c2440', '#c84c64'), 70); banana('picL', (-7.6, 7.8, -5.3), 2.6, 2.0, .5, rot(-4, 14, 8), _t('#146058', '#3ca894'), 180)
for q, sg in ((1, 'picR'), (-1, 'picL')): [o.add(sg, tube([(q * 7.6 + x, 9.3, -5.1), (q * 6.8, 10.2, -3.8)], [.09, .09], VEL, 4, 1, 1, V3)) for x in (-.7, .7)]
out['PrimateCollection'] = o

# ------------------------------------------------------------------ Pop Goes the Easel: nobody has ever finished this picture. It keeps coming out
p = Asset('PopEasel').seg('body', (0, 10.4, 0)).seg('canvas', (0, 12.4, -1.8), 'body').seg('burst', (0, 12.8, -2.6), 'canvas').seg('neckA', (0, 12.8, -2.4), 'body').seg('neckB', (0, 14.8, -6.8), 'neckA').seg('head', (0, 19.4, -6.6), 'neckB').seg('jaw', (0, 19.6, -7.6), 'head').seg2('ear', (1.3, 21.6, -6.4), 'head').seg2('paw', (1.1, 15.6, -7.0), 'neckB').seg('back', (0, 12.2, 1.0), 'body').seg('tail', (0, 11.0, 4.6), 'back').seg2('leg', (1.2, 19.6, -.6)).seg('legB', (0, 19.4, .6))
RE, YE, CY, WH, OR_, CR, PK = '#e8202c', '#ffcc10', '#10a4e0', '#f2e8d4', '#f07818', '#ffe2a8', '#ff6c9c'; F_ = flatc; w_ = .17
cm = lambda sg, sh, w=w_: comic(p, sg, sh, w)
for q, sg in ((1, 'legR'), (-1, 'legL')): cm(sg, bar((q * .9, 21.2, -.5), (q * 6.0, .5, -2.4), 1.05, F_(RE), .8)); cm(sg, box((q * 6.08, .35, -2.45), (1.5, .7, 1.4), F_(INKB)), .05)
cm('legB', bar((0, 20.4, .5), (0, .5, 8.4), 1.0, F_(RE), .8)); cm('legB', box((0, .35, 8.45), (1.5, .7, 1.4), F_(INKB)), .05)
cm('body', box((0, 21.0, -.3), (3.4, 1.6, 1.7), F_(YE))); cm('body', lathe([(.02, 0), (.7, 0), (.7, .5), (.3, .9), (.02, .9)], F_(CY), 8, (0, 21.8, -.3))); cm('body', box((0, 5.9, -3.2), (11.4, 1.0, 2.0), F_(YE))); cm('body', bar((0, 6.0, -1.8), (0, 20.6, -.6), .9, F_(RE), .7))
CM = rot(-8, 0, 0); CC = Vector((0, 12.4, -3.1)); CW = lambda x, y, z=0: CC + CM @ Vector((x, y, z)); cm('canvas', box(tuple(CC), (12.0, 11.2, .7), F_(WH), CM), .2)
p.add('canvas', raster(11.2, 10.4, .86, .4, CY, CM, CW(0, 0, -.38), lambda x, y: .35 + .75 * max(0, min(1, (1 - y) * .5)), lambda x, y: math.hypot(x, y) > 2.6)) # darker towards the bottom
for O, c, z in ((burst(11, 3.9, 5.9, 3), RE, -.5), (burst(11, 3.1, 4.8, 8, .5), YE, -.74)): s_ = cut(O, .24, c, CM, CW(0, .3, z)); cm('burst', _join(s_) if False else s_, .13)
p.add('burst', cut([(math.cos(t) * 2.15, math.sin(t) * 2.15) for t in [i / 18 * math.tau for i in range(18)]], .1, INKB, CM, CW(0, .3, -.92))[0])
for i in range(8): # flaps of torn canvas
    t = i / 8 * math.tau + .2; d = Vector((math.cos(t), math.sin(t), 0)); s_ = Vector((-d.y, d.x, 0)); a, b, c = CW(*(d * 2.1 + s_ * .72 + Vector((0, .3, -.9)))), CW(*(d * 2.1 - s_ * .72 + Vector((0, .3, -.9)))), CW(*(d * 2.9 + Vector((0, .3, -2.2)))); N_ = (b - a).cross(c - a).normalized() * .07; p.add('burst', _shape(outward([[a + N_, b + N_, c + N_], [a - N_, b - N_, c - N_], [a + N_, c + N_, c - N_, a - N_], [b + N_, c + N_, c - N_, b - N_]], tuple((a + b + c) / 3)), F_(WH)))
for q in (1, -1): [cm('canvas', x, .1) for x in cut([(0, .5), (.28, .28), (.12, -1.1), (-.12, -1.1), (-.28, .28)], .3, YE, CM @ rot(0, 0, -q * 42), CW(q * 5.0, 5.0, -.5))] # two exclamation marks without a sentence
# the weasel
def fur(p_, n): return rgb(CR) if (n[2] < -.35 and abs(p_[0]) < 1.0) or (n[1] < -.55 and p_[2] > -6.4) else rgb(OR_)
NP = Limb([(0, 12.8, -.6), (0, 12.9, -3.6), (0, 13.4, -6.0), (0, 15.6, -7.6), (0, 18.0, -7.2), (0, 20.0, -6.8)], [1.55, 1.6, 1.62, 1.55, 1.4, 1.3], (1, 0, 0), 1, 12); PN = lambda u0, u1: tube([tuple(NP.pos(u0 + (u1 - u0) * i / 5)) for i in range(6)], [NP.r(u0 + (u1 - u0) * i / 5) for i in range(6)], fur, 14, 9, 1, (1, 0, 0))
cm('neckA', PN(0, .52)); cm('neckB', PN(.46, 1)); p.segs['neckB']['pivot'] = tuple(NP.pos(.49))
HD = Vector((0, 20.6, -7.2)); hs = blob([ball(tuple(HD), (2.15, 1.75, 1.9), OR_, None, 3), ball(tuple(HD + Vector((0, -.45, -1.7))), (1.35, .95, 1.4), CR, None, 3), ball(tuple(HD + Vector((1.15, -.55, -.7))), (1.0, .85, 1.0), CR, None, 2), ball(tuple(HD + Vector((-1.15, -.55, -.7))), (1.0, .85, 1.0), CR, None, 2)], .2, 760, 2, .1); cm('head', hs)
cm('head', ball(tuple(HD + Vector((0, .05, -3.05))), (.5, .38, .36), INKB, None, 2), .02); cm('jaw', blob([ball(tuple(HD + Vector((0, -1.35, -1.55))), (1.0, .42, 1.2), CR, None, 2)], .15, 200, 1, .1), .13); p.add('jaw', ball(tuple(HD + Vector((0, -1.12, -1.6))), (.85, .25, 1.05), RE, None, 2)); p.add('head', ball(tuple(HD + Vector((0, -1.05, -1.5))), (.95, .28, 1.1), INKB, None, 2)); [p.add('head', box(tuple(HD + Vector((x, -1.05, -2.62))), (.34, .5, .16), F_('#fff6e4'))) for x in (-.2, .2)]
for q in (1, -1):
    m = rot(6, -q * 20, -q * 6); e = HD + Vector((q * .85, .62, -1.5)); cm('head', ball(tuple(e), (.72, .95, .42), '#fff6e4', m, 2), .12); p.add('head', ball(tuple(e + m @ Vector((-q * .12, -.08, -.36))), (.34, .5, .16), INKB, m, 2)); p.add('head', ball(tuple(e + m @ Vector((q * .04, .2, -.5))), .13, '#ffffff', None, 1), 'g')
    cm('head', bar(e + Vector((-q * .75, 1.15 - .0, -.1)), e + Vector((q * .75, 1.55, .15)), .32, F_('#8c3408'), .3), .08)
    cm('ear' + 'LR'[q > 0], ball(tuple(HD + Vector((q * 1.55, 1.6, .5))), (.85, .85, .42), OR_, rot(0, -q * 14, 0), 2), .14); p.add('ear' + 'LR'[q > 0], ball(tuple(HD + Vector((q * 1.6, 1.62, .18))), (.5, .5, .2), PK, rot(0, -q * 14, 0), 2))
    for i in range(3): a = HD + Vector((q * 1.1, -.35 - .24 * i, -2.3)); p.add('head', tube([a, a + Vector((q * 1.0, .15 - .16 * i, -.1)), a + Vector((q * 1.9, .1 - .4 * i, .2))], [.07, .06, .02], INKB, 4, 4))
    s_ = 'paw' + 'LR'[q > 0]; cm(s_, tube([(q * 1.1, 15.8, -7.9), (q * 2.5, 15.6, -8.8), (q * 3.3, 17.2, -9.4)] if q > 0 else [(q * 1.1, 15.8, -7.9), (q * 2.4, 14.9, -8.9), (q * 3.4, 15.4, -9.6)], [.62, .58, .5], OR_, 9, 6, 1, V3), .14); h_ = Vector((q * 3.4, 17.6 if q > 0 else 15.6, -9.6)); cm(s_, ball(tuple(h_), (.72, .7, .62), CR, None, 2), .13)
h_ = Vector((3.4, 17.6, -9.9)); bd = Vector((.34, 1, -.12)).normalized(); cm('pawR', rod(h_ - bd * 2.4, h_ + bd * 3.0, .3, F_(CY), 7, .4), .12); cm('pawR', rod(h_ + bd * 3.0, h_ + bd * 3.9, .55, F_(YE), 8, .6), .12); cm('pawR', tube([h_ + bd * 3.8, h_ + bd * 4.8, h_ + bd * 5.9 + Vector((.3, 0, 0))], [.6, .82, .06], RE, 8, 6, 1, V3), .13) # his own brush: somebody has to do it
pc = Vector((-4.6, 15.7, -10.2)); PM = rot(-24, 20, 10); [cm('pawL', x, .12) for x in cut([soft([(1.9, .2), (1.4, 1.3), (0, 1.6), (-1.6, 1.2), (-2.2, 0), (-1.7, -1.2), (-.3, -1.5), (.5, -.9), (1.4, -1.0)], 3)], .34, '#c87c3c', PM, tuple(pc))]
for i, c in enumerate((RE, YE, CY, PK, WH)): t = .6 + i * .75; p.add('pawL', ball(tuple(pc + PM @ Vector((math.cos(t) * 1.4 - .2, math.sin(t) * 1.0 + .1, -.24))), (.38, .34, .2), c, PM, 1))
# what looks out at the back
cm('back', tube([(0, 12.8, -.8), (0, 12.6, 1.6), (0, 11.4, 3.6), (0, 10.4, 4.6)], [1.5, 1.7, 1.6, 1.1], OR_, 14, 8, 1, (1, 0, 0))); cm('tail', tube([(0, 10.8, 4.4), (0, 9.8, 6.6), (0, 11.2, 8.8), (0, 13.6, 9.6)], [.8, .8, .9, .5], OR_, 9, 9, 1, (1, 0, 0)), .15); cm('tail', tube([(0, 12.6, 9.3), (0, 13.9, 9.7), (0, 15.6, 9.2)], [.86, .92, .05], INKB, 9, 6, 1, (1, 0, 0)), .02)
for q in (1, -1): cm('back', ball((q * 1.35, 10.7, 3.4), (.75, 1.5, 1.1), OR_, rot(24, 0, q * 12), 2), .14); cm('back', ball((q * 1.7, 9.0, 3.5), (.6, .5, 1.1), CR, None, 2), .13)
out['PopEasel'] = p
bossf = pathlib.Path(__file__).parent / 'creatures_museum_boss.py'
if bossf.exists(): exec(compile(bossf.read_text(), 'creatures_museum_boss.py', 'exec'))
finish(out, dict(PrimateCollection=20, PopEasel=26, StillAlive=64), sys.argv, BG)
