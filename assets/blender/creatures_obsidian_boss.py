# Worldbearer, the boss of the Obsidian Temple; read by creatures_obsidian2.py. The city was built on an island. The island had only been asleep.
# From straight ahead: a jaw as wide as a street, two burning eyes, and above them a step pyramid like a crown.
b = Asset('Worldbearer').seg('body', (0, 16, 18)).seg('head', (0, 15, 2), 'body').seg('jaw', (0, 8.4, -1), 'head').seg2('lid', (10.5, 28.0, -14.0), 'head').seg('temple', (0, 28, 18), 'body').seg('treeR', (18, 30, 14), 'body').seg('treeL', (-18, 30, 12), 'body').seg2('legF', (19, 17, 5)).seg2('legB', (17, 14, 36)).seg('tailA', (5, 13, 44), 'body').seg('tailB', (31, 10.6, 46.4), 'tailA').seg('pool', (0, 0, 8))
HID, HIDD, HIDL = _t('#2c2024', '#86705c'), _t('#1a1418', '#54443c'), _t('#4c3c38', '#b49c7c'); BEL, BELD = _t('#7c6c58', '#d4c09c'), _t('#544840', '#a08c70'); MAW, MAWD = _t('#5c1828', '#b84448'), _t('#2c0c1c', '#6c2030')
def scuted(L, u0, u1, n, m, seed, lo=0, hi=360): return mosaic([[ring_at(L, u0 + (u1 - u0) * i / (n + 2), math.radians(lo + (hi - lo) * j / 16), 1.02) for j in range(17)] for i in range(n + 3)], L.pos((u0 + u1) / 2), n, m, (HID, HIDL, HID, HIDD), HIDD, .05, .34, seed) # square plates in rows, as on a crocodile's back
# ---- the skull, broad and flat like a river boat
UJ = [[(0, 12.4, -35.4), (2.4, 12.6, -35.3), (4.9, 11.6, -34.9), (5.6, 9.9, -34.6), (4.4, 9.2, -34.4), (0, 9.4, -34.4)], [(0, 14.7, -32.6), (3.3, 15.3, -32.4), (7.4, 12.8, -32.0), (8.5, 9.5, -31.6), (6.9, 8.7, -31.6), (0, 9.6, -31.6)], [(0, 13.6, -27.6), (3.0, 14.2, -27.6), (7.0, 12.6, -27.2), (8.0, 10.2, -27.0), (6.8, 9.5, -27.0), (0, 10.2, -27.0)], [(0, 14.8, -21.4), (3.6, 15.6, -21.4), (8.8, 13.4, -21.2), (10.9, 9.4, -21.0), (9.0, 8.5, -21.0), (0, 10.4, -21.0)], [(0, 17.2, -16.0), (4.4, 18.6, -16.0), (10.6, 15.4, -16.0), (12.9, 10.4, -16.0), (10.8, 9.2, -16.0), (0, 10.6, -16.0)], [(0, 20.0, -11.0), (4.6, 21.0, -11.0), (12.2, 18.4, -11.0), (14.9, 11.0, -11.0), (12.4, 9.4, -11.0), (0, 10.6, -11.0)], [(0, 22.4, -5.0), (6.0, 23.4, -5.0), (13.8, 20.0, -5.0), (16.4, 12.4, -5.0), (13.4, 10.0, -5.0), (0, 10.4, -5.0)], [(0, 23.4, 3.0), (6.6, 24.2, 3.0), (14.2, 20.0, 3.0), (16.0, 12.0, 3.0), (12.6, 8.4, 3.0), (0, 8.0, 3.0)]]
SKU = carved(UJ, [HID, HIDD, HIDL, MAW], lambda i, j: 3 if j == 4 else 2 if j == 3 else 1 if j == 0 else 0, 26); b.add('head', SKU)
LJ = [[(0, 3.6, -34.6), (4.0, 3.9, -34.3), (5.0, 2.6, -34.4), (3.6, 1.0, -34.0), (0, .7, -34.0)], [(0, 2.8, -28.0), (6.6, 3.9, -27.8), (7.8, 2.4, -27.6), (5.6, .5, -27.6), (0, .2, -27.6)], [(0, 3.0, -19.0), (9.4, 4.8, -19.0), (11.0, 3.0, -19.0), (8.2, .4, -19.0), (0, .1, -19.0)], [(0, 4.4, -10.0), (12.2, 7.0, -10.0), (14.2, 4.6, -10.0), (10.6, .9, -10.0), (0, .3, -10.0)], [(0, 6.0, -1.0), (13.4, 10.0, -1.0), (15.4, 7.6, -1.0), (12.0, 1.8, -1.0), (0, .8, -1.0)]]
JAW = carved(LJ, [HID, HIDL, BEL, MAW], lambda i, j: 3 if j == 0 else 1 if j == 1 else 0 if j == 2 else 2, 26); b.add('jaw', JAW)
b.add('head', _shape([facing([Vector(v_) for v_ in ((-13, 4, -2.4), (13, 4, -2.4), (13.4, 11, -2.4), (-13.4, 11, -2.4))], (0, 0, -1))], MAWD))
b.add('jaw', tube([(0, 4.4, -4), (0, 5.6, -12), (0, 5.2, -20), (0, 4.6, -26)], [5.0, 5.2, 4.2, 1.2], MAW, 9, 8, .34, (0, 1, 0)))
b.add('head', blaze((0, 5.2, -4.4), 6.4, 5.4, 11, (FIR, FIRL, FIRD), (0, 0, -.4), 8), 'g')
SKC, IN_ = (HID, HIDL, HID, HIDD), (0, 8, -8)
for sg, R_, rs, js, nu, nv, sd in (('head', UJ, range(0, 8), (1, 2), 15, 3, 4), ('head', UJ, range(0, 8), (2, 3), 15, 3, 5), ('jaw', LJ, range(0, 5), (1, 2), 13, 1, 6), ('jaw', LJ, range(0, 5), (2, 3), 13, 2, 7)):
    for s_ in mosaic([[R_[i][j] for j in js] for i in rs], IN_ if sg == 'head' else (0, 3, -8), nu, nv, SKC, HIDD, .05, .34, sd): b.add(sg, s_); b.add(sg, mirror(s_))
