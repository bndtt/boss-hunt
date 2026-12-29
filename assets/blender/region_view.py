"""Pictures of a whole region without Studio, from the pieces and ground as the game's own code places them.
   sh tests/region.sh Heaven dump > .tmp/heaven.txt; blender -b --factory-startup -P assets/blender/region_view.py -- .tmp/heaven.txt heaven [night | r,g,b]"""
import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent)); sys.dont_write_bytecode = True
from kit import *
src, out, night = (sys.argv[sys.argv.index('--') + 1:] + [''])[:3]
lin = lambda x: x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4
fresh()
def load(name):
    res = {}
    for row in meshpack.load(name):
        seg, mat = row.seg, row.mat; pal, q, F, C = meshpack.geometry(row.blob); pal = pal / 255
        me = bpy.data.meshes.new(seg); me.from_pydata([tuple(v / 64000) for v in q], [], F.tolist()); a = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); a.data.foreach_set('color', np.array([(*map(lin, pal[c]), 1) for c in C.ravel()], 'f').ravel())
        for p in me.polygons: p.use_smooth = True
        me.materials.append(MATS(mat)); res.setdefault(seg, []).append((row.center.tolist(), row.size.tolist(), me))
    return res
flat = {}
def paint(c, glow):
    k = (c, glow)
    if k not in flat:
        mt = bpy.data.materials.new('p'); mt.use_nodes = True; b = mt.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*[lin(min(1, float(x))) for x in c.split()], 1); b.inputs['Roughness'].default_value = 1; b.inputs['Specular IOR Level'].default_value = 0; flat[k] = mt
    return flat[k]
cube = bpy.data.meshes.new('cube'); bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bm.to_mesh(cube)
bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=40, radius1=.5, radius2=.5, depth=1); bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi / 2, 3, 'Y')); drum = bpy.data.meshes.new('drum'); bm.to_mesh(drum)
AX = Matrix(((1, 0, 0), (0, 0, -1), (0, 1, 0)))
def put(me, size, at, cols, mat=None):
    M = Matrix(cols).transposed() @ Matrix.Diagonal(size); o = bpy.data.objects.new('o', me if not mat else me.copy()); o.matrix_world = Matrix.Translation(B(at)) @ (AX @ M).to_4x4(); bpy.context.scene.collection.objects.link(o)
    if mat: o.data.materials.append(mat)
lines = [l.rstrip('\n').split('\t') for l in open(src)]; g = next(l for l in lines if l[0] == 'GATE'); gx, gy, gz = map(float, g[1:4]); kit_ = load(g[4]); tris = 0; low = {}
for l in lines:
    if l[0] != 'P': continue
    kind, name, shape, tr = l[1:5]; v = [float(x) for x in l[5:20]]; size, at, cols = v[:3], v[3:6], (v[6:9], v[9:12], v[12:15])
    if float(tr) >= .99: continue
    if kind == 'part': put(drum if shape == 'cylinder' else cube, size, at, cols, paint(l[20].strip(), False))
    elif name in kit_:
        c, s, me = min(kit_[name], key=lambda m: max(size[i] / m[1][i] for i in range(3)) - min(size[i] / m[1][i] for i in range(3))); tris += len(me.polygons); put(me, size, at, cols)
R180 = ((-1, 0, 0), (0, 1, 0), (0, 0, -1))
for seg, ms in load(g[5]).items():
    for c, s, me in ms:
        if not seg.startswith('socket'): put(me, s, (gx - c[0], gy + c[1], gz - c[2]), R180)
        else:
            for i in range(5): u = i - 2; put(me, s, (gx + u * 5.9, gy + 28.6 + abs(u) * .9 + c[1], gz + 5.4 - c[2]), R180)
print('triangles placed:', tris)
sc = bpy.context.scene; sc.render.engine = 'BLENDER_EEVEE'; w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (.38, .52, .82, 1); bg.inputs[1].default_value = .95
L = bpy.data.lights.new('s', 'SUN'); L.energy = 2.9; L.color = (1, .94, .86); o = bpy.data.objects.new('s', L); sc.collection.objects.link(o); o.rotation_euler = B((-.75, .62, .45)).to_track_quat('Z', 'Y').to_euler()
if night and ',' not in night: bg.inputs[0].default_value = (.12, .08, .30, 1); L.energy = 1.5; L.color = (.62, .66, 1)
if ',' in night: # "r,g,b" = the colour of the sky; far things fade into it, as they do in Roblox' haze
    sky = tuple(lin(float(x) / 255) for x in night.split(',')); bg.inputs[0].default_value = (*sky, 1); bg.inputs[1].default_value = 1; L.energy = 2.6; L.color = (.96, .97, 1)
    F2 = bpy.data.lights.new('f', 'SUN'); F2.energy = 1.5; F2.use_shadow = False; fo = bpy.data.objects.new('f', F2); sc.collection.objects.link(fo); fo.rotation_euler = B((.3, .5, 1)).to_track_quat('Z', 'Y').to_euler()
    for mt in bpy.data.materials:
        if not mt.use_nodes or 'Principled BSDF' not in mt.node_tree.nodes: continue
        nt = mt.node_tree; O = nt.nodes['Material Output']; cd, mp, mx, em = [nt.nodes.new('ShaderNode' + k) for k in ('CameraData', 'MapRange', 'MixShader', 'Emission')]; em.inputs[0].default_value = (*sky, 1); mp.inputs[1].default_value, mp.inputs[2].default_value, mp.inputs[4].default_value = 60, 900, .85; nt.links.new(cd.outputs['View Distance'], mp.inputs[0]); nt.links.new(mp.outputs[0], mx.inputs[0]); nt.links.new(nt.nodes['Principled BSDF'].outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2]); nt.links.new(mx.outputs[0], O.inputs['Surface'])
C = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', C); sc.collection.objects.link(co); sc.camera = co; C.lens = 24; C.clip_end = 4000; sc.render.resolution_x, sc.render.resolution_y = 1100, 620; sc.view_settings.view_transform = 'Standard'
def shot(tag, eye, to): co.location = B(eye); co.rotation_euler = (B(to) - B(eye)).to_track_quat('-Z', 'Y').to_euler(); sc.render.filepath = str(ROOT / f'assets/preview/{out}_{tag}.png'); bpy.ops.render.render(write_still=True)
for k in range(1, 6): y = gy - 6 * (6 - k); z = gz + 20 + 94 * (5 - k) + 78; shot(f'step{k}', (10, y + 13, z + 20), (-4, y + 5, z - 50))
shot('gate', (12, gy + 10, gz + 78), (0, gy + 26, gz)); az = gz - 80; shot('arena', (14, gy + 9, az + 62), (0, gy + 36, az - 90)); shot('over', (-150, gy + 150, gz + 330), (10, gy, gz - 120))
