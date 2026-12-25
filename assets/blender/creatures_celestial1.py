"""The Celestial region's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_celestial1.py [-- look back PlanetSnail]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
_src = (pathlib.Path(__file__).parent / 'creatures_heaven2.py').read_text(); exec(compile(_src[:_src.index('# ----')], 'creatures_heaven2.py', 'exec'))
from underworld_kit import stamp, finish
from cosmos_kit import *
out = {}
def both2(a, sg, sh, mt='m'): a.add(sg, sh, mt); a.add(sg, mirror(sh), mt)

# ------------------------------------------------------------------ Planet Snail: carries its own little world, ring, moon and all
s = Asset('PlanetSnail').seg('body', (0, 1.0, 0)).seg('neck', (0, 2.0, -2.4), 'body').seg2('eye', (.75, 5.4, -4.2), 'neck').seg('shell', (0, 3.0, 1.0), 'body').seg('planet', (0, 5.2, 1.2), 'shell').seg('ring', (0, 5.2, 1.2), 'shell').seg('moon', (0, 5.2, 1.2), 'shell')
skin = lambda p, n: mix(mix(rgb('#4a3ab8'), rgb('#9fb8ff'), .48 + .45 * n[1]), rgb('#ffd9f0'), .9 * smooth(-.05, -.8, n[1]) + .3 * smooth(3.4, 5, p[1]))
s.add('body', blob([tube([(0, .7, 6.4), (0, .8, 3.4), (0, 1.1, 0), (0, 1.2, -3.0)], [.12, 1.3, 1.9, 1.7], skin, 12, 12, .62), ball((0, 1.5, .6), (1.7, 1.1, 2.4), skin), ball((0, 1.6, -2.4), (1.5, 1.3, 1.5), skin)], .2, 760, 4))
s.add('body', tube([(1.3, .3, 3.2), (1.86, .32, .6), (1.72, .32, -2.4), (0, .34, -4.1), (-1.72, .32, -2.4), (-1.86, .32, .6), (-1.3, .3, 3.2), (0, .28, 6.5), (1.3, .3, 3.2)], [.3] * 9, MINT, 5, 34, .8), 'g')
s.add('neck', blob([tube([(0, 1.5, -2.2), (0, 2.8, -3.4), (0, 3.9, -4.1)], [1.35, 1.1, 1.2], skin, 11, 7), ball((0, 4.2, -4.4), (1.5, 1.3, 1.35), skin), ball((.8, 3.8, -4.9), (.62, .5, .6), skin), ball((-.8, 3.8, -4.9), (.62, .5, .6), skin)], .16, 620, 4))
s.add('neck', tube([(-.75, 3.85, -5.45), (-.35, 3.55, -5.72), (0, 3.62, -5.8), (.35, 3.55, -5.72), (.75, 3.85, -5.45)], [.05, .1, .08, .1, .05], '#1c1048', 5, 10)); both2(s, 'neck', ball((1.12, 4.05, -5.3), (.3, .18, .16), '#ff8ac0', sub=1))
s.add2('eye', tube([(.6, 5.1, -4.3), (.95, 6.2, -4.5), (1.15, 7.2, -4.7)], [.36, .27, .3], skin, 8, 5, 1, (0, 0, 1))); s.add2('eye', ball((1.18, 7.7, -4.8), .82, '#fffaf0', sub=2)); s.add2('eye', ball((1.2, 7.7, -5.3), (.52, .58, .38), '#231a6a', sub=2)); s.add2('eye', star4((1.12, 7.82, -5.7), .44, SUN, None, 4, .36, .4), 'g')
P0, TL = (0, 5.4, 1.2), rot(16, 0, -20); s.add('planet', planet(P0, 2.75, ['#b83a5e', '#ff8a5c', '#ffd9a0', '#ff9a62', '#ffe9c0', '#f0607a', '#ffb072'], TL)); s.add('ring', saturn(P0, 3.35, 4.7, TL)); s.add('ring', saturn(P0, 4.85, 5.15, TL, '#ff9ac8', '#fff0f8', .09))
for i in range(5): a = i * 1.3; s.add('ring', ball(tuple(Vector(P0) + TL @ Vector((math.cos(a) * 5.0, 0, math.sin(a) * 5.0))), .22, MINT, sub=1), 'g')
mp = Vector(P0) + rot(-28, 0, 14) @ Vector((3.9, 1.2, -2.2)); s.add('moon', ball(tuple(mp), .72, MOON, sub=2)); s.add('moon', ball(tuple(mp + Vector((.2, .25, -.6))), .22, '#6a68a0', sub=1))
out['PlanetSnail'] = s

# ------------------------------------------------------------------ Moon Moth: opens its wings and there are two full moons in the sky
m = Asset('MoonMoth').seg('body', (0, 5.6, 0)).seg('head', (0, 7.4, -.9), 'body').seg('tail', (0, 4.6, .5), 'body').seg2('ant', (.45, 8.6, -1.4), 'head').seg2('wing', (.7, 6.6, .3), 'body').seg2('low', (.6, 5.3, .5), 'body').seg('legs', (0, 5.2, -.7), 'body')
fur = lambda p, n: mix(rgb('#a08ad8'), rgb('#fff6ea'), .55 + .42 * n[1] - .15 * n[2]); dusk = lambda p, n: mix(rgb('#5a3fb0'), rgb('#b79cf6'), .5 + .5 * n[1])
def fluff(c, r, n_, L, sd, seg, col):
    r_ = random.Random(sd); c = Vector(c); m.add(seg, ball(tuple(c), r, col, sub=2))
    for i in range(n_): y = 1 - 2 * (i + .5) / n_; a = i * 2.4; k = math.sqrt(1 - y * y); d = Vector((math.cos(a) * k, y, math.sin(a) * k)); p = c + Vector((d.x * r[0], d.y * r[1], d.z * r[2])) * .82; m.add(seg, tube([p, p + d * L * .6 + Vector((0, -.12, 0)), p + d * L + Vector((0, -.4, 0))], [r[0] * .32, r[0] * .22, .02], col, 5, 3, .8))
fluff((0, 6.6, -.3), (1.35, 1.2, 1.2), 26, .75, 1, 'body', fur); fluff((0, 7.9, -1.1), (1.05, .95, .95), 12, .4, 2, 'head', fur)
for i, (y, z, r) in enumerate(((5.3, .3, 1.05), (4.4, .7, .92), (3.5, 1.0, .74), (2.7, 1.2, .5))): m.add('tail', ball((0, y, z), (r, .62, r), fur if i % 2 == 0 else dusk, sub=2))
m.add('tail', ball((0, 2.2, 1.25), (.3, .4, .3), SUN, sub=1), 'g')
for sh, mt in ((ball((.62, 8.0, -1.75), (.56, .62, .42), '#1c1048', sub=2), 'm'), (ball((.7, 8.2, -2.12), .17, '#ffffff', sub=1), 'g'), (ball((.52, 7.8, -2.1), .1, ROSE, sub=1), 'g')): m.add('head', sh, mt); m.add('head', mirror(sh), mt)
A_ = [Vector((.45, 8.6, -1.5)), Vector((1.3, 10.0, -2.2)), Vector((2.7, 10.7, -2.6)), Vector((3.9, 10.2, -2.6))]; PA = catmull(A_, 10); m.add2('ant', tube(A_, [.12, .1, .08, .03], SUN, 5, 10), 'g')
for i in range(1, 10):
    d = (PA[i + 1] - PA[i - 1]).normalized(); o = d.cross(Vector((0, 0, 1))).normalized(); L = .95 * math.sin(i / 10 * math.pi) + .2
    for q in (1, -1): m.add2('ant', tube([PA[i], PA[i] + o * q * L * .6 + d * .15, PA[i] + o * q * L + d * .4], [.09, .08, .01], fur, 3, 2))
for x, y, z in ((.5, 5.5, -1.0), (.7, 5.0, -.7)): both2(m, 'legs', tube([(x, y, z), (x + .5, y - .5, z - .8), (x + .25, y - 1.3, z - 1.0)], [.16, .13, .03], dusk, 5, 4))
def wing(seg, outline, at, mm, edge, eye_at, er, eye2=None):
    c = lambda k, o=outline: [(sum(p[0] for p in o) / len(o) + (x - sum(p[0] for p in o) / len(o)) * k, sum(p[1] for p in o) / len(o) + (y - sum(p[1] for p in o) / len(o)) * k) for x, y in o]
    span = max(math.hypot(x, y) for x, y in outline); inv = mm.inverted(); a0 = Vector(at)
    def col(p, n): q = inv @ (Vector(p) - a0); u = math.hypot(q.x, q.y) / span; return mix(mix(rgb('#ffe0c8'), rgb('#8a5ae0'), smooth(.12, .62, u)), rgb(edge), smooth(.66, .95, u))
    m.add2(seg, plate(outline, .26, col, mm, at)); m.add2(seg, plate(c(.8), .4, lambda p, n: mix(col(p, n), rgb('#ffffff'), .22), mm, at))
    for r, cc, mt, th in ((er, '#ffb85a', 'g', .5), (er * .84, '#fff0cc', 'm', .6)): m.add2(seg, lathe([(r, -th / 2), (r, th / 2)], cc, 16, tuple(a0 + mm @ Vector((*eye_at, 0))), mm @ rot(90, 0, 0)), mt)
    m.add2(seg, ball(tuple(a0 + mm @ Vector((eye_at[0] - er * .25, eye_at[1] + er * .2, -.34))), (er * .22, er * .22, .08), '#d8b46a', mm, 1)); m.add2(seg, ball(tuple(a0 + mm @ Vector((eye_at[0] + er * .3, eye_at[1] - er * .25, -.34))), (er * .15, er * .15, .08), '#d8b46a', mm, 1))
    for q in c(.9)[2 if seg == 'wing' else 3:9]: m.add2(seg, ball(tuple(a0 + mm @ Vector((*q, -.16))), .2, MINT, sub=1), 'g')
W1 = [(0, .5), (1.4, 2.6), (3.6, 4.9), (6.4, 6.0), (8.4, 5.5), (8.0, 4.2), (8.5, 3.0), (7.5, 2.0), (7.4, .8), (5.8, .3), (4.0, -.5), (2.0, -.6), (0, -.4)]; W2 = [(0, .4), (2.6, .5), (4.6, -.2), (5.2, -1.6), (4.6, -2.8), (3.6, -3.3), (3.5, -4.4), (4.0, -5.4), (3.1, -5.2), (2.5, -4.0), (1.6, -2.9), (.6, -1.8)]
wing('wing', W1, (.6, 6.7, .3), rot(-10, -16, 0), '#ff7ab0', (5.0, 2.9), 1.45); wing('low', W2, (.5, 5.6, .6), rot(4, -20, 0), '#5fe0e8', (3.2, -1.3), .82)
out['MoonMoth'] = m

# ------------------------------------------------------------------ Star Stag: somebody drew it on the sky, and it walked off the page
t = Asset('StarStag').seg('body', (0, 7.4, .4)).seg('neck', (0, 9.2, -2.8), 'body').seg('head', (0, 12.6, -4.6), 'neck').seg2('horn', (.6, 14.0, -4.4), 'head').seg2('ear', (.9, 13.6, -4.0), 'head').seg('mane', (0, 11.4, -2.9), 'neck').seg('tail', (0, 8.6, 4.4), 'body').seg('halo', (0, 17.6, -3.6), 'head')
t.seg2('legF', (1.35, 7.0, -2.2)).seg2('shinF', (1.45, 3.7, -2.0), 'legFR').seg2('legB', (1.4, 7.2, 3.2)).seg2('shinB', (1.5, 3.9, 4.2), 'legBR')
for n_ in ('shinF', 'shinB'): t.segs[n_ + 'L']['parent'] = n_.replace('shin', 'leg') + 'L'
coat = sky(1.3, 2); gl = lambda p, n: mix(rgb('#ff6aa8'), rgb('#ffd98a'), smooth(8, 16, p[1]))
t.add('body', blob([ball((0, 8.3, -2.0), (1.9, 2.2, 2.0), coat), ball((0, 8.1, .6), (1.7, 1.8, 2.4), coat), ball((0, 8.4, 3.2), (1.8, 1.9, 1.8), coat), ball((0, 9.6, -2.8), (1.2, 1.4, 1.3), coat)], .26, 900, 5))
t.add('neck', tube([(0, 8.8, -2.6), (0, 10.8, -3.6), (0, 12.6, -4.3)], [1.55, 1.05, .82], coat, 12, 8, 1, (0, 0, 1)))
t.add('head', blob([ball((0, 13.1, -4.7), (1.0, 1.05, 1.15), coat), tube([(0, 13.0, -5.2), (0, 12.5, -6.6), (0, 12.2, -7.4)], [.85, .58, .5], coat, 10, 6), ball((.55, 13.3, -5.4), (.4, .35, .5), coat), ball((-.55, 13.3, -5.4), (.4, .35, .5), coat)], .13, 620, 3)); t.add('head', ball((0, 12.35, -7.75), (.34, .26, .2), '#0c0a2c', sub=1))
both2(t, 'head', eye(.74, 13.15, -5.55, 1.0, .62, 16, '#ffffff', -52), 'g'); t.add('head', star4((0, 13.95, -5.55), .62, SUN, rot(38, 0, 0), 4, .3, .4), 'g')
t.add2('ear', tube([(.7, 13.7, -4.1), (1.7, 14.3, -3.9), (2.4, 14.4, -3.6)], [.3, .42, .03], coat, 7, 5, .5))
# antlers: every fork is a star
HN = [Vector(v) for v in ((.55, 13.9, -4.5), (1.5, 15.6, -3.6), (3.4, 17.2, -3.4), (4.4, 19.2, -4.2), (4.0, 21.2, -5.2))]; t.add2('horn', tube(HN, [.3, .3, .25, .19, .05], gl, 7, 16), 'g')
PH = catmull(HN, 16)
for i, d in ((4, (.4, .5, -2.2)), (7, (2.2, 1.2, .9)), (10, (-1.4, 2.0, -.6)), (12, (2.0, 1.4, -.4))): e = PH[i] + Vector(d); t.add2('horn', tube([PH[i], PH[i] + Vector(d) * .5 + Vector((0, -.2, 0)), e], [.2, .16, .03], gl, 6, 5), 'g'); t.add2('horn', star4(tuple(e), .62, '#ffffff', None, 4, .34, .5), 'g')
t.add2('horn', star4(tuple(HN[-1]), .85, '#ffffff', None, 4, .3, .4), 'g')
for i in range(9):
    u = i / 8; p = Vector((0, 13.8 - 5.0 * u, -3.7 + 1.9 * u + 1.0 * u * u)); L = 1.7 + 1.1 * math.sin(u * math.pi); t.add('mane', tube([p, p + Vector((.35 * (-1) ** i, .5, L * .6)), p + Vector((.6 * (-1) ** i, -.3, L * 1.3))], [.5, .48, .02], gl, 6, 5, .5), 'g')
t.add('tail', tube([(0, 9.0, 4.6), (0, 9.7, 5.9), (0, 9.0, 7.4), (0, 7.4, 8.6), (0, 6.6, 10.2)], [.42, .7, .75, .5, .01], gl, 7, 12), 'g'); [t.add('tail', star4((x, y, z), r, '#ffffff', turned(90), 4, .3, .4), 'g') for x, y, z, r in ((.5, 8.2, 9.2, .4), (-.5, 9.6, 7.6, .34), (.3, 6.9, 11.0, .5))]
# the lines that hold it together
side = [(1.6, 9.7, -2.6), (1.95, 8.6, -1.4), (1.62, 9.3, .4), (1.75, 7.6, 1.8), (1.86, 8.9, 3.3), (1.5, 7.2, 4.2), None, (1.95, 8.6, -1.4), (1.75, 7.0, -2.6)]
for sh, mt in lines(side, .08, ICE, .27): both2(t, 'body', sh, mt)
for sh, mt in lines([(1.15, 10.0, -3.6), (.95, 11.4, -3.9), (.78, 12.6, -4.5)], .07, ICE, .22): both2(t, 'neck', sh, mt)
t.add('halo', ring(3.0, .1, SUN, (0, 17.6, -3.4), rot(74, 0, 0), 34, 5), 'g'); [t.add('halo', ball(tuple(Vector((0, 17.6, -3.4)) + rot(74, 0, 0) @ Vector((math.cos(a) * 3.0, 0, math.sin(a) * 3.0))), r, c, sub=2), 'g') for a, r, c in ((.6, .42, ROSE), (2.4, .3, MINT), (4.4, .36, '#ffffff'))]
for f_, x, ys, zs in (('F', 1.4, (7.4, 5.4, 3.7), (-2.1, -2.1, -2.0)), ('B', 1.45, (7.4, 5.6, 3.9), (3.2, 3.2, 4.2))):
    t.add2('leg' + f_, ball((x - .15, ys[0] + .3, zs[0]), ((.95, 1.5, 1.25) if f_ == 'F' else (1.15, 1.8, 1.6)), coat, sub=2)); t.add2('leg' + f_, tube([(x - .1, ys[0], zs[0]), (x, ys[1], zs[1]), (x + .05, ys[2], zs[2])], [.9 if f_ == 'F' else 1.15, .68, .45], coat, 10, 7, 1, (0, 0, 1))); z2 = zs[2]; z3 = z2 - (.3 if f_ == 'F' else .9)
    t.add2('shin' + f_, tube([(x + .05, ys[2] + .3, z2), (x + .05, 2.2, (z2 + z3) / 2), (x + .05, .9, z3)], [.44, .32, .36], coat, 9, 6, 1, (0, 0, 1))); t.add2('shin' + f_, lathe([(.6, 0), (.56, .5), (.36, 1.0)], GOLD, 9, (x + .05, 0, z3 - .05))); t.add2('shin' + f_, ring(.42, .1, ROSE, (x + .05, 1.2, z3), None, 12, 4), 'g')
    for sh, mt in lines([(x + (.72 if f_ == 'F' else .95), 6.6, zs[0]), (x + .55, ys[2] + .5, z2)], .07, ICE, .22): t.add2('leg' + f_, sh, mt)
out['StarStag'] = t
finish(out, dict(PlanetSnail=10, MoonMoth=13, StarStag=20), sys.argv, (.10, .08, .22))