for s_ in mosaic([[UJ[i][j] for j in (0, 1, 2)] for i in (0, 1)], IN_, 3, 3, SKC, HIDD, .05, .3, 8) + mosaic([[(0, 9.8, -35.0), (3.4, 9.7, -35.1), (5.2, 9.8, -34.8)], [(0, 12.4, -35.4), (2.4, 12.6, -35.3), (4.9, 11.6, -34.9)]], IN_, 2, 3, SKC, HIDD, .05, .3, 9): b.add('head', s_); b.add('head', mirror(s_))
# teeth: black glass, hammered to an edge, in two rows that never quite meet
CH = lambda P, u: catmull(P, 40)[int(u * 40)]
UL, LL_ = [(1.2, 9.4, -34.6), (4.8, 9.2, -34.0), (7.2, 9.0, -31.4), (7.2, 9.9, -27.0), (9.6, 8.9, -21.0), (11.6, 9.8, -16.0), (13.2, 10.0, -11.0)], [(1.4, 3.9, -34.0), (4.3, 3.9, -33.6), (7.0, 3.6, -27.8), (10.0, 4.4, -19.0), (12.8, 6.6, -10.0)]
def tooth(sg, P, u, L, w, i, up):
    p = CH(P, u); f = (p.x * .06, 0, -1) if u < .3 else (.8, 0, -.7)
    for t in flint([p - up * .9, p + up * L * .5 + Vector((.18, 0, -.25)), p + up * L + Vector((0, 0, .4))], [w, w * .88, .04], f, w * .6, 3, i, (OBS, GEDGE), .1, .30): b.add(sg, t, 'c'); b.add(sg, mirror(t), 'c')
