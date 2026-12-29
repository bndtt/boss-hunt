"""The Obsidian Temple, the two strongest and the boss.   sh tools/blender.sh creatures_obsidian2.py [-- look back Emberglass | -- try Emberglass fhqs]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from obsidian_kit import *
from obsidian_kit import _t, _shape
from eden_kit import greave
from ragna_kit import lames
out = {}

# ------------------------------------------------------------------ Drowngrasp: it lies under the jade water. What you see is a small light, and a hand that holds it out to you
d = Asset('Drowngrasp').seg('body', (0, 11.5, 0)).seg('neck', (0, 12.4, -6.4), 'body').seg('head', (0, 12.8, -10.2), 'neck').seg('jaw', (0, 11.6, -10.8), 'head').seg('tailA', (0, 12.6, 9.4), 'body').seg('tailB', (0, 20.4, 15.2), 'tailA').seg('tailC', (0, 29.4, 11.4), 'tailB').seg('hand', (0, 33.0, 2.6), 'tailC').seg('lure', (0, 39.6, -3.6), 'hand')
WET = [P3('#0c1c54', '#2450b0', '#5ca8ec'), P3('#142c74', '#3470d0', '#a4e0f8'), P3('#081240', '#18388c', '#3c78cc')]; WS, WSD, WSL = _t('#0c1c54', '#2a58b8'), _t('#060e34', '#1a3680'), _t('#1c5cb0', '#74c0ec'); COR, CORD = _t('#a82438', '#fc7c68'), _t('#701428', '#d04850'); CORE = _t('#d85c50', '#ffc4a4'); PALE, PALED = _t('#7c9894', '#dcece0'), _t('#4c6c70', '#a4c4bc'); CY, CYL = '#0c98b0', '#5cdce0'
bd = blob([ball((0, 12.4, -4.2), (3.7, 4.0, 4.4), WS), ball((0, 13.4, .6), (3.0, 3.4, 4.2), WS), ball((0, 13.0, 5.6), (3.1, 3.3, 4.2), WS), ball((2.4, 11.8, 6.8), (1.8, 2.8, 2.7), WS), ball((-2.4, 11.8, 6.8), (1.8, 2.8, 2.7), WS), ball((2.6, 11.8, -5.0), (1.9, 3.0, 2.6), WS), ball((-2.6, 11.8, -5.0), (1.9, 3.0, 2.6), WS)], .4, 560, 3); d.add('body', bd)
d.add('body', pelt(bd, 150, 1.12, lambda p: (p.x * .10, -.35 if p.y < 13 else .10, 1), lambda p: 3.3, lambda p, r: 2 if p.y < 11.5 else 0 if r < .62 else 1, WET, 3, lambda p, nr: nr.y > -.6, .34, -.10, .36, .5, False))
for sg, zs in (('neck', (-9.4, -7.8)), ('body', (-6.0, -4.0, -1.9, .3, 2.5, 4.7, 6.9))):
    for z in zs: y = 15.6 + .9 * math.cos((z - 1) * .20) - .5 * (z < -7); h_ = 6.4 - .036 * (z + 1) ** 2; one(d, sg, flint([(0, y - .4, z), (0, y + h_ * .5, z + .7), (0, y + h_, z + 2.9)], [.9, 1.25, .05], (1, 0, 0), .42, 4, int(z * 3 + 40), (COR, CORE)), mt='c'); one(d, sg, *[flint([(q_ * 1.7, y - .7, z + .6), (q_ * 2.6, y + h_ * .28, z + 1.4), (q_ * 3.0, y + h_ * .52, z + 3.0)], [.6, .85, .05], (1, q_ * .6, 0), .3, 3, int(z * 3 + 50), (CORD, CORE)) for q_ in (1, -1)], mt='c')
NK = Limb([(0, 12.4, -5.6), (0, 12.8, -8.2), (0, 12.8, -10.8)], [3.5, 3.0, 2.5], (1, 0, 0), 1, 11); nk = skin_(NK, 0, 1, 4, WS, 11); d.add('neck', nk)
RF = []
for j, (z, r_, L_) in enumerate(((-10.6, 2.6, 3.6), (-9.0, 3.0, 4.2), (-7.4, 3.3, 4.4))):
    for i in range(15): a = math.radians(-120 + 300 * (i + .5 * (j % 2)) / 14); o_ = Vector((math.cos(a), math.sin(a), 0)); RF.append((Vector((o_.x * r_ * .8, 12.8 + o_.y * r_ * .8, z)), o_ + Vector((0, 0, 1.05)), (o_.x * .5, o_.y * .5, -1), L_ * (1.0 + .25 * max(0, o_.y)), 1.5, -.12, (1, 0, 2)[(i + j) % 3], .45))
d.add('neck', locks(RF, WET))
# the head: long and flat, half otter, half hound; needles, and whiskers that feel every ripple
HM, HA, HS = rot(-7, 0, 0), Vector((0, 13.6, -10.8)), 1.32; H, X = head_of(d, 'head', HM, HA, HS); HJ, XJ = head_of(d, 'jaw', HM @ rot(-20, 0, 0), HA + Vector((0, -.3, .3)), HS)
SK = [[(0, .9, -7.9), (.9, .8, -7.7), (1.3, .2, -7.6), (1.0, -.3, -7.4), (0, -.3, -7.3)], [(0, 1.5, -6.6), (1.2, 1.35, -6.4), (1.95, .4, -6.3), (1.6, -.45, -6.1), (0, -.35, -6.1)], [(0, 1.6, -4.6), (1.2, 1.45, -4.5), (2.05, .5, -4.5), (1.8, -.45, -4.4), (0, -.35, -4.4)], [(0, 2.3, -3.0), (1.3, 2.35, -2.8), (2.5, 1.0, -2.8), (2.4, -.5, -2.6), (0, -.4, -2.6)], [(0, 2.8, -1.2), (1.7, 2.7, -1.0), (3.3, 1.3, -.7), (3.0, -.7, -.4), (0, -.6, -.6)], [(0, 2.7, 1.4), (1.7, 2.4, 1.4), (3.1, 1.0, 1.4), (2.5, -1.0, 1.4), (0, -1.0, 1.4)]]
X(carved(SK, [WSD, WS, PALED, _t('#3c1434', '#8c3c6c')], lambda i, j: 3 if j == 3 else 2 if j == 2 and i < 3 else 0 if j == 0 else 1, 24)); JW = [[(0, -.5, -7.0), (.8, -.45, -6.8), (.9, -.95, -6.7), (.5, -1.3, -6.5), (0, -1.35, -6.4)], [(0, -.7, -5.4), (1.5, -.5, -5.2), (1.55, -1.2, -5.1), (.9, -1.8, -4.9), (0, -1.9, -4.8)], [(0, -.7, -2.8), (2.0, -.5, -2.6), (2.1, -1.4, -2.4), (1.2, -2.2, -2.3), (0, -2.3, -2.2)], [(0, -.7, -.2), (2.7, -.4, 0), (2.7, -1.5, .1), (1.5, -2.4, .2), (0, -2.5, .2)]]
XJ(carved(JW, [PALE, PALED, _t('#3c1434', '#8c3c6c')], lambda i, j: 2 if j == 0 else 1 if j == 1 else 0, 24)); XJ(tube([(0, -.5, -1.0), (0, -.1, -3.6), (0, -.3, -6.2)], [.9, .8, .2], _t('#8c2c5c', '#e878a4'), 6, 5, .4, (0, 1, 0)))
X(ball((0, .95, -7.8), (.75, .5, .45), INK, None, 1), mt='c'); m = rot(0, -44, 0) @ rot(0, 0, 24); H(eyeglow((2.05, 1.55, -3.1), m, 1.12, .62, CY, CYL)); H(tube([(.5, 1.9, -4.6), (1.6, 2.5, -3.6), (3.0, 2.8, -1.6), (3.9, 3.4, .6)], [.16, .52, .5, .05], WSD, 6, 7, .8, (0, 1, 0), 26))
for i, (x, z, L) in enumerate(((.5, -7.3, 1.1), (1.05, -6.9, 2.4), (1.45, -5.9, 1.2), (1.6, -5.0, 1.9), (1.75, -4.1, 1.1), (1.95, -3.2, 1.5))): H(fang((x, -.25, z), (.10, -1, -.14), L, .22, SHELL))
for i, (x, z, L) in enumerate(((.45, -6.7, 1.0), (.95, -6.2, 2.1), (1.3, -5.2, 1.1), (1.5, -4.3, 1.7), (1.75, -3.3, 1.0))): HJ(fang((x, -.6, z), (.10, 1, -.10), L, .2, SHELL))
for i, (y, L) in enumerate(((.8, 5.6), (.45, 6.4), (.1, 5.2))): H(tube([(1.5, y, -6.7), (3.6, y + .5 - .3 * i, -6.6), (1.4 + L, y - .9 - .5 * i, -5.0)], [.12, .1, .03], CYL, 4, 5), mt='g')
H(locks([((2.6, 1.9 - .8 * i, 0 + .2 * i), (1.0, .45 - .4 * i, .85), (.2, .6, -.8), 3.6 - .5 * i, 1.5, -.1, i % 3, .4) for i in range(4)], WET)); XJ(locks([((x, -2.0, -2.6 + .4 * abs(x)), (x * .3, -1, .5), (x * .3, -.3, -1), 2.4, .9, .1, i % 2, .4) for i, x in enumerate((-1.2, -.4, .4, 1.2))], WET))
# four short legs with webs between the claws
for f, h_, kn, an in (('F', (3.0, 12.4, -5.2), (5.6, 7.0, -2.2), (4.9, 2.0, -6.0)), ('B', (2.9, 12.0, 6.6), (5.2, 7.2, 3.0), (4.6, 2.2, 8.2))):
    h_, kn, an = Vector(h_), Vector(kn), Vector(an); d.seg2('leg' + f, tuple(h_)).seg2('shin' + f, tuple(kn), 'leg' + f)
    L1 = blob([ball(tuple(h_ + Vector((.4, -.3, 0))), (1.8, 2.8, 2.5), WS), tube([h_, h_.lerp(kn, .5) + Vector((.5, 0, 0)), kn], [2.4, 2.2, 1.7], WS, 10, 5)], .34, 220, 2); d.add2('leg' + f, L1); d.add2('leg' + f, pelt(L1, 46, .95, lambda p: (.1, -.7, .8), lambda p: 2.4, lambda p, r: 0 if r < .6 else 1, WET, 7, lambda p, nr: nr.x > -.4 and p.y > kn.y + .3, .3, -.08, .4, .45, False))
    LM = Limb([kn, kn.lerp(an, .55) + Vector((0, 0, .3 if f == 'F' else 1.3)), an], [1.7, 1.5, 1.35], V3, 1, 9); d.add2('shin' + f, skin_(LM, 0, 1, 5, WS, 9)); two(d, 'shin' + f, band(LM, .72, .16, 1.14, GOLD, 9)); d.add2('shin' + f, locks([(kn + Vector((dx, .1, .7)), (dx * .3, -.3, 1), (0, 1, .3), 3.0, .9, .1, i, .45) for i, dx in enumerate((-.5, .5, 0))], WET)); d.add2('shin' + f, locks([(ring_at(LM, .10 + .055 * i, i * 2.4, .93), LM.frame(.3)[0] + out_at(LM, .3, i * 2.4) * .4 + Vector((0, 0, .3)), out_at(LM, .3, i * 2.4), 2.2, .85, -.05, i % 2, .45) for i in range(10)], WET, 60, False))
    F_ = Vector((an.x, 0, an.z - .3)); D_ = [Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))) for a in (-46, -16, 16, 46)]
    for D in D_: d.add2('shin' + f, tube([F_ + UP * 1.7, F_ + D * 1.9 + UP * 1.0, F_ + D * 3.5 + UP * .34], [.72, .5, .34], WSL, 6, 4)); d.add2('shin' + f, tube([F_ + D * 3.2 + UP * .42, F_ + D * 4.1 + UP * .5, F_ + D * 5.0 + UP * .02], [.32, .24, .02], SHELL, 5, 3))
    for D, E in zip(D_, D_[1:]): m_ = (D + E) / 2; Q = [F_ + UP * 1.3, F_ + D * 3.1 + UP * .5, F_ + m_ * 2.7 + UP * .3, F_ + E * 3.1 + UP * .5]; d.add2('shin' + f, _shape([facing(Q, UP), facing([v - UP * .12 for v in Q], -UP)], _t('#a82c40', '#f88070')))
# the tail, longer than the rest of it, and the hand
TL = Limb([(0, 12.8, 8.4), (0, 14.4, 12.6), (0, 20.4, 15.6), (0, 27.0, 13.8), (0, 31.6, 8.6), (0, 33.2, 2.4)], [2.3, 2.1, 1.75, 1.5, 1.3, 1.2], (1, 0, 0), 1, 11)
for sg, a_, b_, nl in (('tailA', 0, .42, 34), ('tailB', .38, .74, 26), ('tailC', .70, 1, 16)):
    d.add(sg, skin_(TL, a_, b_, 7, WS, 11)); q = random.Random(int(a_ * 100)); A_ = []
    for i in range(nl): u = a_ + .02 + (b_ - a_ - .05) * i / nl; an_ = i * 2.4; t = TL.frame(u)[0]; nr = out_at(TL, u, an_); A_.append((ring_at(TL, u, an_, .92), t + nr * .42, nr, 2.7 * q.uniform(.85, 1.15), 1.0, -.08, 0 if i % 3 else 1, .5))
    d.add(sg, locks(A_, WET, 60, False))
    for i in range(3 if a_ < .7 else 2): u = a_ + .09 + (b_ - a_) * i / 3.2; p_ = ring_at(TL, u, 0, .9); n_ = out_at(TL, u, 0); t = TL.frame(u)[0]; one(d, sg, flint([p_, p_ + n_ * 1.7 + t * .8, p_ + n_ * 2.6 + t * 2.8], [.7, .95, .04], (1, 0, 0), .34, 3, i + 60, (COR, CORE)), mt='c')
HP = Vector((0, 33.2, 2.6)); HF = frame((0, .52, -1), (0, -.62, -.55)); HF = HF @ rot(0, 180, 0)
for sh in hand((_t('#2c78bc', '#a4dcf4'), PALE, WSL), ((-14, 26), (-10, 24), (-12, 26), (-16, 28)), (44, -16, 22), 17, GOLDL, 7, 5, 1.05, 1.5): d.add('hand', moved(sh, HF, HP, 2.35))
WR = Limb([HP - Vector((0, -.1, -2.8)), HP + Vector((0, .5, -.8))], [1.7, 1.7], (1, 0, 0), 1, 11); one(d, 'hand', band(WR, .3, .42, 1.12, GOLD, 11), band(WR, .72, .2, 1.14, JADE, 11), band(WR, .95, .2, 1.14, GOLD, 11), studs(WR, [.3], 8, .28, GOLDL, 1.24))
LC = HP + HF @ Vector((0, 3.3, -2.3)) * 2.35; one(d, 'lure', ball(tuple(LC), 1.6, CYL, None, 1), mt='g'); one(d, 'lure', blaze(LC - UP * .5, 6.0, 1.7, 8, (CY, CYL, '#0c6c90'), (0, 0, 0), 3), mt='g'); one(d, 'lure', flies([LC + Vector(v) * 1.3 for v in ((2.6, 1, .4), (-2.4, 1.8, -.6), (1.2, 3.6, 1.2), (-1.6, -1.2, 1.4))], .24, CYL), mt='g')
out['Drowngrasp'] = d

# ------------------------------------------------------------------ Emberglass: a jaguar of volcanic glass that walks like a king. Where other jaguars have spots, one can look into the fire inside it
e = Asset('Emberglass').seg('body', (0, 18, .5)).seg('chest', (0, 21.5, .3), 'body').seg('head', (0, 31.4, -2.6), 'chest').seg('jaw', (0, 30.6, -4.6), 'head').seg('crest', (0, 35.0, -1.6), 'head').seg2('arm', (6.4, 28.0, .2), 'chest').seg2('fore', (11.0, 22.4, 1.6), 'arm').seg('club', (12.6, 22.4, -5.6), 'foreR').seg('kilt', (0, 17.6, -1.6), 'body').seg('tailA', (0, 16.8, 3.0), 'body').seg('tailB', (4.4, 11.4, 9.6), 'tailA').seg2('leg', (3.0, 17.4, .6)).seg2('shin', (5.2, 10.4, -4.4), 'leg')
GLB = obsidian('#0c1018', '#2c3440', '#5ca890', '#6c4cb4')
gl = lambda sg, sh, both_=False: (e.add2 if both_ else e.add)(sg, knapped(sh, GLB), 'c')
hot = lambda sg, sh, n, gap, r, seed, keep=None, both_=False: (e.add2 if both_ else e.add)(sg, rosettes(sh, n, gap, r, FIR, seed, keep), 'g')
TR = blob([ball((0, 27.0, -.2), (5.0, 3.6, 3.4), OBS), ball((3.6, 28.0, .1), (2.9, 2.6, 2.7), OBS), ball((-3.6, 28.0, .1), (2.9, 2.6, 2.7), OBS), ball((0, 22.6, .2), (3.5, 3.4, 2.6), OBS)], .4, 330, 3); hot('chest', TR, 16, 2.5, .95, 4, lambda p, n: n.y < .7); gl('chest', TR); e.add('chest', veins(TR, 5, 5, 1.1, .16, FIRL, 3, lambda p, n: n.z < .2 and p.y < 25.5, .10), 'g')
PV = blob([ball((0, 18.4, .5), (3.6, 2.6, 2.8), OBS), ball((2.4, 16.8, .5), (2.1, 2.2, 2.4), OBS), ball((-2.4, 16.8, .5), (2.1, 2.2, 2.4), OBS)], .4, 150, 3); gl('body', PV)
e.add('chest', tube([(0, 28.4, .2), (0, 31.4, -1.6), (0, 32.4, -3.0)], [3.3, 2.9, 2.6], GLB, 9, 3, 1, (1, 0, 0), 8), 'c')
# gold and jade round its neck
CO = lambda a, k, y: Vector((math.cos(a) * 5.0 * k, 30.6 + y, .2 - math.sin(a) * 4.0 * k))
for j, (k0, k1, y0, y1, n_, cs) in enumerate(((.72, 1.0, .8, -.6, 18, (GOLDL, GOLD)), (1.0, 1.24, -.6, -2.2, 20, TILES), (1.24, 1.42, -2.2, -3.6, 18, (GOLD, GOLDL)))):
    F = [[] for _ in cs]
    for i in range(n_):
        a0, a1 = [math.radians(-28 + 236 * (i + q_) / n_) for q_ in (.05, .95)]; dr = max(0, math.sin((a0 + a1) / 2)) ** 2; W_ = lambda a, k_, y: CO(a, k_, y - 1.3 * max(0, math.sin(a)) ** 2 * k_ * (j + 1) * .5); o_ = CO((a0 + a1) / 2, 1, 0) - Vector((0, 29, 0)); F[(i * 7 + j) % len(cs)].append(facing([W_(a0, k0, y0), W_(a1, k0, y0), W_(a1, k1, y1), W_(a0, k1, y1)], o_))
        if j == 2: am = (a0 + a1) / 2; F[(i + 1) % 2].append(facing([W_(a0, k1, y1), W_(a1, k1, y1), W_(am, k1 * 1.05, y1 - 1.5)], o_))
    [e.add('chest', _shape(f, c)) for f, c in zip(F, cs)]
one(e, 'chest', disc((0, 24.8, -4.2), (0, .25, -1), 1.7, (GOLDL, JADE, GOLDL), .5, 12)); one(e, 'chest', organs([((0, 25.0, -4.9), (0, .25, -1), .7)], FIRL)[1:])
# the head: a jaguar's, broad and short, all jaw
HM, HA, HS = rot(-5, 0, 0), Vector((0, 32.8, -4.2)), 1.28; H, X = head_of(e, 'head', HM, HA, HS); HJ, XJ = head_of(e, 'jaw', HM, HA, HS)
G2, G3 = obsidian('#10141c', '#38424c', '#6cb89c', '#7c58c4'), obsidian('#1c222c', '#545e64', '#94d8b8', '#9878d8')
X(carved([row(3.4, (0, .4), (1.0, .5), (1.9, 1.2), (2.2, 2.2), back=4.0), row(2.7, (0, -.8), (1.2, -.8), (2.7, .2), (3.2, 2.0), back=4.4), row(1.9, (0, -2.0), (1.2, -2.3), (3.0, -.9), (3.7, 1.6), back=4.4), row(1.2, (0, -2.3), (.8, -1.9), (2.7, -.6), (3.8, 1.5), back=4.4), row(.4, (0, -3.4), (1.0, -3.0), (2.7, -1.0), (3.7, 1.4), back=4.2), row(-.4, (0, -4.4), (1.5, -4.0), (2.9, -1.8), (3.5, 1.2), back=3.8), row(-1.3, (0, -4.4), (1.7, -3.9), (2.8, -1.9), (3.0, 1.0), back=3.4), row(-1.7, (0, -4.0), (1.4, -3.5), (2.3, -1.8), (2.6, .9), back=3.2)], [G2, INK, G3], lambda i, j: 1 if i == 3 and j < 2 else 2 if i in (1, 5) and j < 3 else 0, 8), mt='c')
XJ(carved([row(-3.5, (0, -3.5), (1.4, -3.1), (2.2, -1.5), (2.4, .8), back=2.6), row(-4.3, (0, -3.8), (1.4, -3.3), (2.1, -1.5), (2.2, .8), back=2.4), row(-5.2, (0, -3.0), (1.0, -2.6), (1.5, -1.2), (1.6, .6), back=2.0)], [G2, G3], lambda i, j: 1 if j == 0 else 0, 8), mt='c'); XJ(*[tube([(q_ * 2.5, -.4, 1.4), (q_ * 2.45, -2.4, .8), (q_ * 2.0, -4.2, -.2)], [.9, .8, .6], G2, 6, 3, 1, (0, 0, 1), 8) for q_ in (1, -1)], mt='c')
X(ball((0, -2.4, .6), (2.0, 1.7, 1.2), FIRD, None, 1), mt='g'); XJ(tube([(0, -3.3, .6), (0, -2.8, -1.6), (0, -3.0, -3.0)], [1.0, .9, .3], FIR, 6, 4, .5, (0, 1, 0)), mt='g')
for x, z, L, r_ in ((.4, -4.0, .7, .2), (1.15, -3.7, 2.7, .42), (1.75, -2.7, .8, .24), (2.1, -1.8, .9, .24)): H(fang((x, -1.55, z), (.04, -1, -.06), L, r_, SHELL))
for x, z, L, r_ in ((.4, -3.5, .6, .18), (1.3, -3.1, 1.9, .36), (1.9, -1.9, .8, .22)): HJ(fang((x, -3.6, z), (.03, 1, -.04), L, r_, SHELL))
X(plate([(-.7, .25), (0, .4), (.7, .25), (.3, -.35), (-.3, -.35)], .5, INK, rot(-10, 0, 0), (0, .15, -4.05)), mt='c'); m = rot(0, -30, 0) @ rot(0, 0, 20); H(eyeglow((1.75, .85, -1.75), m, .95, .5, FIR, FIRL)); H(tube([(.35, 1.5, -2.5), (1.6, 1.9, -2.4), (3.1, 2.7, -.8), (3.9, 3.4, 1.0)], [.3, .5, .5, .06], G3, 5, 6, .8, (0, 1, 0), 8), mt='c')
H(plate([(-1.1, -.7), (1.0, -.8), (1.3, .6), (.5, 1.7), (-.8, 1.0)], .9, G2, rot(0, -26, 0) @ rot(0, 0, -30), (3.5, 2.7, 1.5), .3), mt='c'); H(plate([(-.6, -.4), (.6, -.4), (.7, .4), (.3, 1.0), (-.4, .6)], .5, FIRD, rot(0, -26, 0) @ rot(0, 0, -30), (3.4, 2.7, 1.15)), mt='g')
for i, (x, y, z) in enumerate(((2.75, -.55, -1.9), (3.35, -.1, -.4), (2.7, -1.3, -1.8), (3.2, -1.0, -.5))): H(plate([(-.42, -.18), (0, -.32), (.42, -.12), (.3, .22), (-.2, .28)], .2, FIR, rot(0, -58, 0) @ rot(0, 0, 20 * i), (x, y, z)), mt='g')
for i, (y, L) in enumerate(((-.5, 2.2), (-.85, 2.6), (-1.15, 2.0))): H(tube([(1.7, y, -3.7), (2.6, y + .1, -4.0), (1.7 + L, y - .2 * i, -3.6)], [.07, .06, .02], SHELL, 3, 3))
# the crown of feathers: green ones as long as a man, and a storey of red and blue ones before them
CB = lambda a, r_, z: Vector((math.sin(a) * r_, 34.4 + math.cos(a) * r_ * .92, z))
A1 = [math.radians(-104 + 208 * i / 14) for i in range(15)]; [e.add('crest', x) for x in fanned([CB(a, 4.4, 1.6) for a in A1], [(math.sin(a), math.cos(a) * .98 + .06, .30) for a in A1], [15.5 + 3.0 * math.cos(a) for a in A1], 3.7, (0, 0, -1), (QUETZ, (QUETZ[0], TURQ[1])), 3, .10, GOLDL)]
A2 = [math.radians(-98 + 196 * i / 12) for i in range(13)]; [e.add('crest', x) for x in fanned([CB(a, 4.0, .7) for a in A2], [(math.sin(a), math.cos(a), .16) for a in A2], [8.8] * 13, 2.7, (0, 0, -1), (RUBY, TURQ), 5, .08, GOLDL)]
A3 = [math.radians(-92 + 184 * i / 10) for i in range(11)]; [e.add('crest', x) for x in fanned([CB(a, 3.6, -.1) for a in A3], [(math.sin(a), math.cos(a), .06) for a in A3], [4.8] * 11, 2.2, (0, 0, -1), (SUNF,), 7, .06, SHELL)]
CR = []
for r0, r1, z0, z1 in ((4.3, 5.3, -.7, -.5),): CR.append(armor([[CB(math.radians(a), r_, z_) for a in (-96, -64, -32, 0, 32, 64, 96)] for r_, z_ in ((r0, z0), (r1, z1))], (0, 34, 12), GOLD, GOLDL, .5, 1, 12, .22, GOLDD))
one(e, 'crest', CR, [gem(CB(math.radians(a), 4.8, -1.0), (0, 0, -1), .7, FIR) for a in (-80, -53, -27, 27, 53, 80)], disc(CB(0, 5.2, -1.1), (0, .1, -1), 1.35, (GOLDL, FIR, GOLDL), .4, 10))
# arms: the right one carries the club, the left one carries nothing but fire
def limb(sg, P, R_, n, seed, both_=True, gap=2.1, r_=.8): s_ = blob([tube(P, R_, OBS, 9, 6)], .36, n, 2); hot(sg, s_, 7, gap, r_, seed, None, both_); gl(sg, s_, both_)
limb('arm', [(6.0, 28.2, .2), (9.0, 26.0, .8), (11.0, 22.4, 1.6)], [2.5, 2.4, 1.7], 130, 5); limb('fore', [(11.0, 22.6, 1.6), (12.0, 22.0, -1.8), (12.6, 22.4, -5.0)], [1.9, 2.1, 1.3], 110, 6)
[e.add2('arm', s_) for s_ in lames((6.8, 27.6, .2), (3.0, 3.4, 3.2), (-62, 118), (82, 2), 3, (GOLD, GOLDL), JADEL)]; FL = Limb([(11.0, 22.6, 1.6), (12.0, 22.0, -1.8), (12.6, 22.4, -5.0)], [1.9, 2.1, 1.3], (0, 1, 0), 1, 10); two(e, 'fore', band(FL, .72, .22, 1.16, GOLD, 10), band(FL, .90, .08, 1.24, JADEL, 10), band(FL, .54, .08, 1.12, JADEL, 10)); A4 = [math.radians(a) for a in (20, 55, 90, 125, 160)]; two(e, 'fore', fanned([FL.pos(.5) + Vector((1.6, .2, 0))] * 3, [(1, .1, 1.0), (1, -.5, 1.1), (.7, -1, 1.2)], [5.0, 5.4, 5.0], 1.9, (1, .2, -.6), (QUETZ, RUBY, TURQ), 4, .05))
def fist_(q_, curl, M, k_, th_=(30, 60, 40)):
    for x in hand((GLB, G2, G3), curl, th_, 5 if q_ > 0 else 16, SHELL, 6, 4, 1.05, .9): y = moved(x, M, (12.7, 22.4, -5.4), k_); y.hard = 12; e.add('foreR' if q_ > 0 else 'foreL', y if q_ > 0 else mirror(y), 'c')
fist_(1, GRIP['curl'], frame((-.2, .1, -1), (-1, 0, .1)), 1.25); fist_(-1, ((18, 30), (12, 28), (14, 30), (20, 34)), frame((.18, .5, -1), (-.1, 1, .4)), 1.3, (46, 10, 24)); LF = Vector((-12.6, 27.4, -9.6)); e.add('foreL', blaze(LF, 7.0, 2.1, 10, (FIR, FIRL, FIRD), (0, 0, 0), 6), 'g')
# the club: hard wood, and along both edges a row of blades
CP, CD = Vector((12.2, 22.6, -7.0)), Vector((.34, 1, .10)).normalized(); CS = Vector((1, -.34, 0)).normalized(); CN = CD.cross(CS).normalized(); CM = Matrix((CS, CD, CS.cross(CD))).transposed(); KW = lambda x, y, z=0: CP + CS * x + CD * y + CS.cross(CD) * z
e.add('club', tube([KW(0, -5.6), KW(0, 0), KW(0, 4.2)], [.62, .56, .7], BRKD, 7, 3)); [e.add('club', s_) for s_ in (lathe([(.02, -.9), (1.1, -.5), (1.1, .4), (.02, .8)], GOLDL, 8, tuple(KW(0, -5.8)), CM, 25), lathe([(.02, -.5), (1.5, -.4), (1.5, .4), (.02, .5)], GOLD, 8, tuple(KW(0, 3.6)), CM, 25))]
e.add('club', plate([(-1.0, 4.0), (1.0, 4.0), (1.7, 7.0), (2.0, 20.5), (1.0, 23.0), (-1.0, 23.0), (-2.0, 20.5), (-1.7, 7.0)], 1.3, _t('#5c1c14', '#a84c2c'), CM, tuple(CP), .22)); [e.add('club', _shape([facing([KW(x, y, z_ * .74) for x, y in ((-1.2, y0), (1.2, y0), (1.35, y0 + .8), (-1.35, y0 + .8))], CS.cross(CD) * z_) for z_ in (1, -1) for y0 in (7.6, 11.0, 14.4, 17.8)], GOLDL))]
[one(e, 'club', gem(KW(0, y, z_ * .74), CS.cross(CD) * z_, .95)) for y in (9.7, 13.1, 16.5) for z_ in (1, -1)]
for i in range(5):
    y = 7.4 + 3.1 * i
    for q_ in (1, -1): one(e, 'club', flint([KW(q_ * 1.5, y - 1.1), KW(q_ * 3.0, y), KW(q_ * 4.3, y + 1.5)], [1.25, 1.35, .05], CS.cross(CD), .5, 3, i * 2 + q_, (OBSL, GEDGE)), mt='c')
one(e, 'club', flint([KW(0, 22.6), KW(0, 25.0), KW(0, 28.0)], [1.3, 1.4, .05], CS.cross(CD), .5, 4, 77, (OBSL, GEDGE)), mt='c'); one(e, 'club', tuft(KW(0, -6.4), -CD + Vector((0, 0, .3)), 6.0, (RUBY, QUETZ, TURQ), 5, 17, (0, 0, -1), 5))
# belt and kilt
KB = lambda a, k_, y: Vector((math.sin(a) * 4.3 * k_, y, .5 - math.cos(a) * 3.5 * k_))
e.add('body', armor([[KB(math.radians(a), 1.0, 20.2) for a in range(-180, 181, 45)], [KB(math.radians(a), 1.05, 18.2) for a in range(-180, 181, 45)]], (0, 19, .5), GOLD, GOLDL, .4, 1, 14, .3, GOLDD)); one(e, 'body', disc((0, 19.2, -3.6), (0, 0, -1), 1.6, (GOLDL, JADE, FIR), .5, 12))
AK = [math.radians(a) for a in range(28, 333, 20)]
for i, a in enumerate(AK): o_ = Vector((math.sin(a), .2, -math.cos(a))); [e.add('body', x) for x in plume(KB(a, 1.02, 18.6), (math.sin(a) * .42, -1, -math.cos(a) * .42), 6.6, 2.7, o_, (*(QUETZ, TURQ, RUBY)[i % 3], GOLDL), .06, .04, ((.3, 0), (.9, .3), (1.0, .7), (.6, .92), (0, 1)), .16)]
KR = [[(-1.9, 18.4, -3.5), (0, 18.4, -3.8), (1.9, 18.4, -3.5)], [(-2.1, 14.0, -4.3), (0, 14.0, -4.8), (2.1, 14.0, -4.3)], [(-2.3, 8.6, -4.4), (0, 7.4, -5.0), (2.3, 8.6, -4.4)]]; e.add('kilt', armor(KR, (0, 13, 4), RUBY[1], GOLDL, .25, 4, 4, .3, RUBY[1])); e.add('kilt', steps_(lambda x, y: (-1.5 + x * 1.5, 9.7 + y * 1.1, -5.05), 2, (0, .1, -1))); one(e, 'kilt', disc((0, 14.6, -4.9), (0, 0, -1), 1.0, (GOLDL, JADE, GOLDL), .3, 8))
# legs
PW = blob([ball((5.0, 1.3, .2), (1.7, 1.4, 2.0), OBS)] + [ball((5.0 + x, .85, -1.6), (.62, .8, 1.2), OBS) for x in (-1.3, -.45, .45, 1.3)], .26, 150, 2); PW.color, PW.hard = GLB, 12; e.add2('shin', PW); [e.add2('shin', claw((5.0 + x, 1.0, -2.4), (x * .1, 0, -1), 1.7, .34, SHELL, .5)) for x in (-1.3, -.45, .45, 1.3)]
limb('leg', [(3.0, 17.6, .6), (4.4, 14.4, -2.2), (5.2, 10.4, -4.4)], [2.7, 2.5, 1.8], 140, 7); limb('shin', [(5.2, 10.6, -4.4), (5.3, 7.0, -1.6), (5.0, 2.6, .8)], [1.9, 2.0, 1.3], 120, 8)
two(e, 'shin', greave((5.25, 11.0, -4.5), (5.05, 3.4, .5), (1.9, 1.9, 1.5), Vector((0, .2, -1)), 72, (.10, .10), .14, .3, GOLD, JADEL, 3, 4)); SL = Limb([(5.2, 10.6, -4.4), (5.3, 7.0, -1.6), (5.0, 2.6, .8)], [1.9, 2.0, 1.3], (1, 0, 0), 1, 9)
# the tail, and the fire at its end
TA = Limb([(0, 17.0, 2.8), (1.2, 13.4, 6.6), (4.4, 11.2, 9.8), (8.0, 13.4, 11.0), (10.0, 18.2, 10.2)], [1.5, 1.3, 1.15, 1.0, .8], (1, 0, 0), 1, 8)
for sg, a_, b_ in (('tailA', 0, .54), ('tailB', .48, 1)): e.add(sg, knapped(skin_(TA, a_, b_, 5, OBS, 8), GLB), 'c'); one(e, sg, [_shape([facing([ring_at(TA, u, a, 1.08), ring_at(TA, u, b, 1.08), ring_at(TA, u + .045, b, 1.08), ring_at(TA, u + .045, a, 1.08)], out_at(TA, u, (a + b) / 2)) for a, b in [((i + .1) / 5 * math.tau, (i + .8) / 5 * math.tau) for i in range(5)]], FIR) for u in ([.12, .24, .36, .47] if a_ == 0 else [.6, .72, .84])], mt='g')
e.add('tailB', blaze((10.0, 17.6, 10.2), 5.4, 1.5, 9, (FIR, FIRL, FIRD), (0, 0, 0), 9), 'g')
out['Emberglass'] = e

_src = (pathlib.Path(__file__).parent / 'creatures_obsidian_boss.py').read_text(); exec(compile(_src, 'creatures_obsidian_boss.py', 'exec'))
SIZES = dict(Drowngrasp=38, Emberglass=44, Worldbearer=62)
tried(out, SIZES)
finish(out, SIZES, sys.argv, BG)
