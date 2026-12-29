# ------------------------------------------------------------------ Aurumbra (boss): the mother of them all. When she opens her wings, the sun goes on shining, but only through her
B_ = Asset('Aurumbra').seg('body', (0, 27, 14)).seg('chest', (0, 30, 6), 'body').seg('neckA', (0, 43, 5), 'chest').seg('neckB', (0, 58, 4), 'neckA').seg('head', (0, 49, -15), 'neckB').seg('jaw', (0, 42, -17), 'head').seg2('wing', (9.6, 40, 9), 'chest').seg2('fan', (26, 66, 9), 'wing').seg('tailA', (0, 20, 34), 'body').seg('tailB', (20, 8, 47), 'tailA').seg('tailC', (40, 6, 34), 'tailB').seg('nest', (0, 0, -16))
BLK, BLKL, BLKD = _t('#100c18', '#3c3040'), _t('#241a28', '#6c5048'), _t('#08060e', '#241c2c')
SCL = [P3('#120e1c', '#30263a', '#7c5830'), P3('#0c0914', '#241c2e', '#4c3830'), P3('#181220', '#30242c', '#f8bc48'), P3('#5c380c', '#c88420', '#fcd870')] # night, darker, edged with gold, gold
TN = lambda i, j: (0, 2, 1, 0, 2, 0, 1, 2, 3)[(i * 4 + j) % 9]
WNF, WNB = fire('#5c0c14', '#d03c0c', '#f49018', '#fcd45c'), fire('#5c1010', '#9c2c10', '#c45c14', '#e09430')
HRB, HRT = _t('#4c3820', '#b08848'), _t('#a47c38', '#fce8a8'); TTB = _t('#a89c80', '#f8f0d8'); VER, VERL, VERD = _t('#0c3c48', '#388c90'), _t('#1c5c60', '#70c0b0'), _t('#082430', '#1c5464')
FLM, FLML = '#d8740c', '#ec9c1c'
# ---- chest and neck: one line from between her feet up, over, and down to you
NK = Limb([(0, 13, 3), (0, 22, -2.6), (0, 31, -3), (0, 40, 2.6), (0, 49, 8), (0, 56.5, 7), (0, 59, -.6), (0, 55.2, -9.0), (0, 48.6, -15.0)], [8.0, 11.6, 12.4, 9.4, 6.9, 5.8, 5.2, 4.9, 4.7], (1, 0, 0), 1.0, 16)
for sg, a, b, rows, per, sz in (('chest', .02, .40, 7, 14, 6.4), ('neckA', .37, .66, 7, 11, 4.6), ('neckB', .63, .98, 8, 10, 3.8)): B_.add(sg, skin_(NK, a, b, 7, BLKD, 18)); B_.add(sg, scales(NK, a + .015, b - .025, rows, per, sz, TN, SCL, 50, 310, .22, 3, 1.05, .28, under=False))
burn = lambda u: FLM if .08 < u < .40 else HOT
def molten(p, n): # plates that have been in the fire for a thousand years: gold in the middle, night at the edge
    a = max(0, 1 - abs(p[0]) / 9.0); c = mix(rgb('#241820'), rgb('#a85c14'), smooth(0, .34, a)); c = mix(c, rgb('#fcc040'), smooth(.28, .80, a)); return mix(c, tuple(x * .55 for x in c), .32 - .45 * n[1] + .24 * n[2])
one(B_, 'chest', hearth(NK, .05, .40, 9, lambda u: 62 - 14 * abs(u - .24) / .2, 0, 1.03, (molten, GLDD), lambda u: .24, burn, 8, .07, 1.3)); one(B_, 'neckA', hearth(NK, .40, .65, 7, 48, 0, 1.03, (molten, GLDD), lambda u: .24, burn, 6, .07, 1.0)); one(B_, 'neckB', hearth(NK, .65, .93, 7, 48, 0, 1.03, (molten, GLDD), lambda u: .22, burn, 6, .07, 1.0))
# ---- body
BD = Limb([(0, 31, 2), (0, 32, 12), (0, 27, 23), (0, 21, 34)], [12.0, 11.8, 10.2, 6.4], (1, 0, 0), 1, 16); B_.add('body', skin_(BD, 0, 1, 8, BLKD, 16)); B_.add('body', scales(BD, .12, .97, 10, 12, 6.6, TN, SCL, -116, 116, .22, 4, 1.05, .28, under=False))
def fins(sg, L, us, a, h, w): # the crest: blades of night, each with a golden edge
    for u in us: p, o_, t = ring_at(L, u, math.radians(a), .92), out_at(L, u, math.radians(a)), L.frame(u)[0] * (1 if a == 0 else -1); H_ = h(u); [B_.add(sg, s) for s in blade([p, p + o_ * H_ * .55 + t * H_ * .14, p + o_ * H_ + t * H_ * .7], [w(u), w(u) * .85, .05], (1, 0, 0), 1.1, (BLK, BLKL, GLDL), 1, n=5)]
