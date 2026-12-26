"""The souls of the Foldaway Isles. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_origami.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from origami_kit import *
from origami_kit import _t
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]
def dense(bm, cuts=1): bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

# ---- the five creatures: a lucky star, folded from one long strip. You make a wish and give it away
s = Asset('SoulLuckyStar'); bm = bmesh.new(); ARM = [(math.sin(i * math.pi / 5) * (3.35 if i % 2 == 0 else 1.75), math.cos(i * math.pi / 5) * (3.35 if i % 2 == 0 else 1.75)) for i in range(10)]
top, bot = [bm.verts.new(B((0, 0, z))) for z in (-1.75, 1.75)]; rim = [bm.verts.new(B((x, y, 0))) for x, y in ARM]
for i in range(10): bm.faces.new((top, rim[i], rim[(i + 1) % 10])); bm.faces.new((bot, rim[(i + 1) % 10], rim[i]))
def star_c(p, n, i):
    a = math.atan2(p[0], p[1]) % (math.pi / 5); r = math.hypot(p[0], p[1]); e = min(a, math.pi / 5 - a) * r; k = int((math.atan2(n[0], n[1]) % math.tau) / (math.pi / 5)) % 2; c = mix(*[rgb(x) for x in (('#b02c38', '#ff8a72') if k else ('#d08a14', '#ffe070'))], .5 + .34 * n[1] - .2 * n[2]); return mix(rgb('#fff0d6'), c, smooth(.03, .12, e))
shatter(s, dense(bm, 3), 15, 21, star_c, '#ffd95a', .98); s.seg('core', (0, 0, 0)); s.add('core', plate([(math.sin(i * math.pi / 5) * (2.3 if i % 2 == 0 else 1.2), math.cos(i * math.pi / 5) * (2.3 if i % 2 == 0 else 1.2)) for i in range(10)][::-1], 1.9, W, None, (0, 0, 0), .6), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
for q in (1, -1): # the end of the strip, that nobody ever tucks in properly
    P_ = catmull([(q * .8, -2.6, .9), (q * 2.2, -3.3, .9), (q * 3.6, -2.8, .6)] + [(q * (3.9 + .7 * math.cos(a)), -2.2 + .7 * math.sin(a), .5 - .05 * k) for k in range(8) for a in (math.radians(-60 + 50 * k),)], 20); F(s, 'd1', [[a - Vector((0, 0, .42)), a + Vector((0, 0, .42)), b + Vector((0, 0, .42)), b - Vector((0, 0, .42))] for a, b in zip(P_, P_[1:])], (TEAL, VIOLET)[q > 0], (TEAL, VIOLET)[q > 0], 0, .1)
for i in range(9): # nine folded kites stand up round it
    a = math.radians(-124 + 31 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 4.1 + Vector((0, .1, .3)); L, w = 1.9 + .35 * (i % 3), .62; x = Vector((d.y, -d.x, 0)); s.seg(nm, tuple(c)); o_ = [(0, 0), (w, L * .62), (0, L), (-w, L * .62)]; s.add(nm, plate(o_, .34, W, Matrix((x, d, Vector((0, 0, 1)))).transposed(), tuple(c), .45), 'g')
for i in range(8): a = i / 8 * math.tau; add_crane(s, 'd2', (math.cos(a) * 4.1, 1.7 * math.sin(i * 2.1) - .3, math.sin(a) * 4.1), .55, (COBALT, SUN, TEAL, ROSE)[i % 4], rot(0, -math.degrees(a) + 180, 0), 30, CREAM)

# ---- the dragon: his book, shut. There is one page he has never let anybody see
f = Asset('SoulStorybook'); BK = dense(box((0, 0, 0), (4.4, 5.5, 1.9), W).bm, 7)
def book_c(p, n, i):
    if abs(n[2]) > .7 or n[0] < -.7: return mix(rgb('#241c6c'), rgb('#8474f8'), .5 + .3 * n[1] - .2 * n[2] + .012 * (p[1] * 4 - p[0] * 3))
    return mix(rgb('#a08a68'), rgb('#fff0d2'), .55 + .3 * n[1] + .28 * (1 if math.sin(p[2] * 16) > 0 else -1))
shatter(f, BK, 17, 4, book_c, '#ffe6a0', .98); f.seg('core', (0, 0, 0)); f.add('core', ball((0, 0, 0), (1.6, 2.0, .7), W, sub=2, hard=10), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
for x in (-1, 1):
    for y in (-1, 1): [f.add('d1', plate([(0, 0), (1.25, 0), (0, 1.25)], .2, GOLDP, Matrix(((-x, 0, 0), (0, -y, 0), (0, 0, 1))), (x * 2.34, y * 2.9, z), .3)) for z in (-1.06, 1.06)]
F(f, 'd1', [[(.5, -2.6, .1), (1.5, -2.6, .1), (1.6, -4.0, -.4), (.6, -4.0, -.4)], [(.6, -4.0, -.4), (1.6, -4.0, -.4), (1.5, -5.6, .2), (1.0, -5.1, .1), (.5, -5.6, .2)]], CORAL, CORAL, .1, .12); f.add('d1', plate([(math.sin(i * math.pi / 5) * (1.15 if i % 2 == 0 else .5), math.cos(i * math.pi / 5) * (1.15 if i % 2 == 0 else .5)) for i in range(10)][::-1], .5, GOLDP, None, (0, .2, -1.15), .5))
F(f, 'd1', [[(x, -.4, -1.1), (x, .8, -1.1), (x + .02, .8, 1.1), (x + .02, -.4, 1.1)] for x in (2.36,)], CORAL, CORAL, .1, .16)
for i in range(9): # nine places somebody wanted to come back to
    a = math.radians(-120 + 30 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; ex, ey = 2.5 / max(abs(d.x), .01), 3.05 / max(abs(d.y), .01); c = d * min(ex, ey, 4.2) + Vector((0, 0, .1)); L, w = 1.7 + .3 * (i % 3) + (.5 if i == 4 else 0), .48; x = Vector((d.y, -d.x, 0)); f.seg(nm, tuple(c)); f.add(nm, plate([(-w, 0), (w, 0), (w, L), (0, L - .5), (-w, L)], .26, W, Matrix((x, d, Vector((0, 0, 1)))).transposed(), tuple(c)), 'g')
for i in range(8): a = i / 8 * math.tau; F(f, 'd2', moved([[(math.sin(k / 5 * math.pi) * (.6 if k % 2 == 0 else .26), math.cos(k / 5 * math.pi) * (.6 if k % 2 == 0 else .26), 0) for k in range(10)]], (math.cos(a) * 4.2, 1.8 * math.sin(i * 1.9), math.sin(a) * 4.2), rot(0, 50 * i, 10)), (SUN, ROSE, TEAL)[i % 3], CREAM, .07, .12)
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((6.5, 5, 0)); f.to_scene((-5.5, 5, 0)); render(ROOT / 'assets/preview/souls_origami.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
