"""Spirit Festival scenery and its boss gate: cherry lane, food stalls, goldfish pond, stage of masks, fireworks hill; a paper castle at the end.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_festival.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from festival_kit import *
from underworld_kit import stamp
import region_kit
_src = (pathlib.Path(__file__).parent / 'creatures_festival2.py').read_text(); exec(compile("def eye(x, y, z, w, h, tilt, m=None, yaw=0):\n    o = [(-w * .5, -h * .12), (-w * .1, h * .22), (w * .5, h * .62), (w * .42, h * .02), (w * .1, -h * .34), (-w * .3, -h * .36)]\n    return plate(o, .12, m or '#fff3a0', rot(0, yaw, tilt), (x, y, z))\n" + "SUNNY = '#ffd94a'\n" + _src[_src.index('def folding_fan('):_src.index('# ---- masks')] + _src[_src.index('def mask(kind, sub=3):'):_src.index("SUNNY = '#ffd94a'")], 'creatures_festival2.py', 'exec'))
fresh()
S = Asset('FestivalScenery'); rnd = random.Random(51); V3 = (0, 0, 1)
def seg(n): S.seg(n, (0, 0, 0)); return n
def spike(p0, p1, r, color, bend=(0, 0, 0), flat=.45, seg=6, n=6, up=(0, 1, 0), hard=50): p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r, r * .8, .008], color, seg, n, flat, up, hard)
stone = lambda p, n: mix(rgb('#4a3a68'), rgb('#bfa8cc'), .48 + .44 * n[1] - .16 * n[2]); stone2 = lambda p, n: mix(rgb('#352850'), rgb('#8f7ab0'), .48 + .44 * n[1] - .16 * n[2]); tile = lambda p, n: mix(rgb('#1f2a6a'), rgb('#6a8af0'), .46 + .5 * n[1]); tileR = lambda p, n: mix(rgb('#7a1030'), rgb('#ff6a5a'), .46 + .48 * n[1]); bark = lambda p, n: mix(rgb('#3a2030'), rgb('#9a6a5c'), .44 + .36 * n[1] + .14 * math.sin(p[1] * 2.1 + p[0] * 3))
stripes = lambda c0, c1, k=1.2: (lambda p, n: mix(rgb('#d8c0a8'), rgb('#fffaf0'), .5 + .42 * n[1]) if int((p[0] + 40) / k) % 2 else mix(rgb(c0), rgb(c1), .5 + .42 * n[1]))
def pole(nm, x, z, h, r=.4, col=None, y=0): S.add(nm, tube([(x, y - .4, z), (x, y + h, z)], [r, r * .84], col or LACQ, 7, 1, 1, V3))
def string(nm, p0, p1, sag, n, r=.8, cols=(('#e8382c', '#ff9a4a'), ('#e0408a', '#ff9ac4'), ('#2f6ae0', '#8ac4ff'))):
    p0, p1 = Vector(p0), Vector(p1); mid = (p0 + p1) / 2 - Vector((0, sag, 0)); P_ = catmull([p0, mid, p1], n + 1); S.add(nm, tube([p0, mid, p1], [.08] * 3, INK, 3, n + 1)); [mini_lantern(S, nm, tuple(P_[i] - Vector((0, r * 1.3, 0))), r, r * 2.2, *cols[i % len(cols)]) for i in range(1, n + 1)]

# ---- cherry lane
def cherry(nm, H, sd, lo, hi, lamps=0):
    seg(nm); r_ = random.Random(sd); S.add(nm, tube([(0, -.6, 0), (1.2, H * .2, .2), (-.7, H * .42, 0), (.6, H * .64, .3)], [H * .07, H * .05, H * .038, H * .02], bark, 8, 9, 1, V3))
    for i in range(4): a = i * 1.6 + sd; S.add(nm, tube([(0, H * .36, 0), (math.cos(a) * H * .2, H * .5, math.sin(a) * H * .2), (math.cos(a) * H * .34, H * .6, math.sin(a) * H * .34)], [H * .03, H * .02, H * .01], bark, 5, 4))
    for i in range(7): a = i / 6 * math.tau + sd; d = 0 if i == 6 else H * .32; w = H * r_.uniform(.17, .22); S.add(nm, clump((math.cos(a) * d, H * (.66 + r_.uniform(-.04, .06) + (.15 if i == 6 else 0)), math.sin(a) * d), (w, w * .66, w), sd * 10 + i, lo, hi))
    for i in range(lamps): a = i / lamps * math.tau + .5; d = H * .33; y = H * .5; S.add(nm, tube([(math.cos(a) * d, y + 2.4, math.sin(a) * d), (math.cos(a) * d, y, math.sin(a) * d)], [.05, .05], INK, 3, 1, 1, V3)); mini_lantern(S, nm, (math.cos(a) * d, y - .9, math.sin(a) * d), .8, 1.8)
cherry('cherry1', 24, 3, '#e0609c', '#ffdcec', 4); cherry('cherry2', 17, 7, '#f08ab8', '#fff0f6')
nm = seg('foxstone'); S.add(nm, box((0, .8, 0), (3.4, 1.7, 3.4), stone, None, .15)); S.add(nm, blob([ball((0, 3.4, .4), (1.2, 1.8, 1.3), stone), ball((0, 5.8, -.1), (1.0, .95, 1.0), stone), ball((0, 5.5, -.9), (.42, .4, .7), stone), tube([(.5, 3, -.5), (.55, 1.8, -.9)], [.5, .42], stone, 7, 2, 1, V3), tube([(-.5, 3, -.5), (-.55, 1.8, -.9)], [.5, .42], stone, 7, 2, 1, V3), tube([(.5, 6.4, .1), (.75, 7.7, .2)], [.42, .04], stone, 6, 2, 1, V3), tube([(-.5, 6.4, .1), (-.75, 7.7, .2)], [.42, .04], stone, 6, 2, 1, V3), tube([(0, 2.4, 1.4), (0, 4.4, 2.4), (0, 6.6, 1.9)], [.7, .95, .05], stone, 8, 6)], .22, 520, 3)); S.add(nm, lathe([(1.0, 4.9), (1.35, 4.3), (1.2, 4.0), (.9, 4.5)], LACQ, 10)); [S.add(nm, tube([(q * .3, 6.0, -.95), (q * .62, 6.16, -.8)], [.07, .02], INK, 4, 1)) for q in (1, -1)]
nm = seg('petalpile'); [S.add(nm, ball((x, .05, z), (r * 1.3, .2, r), tone('#e88ab4', '#ffe4f0'), sub=1)) for x, z, r in ((0, 0, 1.4), (1.5, .6, .9), (-1.2, .8, .8))]; petals(S, nm, 6, 1.8, .25, .5, .28, '#fff0f6', sd=3)
nm = seg('grassF')
for i in range(8): a = i * 2.4; d = .2 + .12 * i; L = 1.1 + .3 * (i % 3); S.add(nm, tube([(math.cos(a) * d, -.1, math.sin(a) * d), (math.cos(a) * (d + .7), L, math.sin(a) * (d + .7))], [.15, .01], grad('#2f7a5a', '#b8f08a', 0, 1.6, .1), 3, 2, .4))
nm = seg('footlamp'); S.add(nm, box((0, .2, 0), (1.3, .5, 1.3), INK, None, .06)); S.add(nm, box((0, 1.2, 0), (1.1, 1.6, 1.1), WARM, None, .05), 'g'); S.add(nm, box((0, 2.1, 0), (1.4, .3, 1.4), INK, None, .06)); [S.add(nm, box((x * .56, 1.2, z * .56), (.14, 1.7, .14), INK)) for x in (1, -1) for z in (1, -1)]
nm = seg('tulipF')
for x, z, h, c in ((0, 0, 1.6, ('#c8204a', '#ff9aa8')), (.9, .3, 1.2, ('#e8892a', '#ffe08a')), (-.7, .5, 1.35, ('#7a4ad8', '#d8c0ff'))): S.add(nm, tube([(x, -.1, z), (x, h, z)], [.08, .06], '#3f8a4a', 3, 1, 1, V3)); S.add(nm, lathe([(.05, h - .1), (.36, h + .15), (.34, h + .5), (.14, h + .75)], tone(*c), 6, (x, 0, z), hard=25))

# ---- food stalls
def stall(nm, c0, c1, sign):
    seg(nm); [pole(nm, x, z, 7.6 if z < 0 else 8.6, .26, TIMBER) for x in (-4.4, 4.4) for z in (-2.6, 2.6)]; S.add(nm, box((0, 1.7, -2.4), (9.4, 3.4, .5), stripes(c0, c1), None, .05)); S.add(nm, box((0, 3.5, -1.8), (10, .4, 2.6), TIMBER, None, .08)); S.add(nm, box((0, 4.4, 2.6), (9, 8.4, .3), tone('#5a2c2a', '#c98658')))
    bm = bmesh.new(); R_ = []; m_ = 20
    for i in range(m_ + 1): x = -5.6 + 11.2 * i / m_; R_.append([(x, 9.4, 3.4), (x, 8.6, -1.4), (x, 7.5, -4.6), (x, 6.6 - (.45 if i % 2 else 0), -4.8), (x, 6.8 - (.45 if i % 2 else 0), -4.6), (x, 7.3, -4.3), (x, 8.3, -1.3), (x, 9.1, 3.4)])
    G = [[bm.verts.new(B(v)) for v in r] for r in R_]
    for a, b in zip(G, G[1:]):
        for j in range(8): bm.faces.new((a[j], a[(j + 1) % 8], b[(j + 1) % 8], b[j]))
    bm.faces.new(G[0]); bm.faces.new(G[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); S.add(nm, Shape(bm, stripes(c0, c1, 1.12), 40)); [mini_lantern(S, nm, (x, 5.4, -4.4), .7, 1.5) for x in (-4.9, 4.9)]; S.add(nm, box((0, 10.4, 0), (6.4, 2.6, .5), INK, rot(8, 0, 0), .15)); sign(nm)
def noodle(nm): S.add(nm, lathe([(.7, -.9), (1.3, .1), (1.4, .3), (1.2, .3)], LACQ, 14, (0, 10.4, -.6), None, 25)); [S.add(nm, tube([(x, 10.7, -.6), (x + .2, 11.3, -.7), (x + .5, 10.8, -.8)], [.14, .14, .14], '#ffe8a0', 5, 5)) for x in (-.7, -.3, .1, .4)]; [S.add(nm, tube([(.3 + d, 10.6, -.6), (1.5 + d, 12.6, -.8)], [.1, .08], TIMBER, 4, 1)) for d in (0, .35)]; [S.add(nm, lathe([(.35, 3.7), (.7, 4.3), (.6, 4.3)], c, 9, (x, 0, -2.0))) for x, c in ((-3.2, LACQ), (-1.6, tile), (0, LACQ), (1.6, tile), (3.2, LACQ))]
def dumpling(nm):
    [S.add(nm, tube([(x - 1.1, 9.6, -.6), (x + 1.0, 11.6, -.8)], [.09, .09], TIMBER, 4, 1)) for x in (-.9, .9)]; [S.add(nm, ball((x - .75 + i * .58, 9.95 + i * .55, -.72), .46, c, sub=1, hard=80)) for x in (-.9, .9) for i, c in enumerate(('#ff9ac0', '#fff6e4', '#a8e07a'))]; [S.add(nm, tube([(x, 3.7, -2.4), (x + .1, 5.2, -2.2)], [.07, .07], TIMBER, 4, 1, 1, V3)) for x in (-3, -2.2, -1.4, 1.4, 2.2, 3)]; [S.add(nm, ball((x + .03 * i, 4.3 + i * .48, -2.3), .32, ('#ff9ac0', '#fff6e4', '#a8e07a')[i], sub=1)) for x in (-3, -2.2, -1.4, 1.4, 2.2, 3) for i in range(3)]
stall('stallred', '#c8203a', '#ff7a6a', noodle); stall('stallblue', '#2a4ac8', '#8ab8ff', dumpling)
nm = seg('maskrack'); [pole(nm, x, 0, 9, .28, TIMBER) for x in (-4, 4)]; [S.add(nm, box((0, y, 0), (8.8, .3, .3), TIMBER)) for y in (2.6, 5.2, 7.8)]; S.add(nm, roof((0, 8.6, 0), 11, 3.6, 1.6, lift=.7, col=tileR, ridge=.6))
for i, k in enumerate(('fox', 'oni', 'smile', 'blue', 'nose', 'fox')): stamp(S, nm, [(sh, mt) for sh, mt in mask(k, 2)][:9], ((i % 3 - 1) * 2.6, 6.4 - 2.7 * (i // 3), -.4), None, .92)
nm = seg('pinwheels')
for x, h, z in ((-1.6, 5.4, 0), (0, 6.6, .3), (1.6, 5.0, -.2), (.8, 3.8, -.7), (-.8, 4.0, -.6)): S.add(nm, tube([(x, -.3, z), (x, h, z)], [.09, .08], TIMBER, 4, 1, 1, V3)); [S.add(nm, plate([(0, 0), (.95, .1), (.7, .75), (.1, .5)], .08, ('#ff5a6a', '#ffd94a', '#5ad8ff', '#b88af8')[k], rot(0, 0, k * 90 + x * 40), (x, h, z - .15))) for k in range(4)]
nm = seg('barrel'); S.add(nm, lathe([(1.2, -.1), (1.5, .9), (1.2, 1.9), (1.05, 1.8)], TIMBER, 11, hard=30)); [S.add(nm, ring(r, .1, GOLD, (0, y, 0), None, 14, 4)) for r, y in ((1.38, .5), (1.38, 1.4))]; [S.add(nm, ball((x, 2.0, z), .42, c, sub=1)) for x, z, c in ((0, 0, '#ff6a5a'), (.6, .3, '#ffb03a'), (-.5, .4, '#ff6a5a'), (.1, -.6, '#ffb03a'))]; S.add(nm, lathe([(.8, -.1), (.95, .6), (.8, 1.2), (.02, 1.2)], LACQ, 9, (2.2, 0, .5)))

# ---- goldfish pond
nm = seg('bridge'); AR = catmull([(-7.4, 0, 0), (-4, 2.6, 0), (0, 3.7, 0), (4, 2.6, 0), (7.4, 0, 0)], 14)
for a, b in zip(AR, AR[1:]): c = (a + b) / 2; an = math.degrees(math.atan2(b.y - a.y, b.x - a.x)); S.add(nm, box(tuple(c), ((b - a).length + .06, .4, 5), TIMBER, rot(0, 0, an), .04)); [S.add(nm, box(tuple(c + Vector((0, -.15, q * 2.6))), ((b - a).length + .1, .7, .4), LACQ, rot(0, 0, an))) for q in (1, -1)]
for q in (1, -1):
    S.add(nm, tube([tuple(p + Vector((0, 2.3, q * 2.6))) for p in AR[::3]] + [tuple(AR[-1] + Vector((0, 2.3, q * 2.6)))], [.2] * 6, LACQ, 6, 14))
    for i in (0, 3, 7, 11, 14): p = AR[i]; S.add(nm, tube([p + Vector((0, 0, q * 2.6)), p + Vector((0, 2.7, q * 2.6))], [.24, .22], LACQ, 6, 1, 1, V3)); S.add(nm, lathe([(.34, 2.6), (.4, 2.9), (.02, 3.5)], GOLD, 7, tuple(p + Vector((0, 0, q * 2.6)))))
nm = seg('fishbowl') # a glass bowl as big as a house, and the fish like it there
S.add(nm, lathe([(2.2, .4), (3.9, 1.6), (4.6, 3.8), (4.0, 6.0), (2.9, 7.0), (3.1, 7.5), (2.7, 7.4), (2.5, 6.9)], lambda p, n: mix(rgb('#5ac8f0'), rgb('#e8ffff'), .5 + .4 * n[1] - .2 * n[0]), 20), 't'); S.add(nm, lathe([(2.6, -.2), (3.0, .3), (2.4, .9), (.02, .9)], INK, 14, hard=25)); S.add(nm, ring(2.95, .24, GOLD, (0, 7.3, 0), None, 24, 5))
for x, y, z, a, k, c in ((-1.2, 3.2, -.8, 20, 1.0, LACQ), (1.3, 4.6, .4, 200, .85, tone('#e8892a', '#ffe08a')), (.2, 2.3, 1.2, 110, .7, tone('#d8c8d8', '#ffffff'))): stamp(S, nm, [(blob([ball((0, 0, 0), (.95, .6, .42), c)], .12, 110, 2), 'm'), (plate([(-.8, 0), (-1.9, .8), (-1.5, 0), (-1.9, -.8)], .12, c), 'm'), (plate([(-.2, .5), (.3, 1.0), (.5, .4)], .1, c), 'm'), (ball((.62, .14, -.34), .1, '#1c0e2c', sub=1), 'm'), (ball((.62, .14, .34), .1, '#1c0e2c', sub=1), 'm')], (x, y, z), rot(0, a, 0), k * 1.3)
nm = seg('willowF'); S.add(nm, tube([(0, -.6, 0), (1.4, 5, .3), (-.4, 11, 0), (.6, 15.6, .2)], [1.4, 1.0, .75, .3], bark, 7, 9, 1, V3))
for i in range(6):
    a = i / 6 * math.tau + .3; L = 6.6 + (i % 3); h = 12.6 + (i % 2) * 1.6; S.add(nm, tube([(0, h, 0), (math.cos(a) * L * .5, h + 3, math.sin(a) * L * .5), (math.cos(a) * L, h + 2.4, math.sin(a) * L)], [.4, .28, .1], bark, 5, 4))
    for k in range(4): u = .5 + k * .18; x, z = math.cos(a + .14 * (k - 1.5)) * L * u, math.sin(a + .14 * (k - 1.5)) * L * u; D = 5.6 + 1.6 * ((i + k * 2) % 3); y = h + 2.6; S.add(nm, tube([(x, y, z), (x * 1.05, y - D * .5, z * 1.05), (x * 1.02, y - D, z * 1.02)], [.3, .5, .03], grad('#b8f08a', '#2f8a5a', 5, 15), 4, 3, .5, V3))
nm = seg('lotusF')
for x, z, r in ((0, 0, 1.6), (1.9, .8, 1.1)): S.add(nm, lathe([(.02, .16), (r, .12), (r * 1.02, .26), (r * .9, .2)], tone('#2f8a5a', '#a8f08a'), 11, (x, 0, z)))
for i in range(7): a = i / 7 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); S.add(nm, tube([d * .15 + Vector((0, .2, 0)), d * .7 + Vector((0, .55, 0)), d * .95 + Vector((0, 1.15, 0))], [.12, .34, .02], tone('#f07ab0', '#fff0f6'), 5, 3, .4))
S.add(nm, ball((0, .55, 0), .24, SUNNY, sub=1), 'g')
nm = seg('floatlamp'); S.add(nm, box((0, .15, 0), (1.5, .3, 1.5), TIMBER, None, .05)); S.add(nm, lathe([(.55, .3), (.62, .9), (.5, 1.7)], '#ffb86a', 4, (0, 0, 0), rot(0, 45, 0), 20), 'g')

# ---- stage of masks
nm = seg('stage'); S.add(nm, box((0, 1.3, 0), (13, 2.6, 8), TIMBER, None, .15)); S.add(nm, box((0, 2.7, -.2), (13.6, .4, 8.6), LACQ, None, .1)); [S.add(nm, box((x, 1.3, -4.1), (2.2, 2.0, .2), stripes('#5a2a9a', '#b88af8', .8))) for x in (-4.8, -1.6, 1.6, 4.8)]; [pole(nm, x, z, 9, .4, LACQ, 2.7) for x in (-5.8, 5.8) for z in (-3.2, 3.2)]; S.add(nm, roof((0, 11.4, 0), 18, 12.4, 5, lift=2.4, col=tile, ridge=.5)); S.add(nm, box((0, 7, 3.4), (11.6, 8.4, .3), lambda p, n: mix(rgb('#ffd94a'), rgb('#ff9a3c'), smooth(2, 7, math.hypot(p[0], p[1] - 6)))))
[S.add(nm, strip_) for strip_ in ()]; [S.add(nm, tube([(q * 5.6, 11.2, -3.4), (q * 4.4, 8, -3.6), (q * 5.4, 4.6, -3.4), (q * 5.2, 2.9, -3.4)], [.9, 1.2, .5, .8], LACQ, 7, 8, .5, V3)) for q in (1, -1)]; stamp(S, nm, mask('smile'), (0, 6.6, 2.8), None, 2.3); stamp(S, nm, mask('oni'), (0, 13.4, -4.6), None, 1.7); [paper_lantern(S, nm, (x, 9.6, -5.2), .8, 1.8, sides=8) for x in (-4, 4)]
nm = seg('masktotem'); pole(nm, 0, 0, 17, .7, INK); [stamp(S, nm, mask(k, 2), (.1 * (-1) ** i, 4.0 + i * 3.9, -.75), rot(0, 9 * (-1) ** i, 5 * (-1) ** i), 1.75) for i, k in enumerate(('blue', 'smile', 'nose', 'fox'))]; S.add(nm, lathe([(1.5, -.2), (1.4, .8), (.9, 1.3)], stone2, 9, hard=25)); S.add(nm, star4((0, 19.4, 0), 1.6, SUNNY, None, 5, .5, .4), 'g')
nm = seg('bigdrum'); [S.add(nm, tube([(q * 3.6, -.3, z), (q * 2.6, 3.2, z * .8), (q * 3.4, 5.4, z * .7)], [.4, .36, .3], LACQ, 6, 5, 1, V3)) for q in (1, -1) for z in (-1.8, 1.8)]; S.add(nm, lathe([(2.9, -2.6), (3.7, -1.2), (3.9, 0), (3.7, 1.2), (2.9, 2.6)], TIMBER, 20, (0, 6.2, 0), rot(90, 0, 0), 50)); [S.add(nm, lathe([(2.95, -.1), (2.95, .1), (.02, .22)], PAPER, 20, (0, 6.2, q * 2.6), rot(90 * q, 0, 0))) for q in (1, -1)]; [S.add(nm, ring(3.0, .2, GOLD, (0, 6.2, q * 2.6), rot(90, 0, 0), 24, 5)) for q in (1, -1)]
for k in range(3): S.add(nm, tube([(math.cos(k * 2.094 + v * 2.6) * (.3 + 1.6 * v), 6.2 + math.sin(k * 2.094 + v * 2.6) * (.3 + 1.6 * v), -2.9) for v in [i / 6 for i in range(7)]], [.45, .5, .4, .22, .03], ('#ff4a4a', '#3a7af0', '#ffb03a')[k], 5, 10, .3, V3))
nm = seg('fanstand'); S.add(nm, box((0, .5, 0), (3.6, 1, 2), INK, None, .1)); folding_fan(S, nm, (0, 1.4, 0), 6.6, rot(-6, 0, 0), '#fff0dc', '#ff5a8a', 10, 140); [S.add(nm, plate([(0, .2), (.75, .9), (.62, 1.7), (.16, 1.5), (0, 1.75), (-.16, 1.5), (-.62, 1.7), (-.75, .9)], .22, tone('#f07ab0', '#ffe4f0'), rot(-6, 0, 0) @ rot(0, 0, k * 72), (0, 5.4, -.95), .4)) for k in range(5)]; S.add(nm, ball((0, 5.4, -1.1), .36, GOLD, sub=1))
nm = seg('confetti'); r_ = random.Random(5); [S.add(nm, plate([(-.26, -.16), (.26, -.16), (.26, .16), (-.26, .16)], .05, ('#ff5a6a', '#ffd94a', '#5ad8ff', '#b88af8', '#a8e07a')[i % 5], rot(90 + r_.uniform(-24, 24), r_.uniform(0, 180), 0), (r_.uniform(-2, 2), .12, r_.uniform(-2, 2)))) for i in range(13)]

# ---- fireworks hill
nm = seg('burst') # caught at its best moment, on a wire nobody mentions
pole(nm, 0, 0, 13, .3, INK)
for i in range(22):
    y = 1 - 2 * (i + .5) / 22; a = i * 2.39996; k = math.sqrt(1 - y * y); d = Vector((math.cos(a) * k, y, math.sin(a) * k)); c0 = Vector((0, 17, 0)); L = 5.4 if i % 2 else 4.2; S.add(nm, tube([c0 + d * 1.2, c0 + d * L * .7 - Vector((0, .1, 0)), c0 + d * L - Vector((0, .5, 0))], [.1, .22, .02], (ROSE, SUNNY, SKY)[i % 3], 4, 3), 'g'); S.add(nm, ball(tuple(c0 + d * (L + .3) - Vector((0, .55, 0))), .3, (ROSE, SUNNY, SKY)[i % 3], sub=1), 'g')
nm = seg('mortars'); S.add(nm, box((0, .5, 0), (8, 1, 4), TIMBER, None, .1)); [S.add(nm, lathe([(.8, 0), (.85, 4.4 + .5 * (i % 2)), (1.0, 4.6 + .5 * (i % 2)), (1.0, 5.1 + .5 * (i % 2)), (.7, 5.1 + .5 * (i % 2)), (.6, 4.2)], c, 11, (x, .8, 0), rot(0, 0, -x * 2.2), 30)) for i, (x, c) in enumerate(((-2.8, LACQ), (-.95, tile), (.95, tone('#e8892a', '#ffe08a')), (2.8, LACQ)))]; [S.add(nm, ring(.92, .12, GOLD, (x + x * .038 * 2.4, 3.2, 0), None, 14, 4)) for x in (-2.8, -.95, .95, 2.8)]; [S.add(nm, ball((x, 1.5, -1.5), .62, c, sub=1)) for x, c in ((-1.9, tile), (0, LACQ), (1.9, GOLD))]
nm = seg('rocketrack'); [S.add(nm, box((x, 2.2, 0), (.3, 4.6, .3), TIMBER)) for x in (-3, 3)]; [S.add(nm, box((0, y, 0), (6.4, .26, .4), TIMBER)) for y in (1.2, 3.6)]
for i in range(5): x = -2.4 + i * 1.2; c = (LACQ, tile, tone('#e8892a', '#ffe08a'), tone('#5a2a9a', '#b88af8'), tone('#1f8a4a', '#a8f08a'))[i]; S.add(nm, lathe([(.42, 2.0), (.44, 5.6), (.62, 5.7), (.02, 7.2)], c, 8, (x, 0, -.4), rot(-6, 0, 0), 25)); S.add(nm, tube([(x, -.2, -.1), (x, 2.4, -.35)], [.08, .08], TIMBER, 4, 1, 1, V3)); S.add(nm, ring(.46, .08, GOLD, (x, 4.8, -.9), rot(-6, 0, 0), 10, 4))
nm = seg('picnic'); S.add(nm, box((0, .12, 0), (6, .22, 5), lambda p, n: LACQ(p, n) if (int(p[0] + 20) + int(p[2] + 20)) % 2 else PAPER(p, n))); S.add(nm, box((-1, .7, .4), (1.8, 1.0, 1.4), LACQ, rot(0, 14, 0), .1)); [S.add(nm, ball((1.3 + .6 * (i % 2), .55, -.6 + .6 * i), (.42, .4, .42), '#fff6ea', sub=1, hard=20)) for i in range(3)]; S.add(nm, lathe([(.5, .2), (.6, .9), (.24, 1.3), (.3, 1.6)], tile, 9, (.6, 0, 1.4))); [S.add(nm, lathe([(.02, .24), (.8, .3), (.9, .45), (.5, .42)], PAPER, 10, (x, 0, z))) for x, z in ((2.0, 1.4), (-2.0, -1.4))]
nm = seg('sparkler'); [S.add(nm, sh, mt) for x, z, h in ((0, 0, 1.9), (.8, .3, 1.3), (-.7, .4, 1.5)) for sh, mt in ((tube([(x, -.2, z), (x + .1, h, z)], [.06, .05], INK, 4, 1, 1, V3), 'm'), (star4((x + .1, h + .3, z), .55, SUNNY, rot(0, x * 40, 0), 7, .34, .3), 'g'))]
nm = seg('flagpoleF'); pole(nm, 0, 0, 19, .42, INK); S.add(nm, lathe([(1.4, -.2), (1.3, .8), (.7, 1.2)], stone2, 9, hard=25)); S.add(nm, ball((0, 19.4, 0), .7, GOLD, sub=1))
for i, (y, L, c) in enumerate(((16.8, 7.6, ('#1c0e2c', '#6a5a9a')), (13.2, 6.6, ('#d8203a', '#ff9a7a')), (10.0, 5.6, ('#2a5ae0', '#a8d8ff')))):
    S.add(nm, tube([(.5, y, 0), (L * .4, y + .3, .7), (L * .75, y - .1, -.4), (L, y + .2, .3)], [1.25 - .15 * i, 1.2 - .15 * i, .95 - .1 * i, .55], tone(*c), 10, 8, .8)); S.add(nm, ring(1.3 - .15 * i, .13, GOLD, (.5, y, 0), rot(0, 0, 90), 16, 4)); S.add(nm, plate([(0, .2), (1.6, 1.2), (1.2, 0), (1.6, -1.2), (0, -.2)], .14, tone(*c), None, (L - .2, y + .2, .3))); [S.add(nm, ball((1.6, y + .5, q * (1.0 - .1 * i)), (.34, .34, .14), '#fffaf0', sub=1)) for q in (1, -1)]

# ---- edges: rows of festival houses with lit windows, roofs over roofs. A dozen stand on each side, so they are kept light
for nm, sd in (('cliffS1', 5), ('cliffS2', 9)):
    seg(nm); r = random.Random(sd)
    for i, x in enumerate((-19.5, -11.2, -3, 5.4, 13.6, 21)):
        w, h, d = r.uniform(7.6, 9.4), r.uniform(12, 23), 9; c = (('#5a2c3a', '#c07a68'), ('#3a2a60', '#8a78c0'), ('#6a2440', '#d0708a'))[(i + sd) % 3]; z = r.uniform(-1.5, 2.5); S.add(nm, box((x, h / 2 - 1, z), (w, h, d), tone(*c))); lv = max(2, int(h / 6))
        for k in range(lv):
            y = 3.2 + k * 6.0
            if y < h - 3: S.add(nm, box((x, y, z - d / 2 - .06), (w * .78, 2.9, .2), lambda p, n, x=x, w=w: mix(rgb('#cc6426'), rgb('#ffae5e'), .5 + .5 * math.cos((p[0] - x) / w * 9))), 'g'); S.add(nm, box((x, y, z - d / 2 - .2), (w * .09, 3.3, .3), tone(*c)))
            if k: S.add(nm, box((x, y - 2.6, z - d / 2 - .9), (w * 1.04, .4, 2.2), tile if (i + k) % 2 else tileR, rot(-14, 0, 0)))
        S.add(nm, lite_roof((x, h - 1.2, z), w * 1.34, d * 1.4, r.uniform(3.6, 5), tile if i % 2 else tileR, 1.7))
        if h > 18: S.add(nm, box((x, h + 5.2, z), (w * .6, 5.4, d * .55), tone(*c))); S.add(nm, box((x, h + 5.4, z - d * .28), (w * .4, 2.4, .3), '#e07a34'), 'g'); S.add(nm, lite_roof((x, h + 7.6, z), w * .94, d * .9, 3.4, tile, 1.5))
    string(nm, (-20, 13, -6.4), (0, 14, -6.4), 3.2, 4, .95); string(nm, (0, 14, -6.4), (21, 12.4, -6.4), 3.2, 4, .95)
nm = seg('ledgeS'); S.add(nm, box((0, 2.9, 0), (26.6, 6.6, 1.8), stone2)); [S.add(nm, box((-11 + i * 4.4, 3.0, -.95), (3.6, 4.4, .24), LACQ if i % 2 else tone('#e8892a', '#ffe08a'))) for i in range(6)]; [S.add(nm, flat_star((-11 + i * 4.4, 3.0, -1.12), 1.2, PAPER if i % 2 else LACQ)) for i in range(6)]; S.add(nm, box((0, 6.2, -.1), (26.6, .5, 2.6), INK))
for i in range(5): x = -13 + i * 6.5; S.add(nm, box((x, 7.6, 0), (.7, 2.8, .7), LACQ)); S.add(nm, lathe([(.55, 9.0), (.02, 10)], GOLD, 5, (x, 0, 0)))
S.add(nm, box((0, 8.2, 0), (26.6, .36, .4), LACQ)); [mini_lantern(S, nm, (-9.75 + i * 6.5, 7.3, -.3), .55, 1.2, *(('#e8382c', '#ff9a4a') if i % 2 else ('#e0408a', '#ff9ac4'))) for i in range(4)]
nm = seg('lampS'); S.add(nm, lathe([(1.4, -.1), (1.3, .6), (.7, 1.0)], stone2, 8, hard=22)); pole(nm, 0, 0, 6.6, .3); S.add(nm, tube([(-1.8, 6.3, 0), (0, 6.6, 0), (1.8, 6.3, 0)], [.16, .22, .16], LACQ, 5, 3)); [paper_lantern(S, nm, (q * 1.5, 4.9, 0), .8, 1.8, *(('#e8382c', '#ff9a4a') if q > 0 else ('#e0408a', '#ff9ac4')), sides=7, tassel=False) for q in (1, -1)]; S.add(nm, lite_roof((0, 6.8, 0), 4.6, 2.6, 1.3, tile, .6))
def rail(x, tilt):
    for q in (1, -1):
        S.add('stairs', box((x * q, 3.0, -8), (1.3, 1.9, 17.2), stone2, rot(tilt, 0, 0), .1)); S.add('stairs', box((x * q, 5.6, -8), (.42, .4, 17.0), LACQ, rot(tilt, 0, 0), .05))
        for i in range(5): z = -.2 - i * 3.9; y = -z * 6 / 16; S.add('stairs', box((x * q, y + 1.6, z), (.8, 3.4, .8), LACQ, None, .08)); S.add('stairs', lathe([(.5, 3.3), (.62, 3.6), (.02, 4.4)], GOLD, 7, (x * q, y, z)))
region_kit.stairs(S, ('#c8204a', '#ff8a6a'), ('#8a4f1c', '#f0c058'), ('#4a3a68', '#c8b0d8'), rail)

# ---- far off: a wheel of lights and a pagoda in lanterns
nm = seg('wheel'); C_ = Vector((0, 30, 0)); [S.add(nm, ring(r, .5, LACQ, (0, 30, z), rot(90, 0, 0), 24, 4)) for r, z in ((19, -1.6), (19, 1.6))]; S.add(nm, lathe([(2.4, -2.4), (2.4, 2.4)], GOLD, 10, tuple(C_), rot(90, 0, 0))); S.add(nm, flat_star((0, 30, -2.8), 3.2, SUNNY), 'g')
for i in range(12): a = i / 12 * math.tau; d = Vector((math.cos(a), math.sin(a), 0)); S.add(nm, tube([C_ + d * 2, C_ + d * 19], [.34, .26], PAPER, 4, 1, 1, V3)); mini_lantern(S, nm, tuple(C_ + d * 19 - Vector((0, 3.0, 0))), 2.0, 4.2, *(('#e8382c', '#ff9a4a'), ('#e0408a', '#ff9ac4'), ('#2f6ae0', '#8ac4ff'))[i % 3], sides=7)
[S.add(nm, tube([(q * 13, -6, z), (q * 1.0, 30, z * .5)], [1.1, .8], INK, 5, 1, 1, V3)) for q in (1, -1) for z in (-4, 4)]
nm = seg('farpagoda'); y = 0
for i, w in enumerate((13, 11, 9.2, 7.4, 5.6)): S.add(nm, box((0, y + 3.4, 0), (w * .7, 7, w * .7), tone('#6a2440', '#d0708a'))); S.add(nm, box((0, y + 3.4, 0), (w * .46, 3.4, w * .74), '#ffc478')); S.add(nm, box((0, y + 3.4, 0), (w * .74, 3.4, w * .46), '#ffc478')); S.add(nm, lite_roof((0, y + 6.4, 0), w * 1.36, w * 1.36, 3.4, tile if i % 2 else tileR, 2, .3)); [mini_lantern(S, nm, (qx * w * .62, y + 5.6, qz * w * .62), .8, 1.8, sides=5) for qx in (1, -1) for qz in (1, -1)]; y += 8.4
S.add(nm, spike((0, y - 1, 0), (0, y + 6, 0), .8, GOLD, (0, 0, 0), 1, 5, 3, V3))

# ---- behind the arena: a castle of paper and light, a great fox mask over its door, fireworks over its roofs
nm = seg('papercastle'); S.add(nm, box((0, 5, 12), (140, 12, 74), stone2, None, .6)); S.add(nm, box((0, 11.4, 12), (143, 1.4, 77), LACQ, None, .3)); lit = lambda p, n: mix(rgb('#cc6426'), rgb('#ffb468'), .5 + .5 * math.sin(p[0] * .35) * math.sin(p[1] * .5))
for i in range(10): S.add(nm, box((0, .8 + i * 1.18, -48 + i * 2.7), (26, 1.5, 6), stone if i % 2 else stone2)); S.add(nm, box((0, .92 + i * 1.18, -48.1 + i * 2.7), (9, 1.5, 6), LACQ))
y = 12
for k, (w, h) in enumerate(((80, 19), (60, 16), (43, 14), (28, 12), (16, 10))):
    dz = w * .5; S.add(nm, box((0, y + h / 2, 12), (w * .8, h, dz), tone('#7a2848', '#e08a8a'), None, .3)); S.add(nm, box((0, y + h * .46, 12), (w * .75, h * .56, dz + .9), lit), 'g'); nc = 9 if k < 2 else 7
    for i in range(nc): x = (i / (nc - 1) - .5) * w * .8; S.add(nm, tube([(x, y, 12 - dz / 2 - 1.2), (x, y + h, 12 - dz / 2 - 1.2)], [w * .015, w * .013], LACQ, 6, 1, 1, V3))
    S.add(nm, roof((0, y + h - .6, 12), w * 1.2, dz * 1.56, 8.4 - k * .7, lift=5.4 - k * .7, col=tile if k % 2 == 0 else tileR, ridge=.5)); n_ = 8 - k; [mini_lantern(S, nm, ((i / (n_ - 1) - .5) * w * 1.08, y + h - 4.6 + k * .4, 12 - dz * .78), 1.7 - .2 * k, 3.8 - .4 * k, *(('#e8382c', '#ff9a4a') if i % 2 else ('#e0408a', '#ff9ac4')), sides=8) for i in range(n_)]; y += h + 5.6 - k * .3
S.add(nm, lathe([(1.4, 0), (2.4, 2.6), (.9, 6), (.1, 14)], GOLD, 8, (0, y - 1, 12))); stamp(S, nm, mask('fox'), (0, 36, -13.6), None, 11.5)
for q in (1, -1):
    for x, h, z, k in ((50, 44, -2, 1), (62, 30, -12, 0)): S.add(nm, box((q * x, 12 + h / 2, z), (15, h, 15), tone('#4a2a60', '#a888d0'), None, .3)); S.add(nm, box((q * x, 12 + h * .55, z), (10, h * .5, 15.8), lit), 'g'); S.add(nm, roof((q * x, 11 + h, z), 24, 24, 7, lift=4, col=tileR if k else tile, ridge=.3)); S.add(nm, roof((q * x, 11 + h * .5, z), 21, 21, 3.4, lift=2.4, col=tile, ridge=.7)); paper_lantern(S, nm, (q * x, 16 + h * .3, z - 11.4), 3.0, 6.6)
for i, (x, yy, z, R_, c0, c1) in enumerate(((-58, 104, 34, 26, ROSE, '#ffe0ec'), (56, 116, 40, 30, SKY, '#e8fbff'), (-20, 142, 52, 24, SUNNY, '#fff6d0'), (30, 86, 60, 18, LIME, '#f4ffe0'))):
    c = Vector((x, yy, z))
    for j in range(34): v = 1 - 2 * (j + .5) / 34; a = j * 2.39996 + i; k = math.sqrt(1 - v * v); d = Vector((math.cos(a) * k, v, math.sin(a) * k)); L = R_ * (1 if j % 3 else .66); S.add(nm, tube([c + d * L * .24, c + d * L * .7 - Vector((0, R_ * .02, 0)), c + d * L - Vector((0, R_ * .1, 0))], [.12, .75, .06], c0 if j % 3 else c1, 3, 2), 'g')

# ---- the gate: two giant paper lanterns for posts and a pair of fans that fold away as the doors open
g = Asset('FestivalGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0))
g.add('frame', box((0, 34.2, .2), (40, 6.6, 5), LACQ, None, .5)); g.add('frame', box((0, 38.2, 0), (45, 1.5, 7), INK, None, .3)); g.add('frame', box((0, 30.9, .2), (32, 1.3, 6), GOLD, None, .2)); g.add('frame', roof((0, 39.2, 0), 58, 19, 8.8, lift=6, col=tile, ridge=.5)); g.add('frame', tube([(-15, 49.2, 0), (0, 47.6, 0), (15, 49.2, 0)], [1.1, 1.0, 1.1], GOLD, 7, 10)); stamp(g, 'frame', mask('fox'), (0, 45, -8.4), rot(-6, 0, 0), 6.4)
for i in range(7): x = -18 + i * 6; paper_lantern(g, 'frame', (x, 34.4, -3.6), 1.35, 3.0, *(('#e8382c', '#ff9a4a') if i % 2 else ('#e0408a', '#ff9ac4')), sides=9, tassel=False) if i != 3 else None
for q in (1, -1):
    [g.add('frame', lathe([(2.9, -.4), (2.9, 1.2), (2.2, 2), (1.9, 3), (1.7, h - 2), (2.3, h)], LACQ, 11, (x * q, 0, .2), hard=28)) for x, h in ((16.8, 39), (33.4, 28))]; [g.add('frame', ring(r, .3, GOLD, (x * q, y, .2), None, 16, 4)) for x, r, y in ((16.8, 2.0, 5), (16.8, 1.9, 28), (33.4, 2.0, 5), (33.4, 1.9, 22))]
    g.add('frame', box((25 * q, 28.6, .2), (22, 1.6, 4), INK, None, .3)); g.add('frame', roof((25.4 * q, 29.2, .2), 26, 11, 5, lift=3, col=tileR, ridge=.55)); paper_lantern(g, 'frame', (25 * q, 15.4, -.6), 6.2, 19, '#d82a2c', '#ff9440', sides=20); g.add('frame', tube([(25 * q, 28, -.6), (25 * q, 25.4, -.6)], [.4, .4], INK, 6, 1, 1, V3)); g.add('frame', star4((25 * q, 15.4, -7.0), 3.4, '#8a1028', None, 5, .5, .12)); g.add('frame', box((25 * q, 2, 1.6), (15, 4.4, 2.4), stone2, None, .2))
    cherry_ = [(20.6, 3.0, -3.4, 2.4), (23, 1.6, -5, 2.0), (31, 1.8, -4.6, 2.6), (36.6, 3.2, -2.6, 3.0), (34.4, 1.2, -5.4, 1.8)]; [g.add('frame', clump((x * q, y, z), (r, r * .72, r), 700 + i, '#e0609c', '#ffdcec')) for i, (x, y, z, r) in enumerate(cherry_)]
for q in (1, -1):
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.0), lambda p, n: mix(rgb('#4a1f7a'), rgb('#9a5ae0'), smooth(0, 30, p[1]) + .2 * n[1]), None, .3)); [g.add(sg, box((6.6 * q, y, -.5), (12.9, 1.3, 2.4), GOLD, None, .25)) for y in (.9, 29)]; [g.add(sg, box((x * q, 15, -.5), (.9, 27, 2.2), GOLD, None, .2)) for x in (12.4, .6)]
    for (cy, r, c0, c1) in ((3.4, 11.4, '#ffe9c8', '#ff5a7a'), (16.6, 11.2, '#ffe9c8', '#ff9a3c')): # half a fan on each door
        O = []
        for i in range(9): t = math.radians(84 * i / 8); z = -1.35 - (.34 if i % 2 else 0); O.append((Vector((math.sin(t) * r * .3 * q + .9 * q, cy + math.cos(t) * r * .3, z)), Vector((math.sin(t) * r * .98 * q + .9 * q, cy + math.cos(t) * r, z))))
        bm = bmesh.new(); A_ = [[bm.verts.new(B(v)) for v in o] for o in O]; B_ = [[bm.verts.new(B(v + Vector((0, 0, .3)))) for v in o] for o in O]
        for a, b, a2, b2 in zip(A_, A_[1:], B_, B_[1:]): bm.faces.new((a[0], a[1], b[1], b[0])); bm.faces.new((a2[0], b2[0], b2[1], a2[1])); bm.faces.new((a[1], a2[1], b2[1], b[1]))
        bm.faces.new((A_[-1][0], A_[-1][1], B_[-1][1], B_[-1][0])); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); g.add(sg, Shape(bm, lambda p, n, cy=cy, r=r, c0=c0, c1=c1: (lambda u: mix(mix(rgb(c0), rgb(c1), smooth(.5, .82, u)), rgb('#ffdc6a'), smooth(.93, .95, u)))(math.hypot(p[0] - .9 * q, p[1] - cy) / r), 20)); [g.add(sg, tube([(.9 * q, cy, -1.5), (O[i][0].x, O[i][0].y, -1.6), tuple(O[i][0] * .45 + O[i][1] * .55 + Vector((0, 0, -.12)))], [.2, .17, .1], INK, 4, 2)) for i in range(0, 9, 2)]; g.add(sg, ball((1.0 * q, cy, -1.8), .6, GOLD, sub=1))
    g.add(sg, ring(1.35, .26, GOLD, (2.4 * q, 15.2, -2.3), rot(82, 0, 0), 16, 5)); [g.add(sg, star4((x * q, y, -1.3), r, SUNNY, None, 5, .5, .3), 'g') for x, y, r in ((10.6, 26.2, .9), (10.4, 13.6, .8), (6.2, 28.0 - .9, .5))]
region_kit.sockets(g, lambda p, n: mix(rgb('#8a4a2a'), rgb('#ffe0a0'), .5 + .5 * n[1]))
region_kit.finish(S, g, [(['cherry1', 'cherry2', 'foxstone', 'stallred', 'stallblue', 'maskrack', 'pinwheels', 'bridge', 'fishbowl', 'willowF'], 2, (0, 24, -.95), 8), (['stage', 'masktotem', 'bigdrum', 'fanstand', 'burst', 'mortars', 'rocketrack', 'flagpoleF', 'lampS'], 2, (0, 24, -.95), 8), (['petalpile', 'grassF', 'footlamp', 'tulipF', 'barrel', 'lotusF', 'floatlamp', 'confetti', 'picnic', 'sparkler', 'stairs', 'ledgeS'], 1.5, (0, 20, -1.0), 3), (['cliffS1', 'cliffS2', 'wheel', 'farpagoda'], 4, (0, 40, -1.0), 24), (['papercastle'], 0, (0, 60, -1.3), 76)], 'festival', (.22, .12, .28), sys.argv)
