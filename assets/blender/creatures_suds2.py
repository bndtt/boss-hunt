"""Sudsea's two strongest, and its boss out of creatures_suds_boss.py.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_suds2.py [-- look back MolarBear]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from suds_kit import *
from suds_kit import _t
out = {}
BG = (.36, .68, .68)
TOWC, TOWW, TOWN, TOWS, PEGW, PEGD = _t('#c44420', '#ffa468'), _t('#ccb49c', '#fbf0dc'), _t('#0c5470', '#48b0c0'), _t('#c8880c', '#ffdc58'), grain('#9c6430', '#f0c080', 1.4), grain('#7c4820', '#d09858', 1.4)

# ------------------------------------------------------------------ Terry Dactyl: sixty-six million years old and still not dry
t = Asset('TerryDactyl'); Y = 12.0; t.seg('body', (0, Y, 0)).seg('neck', (0, Y + .9, -3.0), 'body').seg('head', (0, Y + 4.6, -5.6), 'neck').seg('jaw', (0, Y + 4.7, -5.6), 'head').seg('tail', (0, Y - .3, 4.2), 'body').seg2('wing', (1.5, Y + 1.5, -1.0), 'body').seg2('tip', (9.4, Y + 6.2, -1.6), 'wing').seg2('foot', (.95, Y - 1.4, 2.6), 'body')
# the body is a towel, rolled up and tied
for z0, z1, c in ((-3.9, -2.5, TOWC), (-2.5, -1.7, TOWW), (-1.7, .6, TOWC), (.6, 1.4, TOWW), (1.4, 3.4, TOWC), (3.4, 4.2, TOWN)):
    R_ = lambda z: 2.05 - .028 * (z - .2) ** 2; t.add('body', lathe([(R_(z0) - .05, z0), (R_((z0 + z1) / 2), (z0 + z1) / 2), (R_(z1) - .05, z1)], c, 22, (0, Y, 0), rot(90, 0, 0), 70))
for z, s in ((-3.9, -1), (4.2, 1)): # the spiral at both ends
    P = [(math.cos(a) * r, Y + math.sin(a) * r, z + s * .06) for a, r in [(u / 40 * 3.1 * math.tau, 1.68 * (1 - u / 40 * .9)) for u in range(41)]]; t.add('body', tube(P, [.26, .26, .2], TOWW, 5, 44, 1, V3)); t.add('body', faced((0, Y, z), 1.66, TOWN if s > 0 else TOWC, rot(0, 0 if s < 0 else 180, 0), 18, .06))
for z in (-2.1, 1.0): t.add('body', ring(2.06, .2, MINT, (0, Y, z), rot(90, 0, 0), 24, 5))
NK = Limb([(0, Y + .3, -2.6), (0, Y + 1.4, -4.2), (0, Y + 3.2, -4.9), (0, Y + 5.0, -5.6)], [1.35, 1.0, .82, .9], (1, 0, 0))
us = [i / 8 for i in range(9)]
for i in range(8): t.add('neck', tube([tuple(NK.pos(us[i] - .012)), tuple(NK.pos(us[i] + .062)), tuple(NK.pos(us[i + 1] + .012))], [NK.r(us[i]) * 1.02, NK.r(us[i] + .06) * 1.06, NK.r(us[i + 1])], TOWW if i % 2 else TOWC, 12, 3, 1, (1, 0, 0)))
# its head is a clothes peg: beak in front, crest behind, and the spring keeps the mouth shut, mostly
hm = Vector((0, Y + 5.1, -5.8))
def half_peg(up): # the profile in z/y, from the point of the beak to the end of the crest
    s = 1 if up else -1; O = [(-9.6, .06 * s), (-9.4, .34 * s), (-5.0, .72 * s), (-2.2, 1.0 * s), (-.4, 1.12 * s), (1.6, 1.5 * s), (6.0, 2.9 * s), (6.5, 2.7 * s), (6.4, 2.1 * s), (1.2, .5 * s), (.5, .22 * s), (-.5, .22 * s), (-1.1, .06 * s), (-2.4, .02 * s), (-2.9, .2 * s), (-3.6, .2 * s), (-4.1, .02 * s)]; return O if up else O[::-1]
Zy = Matrix((Vector((0, 0, 1)), Vector((0, 1, 0)), Vector((-1, 0, 0)))).transposed() # outline x -> z, y -> y
UPt, DNt = rot(3, 0, 0), rot(-2, 0, 0)
t.add('head', plate(half_peg(True), 1.7, PEGW, UPt @ Zy, tuple(hm), 0, 25, (-1.6, .6))); t.add('jaw', plate([(z, y) for z, y in half_peg(False)], 1.55, PEGD, DNt @ Zy, tuple(hm - Vector((0, .05, 0))), 0, 25, (-1.6, -.6)))
for x in (-.92, -.55, .55, .92): t.add('head', ring(.62, .15, CHROME, (x, hm.y, hm.z), rot(0, 0, 90), 14, 5), 'c')
for q in (1, -1):
    t.add('head', tube([(q * .95, hm.y + .55, hm.z - .2), (q * .98, hm.y + 1.0, hm.z - 1.6), (q * .5, hm.y + 1.15, hm.z - 1.9)], [.13] * 3, CHROME, 6, 5), 'c'); e = hm + UPt @ Vector((q * .86, .62, -2.0)); t.add('head', lathe([(.56, 0), (.56, .16), (.42, .26), (.02, .28)], IVOR, 14, tuple(e), rot(0, 0, -q * 90), 30)); t.add('head', ball(tuple(e + Vector((q * .28, .02, -.06))), (.16, .3, .3), INKS, None, 2)); t.add('head', ball(tuple(e + Vector((q * .42, .13, -.16))), .09, '#ffffff', None, 1), 'g'); t.add('head', tube([e + Vector((q * .1, .62, .5)), e + Vector((q * .28, .62, -.1)), e + Vector((q * .1, .4, -.75))], [.09, .16, .09], PEGD, 5, 4))
t.add('head', ball((0, hm.y - .1, hm.z + .1), (.8, .8, .8), TOWC, None, 2))
# the wings: a towel rail for a bone, and the washing on it
for q, sg in ((1, 'R'), (-1, 'L')):
    S0, S1, S2 = Vector((q * 1.4, Y + 1.5, -1.0)), Vector((q * 9.4, Y + 6.4, -1.8)), Vector((q * 18.0, Y + 4.4, 1.4)); t.add('wing' + sg, rod(S0, S1, .38, CHROME, 10), 'c'); t.add('wing' + sg, ball(tuple(S1), .72, CHROME, None, 2), 'c'); t.add('wing' + sg, ball(tuple(S0), .85, TOWW, None, 2)); t.add('tip' + sg, rod(S1, S2, .34, CHROME, 10, .26), 'c'); t.add('tip' + sg, ball(tuple(S2), .5, CHROME, None, 2), 'c'); t.segs['tip' + sg]['pivot'] = tuple(S1)
    def IN_(u, v, q=q): # from the shoulder to the elbow; hangs down and back in folds
        p = S0.lerp(S1, .1 + .89 * u); L = 6.3 + 1.3 * math.sin(math.pi * u); f = math.sin(u * math.tau * 2.5) * .42 * v; return p + Vector((q * .5 * v + f * .2, -L * v + .42 * (1 - v), .55 + 3.4 * v ** 1.4 + f))
    def OUT_(u, v, q=q):
        p = S1.lerp(S2, .02 + .94 * u); L = 7.6 - 3.6 * u; f = math.sin(u * math.tau * 2.5 + 1) * .42 * v; return p + Vector((q * (.4 + 1.5 * u) * v, -L * v + .38 * (1 - v), .5 + 3.0 * v ** 1.4 + f))
    B1 = [(0, .1, TOWC), (.1, .2, TOWW), (.2, .3, TOWC), (.3, .4, TOWW), (.4, .74, TOWC), (.74, .8, TOWW), (.8, .92, TOWN), (.92, 1, TOWW)]; B2 = [(0, .16, TOWC), (.16, .32, TOWW), (.32, .7, TOWC), (.7, .78, TOWW), (.78, .92, TOWN), (.92, 1, TOWW)]
    adds(t, 'wing' + sg, towel(IN_, B1, 10, .1, .9, TOWW, 14, 1)); adds(t, 'tip' + sg, towel(OUT_, B2, 10, .1, .9, TOWW, 14, 1))
    for u, A0, A1, s2 in ((.3, S0, S1, 'wing'), (.7, S0, S1, 'wing'), (.35, S1, S2, 'tip'), (.75, S1, S2, 'tip')): # pegs: smaller cousins
        p = A0.lerp(A1, u); [t.add(s2 + sg, box(tuple(p + Vector((0, -.3, z))), (.55, 1.9, .34), TOWS, rot(z * 16, 0, 0))) for z in (-.44, .5)]
    t.add('foot' + sg, tube([(q * .9, Y - 1.5, 2.4), (q * 1.2, Y - 2.8, 3.1), (q * 1.15, Y - 3.9, 2.7)], [.42, .28, .3], CHROME, 8, 6), 'c'); [t.add('foot' + sg, tube([(q * 1.15, Y - 3.8, 2.7), (q * 1.15 + x, Y - 4.5, 2.2 + z), (q * 1.15 + x * 1.5, Y - 4.3, 1.4 + z * 2)], [.26, .22, .08], CHROME, 6, 5), 'c') for x, z in ((-.5, 0), (0, -.15), (.5, 0))]
TL = lambda u, v: Vector(((u - .5) * (2.2 + 1.6 * v), Y - .2 - 1.1 * v + .25 * math.sin(u * 9), 3.9 + 4.4 * v)); adds(t, 'tail', towel(TL, [(0, .5, TOWC), (.5, .62, TOWW), (.62, .86, TOWN), (.86, 1, TOWW)], 6, .1, .8, TOWW, 8, 1))
out['TerryDactyl'] = t

# ------------------------------------------------------------------ Molar Bear: the white of its coat is enamel. Brushes twice a day, four minutes, all of it
b = Asset('MolarBear'); b.seg('body', (0, 12.5, 0)).seg('paste', (0, 19.5, 1), 'body').seg('neck', (0, 14.6, -7.0), 'body').seg('head', (0, 16.0, -9.6), 'neck').seg('jaw', (0, 14.0, -12.0), 'head').seg('brush', (0, 13.6, -14.4), 'head').seg2('ear', (2.3, 19.4, -9.6), 'head').seg('tail', (0, 13.6, 8.6), 'body')
for F_, z in (('F', -5.0), ('B', 5.4)): b.seg2('leg' + F_, (4.0, 9.6, z))
ENAM = lambda p, n: mix(mix(rgb('#948c84'), rgb('#e6dcc6'), .5 + .42 * n[1] - .14 * n[2]), rgb('#8cbcb4'), .5 * smooth(.1, -.8, n[1])); ROOT_ = _t('#c0a070', '#f4e2b4')
# the crown of a tooth: four cusps, a cross of valleys between them, waisted at the gum
cr = blob([box((0, 14.0, .2), (12.2, 7.6, 17.6), ENAM, None, 2.6)] + [ball((q * 3.2, 17.5, z), (3.1, 2.7, 3.7), ENAM, None, 3) for q in (1, -1) for z in (-4.3, 4.4)] + [ball((q * 3.7, 10.6, z), (3.4, 3.4, 3.6), ENAM, None, 3) for q in (1, -1) for z in (-4.7, 5.0)], .42, 3000, 5); b.add('body', cr, 'c')
for q in (1, -1):
    for F_, z in (('F', -5.0), ('B', 5.4)):
        sg = 'leg' + F_ + ('R' if q > 0 else 'L'); s = -1 if F_ == 'F' else 1; L_ = Limb([(q * 3.7, 11.6, z * .94), (q * 4.0, 8.6, z), (q * 4.15, 4.6, z + s * .1), (q * 4.2, 1.5, z - .1)], [2.0, 2.5, 1.95, 1.75], (1, 0, 0)); b.add(sg, blob([tube([tuple(L_.pos(u / 8)) for u in range(9)], [L_.r(u / 8) for u in range(9)], lambda p, n: mix(ROOT_(p, n), ENAM(p, n), smooth(3.4, 7.6, p[1] + .5 * math.sin(p[0] * 2.2 + p[2] * 2))), 14, 12, 1, (1, 0, 0)), ball((q * 4.2, 1.15, z - .75), (2.1, 1.15, 2.5), ROOT_, None, 3)], .3, 900, 2), 'c')
        for x in (-1.15, -.4, .4, 1.15): b.add(sg, tube([(q * 4.2 + x, 1.15, z - 2.75 + .1 * x * x), (q * 4.2 + x * 1.05, .75, z - 3.5 + .1 * x * x), (q * 4.2 + x * 1.05, .2, z - 3.75 + .1 * x * x)], [.34, .28, .06], TURQD, 6, 4), 'c')
NKK = blob([ball((0, 15.0, -7.4), (3.7, 3.6, 3.2), ENAM, None, 3), ball((0, 15.6, -9.4), (3.0, 3.0, 2.8), ENAM, None, 3)], .34, 700, 2); b.add('neck', NKK, 'c')
hd = blob([ball((0, 16.6, -10.8), (3.35, 3.0, 3.1), ENAM, None, 3), ball((0, 15.4, -13.3), (1.95, 1.6, 2.6), ENAM, None, 3), ball((1.7, 15.6, -11.8), (1.6, 1.7, 1.7), ENAM, None, 2), ball((-1.7, 15.6, -11.8), (1.6, 1.7, 1.7), ENAM, None, 2)], .26, 1500, 2); b.add('head', hd, 'c')
b.add('head', ball((0, 16.35, -15.6), (.95, .72, .62), INKS, None, 2), 'c'); b.add('head', ball((.3, 16.65, -16.02), (.2, .1, .1), '#ffffff', None, 1), 'g')
b.add('jaw', blob([ball((0, 13.75, -12.9), (1.65, .85, 2.3), ENAM, None, 2), ball((0, 14.0, -11.2), (1.9, 1.0, 1.6), ENAM, None, 2)], .22, 420, 2), 'c')
for x in (-1.05, -.35, .35, 1.05): z = -15.2 + .5 * abs(x) ** 1.6; b.add('head', box((x, 14.05, z), (.62, 1.1, .42), IVOR if x != 1.05 else SUN, rot(0, -x * 22, 0), .1), 'c') # one of them is gold
b.add('head', ball((0, 14.45, -13.4), (1.55, .6, 1.8), _t('#8c1c3c', '#e85c74'), None, 2))
for q, sg in ((1, 'R'), (-1, 'L')):
    e = Vector((q * 1.62, 17.35, -13.1)); b.add('head', ball(tuple(e), (.44, .52, .4), INKS, None, 2), 'c'); b.add('head', ball(tuple(e + Vector((q * .06, .2, -.34))), .15, '#ffffff', None, 1), 'g'); b.add('head', tube([(q * .9, 18.35, -13.0), (q * 1.8, 18.55, -12.7), (q * 2.5, 18.1, -12.1)], [.1, .26, .1], _t('#7c9c98', '#b8d0c8'), 6, 5))
    b.add('ear' + sg, ball((q * 2.5, 19.5, -9.9), (1.15, 1.2, .6), ENAM, rot(0, 0, -q * 24), 2), 'c'); b.add('ear' + sg, ball((q * 2.52, 19.5, -10.3), (.7, .75, .35), CORALL, rot(0, 0, -q * 24), 2))
b.add('tail', ball((0, 13.8, 9.2), (1.3, 1.3, 1.2), ENAM, None, 2), 'c')
# three-striped toothpaste, squeezed along its back in one go
PP = [(0, 0)]; SN = [(-3.6, -6.6), (3.4, -5.2), (-3.4, -2.6), (3.4, -.2), (-3.4, 2.2), (3.0, 4.2), (-1.6, 5.9), (.4, 6.3)];
from world_kit import tree_of
trb = tree_of(cr)
def top_(x, z): h_ = trb.ray_cast(B((x, 60, z)), Vector((0, 0, -1)), 90); return R(h_[0])[1] if h_[0] else 15
PT = catmull([(x, 0, z) for x, z in SN], 42); PT = [Vector((v.x, top_(v.x, v.z), v.z)) for v in PT]
for i in range(2): PT = [PT[0]] + [(PT[k - 1] + PT[k] * 2 + PT[k + 1]) / 4 for k in range(1, len(PT) - 1)] + [PT[-1]]
for off, col, r in ((-1.0, CORAL, .98), (0, IVOR, 1.12), (1.0, MINT, .98)):
    P = []
    for k, v in enumerate(PT): d_ = (PT[min(k + 1, len(PT) - 1)] - PT[max(k - 1, 0)]).normalized(); s_ = d_.cross(Vector((0, 1, 0))).normalized(); P.append(v + s_ * off + Vector((0, .62, 0)))
    b.add('paste', tube(P, [.3, r, r, r, r, r, r, r, r, .12], col, 7, 44, 1), 'c')
# and the brush, carried as other bears carry a salmon
put(b, 'brush', brush((.6, 13.75, -14.9), 19, CORAL, rot(-20, 0, 3), [IVOR, TURQ, IVOR], 1.5))
br = Vector((8.6, 16.6, -15.7)); adds(b, 'brush', [suds([(7.4, 16.4, -15.6, .9), (8.6, 16.8, -15.8, 1.15), (9.7, 16.3, -15.6, .8)], .22, 260)] + fizz([(6.6, 17.3, -15.4, .4), (9.4, 17.9, -15.9, .5), (10.4, 17.2, -15.3, .32), (8.0, 18.3, -15.3, .3)], 3))
out['MolarBear'] = b
exec(compile((pathlib.Path(__file__).parent / 'creatures_suds_boss.py').read_text(), 'creatures_suds_boss.py', 'exec'))
finish(out, dict(TerryDactyl=22, MolarBear=24, RubberDuchess=66), sys.argv, BG)
