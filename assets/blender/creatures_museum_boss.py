# ------------------------------------------------------------------ Still Alive: the oldest picture in the house. The lobster disagrees with the title
b = Asset('StillAlive').seg('frame', (0, 6, 5)).seg('thing', (0, 14, 0), 'frame').seg('fruit', (-15, 12, -3), 'frame').seg('cup', (19, 13, -2), 'frame').seg('flame', (-20.5, 31, -1), 'frame').seg('body', (0, 20, 3), 'frame').seg('head', (0, 36, -12), 'body').seg('mouth', (0, 35, -18), 'head').seg('tail', (0, 18, 9), 'frame').seg('fan', (0, 13, 19), 'tail')
b.seg2('eye', (3.6, 43.0, -17), 'head').seg2('ant', (2.6, 42.5, -19), 'head').seg2('antB', (20, 57, -20), 'ant').seg2('arm', (8.5, 28, -8), 'body').seg2('claw', (24, 25, -17), 'arm').seg2('snip', (29.5, 41, -18.5), 'claw')
for i, (kx, ky, kz) in enumerate(((13, 21, -15), (17, 20, -9), (18, 19, -3))): b.seg2(f'leg{"ABC"[i]}', (6.5, 19 - i, -5 + 3.2 * i)).seg2(f'shin{"ABC"[i]}', (kx, ky, kz), f'leg{"ABC"[i]}')
LOB, LOBD, LOBL, BEL = _t('#7c0c14', '#f0402c', .46), _t('#4c0c1c', '#a82430', .44), _t('#b83018', '#ff8c50', .4), _t('#a84c30', '#ffc088', .4)
def lob(p, n, c0=None): # varnished red, freckled, going to orange underneath
    v = Vector(p); f = noise.noise(v * .42); c = mix(rgb('#74101c'), rgb('#f03c24'), .5 + .44 * n[1] - .12 * n[2]); c = mix(c, rgb('#ff9450'), .55 * smooth(-.25, -.85, n[1])); return mix(c, rgb('#ffb468'), .5 * smooth(.30, .42, f)) if f > .3 else mix(c, rgb('#4c0c28'), .4 * smooth(-.3, -.45, f))
FW, FH, FK = 45.0, 37.0, 6.4; FC = Vector((0, 26.8, 5.0)); FP = lambda x, y, z=0: FC + Vector((x, y, z))

# the picture: dark, as they all were, with a lamp somewhere on the left
def dusk(p, n): x, y = p[0] - FC.x, p[1] - FC.y; k = math.exp(-((x + 12) ** 2 + (y - 9) ** 2) / 260); return mix(rgb('#1c1420'), rgb('#7c5434'), k)
N_ = 14; b.add('frame', grid([[FP(FW * (i / N_ - .5) * 1.02, FH * (j / 11 - .5) * 1.02, .2) for i in range(N_ + 1)] for j in range(12)], dusk, 60, (0, 0, -1)))
b.add('frame', grid([[FP(FW * (i - .5) * 1.04, FH * (j - .5) * 1.04, 1.3) for i in range(2)] for j in range(2)], CANVD, 60, (0, 0, 1)))
for s_ in gilded(FW, FH, FK, tuple(FC), None, 1.0, True, False, None): b.add('frame', s_)
for y, r in ((1, 11.5), (-1, 5.4)): b.add('frame', shell(FP(0, y * (FH / 2 + 2.4), -5.2), (0, y, 0), (0, 0, -1), r, GLDL, 9, 100)); b.add('frame', ball(tuple(FP(0, y * (FH / 2 + 2.8), -7)), 1.9, GLDL, None, 2))
for y, k_, lf in ((FH / 2, .84, 5), (-FH / 2, .84, 5)): # beads along the inner edge
    for i in range(16): b.add('frame', ball(tuple(FP(-FW / 2 + FW * (i + .5) / 16, y + (1.4 if y > 0 else -1.4), -3.5)), .62, GLDL, None, 1))
for x in (FW / 2 + 1.4, -FW / 2 - 1.4):
    for i in range(13): b.add('frame', ball(tuple(FP(x, -FH / 2 + FH * (i + .5) / 13, -3.5)), .62, GLDL, None, 1))