fins('body', BD, (.16, .32, .48, .64, .80, .94), 0, lambda u: 9 - 3.4 * u, lambda u: 4.6 - 1.6 * u); fins('chest', NK, (.32, .38), 180, lambda u: 7.6, lambda u: 4.2); fins('neckA', NK, (.44, .50, .56, .62), 180, lambda u: 6.8, lambda u: 3.8); fins('neckB', NK, (.68, .74, .80, .86, .92), 180, lambda u: 6.2, lambda u: 3.4)
# ---- the head
HM, HA, HS = rot(-25, 0, 0), Vector((0, 45.0, -20.4)), 3.2; H, X = head_of(B_, 'head', HM, HA, HS); JM = lambda s: moved(moved(s, rot(-17, 0, 0), (0, 0, 0), 1, (0, -.6, .8)), HM, HA, HS); J = lambda *T, mt='m': [B_.add('jaw', JM(x), q) for s, q in flat(T, mt) for x in (s, mirror(s))]
HD = [[(0, .55, -8.3), (.42, .5, -8.2), (.72, .0, -8.0), (.55, -.5, -7.9), (0, -.55, -7.9)], [(0, 1.3, -7.2), (.75, 1.15, -7.1), (1.22, .3, -6.9), (1.05, -.62, -6.8), (0, -.5, -6.8)], [(0, 1.25, -5.6), (.8, 1.2, -5.5), (1.42, .42, -5.2), (1.3, -.6, -5.1), (0, -.4, -5.1)], [(0, 1.7, -4.0), (1.0, 1.65, -3.9), (1.85, .6, -3.5), (1.7, -.68, -3.4), (0, -.4, -3.4)], [(0, 2.7, -2.5), (1.5, 2.6, -2.3), (2.6, .95, -1.8), (2.4, -.8, -1.6), (0, -.4, -1.8)], [(0, 3.3, -.8), (1.9, 3.1, -.6), (3.4, 1.2, -.1), (3.0, -1.0, 0), (0, -.5, -.3)], [(0, 3.4, 1.0), (2.0, 3.1, 1.1), (3.4, 1.1, 1.5), (2.7, -1.4, 1.4), (0, -.9, 1.0)], [(0, 2.6, 2.8), (1.4, 2.3, 2.8), (2.3, .6, 2.8), (1.7, -1.3, 2.7), (0, -1.3, 2.6)]]
FCA, FCB, FCC = _t('#1c1624', '#54424c'), _t('#0e0a16', '#30263a'), _t('#3c2820', '#94683c')
X(carved(HD, [FCA, FCB, FCC, _t('#4c1810', '#b04c24')], lambda i, j: 3 if j == 3 else 2 if j == 0 else 1 if (j == 2 and i > 3) or (j == 1 and i in (3, 4)) else 0, 20))
for i, (z, y, w_) in enumerate(((-7.6, 1.0, .62), (-6.4, 1.36, .8), (-5.1, 1.5, .88), (-3.7, 2.0, 1.0), (-2.2, 2.95, 1.3))): X(carved([[(0, y - .35, z - .9), (w_ * .3, y - .42, z - .8), (0, y - .8, z - .7)], [(0, y + .34, z), (w_, y - .2, z + .1), (0, y - .5, z)], [(0, y + .95, z + 1.15), (w_ * .75, y + .15, z + 1.0), (0, y - .2, z + .9)]], [GLD, GLDL], lambda a, j: a, 22)) # a ridge of gold down her nose
H(ball((.5, .32, -8.12), (.2, .15, .24), INK, None, 1))
for x, z, L, r_ in ((.35, -7.9, .8, .17), (.95, -7.35, 2.0, .32), (1.12, -6.4, .8, .22), (1.22, -5.5, 1.1, .25), (1.42, -4.6, .8, .23), (1.62, -3.8, 1.3, .28), (1.95, -2.9, .8, .24)): H(fang((x, -.42, z), (.06, -1, -.05), L, r_, TTB))
JD = [[(0, -.65, -7.5), (.5, -.6, -7.4), (.62, -.95, -7.3), (0, -1.25, -7.1)], [(0, -.65, -5.8), (1.1, -.6, -5.7), (1.2, -1.15, -5.6), (0, -1.6, -5.4)], [(0, -.7, -3.6), (1.6, -.65, -3.5), (1.7, -1.4, -3.4), (0, -2.0, -3.2)], [(0, -.8, -.8), (2.7, -.8, -.7), (2.5, -1.7, -.6), (0, -2.4, -.4)], [(0, -.9, 1.0), (2.4, -1.0, 1.0), (2.0, -1.8, 1.0), (0, -2.2, 1.2)]]
B_.add('jaw', JM(carved(JD, [_t('#5c1c10', '#c85c24'), FCA, FCC], lambda i, j: j, 22))); B_.add('jaw', JM(tube([(0, -.8, -1.6), (0, -.45, -3.4), (0, -.62, -5.2), (0, -.4, -6.4)], [.8, .75, .6, .1], _t('#a83018', '#fc9c4c'), 8, 7, .35, (1, 0, 0))))
for x, z, L, r_ in ((.3, -7.2, .6, .15), (.78, -6.8, 1.6, .27), (1.0, -5.7, .7, .2), (1.2, -4.8, .9, .22), (1.42, -3.8, .8, .2), (1.7, -2.8, 1.0, .23)): J(fang((x, -.68, z), (.04, 1, -.06), L, r_, TTB))
X(ball((0, -.95, -.9), (1.9, 1.2, 1.3), FLM, None, 2), mt='g'); X(ball((0, -.9, -1.7), (1.2, .8, .9), FLML, None, 2), mt='g')
# eyes that have seen all of it, in dark sockets under one long golden brow
m = rot(0, -38, 0) @ rot(0, 0, 21) @ rot(-7, 0, 0); E0 = Vector((2.0, 1.5, -2.85)); H(plate([(-1.55, -.35), (-.5, -1.0), (1.0, -.8), (1.75, .2), (.9, .8), (-.7, .55)], .3, INK, m, tuple(E0 + m @ Vector((0, 0, .1))))); H(glare(E0 + m @ Vector((0, 0, -.12)), m, 1.12, .74, FLML, '#f8d87c'))
H(tube([(.62, 1.75, -5.2), (1.35, 2.3, -3.7), (2.5, 2.9, -2.2), (3.8, 3.4, -.6), (5.2, 4.8, .8)], [.1, .42, .56, .5, .04], GLD, 6, 10, .8, (0, 1, 0), 24)); H(tube([(1.5, .55, -4.2), (2.4, .35, -2.8), (3.3, .6, -1.2), (3.9, 1.2, .2)], [.06, .34, .42, .05], FCC, 6, 7, .8, (0, 1, 0), 24))
for x, z in ((-.35, -6.6), (.35, -5.8)): X(_shape([facing([Vector((x - .75, 1.05, z + .1)) + Vector((0, .42, 0)), Vector((x, 1.95, z)), Vector((x + .85, 1.35, z + .55)), Vector((x, 1.95, z + .24))], (0, 1, -.4))], TTB)) # two old lines across her nose
# ---- the crown: eight great horns, the highest in the middle, one clear shape. One of them broke in a war nobody else remembers; her riders closed it with gold
for i, (an, L_, r0, y0) in enumerate(((15, 8.6, .82, 3.2), (40, 8.4, .80, 2.8), (64, 7.4, .72, 2.0), (88, 5.8, .60, .9))):
    A = math.radians(an); R_ = lambda k, b, z: Vector((.7 + (math.sin(A + b)) * L_ * k + .9 * i ** .5, y0 + math.cos(A + b) * L_ * k, z)); P = [R_(0, 0, .6), R_(.36, .16, 2.2), R_(.70, .10, 2.4), R_(1.0, -.12, 1.0)]; T, HL = horn(P, r0, HRB, HRT, 10, 8, 4, .46, GLD); G_ = [lathe([(HL.r(.05) * 1.0, -.3), (HL.r(.05) * 1.34, -.2), (HL.r(.05) * 1.34, .2), (HL.r(.05) * 1.0, .3)], GLDL, 9, tuple(HL.pos(.05)), turn_to(HL.frame(.05)[0]), 30)]
    if i != 1: H(*T, *G_)
    else: X(*T, *G_); u = .60; X(*[mirror(s) for s in (tube([HL.pos(k * u / 4) for k in range(5)], [HL.r(k * u / 5) for k in range(6)], HRB, 8, 8, 1, (0, 0, 1), 34), *T[1:], *G_, lathe([(.02, -1.0), (HL.r(u) * 1.34, -.9), (HL.r(u) * 1.24, 0), (HL.r(u) * .9, .5), (.02, .9)], GLDL, 8, tuple(HL.pos(u)), turn_to(HL.frame(u)[0]), 28))])
