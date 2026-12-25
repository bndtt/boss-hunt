"""Underworld scenery and its boss gate: lily shore, river of souls, field of giants, street of lanterns, court of judgement.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_underworld.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from underworld_kit import *
import region_kit
fresh()
S = Asset('UnderworldScenery'); rnd = random.Random(21)
def seg(n): S.seg(n, (0, 0, 0)); return n
def put(nm, shapes, at=(0, 0, 0), m=None, k=1.0): stamp(S, nm, shapes, at, m, k)
stone = lambda p, n: mix(rgb('#3c3560'), rgb('#a99fd0'), .48 + .46 * n[1] - .16 * n[2]); stone2 = lambda p, n: mix(rgb('#2a2450'), rgb('#7a70b0'), .48 + .46 * n[1] - .16 * n[2]); ink = lambda p, n: mix(rgb('#151030'), rgb('#4c4290'), .45 + .48 * n[1] - .12 * n[2])
bark = lambda p, n: mix(rgb('#231738'), rgb('#7d6294'), .42 + .4 * n[1] + .16 * math.sin(p[1] * 2.3 + p[0] * 3)); redwood = lambda p, n: mix(rgb('#7a1030'), rgb('#f2404a'), .48 + .4 * n[1] - .15 * n[2]); tile = lambda p, n: mix(rgb('#1a1440'), rgb('#6a58c8'), .5 + .45 * n[1])
WARM, WARM2 = '#ff9a3c', '#ffcf6a'

def spike(p0, p1, r, color, bend=(0, 0, 0), flat=.45, seg=6, n=6, up=(0, 1, 0), hard=50): p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r, r * .8, .008], color, seg, n, flat, up, hard)

# ---- lily shore
nm = seg('willow'); S.add(nm, tube([(0, -.6, 0), (1.3, 5, .3), (-.5, 11, 0), (.8, 17, .4)], [1.7, 1.15, .9, .5], bark, 8, 11, 1, (0, 0, 1)))
for i in range(6):
    a = i / 6 * math.tau + .3; L = 7.5 + (i % 3) * 1.4; h = 12.5 + (i % 3) * 2.2; tip = (math.cos(a) * L, h + 4.4, math.sin(a) * L); S.add(nm, tube([(0, h - 1, 0), (math.cos(a) * L * .5, h + 3.6, math.sin(a) * L * .5), tip], [.6, .4, .16], bark, 6, 6))
    for k in range(4):
        u = .45 + k * .19; x, z = math.cos(a + .12 * (k - 1)) * L * u, math.sin(a + .12 * (k - 1)) * L * u; y = h + 2 + 3 * u; D = 6 + 1.7 * ((i * 3 + k * 5) % 4); S.add(nm, tube([(x, y, z), (x * 1.05, y - D * .55, z * 1.05), (x * 1.02, y - D, z * 1.02)], [.17, .34, .03], lambda p, n: mix(rgb('#4fe8dc'), rgb('#4a3a90'), smooth(5, 15, p[1])), 4, 4, .5, (0, 0, 1)))
nm = seg('deadtree'); S.add(nm, tube([(0, -.6, 0), (-1.0, 4, 0), (.9, 8.4, .4), (-.3, 13, 0), (.8, 16.8, 0)], [1.4, 1.0, .8, .5, .06], bark, 8, 12, 1, (0, 0, 1)))
for a, h, L in ((.5, 7.6, 6), (2.7, 9.4, 5.2), (4.4, 11, 4.6), (1.6, 12.6, 3.6)): d = Vector((math.cos(a), 0, math.sin(a))); S.add(nm, tube([(0, h, 0), d * L * .5 + Vector((0, h + .6, 0)), d * L + Vector((0, h + 3.6, 0))], [.45, .3, .04], bark, 6, 6)); S.add(nm, tube([d * L * .55 + Vector((0, h + .8, 0)), d * L * .85 + Vector((d.z * 1.4, h + .5, -d.x * 1.4)), d * L * 1.1 + Vector((d.z * 2.4, h + 2.2, -d.x * 2.4))], [.24, .16, .03], bark, 5, 4))
for sh, m in flame((.7, 16.4, 0), 2.6, .75): S.add(nm, sh, m)
nm = seg('lilies'); [put(nm, lily((x, -.1, z), k, i, (lx, lz), petals=5, fine=False)) for i, (x, z, k, lx, lz) in enumerate(((0, 0, .85, .2, 0), (1.5, .7, .68, .4, .2), (-1.3, .6, .74, -.4, .1)))]
nm = seg('lily1'); put(nm, lily((0, -.1, 0), .95, 0, (.3, .1), fine=False)); [S.add(nm, tube([(0, 0, 0), (math.cos(a) * .7, 1.1, math.sin(a) * .7), (math.cos(a) * 1.5, .7, math.sin(a) * 1.5)], [.1, .16, .01], '#3c7a68', 3, 3, .4)) for a in (.4, 2.4, 4.5)]
nm = seg('ghostgrass')
for i in range(9): a = i * 2.4; d = .25 + .13 * i; L = 1.3 + .3 * (i % 4); S.add(nm, tube([(math.cos(a) * d, -.1, math.sin(a) * d), (math.cos(a) * (d + .3), L * .6, math.sin(a) * (d + .3)), (math.cos(a) * (d + .9), L, math.sin(a) * (d + .9))], [.15, .12, .01], grad('#2f3a78', '#5fe0d0', 0, 1.9, .1), 3, 3, .4))
nm = seg('jizo') # small stone figures with red bibs, watching the road
for x, z, k, t in ((0, 0, 1.15, 0), (2.5, .5, .85, -12), (-2.4, .4, .95, 10)): put(nm, [(lathe([(1.15, 0), (1.2, .5), (.9, .6)], stone2, 8), 'm'), (lathe([(.85, .6), (.95, 1.4), (.72, 2.6), (.4, 2.9)], stone, 9), 'm'), (ball((0, 3.5, 0), (.78, .82, .76), stone, sub=2), 'm'), (lathe([(.86, 2.75), (1.0, 2.2), (.98, 1.75), (.8, 1.8)], redwood, 9), 'm'), (ball((.27, 3.5, -.7), (.1, .05, .06), DARK, sub=1), 'm'), (ball((-.27, 3.5, -.7), (.1, .05, .06), DARK, sub=1), 'm')], (x, 0, z), rot(0, t, 0), k)

# ---- river of souls
nm = seg('cairn'); y = 0
for i, r in enumerate((2.5, 2.0, 1.65, 1.25, .95, .6)): S.add(nm, rock((.25 * math.sin(i * 2.2), y + r * .36, .2 * math.cos(i * 1.7)), (r * 2, r * .8, r * 1.8), stone, 40 + i, 16)); y += r * .66
for sh, m in flame((0, y - .1, 0), 1.7, .5): S.add(nm, sh, m)
for x, z, r in ((3.2, .8, 1.1), (-2.9, -1, 1.3)): S.add(nm, rock((x, r * .3, z), (r * 2, r * .9, r * 1.7), stone2, 60 + int(r * 10), 14)); S.add(nm, rock((x + .1, r * .95, z), (r * 1.2, r * .6, r), stone, 70 + int(r * 10), 12))
nm = seg('wreck') # a ferry that did not make it: keel, ribs, half a mast and a torn sail
keel = [(-7, 3.6, 0), (-5, 1.2, 0), (0, .3, 0), (5, .8, 0), (7.4, 3.0, 0)]; S.add(nm, tube(keel, [.5, .7, .75, .7, .4], ink, 6, 12)); PK = catmull(keel, 10)
for i in range(1, 10):
    L = 3.4 - .28 * abs(i - 5); hi = (1.1, .55, 1.2, .9, 1.25, .5, 1.1, .8, 1)[i - 1]
    for q in (1, -1): S.add(nm, tube([PK[i], PK[i] + Vector((0, .8, q * L * .7)), PK[i] + Vector((.3, 3.8 * hi + .4, q * L))], [.36, .32, .1], ink, 5, 5))
for q in (1, -1):
    for h, a, b in ((1.2, 1, 9), (2.2, 2, 6 if q > 0 else 9)): S.add(nm, tube([PK[i] + Vector((0, h, q * (3.0 - .27 * abs(i - 5)))) for i in range(a, b)], [.3] * 5, bark, 4, 8, 1.0))
S.add(nm, tube([(-.6, .5, 0), (.8, 8, .4), (1.6, 15, 1.2)], [.55, .42, .25], bark, 7, 5, 1, (0, 0, 1))); S.add(nm, tube([(-3.2, 12.2, 1.6), (1.3, 12.9, .8), (5.4, 13.4, 0)], [.22, .3, .2], bark, 5, 4))
S.add(nm, plate([(-3, 12.2), (1, 12.8), (5, 13.2), (4.6, 9.2), (5.2, 6.4), (3.3, 7.4), (2.2, 4.4), (.6, 7), (-1.2, 5.2), (-1.8, 8), (-3.4, 6.6)], .28, lambda p, n: mix(rgb('#6a3f8a'), rgb('#d9b8ee'), smooth(4, 13, p[1])), rot(4, 6, 0), (0, 0, .2)))
nm = seg('bonepost') # posts of the old pier, each with a little fire
for x, z, h in ((0, 0, 11), (3.4, 1.6, 7.4), (-3.2, 1.2, 8.6)): S.add(nm, tube([(x, -.5, z), (x + .3, h * .5, z), (x - .1, h, z + .2)], [.75, .55, .6], BONE, 8, 6, 1, (0, 0, 1))); [S.add(nm, ball((x - .1 + d, h + .1, z + .2), .72, BONE, sub=1, hard=80)) for d in (-.45, .45)]; [S.add(nm, sh, m) for sh, m in flame((x - .1, h + .3, z + .2), h * .24, h * .07)]
for p0, p1 in (((0, 8.6, 0), (3.4, 6, 1.6)), ((0, 8.6, 0), (-3.2, 6.8, 1.2))): c = (Vector(p0) + Vector(p1)) / 2 - Vector((0, 1.5, 0)); S.add(nm, tube([p0, c, p1], [.16] * 3, redwood, 5, 7))
nm = seg('soullotus') # a floating lamp for somebody
for i in range(8): a = i / 8 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); S.add(nm, tube([d * .5 + Vector((0, .15, 0)), d * 1.4 + Vector((0, .3, 0)), d * 1.9 + Vector((0, 1.1, 0))], [.3, .62, .03], lambda p, n: mix(rgb('#7a5ad8'), rgb('#ffd0f4'), smooth(.1, 1.1, p[1])), 5, 4, .35))
for sh, m in flame((0, .4, 0), 1.6, .55, color=WARM2, core='#fff2c0'): S.add(nm, sh, 'g' if m == 'g' else m)

# ---- field of giants
nm = seg('ribs')
for i, (z, k) in enumerate(((-6, .8), (-2, 1), (2, 1), (6, .84))): both = tube([(.4, 1.0, z), (6.6 * k, 3, z + .4), (8.4 * k, 10 * k, z + .8), (4.6 * k, 17 * k, z + 1.4), (1.2, 19.4 * k, z + 2.0)], [.95, 1.1, .95, .7, .05], BONE, 7, 14, 1, (0, 0, 1)); S.add(nm, both); S.add(nm, mirror(both)) if i != 2 else S.add(nm, tube([(-.4, 1, z), (-6.6, 3, z + .4), (-8.2, 8.4, z + .6)], [.95, 1.1, .8], BONE, 7, 8, 1, (0, 0, 1)))
for i in range(7): z = -9 + i * 3; S.add(nm, lathe([(.9, -1.2), (1.35, -.8), (1.0, 0), (1.35, .8), (.9, 1.2)], BONE, 8, (0, .9, z), rot(90, 0, 0))); S.add(nm, spike(Vector((0, 1.6, z)), Vector((0, 4, z + .8)), .6, BONE, (0, 0, 0), .6, 5, 3)) if i % 2 else None
H_, J_ = skull(1100, FIRE); nm = seg('giantskull'); put(nm, H_, (0, 3.9, 0), rot(-12, 14, -9), 4.6)
for q in (1, -1): put(nm, [(tube([(q * .8, .9, 0), (q * 1.7, 1.2, .1), (q * 2.0, 2.0, -.3), (q * 1.6, 2.7, -.9)], [.34, .28, .17, .01], ink, 8, 10), 'm')], (0, 3.9, 0), rot(-12, 14, -9), 4.6)
for x, z, r in ((4.6, -2.4, 2.4), (-4.8, -1.8, 2.8), (.6, -5.0, 1.8)): S.add(nm, rock((x, r * .15, z), (r * 2.2, r, r * 1.8), stone2, 90 + int(r * 10), 14))
put(nm, lily((5.4, .6, -3.6), .8)); put(nm, lily((-5.6, .7, -3.2), .9, 1))
nm = seg('gianthand') # it was reaching for the road
S.add(nm, tube([(0, -1, 0), (.4, 4, .3)], [1.5, 1.3], BONE, 8, 2, 1, (0, 0, 1))); S.add(nm, tube([(1.7, -1, .4), (1.5, 4, .3)], [1.1, 1.0], BONE, 8, 2, 1, (0, 0, 1))); S.add(nm, blob([ball((.8, 6.2, .2), (3.0, 2.8, 1.3), BONE), ball((.8, 4.4, .2), (2.2, 1.4, 1.3), BONE)], .4, 220))
for i, (x, l1, l2, lean) in enumerate(((-1.6, 4.6, 3.6, -2.0), (.1, 5.4, 4.2, -.5), (1.8, 5.0, 3.9, 1.0), (3.3, 4.0, 3.0, 2.4))): a = Vector((x, 8.0, 0)); b = a + Vector((lean * .5, l1, .5)); c = b + Vector((lean * .4, l2 * .75, -2.4)); d = c + Vector((lean * .1, .4, -2.6)); [S.add(nm, sh) for sh in (tube([a, (a + b) / 2, b], [.7, .5, .7], BONE, 6, 2), ball(tuple(b), .85, BONE, sub=1, hard=80), tube([b, (b + c) / 2, c], [.6, .42, .6], BONE, 6, 2), ball(tuple(c), .7, BONE, sub=1, hard=80))]; S.add(nm, tube([c, d], [.5, .04], BONE, 6, 3))
a, b, c = Vector((-1.6, 5.4, -.2)), Vector((-4.6, 7.6, -1.6)), Vector((-5.4, 10.2, -3.6)); [S.add(nm, sh) for sh in bone(a, b, .66, None, 1.5, 3)[:3]]; S.add(nm, tube([b, (b + c) / 2, c], [.6, .5, .04], BONE, 6, 4))
nm = seg('smallskull'); h_, _ = skull(260, FIRE, teeth=False); put(nm, h_, (0, .7, 0), rot(-8, 10, 6), .95); S.add(nm, tube([(1.4, .15, .6), (2.8, .35, -.3)], [.2, .2], BONE, 5, 2)); S.add(nm, ball((2.8, .35, -.3), .34, BONE, sub=1)); S.add(nm, ball((1.4, .2, .6), .34, BONE, sub=1))
nm = seg('bonebits')
for x, z, a, L in ((0, 0, .3, 1.5), (1.3, .9, 2.0, 1.1), (-1.1, .7, 1.1, 1.2)): p0 = Vector((x, .2, z)); d = Vector((math.cos(a), .05, math.sin(a))) * L; S.add(nm, tube([p0 - d, p0, p0 + d], [.2, .15, .2], BONE, 5, 2)); [S.add(nm, ball(tuple(p0 + d * q), .33, BONE, sub=1)) for q in (1, -1)]
nm = seg('hornspire'); S.add(nm, tube([(0, -.8, 0), (1.6, 7, 0), (1.2, 14, 1), (-2.4, 20.5, 2.4)], [2.5, 2.0, 1.2, .04], lambda p, n: mix(ink(p, n), rgb('#7a5ad8'), .6 * smooth(12, 21, p[1])), 9, 16, 1, (0, 0, 1), 34)); [S.add(nm, ring(r, .3, GOLD if y < 6 else VIOLET, (x, y, z), rot(0, 0, -tl), 16, 5), 'm' if y < 6 else 'g') for x, y, z, r, tl in ((.75, 3, 0, 2.35, 14), (1.5, 9.4, .25, 1.75, 4))]
S.add(nm, tube([(2.4, -.5, 2), (3.8, 4, 2.2), (3.0, 8.4, 3.2)], [1.2, .85, .03], ink, 7, 8, 1, (0, 0, 1)))

# ---- street of lanterns
def lamp(nm, x, y, z, k, lit=WARM): # a paper lantern
    S.add(nm, lathe([(.5 * k, -1.0 * k), (1.0 * k, -.6 * k), (1.15 * k, 0), (1.0 * k, .6 * k), (.5 * k, 1.0 * k)], lambda p, n: mix(rgb('#ff4a3c'), rgb('#ffc86a'), .5 + .45 * math.sin((p[1] - y) * 7 / k)), 9, (x, y, z), hard=60), 'g')
    for d in (1.05, -1.05): S.add(nm, lathe([(.55 * k, -.12 * k), (.55 * k, .12 * k)], ink, 9, (x, y + d * k, z)))
    S.add(nm, tube([(x, y - 1.1 * k, z), (x, y - 2.2 * k, z)], [.14 * k, .05 * k], redwood, 4, 1, 1, (0, 0, 1)))
nm = seg('lanternpole'); S.add(nm, tube([(0, -.5, 0), (0, 9, 0), (0, 18.4, 0)], [.7, .5, .4], redwood, 8, 2, 1, (0, 0, 1))); S.add(nm, lathe([(1.5, -.2), (1.4, 1.0), (.9, 1.5)], stone2, 8, hard=25)); S.add(nm, spike((0, 18.2, 0), (0, 20.6, 0), .5, GOLD, (0, 0, 0), 1, 6, 3, (0, 0, 1)))
for y, L in ((16.4, 4.6), (11.6, 3.7)):
    S.add(nm, tube([(-L, y + .9, 0), (0, y, 0), (L, y + .9, 0)], [.18, .32, .18], redwood, 6, 8))
    for q in (1, -1): S.add(nm, tube([(q * L * .86, y + .7, 0), (q * L * .86, y - .5, 0)], [.05, .05], ink, 3, 1, 1, (0, 0, 1))); lamp(nm, q * L * .86, y - 1.8, 0, 1.15)
nm = seg('redgate'); T_ = lambda q: tube([(q * 6.4, -.5, 0), (q * 6.0, 7, 0), (q * 5.6, 14, 0)], [.85, .75, .65], redwood, 9, 3, 1, (0, 0, 1))
for q in (1, -1): S.add(nm, T_(q)); S.add(nm, lathe([(1.2, -.2), (1.15, 1.4), (.95, 1.6)], ink, 9, (q * 6.4, 0, 0)))
S.add(nm, box((0, 11, 0), (14.4, 1.0, .9), redwood, None, .1)); S.add(nm, tube([(-9.4, 15.8, 0), (-5, 14.5, 0), (0, 14.2, 0), (5, 14.5, 0), (9.4, 15.8, 0)], [.75] * 5, redwood, 4, 10)); S.add(nm, tube([(-9.9, 16.8, 0), (-5, 15.4, 0), (0, 15.1, 0), (5, 15.4, 0), (9.9, 16.8, 0)], [.85] * 5, tile, 4, 10, .7)); S.add(nm, box((0, 12.7, -.2), (1.7, 2.5, .7), GOLD, None, .15)); lamp(nm, -3.2, 8.4, 0, 1.2); lamp(nm, 3.2, 8.4, 0, 1.2)
h2, _ = skull(300, FIRE, teeth=False); put(nm, h2, (0, 12.8, -.75), None, .62)
nm = seg('stall'); [S.add(nm, box((x, 3.6, z), (.45, 7.4, .45), redwood, None, .05)) for x in (-3.6, 3.6) for z in (-2, 2)]; S.add(nm, box((0, 2.5, -1.9), (7.8, .5, 1.6), bark, None, .08)); S.add(nm, box((0, 1.2, -1.7), (7.2, 2.3, .3), lambda p, n: redwood(p, n) if int((p[0] + 20) / 1.2) % 2 else mix(rgb('#b8a8d8'), rgb('#f6eeff'), .5 + .5 * n[1]))); S.add(nm, roof((0, 7.2, 0), 11, 7.6, 2.8, lift=1.3, col=tile, ridge=.55)); lamp(nm, -4.4, 5.9, -3, .85); lamp(nm, 4.4, 5.9, -3, .85)
for i in range(3): put(nm, h2, (-2.2 + i * 2.2, 3.45, -1.9), rot(0, 14 * (i - 1), 0), .68)
nm = seg('tombs')
for x, z, h, t in ((0, 0, 5.2, -4), (3.4, .8, 3.8, 9), (-3.2, .5, 4.2, 7), (1.6, 2.6, 3.4, -8)): put(nm, [(box((0, .4, 0), (2.7, .9, 1.9), stone2, None, .1), 'm'), (plate([(-1, .8), (1, .8), (1, h * .8), (.7, h * .95), (0, h), (-.7, h * .95), (-1, h * .8)], .9, stone), 'm'), (ring(.46, .1, FIRE, (0, h * .72, -.5), rot(90, 0, 0), 12, 4), 'g'), (box((0, h * .4, -.46), (.16, h * .32, .1), DARK), 'm')], (x, 0, z), rot(0, 6 * t, t * .6))
put(nm, lily((-1.4, 0, -1.6), .7)); put(nm, lily((4.6, 0, -.8), .62, 2))
nm = seg('candles')
for x, z, h, r in ((0, 0, 1.8, .42), (.95, .3, 1.1, .36), (-.75, .5, 1.35, .34), (.2, .95, .8, .32)): S.add(nm, lathe([(r * 1.7, -.05), (r * 1.25, .2), (r, .45), (r * .95, h), (r * .5, h + .04)], lambda p, n: mix(rgb('#8a6ab8'), rgb('#fff0d8'), .5 + .5 * n[1] + .1), 7, (x, 0, z))); S.add(nm, spike((x, h - .1, z), (x + .06, h + .95, z), .24, FIRE, (0, 0, 0), 1, 5, 4, (0, 0, 1)), 'g')

# ---- court of judgement
nm = seg('pillarU'); S.add(nm, lathe([(2.6, -.3), (2.6, 1), (2.1, 1.5), (1.65, 2.1), (1.5, 17.6), (2.0, 18.6), (2.7, 19.2), (2.7, 20)], ink, 10, hard=28)); [S.add(nm, ring(r, .26, GOLD, (0, y, 0), None, 14, 4)) for r, y in ((1.95, 1.8), (1.72, 17.5), (2.7, 19.6))]; n_ = 26; S.add(nm, tube([(math.cos(i / n_ * 15) * 1.85, 2.4 + 14.4 * i / n_, math.sin(i / n_ * 15) * 1.85) for i in range(n_ + 1)], [.05, .34, .34, .34, .2], redwood, 5, 40, .8)); put(nm, h_, (0, 21.6, 0), None, 1.75)
for sh, m in flame((0, 22.8, .3), 3.2, 1.0): S.add(nm, sh, m)
nm = seg('bannerU'); S.add(nm, lathe([(1.3, -.2), (1.2, .9), (.5, 1.3)], stone2, 8, hard=20)); S.add(nm, tube([(0, .8, 0), (0, 17, 0)], [.34, .28], ink, 6, 1, 1, (0, 0, 1))); S.add(nm, tube([(-2.7, 15.6, 0), (2.7, 15.6, 0)], [.22, .22], GOLD, 5, 1)); S.add(nm, plate([(-2.3, 15.4), (2.3, 15.4), (2.2, 6), (1.2, 4.2), (.5, 5.6), (-.4, 3.4), (-1.3, 5.4), (-2.2, 4.6)], .24, lambda p, n: mix(rgb('#5a0a2a'), rgb('#e23048'), smooth(3, 15, p[1])), None, (0, 0, -.35))); put(nm, h2, (0, 11.6, -.6), None, 1.35); [S.add(nm, box((0, y, -.55), (w, .3, .15), GOLD)) for y, w in ((8.9, 1.9), (8.2, 1.2), (7.5, 1.6))]; [S.add(nm, spike((q * 2.7, 15.6, 0), (q * 3.8, 16.5, 0), .3, GOLD, (0, -.2, 0), 1, 5, 3)) for q in (1, -1)]; S.add(nm, spike((0, 16.8, 0), (0, 18.8, 0), .4, GOLD, (0, 0, 0), 1, 6, 3, (0, 0, 1)))
nm = seg('scales') # one pan holds a soul, the other a feather of stone, and the soul is heavier
[S.add(nm, box((0, .5 + i * .9, 0), (7 - i * 1.7, 1, 5 - i * 1.2), stone2 if i % 2 else stone, None, .15)) for i in range(3)]; S.add(nm, lathe([(1.1, 2.7), (.7, 3.4), (.45, 5), (.45, 10.4), (.8, 11), (.3, 11.6)], GOLD, 9)); beam = [(-5.4, 9.2, 0), (-2.6, 10.6, 0), (0, 11, 0), (2.6, 11.6, 0), (5.4, 12.8, 0)]; S.add(nm, tube(beam, [.2, .36, .5, .36, .2], GOLD, 7, 12)); put(nm, h2, (0, 12.4, -.1), None, 1.1)
for x, y, soul_ in ((-5.4, 9.2, True), (5.4, 12.8, False)):
    for a in (0, 2.1, 4.2): S.add(nm, tube([(x, y, 0), (x + math.cos(a) * 1.7, y - 3.8, math.sin(a) * 1.7)], [.07, .07], ink, 3, 1, 1, (0, 0, 1)))
    S.add(nm, lathe([(.3, -4.5), (1.3, -4.3), (1.9, -3.75), (1.75, -3.7), (1.1, -4.1), (.1, -4.2)], GOLD, 12, (x, y, 0)))
    if soul_: S.add(nm, ball((x, y - 3.1, 0), (.95, .95, .95), FIRE, sub=2), 'g'); S.add(nm, spike((x, y - 2.6, 0), (x + .3, y - .9, 0), .65, FIRE, (.1, 0, 0), 1, 6, 4, (0, 0, 1)), 'g'); [S.add(nm, ball((x + d, y - 3.0, -.88), (.13, .2, .1), DARK, sub=1)) for d in (-.3, .3)]
    else: S.add(nm, plate([(0, -1.5), (.5, -.6), (.55, .6), (0, 1.8), (-.4, .7), (-.42, -.6)], .25, lambda p, n: mix(rgb('#a99fd0'), rgb('#ffffff'), .6 + .4 * n[1]), rot(20, 0, 66), (x, y - 3.6, 0)))
nm = seg('mirror') # shows what you did
[S.add(nm, box((0, .5 + i * .8, .2 * i), (8 - i * 1.5, 1, 4 - i * .8), stone if i % 2 else stone2, None, .15)) for i in range(2)]; S.add(nm, ring(4.1, .72, ink, (0, 7.2, 0), rot(90, 0, 0), 26, 7)); S.add(nm, ring(3.55, .24, GOLD, (0, 7.2, -.45), rot(90, 0, 0), 26, 4)); S.add(nm, lathe([(3.5, -.1), (3.5, .1)], lambda p, n: mix(rgb('#7a4ae0'), rgb('#7ff6ea'), smooth(3.6, 0, math.hypot(p[0], p[1] - 7.2) + .7 * math.sin(math.atan2(p[1] - 7.2, p[0]) * 3))), 26, (0, 7.2, 0), rot(90, 0, 0)), 'g')
for i in range(8): a = i / 8 * math.tau + .39; d = Vector((math.cos(a), math.sin(a), 0)); S.add(nm, spike(Vector((0, 7.2, 0)) + d * 4.4, Vector((0, 7.2, 0)) + d * (6.2 if i % 2 else 7.2), .6, GOLD if i % 2 else ink, (0, 0, 0), .7, 5, 3, (0, 0, 1)))
put(nm, h2, (0, 11.7, -.5), None, 1.0)

# ---- edges
crag = lambda p, n: mix(mix(rgb('#1f1a40'), rgb('#6f62a8'), .44 + .4 * n[1] - .3 * n[2] + .1 * math.sin(p[1] * .6)), rgb('#3fd0c4'), .5 * smooth(5, -3, p[1]))
for nm, sd in (('cliffU1', 3), ('cliffU2', 8)):
    seg(nm); r = random.Random(sd)
    for i in range(6): x = -20 + i * 8; h = r.uniform(30, 50); S.add(nm, rock((x, h / 2 - 5, r.uniform(0, 5)), (r.uniform(10, 14), h, r.uniform(13, 18)), crag, sd * 20 + i, 20)); S.add(nm, spike((x + r.uniform(-2, 2), h - 10, 3), (x + r.uniform(-5, 5), h + r.uniform(6, 15), 5), r.uniform(3, 4.6), crag, (r.uniform(-1, 1), 0, 0), .9, 5, 4, (0, 0, 1), 14))
    for i in range(4): x = -17 + i * 11 + r.uniform(-2, 2); h = r.uniform(8, 17); S.add(nm, rock((x, h / 2 - 2, -7), (r.uniform(7, 10), h, r.uniform(6, 9)), crag, sd * 50 + i, 15))
    for x, y0, y1 in ((-9, 4, 19), (7, 7, 25)): S.add(nm, tube([(x, y0, -8.2), (x + 1.6, (y0 + y1) / 2, -7.4), (x - .8, y1, -5.4)], [.08, .5, .05], FIRE if sd == 3 else VIOLET, 4, 5, .5, (0, 0, 1)), 'g')
hc, _ = skull(420, FIRE, stone, teeth=False); hs, js = skull(700, FIRE, stone); put('cliffU2', hc, (3, 15, -9), rot(-6, -8, 4), 5.2) # one of the rocks watches the road
nm = seg('ledgeU'); r = random.Random(4)
for i in range(6): x = -11.2 + i * 4.5; S.add(nm, rock((x, 2.9, r.uniform(-.2, .3)), (r.uniform(5, 5.8), 7, r.uniform(2.6, 3.4)), stone2, 80 + i, 12))
S.add(nm, box((0, 6.15, 0), (26.6, .5, 2.6), ink, None, .1))
for i in range(7): x = -12 + i * 4; S.add(nm, lathe([(.36, 6), (.22, 7.6), (.3, 8.8), (.5, 9.1), (.36, 9.6), (.02, 9.7)], BONE, 5, (x, 0, 0), hard=80))
S.add(nm, tube([(-13.2, 7.9, 0), (0, 7.7, 0), (13.2, 7.9, 0)], [.17] * 3, BONE, 4, 2)); hl, _ = skull(130, FIRE, teeth=False); put(nm, hl[:1], (0, 10, -.1), None, .75)
nm = seg('lampU'); S.add(nm, lathe([(1.6, -.1), (1.5, .7), (.85, 1.1), (.55, 1.7), (.5, 4.4), (1.1, 4.9), (1.45, 5.3)], stone2, 6, hard=22)); S.add(nm, lathe([(.95, 5.4), (1.1, 6.3), (.95, 7.2)], FIRE, 6, hard=40), 'g'); [S.add(nm, tube([(math.cos(a) * 1.05, 5.3, math.sin(a) * 1.05), (math.cos(a) * 1.05, 7.3, math.sin(a) * 1.05)], [.13, .13], ink, 4, 1, 1, (0, 0, 1))) for a in [i / 6 * math.tau for i in range(6)]]; S.add(nm, lathe([(2.2, 7.2), (2.1, 7.5), (1.0, 8.2), (.3, 8.6)], tile, 6, hard=20)); put(nm, hl, (0, 9.2, 0), rot(0, 180, 0), .72)
def rail(x, tilt):
    for q in (1, -1):
        S.add('stairs', box((x * q, 3.0, -8), (1.3, 1.9, 17.2), stone2, rot(tilt, 0, 0), .1)); S.add('stairs', tube([(x * q, 2.6, 0), (x * q, 8.6, -16)], [.3, .3], BONE, 6, 2))
        for i in range(5): z = -.2 - i * 3.9; y = -z * 6 / 16; S.add('stairs', tube([(x * q, y, z), (x * q, y + 2.8, z)], [.4, .34], BONE, 6, 1, 1, (0, 0, 1))); S.add('stairs', ball((x * q, y + 3.1, z), .6, BONE, sub=1, hard=80)) if i else put('stairs', hl, (x * q, y + 3.5, z), rot(0, 180, 0), .9)
region_kit.stairs(S, ('#6a0f2c', '#e23c4c'), ('#8a4f1c', '#f0c058'), ('#3c3560', '#a099cc'), rail)

# ---- far off: a hand that comes out of the mist, and a leaning pagoda
nm = seg('farspire'); r = random.Random(12); [S.add(nm, rock((x, h / 2 - 4, z), (w, h, w), crag, 200 + int(h), 18)) for x, h, w, z in ((0, 34, 13, 0), (8, 22, 10, 3), (-8, 26, 10, 2))]; y = 27
for w in (9.5, 7, 4.8): S.add(nm, box((0, y + 2.2, 0), (w * .66, 5, w * .66), ink, None, .1)); S.add(nm, box((0, y + 2.4, 0), (w * .42, 2.4, w * .7), WARM), 'g'); S.add(nm, roof((0, y + 4.4, 0), w * 1.4, w * 1.4, 3, lift=2, col=tile, ridge=.3)); y += 5.8
S.add(nm, spike((0, y - .6, 0), (0, y + 5, 0), .7, GOLD, (0, 0, 0), 1, 6, 4, (0, 0, 1)))

# ---- behind the arena: the Judge's hall, built round the skull of the first demon. The road ends in its mouth
nm = seg('hall'); S.add(nm, box((0, 4, 10), (130, 8, 74), stone2, None, .6)); S.add(nm, box((0, 8.4, 10), (132, 1.2, 76), redwood, None, .3))
SK = Vector((0, 33, -10)); bh, bj = skull(3000, None, BONE, 1.3, False); put(nm, bh, SK, rot(2, 0, 0), 25)
for q in (1, -1):
    S.add(nm, ball((q * 10.5, 33.6, -26), (5.4, 4.8, 4.2), FIRE, sub=2), 'g'); H0 = [(q * 17, 48, -10), (q * 34, 57, -12), (q * 43, 76, -20), (q * 36, 98, -32)]; S.add(nm, tube(H0, [8, 6.6, 4.2, .1], ink, 10, 18)); P = catmull(H0, 18)
    for i, rr in ((4, 7.3), (7, 6.2), (10, 4.9)): d = (P[i + 1] - P[i]).normalized(); o = d.cross(Vector((0, 0, 1))).normalized(); S.add(nm, ring(rr, .9, GOLD, tuple(P[i]), Matrix((o, d, o.cross(d))).transposed(), 20, 5))
    for x, w, h in ((36, 26, 30), (56, 20, 22)):
        S.add(nm, box((q * x, 8 + h / 2, 16), (w * .8, h, 34), ink, None, .4)); S.add(nm, box((q * x, 8 + h * .5, 16), (w * .6, h * .4, 34.8), WARM), 'g'); [S.add(nm, tube([(q * x + d * w * .4, 8, -2.4), (q * x + d * w * .4, 8 + h, -2.4)], [1.0, .9], redwood, 7, 1, 1, (0, 0, 1))) for d in (-1, -.33, .33, 1)]; S.add(nm, roof((q * x, 7.6 + h, 14), w * 1.4, 48, 10, lift=5, col=tile, ridge=.5))
    for sh, m in flame((q * 24, 9, -26), 13, 3.4): S.add(nm, sh, m)
    S.add(nm, lathe([(3.2, 0), (4.4, 2.4), (4.8, 3.6), (3.6, 3.2)], GOLD, 10, (q * 24, 6.6, -26)))
for i in range(8): u = (i - 3.5) / 3.5; S.add(nm, spike((u * 12.4, 14.8 + abs(u) * 1.6, -34.6 + 6 * u * u), (u * 11.8, 8.2 + abs(u) * 2.6, -35.4 + 6 * u * u), 1.75, '#fff6e2', (0, 0, 0), .8, 6, 3, (0, 0, 1)))
S.add(nm, box((0, 11, -24), (22, 14, 6), DARK)); S.add(nm, ball((0, 11.6, -26.4), (9, 6.4, 1.6), FIRE, sub=2), 'g')
for k, (w, y, h) in enumerate(((58, 55, 16), (42, 74, 13), (27, 90, 11))): S.add(nm, box((0, y + h / 2, 14), (w * .72, h, w * .5), ink, None, .4)); S.add(nm, box((0, y + h * .46, 14), (w * .6, h * .46, w * .52), WARM), 'g'); S.add(nm, roof((0, y + h - 1, 14), w * 1.25, w * .86, 9 - k, lift=5 - k * .6, col=tile, ridge=.5)); [S.add(nm, tube([(x * w * .36, y, 14 - w * .27), (x * w * .36, y + h, 14 - w * .27)], [w * .016] * 2, redwood, 6, 1, 1, (0, 0, 1))) for x in (-1, -.5, 0, .5, 1)]
S.add(nm, lathe([(1.6, 0), (2.8, 3), (1, 7), (.1, 16)], GOLD, 8, (0, 107, 14)))
for i in range(9): S.add(nm, box((0, .6 + i * .95, -58 + i * 2.8), (24, 1.2, 5), stone2 if i % 2 else stone)); S.add(nm, box((0, .72 + i * .95, -58.1 + i * 2.8), (8, 1.2, 5), redwood))

# ---- the gate: a demon's face across both doors, torn in two when they open
g = Asset('UnderworldGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0))
def pg(sg, shapes, at, m=None, k=1.0): stamp(g, sg, shapes, at, m, k)
for q in (1, -1):
    for i in range(9): y = 1.8 + i * 3.7; w = 1 - .02 * i; g.add('frame', lathe([(2.2 * w, -1.9), (3.1 * w, -1.3), (2.3 * w, 0), (3.1 * w, 1.3), (2.2 * w, 1.9)], BONE, 9, (17.6 * q, y, 0), rot(0, i * 20, q * 1.5))); g.add('frame', spike((17.6 * q + q * 2, y + .4, .6), (17.6 * q + q * 6.2, y + 2.2, 1.4), 1.05, BONE, (0, .8, 0), .7, 6, 4)) if i % 2 else None
    tusk = [(20 * q, 33, 0), (27 * q, 41, -1.5), (24 * q, 54, -4), (13 * q, 63, -6)]; g.add('frame', tube(tusk, [3.4, 3.1, 2.1, .06], ink, 10, 18)); PT = catmull(tusk, 18)
    for i, rr in ((4, 3.5), (8, 3.0), (12, 2.0)): d = (PT[i + 1] - PT[i]).normalized(); o = d.cross(Vector((0, 0, 1))).normalized(); g.add('frame', ring(rr, .42, GOLD, tuple(PT[i]), Matrix((o, d, o.cross(d))).transposed(), 18, 5))
    g.add('frame', box((25.4 * q, 12, 1), (12, 24, 3), stone2, None, .3)); g.add('frame', box((25.4 * q, 24.6, 1), (13.4, 1.4, 4.4), redwood, None, .2)); [g.add('frame', tube([(25.4 * q + d, 25, 1), (25.4 * q + d, 31 - abs(d) * .3, .6)], [.8, .04], BONE, 6, 3, 1, (0, 0, 1))) for d in (-5, -2.5, 0, 2.5, 5)]
    pg('frame', hs[:1] + [s_ for s_ in hs[1:]], (25.4 * q, 14, -1.0), None, 3.6); [g.add('frame', sh, m) for sh, m in flame((32.6 * q, 24.8, 1), 6.6, 1.7)]; g.add('frame', lathe([(2.4, -.4), (2.2, 2), (1.6, 3), (1.4, 21), (2.2, 22.6), (2.6, 24.6)], ink, 8, (32.6 * q, 0, 1))); g.add('frame', ring(1.75, .3, GOLD, (32.6 * q, 20.6, 1), None, 14, 4))
g.add('frame', box((0, 33.4, .6), (38, 5.6, 5), ink, None, .5)); g.add('frame', box((0, 36.8, .4), (42, 1.6, 6.6), redwood, None, .3)); g.add('frame', tube([(-14, 30.6, -3.6), (-6, 29.0, -3.8), (0, 28.6, -3.9), (6, 29.0, -3.8), (14, 30.6, -3.6)], [2.0, 1.8, 1.7, 1.8, 2.0], BONE, 9, 14))
top_h, top_j = skull(1500, FIRE, BONE, 1.3); pg("frame", top_h, (0, 43.8, -1.6), rot(4, 0, 0), 7.2); [g.add('frame', sh, m) for x, h, r in ((-3.4, 7, 1.9), (0, 10.5, 2.6), (3.4, 7, 1.9)) for sh, m in flame((x, 49.6, 0), h, r, (x * .4, 0, 1))]
iron = lambda p, n: mix(rgb('#201845'), rgb('#6a54b4'), .42 + .3 * n[1] - .3 * n[2] + .05 * math.sin(p[1] * 1.4))
for q in (1, -1):
    sg = 'doorR' if q > 0 else 'doorL'; X = lambda pts: [(x * q, y) for x, y in pts]; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.0), iron, None, .3)); [g.add(sg, box((6.6 * q, y, -.5), (12.9, 1.2, 2.4), GOLD, None, .25)) for y in (.9, 29)]; g.add(sg, box((12.5 * q, 15, -.5), (.9, 28, 2.2), GOLD, None, .2))
    g.add(sg, plate(X([(.15, 27), (4, 25.6), (8.4, 26.8), (11.6, 23), (10.8, 17), (11.4, 11), (8.6, 5), (4.4, 2.6), (.15, 2.2)]), 1.6, redwood, None, (0, 0, -1.0), .16)) # the mask
    g.add(sg, plate(X([(1.2, 19.4), (4.6, 20.0), (9.6, 23.6), (9.4, 20.6), (6.6, 17.0), (2.6, 16.6)]), .7, DARK, None, (0, 0, -1.9))); g.add(sg, plate(X([(2.4, 19.0), (4.8, 19.5), (8.4, 21.9), (8.2, 20.3), (6.2, 17.8), (3.2, 17.6)]), .8, FIRE, None, (0, 0, -2.0)), 'g')
    g.add(sg, tube([(.5 * q, 20.4, -2.2), (5 * q, 22.2, -2.7), (10.4 * q, 26.2, -2.0)], [.5, 1.1, .2], ink, 7, 8)); g.add(sg, tube([(.15 * q, 16.8, -2.4), (1.7 * q, 15.0, -2.9), (.3 * q, 13.9, -2.9)], [.6, .95, .4], redwood, 7, 6))
    g.add(sg, plate(X([(.12, 11.8), (4.4, 12.4), (9.2, 14.6), (9.0, 9.6), (6.6, 5.8), (.12, 4.6)]), .8, DARK, None, (0, 0, -1.9))); [g.add(sg, spike((x * q, y0, -2.3), (x * q, y1, -2.5), r_, '#fff3da', (0, 0, 0), .8, 6, 3, (0, 0, 1))) for x, y0, y1, r_ in ((1.3, 11.8, 9.4, .85), (3.4, 12.0, 9.8, .8), (7.4, 13.4, 7.2, 1.25), (5.4, 12.5, 10.4, .75), (1.4, 5.0, 7.0, .8), (3.4, 5.2, 7.4, .85), (5.6, 5.8, 11.0, 1.15))]
    g.add(sg, ball((1.6 * q, 14.2, -3.3), .7, GOLD, sub=2)); g.add(sg, ring(1.7, .32, GOLD, (1.6 * q, 12.4, -3.5), rot(82, 0, 0), 18, 5)); g.add(sg, tube([(5.4 * q, 26.4, -1.6), (8.8 * q, 27.6, -4.4), (10.4 * q, 30.2, -5.2)], [1.3, .95, .03], ink, 8, 8))
region_kit.sockets(g, lambda p, n: mix(rgb('#5a4a7c'), rgb('#e8dcf0'), .5 + .5 * n[1]))
region_kit.finish(S, g, [(['willow', 'deadtree', 'jizo', 'cairn', 'wreck', 'bonepost', 'ribs', 'giantskull', 'gianthand', 'hornspire'], 2, (0, 24, -.95), 8), (['lanternpole', 'redgate', 'stall', 'tombs', 'pillarU', 'bannerU', 'scales', 'mirror', 'lampU'], 2, (0, 24, -.95), 8), (['lilies', 'lily1', 'ghostgrass', 'soullotus', 'smallskull', 'bonebits', 'candles', 'stairs', 'ledgeU'], 1.5, (0, 20, -1.0), 3), (['cliffU1', 'cliffU2', 'farspire'], 4, (0, 40, -1.0), 20), (['hall'], 0, (0, 50, -1.5), 45)], 'underworld', (.17, .13, .32), sys.argv)