for x in (-1, 1): # great volutes on the top edge
    b.add('frame', swirl(tuple(FP(x * 15.4, FH / 2 + 8.4, -3.0)), 4.0, 1.7, 1.3, 1.8, GLD, rot(0, 0 if x > 0 else 180, 0) @ rot(0, 0, 200), 16)); b.add('frame', acanthus(FP(x * 17.5, FH / 2 + 5.6, -4.4), (x, .12, 0), (0, .35, -1), 9.5, 1.9, GLDL, .7, 6, True)); b.add('frame', acanthus(FP(x * 9.4, FH / 2 + 5.4, -4.4), (x * .5, 1, 0), (0, 0, -1), 6.4, 1.8, GLD, .6, 6, True))
for x in (-1, 1): b.add('frame', swirl(tuple(FP(x * 8.5, -FH / 2 - 5.6, -3.6)), 2.6, 1.6, .95, 1.4, GLD, rot(0, 0 if x > 0 else 180, 0) @ rot(0, 0, 20), 14))
# the back: two battens, wedges, a wire, labels from everywhere it has been
for x in (-14, 14): b.add('frame', box(tuple(FP(x, 0, 1.9)), (2.6, FH + 1, 1.3), WODD))
b.add('frame', tube([FP(-19, 12, 2.0), FP(0, 8.6, 2.6), FP(19, 12, 2.0)], [.22] * 3, _t('#5c5468', '#c4bcd0'), 5, 8)); 
for x, y, w, h, c, a_ in ((-6, 13, 7, 4.4, '#e4cfa0', 6), (6.5, 14, 5, 5, '#b8c8c0', -9), (-7.5, -13.5, 6, 4, '#d8a494', -5)): b.add('frame', box(tuple(FP(x, y, 1.45)), (w, h, .25), flatc(c), rot(0, 0, a_))); [b.add('frame', box(tuple(FP(x, y + h * k, 1.62)), (w * .7, .3, .12), flatc('#5c4438'), rot(0, 0, a_))) for k in (.2, -.05, -.3)]

# the curtain, held back at the left (his right), and the table whose cloth falls out over the frame
CUR, CURL_ = _t('#0c3428', '#3c9468', .42), _t('#8c5c14', '#f0c050')
rows = []
for j in range(9):
    v = j / 8; y = 18.6 - 35 * v; pull = 6.4 + 9.5 * (1 - v) ** 1.6 + 2.6 * max(0, v - .55) * 2; rows.append([FP(22.6 - pull * (i / 14), y + 1.0 * math.sin(i / 14 * math.pi) * (v - .3), -1.6 - 1.3 * math.sin(i * 1.55 + v * 1.2) - .6 * (i % 2)) for i in range(15)])
b.add('frame', grid(rows, CUR, 40, (0, 0, -1))); b.add('frame', tube([rows[5][0] + Vector((0, 0, -1)), rows[5][7] + Vector((0, -1.0, -2.6)), rows[5][14] + Vector((-.6, .6, 0))], [.8, 1.0, .8], CURL_, 7, 8)); [b.add('frame', tube([rows[5][10] + Vector((0, -.8, -2.4)), rows[5][10] + Vector((.3 + k, -3.6, -3.0)), rows[5][10] + Vector((.2 + 1.6 * k, -6.4, -2.8))], [.5, .34, .5], CURL_, 5, 4)) for k in (-.6, .1, .8)]
CLO = _t('#4c1030', '#c83c60', .42); WLIN = _t('#8c7c80', '#f0e2c8', .42); TY = 10.8; ZF = -7.6 # the table top, and how far it reaches out of the picture
def fall(x, v): # velvet: flat on the table, over its edge, down in folds
    if v < .4: u = v / .4; return Vector((x, TY - .05 * u, 4.4 + (ZF - 4.4) * u))
    u = (v - .4) / .6; dp = 9.0 + 1.7 * math.sin(x * .21 + 1) ; return Vector((x * (1 + .05 * u), TY - .3 - (dp * u), ZF - .5 - (.45 + 1.5 * u) * (.5 + .5 * math.sin(x * .95)) - 1.1 * u))
