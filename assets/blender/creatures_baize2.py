"""The Long Game's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_baize2.py [-- look back Knightmare]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from baize_kit import *
from baize_kit import _t
from world_kit import tree_of, Look, paint, stroke
out = {}

# ------------------------------------------------------------------ Knightmare: a chess knight that is never where you left it. Nobody has seen it move
b = Asset('Knightmare').seg('base', (0, .6, 0)).seg('neck', (0, 5.6, .8), 'base').seg('head', (0, 17.0, -.4), 'neck').seg('jaw', (0, 14.0, -2.6), 'head').seg2('ear', (1.2, 18.6, .2), 'head').seg('fog', (0, .6, 0)).seg('maneA', (0, 18.4, .8), 'head').seg('maneB', (0, 15.2, 3.4), 'neck').seg('maneC', (0, 10.6, 4.8), 'neck')
SMK, SMK2 = _t('#7fb49c', '#f2fff4', .34), _t('#4f8c78', '#b8ecd0', .34)
b.add('base', lathe([(.02, .5), (5.3, .5), (5.6, .9), (5.6, 2.0), (4.8, 2.5), (5.0, 3.1), (3.9, 3.9), (3.4, 5.0), (3.7, 5.4), (3.7, 5.9), (.02, 6.2)], EBONY, 26, hard=40)); b.add('base', lathe([(.02, .2), (5.0, .2), (5.1, .6), (.02, .6)], REDL, 22)); b.add('base', ring(5.62, .22, BRASS, (0, 1.45, 0), None, 26, 5)); b.add('base', ring(3.74, .26, BRASS, (0, 5.65, 0), None, 22, 5))
NK = [(0, 5.4, .9), (0, 8.8, 2.3), (0, 13.0, 2.2), (0, 17.0, -.2)]
b.add('neck', blob([tube(NK, [3.5, 3.4, 2.8, 2.2], EBONY, 14, 12, .72, (1, 0, 0)), ball((0, 8.0, -.6), (2.0, 3.0, 2.0), EBONY)], .22, 760, 3))
b.add('head', blob([tube([(0, 17.2, .6), (0, 15.6, -3.2), (0, 13.2, -7.2)], [2.5, 2.2, 1.5], EBONY, 14, 8, .74, (1, 0, 0)), ball((0, 14.5, -1.7), (1.65, 2.2, 2.2), EBONY), ball((0, 12.9, -7.5), (1.35, 1.25, 1.4), EBONY), ball((0, 16.9, -2.4), (1.9, .9, 1.4), EBONY)], .18, 900, 3)); b.add('jaw', blob([tube([(0, 13.0, -2.4), (0, 11.6, -5.0), (0, 10.9, -7.2)], [1.3, .95, .75], EBONY2, 9, 6, .8, (1, 0, 0))], .16, 220, 2))
b.add('jaw', box((0, 11.9, -5.6), (1.0, .2, 3.4), REDL, rot(24, 0, 0)))
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('head', tube([(q * 1.62, 16.9, -1.9), (q * 1.98, 16.1, -3.3), (q * 1.46, 15.2, -4.6)], [.05, .5, .05], '#ff2a18', 6, 6, .55, (q, .2, 0)), 'g'); b.add('head', tube([(q * 1.5, 17.7, -1.6), (q * 2.1, 16.8, -3.1), (q * 1.5, 15.7, -4.9)], [.12, .34, .08], EBONY2, 5, 6)); b.add('head', ball((q * .92, 13.5, -8.5), (.3, .42, .26), '#ff5a20', rot(0, q * -40, 0), 1), 'g')
    b.add('ear' + sg, plate([(-.75, 0), (-.85, 1.1), (-.1, 3.1), (.72, 1.2), (.7, 0)], .9, EBONY, rot(-6, q * -24, q * -12), (q * 1.2, 18.3, .3), .5)); b.add('ear' + sg, mark([(-.4, .3), (-.44, 1.1), (-.06, 2.3), (.36, 1.1), (.34, .3)], tuple(Vector((q * 1.2, 18.3, .3)) + rot(-6, q * -24, q * -12) @ Vector((0, 0, -.5))), rot(-6, q * -24, q * -12), 1, WINE))
    b.add('head', ball((q * 1.86, 14.4, -3.0), (.24, .62, .62), BRASS, None, 1)); b.add('head', beam((q * 1.72, 14.2, -3.4), (q * 1.42, 13.2, -5.7), .34, REDL)); b.add('head', beam((q * 1.8, 14.9, -2.6), (q * 1.55, 17.9, -.2), .34, REDL))
b.add('head', ring(1.62, .2, REDL, (0, 13.55, -5.9), rot(-64, 0, 0) @ Matrix.Diagonal((.86, 1, 1.0)), 14, 4))
b.add('head', box((0, 17.75, -2.5), (.9, .9, .24), BRASS, rot(30, 0, 0) @ rot(0, 0, 45)))
for i, (y, z, L, seg_, h) in enumerate(((19.2, -1.2, 2.2, 'maneA', 3.4), (19.2, .4, 4.0, 'maneA', 4.8), (18.4, 1.8, 5.6, 'maneA', 5.0), (17.0, 2.9, 6.8, 'maneB', 5.2), (15.2, 3.8, 7.6, 'maneB', 5.2), (13.2, 4.4, 7.8, 'maneB', 5.0), (11.2, 4.7, 7.4, 'maneC', 4.6), (9.2, 4.7, 6.4, 'maneC', 4.0), (7.4, 4.3, 4.8, 'maneC', 3.2))): # the mane is smoke, and it rises
    for k, x in enumerate((-.6, .6) if 0 < i < 8 else (0,)):
        w = 1 if k else -1; L_ = L * (1 - .2 * k); H_ = h * (1 - .26 * k); o = Vector((x, y - .5 * k, z)); q = lambda dx, u, v: tuple(o + Vector((dx * w, H_ * v, L_ * u))); b.add(seg_, tube([q(0, -.14, -.1), q(.5, .3, .02), q(.1, .66, .3), q(.9, .72, .66), q(.3, .96, 1.0)], [.7, 1.24, 1.05, .6, .03], (SMK, SMK2)[(i + k) % 2], 6, 10, .6, (1, 0, 0), 80))
UPV = Vector((0, 1, 0))
for i in range(9): # it stands on it, too
    a = i / 9 * math.tau; d = Vector((math.sin(a), 0, -math.cos(a))); s = Vector((-d.z, 0, d.x)); L = 1 + .22 * math.sin(i * 2.3); b.add('fog', tube([tuple(d * 3.6 + UPV * .5), tuple(d * 5.6 + UPV * .6 + s * .8), tuple(d * 7.2 * L + UPV * .45 + s * 2.6), tuple(d * 7.0 * L + UPV * .7 + s * 4.6), tuple(d * 5.8 * L + UPV * 1.5 + s * 5.4)], [.8, 1.15, .95, .6, .03], (SMK, SMK2)[i % 2], 6, 9, .55, (0, 1, 0), 80))
out['Knightmare'] = b

# ------------------------------------------------------------------ Kangaroll: a kangaroo of dice. Her pouch is the cup, and what comes out of it nobody can say beforehand
K = .87; b = Asset('Kangaroll').seg('hips', (0, 9.6, 3.4)).seg('chest', (0, 13.4, .4), 'hips').seg('head', (0, 19.4, -1.6), 'chest').seg2('ear', (1.5, 23.8, -1.6), 'head').seg2('arm', (3.8, 17.4, -1.6), 'chest').seg2('paw', (4.4, 14.6, -3.8), 'arm').seg('pouch', (0, 5.8, -2.6), 'hips').seg('joey', (0, 11.6, -4.6), 'pouch').seg('luck', (0, 13, -4.8), 'pouch').seg('tailA', (0, 7.4, 6.8), 'hips').seg('tailB', (0, 3.6, 12.4), 'tailA').seg('tailC', (0, 1.8, 18.2), 'tailB').seg2('thigh', (5.3, 10.4, 3.6)).seg2('shin', (5.7, 5.6, -1.6), 'thigh').seg2('foot', (5.7, 1.9, 5.6), 'shin')
RD, RD2, IV = _t('#a01022', '#ff5648'), _t('#6c0c1c', '#cc3436'), CARDW
adds(b, 'hips', die((0, 9.8, 2.8), 9.2, rot(-14, 0, 0), RD, IV, (0, 4, 4, 0, 5, 0))); adds(b, 'chest', die((0, 16.0, -.6), 6.6, rot(-7, 0, 0), RD, IV, (3, 6, 6, 0, 4, 0))); b.add('chest', box((0, 19.4, -1.4), (2.6, 2.4, 2.6), RD2, rot(-14, 0, 0), .4))
HM = rot(4, 0, 0); adds(b, 'head', die((0, 22.0, -2.6), 4.8, HM, RD, IV, (0, 0, 0, 1, 3, 0), (4.8, 4.4, 5.0))); b.add('head', box((0, 21.1, -6.3), (3.1, 2.7, 3.6), IV, HM, .5, 1.0, 50)); b.add('head', box((0, 21.9, -8.2), (1.7, 1.1, .7), INKC, HM, .2)); b.add('head', box((0, 20.5, -8.14), (1.7, .16, .1), INKC, HM))
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('head', ball((q * 1.62, 22.9, -5.0), (.62, .74, .4), INKC, rot(0, q * -24, 0), 2)); b.add('head', ball((q * 1.62 - .2, 23.2, -5.38), .2, '#ffffff', sub=1)); b.add('head', tube([(q * .8, 23.7, -5.2), (q * 1.7, 24.0, -5.2), (q * 2.3, 23.5, -4.8)], [.1, .26, .1], RD2, 5, 4)); b.add('head', mark(disc(.8, 10), (q * 2.46, 22.4, -2.7), rot(0, -90 * q, 0), 1, IV))
    em = rot(-4, q * -30, q * -13); b.add('ear' + sg, plate([(-.9, 0), (-1.15, 2.2), (-.55, 5.2), (0, 6.0), (.55, 5.2), (1.15, 2.2), (.9, 0)], .7, RD, em, (q * 1.5, 23.8, -1.6), 0, 50)); b.add('ear' + sg, mark([(-.5, .5), (-.7, 2.2), (0, 5.0), (.7, 2.2), (.5, .5)], tuple(Vector((q * 1.5, 23.8, -1.6)) + em @ Vector((0, 0, -.38))), em, 1, IV))
    am = turn_to((q * .1, -1, -.62)); adds(b, 'arm' + sg, die(tuple(Vector((q * 4.2, 17.2, -1.8)) + am @ Vector((0, 1.4, 0))), 2.2, am, RD, IV, (0, 0, 0, 0, 0, 0), (2.1, 4.4, 2.1))); pm = turn_to((q * -.1, .5, -1)); b.add('paw' + sg, box((q * 4.2, 15.0, -5.3), (1.7, 3.6, 1.7), RD2, pm, .3)); b.add('paw' + sg, box((q * 4.0, 16.0, -7.2), (2.1, 2.0, 1.9), IV, pm, .4)); [b.add('paw' + sg, box((q * 4.0 + dx, 16.5, -8.3), (.5, .5, 1.0), INKC, pm, .1)) for dx in (-.62, 0, .62)]
    tm = rot(-30, 0, 0); adds(b, 'thigh' + sg, die((q * 6.0, 8.6, 1.6), 5.6, tm, RD, IV, (0, (5 if q > 0 else 0), (0 if q > 0 else 5), 0, 0, 0), (3.2, 7.6, 6.2))); b.add('shin' + sg, box((q * 5.9, 3.9, 2.2), (2.3, 2.4, 9.4), RD2, rot(24, 0, 0), .4)); b.add('shin' + sg, box((q * 5.9, 1.9, 5.8), (2.6, 2.6, 2.6), RD, None, .5))
    b.add('foot' + sg, box((q * 5.9, .95, .9), (3.0, 1.9, 11.4), RD, None, .5)); [b.add('foot' + sg, box((q * 5.9 + dx, .8, -5.4), (.86, 1.5, 2.0), IV, None, .24)) for dx in (-1.0, 0, 1.0)]
for i, (y, z, s, a, sg) in enumerate(((7.0, 8.6, 5.2, -40, 'tailA'), (4.0, 12.6, 4.6, -26, 'tailA'), (2.6, 16.6, 4.0, -12, 'tailB'), (2.0, 20.2, 3.5, -2, 'tailB'), (2.1, 23.4, 3.0, 8, 'tailC'), (2.7, 26.0, 2.5, 18, 'tailC'))): adds(b, sg, die((0, y, z), s, rot(-a, 0, 0), (RD, IV)[i % 2], (IV, INKC)[i % 2], (0, (5, 4, 3, 2, 3, 1)[i], (5, 4, 3, 2, 3, 1)[i], (6, 5, 4, 3, 2, 1)[i], 1 if i == 5 else 0, 0)))
# the pouch: a leather dice cup, stitched, with a brass lip, and the little one in it
LEA, PM = _t('#1c1420', '#645068'), rot(-15, 0, 0); PO = Vector((0, 4.4, -3.0)); PP = P_(PO, PM)
b.add('pouch', lathe([(.02, 0), (2.9, 0), (3.3, .5), (3.5, 3.6), (4.0, 7.6), (4.2, 7.9), (3.7, 7.9), (3.3, 6.4), (.02, 6.2)], LEA, 20, tuple(PO), PM, 40)); b.add('pouch', ring(4.05, .34, BRASS, tuple(PP(0, 7.8, 0)), PM, 20, 5)); b.add('pouch', ring(3.45, .2, BRASS, tuple(PP(0, 1.1, 0)), PM, 20, 4)); [b.add('pouch', box(tuple(PP(math.sin(a) * 3.78, 5.4, -math.cos(a) * 3.78)), (.8, .24, .2), STITCH, PM @ rot(0, -math.degrees(a), 0))) for a in [i / 16 * math.tau for i in range(16)] if math.cos(a) > -.4]
adds(b, 'pouch', [mark(DIAM, tuple(PP(0, 3.4, -3.62)), PM, 1.5, BRASS)])
JM = PM @ rot(12, 14, 0); JC = tuple(PP(-.7, 9.0, -.6)); adds(b, 'joey', die(JC, 3.9, JM, IV, INKC, (0, 2, 3, 1, 4, 0))); JP = P_(JC, JM); adds(b, 'joey', [mark(disc(.46, 10), tuple(JP(q * .95, .55, -2.0)), JM, 1, INKC) for q in (1, -1)] + [mark(disc(.3, 8), tuple(JP(0, -.4, -2.0)), JM, 1, RD)])
for q in (1, -1): em = JM @ rot(0, q * -20, q * -16); b.add('joey', plate([(-.6, 0), (-.72, 1.4), (0, 3.5), (.72, 1.4), (.6, 0)], .5, IV, em, tuple(JP(q * 1.1, 1.8, .2)), 0, 50)); b.add('joey', mark([(-.34, .3), (-.4, 1.4), (0, 2.8), (.4, 1.4), (.34, .3)], tuple(JP(q * 1.1, 1.8, .2) + em @ Vector((0, 0, -.28))), em, 1, RD))
adds(b, 'luck', die(tuple(PP(2.0, 8.7, -1.0)), 2.2, PM @ rot(20, 30, 30), RD, IV, (4, 2, 3, 5, 1, 0))); adds(b, 'luck', die(tuple(PP(1.0, 8.4, 1.9)), 2.2, PM @ rot(-20, 50, 10), IV, INKC, (4, 2, 3, 5, 1, 0)))
for g_ in b.segs.values(): # built a little too large
    g_['pivot'] = tuple(x * K for x in g_['pivot'])
    for ss in g_['mats'].values():
        for sh in ss:
            for v in sh.bm.verts: v.co *= K
            sh.color = (lambda p, n, c=sh.color: c(tuple(x / K for x in p), n))
out['Kangaroll'] = b

# ------------------------------------------------------------------ Nobody: the player. There is a chair, a coat, a pair of gloves and some reading glasses. Nobody has never lost a game
b = Asset('Nobody').seg('chair', (0, 18, 1)).seg('coat', (0, 25, 5), 'chair').seg('collar', (0, 43.5, 2), 'coat').seg('specs', (0, 53.2, -3.6), 'collar').seg2('brow', (4.2, 57.6, -4.4), 'collar').seg2('arm', (12.6, 40.4, 3.4), 'coat').seg2('fore', (18.4, 34.4, -5.4), 'arm').seg('handR', (13.6, 41.6, -17.4), 'foreR').seg('handL', (-19.4, 37.6, -16.6), 'foreL').seg('queen', (10.4, 47.6, -20.4), 'handR').seg2('knee', (5.4, 26.0, -13.4), 'chair').seg('lamp', (-19, 30, 17), 'chair').seg('shade', (-17.4, 61.4, -7.6), 'lamp')
for i in range(4): b.seg(f'tap{i + 1}', (-22.6 + 2.1 * i, 37.9, -19.6 - .5 * math.sin(i / 3 * math.pi)), 'handL')
for F_, z, kz in (('F', -10.6, -14.6), ('B', 12.6, 16.6)): b.seg2('leg' + F_, (15.4, 15.4, z)); b.seg2('shin' + F_, (17.6, 9.4, kz), 'leg' + F_)
def nails(sg, pts, r=.5): [b.add(sg, ball(tuple(p), r, BRASS, sub=1)) for p in pts]
# the chair
b.add('chair', box((0, 19.6, 1), (41, 7.4, 31), OXBL, None, 1.2, 1.0, 50)); b.add('chair', box((0, 15.6, 1), (42, 1.8, 32), MAHOG, None, .5)); b.add('chair', blob([box((0, 25.4, -2.4), (28, 4.4, 27), OXBL, None, 2.0)], .7, 420, 6)); nails('chair', [(-18.6 + 3.1 * i, 17.6, -14.7) for i in range(13)])
def back_z(x, y): return 11.4 - 2.0 * abs(math.cos(math.pi * (x / 7.2 + y / 8.4))) ** .7 * abs(math.cos(math.pi * (x / 7.2 - y / 8.4))) ** .7 # buttoned leather
TOP = lambda x: 55.0 + 5.4 * math.cos(x / 19.5 * math.pi / 2) ** .8 if abs(x) < 19.5 else 55.0
rows = [];
for j in range(25): u = j / 24; rows.append([Vector((x, 24 + (TOP(x) - 24) * u, back_z(x, 24 + (TOP(x) - 24) * u) + 1.6 * smooth(.92, 1, u) + 1.6 * smooth(17, 19.5, abs(x)))) for x in [-19.5 + 39 * i / 26 for i in range(27)]])
def leather(p, n): d = (11.4 - p[2]) / 2.0; return mix(rgb('#4a0c12'), OXBL(p, n), smooth(-.05, .5, d))
b.add('chair', grid(rows, leather, 70, (0, 0, -1)))
for i in range(-3, 4):
    for j in range(5, 15): # brass buttons where the leather is pulled in
        x, y = 7.2 * i / 2, 8.4 * j / 2
        if (i + j) % 2 == 1 and abs(x) < 17 and 34 < y < TOP(x) - 1.4: b.add('chair', ball((x, y, 11.1), (.72, .72, .4), BRASS, sub=1))
b.add('chair', plate([(-19.5, 17)] + [(19.5, 17)] + [(19.5 - 39 * i / 16, TOP(19.5 - 39 * i / 16)) for i in range(17)], 5.4, OXBL2, None, (0, 0, 15.6), 0, 40)); CR = [(x, TOP(x) + .8, 14.4) for x in [-20 + 40 * i / 8 for i in range(9)]]; [b.add('chair', mark(DIAM, (x, y, 18.34), rot(0, 180, 0), 2.3, BRASS)) for y in (24, 32, 40, 48) for x in ((-12, 0, 12) if y in (24, 40) else (-6, 6))]; nails('chair', [(x, y, 18.3) for x in (-18, 18) for y in range(20, 55, 4)] + [(x, TOP(x) - 1.6, 18.3) for x in range(-14, 15, 4)] + [(x, 18.8, 18.3) for x in range(-14, 15, 4)], .6)
b.add('chair', tube(CR, [1.6] * 9, MAHOG, 8, 20, 1, V3))
for q in (1, -1): # wings and arms
    W_ = [(13, 33), (1, 34), (-3.4, 38.6), (-4.4, 45), (-2.6, 51.4), (3, 55.4), (13, 56.4)]; b.add('chair', plate([(-z, y) for z, y in W_], 3.8, OXBL, rot(0, 90, 0) @ rot(0, 0, 0), (q * 20.4, 0, 0), 0, 50)); nails('chair', [catmull([(q * 20.4, y, z - .1) for z, y in W_[1:6]], 11)[i] + Vector((0, 0, -.2)) for i in range(12)], .56)
    b.add('chair', box((q * 20.4, 25.6, -.4), (6.6, 13, 28), OXBL, None, 1.0, 1.0, 50)); b.add('chair', lathe([(.02, -15.2), (4.4, -15.2), (4.9, -14.6), (4.9, 13), (.02, 13)], OXBL, 18, (q * 21.4, 32.2, -.4), rot(90, 0, 0), 50)); FR = Vector((q * 21.4, 32.2, -15.7)); b.add('chair', ring(3.9, .42, BRASS, tuple(FR), rot(90, 0, 0), 18, 5)); b.add('chair', lathe([(2.6, 0), (2.3, .5), (.02, .8)], MAHOG, 12, tuple(FR), rot(-90, 0, 0), 40)); b.add('chair', ball(tuple(FR + Vector((0, 0, -.8))), (.9, .9, .5), BRASS, None, 1)); nails('chair', [(q * (18.0 + 0 * i), 20 + 2.6 * i, -14.9) for i in range(4)] + [(q * 23.0, 20 + 2.6 * i, -14.9) for i in range(4)])
    adds(b, 'chair', piece('pawn', (q * 19.8, 55.4, 14.6), 7.4, MAHOG, BRASS, 11))
    for F_, z, kz, s in (('F', -10.6, -14.6, -1), ('B', 12.6, 16.6, 1)): # lion's legs, with elbows
        x = q * 15.4; sg = 'RL'[q < 0]; b.add('leg' + F_ + sg, blob([ball((x, 15.0, z), (3.3, 2.8, 3.3), MAHOG), tube([(x, 15, z), (x + q * 1.8, 12.4, z + s * 3.0), (x + q * 2.2, 9.0, z + s * 4.0)], [3.0, 2.7, 1.9], MAHOG, 10, 6)], .4, 300, 3)); kx = q * 17.6; b.add('shin' + F_ + sg, blob([tube([(kx, 10.0, kz), (kx - q * .4, 6.0, kz - s * 2.0), (kx, 2.6, kz - s * 2.4)], [2.0, 1.5, 1.7], MAHOG, 10, 6), ball((kx, 1.7, kz - s * 2.4 - 1.0), (2.6, 1.7, 3.0), MAHOG)] + [ball((kx + dx, 1.15, kz - s * 2.4 - 3.4 + abs(dx) * .3), (.86, 1.15, 1.3), MAHOG) for dx in (-1.7, 0, 1.7)], .3, 560, 3)); b.add('leg' + F_ + sg, ring(2.5, .5, BRASS, (x + q * 1.5, 12.6, z + s * 2.7), rot(s * 50, 0, 0), 12, 5)); [b.add('shin' + F_ + sg, tube([(kx + dx, 1.3, kz - s * 2.4 - 4.2), (kx + dx, 1.0, kz - s * 2.4 - 5.2), (kx + dx, .2, kz - s * 2.4 - 5.6)], [.42, .34, .05], BRASS, 5, 3, 1, (1, 0, 0))) for dx in (-1.7, 0, 1.7)]
b.add('chair', plate([(-6.4, 0), (-5.6, 2.8), (-3.8, 1.4), (-2.4, 3.9), (0, 1.8), (2.4, 3.9), (3.8, 1.4), (5.6, 2.8), (6.4, 0)][::-1], 1.8, MAHOG, None, (0, 60.6, 14.4), 0, 30)); [b.add('chair', ball((x, 60.6 + y, 14.4), .62, BRASS, sub=1)) for x, y in ((-5.6, 3.0), (-2.4, 4.1), (2.4, 4.1), (5.6, 3.0))]; b.add('chair', ball((0, 61.4, 13.4), (1.3, 1.3, .8), REDL, None, 1))
# the dressing gown
ROBE, ROBE2, CRAV = _t('#0a3426', '#2f8a66'), _t('#062218', '#1c6048'), _t('#d8c8a4', '#fffef6', .32)
b.add('coat', blob([ball((0, 33, 4.6), (11.0, 11.6, 7.0), ROBE), ball((0, 39.6, 4.4), (12.2, 5.0, 5.8), ROBE), ball((11.2, 40.2, 4.0), (4.4, 4.2, 4.8), ROBE), ball((-11.2, 40.2, 4.0), (4.4, 4.2, 4.8), ROBE), ball((0, 25.5, 1.0), (11.4, 4.0, 9.0), ROBE)], .55, 1300, 4)); CT = tree_of(b.segs['coat']['mats']['m'][0]); L0 = Look((0, 36, -8))
def lay(outline, col, lift): return paint(outline, L0, CT, col, lift, 1.6)
b.add('coat', lay([(-3.4, 7.6), (3.4, 7.6), (2.6, 0), (.4, -8.4), (-.4, -8.4), (-2.6, 0)], CRAV, .12))
for q in (1, -1): # a wide shawl collar with a brass cord round it
    b.add('coat', lay([(q * 2.6, 8.2), (q * 6.6, 8.0), (q * 8.0, 5.0), (q * 7.2, .8), (q * 4.2, -5.4), (q * .5, -10.2), (q * 1.4, -4.6), (q * 2.4, 1.4)], EBONY2, .34)); E_ = [L0.hit(CT, q * x, y) + Vector((0, .1, -.55)) for x, y in ((6.6, 7.6), (8.0, 5.0), (7.2, .8), (4.2, -5.4), (.6, -10.0))]; b.add('coat', tube([tuple(p) for p in E_], [.36] * 5, BRASS, 5, 12))
    for x, y in ((5.2, 5.6), (5.4, 2.4), (4.4, -.6), (3.2, -3.8)): b.add('coat', mark(DIAM, tuple(L0.hit(CT, q * x, y) + Vector((0, .1, -.62))), rot(0, q * 12, 0), .8, BRASS))
    b.add('collar', tube([(q * 1.0, 42.6, -2.8), (q * 4.4, 43.6, -1.6), (q * 5.6, 44.6, 2.6), (q * 3.6, 45.4, 6.8), (0, 45.6, 7.8)], [1.5, 1.7, 1.7, 1.7, 1.7], EBONY2, 8, 12))
b.add('collar', lathe([(4.7, 41.6), (4.9, 43.6), (4.5, 46.6), (4.2, 46.6), (4.2, 44.2), (.02, 44.0)], lambda p, n: CRAV(p, n) if p[1] > 44.6 or math.hypot(p[0], p[2] - 2.2) > 4.3 else EBONY3(p, n), 18, (0, 0, 2.2), None, 40)); [b.add('collar', ring(4.6, .42, CRAV, (0, y, 2.2), rot(4, 0, 2 * i), 18, 5)) for i, y in enumerate((43.4, 44.6, 45.8))]
for i, (y, w, z) in enumerate(((42.2, 2.7, -3.4), (39.6, 3.2, -4.0), (36.8, 2.7, -4.4))): b.add('collar', grid([[Vector((w * k * u, y - 2.6 * k + .3 * math.sin(u * 7), z - .9 * k - .5 * math.cos(u * 9.4) * k)) for u in [j / 9 * 2 - 1 for j in range(10)]] for k in (.12, .6, 1.0)], CRAV, 60, (0, 0, -1)))
b.add('collar', lathe([(1.5, 0), (1.2, .5), (.02, .6)], BRASS, 10, (0, 42.6, -4.0), rot(-90, 0, 0), 50)); b.add('collar', mark(DIAM, (0, 42.6, -4.7), None, 1.1, REDL))
b.add('coat', ring(10.6, .8, BRASS, (0, 28.2, 2.4), rot(-4, 0, 0) @ Matrix.Diagonal((1, 1, .86)), 22, 6)); b.add('coat', ball((0, 27.8, -7.2), (1.5, 1.2, 1.0), BRASS, None, 1))
for q, L in ((1, 9.6), (-1, 7.8)): b.add('coat', tube([(q * .4, 27.8, -7.4), (q * 1.5, 25.2, -11.6), (q * 1.3, 26 - L, -15.8)], [.4, .4, .36], BRASS, 5, 6)); b.add('coat', lathe([(.02, 1.2), (.9, .8), (.8, 0), (1.15, -2.8), (.02, -2.8)], BRASS, 9, (q * 1.3, 25.4 - L, -15.8), None, 40))
# what there is of the face
for q in (1, -1): b.add('specs', ring(3.5, .5, BRASS, (q * 4.4, 53.2, -4.4), rot(90, 0, 0), 22, 6)); b.add('specs', lathe([(3.4, 0), (.02, .3)], lambda p, n: mix(rgb('#bfe8cc'), rgb('#f6fff0'), smooth(-.4, .8, math.sin((p[0] + p[1]) * .7))), 20, (q * 4.4, 53.2, -4.3), rot(-90, 0, 0))); b.add('specs', tube([(q * 7.8, 53.6, -4.2), (q * 8.4, 53.6, 0), (q * 8.2, 52.6, 5.0), (q * 7.8, 50.8, 6.6)], [.36, .34, .34, .4], BRASS, 5, 8))
b.add('specs', tube([(-1.2, 53.8, -4.5), (0, 54.6, -4.9), (1.2, 53.8, -4.5)], [.42, .4, .42], BRASS, 6, 5))
HAIR = _t('#c8b490', '#fffaf0', .34)
for q, sg in ((1, 'R'), (-1, 'L')):
    b.add('brow' + sg, blob([tube([(q * 1.7, 57.6, -4.6), (q * 4.4, 59.3, -5.0), (q * 8.2, 58.1, -3.8)], [.8, 1.25, .35], HAIR, 8, 8), ball((q * 3.6, 58.6, -5.2), (1.3, .9, .7), HAIR)], .22, 260, 1))
# arms, gloves
for sg, by in (('specs', (0, .4, -.4)), ('browR', (0, .7, -.4)), ('browL', (0, .7, -.4))): shift(b, sg, (0, 53.2, -3.6), 1.22, by)
GL = _t('#d4c09a', '#fff8e8', .32); SL = ROBE
b.add('armR', blob([tube([(12.4, 40.6, 3.6), (17.0, 37.6, .6), (18.6, 34.4, -5.4)], [4.5, 4.0, 3.5], SL, 11, 8)], .5, 420, 3)); b.add('foreR', blob([tube([(18.6, 34.8, -4.6), (20.8, 36.0, -10.6), (20.0, 39.4, -15.4)], [3.6, 3.3, 3.0], SL, 11, 8)], .45, 420, 3)); b.add('armL', blob([tube([(-12.4, 40.6, 3.6), (-17.2, 38.8, .6), (-19.4, 37.4, -4.6)], [4.5, 4.0, 3.5], SL, 11, 8)], .5, 420, 3)); b.add('foreL', blob([tube([(-19.4, 37.8, -4.0), (-20.2, 38.6, -9.6), (-19.6, 38.6, -14.6)], [3.6, 3.3, 3.0], SL, 11, 8)], .45, 420, 3))
def cuff(sg, at, d): m = turn_to(d); b.add(sg, lathe([(2.4, -.4), (3.5, -.4), (3.6, 2.0), (2.6, 2.1)], CARDW, 16, at, m, 40)); b.add(sg, ball(tuple(Vector(at) + m @ Vector((0, 1.0, -3.7))), .62, BRASS, sub=1))
cuff('foreR', (20.0, 39.4, -15.4), (-.3, .72, -.62)); cuff('foreL', (-19.6, 38.5, -14.4), (.05, -.06, -1)); [b.add('fore' + sg, ring(3.7, .5, BRASS, at, turn_to(d), 16, 5)) for sg, at, d in (('R', (20.1, 39.1, -15.1), (-.3, .72, -.62)), ('L', (-19.6, 38.6, -14.0), (.05, -.06, -1)))]
H = Vector((12.6, 43.4, -18.6)) # the right one holds the queen between finger and thumb
b.add('handR', blob([ball(tuple(H), (2.7, 3.2, 1.9), GL, rot(20, 14, 24)), tube([(14.0, 41.4, -17.0), tuple(H)], [2.1, 2.3], GL, 9, 3), tube([(12.6, 45.2, -19.6), (12.0, 48.6, -21.4), (10.4, 48.0, -22.4)], [1.25, 1.15, .95], GL, 8, 7), tube([(10.6, 43.0, -19.4), (8.4, 45.0, -21.0), (9.2, 47.2, -21.8)], [1.3, 1.2, .95], GL, 8, 7)] + [tube([(13.4 + .9 * i, 45.0 - .5 * i, -18.8 + .4 * i), (14.6 + 1.5 * i, 49.0 - .9 * i, -20.2 + .3 * i), (15.0 + 1.9 * i, 52.0 - 1.4 * i, -19.6)], [1.2, 1.1, .85], GL, 8, 7) for i in (0, 1, 2)], .3, 1200, 2, .2)); [b.add('handR', tube([(12.4 + dx, 42.2, -16.6 + .2 * dx), (12.0 + dx, 44.4, -16.5 + .2 * dx)], [.16, .1], STITCH, 4, 2)) for dx in (-.4, .7, 1.8)]
adds(b, 'queen', piece('queen', (10.0, 41.4, -22.4), 13.0, EBONY, BRASS, 16, rot(0, 0, 0)))
HL = Vector((-19.6, 38.2, -17.4)); b.add('handL', blob([ball(tuple(HL), (3.5, 1.7, 3.0), GL), tube([(-19.6, 38.5, -14.8), tuple(HL)], [2.2, 2.4], GL, 9, 3), tube([(-17.0, 38.0, -17.0), (-15.0, 37.0, -18.4), (-14.6, 36.2, -20.4)], [1.3, 1.2, .9], GL, 8, 6)], .3, 420, 2, .2)); [b.add('handL', tube([(-19.6 + dx, 39.9, -16.2), (-19.6 + dx * 1.1, 39.6, -18.6)], [.16, .1], STITCH, 4, 2)) for dx in (-1.4, 0, 1.4)]
for i in range(4): p = Vector((-22.6 + 2.1 * i, 37.9, -19.6 - .5 * math.sin(i / 3 * math.pi))); L = (4.2, 5.2, 5.4, 4.8)[i]; b.add(f'tap{i + 1}', blob([tube([tuple(p + Vector((0, .2, .7))), tuple(p + Vector((0, .9, -L * .5))), tuple(p + Vector((0, -.8, -L * .92))), tuple(p + Vector((0, -2.4, -L)))], [1.15, 1.15, 1.05, .8], GL, 8, 8, 1, (1, 0, 0))], .26, 220, 2))
for sg in ('handR', 'queen'): shift(b, sg, (14.2, 41.0, -16.6), 1.3, (5.8, -.8, .6))
for sg in ('handL', 'tap1', 'tap2', 'tap3', 'tap4'): shift(b, sg, (-19.6, 38.5, -15.4), 1.28)
# legs that do not reach the ground
for q, sg in ((1, 'R'), (-1, 'L')):
    adds(b, 'coat', checks([(q * 5.0, 26.6, 0), (q * 5.6, 28.2, -8), (q * 5.8, 27.2, -14.2)], [3.9, 3.8, 3.5], 12, 7)); adds(b, 'knee' + sg, [ball((q * 5.8, 26.6, -13.9), 3.44, EBONY2, None, 2)] + checks([(q * 5.8, 27.2, -14.6), (q * 5.8, 21.4, -17.6), (q * 5.8, 13.0, -17.2)], [3.3, 2.9, 3.1], 12, 8)); b.add('knee' + sg, lathe([(1.7, 0), (1.8, 2.6)], IVORY, 9, (q * 5.8, 11.0, -17.0)))
    b.add('knee' + sg, blob([ball((q * 5.8, 10.4, -19.6), (2.4, 1.8, 4.2), REDL), ball((q * 5.8, 11.2, -17.0), (2.2, 1.8, 2.2), REDL)], .3, 320, 2)); b.add('knee' + sg, box((q * 5.8, 8.8, -18.8), (4.2, .6, 7.8), IVORY2, None, .25)); b.add('knee' + sg, ball((q * 5.8, 12.6, -20.6), 1.15, BRASS, None, 1)) # slippers
# the lamp has been on all this time
b.add('lamp', tube([(-19, 20, 19), (-20.5, 40, 20), (-22.5, 57, 17), (-20.4, 63.0, 6), (-17.6, 62.4, -5.4), (-17.4, 61.0, -7.6)], [1.0, .85, .75, .7, .65, .6], BRASS, 7, 22)); [b.add('lamp', ball(p, 1.5, BRASS, None, 1)) for p in ((-22.4, 56.6, 17.2), (-17.4, 61.4, -7.6))]
SC = (-17.4, 0, -7.6); b.add('shade', lathe([(1.4, 61.6), (2.0, 60.6), (5.0, 59.2), (7.4, 56.4), (8.2, 53.4), (7.8, 53.4), (7.0, 56.0), (.02, 58.6)], GLASSG, 20, SC, None, 50)); b.add('shade', ring(8.1, .4, BRASS, (SC[0], 53.4, SC[2]), None, 20, 5)); b.add('shade', lathe([(6.6, 55.6), (.02, 54.4)], '#ffb84a', 16, SC), 'g'); b.add('shade', lathe([(.02, 52.6), (1.5, 53.4), (1.9, 54.8), (.02, 55.6)], '#ffd88a', 10, SC, None, 70), 'g'); b.add('shade', tube([(-10.6, 53.4, -7.6), (-10.6, 49.4, -7.6)], [.12, .12], BRASS, 4, 1)); b.add('shade', ball((-10.6, 49.0, -7.6), .6, BRASS, sub=1))
out['Nobody'] = b
finish(out, dict(Knightmare=27, Kangaroll=30, Nobody=76), sys.argv, (.10, .24, .17))