for x, y, z, L in ((3.2, -.6, .7, 3.0), (2.7, -1.5, 0, 2.8)): H(tube([(x, y, z), (x + L * .6, y - L * .26, z + L * .3), (x + L * .95, y - L * .5, z + L * .7)], [.42, .3, .03], HRT, 6, 5, .8, (0, 1, 0), 28)) # cheek horns
for x, z, L in ((0, -6.2, 1.7), (.75, -5.0, 1.9), (1.25, -3.6, 1.7)): T_ = JM(tube([(x, -1.35, z), (x * 1.15, -1.5 - L * .55, z + .2), (x * 1.2, -1.4 - L, z + .9)], [.34, .24, .03], HRT, 5, 4, 1, (1, 0, 0), 28)); B_.add('jaw', T_); x and B_.add('jaw', mirror(T_))
# ---- the wings, as high and as wide as they go
SH, EL, WR_ = Vector((9.6, 40, 9)), Vector((17.0, 52, 15)), Vector((26, 66, 9)); FG = [[(42, 76, 3), (60, 73, -4)], [(45.5, 65, 6), (62, 51, 0)], [(42.5, 53, 9), (54, 27, 5)], [(33.5, 44, 12), (37, 11, 11)]]
FL = [Limb([WR_] + [Vector(q) for q in P], [1.5, 1.05, .14], (0, 0, 1), 1, 8) for P in FG]; f = [(lambda u, L=L: L.pos(u)) for L in FL]
EE = Limb([EL, (20.5, 36, 18), (21.5, 22, 19), (20.5, 11, 19)], [1.0, .8, .5, .1], (0, 0, 1), 1, 7); BB = Limb([SH + Vector((-.5, -2, 1.5)), (11, 31, 15), (10.8, 22, 18.5), (10.4, 15, 21)], [.3] * 4, (0, 0, 1), 1, 6)
tn = lambda c, w_, d: (lambda v: d * max(0, 1 - abs(v - c) / w_)) # a tear: where, how wide, how deep
two(B_, 'fan', sail(f[0], f[1], (WNF, WNB), 7, 7, .24, (0, 0, 1.6), tn(.62, .12, .20))); two(B_, 'fan', sail(f[1], f[2], (WNF, WNB), 7, 7, .22, (0, 0, 2.0))); two(B_, 'wing', sail(f[2], f[3], (WNF, WNB), 7, 7, .20, (0, 0, 2.0), tn(.4, .12, .16)))
W3 = lambda u: WR_.lerp(EL, min(1, u / .25)) if u < .25 else EE.pos((u - .25) / .75)
two(B_, 'wing', sail(lambda u: f[3](u), W3, (WNF, WNB), 8, 6, .16, (0, 0, 2.0))); two(B_, 'wing', sail(lambda u: EE.pos(u), lambda u: BB.pos(u), (WNF, WNB), 7, 6, .16, (0, 0, 1.6)))
for i, L in enumerate(FL): # bones as dark as the skin is bright, a golden joint at every knuckle, a claw at every tip
    sg = 'fan' if i < 2 else 'wing'; B_.add2(sg, tube([L.pos(k / 9) + Vector((0, 0, -.5)) for k in range(10)], [1.5, 1.2, 1.0, .7, .2], BLK, 7, 11, 1, V3)); [B_.add2(sg, lathe([(L.r(u) * .9, -.8), (L.r(u) * 1.6, 0), (L.r(u) * .9, .8)], GLDL, 7, tuple(L.pos(u) + Vector((0, 0, -.5))), turn_to(L.frame(u)[0]), 26)) for u in (.28, .56, .80)]; B_.add2(sg, spike(L.pos(.99) + Vector((0, 0, -.4)), L.frame(.98)[0], 3.4, .55, HRT, 5))