XS = [-25.5 + 51 * i / 44 for i in range(45)]; VS = [0, .2, .4, .46, .6, .8, 1.0]
b.add('frame', grid([[fall(x, v) for x in XS] for v in VS], CLO, 50, (0, .5, -1))); b.add('frame', grid([[fall(x, v) + Vector((0, 0, .35)) for x in XS] for v in VS[2:]], VELD, 50, (0, 0, 1)))
for i in range(44): p0 = (fall(XS[i], 1) + fall(XS[i + 1], 1)) / 2; b.add('frame', tube([p0 + Vector((0, .4, -.15)), p0 + Vector((0, -1.5, -.3))], [.36, .5], CURL_, 4, 1, 1, V3))
b.add('frame', tube([fall(x, 1) + Vector((0, .3, -.2)) for x in XS[::2]], [.42] * 4, GLDL, 5, 44))
for sg in (1, -1): b.add('frame', grid([[Vector((sg * 25.5, TY, 4.4)), Vector((sg * 25.5, TY, ZF))], [Vector((sg * 25.6, TY - 6, 4.4)), Vector((sg * 25.6, TY - 7, ZF - .5))]], CLO, 50, (sg, 0, 0)))
# a silver dish, big enough to have been meant for him
DSH = rot(-78, 0, 0); SIL = lambda p, n: (lambda k: mix(mix(rgb('#38384c'), rgb('#a8a4b0'), smooth(-.5, .2, k)), rgb('#f4ead8'), smooth(.35, .8, k)))(n[1] * .8 + .4 * math.sin(math.atan2(p[1] - 25, p[0]) * 3 + 1))
b.add('thing', lathe([(.02, 1.4), (9.5, 1.4), (11.2, .5), (14.6, .1), (15.6, -.5), (15.0, .8), (11.0, 1.4), (9.0, 2.2), (.02, 2.2)], SIL, 34, (0, 25.4, 3.4), DSH, 40, lambda a_, h: 1 + (.045 * abs(math.sin(a_ * 9)) if h < 1.0 else 0)), 'c')

