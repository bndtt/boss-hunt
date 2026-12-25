"""The Phoenix's soul: a cold egg in a nest of ash.   blender -b --factory-startup --python-exit-code 1 -P assets/blender/souls_phoenix.py [-- look]
The shell (s0..) is painted almost white: fx/worldbosses/SoulPhoenix colours it, from cold black to white-hot. f1..f7 are the
flames that stand up round it, one for each rarity; under each lies a charred feather (d1)."""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
from parts import *
from world_kit import *
fresh(); W = '#ffffff'
s = Asset('SoulPhoenix').seg('core', (0, 0, 0)).seg('d1', (0, 0, 0)).seg('d2', (0, 0, 0))
ASH = lambda p, n: mix(rgb('#3a3440'), rgb('#8d8492'), .5 + .5 * n[1] + .12 * math.sin(p[0] * 7) * math.sin(p[2] * 6)); CHAR = two('#1d1620', '#5a4a58')

# The egg, cut into shards. Rows of small flames run round it, like down.
prof = [(.02, -2.05), (.75, -1.93), (1.35, -1.55), (1.75, -.95), (1.9, -.25), (1.82, .5), (1.55, 1.25), (1.15, 1.9), (.65, 2.4), (.02, 2.62)]
P = catmull([(r, h, 0) for r, h in prof], 22); egg = lathe([(max(.02, q.x), q.y) for q in P], W, 26, hard=60).bm
def shell(p, n, i):
    a = (math.atan2(p[2], p[0]) / math.tau * 9) % 1; y = p[1] + .42 * abs(a * 2 - 1); k = (y / .62) % 1
    return mix(rgb('#8f8a96'), rgb('#ffffff'), .35 + .3 * n[1] + .55 * smooth(0, .8, k) + .05 * (i % 3))
def cut(bm, n, seed, gap):
    """Shards around random seeds near the surface, each with the light of the inside on its cut faces."""
    rnd = random.Random(seed); tree = BVHTree.FromBMesh(bm); pts = [Vector(R(v.co)) for v in bm.verts]; seeds = []; tries = 0
    while len(seeds) < n and tries < 9000:
        tries += 1; c = rnd.choice(pts) * rnd.uniform(.74, .9)
        if all((c - q).length > gap for q in seeds): seeds.append(c)
    k = 0
    for i, c in enumerate(seeds):
        b = bm.copy()
        for j, o in enumerate(seeds):
            if i == j or not b.verts: continue
            bmesh.ops.bisect_plane(b, geom=b.verts[:] + b.edges[:] + b.faces[:], plane_co=B((c + o) / 2), plane_no=B(o - c), clear_outer=True)
            open_ = [e for e in b.edges if len(e.link_faces) < 2]
            if open_: bmesh.ops.holes_fill(b, edges=open_, sides=0)
        if len(b.verts) < 4: continue
        bmesh.ops.recalc_face_normals(b, faces=b.faces); vs = [Vector(R(v.co)) for v in b.verts]; m = sum(vs, Vector()) / len(vs)
        s.seg(f's{k}', tuple(m)); s.add(f's{k}', Shape(b, lambda p, nn, ii=i: mix(rgb('#ffffff'), shell(p, nn, ii), smooth(.2, .04, tree.find_nearest(B(p))[3])), 40)); k += 1
cut(egg, 19, 8, .92)
s.add('core', lathe([(r * .76, h * .76 + .05) for r, h in prof], W, 12, hard=10), 'g')

# The nest: a heap of ash with charred feathers and glowing crumbs
wob = lambda a, h: 1 + .06 * math.sin(a * 5 + 1) + .05 * math.sin(a * 9)
s.add('d1', lathe([(.02, -2.95), (2.5, -2.95), (2.95, -2.7), (2.75, -2.3), (2.2, -1.95), (1.75, -1.75), (1.5, -1.8), (.02, -2.0)], ASH, 26, hard=50, wob=wob))
rnd = random.Random(4)
for i in range(13):
    a = i / 13 * math.tau + rnd.uniform(-.1, .1); d = Vector((math.cos(a), 0, math.sin(a))); t = Vector((-d.z, 0, d.x)) * rnd.choice((-1, 1)); r0 = 2.35
    s.add('d1', tube([d * r0 - t * .9 + Vector((0, -2.55, 0)), d * (r0 + .35) + Vector((0, -2.25 + .15 * (i % 2), 0)), d * (r0 + .55) + t * 1.15 + Vector((0, -1.95 + .35 * rnd.random(), 0))], [.1, .3, .27, .02], CHAR, 7, 6, .35, (0, 1, 0)))