B_.add2('wing', tube([EE.pos(k / 7) + Vector((0, 0, -.4)) for k in range(8)], [1.1, .9, .6, .12], BLK, 6, 8, 1, V3))
AL = Limb([SH - Vector((3, 2, 0)), SH.lerp(EL, .5) + UP * .6, EL], [5.0, 3.9, 2.9], V3); FA = Limb([EL, EL.lerp(WR_, .5) + Vector((-.6, .8, 0)), WR_], [2.8, 2.4, 1.8], V3)
for L, rows, per, sz in ((AL, 5, 8, 4.4), (FA, 6, 7, 3.6)): B_.add2('wing', skin_(L, 0, 1, 5, BLKD, 11)); B_.add2('wing', scales(L, .05, .92, rows, per, sz, TN, SCL, 0, 360, .24, 5, 1.05, .28, under=False))
B_.add2('wing', ball(tuple(EL), 3.0, BLK, None, 2)); B_.add2('wing', spike(EL + Vector((-.4, .6, .8)), (-.3, .8, .9), 6.5, 1.5, HRT, 6)); B_.add2('fan', ball(tuple(WR_), 2.4, BLK, None, 2)); B_.add2('fan', tube([WR_ + Vector((-.4, 1, 0)), WR_ + Vector((-1.8, 4.4, -1.4)), WR_ + Vector((-.6, 7.6, -4.2))], [1.6, 1.1, .05], HRT, 7, 6, 1, (1, 0, 0), 30))
# ---- legs
def limb_(nm, h, k, a_, ft, r, per, sz):
    h, k, a_, ft = [Vector(x) for x in (h, k, a_, ft)]; T, S = 'leg' + nm, 'shin' + nm; B_.seg2(T, tuple(h)); B_.seg2(S, tuple(k), T); A1 = Limb([h + UP * r * .3, h.lerp(k, .45) + Vector((.6, 0, 0)), k], [r * 1.1, r * 1.05, r * .68], (1, 0, 0), 1, 12); A2 = Limb([k + UP * .6, k.lerp(a_, .5) + Vector((.3, 0, 0)), a_, a_.lerp(ft, .6)], [r * .70, r * .66, r * .5, r * .56], (1, 0, 0), 1, 12)
    B_.add2(T, skin_(A1, 0, 1, 6, BLKD, 12)); B_.add2(T, scales(A1, .04, .93, 6, per, sz, TN, SCL, 0, 360, .22, 6, 1.05, .28, under=False)); B_.add2(S, skin_(A2, 0, 1, 8, BLKD, 12)); B_.add2(S, scales(A2, .06, .82, 7, per - 1, sz * .72, TN, SCL, 0, 360, .2, 7, 1.05, .28, under=False))
    B_.add2(S, spike(k + Vector((0, .4, r * .3 * (1 if nm == 'F' else -1))), (.1, .5, 1 if nm == 'F' else -1), r * 1.1, r * .26, HRT, 6)); B_.add2(S, blob([ball((ft.x, 2.6, ft.z + .4), (r * .78, 2.7, r * .8), BLK), ball((ft.x, 1.8, ft.z - r * .5), (r * .95, 1.8, r * .5), BLK)], .7, 200, 2))
    for an in (-46, -16, 14, 46): D = Vector((math.sin(math.radians(an + 6)), 0, -math.cos(math.radians(an + 6)))); B_.add2(S, toe(ft + D * r * .4, (D.x, D.z), r * .95, r * .26, BLKL, HRT)[0]); B_.add2(S, tube([ft + D * r * 1.2 + UP * r * .42, ft + D * r * 1.72 + UP * r * .52, ft + D * r * 2.2 + UP * .05], [r * .2, r * .15, .04], HRT, 5, 4, 1, (-D.z, 0, D.x + .01), 34))
    B_.add2(S, tube([ft + Vector((-r * .3, r * .5, r * .5)), ft + Vector((-r * .4, r * .4, r * 1.0)), ft + Vector((-r * .4, .1, r * 1.5))], [r * .2, r * .15, .04], HRT, 5, 4, 1, (1, 0, 0), 34))
