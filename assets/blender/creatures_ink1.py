"""The Ink Scroll's first three.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/creatures_ink1.py [-- look back Blot]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from sculpt import *
from ink_kit import *
out = {}
def adds(a, sg, shapes, mt='m'): [a.add(sg, s, mt) for s in shapes]

# ------------------------------------------------------------------ Blot: fell off the brush before anybody had decided what it was going to be
b = Asset('Blot').seg('puddle', (0, 0, 0)).seg('body', (0, .8, 0)).seg('top', (0, 6.2, .3), 'body').seg('earR', (1.3, 6.0, 0), 'body').seg('earL', (-1.5, 5.8, 0), 'body').seg('wing', (-2.7, 3.8, .3), 'body').seg('hand', (2.7, 3.4, -.4), 'body').seg('tail', (0, 2.6, 2.5), 'body').seg2('eye', (1.05, 4.4, -2.1), 'body').seg('drops', (0, 3, 0)).seg('jaw', (0, 2.9, -2.2), 'body')
wet = lambda p, n: mix(rgb('#07060c'), rgb('#4e4c5c'), .42 + .42 * n[1] - .2 * n[2] + .1 * n[0])
b.add('body', blob([ball((0, 3.4, 0), (2.85, 2.6, 2.6), wet), ball((0, 5.3, .1), (1.9, 1.5, 1.8), wet), ball((1.5, 1.4, -.8), (1.1, 1.2, 1.1), wet), ball((-1.6, 1.3, -.5), (1.2, 1.1, 1.2), wet), ball((.2, 1.2, 1.5), (1.3, 1.0, 1.2), wet), ball((-.3, 1.0, -1.6), (.8, .9, .8), wet)], .22, 1100, 5), 'c')
b.add('top', tube([(0, 6.1, .2), (.1, 7.4, .3), (.5, 8.5, .2), (1.3, 8.9, 0), (1.7, 8.2, -.1), (1.3, 7.8, -.1)], [1.0, .62, .42, .32, .22, .05], wet, 9, 12, 1, V3), 'c')
# undecided: a hare's ear, a cat's ear, a wing, a hand, the tail of a fish
adds(b, 'earR', [tube([(1.2, 5.9, 0), (1.9, 7.8, .1), (2.6, 9.6, .4), (3.0, 10.4, .6)], [.5, .78, .62, .05], INK, 8, 8, .5, V3), tube([(1.45, 6.6, -.28), (2.0, 8.0, -.22), (2.6, 9.4, .1)], [.2, .4, .05], WASH, 6, 6, .3, V3)]); adds(b, 'earL', [plate([(-.95, -.7), (.85, -.7), (.5, .7), (-.35, 1.9)], .8, INK, rot(0, 0, 14), (-1.75, 6.2, 0), .4), plate([(-.5, -.5), (.45, -.5), (.25, .4), (-.2, 1.1)], .3, RED, rot(0, 0, 14), (-1.75, 6.2, -.38), .4)])
for i in range(4): adds(b, 'wing', stroke([(-2.5, 3.9, .2), (-3.6 - .25 * i, 4.6 + .5 * (2 - i), .5 + .1 * i), (-4.9 + .3 * i, 4.9 + 1.0 * (1.5 - i), .7 + .2 * i)], .42, (INK, GREY)[i % 2], 7, 5, .5, V3, 2, sd=i))
adds(b, 'hand', [tube([(2.4, 3.3, -.3), (3.5, 2.9, -.8), (4.0, 3.9, -1.5)], [.36, .3, .26], INK, 7, 6), ball((4.05, 4.15, -1.65), (.5, .5, .42), PAPER, sub=2)]); [b.add('hand', tube([(4.05, 4.2, -1.7), (4.05 + d * .55, 4.75 + .2 * (1 - abs(d)), -1.85), (4.05 + d * .8, 5.15 + .35 * (1 - abs(d)), -1.9)], [.2, .19, .14], PAPER, 5, 3)) for d in (-1, -.3, .4, 1)]
b.add('tail', tube([(0, 2.6, 2.2), (0, 2.5, 3.2), (0, 3.0, 4.0)], [.9, .55, .3], INK, 8, 5, 1, (1, 0, 0))); b.add('tail', plate([(0, -.3), (.9, -1.0), (2.3, -1.9), (1.9, -.6), (2.3, .1), (1.9, .7), (2.5, 2.3), (1.0, 1.3), (0, .4)], .3, lambda p, n: mix(INK(p, n), RED(p, n), smooth(3.9, 4.9, p[2])), rot(-8, -90, 0), (0, 3.0, 3.7), .3))
# two paper eyes that do not agree, and a grin somebody added later
for q, r, pr in ((1, 1.12, .42), (-1, .84, .3)):
    sg = 'eyeR' if q > 0 else 'eyeL'; b.add(sg, ball((q * 1.1, 4.5, -1.95), (r, r * 1.08, .62), PAPER, rot(0, -q * 18, 0), 3)); b.add(sg, ball((q * 1.0, 4.45, -2.52), (pr, pr * 1.15, .2), '#0a0910', rot(0, -q * 18, 0), 2)); b.add(sg, ball((q * 1.0 + .14, 4.65, -2.7), .1, '#ffffff', sub=1), 'g'); adds(b, sg, stroke([(q * 1.1 - .9 * r, 5.35 + .2 * r, -2.05), (q * 1.1, 5.7 + .3 * r, -2.2), (q * 1.1 + .9 * r, 5.4 + .1 * r, -1.95)], .2, INK, 6, 5, .6, V3, 0))
b.add('jaw', tube([(-1.5, 3.1, -2.25), (-.8, 2.5, -2.62), (.1, 2.35, -2.72), (1.0, 2.6, -2.6), (1.7, 3.3, -2.2)], [.06, .3, .4, .3, .06], PAPER, 7, 10)); [b.add('jaw', box((x, 2.48 + .1 * abs(x), -2.98 + .1 * abs(x)), (.05, .55, .1), '#0a0910', rot(0, 0, x * -14))) for x in (-.9, -.45, 0, .45, .9)]
adds(b, 'body', chop((0, 1.5, -2.62), .95, rot(18, 0, 6), 0)); b.add('puddle', lathe([(3.5, .03), (3.3, .16), (.02, .2)], INK, 22, hard=60, wob=lambda a, h: 1 + .12 * math.sin(a * 3 + 1) + .07 * math.sin(a * 7)), 'c'); adds(b, 'puddle', drops((0, .08, 0), .34, 7, 4.4, INK, 3, .3))
adds(b, 'drops', [ball((math.cos(a) * 5.0, 1.6 + 1.2 * (i * 1.7 % 3), math.sin(a) * 5.0), (.17 + .08 * (i % 3), .25 + .1 * (i % 3), .17 + .08 * (i % 3)), INK if i % 3 else RED, sub=1) for i, a in enumerate([k / 7 * math.tau for k in range(7)])])
out['Blot'] = b

# ------------------------------------------------------------------ Paper Tiger: only paper. So far nobody has dared to make sure
t = Asset('PaperTiger').seg('body', (0, 6.0, 0)).seg('head', (0, 8.0, -4.2), 'body').seg('jaw', (0, 7.2, -5.2), 'head').seg2('ear', (1.3, 10.0, -4.6), 'head').seg('tail', (0, 7.4, 4.6), 'body').seg('tailB', (0, 9.8, 7.2), 'tail').seg2('legF', (1.7, 5.8, -2.7)).seg2('shinF', (1.75, 3.0, -3.7), 'legF').seg2('legB', (1.7, 5.8, 3.2)).seg2('shinB', (1.75, 2.8, 3.9), 'legB')
for nm in ('shinF', 'shinB'):
    for q in 'RL': t.segs[nm + q]['parent'] = nm.replace('shin', 'leg') + q
fold = lambda p, n: mix(rgb('#a89c88'), rgb('#fffaf0'), .5 + .4 * n[1] - .16 * n[2] + .12 * n[0])
def facets(rings, color=fold): return loft(rings, color, 1)
BR = [(-4.3, 7.6, 5.6, .9), (-3.0, 8.7, 4.5, 2.3), (-.6, 7.5, 4.6, 1.9), (1.8, 7.4, 4.9, 1.8), (3.5, 8.3, 4.6, 2.2), (4.9, 7.3, 5.8, .8)]
ringB = lambda z, top, low, w: [Vector((x * w, low + (top - low) * u, z)) for x, u in ((0, 1), (.62, .82), (1, .34), (.5, 0), (-.5, 0), (-1, .34), (-.62, .82))]
t.add('body', facets([ringB(*r) for r in BR]))
def onb(z, k):
    """A point on the flank: k = 0 at the spine, 1 at the belly."""
    for a, c in zip(BR, BR[1:]):
        if a[0] <= z <= c[0]: u = (z - a[0]) / (c[0] - a[0]); r = [x + (y - x) * u for x, y in zip(a, c)]; break
    P = ringB(*r); j = min(int(k * 2.999), 2); return P[j].lerp(P[j + 1], k * 3 - j)
for q in (1, -1):
    for i, (z, L) in enumerate(((-3.2, .8), (-1.9, .95), (-.6, .7), (.7, .9), (2.0, .75), (3.2, .95), (4.2, .6))):
        pts = [Vector((v.x * 1.03, v.y + .04, v.z)) for v in (onb(max(-4.2, min(4.8, z + .5 * k)), k) for k in (0.02, .3 * L, .6 * L, L * .93))]; [t.add('body', s if q > 0 else mirror(s)) for s in stroke(pts, .36, INK, 9, 5, .5, (1, .2, 0), 2, (.5, 1, .8, .3), i)]
# folded head
HR = [(-3.6, 9.4, 6.9, 1.4), (-4.7, 10.2, 6.6, 2.25), (-5.9, 9.7, 6.9, 1.9), (-6.8, 8.7, 7.2, 1.15), (-7.9, 8.3, 7.3, .85)]; t.add('head', facets([[Vector((x * w, low + (top - low) * u, z)) for x, u in ((0, 1), (.7, .9), (1, .45), (.62, 0), (-.62, 0), (-1, .45), (-.7, .9))] for z, top, low, w in HR[::-1]])); t.add('head', plate([(-.55, .35), (.55, .35), (0, -.42)], .5, RED, rot(-10, 0, 0), (0, 8.1, -7.95), .3))
JR = [(-4.6, 6.9, 5.9, 1.2), (-6.0, 6.9, 6.0, 1.05), (-7.4, 6.9, 6.3, .7)]; t.add('jaw', facets([[Vector((x * w, low + (top - low) * u, z)) for x, u in ((.9, 1), (1, .5), (.5, 0), (-.5, 0), (-1, .5), (-.9, 1))] for z, top, low, w in JR[::-1]])); t.add('jaw', box((0, 6.93, -6.1), (1.3, .1, 2.4), RED))
for q in (1, -1):
    h = lambda sh, mt='m': t.add('head', sh if q > 0 else mirror(sh), mt)
    h(plate([(-.75, -.08), (-.1, .22), (.8, .55), (.6, -.05), (0, -.3), (-.55, -.26)], .3, '#0a0910', rot(-22, -30, 0), (1.12, 9.0, -6.25))); h(plate([(-.45, -.04), (0, .14), (.52, .34), (.4, 0), (0, -.17), (-.35, -.15)], .3, REDG, rot(-22, -30, 0), (1.13, 9.0, -6.36)), 'g'); [h(s) for s in stroke([(.2, 9.55, -6.25), (1.0, 9.95, -5.9), (2.0, 10.1, -4.9)], .3, INK, 7, 5, .6, V3, 2)]
    for i in range(3): [h(s) for s in stroke([(2.0 - .1 * i, 8.9 - .7 * i, -5.6), (2.35 - .15 * i, 8.7 - .75 * i, -4.9), (2.2 - .2 * i, 8.4 - .7 * i, -4.0)], .24, INK, 5, 5, .5, (1, 0, 0), 1)]
    [h(tube([(.75, 7.9 - .2 * i, -7.5), (2.2, 8.2 - .45 * i, -7.9), (3.6, 8.1 - .8 * i, -7.4)], [.07, .06, .01], INK, 4, 5)) for i in range(3)]; h(spike((.55, 7.4, -7.45), (.6, 6.5, -7.5), .24, '#fffaf0', (0, 0, 0), .8, 4, 2, V3, 1)); [h(spike((.95 + .1 * i, 7.35, -6.7 + .6 * i), (1.0 + .1 * i, 6.95, -6.7 + .6 * i), .18, '#fffaf0', (0, 0, 0), .8, 4, 1, V3, 1)) for i in range(2)]; t.add('jaw', spike((q * .5, 6.85, -7.1), (q * .5, 7.6, -7.2), .2, '#fffaf0', (0, 0, 0), .8, 4, 2, V3, 1))
[t.add('head', s) for x in (0,) for s in stroke([(0, 10.25, -4.6), (0, 10.0, -5.8), (0, 9.2, -6.6)], .3, INK, 6, 5, .5, (1, 0, 0), 0)]; [t.add('head', s) for y, w in ((9.95, .95), (9.45, .75)) for s in [tube([(-w, y, -5.75 - (9.95 - y) * .9), (0, y + .12, -5.98 - (9.95 - y) * .9), (w, y, -5.75 - (9.95 - y) * .9)], [.04, .15, .04], INK, 5, 4, .7)]]
t.add2('ear', facets([[Vector(v) for v in r] for r in (((.7, 9.7, -4.4), (2.1, 9.4, -4.2), (1.6, 9.5, -5.0)), ((1.5, 11.3, -4.5), (1.75, 11.25, -4.45), (1.65, 11.25, -4.65)))])); t.add2('ear', plate([(-.35, -.35), (.4, -.35), (.12, .65)], .12, RED, rot(-12, -24, -8), (1.45, 10.1, -4.95)))
# legs: folded sleeves of paper with striped cuffs
def limb(sg, a, c, w0, w1, k=1.0):
    a, c = Vector(a), Vector(c); t.add2(sg, facets([[Vector((p.x + x * w, p.y, p.z + z * w * 1.25)) for x, z in ((-.9, -.6), (0, -1), (.9, -.6), (.9, .6), (0, 1), (-.9, .6))] for p, w in ((a, w0 * .55), (a.lerp(c, .3), w0), (a.lerp(c, .68), (w0 + w1) * .46), (c, w1))]))
for nm, z, kz, fz in (('F', -2.7, -3.75, -2.9), ('B', 3.2, 4.0, 3.3)):
    limb('leg' + nm, (1.35, 7.1, z), (1.75, 2.9, kz), 1.1, .56); t.add2('shin' + nm, facets([[Vector((p.x + x * w, p.y, p.z + z_ * w * 1.25)) for x, z_ in ((-.9, -.6), (0, -1), (.9, -.6), (.9, .6), (0, 1), (-.9, .6))] for p, w in ((Vector((1.75, 3.2, kz)), .54), (Vector((1.75, .5, fz)), .56))])); t.add2('shin' + nm, facets([[Vector((1.75 + x * w, y, fz - .35 + z_ * d)) for x, z_ in ((-1, -.5), (-.4, -1), (.4, -1), (1, -.5), (.9, .7), (-.9, .7))] for y, w, d in ((0, .9, 1.35), (.6, .82, 1.15), (1.0, .5, .7))]))
    [t.add2('shin' + nm, spike((1.75 + d, .35, fz - 1.4), (1.75 + d * 1.1, .02, fz - 2.0), .16, INK, (0, .1, 0), 1, 4, 2, (1, 0, 0))) for d in (-.45, 0, .45)]; [t.add2('leg' + nm, tube([(1.62 + .1 * u, 6.2 - 2.6 * u, z + (kz - z) * u - w_ * 1.3), (1.62 + .1 * u + w_, 6.0 - 2.6 * u, z + (kz - z) * u - .1), (1.6 + .1 * u, 5.7 - 2.6 * u, z + (kz - z) * u + w_ * 1.25)], [.03, .2, .05], INK, 5, 6, .6, (1, 0, 0))) for u, w_ in ((.12, 1.02), (.45, 1.06), (.8, .8))]; t.add2('shin' + nm, tube([(1.75, 1.8, (fz + kz) / 2 - .76), (2.34, 1.75, (fz + kz) / 2), (1.75, 1.7, (fz + kz) / 2 + .76)], [.04, .17, .05], INK, 5, 6, .6, (1, 0, 0)))
# a tail like a paper streamer, folded back and forth
def streamer(sg, pts, w, cols):
    for i, (p, q_) in enumerate(zip(pts, pts[1:])): t.add(sg, box(tuple((Vector(p) + Vector(q_)) / 2), (w * (1 - .05 * i), (Vector(q_) - Vector(p)).length + .1, .16), cols[i % 2], along(Vector(q_) - Vector(p))))
streamer('tail', [(0, 7.2, 4.4), (0, 7.0, 6.2), (0, 8.4, 5.7), (0, 8.4, 7.4), (0, 9.8, 6.8)], 1.3, (fold, INK)); streamer('tailB', [(0, 9.8, 6.8), (0, 9.9, 8.3), (0, 11.2, 7.6), (0, 11.4, 9.0), (0, 12.6, 8.3)], 1.05, (fold, INK)); t.add('tailB', plate([(-.6, 0), (.6, 0), (0, 1.5)], .3, INK, rot(-14, 0, 0), (0, 12.5, 8.35), .3))
out['PaperTiger'] = t

# ------------------------------------------------------------------ Stamp Lion: hops down the road and approves of everything he lands on
l = Asset('StampLion').seg('print', (0, 0, 0)).seg('block', (0, 0, 0)).seg('lion', (0, 7.0, .4), 'block').seg('head', (0, 9.6, -1.2), 'lion').seg('jaw', (0, 9.2, -2.6), 'head').seg2('mitt', (1.7, 7.6, -1.6), 'lion').seg('tail', (0, 8.2, 2.6), 'lion').seg('cord', (3.3, 6.2, -3.3), 'block')
stone = lambda p, n: mix(RED(p, n), mix(rgb('#c9a890'), rgb('#fff2e0'), .5 + .42 * n[1] - .1 * n[2]), smooth(1.2, 5.6, p[1] + 1.1 * noise.noise(Vector((p[0] * .5, p[1] * .4, p[2] * .5)))))
bk = box((0, 3.6, 0), (6.2, 6.0, 6.2), stone, None, .5); bmesh.ops.subdivide_edges(bk.bm, edges=bk.bm.edges[:], cuts=5, use_grid_fill=True); l.add('block', bk); l.add('block', box((0, .36, 0), (5.9, .7, 5.9), RED, None, .12)); [l.add('block', box((0, y, 0), (6.5, .34, 6.5), INK, None, .12)) for y in (6.35,)]
for a in (0, 90, -90, 180): m_ = rot(0, a, 0); adds(l, 'block', chop(tuple(m_ @ Vector((0, 3.7, -3.12))), 3.3, m_, abs(a) // 90, .05, RED, PAPER))
adds(l, 'print', [box((0, .06, 0), (6.6, .1, 6.6), RED, None, .05), *[box((x * 1.7, .13, z * 1.7), (w * 1.7, .06, h * 1.7), PAPER) for x, z, w, h in MARKS[0]]])
fur_ = lambda p, n: mix(rgb('#b8a898'), rgb('#fff6e8'), .5 + .44 * n[1] - .14 * n[2]); l.add('lion', blob([ball((0, 8.2, .8), (2.2, 1.7, 2.5), fur_), ball((0, 8.7, -.8), (1.8, 1.6, 1.4), fur_), ball((1.6, 7.6, 1.8), (1.1, 1.2, 1.4), fur_), ball((-1.6, 7.6, 1.8), (1.1, 1.2, 1.4), fur_)], .24, 620, 4)); [l.add('lion', blob([ball((q * 1.9, 6.95, .6), (.75, .55, 1.0), fur_)], .16, 90, 2)) for q in (1, -1)]
l.add2('mitt', tube([(1.5, 8.2, -1.2), (1.8, 7.4, -2.2), (1.7, 6.95, -2.7)], [.8, .66, .5], fur_, 8, 5)); l.add2('mitt', ball((1.7, 6.95, -2.9), (.78, .5, .8), fur_, sub=2)); [l.add2('mitt', ball((1.7 + d, 6.85, -3.6), (.2, .2, .22), INK, sub=1)) for d in (-.4, 0, .4)]
l.add('head', blob([ball((0, 10.6, -1.8), (2.0, 1.75, 1.7), fur_), ball((0, 10.0, -3.0), (1.35, .8, .9), fur_), ball((.8, 11.3, -2.9), (.7, .4, .5), fur_), ball((-.8, 11.3, -2.9), (.7, .4, .5), fur_)], .18, 700, 3)); l.add('head', ball((0, 10.45, -3.85), (.6, .42, .36), INK, sub=2))
def curl(c, r, m): # one lock of the mane, wound up like a snail
    return tube([Vector(c) + m @ Vector((math.cos(k * .9) * r * (1 - k * .085), math.sin(k * .9) * r * (1 - k * .085), -.06 * k * r)) for k in range(10)], [r * .3 - .022 * k * r for k in range(10)], INK, 5, 13, 1, tuple(m @ Vector((0, 0, 1))))
for i in range(9):
    a = math.radians(-125 + 31.25 * i); l.add('head', curl((math.sin(a) * 2.35, 10.7 + math.cos(a) * 2.25, -1.55), .8, rot(0, -math.degrees(math.sin(a)) * .5, 0))); a2 = math.radians(-105 + 26 * i); i < 9 and l.add('head', ball((math.sin(a2) * 2.35, 10.6 + math.cos(a2) * 2.15, -.4), .82, GREY, sub=1, hard=80))
for q in (1, -1):
    h = lambda sh, mt='m': l.add('head', sh if q > 0 else mirror(sh), mt)
    h(ball((.82, 10.95, -3.2), (.52, .52, .3), PAPER, sub=2)); h(ball((.76, 10.9, -3.45), (.24, .28, .14), '#0a0910', sub=1)); h(ball((.84, 11.02, -3.56), .07, '#ffffff', sub=1), 'g'); [h(s) for s in stroke([(.2, 11.45, -3.35), (.85, 11.85, -3.2), (1.6, 11.8, -2.6)], .24, INK, 6, 5, .7, V3, 2)]; h(tube([(.1, 9.85, -3.9), (.7, 9.7, -3.75), (1.25, 10.1, -3.2)], [.09, .13, .05], INK, 5, 5)); h(spike((.75, 9.75, -3.6), (.8, 9.15, -3.7), .19, '#fffaf0', (0, 0, 0), 1, 5, 2, V3))
adds(l, 'jaw', [blob([ball((0, 9.15, -2.8), (1.15, .45, .95), fur_)], .14, 120, 2), strip([(0, 9.5, -2.6), (0, 9.45, -3.7), (0, 8.7, -4.3), (0, 8.3, -4.2)], [.6, .75, .7, .3], .16, RED, (1, 0, 0), 8), tube([(0, 8.95, -3.3), (0, 8.3, -3.6), (0, 7.8, -3.3)], [.5, .4, .03], INK, 7, 5, .7, (1, 0, 0))])
for d, L in ((-22, 2.6), (0, 3.6), (22, 2.6)): adds(l, 'tail', stroke([(0, 8.0, 2.8), (math.sin(math.radians(d)) * L * .5, 9.4, 4.0), (math.sin(math.radians(d)) * L, 8.4 + L, 4.0)], .62, INK if d else GREY, 8, 6, .6, V3, 3))
adds(l, 'cord', [tube([(-3.3, 6.35, -2.6), (-1.6, 6.0, -3.5), (0, 6.2, -3.4), (1.6, 6.0, -3.5), (3.3, 6.35, -2.6)], [.16] * 5, RED, 5, 10), ball((3.3, 6.0, -3.3), .4, RED, sub=1), tube([(3.35, 5.8, -3.35), (3.4, 4.9, -3.4), (3.4, 3.7, -3.4)], [.14, .36, .2], RED, 7, 4, 1, V3), ring(.24, .1, INK, (3.36, 5.4, -3.37), None, 9, 4)])
out['StampLion'] = l
finish(out, dict(Blot=12, PaperTiger=15, StampLion=15), sys.argv, (.62, .58, .52))
