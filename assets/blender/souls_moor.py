"""The souls of Thistledown Moor. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_moor.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from moor_kit import *
from moor_kit import _t
from circus_kit import resize
from mathutils import kdtree
def shell(sh):
    """A knitted skin closed at both ends, ready to break, and its colours by place."""
    kl, fl = sh.bm.verts.layers.float['k'], sh.bm.faces.layers.int['c']; K = kdtree.KDTree(len(sh.bm.faces) * 4); T = []
    for f in sh.bm.faces:
        for v in f.verts: K.insert(v.co.lerp(f.calc_center_median(), .2), len(T)); T.append((f[fl], v[kl]))
    K.balance(); bm = bmesh.new(); me = bpy.data.meshes.new('x'); sh.bm.to_mesh(me); bm.from_mesh(me); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) < 2], sides=0); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    def col(p, n, i): c, k = T[K.find(B(p))[1]]; return sh.pal[c](p, n, k)
    return bm, col

# ---- the five creatures: a thistle bud, knitted while nobody was looking
s = Asset('SoulThistle'); bm, col = shell(knit(on_lathe([(1.0, -4.0), (2.5, -3.5), (3.25, -1.9), (3.3, -.2), (2.85, 1.4), (2.3, 2.6)]), 10, 6, lambda i, j: MUST if j == 4 else MOSSL if (i + j) % 2 else MOSS, .5, inside=(0, -.6, 0)))
shatter(s, bm, 16, 7, col, '#e8ffc0', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.6, 0), (1.9, 2.3, 1.9), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0)); q_ = random.Random(4)
s.add('d1', lathe([(1.9, 2.2), (2.5, 3.0), (2.4, 4.2), (1.2, 4.9), (.02, 5.0)], t_(HEATHD), 14, (0, 0, 0), None, 60))
for i in range(26): a = i / 26 * math.tau; u = i % 2; k = q_.uniform(.94, 1.08); P = lambda r, y: (math.sin(a) * r, y, -math.cos(a) * r); s.add('d1', tube([P(1.9, 2.3), P(3.0 - .8 * u, 3.6), P((4.5 if not u else 2.3) * k, (5.2 if not u else 6.6) * k)], [.42, .56, .08], t_(HEATH if u else HEATHL), 5, 4, .75, (math.sin(a), .2, -math.cos(a)), 70))
s.add('d1', ribs(on_lathe([(2.55, 1.9), (2.75, 2.35), (2.45, 2.8)]), 15, 0, 1, [CREAM], .22, rows=1))
for i in range(4): a = math.radians(45 + 90 * i); d = Vector((math.sin(a), 0, -math.cos(a))); s.add('d2', leafm(d * 1.4 + Vector((0, -4.1, 0)), d * 5.4 + Vector((0, -2.9, 0)), 1.15, MOSS, (0, 1, 0), .3, 4, -.9))
for i in range(9): # nine seeds, off with the wind
    a = math.radians(-112 + 28 * i); c = Vector((math.sin(a) * 6.2, .9 + math.cos(a) * 6.0, .2)); nm = f'f{i + 1}'; k = .8 + .14 * (i % 2); s.seg(nm, tuple(c)); m = rot(0, 0, 14 * math.sin(i * 2.1))
    for j in range(5): b = math.radians(-72 + 36 * j); e = m @ Vector((math.sin(b), math.cos(b), 0)); s.add(nm, tube([c, c + e * k * .6, c + e * k], [.03, .07, .13], W, 4, 2, 1, V3), 'g')
    s.add(nm, tube([c, c - m @ Vector((0, k * .75, 0))], [.05, .05], W, 4, 1, 1, V3), 'g'); s.add(nm, octa(c - m @ Vector((0, k * .85, 0)), .13, W, 2.0), 'g')
resize(s, list(s.segs), .8, (0, 0, 0), (0, -.5, 0)) # the brush stood higher than the picture of the opening

# ---- the Loch Mess Monster: wound up again, for the time being
t = Asset('SoulLochMess'); SK, SKD, SKL = ('#0e4c50', '#4cb4a0'), ('#0a3040', '#2c7c84'), ('#2c7c74', '#9ce0c0'); ROWS = {2: [HEATH, CREAM], 3: [CREAM, HEATH], 5: [MUST, SK]}
bm, col = shell(knit(on_lathe([(1.2, -3.3), (2.7, -2.6), (3.35, -.9), (3.35, .7), (2.75, 2.2), (1.3, 3.1)]), 11, 7, lambda i, j: ROWS[j][i % 2] if j in ROWS else SK if j % 2 else SKL, .48, inside=(0, 0, 0)))
shatter(t, bm, 17, 5, col, '#fff0c0', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), 1.9, W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
NK = Limb([(0, -2.2, 3.4), (0, 1.8, 4.7), (0, 4.8, 3.9), (0, 5.9, 1.6), (0, 5.7, -.6)], [1.5, 1.45, 1.25, 1.05, 1.0], (1, 0, 0)); t.add('d1', knit(on_limb(NK, 0, 1), 8, 9, lambda i, j: MUST if j == 6 else CREAM if j == 7 and i % 2 else SK, .22, fine=False))
t.add('d1', blob([ball((0, 5.9, -1.0), (1.35, 1.2, 1.4), t_(SK)), ball((0, 5.35, -2.7), (1.05, .72, 1.5), t_(SK)), ball((0, 5.3, -3.8), (1.0, .66, .7), t_(SK))], .13, 520, 2)); t.add('d1', blob([ball((0, 4.75, -2.5), (.95, .4, 1.3), t_(SKD)), ball((0, 4.7, -3.5), (.85, .36, .7), t_(SKD))], .12, 160, 1))
for q in (1, -1):
    c = Vector((q * 1.02, 6.3, -1.95)); m = rot(0, -q * 42, 0); t.add('d1', ball(tuple(c), (.42, .4, .25), '#f0a820', m, 2)); t.add('d1', ball(tuple(c + m @ Vector((0, 0, -.2))), (.13, .32, .11), INKM, m, 1)); t.add('d1', tube([(q * .5, 6.4, -2.75), (q * 1.1, 6.85, -2.2), (q * 1.5, 6.65, -1.4)], [.16, .3, .1], t_(SKD), 6, 5, .8)); t.add('d1', ball((q * .4, 5.75, -4.3), .14, INKM, None, 1)); t.add('d1', tube([(q * .6, 6.9, -.9), (q * .85, 7.6, -.9), (q * 1.15, 8.0, -.9)], [.24, .18, .16], t_(SK), 6, 3, 1, V3)); t.add('d1', pom((q * 1.25, 8.3, -.9), .5, (MUST, CREAM), 5, 2, .12))
    for j in range(4): t.add('d1', lathe([(.17, .1), (.15, -.08), (.02, -.5)], t_(CREAM), 5, (q * (.36 + .2 * min(j, 2)), 4.98, -4.2 + .5 * j), None, 50))
for i in range(9): # nine needles behind it, with a light at the end
    a = math.radians(-100 + 25 * i); d = Vector((math.sin(a), math.cos(a), 0)); r0, r1 = (6.2, 9.0) if i == 4 else (3.4, 7.2 if i % 2 else 6.5); c = d * r1 + Vector((0, 0, 1.6)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); t.add(nm, tube([d * r0 + Vector((0, 0, 1.6)), c], [.12, .16], t_(SILVER), 6, 1, 1, V3)); t.add(nm, ball(tuple(c), .52, W, None, 2), 'g')
for i, (r_, y, c_) in enumerate(((3.1, -3.3, LOCHL), (3.9, -3.7, LOCH), (4.7, -3.9, LOCHD))): t.add('d2', tube([(math.sin(a) * r_ * (1 + .05 * math.sin(a * 5 + i)), y + .22 * math.sin(a * 6 + i * 2), -math.cos(a) * r_ * (1 + .05 * math.sin(a * 5 + i))) for a in [j / 30 * math.tau for j in range(31)]], [.42 - .05 * i] * 5, t_(c_), 5, 30, 1, (0, 1, 0), 80))
for q in (1, -1): P0 = Vector((q * 3.9, -3.7, -1.4)); t.add('d2', tube([P0 + Vector((-q * 1.2, 0, -.5)), P0 + Vector((0, 1.0, -.6)), P0 + Vector((q * 1.0, 1.35, -.2)), P0 + Vector((q * 1.6, .7, .1)), P0 + Vector((q * 1.2, .35, .1)), P0 + Vector((q * .9, .65, 0))], [.3, .4, .38, .3, .24, .14], t_(LOCHL), 5, 12, 1, V3, 80))
resize(t, [sg for sg in t.segs if sg != 'd1'], .84, (0, 0, 0), (0, -.5, 0))
for L in t.segs['d1']['mats'].values():
    for sh in L:
        for v in sh.bm.verts: v.co = B(Vector(R(v.co)) * .84 + Vector((0, -.5, 0)))
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_moor.png', (0, 8, -46), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
fresh(); s.to_scene((8, 5, 0)); t.to_scene((-8, 5, 0)); render(ROOT / 'assets/preview/souls_moor_back.png', (4, 14, 44), (0, 5, 0), lens=46, size=(1300, 760), ground=False)
