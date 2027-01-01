"""Small Blender helpers. render() returns linear HDR passes as numpy arrays and caches them by key."""
import bpy, math, os, hashlib, random
import numpy as np
from mathutils import Vector
from kit import CACHE, W, H
C = bpy.context; D = bpy.data
def col(c):
    if isinstance(c, str):
        c = c.lstrip('#'); c = ''.join(x*2 for x in c) if len(c) == 3 else c; v = [int(c[i:i+2], 16) / 255 for i in (0, 2, 4)]; return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in v) + (1,)
    return tuple(c)[:3] + (1,)
def reset(bg='#000000', strength=1.):
    bpy.ops.wm.read_factory_settings(use_empty=True); global C, D; C = bpy.context; D = bpy.data
    w = D.worlds.new('w'); C.scene.world = w; w.use_nodes = True; n = w.node_tree.nodes
    b = n.get('Background') or n.new('ShaderNodeBackground'); b.inputs[0].default_value = col(bg); b.inputs[1].default_value = strength
    o = n.get('World Output') or n.new('ShaderNodeOutputWorld'); w.node_tree.links.new(b.outputs[0], o.inputs[0]); random.seed(1); return w
class N:
    """Tiny node-graph helper: g('ShaderNodeMath', operation='ADD', i={0: x, 1: 2})."""
    def __init__(s, tree): s.t = tree
    def __call__(s, kind, i={}, **k):
        n = s.t.nodes.new(kind)
        for a, b in k.items(): setattr(n, a, b)
        for a, b in i.items():
            sock = n.inputs[a]
            if hasattr(b, 'outputs'): b = b.outputs[0]
            if isinstance(b, bpy.types.NodeSocket): s.t.links.new(b, sock)
            else: sock.default_value = b
        return n
    def ramp(s, f, *stops):
        r = s('ShaderNodeValToRGB', {0: f}); e = r.color_ramp.elements
        while len(e) < len(stops): e.new(.5)
        for q, (p, c) in zip(e, stops): q.position = p; q.color = col(c) if isinstance(c, str) else (c, c, c, 1)
        return r
    def math(s, op, a, b=0, c=0, clamp=False): return s('ShaderNodeMath', {0: a, 1: b, 2: c}, operation=op, use_clamp=clamp)
    def mix(s, f, a, b, mode='MIX'):
        n = s('ShaderNodeMix', data_type='RGBA', blend_type=mode)
        for sock, v in ((n.inputs[0], f), (n.inputs[6], a), (n.inputs[7], b)):
            if isinstance(v, str): v = col(v)
            if hasattr(v, 'outputs'): v = v.outputs[0]
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
            else: sock.default_value = v
        return n.outputs[2]
def mat(base='#888888', rough=.6, metal=0., bump=None, bs=.3, disp=0., emit=None, es=1., nodes=None, **k):
    """nodes(g) may return a dict with base / rough / bump sockets. Extra keywords set Principled inputs, '_' for space."""
    m = D.materials.new('m'); m.use_nodes = True; t = m.node_tree; g = N(t); p = t.nodes.get('Principled BSDF')
    if not p:
        p = g('ShaderNodeBsdfPrincipled'); o = g('ShaderNodeOutputMaterial'); t.links.new(p.outputs[0], o.inputs[0])
    d = dict(base=base, rough=rough, bump=bump, metal=metal)
    if nodes: d.update(nodes(g))
    for a, s in (('base', 'Base Color'), ('rough', 'Roughness'), ('metal', 'Metallic')):
        v = d[a]; v = col(v) if isinstance(v, str) else v; v = v.outputs[0] if hasattr(v, 'outputs') else v
        if isinstance(v, bpy.types.NodeSocket): t.links.new(v, p.inputs[s])
        else: p.inputs[s].default_value = v
    if d['bump'] is not None:
        h = d['bump']; b = g('ShaderNodeBump', {'Strength': bs, 'Height': h, 'Distance': .05}); t.links.new(b.outputs[0], p.inputs['Normal'])
    if d.get('normal') is not None: t.links.new(d['normal'].outputs[0], p.inputs['Normal'])
    if emit: p.inputs['Emission Color'].default_value = col(emit); p.inputs['Emission Strength'].default_value = es
    for a, v in k.items():
        s = p.inputs[a.replace('_', ' ')]
        if isinstance(v, str): v = col(v)
        if hasattr(v, 'outputs'): v = v.outputs[0]
        if isinstance(v, bpy.types.NodeSocket): t.links.new(v, s)
        else: s.default_value = v
    return m
