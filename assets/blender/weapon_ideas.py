"""Candidate boss weapons, for Artemis to choose from. Pictures only: nothing is exported to the game.
   blender -b --factory-startup --python-exit-code 1 -P assets/blender/weapon_ideas.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
fresh()
flat = Matrix(((0, 0, 1), (0, 1, 0), (1, 0, 0)))  # outline x -> z, so blades have their edge at -z
lap, turq, sand = two('#122a86', '#4b86ff'), '#5ff5e0', two('#a06a34', '#ffe3a6'); ob = lambda p, n: mix(mix(rgb('#140e20'), rgb('#54448a'), .5 + .45 * n[1] + .4 * n[0]), rgb('#c9b0ff'), .7 * smooth(.75, .95, abs(n[0]))); HOT, MID = '#ffa62e', '#ff6a14'
def pl(a, seg, o, th, col, at=(0, 0, 0), ridge=0, mat='m', m=None): a.add(seg, plate(o, th, col, (m or Matrix.Identity(3)) @ flat, at, ridge), mat)
def blade(a, spine, wid, th, col, edge, mat='c'):
    """A curved blade: spine = [(y, z)...], wid = [(back, edge)...] widths; the edge side gets its own glowing line."""
    P = catmull([(0, y, z) for y, z in spine], 34); bm = bmesh.new(); rr = []; line = []
    for i, p in enumerate(P):
        t = i / 34; tn = (P[min(i + 1, 34)] - P[max(i - 1, 0)]).normalized(); nr = Vector((0, tn.z, -tn.y)); nr = -nr if nr.z > 0 and spine[0][1] >= 0 and False else nr; b_, e_ = lerp_list([w[0] for w in wid], t), lerp_list([w[1] for w in wid], t); k = th * (1 - .7 * t)
        B0, E0, M0 = p - nr * b_, p + nr * e_, p + nr * (e_ * .15); rr.append([bm.verts.new(B(v)) for v in (B0, M0 + Vector((k, 0, 0)), E0, M0 - Vector((k, 0, 0)))]); line.append(tuple(E0))
    for x, y in zip(rr, rr[1:]):
        for j in range(4): bm.faces.new((x[j], x[(j + 1) % 4], y[(j + 1) % 4], y[j]))
    bm.faces.new(rr[0]); bm.faces.new(rr[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); a.add('hold', Shape(bm, col, 22), mat); a.add('hold', tube(line[::3] + [line[-1]], [.03, .08, .085, .08, .06, .02], edge, 5, 34), 'g')

# ==== 1. Sand Colossus: SCARAB SICKLE, a khopesh whose hook carries the sun
a1 = Asset('ScarabSickle').seg('hold', (0, 0, 0)).seg('float', (0, 6, 0), 'hold')
a1.add('hold', tube([(0, -1.6, 0), (0, 0, 0), (0, 1.3, 0)], [.16, .17, .2], '#16245c', 8, 5)); wrap(a1, -1.35, 1.05, .19, '#ffcf4a', '#1c3a9a'); a1.add('hold', lathe([(.01, -.7), (.3, -.35), (.42, -.05), (.2, .15)], gold, 8, (0, -1.6, 0), hard=15)); a1.add('hold', ball((0, -1.95, 0), .24, turq, hard=15), 'g')
blade(a1, [(1.6, 0), (3.4, .15), (4.6, .9), (5.9, 1.25), (7.6, .75), (8.9, -.6), (9.2, -2.2)], [(.34, .34), (.4, .42), (.5, .8), (.55, 1.25), (.5, 1.3), (.36, .95), (.02, .04)], .2, lambda p, n: mix(rgb('#b06a14'), rgb('#fff0b0'), .5 + .4 * abs(n[0]) + .1 * p[1] / 9), '#ffdf6a')
for i, (y, z) in enumerate(((4.7, .75), (5.8, .95), (6.9, .8), (7.9, .3))): pl(a1, 'hold', [(-.24, 0), (0, .3), (.24, 0), (0, -.3)], .5 - i * .06, turq, (0, y, z), .4, 'g')
for q in (1, -1):
    for i in range(5): m_ = rot(0, 0, -(52 + i * 17) * q); a1.add('hold', plate([(-.13, 0), (.13, 0), (.26, 1.5 - i * .14), (0, 2.5 - i * .22), (-.26, 1.55 - i * .14)], .12, gold if i % 2 == 0 else lap, m_, (.25 * q, 1.75 - i * .12, .02), .5))
a1.add('hold', ball((0, 1.75, -.12), (.62, .72, .5), lap)); a1.add('hold', ring(.6, .1, gold, (0, 1.75, -.12), rot(0, 0, 0), 20, 5)); a1.add('hold', ball((0, 2.35, -.2), (.36, .3, .32), two('#15132e', '#4b4590'))); a1.add('hold', ball((0, 1.75, -.55), .24, turq, sub=2), 'g')
a1.add('hold', ball((0, 9.0, .75), .62, '#ffdf6a', hard=20, sub=2), 'g'); a1.add('float', ring(.95, .08, gold, (0, 9.0, .75), rot(0, 0, 90), 26, 5))
for i in range(8): t = i / 8 * math.tau; d = Vector((0, math.cos(t), math.sin(t))); c = Vector((0, 9.0, .75)); a1.add('float', spike(c + d * 1.0, c + d * (1.55 if i % 2 else 1.3), .13, '#ffb52e', flat=.5, n=3, seg=5), 'g')
for i in range(6): t = i / 6 * math.tau; a1.add('float', rock((math.cos(t) * 1.3, 3.2 + i * .9, math.sin(t) * 1.3), (.28, .3, .28), sand, 7 + i, 9))

# ==== 2. Sand Colossus: EYE OF THE STORM, a ring blade that turns around a floating pyramid
a2 = Asset('StormRing').seg('hold', (0, 0, 0)).seg('spin', (0, 4.6, 0), 'hold').seg('eye', (0, 4.6, 0), 'hold')
a2.add('hold', tube([(0, -1.5, 0), (0, 0, 0), (0, 1.1, 0)], [.17, .18, .24], '#5a1424', 8, 5)); wrap(a2, -1.2, .9, .2, '#ffcf4a', '#7a1f30'); a2.add('hold', lathe([(.01, -1.0), (.24, -.45), (.4, -.1), (.2, .12)], gold, 4, (0, -1.5, 0), hard=15)); C = Vector((0, 4.6, 0))
arc = [(0, C.y + math.cos(t) * 3.0, math.sin(t) * 3.0) for t in (math.radians(180 + 38 * i / 4) for i in range(5))]; [a2.add('hold', tube([(0, 1.0, 0)] + [(x, y, z * q) for x, y, z in arc[1:]], [.3, .3, .26, .2, .05], gold, 7, 12)) for q in (1, -1)]
a2.add('spin', ring(2.75, .22, gold, tuple(C), rot(0, 0, 90), 40, 6, 30)); a2.add('spin', ring(2.4, .07, turq, tuple(C), rot(0, 0, 90), 36, 5), 'g')
for i in range(8):
    t = i / 8 * math.tau; m_ = Matrix.Rotation(t, 3, 'X'); o = [(-.75, 2.75), (.55, 2.75), (1.35, 3.35), (1.1, 4.7), (.35, 3.75), (-.35, 3.3)]; pts = [Vector((0, y, x)) for x, y in o]; bm = bmesh.new(); th = .16; mid = Vector((0, 3.25, .25)); vs = [bm.verts.new(B(C + m_ @ v)) for v in pts]; ap = [bm.verts.new(B(C + m_ @ (mid + Vector((s_ * th, 0, 0))))) for s_ in (1, -1)]
    for j in range(6): [bm.faces.new((vs[j], vs[(j + 1) % 6], q)) for q in ap]
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); a2.add('spin', Shape(bm, sand if i % 2 else (lambda p, n: mix(rgb('#b06a14'), rgb('#fff0b0'), .5 + .4 * abs(n[0]))), 15)); a2.add('spin', tube([tuple(C + m_ @ pts[k]) for k in (1, 2, 3)], [.05, .07, .01], turq, 5, 8), 'g')
a2.add('eye', lathe([(1.15, 0), (.02, 1.5)], sand, 4, tuple(C + Vector((0, -.35, 0))), rot(0, 45, 0), 15)); a2.add('eye', lathe([(.02, 0), (1.15, .75)], two('#6b4426', '#c99658'), 4, tuple(C + Vector((0, -1.15, 0))), rot(0, 45, 0), 15)); a2.add('eye', ring(1.02, .09, turq, tuple(C + Vector((0, -.37, 0))), None, 4, 4), 'g')
for q in (1, -1): e = plate([(-.42, 0), (-.2, .2), (.0, .26), (.2, .2), (.42, 0), (.2, -.16), (0, -.2), (-.2, -.16)], .16, '#ffe36a', rot(0, 90, 0) @ rot(-26, 0, 0), (.58 * q, 4.55, 0)); a2.add('eye', e, 'g')
for i in range(9): t = i / 9 * math.tau * 1.6; r_ = .5 + i * .16; a2.add('eye', rock((math.cos(t) * r_, 1.6 + i * .22, math.sin(t) * r_), (.22, .24, .22), sand, 30 + i, 9))

# ==== 3. Volcano Dragon: DRAGONMAW, a black glass greatsword held in his jaws
a3 = Asset('Dragonmaw').seg('hold', (0, 0, 0)).seg('float', (0, 6, 0), 'hold')
a3.add('hold', tube([(0, -2.2, 0), (0, 0, 0), (0, 1.2, 0)], [.18, .18, .22], '#2a1a2c', 8, 6)); wrap(a3, -1.95, .95, .2, '#c23a1c', '#2a1a2c'); a3.add('hold', lathe([(.01, -1.1), (.26, -.5), (.44, -.1), (.22, .12)], gold, 6, (0, -2.2, 0), hard=15)); a3.add('hold', ball((0, -2.45, 0), .3, HOT, sub=1, hard=15), 'g')
o = [(-.95, 2.4), (-1.35, 4.0), (-1.05, 5.4), (-1.45, 6.9), (-1.1, 8.3), (-1.3, 9.4), (.1, 12.0), (.95, 9.8), (.75, 8.2), (1.15, 6.8), (.8, 5.4), (1.15, 4.1), (.85, 2.4)]
pl(a3, 'hold', o, .62, ob, (0, 0, 0), .5, 'c'); pl(a3, 'hold', [(-.3, 2.4), (-.42, 5), (-.22, 7.6), (0, 10.4), (.26, 7.6), (.36, 5), (.3, 2.4)], .74, HOT, (0, 0, 0), .5, 'g')
for y0, z0, z1 in ((4.3, -.35, -1.15), (6.2, -.3, -1.15), (7.9, -.2, -1.05), (5.0, .35, .85), (7.0, .28, .9)): a3.add('hold', tube([(.2, y0, z0), (.12, y0 + .35, (z0 + z1) / 2), (0, y0 + .5, z1)], [.09, .07, .02], MID, 5, 5), 'g'); a3.add('hold', tube([(-.2, y0, z0), (-.12, y0 + .35, (z0 + z1) / 2), (0, y0 + .5, z1)], [.09, .07, .02], MID, 5, 5), 'g')
dragon_head(a3, 'hold', (0, 1.15, .1), rot(0, 180, 0), 1.25, two('#2a121c', '#c2402c'), two('#1c1424', '#ffcf6a'), two('#a8201c', '#ffb03c'), HOT)
for i in range(7): t = i * 2.3; a3.add('float', lathe([(.01, -.2), (.13, 0), (.01, .34)], HOT if i % 2 else MID, 4, (math.cos(t) * 1.3, 3.6 + i * 1.05, math.sin(t) * 1.6), hard=10), 'g')

# ==== 4. Volcano Dragon: WINGREAPER, a scythe whose blade is his wing
a4 = Asset('Wingreaper').seg('hold', (0, 0, 0)).seg('float', (0, 8, 0), 'hold'); bone = two('#2a121c', '#b8402c')
a4.add('hold', tube([(0, -4.6, .35), (0, -1.5, -.1), (0, 2.5, .1), (0, 6.2, .25), (0, 8.6, 0)], [.16, .2, .2, .22, .3], two('#1c1424', '#5a4668'), 9, 18)); wrap(a4, -.9, .9, .22, '#c23a1c', '#2a1a2c')
for y, z in ((-3.0, .16), (2.6, .1), (4.4, .2), (6.0, .25)): a4.add('hold', lathe([(.24, -.2), (.36, 0), (.24, .2)], gold, 9, (0, y, z), hard=20))
a4.add('hold', spike((0, -4.5, .35), (0, -6.0, .7), .24, gold, flat=.6)); a4.add('hold', blob([ball((0, 8.6, 0), (.55, .7, .6), bone), ball((0, 8.9, .7), (.4, .45, .55), bone)], .1, 260))
arm = [(0, 8.7, 0), (0, 10.2, -1.6), (0, 10.6, -3.8), (0, 9.4, -6.2), (0, 7.2, -7.9)]; a4.add('hold', tube(arm, [.5, .42, .36, .26, .02], bone, 9, 22))
mem = [(-.3, 8.4), (-1.6, 10.0), (-3.8, 10.4), (-6.1, 9.25), (-7.8, 7.25), (-6.0, 7.9), (-5.1, 6.6), (-4.0, 7.6), (-2.9, 6.2), (-2.0, 7.3), (-.9, 6.6)]; pl(a4, 'hold', mem, .16, lambda p, n: mix(rgb('#ff9a3c'), rgb('#8a1a20'), smooth(6.4, 10.2, p[1])), (0, 0, 0), .35, 'c')
for z1, y1 in ((-5.1, 6.65), (-2.9, 6.25), (-.95, 6.65)): a4.add('hold', tube([(0, 9.0 + (1.0 if z1 < -2 else 0), z1 * .55), (0, 8.4, z1 * .85), (0, y1, z1)], [.2, .15, .02], bone, 6, 8))
a4.add('hold', tube([(0, 7.3, -7.85), (0, 7.9, -6.0), (0, 6.65, -5.1), (0, 7.6, -4.0), (0, 6.25, -2.9), (0, 7.3, -2.0), (0, 6.65, -.95)], [.03, .07, .08, .07, .08, .07, .03], HOT, 5, 40), 'g')
for i in range(3): a4.add('hold', spike((0, 9.0 - i * .8, .35), (0, 10.0 - i * 1.0, 2.1 - i * .3), .3, two('#1c1424', '#ffcf6a'), (0, .25, 0), .7))
a4.add('hold', ball((0, 8.65, -.1), .42, HOT, sub=2, hard=15), 'g')
for i in range(6): t = i * 2.1; a4.add('float', lathe([(.01, -.2), (.13, 0), (.01, .34)], HOT if i % 2 else MID, 4, (math.cos(t) * .9, 6.4 + i * .7, -1.2 - i * .9), hard=10), 'g')

for a, mid, span, cam in ((a1, 3.8, 14.5, (-26, 5, -14)), (a2, 3.4, 13.5, (-26, 5, -13)), (a3, 4.8, 17, (-26, 5, -15)), (a4, 2.6, 19.5, (-28, 4, -8))):
    a.bake(); print(a.name, a.tris(), 'tris'); fresh(); a.to_scene(at=(0, -mid, 0)); render(ROOT / f'assets/preview/idea_{a.name}.png', cam, (0, 0, -.6 if a is not a4 else -2.6), ortho=span, size=(900, 1000), ground=False)