# what lay on the table with him
def fruit(c, r, col, sq=1.0, sg='fruit', sub=2, dent=.22): sh = ball((0, 0, 0), 1, col, None, 3 if r > 2.4 else 2); [setattr(v, 'co', B(Vector(c) + Vector((q.x * r, (q.y * sq - dent * math.exp(-((q.x ** 2 + q.z ** 2) * 9)) * (1 if q.y > 0 else 0)) * r, q.z * r)))) for v in sh.bm.verts for q in [Vector(R(v.co))]]; b.add(sg, Shape(sh.bm, col, 80), 'c')
PEA = lambda p, n: mix(mix(rgb('#a83c1c'), rgb('#ffc04c'), .5 + .4 * n[1] - .1 * n[2]), rgb('#d8344c'), .75 * smooth(-.1, .5, noise.noise(Vector(p) * .28))); LEMN = _t('#b87808', '#ffe440', .42); FIG, GRN_, PLU = _t('#2c1440', '#8c5cb4'), _t('#2c5c14', '#a8cc40'), _t('#381c5c', '#a07cdc')
for x, y, z, r, c in ((-12.4, 0, -5.6, 3.7, PEA), (-19.6, 0, -5.0, 3.4, _t('#8c1c18', '#f86c3c')), (-16.0, 4.9, -3.6, 3.3, PEA)): fruit((x, TY + r * .92 + y, z), r, c)
for x, y, z in ((-16.0, 8.6, -3.6), (-19.6, 7.0, -5.0)): b.add('fruit', rod((x, TY + y - .6, z), (x + .5, TY + y + 1.0, z), .22, WODD, 5)); b.add('fruit', acanthus((x + .4, TY + y + .3, z), (1, .3, -.3), (0, 1, 0), 3.4, .9, GRN_, .4))
q_ = random.Random(5) # grapes hang over the edge
for i in range(30): t = i / 30; a_ = i * 2.4; r = 2.7 * (1 - t * .75); b.add('fruit', ball((-22.6 + math.cos(a_) * r * .9, TY + 2.4 - 9.6 * t, ZF - 1.6 + math.sin(a_) * r * .62), 1.12 + .14 * q_.random(), PLU if i % 5 else FIG, None, 1 if i % 2 else 2, 80), 'c')
b.add('fruit', acanthus((-22.4, TY + 3.0, ZF - 1), (-1, -.4, -.4), (0, .4, -1), 6.5, 2.4, GRN_, .5, 6, True))
LM = Vector((13.6, TY + 3.4, -5.4)); b.add('cup', ball(tuple(LM), (4.0, 3.3, 3.3), LEMN, rot(0, 20, 14), 3), 'c'); b.add('cup', ball(tuple(LM + Vector((-3.0, .6, -1.1))), (1.6, 2.6, 2.4), '#fff0b0', rot(0, 20, 14), 2)) # half peeled, and the peel goes on for ever
pc_ = lambda i: (lambda t, r: Vector((14.6 + math.cos(t) * r, TY + 2.2 - .27 * i, ZF - 2.0 - math.sin(t) * r * .8)))(i * .42 - 1.2, 1.5 + 1.3 * min(1, i / 9)); RD = lambda i: (lambda v: Vector((v.x - 14.6, 0, v.z - ZF + 2.0)).normalized())(pc_(i))
for col, sg_ in ((LEMN, 1), (WLIN, -1)): b.add('cup', surf([facing([pc_(j) + Vector((0, y, 0)) + RD(j) * .12 * sg_ for j, y in ((i, h(i)), (i + 1, h(i + 1)), (i + 1, -h(i + 1)), (i, -h(i)))], RD(i) * sg_) for i in range(38) for h in [lambda k: 1.0 * min(1, (k + 2) / 6, (39.5 - k) / 9)]], col, 60))
gc = (21.4, TY, -3.6); b.add('cup', lathe([(.02, 0), (3.1, 0), (3.2, .5), (1.4, 1.2), (.7, 2.4), (1.25, 3.4), (.7, 4.4), (.9, 5.6), (2.5, 7.0), (3.3, 9.4), (3.35, 12.6), (3.65, 13.2), (3.1, 13.2), (2.9, 10.4), (.02, 9.8)], GLD, 16, gc, None, 40), 'c'); [b.add('cup', acanthus((gc[0] + math.cos(t) * 2.4, TY + 6.8, gc[2] + math.sin(t) * 2.4), (math.cos(t) * .3, 1, math.sin(t) * .3), (math.cos(t), -.2, math.sin(t)), 4.4, 1.1, GLDL, .35)) for t in [i / 6 * math.tau for i in range(6)]]
cs = Vector((-20.5, TY, .4)); b.add('thing', lathe([(.02, 0), (2.8, 0), (2.7, .7), (1.0, 1.5), (.7, 4.5), (1.2, 5.4), (.7, 6.3), (.8, 9), (2.3, 10), (2.2, 10.7), (.02, 10.7)], SIL, 12, tuple(cs), None, 35), 'c'); b.add('thing', tube([cs + Vector((0, 10.4, 0)), cs + Vector((0, 15, 0)), cs + Vector((.1, 19.4, 0))], [1.15, 1.1, 1.05], _t('#b89064', '#fff0cc'), 9, 3)); b.add('flame', tube([cs + Vector((0, 19.4, 0)), cs + Vector((-.1, 21.4, 0)), cs + Vector((.3, 24.6, 0))], [.5, 1.2, .05], '#f09020', 7, 6), 'g')

# himself. Chest and belly
SP = Limb([(0, 15.5, 7), (0, 19.0, 2.0), (0, 24.5, -4.0), (0, 30.5, -9.0), (0, 35.5, -12.5)], [6.4, 7.4, 8.0, 7.0, 5.0], (1, 0, 0), 1.0, 18)
b.add('body', tube([tuple(SP.pos(i / 7)) for i in range(8)], [SP.r(i / 7) for i in range(8)], lob, 18, 12, .92, (1, 0, 0), 60), 'c')
for i in range(6): # the plates of the belly
    u = .3 + .115 * i; t, sd, o_ = SP.frame(u); dn = o_ if o_.z < 0 else -o_; c = SP.pos(u); w_ = SP.r(u) * .72; b.add('body', ball(tuple(c + dn * SP.r(u) * .80), (w_, 1.7, 1.5), BEL, turn_to(t, (1, 0, 0)) if False else rot(-42, 0, 0), 2), 'c')
