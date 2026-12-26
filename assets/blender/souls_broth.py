"""The souls of Simmerwater. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_broth.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from broth_kit import *
from broth_kit import _t
def dense(bm, cuts=1): bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

# ---- the five creatures: a bun, still too hot to eat
s = Asset('SoulBao'); PL = 10
def wob(a, y): k = smooth(.2, 2.4, y); return 1 + .1 * k * math.cos((a + 1.3 * k) * PL)
BU = lathe([(.02, -2.1), (1.9, -2.05), (2.85, -1.2), (3.1, 0), (2.75, 1.05), (2.0, 1.85), (1.1, 2.5), (.72, 3.0), (.8, 3.5), (.02, 3.8)], W, 30, hard=70, wob=wob)
def bun_c(p, n, i): k = smooth(.2, 2.4, p[1]); c = mix(rgb('#e8b888'), rgb('#fffaee'), .56 + .34 * n[1] - .14 * n[2]); c = mix(c, rgb('#c88454'), .8 * k * (.5 - .5 * math.cos((math.atan2(p[2], p[0]) + 1.3 * k) * PL))); return mix(c, rgb('#e8443c'), smooth(.62, .5, math.hypot(p[0], p[1] + .1)) * (p[2] < 0))
shatter(s, dense(BU.bm), 16, 11, bun_c, '#ffe2b0', .98); s.seg('core', (0, 0, 0)); [s.add('core', ball((math.cos(i * 2.4) * .8, -.6 + i * .3, math.sin(i * 2.4) * .8), .8, W, sub=1, hard=20), 'g') for i in range(6)]; s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [lathe([(4.4, -3.8), (4.6, -3.6), (4.6, -1.7), (4.1, -1.5), (4.1, -2.1), (.02, -2.2)], BAMB, 22, hard=30)] + [ring(4.62, .24, BAMB2, (0, y, 0), None, 22, 5) for y in (-3.5, -1.8)] + [box((math.sin(a) * 4.66, -2.65, -math.cos(a) * 4.66), (.5, 1.5, .2), BAMB2, rot(0, -math.degrees(a), 0)) for a in [i / 12 * math.tau for i in range(12)]] + [box((x, -2.05, 0), (.5, .16, 2 * math.sqrt(16 - x * x) * .97), BAMB2) for x in (-3, -2, -1, 0, 1, 2, 3)])
adds(s, 'd1', chopstick((6.4, .2, -3.4), (-3.6, -2.7, -5.6), .26, LACR, GOLDM, 6) + chopstick((6.0, .6, -4.2), (-4.2, -2.8, -4.9), .26, LACR, GOLDM, 6))
for i in range(9): # nine curls of steam
    a = math.radians(-112 + 28 * i); d = Vector((math.sin(a), math.cos(a), 0)); x = Vector((d.y, -d.x, 0)); c = d * 3.6 + Vector((0, .4, .6)); L = 2.5 + .5 * (i % 2); nm = f'f{i + 1}'; q = 1 if i % 2 else -1; s.seg(nm, tuple(c)); s.add(nm, tube([tuple(c), tuple(c + d * L * .3 + x * .5 * q), tuple(c + d * L * .64 - x * .46 * q), tuple(c + d * L + x * .25 * q)], [.1, .44, .36, .04], W, 6, 9, .6, V3), 'g')
for i in range(7): a = i / 7 * math.tau; c = (math.cos(a) * 5.4, 1.7 * math.sin(i * 2.1) + .6, math.sin(a) * 5.4); adds(s, 'd2', onion(c, .42, rot(40 * i, 0, 30 * i), 8) if i % 3 else naruto(c, .62, .2, rot(-70, 40 * i, 0), 10, 1.3))

# ---- Noodle-Doodle-Doo: an egg, boiled in tea until the cracks drew a map on it. In a nest of noodles
f = Asset('SoulTeaEgg'); EG = lathe([(.02, 4.1), (.8, 3.85), (1.6, 3.1), (2.3, 1.9), (2.75, .4), (2.75, -.9), (2.2, -2.1), (1.2, -2.85), (.02, -3.05)], W, 20, hard=70)
def egg_c(p, n, i):
    q = Vector((p[0] * .62 + 3.1, p[1] * .5, p[2] * .62)); d = noise.voronoi(q)[0]; k = smooth(.16, .03, d[1] - d[0]); c = mix(rgb('#d08a50'), rgb('#ffe6bc'), .54 + .32 * n[1] - .16 * n[2]); return mix(c, rgb('#6c2814'), .85 * k)
shatter(f, dense(EG.bm, 2), 17, 8, egg_c, '#ffd48c', .98); f.seg('core', (0, 0, 0)); f.add('core', ball((0, .1, 0), (1.75, 1.8, 1.75), W, sub=2, hard=20), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
for i in range(13): a = i * 1.3; f.add('d1', ring(3.5 + .34 * math.sin(i * 2.2), .3, (NOOD, NOOD2)[i % 2], (.5 * math.cos(a), -3.9 + .17 * i, .5 * math.sin(a)), rot(9 * math.sin(i * 1.7), 0, 9 * math.cos(i * 2.3)), 20, 4))
for i in range(6): a = i / 6 * math.tau + .3; d = Vector((math.cos(a), 0, math.sin(a))); f.add('d1', noodle([tuple(d * 3.4 + Vector((0, -2.2, 0))), tuple(d * 4.6 + Vector((0, -2.6, 0))), tuple(d * 5.0 + Vector((0, -4.0, 0))), tuple(d * 4.7 + Vector((0, -5.4, 0)))], .27, NOOD, 4, 8))
adds(f, 'd1', naruto((-3.6, -1.7, -2.3), 1.35, .4, rot(-64, 34, 0), 14)); adds(f, 'd1', egghalf((3.7, -2.0, -2.0), 1.15, rot(-46, -36, 0), 12)); adds(f, 'd1', chilli((1.0, -2.4, -3.9), 2.7, .46, (-1, .1, -.12), .25, CHILLI, 7, 6))
for i in range(9): # nine tail feathers stand up behind it
    a = math.radians(-104 + 26 * i); d = Vector((math.sin(a), math.cos(a), 0)); x = Vector((d.y, -d.x, 0)); c = d * 3.0 + Vector((0, .5, .9)); L, w = 3.0 + .7 * (1 - abs(i - 4) / 4), .52; nm = f'f{i + 1}'; q = 1 if i > 4 else -1; f.seg(nm, tuple(c)); f.add(nm, tube([tuple(c), tuple(c + d * L * .4), tuple(c + d * L * .8 + x * .3 * q), tuple(c + d * L * .96 + x * 1.1 * q)], [.14, .5, .52, .05], W, 6, 8, .4, V3), 'g')
for i in range(8): a = i / 8 * math.tau; c = (math.cos(a) * 4.8, 1.5 * math.sin(i * 1.9), math.sin(a) * 4.8); f.add('d2', lathe([(.01, .62), (.2, .24), (.27, -.05), (.17, -.24), (.01, -.3)], BROTHC, 6, c, None, 60)) if i % 2 else adds(f, 'd2', onion(c, .36, rot(50 * i, 0, 20 * i), 8))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7.5, 5.4, 0)); f.to_scene((-6, 5.6, 0)); render(ROOT / 'assets/preview/souls_broth.png', (0, 8, -42), (0, 5.4, 0), lens=48, size=(1300, 820), ground=False)
for o in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
render(ROOT / 'assets/preview/souls_broth_back.png', (6, 9, 42), (0, 5.4, 0), lens=48, size=(1300, 820), ground=False)