for i, (u, L, w) in enumerate(((.02, 3.0, .9), (.22, 6.6, 1.55), (.36, 3.6, 1.1), (.52, 4.4, 1.2), (.65, 6.8, 1.6), (.79, 4.4, 1.2), (.93, 3.0, 1.0))): tooth('head', UL, u, L, w, i, -UP)
for i, (u, L, w) in enumerate(((.12, 5.6, 1.35), (.32, 3.4, 1.05), (.47, 5.2, 1.3), (.62, 3.6, 1.1), (.77, 4.6, 1.2), (.91, 3.0, 1.0))): tooth('jaw', LL_, u, L, w, i + 20, UP)
# nostrils in gold, a road of jade from them up between the eyes
for q_ in (1, -1): b.add('head', ring(1.25, .42, GOLDL, (q_ * 3.0, 14.9, -33.6), rot(-38, 0, q_ * -14), 12, 5)); b.add('head', ball((q_ * 3.0, 14.8, -33.5), (1.1, .5, 1.1), INK, rot(-38, 0, q_ * -14), 1))
RD = [[(q_ * w * 1.0, y + .55 - abs(q_) * .3, z) for q_ in (-1, -.5, 0, .5, 1)] for w, y, z in ((1.0, 14.6, -31.4), (1.5, 13.9, -27.6), (2.0, 15.1, -21.4), (2.8, 17.6, -16.0), (3.4, 20.4, -11.0), (4.6, 23.0, -5.0), (5.0, 24.0, 1.0))]; [b.add('head', s_) for s_ in mosaic(RD, (0, -20, -14), 24, 5, TILES, GOLDD, .07, .16, 3)]
for q_ in (1, -1): b.add('head', tube([(q_ * w * 1.14, y + .5, z) for w, y, z in ((1.0, 14.5, -31.6), (1.5, 13.9, -27.6), (2.0, 15.1, -21.4), (2.8, 17.7, -16.0), (3.4, 20.5, -11.0), (4.6, 23.1, -5.0))], [.36, .36, .4, .46, .5, .5], GOLD, 5, 12))
# ---- the eyes: turrets of old hide with a gold rim, and in them the light by which he watched the city being built
EY, EYL = '#d86008', '#fcb020'; EC = Vector((9.0, 21.2, -11.4)); EM = rot(-2, -17, 0)
two(b, 'head', blob([ball((9.4, 19.6, -7.4), (5.0, 5.6, 5.4), HID), ball((8.8, 19.0, -11.0), (4.6, 4.0, 3.0), HID), ball((9.6, 22.4, -6.4), (4.4, 3.6, 5.0), HIDL)], .5, 220, 3))
two(b, 'head', ball(tuple(EC), 3.35, INK, None, 2)); W_ = lambda x, y, z=0.0: tuple(EC + EM @ Vector((x, y, z)))
def oval(w, h, z, k=12): return [W_(math.cos(i / k * math.tau) * w, math.sin(i / k * math.tau) * h, z) for i in range(k)]
def dome(w, h, z, up_, c, mt): O = [Vector(p) for p in oval(w, h, z)]; t = Vector(W_(0, 0, z - up_)); two(b, 'head', [_shape([facing([O[i], O[(i + 1) % 12], t], EM @ Vector((0, 0, -1))) for i in range(12)], c)], mt=mt)
dome(3.0, 2.7, -2.35, 1.6, EY, 'g'); dome(1.75, 2.1, -3.35, .8, EYL, 'g'); two(b, 'head', plate([(-.36, -2.4), (.36, -2.4), (.62, 0), (.36, 2.4), (-.36, 2.4), (-.62, 0)], .4, INK, EM, W_(0, 0, -4.2)))
two(b, 'head', ring(3.3, .55, GOLDL, W_(0, 0, -1.7), EM @ rot(90, 0, 0), 16, 5))
LDM = EM @ rot(0, 0, 15); LP = lambda t, a, k_: EC + LDM @ Vector((math.sin(t) * math.cos(a), math.cos(t), math.sin(t) * math.sin(a))) * 3.5 * k_ # the lid slants down towards the nose
LF_ = [[LP(math.radians(6 + 64 * i / 4), math.radians(180 + 180 * j / 8), 1.24) for j in range(9)] for i in range(5)]; two(b, 'lid', armor(LF_, tuple(EC), HID, GOLD, .4, 3, 8, .5, HIDD))
for i, (x, y, z, L) in enumerate(((3.9, 24.0, -13.2, 3.4), (6.2, 25.8, -12.6, 4.8), (9.0, 26.8, -11.6, 6.2), (11.9, 26.4, -9.6, 5.4), (14.0, 24.4, -7.0, 4.4))): two(b, 'lid', flint([(x, y - 1.3, z + .8), (x + .3 + .10 * i, y + L * .5, z + .7), (x + .5 + .5 * i, y + L, z + 2.6)], [1.2, 1.25, .05], (-.2, 0, -1), .7, 4, i + 3, (OBSL, GEDGE)), mt='c')
two(b, 'lid', armor([[(2.8, 23.2, -14.2), (5.6, 25.0, -14.2), (9.2, 26.0, -13.2), (12.8, 25.4, -10.8), (15.2, 23.0, -7.4)], [(3.0, 21.7, -15.0), (5.8, 23.2, -15.4), (9.4, 24.0, -14.6), (13.2, 23.4, -11.8), (16.0, 21.4, -8.0)]], (9, 19, -6), GOLD, GOLDL, .6, 1, 8, .36, GOLDD))
# gold plates down the cheeks, held by jade
for i, (y, z, x) in enumerate(((15.6, -13.0, 13.2), (14.8, -8.4, 15.2), (15.2, -3.4, 16.2))): two(b, 'head', disc((x, y, z), (1, .22, -.30), 1.9 - .15 * i, (GOLD, JADE, GOLDL), .6, 12))
# ---- the body: a hill
BDY = blob([ball((0, 17, 16), (19.5, 12.5, 21), HID), ball((0, 16, 35), (16, 11, 14), HID), ball((14, 18, 6), (10.5, 9.5, 11), HID), ball((-14, 18, 6), (10.5, 9.5, 11), HID), ball((0, 14, 2), (15.5, 9.5, 9), HID)], 1.5, 540, 4); b.add('body', BDY)
b.add('body', pads(BDY, 90, 3.6, 2.5, HIDL, 4, lambda p, n: n.y < .75 and p.y > 7 and abs(p.x) > 9, 5, .2))
for q_ in (1, -1):
    for i in range(6): a = math.radians(-22 + 25 * i); one(b, 'body', flint([(q_ * (19.4 + 3.6 * math.cos(a) * .5), 19.4 + 2 * math.sin(a), 2 + 6.6 * i), (q_ * 25.0, 24.5 + math.sin(a), 3 + 6.6 * i), (q_ * 28.4, 29.5 - .6 * i, 6 + 6.6 * i)], [2.0, 2.3, .06], (0, .3, -1), .9, 4, i + 7, (OBS, GEDGE)), mt='c')