for q in (1, -1):
    for i in range(4): u = .34 + .15 * i; c = SP.pos(u); b.add('body', tube([c + Vector((q * SP.r(u) * .9, 1.0, 2)), c + Vector((q * (SP.r(u) + 1.4), 2.4, 1)), c + Vector((q * (SP.r(u) + 2.3), 4.2, -.4))], [1.1, .8, .05], LOBL, 6, 5), 'c') # spines down the sides
# the collar of a gentleman of his day
RC, RM = Vector((0, 34.0, -11.4)), rot(-46, 0, 0); n_ = 46; PRF = [(4.0, 0), (7.2, .3), (10.6, .8), (11.4, .2), (10.6, -.6), (7.2, -.5), (4.0, -.6)]
def ruff(i, j): r, h = PRF[j]; a_ = i / n_ * math.tau; k = smooth(3.5, 9, r); return RC + RM @ Vector((math.sin(a_) * r * 1.06, h + 1.25 * k * (1 if i % 2 else -1), -math.cos(a_) * r * .92))
b.add('body', surf([facing([ruff(i, j), ruff(i + 1, j), ruff(i + 1, j + 1), ruff(i, j + 1)], RM @ Vector((0, 1 if j < 2 else -1 if j > 3 else 0, 0)) + ((ruff(i, 2) - RC).normalized() * (1 if j in (2, 3) else 0))) for i in range(n_) for j in range(6)], WLIN, 60))
# the head: a mask with a crown of spines, eyes on stalks, moustaches nobody else could carry off
HD = Vector((0, 39.6, -14.6)); hs = blob([ball(tuple(HD), (5.6, 4.6, 5.4), lob, rot(18, 0, 0), 3), ball(tuple(HD + Vector((0, -2.0, -3.4))), (4.4, 3.4, 3.4), lob, None, 3), tube([HD + Vector((0, 2.4, -3.0)), HD + Vector((0, 4.4, -7.4)), HD + Vector((0, 7.4, -10.4))], [2.6, 1.5, .25], lob, 10, 6, 1, (1, 0, 0))], .42, 1500, 3, .5); b.add('head', hs, 'c')
for x, y, z, L in ((2.6, 3.6, -2.2, 4.4), (4.4, 2.8, -.4, 4.0), (5.0, 1.0, 2.0, 3.6), (1.7, 4.4, .6, 4.2), (1.35, 4.6, -6.4, 2.2)):
    for q in (1, -1): p0 = HD + Vector((q * x, y - .6, z)); b.add('head', tube([p0, p0 + Vector((q * L * .22, L * .5, -.5)), p0 + Vector((q * L * .3, L, -1.0))], [L * .2, L * .13, .04], LOBL, 7, 5), 'c')
