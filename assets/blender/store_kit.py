"""Studio for store pictures (icon.py, thumbnails.py). Reads the exported game meshes, so a picture shows exactly what is in the
game and no export is touched. Render = Cycles to linear light; sky, bloom, sparks and grading are painted in numpy afterwards."""
import re, os, time
from kit import *
MESHES, STORE, _cache = ROOT / 'src/client/fx/meshes', ROOT / 'assets/store', {}
ROW = re.compile(r'\{ "(\w+)", "(\w)", ' + r'([-\d.]+), ' * 6 + r'"([^"]+)" \}'); SEG = re.compile(r'\{ "(\w+)", (?:"(\w+)"|false), ([-\d.]+), ([-\d.]+), ([-\d.]+) \}')

def load(name):
    if name in _cache: return _cache[name]
    a = Asset(name); a.meshes = []
    files = [MESHES / f'{name}.luau'] + sorted(MESHES.glob(f'{name}_[0-9].luau'))
    for s in SEG.finditer(files[0].read_text()): a.seg(s[1], tuple(float(s[i]) for i in (3, 4, 5)), s[2])
    for f in files:
        for r in ROW.finditer(f.read_text()):
            c, size, b = np.array([float(r[i]) for i in (3, 4, 5)]), np.array([float(r[i]) for i in (6, 7, 8)]), base64.b64decode(r[9])
            nv, nf, np_ = struct.unpack('<HHH', b[:6]); o = 6; pal = np.frombuffer(b, 'u1', np_ * 3, o).reshape(-1, 3) / 255; o += np_ * 3
            V = np.frombuffer(b, '<i2', nv * 3, o).reshape(-1, 3) / 32000 * size / 2 + c; o += nv * 6; F = np.frombuffer(b, '<u2', nf * 3, o).reshape(-1, 3); o += nf * 6
            a.meshes.append(dict(seg=r[1], mat=r[2], V=V, F=F, C=np.frombuffer(b, 'u1', nf * 3, o), rgb=pal))
    _cache[name] = a; return a
def baked(a):
    """The same layout for something built here with the kit."""
    a.bake()
    for m in a.meshes: m['F'] = np.array(m['F']); m['C'] = np.array(m['C']).ravel(); m['rgb'] = np.array(m['pal']) / 63
    return a

lin = lambda x: np.where(np.asarray(x) <= .04045, np.asarray(x) / 12.92, ((np.asarray(x) + .055) / 1.055) ** 2.4)
def L(h): return tuple(float(v) for v in lin(rgb(h)))
def M4(m=None, t=(0, 0, 0), k=1.0): return Matrix.Translation(Vector(t)) @ (m or Matrix.Identity(3)).to_4x4() @ Matrix.Scale(k, 4)
B4 = Matrix(((1, 0, 0, 0), (0, 0, -1, 0), (0, 1, 0, 0), (0, 0, 0, 1)))