# ---- the island on it: earth, moss, the pyramid
b.add('temple', lathe([(.02, 27), (17, 26.4), (22.5, 24.6), (25.0, 26.6), (23.5, 28.4), (.02, 28.6)], _t('#2c4024', '#6c9444'), 14, (0, 0, 18), Matrix.Diagonal((1, 1, .92)), 30, lambda a, h: 1 + .06 * math.sin(a * 5) + .04 * math.sin(a * 9 + 1)))
TW = ((43, 38, 5.8), (34, 30, 5.6), (25.6, 23, 5.2), (17.8, 16.6, 4.8)); y = 28.0; TC = 18.0; FR = []
for i, (w, d_, h) in enumerate(TW):
    for s_ in tier((0, y, TC), w, d_, h, OBS, GOLD, JADE if i % 2 == 0 else TILES[1], .88, .17): b.add('temple', s_, 'm')
    zf = TC - d_ / 2 * .88 * .965; FR.append((y, TC - d_ / 2, w)); PN = max(2, int(w / 7))
    for q_ in (1, -1):
        for k_ in range(PN - 1): x_ = 5.8 + (w * .425 - 6.2) * (k_ + .5) / max(1, PN - 1); one(b, 'temple', gem((q_ * x_, y + h * .68, zf - .1), (0, 0, -1), h * .17, FIR if i % 2 else JADEL))
        one(b, 'temple', bowl((q_ * (w * .44 - 1.2), y + h, TC - d_ / 2 * .9 + 1.7), 1.75 - .12 * i, None, GOLD, GOLDD, True, i * 2 + (q_ > 0)))
    y += h