limb_('F', (12.6, 31, 1), (17.6, 18.0, 7.4), (18.6, 6.6, -4.0), (18.8, 0, -6.0), 6.0, 11, 4.8); limb_('B', (9.0, 24, 25), (16.0, 16.0, 17.0), (15.4, 6.4, 27.0), (15.8, 0, 23.0), 6.4, 10, 5.0)
# ---- the tail comes round her side, and its blade lies beside her foot
TL = Limb([(0, 22, 31), (4, 15, 41), (17, 8.5, 48), (32, 6, 44), (41, 5, 32), (42, 6.5, 18), (37, 10, 6)], [6.4, 5.4, 4.5, 3.7, 2.8, 2.0, 1.2], (0, 1, .01), 1, 13)
for sg, a, b, rows, per, sz in (('tailA', 0, .40, 8, 10, 4.8), ('tailB', .37, .70, 8, 9, 3.8), ('tailC', .67, 1, 8, 7, 3.0)): B_.add(sg, skin_(TL, a, b, 7, BLKD, 12)); B_.add(sg, scales(TL, a + .01, b - .03, rows, per, sz, TN, SCL, 0, 360, .22, 8, 1.05, .28, under=False))
for u in (.10, .19, .28, .37, .46, .55, .64, .73, .82): p, t = TL.pos(u) + UP * TL.r(u) * .9, TL.frame(u)[0]; h_ = 5.6 - 3 * u; B_.add('tailA' if u < .385 else 'tailB' if u < .685 else 'tailC', tube([p, p + UP * h_ * .6 + t * h_ * .2, p + UP * h_ + t * h_ * .8], [h_ * .26, h_ * .18, .04], HRT, 5, 5, .5, tuple(t.cross(UP)), 28))
E1 = TL.pos(.985); D1 = Vector((.30, .55, -.78)).normalized()
for q in (1, -1): [B_.add('tailC', s) for s in blade([E1 - D1 * 1.5, E1 + D1 * 4 + Vector((q * 3.0, 0, 0)), E1 + D1 * 9 + Vector((q * 2.4, 0, 0)), E1 + D1 * 14], [1.4, 3.6, 3.0, .05], (0, .7, .7), 1.0, (BLK, BLKL, GLDL), -q, n=8)]
# ---- what is left of those who rode with her: one plate on one shoulder
S0 = Vector((13.4, 34.0, .6)); SR = (7.2, 7.8, 7.8)
for s in lames(S0, SR, (-62, 112), (74, -8), 3, (VER, VERL), GLDL, 1.02, None, 9, .1): B_.add('legFR', s)
[B_.add('legFR', spike(S0 + Vector(p), d, L, r_, GLDL, 6)) for p, d, L, r_ in (((4.4, 5.8, -1.0), (.6, 1, -.2), 6.4, 1.3), ((6.6, 2.8, -1.4), (1, .6, -.2), 4.6, 1.0))]
# ---- five eggs, and each will be another kind. Something in them is awake
EG = [((-9.8, 0, -17.2), 7.0, _t('#0c4c50', '#24a090'), _t('#28907c', '#a0ecd0'), rot(6, 0, 14), '#1c9c80'), ((-3.9, 0, -21.4), 7.8, _t('#541838', '#b83460'), _t('#a83058', '#f8a4b0'), rot(-7, 0, 6), '#cc2c60'), ((2.6, 0, -17.4), 8.8, _t('#4c4c84', '#9c9ccc'), _t('#8484b8', '#e0e0f4'), rot(4, 0, -3), '#6c70dc'), ((8.4, 0, -21.6), 7.4, _t('#1c2850', '#48609c'), _t('#8c7450', '#ecd8a8'), rot(-8, 0, -8), '#2470c8'), ((13.4, 0, -16.4), 6.6, _t('#3c1c14', '#94401c'), _t('#444c58', '#a4acb4'), rot(4, 0, -16), HOT)]
for i, (p, h_, c1, c2, m_, l_) in enumerate(EG): one(B_, 'nest', egg(p, h_, c1, c2, m_, 8, l_, i, 6))
q = random.Random(8)
for i in range(22): a = q.uniform(0, math.tau); p = Vector((1.6 + math.cos(a) * 16.5, .7 + .5 * (i % 3), -18.8 + math.sin(a) * 7.6)); d = Vector((-math.sin(a) * 16.5, q.uniform(-1.2, 1.2), math.cos(a) * 7.6)).normalized(); L = q.uniform(8, 13); B_.add('nest', tube([p - d * L * .5, p + UP * .5, p + d * L * .5 - Vector((math.cos(a), 0, math.sin(a))) * 1.4], [.5, .62, .2], (BONED, HRB, BLKL)[i % 3], 5, 2, 1, (0, 1, .1)))
hoist(B_, 0, .87); out['Aurumbra'] = B_