FOG = dict(col=None, near=0, far=1, top=None)
def material(kind, glow=2.2, rim=(), tint=None, sat=1, dark=1, rough=None, solid=None, fog=True):
    """rim = [(colour, strength, direction or None, power)]: a painted edge light, so a shape stays readable against the night."""
    mt = bpy.data.materials.new('s'); mt.use_nodes = True; nt = mt.node_tree; N, K = nt.nodes, nt.links; b = N['Principled BSDF']; out = N['Material Output']
    col = N.new('ShaderNodeVertexColor'); col.layer_name = 'Col'; c = col.outputs[0]
    hs = N.new('ShaderNodeHueSaturation'); hs.inputs['Saturation'].default_value = sat; hs.inputs['Value'].default_value = dark if kind != 'g' else 1; K.new(c, hs.inputs['Color']); c = hs.outputs[0]
    if tint: mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = tint[1]; K.new(c, mx.inputs[6]); mx.inputs[7].default_value = (*L(tint[0]), 1); c = mx.outputs[2]
    K.new(c, b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough or {'m': .5, 'c': .16, 'g': .5}[kind]
    if kind == 'c': b.inputs['Coat Weight'].default_value = .6
    if kind == 'g': K.new(c, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = glow
    sh = b.outputs[0]
    for rc, rs, rd, rp in (rim if kind != 'g' else ()):
        lw = N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; pw = N.new('ShaderNodeMath'); pw.operation = 'POWER'; K.new(lw.outputs['Facing'], pw.inputs[0]); pw.inputs[1].default_value = rp; v = pw.outputs[0]
        if rd:
            ge = N.new('ShaderNodeNewGeometry'); dt = N.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; K.new(ge.outputs['Normal'], dt.inputs[0]); dt.inputs[1].default_value = B(rd).normalized()
            mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = -.05; mr.inputs[2].default_value = .7; K.new(dt.outputs['Value'], mr.inputs[0]); mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; K.new(v, mu.inputs[0]); K.new(mr.outputs[0], mu.inputs[1]); v = mu.outputs[0]
        ms = N.new('ShaderNodeMath'); ms.operation = 'MULTIPLY'; K.new(v, ms.inputs[0]); ms.inputs[1].default_value = rs; em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*L(rc), 1); K.new(ms.outputs[0], em.inputs[1])
        ad = N.new('ShaderNodeAddShader'); K.new(sh, ad.inputs[0]); K.new(em.outputs[0], ad.inputs[1]); sh = ad.outputs[0]
    if fog and FOG['col']:
        cd = N.new('ShaderNodeCameraData'); mr = N.new('ShaderNodeMapRange'); mr.inputs[1].default_value = FOG['near']; mr.inputs[2].default_value = FOG['far']; mr.inputs[4].default_value = FOG.get('max', 1); K.new(cd.outputs['View Distance'], mr.inputs[0]); v = mr.outputs[0]
        if FOG['top']:
            ge = N.new('ShaderNodeNewGeometry'); sx = N.new('ShaderNodeSeparateXYZ'); K.new(ge.outputs['Position'], sx.inputs[0]); mh = N.new('ShaderNodeMapRange'); mh.inputs[1].default_value = 0; mh.inputs[2].default_value = FOG['top']; mh.inputs[3].default_value = 1; mh.inputs[4].default_value = 0; K.new(sx.outputs[2], mh.inputs[0])
            mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; K.new(v, mu.inputs[0]); K.new(mh.outputs[0], mu.inputs[1]); v = mu.outputs[0]
        em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (*L(FOG['col']), 1); em.inputs[1].default_value = FOG.get('k', 1); mx = N.new('ShaderNodeMixShader'); K.new(v, mx.inputs[0]); K.new(sh, mx.inputs[1]); K.new(em.outputs[0], mx.inputs[2]); sh = mx.outputs[0]
    K.new(sh, out.inputs[0]); return mt

def place(a, at=(0, 0, 0), m=None, scale=1.0, pose=None, only=None, hide=(), base=None, glows=None, **mk):
    """pose = {segment: (rx, ry, rz[, dx, dy, dz[, scale]])}. Returns the world matrix of every segment, to hang things on."""
    a = load(a) if isinstance(a, str) else a; W, pose = {}, pose or {}; root = base or M4(m, at, scale); mats = {}
    for n in a.order:
        s = a.segs[n]; p = (*pose.get(n, (0, 0, 0)), 0, 0, 0, 1)[:7] if len(pose.get(n, (0, 0, 0))) < 7 else pose[n]
        if len(pose.get(n, ())) == 6: p = (*pose[n], 1)
        q = Vector(s['pivot']); W[n] = (W[s['parent']] if s['parent'] else root) @ M4(rot(*p[:3]), q + Vector(p[3:6]), p[6]) @ Matrix.Translation(-q)
    for g in a.meshes:
        if (only and g['seg'] not in only) or g['seg'] in hide: continue
        me = bpy.data.meshes.new(a.name); w = np.array(B4 @ W[g['seg']]); V = g['V'] @ w[:3, :3].T + w[:3, 3]; me.from_pydata(V, [], g['F'].tolist())
        ca = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER'); c4 = np.ones((len(g['C']), 4), 'f4'); c4[:, :3] = lin(g['rgb'])[g['C']]; ca.data.foreach_set('color', c4.ravel()); me.shade_smooth()
        k = (g['mat'], (glows or {}).get(g['seg'])); 
        if k not in mats: mats[k] = material(g['mat'], **{**mk, **({'glow': k[1]} if k[1] is not None else {})})
        me.materials.append(mats[k]); o = bpy.data.objects.new(a.name, me); bpy.context.scene.collection.objects.link(o)
    return W
def solid(shape, **mk):
    a = Asset('x').seg('a', (0, 0, 0)); a.add('a', shape, mk.pop('mat', 'm')); return place(baked(a), **mk)

# ------------------------------------------------------------------ light and camera
def sun(d, e, col='#ffffff', soft=2):
    l = bpy.data.lights.new('s', 'SUN'); l.energy = e; l.color = L(col); l.angle = math.radians(soft); o = bpy.data.objects.new('s', l); bpy.context.scene.collection.objects.link(o); o.rotation_euler = B(d).to_track_quat('Z', 'Y').to_euler()
def lamp(at, e, col='#ffffff', r=1.0):
    l = bpy.data.lights.new('p', 'POINT'); l.energy = e; l.color = L(col); l.shadow_soft_size = r; o = bpy.data.objects.new('p', l); bpy.context.scene.collection.objects.link(o); o.location = B(at); o.visible_glossy = False
def area(at, to, e, col='#ffffff', size=10):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = L(col); l.size = size; o = bpy.data.objects.new('a', l); bpy.context.scene.collection.objects.link(o); o.location = B(at); o.rotation_euler = (B(to) - B(at)).to_track_quat('-Z', 'Y').to_euler(); o.visible_camera = o.visible_glossy = False
def start(ambient='#202850', k=1.0, fog=None):
    fresh(); FOG.clear(); FOG.update(dict(col=None, near=0, far=1, top=None)); FOG.update(fog or {}); w = bpy.data.worlds.new('w'); bpy.context.scene.world = w; w.use_nodes = True; bg = w.node_tree.nodes['Background']; bg.inputs[0].default_value = (*L(ambient), 1); bg.inputs[1].default_value = k
CAM = {}
def shoot(cam, look, lens=35, size=(1024, 1024), roll=0, samples=96):
    """Renders and returns premultiplied linear RGBA, row 0 at the top."""
    sc = bpy.context.scene; C = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', C); sc.collection.objects.link(co); sc.camera = co; co.location = B(cam); co.matrix_world = Matrix.Translation(B(cam)) @ (B(look) - B(cam)).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(math.radians(roll), 4, 'Z'); C.lens = lens; C.clip_end = 5000; C.clip_start = .05
    sc.render.engine = 'CYCLES'; pr = bpy.context.preferences.addons['cycles'].preferences
    try: pr.compute_device_type = 'OPTIX'; pr.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in pr.devices]; sc.cycles.device = 'GPU'
    except Exception as e: print('no GPU', e)
    if os.environ.get('CPU'): sc.cycles.device = 'CPU'
    cy = sc.cycles; draft = os.environ.get('DRAFT'); cy.samples = 24 if draft else samples; cy.use_denoising = True; cy.denoiser = 'OPENIMAGEDENOISE'; cy.max_bounces = 4; cy.sample_clamp_indirect = 4
    k = .5 if draft else 1; size = tuple(int(v * k) for v in size); sc.render.resolution_x, sc.render.resolution_y = size; sc.render.film_transparent = True; sc.view_settings.view_transform = 'Raw'
    p = f'/tmp/claude-store-{os.getpid()}.exr'; im = sc.render.image_settings; im.file_format = 'OPEN_EXR'; im.color_mode = 'RGBA'; im.color_depth = '16'; sc.render.filepath = p; t = time.time(); bpy.ops.render.render(write_still=True)
    i = bpy.data.images.load(p); i.colorspace_settings.name = 'Non-Color'; i.alpha_mode = 'PREMUL'; a = np.empty(len(i.pixels), 'f4'); i.pixels.foreach_get(a); os.unlink(p); print(f'render {size} {time.time() - t:.0f}s'); bpy.context.view_layer.update()
    V = co.matrix_world.inverted(); P = co.calc_matrix_camera(bpy.context.evaluated_depsgraph_get(), x=size[0], y=size[1])
    def screen(p): q = P @ V @ B(p).to_4d(); return ((q.x / q.w * .5 + .5), .5 - q.y / q.w * .5)
    CAM['screen'] = screen; return a.reshape(size[1], size[0], 4)[::-1].copy()

