"""The souls of the Mirror Flats. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_mirror.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from mirror_kit import *
from mirror_kit import _t
def rings(prof, n=24, cuts=1, m=None): sh = lathe(prof, W, n, (0, 0, 0), m, 40); bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh
def lake(r0, r1, th=.24, seg=40): # a sheet of water with a hole for the shell
    K = [r0 + (r1 - r0) * k / 5 for k in range(6)]; prof = [(k, th / 2 + (.05 if i % 2 else -.03)) for i, k in enumerate(K)]; prof += [(a, -b) for a, b in prof[::-1]]; prof.append(prof[0])
    def col(p, n): u = (math.hypot(p[0], p[2]) - r0) / (r1 - r0); lo, hi = ('#4ca4bc', '#d0f4ec') if n[1] > 0 else ('#1a1e5c', '#4c58ac'); return mix(rgb(lo), rgb(hi), .3 + .4 * (.5 + .5 * math.cos(u * 5 * math.pi)) + .15 * u)
    return ring_lathe(prof, col, seg)
def ring_lathe(prof, col, seg):
    bm = bmesh.new(); R_ = [[bm.verts.new(B((math.cos(j / seg * math.tau) * r, h, math.sin(j / seg * math.tau) * r))) for j in range(seg)] for r, h in prof[:-1]]; R_.append(R_[0])
    for a, b in zip(R_, R_[1:]):
        for j in range(seg): bm.faces.new((a[j], a[(j + 1) % seg], b[(j + 1) % seg], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return Shape(bm, col, 40)

# ---- the five creatures: a drop that fell into the lake, and the drop that came up to meet it
s = Asset('SoulStillwater'); DR = [(.02, 5.4), (.2, 4.7), (.55, 3.8), (1.1, 2.9), (1.8, 2.0), (2.35, 1.1), (2.5, .4), (2.42, 0)]; DR = DR + [(r, -y) for r, y in DR[-2::-1]]
shatter(s, rings(DR[::-1], 22, 1).bm, 16, 7, lambda p, n, i: mix(mix(rgb('#c86c84'), rgb('#ffc890'), smooth(.2, 3.0, p[1])), rgb('#fff0d8'), .5 * smooth(1.8, 4.4, p[1]) + .3 * max(0, n[1])) if p[1] > 0 else mix(rgb('#141848'), rgb('#4450a8'), .5 - .4 * n[1] - .16 * n[2]), '#ffd8a0', .98)
s.seg('core', (0, 0, 0)); s.add('core', ball((0, 0, 0), (1.7, 2.6, 1.7), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [lake(2.72, 4.9), ring(4.9, .17, GOLDM, (0, 0, 0), None, 40, 5), ring(2.72, .12, GOLDM, (0, 0, 0), None, 30, 4)]); adds(s, 'd1', [octa((math.cos(a) * 4.0, -.3, math.sin(a) * 4.0), .15, '#e8dcb8', 1.4) for a in [j / 9 * math.tau for j in range(9)]])
for i in range(9): # nine drops, still on their way
    a = math.radians(-116 + 29 * i); c = Vector((math.sin(a) * 5.7, 1.1 + math.cos(a) * 5.6, .1)); nm = f'f{i + 1}'; s.seg(nm, tuple(c)); k = .5 + .1 * ((i + 1) % 2); s.add(nm, lathe([(.02, 1.9 * k), (.3 * k, 1.1 * k), (.8 * k, .3 * k), (.95 * k, -.2 * k), (.65 * k, -.8 * k), (.02, -1.05 * k)], W, 10, tuple(c), None, 60), 'g')
for y, k in ((-6.5, .5), (-7.7, .34)): s.add('d1', lathe([(.02, -1.9 * k), (.3 * k, -1.1 * k), (.8 * k, -.3 * k), (.95 * k, .2 * k), (.65 * k, .8 * k), (.02, 1.05 * k)][::-1], NIGHTM, 10, (0, y, 0), None, 60))
for i in range(8): a = i / 8 * math.tau; s.add('d2', octa((math.cos(a) * 3.6, -2.6 - .5 * math.sin(i * 2.1), math.sin(a) * 3.6), .22, '#e8dcb8', 1.6))

# ---- Fata Morgana: the mountain, small enough to carry. In the lower half somebody has just put the light on
f = Asset('SoulMirage'); q_ = random.Random(3); MP = [(.02, 4.3), (.5, 3.4), (1.15, 2.5), (1.6, 1.8), (2.3, .9), (2.75, .15), (2.75, 0)]; wb = lambda a, h: 1 + (.13 * math.sin(3 * a + 1) + .1 * math.sin(5 * a + h * .8)) * min(1, (4.4 - abs(h)) / 2.2)
hull = lathe((MP + [(r * .96, -y * 1.04) for r, y in MP[-2::-1]])[::-1], W, 18, (0, 0, 0), None, 8, wb); bmesh.ops.subdivide_edges(hull.bm, edges=hull.bm.edges[:], cuts=1, use_grid_fill=True)
def mc(p, n, i):
    if p[1] < 0: return mix(rgb('#141848'), rgb('#4854ac'), .5 - .4 * n[1] - .16 * n[2])
    c = mix(mix(rgb('#584a90'), rgb('#b48cb8'), .5 + .5 * n[1]), rgb('#f0a088'), .5 * max(0, n[0])); return mix(c, rgb('#fff4e8'), smooth(1.9, 2.5, p[1] + .5 * math.sin(math.atan2(p[2], p[0]) * 5)))
shatter(f, hull.bm, 17, 5, mc, '#ffd090', .98); f.seg('core', (0, 0, 0)); f.add('core', ball((0, 0, 0), (1.7, 2.3, 1.7), W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [lake(3.2, 4.3), ring(4.3, .18, GOLDM, (0, 0, 0), None, 36, 5), ring(3.2, .12, GOLDM, (0, 0, 0), None, 30, 4)])
for q in (1, -1): # its horns hold it
    HN = Limb([(q * .7, -5.1, .3), (q * 2.9, -4.7, .2), (q * 4.9, -2.7, 0), (q * 5.8, .4, 0), (q * 5.2, 3.5, 0), (q * 3.6, 5.4, 0)], [.62, .72, .66, .54, .36, .05], (0, 0, 1), 1, 9); hc = lambda p, n: mix(rgb('#a05c10'), rgb('#ffe08c'), .5 + .42 * n[1] - .14 * n[2]); f.add('d1', tube([tuple(HN.pos(j / 12)) for j in range(13)], [HN.r(j / 12) for j in range(13)], hc, 9, 24, 1, V3)); adds(f, 'd1', [ring(HN.r(u) * 1.02, HN.r(u) * .22, _t('#c07c18', '#fff0b0'), tuple(HN.pos(u)), turn_to(HN.pos(u + .02) - HN.pos(u - .02)), 10, 4) for u in [.08 + .08 * j for j in range(10)]])
f.add('d1', ball((0, -5.1, .3), (.95, .75, .75), GOLDM, None, 2))
for i in range(9): # nine windows
    a = math.radians(-64 + 16 * i); c = Vector((math.sin(a) * 7.4, .6 + math.cos(a) * 6.9, 0)); nm = f'f{i + 1}'; f.seg(nm, tuple(c)); k = .62 + .12 * (i % 2); f.add(nm, plate([(-.5 * k, -.8 * k), (.5 * k, -.8 * k), (.5 * k, .4 * k), (0, 1.05 * k), (-.5 * k, .4 * k)][::-1], .34, W, rot(0, 0, -math.degrees(a) * .4), tuple(c)), 'g')
for i in range(6): a = i / 6 * math.tau; f.add('d2', blob([ball((math.cos(a) * 4.2 + x, 2.6 + .5 * math.sin(i * 2.2) + y, math.sin(a) * 4.2), r, _t('#c8b4d8', '#fffaf4')) for x, y, r in ((0, 0, .42), (.45, -.06, .3), (-.45, -.06, .32), (.1, .22, .3))], .11, 70, 1, .2))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7, 5, 0)); f.to_scene((-6.5, 5, 0)); render(ROOT / 'assets/preview/souls_mirror.png', (0, 8, -44), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
fresh(); s.to_scene((7, 5, 0)); f.to_scene((-6.5, 5, 0)); render(ROOT / 'assets/preview/souls_mirror_back.png', (4, 14, 42), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
