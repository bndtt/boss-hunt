"""Ragnarok's first three.   sh tools/blender.sh creatures_ragna1.py [-- look back Grimhound]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from ragna_kit import *
from ragna_kit import _t, _shape
out = {}
BG = (.012, .055, .065)

# ------------------------------------------------------------------ Grimhound: keeps the gate below. A mask of old bone, and behind its ribs the cold fire of the place it comes from
g = Asset('Grimhound').seg('body', (0, 8, 0)).seg('head', (0, 9.4, -3.6), 'body').seg('jaw', (0, 7.5, -5.0), 'head').seg('tail', (0, 7.4, 5.6), 'body').seg('tip', (0, 8.6, 9.4), 'tail').seg('fire', (0, 7.4, 1.4), 'body')
FUR = [P3('#343c58', '#74829e', '#c0ceda'), P3('#2a3250', '#5c6a8a', '#a0b0c6'), P3('#465070', '#8c9cb6', '#e0e8ec')]; HIDE = _t('#2c3450', '#6c7a98')
chest = blob([ball((0, 9.8, -2.0), (3.1, 3.1, 2.8), HIDE), ball((0, 7.4, -3.2), (2.3, 2.4, 1.9), HIDE), ball((2.7, 8.8, -2.3), (1.7, 2.6, 1.9), HIDE), ball((-2.7, 8.8, -2.3), (1.7, 2.6, 1.9), HIDE)], .3, 420, 3)
rump = blob([ball((0, 7.6, 4.6), (1.9, 1.8, 1.9), HIDE), ball((1.3, 7.0, 4.8), (1.2, 1.9, 1.5), HIDE), ball((-1.3, 7.0, 4.8), (1.2, 1.9, 1.5), HIDE)], .26, 300, 3)
g.add('body', chest); g.add('body', rump); g.add('body', tube([(0, 11.0, -1.2), (0, 10.0, 1.6), (0, 8.7, 4.4)], [1.1, .7, .8], HIDE, 8, 6))
g.add('body', ball((0, 7.5, 1.4), (1.25, 1.35, 1.7), '#0c3c40', None, 2)); g.add('fire', locks([((x, 6.6, z), (x * .3, 1, 0), (x, 0, z - 1.4), h, 1.3, 0, i % 2, .8) for i, (x, z, h) in enumerate(((.7, .4, 2.6), (-.7, .9, 2.4), (.8, 1.9, 2.5), (-.8, 2.4, 2.2), (.1, 3.0, 2.0), (-.9, .0, 2.0), (.9, 2.8, 1.7)))], [GL(HEL, HELL), GL(HELL, HEL)]), 'g')
for i, z in enumerate((-.5, .55, 1.6, 2.65, 3.6)): # ribs like the ribs of a ship
    k = 1 - .1 * i; [g.add('body', tube([(0, 10.3 - .35 * i, z - .3), (q * 2.35 * k, 9.2 - .3 * i, z), (q * 2.45 * k, 7.3, z + .1), (q * 1.0 * k, 5.6 + .16 * i, z - .2)], [.3, .42, .36, .1], BONE, 6, 9)) for q in (1, -1)]
way = lambda p: (p.x * .1, -.25, 1); SHO = lambda p: 1.9 - .5 * smooth(9, 5.5, p.y)
g.add('body', pelt(chest, 120, .72, way, SHO, lambda p, r: 2 if p.y > 9.6 and r < .5 else 1 if r < .4 else 0, FUR, 3, lambda p, n: p.z < .4 and not (abs(p.x) < 1.4 and p.z < -4.6 and p.y > 7.4), .34, -.1)); g.add('body', pelt(rump, 60, .68, lambda p: (0, -.35, 1), lambda p: 1.6, lambda p, r: 1 if r < .4 else 0, FUR, 5, lambda p, n: p.z > 3.2, .3, -.1))
# a mane of cold flame from its brow to its tail
for i in range(13):
    u = i / 12; p = Limb([(0, 11.6, -4.2), (0, 12.9, -1.6), (0, 10.8, 1.6), (0, 9.2, 4.6), (0, 8.3, 6.0)], [1] * 5).pos(u); h = 3.0 * math.sin(math.pi * min(1, .28 + u * .74)) + .5; g.add('body', locks([(p + Vector((q * .22, -.3, 0)), (q * .22, 1, .85), (q, 0, -.2), h * (1 - .2 * (i % 2)), .95, -.2, i % 2, .5) for q in (1, -1)], [GL(HEL, HELD), GL(HELL, HEL)]), 'g')
# the mask: j = middle, crown, brow, cheek, lip, palate
MK = [[(0, 8.75, -10.9), (.42, 8.65, -10.8), (.56, 8.2, -10.8), (.5, 7.85, -10.6), (.36, 7.65, -10.4), (0, 7.7, -10.4)],
      [(0, 9.15, -10.1), (.6, 9.0, -10.0), (.84, 8.45, -10.0), (.88, 7.85, -9.8), (.76, 7.45, -9.6), (0, 7.7, -9.6)],
      [(0, 9.35, -8.2), (.62, 9.25, -8.1), (1.0, 8.7, -8.0), (1.3, 7.95, -7.9), (1.2, 7.3, -7.8), (0, 7.7, -7.9)],
      [(0, 10.35, -6.7), (.95, 10.35, -6.6), (1.35, 9.3, -6.5), (2.1, 8.3, -6.3), (1.9, 7.3, -6.1), (0, 7.7, -6.2)],
      [(0, 11.0, -5.6), (1.35, 11.0, -5.6), (2.1, 9.9, -5.6), (2.7, 8.6, -5.2), (2.3, 7.4, -5.0), (0, 7.7, -5.2)],
      [(0, 11.1, -4.3), (1.4, 10.9, -4.2), (2.3, 9.8, -4.0), (2.6, 8.6, -4.0), (2.1, 7.6, -4.0), (0, 7.8, -4.4)]]
g.add('head', carved(MK, [BONE, _t('#6c6458', '#c4b8a0'), _t('#3c2428', '#6c4448')], lambda i, j: 2 if j == 4 else 1 if j == 3 or (i == 0 and j < 2) else 0, 24)); g.add('head', blob([ball((0, 9.0, -3.4), (2.1, 2.1, 1.9), HIDE)], .3, 160, 2))
H = lambda sh, mt='m': both2(g, 'head', sh, mt); J = lambda sh, mt='m': both2(g, 'jaw', sh, mt)
m = rot(0, -38, 0) @ rot(0, 0, 24); C = Vector((1.5, 9.35, -6.9)); H(plate([(-.86, -.1), (-.2, -.46), (.7, -.34), (1.0, .16), (.3, .34), (-.5, .3)], .3, INK, m, tuple(C + m @ Vector((0, 0, .1))))); H(plate([(-.66, -.06), (-.1, -.32), (.6, -.24), (.8, .12), (.1, .18)], .3, HELL, m, tuple(C + m @ Vector((0, 0, -.1)))), 'g')
H(tube([(.4, 9.6, -8.1), (1.3, 10.3, -7.1), (2.3, 11.3, -5.7), (3.1, 13.0, -4.4), (3.2, 15.4, -3.4)], [.22, .5, .72, .52, .05], BONE, 7, 13, .8)) # its brow is drawn out into horns
H(ball((.27, 8.4, -10.8), (.17, .26, .16), INK, rot(0, 0, 20), 1))
for x, z, L in ((.5, -10.2, 1.4), (.85, -9.2, .7), (1.05, -8.3, .8), (1.4, -7.4, .7), (1.7, -6.5, .5)): H(claw((x, 7.65, z), (.1, -1, -.05), L, .24, '#f4ecd8', 0))
H(locks([((2.0, 10.1, -4.6), (.75, .75, .8), (1, 0, -.6), 3.0, 1.5, -.2, 1), ((2.3, 9.2, -4.4), (1, .1, .9), (1, .4, -.4), 2.4, 1.3, -.2, 0), ((2.2, 8.3, -4.3), (.9, -.4, .9), (1, 0, -.4), 2.0, 1.2, -.1, 2), ((1.9, 7.2, -4.7), (.8, -.8, .7), (1, 0, -.4), 2.2, 1.3, -.1, 0), ((1.2, 6.6, -4.9), (.4, -1, .6), (1, 0, -.4), 2.0, 1.2, -.1, 1)], FUR))
FH = lambda x, y: (x, 10.7 + y, -6.2 + y * .9); g.add('head', rune(5, FH, .62, .13, .12, HELL, (0, .5, -1)), 'g')
JW = [[(0, 6.5, -10.5), (.4, 6.5, -10.4), (.46, 6.2, -10.3), (0, 5.95, -10.1)], [(0, 6.45, -9.8), (.82, 6.55, -9.5), (.92, 5.95, -9.4), (0, 5.55, -9.2)], [(0, 6.55, -7.8), (1.2, 6.75, -7.6), (1.35, 5.95, -7.5), (0, 5.5, -7.4)], [(0, 7.0, -5.4), (1.9, 7.4, -5.2), (1.9, 6.4, -5.2), (0, 6.0, -5.2)]]
g.add('jaw', carved(JW, [_t('#6c6458', '#d0c4ac'), _t('#3c2428', '#6c4448')], lambda i, j: 1 if j == 0 else 0, 24))
J(claw((.72, 6.35, -10.0), (.34, 1, -.1), 2.4, .34, '#f4ecd8', 0, 6)); [J(claw((x, 6.75, z), (.1, 1, 0), L, .2, '#f4ecd8', 0)) for x, z, L in ((.24, -10.3, .6), (.95, -8.9, .8), (1.1, -8.1, .7), (1.4, -7.1, .6))]
g.add('jaw', ball((0, 6.85, -7.4), (1.0, .5, 2.2), HEL, None, 1), 'g')
# the collar and what is left of the stake it was tied to
CM = rot(62, 0, 0); g.add('body', ring(2.55, .42, IROND, (0, 8.9, -3.9), CM, 18, 6, 40)); [g.add('body', spike(Vector((0, 8.9, -3.9)) + CM @ Vector((math.cos(a) * 2.8, 0, math.sin(a) * 2.8)), CM @ Vector((math.cos(a), 0, math.sin(a))), 1.5, .4, STEEL)) for a in [i / 11 * math.tau for i in range(11)]]
adds(g, 'body', chain_([(0, 6.7, -5.6), (.3, 5.3, -5.8), (.2, 3.9, -5.4)], 1.15, .8, .16, IRONL, 10, 4))
for f, x, z, k in (('F', 2.75, -2.4, 1.15), ('B', 1.8, 4.8, .95)):
    if f == 'F': h, kn, an = Vector((x, 8.2, z)), Vector((x + .7, 4.7, z + 2.2)), Vector((x + .4, 1.2, z - .6))
    else: h, kn, an = Vector((x, 7.0, z)), Vector((x + .2, 4.2, z - 2.2)), Vector((x + .1, 1.1, z + .6))
    g.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(kn), 'leg' + f); L1 = blob([tube([h + UP * .3, (h + kn) / 2 + Vector((.25 * k, 0, .3 if f == 'F' else -.6)), kn], [1.5 * k, 1.25 * k, .85 * k], HIDE, 9, 6)], .22, 220, 2); g.add2('leg' + f, L1)
    g.add2('leg' + f, pelt(L1, 26, .7, lambda p: (0, -1, .5), lambda p: 1.5, lambda p, r: 1 if r < .4 else 0, FUR, 7, lambda p, n: n.x > -.4 and p.y > kn.y + .5, .3, -.1))
    SH = tube([kn, kn.lerp(an, .5) + Vector((0, 0, .1)), an], [.95 * k, .72 * k, .74 * k], HIDE, 8, 5); g.add2('shin' + f, SH); g.add2('shin' + f, pelt(SH, 26, .55, lambda p: (0, -1, .4), lambda p: 1.25, lambda p, r: 2 if r < .3 else 1 if r < .6 else 0, FUR, 9, lambda p, n: p.y > an.y + .4, .26, -.06)); g.add2('shin' + f, locks([(kn + Vector((0, .2, .5)), (0, -.3, 1), (0, 1, .3), 1.6, .8, 0, 2), (kn + Vector((.2, -.6, .4)), (0, -.7, 1), (0, 1, .3), 1.3, .7, 0, 0)], FUR))
    g.add2('shin' + f, blob([ball((an.x, .85, an.z - .7), (1.15 * k, .8, 1.35 * k), HIDE), *[ball((an.x + dx * k, .55, an.z - 1.7 * k), (.42 * k, .5, .6 * k), HIDE) for dx in (-.75, 0, .75)]], .17, 220, 2)); [g.add2('shin' + f, claw((an.x + dx * k, .62, an.z - 2.1 * k), (dx * .1, 0, -1), 1.0 * k, .24 * k, BONE, .42)) for dx in (-.75, 0, .75)]
    GD = carved([[(0, kn.y + .9 * k, 0), (.1, kn.y + .8 * k, 0), (0, kn.y + .7 * k, .1)], [(0, kn.y + .2, -1.0 * k), (.86 * k, kn.y + .1, -.1), (0, kn.y, .1)], [(0, kn.y - 1.2, -.9 * k), (.7 * k, kn.y - 1.2, -.12), (0, kn.y - 1.2, .1)], [(0, an.y + .3, -.9 * k), (.1, an.y + .4, -.6), (0, an.y + .5, -.5)]], [BONE], None, 24); g.add2('shin' + f, moved(GD, rot(math.degrees(math.asin((kn.z - an.z) / (kn - an).length)), 0, 0), (kn.x - .1, 0, kn.z - .2), 1.22, (0, kn.y, 0)))
TL = Limb([(0, 7.8, 5.6), (0, 7.9, 7.6), (0, 8.8, 9.6), (0, 10.6, 11.0)], [.6, .42, .34, .2], (1, 0, 0)); g.add('tail', TL.band(0, .62, HIDE, 6, start=True)); g.add('tip', TL.band(.56, 1, HIDE, 4, start=True)); g.add('tail', locks([(TL.pos(u) + UP * .2, TL.frame(u)[0] + UP * .5, UP, 1.3, .7, 0, i % 3) for i, u in enumerate((.1, .25, .4, .55))], FUR)); g.add('tip', blaze(tuple(TL.pos(.92)), 3.4, .75, 7, (HEL, HELL, HELD), (0, 0, 1.4), 4), 'g')
out['Grimhound'] = g

# ------------------------------------------------------------------ Dread Raven: every feather of its wings is the sword of somebody who fell. It has counted them
r = Asset('DreadRaven').seg('body', (0, 11, 0)).seg('neck', (0, 14.0, -1.2), 'body').seg('head', (0, 16.2, -2.6), 'neck').seg('jaw', (0, 15.6, -3.6), 'head').seg('tail', (0, 8.6, 2.6), 'body').seg2('wing', (1.9, 13.2, .4), 'body').seg2('wingB', (8.4, 18.0, .6), 'wing').seg2('talon', (1.2, 8.2, -.4), 'body')
PLU = [P3('#1c1e38', '#444c7c', '#7480b4'), P3('#181a30', '#363c68', '#5c6898'), P3('#282c50', '#5c68a0', '#98a4d4')]; SKR = _t('#181a30', '#444c7c'); RED = '#b80c20'; REDL = '#e02c30'
BLD, BLDL, BLDD = _t('#3c4a68', '#98a8c4'), _t('#5c6c88', '#c4d0dc'), _t('#28344c', '#707ca0')
def sword(p0, d, L, w, face=(0, 0, -1), turn=0, glow=None):
    """A feather that is a blade: a dark rib, two ground edges that catch the light differently, a notch here and there."""
    p0, d = Vector(p0), Vector(d).normalized(); f = Vector(face); f = (f - d * f.dot(d)).normalized(); f = Matrix.Rotation(math.radians(turn), 3, d) @ f; s_ = d.cross(f).normalized(); W = lambda x, y, z: p0 + s_ * x * w + d * y * L + f * z * w; t_ = .16
    O = [(.62, 0), (.8, .1), (.92, .5), (.86, .8), (.3, 1.0)]; I = [(-.62, 0), (-.8, .12), (-.94, .52), (-.8, .74), (.3, 1.0)]; F = [[], [], []]
    for z in (1, -1):
        for (x0, y0), (x1, y1) in zip(O, O[1:]): F[0].append(facing([W(0, min(y0, .93), z * t_), W(x0, y0, 0), W(x1, y1, 0)] + ([W(0, y1, z * t_)] if y1 < .95 else []), f * z))
        for (x0, y0), (x1, y1) in zip(I, I[1:]): F[1].append(facing([W(0, min(y0, .93), z * t_), W(x0, y0, 0), W(x1, y1, 0)] + ([W(0, y1, z * t_)] if y1 < .95 else []), f * z))
        F[2].append(facing([W(-.2, 0, z * (t_ + .05)), W(.2, 0, z * (t_ + .05)), W(.13, .72, z * (t_ + .03)), W(-.13, .72, z * (t_ + .03))], f * z))
    return [(_shape(q, c), 'm') for q, c in zip(F[:2 if glow else 3], (BLDL, BLD, BLDD))] + ([(_shape(F[2], glow), 'g')] if glow else [])
def hang(sg, S_): [r.add2(sg, sh, mt) for sh, mt in S_]
bod = blob([ball((0, 11.6, -.6), (3.0, 3.1, 2.6), SKR), ball((0, 9.4, 1.0), (1.8, 2.0, 2.4), SKR), ball((0, 13.6, -.8), (2.5, 1.7, 1.9), SKR)], .26, 300, 2); r.add('body', bod); r.add('body', pelt(bod, 130, .74, lambda p: (p.x * .12, -1, .5), lambda p: 2.2, lambda p, k: 2 if k < .25 else 1 if k < .55 else 0, PLU, 3, None, .22, -.08, .62, .3))
nk = blob([tube([(0, 13.4, -1.0), (0, 15.2, -1.8), (0, 16.6, -2.4)], [1.7, 1.45, 1.4], SKR, 10, 5)], .2, 160, 2); r.add('neck', nk); r.add('neck', pelt(nk, 60, .6, lambda p: (p.x * .3, -1, -.35 if p.z < -1.6 else .8), lambda p: 1.7 if p.z < -1.8 else 1.3, lambda p, k: 2 if k < .35 else 0, PLU, 4, None, .36, -.1, .5, .34)) # a raven has a beard
# the head wears an iron hood
r.add('head', blob([ball((0, 17.2, -2.9), (1.45, 1.45, 1.75), SKR)], .16, 200, 2)); H = lambda sh, mt='m': both2(r, 'head', sh, mt)
BK = [[(0, 17.85, -4.1), (.62, 17.7, -4.0), (.9, 17.0, -3.9), (.84, 16.3, -3.8), (0, 16.3, -3.8)], [(0, 17.9, -5.4), (.46, 17.72, -5.3), (.72, 17.0, -5.2), (.66, 16.35, -5.1), (0, 16.35, -5.1)], [(0, 17.6, -7.2), (.36, 17.4, -7.1), (.5, 16.8, -7.0), (.44, 16.2, -6.9), (0, 16.25, -6.9)], [(0, 16.7, -8.7), (.2, 16.5, -8.6), (.27, 16.0, -8.3), (.2, 15.6, -8.1), (0, 15.7, -8.0)], [(0, 15.0, -9.2), (.03, 14.95, -9.15), (.04, 14.9, -9.1), (.03, 14.85, -9.05), (0, 14.9, -9.0)]]
BEAK = _t('#343c58', '#98a4c0'); r.add('head', carved(BK, [BEAK, _t('#1c2038', '#4c5474')], lambda i, j: 1 if j == 3 else 0, 26), 'c'); r.add('jaw', carved([[(0, 16.1, -3.8), (.8, 16.2, -3.8), (.6, 15.4, -3.8), (0, 15.2, -3.8)], [(0, 15.95, -5.6), (.52, 16.1, -5.6), (.44, 15.4, -5.5), (0, 15.2, -5.4)], [(0, 15.2, -7.7), (.12, 15.24, -7.7), (.1, 15.0, -7.6), (0, 14.95, -7.6)]], [_t('#242a48', '#6c7898')], None, 26), 'c'); r.add('jaw', ball((0, 15.9, -4.9), (.34, .16, 1.2), RED, None, 1), 'g')
HD = [[(0, 17.95, -5.0), (.3, 17.9, -4.9), (.5, 17.75, -4.8), (.3, 17.7, -4.7)], [(0, 18.8, -4.1), (.8, 18.65, -3.9), (1.45, 18.05, -4.2), (.9, 17.8, -3.9)], [(0, 19.2, -2.8), (1.1, 18.9, -2.7), (1.75, 17.9, -2.8), (1.2, 17.5, -2.8)], [(0, 18.9, -1.4), (1.0, 18.6, -1.4), (1.55, 17.6, -1.5), (1.0, 17.2, -1.6)], [(0, 18.1, -.7), (.6, 17.9, -.7), (.9, 17.3, -.8), (.5, 17.0, -.9)]]
r.add('head', carved([[*q, (0, q[-1][1], q[-1][2])] for q in HD], [IRONL], None, 24), 'c')
for i, (y, z, dy, dz, L) in enumerate(((18.6, -4.3, .5, 1, 2.4), (19.0, -3.5, .75, 1, 3.4), (19.1, -2.6, .8, 1, 3.9), (18.8, -1.7, .55, 1, 3.6))): r.add('head', locks([((0, y, z), (0, dy, dz), (0, 1, 0), L, .75, -.22, 0, .9)], [lambda p, n, u: GOLD(p, n) if u < .3 else STEEL(p, n)], 20), 'c')
m = rot(0, -58, 0) @ rot(0, 0, 14); C = Vector((1.34, 17.45, -3.75)); H(plate([(-.72, -.16), (-.1, -.44), (.6, -.3), (.82, .22), (0, .3)], .3, INK, m, tuple(C))); H(plate([(-.52, -.1), (-.06, -.3), (.46, -.2), (.6, .12), (0, .16)], .3, REDL, m, tuple(C + m @ Vector((0, 0, -.14)))), 'g')
H(tube([(.25, 17.95, -5.2), (1.05, 18.05, -4.6), (1.75, 18.6, -3.3), (2.3, 19.8, -1.8)], [.16, .4, .42, .04], STEEL, 5, 8, .7), 'c')
H(locks([((1.2, 18.4, -2.0), (.6, .75, 1), (1, .5, 0), 3.6, 1.1, -.1, 2), ((1.4, 17.6, -1.6), (.95, .25, 1), (1, .3, 0), 3.2, 1.1, -.1, 0), ((1.3, 16.8, -1.8), (.8, -.5, .9), (1, 0, 0), 2.0, .9, -.1, 1)], PLU))
# wings: up in an arch, and the blades hang from it
AR = Limb([(1.7, 13.2, .4), (4.8, 16.9, 1.0), (8.4, 18.0, .6)], [1.2, 1.0, .85], V3); HN = Limb([(8.2, 18.0, .6), (10.6, 19.3, .3), (12.6, 21.4, .1)], [.9, .7, .3], V3)
r.add2('wing', AR.band(0, 1, SKR, 7, start=True)); r.add2('wingB', HN.band(0, 1, SKR, 6, start=True))
for i in range(6): u = .1 + i * .17; p = AR.pos(u); an = math.radians(-14 + 7 * i); hang('wing', sword(p + Vector((0, -.6, .35 * (i % 2))), (math.sin(an), -math.cos(an), .05), 7.0 + .6 * i, 1.0, (0, 0, -1), 14 * (1 if i % 2 else -1), RED if i % 2 else None))
for i in range(8): u = i / 7; p = HN.pos(.04 + .9 * u); an = math.radians(24 + 17.5 * i); hang('wingB', sword(p + Vector((0, -.3 * (1 - u), .3 * (i % 2))), (math.sin(an), -math.cos(an), 0), 11.4 + 1.8 * math.sin(u * 2.4) - 2.2 * u, 1.12 - .2 * u, (0, 0, -1), 12 * (1 if i % 2 else -1), None if i % 2 else RED))
CV = []
for L_, sg, n in ((AR, 'wing', 7), (HN, 'wingB', 6)):
    Q = []
    for row, (dy, ln, z) in enumerate(((-.5, 3.4, -.6), (.1, 2.4, -.85), (.5, 1.5, -.8))):
        for i in range(n): u = (i + .5 * (row % 2) + .3) / n; t, sd, o = L_.frame(u); p = L_.pos(u) + Vector((0, dy * .8, z)); dn = Vector((t.x * .25 + .12, -1, 0)) if sg == 'wing' else Vector((t.x * .5 + .5 * u, -1 + u * 1.1, 0)); [Q.append((p * 1.0 + Vector((0, 0, zz)), dn, (0, 0, -1 if zz == 0 else 1), ln, 1.25, -.06, (0, 1, 2)[(row + i) % 3], .3)) for zz in (0, 1.7)]
    A_ = [q for q in Q if q[2][2] < 0]; B_ = [q for q in Q if q[2][2] > 0]; r.add2(sg, locks(A_, PLU)); r.add2(sg, locks(B_, PLU))
r.add2('wingB', claw((8.6, 18.6, .3), (.1, 1, -.5), 1.9, .34, BONE, 0))
for a_ in (0, 17, 34):
    x = math.sin(math.radians(a_)); S_ = sword((x * 1.2, 8.8, 2.6), (x * .9, -.75, .85), 7.4 - a_ * .04, .95, (0, -.7, -.7))
    for sh, mt in S_: r.add('tail', sh, mt); a_ and r.add('tail', mirror(sh), mt)
# talons, held out in front
r.add2('talon', blob([ball((1.2, 8.0, -.3), (1.0, 1.4, 1.1), SKR), tube([(1.2, 7.4, -.5), (1.4, 6.0, -1.4)], [.8, .4], SKR, 8, 3)], .18, 120, 2)); r.add2('talon', locks([((1.2 + dx, 7.8, z), (dx * .2, -1, -.2), (dx, 0, z), 2.0, .8, 0, i % 3) for i, (dx, z) in enumerate(((.7, -.4), (0, -1.2), (.4, .5), (-.6, -.6)))], PLU)); r.add2('talon', tube([(1.35, 6.4, -1.1), (1.5, 5.0, -2.0), (1.5, 4.3, -2.6)], [.36, .3, .42], IRONL, 7, 5))
for dx, dz in ((-.75, -1), (0, -1.15), (.75, -1), (.1, .9)): b = Vector((1.5, 4.3, -2.6)); d = Vector((dx, -.2, dz)).normalized(); r.add2('talon', tube([b, b + d * .9 + UP * .15, b + d * 1.5 - UP * .25], [.32, .27, .24], IRONL, 6, 4)); r.add2('talon', tube([b + d * 1.4 - UP * .15, b + d * 2.1 - UP * .7, b + d * 2.0 - UP * 1.7], [.24, .2, .02], BONE, 5, 4))
resize(r, ['head', 'jaw'], 1.42, (0, 16.2, -2.6), (0, 16.0, -2.9))
out['DreadRaven'] = r

# ------------------------------------------------------------------ Spearback: they threw everything they had at it. It kept the spears, and now it wears them like bristles
b = Asset('Spearback').seg('body', (0, 9, 0)).seg('head', (0, 9.6, -5.4), 'body').seg('jaw', (0, 6.6, -7.6), 'head').seg2('ear', (2.2, 11.6, -6.6), 'head').seg('spears', (0, 12.4, -1.0), 'body').seg('spearsB', (0, 11.0, 4.0), 'body').seg('tail', (0, 9.0, 8.4), 'body')
RST = [P3('#401c20', '#9c4428', '#d87844'), P3('#34181e', '#7c3424', '#b45c38'), P3('#5c2a24', '#b85c34', '#f0a468')]; RSK, RSD = _t('#401c20', '#8c3c28'), _t('#28141c', '#542824')
BRI = [P3('#8c4808', '#e08c18', '#ffd468'), P3('#6c3408', '#c06c10', '#f8b03c')]
bd = blob([ball((0, 10.4, -2.4), (4.1, 4.3, 4.4), RSK), ball((0, 8.9, 3.6), (3.3, 3.3, 4.4), RSK), ball((2.9, 8.8, -3.0), (1.9, 3.2, 2.4), RSK), ball((-2.9, 8.8, -3.0), (1.9, 3.2, 2.4), RSK), ball((2.2, 8.2, 5.4), (1.7, 2.8, 2.3), RSK), ball((-2.2, 8.2, 5.4), (1.7, 2.8, 2.3), RSK)], .42, 560, 3); b.add('body', bd)
b.add('body', pelt(bd, 250, .95, lambda p: (p.x * .06, -.55 if p.y < 9 else -.2, 1), lambda p: 2.6 + .5 * smooth(8, 12, p.y), lambda p, k: 2 if k < .22 else 1 if k < .55 else 0, RST, 3, lambda p, n: not (p.z < -5.4 and abs(p.x) < 2.2 and p.y > 7), .26, -.08, .5, .4))
# head: a battering ram
HR = [[(0, 8.3, -14.0), (.75, 8.1, -14.0), (1.05, 7.3, -14.1), (.8, 6.5, -14.0), (.4, 6.2, -13.9), (0, 6.2, -13.9)], [(0, 8.45, -13.2), (.85, 8.3, -13.2), (1.2, 7.4, -13.3), (.95, 6.5, -13.2), (.6, 6.2, -13.1), (0, 6.3, -13.1)], [(0, 9.0, -11.6), (.85, 8.8, -11.6), (1.3, 7.8, -11.7), (1.4, 6.8, -11.6), (1.1, 6.2, -11.5), (0, 6.4, -11.5)],
      [(0, 10.4, -9.4), (1.1, 10.2, -9.3), (1.8, 8.9, -9.3), (2.4, 7.4, -9.2), (1.9, 6.2, -9.1), (0, 6.4, -9.1)], [(0, 12.2, -7.6), (1.5, 12.0, -7.5), (2.5, 10.4, -7.4), (3.2, 8.2, -7.0), (2.5, 6.4, -6.8), (0, 6.4, -6.9)], [(0, 13.2, -5.2), (1.9, 12.9, -5.0), (3.0, 11.0, -4.8), (3.5, 8.6, -4.6), (2.8, 6.6, -4.6), (0, 6.5, -4.8)]]
SNT = _t('#3c1c24', '#8c4844'); b.add('head', carved(HR, [RSK, SNT, RSD], lambda i, j: 1 if i == 0 else 2 if j == 4 else 0, 26, (1, 0))); H = lambda sh, mt='m': both2(b, 'head', sh, mt)
H(ball((.42, 7.25, -14.12), (.24, .42, .12), INK, rot(0, 0, -12), 1)); b.add('head', pelt(carved(HR, [RSK]), 90, .8, lambda p: (p.x * .35, .1 if p.y > 9.5 else -.5, 1), lambda p: 1.1 + 1.5 * smooth(-11, -5, p.z), lambda p, k: 2 if k < .25 else 1 if k < .5 else 0, RST, 8, lambda p, n: p.z > -11.2 and p.y > 6.6 and not (p.z < -7.8 and p.y < 10.6 and p.y > 8.4), .24, -.06, .5, .34))
# iron over its brow, riveted on by somebody very brave
PL = [[(0, 9.5, -11.9), (.55, 9.3, -11.9), (.4, 9.0, -11.8)], [(0, 11.0, -9.7), (1.35, 10.7, -9.5), (1.0, 10.0, -9.3)], [(0, 12.9, -7.9), (2.0, 12.5, -7.6), (1.6, 11.6, -7.4)], [(0, 14.2, -5.9), (1.3, 13.8, -5.8), (1.0, 13.0, -5.6)]]
b.add('head', carved([[*q, (0, q[-1][1], q[-1][2])] for q in PL], [IRONL], None, 22), 'c'); [H(ball((x, y, z), .2, GOLD, None, 1), 'c') for x, y, z in ((.7, 10.25, -10.7), (1.45, 11.3, -9.0), (1.6, 12.5, -7.7))]; b.add('head', rune(3, lambda x, y: (x, 11.95 + y, -8.95 + y * .95 - .0), .74, .13, .12, EMBL, (0, .7, -.75)), 'g')
m = rot(0, -46, 0) @ rot(0, 0, 20); C = Vector((1.95, 9.75, -9.1)); H(plate([(-.8, -.1), (-.1, -.44), (.7, -.3), (.95, .16), (0, .3)], .3, INK, m, tuple(C))); H(plate([(-.58, -.06), (-.06, -.3), (.52, -.2), (.7, .1), (0, .18)], .3, EMBL, m, tuple(C + m @ Vector((0, 0, -.14)))), 'g'); H(tube([(.9, 10.0, -10.4), (1.9, 10.4, -9.3), (2.9, 11.5, -7.6)], [.3, .5, .1], RSD, 6, 6, .8))
# tusks: two that dig, two that do the rest
IV = _t('#a08c68', '#fbeed0'); H(tube([(1.0, 6.6, -10.4), (2.6, 5.9, -11.6), (4.6, 6.6, -13.2), (5.4, 9.0, -14.6), (4.7, 11.6, -15.0)], [.6, .8, .74, .5, .04], IV, 9, 16, 1, (0, 1, .01)), 'c'); H(tube([(1.0, 6.5, -12.2), (1.9, 6.6, -13.3), (2.3, 8.0, -14.2), (2.0, 9.6, -14.4)], [.36, .46, .34, .03], IV, 8, 10, 1, (0, 1, .01)), 'c')
TK = Limb([(1.0, 6.6, -10.4), (2.6, 5.9, -11.6), (4.6, 6.6, -13.2), (5.4, 9.0, -14.6), (4.7, 11.6, -15.0)], [.6, .8, .74, .5, .04], (0, 1, .01))
for u, h_ in ((.34, .5), (.6, .4)): t, sd, o = TK.frame(u); H(ring(TK.r(u) * 1.06, .17, GOLD, tuple(TK.pos(u)), turn_to(t), 12, 5), 'c')
b.add('jaw', carved([[(0, 6.1, -13.2), (.5, 6.1, -13.1), (.4, 5.6, -13.0), (0, 5.5, -12.9)], [(0, 6.1, -11.0), (1.0, 6.2, -10.9), (.9, 5.3, -10.8), (0, 5.0, -10.7)], [(0, 6.3, -7.6), (1.9, 6.4, -7.4), (1.7, 5.2, -7.2), (0, 4.8, -7.0)]], [RSD, SNT], lambda i, j: 1 if j == 0 else 0, 30)); b.add('jaw', locks([((x, 5.3, z), (x * .15, -1, .5), (x, 0, -1), 2.0, .8, 0, i % 3) for i, (x, z) in enumerate(((0, -11.4), (.7, -10.4), (-.7, -10.4), (0, -9.6), (1.2, -8.8), (-1.2, -8.8), (0, -8.0)))], RST))
b.add2('ear', locks([((2.2, 11.4, -6.7), (.85, .7, .35), (0, .2, -1), 3.4, 2.0, .06, 1, .3), ((2.3, 11.5, -6.9), (.85, .7, .35), (0, .2, -1), 2.6, 1.2, .06, 2, .24)], RST))
# the spears
def spear(p, d, L, k, hot=False):
    p, d = Vector(p), Vector(d).normalized(); q = p + d * L; f = Vector((0, -.2, -1)); f = (f - d * f.dot(d)).normalized(); m = Matrix((d.cross(f), d, f)).transposed(); m = m if m.determinant() > 0 else Matrix((-d.cross(f), d, f)).transposed()
    return [(tube([p, p + d * L * .5, q], [.17 * k, .17 * k, .15 * k], (WOODL, WOOD)[int(L * 10) % 2], 5, 2, 1, V3), 'm'), (lathe([(.2 * k, -.7), (.27 * k, -.6), (.27 * k, .3), (.02, .4)], GOLDD, 6, tuple(q), m), 'm'), (plate([(0, .1 * k), (.62 * k, .9 * k), (.5 * k, 1.8 * k), (0, 4.0 * k), (-.5 * k, 1.8 * k), (-.62 * k, .9 * k)], .5 * k, EMBL if hot else GOLD, m, tuple(q), .6, 20, (0, 1.4 * k)), 'g' if hot else 'c')]
q = random.Random(7)
for row, (z, n, sp, L, sg) in enumerate(((-4.4, 7, 64, 5.6, 'spears'), (-2.2, 8, 72, 6.6, 'spears'), (.4, 7, 60, 6.0, 'spears'), (3.0, 6, 54, 5.0, 'spearsB'), (5.6, 5, 46, 3.8, 'spearsB'))):
    for i in range(n):
        a = math.radians(-sp + 2 * sp * i / (n - 1) + q.uniform(-4, 4)); lean = .22 + .16 * row + q.uniform(-.08, .08); d = Vector((math.sin(a), math.cos(a), lean)); top = Vector((math.sin(a) * 2.9, 10.6 - .55 * row + math.cos(a) * (3.4 - .28 * row), z)); ln = L * q.uniform(.75, 1.15) * (1 - .25 * abs(a)); [b.add(sg, sh, mt) for sh, mt in spear(top - d.normalized() * .8, d, ln, .9 - .05 * row, (i * 3 + row) % 7 == 2)]
b.add('spears', locks([(Vector((math.sin(a) * 2.2, 13.4 - 1.4 * abs(a) - .05 * i, -5.2 + .62 * i)), (math.sin(a) * .9, 1, .85), (0, .4, -1), 3.4, 1.0, -.12, i % 2, .4) for i in range(13) for a in (-.62 + .1 * (i % 2), -.2, .2, .62 - .1 * (i % 2))], BRI)); b.add('spearsB', locks([(Vector((math.sin(a) * 1.8, 12.6 - 1.2 * abs(a) - .26 * i, 2.6 + .62 * i)), (math.sin(a) * .8, 1, 1.1), (0, .4, -1), 2.8, .9, -.12, i % 2, .4) for i in range(9) for a in (-.5, 0, .5)], BRI))
for f, x, z, k in (('F', 3.0, -3.4, 1.1), ('B', 2.3, 5.6, 1.0)):
    h, kn, an = (Vector((x, 7.8, z)), Vector((x + .3, 4.1, z - 2.3)), Vector((x + .2, 1.3, z - .2))) if f == 'F' else (Vector((x, 7.6, z)), Vector((x + .2, 4.2, z - 2.4)), Vector((x + .1, 1.3, z + .5)))
    b.seg2('leg' + f, tuple(h)).seg2('shin' + f, tuple(kn), 'leg' + f); L1 = blob([tube([h + UP * .4, (h + kn) / 2 + Vector((.1, 0, -.3)), kn], [1.75 * k, 1.35 * k, .85 * k], RSK, 9, 5)], .28, 160, 2); b.add2('leg' + f, L1); b.add2('leg' + f, pelt(L1, 24, .85, lambda p: (0, -1, .45), lambda p: 1.9, lambda p, r_: 2 if r_ < .25 else 1 if r_ < .5 else 0, RST, 7, lambda p, n: n.x > -.5 and p.y > 4.4, .28, -.08))
    b.add2('shin' + f, tube([kn, kn.lerp(an, .6), an], [.88 * k, .62 * k, .74 * k], RSD, 8, 4)); b.add2('shin' + f, locks([(kn + Vector((dx, -.4, dz)), (dx * .3, -1, dz * .4), (dx, 0, dz), 2.0, 1.0, 0, i % 3) for i, (dx, dz) in enumerate(((.6, -.5), (-.5, -.6), (0, -.8), (.8, .3), (0, .8), (-.6, .5)))], RST))
    b.add2('shin' + f, lathe([(.86 * k, 1.5), (.98 * k, 1.35), (1.06 * k, .05), (.9 * k, 0)], IRON, 8, (an.x, 0, an.z - .1), None, 30)); b.add2('shin' + f, ring(.92 * k, .16, GOLD, (an.x, 1.5, an.z - .1), None, 10, 4), 'c')
b.add('tail', tube([(0, 9.2, 8.0), (0, 10.0, 9.4), (.3, 9.4, 10.6), (.1, 8.4, 11.0)], [.4, .3, .24, .2], RSK, 6, 8)); b.add('tail', locks([((.1, 8.6, 11.0), (dx, -1, dz), (dx, 0, dz + .1), 1.8, .8, 0, i) for i, (dx, dz) in enumerate(((.2, .4), (-.3, .1), (.1, -.3)))], RST))
out['Spearback'] = b

if 'try' in sys.argv:
    for nm in [n for n in sys.argv[sys.argv.index('try') + 1:] if n in out]: view(nm, out[nm], dict(Grimhound=15.5, DreadRaven=25, Spearback=20)[nm])
    sys.exit()
finish(out, dict(Grimhound=15.5, DreadRaven=25, Spearback=20), sys.argv, BG)
