"""The Long Game's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_baize1.py [-- look back UsualSuspects]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from baize_kit import *
from baize_kit import _t
out = {}

# ------------------------------------------------------------------ Usual Suspects: three cups that shuffle themselves. One of them has the ball. None of them will say
b = Asset('UsualSuspects'); FUZZ = _t('#1c1226', '#54406c'); SHOE = _t('#8e0e1c', '#ff5a48')
for i, nm in enumerate('ABC'):
    x = (i - 1) * 6.3; lean = (-5, 4, 6)[i]
    b.seg('sus' + nm, (x, 0, 0)).seg('cup' + nm, (x, 4.4, 1.6), 'sus' + nm).seg('eyes' + nm, (x, 2.5, -1.6), 'sus' + nm); [b.seg(f'shoe{nm}{s}', (x + q * 1.05, .7, .2), 'sus' + nm) for s, q in (('R', 1), ('L', -1))]
    b.add('sus' + nm, blob([ball((x, 2.7, 0), (2.25, 2.1, 2.05), FUZZ), ball((x, 3.9, 0), (1.8, 1.6, 1.7), FUZZ)], .22, 260, 3)); m = rot(9, 0, lean); adds(b, 'cup' + nm, cup((x, 3.0, .1), 3.15, 6.7, m, COPPER, BRASS, 18))
    P = P_((x, 3.0, .1), m); adds(b, 'cup' + nm, [s for k in range(8) for a in [k / 8 * math.tau + .39] for s in [plate(DIAM, .1, BRASS, m @ rot(0, math.degrees(a), 0) @ rot(5, 0, 0) @ Matrix.Diagonal((.5, .62, 1)), tuple(P(-math.sin(a) * 2.5, 2.0, -math.cos(a) * 2.5)), .5)]])
    for s, q in (('R', 1), ('L', -1)):
        b.add('eyes' + nm, ball((x + q * .92, 2.35, -1.82), (.7, .8, .42), '#e8860c', rot(0, q * -14, 0), 2), 'g'); b.add('eyes' + nm, ball((x + q * .84, 2.35, -2.2), (.2, .5, .14), INKC, rot(0, q * -14, 0), 1))
        b.add(f'shoe{nm}{s}', ball((x + q * 1.15, .55, -.7), (.95, .56, 1.35), SHOE, rot(0, q * -12, 0), 2)); b.add(f'shoe{nm}{s}', ball((x + q * 1.15, .2, -.7), (1.0, .2, 1.42), IVORY, rot(0, q * -12, 0), 1))
RB = ball((0, 1.7, 2.7), 1.3, SHOE, None, 2); b.add('susB', RB); [b.add('susB', ring(1.32, .07, IVORY, (0, 1.7, 2.7), m_, 14, 3)) for m_ in (rot(70, 20, 0), rot(-20, 0, 70))] # there it is
out['UsualSuspects'] = b

# ------------------------------------------------------------------ Domino Effect: nine tiles in single file. If the first one trips, everybody goes
b = Asset('DominoEffect'); TILES = 'ABCDEFGHI'; NUM = ((0, 4), (5, 4), (4, 6), (6, 1), (1, 3), (3, 5), (5, 2), (2, 6), (6, 1))
for i, nm in enumerate(TILES):
    k = .92 ** i; w, h, d = 6.4 * k, 12.6 * k, 1.75 * (.96 ** i); z = -10.4 + 3.05 * i - .02 * i * i; x = 1.7 * math.sin(i * .72) * min(1, i / 2); b.seg('tile' + nm, (x, 0, z + d / 2)); m = rot(0, -14 * math.cos(i * .72) * min(1, i / 3), 0)
    adds(b, 'tile' + nm, domino((x, 0, z), w, h, d, *NUM[i], m, sides=9 if i else 11, bevel=.16))
    if i == 0:
        for q, sg in ((1, 'R'), (-1, 'L')):
            b.seg('brow' + sg, (q * 1.7, 11.0, z - 1.0), 'tileA'); b.add('tileA', lathe([(1.05, 0), (.98, .12), (.02, .14)], INKC, 14, (q * 1.62, 9.0, z - .87), rot(-90, 0, 0), 60)); b.add('tileA', ball((q * 1.62 - .3, 9.36, z - 1.0), (.3, .3, .1), '#ffffff', None, 1)); b.add('brow' + sg, box((q * 1.75, 10.9, z - 1.0), (2.1, .42, .34), INKC, rot(0, 0, q * -9), .1))
        b.seg('mouth', (0, 5.4, z - .9), 'tileA'); b.add('mouth', ball((0, 5.1, z - .86), (.62, .72, .14), INKC, None, 2))
out['DominoEffect'] = b

# ------------------------------------------------------------------ Card Shark: swims a hand above the cloth. Every fin is a hand of cards, and it is a very good hand
b = Asset('CardShark').seg('body', (0, 7.4, 0)).seg('head', (0, 7.4, -5.4), 'body').seg('jaw', (0, 5.9, -6.6), 'head').seg('tailA', (0, 7.5, 5.0), 'body').seg('tailB', (0, 7.7, 10.2), 'tailA').seg('fin', (0, 7.9, 14.4), 'tailB')
for i in range(5): b.seg(f'back{i + 1}', (0, 9.6, 1.4), 'body')
for i in range(3): b.seg2(f'pec{i + 1}', (3.0, 5.9, -2.6), 'body')
def hide(p, n): # blue above, ivory below, the lattice of a card's back between
    k = smooth(-.34, -.1, n[1] + .04 * math.sin(p[2] * 1.4)); c = BLUEB(p, n); return mix(CARDW(p, n), c, k)
def hull_(z0, z1, n=10, seg=14):
    """The shark's skin from z0 to z1: a long drop, pointed in front, narrow before the tail."""
    R = []; T = [(-13.4, .1, .1, 7.3), (-12.9, .75, .5, 7.35), (-11.4, 1.7, 1.15, 7.45), (-9.2, 2.65, 1.95, 7.5), (-6.0, 3.35, 2.75, 7.45), (-2.0, 3.55, 3.05, 7.4), (2.0, 3.15, 2.8, 7.4), (6.0, 2.3, 2.15, 7.5), (10.0, 1.35, 1.35, 7.7), (14.0, .72, .8, 7.95), (15.2, .5, .6, 8.0)]
    def at(z):
        for a, c in zip(T, T[1:]):
            if a[0] <= z <= c[0]: u = (z - a[0]) / (c[0] - a[0]); return [a[i] + (c[i] - a[i]) * u for i in range(4)]
        return T[-1]
    for i in range(n + 1): z, w, h, y = at(z0 + (z1 - z0) * i / n); R.append([(w * math.cos(a), y + h * math.sin(a) * (1 if math.sin(a) > 0 else .92), z) for a in [j / seg * math.tau for j in range(seg)]])
    return loft(R, hide, 80), at
