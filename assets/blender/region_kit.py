"""What every region's scenery file needs besides its own shapes: stairs, a gate's sockets, export and pictures. Use after `from kit import *`."""
from kit import *
from scenery_parts import roof, clump, two, grad

def star(r, k=.42, n=5, turn=0): return [(math.sin(i * math.pi / n + turn) * r * (1 if i % 2 == 0 else k), math.cos(i * math.pi / n + turn) * r * (1 if i % 2 == 0 else k)) for i in range(n * 2)][::-1]

def stairs(S, carpet, border, stone, rail=None, name='stairs'):
    """Treads on the server's plain ramp (6 up over 16), rising towards -z from its foot; low, so feet do not sink in. Colours are (dark, light)."""
    S.seg(name, (0, 0, 0)); bm = bmesh.new(); xs = [-16.4, -5.85, -5.8, -5.05, -5.0, 5.0, 5.05, 5.8, 5.85, 16.4]; n = 24; rows = []
    for i in range(n): z = -16 / n * i; y = 6 / n * (i + 1) + .29; rows += [(y - 6 / n if i else -.2, z), (y, z)]
    rows.append((6.29, -16.6)); V_ = [[bm.verts.new(B((x, y, z))) for x in xs] for y, z in rows]
    for a, b in zip(V_, V_[1:]):
        for j in range(9): bm.faces.new((a[j], a[j + 1], b[j + 1], b[j]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sum(f.normal.z for f in bm.faces) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    def color(p, n_): x = abs(p[0]); lo, hi = carpet if x < 5.01 else border if x < 5.81 else stone; return mix(rgb(lo), rgb(hi), .5 + .5 * n_[1])
    S.add(name, Shape(bm, color, 20))
    if rail: rail(17.2, math.degrees(math.atan2(6, 16)))

def sockets(g, base, glow='#ffffff'):
    g.seg('socket', (0, 0, 0)); g.add('socket', lathe([(2.7, -.7), (2.9, 0), (2.5, .7), (2.1, .45), (.02, .4)], base, 12, m=rot(-90, 0, 0), hard=22)); g.seg('socketGlow', (0, 0, 0)); g.add('socketGlow', ring(2.45, .3, glow, (0, 0, -.75), rot(90, 0, 0), 24, 5), 'g')

def finish(S, g, sheets, tag, sky, argv):
    """Exports both, prints what each piece weighs and draws the sheets [(pieces, gap, (dx, height, depth), look height)...] and the gate."""
    for a in (S, g):
        a.bake()
        for m in a.meshes: print(f"{a.name:16} {m['seg']:11} {m['mat']} {len(m['F']):5}  y {m['c'][1] - m['size'][1] / 2:6.1f} .. {m['c'][1] + m['size'][1] / 2:6.1f}  w {m['size'][0]:6.1f} d {m['size'][2]:6.1f}")
        if 'look' not in argv: a.export()
    for i, (names, gap, cam, at) in enumerate(sheets, 1):
        fresh(); x = 0
        for n in names:
            ms = [m for m in S.meshes if m['seg'] == n]; lo = min(m['c'][0] - m['size'][0] / 2 for m in ms); hi = max(m['c'][0] + m['size'][0] / 2 for m in ms); one = Asset(n); one.meshes = ms; one.to_scene((x - lo, 0, 0)); x += hi - lo + gap
        render(ROOT / f'assets/preview/{tag}{i}.png', (x / 2 + cam[0], cam[1], cam[2] * x), (x / 2, at, 0), lens=40, size=(1900, 760), bg=sky)
    fresh(); f = Asset('x'); f.meshes = [m for m in g.meshes if not m['seg'].startswith('socket')]; f.to_scene(); render(ROOT / f'assets/preview/gate_{tag}.png', (22, 22, -112), (0, 32, 0), lens=42, size=(1300, 1100), bg=sky)
