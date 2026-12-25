"""The souls of the Underworld. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_underworld.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from underworld_kit import *

# ---- the five creatures: a paper lantern with a bone cage round it
l = Asset('SoulBoneLamp'); H = 2.1; prof = [(.9, -H), (1.6, -1.5), (1.95, -.5), (1.95, .5), (1.6, 1.5), (.9, H)]
paper = lambda p, n, i: mix(mix(rgb('#5a1a5c'), rgb('#ff5a6a'), .5 + .3 * n[1] - .2 * n[2] + .07 * (i % 3)), rgb('#ffc890'), .5 * smooth(1.6, 0, abs(p[1])))
body = lathe(prof, W, 14).bm; bmesh.ops.subdivide_edges(body, edges=body.edges[:], cuts=1, use_grid_fill=True); shatter(l, body, 16, 5, paper, '#ffd9a0', .85)
l.seg('core', (0, 0, 0)); l.add('core', lathe([(.02, -1.7), (1.0, -1.2), (1.3, 0), (1.0, 1.2), (.02, 1.7)], W, 9, hard=12), 'g'); l.seg('d1', (0, 0, 0)); l.seg('d2', (0, 0, 0))
for i in range(6): a = (i + .5) / 6 * math.tau; d = Vector((math.cos(a), 0, math.sin(a))); l.add('d1', tube([d * 1.15 + Vector((0, -2.5, 0)), d * 2.25 + Vector((0, -1.3, 0)), d * 2.5, d * 2.25 + Vector((0, 1.3, 0)), d * 1.15 + Vector((0, 2.5, 0))], [.2, .15, .14, .15, .2], BONE, 6, 12, 1, tuple(d)))
for y in (-2.5, 2.5): l.add('d1', lathe([(1.45, y - .16), (1.5, y), (1.45, y + .16)], IRON, 12)); l.add('d1', ring(1.48, .12, GOLD, (0, y, 0), None, 18, 5))
top, _ = skull(420, W); stamp(l, 'd1', top, (0, 3.4, -.1), None, .95); l.add('d1', lathe([(.3, -2.6), (.42, -2.9), (.3, -3.1), (.5, -4.2), (.02, -4.15)], RED, 9, hard=20))
for i in range(6): a = i / 6 * math.tau; stamp(l, 'd2', [(s_, 'g') for s_, m in flame((0, -.5, 0), 1.0, .3, color=W, core=W) if m == 't'], (math.cos(a) * 3.6, .9 * math.sin(i * 2.2), math.sin(a) * 3.6))

# ---- Soul Judge (boss only): his own skull in miniature. Nine ghost fires stand round it and light up one after another
j = Asset('SoulVerdict'); hs, js = skull(1500, None, None, 1.3, False); bone_ = lambda p, n, i: mix(mix(rgb('#7a68a4'), rgb('#fff4e0'), .55 + .42 * n[1] - .2 * n[2] + .04 * (i % 3)), rgb(DARK), smooth(.62, .42, min((((p[0] - q * .84) / .8) ** 2 + ((p[1] - .04) / .7) ** 2 + ((p[2] + 1.5) / 1.1) ** 2) ** .5 for q in (1, -1)) * .55))
sk = hs[0][0].bm.copy(); bmesh.ops.scale(sk, vec=(2, 2, 2), verts=sk.verts); shatter(j, sk, 15, 8, bone_, '#fff0c8', .9)
j.seg('core', (0, 0, 0)); j.add('core', blob([ball((0, .7, .4), (1.55, 1.4, 1.7), W), ball((0, -.5, -.6), (.9, .8, .9), W)], .2, 300, 3), 'g'); j.seg('d1', (0, 0, 0)); j.seg('d2', (0, 0, 0))
for q in (1, -1): j.add('d1', ball((q * .86, .04, -1.36), (.36, .33, .3), W, sub=2), 'g'); j.add('d1', plate([(q * x, y) for x, y in ((0, -.35), (0, .35), (1.5, .65), (2.9, .8), (3.3, .2), (2.8, -.45), (1.4, -.5))], .24, IRON, rot(0, q * 8, q * 6), (q * 1.9, 2.75, .5))); j.add('d1', ball((q * 4.9, 1.9, .2), .28, W, sub=1), 'g')
j.add('d1', lathe([(1.95, 1.75), (2.1, 2.0), (2.0, 2.4)], GOLD, 20, (0, 0, .35))); j.add('d1', lathe([(1.88, 2.1), (1.95, 3.0), (1.5, 3.5), (.02, 3.7)], IRON, 18, (0, 0, .35))); j.add('d1', ball((0, 3.9, .9), (1.3, 1.1, .8), IRON, sub=2)); j.add('d1', plate([(-.8, -.3), (-1, .5), (-.5, .4), (0, 1.4), (.5, .4), (1, .5), (.8, -.3), (0, -.5)], .3, GOLD, None, (0, 2.4, -1.75), .4))
j.add('d1', js[0][0]) if False else stamp(j, 'd1', js, (0, -.1, 0), None, 2.0)
for i in range(9): a = math.radians(-120 + 30 * i); c = Vector((math.sin(a) * 4.1, math.cos(a) * 4.0 - .2, .5)); j.seg(f'f{i + 1}', tuple(c)); stamp(j, f'f{i + 1}', [(s_, 'g') for s_, m in flame((0, -.6, 0), 1.35, .42, color=W, core=W) if m == 't'], c)
for i in range(5): a = i / 5 * math.tau; j.add('d2', box((math.cos(a) * 4.4, 1.2 * math.sin(i * 1.9), math.sin(a) * 4.4), (.9, 1.5, .08), lambda p, n: mix(rgb('#c9a06a'), rgb('#fff2cc'), .7 + .3 * n[1]), rot(0, 90 - math.degrees(a), 8))); [j.add('d2', box((math.cos(a) * 4.47, 1.2 * math.sin(i * 1.9) + y, math.sin(a) * 4.47), (.5, .13, .08), RED, rot(0, 90 - math.degrees(a), 8))) for y in (.4, 0, -.4)]
for a in (l, j): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
l.to_scene((6, 5, 0)); j.to_scene((-5, 5, 0)); render(ROOT / 'assets/preview/souls_underworld.png', (0, 8, -40), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
