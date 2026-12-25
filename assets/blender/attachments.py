"""Pictures of the weapon attachments. Writes assets/ui/attachments/*.png; assets/ui/attachments.py packs them.
   blender -b -P assets/blender/attachments.py [-- OniHorn GoldToad]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
OUT = pathlib.Path(__file__).resolve().parents[1] / 'ui/attachments'
WANT = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
def two(low, high, bias=.5): return lambda p, n: mix(rgb(low), rgb(high), bias + .5 * n[1] - .12 * n[2])
gold, red = two('#b86a10', '#ffe98a'), two('#8e1222', '#ff5546')
def icon(name, build, span, cam=(-4, 4, -14), look=(0, 0, 0)):
    if WANT and name not in WANT: return
    fresh(); a = Asset(name).seg('a', (0, 0, 0)); build(lambda shape, mat='m': a.add('a', shape, mat)); a.bake().to_scene()
    sc = bpy.context.scene; sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
    render(OUT / f'{name}.png', cam, look, ortho=span, size=(512, 512), ground=False)

def horn(add):
    path = [(-1.5, -2.5, 0), (-1.75, -.6, 0), (-.9, 1.3, 0), (.9, 2.5, 0), (2.5, 2.7, 0)]
    shade = lambda p, n: mix(mix(rgb('#7a0f22'), rgb('#ff5a3c'), smooth(-2.6, .6, p[1])), rgb('#fff3cf'), smooth(.2, 2.6, p[0] + .35 * p[1]))
    add(tube(path, [1.35, 1.2, .95, .55, .04], shade, 14, 26))
    P = catmull(path, 26)
    for i, r in ((8, 1.2), (11, 1.1), (14, .94), (17, .76)):
        t = (P[i + 1] - P[i - 1]).normalized(); q = Vector((0, 1, 0)).rotation_difference(t).to_matrix()
        add(ring(r, .11, '#5a0c1c', P[i], q, 22, 6))
    add(lathe([(1.5, -.55), (1.72, -.4), (1.72, .3), (1.5, .45), (.1, .46)], gold, 22, (-1.48, -2.55, 0)))
    for t in (-.9, 0, .9): add(ball((-1.48 + 1.6 * math.sin(t), -2.6, -1.6 * math.cos(t)), .27, '#28e0b4'), 'g')

def toad(add):
    skin = lambda p, n: mix(rgb('#c25a00'), rgb('#ffcf2e'), .5 + .5 * n[1] + .1 * p[1])
    add(blob([ball((0, -.9, .3), (2.35, 1.55, 1.9), skin), ball((0, .25, -.55), (1.75, 1.15, 1.35), skin), ball((-1, 1.2, -.7), .62, skin), ball((1, 1.2, -.7), .62, skin),
              ball((-2.05, -1.75, -.5), (.85, .7, 1.1), skin), ball((2.05, -1.75, -.5), (.85, .7, 1.1), skin)], .13, 3200, 5))
    for s in (-1, 1):
        add(ball((s * 1.05, 1.28, -1.12), .42, '#fff8dc')); add(ball((s * 1.07, 1.27, -1.42), .22, '#2a0f1e'))
        for k in range(3): add(tube([(s * 2.05, -2.0, -1.2), (s * (1.65 + .42 * k), -2.25, -1.75)], [.24, .2], skin, 8, 4))
    for x, y in ((-1.5, -.1), (1.55, -.05), (0, .95)): add(ball((x, y, -1.05 if y < .5 else -1.3), .17, '#fff0a0'))
    M = rot(90, 0, 0); at = (0, -.75, -2.05)
    add(tube([(-1.25, -.05, -1.62), (0, -.35, -1.95), (1.25, -.05, -1.62)], [.07, .09, .07], '#7a3606', 6, 10))
    add(lathe([(.02, -.16), (.95, -.16), (1.12, -.05), (1.12, .1), (.95, .18), (.02, .18)], two('#ff9d0a', '#ffe14a'), 24, at, M, 25)); add(box((0, -.75, -2.25), (.46, .46, .12), '#7a3c08'))

def feather(add):
    edge = lambda p, n: mix(mix(rgb('#e02a1c'), rgb('#ff8a1e'), smooth(-2.2, .8, p[1])), rgb('#ffe066'), smooth(.6, 3.0, p[1]))
    def outline(k):
        right = [(.12, -1.7), (.75, -1.45), (.62, -1.05), (1.15, -.65), (.98, -.15), (1.45, .35), (1.2, .85), (1.4, 1.45), (1.0, 1.8), (.85, 2.55), (.1, 3.3)]
        return [(x * k, y) for x, y in right] + [(-x * k, y) for x, y in reversed(right[:-1])]
    T = rot(0, 0, -24)
    add(plate(outline(1.2), .5, edge, T, (0, 0, 0), .55))
    add(plate([(x * .62, y * .72 + .35) for x, y in outline(1.0)], .3, '#ffd23a', T, (0, 0, -.3), .5))
    add(ball(tuple(T @ Vector((0, 1.0, -.55))), (.55, .68, .18), '#18c8a8', T), 'g'); add(ball(tuple(T @ Vector((0, 1.0, -.7))), (.26, .34, .14), '#0c2f66', T))
    add(tube([tuple(T @ Vector(v)) for v in ((0, 2.6, -.4), (0, 0, -.42), (0, -1.7, -.3), (-.2, -3.3, 0))], [.03, .1, .14, .09], gold, 8, 14))
    for s, y in ((-1, -1.75), (1, -1.95)): add(tube([tuple(T @ Vector(v)) for v in ((0, y, 0), (s * .7, y - .15, 0), (s * .95, y - .75, 0))], [.16, .22, .02], '#ff7a22', 8, 8))

def crane(add):
    M = rot(90, 0, 0); c = (0, .75, 0)
    add(lathe([(.02, -.25), (2.2, -.25), (2.5, -.42), (2.75, -.3), (2.75, .3), (.02, .32)], gold, 36, c, M, 30))
    add(lathe([(.02, -.33), (2.15, -.3)], lambda p, n: mix(rgb('#3d8fd8'), rgb('#d8fbff'), smooth(-1.6, 2.6, p[1] - .5 * p[0])), 36, c, M), 'c')
    white, black = '#ffffff', '#26285c'
    add(plate([(-.25, -.1), (.35, .15), (1.75, 1.75), (.9, 1.6), (.2, 1.25), (-.2, .7)], .16, white, None, (0, .55, -.5)))
    add(plate([(.1, -.1), (-.35, .2), (-1.6, 1.45), (-.95, 1.45), (-.15, .95)], .16, '#d9ecff', None, (0, .5, -.46)))
    add(ball((0, .35, -.52), (.42, .72, .2), white, rot(0, 0, 25))); add(tube([(-.25, .15, -.5), (-.75, .0, -.52), (-.85, .5, -.52), (-1.3, .55, -.52)], [.2, .13, .12, .13], white, 8, 12))
    add(ball((-1.32, .63, -.55), (.2, .1, .1), '#ff4a45')); add(tube([(-1.4, .55, -.52), (-1.95, .4, -.52)], [.1, .01], '#ffb52e', 6, 4))
    add(tube([(.25, -.15, -.5), (.65, -.75, -.5), (.95, -1.0, -.5)], [.09, .06, .04], black, 6, 6)); add(plate([(.2, 0), (.95, -.3), (.55, -.55), (.1, -.35)], .14, black, None, (0, .1, -.46)))
    add(lathe([(.34, 0), (.42, -.5), (.3, -1.5), (.45, -1.75), (.02, -1.95)], red, 16, (0, -1.95, 0)))
    add(ball((0, -2.15, -.05), (.6, .32, .5), gold))

def cat(add):
    w = lambda p, n: mix(rgb('#c9b4c8'), rgb('#ffffff'), .62 + .4 * n[1] - .15 * n[2])
    add(blob([ball((0, -1.7, .1), (1.6, 1.45, 1.35), w), ball((0, .85, 0), (1.75, 1.4, 1.35), w), ball((-1.1, -2.75, -.6), (.6, .4, .75), w), ball((1.1, -2.75, -.6), (.6, .4, .75), w),
              tube([(1.35, -1.1, -.3), (2.15, -.4, -.55), (2.3, .7, -.65), (2.2, 1.35, -.75)], [.55, .5, .46, .56], w, 10, 12)], .13, 3400, 5))
    for s in (-1, 1):
        ear = [(s * .55, 1.85), (s * 1.65, 1.35), (s * 1.6, 3.0)]
        add(plate(ear if s > 0 else ear[::-1], .55, w)); add(plate([(s * .85, 1.95), (s * 1.42, 1.7), (s * 1.42, 2.6)], .12, '#ff7a8c', None, (0, 0, -.3)))
        add(tube([(s * 1.0, .95, -1.25), (s * .68, 1.2, -1.36), (s * .36, .95, -1.4)], [.07, .1, .07], '#2a0f1e', 7, 8))
        for k in (0, 1): add(tube([(s * 1.1, .52 - .24 * k, -1.2), (s * 1.75, .55 - .36 * k, -1.05)], [.04, .02], '#2a0f1e', 5, 3))
        add(ball((s * 1.12, .55, -1.12), (.26, .18, .12), '#ffa0a8'))
    add(ball((0, .68, -1.42), (.17, .12, .1), '#ff5a70'))
    for s in (-1, 1): add(tube([(0, .55, -1.42), (s * .2, .36, -1.4), (s * .4, .46, -1.36)], [.05, .06, .04], '#2a0f1e', 6, 6))
    add(ring(1.32, .2, red, (0, -.45, -.02), None, 28, 8)); add(ball((0, -.7, -1.42), .36, gold))
    add(ball((2.2, 1.3, -1.25), (.3, .24, .12), '#ffa0a8'))
    M = rot(90, 0, 0); add(lathe([(.02, -.14), (.72, -.14), (.88, 0), (.72, .14), (.02, .14)], two('#d98a10', '#fff2a8'), 24, (-.55, -1.95, -1.6), M, 25)); add(box((-.55, -1.95, -1.78), (.34, .34, .1), '#7a3c08'))

def drum(add):
    M = rot(90, 0, 0)
    add(lathe([(2.35, -1.0), (2.75, -.45), (2.85, .2), (2.7, .9), (.02, .95)], red, 32, (0, 0, 0), M, 40))
    add(lathe([(.02, -1.12), (2.2, -1.1), (2.42, -.98)], lambda p, n: mix(rgb('#e8cf9c'), rgb('#fff8e0'), .5 + .16 * p[1]), 32, (0, 0, 0), M))
    add(ring(2.42, .19, gold, (0, 0, -1.02), M, 34, 8))
    for i in range(12):
        t = i * math.tau / 12; add(ball((math.cos(t) * 2.68, math.sin(t) * 2.68, -.62), .17, '#ffe07a', sub=1))
    for i in range(3):
        t = i * math.tau / 3 + .5; at = lambda r, d: (math.cos(t + d) * r, math.sin(t + d) * r, -1.16)
        add(tube([at(.92, 0), at(1.35, .5), at(1.62, 1.05), at(1.72, 1.6)], [.55, .42, .22, .02], '#3a2fb0', 10, 12, .35, (0, 0, 1)))
    # three slabs each, so the zigzag stays sharp
    for x, y, k, tilt in ((2.3, 1.9, 1.05, -14), (-2.3, -1.9, .95, -14)):
        T = rot(0, 0, tilt)
        for part in ([(.05, 1.75), (1.0, 1.75), (.35, .2), (-.75, .2)], [(-.75, .3), (.95, .3), (.6, -.3), (-.3, -.3)], [(-.1, -.2), (.85, -.2), (-.75, -2.0)]):
            add(plate([(a * k, b * k) for a, b in part], .36, two('#ff9a10', '#ffe838', .8), T, (x, y, -1.75)))

def mask(add):
    face = lambda p, n: mix(rgb('#86101f'), rgb('#ff4f3e'), .5 + .45 * n[1] - .12 * n[2])
    add(blob([ball((0, .2, .3), (2.05, 2.1, 1.1), face), ball((0, -1.35, .15), (1.45, 1.1, 1.0), face), ball((-1.05, -.35, -.55), (.7, .55, .5), face), ball((1.05, -.35, -.55), (.7, .55, .5), face),
              ball((0, -.2, -.95), (.42, .6, .5), face), tube([(-1.7, 1.35, -.45), (-.85, .95, -.85), (-.2, .55, -.9)], [.3, .38, .3], face, 8, 8), tube([(1.7, 1.35, -.45), (.85, .95, -.85), (.2, .55, -.9)], [.3, .38, .3], face, 8, 8)], .12, 3400, 4))
    ivory = lambda p, n: mix(rgb('#ffcf7a'), rgb('#fffbe8'), smooth(1.4, 3.4, p[1]))
    for s in (-1, 1):
        add(tube([(s * 1.05, 1.6, -.1), (s * 1.75, 2.3, -.25), (s * 1.75, 3.35, -.3)], [.46, .36, .03], ivory, 10, 12)); add(ring(.48, .13, gold, (s * 1.12, 1.68, -.12), rot(0, 0, -s * 40), 16, 6))
        add(ball((s * .85, .35, -.88), (.46, .27, .22), '#ffe45a', rot(0, 0, s * 16)), 'g'); add(ball((s * .78, .33, -1.08), (.13, .2, .08), '#2a0610'))
        add(tube([(s * .62, -1.62, -.98), (s * .72, -.95, -1.2)], [.2, .02], '#fffbe8', 8, 5)); add(tube([(s * 1.55, 1.75, -.6), (s * .9, 1.55, -.98), (s * .35, 1.05, -1.1)], [.03, .2, .06], '#2a0a1c', 7, 8, .6))
    add(ball((0, -1.35, -.88), (.98, .42, .22), '#30040f'))
    for x in (-.32, 0, .32): add(box((x, -1.17, -1.08), (.28, .26, .12), '#fffbe8', bevel=.04))
    add(ball((0, 1.35, -.82), (.26, .34, .16), '#28e0b4'), 'g')

def pearl(add):
    add(ball((0, .25, 0), 1.75, lambda p, n: mix(rgb('#1c6cf0'), rgb('#c8fff4'), .45 + .4 * n[1] - .25 * n[0]), sub=3), 'c')
    add(ball((-.75, 1.0, -1.35), (.42, .28, .2), '#ffffff', rot(0, 0, 35)), 'g')
    claw = two('#a85a0c', '#ffe27a')
    for t in (-150, -90, -30, 90):
        a = math.radians(t); o = lambda r, y: (math.cos(a) * r, y, math.sin(a) * r)
        add(tube([o(.7, -2.35), o(1.75, -1.75), o(2.15, -.5), o(1.75, .55)], [.42, .4, .32, .22], claw, 9, 14)); add(tube([o(1.8, .4), o(1.6, .95), o(1.2, 1.3)], [.23, .16, .02], '#fff6da', 8, 7))
    add(lathe([(.02, -3.05), (1.2, -3.0), (1.35, -2.75), (.95, -2.45), (.9, -2.1), (.02, -1.9)], claw, 20))
    flame = lambda p, n: mix(rgb('#0fa890'), rgb('#7dffdc'), smooth(.8, 3.2, p[1]))
    for x, h, b in ((0, 3.35, .15), (-1.35, 2.7, -.35), (1.35, 2.7, .35)): add(tube([(x * .8, 1.35, .7), (x * 1.15, 2.05, .6), (x + b, h, .5)], [.62, .42, .02], flame, 9, 10))

icon('OniHorn', horn, 7.6, look=(.3, .1, 0))
icon('GoldToad', toad, 6.6, cam=(-4, 5, -14), look=(0, -.4, 0))
icon('PhoenixFeather', feather, 7.8, cam=(-2, 2, -14), look=(0, 0, 0))
icon('CraneMirror', crane, 8.2, cam=(-3, 2.5, -14), look=(0, -.2, 0))
icon('LuckyCat', cat, 7.4, look=(.2, 0, 0))
icon('ThunderDrum', drum, 8.8, cam=(-5, 4, -14))
icon('DemonMask', mask, 7.2, cam=(-4, 2, -14), look=(0, .4, 0))
icon('DragonPearl', pearl, 7.6, cam=(-4, 4, -14), look=(0, .1, 0))
