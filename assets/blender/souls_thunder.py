"""The Thunder God's soul: seven storm drums round a dark cloud with lightning shut inside. One drum for each rarity.
Segments as in souls.py (core, s* = pieces of the cloud, d1 = fixed) and its own: b1..b7 = drums, f1..f7 = their lit
skins (SoulOpening lights f* with the rarity), mallet = what beats
them (an s would make it a piece of the cloud). fx/worldbosses/SoulThunder moves them.
blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_thunder.py [-- look]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
from world_kit import *
fresh(); W = '#ffffff'
N, RING = 7, 3.25
LACQ = two('#4a1468', '#b445d8'); SKIN = two('#3d3560', '#6a6096')
storm = lambda p, n: mix(mix(rgb('#33265e'), rgb('#8f82cc'), .5 + .5 * n[1]), rgb('#f4f0ff'), smooth(.1, 1.0, n[1] * .75 + p[1] * .22))

s = Asset('SoulThunder').seg('core', (0, 0, 0)).seg('d1', (0, 0, 0)).seg('mallet', (0, 0, -3.4))
# The light inside: a ball with a bolt through it, so it reads as lightning as soon as the cloud opens
s.add('core', ball((0, 0, 0), (1.0, 1.0, .95), W, sub=2, hard=10), 'g')
# The cloud: fat puffs all round, each a piece of its own, with narrow gaps the light shows through
PUFF = []
for lat, n, off in ((-62, 3, 20), (-20, 6, 0), (22, 6, 30), (64, 3, 50)):
    for i in range(n):
        a, b = math.radians(i / n * 360 + off), math.radians(lat); PUFF.append((Vector((math.cos(b) * math.cos(a), math.sin(b), math.cos(b) * math.sin(a))), .84 + .1 * math.sin(i * 2.4 + lat)))
for i, (d, r) in enumerate(PUFF):
    c = d * 1.14; q = d.rotation_difference(Vector((0, 1, 0))).inverted().to_matrix(); nm = f's{i + 1}'; s.seg(nm, tuple(c)); t = [q @ Vector((math.cos(k) * .5, .1, math.sin(k) * .5)) for k in (0.4, 2.5, 4.6)]
    s.add(nm, blob([ball(c, (r * .84, r * .74, r * .84), storm)] + [ball(c + v * r, r * .47, storm) for v in t], .13, 190, relax=3))

# The hoop with a flame-shaped knot at the foot
ang = lambda i: math.radians((i - (N - 1) / 2) * 45); on = lambda a, r=RING, z=.35: Vector((math.sin(a) * r, math.cos(a) * r, z)); end = 3 * math.radians(45)
s.add('d1', tube([on(-end - .2 + (2 * end + .4) * i / 20) for i in range(21)], [.17] * 5, gold, 7, 40, 1, (0, 0, 1)))
for k in (1, -1): s.add('d1', tube([on(k * (end + .18)), on(k * (end + .36), RING - .05), on(k * (end + .46), RING - .65), on(k * (end + .26), RING - .95), on(k * (end + .16), RING - .6)], [.17, .2, .19, .14, .02], gold, 7, 12, 1, (0, 0, 1)))
# Drums face the camera; the bolt on each stays dark and shows black against the lit skin
face_ = rot(-90, 0, 0); bolt = [(-.55, 3.0), (1.5, 3.0), (.55, .75), (1.85, .75), (-1.0, -3.4), (-.25, -.5), (-1.7, -.5)]
for i in range(N):
    c = on(-ang(i), RING, 0); nm = f'b{i + 1}'; s.seg(nm, tuple(c)); s.seg(f'f{i + 1}', tuple(c), nm); at = tuple(c)
    s.add(nm, lathe([(.78, -.62), (.98, -.3), (1.03, 0), (.98, .3), (.87, .52)], LACQ, 16, at, face_, 30))
    for z in (-.5, .5): s.add(nm, lathe([(.84, z - .1), (1.0, z - .08), (1.0, z + .08), (.86, z + .1)], gold, 16, at, face_, 30))
    s.add(nm, lathe([(.85, .5), (.83, .64), (.02, .64)], SKIN, 16, at, face_, 30)); s.add(f'f{i + 1}', lathe([(.77, .62), (.75, .7), (.02, .705)], W, 16, at, face_, 30), 'g')
    s.add(nm, plate([(x * .17, y * .17) for x, y in bolt], .12, '#1b0f3a', None, tuple(c + Vector((0, 0, -.73)))))
# The mallet, drawn at the middle and standing up; the scene carries it from drum to drum
s.add('mallet', tube([(0, -.2, -3.4), (0, 1.5, -3.4)], [.13, .16], two('#7a1420', '#ff5a3c'), 7, 3, 1, (0, 0, 1))); s.add('mallet', ball((0, -.35, -3.4), .42, gold, sub=2)); s.add('mallet', ring(.43, .07, two('#4a1468', '#b445d8'), (0, -.35, -3.4), None, 12, 5)); s.add('mallet', ball((0, 1.6, -3.4), .24, gold, sub=1))

if __name__ == '__main__':
    look = 'look' in sys.argv; fresh(); s.bake()
    if not look: s.export()
    P = np.concatenate([m['V'] for m in s.meshes]); print('SoulThunder', s.tris(), 'tris', len(s.meshes), 'meshes; low', P.min(0).round(1), 'high', P.max(0).round(1))
    whole = [m for m in s.meshes if m['seg'] != 'mallet']; dark = lambda n: [m for m in whole if not (m['seg'][0] == 'f' and int(m['seg'][1:]) > n)]
    def moved(m, k): v = Vector(s.segs[m['seg']]['pivot']); return dict(m, V=np.array([Vector(q) + (v.normalized() * k if m['seg'][0] == 's' else Vector()) for q in m['V']]))
    s.meshes = dark(2); s.to_scene((9.6, 4.6, 0)); turn = rot(0, 34, 0); s.meshes = [dict(m, V=np.array([turn @ Vector(v) for v in m['V']])) for m in dark(4)]; s.to_scene((-.3, 4.6, 0)); s.meshes = [moved(m, .75) for m in dark(7)]; s.to_scene((-10.4, 4.6, 0))
    render(ROOT / 'assets/preview/soul_thunder.png', (-.4, 6.2, -44), (-.4, 4.6, 0), lens=50, size=(1000, 400), ground=False)
