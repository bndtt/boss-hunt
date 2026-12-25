"""The Celestial region's two strongest and its boss.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_celestial2.py [-- look back StarWhale]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import stamp, finish
from cosmos_kit import *
out = {}
def both2(a, sg, sh, mt='m'): a.add(sg, sh, mt); a.add(sg, mirror(sh), mt)

# ------------------------------------------------------------------ Eclipse Keeper: he looks after the sun and the moon, and stands between them when it is time
e = Asset('EclipseKeeper').seg('body', (0, 7.0, 0)).seg('hem', (0, 4.6, 0), 'body').seg('head', (0, 12.4, -.2), 'body').seg('corona', (0, 14.4, 0), 'head').seg2('up', (2.0, 11.2, .2), 'body').seg2('sleeve', (5.4, 11.6, -.3), 'upR').seg('sun', (7.0, 14.6, -.8), 'upR').seg('moonE', (-7.0, 14.6, -.8), 'upL').seg2('sash', (1.6, 11.0, 1.6), 'body').seg('orbit', (0, 6.4, 0)).seg('rock', (0, 1.6, 0))
e.segs['sleeveL']['parent'] = 'upL'
night = sky(1.6, 9); cloth = lambda p, n: mix(rgb('#1b1446'), rgb('#6a54c8'), .44 + .46 * n[1] - .14 * n[2]); hand = lambda p, n: mix(rgb('#0a0820'), rgb('#4a3f90'), .42 + .5 * n[1])
RB = [(2.9, 3.4), (2.75, 5.0), (2.3, 7.0), (1.95, 8.8), (2.35, 10.6), (1.7, 11.9), (.8, 12.6)]
e.add('body', lathe([(.4, 3.6)] + RB, night, 30, m=Matrix.Diagonal((1, 1, .86)), hard=60, wob=lambda a, h: 1 + .06 * math.sin(a * 9) * smooth(9, 4, h)))
# the lower robe comes apart into strips, and the strips into stardust
for i in range(12):
    a = i / 12 * math.tau; d = Vector((math.cos(a), 0, math.sin(a) * .86)); L = (3.6, 2.4, 3.0)[i % 3]; e.add('hem', tube([d * 2.45 + Vector((0, 4.8, 0)), d * 2.8 + Vector((0, 4.4 - L * .45, .3)), d * 2.2 + Vector((0, 4.4 - L, 1.0))], [.8, .66, .03], night, 7, 6, .4, tuple(d))); i % 2 == 0 and e.add('hem', star4(tuple(d * 2.3 + Vector((0, 3.9 - L, 1.1))), .4, (SUN, ICE, ROSE)[i // 2 % 3], None, 4, .3, .4), 'g')
# a wide collar, a belt with the phases of the moon, and a stole down the front
e.add('body', lathe([(1.5, 12.5), (2.6, 12.0), (3.6, 11.1), (3.75, 10.75), (3.3, 10.95), (1.6, 11.6)], cloth, 26, m=Matrix.Diagonal((1, 1, .8)))); e.add('body', tube([(math.cos(a) * 3.74, 10.78, math.sin(a) * 3.0) for a in [i / 24 * math.tau for i in range(25)]], [.16] * 25, GOLD, 5, 48))
e.add('body', ring(2.05, .3, GOLD, (0, 8.6, 0), Matrix.Diagonal((1, 1, .86)), 24, 5, squash=1.6)); e.add('body', strip([(0, 8.7, -1.85), (0, 6.4, -2.25), (0, 3.4, -2.75)], [1.5, 1.7, 2.0], .22, cloth)); e.add('body', strip([(0, 3.7, -2.72), (0, 3.1, -2.85)], [2.1, 2.15], .32, GOLD, n=2))
e.add('body', ball((0, 7.6, -2.2), .5, SUN, sub=2), 'g'); e.add('body', crescent((0, 6.2, -2.5), .55, .3, ICE, rot(0, 0, 90)), 'g'); e.add('body', ring(.42, .1, ICE, (0, 4.8, -2.75), rot(84, 0, 0), 16, 4), 'g')
# two arms held out like a pair of scales, the sleeves hanging from them
e.add2('up', tube([(1.8, 11.3, .1), (3.8, 10.8, .1), (5.6, 11.8, -.3), (6.6, 12.7, -.6)], [1.1, 1.0, .8, .5], night, 10, 10)); e.add2('up', ring(.62, .17, GOLD, (6.45, 12.55, -.55), rot(0, 0, -44), 14, 5)); e.add2('up', ball((6.95, 13.0, -.7), (.75, .45, .65), hand, rot(0, 0, 20), 2)); [e.add2('up', tube([(6.95 + d * .5, 13.1, -.9), (7.0 + d * .95, 13.8, -1.0)], [.17, .06], hand, 5, 2)) for d in (-1, -.35, .35, 1)]
e.add2('sleeve', strip([(4.0, 11.0, .1), (5.0, 9.4, .5), (5.6, 7.2, .9), (6.6, 5.6, 1.5)], [2.6, 3.2, 2.8, .3], .5, night, (1, .25, 0), 12)); e.add2('sleeve', strip([(4.0, 10.9, -.22), (5.0, 9.4, .18), (5.6, 7.2, .58), (6.5, 5.8, 1.2)], [2.1, 2.7, 2.3, .2], .3, lambda p, n: mix(rgb(ROSE), rgb('#ffd08a'), smooth(6, 11, p[1])), (1, .25, 0), 12))
SC_, MC_ = Vector((7.0, 15.4, -.9)), (-7.0, 15.3, -.9)
e.add('sun', ball(tuple(SC_), 1.05, SUN, sub=2), 'g'); [e.add('sun', spike(SC_ + Vector((math.cos(a), math.sin(a), 0)) * 1.2, SC_ + Vector((math.cos(a), math.sin(a), 0)) * (2.2 if i % 2 else 1.8), .3, HOT, (0, 0, 0), .6, 5, 2, (0, 0, 1)), 'g') for i, a in enumerate([k_ / 10 * math.tau for k_ in range(10)])]
e.add('moonE', crescent(MC_, 1.75, .8, '#e8f2ff', rot(0, 0, 40)), 'g')
for i in range(9): a = i / 9 * math.tau; r = 3.6 + .9 * (i % 2); e.add('rock', rock((math.cos(a) * r, 1.3 + .9 * math.sin(i * 2.2), math.sin(a) * r), (1.3 + .5 * (i % 3), 1.0 + .4 * (i % 2), 1.2), VOID, 30 + i, 12)); i % 3 == 0 and e.add('rock', ball((math.cos(a) * r, 1.45 + .9 * math.sin(i * 2.2), math.sin(a) * r - .5), .32, HOT, sub=1), 'g')
# the head is the eclipse itself
e.add('head', ball((0, 14.4, -.2), 1.9, lambda p, n: mix(rgb('#05040f'), rgb('#2a2050'), .3 + .4 * n[1]), sub=3)); e.add('head', ring(1.98, .16, '#fff2c0', (0, 14.4, 0), rot(90, 0, 0), 36, 5), 'g')
for q in (1, -1): e.add('head', tube([(q * .32, 14.3, -2.02), (q * .8, 14.12, -1.95), (q * 1.25, 14.4, -1.72)], [.04, .13, .04], SUN, 5, 7), 'g')
e.add('head', ball((0, 15.15, -1.95), .2, ROSE, sub=1), 'g')
rnd = random.Random(3)
for i in range(18):
    a = i / 18 * math.tau; L = (3.3, 1.5, 2.2, 1.3, 2.8, 1.6)[i % 6]; d = Vector((math.cos(a), math.sin(a), 0)); t_ = Vector((-d.y, d.x, 0)); e.add('corona', tube([d * 2.05 + Vector((0, 14.4, .2)), d * (2.05 + L * .5) + t_ * .28 + Vector((0, 14.4, .25)), d * (2.05 + L) - t_ * .15 + Vector((0, 14.4, .3))], [.42, .3, .01], lambda p, n: mix(rgb('#ffe9a0'), rgb(HOT), smooth(2.2, 4.6, math.hypot(p[0], p[1] - 14.4))), 5, 5, .4, (0, 0, 1)), 'g')
e.add2('sash', strip([(1.5, 11.2, 1.6), (3.2, 12.6, 3.2), (5.2, 10.6, 4.4), (4.6, 7.4, 5.0), (6.6, 4.6, 5.6)], [.7, 1.4, 1.7, 1.5, .1], .22, lambda p, n: mix(rgb(ROSE), rgb('#ffd08a'), smooth(5, 12.5, p[1])), (.8, .2, -.6), 16))
for i, (r, c, b) in enumerate(((.72, 0, ['#2a8a8a', '#7ff0d8', '#2f9a9a', '#c8fff0']), (.9, 2.1, ['#b83a5e', '#ff9a62', '#ffd9a0', '#ff7a6a']), (.6, 4.2, ['#5a3fb0', '#b79cf6', '#e8dcff']))): p = Vector((math.cos(c) * 7.4, 6.4 + 1.4 * math.sin(c * 2), math.sin(c) * 7.4)); e.add('orbit', planet(p, r, b, sub=2)); i == 1 and e.add('orbit', saturn(p, 1.2, 1.75, rot(20, 0, 16), seg=20, thick=.08))
out['EclipseKeeper'] = e

# ------------------------------------------------------------------ Nova Samurai: there is nobody behind the mask, only the place where a star fell in
s = Asset('NovaSamurai').seg('hips', (0, 8.6, 0)).seg('torso', (0, 9.4, 0), 'hips').seg('head', (0, 15.2, -.2), 'torso').seg('disc', (0, 16.7, -1.35), 'head').seg('horns', (0, 18.2, -.6), 'head').seg('halo', (0, 14.6, 2.6), 'torso').seg2('cape', (1.8, 14.4, 1.7), 'torso').seg2('arm', (3.2, 13.8, 0), 'torso').seg2('fore', (4.4, 10.6, 0), 'arm').seg2('leg', (1.6, 8.4, 0)).seg2('shin', (1.9, 4.6, -.1), 'leg')
s.segs['foreL']['parent'], s.segs['shinL']['parent'] = 'armL', 'legL'
iron = lambda p, n: mix(rgb('#0d0b26'), rgb('#454090'), .42 + .48 * n[1] - .16 * n[2]); lac = lambda p, n: mix(rgb('#8a1240'), rgb('#ff5a84'), .46 + .44 * n[1] - .16 * n[2]); under = lambda p, n: mix(rgb('#1a1436'), rgb('#3d3470'), .5 + .5 * n[1])
def lames(seg, x0, y0, z0, w, n_, h, tilt, col, col2, m=None, flare=.18, side=False):
    """A hanging guard of overlapping plates, the lowest one widest, each with a glowing cord."""
    for i in range(n_):
        k = 1 + flare * i; M_ = (m or Matrix.Identity(3)) @ rot(tilt + 4 * i, 0, 0); c = Vector((x0, y0, z0)) + (m or Matrix.Identity(3)) @ Vector((0, -h * .82 * i, -.16 * i)); sh = plate([(-w * k / 2, h * .5), (w * k / 2, h * .5), (w * k / 2 * 1.06, -h * .42), (w * k * .3, -h * .56), (-w * k * .3, -h * .56), (-w * k / 2 * 1.06, -h * .42)], .34, col if i % 2 == 0 else col2, M_, tuple(c), .18); cord = box(tuple(c + M_ @ Vector((0, -h * .3, -.2))), (w * k * .86, .12, .12), SUN, M_)
        (s.add2 if side else s.add)(seg, sh); (s.add2 if side else s.add)(seg, cord, 'g')
s.add('torso', blob([ball((0, 13.2, 0), (3.1, 2.1, 2.0), under), ball((0, 10.6, 0), (2.3, 2.1, 1.7), under), tube([(0, 14.4, 0), (0, 15.8, -.1)], [1.0, .9], under, 9, 3)], .3, 520))
s.add('torso', plate([(-2.7, 1.9), (-1.4, 2.4), (1.4, 2.4), (2.7, 1.9), (2.9, 0), (2.2, -2.3), (0, -2.9), (-2.2, -2.3), (-2.9, 0)], 1.1, iron, rot(-4, 0, 0), (0, 12.8, -1.75), .4)); s.add('torso', plate([(-2.7, 1.9), (2.7, 1.9), (2.9, 0), (2.2, -2.6), (-2.2, -2.6), (-2.9, 0)], .9, iron, rot(4, 180, 0), (0, 12.8, 1.75), .4))
s.add('torso', ring(1.35, .22, GOLD, (0, 12.9, -2.5), rot(86, 0, 0), 22, 5)); s.add('torso', star4((0, 12.9, -2.62), 1.15, HOT, rot(-4, 0, 0), 8, .52, .3), 'g'); s.add('torso', lathe([(2.35, 9.0), (2.5, 9.4), (2.45, 10.3), (2.25, 10.6)], lac, 20, m=Matrix.Diagonal((1, 1, .8)))); s.add('torso', ring(2.5, .15, GOLD, (0, 10.4, 0), Matrix.Diagonal((1, 1, .8)), 22, 4))
for q in (1, -1): s.add('torso', tube([(q * .3, 9.9, -2.05), (q * 1.5, 10.3, -2.5), (q * 1.9, 9.6, -2.5), (q * .3, 9.7, -2.1), (q * 1.0, 8.6, -2.6), (q * 1.3, 7.2, -2.7)], [.2, .28, .26, .2, .26, .05], '#fff0d0', 5, 14, .7))
s.add('hips', ball((0, 8.6, 0), (2.3, 1.2, 1.75), under, sub=2))
for a in (0, 62, -62, 180, 118, -118): m_ = rot(0, a, 0); lames('hips', *(m_ @ Vector((0, 8.2, -2.0))), 2.0, 3, 1.35, -14, iron, lac, m_)
# head: a helmet round nothing
s.add('head', ball((0, 16.7, -.2), (1.5, 1.6, 1.35), '#05040f', sub=2)); s.add('disc', ball((0, 16.6, -1.4), .5, '#000000', sub=2)); s.add('disc', saturn((0, 16.6, -1.45), .58, 1.12, rot(66, 0, 18), '#ff5a3c', '#fff2c0', .07, 24), 'g')
s.add('head', lathe([(1.95, 17.0), (1.95, 17.4), (1.75, 18.5), (1.1, 19.4), (.3, 19.75), (.05, 19.8)], iron, 16, (0, 0, .1), None, 26)); [s.add('head', tube([(math.sin(a) * 1.98, 17.4, .1 - math.cos(a) * 1.98), (math.sin(a) * 1.55, 18.9, .1 - math.cos(a) * 1.55), (math.sin(a) * .3, 19.85, .1 - math.cos(a) * .3)], [.1, .1, .06], GOLD, 4, 5)) for a in [i / 8 * math.tau for i in range(8)]]; s.add('head', ball((0, 19.95, .1), .3, GOLD, sub=1))
for i, (r, y) in enumerate(((2.15, 17.0), (2.5, 16.2), (2.85, 15.4))):
    bm_ = [Vector((math.sin(math.radians(a)) * r, y - .45, .1 - math.cos(math.radians(a)) * r)) for a in range(68, 293, 16)]; up_ = [Vector((math.sin(math.radians(a)) * (r - .28), y + .5, .1 - math.cos(math.radians(a)) * (r - .28))) for a in range(68, 293, 16)]
    s.add('head', loft([[b, u, u * .985 + Vector((0, .25, 0)), b * .985 + Vector((0, .1, 0))] for b, u in zip(bm_, up_)], iron if i % 2 == 0 else lac, 30)); s.add('head', tube([tuple(b) for b in bm_], [.11] * len(bm_), SUN, 4, 20), 'g')
s.add('head', plate([(-1.35, .35), (1.35, .35), (1.05, -.7), (.35, -1.2), (-.35, -1.2), (-1.05, -.7)], .5, lac, rot(10, 0, 0), (0, 15.6, -1.35), .4)); [s.add('head', spike((x, 15.75, -1.7), (x * 1.05, 15.2, -1.8), .13, '#fff0d0', (0, 0, 0), 1, 4, 2, (0, 0, 1))) for x in (-.8, -.4, .4, .8)]
s.add('head', plate([(-1.9, -.1), (1.9, -.1), (1.6, .5), (0, .9), (-1.6, .5)], .3, iron, rot(64, 0, 0), (0, 17.35, -2.1), .3))
ho = [(math.sin(t) * 3.9, -math.cos(t) * 3.9) for t in [math.radians(-118 + 236 * i / 18) for i in range(19)]]; hi_ = [(math.sin(t) * 3.2, -math.cos(t) * 3.2 + 1.0) for t in [math.radians(104 - 208 * i / 16) for i in range(17)]]
s.add('horns', plate(ho + hi_, .5, GOLD, rot(-8, 0, 0), (0, 21.8, -1.3))); s.add('horns', star4((0, 18.75, -1.95), .95, SUN, rot(-8, 0, 0), 4, .34, .35), 'g')
# the star he carries on his back
s.add('halo', ring(5.4, .3, GOLD, (0, 14.6, 2.7), rot(90, 0, 0), 40, 5)); s.add('halo', ring(4.5, .16, HOT, (0, 14.6, 2.7), rot(90, 0, 0), 36, 4), 'g')
for i in range(12): a = i / 12 * math.tau; d = Vector((math.cos(a), math.sin(a), 0)); s.add('halo', spike(Vector((0, 14.6, 2.7)) + d * 5.5, Vector((0, 14.6, 2.7)) + d * (8.0 if i % 3 == 0 else 6.7), .5, SUN if i % 3 == 0 else HOT, (0, 0, 0), .5, 5, 3, (0, 0, 1)), 'g'); i % 3 == 0 and s.add('halo', tube([Vector((0, 14.6, 2.7)) + d * 1.0, Vector((0, 14.6, 2.7)) + d * 5.4], [.16, .16], GOLD, 4, 1, 1, (0, 0, 1)))
s.add2('cape', strip([(1.6, 14.6, 1.9), (2.6, 11.0, 3.4), (2.6, 6.0, 4.4), (3.6, 1.6, 6.2)], [2.6, 3.8, 4.4, 4.0], .26, sky(1.4, 5), (1, 0, -.1), 14)); s.add2('cape', strip([(3.45, 1.9, 6.15), (3.62, 1.4, 6.35)], [4.1, 4.1], .36, SUN, (1, 0, -.1), 2), 'g')
lames('arm', 4.5, 14.3, 0, 3.1, 4, 1.5, -13, iron, lac, rot(0, -90, 0), .05, True); s.add2('arm', tube([(3.4, 13.8, 0), (4.3, 12.2, .1), (4.5, 10.6, 0)], [1.0, .85, .72], under, 9, 5)); s.add2('arm', ball((3.7, 14.8, 0), (1.2, .8, 1.3), iron, sub=2))
s.add2('fore', tube([(4.5, 10.9, 0), (4.7, 9.4, -1.0), (4.8, 8.2, -2.0)], [.75, .88, .6], under, 9, 5)); s.add2('fore', tube([(4.52, 10.4, -.2), (4.7, 9.4, -1.0), (4.78, 8.7, -1.6)], [.95, 1.08, .85], iron, 8, 4, hard=26)); s.add2('fore', ring(.86, .15, GOLD, (4.78, 8.65, -1.6), rot(40, 0, 0), 14, 5)); s.add2('fore', ball((4.85, 7.9, -2.3), (.72, .68, .78), under, sub=2))
# two swords of light, held low and forward
hd, bd = Vector((4.85, 7.9, -2.3)), Vector((.12, .22, -1)).normalized(); s.add2('fore', tube([hd - bd * 1.7, hd + bd * 1.2], [.26, .26], lac, 7, 2)); s.add2('fore', ball(tuple(hd - bd * 1.8), .34, GOLD, sub=1)); sm = Matrix((Vector((0, 0, 1)).cross(bd).normalized(), bd, Vector((0, 0, 1)).cross(bd).normalized().cross(bd))).transposed(); s.add2('fore', lathe([(.9, -.1), (.9, .1)], GOLD, 10, tuple(hd + bd * 1.25), sm))
up = Vector((0, 1, 0)); BL = [hd + bd * 1.3, hd + bd * 5 + up * .05, hd + bd * 8.6 + up * .75, hd + bd * 11.4 + up * 1.9]; s.add2('fore', tube(BL, [.42, .46, .4, .02], '#fff4d8', 6, 12, .26, (1, 0, 0)), 'g'); s.add2('fore', tube([p - up * .3 for p in BL], [.2, .24, .2, .01], HOT, 5, 12, .6), 'g')
s.add2('leg', tube([(1.5, 8.5, 0), (1.8, 6.6, -.15), (1.95, 4.6, -.1)], [1.3, 1.2, .85], under, 10, 5)); lames('leg', 1.85, 7.4, -1.25, 1.9, 2, 1.4, -8, lac, iron, rot(0, -14, 0), .05, True)
s.add2('leg', ball((1.95, 4.7, -.4), (.95, .9, .95), iron, sub=2)); s.add2('shin', tube([(1.95, 4.9, -.1), (2.0, 2.8, 0), (2.0, 1.0, -.1)], [.85, .95, .75], under, 10, 5)); s.add2('shin', plate([(-.8, 1.7), (0, 2.4), (.8, 1.7), (.75, -1.4), (0, -1.8), (-.75, -1.4)], .75, iron, rot(2, 0, 0), (2.0, 2.8, -.85), .45)); s.add2('shin', star4((2.0, 3.6, -1.3), .5, SUN, rot(2, 0, 0), 4, .34, .3), 'g'); s.add2('shin', blob([ball((2.05, .75, -.7), (.95, .72, 1.5), iron), ball((2.05, 1.1, .1), (.85, .8, .8), iron)], .2, 200)); s.add2('shin', ring(.95, .15, GOLD, (2.0, 1.3, -.1), None, 14, 4))
out['NovaSamurai'] = s

# ------------------------------------------------------------------ Star Whale (boss): in the old story a fish as long as the sea grew wings and became a bird. Here it is halfway
w = Asset('StarWhale').seg('pool', (0, .6, 2)).seg('spray', (0, 1, 2)).seg('low', (0, 8, 6)).seg('mid', (0, 23, 9), 'low').seg('head', (0, 40, 2), 'mid').seg('crown', (0, 55, -1), 'head').seg2('wingA', (9.2, 31, 5), 'mid').seg2('wingB', (24, 43, 10), 'wingAR').seg2('fin', (8.0, 20, 2), 'mid').seg('fluke', (0, 3, 27)).seg('calfA', (0, 20, 0)).seg('calfB', (0, 34, 0))
w.segs['wingBL']['parent'] = 'wingAL'
AX = catmull([(0, -1, 4), (0, 9, 8.4), (0, 20, 10.2), (0, 31, 7.6), (0, 41, 1.6), (0, 47.6, -8), (0, 50.4, -17.5)], 26); RX = [2.6, 6.2, 9.2, 10.6, 10.2, 8.0, 4.4, .5]; RY = [2.4, 5.6, 8.4, 9.6, 9.4, 7.0, 3.8, .5]
def frame(i): t = (AX[min(i + 1, 26)] - AX[max(i - 1, 0)]).normalized(); sd = Vector((1, 0, 0)); return AX[i], t, sd, sd.cross(t).normalized() # last = towards the belly or the back
back = sky(3.2, 1); 
def hide(p, n):
    b = min(range(27), key=lambda i: (AX[i] - Vector(p)).length_squared); c, t, sd, o = frame(b); q = Vector(p) - c; u = q.dot(o) * (1 if o.z < 0 or b > 20 else 1); k = -q.dot(o) / max(1, lerp_list(RY, b / 26)) if o.z > 0 else q.dot(o) / max(1, lerp_list(RY, b / 26)); return mix(back(p, n), mix(rgb('#b9a0e8'), rgb('#fff0e4'), .5 - .4 * n[2] + .1 * n[1]), smooth(.22, .5, k))
def body(i0, i1, ext=0):
    R_ = []
    for i in range(i0, i1 + 1): c, t, sd, o = frame(i); rx, ry = lerp_list(RX, i / 26), lerp_list(RY, i / 26); R_.append([c + sd * math.cos(a) * rx + o * math.sin(a) * ry for a in [j / 24 * math.tau for j in range(24)]])
    return loft(R_, hide, 60)
w.add('low', body(0, 9)); w.add('mid', body(8, 17)); w.add('head', body(16, 26))
belly = lambda i, off: frame(i)[0] + (frame(i)[3] if frame(i)[3].z < 0 else -frame(i)[3]) * (lerp_list(RY, i / 26) * off)
# pleats of light down the throat and belly
for x in (-.62, -.38, -.13, .13, .38, .62):
    for sg, i0, i1 in (('low', 3, 9), ('mid', 9, 16), ('head', 16, 24)):
        P_ = []
        for i in range(i0, i1 + 1): c, t, sd, o = frame(i); o = o if o.z < 0 else -o; P_.append(c + sd * x * lerp_list(RX, i / 26) + o * math.sqrt(1 - x * x) * lerp_list(RY, i / 26) * 1.005)
        w.add(sg, tube(P_, [.2] * 6, '#ff8ac0' if abs(x) > .5 else SUN if abs(x) > .3 else '#ffe9c0', 4, 9), 'g')
def skin_at(i, up_, side_, out_=0): # up_ = 1 on the back, 0 on the flank, -1 on the belly
    c, t, sd, o = frame(i); o = -o if o.z < 0 else o; k = math.sqrt(1 - up_ * up_); v = sd * side_ * k * lerp_list(RX, i / 26) + o * up_ * lerp_list(RY, i / 26); return c + v + v.normalized() * out_
for q in (1, -1):
    # a kind eye, and a long mouth
    ec = skin_at(19, -.02, q, -.7); en = (skin_at(19, -.02, q) - frame(19)[0]).normalized(); fw = frame(19)[1]
    for sh, mt in ((ball(tuple(ec), 1.75, '#120e34', sub=2), 'm'), (ball(tuple(ec + en * .75 + fw * .15), 1.2, SUN, sub=2), 'g'), (ball(tuple(ec + en * 1.6 + fw * .5 + Vector((0, .35, 0))), .42, '#ffffff', sub=1), 'g'), (tube([skin_at(17, .16, q, .1), skin_at(19, .2, q, .35), skin_at(21, .06, q, .1)], [.2, .75, .2], back, 7, 8), 'm')): w.add('head', sh, mt)
    w.add('head', tube([skin_at(17, -.5, q, .02), skin_at(18, -.34, q, .02), skin_at(20, -.26, q, .02), skin_at(22, -.24, q, .02), skin_at(24, -.22, q, .02), skin_at(25, -.2, q, .02)], [.1, .3, .3, .28, .26, .2], '#120e34', 5, 22))
# constellations and barnacles of crystal along the back
def bk(i, x): c, t, sd, o = frame(i); o = -o if o.z < 0 else o; return tuple(c + sd * x * lerp_list(RX, i / 26) + o * math.sqrt(1 - x * x) * lerp_list(RY, i / 26) * 1.01)
for sg, pts in (('low', [bk(4, .3), bk(6, -.3), bk(8, .1)]), ('mid', [bk(9, .1), bk(11, .55), bk(13, .1), bk(12, -.5), bk(15, -.35), bk(16, .3)]), ('head', [bk(17, .3), bk(19, -.25), bk(21, .35), bk(23, 0)])):
    for sh, mt in lines(pts, .16, ICE, .62): w.add(sg, sh, mt)
for sg, i, x, L, r, col in (('mid', 10, 0, 7, 1.5, ('#1f9aa0', '#aaffee')), ('mid', 13, .22, 8.6, 1.7, ('#c8327a', '#ffc0dc')), ('mid', 15, -.16, 7.4, 1.5, ('#d8702a', '#ffe2a0')), ('mid', 12, -.3, 5.4, 1.1, ('#1f9aa0', '#aaffee')), ('low', 6, .1, 5.6, 1.2, ('#c8327a', '#ffc0dc')), ('head', 18, .14, 6.8, 1.4, ('#1f9aa0', '#aaffee')), ('head', 20, -.12, 5.2, 1.1, ('#c8327a', '#ffc0dc'))):
    p = Vector(bk(i, x)); c = frame(i)[0]; d = (p - c).normalized(); w.add(sg, crystal(p - d * 1.0, p + d * L, r, glass(*col, p.y - 2, p.y + L)), 'c'); d2 = (d + Vector((.5, .25, 0))).normalized(); w.add(sg, crystal(p - d * .8, p + d2 * L * .6, r * .7, glass(*col, p.y - 2, p.y + L * .6)), 'c')
# a crown of planets over its brow
w.add('crown', ring(8.6, .34, GOLD, (0, 57, -4), rot(-24, 0, 0), 44, 5)); w.add('crown', ring(7.6, .14, SUN, (0, 57, -4), rot(-24, 0, 0), 40, 4), 'g')
for i, (r, b) in enumerate(((1.9, ['#b83a5e', '#ff8a5c', '#ffd9a0', '#ff9a62']), (1.1, ['#2a8a8a', '#7ff0d8', '#c8fff0']), (1.5, ['#5a3fb0', '#b79cf6', '#e8dcff']), (1.0, ['#a8a4d0', '#fff6e6']), (1.35, ['#c8702a', '#ffd98a', '#fff0c0']))): a = i / 5 * math.tau + .4; p = Vector((0, 57, -4)) + rot(-24, 0, 0) @ Vector((math.cos(a) * 8.6, 0, math.sin(a) * 8.6)); w.add('crown', planet(p, r, b, sub=2)); i == 0 and w.add('crown', saturn(p, 2.5, 3.5, rot(12, 0, 20), seg=24))
# wings: an arm and three rows of feathers that turn from night to dawn
def feather(sg, p, d, L, wd, col, up_=(0, 0, 1)): p, d = Vector(p), Vector(d).normalized(); w.add2(sg, tube([p, p + d * L * .45 + Vector((0, 0, .4)), p + d * L * .82 + Vector((0, 0, 1.0)), p + d * L + Vector((0, 0, 1.6))], [wd * .55, wd, wd * .72, .04], col, 6, 7, .2, up_))
dawn = lambda y0, y1: (lambda p, n: mix(mix(rgb('#241a6a'), rgb('#e0408c'), smooth(0, .5, (math.hypot(p[0], p[1] - 31) - y0) / (y1 - y0))), rgb('#ffc46a'), smooth(.5, 1, (math.hypot(p[0], p[1] - 31) - y0) / (y1 - y0))))
W0, W1_, W2_, W3_ = Vector((8.0, 31, 4.6)), Vector((16, 38.4, 8)), Vector((24, 43, 10)), Vector((32.5, 53, 10.5))
w.add2('wingA', tube([W0, W1_, W2_], [2.7, 2.3, 1.8], back, 11, 10)); w.add2('wingB', tube([W2_ + Vector((-.6, -.5, 0)), (W2_ + W3_) / 2 + Vector((1.0, -.6, 0)), W3_], [1.8, 1.4, .7], back, 10, 8)); w.add2('wingA', ball(tuple(W2_), (1.95, 1.95, 1.8), back, sub=2))
for row, (off, L0, wd, y0, y1) in enumerate(((.9, 15.5, 1.75, 4, 34), (.1, 10.4, 1.6, 4, 30), (-.7, 6.0, 1.4, 4, 26))):
    for i in range(7): u = (i + .4 + .3 * row) / 7; p = (W0 * (1 - u) + W2_ * u) if u < 1 else W2_; p = p + Vector((0, .5 + 3.4 * math.sin(u * math.pi) * .4, off)); a = math.radians(-84 + 22 * u); feather('wingA', p, (math.cos(a) * .8 + .1, math.sin(a), .10), L0 * (.72 + .28 * u), wd, dawn(y0, y1))
    for i in range(7 - row): u = (i + .3) / (7 - row); p = W2_ * (1 - u) + W3_ * u + Vector((.8 * math.sin(u * math.pi), 0, off)); a = math.radians(-60 + 118 * u ** 1.15); feather('wingB', p, (math.cos(a), math.sin(a), .06), L0 * (1.02 - .16 * abs(u - .4)) * (1 if row == 0 else .92), wd * .92, dawn(y0 + 6, y1 + 6))
for u in (.1, .32, .54, .76, .98): w.add2('wingB', star4(tuple(W2_ * (1 - u) + W3_ * u + Vector((.5, 0, -1.7 + u))), .8, '#ffffff', None, 4, .34, .4), 'g')
w.add2('fin', loft([[Vector((x, y, z)) + Vector((0, a_, b_)) for a_, b_ in ((th, 0), (0, -wd), (-th, 0), (0, wd))] for x, y, z, wd, th in ((7.2, 20, 1.6, 2.6, 1.1), (12, 16.4, -1.6, 3.0, .8), (15.6, 11.6, -4.4, 2.2, .5), (17.4, 7.6, -5.6, .4, .1))], lambda p, n: mix(back(p, n), rgb('#ff9ac8'), smooth(12, 18, p[0])), 50))
# its tail stands out of the sky a little further on
w.add('fluke', tube([(0, -1, 25), (0, 5, 27), (0, 11, 28.4)], [3.6, 2.5, 1.7], back, 12, 6, .8, (1, 0, 0))); fl = [(0, 0), (1.6, 1.0), (5.6, 2.2), (10.4, 5.8), (12.8, 10.6), (9.8, 8.6), (6.0, 7.4), (2.4, 7.2), (0, 5.0)]; both2(w, 'fluke', plate(fl, 1.0, lambda p, n: mix(back(p, n), rgb('#ff9ac8'), smooth(6, 13, abs(p[0]))), rot(-12, 0, 0), (0, 9.4, 28.2), .3)); [both2(w, 'fluke', star4((x, y, z), .7, '#ffffff', rot(-12, 0, 0), 4, .34, .4), 'g') for x, y, z in ((5.4, 13.8, 26.8), (10.2, 17.8, 26.2))]
# the hole in the sky it swims through: a small galaxy, lying flat
for arm_ in range(5):
    P_ = [];
    for i in range(12): t_ = i / 11; a = arm_ / 5 * math.tau + t_ * 2.9; r = 5.6 + t_ * 13.5; P_.append((math.cos(a) * r, .55 - .3 * t_, 5 + math.sin(a) * r * 1.02))
    w.add('pool', tube(P_, [1.6, 2.2, 1.7, 1.0, .02], lambda p, n: mix(rgb('#ffe9c0'), rgb('#d83a94'), smooth(7, 17, math.hypot(p[0], p[2] - 5))), 6, 22, .26), 'g'); w.add('pool', tube([(math.cos(math.atan2(z - 5, x) + .34) * math.hypot(x, z - 5), y - .12, 5 + math.sin(math.atan2(z - 5, x) + .34) * math.hypot(x, z - 5)) for x, y, z in P_], [1.3, 1.9, 1.5, .9, .02], '#3f49d8', 5, 18, .26), 't')
w.add('pool', lathe([(.1, .2), (15.8, .12), (16.4, .0), (.1, -.1)], lambda p, n: mix(rgb('#05040f'), rgb('#3a1f7a'), smooth(8, 16, math.hypot(p[0], p[2] - 5))), 34, (0, 0, 5)))
rnd = random.Random(4)
for i in range(16): a = i / 16 * math.tau; r = rnd.uniform(9, 15.5); y = rnd.uniform(1.6, 8.5); c_ = (ICE, SUN, ROSE)[i % 3]; w.add('spray', star4((math.cos(a) * r, y, 5 + math.sin(a) * r), rnd.uniform(.5, 1.1), c_, rot(0, math.degrees(a), 0), 4, .3, .4), 'g') if i % 2 else w.add('spray', ball((math.cos(a) * r, y, 5 + math.sin(a) * r), rnd.uniform(.4, .8), c_, sub=1), 'g')
# two calves swim round it
for sg, y, k, a0 in (('calfA', 22, 1.0, 0), ('calfB', 37, .78, 2.6)):
    c = Vector((math.cos(a0) * 24, y, math.sin(a0) * 24)); yaw = -math.degrees(a0) + 0; m_ = rot(0, yaw, 0); cb = lambda p, n: mix(rgb('#3a2f9a'), rgb('#ffd0e4'), smooth(.35, -.5, n[1])); shp = [(blob([ball((0, 0, 0), (1.5, 1.35, 2.6), cb), tube([(0, .1, 1.6), (0, .3, 3.4), (0, .9, 4.6)], [1.1, .55, .25], cb, 9, 6)], .22, 300, 3), 'm')]
    for q in (1, -1): shp += [(plate([(0, 0), (q * 1.4, .5), (q * 2.4, 1.6), (q * .9, 1.3), (0, .8)], .22, '#ff9ac8', rot(70, 0, 0), (0, .9, 4.4)), 'm'), (tube([(q * 1.2, -.2, -.6), (q * 2.6, .1, 0), (q * 3.8, .9, .8)], [.55, .7, .02], '#ff9ac8', 6, 5, .3), 'm'), (ball((q * 1.3, .15, -1.5), (.22, .32, .32), '#120e34', sub=1), 'm')]
    stamp(w, sg, shp, tuple(c), m_, k * 1.35)
out['StarWhale'] = w
finish(out, dict(EclipseKeeper=19, NovaSamurai=25, StarWhale=64), sys.argv, (.10, .08, .22))
