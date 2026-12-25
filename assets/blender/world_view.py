"""Draws what tools/world_dump.luau printed, with the real models and a few giants on the farms. Use tools/world_view.sh."""
import sys, re, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
from kit import *
dump, out, view, lens = sys.argv[sys.argv.index('--') + 1:]
fresh(); lin = lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4
ROW = re.compile(r'\{ "([^"]+)", "(\w)", ([-\d., ]+), "([^"]+)" \}')
cache = {}
def asset(name):
    if name in cache: return cache[name]
    d, got = ROOT / 'src/client/fx/meshes', []
    for f in [d / f'{name}.luau', *sorted(d.glob(name + '_[0-9].luau'))]:
        for sg, mat, nums, data in ROW.findall(f.read_text()):
            c = [float(x) for x in nums.split(',')]; b = base64.b64decode(data); nv, nf, np_ = struct.unpack_from('<HHH', b); at = 6
            pal = np.frombuffer(b, 'u1', np_ * 3, at).reshape(-1, 3) / 255; at += np_ * 3; v = np.frombuffer(b, '<i2', nv * 3, at).reshape(-1, 3) / 64000; at += nv * 6
            f_ = np.frombuffer(b, '<u2', nf * 3, at).reshape(-1, 3); at += nf * 6; col = np.frombuffer(b, 'u1', nf * 3, at)
            me = bpy.data.meshes.new(sg); me.from_pydata([(x, -z, y) for x, y, z in v.tolist()], [], f_.tolist()); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER')
            a.data.foreach_set('color', [x for i in col for x in (*[lin(q) for q in pal[i]], 1)])
            for p in me.polygons: p.use_smooth = True
            me.materials.append(MATS(mat if mat != 't' else 'm')); got.append((sg, c[:3], c[3:], me))
    cache[name] = got; return got
plain = {}
def simple(kind, color, glow):
    k = (kind, color, glow)
    if k not in plain:
        bm = bmesh.new()
        if kind == 'cylinder': bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=.5, radius2=.5, depth=1, matrix=Matrix.Rotation(math.pi / 2, 4, 'Y'))
        else: bmesh.ops.create_cube(bm, size=1)
        me = bpy.data.meshes.new(kind); bm.to_mesh(me); mt = bpy.data.materials.new('p'); mt.use_nodes = True; b = mt.node_tree.nodes['Principled BSDF']; c = (*[lin(x) for x in color], 1); b.inputs['Base Color'].default_value = c; b.inputs['Roughness'].default_value = .9
        if glow: b.inputs['Emission Color'].default_value = c; b.inputs['Emission Strength'].default_value = 2
        me.materials.append(mt); plain[k] = me
    return plain[k]
def place(me, pos, r, u, b, size):
    o = bpy.data.objects.new('o', me); bpy.context.scene.collection.objects.link(o)
    X, Y, Z = B(r) * size[0], -B(b) * size[2], B(u) * size[1]
    o.matrix_world = Matrix(((X[0], Y[0], Z[0], 0), (X[1], Y[1], Z[1], 0), (X[2], Y[2], Z[2], 0), (0, 0, 0, 1))); o.location = B(pos)
n = 0; sc = bpy.context.scene
for line in open(dump):
    w = line.split()
    if not w or w[0] != 'P': continue
    q = [float(x) for x in w[2:]]; n += 1
    if q[2] < -600 and 'palace' not in w[1] and max(q[12:15]) < 60: continue
    if ':' in w[1]: name, i = w[1].split(':'); me = asset(name)[int(i) - 1][3]
    else: me = simple(w[1], tuple(round(x, 3) for x in q[15:18]), q[18])
    place(me, q[0:3], q[3:6], q[6:9], q[9:12], q[12:15])
print('parts', n)
# x, z, scale and turn of a few residents, so the village is judged with the giants it is there for
for name, x, z, k, yaw in (('JadeGolem', -48, 92, 1.6, 90), ('MoonWolf', 40, 88, 2.6, -100), ('BullDemon', 56, 166, 2.6, -90), ('BambooBear', -46, 176, 2.2, 80), ('ForestKing', -54, 246, 1.5, 90), ('NineTails', 0, 456, 1, 180), ('StoneSphinx', 50, 318, 2, -90), ('JellySpirit', 8, -96, 1, 10), ('JellySpirit', -14, -88, 1, 60), ('JellySpirit', 26, -104, 1, -40)):
    m = rot(0, yaw)
    y = 6 if z < 0 else 0
    for sg, c, s, me in asset(name): place(me, Vector((x, y, z)) + m @ (Vector(c) * k), m @ Vector((1, 0, 0)), m @ Vector((0, 1, 0)), m @ Vector((0, 0, 1)), [a * k for a in s])
for i, one in enumerate(view.split(';')):
    sc.view_settings.exposure = -.75; e = [float(x) for x in one.split()]; path = ROOT / (out if i == 0 else out.replace('.png', f'{i + 1}.png'))
    if i == 0: render(path, e[:3], e[3:], lens=float(lens), size=(1600, 900), bg=(.62, .74, .92), ground=False); continue
    sc.camera.location = B(e[:3]); sc.camera.rotation_euler = (B(e[3:]) - B(e[:3])).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = str(path); bpy.ops.render.render(write_still=True)
