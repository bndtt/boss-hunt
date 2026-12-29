"""The souls of the Four Perils. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
sh tools/blender.sh souls_perils.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from perils_kit import *
from perils_kit import _t, _shape
from chart_kit import resize
from ragna_kit import moved

# ---- the five creatures: a bell nobody has struck for three thousand years. It has nine bosses, and each of them still knows its note
s = Asset('SoulNinebell'); D = lambda *T, mt='m': one(s, 'd1', *T, mt=mt); GRN = aged(.05, .75, .5, BRZ, PAT, 2.0)
bl = lathe([(.02, 3.6), (2.5, 3.6), (2.75, 3.2), (3.05, .6), (3.3, -1.6), (3.75, -3.6), (3.2, -3.6), (2.6, -1.0), (.02, -.4)], W, 14, (0, 0, 0), Matrix.Diagonal((1, 1, .74)), 12)
for v in bl.bm.verts:
    q = Vector(R(v.co))
    if q.y < -1.2: v.co = B((q.x, q.y + (1.0 - min(1.3, (q.x / 3.4) ** 2 * 1.7)) * 1.1 * smooth(-1.2, -3.6, q.y), q.z))
shatter(s, bl.bm, 18, 5, lambda p, n, i: mix(GRN(p, n), rgb('#0c3434'), .12 * (i % 3)), '#ffd890', 1.0)
s.seg('core', (0, .4, 0)); s.add('core', ball((0, .6, 0), (1.7, 2.3, 1.2), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
zf = lambda x, y: -(.74 * math.sqrt(max(.1, (2.95 + .12 * (1.2 - y)) ** 2 - x * x))) - .30
for y0, y1, r in ((3.35, 3.0, 2.86), (-.42, -.78, 3.36)): D(lathe([(r - .1, y0), (r + .32, (y0 + y1) / 2), (r - .1, y1), (r - .3, (y0 + y1) / 2)], BRZL, 16, (0, 0, 0), Matrix.Diagonal((1, 1, .76)), 30))
D([ridge([Vector((x + dx, y, zf(x, y) + .02)) for y in (2.9, 1.8, .6, -.5)], [Vector((x * .2, 0, -1))] * 4, .14, BRZL, .16) for x, dx in ((-1.05, 0), (1.05, 0))])
k = 0
for y in (2.45, 1.45, .40): # nine bosses in three rows
    for x in (-1.95, 0, 1.95):
        k += 1; z = zf(x, y); m = turn_to((x * .30, 0, -1)); D(lathe([(.02, -.1), (.66, -.1), (.60, .16), (.36, .22), (.02, .22)], BRZL, 9, (x, y, z), m, 25)); nm = f'f{k}'; s.seg(nm, (x, y, z)); s.add(nm, lathe([(.42, .18), (.34, .62), (.16, .86), (.02, .92)], W, 8, (x, y, z), m, 40), 'g')
D(scrolls(lambda x, y: (x, -1.75 + y, zf(x, -1.75) - .06), lambda p: (p.x * .3, 0, -1), [(-1.25, 0, .82, -math.pi / 2, -1), (1.25, 0, .82, -math.pi / 2, 1)], .17, BRZL, .2, 12), flange([(0, -.9, zf(0, -1) - .02), (0, -1.9, zf(0, -1.9) - .02)], (0, 0, -1), .55, 3, .16, BRZL))
# two beasts, neck on neck, are the handle; over it a small black roof under the first snow
for q in (1, -1): D(tube([(q * 1.9, 3.4, 0), (q * 2.3, 4.6, 0), (q * 1.3, 5.6, 0), (q * .30, 5.0, 0), (q * .75, 4.3, 0)], [.46, .50, .44, .34, .06], OLD, 7, 11, .8, (0, 0, 1)), ridge([Vector((q * x, y, -.02)) for x, y in ((2.35, 3.7), (2.75, 4.7), (1.6, 6.05), (.3, 5.55))], [Vector((0, 0, -1))] * 4, .22, BRZL, .5))
D(eaves((0, 6.3, 0), 8.4, 5.4, 2.0, .9, None, 6, .62, 2, BLK, BLKL, LAC, .40), box((0, 6.15, 0), (5.6, .5, 1.1), LAC))
for q in (1, -1): D(rod((q * 3.9, 6.9, -2.4), (q * 3.9, 5.7, -2.4), .06, BRZD, 4), bell((q * 3.9, 5.6, -2.4), .62, 1.5, None, OLD, BRZL, BRZD, 0, 8)); D(cloth([[(q * (3.0 + .9 * w), 5.9 - i * 1.5, .3 + .35 * math.sin(i * 1.3 + w)) for w in (0, 1)] for i in range(6)], LAC, LACD))
for i in range(8): # snow and small bells go round it
    a = i / 8 * math.tau; p = Vector((math.sin(a) * 6.7, -.6 + 3.0 * math.sin(i * 2.4), -math.cos(a) * 6.7)); one(s, 'd2', bell(p, .55, 1.3, None, (OLD, BRZ)[i // 2 % 2], BRZL, BRZD, 0, 8, True) if i % 2 else locks([(p, (math.cos(b), math.sin(b), 0), (0, 0, -1), .62, .26, 0, 0, .3) for b in [j / 6 * math.tau for j in range(6)]], [lambda p, n, u: rgb('#c4d8ec')]))

# ---- Taotie: what it swallowed last, still between its teeth. It will not let go of it, so it comes along
t = Asset('SoulLastBite'); D = lambda *T, mt='m': one(t, 'd1', *T, mt=mt); BZ, BZD = aged(.08, .7, .5, BRZ, PAT, 4.0), aged(-.05, .6, .5, BRZD, PATD, 4.0)
def molten(p, n, i): u = noise.noise(Vector((p[0] * .55 + i * .7, p[1] * .55, p[2] * .55))); return mix(mix(rgb('#5c0c08'), rgb('#e0500c'), smooth(-.35, .25, u)), rgb('#ffc048'), smooth(.15, .5, u + .15 * n[1]))
shatter(t, ball((0, -.9, -.4), (3.1, 2.9, 2.9), W, None, 3, 10).bm, 18, 4, molten, '#fff0c0', 1.0)
t.seg('core', (0, -.9, -.4)); t.add('core', ball((0, -.9, -.4), 1.8, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
UH = [row(6.4, (0, -.6), (1.2, -.6), (2.6, .2), (3.4, 1.4), back=2.6), row(5.2, (0, -2.4), (1.4, -2.7), (3.4, -1.7), (4.5, .8), back=3.4), row(4.3, (0, -2.7), (1.2, -2.3), (3.2, -1.3), (4.6, .8), back=3.6), row(3.3, (0, -3.6), (1.3, -2.9), (3.4, -1.8), (4.8, .8), back=3.6), row(2.5, (0, -4.5), (1.9, -4.0), (3.9, -2.4), (5.0, .8), back=3.4), row(1.9, (0, -4.3), (1.8, -3.8), (3.7, -2.2), (4.7, .9), back=3.2)]
UH = [[(x, y - (x / 5) ** 2 * (1.0 if i > 3 else 0), z) for x, y, z in r] for i, r in enumerate(UH)]; LJ = [row(-3.5, (0, -4.0), (1.9, -3.6), (3.8, -2.1), (4.6, .9), back=2.8), row(-4.2, (0, -4.5), (2.1, -4.0), (4.0, -2.3), (4.8, .9), back=2.8), row(-5.4, (0, -3.7), (1.6, -3.3), (3.0, -1.8), (3.6, .8), back=2.4), row(-6.2, (0, -2.2), (1.0, -2.0), (1.8, -1.0), (2.2, .6), back=1.8)]; LJ = [[(x, y - (x / 5) ** 2 * (.7 if i < 2 else 0), z) for x, y, z in r] for i, r in enumerate(LJ)]
D(carved(UH, [BZ, BZD, BRZL], lambda i, j: 1 if i == 2 and j < 2 else 2 if i in (0, 4) and j < 2 else 0, 22), carved(LJ, [BZ, BZD, BRZL], lambda i, j: 2 if i == 0 else 0, 22))
for q in (1, -1):
    HP = [(q * x, y, z) for x, y, z in ((2.4, 5.8, .8), (4.4, 5.6, .3), (6.6, 6.0, 0), (8.2, 7.6, 0), (8.3, 9.9, 0), (6.6, 11.5, -.4), (4.6, 11.0, -.9), (4.2, 9.3, -1.2), (5.4, 8.6, -1.3), (6.1, 9.3, -1.2))]; HR = [1.05, 1.15, 1.15, 1.08, .98, .86, .72, .55, .36, .04]; D(tube(HP, HR, BZ, 9, 24, 1, (0, 0, 1), 26)); L = Limb(HP, HR, (0, 0, 1), 1, 9); D([band(L, v, .016, 1.2, BRZL, 9) for v in (.20, .30, .54, .64)])
    D(tube([(q * 4.7, 1.9, .4), (q * 5.0, -.9, .8), (q * 4.6, -3.7, .6)], [.55, .7, .55], BZD, 6, 5)); mir = lambda sh, q=q: sh if q > 0 else mirror(sh)
    D([mir(x) for x, _ in flat(armor([[(.4, 5.0, -3.0), (2.0, 5.5, -3.0), (3.6, 5.9, -2.2), (5.0, 6.3, -.6)], [(.5, 4.2, -3.1), (2.0, 4.6, -3.2), (3.6, 5.1, -2.3), (5.1, 5.6, -.7)]], (2, 4.6, 0), BZ, BRZL, .22, 3, 5, .18, None))]); D([mir(x) for x in scrolls(lambda x, y: (x, y, -4.55 + .16 * x * x), (0, 0, -1), [(1.5, -4.9, .55, 2.6, -1), (3.0, -5.1, .45, .4, 1)], .11, BRZL, .14)])
    for x, y, z, Lt, w, up in ((.75, 1.9, -4.1, 1.0, .36, -1), (1.7, 1.7, -3.8, 1.5, .42, -1), (2.9, 1.3, -3.0, 2.9, .60, -1), (3.9, 1.1, -1.9, 1.2, .40, -1), (.9, -3.6, -4.0, 1.2, .36, 1), (2.0, -3.8, -3.5, .9, .34, 1), (3.5, -4.0, -2.6, 2.9, .58, 1), (4.2, -4.1, -1.4, 1.1, .36, 1)): D(tube([(q * x, y - up * .35, z), (q * x, y + up * Lt * .5, z - .25), (q * (x + .15), y + up * Lt, z + .1)], [w, w * .8, .03], IVO, 6, 4))
D(flange([(0, 3.5, -3.5), (0, 4.4, -2.7), (0, 5.3, -2.3), (0, 6.5, -.6), (0, 7.0, 1.0)], lambda v: (0, .4 + .6 * v, -1 + v), lambda v: .6 + .8 * math.sin(math.pi * min(1, .15 + .75 * v)), 7, .2, BRZL), carved([row(3.7, (0, -3.6), (.5, -3.5), (.9, -2.9), back=-2.4), row(2.9, (0, -4.9), (.7, -4.7), (1.5, -3.9), back=-3), row(2.4, (0, -4.9), (.6, -4.7), (1.4, -3.9), back=-3)], [BRZL, BZ], lambda i, j: 0 if j == 0 else 1, 22))
# two eyes, five lights in its brow and horns, two bells
SP = [(2.55, 4.05, -2.35, 1), (-2.55, 4.05, -2.35, 1), (0, 5.4, -3.25, 0), (5.35, 6.0, -1.15, 0), (-5.35, 6.0, -1.15, 0), (8.35, 8.9, -1.05, 0), (-8.35, 8.9, -1.05, 0), (4.9, 11.2, -1.75, 0), (-4.9, 11.2, -1.75, 0)]
for i, (x, y, z, e) in enumerate(SP):
    q = 1 if x >= 0 else -1; nm = f'f{i + 1}'; t.seg(nm, (x, y, z)); m = rot(0, -24 * q, 0) @ rot(0, 0, 14 * q)
    if e: O = lambda k: [(a * 1.0 * k * q, b * .62 * k) for a, b in ((-1, -.34), (-.45, -.72), (.4, -.60), (1.08, .34), (.5, .62), (-.45, .34))]; D(plate(O(1.35), .3, INK, m, (x, y, z + .1))); t.add(nm, plate(O(1), .3, W, m, (x, y, z - .12)), 'g'); D(plate([(-.10, -.34), (.10, -.34), (.13, 0), (.10, .32), (-.10, .30), (-.13, 0)], .2, INK, m, (x, y, z - .32)))
    else: mm = turn_to((x * .05, .1, -1)); D(lathe([(.02, -.2), (.62, -.2), (.56, .10), (.02, .10)], BRZL, 9, (x, y, z), mm, 25)); t.add(nm, lathe([(.42, .08), (.36, .34), (.02, .56)], W, 8, (x, y, z), mm, 40), 'g')
for q in (1, -1): D(rod((q * 6.9, 5.6, -.6), (q * 6.9, 3.6, -.6), .08, BRZD, 4), bell((q * 6.9, 3.5, -.6), .95, 2.2, None, OLD, BRZL, BRZD, 1, 9))
FU = [P3('#120f20', '#342e54', '#6c6494'), P3('#1c1830', '#4c4474', '#9088b8'), P3('#1c1428', '#7c2c1c', '#f0882c')]; D(locks([(Vector((math.cos(a) * 4.0, .8 + math.sin(a) * 4.8, 2.0 + .7 * (i % 2))), (math.cos(a), math.sin(a) + .12, .35 + .3 * (i % 2)), (math.cos(a) * .3, math.sin(a) * .3, -1), 4.4 + 1.2 * (i % 3), 1.7, -.08, i % 3, .4) for i in range(26) for a in (i / 26 * math.tau,)], FU))
for i in range(8): a = i / 8 * math.tau; p = Vector((math.sin(a) * 7.0, -1.6 + 2.8 * math.sin(i * 2.1), -math.cos(a) * 7.0)); one(t, 'd2', lathe([(.02, -.09), (.55, -.09), (.55, .09), (.02, .09)], BRZL, 8, tuple(p), rot(70 + 30 * (i % 3), i * 40, 0), 30) if i % 2 else blaze(p, 1.5, .4, 4, ('#c44404', '#e08c14', '#8c2404'), (0, 0, 0), i), mt='m' if i % 2 else 'g')
for a, k in ((s, .80), (t, .74)): resize(a, list(a.segs), k, (0, 0, 0), (0, -1.0 if a is s else -1.9, 0)); a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_perils.png', (0, 9, -46), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8.5, 6, 0)); t.to_scene((-7, 6, 0)); render(ROOT / 'assets/preview/souls_perils_side.png', (-24, 14, -40), (0, 6, 0), lens=46, size=(1300, 760), ground=False)