SK, AT = hull_(-6.2, 5.6, 9); b.add('body', SK); b.add('head', hull_(-13.4, -5.6, 9)[0]); b.add('tailA', hull_(4.8, 10.8, 5)[0]); b.add('tailB', hull_(10.0, 15.2, 4)[0])
def on(a, z, up=.06): _, w, h, y = AT(z); return Vector(((w + up) * math.cos(a), y + (h + up) * math.sin(a), z))
def lattice(sg, zs, rows, r):
    for j, z in enumerate(zs):
        for a in rows[j % 2]:
            a = math.radians(a); p = on(a, z, .05); nrm = (on(a, z, 1.05) - p).normalized(); t = (on(a, z + .5) - on(a, z - .5)).normalized(); s = t.cross(nrm).normalized(); mt_ = Matrix((t, s, -nrm)).transposed(); k = r * AT(z)[2] / 3; b.add(sg, mark(DIAM, tuple(p), mt_, k, CARDW))
ROW = ((90, 38, 142, 2, 178), (64, 116, 18, 162)); lattice('body', [-4.6 + 1.7 * i for i in range(6)], ROW, .62); lattice('head', [-10.0, -8.3, -6.6], ROW, .6); lattice('tailA', [6.2, 7.8, 9.4], ROW, .72); lattice('tailB', [11.0, 12.6], ROW, .8)
# a face that has seen your cards
for q, sg in ((1, 'R'), (-1, 'L')):
    p = on(math.radians(90 - q * 66), -9.6, .02); b.add('head', ball(tuple(p), (.34, .7, .74), IVORY, rot(0, q * -16, 0), 2)); b.add('head', ball(tuple(p + Vector((q * .24, 0, -.08))), (.22, .46, .48), INKC, rot(0, q * -16, 0), 2)); b.add('head', ball(tuple(p + Vector((q * .46, .2, -.26))), .13, '#ffffff', sub=1)); b.add('head', tube([tuple(p + Vector((q * .1, .82, .9))), tuple(p + Vector((q * .3, .72, 0))), tuple(p + Vector((q * .1, .34, -.95)))], [.1, .26, .1], BLUED, 5, 5))
    for i in range(4): z = -5.0 + .85 * i; b.add('body', tube([tuple(on(math.radians(90 - q * 72), z, .02)), tuple(on(math.radians(90 - q * 92), z + .2, .05)), tuple(on(math.radians(90 - q * 112), z, .02))], [.05, .17, .05], BLUED, 4, 5))
