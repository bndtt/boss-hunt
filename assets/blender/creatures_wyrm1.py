"""Wyrmspine's first three.   sh tools/blender.sh creatures_wyrm1.py [-- look back Vitriol | -- try Vitriol fhqs]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from wyrm_kit import *
from wyrm_kit import _t, _shape
out = {}

# ------------------------------------------------------------------ Vitriol: a lizard grown out of green glass. It lies flat and waits, and then it opens the fan
v = Asset('Vitriol').seg('body', (0, 5.4, 0)).seg('hips', (0, 5.2, 4.0), 'body').seg('neck', (0, 6.2, -5.6), 'body').seg('head', (0, 7.4, -9.6), 'neck').seg('jaw', (0, 6.7, -9.4), 'head').seg('tailA', (0, 5.4, 7.6), 'hips').seg('tailB', (0, 8.0, 13.2), 'tailA').seg('fan', (0, 12.6, 12.8), 'tailB').seg2('fanA', (0, 12.6, 12.8), 'tailB').seg2('fanB', (0, 12.6, 12.8), 'tailB').seg2('fanC', (0, 12.6, 12.8), 'tailB')
SKN, SKNL, SKND = enamel('#0a2430', '#1c6470'), enamel('#12404c', '#2c8c8c'), enamel('#081620', '#143c48')
GA, GB, GC, GP = glass('#06303c', '#086468', '#1c9c8c', '#78dcc0'), glass('#082444', '#0c5088', '#2c90bc', '#8cd4e0'), glass('#083c2c', '#107c50', '#40b464', '#b0e084'), glass('#104850', '#309890', '#6cc8b0', '#c0f0d4')
EDG, EDL = '#28b89c', '#7ce4c0'; EYO, EYOL = '#e02c6c', '#fc8ca0'
BD = Limb([(0, 6.0, -6.4), (0, 6.0, -3.0), (0, 5.4, 1.0), (0, 5.4, 4.6), (0, 5.6, 8.6)], [2.0, 3.0, 2.8, 2.6, 1.6], (1, 0, 0), 1.18, 14)
for sg, a, b in (('body', 0, .62), ('hips', .58, 1)): v.add(sg, skin_(BD, a, b, 7, SKN)); adds(v, sg, belly(BD, a + .02, b, 7 if not a else 5, 50, 180, 1.03, (_t('#3c8484', '#a8dcc8'), _t('#1c4c54', '#549c94'))))
SCT = lambda i, j: (0, 1, 0, 2, 3)[(i * 2 + j) % 5]
v.add('body', scales(BD, .03, .60, 9, 9, 2.1, SCT, [GA, GB, GC, GP], -112, 112, .24, 3, 1.0, .34), 'c'); v.add('hips', scales(BD, .60, .97, 6, 8, 2.0, SCT, [GA, GB, GC, GP], -112, 112, .24, 4, 1.0, .34), 'c')
for i in range(8): # crystals along its spine, never two alike
    u = .07 + .115 * i; p = ring_at(BD, u, 0, .8); t = BD.frame(u)[0]; L = (2.6, 3.8, 5.0, 4.0, 4.8, 3.6, 3.0, 2.2)[i]
    v.add('body' if u < .6 else 'hips', shard(p, UP + t * .75, L, .62, (GP, GA, GC, GB)[i % 4], 5, .2, i * 31), 'c')
    for q in (1, -1): v.add('body' if u < .6 else 'hips', shard(ring_at(BD, u + .03, math.radians(q * 38), .85), Vector((q * .62, .8, 0)) + t * .85, L * .6, .46, (GB, GC, GA)[i % 3], 5, .2, i * 47), 'c')
# neck and head
NK = Limb([(0, 6.0, -5.4), (0, 7.0, -7.6), (0, 7.5, -10.0)], [2.1, 1.7, 1.6], (1, 0, 0), 1.1, 12); v.add('neck', skin_(NK, 0, 1, 5, SKN)); v.add('neck', scales(NK, .05, .8, 4, 8, 1.6, SCT, [GA, GB, GC, GP], -115, 115, .26, 5, 1.0, .34), 'c'); adds(v, 'neck', belly(NK, .02, .95, 4, 50, 180, 1.03, (_t('#3c8484', '#a8dcc8'), _t('#1c4c54', '#549c94'))))
HM, HA, HS = rot(-3, 0, 0), Vector((0, 7.5, -10.4)), 1.06; H, X = head_of(v, 'head', HM, HA, HS); JW = lambda *T, mt='m': [v.add('jaw', moved(x, HM, HA, HS), q) for s, q in flat(T, mt) for x in ((s, mirror(s)) if True else (s,))]
HD = [[(0, .55, -7.3), (.45, .48, -7.2), (.72, .1, -7.0), (.5, -.3, -6.9), (0, -.25, -6.9)], [(0, 1.05, -5.8), (.85, .95, -5.7), (1.5, .2, -5.4), (1.15, -.42, -5.3), (0, -.3, -5.3)], [(0, 1.35, -3.9), (1.15, 1.3, -3.8), (2.3, .5, -3.3), (1.95, -.5, -3.1), (0, -.3, -3.1)], [(0, 2.3, -2.0), (1.7, 2.35, -1.9), (3.5, 1.1, -1.0), (3.0, -.4, -.7), (0, -.3, -.9)], [(0, 2.7, .6), (1.9, 2.4, .8), (3.7, 1.2, 1.4), (2.7, -.7, 1.3), (0, -.7, .8)], [(0, 2.0, 2.9), (1.2, 1.7, 2.9), (2.0, .5, 2.9), (1.5, -1.0, 2.7), (0, -1.1, 2.7)]]
X(carved(HD, [GA, GB, GC, _t('#3c1430', '#8c2c50')], lambda i, j: 3 if j == 3 else (0, 1, 2)[(i + j * 2) % 3], 8), mt='c')
JD = [[(0, -.45, -6.7), (.5, -.4, -6.6), (.6, -.7, -6.5), (0, -.95, -6.3)], [(0, -.6, -5.2), (1.1, -.5, -5.1), (1.25, -1.0, -5.0), (0, -1.45, -4.8)], [(0, -.6, -3.0), (1.9, -.55, -2.9), (2.0, -1.2, -2.8), (0, -1.9, -2.6)], [(0, -.6, -.4), (2.8, -.5, -.3), (2.6, -1.5, -.2), (0, -2.2, .2)], [(0, -.7, 1.6), (2.4, -.7, 1.6), (2.1, -1.5, 1.6), (0, -2.0, 1.8)]]
v.add('jaw', moved(moved(carved(JD, [_t('#3c1430', '#8c2c50'), GA, SKNL], lambda i, j: j, 8), rot(-13, 0, 0), (0, 0, 0), 1, (0, -.5, 1.2)), HM, HA, HS)); JM = lambda s: moved(s, rot(-13, 0, 0), (0, 0, 0), 1, (0, -.5, 1.2))
for x, z, L, r_ in ((.35, -7.0, 1.0, .15), (.75, -6.5, 1.7, .22), (1.15, -5.6, .9, .17), (1.5, -4.7, 1.2, .2), (1.8, -3.8, .8, .17), (2.2, -2.9, 1.0, .19)): H(fang((x, -.25, z), (.05, -1, -.05), L, r_, GP), mt='c')
for x, z, L, r_ in ((.35, -6.4, .9, .15), (.8, -5.8, 1.3, .2), (1.2, -4.6, .8, .16), (1.6, -3.6, 1.0, .18)): JW(JM(fang((x, -.55, z), (.05, 1, -.05), L, r_, GP)), mt='c')
m = rot(0, -46, 0) @ rot(0, 0, 21) @ rot(-10, 0, 0); H(glare((2.3, 1.55, -2.55), m, 1.35, 1.05, EYO, EYOL)) # a slanted eye under a brow of glass
H(tube([(.9, 1.45, -4.9), (1.85, 2.2, -3.4), (3.0, 2.75, -1.6), (4.5, 3.6, .8)], [.1, .42, .5, .04], GP, 5, 7, .8, (0, 1, 0), 10), mt='c')
for P_, d, L, r_, c in (((1.5, 2.2, 1.0), (.42, .62, 1), 6.6, .62, GP), ((2.7, 1.7, 1.2), (.85, .45, 1), 5.2, .55, GB), ((3.3, .8, 1.0), (1.1, .1, .85), 4.2, .5, GC), ((2.7, -.2, 1.2), (.95, -.25, .9), 3.2, .42, GA), ((.55, 2.4, .6), (.1, .75, 1), 4.0, .5, GC)): H(shard(P_, d, L, r_, c), mt='c')
X(shard((0, .7, -6.6), (0, 1, -.35), 1.6, .38, GP), mt='c'); H(ball((.45, .42, -7.0), (.14, .12, .2), INK, None, 1))
# legs out to the side, bent high: elbows above its back
for nm, hp, kn, ft, r in (('F', (2.4, 5.8, -3.6), (6.2, 7.6, -4.4), (8.6, 0, -6.4), 1.35), ('B', (2.0, 5.4, 4.8), (5.8, 7.4, 6.2), (7.8, 0, 4.4), 1.3)):
    h, k, f = [Vector(x) for x in (hp, kn, ft)]; sg = 'leg' + nm; v.seg2(sg, hp); w_ = k.lerp(f, .78)
    v.add2(sg, tube([h, h.lerp(k, .5) + UP * .3, k], [r * 1.15, r * 1.2, r * .75], SKN, 10, 6)); v.add2(sg, tube([k, k.lerp(f, .4) + Vector((.5, .2, 0)), w_, f + UP * .5], [r * .78, r * .8, r * .52, r * .6], SKN, 9, 9, 1, V3))
    v.add2(sg, scales(Limb([h, h.lerp(k, .5) + UP * .3, k], [r * 1.2, r * 1.25, r * .8], (0, 0, 1)), .1, .95, 4, 6, 1.3, SCT, [GA, GB, GC, GP], 0, 360, .24, 6, 1.0, .34), 'c'); v.add2(sg, scales(Limb([k, k.lerp(f, .4) + Vector((.5, .2, 0)), w_], [r * .8, r * .82, r * .52], V3), .05, .85, 5, 5, 1.2, SCT, [GB, GA, GP, GC], 0, 360, .2, 7, 1.0, .34), 'c')
    v.add2(sg, shard(k - (k - h).normalized() * .4, (k - h).normalized() + UP * .9, 3.6, .72, GP), 'c'); v.add2(sg, shard(k.lerp(f, .25), Vector((1, .5, .5)), 2.2, .45, GC), 'c')
    for a in (-52, -14, 22, 60): d = (math.sin(math.radians(a + 24)), -math.cos(math.radians(a + 24))); [v.add2(sg, s, q) for s, q in zip(toe(f, d, 1.7, .42, SKNL, GP), 'mc')]
# the tail comes over its back, and at its end stands the fan
TL = Limb([(0, 5.6, 7.4), (0, 5.4, 11.2), (0, 8.4, 14.4), (0, 12.8, 12.8)], [1.75, 1.35, 1.05, .8], (1, 0, 0), 1, 11)
for sg, a, b in (('tailA', 0, .58), ('tailB', .54, 1)): v.add(sg, skin_(TL, a, b, 6, SKN, 11)); v.add(sg, scales(TL, a + .02, b - .03, 6, 7, 1.35, SCT, [GA, GB, GC, GP], 0, 360, .26, 8, 1.0, .34), 'c')
FC = Vector((0, 12.6, 12.6)); v.add('tailB', lathe([(.02, -1.5), (1.3, -.7), (1.7, .2), (1.0, 1.2), (.02, 1.5)], GP, 8, tuple(FC), rot(80, 0, 0), 8), 'c'); v.add('tailB', shard(FC, (0, .1, -1), 1.9, .8, _t('#8c1844', '#f0608c')), 'c')
for i, a in enumerate((0, 17, 34, 51, 68, 85, 102)):
    sg = 'fan' if i == 0 else 'fan' + 'AABBCC'[i - 1]; L = (14.6, 11.8, 14.2, 10.8, 13.0, 9.6, 10.8)[i]; A = math.radians(a); d = Vector((math.sin(A), math.cos(A), .12 - .16 * (i % 2)))
    T = lance(FC + d * 1.0, d, L, 3.1 if i % 2 == 0 else 2.5, (0, .12, -1), ((GP, GA, GB) if i % 2 == 0 else (GC, GB, GA)), .42, .64, EDG if i % 2 == 0 else None)
    (one if i == 0 else two)(v, sg, T)
out['Vitriol'] = v

# ------------------------------------------------------------------ Deepthorn: it has slept under the mountain for so long that a rose hedge grew on it. It digs, and wherever it comes up, spring comes with it
d = Asset('Deepthorn').seg('soil', (0, 0, 3)).seg('body', (0, 2, 4)).seg('neck', (0, 12.6, 2.2), 'body').seg('neckB', (0, 19.6, -2.4), 'neck').seg('head', (0, 21.6, -8.6), 'neckB').seg('jaw', (0, 20.6, -9.2), 'head').seg('petT', (0, 20.4, -2.2), 'neck').seg2('petA', (1.6, 20.0, -2.2), 'neck').seg2('petB', (2.2, 18.8, -2.2), 'neck').seg2('petC', (2.0, 17.4, -2.2), 'neck').seg2('arm', (4.2, 9.2, 1.2), 'body').seg2('fore', (10.2, 10.6, -1.2), 'arm').seg('arch', (0, 0, 17)).seg('tail', (0, 0, 27))
MOS, MOSD, MOSL = _t('#1c4430', '#588c44'), _t('#102c28', '#346440'), _t('#38683c', '#90b454'); STR, STRD = _t('#8c7038', '#dcc07c'), _t('#5c4c30', '#a08850'); THN = _t('#6c2c38', '#d88c70'); EAR, EARL = _t('#38302c', '#7c6a58'), _t('#54483c', '#9c8868'); BRK, BRKL, BRKD = _t('#3c2c2c', '#8c6c54'), _t('#5c4438', '#b08c68'), _t('#241c24', '#5c4840'); TTH = _t('#a88468', '#f4e0c0')
LF = [P3('#143828', '#3c7840', '#88b454'), P3('#1c4c34', '#5c9444', '#b0cc60'), P3('#0e2c28', '#28583c', '#5c8c4c'), P3('#382828', '#7c5c48', '#c09870')]
ROS = (MB('#c88420', '#d83c70', '#f490a4', .24), MB('#4c1030', '#98204c', '#cc4870', .24)); ROI = (MB('#e0a030', '#ec6484', '#fcbcb8', .24), MB('#701840', '#b43460', '#e06c84', .24)); WR = (_t('#c03060', '#f490a4', .3, .2), _t('#7c1840', '#c04468')); WRL = (_t('#d87c84', '#fcd0c0', .3, .2), _t('#98385c', '#d87888'))
BD = Limb([(0, -6, 6.0), (0, 2.5, 6.0), (0, 10.0, 4.4), (0, 16.4, .6), (0, 20.4, -3.4), (0, 21.6, -8.6)], [5.6, 5.4, 4.6, 3.1, 2.4, 2.1], (1, 0, 0), .96, 16)
LT = lambda i, j: (0, 2, 3, 1, 2, 0, 3)[(i * 3 + j) % 7]
for sg, a, b, rows, per, sz in (('body', .1, .52, 7, 10, 3.0), ('neck', .48, .74, 6, 9, 2.3), ('neckB', .70, 1, 7, 8, 1.8)): d.add(sg, skin_(BD, a, b, 6, MOSD, 14)); adds(d, sg, belly(BD, a + .01, b, 7, 50, 0, 1.05, (STR, STRD))); d.add(sg, scales(BD, max(a, .2), b - .03, rows, per, sz, LT, LF, 180 - 126, 180 + 126, .3, 2, 1.0, .3))
def bramble(sg, L_, U, A, k, seed=1): # thorns and wild roses on its back
    q = random.Random(seed)
    for i, (u, a) in enumerate([(u, a) for u in U for a in A]):
        a = math.radians(a + q.uniform(-9, 9)); p, n, t = ring_at(L_, u, a, 1.0), out_at(L_, u, a), L_.frame(u)[0]
        if i % 3 != 1: d.add(sg, tube([p - n * .3, p + n * k * 1.0 + t * k * .1, p + n * k * 1.9 - t * k * .7], [k * .46, k * .3, .03], THN, 5, 4, 1, V3, 30))
        else: [d.add(sg, s) for s in wild(p + n * k * .75, n + Vector((0, .3, -.2)), k * q.uniform(1.0, 1.35), WR if i % 2 else WRL, q.uniform(0, 72))]
bramble('body', BD, (.26, .35, .44), (112, 146, 214, 248), 1.35, 3)
for u, L in ((.24, 5.0), (.32, 5.6), (.40, 5.4), (.48, 4.8), (.56, 4.2), (.80, 3.0), (.87, 2.7), (.94, 2.2)): p, n, t = ring_at(BD, u, math.pi, .9), out_at(BD, u, math.pi), BD.frame(u)[0]; d.add('body' if u < .5 else 'neck' if u < .7 else 'neckB', tube([p, p + n * L * .55 - t * L * .1, p + n * L - t * L * .75], [L * .20, L * .15, .04], THN, 5, 5, .6, (1, 0, 0), 28)) # one row of great thorns from its head to its hips
# the head: a long jaw of bark, thorns for teeth
HM, HA, HS = rot(-13, 0, 0), Vector((0, 21.9, -10.0)), 1.3; H, X = head_of(d, 'head', HM, HA, HS); JO = lambda s: moved(moved(s, rot(-17, 0, 0), (0, 0, 0), 1, (0, -.6, 1.0)), HM, HA, HS)
HD = [[(0, .5, -8.0), (.5, .45, -7.9), (.75, -.05, -7.7), (.55, -.5, -7.6), (0, -.5, -7.6)], [(0, 1.15, -6.8), (.8, 1.0, -6.7), (1.2, .2, -6.5), (1.0, -.6, -6.4), (0, -.5, -6.4)], [(0, 1.15, -5.0), (.85, 1.1, -4.9), (1.4, .3, -4.6), (1.25, -.6, -4.5), (0, -.4, -4.5)], [(0, 1.8, -3.2), (1.1, 1.75, -3.1), (2.0, .6, -2.7), (1.9, -.7, -2.5), (0, -.4, -2.6)], [(0, 2.7, -1.6), (1.6, 2.6, -1.4), (2.9, 1.1, -.8), (2.6, -.9, -.6), (0, -.5, -.8)], [(0, 3.0, .6), (1.8, 2.7, .7), (3.1, 1.1, 1.1), (2.5, -1.2, 1.0), (0, -.9, .7)], [(0, 2.3, 2.5), (1.3, 2.0, 2.5), (2.1, .6, 2.5), (1.6, -1.2, 2.5), (0, -1.2, 2.4)]]
X(carved(HD, [BRK, BRKL, BRKD, _t('#4c1c2c', '#a04858'), MOS], lambda i, j: 3 if j == 3 else 1 if j == 0 else 4 if (j == 1 and i > 2) else 2 if (j == 2 and i % 2) else 0, 20))
for i, (z, y, w_) in enumerate(((-6.2, 1.15, .7), (-4.6, 1.3, .8), (-3.0, 1.95, .95))): X(tube([(0, y - .3, z), (0, y + 1.0, z - .1), (0, y + 1.7 + .3 * i, z + .9)], [w_ * .55, w_ * .4, .03], THN, 5, 4, .8, (1, 0, 0), 28))
H(ball((.5, .36, -7.75), (.18, .14, .22), INK, None, 1))
for x, z, L, r_ in ((.32, -7.7, .8, .16), (.85, -7.1, 1.9, .30), (1.08, -6.0, .9, .22), (1.2, -5.1, 1.3, .25), (1.4, -4.2, .9, .22), (1.65, -3.3, 1.1, .24), (1.95, -2.4, .8, .22)): H(tube([(x, -.3, z), (x + .12, -.4 - L * .5, z - .12 * L), (x + .02, -.4 - L, z + .10 * L)], [r_, r_ * .7, .02], TTH, 5, 3, 1, (0, 0, 1), 30))
JD = [[(0, -.6, -7.3), (.45, -.55, -7.2), (.55, -.9, -7.1), (0, -1.2, -6.9)], [(0, -.6, -5.4), (1.05, -.55, -5.3), (1.1, -1.05, -5.2), (0, -1.5, -5.0)], [(0, -.7, -3.0), (1.75, -.65, -2.9), (1.7, -1.4, -2.8), (0, -1.9, -2.6)], [(0, -.8, .6), (2.4, -.9, .7), (2.0, -1.8, .7), (0, -2.2, .9)]]
d.add('jaw', JO(carved(JD, [_t('#4c1c2c', '#a04858'), BRKL, BRKD], lambda i, j: j, 20))); d.add('jaw', JO(tube([(0, -.75, -1.6), (0, -.4, -3.4), (0, -.55, -5.0), (0, -.35, -6.2)], [.7, .62, .5, .06], _t('#a03454', '#f08c94'), 7, 6, .36, (1, 0, 0))))
for x, z, L, r_ in ((.28, -7.0, .7, .14), (.72, -6.5, 1.5, .25), (.95, -5.4, .8, .19), (1.15, -4.4, 1.0, .2), (1.4, -3.4, .8, .19)): T_ = JO(tube([(x, -.65, z), (x + .1, -.6 + L * .5, z - .1 * L), (x, -.6 + L, z + .08 * L)], [r_, r_ * .7, .02], TTH, 5, 3, 1, (0, 0, 1), 30)); both2(d, 'jaw', T_)
m = rot(0, -44, 0) @ rot(0, 0, 13) @ rot(-6, 0, 0); H(glare((2.1, 1.25, -2.35), m, 1.15, 1.0, '#c87808', '#f4bc3c')); H(tube([(.7, 1.6, -4.4), (1.6, 2.3, -3.0), (2.7, 2.7, -1.4), (3.9, 3.5, .4)], [.1, .42, .5, .04], BRKL, 6, 8, .8, (0, 1, 0), 24)); H(tube([(1.4, .3, -3.8), (2.3, .2, -2.4), (3.0, .6, -.8)], [.05, .28, .05], BRK, 5, 5))
for P, r0 in (([(1.4, 2.5, .6), (2.7, 4.2, 2.0), (4.4, 5.6, 2.4), (5.0, 7.6, 1.2)], .72), ([(2.5, 1.4, 1.0), (4.2, 1.9, 2.4), (5.8, 2.2, 2.4), (6.8, 3.6, 1.4)], .58)): # horns that are branches, and the branches bloom
    L_ = Limb(P, [r0, r0 * .85, r0 * .55, .04], (0, 0, 1), 1, 7); H(tube(P, [r0, r0 * .85, r0 * .55, .04], BRK, 7, 10, 1, (0, 0, 1), 30), spike(ring_at(L_, .35, 1.2, .8), out_at(L_, .35, 1.2) + UP * .4, 1.3, .26, THN, 4), spike(ring_at(L_, .62, 2.6, .8), out_at(L_, .62, 2.6) + UP * .4, 1.1, .22, THN, 4)); H(wild(L_.pos(.52) + Vector((0, .2, -.5)), (.2, .3, -1), 1.0 if r0 > .6 else .75, WR if r0 > .6 else WRL, 20))
for x, y, z, L in ((2.9, .2, .8, 2.0), (2.6, -.9, .5, 2.2)): H(tube([(x, y, z), (x + L * .6, y - L * .2, z + L * .3), (x + L * .95, y - L * .3, z + L * .85)], [.36, .26, .03], THN, 5, 4, .8, (0, 1, 0), 28))
# the rose round its neck: a frill that opens when nobody is near, or when somebody is too near
PC = Vector((0, 19.2, -2.0)); F_ = Vector((0, -.08, -1))
def pet(sg, a, r0, L, w, z, cols, cup=.34, curl=.2, lean=.30): A = math.radians(a); D = Vector((math.sin(A), math.cos(A), 0)); return petal(PC + D * r0 + Vector((0, 0, z)), D + F_ * lean, L, w, F_ - D * .3, cols, cup, curl, .16, 4, 4)
for sg, a in (('petT', 0), ('petA', 46), ('petB', 92), ('petC', 138)): (lambda L_: [d.add(sg, s) if sg == 'petT' else d.add2(sg, s) for s in L_])(pet(sg, a, 2.0, 11.6 - 2.0 * (a > 100), 10.8 - 1.8 * (a > 100), .7, ROS))
for sg, a in (('petA', 23), ('petB', 69), ('petC', 115)): [d.add2(sg, s) for s in pet(sg, a, 2.0, 8.4, 7.4, -.35, ROI, .4, .24, .42)]
for i in range(16): a = math.radians(-140 + 280 * i / 15); D = Vector((math.sin(a), math.cos(a), 0)); L = 3.6 + .8 * (i % 2); p = PC + D * 2.2 + Vector((0, 0, -1.0)); d.add('neck', tube([p, p + D * L * .6 + F_ * .5, p + D * L + F_ * 1.4], [.13, .11, .09], STR, 4, 3)); d.add('neck', ball(tuple(p + D * L + F_ * 1.4), .38, _t('#b46c0c', '#fcc440'), None, 1))
# arms that move mountains
h, k, w_ = Vector((4.2, 9.2, 1.2)), Vector((10.4, 11.0, -1.2)), Vector((11.6, 3.0, -7.6)); A1 = Limb([h, h.lerp(k, .5) + UP * .9, k], [3.3, 3.0, 2.2], V3); A2 = Limb([k, k.lerp(w_, .5) + Vector((1.0, .6, .2)), w_], [2.3, 2.7, 2.4], V3)
d.add2('arm', skin_(A1, 0, 1, 6, MOSD, 11)); d.add2('arm', scales(A1, .08, .92, 5, 9, 2.5, LT, LF, 0, 360, .28, 4, 1.0, .3)); d.add2('fore', skin_(A2, 0, 1, 6, MOSD, 11)); d.add2('fore', scales(A2, .0, .86, 6, 9, 2.3, LT, LF, 0, 360, .28, 5, 1.0, .3)); d.add2('fore', ball(tuple(k), 2.3, MOS, None, 2))
for P_, n, L in ((k + Vector((1.0, 1.4, .8)), (.6, .9, .8), 4.6), (k + Vector((1.8, -.4, .9)), (1, .1, .7), 3.0), (k.lerp(w_, .45) + Vector((2.6, .6, .6)), (1, .3, .5), 2.6)): n = Vector(n).normalized(); d.add2('fore', tube([P_ - n * .8, P_ + n * L * .55, P_ + n * L + Vector((0, -.6, .7))], [.9, .6, .03], THN, 6, 4, 1, V3, 30))
[d.add2('fore', s) for P_, n, r in ((k.lerp(w_, .3) + Vector((1.2, 2.4, -1.7)), (.3, .7, -.8), 1.4), (k.lerp(w_, .55) + Vector((2.4, 2.2, -1.1)), (.7, .7, -.5), 1.1)) for s in wild(P_, n, r, WRL if r < 1.3 else WR, 20)]
HN = blob([ball(tuple(w_ + Vector((.1, -.8, -.2))), (2.9, 2.2, 2.6), MOS), ball(tuple(w_ + Vector((.1, -1.3, -1.8))), (3.3, 1.5, 1.8), MOSD)], .6, 240, 2); d.add2('fore', HN)
for x, z, a, L in ((-2.8, -8.8, -24, 5.0), (-.9, -9.6, -7, 6.2), (1.3, -9.6, 10, 6.2), (3.2, -8.7, 28, 5.0)):
    D = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); p = Vector((11.7 + x, 1.6, z)); d.add2('fore', tube([p - D * 1.4, p + UP * .5, p + D * L * .42 + UP * .2], [1.0, 1.0, .7], MOS, 7, 5)); d.add2('fore', tube([p + D * L * .34 + UP * .3, p + D * L * .7 + UP * .4, p + D * L - UP * 1.5], [.72, .52, .04], TTH, 6, 5, 1, (D.z, 0, -D.x), 26))
d.add2('fore', tube([(8.2, 2.0, -7.4), (7.0, 2.2, -8.8), (6.5, .2, -10.2)], [.8, .66, .05], TTH, 6, 5, .8, (0, 0, 1), 26))
# what follows underground comes up for air now and then
A3 = Limb([(1.6, -5, 11.5), (2.0, 5.0, 13.4), (1.0, 8.6, 17.0), (-.6, 5.0, 20.8), (-1.4, -5, 22.4)], [3.9, 4.0, 3.8, 3.4, 3.0], (1, 0, 0), 1, 13); d.add('arch', skin_(A3, .1, .92, 8, MOSD, 12)); d.add('arch', scales(A3, .1, .9, 10, 9, 2.8, LT, LF, 0, 360, .3, 6, 1.0, .3)); bramble('arch', A3, (.34, .48, .62), (146, 214), 1.3, 7)
for u, L in ((.30, 4.2), (.40, 4.8), (.50, 5.0), (.60, 4.6), (.70, 4.0)): p, n, t = ring_at(A3, u, math.pi, .9), out_at(A3, u, math.pi), A3.frame(u)[0]; d.add('arch', tube([p, p + n * L * .55, p + n * L + t * L * .7], [L * .2, L * .15, .04], THN, 5, 5, .6, (1, 0, 0), 28))
A4 = Limb([(-2.6, -4, 26), (-3.6, 5.0, 28.0), (-2.4, 11.4, 30.0), (.4, 15.0, 29.2)], [2.4, 2.0, 1.3, .5], (1, 0, 0), 1, 11); d.add('tail', skin_(A4, .1, 1, 7, MOSD, 10)); d.add('tail', scales(A4, .12, .94, 9, 7, 1.9, LT, LF, 0, 360, .32, 8, 1.0, .3)); [d.add('tail', s) for s in wild(A4.pos(1.0) + Vector((.3, .3, -.2)), (.6, .8, -.5), 2.6, WR, 10) + wild(A4.pos(1.0) + Vector((.6, .7, -.6)), (.6, .8, -.5), 1.6, WRL, 46)]
q = random.Random(4)
for cx, cz, r, n in ((0, 4.0, 6.8, 13), (1.7, 12.4, 4.6, 7), (-1.2, 21.6, 4.0, 6), (-2.8, 26.6, 3.0, 5)):
    for i in range(n):
        a = i / n * math.tau + q.uniform(-.15, .15); k_ = r * q.uniform(.9, 1.12); s_ = r * q.uniform(.38, .56)
        d.add('soil', rock((cx + math.sin(a) * k_, .3, cz + math.cos(a) * k_), (s_ * 1.25, s_ * q.uniform(.7, 1.15), s_), EAR if i % 3 else EARL, i + n, 11, rot(q.uniform(-24, 6), math.degrees(a), q.uniform(-12, 12))))
    d.add('soil', lathe([(.02, 1.1), (r * .7, .9), (r * 1.05, -.3), (.02, -.4)], EAR, 14, (cx, 0, cz), None, 30))
out['Deepthorn'] = d

# ------------------------------------------------------------------ Moonveil: a crescent moon that breathes. It makes no sound, casts hardly a shadow, and one of its eyes is always asleep
n = Asset('Moonveil').seg('body', (-6.4, 14, 2)).seg('neckA', (-4.6, 21.4, 1.4), 'body').seg('neckB', (1.2, 24.4, 0), 'neckA').seg('head', (6.6, 22.6, -5.0), 'neckB').seg('tailA', (-3.8, 6.4, 1.6), 'body').seg('tailB', (3.6, 3.6, 0), 'tailA').seg('tailC', (9.8, 6.4, -1.6), 'tailB')
MO = Vector((1.8, 14, 0)); IDG, IDGD = _t('#20204c', '#5854a0'), _t('#14143a', '#38387c')
def moon(p, n_): # pale inside, night outside
    r = Vector((p[0] - MO.x, p[1] - MO.y, 0)).normalized(); k = r.dot(Vector(n_)) + .22 * n_[2]; a = mix(rgb('#5c5c9c'), rgb('#c8c8ec'), .5 + .4 * n_[1] - .2 * n_[2]); b = mix(rgb('#1c1c48'), rgb('#4c4894'), .5 + .4 * n_[1] - .1 * n_[2]); return mix(a, b, smooth(.25, .6, k))
P = [Vector((7.2, 21.6, -6.4)), Vector((5.8, 23.9, -3.4))] + [MO + Vector((math.cos(math.radians(a)) * 8.4, math.sin(math.radians(a)) * 10.2, 1.6 - 2.8 * abs(math.sin(math.radians((a - 180) / 2))) ** 2 * 1.4 + .4)) for a in (72, 100, 128, 156, 184, 212, 240, 268, 292, 314, 334)]
R_ = [1.15, 1.15, 1.3, 1.7, 2.2, 2.65, 2.85, 2.7, 2.25, 1.7, 1.15, .7, .12]; BD = Limb(P, R_, (0, 0, 1), .92, 14)
CUT = (('neckB', 0, .24), ('neckA', .22, .42), ('body', .40, .63), ('tailA', .61, .81), ('tailB', .79, .92), ('tailC', .90, 1))
VO, VI = MB('#1c1a54', '#6058b8', '#c4b8ec', .26), MB('#141244', '#3c3890', '#8c84d0', .26); VP = MB('#54549c', '#a8a0dc', '#dcd8f4', .26); RAY = _t('#8480b8', '#dcdcf0')
def out_len(u): return 1.8 + 7.8 * math.sin(math.pi * min(1, max(0, (u - .02) / .98))) ** .7
for sg, a, b in CUT:
    n.add(sg, skin_(BD, a, b, 7, moon, 14)); N = 5 if sg != 'tailC' else 4; U = [a + (b - a) * i / N for i in range(N + 1)]
    for ang, col, k, z, dp in ((0, (VO, VI), 1.0, .10, .30), (46, (VI, VI), 1.15, .55, .34), (-30, (VP, VO), .5, -.4, .34)):
        Bp = [ring_at(BD, u, math.radians(ang), .9) for u in U]; Tp = [p + (out_at(BD, u, math.radians(ang)) + BD.frame(u)[0] * .55 + Vector((0, 0, z * .5))) * out_len(u) * k * (1 + .13 * math.sin(u * 40 + ang)) for p, u in zip(Bp, U)]
        one(n, sg, fin(Bp, Tp, col, RAY if ang == 0 else None, .13, dp, lambda i: BD.frame(U[i])[0] * -.5, 4, .05))
# the phases of the moon along its flank
PH = [.27, .33, .39, .46, .53, .60, .67, .73, .79]
for i, u in enumerate(PH):
    a = math.radians(270); p, o_, t = ring_at(BD, u, a, 1.02), out_at(BD, u, a), BD.frame(u)[0]; s_ = o_.cross(t); r = BD.r(u) * .36; k = 1 - abs(i - 4) / 4; sd = 1 if i < 4 else -1; C = 9
    F = []; O_ = [(math.cos(j / C * math.pi), math.sin(j / C * math.pi)) for j in range(C + 1)]
    for (x0, y0), (x1, y1) in zip(O_, O_[1:]): W = lambda x, y: p + o_ * (.10 + .16 * (1 - x * x - y * y)) + t * x * r + s_ * y * r * sd; e = 1 - 2 * k * .98 - .02; F.append(facing([W(x0, y0), W(x1, y1), W(x1, y1 * e), W(x0, y0 * e)], o_))
    sg = next(s for s, a_, b_ in CUT if a_ <= u <= b_); n.add(sg, _shape(F, '#7c98e8'), 'g'); n.add(sg, _shape([facing([p + o_ * .05 + (t * math.cos(j / 12 * math.tau) + s_ * math.sin(j / 12 * math.tau)) * r * 1.16 for j in range(12)], o_)], IDGD))
# its last veil: a tail like smoke
E_ = BD.pos(.99); one(n, 'tailC', fin([E_ + Vector((-.5 + .12 * i, -.35 + .1 * i, 0)) for i in range(8)], [E_ + Vector(q) for q in ((-2.5, -7.4, 3), (.6, -8.8, 1), (3.4, -7.0, 2.2), (6.4, -6.4, .4), (7.4, -2.6, 2), (9.4, .6, .4), (7.0, 3.4, 2), (5.4, 6.2, .6))], (VO, VI), RAY, .13, .3, (0, 0, .8), 4, .05))
# breast fins, wide as a cloak
for a, z in ((250, -1), (110, 1)):
    U = [.24 + .028 * i for i in range(6)]; Bp = [ring_at(BD, u, math.radians(a), .9) for u in U]; Tp = [p + Vector((-1.2 + 1.9 * i - 3.2, -5.4 - 2.4 * math.sin(i * 1.1 + .6), z * (4.6 + 1.0 * math.sin(i * 1.3)))) for i, p in enumerate(Bp)]; one(n, 'neckA', fin(Bp[::-1], Tp, (VP, VO), RAY, .12, .3, (0, 1.2, z * .8), 4, .05))
# the head: long and narrow, silver, under a dark mask
HM, HA, HS = rot(-9, 9, 0) @ rot(0, 0, -11), Vector((7.0, 21.2, -7.6)), 1.36; H, X = head_of(n, 'head', HM, HA, HS)
SIL, SILD, SILL = _t('#5c5c8c', '#c4c4e0'), _t('#2c2c64', '#6864a8'), _t('#7c7cac', '#dcdcee')
HD = [[(0, .35, -7.2), (.38, .3, -7.1), (.5, -.05, -7.0), (.3, -.4, -6.9), (0, -.42, -6.9)], [(0, .8, -5.8), (.5, .75, -5.7), (.85, .1, -5.4), (.6, -.6, -5.3), (0, -.62, -5.3)], [(0, 1.0, -4.0), (.6, .95, -3.9), (1.15, .2, -3.5), (.95, -.75, -3.3), (0, -.8, -3.3)], [(0, 1.9, -2.2), (1.0, 1.85, -2.0), (2.1, .8, -1.2), (1.8, -.8, -1.0), (0, -1.0, -1.2)], [(0, 2.4, 0), (1.3, 2.1, .1), (2.2, .7, .6), (1.6, -1.2, .6), (0, -1.5, .4)], [(0, 1.7, 2.0), (.8, 1.5, 2.0), (1.4, .2, 2.0), (1.0, -1.2, 2.0), (0, -1.4, 2.0)]]
X(carved(HD, [SIL, SILD, SILL], lambda i, j: 1 if (j == 1 and i in (2, 3)) or (j == 0 and i > 2) else 2 if j == 0 else 0, 24)); H(tube([(.45, -.28, -7.05), (.9, -.5, -5.3), (1.3, -.55, -3.3), (2.0, -.1, -1.0)], [.05, .08, .08, .03], INK, 4, 6)); H(ball((.3, .2, -7.1), (.1, .08, .16), INK, None, 1))
def eye_(q, full):
    m = rot(0, -q * 42, 0) @ rot(0, 0, q * 14) @ rot(-6, 0, 0); C = Vector((q * 1.72, .62, -2.25)); W = lambda x, y, z: C + m @ Vector((x, y, z)); r = .78; O = [(math.cos(j / 14 * math.tau), math.sin(j / 14 * math.tau)) for j in range(14)]
    T = [(_shape([facing([W(x * r * 1.28, y * r * 1.28, -.10) for x, y in O], m @ Vector((0, 0, -1)))], INK), 'm')]
    if full: T += [(_shape([facing([W(x * r, y * r, -.18) for x, y in O], m @ Vector((0, 0, -1)))], '#a4bcf4'), 'g'), (_shape([facing([W(x * r * .2, y * r * .72, -.26) for x, y in O], m @ Vector((0, 0, -1)))], INK), 'm')]
    else: T.append((_shape([facing([W(x0 * r, y0 * r, -.18), W(x1 * r, y1 * r, -.18), W(x1 * r * .86 , y1 * r * .55, -.18), W(x0 * r * .86, y0 * r * .55, -.18)], m @ Vector((0, 0, -1))) for (x0, y0), (x1, y1) in [((math.cos(math.pi + j / 9 * math.pi), math.sin(math.pi + j / 9 * math.pi)), (math.cos(math.pi + (j + 1) / 9 * math.pi), math.sin(math.pi + (j + 1) / 9 * math.pi))) for j in range(9)]], '#a4bcf4'), 'g'))
    return T
X(eye_(1, True), eye_(-1, False)); H(tube([(.5, .95, -4.6), (1.35, 1.35, -3.1), (2.35, 1.35, -1.9), (3.3, 2.2, .2)], [.08, .40, .48, .03], SILL, 6, 8, .85, (0, 1, 0), 26)); H(tube([(.9, -.05, -3.9), (1.75, -.22, -2.7), (2.5, .1, -1.4)], [.03, .2, .03], SIL, 5, 5))
HP = [(.9, 1.9, .4), (2.6, 4.6, 1.6), (3.0, 8.0, 1.2), (.9, 10.8, -.6)]; T, L_ = horn(HP, .74, SILD, SILL, 12, 7, 5, .4, SIL); H(*T); H(tube([(1.8, 1.2, .8), (4.2, 2.4, 2.4), (5.8, 4.6, 2.2)], [.46, .32, .03], SILD, 6, 6, 1, (0, 0, 1), 34))
H(*fin([(1.9, .9 - .4 * i, .8 + .1 * i) for i in range(5)], [(5.2, 2.6, 4.0), (6.6, .8, 4.4), (6.4, -1.4, 4.6), (4.8, -3.6, 4.4), (2.6, -5.0, 3.6)], (VO, VI), RAY, .1, .3, (0, 0, .5), 4, .04, side=(0, 0, -1)))
for x, y, z, dx, L in ((.5, -.5, -6.4, 1.6, 9), (.9, -.7, -5.0, 3.2, 7.6), (.3, -1.2, -3.0, .6, 6.2)): H(gust([(x, y, z), (x + dx * .7, y - L * .3, z - .6), (x + dx * .5, y - L * .66, z + .9), (x + dx * 1.2, y - L, z + .2)], .5, SILL, 9, (0, 0, 1)))
hoist(n, 8.4); out['Moonveil'] = n

SIZES = dict(Vitriol=26, Deepthorn=30, Moonveil=28)
tried(out, SIZES)
finish(out, SIZES, sys.argv, BG)