# ------------------------------------------------------------------ painting, in linear light; x and y run 0..1 from the top left
def grid(h, w): return np.meshgrid((np.arange(w) + .5) / w, (np.arange(h) + .5) / h)
def sky(h, w, stops):
    y = (np.arange(h) + .5) / h; c = np.array([L(s[1]) for s in stops]); return np.repeat(np.stack([np.interp(y, [s[0] for s in stops], c[:, i]) for i in range(3)], 1)[:, None], w, 1).astype('f4')
def halo(im, x, y, r, col, k=1.0, p=2.0, sx=1.0):
    h, w = im.shape[:2]; X, Y = grid(h, w); d = np.hypot((X - x) * w / h / sx, Y - y) / r; im[..., :3] += (np.exp(-d ** p) * k)[..., None] * np.array(L(col), 'f4')
def disc(im, x, y, r, col, rim_col, k=1.0, seed=3):
    """The moon: soft edge, a few darker seas."""
    h, w = im.shape[:2]; X, Y = grid(h, w); u, v = (X - x) * w / h / r, (Y - y) / r; d = np.hypot(u, v); a = np.clip((1 - d) * r * h / 1.5, 0, 1); tone = 1 - .10 * d ** 3; rnd = random.Random(seed)
    for _ in range(9): cx, cy, cr = rnd.uniform(-.7, .7), rnd.uniform(-.7, .7), rnd.uniform(.08, .3); tone = tone - .13 * np.clip((cr - np.hypot(u - cx, v - cy)) / .05, 0, 1)
    c = np.array(L(rim_col)) + (np.array(L(col)) - np.array(L(rim_col))) * np.clip(tone, 0, 1)[..., None]; im[..., :3] = im[..., :3] * (1 - a[..., None]) + c * k * a[..., None]