# procedural surfaces -------------------------------------------------
def _obj(g, s=1., out='Object'): return g('ShaderNodeMapping', {0: g('ShaderNodeTexCoord').outputs[out], 3: (s, s, s) if not isinstance(s, tuple) else s})
def nz(g, sc, det=6, rough=.6, co=None, dist=0.): return g('ShaderNodeTexNoise', {'Vector': co or _obj(g), 'Scale': sc, 'Detail': det, 'Roughness': rough, 'Distortion': dist}).outputs[0]
def wood(a='#5a3820', b='#a06a3c', s=1., rough=.55, axis=0, **k):
    def f(g):
        st = [9., 9., 9.]; st[axis] = .7; c = _obj(g, tuple(x * s for x in st)); n = nz(g, 2.2, 8, .65, c, .6); f2 = nz(g, 9, 4, .7, c)
        h = g.math('ADD', n, g.math('MULTIPLY', f2, .35)); return dict(base=g.ramp(h, (.45, a), (.85, b)), rough=g.math('MULTIPLY_ADD', f2, .35, rough - .15), bump=h)
    return mat(nodes=f, bs=.35, **k)
def stone(a='#4d4a45', b='#8f897d', s=1., rough=.85, bs=.6, **k):
    def f(g):
        c = _obj(g, s); n = nz(g, 3, 10, .65, c); v = g('ShaderNodeTexVoronoi', {'Vector': c, 'Scale': 14.}, feature='F1').outputs[0]
        h = g.math('ADD', n, g.math('MULTIPLY', v, .25)); return dict(base=g.ramp(n, (.3, a), (.7, b)), rough=rough, bump=h)
    return mat(nodes=f, bs=bs, **k)
def brick(a='#7d4634', b='#a86a4c', m='#4c4640', s=1., bs=.9, off=.5, bw=.5, rh=.25, ms=.018, rough=.85, axes='xy', **k):
    """axes: which object axes run along and across the rows, e.g. 'yz' for a wall facing x."""
    def f(g):
        q = g('ShaderNodeSeparateXYZ', {0: _obj(g, s)}); c = g('ShaderNodeCombineXYZ', {0: q.outputs['xyz'.index(axes[0])], 1: q.outputs['xyz'.index(axes[1])]}); wob = g('ShaderNodeVectorMath', {0: c, 1: g('ShaderNodeVectorMath', {0: g('ShaderNodeTexNoise', {'Vector': c, 'Scale': 6.}).outputs[1], 3: .03}, operation='SCALE')}, operation='ADD')
        t = g('ShaderNodeTexBrick', {'Vector': wob, 'Color1': col(a), 'Color2': col(b), 'Mortar': col(m), 'Scale': 1., 'Mortar Size': ms, 'Mortar Smooth': .3, 'Brick Width': bw, 'Row Height': rh}, offset=off)
        n = nz(g, 9, 8, .7, c); h = g.math('SUBTRACT', g.math('MULTIPLY', n, .35), t.outputs[1]); return dict(base=g.mix(g.math('MULTIPLY', n, .7), t.outputs[0], '#2a2622', 'MULTIPLY'), rough=rough, bump=h)
    return mat(nodes=f, bs=bs, **k)
def metal(c='#b8b4ac', rough=.3, s=1., **k): return mat(c, metal=1., nodes=lambda g: dict(rough=g.math('MULTIPLY_ADD', nz(g, 5 * s, 6), .5, rough - .2), bump=nz(g, 30 * s, 3)), bs=.05, **k)
def cloth(c='#a3202b', s=60., **k): return mat(c, .9, nodes=lambda g: dict(bump=g('ShaderNodeTexWave', {'Vector': _obj(g), 'Scale': s})), bs=.15, Sheen_Weight=.4, **k)
def glow(c, s): return mat('#000000', emit=c, es=s)
def glass(c='#ffffff', rough=0., ior=1.45, **k): return mat(c, rough, Transmission_Weight=1., IOR=ior, **k)
# geometry -------------------------------------------------------------
def fin(o, m=None, bevel=0., smooth=False, sub=0, seg=3):
    if m: o.data.materials.clear(); o.data.materials.append(m)
    if bevel: b = o.modifiers.new('b', 'BEVEL'); b.width = bevel; b.segments = seg; b.harden_normals = True; smooth = True
    if sub: s = o.modifiers.new('s', 'SUBSURF'); s.levels = s.render_levels = sub
    if smooth:
        for p in o.data.polygons: p.use_smooth = True
    return o
