from kit import *
def gold(p, n): return mix(rgb('#a8540a'), rgb('#ffd257'), .5 + .5 * n[1] + .28 * n[0] - .15 * n[2])
def two(a, b): a, b = rgb(a), rgb(b); return lambda p, n: mix(a, b, .5 + .45 * n[1] + .25 * n[0] - .2 * n[2])
def spike(p0, p1, r, color, bend=(0, 0, 0), flat=.45, seg=6, n=6, up=(0, 1, 0), hard=50):
    p0, p1 = Vector(p0), Vector(p1); return tube([p0, (p0 + p1) / 2 + Vector(bend), p1], [r, r * .8, .008], color, seg, n, flat, up, hard)

def dragon_head(a, seg, at, m, k, skin, horn, mane, eye='#fff27a'):
    """A roaring dragon head looking along local +y. Authored about 2 studs long, then scaled by k and turned by m."""
    at = Vector(at); T = lambda v: at + m @ (Vector(v) * k)
    def warp(sh, mat='m'):
        inv = m.inverted(); f = sh.color
        for v in sh.bm.verts: v.co = B(T(R(v.co)))
        a.add(seg, Shape(sh.bm, lambda p, n: f(tuple((inv @ (Vector(p) - at)) / k), tuple(inv @ Vector(n))), sh.hard), mat)
    sides = lambda sh, mat='m': (warp(Shape(sh.bm.copy(), sh.color, sh.hard), mat), warp(mirror(sh), mat))
    warp(blob([ball((0, 0, 0), (.62, .66, .6), skin), tube([(0, .3, -.12), (0, .95, -.2), (0, 1.5, -.12)], [.56, .42, .34], skin, 10, 6, .8), ball((.3, 1.42, -.3), (.2, .2, .17), skin), ball((-.3, 1.42, -.3), (.2, .2, .17), skin), ball((.4, .42, -.4), (.26, .34, .2), skin), ball((-.4, .42, -.4), (.26, .34, .2), skin), ball((0, -.5, .1), (.5, .5, .5), skin)], .085, 700, soft=.15))
    warp(blob([tube([(0, .05, .35), (0, .7, .72), (0, 1.28, .82)], [.42, .32, .2], skin, 9, 6, .55), ball((0, 0, .3), (.45, .35, .3), skin)], .08, 260, soft=.1)); warp(tube([(0, .2, .32), (0, .8, .55), (0, 1.3, .38), (0, 1.55, .5)], [.2, .2, .13, .01], '#ff4a5e', 6, 8, .4))
    sides(tube([(.3, -.1, -.38), (.62, -.8, -.85), (.55, -1.7, -.95), (.85, -2.4, -1.35)], [.17, .15, .1, .01], horn, 7, 12)); sides(tube([(.6, -.95, -.86), (.95, -1.25, -1.15), (1.05, -1.6, -1.6)], [.09, .07, .01], horn, 5, 5))
    sides(plate([(-.2, -.05), (.0, .1), (.27, .16), (.16, -.04), (-.05, -.1)], .1, eye, rot(-80, 0, 70), (.47, .62, -.45)), 'g')
    for y, z in ((1.5, .05), (1.2, .08), (.9, .1)): sides(tube([(.24, y, z - .02), (.25, y + .04, z + .32)], [.07, .006], '#fffbe8', 5, 2))
    for y, z in ((1.15, .62), (.9, .55)): sides(tube([(.18, y, z), (.2, y + .02, z - .26)], [.05, .006], '#fffbe8', 5, 2))
    sides(tube([(.3, 1.45, -.2), (.95, 1.55, -.35), (1.35, 1.1, .05), (1.75, 1.15, .1)], [.05, .045, .03, .006], horn, 5, 12))
    for i in range(7): t = (i / 6 - .5) * 2.6; warp(spike((math.sin(t) * .5, -.35, -math.cos(t) * .45), (math.sin(t) * 1.25, -1.5 - .3 * (i % 2), -math.cos(t) * .95 - .1), .24, mane, (0, .1, -.12), .5))
    sides(spike((.5, -.1, .15), (1.35, -.65, .35), .22, mane, (0, .15, 0), .4)); sides(spike((.42, .1, .5), (.95, -.75, .85), .18, mane, (0, .1, 0), .4))

def wrap(a, y0, y1, r, c1, c2, seg='hold', step=.24):
    for i in range(int((y1 - y0) / step)): a.add(seg, ring(r, .085, c1 if i % 2 else c2, (0, y0 + (i + .5) * step, 0), rot(14 if i % 2 else -14, 0, 0), 12, 5))