def resize(a, h, w):
    y = np.clip((np.arange(h) + .5) * a.shape[0] / h - .5, 0, a.shape[0] - 1); x = np.clip((np.arange(w) + .5) * a.shape[1] / w - .5, 0, a.shape[1] - 1); y0, x0 = y.astype(int), x.astype(int); y1, x1 = np.minimum(y0 + 1, a.shape[0] - 1), np.minimum(x0 + 1, a.shape[1] - 1); fy, fx = (y - y0), (x - x0); sh = (-1,) + (1,) * (a.ndim - 1)
    fy = fy.reshape(sh); r = a[y0] * (1 - fy) + a[y1] * fy; fx = fx.reshape((1, -1) + (1,) * (a.ndim - 2)); return r[:, x0] * (1 - fx) + r[:, x1] * fx
def cloud(h, w, seed, cells=4, octaves=5, stretch=3.0):
    r = np.random.default_rng(seed); out = np.zeros((h, w)); s = 0
    for i in range(octaves):
        n = cells * 2 ** i; g = r.random((n + 2, int(n * w / h / stretch) + 2)); q = resize(g, h, w); q = q; out += q / 2 ** i; s += 1 / 2 ** i
    return out / s
def stars(im, n, seed, top=.7, k=1.0):
    h, w = im.shape[:2]; r = np.random.default_rng(seed)
    for _ in range(n):
        x, y, s, b = r.random() * w, r.random() ** 1.3 * top * h, r.choice([.7, 1, 1.5]) * h / 1024, r.random() * 1.2 * k; q = int(4 * s) + 2; xi, yi = int(x), int(y); X, Y = np.arange(max(0, xi - q), min(w, xi + q)), np.arange(max(0, yi - q), min(h, yi + q))
        if len(X) and len(Y): d = ((X - x)[None] ** 2 + (Y - y)[:, None] ** 2) / s ** 2; im[Y[0]:Y[-1] + 1, X[0]:X[-1] + 1, :3] += (np.exp(-d) * b)[..., None] * np.array((.85, .9, 1))
