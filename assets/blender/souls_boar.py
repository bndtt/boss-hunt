"""The Wild Boar's own soul: a giant acorn held between his tusks.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_boar.py"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
a = Asset('SoulAcorn'); nut = lathe([(.02, -2.7), (.35, -2.3), (1.1, -1.7), (1.65, -.7), (1.8, .3), (1.6, 1.1), (.02, 1.15)], W, 14).bm
shatter(a, nut, 15, 5, lambda p, n, i: mix(mix(rgb('#8a3d14'), rgb('#ffb052'), .5 + .45 * n[1] + .1 * (i % 3)), rgb('#ffe2a0'), .5 * smooth(-1.6, -2.6, p[1])), '#5a2408', .8)
a.seg('core', (0, 0, 0)); a.add('core', lathe([(.02, -2.1), (.8, -1.4), (1.3, -.4), (1.35, .4), (.9, .95), (.02, 1)], W, 9, hard=10), 'g'); a.seg('d1', (0, 0, 0)); a.seg('d2', (0, 0, 0))
cup = lambda p, n: mix(rgb('#3a2a1c'), rgb('#9a7a4a'), .45 + .4 * n[1] + .2 * math.sin(p[1] * 9) * math.sin(math.atan2(p[2], p[0]) * 9))
a.add('d1', lathe([(1.75, .95), (2.15, 1.15), (2.0, 1.75), (1.3, 2.35), (.4, 2.6), (.02, 2.6)], cup, 14, hard=25)); a.add('d1', tube([(0, 2.5, 0), (.1, 3.1, 0), (.5, 3.7, .1)], [.28, .22, .2], cup, 7, 6))
for q in (1, -1): sh = tube([(1.7, -2.5, -.3), (3.0, -1.9, -.6), (3.5, -.2, -.6), (2.9, 1.7, -.4)], [.42, .44, .32, .01], lambda p, n: mix(rgb('#c9a878'), rgb('#fffbe8'), smooth(-2.4, .6, p[1])), 9, 13, up=(0, 0, 1)); a.add('d1', sh if q > 0 else mirror(sh)); r_ = ring(.5, .13, gold, (2.75, -2.05, -.55), rot(0, 0, 62), 14, 5); a.add('d1', r_ if q > 0 else mirror(r_))
for i in range(6): t = i / 6 * math.tau; c, s_ = math.cos(t), math.sin(t); a.add('d2', plate([(-.05, -.6), (.3, -.35), (.22, -.05), (.42, .2), (.15, .35), (0, .75), (-.15, .35), (-.42, .2), (-.22, -.05), (-.3, -.35)], .1, two('#a8401c', '#ffb04a'), rot(20 * (i % 3), -math.degrees(t), 15), (c * 3.4, .5 * math.sin(i * 2.2), s_ * 3.4)))
a.bake().export(); a.to_scene((0, 4.4, 0)); render(ROOT / 'assets/preview/soul_boar.png', (4, 7, -24), (0, 4.4, 0), lens=48, size=(800, 700), ground=False)