one(b, 'temple', stairs(28.0, -4.4, y, TC - 16.6 / 2 + .6, 7.4, 20, STONEL, STONED, GOLD, 1.3, 0, 1.0)); one(b, 'temple', *[bowl((q_ * 5.6, 28.2, -4.4), 1.9, None, GOLDL, GOLDD, True, 30 + q_) for q_ in (1, -1)])
# the house on top: a door full of light, and a comb of gold steps over it
one(b, 'temple', tier((0, y, TC + .8), 13.4, 11, 7.0, STONE, GOLD, OBS, .94, .2)); zd = TC + .8 - 11 / 2; b.add('temple', box((0, y + 2.7, zd + .1), (4.6, 5.4, 1.2), INK)); b.add('temple', plate([(-1.8, 0), (1.8, 0), (1.8, 3.6), (1.1, 3.6), (1.1, 4.8), (-1.1, 4.8), (-1.1, 3.6), (-1.8, 3.6)], .4, '#d8740c', None, (0, y + .1, zd - .62)), 'g'); one(b, 'temple', *[box((q_ * 3.2, y + 2.8, zd - .3), (1.1, 5.6, 1.3), GOLDL, None, .15) for q_ in (1, -1)], box((0, y + 5.7, zd - .3), (8.2, 1.1, 1.5), GOLD, None, .15))
for x_, h_ in ((-4.8, 2.4), (-2.6, 4.6), (0, 7.0), (2.6, 4.6), (4.8, 2.4)): one(b, 'temple', box((x_, y + 7 + h_ / 2, TC + .6), (2.3, h_, 1.6), OBS, None, .15), box((x_, y + 7 + h_ + .3, TC + .6), (2.8, .7, 2.1), GOLDL, None, .12)); h_ > 3 and one(b, 'temple', disc((x_, y + 7 + h_ * .55, TC - .25), (0, 0, -1), .85 if x_ else 1.25, (GOLDL, JADEL, GOLDL), .3, 8))
# water he brought up with him, still running down
JW, JWL = _t('#148c70', '#4cd0a8'), _t('#5cc8a4', '#b8f4dc')
for q_ in (1, -1):
    b.add('temple', _shape([facing([Vector(v_) for v_ in ((q_ * 9, 39.5, 2.0), (q_ * 13.4, 39.5, 2.0), (q_ * 13.4, 39.5, 5.0), (q_ * 9, 39.5, 5.0))], UP)], JW))
    for x_, y0, z0, y1, z1, w_, sd in ((11.2, 39.5, 1.8, 33.6, .4, 3.6, 1), (12.6, 33.8, -1.4, 28.2, -3.0, 4.6, 2), (17.6, 28.4, -3.6, 10.0, -7.0, 4.8, 3)): [b.add('temple' if y0 > 30 else 'body', s_) for s_ in cascade([(q_ * x_, y0, z0), (q_ * x_, y0 - (y0 - y1) * .25, z0 - 1.2), (q_ * (x_ + .4), y0 - (y0 - y1) * .65, z0 - 1.9), (q_ * (x_ + .4), y1, z1 - .4)], [w_ * .8, w_, w_ * 1.1, w_ * 1.3], (JW, JWL), 5, sd, bands=6, foam=y1 > 20)]
# ---- what grows there
rn = random.Random(12); WOOD, ORCH = Green('#103c20', '#4ca03c', (('#144824', '#54a840'), ('#2c7430', '#8cd058'), ('#0c3018', '#2c7c34')), .5), Green('#a02878', '#f890cc', (('#ac3084', '#ff9cd4'), ('#c45098', '#ffc4e4'), ('#80205c', '#d860a8')), .4)
from eden_kit import crown
def tree_(sg, foot, top, r_, seed, green=WOOD, n=34):
    foot, top = Vector(foot), Vector(top); mid = foot.lerp(top, .5) + Vector((rn.uniform(-1.2, 1.2), 0, rn.uniform(-1, 1))); b.add(sg, gnarl([foot - UP, mid, top], [1.5, .85, .6], BRKL, 7, 7, .14, 2)); [b.add(sg, tube([foot + UP * 2, foot + Vector((math.cos(a) * 1.9, .3, math.sin(a) * 1.9)), foot + Vector((math.cos(a) * 3.2, -.8, math.sin(a) * 3.2))], [.5, .5, .2], BRKL, 5, 3)) for a in (.4, 2.4, 4.6)]
    for dx, dy, dz, k_ in ((0, 0, 0, 1.0), (.85, -.25, .3, .72), (-.8, -.35, -.2, .76), (.1, -.1, .9, .6)): [b.add(sg, s_) for s_ in crown(tuple(top + Vector((dx, dy, dz)) * r_), (r_ * k_, r_ * k_ * .62, r_ * k_), green, seed + int(k_ * 10), int(n * k_), 1.5, .3, 2 if k_ == 1.0 else 1)]