def rays(im, x, y, col, k=.3, n=28, seed=1, reach=.9, sharp=3):
    h, w = im.shape[:2]; X, Y = grid(h, w); dx, dy = (X - x) * w / h, Y - y; a = (np.arctan2(dy, dx) / math.tau) % 1; r = np.random.default_rng(seed).random(n); r[-1] = r[0]; v = np.interp(a * (n - 1), np.arange(n), r) ** sharp; im[..., :3] += (v * np.exp(-np.hypot(dx, dy) / reach) * k)[..., None] * np.array(L(col))
def sparks(im, n, col, box, seed=0, size=(1.5, 5), k=3.0, col2=None, streak=0.0):
    """Glowing motes; size in pixels at 1024 high. They go in before the bloom, which makes them glow."""
    h, w = im.shape[:2]; r = np.random.default_rng(seed); u = h / 1024
    for _ in range(n):
        x, y = (box[0] + r.random() * (box[2] - box[0])) * w, (box[1] + r.random() * (box[3] - box[1])) * h; s = (size[0] + (size[1] - size[0]) * r.random() ** 3) * u; q = int(s * 3 * (1 + streak)) + 2; X, Y = np.arange(max(0, int(x) - q), min(w, int(x) + q)), np.arange(max(0, int(y) - q), min(h, int(y) + q))
        if not len(X) or not len(Y): continue
        a = r.random() * .8 - 1.9; dx, dy = np.meshgrid(X - x, Y - y); p, o = dx * math.cos(a) + dy * math.sin(a), -dx * math.sin(a) + dy * math.cos(a); d = np.abs(p) / (s * (1 + streak)) + np.abs(o) / s
        c = np.array(L(col2 if col2 and r.random() < .5 else col)); im[Y[0]:Y[-1] + 1, X[0]:X[-1] + 1, :3] += (np.clip(1.15 - d, 0, 1) * k * (.4 + .6 * r.random()))[..., None] * c
