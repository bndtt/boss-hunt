"""After Hours, the first three: dots, flat shapes, planes.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_museum1.py [-- look back PointTaken]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from museum_kit import *
from museum_kit import _t, _shape
out = {}
BG = (.10, .20, .42)

# ------------------------------------------------------------------ Point Taken: a pointer made of nothing but points. From close up there is no dog at all
a = Asset('PointTaken').seg('body', (0, 5.6, 0)).seg('head', (0, 7.7, -3.6), 'body').seg('tail', (0, 6.5, 3.5), 'body').seg('dotA', (0, 6.5, 1), 'body').seg('dotB', (0, 6.5, 6), 'tail').seg2('ear', (.85, 9.7, -4.6), 'head')
for F_, z in (('F', -2.3), ('B', 2.7)): a.seg2('leg' + F_, (1.0, 5.3, z)).seg2('shin' + F_, (1.05, 2.8, z + (-.35 if F_ == 'F' else .75)), 'leg' + F_)
GR = '#9c3c5c' # what shows between the dots
def saddle(p, n, q): c = Vector((p.x * .8, p.y - 7.2, (p.z - .6) * .62)); s = .34 * smooth(2.1, 1.5, c.length); return by_light(p, n, q, s - .06)
BO = blob([ball((0, 6.0, -1.7), (1.5, 1.85, 2.3), GR, None, 3), tube([(0, 6.3, -1), (0, 6.35, 1.0), (0, 6.1, 3.0)], [1.4, 1.15, 1.25], GR, 12, 8, 1, V3), ball((.55, 5.7, 2.8), (.85, 1.4, 1.2), GR, None, 2), ball((-.55, 5.7, 2.8), (.85, 1.4, 1.2), GR, None, 2), tube([(0, 6.7, -2.6), (0, 7.8, -3.8), (0, 9.1, -4.7)], [1.35, 1.02, .85], GR, 12, 6, 1, (1, 0, 0))], .22, 900, 3)
a.add('body', BO); adds(a, 'body', dots(BO, (.3, .5), pick=saddle, seed=3, gap=.76, sides=8))
HD = blob([ball((0, 9.5, -5.2), (1.0, 1.0, 1.25), GR, None, 3), tube([(0, 9.35, -5.9), (0, 9.15, -7.2), (0, 9.0, -8.5)], [.86, .68, .58], GR, 12, 6, 1, (1, 0, 0)), ball((0, 8.75, -7.6), (.62, .5, 1.0), GR, None, 2)], .17, 420, 2)
a.add('head', HD); adds(a, 'head', dots(HD, (.2, .34), gap=.76, sides=8, pick=lambda p, n, q: by_light(p, n, q, .26 * smooth(.35, .7, abs(p.x)) * smooth(-7.2, -6.2, p.z) - .08), seed=5, keep=lambda p, n: (p - Vector((math.copysign(.86, p.x), 9.75, -5.95))).length > .52))
a.add('head', ball((0, 9.22, -8.72), (.44, .38, .36), INKB, None, 2), 'c')
for q in (1, -1): e = Vector((q * .84, 9.78, -5.95)); a.add('head', ball(tuple(e), .42, INKB, None, 2), 'c'); a.add('head', ball(tuple(e + Vector((q * .24, .2, -.28))), .13, '#ffffff', None, 1), 'g')
EA = blob([tube([(.8, 9.85, -4.7), (1.35, 9.3, -4.6), (1.55, 8.3, -4.65), (1.45, 7.4, -4.8)], [.5, .62, .7, .34], GR, 8, 6, .42, (1, 0, .1))], .13, 160, 1)
a.add2('ear', EA); [a.add2('ear', x) for x in dots(EA, (.24, .38), gap=.76, sides=8, pick=lambda p, n, q: by_light(p, n, q, .32), seed=6)]
TA = tube([(0, 6.6, 3.3), (0, 7.2, 5.2), (0, 7.5, 7.0)], [.62, .42, .3], GR, 8, 6, 1, (1, 0, 0)); a.add('tail', TA); adds(a, 'tail', dots(TA, (.22, .34), seed=7, gap=.76, sides=8))
for i in range(6): a.add('dotB', dot((.12 * math.sin(i * 2.4), 7.6 + .1 * i, 7.5 + .74 * i), .36 - .035 * i, SUN[(i * 3 + 1) % 9])) # the end of the tail is only a row of them
q_ = random.Random(4)
for i in range(15): t = i / 15 * math.tau + q_.uniform(-.2, .2); z = q_.uniform(-2.6, 3.2); a.add('dotA', dot((math.sin(t) * 2.3, 6.4 + abs(math.cos(t)) * 2.3, z), q_.uniform(.16, .3), SUN[(i * 3) % 10]))
for F_, z in (('F', -2.3), ('B', 2.7)):
    k = z + (-.35 if F_ == 'F' else .75); TH = tube([(.8, 5.9, z), (1.0, 4.4, z - .1), (1.05, 2.7, k)], [.95, .74, .46] if F_ == 'F' else [1.0, .95, .46], GR, 10, 6, 1, V3); SH = blob([tube([(1.05, 2.9, k), (1.05, 1.5, z + (.0 if F_ == 'F' else .45)), (1.05, .45, z)], [.46, .36, .4], GR, 8, 5, 1, V3), ball((1.05, .34, z - .3), (.52, .34, .72), GR, None, 2)], .14, 170, 1)
    for sg, s_ in (('leg' + F_, TH), ('shin' + F_, SH)): a.add2(sg, s_); [a.add2(sg, x) for x in dots(s_, (.26, .42) if sg[0] == 'l' else (.18, .3), gap=.76, sides=8, pick=lambda p, n, q, sg=sg: by_light(p, n, q, .04 if sg[0] == 'l' else -.1), seed=8 + ord(F_), keep=lambda p, n: p.y > .12)]
out['PointTaken'] = a

# ------------------------------------------------------------------ Shortcuttle: a cuttlefish in eleven snips. Somebody was in a hurry
s = Asset('Shortcuttle').seg('body', (0, 8.2, 0)).seg('head', (0, 5.6, -.6), 'body')
COB, MAG, ORA, LEM, TRQ, CRE, GRN = '#2340c4', '#e02c6c', '#ff7c14', '#ffc81c', '#12a09c', '#fff0d4', '#1c8c44'
for i, y in enumerate((6.6, 8.9, 11.2)): s.seg2(f'fin{i}', (2.6 - .25 * i, y, .3), 'body')
s.seg('fin3', (0, 12.6, .3), 'body').seg2('arm', (1.3, 4.6, -.8), 'head').seg2('armB', (.5, 4.3, -1.0), 'head').seg2('ten', (2.0, 5.0, -.4), 'head').seg2('pad', (6.2, 4.4, -.4), 'ten')
C_ = lambda sg, *k, **kw: adds(s, sg, cut(*k, **kw)); C2 = lambda sg, *k, **kw: [s.add2(sg, x) for x in cut(*k, **kw)]
MAN = soft([(0, 14.2), (1.5, 12.9), (2.7, 10.6), (3.1, 8.2), (2.6, 5.9), (1.2, 4.9), (-1.2, 4.9), (-2.6, 5.9), (-3.1, 8.2), (-2.7, 10.6), (-1.5, 12.9)], 4)
C_('body', MAN, .5, COB, None, (0, 0, .5))
C_('body', soft([(0, 13.0), (1.2, 11.2), (1.7, 8.9), (1.1, 6.6), (-.2, 6.2), (-1.4, 7.2), (-1.7, 9.4), (-1.0, 11.6)], 4), .4, TRQ, None, (0, 0, 1.0)) # and one for whoever looks from behind
for i, (y, r) in enumerate(((12.0, 1.05), (10.2, 1.55), (8.3, 1.85))): C_('body', moonc(r, r * .5, 250), .34, (LEM, CRE, LEM)[i], None, (0, y - .5, .06)) # the pattern on its back
for x, y, k in ((-1.95, 7.2, .42), (1.95, 7.4, .36), (-1.6, 11.4, .3), (1.5, 11.6, .34)): C_('body', [(math.cos(t) * k, math.sin(t) * k * 1.4) for t in [i / 10 * math.tau for i in range(10)]], .3, CRE, None, (x, y, .1))
KEEL = soft([(0, 13.4), (2.0, 12.0), (3.4, 9.4), (3.0, 6.8), (1.0, 5.2), (0, 5.6), (-.1, 9), (-.1, 12)], 4); C_('body', KEEL, .4, MAG, rot(0, -90, 0), (0, 0, .7)) # a second sheet, slotted through the first
for i, (y0, k) in enumerate(((6.4, 1.0), (8.7, 1.08), (11.0, .94))): # the hem that carries it: petals all the way round, two deep
    x0 = 2.75 - .24 * i; a_ = (-104, -84, -62)[i]; C2(f'fin{i}', petalc(2.9 * k, 1.3 * k), .3, (ORA, MAG, ORA)[i], rot(0, 0, a_), (x0 - .7, y0, .62)); C2(f'fin{i}', petalc(2.3 * k, 1.0 * k), .3, (MAG, LEM, MAG)[i], rot(0, 0, a_ + 13), (x0 - .5, y0 + 1.1, .86))
C_('fin3', petalc(3.0, 1.0), .3, ORA, None, (0, 13.0, .7)); [C_('fin3', petalc(2.5, .85), .3, LEM, rot(0, 0, z), (x, 12.7, .9)) for z, x in ((-34, .7), (34, -.7))]
HE = soft([(0, 7.0), (2.0, 6.9), (3.1, 6.0), (2.9, 4.6), (1.6, 3.7), (0, 3.5), (-1.6, 3.7), (-2.9, 4.6), (-3.1, 6.0), (-2.0, 6.9)], 4); C_('head', HE, .6, COB, None, (0, 0, -.55)); C_('head', [(x * .82, (y - 5.3) * .72 + 5.1) for x, y in HE], .4, '#4c74f0', None, (0, 0, -.95))
WP = soft([(-.78, .42), (-.5, .5), (-.3, -.1), (-.12, .3), (.12, .3), (.3, -.1), (.5, .5), (.78, .42), (.5, -.5), (.14, -.42), (0, -.05), (-.14, -.42), (-.5, -.5)], 3) # the pupil of a cuttlefish is a W
for q in (1, -1):
    m = rot(0, -q * 14, q * 8); e = Vector((q * 1.62, 5.35, -1.3)); [s.add('head', x) for x in cut([(math.cos(t) * 1.12, math.sin(t) * .98) for t in [i / 18 * math.tau for i in range(18)]], .3, CRE, m, tuple(e))]; [s.add('head', x) for x in cut(WP, .2, INKB, m, tuple(e + Vector((0, -.05, -.24))))]; [s.add('head', x) for x in cut(soft([(-1.25, .1), (-1.1, .9), (0, 1.35), (1.1, .9), (1.25, .1), (0, .5)], 4), .3, MAG, m, tuple(e + Vector((0, .1, -.2))))]
def tentacle(L, w, wave, n=8): R_ = [(w * (1 - .72 * u) + wave * math.sin(u * 5.2), -L * u) for u in [i / n for i in range(n + 1)]]; L_ = [(-w * (1 - .72 * u) + wave * math.sin(u * 5.2), -L * u) for u in [i / n for i in range(n + 1)]]; return soft(R_ + [(wave * math.sin(5.4), -L * 1.06)] + L_[::-1], 1)
for sg, x, L, w, z, c, tz in (('arm', 1.9, 3.9, .62, -.75, ORA, 20), ('arm', 1.15, 4.3, .6, -1.05, MAG, 8), ('armB', .42, 3.9, .56, -.85, LEM, 1)): C2(sg, tentacle(L, w, .28), .3, c, rot(0, 0, tz), (x, 4.5, z))
C2('ten', [(x, y) for x, y in tentacle(6.0, .34, .42)], .3, MAG, rot(0, 0, 82), (1.9, 5.0, -.3)); C2('pad', petalc(3.6, 1.35), .34, LEM, rot(0, 0, -58), (7.3, 4.2, -.5)); C2('pad', pebble(.62, 3), .3, MAG, None, (9.1, 5.35, -.75))
s.segs['padR']['pivot'], s.segs['padL']['pivot'] = (7.4, 4.3, -.4), (-7.4, 4.3, -.4)
out['Shortcuttle'] = s

# ------------------------------------------------------------------ Pollygon: painted from all sides at once, and gone. She took the frame along
g = Asset('Pollygon').seg('body', (0, 12.6, 0)).seg('head', (0, 15.6, -.8), 'body').seg('jaw', (0, 15.9, -2.2), 'head').seg('crest', (0, 17.4, -.6), 'head').seg('tail', (0, 10.8, 1.6), 'body').seg('frame', (0, 9.6, -.4), 'body').seg2('wing', (1.7, 14.2, .5), 'body').seg2('tip', (5.6, 16.2, .5), 'wing')
RED, YEL, BLU, TEA, OCH, GRY = [('#8c1420', '#f04838'), ('#b0202c', '#ff7450'), ('#701838', '#cc3450')], [('#c07010', '#ffd83c'), ('#d88c14', '#ffec84')], [('#142c7c', '#3c78e0'), ('#1c4ca0', '#64b0f4'), ('#2c2468', '#5c58c8')], [('#0c5c5c', '#34b8a4'), ('#147870', '#78dcc0')], [('#8c6438', '#e8c890'), ('#a87c50', '#fff0cc')], [('#241c30', '#5c5068'), ('#383048', '#8c809c')]
pt = lambda *P: [Vector(p) for p in P]
g.add('body', hull(pt((1.5, 14.6, -.6), (-1.7, 14.4, -.4), (.2, 15.4, -.9), (0, 13.0, -2.3), (1.9, 12.6, -.9), (-1.8, 12.3, -1.1), (.9, 10.4, -.4), (-1.0, 10.2, -.2), (0, 10.6, 1.5), (1.5, 13.4, 1.5), (-1.5, 13.6, 1.4)), RED, 3))
g.add('body', hull(pt((-.2, 13.6, -2.5), (1.3, 12.6, -1.9), (.3, 10.9, -1.7), (-1.0, 11.8, -2.1), (.1, 12.4, -1.0)), YEL, 1)); g.add('body', hull(pt((-1.5, 14.6, -1.2), (-.5, 13.7, -2.2), (-1.9, 12.8, -1.4), (-1.4, 13.6, -.2)), TEA, 2))
H = lambda sg, P, c, sd=0: g.add(sg, hull(pt(*P), c, sd))
H('head', ((-1.5, 17.0, -.9), (.6, 18.0, -.6), (1.6, 17.0, -.4), (1.5, 15.4, -.6), (-1.1, 15.0, -.8), (-.6, 16.4, -2.5), (.9, 16.6, -2.3), (.2, 15.2, -2.1), (0, 16.4, .9)), RED, 5)
H('head', ((-1.7, 17.0, -1.3), (-.2, 17.3, -2.4), (-.4, 15.5, -2.3), (-1.6, 15.5, -1.4), (-1.0, 16.4, -.6)), OCH, 2); H('head', ((1.9, 16.8, -.9), (.8, 17.2, -2.2), (.7, 15.7, -2.2), (1.8, 15.6, -1.0), (1.0, 16.4, -.4)), OCH, 4) # bare cheeks, one of them moved up a little
H('head', ((-.6, 16.9, -2.2), (.6, 17.0, -2.2), (.75, 16.0, -2.1), (-.7, 15.9, -2.1), (-.1, 16.8, -3.9), (.25, 15.6, -4.3), (.1, 14.7, -4.0), (.35, 15.8, -3.0)), GRY, 1); H('head', ((-.62, 16.9, -2.2), (-.1, 16.85, -3.95), (.2, 15.7, -4.3), (-.72, 16.1, -2.4), (-.75, 16.5, -3.0)), OCH, 7)
H('jaw', ((-.5, 15.8, -2.0), (.5, 15.8, -2.0), (.3, 15.2, -3.2), (-.25, 15.2, -3.2), (0, 14.8, -2.3)), GRY, 3)
def peye(c, r, m, sides=6): c = Vector(c); g.add('head', cut([(math.cos(t) * r, math.sin(t) * r) for t in [i / sides * math.tau + .3 for i in range(sides)]], .24, PAPW, m, tuple(c))[0]); [g.add('head', x) for x in cut([(math.cos(t) * r, math.sin(t) * r) for t in [i / sides * math.tau + .3 for i in range(sides)]], .24, PAPW, m, tuple(c))[1:]]; [g.add('head', x) for x in cut([(math.cos(t) * r * .52 + r * .12, math.sin(t) * r * .52) for t in [i / 5 * math.tau for i in range(5)]], .3, INKB, m, tuple(c))]
peye((-1.25, 16.75, -1.95), .56, rot(0, 38, 0)); peye((-1.62, 15.95, -1.6), .4, rot(0, 50, 20)); peye((1.42, 16.4, -1.7), .52, rot(0, -48, 0), 5) # two on the one side and one on the other, so that she always sees you
for i, (x, y, tz) in enumerate(((-.9, 20.0, 1.0), (-.1, 21.0, .2), (.8, 20.4, 1.3), (.2, 19.6, 2.4))): g.add('crest', blade((x * .4, 17.3, -.5 + .3 * i), (x, y, tz), .46, .24, (YEL, RED, YEL, TEA)[i], V3, i, .05, .5, .5))
# wings: an arm and nine feathers, held high like an open book
AP = [Vector(v) for v in ((1.4, 14.0, .5), (3.6, 15.6, .6), (5.8, 16.6, .5), (8.0, 18.4, .3))]
g.add2('wing', hull([AP[0] + Vector((0, .9, 0)), AP[0] - Vector((0, 1.1, 0)), AP[1] + Vector((0, .8, -.3)), AP[1] - Vector((0, .7, .2)), AP[2] + Vector((0, .5, 0)), AP[2] - Vector((0, .5, 0)), AP[1] + Vector((0, 0, .5)), AP[1] + Vector((0, 0, -.7))], RED, 11)); g.add2('tip', hull([AP[2] + Vector((-.3, .55, 0)), AP[2] - Vector((.3, .5, 0)), AP[3] + Vector((0, .3, 0)), AP[2] + Vector((.6, 0, .4)), AP[2] + Vector((.8, .4, -.5))], RED, 12))
WL = lambda u: AP[0].lerp(AP[1], u * 3) if u < 1 / 3 else AP[1].lerp(AP[2], u * 3 - 1) if u < 2 / 3 else AP[2].lerp(AP[3], u * 3 - 2)
for i in range(10):
    u = (i + .5) / 10; p = WL(u); an = math.radians(-100 + 112 * u ** 1.25); L = 4.6 + 2.0 * math.sin(math.pi * u * .8) ; d = Vector((math.cos(an), math.sin(an), .12)); sg = 'wing' if u < .62 else 'tip'; c = (YEL, TEA, BLU)[0 if u < .3 else 1 if u < .5 else 2]
    g.add2(sg, blade(p + Vector((0, 0, .16 * (i % 2) + .1)), p + d * L, .86, .2, BLU if i % 2 and u > .3 else c, V3, 20 + i, .3, .5, .6)); g.add2(sg, blade(p + Vector((0, 0, -.35)), p + d * L * .56, .82, .2, (RED, YEL)[i % 2], V3, 40 + i, .3, .5, .6)); g.add2(sg, blade(p + Vector((0, 0, .5)), p + d * L * .6 + Vector((0, 0, .5)), .82, .2, (RED, RED, YEL)[i % 3], V3, 60 + i, .3, .5, .6))
for i, x in enumerate((-1.1, -.4, .35, 1.05)): g.add('tail', blade((x * .5, 11.4, 1.2), (x * 1.9, 5.2 - (1.4 if i in (1, 2) else 0), 6.4 + (1.2 if i in (1, 2) else 0)), .62, .26, (BLU, RED, TEA, YEL)[i], (0, 1, .6), 80 + i, .2, .5, .6))
for q in (1, -1):
    H('body', ((q * .5, 11.0, -.6), (q * 1.3, 11.0, -.2), (q * 1.2, 9.7, -.5), (q * .7, 9.7, -.6), (q * .9, 10.6, .5)), OCH, 5); [H('body', ((q * .95 + x, 9.9, -.5), (q * .95 + x + .2, 9.9, -.5), (q * .95 + x * 1.5, 9.35, -1.15), (q * .95 + x * 1.5, 8.75, -.95), (q * .95 + x, 9.6, 0)), GRY, 6) for x in (-.34, 0, .34)]
# the frame, and what is left of the picture: leaves, sky, and a place where nobody sits any more
FW, FH, FC_ = 6.2, 6.6, Vector((0, 5.0, .1)); adds(g, 'frame', gilded(FW, FH, 1.15, tuple(FC_), None, 1.1, True, True), 'm'); g.add('frame', box(tuple(FC_ + Vector((0, 0, .12))), (FW + .2, FH + .2, .16), CANVD))
q_ = random.Random(3); PI = lambda P, c, sd, z=-.02: g.add('frame', hull([FC_ + Vector((x, y, z)) for x, y in P] + [FC_ + Vector((sum(x for x, _ in P) / len(P), sum(y for _, y in P) / len(P), z - .22))], c, sd))
SKYP = [('#5878a8', '#b8d0e0'), ('#7c88b0', '#e0dcd8')]; LEAP = [('#1c5c44', '#5cb878'), ('#2c7c58', '#a0d47c'), ('#14444c', '#3c9488')]
for i, (P, c) in enumerate((([(-3.1, 3.3), (-.4, 3.3), (-1.4, 1.0), (-3.1, .6)], SKYP), ([(-.4, 3.3), (3.1, 3.3), (3.1, 1.4), (1.2, .8), (-1.4, 1.0)], SKYP), ([(3.1, 1.4), (3.1, -1.6), (1.4, -.6), (1.2, .8)], OCH), ([(-3.1, .6), (-1.4, 1.0), (-1.2, -1.2), (-3.1, -1.4)], OCH), ([(-3.1, -1.4), (-1.2, -1.2), (-.6, -3.3), (-3.1, -3.3)], LEAP), ([(-1.2, -1.2), (1.4, -.6), (1.6, -3.3), (-.6, -3.3)], TEA), ([(1.4, -.6), (3.1, -1.6), (3.1, -3.3), (1.6, -3.3)], LEAP), ([(-2.9, -2.8), (-1.6, .2), (-2.4, .5), (-3.0, -.6)], LEAP), ([(2.9, -2.9), (2.9, .6), (2.0, -.4)], LEAP), ([(-3.0, 3.1), (-1.8, 3.2), (-2.6, 1.6)], LEAP))): PI(P, c, i + 90, -.02 - .03 * i)
GONE = [(-.5, 2.6), (.5, 2.5), (1.0, 1.7), (1.5, 1.2), (.95, 1.0), (1.3, .1), (1.0, -1.0), (.4, -1.5), (.9, -2.9), (.1, -2.9), (-.4, -1.6), (-1.1, -.9), (-1.3, .3), (-.9, 1.5)]; g.add('frame', cut(GONE, .1, '#fff6e0', None, tuple(FC_ + Vector((0, 0, -.62))))[0])
out['Pollygon'] = g
finish(out, dict(PointTaken=12, Shortcuttle=16, Pollygon=22), sys.argv, BG)
