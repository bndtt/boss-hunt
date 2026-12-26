"""The souls of Drizzletop. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_canopy.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from canopy_kit import *
from canopy_kit import _t
def dense(bm, cuts=1): bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

# ---- the five creatures: one drop of all that rain, and the leaf that caught it
s = Asset('SoulRaindrop'); DR = lathe([(.02, 4.3), (.42, 3.2), (1.1, 2.1), (1.95, .9), (2.5, -.3), (2.4, -1.4), (1.6, -2.35), (.02, -2.75)], W, 14, hard=60)
def drop_c(p, n, i): c = mix(rgb('#1478c0'), rgb('#9af0ff'), .5 + .3 * n[1] - .22 * n[2] + .05 * p[1]); return mix(c, rgb('#ffffff'), smooth(.9, .98, n[0] * -.46 + n[1] * .5 - n[2] * .74))
shatter(s, dense(DR.bm), 16, 21, drop_c, '#c8f6ff', .98); s.seg('core', (0, 0, 0)); s.add('core', lathe([(.02, 2.9), (.5, 1.7), (1.3, .2), (1.4, -.8), (.8, -1.5), (.02, -1.7)], W, 8, hard=20), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
for a, k, L in ((-90, LIME, 1.0), (90, DEEP, 1.0), (180, DEEP, .8), (0, LIME, .62)): # the leaf, folded up round it like two hands
    d = Vector((math.sin(math.radians(a)), 0, -math.cos(math.radians(a)))); adds(s, 'd1', leaf([(0, -3.5, 0), tuple(d * 2.2 * L + Vector((0, -3.5, 0))), tuple(d * 3.7 * L + Vector((0, -2.2, 0))), tuple(d * 4.5 * L + Vector((0, -.4, 0)))], 1.7, k, HEART, 6, -.3, UP, th=.08))
s.add('d1', tube([(0, -3.4, 0), (.3, -4.2, .3), (.1, -5.1, .2)], [.3, .24, .2], LIANA, 6, 4, 1, V3)); adds(s, 'd1', orchid((2.5, -2.5, -2.4), 1.35, rot(-14, -30, 12))); adds(s, 'd1', orchid((-2.7, -2.7, -2.0), 1.0, rot(-14, 34, -16), ORANF, PLUMF))
for i in range(9): # nine more drops, on their way
    a = math.radians(-116 + 29 * i); d = Vector((math.sin(a), math.cos(a), 0)); nm = f'f{i + 1}'; c = d * (4.5 + .3 * (i % 2)) + Vector((0, .5, .3)); r = .5 + .1 * (i % 3); s.seg(nm, tuple(c)); s.add(nm, lathe([(.02, 2.6 * r), (.34 * r, 1.4 * r), (.8 * r, .4 * r), (.9 * r, -.3 * r), (.5 * r, -.9 * r), (.02, -1.05 * r)], W, 8, tuple(c), None, 60), 'g')
for i in range(8): a = i / 8 * math.tau; c = Vector((math.cos(a) * 4.0, 1.7 * math.sin(i * 2.1), math.sin(a) * 4.0)); adds(s, 'd2', leaf([tuple(c - Vector((.4, 0, 0))), tuple(c + Vector((0, .2, 0))), tuple(c + Vector((.4, 0, .2)))], .3, (PINKF, LIME, ORANF, PLUMF)[i % 4], OVAL, 3, .2, rib=0))

# ---- the Hundred-Year Nap: a cocoa pod. He was about to eat it when he sat down for a moment
f = Asset('SoulCocoaPod'); PD = lathe([(.02, 3.1), (.7, 2.75), (1.5, 1.9), (2.15, .6), (2.2, -.7), (1.7, -1.9), (.8, -2.8), (.3, -3.3), (.02, -3.5)], W, 30, wob=lambda a, h: 1 + .075 * math.cos(a * 10), hard=60)
def pod_c(p, n, i): g = .5 + .5 * math.cos(math.atan2(p[2], p[0]) * 10); c = mix(mix(rgb('#b01c34'), rgb('#ff8a3c'), smooth(-2.6, 2.4, p[1] + .5 * math.sin(p[0] * 2.3))), rgb('#ffd84a'), .55 * g * smooth(-.8, 2.6, p[1])); return mix(tuple(x * .6 for x in c), c, .6 + .34 * n[1] - .16 * n[2] + .2 * g)
shatter(f, PD.bm, 16, 4, pod_c, '#ffe6a0', .98); f.seg('core', (0, 0, 0)); [f.add('core', ball((math.cos(i * 2.4) * .62, -1.5 + i * .42, math.sin(i * 2.4) * .62), (.62, .5, .62), W, sub=1, hard=20), 'g') for i in range(8)]; f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
f.add('d1', tube([(-5.0, 4.3, .9), (-2.4, 4.7, .5), (0, 4.4, .5), (2.6, 4.8, .5), (5.0, 4.4, .9)], [.42, .62, .6, .6, .36], BARKM, 8, 10)); f.add('d1', tube([(0, 4.4, .4), (.1, 3.6, .1), (0, 2.9, 0)], [.36, .22, .3], BARKC, 6, 3, 1, V3)); f.add('d1', tube([(3.4, 4.7, .6), (4.2, 5.8, .6), (4.4, 6.9, .8)], [.34, .24, .1], BARKM, 6, 4))
FURB = mossy('#5a4238', '#c8a888', ('#2c7a34', '#a8dc50'), .7, .9); f.add('d1', blob([ball((0, 5.2, .3), (2.5, 1.35, 1.5), FURB), tube([(0, 5.5, .6), (0, 6.2, 1.2), (0, 6.7, 2.4)], [1.7, 1.5, 1.2], FURB, 10, 5, 1, V3)], .24, 420, 3))
for x in (-1.5, 0, 1.5): f.add('d1', tube([(x, 5.2, -.7), (x * 1.24, 4.4, -2.4), (x * 1.32, 2.4, -3.2), (x * 1.2, .5, -2.9), (x * 1.0, -.9, -2.1)], [.56, .54, .46, .34, .04], _t('#b8987c', '#fff4dc'), 7, 9, 1, (1, 0, 0)))
adds(f, 'd1', orchid((-3.3, 5.0, -.5), 1.5, rot(-10, 16, 10))); adds(f, 'd1', bromeliad((3.6, 4.9, .3), 1.5, LIME, PINKF, 8, 2, 3)); [adds(f, 'd1', leaf([(x, y, .4), (x + dx * .6, y - .5, 0), (x + dx, y - 1.7, -.2)], .5, k, OVAL, 4, .2, (dx, .4, -.6))) for x, y, dx, k in ((-4.4, 4.2, -.9, DEEP), (-2.3, 4.3, -.5, LIME), (4.6, 4.2, .9, DEEP), (2.4, 4.3, .6, TEALL))]
for i in range(9): # nine leaves stand up behind it
    a = math.radians(-128 + 32 * i + (180 if False else 0)); d = Vector((math.sin(a), -math.cos(a), 0)); nm = f'f{i + 1}'; c = d * 3.2 + Vector((0, -.4, .5)); L, w = 1.8 + .35 * (i % 3), .62; x = Vector((d.y, -d.x, 0)); f.seg(nm, tuple(c)); f.add(nm, plate([(0, 0), (w * .8, L * .3), (w, L * .55), (w * .6, L * .82), (0, L * 1.1), (-w * .6, L * .82), (-w, L * .55), (-w * .8, L * .3)], .3, W, Matrix((x, d, Vector((0, 0, 1)))).transposed(), tuple(c), .45), 'g')
for i in range(7): a = i / 7 * math.tau; f.add('d2', ball((math.cos(a) * 3.9, 1.5 * math.sin(i * 1.9) - 1.2, math.sin(a) * 3.9), (.3, .4, .3), _t('#4a2414', '#b8703c'), rot(40 * i, 0, 20 * i), 1))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7.5, 5, 0)); f.to_scene((-6, 5, 0)); render(ROOT / 'assets/preview/souls_canopy.png', (0, 8, -42), (0, 5.4, 0), lens=48, size=(1300, 820), ground=False)
for o in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
render(ROOT / 'assets/preview/souls_canopy_back.png', (6, 9, 42), (0, 5.4, 0), lens=48, size=(1300, 820), ground=False)