for i in range(9):
    a = i / 9 * math.tau + .3; s.add('d1', rock((math.cos(a) * 2.3, -2.12, math.sin(a) * 2.3), (.34, .3, .34), W, i, 10), 'g')

# Seven feathers of flame, a pair of wings held round the egg: the lowest catch fire first, the one above the egg last
for n, (x, y, bow, w) in enumerate(((-4.5, .1, 1.0, .42), (4.5, .1, 1.0, .42), (-4.05, 1.95, 1.15, .46), (4.05, 1.95, 1.15, .46), (-2.95, 3.45, 1.35, .5), (2.95, 3.45, 1.35, .5), (0, 4.75, 0, .62)), 1):
    sg = 1 if x > 0 else -1 if x < 0 else 0; z = .75 + .3 * ((n + 1) // 2 % 2); b0 = Vector((sg * (2.35 - .22 * ((n - 1) // 2)), -2.3, z)) if sg else Vector((0, 2.1, 1.0)); tip = Vector((x, y, z)); mid = b0.lerp(tip, .5) + Vector((sg * bow * .75, -bow * .32, 0))
    pts = [b0, b0.lerp(mid, .55) + Vector((sg * .2, 0, 0)), mid, mid.lerp(tip, .55) + Vector((sg * .12, 0, 0)), tip]; s.seg(f'f{n}', tuple(b0))
    s.add(f'f{n}', tube(pts, [w * .3, w * .6, w, w * 1.05, w * .7, .01], W, 8, 14, .4, (0, 0, 1)), 'g'); s.add('d1', tube([p + Vector((0, 0, .1)) for p in pts], [w * .2, w * .4, w * .72, w * .74, w * .45, .01], CHAR, 6, 10, .3, (0, 0, 1)))

# Flakes of ash and small feathers circle it
for i in range(7):
    a = i / 7 * math.tau; c = Vector((math.cos(a) * 3.35, -.9 + 1.5 * math.sin(i * 2.3), math.sin(a) * 3.35)); v = Vector((.12, .42, .1 * math.sin(i)))
    if i % 2: s.add('d2', tube([c - v, c, c + v * 1.1], [.03, .16, .13, .01], two('#b3122a', '#ff8a30'), 6, 5, .35, (0, 0, 1)))
    else: s.add('d2', rock(tuple(c), (.24, .2, .22), ASH, i, 9))

if __name__ == '__main__':
    look = 'look' in sys.argv; fresh(); s.bake()
    if not look: s.export()
    Q = np.concatenate([m['V'] for m in s.meshes]); print('SoulPhoenix', s.tris(), 'tris', len(s.meshes), 'meshes; low', Q.min(0).round(1), 'high', Q.max(0).round(1))
    whole = s.meshes; paint_ = lambda m, c: dict(m, pal=[tuple(int(x * k) for x, k in zip(q, c)) for q in m['pal']])
    # cold, half-way and white-hot, as the game colours it; the last with the shell apart
    for x, heat, lit, gap, glow in ((-9, (.2, .17, .22), 1, .12, (.8, .85, .95)), (0, (.85, .3, .85), 4, .35, (.7, .3, 1)), (9, (1, 1, .95), 7, .6, (.6, 1, 1))):
        out = []
        for m in whole:
            g = m['seg']
            if g[0] == 'f' and int(g[1]) > lit: continue
            v = Vector(s.segs[g]['pivot']); q = m
            if g[0] == 's': q = paint_(dict(m, V=m['V'] + np.array(v.normalized() * gap)), heat)
            elif m['mat'] == 'g': q = paint_(m, glow)
            out.append(q)
        s.meshes = out; s.to_scene((x, 0, 0))
    s.meshes = whole
    render(ROOT / 'assets/preview/soul_phoenix.png', (0, 2.2, -40), (0, .1, 0), lens=50, size=(1100, 420), ground=False)
