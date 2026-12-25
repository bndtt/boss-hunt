"""Frozen Peaks scenery and its boss gate: snowy pines, hot springs, frozen lake, ice caves, summit temple; the winter palace under northern lights.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_frozen.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from frost_kit import *
import region_kit
fresh()
S = Asset('FrozenScenery'); rnd = random.Random(41); V3 = (0, 0, 1)
def seg(n): S.seg(n, (0, 0, 0)); return n
def spike(p0, p1, r, color, bend=(0, 0, 0), flat=.45, seg=6, n=6, up=(0, 1, 0), hard=50): p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r, r * .8, .008], color, seg, n, flat, up, hard)
stone = lambda p, n: mix(mix(rgb('#3a4a78'), rgb('#9fb2d8'), .46 + .44 * n[1] - .16 * n[2]), rgb('#f2f9ff'), smooth(.55, .8, n[1])); bare = lambda p, n: mix(rgb('#34436e'), rgb('#93a8d2'), .46 + .44 * n[1] - .16 * n[2]); wood = lambda p, n: mix(rgb('#4a2a30'), rgb('#b07a5c'), .46 + .36 * n[1] - .14 * n[2] + .1 * math.sin(p[1] * 3)); red = lambda p, n: mix(rgb('#8a1c34'), rgb('#ff5f58'), .48 + .42 * n[1] - .14 * n[2]); tile = lambda p, n: mix(mix(rgb('#1f3a80'), rgb('#6a9ee8'), .5 + .5 * n[1]), rgb('#f4faff'), .9 * smooth(.62, .86, n[1])); snow = lambda p, n: mix(rgb('#8fb0e0'), rgb('#f6fbff'), .56 + .44 * n[1]); needle = lambda p, n: mix(mix(rgb('#0f3f5a'), rgb('#3f9a94'), .5 + .45 * n[1]), rgb('#f2faff'), smooth(.12, .5, n[1]))
BLUE = ('#1f6fc0', '#dff8ff'); MINT = ('#1f9a9a', '#c8fff0'); LILAC = ('#5a5ad0', '#e6e4ff')
def drift(nm, x, z, r, h, k=1.4): S.add(nm, ball((x, 0, z), (r * k, h, r), snow, sub=1 if r < 2 else 2))

# ---- snowy pines
def fir(nm, H, layers, sd):
    seg(nm); r_ = random.Random(sd); S.add(nm, tube([(0, -.5, 0), (.1, H * .4, 0), (0, H * .8, 0)], [H * .036, H * .026, H * .01], wood, 6, 3, 1, V3))
    for i in range(layers):
        t = i / (layers - 1); y = H * (.16 + .6 * t); R_ = H * .27 * (1 - .74 * t); n = 16; bm = bmesh.new(); top = bm.verts.new(B((0, y + H * (.28 - .05 * t), 0))); mid, rim = [], []
        for j in range(n): a = j / n * math.tau + r_.uniform(-.05, .05); k = 1 if j % 2 == 0 else .74; mid.append(bm.verts.new(B((math.cos(a) * R_ * .55, y + H * .1 * (1 - .3 * t), math.sin(a) * R_ * .55)))); rim.append(bm.verts.new(B((math.cos(a) * R_ * k, y - (.6 if j % 2 == 0 else -.3), math.sin(a) * R_ * k))))
        low = bm.verts.new(B((0, y + H * .05, 0)))
        for j in range(n): q = (j + 1) % n; bm.faces.new((top, mid[j], mid[q])); bm.faces.new((mid[j], rim[j], rim[q], mid[q])); bm.faces.new((low, rim[q], rim[j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); S.add(nm, Shape(bm, needle, 26))
    drift(nm, 0, 0, H * .1, H * .045)
fir('snowpine1', 30, 5, 1); fir('snowpine2', 20, 4, 5)
nm = seg('snowlantern') # a dome of snowballs with a candle in it
for y, r, n in ((.5, 1.7, 9), (1.4, 1.35, 8), (2.2, .95, 6)): [S.add(nm, ball((math.cos(a) * r, y, math.sin(a) * r), .62, snow, sub=1, hard=80)) for i in range(n) for a in [i / n * math.tau + y]]
S.add(nm, ball((0, 2.9, 0), .8, snow, sub=1, hard=80)); S.add(nm, ball((0, 1.2, 0), (1.05, 1.2, 1.05), EMBER, sub=1), 'g')
nm = seg('snowman'); [S.add(nm, ball((0, y, 0), r, snow, sub=2)) for y, r in ((1.7, 2.2), (4.6, 1.6), (6.9, 1.15))]; S.add(nm, spike((0, 6.9, -1.0), (0, 6.8, -2.6), .26, '#ff8a2a', (0, 0, 0), 1, 6, 2)); [S.add(nm, ball((q * .42, 7.2, -1.0), .16, '#1c2444', sub=1)) for q in (1, -1)]; [S.add(nm, ball((x, 6.45 + .3 * abs(x), -1.02), .09, '#1c2444', sub=1)) for x in (-.5, -.25, 0, .25, .5)]; S.add(nm, ring(1.25, .3, red, (0, 5.9, 0), None, 18, 5, squash=1.2)); S.add(nm, strip_ := tube([(.7, 5.8, -1.1), (.9, 4.8, -1.75), (.8, 3.9, -1.7)], [.35, .4, .4], red, 4, 4, .3)); S.add(nm, lathe([(1.7, 7.65), (1.75, 7.85), (1.05, 7.95), (1.0, 9.3), (.02, 9.4)], bare, 12)); S.add(nm, ring(1.06, .15, red, (0, 8.1, 0), None, 14, 4))
for q in (1, -1): S.add(nm, tube([(q * 1.3, 4.9, 0), (q * 2.6, 5.6, -.2), (q * 3.6, 6.8, -.4)], [.17, .13, .04], wood, 5, 4)); S.add(nm, tube([(q * 2.8, 5.8, -.2), (q * 3.6, 5.7, -.5)], [.1, .03], wood, 4, 1))
nm = seg('rocksnow'); S.add(nm, rock((0, 2.4, 0), (6.4, 6, 5.4), stone, 3, 20)); S.add(nm, rock((3.4, 1.0, -.8), (3.4, 3, 3.2), stone, 4, 14)); drift(nm, -1.4, -1.8, 3.0, .9)
nm = seg('snowtuft')
for i in range(7): a = i * 2.4; d = .2 + .12 * i; L = 1.2 + .3 * (i % 3); S.add(nm, tube([(math.cos(a) * d, -.1, math.sin(a) * d), (math.cos(a) * (d + .7), L, math.sin(a) * (d + .7))], [.14, .01], grad('#4f8aa8', '#e8fbff', 0, 1.7, .1), 3, 2, .4))
drift(nm, 0, 0, .8, .22)
nm = seg('berrybush'); [S.add(nm, ball((x, r * .55, z), (r, r * .8, r), needle, sub=1)) for x, z, r in ((0, 0, 1.3), (1.2, .4, .9), (-1.0, .5, 1.0))]; [S.add(nm, ball((math.cos(a) * 1.2, .8 + .5 * (i % 2), math.sin(a) * 1.0 - .2), .2, '#ff4a4a', sub=1)) for i, a in enumerate((.3, 1.6, 2.9, 4.0, 5.2))]
nm = seg('snowpile'); drift(nm, 0, 0, 1.5, .7); drift(nm, 1.4, .5, .9, .4)

# ---- hot springs
nm = seg('spring'); S.add(nm, lathe([(.02, .62), (4.2, .56), (4.4, .3)], lambda p, n: mix(rgb('#d4fff2'), rgb('#3fd0dc'), smooth(1.4, 4.2, math.hypot(p[0], p[2]))), 20), 'g')
for i in range(11): a = i / 11 * math.tau; S.add(nm, rock((math.cos(a) * 5.0, .7, math.sin(a) * 4.9), (2.9, 1.9 + .7 * (i % 2), 2.6), stone, 40 + i, 13))
for x, z, h in ((-1.6, .8, 5.4), (1.4, -.6, 6.8), (.2, 2.0, 4.4)): S.add(nm, tube([(x, .6, z), (x + .7, .6 + h * .3, z), (x - .4, .6 + h * .66, z), (x + .4, .6 + h, z)], [.3, .8, .6, .02], '#e6fffb', 6, 7, 1, V3), 't')
nm = seg('bathhouse'); S.add(nm, box((0, .6, 0), (9, 1.3, 7), bare, None, .15)); S.add(nm, box((0, 3.6, .6), (7.2, 5, 4.8), wood, None, .1)); [S.add(nm, box((x, 3.6, -1.85), (1.5, 3.2, .2), EMBER), 'g') for x in (-2.2, 2.2)]; S.add(nm, box((0, 3.2, -1.95), (2.0, 4.0, .3), red, None, .05)); [S.add(nm, box((x, 2.6 + .1, -3.0), (.4, 5.2, .4), red)) for x in (-3.9, 3.9)]; S.add(nm, roof((0, 6.0, 0), 11.6, 9.4, 3.6, lift=1.5, col=tile, ridge=.5)); icicles(S, nm, [(x, 5.95, -4.5) for x in (-4.4, -2.6, -.8, 1.2, 3.2, 4.8)], 1.3, .2); [S.add(nm, lathe([(.35, 4.2), (.6, 4.7), (.35, 5.2)], '#ff8a4a', 6, (x, 0, -3.4)), 'g') for x in (-3.9, 3.9)]
nm = seg('steamvent'); [S.add(nm, rock((math.cos(a) * 1.7, .7, math.sin(a) * 1.7), (2.2, 2.0 + (i % 2), 2), stone, 60 + i, 12)) for i, a in enumerate([k / 5 * math.tau for k in range(5)])]; [S.add(nm, tube([(x, .8, z), (x + .8, .8 + h * .3, z), (x - .5, .8 + h * .68, z), (x + .6, .8 + h, z)], [.4, 1.2 * k, .9 * k, .02], '#e6fffb', 7, 8, 1, V3), 't') for x, z, h, k in ((0, 0, 14, 1.0), (.6, .4, 9, .7))]; S.add(nm, ball((0, .7, 0), (.9, .3, .9), '#9ff4ff', sub=1), 'g')
nm = seg('lanternpost'); S.add(nm, box((0, 6, 0), (.6, 12.6, .6), wood, None, .06)); S.add(nm, box((0, 11.4, -1.4), (.4, .4, 4.2), wood)); S.add(nm, roof((0, 12.2, -1.0), 3.0, 5.4, 1.1, lift=.5, col=tile, ridge=.4)); S.add(nm, lathe([(.6, 8.0), (1.05, 8.5), (1.1, 9.4), (.6, 10.1)], EMBER, 8, (0, 0, -2.8), hard=40), 'g'); [S.add(nm, lathe([(.7, y - .12), (.7, y + .12)], bare, 8, (0, 0, -2.8))) for y in (7.95, 10.15)]; S.add(nm, tube([(0, 10.2, -2.8), (0, 11.3, -2.8)], [.06, .06], bare, 3, 1, 1, V3)); drift(nm, 0, 0, 1.5, .6)
nm = seg('steamrock'); S.add(nm, rock((0, .8, 0), (2.4, 2, 2.2), stone, 71, 14)); S.add(nm, tube([(0, 1.4, 0), (.3, 2.6, 0), (-.2, 3.8, 0), (.2, 5.0, 0)], [.2, .42, .3, .02], '#e6fffb', 5, 5, 1, V3), 't')
nm = seg('towelbasket'); S.add(nm, lathe([(.8, 0), (1.1, 1.0), (1.0, 1.1), (.9, .8)], wood, 9, hard=30)); [S.add(nm, tube([(x, .9, -.7), (x, 1.05, .7)], [.32, .32], c, 6, 1)) for x, c in ((-.45, snow), (.15, red), (.62, snow))]; drift(nm, .9, .8, .7, .25)

# ---- frozen lake
def shard(nm, spec, cols):
    for i, (x, z, h, r, lx, lz) in enumerate(spec): S.add(nm, crystal((x, -.6, z), (x + lx, h, z + lz), r, glass(*cols[i % len(cols)], 0, h)), 'c')
nm = seg('iceberg'); S.add(nm, rock((0, 6, 0), (8.6, 17, 7.6), lambda p, n: mix(ICE(p, n), rgb('#ffffff'), smooth(.5, .8, n[1])), 81, 22), 'c'); S.add(nm, rock((4.4, 3.4, -1), (5.4, 9, 5), ICE, 82, 18), 'c'); S.add(nm, rock((-3.8, 2.4, 1), (5, 6.6, 5), ICE, 83, 16), 'c')
nm = seg('icespire'); shard(nm, ((0, 0, 19, 2.0, 1.0, .5), (2.4, .4, 12.5, 1.4, 2.4, .6), (-2.2, .5, 14, 1.5, -2.2, .4), (.4, -2.0, 8, 1.1, .6, -2.4)), (BLUE, LILAC, MINT)); drift(nm, 0, 0, 3.4, .9)
nm = seg('icefish') # a catch somebody never came back for
S.add(nm, box((0, 2.6, 0), (6, 5, 3.4), ICE, None, .35), 't'); fish = lambda p, n: mix(rgb('#e0603a'), rgb('#ffe0a0'), .5 + .5 * n[1]); S.add(nm, blob([ball((-.3, 2.7, 0), (1.7, 1.1, .7), fish)], .2, 160, 2)); [S.add(nm, plate([(1.2, 2.7), (2.5, 3.8), (2.2, 2.7), (2.5, 1.6)], .25, red)), S.add(nm, ball((-1.3, 3.0, -.55), .2, '#1c2444', sub=1))]; S.add(nm, tube([(-2.6, 0, -2.6), (-2.3, 4, -2.4), (-1.2, 8.6, -1.8)], [.16, .13, .05], wood, 5, 3, 1, V3)); drift(nm, 0, .2, 3.4, .6)
nm = seg('hutice'); S.add(nm, lathe([(4.4, -.2), (4.3, 1.4), (3.7, 2.9), (2.5, 4.1), (1.0, 4.7), (.02, 4.8)], lambda p, n: mix(snow(p, n), rgb('#7fb0e8'), .5 * ((int((p[1] + 5) / 1.0) + int((math.atan2(p[2], p[0]) + 4) * 2.4 + (int((p[1] + 5) / 1.0) % 2) * .5)) % 2)), 16, hard=20)); S.add(nm, tube([(0, 0, -5.6), (0, 0, -3.6)], [2.0, 2.0], snow, 12, 1)); S.add(nm, ball((0, .9, -5.55), (1.25, 1.35, .3), EMBER, sub=2), 'g'); S.add(nm, tube([(1.6, 4.0, 1), (1.7, 6.4, 1)], [.4, .36], bare, 7, 1, 1, V3))
nm = seg('iceshard'); shard(nm, ((0, 0, 2.6, .5, .3, .2), (.8, .2, 1.7, .36, .8, .1), (-.7, .3, 1.4, .34, -.7, .2)), (BLUE, MINT)); nm = seg('iceplate'); S.add(nm, plate([(-1.8, 0), (-.9, 1.5), (.9, 1.7), (2.0, .3), (1.3, -1.3), (-.8, -1.5)], .3, ICE, rot(-90 + 6, 0, 8), (0, .18, 0)), 'c'); S.add(nm, plate([(-.9, 0), (0, .9), (1, .2), (.3, -.8)], .3, ICE, rot(-62, 30, 0), (1.9, .4, .9)), 'c')

# ---- ice caves
nm = seg('icearch'); S.add(nm, blob([tube([(-6.4, -1, 0), (-6.6, 7, .3), (-3.2, 13.4, 0), (2.6, 14.2, .4), (6.6, 8, 0), (6.4, -1, 0)], [3.0, 2.2, 1.8, 1.8, 2.1, 3.0], ICE, 9, 16, 1, V3)], .8, 520, 2, hard=26), 'c'); icicles(S, nm, [(x, 12.4 - .05 * x * x, .2) for x in (-3.4, -1.8, -.2, 1.4, 3.0)], 4.2, .55)
nm = seg('stalagmite'); [S.add(nm, lathe([(r, -.3), (r * .72, h * .2), (r * .5, h * .5), (r * .24, h * .8), (.02, h)], ICE, 7, (x, 0, z), rot(l, 0, -l), 18), 'c') for x, z, h, r, l in ((0, 0, 15, 2.2, 2), (2.8, .8, 9.6, 1.6, -4), (-2.4, 1.0, 11, 1.7, 5), (.8, -2.4, 6.2, 1.2, 0))]
nm = seg('mammothice') # somebody is still in there
S.add(nm, rock((0, 5.0, 0), (10.6, 11.6, 8), ICE, 91, 26), 't'); fu = lambda p, n: mix(rgb('#5a3420'), rgb('#c08a5a'), .5 + .45 * n[1]); S.add(nm, blob([ball((0, 5.2, .6), (2.6, 2.4, 2.8), fu), ball((0, 6.8, -1.6), (1.7, 1.8, 1.5), fu), *[tube([(q * 1.4, 4, z), (q * 1.5, 1.0, z)], [.85, .8], fu, 7, 2, 1, V3) for q in (1, -1) for z in (-.8, 2.2)]], .34, 520, 3)); S.add(nm, tube([(0, 6.4, -2.9), (0, 4.2, -3.5), (0, 2.8, -3.0)], [.6, .45, .3], fu, 7, 5, 1, (1, 0, 0))); [S.add(nm, tube([(q * .8, 5.8, -2.8), (q * 1.4, 4.0, -4.0), (q * 1.0, 4.6, -5.0)], [.3, .24, .02], '#fff4dc', 6, 6)) for q in (1, -1)]; [S.add(nm, ball((q * .8, 7.2, -2.8), .2, '#1c2444', sub=1)) for q in (1, -1)]; drift(nm, 0, 0, 5, 1.0)
nm = seg('glowshroom')
for x, z, h, r in ((0, 0, 2.2, 1.1), (1.2, .5, 1.3, .7), (-1.0, .4, 1.5, .8)): S.add(nm, lathe([(.26 * r, -.1), (.2 * r, h * .6), (.3 * r, h)], snow, 6, (x, 0, z))); S.add(nm, lathe([(r, h - .1), (r * 1.02, h + .06), (r * .7, h + .5 * r), (.02, h + .72 * r)], grad('#1f7fc0', '#9ff4ff', h - .1, h + .8 * r), 8, (x, 0, z))); S.add(nm, lathe([(r * .9, h - .12), (.1, h - .06)], TEAL, 8, (x, 0, z)), 'g')
nm = seg('geodeice'); S.add(nm, rock((0, 1.8, 0), (7, 5, 6), bare, 95, 20)); shard(nm, ((-1, -1.4, 7.4, 1.1, -1.4, -1.4), (1.2, -1.6, 6.2, 1.0, 1.4, -1.8), (.1, -.4, 9, 1.3, .2, -.6), (2.4, .6, 5, .8, 2.4, 0)), (MINT, LILAC))

# ---- summit temple
nm = seg('snowpost') # a red post that carries a great snowflake
S.add(nm, lathe([(2.1, -.3), (2.1, 1.0), (1.5, 1.6), (1.05, 2.4), (.95, 13.4), (1.5, 14.4), (2.1, 14.8), (2.1, 15.6)], red, 10, hard=28)); [S.add(nm, ring(r, .2, GOLD, (0, y, 0), None, 14, 4)) for r, y in ((1.2, 2.2), (1.02, 7.6), (1.1, 13.2))]; S.add(nm, ball((0, 15.7, 0), (2.2, .6, 2.2), snow, sub=2))
for i in range(6):
    a = i / 6 * math.tau; d, t = Vector((math.sin(a), math.cos(a), 0)), Vector((math.cos(a), -math.sin(a), 0)); c = Vector((0, 19.2, 0)); S.add(nm, tube([c, c + d * 1.7, c + d * 3.3], [.34, .32, .05], ICE, 5, 2, .8, V3), 'c'); [S.add(nm, tube([c + d * u, c + d * u + (d * .72 + t * q * .7) * L], [.24, .03], ICE, 4, 1, .8, V3), 'c') for u, L in ((1.3, 1.2), (2.2, .8)) for q in (1, -1)]
S.add(nm, ball((0, 19.2, 0), (.6, .6, .5), TEAL, sub=2), 'g'); drift(nm, 0, 0, 2.6, .8)
nm = seg('bunting'); [S.add(nm, tube([(x, -.4, 0), (x + .2, 8, 0), (x, 16.6, 0)], [.42, .34, .26], wood, 6, 2, 1, V3)) for x in (-7, 7)]
for y0, sag in ((15.6, 2.6), (12.0, 2.2)):
    P_ = catmull([(-7, y0, 0), (0, y0 - sag, 0), (7, y0, 0)], 11); S.add(nm, tube([(-7, y0, 0), (0, y0 - sag, 0), (7, y0, 0)], [.07] * 3, snow, 3, 11)); [S.add(nm, plate([(-.5, 0), (.5, 0), (.45, -1.5), (0, -1.2), (-.45, -1.5)], .1, c, rot(8 * (-1) ** i, 0, 0), tuple(P_[i]))) for i, c in zip(range(1, 11), ('#ff5f58', '#ffd65e', '#5dd8a0', '#5aa0ff', '#ffffff') * 2)]
nm = seg('bellshrine'); [S.add(nm, box((0, .5 + i * .8, 0), (8 - i * 1.4, 1, 8 - i * 1.4), bare if i % 2 == 0 else snow, None, .12)) for i in range(2)]; [S.add(nm, box((x, 5.6, z), (.55, 9, .55), red, None, .05)) for x in (-2.6, 2.6) for z in (-2.6, 2.6)]; S.add(nm, roof((0, 9.8, 0), 10, 10, 4, lift=2, col=tile, ridge=.2)); S.add(nm, lathe([(1.7, 4.2), (1.75, 4.6), (1.35, 5.6), (1.2, 7.4), (.7, 8.3), (.02, 8.4)], GOLD, 14)); S.add(nm, ring(1.45, .13, red, (0, 5.4, 0), None, 16, 4)); S.add(nm, ball((0, 4.2, 0), .5, bare, sub=1)); icicles(S, nm, [(x, 9.7, z) for x in (-4.4, 0, 4.4) for z in (-4.6, 4.6)], 1.5, .22)
nm = seg('icestatue') # a guardian cut from one block
S.add(nm, box((0, 1, 0), (4.8, 2.2, 4.8), bare, None, .15)); S.add(nm, blob([ball((0, 5.2, .4), (1.9, 2.4, 1.7), ICE), ball((0, 8.4, -.2), (1.5, 1.4, 1.5), ICE), ball((0, 8.0, -1.4), (.8, .6, .8), ICE), tube([(1.2, 5, -.6), (1.3, 2.6, -1.4)], [.8, .7], ICE, 7, 3, 1, V3), tube([(-1.2, 5, -.6), (-1.3, 2.6, -1.4)], [.8, .7], ICE, 7, 3, 1, V3), tube([(.9, 9.4, 0), (1.3, 11, .2)], [.5, .05], ICE, 6, 2, 1, V3), tube([(-.9, 9.4, 0), (-1.3, 11, .2)], [.5, .05], ICE, 6, 2, 1, V3)], .34, 480, 2, hard=24), 'c'); [S.add(nm, ball((q * .55, 8.7, -1.5), .22, TEAL, sub=1), 'g') for q in (1, -1)]
nm = seg('brazier'); S.add(nm, lathe([(1.1, 0), (.9, .5), (.4, .9), (.35, 2.6), (1.0, 3.2), (1.5, 4.0), (1.3, 4.0), (.4, 3.5)], bare, 9, hard=25)); S.add(nm, ring(1.42, .14, GOLD, (0, 3.95, 0), None, 14, 4)); [S.add(nm, tube([(x, 3.6, z), (x + .3, 3.6 + h * .4, z), (x - .15, 3.6 + h, z)], [.75 * k, .6 * k, .02], c, 6, 5, 1, V3), 'g') for x, z, h, k, c in ((0, 0, 3.4, 1, '#5dffd0'), (.5, .2, 2.2, .7, TEAL), (-.5, 0, 2.0, .7, '#b0fff0'))]

# ---- edges: snowbound cliffs with frozen waterfalls
cl = lambda p, n: mix(mix(rgb('#2c3c6c'), rgb('#8ca4d2'), .44 + .4 * n[1] - .28 * n[2]), rgb('#f4faff'), smooth(.42, .68, n[1]))
for nm, sd in (('cliffF1', 2), ('cliffF2', 6)):
    seg(nm); r = random.Random(sd)
    for i in range(6): x = -20 + i * 8; h = r.uniform(30, 52); S.add(nm, rock((x, h / 2 - 5, r.uniform(0, 5)), (r.uniform(11, 15), h, r.uniform(13, 18)), cl, sd * 20 + i, 22)); S.add(nm, ball((x + r.uniform(-1, 1), h - 8.6, 2), (r.uniform(4.6, 6.2), r.uniform(1.8, 2.8), r.uniform(4.6, 6)), snow, sub=1))
    for i in range(5): x = -18 + i * 9 + r.uniform(-2, 2); h = r.uniform(7, 15); S.add(nm, rock((x, h / 2 - 2, -7), (r.uniform(7, 10), h, r.uniform(6, 9)), cl, sd * 50 + i, 16))
    x0 = -6 if sd == 2 else 9
    for i in range(6): xx = x0 + (i - 2.5) * 1.7; y1 = 26 + 3 * math.sin(i * 1.9); S.add(nm, tube([(xx, y1, -3.2), (xx + .2, y1 * .6, -6.4), (xx, 2, -8.2 - .5 * (i % 2)), (xx, -1, -8.4)], [.5, 1.25, 1.3, 1.6], ICE, 5, 5, .9, V3), 'c')
    drift(nm, -12, -10, 6, 2.2, 1.6); drift(nm, 6, -10.4, 7, 1.8, 1.7)
nm = seg('ledgeF'); r = random.Random(7)
for i in range(6): x = -11.2 + i * 4.5; S.add(nm, rock((x, 2.9, r.uniform(-.2, .3)), (r.uniform(5, 5.8), 7, r.uniform(2.6, 3.4)), bare, 180 + i, 14))
S.add(nm, tube([(-13.4, 6.3, 0), (-7, 6.6, -.2), (0, 6.3, .1), (7, 6.65, -.2), (13.4, 6.3, 0)], [1.3, 1.6, 1.35, 1.6, 1.3], snow, 7, 10, .62)); icicles(S, nm, [(-12 + i * 2.7, 6.0, -1.55) for i in range(10)], 2.6, .3)
for i in range(5): x = -12.6 + i * 6.3; S.add(nm, box((x, 7.8, .2), (.6, 2.6, .6), wood, None, .06)); S.add(nm, ball((x, 9.2, .2), (.62, .36, .62), snow, sub=1))
S.add(nm, box((0, 8.3, .2), (26.6, .3, .3), wood))
nm = seg('lampF'); S.add(nm, lathe([(1.6, -.1), (1.5, .7), (.85, 1.1), (.55, 1.7), (.5, 4.4), (1.1, 4.9), (1.45, 5.3)], bare, 6, hard=22)); S.add(nm, lathe([(.95, 5.4), (1.1, 6.3), (.95, 7.2)], EMBER, 6, hard=40), 'g'); S.add(nm, lathe([(2.3, 7.1), (2.2, 7.5), (1.0, 8.3), (.2, 8.8)], bare, 6, hard=20)); S.add(nm, ball((0, 8.0, 0), (2.2, .95, 2.2), snow, sub=2)); icicles(S, nm, [(math.cos(a) * 2.1, 7.2, math.sin(a) * 2.1) for a in (.2, 1.4, 2.5, 3.9, 5.1)], .9, .14)
def rail(x, tilt):
    for q in (1, -1):
        S.add('stairs', box((x * q, 3.0, -8), (1.3, 1.9, 17.2), bare, rot(tilt, 0, 0), .1)); S.add('stairs', box((x * q, 5.9, -8), (.4, .4, 17.0), wood, rot(tilt, 0, 0), .05)); S.add('stairs', box((x * q, 4.1, -8), (1.5, .4, 17.2), snow, rot(tilt, 0, 0), .15))
        for i in range(5): z = -.2 - i * 3.9; y = -z * 6 / 16; S.add('stairs', box((x * q, y + 1.6, z), (.8, 3.4, .8), wood, None, .08)); S.add('stairs', ball((x * q, y + 3.4, z), (.75, .42, .75), snow, sub=1))
region_kit.stairs(S, ('#8a1c34', '#f0585a'), ('#8a4f1c', '#f0c058'), ('#5f7ab8', '#eaf4ff'), rail)

# ---- far off
nm = seg('farpeak') # sharp mountains, their snow running down in tongues
def peak(x, z, R_, H, sd):
    r_ = random.Random(sd); wob = [r_.uniform(.8, 1.2) for _ in range(9)]
    def col(p, n): a = math.atan2(p[2] - z, p[0] - x); return mix(cl(p, (n[0], min(n[1], .4), n[2])), rgb('#f4faff'), smooth(-.02, .05, p[1] / H - .52 - .13 * math.sin(a * 5 + sd) + .16 * max(0, n[0] + n[2])))
    S.add(nm, lathe([(R_, -6), (R_ * .8, H * .16), (R_ * .56, H * .4), (R_ * .4, H * .56), (R_ * .24, H * .74), (R_ * .1, H * .9), (.05, H)], col, 9, (x, 0, z), hard=14, wob=lambda a, h: wob[int((a / math.tau * 9 + .5) % 9)] * (1 + .1 * math.sin(h * .5 + a * 2))))
peak(0, 0, 19, 58, 1); peak(14, 4, 14, 38, 2); peak(-14, 3, 13, 32, 3)
nm = seg('farshrine'); S.add(nm, rock((0, 12, 0), (17, 34, 15), cl, 310, 24)); y = 28.4; S.add(nm, ball((0, 28, 0), (6.5, 1.6, 6), snow, sub=1))
for w in (8.6, 6.2, 4.2): S.add(nm, box((0, y + 2, 0), (w * .66, 4.6, w * .66), red, None, .1)); S.add(nm, box((0, y + 2, 0), (w * .42, 2.2, w * .7), EMBER), 'g'); S.add(nm, roof((0, y + 4, 0), w * 1.4, w * 1.4, 2.8, lift=1.7, col=tile, ridge=.3)); y += 5.4
S.add(nm, spike((0, y - .6, 0), (0, y + 4, 0), .6, GOLD, (0, 0, 0), 1, 6, 4, V3))

# ---- behind the arena: the winter palace, with the northern lights standing over it
nm = seg('winterpalace'); S.add(nm, rock((0, -2, 14), (150, 26, 90), cl, 400, 36)); S.add(nm, box((0, 11, 8), (92, 6, 54), wallc := (lambda p, n: mix(rgb('#5a8ad0'), rgb('#eef8ff'), .5 + .32 * n[1] - .2 * n[2])), None, .5)); S.add(nm, box((0, 14.4, 8), (95, 1.4, 57), snow, None, .4))
for i in range(9): S.add(nm, box((0, 1 + i * 1.55, -44 + i * 2.8), (26, 1.8, 6), snow if i % 2 else bare)); S.add(nm, box((0, 1.14 + i * 1.55, -44.1 + i * 2.8), (9, 1.8, 6), red))
y = 15
for k, (w, h) in enumerate(((66, 15), (49, 13), (34, 12), (21, 11))):
    dz = w * .55; S.add(nm, box((0, y + h / 2, 8), (w * .8, h, dz), wallc, None, .3)); S.add(nm, box((0, y + h * .46, 8), (w * .74, h * .5, dz + .8), EMBER), 'g'); nc = 8 if k < 2 else 6
    for i in range(nc): x = (i / (nc - 1) - .5) * w * .8; S.add(nm, tube([(x, y, 8 - dz / 2 - 1.4), (x, y + h, 8 - dz / 2 - 1.4)], [w * .017, w * .015], red, 6, 1, 1, V3))
    S.add(nm, roof((0, y + h - .6, 8), w * 1.22, dz * 1.5, 8.2 - k * .8, lift=5 - k * .7, col=tile, ridge=.5)); icicles(S, nm, [(x * w * .56, y + h - .9, 8 - dz * .74) for x in (-1, -.72, -.45, -.18, .1, .38, .66, .94)], 4.6 - k * .6, .62); y += h + 6.0 - k * .4
S.add(nm, lathe([(1.6, 0), (2.8, 3), (1, 7), (.1, 16)], GOLD, 8, (0, y - 1, 8)))
for q in (1, -1):
    for x, z, h, r_, c in ((44, -14, 44, 5.5, BLUE), (53, -6, 32, 4.4, MINT), (37, -22, 26, 3.6, LILAC), (60, 8, 50, 6, BLUE)): S.add(nm, crystal((q * x, 4, z), (q * (x + 7), h, z - 3), r_, glass(*c, 4, h)), 'c')
    S.add(nm, lathe([(4.4, 6), (4.4, 24), (5.4, 25), (5.4, 27), (4.2, 27)], wallc, 12, (q * 33, 0, -16), hard=25)); S.add(nm, lathe([(6.8, 26.6), (6.4, 27.6), (3, 32), (.2, 38)], tile, 12, (q * 33, 0, -16), hard=20)); S.add(nm, box((q * 33, 18, -20.2), (3, 6, 1), EMBER), 'g')
for i, (c0, c1, x0, z, h0, L) in enumerate((('#5dffb0', '#3fc0ff', -92, 44, 96, 60), ('#3fe0ff', '#a07aff', -70, 58, 112, 66), ('#7dffc8', '#ff8ad8', -104, 70, 126, 62))):
    P_ = catmull([(x0 + j * (-x0 * 2 / 6), 0, z + 10 * math.sin(j * 1.4 + i)) for j in range(7)], 40); lo = [p + Vector((0, h0 + 7 * math.sin(j * .3 + i * 2), 0)) for j, p in enumerate(P_)]; hi_ = [p + Vector((3 * math.sin(j * .3), L * (.78 + .22 * math.sin(j * .34 + i * 1.7)) * math.sin(min(1, max(.04, min(j, 40 - j) / 9)) * math.pi / 2), 6)) for j, p in enumerate(lo)]; bm = bmesh.new(); A_ = [bm.verts.new(B(v)) for v in lo]; M_ = [bm.verts.new(B(a_ * .6 + b_ * .4)) for a_, b_ in zip(lo, hi_)]; C_ = [bm.verts.new(B(v)) for v in hi_]
    for U, W_ in ((A_, M_), (M_, C_)):
        for a_, b_, c_, d_ in zip(U, U[1:], W_[1:], W_): bm.faces.new((a_, b_, c_, d_)); 
    D = {v: bm.verts.new(v.co + B((0, 0, .5))) for v in A_ + M_ + C_}
    for U, W_ in ((A_, M_), (M_, C_)):
        for a_, b_, c_, d_ in zip(U, U[1:], W_[1:], W_): bm.faces.new((D[d_], D[c_], D[b_], D[a_]))
    S.add(nm, Shape(bm, lambda p, n, a=c0, b=c1, h=h0, L=L: mix(rgb(a), rgb(b), smooth(h, h + L * .8, p[1])), 80), 't')

# ---- the gate: two frozen mammoths' tusks over doors of ice, with a great snowflake that parts down the middle
g = Asset('FrozenGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0))
g.add('frame', box((0, 34.4, .4), (38, 7, 5.4), bare, None, .5)); g.add('frame', box((0, 38.6, .2), (42, 1.6, 7), red, None, .3)); g.add('frame', box((0, 30.9, .2), (32, 1.3, 6), GOLD, None, .2)); g.add('frame', roof((0, 39.6, 0), 52, 18, 8.4, lift=5, col=tile, ridge=.5)); icicles(g, 'frame', [(-22 + i * 4.0, 39.4 + .02 * (i - 5.5) ** 2, -8.4) for i in range(12)], 5.2, .6)
g.add('frame', plate([(-3, 0), (0, 3), (3, 0), (0, -3)], 1.2, GOLD, None, (0, 34.8, -2.6), .4)); g.add('frame', ball((0, 34.8, -3.4), (1.2, 1.2, .5), TEAL, sub=2), 'g')
for q in (1, -1):
    tusk = [(20 * q, 1, -3), (25 * q, 14, -9), (24.5 * q, 30, -11), (16 * q, 43, -9), (6 * q, 49, -6)]; g.add('frame', tube(tusk, [3.6, 3.3, 2.8, 1.8, .06], ICE, 10, 22, 1, V3), 'c'); PT = catmull(tusk, 22)
    for i, rr in ((3, 3.8), (4, 3.75), (10, 3.35), (15, 2.6)): d = (PT[i + 1] - PT[i]).normalized(); o = d.cross(Vector((0, 0, 1))).normalized(); g.add('frame', ring(rr, .4, GOLD, tuple(PT[i]), Matrix((o, d, o.cross(d))).transposed(), 18, 5))
    g.add('frame', lathe([(3.6, -.4), (3.6, 1.4), (2.6, 2.2), (2.3, 3), (2.1, 33), (3.0, 34.6)], red, 10, (17.4 * q, 0, .2), hard=28)); [g.add('frame', ring(2.45, .34, GOLD, (17.4 * q, y, .2), None, 16, 4)) for y in (4, 16, 31)]
    g.add('frame', rock((27 * q, 10, 1.6), (13, 27, 7), cl, 500 + int(q), 24)); g.add('frame', rock((35 * q, 6, .6), (12, 17, 8), cl, 502 + int(q), 20)); g.add('frame', ball((27 * q, 22.4, 1.4), (6, 2, 3.8), snow, sub=2)); g.add('frame', ball((35 * q, 13.8, .4), (5.6, 1.7, 4), snow, sub=2)); g.add('frame', ball((22 * q, 0, -6), (5, 2.0, 4), snow, sub=2)); g.add('frame', ball((31 * q, 0, -5), (6, 2.4, 4), snow, sub=2))
    [g.add('frame', crystal((x * q, 0, z), ((x + lx) * q, h, z - 1), rr, glass(*c, 0, h)), 'c') for x, z, lx, h, rr, c in ((33, -4, 2, 15, 1.7, BLUE), (36.5, -3.5, 5, 10, 1.3, MINT), (29.6, -5, -1, 9, 1.2, LILAC))]
    g.add('frame', lathe([(1.2, 24), (1.7, 25), (1.7, 27), (1.2, 28)], EMBER, 8, (23.5 * q, 0, -3.8), hard=40), 'g'); [g.add('frame', lathe([(1.9, y - .2), (1.5, y + .3)], bare, 8, (23.5 * q, 0, -3.8))) for y in (28, 23.8)]
ice = lambda p, n: mix(mix(rgb('#1f5fb4'), rgb('#8fd4ff'), smooth(0, 30, p[1]) * .7 + .3 * n[1]), rgb('#ffffff'), .25 * (.5 + .5 * math.sin(p[0] * 1.3 + p[1] * .7)))
for q in (1, -1):
    sg = 'doorR' if q > 0 else 'doorL'; g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.0), ice, None, .3)); [g.add(sg, box((6.6 * q, y, -.5), (12.9, 1.3, 2.4), GOLD, None, .25)) for y in (.9, 29)]; g.add(sg, box((12.4 * q, 15, -.5), (.9, 27, 2.2), GOLD, None, .2)); g.add(sg, box((.55 * q, 15, -.6), (.8, 27, 2.1), GOLD, None, .2))
    C0 = Vector((.1 * q, 16, -1.35))
    for a in (90, 30, -30, -90):
        d = Vector((math.cos(math.radians(a)) * q, math.sin(math.radians(a)), 0)); t = Vector((-d.y, d.x, 0)); hw = .62 if abs(a) != 90 else .4; o0 = Vector((hw * .9 * q, 0, 0)) if abs(a) == 90 else Vector()
        g.add(sg, tube([C0 + o0, C0 + o0 + d * 5.2, C0 + o0 + d * 10.4], [hw, hw * .92, .05], '#8fd4f6', 5, 3, .7, V3), 'g')
        for u, L in ((3.6, 2.6), (6.2, 2.1), (8.3, 1.3)):
            for s_ in ((1, -1) if abs(a) != 90 else ((1,) if (a > 0) == (q < 0) else (-1,))): e = d * .72 + t * s_ * .7; g.add(sg, tube([C0 + o0 + d * u, C0 + o0 + d * u + e * L * .5, C0 + o0 + d * u + e * L], [.36, .3, .03], '#8fd4f6', 5, 2, .7, V3), 'g')
    g.add(sg, tube([tuple(C0 + Vector((math.cos(math.radians(a)) * 2.5 * q, math.sin(math.radians(a)) * 2.5, 0))) for a in range(-80, 81, 32)], [.3] * 6, TEAL, 5, 10, .7, V3), 'g'); g.add(sg, ring(1.35, .26, GOLD, (2.1 * q, 9.6, -2.2), rot(82, 0, 0), 16, 5)); [g.add(sg, ball((x * q, y, -1.2), .3, GOLD, sub=1)) for x in (2.4, 5, 7.6, 10.2) for y in (3.2, 27)]
region_kit.sockets(g, lambda p, n: mix(rgb('#4f6aa8'), rgb('#f0f8ff'), .5 + .5 * n[1]))
region_kit.finish(S, g, [(['snowpine1', 'snowpine2', 'snowlantern', 'snowman', 'spring', 'bathhouse', 'steamvent', 'lanternpost', 'iceberg', 'icespire', 'icefish', 'hutice'], 2, (0, 24, -.95), 8), (['icearch', 'stalagmite', 'mammothice', 'geodeice', 'snowpost', 'bunting', 'bellshrine', 'icestatue', 'brazier', 'lampF', 'rocksnow'], 2, (0, 24, -.95), 8), (['snowtuft', 'berrybush', 'snowpile', 'steamrock', 'towelbasket', 'iceshard', 'iceplate', 'glowshroom', 'stairs', 'ledgeF'], 1.5, (0, 20, -1.0), 3), (['cliffF1', 'cliffF2', 'farpeak', 'farshrine'], 4, (0, 40, -1.0), 24), (['winterpalace'], 0, (0, 60, -1.3), 66)], 'frozen', (.20, .30, .50), sys.argv)