tree_('treeR', (22.5, 28.0, 5), (26, 43.5, 4), 6.0, 1); tree_('treeR', (24.5, 27, 20), (29, 38, 21), 5.0, 4, ORCH); tree_('treeL', (-22.8, 28.0, 3), (-27, 37.5, 1), 5.0, 7, ORCH); tree_('treeL', (-24, 27.4, 14), (-27.5, 47, 13), 6.4, 9)
for i in range(12): a = i / 12 * math.tau; p = Vector((math.cos(a) * 22.6, 27.4, 18 + math.sin(a) * 20.6)); abs(p.x) > 7 and one(b, 'temple', fern(p, (math.cos(a) * .6, 1, math.sin(a) * .6), 4.2, 5, i, (LEAF, LEAFL, LEAFD), 5))
for q_, x_, z_, L_, sd in ((1, 21.5, -.5, 12, 1), (-1, 20.5, -1, 14, 2), (1, 24.6, 9, 10, 3), (-1, 24.4, 8, 11, 4)): one(b, 'temple', vine([(q_ * x_, 28.0, z_), (q_ * (x_ + 1.4), 25.6, z_ - 1.2), (q_ * (x_ + 1.6), 28 - L_, z_ - 1.0)], .2, 9, 2.0, (LEAF, LEAFL, LEAFD), sd))
one(b, 'temple', flies([(rn.uniform(-26, 26), rn.uniform(32, 52), rn.uniform(-6, 10)) for _ in range(16)], .42), mt='g')
# ---- legs like the pillars of a gate
def leg_(sg, P, R_, foot, turn, seed):
    LM = Limb(P, R_, (0, 0, 1), 1, 12); s_ = skin_(LM, 0, 1, 9, HID, 12); b.add2(sg, s_); two(b, sg, scuted(LM, .10, .73, 10, 13, seed), *[flint([LM.pos(u) + o * LM.r(u) * .7, LM.pos(u) + o * (LM.r(u) + 3.0) + UP * 1.0, LM.pos(u) + o * (LM.r(u) + 5.4) + UP * 3.4], [1.7, 1.9, .06], (0, .2, -1), .8, 4, int(u * 50), (OBS, GEDGE)) for u in (.40, .52, .64) for o in (Vector((1, .25, .12)).normalized(),)]); two(b, sg, moss(LM.pos(.34) + UP * LM.r(.34) * .96, (.1, 1, -.1), 4.2, .28, seed, MOSS, 14, 1.5))
    two(b, sg, band(LM, .78, .11, 1.10, GOLD, 14), shingles(LM, .84, .92, 2, 16, 0, 360, TILES, 1.06, seed), band(LM, .945, .045, 1.10, GOLDL, 14), studs(LM, [.78], 9, .7, GOLDL, 1.2))
    F_ = Vector(foot); b.add2(sg, blob([ball(tuple(F_ + UP * 2.6), (5.0, 3.0, 5.4), HID)], .6, 120, 2))
    for i, a in enumerate((-58, -30, -3, 24, 52)):
        D = Vector((math.sin(math.radians(a + turn)), 0, -math.cos(math.radians(a + turn)))); L_ = (4.6, 6.0, 6.6, 6.2, 5.0)[i]; b.add2(sg, tube([F_ + D * 2 + UP * 3.2, F_ + D * L_ * .8 + UP * 2.4, F_ + D * L_ * 1.15 + UP * 1.1], [2.0, 1.6, 1.15], HID if i % 2 else HIDL, 7, 4)); two(b, sg, flint([F_ + D * L_ * 1.02 + UP * 1.5, F_ + D * L_ * 1.34 + UP * 1.7, F_ + D * (L_ * 1.62) + UP * .1], [.95, 1.0, .05], D.cross(UP) , .7, 3, i, (OBS, GEDGE)), mt='c')
