"""The souls of the Frozen Peaks. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_frozen.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from frost_kit import *
V3 = (0, 0, 1)
def flake(a, seg, c, r, mat='g', w=.1, col=None):
    c = Vector(c)
    for i in range(6):
        t0 = i / 6 * math.tau; d, t = Vector((math.sin(t0), math.cos(t0), 0)), Vector((math.cos(t0), -math.sin(t0), 0)); a.add(seg, tube([c, c + d * r * .55, c + d * r], [r * w, r * w * .9, .02], col or W, 5, 2, .8, V3), mat)
        for u, L in ((.42, .36), (.7, .24)):
            for q in (1, -1): a.add(seg, tube([c + d * r * u, c + d * r * u + (d * .72 + t * q * .7) * r * L], [r * w * .8, .02], col or W, 4, 1, .8, V3), mat)

# ---- the five creatures: a snow globe on a wooden foot, with a fir tree in the storm
s = Asset('SoulSnowGlobe'); shatter(s, ball((0, .3, 0), 2.2, W, sub=3).bm, 16, 12, lambda p, n, i: mix(mix(rgb('#5a9ae0'), rgb('#e8fbff'), .5 + .4 * n[1] - .2 * n[2]), rgb('#ffffff'), .12 * (i % 3)), '#dffaff', .95); s.seg('core', (0, 0, 0)); s.add('core', ball((0, .3, 0), 1.5, W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
wd = lambda p, n: mix(rgb('#5a2a30'), rgb('#d08a5c'), .48 + .4 * n[1] - .16 * n[2]); s.add('d1', lathe([(1.7, -1.3), (2.1, -1.6), (1.9, -2.1), (2.5, -2.6), (2.6, -3.0), (.02, -3.05)], wd, 18, hard=22)); [s.add('d1', ring(r, .12, GOLD, (0, y, 0), None, 24, 5)) for r, y in ((2.02, -1.75), (2.58, -2.8))]; flake(s, 'd1', (0, -2.3, -2.42), .5)
s.add('d1', lathe([(1.0, 2.15), (.9, 2.5), (.5, 2.7), (.02, 2.75)], SNOW, 12)); s.add('d1', ball((0, 3.0, 0), .34, GOLD, sub=2))
for q in (1, -1): s.add('d1', tube([(0, 2.9, 0), (q * .9, 3.5, -.1), (q * 1.4, 3.0, -.1), (q * .5, 2.75, -.1), (0, 2.9, 0)], [.1, .18, .2, .16, .1], RED, 6, 12, .6))
for i in range(7): a = i / 7 * math.tau; flake(s, 'd2', (math.cos(a) * 3.7, .3 + 1.7 * math.sin(i * 2.2), math.sin(a) * 3.7), .42 + .12 * (i % 2), w=.13)

# ---- Glacier Mammoth (boss only): a heart of ice between two tusks. Nine flakes round it light up one by one
b = Asset('SoulIceHeart'); hb = blob([ball((.85, .7, 0), (1.35, 1.35, 1.15), W), ball((-.85, .7, 0), (1.35, 1.35, 1.15), W), ball((0, -.5, 0), (1.35, 1.35, 1.05), W), tube([(0, -.6, 0), (0, -2.4, 0)], [1.2, .15], W, 10, 3, 1, V3)], .16, 520, 3).bm
shatter(b, hb, 15, 5, lambda p, n, i: mix(mix(rgb('#1f5fc0'), rgb('#bff0ff'), .5 + .36 * n[1] - .22 * n[2]), rgb('#ffffff'), .14 * (i % 3)), '#dffaff', .8); b.seg('core', (0, 0, 0)); b.add('core', ball((0, .2, 0), (1.35, 1.4, .8), W, sub=2, hard=10), 'g'); b.seg('d1', (0, 0, 0)); b.seg('d2', (0, 0, 0))
for q in (1, -1):
    P_ = [(q * 1.2, -3.3, .3), (q * 3.0, -2.4, 0), (q * 3.9, .2, -.2), (q * 3.2, 2.8, -.3), (q * 1.5, 3.9, -.3)]; b.add('d1', tube(P_, [.62, .6, .5, .32, .02], ICE, 9, 18, 1, V3), 'c'); PC = catmull(P_, 18)
    for k, r in ((3, .68), (5, .68), (11, .54)): d = (PC[k + 1] - PC[k]).normalized(); o = d.cross(Vector(V3)).normalized(); b.add('d1', ring(r, .11, GOLD, tuple(PC[k]), Matrix((o, d, o.cross(d))).transposed(), 16, 5))
b.add('d1', lathe([(.9, -3.0), (1.3, -3.4), (1.1, -3.8), (.02, -3.85)], STEEL, 10, hard=20)); b.add('d1', ball((0, -3.35, -1.2), .34, W, sub=1), 'g')
for i in range(9): a = math.radians(-120 + 30 * i); c = Vector((math.sin(a) * 4.9, math.cos(a) * 4.6, -.4)); b.seg(f'f{i + 1}', tuple(c)); flake(b, f'f{i + 1}', c, .62 if i % 2 else .8, w=.14)
for i in range(6): a = i / 6 * math.tau; c = Vector((math.cos(a) * 4.6, 1.5 * math.sin(i * 1.9), math.sin(a) * 4.6)); b.add('d2', crystal(c - Vector((0, .5, 0)), c + Vector((0, .6, 0)), .22, glass('#3f9ae0', '#ffffff', c.y - .5, c.y + .6)), 'c')
for a in (s, b): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); b.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_frozen.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