def mesh(v, f, m=None, loc=(0, 0, 0), **k):
    me = D.meshes.new('x'); me.from_pydata([tuple(q) for q in v], [], f); me.update(); o = D.objects.new('x', me); o.location = loc; C.scene.collection.objects.link(o); return fin(o, m, **k)
def box(loc, size, m=None, rot=(0, 0, 0), bevel=.01, **k):
    x, y, z = [s / 2 for s in size]; v = [(a, b, c) for a in (-x, x) for b in (-y, y) for c in (-z, z)]
    o = mesh(v, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, loc, bevel=bevel, **k); o.rotation_euler = rot; return o
def lathe(loc, prof, m=None, n=48, rot=(0, 0, 0), smooth=True, **k):
    """prof: list of (radius, z)."""
    v = [(r * math.cos(2*math.pi*i/n), r * math.sin(2*math.pi*i/n), z) for r, z in prof for i in range(n)]
    f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]
    o = mesh(v, f, m, loc, smooth=smooth, **k); o.rotation_euler = rot; return o
def cyl(loc, r, h, m=None, n=48, bevel=.01, **k): b = min(bevel, r*.4, h*.4); return lathe(loc, [(1e-4, -h/2), (r-b, -h/2), (r, -h/2+b), (r, h/2-b), (r-b, h/2), (1e-4, h/2)], m, n, **k)
def ball(loc, r, m=None, n=48, sc=(1, 1, 1), **k): o = lathe(loc, [(max(1e-4, r*math.sin(math.pi*i/(n//2))), -r*math.cos(math.pi*i/(n//2))) for i in range(n//2+1)], m, n, **k); o.scale = sc; return o
def torus(loc, R, r, m=None, rot=(0, 0, 0), n=64, k=16): o = lathe(loc, [(R + r*math.cos(2*math.pi*i/k), r*math.sin(2*math.pi*i/k)) for i in range(k+1)], m, n, rot); return o
def heightfield(f, x0, x1, y0, y1, n, m=None, **k):
    """f(X, Y) -> Z on numpy arrays."""
    ny = max(2, int(n * (y1-y0) / (x1-x0))); X, Y = np.meshgrid(np.linspace(x0, x1, n), np.linspace(y0, y1, ny)); Z = f(X, Y)
    i = np.arange(n*ny).reshape(ny, n); q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4)
    me = D.meshes.new('h'); me.vertices.add(n*ny); me.vertices.foreach_set('co', np.stack([X, Y, Z], -1).astype(np.float32).ravel()); me.loops.add(q.size); me.loops.foreach_set('vertex_index', q.ravel().astype(np.int32)); me.polygons.add(len(q)); me.polygons.foreach_set('loop_start', np.arange(0, q.size, 4, dtype=np.int32)); me.update(); o = D.objects.new('h', me); C.scene.collection.objects.link(o)
    return fin(o, m, smooth=True, **k)
def copy(o, loc, rot=None, sc=None):
    q = o.copy(); q.location = loc; C.scene.collection.objects.link(q)
    if rot is not None: q.rotation_euler = rot
    if sc is not None: q.scale = (sc, sc, sc) if np.isscalar(sc) else sc
    return q
def look(o, target): o.rotation_euler = (Vector(target) - o.location).to_track_quat('-Z', 'Y').to_euler()
# lights and camera ------------------------------------------------------
def light(kind, loc, target=None, power=100., color='#ffffff', size=.1, size_y=None, angle=None, blend=.3):
    l = D.lights.new('l', kind); l.energy = power; l.color = col(color)[:3]
    if kind == 'SUN': l.angle = math.radians(size)
    elif kind == 'AREA':
        l.size = size
        if size_y: l.shape = 'RECTANGLE'; l.size_y = size_y
    else: l.shadow_soft_size = size
    if kind == 'SPOT': l.spot_size = math.radians(angle or 45); l.spot_blend = blend
    o = D.objects.new('l', l); o.location = loc; C.scene.collection.objects.link(o)
    if target is not None: look(o, target)
    return o
def cam(loc, target, lens=35., fstop=None, focus=None, ortho=None, clip=2000):
    c = D.cameras.new('c'); o = D.objects.new('c', c); o.location = loc; look(o, target); c.lens = lens; c.clip_end = clip; C.scene.collection.objects.link(o); C.scene.camera = o
    if fstop: c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.focus_distance = focus or (Vector(target) - o.location).length
    if ortho: c.type = 'ORTHO'; c.ortho_scale = ortho
    return o
def sky(elev=20., rot=0., strength=.1, sun=True, haze=1.):
    """Blender's physical sky as the world light."""
    w = C.scene.world; t = w.node_tree; g = N(t); s = g('ShaderNodeTexSky'); s.sun_elevation = math.radians(elev); s.sun_rotation = math.radians(rot); s.sun_disc = sun
    for a in ('aerosol_density', 'dust_density'):
        if hasattr(s, a): setattr(s, a, haze)
    b = t.nodes['Background']; t.links.new(s.outputs[0], b.inputs[0]); b.inputs[1].default_value = strength; return s
def fog(loc, size, density=.05, color='#ffffff', aniso=.4, nodes=None):
    m = D.materials.new('v'); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); g = N(t); o = g('ShaderNodeOutputMaterial'); d = nodes(g) if nodes else density
    v = g('ShaderNodeVolumePrincipled', {'Density': d, 'Color': col(color), 'Anisotropy': aniso}); t.links.new(v.outputs[0], o.inputs['Volume']); return box(loc, size, m, bevel=0)
# render -----------------------------------------------------------------
PASSES = dict(z='use_pass_z', normal='use_pass_normal', vector='use_pass_vector', dd='use_pass_diffuse_direct', di='use_pass_diffuse_indirect', albedo='use_pass_diffuse_color', gd='use_pass_glossy_direct', gi='use_pass_glossy_indirect', gc='use_pass_glossy_color', ao='use_pass_ambient_occlusion', emit='use_pass_emit', env='use_pass_environment', pos='use_pass_position')
EXR = dict(z='Depth', normal='Normal', vector='Vector', dd='Diffuse Direct', di='Diffuse Indirect', albedo='Diffuse Color', gd='Glossy Direct', gi='Glossy Indirect', gc='Glossy Color', ao='Ambient Occlusion', emit='Emission', env='Environment', pos='Position')
SET = []  # a scene builder may append functions that change render settings for its own image
def load(f): return {k: v.astype(np.float32) for k, v in np.load(f).items()}
def render(key, build, w=W, h=H, spp=48, passes=(), denoise=True, bounces=8, setup=None, frame=None, clamp=8.):
    """Builds the scene only on a cache miss. Returns {'rgb': HDR, pass: array}."""
    import inspect
    src = '' if build is None else inspect.getsource(build); f = f"{CACHE}/{key}-{hashlib.md5(repr((src, w, h, spp, passes, denoise, bounces, clamp, setup and inspect.getsource(setup))).encode()).hexdigest()[:8]}.npz"
    if os.path.exists(f): return load(f)
    if build: build()
    s = C.scene; s.render.engine = 'CYCLES'; c = s.cycles; c.device = 'CPU'; c.samples = spp; c.use_denoising = denoise; c.use_adaptive_sampling = True; c.adaptive_threshold = .02
    if denoise: c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = bounces; c.diffuse_bounces = min(bounces, 5); c.sample_clamp_indirect = clamp; c.volume_bounces = 1; c.caustics_reflective = c.caustics_refractive = False
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.render.use_persistent_data = True; vl = s.view_layers[0]
    for p in passes: setattr(vl, PASSES[p], True)
    if setup: setup(s)
    while SET: SET.pop(0)(s)
    if frame is not None: s.frame_set(frame)
    i = s.render.image_settings
    if hasattr(i, 'media_type'): i.media_type = 'MULTI_LAYER_IMAGE'
    i.file_format = 'OPEN_EXR_MULTILAYER'; i.color_depth = '32'; e = f'{CACHE}/tmp-{os.getpid()}.exr'; s.render.filepath = e; bpy.ops.render.render(write_still=True)
    import OpenEXR
    out = {}; ch = {}
    for part in OpenEXR.File(e, separate_channels=True).parts:
        for k, v in part.channels.items(): ch[k if '.' in k else f"{part.header.get('name', '')}.{k}"] = v
    def get(name, suf):
        ks = [next((k for k in ch if k.endswith(f'.{name}.{q}')), None) for q in suf]; return np.stack([ch[k].pixels for k in ks if k], -1).astype(np.float32)
    out['rgb'] = get('Combined', 'RGB')
    for p in passes:
        for suf in ('RGB', 'XYZ', 'V', 'Z', 'XYZW'):
            try: out[p] = get(EXR[p], suf)
            except Exception: continue
            break
        else: print('missing pass', p, sorted(ch))
    os.remove(e); np.savez(f, **{k: v.astype(np.float16 if k in ('rgb', 'dd', 'di', 'gd', 'gi') else np.float32) for k, v in out.items()}); return load(f)