leg_('legF', [(15, 17.5, 4), (24, 21.5, 5), (32.0, 18.0, 3.5), (33.5, 9.5, -3.5), (32, 3, -7)], [9.0, 8.6, 6.4, 4.8, 4.4], (32, 0, -8), 12, 11); leg_('legB', [(13, 14, 35), (22, 17.5, 33), (31, 15.5, 36), (32, 8, 42), (31, 3, 40)], [7.6, 6.8, 5.2, 4.2, 3.8], (31, 0, 38), 24, 14)
# ---- the tail: it lies round him and rises again at his side, a saw of black glass
TA = Limb([(0, 14, 40), (9, 11, 49), (22, 8.5, 50.5), (32, 11, 46), (36.5, 21, 37), (35.5, 34, 30), (31, 45, 26)], [9.0, 7.0, 5.6, 4.8, 3.9, 2.8, .4], (0, 1, 0), 1, 12)
for sg, a_, b_ in (('tailA', 0, .56), ('tailB', .5, 1)):
    s_ = skin_(TA, a_, b_, 9, HID, 12); b.add(sg, s_); one(b, sg, scuted(TA, max(a_, .02), min(b_, .93), 9, 11, 21))
    for i in range(6 if a_ == 0 else 7):
        u = (.10 if a_ == 0 else .535) + (.075 if a_ == 0 else .066) * i; t, sd_, o_ = TA.frame(u); r_ = TA.r(u); L_ = 3.2 + 6.4 * math.sin(math.pi * min(1, u * 1.02)) ** .8
        for s1 in (.55, -.55): n_ = (o_ if u < .45 else (o_ * max(0, 1 - (u - .45) * 6) + (TA.pos(u) - Vector((16, 22, 36))).normalized() * min(1, (u - .45) * 6)).normalized()) ; x_ = n_.cross(t).normalized() * s1; D = (n_ + x_ * .5).normalized(); p = TA.pos(u) + D * r_ * .8; one(b, sg, flint([p, p + D * L_ * .5 + t * .6, p + D * L_ + t * 2.6], [1.6, 1.7, .06], n_.cross(t), .7, 4, i + int(s1 * 10), (OBS, GEDGE)), mt='c')
    one(b, sg, *[band(TA, u, .035, 1.08, GOLD, 12) for u in ((.30, .47) if a_ == 0 else (.70, .84))])
# ---- jade water stands where he stands
q = random.Random(9); PL = lambda a, r_, y_: Vector((math.cos(a) * r_ * 1.0 * (1 + .05 * math.sin(a * 3 + 1) + .035 * math.sin(a * 7)), y_, 8 + math.sin(a) * r_ * 1.02)); N_ = 40; RG = ((0, 16, _t('#083c38', '#0f5c50')), (16, 27, _t('#0a5048', '#147460')), (27, 36.5, _t('#0c6454', '#1c8c70')), (36.5, 40, _t('#1c8468', '#3cb48c')), (40, 41.4, _t('#6cc8a4', '#c0f0d8')))
for r0, r1, c in RG: b.add('pool', _shape([facing([PL(i / N_ * math.tau, r_, .32) for i, r_ in ((i, r0), (i + 1, r0), (i + 1, r1), (i, r1)) if r_ > 0 or i == j_] if r0 else [Vector((0, .32, 8)), PL(i / N_ * math.tau, r1, .32), PL((i + 1) / N_ * math.tau, r1, .32)], UP) for i in range(N_) for j_ in (i,)], c), 'c')
for r_, w_ in ((30.5, .5), (22.0, .45)): b.add('pool', _shape([facing([PL(i / N_ * math.tau, r_ - w_, .42), PL((i + 1) / N_ * math.tau, r_ - w_, .42), PL((i + 1) / N_ * math.tau, r_ + w_, .42), PL(i / N_ * math.tau, r_ + w_, .42)], UP) for i in range(N_) if i % 7 not in (2, 5)], _t('#4cb48c', '#98e4c0')))
b.segs['temple']['mats'] = {mt: [moved(x, None, (0, 0, 0), 1.10, (0, 27, 18)) for x in L] for mt, L in b.segs['temple']['mats'].items()}
# the head grew faster than the rest of him; it opens over the water
for sg, dy in (('head', 3.2), ('lidR', 3.2), ('lidL', 3.2), ('jaw', 0)): b.segs[sg]['mats'] = {mt: [moved(x, None, (0, dy, 0), 1.17, (0, 0, 4)) for x in L] for mt, L in b.segs[sg]['mats'].items()}
out['Worldbearer'] = b
