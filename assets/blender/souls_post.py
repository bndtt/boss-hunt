"""The souls of The Night Post. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_post.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from post_kit import *
from post_kit import _t, _open
def dense(bm, cuts=1): bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=cuts, use_grid_fill=True); bmesh.ops.triangulate(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm

# ---- the five creatures: a letter nobody has opened yet, and it is not a bill. Nine drops of light along its rim
s = Asset('SoulLetter'); LM_ = rot(-7, 0, -5); LC = Vector((0, 1.0, 0)); LW, LH, LD = 9.2, 6.6, 2.3; PL = P_(LC, LM_)
D = box(tuple(LC), (LW, LH, LD), W, LM_, .5, 1.0, 50)
def letter_c(p, n, i): return mix(rgb('#cfae7c'), rgb('#fff0ce'), .55 + .34 * n[1] - .2 * n[2])
shatter(s, dense(D.bm, 2), 15, 9, letter_c, '#ffd8a0', .98); s.seg('core', (0, 1, 0)); [s.add('core', ball(tuple(PL(math.cos(i * 2.4) * 1.9, -.9 + i * .36, 0)), .72, W, sub=1, hard=20), 'g') for i in range(6)]; s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0)); zf = -LD / 2 - .27
s.add('d1', plate([(-LW * .4, LH * .4), (0, -LH * .1), (LW * .4, LH * .4)], .16, PAPER2, LM_, tuple(PL(0, 0, zf)), 0, 20)); adds(s, 'd1', [mark([(q * LW * .4, -LH * .36), (q * LW * .37, -LH * .39), (q * LW * .02, -LH * .08), (q * LW * .05, -LH * .05)], tuple(PL(0, 0, zf)), LM_, 1, PAPER3) for q in (1, -1)] + wax(tuple(PL(0, -LH * .08, zf - .06)), 1.3, LM_, 'h', WAX, 18, 2))
adds(s, 'd1', rim(tuple(PL(0, 0, LD / 2 + .27)), LW, LH, LM_ @ rot(0, 180, 0), .6, 9, 6)); adds(s, 'd1', stamp_(tuple(PL(-2.7, 1.3, LD / 2 + .3)), 2.2, 2.7, LM_ @ rot(0, 180, 0), 'house', None, 5, 6) + smudge(tuple(PL(.4, .2, LD / 2 + .29)), 4.4, LM_ @ rot(0, 180, 0), INKL, 1))
for i in range(9): # five below, two on either side
    x, y = ((-3.4, -2.75), (-1.7, -2.75), (0, -2.75), (1.7, -2.75), (3.4, -2.75), (-4.05, -1.0), (4.05, -1.0), (-4.05, .8), (4.05, .8))[i]; c = PL(x, y, zf + .02); nm = f'f{i + 1}'; s.add('d1', lathe([(.5, 0), (.48, .16), (.02, .17)], INKB, 10, tuple(c), LM_ @ rot(-90, 0, 0), 40)); s.seg(nm, tuple(c)); s.add(nm, lathe([(.4, .1), (.38, .3), (.2, .42), (.02, .45)], W, 10, tuple(c), LM_ @ rot(-90, 0, 0), 60), 'g')
# it lies on what was written before it: a bundle, tied up and kept
for i, (y, ry, c, w) in enumerate(((-5.4, 4, PAPER3, 9.2), (-4.75, -5, INKL, 8.8), (-4.1, 7, PAPER, 9.0), (-3.45, -3, PAPER2, 8.6))): s.add('d1', box((0, y, .2), (w, .58, 6.4), c, rot(0, ry, 0), .08))
adds(s, 'd1', twine([(0, -3.05, z) for z in (-3.2, 0, 3.4)] + [(0, -4.4, 3.7), (0, -5.8, 3.4), (0, -5.8, -3.0), (0, -4.4, -3.3), (0, -3.05, -3.2)], .15, 30, STRW, STRR, 5) + twine([(x, -3.05, .2) for x in (-4.4, 0, 4.4)] + [(4.8, -4.4, .2), (4.5, -5.8, .2), (-4.5, -5.8, .2), (-4.8, -4.4, .2), (-4.4, -3.05, .2)], .15, 34, STRW, STRR, 5) + bow((0, -3.9, -3.5), 1.3, None, .14))
for i in range(8): # stamps go round it like moths
    a = i / 8 * math.tau; m = rot(0, -math.degrees(a) + 14, 10 * math.sin(i * 2)); adds(s, 'd2', stamp_((math.sin(a) * 6.6, 1.7 * math.sin(i * 2.1) + .6, -math.cos(a) * 6.6), 1.5, 1.8, m, ('moon', 'fish', 'bird', 'flower', 'peak', 'boat', 'key', 'whale')[i], .1, 4, 5, False, PAPER, True))

for g_ in s.segs.values(): # a little smaller, or the camera of the opening cuts off its foot
    g_['pivot'] = tuple(x * .88 for x in g_['pivot'])
    for ss in g_['mats'].values():
        for sh in ss:
            for v in sh.bm.verts: v.co *= .88
            sh.color = (lambda p, n, c=sh.color: c(tuple(x / .88 for x in p), n))

# ---- Return to Sender: it sleeps in the lantern it has carried all this time, and nine windows are lit
f = Asset('SoulSender'); EG = ball((0, .4, 0), (2.75, 3.3, 2.75), W, None, 3)
def night_c(p, n, i): c = mix(rgb('#101648'), rgb('#4a66d4'), .46 + .36 * n[1] - .18 * n[2]); return mix(c, rgb('#e8c890'), .9 * smooth(2.3, 2.9, p[1]) + .9 * smooth(-1.7, -2.3, p[1]))
shatter(f, EG.bm, 16, 27, night_c, '#ffcf80', .98); f.seg('core', (0, .4, 0)); f.add('core', ball((0, .4, 0), (1.6, 2.0, 1.6), W, sub=2, hard=20), 'g'); f.seg('d1', (0, 0, 0)); f.seg('d2', (0, 0, 0))
adds(f, 'd1', [lathe([(.02, -5.6), (3.0, -5.6), (3.7, -5.2), (3.7, -4.6), (3.3, -4.3), (3.3, -3.6), (3.6, -3.4), (3.6, -3.1), (.02, -3.1)], BRASS2, 16, hard=36), ring(3.68, .2, BRASS, (0, -4.9, 0), None, 18, 5), lathe([(3.6, 4.0), (3.8, 4.3), (3.6, 4.6), (2.4, 5.5), (1.0, 6.0), (.5, 6.5), (.02, 6.6)], BRASS2, 16, hard=36), ring(3.66, .2, BRASS, (0, 4.2, 0), None, 18, 5), ring(1.0, .22, BRASS, (0, 7.3, 0), rot(90, 0, 0), 14, 5)] + [pole((math.sin(a) * 3.4, -3.3, math.cos(a) * 3.4), (math.sin(a) * 3.4, 4.2, math.cos(a) * 3.4), .15, BRASS, 5) for a in [i / 6 * math.tau for i in range(6)]])
for i in range(9): # three rows of windows
    r, c_ = divmod(i, 3); a = (c_ - 1) * .62; y = 1.9 - r * 1.35; R0 = 2.75 * math.sqrt(max(0, 1 - ((y - .4) / 3.3) ** 2)); p = Vector((math.sin(a) * R0, y, -math.cos(a) * R0)); N = Vector((p.x / 2.75 ** 2, (y - .4) / 3.3 ** 2, p.z / 2.75 ** 2)).normalized(); m = face(N); P = P_(p + N * .3, m); nm = f'f{i + 1}'; f.add('d1', box(tuple(P(0, 0, 0)), (1.02, 1.12, .2), PAPER2, m)); f.seg(nm, tuple(P(0, 0, 0))); [f.add(nm, box(tuple(P(x, y_, -.13)), (.36, .4, .16), W, m), 'g') for x in (-.23, .23) for y_ in (-.25, .25)]
FW = [(0, 0), (1.0, 2.6), (3.2, 4.6), (5.4, 5.6), (6.0, 4.9), (5.6, 3.2), (5.0, 1.4), (3.6, .3), (1.8, -.4)]; HW = [(0, 0), (2.0, -.3), (3.9, -.4), (4.6, -1.6), (4.1, -3.0), (3.0, -4.0), (2.6, -5.0), (1.9, -4.8), (1.9, -3.6), (.8, -2.0)]
def wing_c(p, n): u = math.hypot(abs(p[0]) - 2.6, p[1] - .8); c = mix(rgb('#141c5c'), rgb('#3c58c8'), smooth(.4, 2.6, u)); return mix(c, rgb('#f4dcac'), smooth(3.2, 5.0, u))
for q in (1, -1):
    M = rot(0, q * 16, 0)
    for O, y, z in ((FW, 1.2, 1.3), (HW, .2, 1.7)):
        o = [(q * x, y_) for x, y_ in O][::q]; f.add('d1', plate(o, .26, wing_c, M, (q * 2.5, y, z), 0, 40)); P = P_((q * 2.5, y, z), M)
        for x, y_ in [O[i] for i in range(3, len(O) - 1)][::2 if O is FW else 2]: a = math.degrees(math.atan2(q * x, y_)); f.add('d1', box(tuple(P(q * x * .93, y_ * .93, -.24)), (1.5, 1.1, .14), PAPER, M @ rot(0, 0, -a))); f.add('d1', _open(lathe([(.24, 0), (.22, .12), (.02, .16)], WAX, 7, tuple(P(q * x * .93, y_ * .93, -.3)), M @ rot(-90, 0, 0), 60)))
    e = P_((q * 2.5, 1.2, 1.3), M); adds(f, 'd1', wax(tuple(e(q * 3.4, 2.7, -.16)), .85, M, 'h', WAX, 14, q)); f.add('d1', ring(1.05, .1, BRASS, tuple(e(q * 3.4, 2.7, -.2)), M @ rot(90, 0, 0), 16, 4))
    for s_ in quill((q * 1.0, 5.2, -1.2), (q * 4.9, 8.2, -2.2), 1.0, (q * -.5, .9, 0), Vector((q * .6, -.8, 0)), PAPER, _t('#24389c', '#6c8cf0'), 11, False): f.add('d1', s_)
for i in range(8): # letters come home
    a = i / 8 * math.tau; m = rot(12 * math.sin(i * 1.7), -math.degrees(a) + 24, 16 * math.sin(i * 2.3)); c = Vector((math.sin(a) * 7.4, 1.6 * math.sin(i * 1.9) - 1.0, -math.cos(a) * 7.4)); f.add('d2', box(tuple(c), (1.9, 1.35, .14), (PAPER, INKL, PAPER2)[i % 3], m)); P = P_(c, m); f.add('d2', plate([(-.88, .62), (0, -.12), (.88, .62)], .07, (PAPER2, INKB, PAPER3)[i % 3], m, tuple(P(0, 0, -.1)))); f.add('d2', _open(lathe([(.24, 0), (.22, .12), (.02, .16)], WAX, 7, tuple(P(0, -.1, -.12)), m @ rot(-90, 0, 0), 60)))
for a in (s, f): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((8.2, 5.8, 0)); f.to_scene((-7.4, 6.0, 0)); render(ROOT / 'assets/preview/souls_post.png', (0, 9, -44), (0, 6.6, 0), lens=44, size=(1300, 820), ground=False)
for o in [o for o in bpy.data.objects if o.type in ('LIGHT', 'CAMERA')]: bpy.data.objects.remove(o)
render(ROOT / 'assets/preview/souls_post_back.png', (6, 10, 44), (0, 6.6, 0), lens=44, size=(1300, 820), ground=False)