for q, S_ in ((1, 'R'), (-1, 'L')):
    e = HD + Vector((q * 5.0, 5.0, -7.6)); b.add('eye' + S_, tube([HD + Vector((q * 2.9, 1.6, -3.4)), e + Vector((-q * .3, -.8, .3))], [1.5, 1.35], LOBD, 9, 2, 1, (1, 0, 0)), 'c'); b.add('eye' + S_, ball(tuple(e), 2.6, INKB, None, 3), 'c'); b.add('eye' + S_, ball(tuple(e + Vector((q * .6, 1.0, -2.25))), .62, '#ffffff', None, 1), 'g'); b.add('eye' + S_, ball(tuple(e + Vector((-q * .8, -.7, -2.4))), .3, '#ffd8a0', None, 1), 'g')
    b.add('eye' + S_, blob([ball(tuple(e + Vector((0, 1.35, .35))), (3.0, 1.9, 2.75), lob, rot(-10, 0, q * 14), 3)], .32, 240, 0), 'c') # a heavy lid
    for i, (dx, dy, dz) in enumerate(((1.6, -3.4, -.6), (3.2, -2.4, .4), (.6, -4.6, -.8))): p0 = HD + Vector((q * (.9 + .8 * i), -2.6, -6.0)); b.add('mouth', tube([p0, p0 + Vector((q * dx * .7, dy * .4, -1.6)), p0 + Vector((q * dx, dy, -1.0 + dz)), p0 + Vector((q * dx * .7, dy * 1.4, .4))], [.95, .85, .6, .08], (BEL, LOBL, LOB)[i], 7, 8, .75, V3), 'c')
    # antennae as long as he is
    A0 = HD + Vector((q * 4.2, -.6, -5.0)); AN = Limb([A0, A0 + Vector((q * 6.4, 2.6, -3.6)), A0 + Vector((q * 11, 13, -3)), A0 + Vector((q * 19, 20.6, 0)), A0 + Vector((q * 29, 18.6, 4)), A0 + Vector((q * 35.6, 9, 7)), A0 + Vector((q * 35, -3, 9))], [1.3, .9, .7, .56, .44, .34, .16], V3, 1, 6)
    for sg, u0, u1 in (('ant', 0, .45), ('antB', .43, 1)): b.add(sg + S_, tube([tuple(AN.pos(u0 + (u1 - u0) * i / 7)) for i in range(8)], [AN.r(u0 + (u1 - u0) * i / 7) for i in range(8)], lambda p, n: mix(LOB(p, n), LOBL(p, n), .5 + .5 * math.sin(p[0] * 1.7)), 6, 16, 1, V3), 'c')
    b.segs['antB' + S_]['pivot'] = tuple(AN.pos(.44)); b.segs['ant' + S_]['pivot'] = tuple(A0); b.segs['eye' + S_]['pivot'] = tuple(HD + Vector((q * 2.9, 1.6, -3.4)))
    p0 = HD + Vector((q * 1.0, .2, -7.2)); b.add('head', tube([p0, p0 + Vector((q * 1.0, 1.6, -3.4)), p0 + Vector((q * 3.2, 1.4, -5.6)), p0 + Vector((q * 5.0, -.4, -5.6))], [.6, .5, .34, .05], LOBL, 6, 8), 'c')
    # the arms, and at their ends the argument
    b.add('arm' + S_, tube([(q * 6.0, 27.5, -7), (q * 11.0, 28.4, -11), (q * 16.6, 25.0, -15.4)], [3.0, 3.3, 2.7], lob, 12, 7, 1, V3), 'c'); b.add('arm' + S_, ball((q * 16.9, 24.8, -15.6), 3.1, LOBD, None, 2), 'c'); b.add('arm' + S_, tube([(q * 16.6, 24.8, -15.6), (q * 20.6, 23.4, -17.2), (q * 24.4, 25.4, -17.4)], [2.7, 3.2, 1.6], lob, 12, 6, 1, V3), 'c'); b.add('arm' + S_, ball((q * 24.7, 25.6, -17.5), 3.3, LOBD, None, 2), 'c')
    for x, y, z in ((11.0, 31.2, -11.6), (14.6, 29.6, -13.6), (21.0, 26.4, -18.0)): b.add('arm' + S_, tube([(q * x, y - .6, z), (q * (x + .4), y + 1.4, z - .6), (q * (x + .9), y + 3.0, z - .8)], [1.0, .6, .04], LOBL, 6, 4), 'c')
    big = q > 0; W = 1.16 if big else .96; C0 = Vector((q * 25.0, 26.2, -17.8)); X = lambda x, y, z=0: C0 + Vector((q * x * W, y, z * W))
    pl = blob([ball(tuple(X(3.4, 8.6)), (6.6 * W, 9.0, 3.9 * W), lob, rot(0, 0, -q * 14), 3), ball(tuple(X(.6, 2.2)), (3.4 * W, 3.8, 3.0 * W), lob, None, 2), tube([X(7.0, 12.6), X(9.8, 19.0), X(9.6, 25.0), X(6.8, 30.2)], [4.0 * W, 3.5 * W, 2.4 * W, .3], lob, 12, 8, .72, V3)], .5, 1500, 3, .5); b.add('claw' + S_, pl, 'c')
    dc = blob([tube([X(-.6, 14.4), X(-2.8, 19.4), X(-2.4, 25.0), X(1.6, 30.0)], [2.3 * W, 2.7 * W, 1.9 * W, .3], lob, 12, 8, .76, V3)], .42, 560, 1, .5); b.add('snip' + S_, dc, 'c'); b.segs['snip' + S_]['pivot'] = tuple(X(-.4, 14.6)); b.segs['claw' + S_]['pivot'] = (q * 24.6, 25.6, -17.4)
    for i in range(5): # teeth on both edges, molars on the one side, a saw on the other
        t = i / 4; y = 17.0 + 10.0 * t; r = (1.3 if big else .8) * (1 - .35 * t); xa, xb = lerp_list([5.4, 6.5, 7.2, 7.0], t), lerp_list([.5, -.2, -.6, .4], t); b.add('claw' + S_, ball(tuple(X(xa, y, -.2)), (r, r * .9, r), BEL, None, 2 if big else 1), 'c'); b.add('snip' + S_, ball(tuple(X(xb, y + .8, -.2)), (r * .9, r * .8, r * .9), BEL, None, 1), 'c')
    for i in range(6): a_ = math.radians(-20 + 34 * i); p0 = X(3.4 + 6.4 * math.cos(a_) * (1 if i < 6 else 1), 8.4 + 8.0 * math.sin(a_), -.6); d_ = Vector((q * math.cos(a_), math.sin(a_), -.2)); i < 3 and b.add('claw' + S_, tube([p0 - d_ * .8, p0 + d_ * 1.2, p0 + d_ * 2.4 + Vector((0, .8, 0))], [1.2, .8, .05], LOBL, 6, 4), 'c')
    # six legs that have found the floor
    for i, ((kx, ky, kz), (fx, fz)) in enumerate(zip(((13, 21, -15), (17, 20, -9), (18, 19, -3)), ((17, -23), (27, -15), (32, -4)))):
        h_ = Vector((q * 6.0, 18.5 - i, -5 + 3.2 * i)); k_ = Vector((q * kx, ky, kz)); f_ = Vector((q * fx, 0, fz)); b.add(f'leg{"ABC"[i]}' + S_, tube([h_, h_.lerp(k_, .5) + Vector((0, 1.6, -.4)), k_], [1.7, 1.75, 1.3], lob, 10, 6), 'c'); b.add(f'leg{"ABC"[i]}' + S_, ball(tuple(k_), 1.55, LOBD, None, 2), 'c')
        b.add(f'shin{"ABC"[i]}' + S_, tube([k_, k_.lerp(f_, .42) + Vector((q * 1.6, 1.2, 0)), k_.lerp(f_, .8) + Vector((q * .9, .3, 0)), f_ + Vector((0, .1, 0))], [1.35, 1.25, .8, .16], lambda p, n: mix(lob(p, n), BEL(p, n), smooth(6, 1.5, p[1])), 9, 8), 'c'); b.segs[f'leg{"ABC"[i]}' + S_]['pivot'] = tuple(h_); b.segs[f'shin{"ABC"[i]}' + S_]['pivot'] = tuple(k_)
