"""Celestial scenery and its boss gate: moon meadow, meteor field, crystal nebula, observatory, eclipse court; a black hole at the end.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/scenery_celestial.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from region_kit import *
from cosmos_kit import *
from underworld_kit import stamp
import region_kit
fresh()
S = Asset('CelestialScenery'); rnd = random.Random(31)
def seg(n): S.seg(n, (0, 0, 0)); return n
def spike(p0, p1, r, color, bend=(0, 0, 0), flat=.45, seg=6, n=6, up=(0, 1, 0), hard=50): p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r, r * .8, .008], color, seg, n, flat, up, hard)
V3 = (0, 0, 1)
pale = lambda p, n: mix(rgb('#6f6c98'), rgb('#ded9e8'), .5 + .44 * n[1] - .14 * n[2]); slate = lambda p, n: mix(rgb('#2b2656'), rgb('#7a72b4'), .46 + .46 * n[1] - .14 * n[2]); char = lambda p, n: mix(rgb('#1c1430'), rgb('#6a4a62'), .44 + .46 * n[1] - .16 * n[2]); brass = lambda p, n: mix(rgb('#8a4a14'), rgb('#ffcf62'), .5 + .45 * n[1] - .15 * n[2])
TEAL, PINK, AMB = ('#1c8f9c', '#a8fff0'), ('#b02a78', '#ffc4e0'), ('#c8641e', '#ffe0a0')
def ember(p, n, y0=0, y1=6): return mix(rgb('#ff5a2c'), rgb('#ffe08a'), smooth(y1, y0, p[1]))

# ---- moon meadow
def crater_ball(c, r, n_, sd, cut=None):
    """A small moon with hollows in it."""
    r_ = random.Random(sd); b = ball(c, r, None, sub=3, hard=60); c = Vector(c); H = [(Vector((r_.gauss(0, 1), r_.gauss(0, 1), r_.gauss(0, 1))).normalized(), r_.uniform(.22, .5)) for _ in range(n_)]
    for v in b.bm.verts:
        d = (Vector(R(v.co)) - c).normalized(); k = max((smooth(w, w * .55, (d - h).length) for h, w in H), default=0); v.co = B(c + d * r * (1 - .13 * k))
    def f(p, n): d = (Vector(p) - c).normalized(); k = max((smooth(w, w * .7, (d - h).length) for h, w in H), default=0); return mix(MOON(p, n), rgb('#6a6796'), .7 * k)
    b.color = f; return b
nm = seg('moontree'); S.add(nm, tube([(0, -.6, 0), (.9, 4.5, .2), (-.5, 10, 0), (.4, 14.5, .2)], [1.3, .9, .7, .3], pale, 8, 9, 1, V3))
for x, y, z, r, m in ((0, 17.0, 0, 3.4, 0), (4.4, 13.6, .8, 2.3, 1), (-4.0, 14.6, -.8, 2.6, 0), (.8, 13.2, 3.6, 1.9, 1), (-.6, 12.6, -3.6, 1.8, 1)):
    S.add(nm, tube([(0, y - 5.5 if m else 12, 0), (x * .55, y - r - .8, z * .55), (x, y - r * .6, z)], [.34, .24, .2], pale, 5, 4)); S.add(nm, crater_ball((x, y, z), r, 8, int(r * 10)) if m == 0 else ball((x, y, z), r, lambda p, n: mix(rgb('#4fc8c0'), rgb('#e0fff4'), .5 + .5 * n[1]), sub=2))
nm = seg('fallenmoon'); S.add(nm, crater_ball((0, 3.2, 0), 5.0, 14, 7)); S.add(nm, tube([(-3.2, 6.2, -2.6), (-1.6, 5.4, -4.4), (.2, 5.9, -4.6), (1.4, 4.2, -5.0), (3.2, 4.4, -4.0)], [.04, .24, .2, .26, .04], MINT, 4, 10, .6), 'g')
for i in range(7): a = i / 7 * math.tau; S.add(nm, rock((math.cos(a) * 5.4, .5, math.sin(a) * 5.4), (3, 1.7, 2.6), pale, 20 + i, 12))
nm = seg('moonarch'); S.add(nm, blob([tube([(-5, -1, 0), (-5.4, 6, 0), (-2.6, 11.4, .3), (2.4, 11.8, 0), (5.6, 6.4, -.2), (5, -1, 0)], [2.6, 1.9, 1.5, 1.5, 1.8, 2.7], MOON, 10, 18, 1, V3), ball((-5, .6, .6), (3, 1.8, 2.6), MOON), ball((5, .5, -.4), (3.2, 1.7, 2.6), MOON)], .6, 620, 4)); S.add(nm, tube([(0, 10.4, 0), (0, 8.8, 0)], [.06, .06], slate, 3, 1, 1, V3)); S.add(nm, star4((0, 7.7, 0), 1.3, SUN, None, 5, .46, .4), 'g')
nm = seg('moonflower')
for x, z, h, t in ((0, 0, 1.9, 0), (1.0, .4, 1.3, 1), (-.8, .6, 1.5, 2)): S.add(nm, tube([(x, -.1, z), (x + .15, h, z)], [.08, .06], '#5a8fa0', 3, 1, 1, V3)); S.add(nm, plate(star(.62, .5, 6, t), .3, lambda p, n: mix(rgb('#9ab0f0'), rgb('#ffffff'), .5 + .5 * n[1]), rot(-70, t * 40, 0), (x + .15, h, z), .5, center=(0, 0))); S.add(nm, ball((x + .15, h + .14, z), .2, MINT, sub=1), 'g')
nm = seg('stargrass')
for i in range(7): a = i * 2.4; d = .25 + .12 * i; L = 1.2 + .3 * (i % 4); S.add(nm, tube([(math.cos(a) * d, -.1, math.sin(a) * d), (math.cos(a) * (d + .3), L * .6, math.sin(a) * (d + .3)), (math.cos(a) * (d + .8), L, math.sin(a) * (d + .8))], [.15, .12, .01], grad('#4a4a90', '#a8f0f0', 0, 1.9, .1), 3, 2, .4))
nm = seg('craterlet'); S.add(nm, lathe([(1.0, .05), (1.25, .5), (1.6, .55), (2.3, -.05)], pale, 11, wob=lambda a, h: 1 + .09 * math.sin(a * 3))); S.add(nm, rock((2.6, .3, .9), (1.1, .8, 1), pale, 3, 10))

# ---- meteor field
nm = seg('meteor') # still falling, but very slowly
S.add(nm, rock((0, 3.6, 0), (6.6, 6.0, 6.0), char, 12, 24)); S.add(nm, ball((0, 3.9, 0), (2.5, 2.4, 2.4), HOT, sub=2), 'g')
for i in range(6): a = i / 6 * math.tau + .2; d = Vector((math.cos(a), 0, math.sin(a))); L = 9 + 4 * (i % 2); S.add(nm, tube([d * 1.9 + Vector((0, 5.4, 0)), d * 2.0 + Vector((1.6, 5 + L * .5, .8)), d * .6 + Vector((4.6, 5 + L, 2.2))], [1.25, .9, .03], lambda p, n: mix(rgb('#ffdf86'), rgb('#f03a3a'), smooth(5, 17, p[1])), 5, 6, .6, V3), 'g')
for i in range(9): a = i / 9 * math.tau; r = 4.6 + .8 * (i % 2); S.add(nm, rock((math.cos(a) * r, .5, math.sin(a) * r), (2.4, 1.9 + (i % 3) * .7, 2.0), char, 60 + i, 11))
nm = seg('burntspire'); S.add(nm, rock((0, 6.6, 0), (5.6, 15.5, 5), char, 15, 22)); S.add(nm, rock((2.8, 3.2, 1), (3.6, 8, 3.4), char, 16, 16)); S.add(nm, rock((-2.6, 2.2, -.8), (3.2, 5.8, 3), char, 17, 14))
for P_ in ([(-1.2, 1.4, -2.5), (.4, 4.0, -2.7), (-.6, 6.4, -2.3), (.7, 9.6, -1.9)], [(2.6, .8, -1.0), (3.2, 3.0, -.8), (2.7, 5.0, -.4)]): S.add(nm, tube(P_, [.04, .32, .28, .03], HOT, 4, 8, .6, V3), 'g')
nm = seg('hotcrater'); S.add(nm, lathe([(3.0, .1), (3.7, 1.5), (4.6, 1.8), (5.4, 1.2), (6.8, -.2)], char, 15, hard=20, wob=lambda a, h: 1 + .08 * math.sin(a * 4 + h))); S.add(nm, lathe([(.02, .7), (2.0, .6), (3.5, .45), (3.4, .2)], lambda p, n: mix(rgb('#fff0b0'), rgb('#ff5a2c'), smooth(.4, 3.3, math.hypot(p[0], p[2]))), 15), 'g'); S.add(nm, rock((.3, 1.5, 0), (2.6, 2.5, 2.3), char, 70, 16)); [S.add(nm, spike((math.cos(a) * 1.8, .5, math.sin(a) * 1.8), (math.cos(a) * 2.2, 2.8 + (i % 2), math.sin(a) * 2.2), .55, HOT, (.3, 0, 0), 1, 5, 4, V3), 'g') for i, a in enumerate((.4, 2.2, 4.1))]
nm = seg('cinder'); S.add(nm, rock((0, .6, 0), (1.9, 1.5, 1.7), char, 80, 13)); S.add(nm, ball((.1, .66, -.12), (.62, .55, .62), HOT, sub=1), 'g'); S.add(nm, rock((1.4, .3, .5), (.9, .7, .8), char, 81, 10))
nm = seg('ashgrassC')
for i in range(6): a = i * 2.4; d = .2 + .12 * i; L = 1.0 + .3 * (i % 3); S.add(nm, tube([(math.cos(a) * d, -.1, math.sin(a) * d), (math.cos(a) * (d + .7), L, math.sin(a) * (d + .7))], [.15, .01], grad('#3a2444', '#ff8a5a', .3, 1.7, .05), 3, 2, .4))

# ---- crystal nebula
def cluster(nm, spec, cols, base=None):
    for i, (x, z, h, r, lx, lz) in enumerate(spec): S.add(nm, crystal((x, -.6, z), (x + lx, h, z + lz), r, glass(*cols[i % len(cols)], 0, h)), 'c')
    if base: S.add(nm, rock((0, .3, 0), base, slate, 90 + len(spec), 16))
nm = seg('crystalbig'); cluster(nm, ((0, 0, 21, 2.2, 1.4, .4), (2.6, .8, 14, 1.5, 3.2, .4), (-2.4, .6, 15.5, 1.6, -3.0, .8), (.6, -2.2, 9.5, 1.2, .8, -3.0), (-1.4, 2.4, 8, 1.0, -1.4, 2.6), (3.6, -1.4, 6.6, .9, 3.0, -1.6)), (PINK, TEAL, PINK), (8, 3, 7))
nm = seg('crystalmid'); cluster(nm, ((0, 0, 12, 1.6, -1.0, .4), (2.0, .6, 8.4, 1.1, 2.4, .6), (-1.9, .3, 7.4, 1.0, -2.6, .2), (.3, -1.7, 5.4, .8, .4, -2.2)), (TEAL, PINK, AMB), (6, 2.4, 5))
nm = seg('nebulatree'); tw = [(0, -.6, 0), (1.6, 4, .8), (-.8, 8.4, -.8), (1.0, 12.4, .5), (0, 15, 0)]; S.add(nm, tube(tw, [1.4, 1.0, .8, .6, .3], slate, 7, 12, 1, V3)); S.add(nm, tube([(x * 1.0 - 1.0, y + .4, z + .8) for x, y, z in tw[1:]], [.5, .4, .3, .1], slate, 5, 8, 1, V3))
for i, (x, y, z, r, c) in enumerate(((0, 17.6, 0, 4.0, 0), (4.0, 15.2, .8, 2.9, 1), (-3.9, 15.6, -.6, 3.0, 1), (.6, 14.6, 3.6, 2.4, 2), (-.5, 14.4, -3.6, 2.5, 0), (2.2, 20.2, -.4, 2.3, 2))): lo, hi = (('#a02a86', '#ffb0dc'), ('#4a3ac0', '#b8b0ff'), ('#d8602a', '#ffd89a'))[c]; S.add(nm, clump((x, y, z), (r, r * .74, r), 300 + i, lo, hi))
for i in range(5): a = i * 1.3; S.add(nm, star4((math.cos(a) * 5.6, 15 + (i % 3) * 2.2, math.sin(a) * 5.0), .55, '#ffffff', rot(0, a * 57, 0), 4, .3, .4), 'g')
nm = seg('geode'); S.add(nm, carve_ := blob([ball((0, 3.4, 0), (4.6, 4.2, 4.2), slate), ball((2.4, 1.4, 1.2), (2.6, 2.0, 2.4), slate)], .5, 420, 2, hard=18))
for i in range(13): a = i * 2.4; r = .28 * i ** .7; d = Vector((math.cos(a) * r, .25 + math.sin(a) * r, -1.5)).normalized(); p = Vector((0, 3.6, -2.4)) + Vector((math.cos(a) * r * 1.5, math.sin(a) * r * 1.4, .3 * r)); S.add(nm, crystal(p, p + d * (2.9 - .12 * i), .55, glass(*(PINK, TEAL)[i % 2], 1, 7), 5), 'c')
S.add(nm, ring(2.9, .5, lambda p, n: mix(rgb('#b8a0e8'), rgb('#ffffff'), .5 + .5 * n[1]), (0, 3.6, -3.1), rot(84, 0, 0), 14, 5, 20)); S.add(nm, ball((0, 3.6, -2.2), (2.2, 2.2, .7), ROSE, sub=2), 'g')
nm = seg('crystalbit'); cluster(nm, ((0, 0, 2.6, .42, .4, .1), (.7, .2, 1.7, .32, .9, .1), (-.6, .3, 1.5, .3, -.8, .2)), (PINK, TEAL, AMB))
nm = seg('crystalbit2'); cluster(nm, ((0, 0, 2.0, .4, -.4, .2), (.6, -.2, 1.2, .3, .7, -.3)), (TEAL, PINK))
nm = seg('nebulapuff'); [S.add(nm, ball((x, y, z), (r, r * .7, r), lambda p, n, c=c: mix(rgb(c[0]), rgb(c[1]), .5 + .5 * n[1]), sub=1)) for x, y, z, r, c in ((0, .5, 0, 1.1, ('#a02a86', '#ffb0dc')), (1.1, .35, .3, .8, ('#4a3ac0', '#b8b0ff')), (-1.0, .3, -.2, .75, ('#d8602a', '#ffd89a')))]

# ---- observatory
nm = seg('telescope'); hub = Vector((0, 9.4, 0)); dr = Vector((0, .72, -.7)).normalized(); tm = Matrix((Vector((1, 0, 0)), dr, Vector((1, 0, 0)).cross(dr))).transposed()
for a in (.5, 2.6, 4.7): d = Vector((math.cos(a), 0, math.sin(a))); S.add(nm, tube([d * 4.2 + Vector((0, -.2, 0)), d * 2.0 + Vector((0, 4.6, 0)), hub - Vector((0, .8, 0))], [.42, .36, .4], slate, 6, 3)); S.add(nm, ball(tuple(d * 4.2 + Vector((0, .2, 0))), .7, brass, sub=1))
S.add(nm, ball(tuple(hub), 1.35, brass, sub=2)); S.add(nm, lathe([(.9, -6), (1.0, -5.6), (.95, -2), (1.35, -1.8), (1.35, 3.2), (1.7, 3.4), (1.7, 8.6), (2.1, 8.8), (2.15, 9.6), (1.8, 9.7)], lambda p, n: mix(slate(p, n), brass(p, n), .0), 12, tuple(hub), tm)); [S.add(nm, ring(r, .22, brass, tuple(hub + dr * u), tm, 16, 4)) for r, u in ((1.42, -1.8), (1.75, 3.4), (1.75, 6.2), (2.18, 9.2), (1.05, -5.7))]; S.add(nm, lathe([(1.7, -.1), (1.7, .1)], ICE, 14, tuple(hub + dr * 9.6), tm), 'g'); S.add(nm, ring(3.0, .2, brass, tuple(hub), rot(0, 0, 90), 22, 4))
nm = seg('zodiac'); S.add(nm, lathe([(2.3, -.3), (2.3, .9), (1.8, 1.3), (1.35, 1.9), (1.2, 14.6), (1.7, 15.4), (2.2, 15.9), (2.2, 16.7)], pale, 10, hard=28)); [S.add(nm, ring(r, .2, brass, (0, y, 0), None, 14, 4)) for r, y in ((1.65, 1.6), (1.36, 14.4), (2.2, 16.3))]
for i in range(4): a = i * math.pi / 2; m_ = rot(0, math.degrees(a), 0); [S.add(nm, *q) for q in [(Shape(sh.bm, sh.color, sh.hard), mt) for sh, mt in lines([tuple(m_ @ Vector((x, y, -1.42))) for x, y in ((-.5, 4 + i), (.4, 6 + i * .6), (-.3, 8.4), (.5, 11.6))], .07, ICE, .22)]] if i % 2 == 0 else None
S.add(nm, ball((0, 19.6, 0), 1.7, planet((0, 19.6, 0), 1.7, ['#b83a5e', '#ff8a5c', '#ffd9a0', '#ff9a62']).color, sub=2)); S.add(nm, saturn((0, 19.6, 0), 2.2, 3.2, rot(14, 0, 18), seg=18, thick=.1))
nm = seg('orrery'); [S.add(nm, lathe([(r, y), (r, y + .8), (r - .3, y + .95)], pale if i % 2 else slate, 16, hard=25)) for i, (r, y) in enumerate(((5.2, 0), (4.1, .9), (2.6, 1.8)))]; S.add(nm, lathe([(.6, 2.6), (.4, 3.4), (.35, 8.2), (.6, 8.6)], brass, 8)); S.add(nm, ball((0, 9.8, 0), 1.7, SUN, sub=2), 'g'); [S.add(nm, spike(Vector((0, 9.8, 0)) + Vector((math.cos(a), math.sin(a), 0)) * 1.8, Vector((0, 9.8, 0)) + Vector((math.cos(a), math.sin(a), 0)) * 2.7, .32, brass, (0, 0, 0), .7, 4, 1, V3)) for a in [i / 8 * math.tau for i in range(8)]]
for i, (r, h, a, pr, b) in enumerate(((3.4, 7.0, .4, .7, ['#2a8a8a', '#7ff0d8', '#c8fff0']), (5.0, 5.8, 2.4, 1.0, ['#b83a5e', '#ff9a62', '#ffd9a0', '#ff7a6a']), (6.4, 4.8, 4.3, .8, ['#5a3fb0', '#b79cf6', '#e8dcff']))): p = Vector((math.cos(a) * r, h + 1.6, math.sin(a) * r)); S.add(nm, tube([(0, h, 0), (p.x * .6, h - .3, p.z * .6), (p.x, h, p.z), tuple(p)], [.2, .16, .14, .12], brass, 5, 8)); S.add(nm, planet(tuple(p + Vector((0, pr * .7, 0))), pr, b, sub=2)); i == 1 and S.add(nm, saturn(tuple(p + Vector((0, pr * .7, 0))), 1.4, 2.0, rot(16, 0, 12), seg=16, thick=.08))
nm = seg('armillary'); S.add(nm, lathe([(2.6, 0), (2.5, .7), (1.2, 1.2), (.7, 2.2), (.9, 3.2)], slate, 10, hard=25))
for i, (r, m_) in enumerate(((4.4, rot(90, 0, 0)), (4.0, rot(90, 60, 0)), (3.6, rot(20, 0, 30)), (4.2, rot(90, 0, 0) @ rot(0, 0, 90)))): S.add(nm, ring(r, .26, brass if i % 2 == 0 else slate, (0, 7.4, 0), m_, 24, 4))
S.add(nm, ball((0, 7.4, 0), 1.2, ROSE, sub=2), 'g'); S.add(nm, tube([(0, 2.6, 0), (0, 12.4, 0)], [.16, .16], brass, 5, 1, 1, V3)); S.add(nm, star4((0, 12.9, 0), 1.0, SUN, None, 4, .34, .4), 'g')
nm = seg('chartstone'); S.add(nm, plate([(-1.3, 0), (1.3, 0), (1.4, 1.7), (.6, 2.3), (-.9, 2.1), (-1.4, 1.4)], .45, slate, rot(16, 14, 0), (0, -.1, 0))); [S.add(nm, sh, mt) for sh, mt in lines([tuple(rot(16, 14, 0) @ Vector((x, y, -.3))) for x, y in ((-.8, .5), (-.2, 1.2), (.4, .8), (.8, 1.6))], .05, ICE, .13)]
nm = seg('starlamp'); S.add(nm, tube([(0, -.1, 0), (0, 1.2, 0)], [.16, .12], brass, 5, 1, 1, V3)); S.add(nm, star4((0, 1.7, 0), .6, SUN, None, 5, .48, .5), 'g'); S.add(nm, lathe([(.6, -.05), (.5, .2), (.16, .3)], brass, 7))

# ---- eclipse court
obs = lambda p, n: mix(rgb('#0c0920'), rgb('#4a3f86'), .4 + .5 * n[1] - .16 * n[2])
def eclipse(nm, c, r, m=None, a=None):
    """A black disc with fire round it."""
    a = a or S; c, m = Vector(c), m or Matrix.Identity(3); a.add(nm, ball(tuple(c), (r, r, r * .55), '#07050f', m, 2)); a.add(nm, ring(r * 1.05, r * .1, '#fff0b8', tuple(c), m @ rot(90, 0, 0), 24, 4), 'g')
    for i in range(12): t = i / 12 * math.tau; L = (1.0, .5, .75, .45)[i % 4]; d = m @ Vector((math.cos(t), math.sin(t), 0)); q = m @ Vector((-math.sin(t), math.cos(t), 0)); a.add(nm, tube([c + d * r * 1.08, c + d * r * (1.1 + L * .5) + q * r * .13, c + d * r * (1.1 + L) - q * r * .07], [r * .2, r * .15, .01], lambda p, n, c=c: mix(rgb('#ffe9a0'), rgb(HOT), smooth(r * 1.1, r * 2.1, (Vector(p) - c).length)), 4, 3, .4, tuple(m @ Vector(V3))), 'g')
nm = seg('sunpillar'); S.add(nm, box((0, .8, 0), (4.6, 2, 4.6), obs, None, .2)); S.add(nm, box((0, 9.6, 0), (3.0, 16, 3.0), obs, None, .2, .72)); [S.add(nm, box((0, y, 0), (w, .5, w), brass, None, .08)) for y, w in ((2.0, 3.6), (17.4, 2.6))]; [S.add(nm, box((0, y, -1.56 + (y - 2) * .026), (w, .22, .2), SUN), 'g') for y, w in ((5, 1.5), (6, .9), (7, 1.5), (12, .8), (13, 1.3), (14, .8))]; eclipse(nm, (0, 20.6, 0), 1.9)
nm = seg('bannerC'); S.add(nm, lathe([(1.3, -.2), (1.2, .9), (.5, 1.3)], slate, 8, hard=20)); S.add(nm, tube([(0, .8, 0), (0, 16.6, 0)], [.32, .26], brass, 6, 1, 1, V3)); S.add(nm, tube([(-2.6, 15.2, 0), (2.6, 15.2, 0)], [.22, .22], brass, 5, 1)); S.add(nm, plate([(-2.2, 15), (2.2, 15), (2.2, 5.4), (0, 3.4), (-2.2, 5.4)], .24, lambda p, n: mix(rgb('#3a1470'), rgb('#e0408c'), smooth(4, 15, p[1])), None, (0, 0, -.35))); eclipse(nm, (0, 11.2, -.7), 1.1); [S.add(nm, star4((x, y, -.55), .42, '#ffffff', None, 4, .3, .3), 'g') for x, y in ((-.9, 7.6), (.8, 6.8), (0, 5.4))]; S.add(nm, star4((0, 17.4, 0), 1.0, SUN, None, 4, .32, .3), 'g')
nm = seg('sundial'); [S.add(nm, lathe([(r, y), (r, y + .7), (r - .25, y + .85)], obs if i % 2 == 0 else pale, 18, hard=25)) for i, (r, y) in enumerate(((5.4, 0), (4.4, .8)))]; S.add(nm, ring(3.6, .16, SUN, (0, 1.7, 0), None, 24, 4), 'g'); [S.add(nm, box((math.sin(a) * 3.0, 1.7, math.cos(a) * 3.0), (.3, .16, .9 if i % 3 else 1.5), brass, rot(0, math.degrees(a), 0))) for i, a in enumerate([k / 12 * math.tau for k in range(12)])]; S.add(nm, plate([(-2.6, 0), (2.4, 0), (2.4, 5.8)], .5, brass, rot(0, 90, 0), (0, 1.6, 0)))
nm = seg('starwell'); S.add(nm, lathe([(3.0, -.2), (3.6, 0), (3.7, 2.4), (3.3, 2.7), (2.8, 2.4), (2.7, 1.4)], obs, 14, hard=22)); S.add(nm, ring(3.35, .2, brass, (0, 2.7, 0), None, 20, 4)); S.add(nm, lathe([(.02, 2.0), (2.8, 1.9), (2.8, 1.7)], lambda p, n: mix(rgb('#fff0d0'), rgb('#8a2ab0'), smooth(.2, 2.6, math.hypot(p[0], p[2]) + .4 * math.sin(math.atan2(p[2], p[0]) * 2 + math.hypot(p[0], p[2]) * 2.4))), 18), 'g')
for q in (1, -1): S.add(nm, tube([(q * 3.2, 2.2, 0), (q * 3.4, 6.2, 0), (q * 1.8, 8.8, 0), (0, 9.4, 0)], [.4, .34, .28, .24], obs, 6, 8, 1, V3))
S.add(nm, tube([(0, 9.2, 0), (0, 7.4, 0)], [.06, .06], brass, 3, 1, 1, V3)); S.add(nm, star4((0, 6.4, 0), 1.1, SUN, None, 5, .46, .4), 'g')
nm = seg('sunbloom')
for x, z, h in ((0, 0, 1.6), (.9, .4, 1.1), (-.7, .5, 1.3)): S.add(nm, tube([(x, -.1, z), (x, h, z)], [.08, .06], '#6a4a86', 3, 1, 1, V3)); S.add(nm, plate(star(.7, .55, 8), .26, brass, rot(-64, x * 50, 0), (x, h, z), .5, center=(0, 0))); S.add(nm, ball((x, h + .14, z), .27, '#0c0920', sub=1))

# ---- edges: a belt of asteroids with crystals growing in it, low enough to leave the sky open
belt = lambda p, n: mix(mix(rgb('#231b46'), rgb('#7d6aa8'), .44 + .42 * n[1] - .26 * n[2]), rgb('#d8709a'), .32 * smooth(.35, .9, n[1]) * smooth(6, 26, p[1]))
for nm, sd in (('cliffC1', 4), ('cliffC2', 9)):
    seg(nm); r = random.Random(sd)
    for i in range(6): x = -20 + i * 8 + r.uniform(-1, 1); h = r.uniform(13, 22); S.add(nm, rock((x, h * .32, r.uniform(0, 4)), (r.uniform(12, 15), h, r.uniform(12, 16)), belt, sd * 20 + i, 20))
    for i in range(4): x = -18 + i * 12 + r.uniform(-2, 2); S.add(nm, rock((x, 2.4, -6.6), (r.uniform(7, 10), r.uniform(6, 9), r.uniform(6, 8)), belt, sd * 40 + i, 14))
    for i in range(5): x = -18 + i * 9 + r.uniform(-3, 3); y = r.uniform(20, 38); k = r.uniform(3, 6); S.add(nm, rock((x, y, r.uniform(0, 9)), (k * 1.3, k, k * 1.1), belt, sd * 60 + i, 14))
    cols = (PINK, TEAL) if sd == 4 else (AMB, PINK)
    for x, z, h, rr, lx in ((-11, -3, 19, 1.9, -3), (-8.6, -4, 14, 1.3, 1.5), (9, -3, 21, 2.0, 2.6), (11.8, -4.4, 13, 1.2, 4)): S.add(nm, crystal((x, 4, z), (x + lx, h, z - 1.5), rr, glass(*cols[int(x > 0)], 4, h)), 'c')
nm = seg('ledgeC'); S.add(nm, box((0, 2.9, 0), (26.6, 6.6, 1.8), pale, None, .12)); S.add(nm, box((0, 6.15, -.1), (26.6, .5, 2.6), slate, None, .1)); S.add(nm, box((0, .3, -.3), (26.6, 1.0, 2.0), slate, None, .1))
[S.add(nm, sh, mt) for sh, mt in lines([(-11.6, 2.4, -1.05), (-8.6, 4.4, -1.05), (-5.4, 3.0, -1.05), (-2.2, 4.8, -1.05), (1.2, 2.6, -1.05), (4.4, 3.8, -1.05), (7.4, 2.2, -1.05), (11.4, 4.4, -1.05)], .09, '#6f9fe8', .3)]
for i in range(5): x = -13 + i * 6.5; S.add(nm, box((x, 7.3, 0), (.8, 2.2, .8), pale, None, .08)); S.add(nm, ball((x, 8.8, 0), .55, brass, sub=1))
S.add(nm, box((0, 8.0, 0), (26.6, .34, .5), brass, None, .05))
nm = seg('lampC'); S.add(nm, lathe([(1.5, -.1), (1.4, .7), (.7, 1.1), (.42, 1.8), (.38, 4.6), (.9, 5.0)], pale, 8, hard=22)); S.add(nm, star4((0, 6.6, 0), 1.25, SUN, None, 5, .5, .6), 'g'); [S.add(nm, ring(1.65, .13, brass, (0, 6.6, 0), rot(90, a, 0), 18, 4)) for a in (0, 90)]; S.add(nm, ball((0, 8.4, 0), .32, brass, sub=1))
def rail(x, tilt):
    for q in (1, -1):
        S.add('stairs', box((x * q, 3.0, -8), (1.3, 1.9, 17.2), slate, rot(tilt, 0, 0), .1)); S.add('stairs', box((x * q, 5.4, -8), (.5, .4, 17.0), brass, rot(tilt, 0, 0), .06))
        for i in range(5): z = -.2 - i * 3.9; y = -z * 6 / 16; S.add('stairs', box((x * q, y + 1.5, z), (.9, 3.2, .9), pale, None, .1)); S.add('stairs', ball((x * q, y + 3.6, z), .62, SUN if i in (0, 4) else brass, sub=1), 'g' if i in (0, 4) else 'm')
region_kit.stairs(S, ('#4a1a6a', '#d8509a'), ('#8a4f1c', '#f0c058'), ('#5a5688', '#cbc6de'), rail)

# ---- far off: planets close enough to touch
nm = seg('planetA'); T1 = rot(18, 0, -22); S.add(nm, planet((0, 50, 0), 8.5, ['#8a2a5a', '#e0607a', '#ff9a62', '#ffd9a0', '#ff8a5c', '#ffe9c0', '#d84a72', '#ffb072'], T1)); S.add(nm, saturn((0, 50, 0), 10.8, 13.8, T1, seg=34, thick=.3)); S.add(nm, saturn((0, 50, 0), 14.4, 15.4, T1, '#ff9ac8', '#fff0f8', .22, 34)); S.add(nm, ball((11, 58, -4), 1.7, MOON, sub=2))
nm = seg('planetB'); S.add(nm, planet((0, 31, 0), 6, ['#1a5a7a', '#2f9aa0', '#9ff0dc', '#3aa8a8', '#d8fff4', '#2a7a98'], rot(-12, 0, 16))); S.add(nm, crater_ball((8, 39, 3), 2.3, 8, 5)); S.add(nm, ball((-7.5, 27, -2), 1.2, '#ff9ac8', sub=2))
nm = seg('skyisle'); r = random.Random(8); S.add(nm, rock((0, 26, 0), (17, 13, 15), belt, 401, 24)); S.add(nm, rock((1, 19, 0), (9, 12, 8), belt, 402, 18)); [S.add(nm, crystal((x, 30, z), (x + lx, h, z), rr, glass(*c, 30, h)), 'c') for x, z, lx, h, rr, c in ((-3, 0, -2, 46, 1.9, PINK), (1.4, 1, 1, 52, 2.3, TEAL), (4.6, -1, 3, 42, 1.5, AMB))]; [S.add(nm, rock((math.cos(a) * 13, 24 + 3 * math.sin(a * 2), math.sin(a) * 11), (3.4, 2.6, 3), belt, 410 + i, 12)) for i, a in enumerate((.3, 1.9, 3.4, 5.0))]

# ---- behind the arena: the hole at the end of the road, with a broken ring of temples falling into it
nm = seg('blackhole'); C_ = Vector((0, 86, 30)); S.add(nm, ball(tuple(C_), 33, '#040208', sub=3)); DM = rot(-13, 0, 9)
hot = lambda p, n: (lambda q: mix(mix(rgb('#fff6d8'), rgb('#ffa03c'), smooth(38, 54, q)), rgb('#e02a6a'), smooth(54, 84, q)))((Vector(p) - C_).length + 2.4 * math.sin(math.atan2(p[2] - C_.z, p[0]) * 5 + (Vector(p) - C_).length * .3))
S.add(nm, lathe([(38, -.9), (60, -.6), (86, -.05), (86, .05), (60, .6), (38, .9), (38, -.9)], hot, 64, tuple(C_), DM), 'g'); S.add(nm, ring(35.6, 1.5, '#fff0c8', tuple(C_), rot(90, 0, 0), 56, 6), 'g'); S.add(nm, ring(41.5, .9, HOT, tuple(C_), rot(90, 0, 0), 56, 5), 'g')
for i in range(3):
    P_ = [];
    for k in range(12): t = k / 11; a = i * 2.1 + t * 2.6; rr = 92 - 30 * t; P_.append(tuple(C_ + DM @ Vector((math.cos(a) * rr, 3 * math.sin(i + t * 3), math.sin(a) * rr))))
    S.add(nm, tube(P_, [.1, 1.5, 2.2, 1.5, .2], (ROSE, SUN, HOT)[i], 5, 26, .4), 'g')
r = random.Random(17)
for i in range(18): a = i / 18 * math.tau; rr = r.uniform(62, 98); k = r.uniform(4, 10); S.add(nm, rock(tuple(C_ + DM @ Vector((math.cos(a) * rr, r.uniform(-7, 9), math.sin(a) * rr * .9))), (k * 1.3, k, k), belt, 500 + i, 13))
S.add(nm, rock((0, -1, 4), (120, 22, 60), belt, 520, 34)); [S.add(nm, rock((x, h * .3, z), (w, h, w), belt, 530 + i, 18)) for i, (x, z, h, w) in enumerate(((-46, -8, 40, 24), (44, -10, 46, 26), (-26, -20, 26, 18), (27, -22, 24, 18)))]
for q in (1, -1):
    for x, h, z in ((17, 40, -24), (32, 33, -18)): S.add(nm, lathe([(4.2, 8), (4.2, 10.5), (3.2, 11.5), (2.6, 13), (2.4, h - 4), (3.2, h - 2.6), (4.2, h - 1.6), (4.2, h)], pale, 10, (q * x, 0, z), hard=28)); S.add(nm, ring(3.0, .5, brass, (q * x, h - 4, z), None, 14, 4)); S.add(nm, ball((q * x, h + 2.6, z), 2.6, SUN, sub=2), 'g')
    S.add(nm, crystal((q * 48, 14, -8), (q * 55, 48, -14), 4.6, glass(*PINK, 14, 48)), 'c'); S.add(nm, crystal((q * 41, 14, -12), (q * 40, 36, -20), 3.2, glass(*TEAL, 14, 36)), 'c')
for i in range(8): S.add(nm, box((0, 1.0 + i * 1.15, -52 + i * 3.0), (24, 1.4, 5), pale if i % 2 else slate)); S.add(nm, box((0, 1.12 + i * 1.15, -52.1 + i * 3.0), (8, 1.4, 5), lambda p, n: mix(rgb('#4a1a6a'), rgb('#d8509a'), .5 + .5 * n[1])))

# ---- the gate: an eclipse across both doors under a clockwork sky; when they open, the sun comes apart
g = Asset('CelestialGate').seg('frame', (0, 0, 0)).seg('doorR', (13, 0, 0)).seg('doorL', (-13, 0, 0))
g.add('frame', box((0, 34.6, .4), (38, 7.4, 5.2), slate, None, .5)); g.add('frame', box((0, 38.8, .2), (42, 1.5, 7), brass, None, .3)); g.add('frame', box((0, 31.0, .2), (32, 1.3, 6), brass, None, .2)); [g.add('frame', sh, mt) for sh, mt in lines([(-16, 34, -2.5), (-12, 36.4, -2.5), (-7, 33.8, -2.5), (-2, 36.2, -2.5), (3, 34.0, -2.5), (8, 36.6, -2.5), (12, 33.8, -2.5), (16, 36, -2.5)], .13, ICE, .42)]
for q in (1, -1):
    for x, h, r_ in ((17.4, 40, 2.6), (29.6, 27, 2.0)): g.add('frame', lathe([(r_ * 1.7, -.4), (r_ * 1.7, 1), (r_ * 1.25, 1.7), (r_, 2.6), (r_ * .88, h - 3), (r_ * 1.3, h - 1.6), (r_ * 1.5, h)], pale, 10, (x * q, 0, -.6), hard=28)); [g.add('frame', ring(r_ * k, r_ * .14, brass, (x * q, y, -.6), None, 16, 4)) for k, y in ((1.3, 2.0), (1.0, h * .5), (1.05, h - 3.2))]
    g.add('frame', box((23.4 * q, 12, .8), (10.4, 24, 2.6), slate, None, .25)); g.add('frame', box((23.4 * q, 24.6, .6), (12, 1.3, 4), brass, None, .2)); g.add('frame', ring(3.9, .34, brass, (23.4 * q, 13, -.9), rot(90, 0, 0), 26, 5)); g.add('frame', crescent((23.4 * q, 13, -1.0), 2.7, .8, ICE, rot(0, 0, 90 * q)), 'g')
    pb = ['#b83a5e', '#ff8a5c', '#ffd9a0', '#ff9a62', '#ffe9c0', '#f0607a'] if q > 0 else ['#1a5a7a', '#2f9aa0', '#9ff0dc', '#3aa8a8', '#d8fff4']; g.add('frame', planet((29.6 * q, 31.2, -.6), 3.6, pb, rot(14, 0, 18 * q))); g.add('frame', saturn((29.6 * q, 31.2, -.6), 4.6, 6.4, rot(14, 0, 18 * q), '#c97a4a' if q > 0 else '#6a58c8', '#ffe6b0' if q > 0 else '#e8e0ff', .16, 26))
    for x, h, lx, c in ((34, 13, 4, PINK), (32, 8, 1, TEAL), (36.4, 7, 5, AMB)): g.add('frame', crystal((x * q, -.5, -1.5), ((x + lx) * q, h, -2.5), 1.5, glass(*c, 0, h)), 'c')
CT = (0, 54, 0)
for r_, m_, th in ((12.5, rot(90, 0, 0), .62), (10.8, rot(90, 38, 0), .42), (9.2, rot(62, -30, 0), .36)): g.add('frame', ring(r_, th, brass, CT, m_, 40, 5))
g.add('frame', tube([(-9, 39.4, 0), (-5, 41.8, 0), (0, 42.4, 0), (5, 41.8, 0), (9, 39.4, 0)], [1.3, 1.1, 1.2, 1.1, 1.3], brass, 7, 10, 1, V3)); eclipse('frame', CT, 5.2, None, g); [g.add('frame', planet(tuple(Vector(CT) + Vector((math.cos(a) * 12.5, math.sin(a) * 12.5, 0))), pr, b, sub=2)) for a, pr, b in ((.5, 1.9, ['#b83a5e', '#ff9a62', '#ffd9a0', '#ff7a6a']), (2.3, 1.5, ['#2a8a8a', '#7ff0d8', '#c8fff0']), (3.6, 1.2, ['#a8a4d0', '#fff6e6']), (5.7, 1.4, ['#5a3fb0', '#b79cf6', '#e8dcff']))]
night = sky(2.4, 3)
for q in (1, -1):
    sg = 'doorR' if q > 0 else 'doorL'; X = lambda pts: [(x * q, y) for x, y in pts]
    g.add(sg, box((6.6 * q, 15, 0), (12.8, 30, 2.0), night, None, .3)); [g.add(sg, box((6.6 * q, y, -.5), (12.9, 1.3, 2.4), brass, None, .25)) for y in (.9, 29)]; [g.add(sg, box((x * q, 15, -.5), (.9, 27, 2.2), brass, None, .2)) for x in (12.4,)]
    arc = lambda r0, a0=-90, a1=90, n=14: [(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r0 + .1, 15 + math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r0) for i in range(n + 1)]
    g.add(sg, plate(X(arc(6.3)), 1.0, '#07050f', None, (0, 0, -1.3))); g.add(sg, tube([(x, y, -1.75) for x, y in X(arc(6.5))], [.42] * 15, '#fff0b8', 5, 28, .7, V3), 'g')
    for i in range(9): a = math.radians(-84 + i * 21); L = (4.6, 2.4, 3.6)[i % 3]; d = Vector((math.cos(a) * q, math.sin(a), 0)); t = Vector((-d.y, d.x, 0)); g.add(sg, tube([Vector((.1 * q, 15, -1.4)) + d * 7.0, Vector((.1 * q, 15, -1.5)) + d * (7 + L * .5) + t * .5, Vector((.1 * q, 15, -1.4)) + d * min(7 + L, 11.4) - t * .3], [1.05, .7, .03], lambda p, n: mix(rgb('#ffe08a'), rgb('#ff4a4a'), smooth(7, 11.5, math.hypot(p[0], p[1] - 15))), 4, 5, .4, V3), 'g')
    g.add(sg, tube([(1.4 * q, 14.6, -1.95), (3.0 * q, 14.0, -2.0), (4.4 * q, 14.8, -1.9)], [.1, .34, .1], SUN, 5, 7), 'g'); g.add(sg, ring(1.3, .24, brass, (1.6 * q, 10.2, -2.1), rot(82, 0, 0), 16, 5))
    for x, y in ((3, 26), (9.6, 25), (11, 5), (4.4, 3.8), (7, 27)): g.add(sg, star4((x * q, y, -1.25), .6, '#ffffff', None, 4, .3, .3), 'g')
region_kit.sockets(g, lambda p, n: mix(rgb('#4a4478'), rgb('#ded8ee'), .5 + .5 * n[1]))
region_kit.finish(S, g, [(['moontree', 'fallenmoon', 'moonarch', 'meteor', 'burntspire', 'hotcrater', 'crystalbig', 'crystalmid', 'nebulatree', 'geode'], 2, (0, 24, -.95), 8), (['telescope', 'zodiac', 'orrery', 'armillary', 'sunpillar', 'bannerC', 'sundial', 'starwell', 'lampC'], 2, (0, 24, -.95), 8), (['moonflower', 'stargrass', 'craterlet', 'cinder', 'ashgrassC', 'crystalbit', 'crystalbit2', 'nebulapuff', 'chartstone', 'starlamp', 'sunbloom', 'stairs', 'ledgeC'], 1.5, (0, 20, -1.0), 3), (['cliffC1', 'cliffC2', 'planetA', 'planetB', 'skyisle'], 4, (0, 40, -1.0), 24), (['blackhole'], 0, (0, 60, -1.3), 66)], 'celestial', (.12, .08, .24), sys.argv)
