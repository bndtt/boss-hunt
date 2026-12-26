"""The Marble Run's first three.   sh tools/blender.sh creatures_marble1.py [-- look back TeeterOtter]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from marble_kit import *
from marble_kit import _t, _shape
out = {}
BG = (.66, .8, .86)
both = lambda q, v: (q * v[0], v[1], v[2])

# ------------------------------------------------------------------ Teeter Otter: a plank on its head, a marble on the plank, and no hands left
OTT, OTTD, OTTL = grain('#84421c', '#d8904c', .8), grain('#5c2c18', '#a4643c', .8), grain('#c09a68', '#f4dcb0', .8)
o = Asset('TeeterOtter').seg('body', (0, 2.0, .5)).seg('head', (0, 7.2, -.1), 'body').seg('plank', (0, 11.0, -.3), 'head').seg('ball', (0, 12.75, -.3), 'plank').seg('tail', (0, 2.0, 1.7), 'body').seg2('arm', (1.45, 6.2, -.3), 'body').seg2('leg', (1.05, 2.0, .1))
bd = blob([tube([(0, 1.5, .6), (0, 3.4, .5), (0, 5.4, .1), (0, 7.2, -.1)], [1.75, 2.0, 1.65, 1.15], OTT, 14, 10, 1, V3), ball((0, 3.7, -.75), (1.45, 2.3, 1.15), OTTL), ball((0, 6.0, -.75), (.95, 1.3, .75), OTTL)], .16, 1100, 3); o.add('body', bd)
adds(o, 'body', turned([(1.2, -.3), (1.42, -.24), (1.5, 0), (1.42, .24), (1.2, .3)], [(0, SKYB)], 16, (0, 7.05, -.1), rot(-4, 0, 0)))
hd = blob([ball((0, 8.5, -.35), (1.72, 1.42, 1.66), OTT), ball((.52, 8.0, -1.65), (.78, .68, .72), OTTL), ball((-.52, 8.0, -1.65), (.78, .68, .72), OTTL), ball((0, 7.55, -1.35), (.72, .5, .66), OTTL)], .13, 900, 2); o.add('head', hd)
o.add('head', ball((0, 8.55, -2.28), (.46, .32, .3), INKM, None, 2), 'c')
for q, s in ((1, 'R'), (-1, 'L')):
    put(o, 'head', bead(both(q, (.9, 8.95, -1.62)), .3, rot(0, -q * 22, 0))); o.add('head', ball(both(q, (1.55, 9.3, .15)), (.5, .52, .3), OTTD, None, 2)); o.add('head', ball(both(q, (1.55, 9.3, -.1)), (.28, .3, .16), PINKW, None, 1))
    for k in range(3): o.add('head', rod(both(q, (1.0, 8.05 - .2 * k, -1.9)), both(q, (2.5, 8.35 - .42 * k, -2.05)), .035, CREAMW, 3))
    # arms wide: this is not the moment to put them down
    A, E, H = both(q, (1.4, 6.3, -.3)), both(q, (3.0, 5.9, -.7)), both(q, (4.0, 7.1, -.9)); o.add('arm' + s, tube([A, E, H], [.66, .5, .42], OTT, 9, 7, 1, V3)); o.add('arm' + s, peg(both(q, (1.55, 6.35, -.92)), .34, (q * .3, 0, -1), WALNUT, .14))
    o.add('arm' + s, ball(both(q, (4.15, 7.4, -.95)), (.52, .6, .4), OTTD, None, 2))
    for k in (-1, 0, 1): o.add('arm' + s, tube([both(q, (4.15 + .2 * k, 7.6, -1.0)), both(q, (4.25 + .52 * k, 8.3 - .1 * abs(k), -1.05))], [.2, .13], OTTD, 5, 2))
    o.add('leg' + s, tube([both(q, (1.0, 2.2, .1)), both(q, (1.25, 1.2, -.1)), both(q, (1.3, .5, -.3))], [1.0, .74, .5], OTT, 10, 5, 1, V3)); o.add('leg' + s, peg(both(q, (1.5, 1.9, -.75)), .32, (q * .3, 0, -1), WALNUT, .14))
    web = [(-.5, .7), (.5, .7), (1.05, -1.35), (.62, -1.6), (.5, -1.4), (.22, -1.85), (0, -1.6), (-.22, -1.85), (-.5, -1.4), (-.62, -1.6), (-1.05, -1.35)]; o.add('leg' + s, plate([(both(q, (1.35 + x, 0, 0))[0], z) for x, z in web][::q], .42, OTTD, rot(90, 0, 0), (0, .21, -.35)))
o.add('head', tube([(-.42, 7.62, -2.12), (0, 7.42, -2.12), (.42, 7.62, -2.12)], [.05, .1, .05], INKM, 5, 5))
o.add('tail', tube([(0, 2.1, 1.4), (0, 1.0, 3.2), (0, .5, 5.4), (0, .42, 7.8)], [1.15, .95, .6, .12], OTT, 10, 10, .72, (1, 0, 0)))
o.add('tail', tube([(0, .93, 3.95), (0, .78, 4.3)], [.86, .8], SKYB, 10, 1, .8, (1, 0, 0)))
# the plank
adds(o, 'head', turned([(.02, -1.0), (.5, -1.0), (.5, -.94), (1.02, -.94), (1.02, .94), (.5, .94), (.5, 1.0), (.02, 1.0)], [(0, SUNY), (2, LEAFG), (5, SUNY)], 16, (0, 10.02, -.3), rot(90, 0, 0), 30)) # a roller: more fun than a flat hat
PL = [(-7.6, 11.35, -.3), (-3.8, 11.08, -.3), (0, 11.0, -.3), (3.8, 11.08, -.3), (7.6, 11.35, -.3)]; o.add('plank', gutter(PL, 2.1, .62, BEECH, TOM, (0, 1, 0), 12, .32))
for q in (1, -1):
    o.add('plank', peg((q * 7.6, 11.75, -.3), .82, (q, .06, 0), SUNY, .3, 12)); o.add('plank', ball((q * 8.15, 11.8, -.3), .42, SKYB, None, 2))
    for k in (1.6, 3.2, 4.8): o.add('plank', bar((q * k, 11.02 + .012 * k * k * .5, -1.42), (q * k, 11.6 + .012 * k * k * .5, -1.42), .16, SUNY if k != 3.2 else SKYB))
put(o, 'ball', marble((0, 12.52, -.3), 1.3, 'blue', shine=False)); resize(o, list(o.order), .88, (0, 0, 0), (0, 0, 0)); out['TeeterOtter'] = o

# ------------------------------------------------------------------ Newt's Cradle: five marbles on strings, and the newt that keeps them going
NEW, NEWD, NEWB, CREST = _t('#0c5854', '#3cb49c'), _t('#083c44', '#1c7470'), _t('#c43c10', '#ff9440'), _t('#5c3cb0', '#b498f4')
def newtc(p, n): # dark spots all over, a line of white dots along the side: a crested newt in its best clothes
    b = NEW(p, n); k = noise.noise(Vector(p) * 1.05 + Vector((7, 3, 1))); return mix(b, NEWD(p, n), smooth(.12, .2, k))
w = Asset('NewtsCradle').seg('body', (0, 3.0, 0)).seg('head', (0, 3.1, -4.8), 'body').seg('tail', (0, 3.0, 4.2), 'body').seg('tip', (0, 2.8, 8.4), 'tail').seg('frame', (0, 4.6, 0), 'body').seg('swR', (4.2, 12.5, 0), 'frame').seg('swL', (-4.2, 12.5, 0), 'frame').seg('mid', (0, 12.5, 0), 'frame')
for a, z in (('F', -3.6), ('B', 3.6)): w.seg2('leg' + a, (1.6, 2.6, z)).seg2('shin' + a, (3.9, 2.9, z - .3), 'leg' + a)
w.add('body', blob([tube([(0, 3.1, -5.0), (0, 3.0, -2.6), (0, 2.9, .2), (0, 2.9, 2.8), (0, 2.9, 5.2)], [1.35, 1.9, 2.2, 1.95, 1.3], newtc, 14, 12, 1, (1, 0, 0)), ball((0, 2.3, 0), (1.75, 1.55, 4.4), NEWB)], .2, 1000, 2))
hdn = blob([ball((0, 3.5, -6.4), (1.95, 1.15, 1.7), newtc), ball((0, 3.2, -7.9), (1.66, .92, 1.5), newtc), ball((0, 2.7, -7.5), (1.62, .78, 2.0), NEWB), ball((0, 2.5, -5.4), (1.4, .9, 1.4), NEWB), tube([(0, 3.1, -3.8), (0, 3.2, -5.8)], [1.55, 1.5], newtc, 12, 2)], .17, 950, 2); w.add('head', hdn)
w.add('head', tube([(-1.9, 3.2, -6.9), (-1.42, 2.98, -8.6), (0, 2.94, -9.4), (1.42, 2.98, -8.6), (1.9, 3.2, -6.9)], [.05, .1, .1, .1, .05], INKM, 5, 12))
for q, s in ((1, 'R'), (-1, 'L')):
    e = Vector(both(q, (1.32, 4.1, -6.9))); m = rot(-6, -q * 38, 0); w.add('head', ball(tuple(e), .56, newtc, None, 2)); w.add('head', ball(tuple(e + m @ Vector((0, .02, -.2))), (.48, .45, .45), SUNY, m, 2), 'c'); w.add('head', ball(tuple(e + m @ Vector((0, -.02, -.53))), (.32, .16, .15), INKM, m, 2), 'c')
    w.add('head', ball(tuple(e + m @ Vector((0, .22, -.08))), (.61, .45, .58), NEWD, m, 2)); w.add('head', ball(both(q, (.42, 3.55, -9.22)), .12, INKM, None, 1)) # half asleep: click, click, click
    for a, z, back in (('F', -3.6, -1), ('B', 3.6, 1)):
        K, F_ = both(q, (3.9, 2.9, z - .3)), both(q, (4.7, .42, z - .9)); w.add('leg' + a + s, tube([both(q, (1.2, 2.6, z)), K], [.86, .6], newtc, 9, 3, 1, V3)); w.add('leg' + a + s, ball(K, .62, NEW, None, 2)); w.add('shin' + a + s, tube([K, both(q, (4.6, 1.6, z - .6)), F_], [.54, .44, .4], newtc, 8, 4, 1, V3)); w.add('shin' + a + s, ball(F_, (.8, .4, .8), NEWB, None, 2))
        for k in range(4): d_ = math.radians(-62 + 40 * k); t_ = Vector(F_) + Vector((q * math.sin(d_ + .35) * 1.55, -.2, -math.cos(d_ + .35) * 1.55)); w.add('shin' + a + s, tube([F_, tuple(t_)], [.26, .2], NEWB, 5, 1)); w.add('shin' + a + s, ball(tuple(t_), .3, NEWB, None, 1))
    # frame: a post on each corner, bent over into the rail
for z, c in ((-1.75, TOM), (1.75, TOM)):
    w.add('frame', tube([(-6.1, 4.9, z), (-6.1, 8.6, z), (-6.0, 12.0, z), (-5.2, 12.75, z), (0, 12.75, z), (5.2, 12.75, z), (6.0, 12.0, z), (6.1, 8.6, z), (6.1, 4.9, z)], [.36] * 9, c, 8, 30, 1, V3, 60)); [w.add('frame', ball((q * 6.1, 4.8, z), .5, SUNY, None, 2)) for q in (1, -1)]
w.add('frame', box((0, 4.9, 0), (12.9, .55, 4.5), BEECH, None, .16)); w.add('frame', tube([(-2.5, 3.4, 0), (-1.9, 4.6, 0), (0, 5.0, 0), (1.9, 4.6, 0), (2.5, 3.4, 0)], [1.5] * 5, SUNY, 8, 8, .2, V3)) # sits on a yellow blanket
for i, k in enumerate(('red', 'sun', 'green', 'sea', 'violet')):
    x = (i - 2) * 2.1; sg = 'swR' if i == 4 else 'swL' if i == 0 else 'mid'; put(w, sg, marble((x, 7.5, 0), 1.04, k, rot(16, 0, -30 + i * 12)))
    w.add(sg, lathe([(.02, 0), (.24, 0), (.24, .3), (.02, .3)], BELLB, 6, (x, 8.46, 0)), 'c'); [w.add(sg, rod((x, 8.7, 0), (x, 12.6, z), .05, CREAMW, 3)) for z in (-1.7, 1.7)]
def fin(P, th, col): return plate(P, th, col, rot(0, -90, 0), (0, 0, 0), 0) # outline in (z, y)
crest = lambda z0, z1, y, h, n: [(z0, y)] + [(z0 + (z1 - z0) * (i + .5 * k + .25) / n, y + (h if k else h * .45) * (.6 + .4 * math.sin((i + .5) / n * math.pi))) for i in range(n) for k in (0, 1)] + [(z1, y)]
w.add('body', fin(crest(-5.2, -2.4, 4.2, 1.6, 4), .3, CREST)); w.add('head', fin(crest(-7.6, -5.3, 4.3, 1.1, 3), .3, CREST)); w.add('body', fin(crest(2.4, 4.9, 4.2, 1.6, 3), .3, CREST))
w.add('tail', tube([(0, 2.95, 3.9), (0, 2.95, 6.0), (0, 2.8, 8.8)], [1.45, 1.05, .72], newtc, 12, 6, 1, (1, 0, 0))); w.add('tip', tube([(0, 2.8, 8.3), (0, 2.6, 11), (0, 2.9, 13.6)], [.74, .45, .08], newtc, 10, 6, 1, (1, 0, 0)))
w.add('tail', fin([(4.6, 3.2), (4.9, 4.6), (5.6, 5.0), (6.0, 4.6), (6.7, 5.3), (7.2, 4.8), (7.9, 5.4), (8.6, 4.9), (8.8, 2.8), (8.6, 1.3), (6.6, 1.5)], .3, CREST)); w.add('tip', fin([(8.5, 2.8), (8.6, 4.9), (9.4, 5.4), (9.9, 4.9), (10.9, 5.1), (11.4, 4.6), (12.4, 4.4), (14.2, 3.1), (12.4, 1.7), (10.4, 1.1), (8.6, 1.3)], .3, CREST))
out['NewtsCradle'] = w

# ------------------------------------------------------------------ Hard to Swallow: it is a swallow, and it did
SWB, SWBL, SWR, SWC = _t('#10246c', '#4070dc'), _t('#2c5cb8', '#7cb0fc'), _t('#9c2414', '#f0643c'), _t('#bca480', '#f8ead0')
b = Asset('HardToSwallow').seg('body', (0, 11, 0)).seg('head', (0, 12.4, -4.2), 'body').seg('gem', (0, 9.9, -1.6), 'body').seg('tail', (0, 11.0, 4.6), 'body').seg2('fork', (.55, 10.9, 7.2), 'tail').seg2('wing', (1.3, 12.0, -1.6), 'body').seg2('hand', (6.6, 13.9, -2.0), 'wing')
W0, WD = Vector((0, 10.3, -.7)), Vector((0, -.5, -1)).normalized(); GM = W0 + WD * .95 # belly, which way its window looks, the marble in it
b.add('body', blob([tube([(0, 12.6, -4.8), (0, 12.1, -2.4), (0, 11.4, .6), (0, 11.1, 3.4), (0, 11.0, 5.8)], [1.3, 1.8, 2.1, 1.5, .7], SWB, 14, 12, .92, (1, 0, 0)), ball(tuple(W0 + Vector((0, .1, .5))), (3.05, 2.85, 3.1), SWC), ball((0, 10.7, 3.0), (1.5, 1.1, 2.6), SWC), ball((0, 11.6, -4.3), (1.2, 1.1, 1.2), SWR)], .18, 1300, 2, .12))
b.add('body', ring(2.62, .3, SUNY, tuple(W0 + WD * 1.5), turn_to(WD), 22, 6)); put(b, 'gem', marble(tuple(GM), 2.72, 'green', swirl(WD, 30), rows=8))
b.add('head', blob([ball((0, 13.2, -5.4), (1.5, 1.4, 1.65), SWB), ball((0, 12.55, -5.7), (1.18, 1.0, 1.3), SWR), ball((0, 13.55, -6.4), (.8, .6, .6), SWR)], .13, 700, 2, .1))
b.add('head', lathe([(.02, 0), (.62, .05), (.5, .5), (.2, 1.15), (.02, 1.45)], INKM, 10, (0, 12.98, -6.75), rot(-98, 0, 0) @ Matrix.Diagonal((1.25, 1, .55)), 40), 'c'); b.add('head', tube([(-.72, 12.85, -6.7), (0, 12.75, -7.2), (.72, 12.85, -6.7)], [.13] * 3, SUNY, 5, 6))
for q, s in ((1, 'R'), (-1, 'L')):
    put(b, 'head', bead(both(q, (1.12, 13.5, -6.15)), .34, rot(8, -q * 48, 0), True, (.1, -.3))); b.add('head', tube([both(q, (.62, 14.1, -6.72)), both(q, (1.05, 14.12, -6.35)), both(q, (1.4, 13.9, -5.8))], [.05, .11, .05], CREAMW, 4, 5)) # a little worried about it
    # wings of laths, pinned at the shoulder like a fan
    e = Vector((q * math.cos(math.radians(24)), math.sin(math.radians(24)), 0)); I_ = math.radians(26); C_ = Vector((0, -math.sin(I_), math.cos(I_))); C_ = (C_ - e * C_.dot(e)).normalized(); N_ = C_.cross(e) * q; S0 = Vector(both(q, (1.2, 12.1, -1.7))); at_ = lambda u, z, h=0: S0 + e * u + C_ * z + N_ * h
    b.add('wing' + s, tube([at_(0, 0), at_(2.8, -1.1, .1), at_(5.8, -.5, .1)], [.62, .5, .42], SWB, 8, 6, .8, tuple(N_)))
    for k in range(6): u = .4 + k * .98; b.add('wing' + s, lath(at_(u, -.75 - .25 * math.sin(k / 5 * 3), -.05 - .03 * k), at_(u + .5 + .16 * k, 4.4 - .14 * k, -.14), 1.25, 1.3, .16, SWB if k % 2 else SWBL, N_))
    for k in range(5): u = .9 + k * 1.05; [b.add('wing' + s, lath(at_(u, -1.0, h), at_(u + .35 + .1 * k, 1.7, h * .8), 1.3, 1.3, .16, SWC if k % 2 else SWR, N_)) for h in (.2, -.3)]
    b.add('wing' + s, peg(at_(.5, -.2, .5), .5, N_, SUNY, .2, 10)); b.add('hand' + s, peg(at_(5.9, -.4, .45), .5, N_, SUNY, .2, 10))
    for k in range(6): a_ = math.radians(8 + k * 14.5); L = 8.6 - .72 * k; b.add('hand' + s, lath(at_(5.6, -.35, -.05 * k), at_(5.6 + math.cos(a_) * L, -.35 + math.sin(a_) * L * 1.02, -.05 * k - .1), .8, .95, .16, SWBL if k % 2 else SWB, N_, 1.2))
    b.add('fork' + s, lath(both(q, (.5, 10.95, 6.6)), both(q, (3.6, 11.0, 16.4)), .95, .34, .18, SWB, (0, 1, 0), 2)); b.add('tail', lath(both(q, (.3, 11.05, 4.4)), both(q, (1.5, 11.0, 9.6)), .9, 1.0, .18, SWBL)); b.add('tail', lath(both(q, (.2, 10.9, 4.4)), both(q, (.62, 10.85, 8.8)), .8, .9, .18, SWC))
    b.add('fork' + s, lath(both(q, (.62, 10.82, 6.8)), both(q, (2.3, 10.86, 11.6)), .7, .5, .16, SWR, (0, 1, 0), 2))
    b.add('body', tube([both(q, (.6, 10.3, 2.6)), both(q, (.75, 9.3, 3.1)), both(q, (.8, 9.1, 2.3))], [.24, .17, .12], PINKW, 6, 4)) # feet, tucked away
out['HardToSwallow'] = b
finish(out, dict(TeeterOtter=12, NewtsCradle=13, HardToSwallow=16), sys.argv, BG)
