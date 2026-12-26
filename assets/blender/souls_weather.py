"""The souls of the Weather Works. Segment names as in souls.py and souls_world.py (f1..f9 light up with the rarity).
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_weather.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'souls.py').read_text(); exec(compile(_src[:_src.index('# ---- Moon Wolf')], 'souls.py', 'exec'))
from weather_kit import *
from weather_kit import _t
def fine(sh, cuts=1): bmesh.ops.subdivide_edges(sh.bm, edges=sh.bm.edges[:], cuts=cuts, use_grid_fill=True); return sh

# ---- the five creatures: weather, as it leaves the works. In a jar, please open slowly
s = Asset('SoulFairWeather'); JR = [(.02, -3.7), (2.0, -3.7), (2.65, -3.3), (2.9, -2.4), (2.9, 1.0), (2.7, 1.9), (2.1, 2.5), (1.9, 2.8), (.02, 2.8)]
def jar(p, n, i): # a landscape in a preserving jar: sky above, a bank of cloud below
    y = p[1] + .45 * math.sin(math.atan2(p[2], p[0]) * 3) + .25 * math.sin(math.atan2(p[2], p[0]) * 7); sky = mix(rgb('#2c7cd0'), rgb('#9cdcf8'), .5 + .32 * n[1] - .16 * n[2] - .06 * p[1]); return mix(mix(rgb('#8c9cc8'), rgb('#f0f0f6'), .5 + .5 * n[1] - .14 * n[2]), sky, smooth(-1.5, -1.2, y))
shatter(s, fine(lathe(JR, W, 20, (0, 0, 0), None, 40)).bm, 16, 7, jar, '#d8f0ff', .98); s.seg('core', (0, 0, 0)); s.add('core', ball((0, -.4, 0), (1.7, 2.2, 1.7), W, sub=2, hard=10), 'g'); s.seg('d1', (0, 0, 0)); s.seg('d2', (0, 0, 0))
adds(s, 'd1', [lathe([(2.35, 2.95), (2.5, 3.05), (2.5, 3.75), (2.3, 3.95), (.9, 4.15), (.02, 4.2), (.02, 2.95)], COPPER, 22, (0, 0, 0), None, 35), ring(2.5, .17, BRASSW, (0, 3.2, 0), None, 24, 5), ring(2.35, .24, ENRED, (0, 2.8, 0), None, 24, 6)]); adds(s, 'd1', [tube([(q * 2.4, 3.1, 0), (q * 3.5, 3.3, 0), (q * 3.75, 1.9, 0), (q * 3.25, .7, 0)], [.17] * 4, BRASSW, 6, 9) for q in (1, -1)]) # lid, rubber ring, clip
s.add('d1', ring(3.2, .2, COPPER, (0, -3.2, 0), None, 28, 6)); adds(s, 'd1', [ball((math.cos(a) * 3.0, -3.75, math.sin(a) * 3.0), .42, COPPERD, None, 1) for a in (.6, 2.7, 4.7)])
for i in range(9): # nine drops of a good shower
    a = math.radians(-112 + 28 * i); c = Vector((math.sin(a) * 5.9, .7 + math.cos(a) * 5.8, .1)); nm = f'f{i + 1}'; k = .46 + .09 * (i % 2); s.seg(nm, tuple(c)); s.add(nm, lathe([(.02, 1.9 * k), (.3 * k, 1.1 * k), (.8 * k, .3 * k), (.95 * k, -.2 * k), (.65 * k, -.8 * k), (.02, -1.05 * k)], W, 10, tuple(c), None, 60), 'g')
adds(s, 'd2', bow((0, .4, -.6), 4.1, 5.0, 12, 168, .5, None, 22)); [s.add('d2', puffs([(q * 4.5 + x, 1.1 + y, -.6 + z, r) for x, y, z, r in ((0, 0, 0, .8), (.8, -.15, 0, .55), (-.8, -.15, 0, .58), (.2, .5, 0, .55), (0, -.1, .4, .6))], .16, 200, CLOUDW, None, 1)) for q in (1, -1)]

# ---- The Thunderhead: what was left in the barrel
t = Asset('SoulThunderhead'); BR = [(.02, -3.9), (2.1, -3.9), (2.75, -2.6), (3.05, -1.0), (3.05, 1.0), (2.75, 2.6), (2.1, 3.9), (.02, 3.9)]
def storm(p, n, i): v = noise.noise(Vector((p[0] * .55, p[1] * .55, p[2] * .55))); return mix(mix(rgb('#241c4c'), rgb('#6858a8'), .5 + .45 * n[1] - .16 * n[2]), rgb('#c8a8d0'), .75 * smooth(.08, .34, v + .1 * n[1]))
shatter(t, fine(lathe(BR, W, 18, (0, 0, 0), None, 40, lambda a, h: 1 + .045 * math.cos(a * 6 + h))).bm, 17, 5, storm, '#ffe07a', .98); t.seg('core', (0, 0, 0)); t.add('core', ball((0, 0, 0), (1.8, 2.4, 1.8), W, sub=2, hard=10), 'g'); t.seg('d1', (0, 0, 0)); t.seg('d2', (0, 0, 0))
for y, r_ in ((-2.3, 3.12), (2.3, 3.12)): adds(t, 'd1', [lathe([(r_, y - .42), (r_ + .3, y - .42), (r_ + .3, y + .42), (r_, y + .42)], COPPER, 26, (0, 0, 0), None, 30)] + [ball((math.cos(a) * (r_ + .32), y, math.sin(a) * (r_ + .32)), .17, BRASSW, None, 1) for a in [(j + .5) / 10 * math.tau for j in range(10)]])
HMR = [(-5.6, 4.7, -.9), (-3.4, 4.95, -1.3), (0, 4.8, -1.6), (3.4, 4.95, -1.3), (5.6, 4.7, -.9)]; SKN = _t('#1c183c', '#5c4e96', .42) # its hammer lies over it, and still watches
t.add('d1', blob([tube(HMR, [.8, .95, 1.15, .95, .8], SKN, 12, 14, .7, (0, 1, 0)), ball((0, 4.9, .2), (2.3, .95, 1.9), SKN), ball((5.7, 4.7, -.9), (.85, .85, 1.0), SKN), ball((-5.7, 4.7, -.9), (.85, .85, 1.0), SKN)], .19, 760, 2))
for q in (1, -1): c = Vector((q * 5.75, 4.72, -1.75)); m = rot(0, -q * 24, 0); t.add('d1', ring(.62, .17, SKN, tuple(c), m @ rot(90, 0, 0), 14, 5)); t.add('d1', ball(tuple(c), (.58, .58, .3), '#f0a820', m, 2)); t.add('d1', ball(tuple(c + m @ Vector((-q * .1, 0, -.24))), (.15, .44, .14), INKW, m, 1)); t.add('d1', tube([tuple(c + m @ Vector(v)) for v in ((-q * .75, .2, -.2), (0, .55, -.35), (q * .75, .72, 0))], [.14, .32, .12], SKN, 6, 5, .8))
t.add('d1', puffs([(x, 5.6 + .5 * math.cos(x * .5), .1 + .25 * math.sin(x * 2), .85 - .05 * abs(x)) for x in (-3.9, -2.7, -1.4, 0, 1.4, 2.7, 3.9)] + [(-.8, 6.5, .3, .95), (.9, 6.7, .4, 1.05), (.1, 7.6, .7, .8)], .19, 620, lambda p, n: mix(mix(rgb('#5c4c8c'), rgb('#b89cc4'), .5 + .5 * n[1]), rgb('#ffdcb8'), smooth(.1, .7, n[1] * .75 + n[0] * .3 - n[2] * .38)), None, 1))
for i in range(9): # nine flashes below it
    a = math.radians(-76 + 19 * i); c = Vector((math.sin(a) * 6.6, -.4 - math.cos(a) * 5.4, .1)); nm = f'f{i + 1}'; t.seg(nm, tuple(c)); d = Vector((math.sin(a), -math.cos(a) * .95, 0)).normalized(); L = 1.35 + .35 * (i % 2); t.add(nm, bolt(tuple(c - d * L), tuple(c + d * L), 1.0, W, 2, (1, .3 * math.sin(a), 0), .34), 'g')
adds(t, 'd2', [drop((math.cos(a) * 4.5, -1.2 - 1.1 * math.sin(i * 2.3), math.sin(a) * 4.5), .24) for i, a in enumerate([j / 9 * math.tau for j in range(9)])])
resize(t, list(t.segs), .88, (0, 0, 0), (0, -.35, 0)) # with its cloud it stood higher than the picture of the opening
for a in (s, t): a.bake(); print(a.name, a.tris()); 'look' in sys.argv or a.export()
s.to_scene((7, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_weather.png', (0, 8, -46), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
fresh(); s.to_scene((7, 5, 0)); t.to_scene((-7, 5, 0)); render(ROOT / 'assets/preview/souls_weather_back.png', (4, 14, 44), (0, 5, 0), lens=48, size=(1300, 760), ground=False)