# the mouth: a wide dark grin below the snout, and in it a row of card corners
b.add('head', blob([ball((0, 5.95, -8.4), (2.1, .55, 2.3), EBONY3)], .2, 160, 2))
b.add('jaw', loft([[(w * math.cos(a), y + h * math.sin(a), z) for a in [j / 12 * math.tau for j in range(12)]] for z, w, h, y in ((-11.0, .5, .2, 5.35), (-10.4, 1.35, .42, 5.2), (-9.0, 1.95, .66, 5.0), (-7.4, 2.3, .85, 5.0), (-5.8, 2.4, 1.0, 5.2))], CARDW, 70))
for q in (1, -1):
    for i in range(5): u = i / 4; x, z = q * (.35 + 1.75 * u ** .8), -11.2 + 3.4 * u ** 1.5; b.add('head', plate([(-.36, 0), (.36, 0), (0, -.95)], .14, IVORY, rot(0, q * (20 + 46 * u), 0), (x, 6.35 - .1 * u, z))); i % 2 or b.add('jaw', plate([(-.32, 0), (.32, 0), (0, .8)], .14, IVORY, rot(0, q * (20 + 46 * u), 0), (x * .92, 5.4, z + .5)))
# five cards held up as a back fin, three as each side fin, a pair for a tail
for i in range(5): a = -46 + 23 * i; m = rot(0, 90, 0) @ rot(0, 0, a); c = Vector((.14 * (i - 2), 9.4, 1.6)) + rot(-a, 0, 0) @ Vector((0, 4.3, 0)); adds(b, f'back{i + 1}', card(tuple(c), 4.7, m, 'shdcs'[i], BLUEB, None, .15, .27))
for i in range(3):
    for q, sg in ((1, 'R'), (-1, 'L')):
        a = 6 + 26 * i; d = Vector((q * math.cos(math.radians(a)), -.34, math.sin(math.radians(a)))).normalized(); u = Vector((0, 1, 0)) - d * d.y; u.normalize(); s = d.cross(u); m = Matrix((s, d, s.cross(d))).transposed(); m = m if (m @ Vector((0, 0, -1))).y > 0 else m @ rot(0, 180, 0); c = Vector((q * 2.5, 5.7 - .14 * i, -2.4 + .5 * i)) + d * 3.9; adds(b, f'pec{i + 1}{sg}', card(tuple(c), 4.0, m, 'dch'[i], BLUEB, None, .14, .27))
for a, L, k in ((-28, 4.6, 's'), (-58, 4.3, 'h'), (-140, 3.7, 'd')): c = Vector((.12 if k == 'h' else -.06, 8.0, 14.2)) + rot(a, 0, 0) @ Vector((0, L, 0)); c.z = 14.2 + abs(c.z - 14.2); adds(b, 'fin', card(tuple(c), 4.1 if k != 'd' else 3.5, rot(0, 90, 0) @ rot(0, 0, a), k, BLUEB, None, .14, .27))
out['CardShark'] = b
finish(out, dict(UsualSuspects=13, DominoEffect=19, CardShark=20), sys.argv, (.10, .24, .17))