def blur(a, s):
    k = max(1, int(s / 3)); h, w = a.shape[:2]; b = a[:h // k * k, :w // k * k].reshape(h // k, k, w // k, k, -1).mean((1, 3)) if k > 1 else a.copy(); s /= k; n = int(3 * s) + 1; g = np.exp(-(np.arange(-n, n + 1) / s) ** 2 / 2); g /= g.sum()
    for ax in (0, 1):
        pad = [(0, 0)] * 3; pad[ax] = (n, n); q = np.pad(b, pad, mode='edge'); b = sum(g[i] * np.take(q, np.arange(i, i + b.shape[ax]), ax) for i in range(2 * n + 1))
    return resize(b, h, w)
def over(bg, fg): o = bg.copy(); o[..., :3] = bg[..., :3] * (1 - fg[..., 3:4]) + fg[..., :3]; return o
def finish(im, path, out, bloom=(1.0, .5), expo=1.0, vignette=.25, sat=1.12, contrast=1.08, at=(.5, .5), small=()):
    """Bloom, a filmic shoulder that keeps strong colours strong (hot reds burn to yellow, not pink), vignette, contrast; then scaled down in linear light."""
    h, w = im.shape[:2]; a = np.maximum(im[..., :3], 0) * expo; hot = np.minimum(np.maximum(a - bloom[0], 0), 6); u = h / 1024
    for s, k in ((5, .5), (16, .32), (46, .2), (120, .12)): a = a + blur(hot, s * u) * k * bloom[1] * 2
    X, Y = grid(h, w); d = np.hypot((X - at[0]) * 1.2, (Y - at[1]) * 1.2); a *= (1 - vignette * np.clip(d - .25, 0, 1) * 1.6)[..., None]
    lum = a @ np.array((.2126, .7152, .0722)); a = np.maximum(lum[..., None] + (a - lum[..., None]) * sat, 0)
    pk = a.max(2, keepdims=True); t = np.where(pk > .6, .6 + .4 * (1 - np.exp(-(pk - .6) / .4)), pk); a = a / np.maximum(pk, 1e-6) * t; warm = np.clip(1.6 * (a[..., :1] - a[..., 2:]) / np.maximum(pk, 1e-6), 0, 1); goal = 1 - warm * np.array((0, .22, .72))
    a = a + (np.maximum(goal, a) - a) * np.clip((pk - 1.2) / 5, 0, .85)
    a = np.clip(a, 0, 1); full = a
    def save(b, p):
        s = np.where(b <= .0031308, b * 12.92, 1.055 * np.maximum(b, 1e-9) ** (1 / 2.4) - .055); s = np.clip(.42 + (s - .42) * contrast, 0, 1); H, W = s.shape[:2]; i = bpy.data.images.new('o', W, H, alpha=False); i.colorspace_settings.name = 'sRGB'; q = np.ones((H, W, 4), 'f4'); q[..., :3] = s[::-1]; i.pixels.foreach_set(q.ravel()); i.filepath_raw = str(p); i.file_format = 'PNG'; i.save(); bpy.data.images.remove(i)
    def down(b, W, H):
        while b.shape[1] >= 2 * W: b = b[:b.shape[0] // 2 * 2, :b.shape[1] // 2 * 2]; b = (b[::2, ::2] + b[1::2, ::2] + b[::2, 1::2] + b[1::2, 1::2]) / 4
        if b.shape[1] == W: return b
        k = b.shape[1] / W; return resize(blur(b, k * .4) if k > 1.2 else b, H, W)
    path = pathlib.Path(path); path.parent.mkdir(parents=True, exist_ok=True); save(down(full, *out), path)
    for n in small: save(down(full, n, n), path.parent / 'check' / f'{path.stem}_{n}.png') if (path.parent / 'check').mkdir(exist_ok=True) is None else 0
    print('wrote', path)

# ------------------------------------------------------------------ the hero: our own blocky figure, no Roblox asset. 5.4 studs, faces -z
def hero(coat=('#1d2c6e', '#4a6cf0'), trim='#ffc23a', scarf=('#c4122a', '#ff5a3c'), hair=('#1a1226', '#4a3a72'), skin_=('#d9925e', '#ffd2a0'), wind=1.0, side=.35):
    two = lambda c, k=.45: (lambda lo, hi: lambda p, n: mix(lo, hi, .5 + k * n[1] - .1 * n[2]))(rgb(c[0]), rgb(c[1])); C, S, Hr, K, T, D = two(coat), two(scarf), two(hair), two(skin_), two((trim, '#fff0a0')), two(('#15132a', '#3c3868'))
    h = Asset('Hero').seg('root', (0, 2, 0)).seg('torso', (0, 2.0, 0), 'root').seg('head', (0, 4.0, 0), 'torso').seg('scarf', (0, 3.95, .4), 'torso').seg2('arm', (1.45, 3.75, 0), 'torso').seg2('fore', (1.5, 2.95, 0), 'arm').seg2('leg', (.5, 2.0, 0), 'root').seg2('shin', (.5, 1.05, 0), 'leg')
    b = .14; h.add('torso', box((0, 3.0, 0), (2.0, 2.0, 1.05), C, bevel=b)); h.add('torso', box((0, 2.25, 0), (2.12, .42, 1.18), S, bevel=.08)); h.add('torso', box((0, 2.25, -.6), (.5, .5, .14), T, bevel=.05)); h.add('torso', box((0, 1.85, 0), (2.2, .5, 1.25), C, bevel=.1, taper=.92))
    for s in (1, -1): h.add('torso', box((.42 * s, 3.2, -.53), (.2, 1.6, .1), T, rot(0, 0, 14 * s))); h.add('torso', box((1.15 * s, 3.95, 0), (.85, .34, 1.3), D, rot(0, 0, -12 * s), bevel=.1)); h.add('torso', box((1.18 * s, 3.8, 0), (.9, .12, 1.36), T, rot(0, 0, -12 * s)))
    h.add('torso', box((0, 3.1, .56), (1.0, 1.0, .08), T, rot(0, 0, 45))); h.add('torso', box((0, 3.1, .6), (.74, .74, .08), C, rot(0, 0, 45)))
    h.add('head', box((0, 4.65, 0), (1.22, 1.2, 1.2), K, bevel=.2))
    for s in (1, -1): h.add('head', box((.28 * s, 4.66, -.6), (.17, .34, .06), '#1a1226', bevel=.04)); h.add('head', box((.28 * s, 4.92, -.61), (.32, .08, .06), '#1a1226', rot(0, 0, 14 * s)))
    h.add('head', box((0, 4.3, -.61), (.26, .06, .05), '#8a3a2a')); h.add('head', box((0, 5.08, 0), (1.32, .26, 1.32), S, bevel=.06)); h.add('head', box((0, 5.08, -.66), (.4, .3, .1), T, bevel=.05))
    h.add('head', box((0, 5.32, .08), (1.34, .42, 1.3), Hr, bevel=.16)); h.add('head', box((0, 4.8, .5), (1.36, 1.05, .5), Hr, bevel=.16))
    for x, y, z, dx, dy, dz, r in ((.45, 5.4, -.25, .5, .55, -.35, .34), (-.4, 5.45, -.2, -.35, .75, -.2, .36), (0, 5.5, .2, .1, .95, .35, .42), (.5, 5.2, .45, .75, .35, .5, .36), (-.5, 5.2, .45, -.8, .3, .5, .36), (0, 5.0, .7, 0, .1, .95, .4), (.35, 4.6, .7, .4, -.35, .5, .3), (-.35, 4.6, .7, -.4, -.35, .5, .3)): h.add('head', tube([(x, y, z), (x + dx * .55, y + dy * .6, z + dz * .5), (x + dx, y + dy, z + dz)], [r, r * .7, .02], Hr, 5, 4, hard=15))
    h.add('scarf', lathe([(.62, 3.92), (.9, 4.0), (.95, 4.2), (.72, 4.36), (.5, 4.3)], S, 10, hard=25))
    for k, (dx, dy, L_) in enumerate(((.5, .15, 1.0), (.1, -.35, .8))):
        pts = [(side * .5 * t * 4 * L_ + dx * .3 * math.sin(t * 5), 4.05 + dy * t * 2 + .35 * math.sin(t * 6 + k * 1.4) * t, .6 + wind * 3.8 * t * L_) for t in np.linspace(0, 1, 7)]; h.add('scarf', tube(pts, [.3, .42, .5, .5, .46, .36, .04], S, 6, 16, .16, hard=30))
    h.add2('arm', box((1.5, 3.4, 0), (.86, 1.1, .92), C, bevel=.12)); h.add2('fore', box((1.5, 2.55, 0), (.8, .9, .86), K, bevel=.12)); h.add2('fore', box((1.5, 2.72, 0), (.92, .5, .98), D, bevel=.08)); h.add2('fore', box((1.5, 2.95, 0), (.96, .1, 1.02), T)); h.add2('fore', box((1.5, 2.2, 0), (.78, .42, .84), K, bevel=.12))
    h.add2('leg', box((.52, 1.5, 0), (.94, 1.1, 1.0), D, bevel=.1)); h.add2('shin', box((.52, .62, 0), (.9, 1.05, .96), D, bevel=.1)); h.add2('shin', box((.52, .3, -.08), (1.0, .56, 1.2), S, bevel=.1)); h.add2('shin', box((.52, .62, 0), (.98, .12, 1.04), T))
    return baked(h)
def reach(W, seg, at=(1.5, 2.15, 0)): return W[seg] @ Vector(at)
def hold(W, seg, weapon, m, scale=1.0, slide=0, **k):
    """Puts a weapon in a hand, turned by m in the world's axes; slide moves the grip along the shaft."""
    p = reach(W, seg, (1.5 if seg.endswith('R') else -1.5, 2.15, 0)); return place(weapon, base=M4(m, p, scale) @ Matrix.Translation((0, -slide, 0)), **k)