# and what is still behind the picture
b.add('frame', cut(burst(13, 7.2, 8.8, 4), .3, INKB, None, (0, 17.5, 6.5))[0])
TL = [((0, 17.6, 8), 6.6), ((0, 17.0, 11.2), 6.2), ((0, 15.4, 14.4), 5.7), ((0, 13.0, 17.0), 5.1)]
for i, (c, r) in enumerate(TL): b.add('tail', ball(c, (r, r * .86, 2.9), lob, rot(20 + 14 * i, 0, 0), 3 if i < 2 else 2), 'c'); [b.add('tail', tube([Vector(c) + Vector((q * r * .86, -1.0, 0)), Vector(c) + Vector((q * (r + 1.0), -3.0, .6)), Vector(c) + Vector((q * (r + .6), -4.8, 1.2))], [1.3, .9, .05], LOBL, 6, 4), 'c') for q in (1, -1)]
for i in range(5): a_ = (i - 2) * 38; m = rot(38, 0, 0) @ rot(0, 0, 180 + a_); s_ = blob([ball(tuple(Vector((0, 11.8, 18.6)) + m @ Vector((0, 5.2, 0))), (3.1, 5.6, .8), lob if i % 2 == 0 else LOBL, m, 3)], .36, 320, 1); b.add('fan', s_, 'c')
out['StillAlive'] = b
