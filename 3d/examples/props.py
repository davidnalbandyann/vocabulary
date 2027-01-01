"""Shared props for the 3d folder: signed distance fields turned into meshes, drawn mesh edges, a product stage, and 3D GIFs."""
import math, random, bpy
import numpy as np
import b3d
from b3d import *
from kit import *
from scenes import *
from flat import txt, rect, circ, line, arrow, path
from scipy import ndimage as ndi
pi = math.pi
label = lambda a, b: (lambda im, g: draw(im, tag(464, 322, b if g else a, s=14, anchor='end', fill='#000')))

# ---------- signed distance fields ----------
def space(lo, hi, n):
    """Sample points of a box. n is the count along x."""
    d = (hi[0]-lo[0])/(n-1); ax = [np.arange(a, b+d*.5, d, dtype=np.float32) for a, b in zip(lo, hi)]; return np.meshgrid(*ax, indexing='ij'), d
def smin(a, b, k=.1): h = np.clip(.5+.5*(b-a)/k, 0, 1); return b*(1-h)+a*h-k*h*(1-h)
def smax(a, b, k=.1): return -smin(-a, -b, k)
def ell(P, c, r):
    q = [(p-a)/b for p, a, b in zip(P, c, r)]; k0 = np.sqrt(sum(x*x for x in q)); k1 = np.sqrt(sum((x/b)**2 for x, b in zip(q, r))); return k0*(k0-1)/np.maximum(k1, 1e-6)
def seg(P, a, b, r0, r1=None):
    """Tapered capsule from a to b."""
    r1 = r0 if r1 is None else r1; d = [y-x for x, y in zip(a, b)]; v = [p-x for p, x in zip(P, a)]; t = np.clip(sum(x*y for x, y in zip(v, d))/sum(x*x for x in d), 0, 1); return np.sqrt(sum((x-t*y)**2 for x, y in zip(v, d)))-(r0+(r1-r0)*t)
def skin(F, lo, d, m=None, loc=(0, 0, 0), step=1, smooth=True):
    """Surface of a field as a mesh."""
    from skimage import measure
    v, f, *_ = measure.marching_cubes(F, 0, step_size=step); v = v*d+np.array(lo); return fastmesh(v, f[:, ::-1], m, loc, smooth)
def fastmesh(v, f, m=None, loc=(0, 0, 0), smooth=True):
    f = np.asarray(f); k = f.shape[1]; me = D_().meshes.new('s'); me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel()); me.loops.add(f.size); me.loops.foreach_set('vertex_index', f.ravel().astype(np.int32)); me.polygons.add(len(f)); me.polygons.foreach_set('loop_start', np.arange(0, f.size, k, dtype=np.int32)); me.update(calc_edges=True); o = D_().objects.new('s', me); o.location = loc; b3d.C.scene.collection.objects.link(o); return fin(o, m, smooth=smooth)
def D_(): return b3d.D
def active(o): bpy.ops.object.select_all(action='DESELECT'); b3d.C.view_layer.objects.active = o; o.select_set(True); return o
def bake_mods(o):
    """Replaces an object's mesh with its evaluated result."""
    dg = b3d.C.evaluated_depsgraph_get(); dg.update(); me = D_().meshes.new_from_object(o.evaluated_get(dg)); o.modifiers.clear(); o.data = me; return o
def edges(o, r=.006, c='#10151f', lift=0.):
    """Draws the real mesh edges as thin dark lines, so quads look like quads."""
    q = o.copy(); q.data = o.data.copy(); b3d.C.scene.collection.objects.link(q); w = q.modifiers.new('w', 'WIREFRAME'); w.thickness = r; w.use_even_offset = False; w.offset = lift; w.use_boundary = True; q.data.materials.clear(); q.data.materials.append(mat(c, .9)); return q
def outward(o):
    """Makes every face point outward."""
    import bmesh
    b = bmesh.new(); b.from_mesh(o.data); bmesh.ops.recalc_face_normals(b, faces=b.faces); b.to_mesh(o.data); b.free(); return o
def requad(F, lo, d, m, loc, verts=2600):
    """Real automatic retopology with Instant Meshes: even quads that follow the forms."""
    import pynanoinstantmeshes as I
    from skimage import measure
    v, f, *_ = measure.marching_cubes(F, 0); v = v*d+np.array(lo); q, f = I.remesh(v.astype(np.float32), f[:, ::-1].astype(np.uint32), verts, deterministic=True, smooth_iter=2); return outward(mesh(q, [tuple(dict.fromkeys(int(x) for x in t)) for t in f], m, loc, smooth=True))
def monkey(loc=(0, 0, 0), s=1., m=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_monkey_add(size=2*s, location=loc, rotation=rot); return fin(b3d.C.object, m, smooth=True)
def rots(o, r): o.rotation_euler = r; return o
def mod(o, kind, **k):
    m = o.modifiers.new(kind, kind)
    for a, b in k.items(): setattr(m, a, b)
    return m
def text(t, loc, s=.5, m=None, rot=(pi/2, 0, 0), ext=.05, bev=0., font='Bricolage-800', align='CENTER', seg_=4):
    import kit
    cu = D_().curves.new('t', 'FONT'); cu.body = t; cu.size = s; cu.extrude = ext; cu.bevel_depth = bev; cu.bevel_resolution = seg_; cu.align_x = align; cu.font = D_().fonts.load(f'{kit.FONTS}/{font}.ttf', check_existing=True); o = D_().objects.new('t', cu); o.location = loc; o.rotation_euler = rot; b3d.C.scene.collection.objects.link(o)
    if m: cu.materials.append(m)
    return o
def tube(pts, r, m=None, cyclic=False, res=8, smooth=True, radii=None):
    """A round tube through points."""
    cu = D_().curves.new('c', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = res; cu.use_fill_caps = True; s = cu.splines.new('NURBS' if smooth else 'POLY'); s.points.add(len(pts)-1)
    for i, (p, q) in enumerate(zip(s.points, pts)): p.co = (*q, 1); p.radius = 1 if radii is None else float(np.interp(i/max(1, len(pts)-1), np.linspace(0, 1, len(radii)), radii))
    s.use_cyclic_u = cyclic
    if smooth: s.order_u = 4; s.use_endpoint_u = not cyclic; cu.resolution_u = 8
    o = D_().objects.new('c', cu); b3d.C.scene.collection.objects.link(o)
    if m: cu.materials.append(m)
    for s in cu.splines: s.use_smooth = True
    return o

# ---------- an ogre head, built the way sculptors build one ----------
def ogre(level=3, n=150, m=None, sym=True, wrinkle=1., pore=1., loc=(0, 0, 0), raw=False, age=0.):
    """level 1: big masses. 2: brow, nose, lips, cheeks, ears. 3: wrinkles, pores, scars. Faces -y."""
    lo, hi = (-1.25, -1.2, -1.45), (1.25, 1.1, 1.3); (x, y, z), d = space(lo, hi, n); X = np.abs(x); P = (X, y, z); k = lambda *a: a
    F = ell(P, (0, .12, .38), (.68, .80, .72)); F = smin(F, ell(P, (0, -.22, -.35), (.60, .56, .50)), .30); F = smin(F, ell(P, (0, -.42, -.62), (.44, .36, .26)), .2); F = smin(F, seg(P, (0, .25, -.5), (0, .42, -1.5), .52, .66), .25); F = smin(F, ell(P, (.62, .42, -1.5), (.8, .55, .42)), .3)
    if level >= 2:
        F = smin(F, seg(P, (.10, -.66, .30), (.50, -.44, .36), .135, .10), .12); F = smax(F, -ell(P, (.29, -.72, .13), (.17, .17, .115)), .10)  # brow and socket
        F = smin(F, ell(P, (.45, -.44, -.08), (.20, .20, .15)), .12); F = smin(F, seg(P, (0, -.66, .22), (0, -.90, -.10), .085, .15), .10); F = smin(F, ell(P, (.14, -.84, -.12), (.10, .11, .085)), .05); F = smax(F, -ell(P, (.085, -.93, -.20), (.045, .07, .04)), .03)  # cheek, nose
        F = smin(F, seg(P, (0, -.80, -.36), (.27, -.66, -.44), .062, .04), .05); F = smin(F, seg(P, (0, -.83, -.52), (.27, -.68, -.48), .088, .045), .05); F = smax(F, -(np.maximum(np.maximum(np.abs(z+.445+.22*X*X)-.011, X-.31), y+.50)), .02)  # lips
        F = smin(F, ell(P, (0, -.72, -.76), (.20, .15, .13)), .1); F = smax(F, -ell(P, (.56, -.42, -.42), (.12, .2, .2)), .18); F = smin(F, seg(P, (.62, -.10, -.25), (.55, -.25, -.62), .13, .12), .12)  # chin, hollow, jaw
        e = smax(ell(P, (.92, .22, .22), (.34, .10, .24)), -ell(P, (.94, .12, .22), (.24, .09, .15)), .05); e = smin(e, seg(P, (.95, .2, .3), (1.16, .3, .52), .10, .03), .1); F = smin(F, e, .07)
        F = smin(F, ell(P, (.29, -.57, .14), (.155, .135, .135)), .015)  # eyelids hold the ball
        F = smax(F, -ell(P, (.29, -.72, .125), (.12, .11, .052)), .02)
        F = smin(F, seg(P, (.16, .0, -.95), (.10, -.18, -1.4), .08, .10), .12)
    if level >= 3:
        f = lambda c, w, a: a*np.exp(-(c/w)**2); w = 0; fm = smooth(-.25, -.5, y)
        for i in range(4): w = w+f(z-(.56+i*.10+.035*np.sin(X*7+i)), .016, .030)*smooth(.55, .30, X)*fm  # forehead
        for i in range(3): r = np.hypot(X-.29, (z-.12)*1.25); w = w+f(r-(.20+i*.045), .010, .020)*(z < .11)*fm*smooth(.02, .2, r)
        for i in range(3): r = np.hypot(X-.50, z-.13+.02*i); ang = np.arctan2(z-.13, X-.47); w = w+f(np.sin(ang*6+i), .22, .016)*smooth(.5, .56, X)*smooth(.76, .66, X)*(np.abs(ang) < .9)*fm
        w = w+f(X-(.16+.30*np.clip(-z-.02, 0, .6)**.8), .018, .036)*smooth(-.02, -.12, z)*smooth(-.5, -.38, z)*fm+f(X-.045, .014, .03)*smooth(.22, .30, z)*smooth(.50, .42, z)*fm
        w = w+sum(f(X-(.03+i*.042+.01*np.sin(i*9)), .008, .013) for i in range(7))*smooth(-.30, -.34, z)*smooth(-.58, -.54, z)*(np.abs(z+.45) > .03)*fm
        F = F+w*wrinkle
        r = np.random.default_rng(3); q = ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), .9); q2 = ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), 3.); F = F+(np.clip(q/q.std(), -.5, 3)*.0036+q2/q2.std()*.0045)*pore
        for c, rr in (((.38, -.62, -.16), .035), ((-.10, -.80, .36), .03), ((-.46, -.62, -.28), .04), ((.2, -.62, .8), .035)): F = smin(F, ell((x, y, z), c, (rr,)*3), .03)
    if not sym: F = F+.05*np.sin(x*2.2+.5)*smooth(.2, -.6, y)*np.cos(z*2.4)
    F[0], F[-1], F[:, 0], F[:, -1], F[:, :, 0], F[:, :, -1] = .1, .1, .1, .1, .1, .1  # close the cut under the shoulders
    if raw: return F, lo, d, (x, y, z)
    o = skin(F, lo, d, m, loc)
    if level >= 2:
        for s in (-1, 1): ball((loc[0]+s*.285, loc[1]-.60, loc[2]+.125), .112, mat('#e8b93a', .08, Coat_Weight=1.), 32); ball((loc[0]+s*.275, loc[1]-.693, loc[2]+.122), .032, mat('#0a0806', .1), 24, (1, .7, 1.3)); tube([(loc[0]+s*a, loc[1]+b, loc[2]+c) for a, b, c in ((.19, -.70, -.50), (.20, -.80, -.42), (.215, -.84, -.32), (.205, -.84, -.20))], .05, mat('#e9dcb8', .3, Subsurface_Weight=.3), radii=(1.1, 1, .75, .12))
    return o
SK = dict(rough=.42, Subsurface_Weight=.25, Subsurface_Radius=(.10, .05, .03), Subsurface_Scale=.5)
ogreskin = lambda c='#6f8a5a': mat(c, **SK)
clay = lambda c='#a5543a', r=.55: mat(c, r)

# ---------- stage and motion ----------
def stage(extra, bg='#b9b6b0', lights=True, key=260, rim=160, fill=30, env=.25, **c):
    """Seamless backdrop with a key, a rim, and a fill. Keyword arguments go to the camera."""
    d = dict(loc=(0, -5.2, 1.75), target=(0, 0, .98), lens=58); d.update(c)
    if lights: studio(None, extra, 'none', bg, key, rim, fill, d, env=env); return
    reset('#dfe6f0', env); heightfield(lambda X, Y: np.where(Y > 1.2, (np.clip(Y-1.2, 0, 3))**2*1.2, 0), -7, 7, -5, 3.4, 90, mat(bg, .8)); extra(); cam(**d)
def softbox(loc, target, w, h, power, color='#ffffff', show=True):
    o = light('AREA', loc, target, power, color, w, h); o.visible_camera = show; return o
def anim3d(slug, scene, bad, good, dur=2.4, fps=12, e=1., spp=10, h=450, post=None, **kw):
    """A GIF pair: b(g, t) builds the whole scene for one moment. t is in seconds."""
    import kit, inspect, hashlib
    def deco(b):
        q = hashlib.md5(inspect.getsource(b).encode()).hexdigest()[:6]
        def f(g, t):
            x = view(render(f'{slug}-{q}-{int(g)}-{t:.3f}', lambda: b(g, t), 476, round(h/1.5), spp, **kw)['rgb'], e, .04); return post(x, g, t) if post else x
        f.__module__ = b.__module__; kit.anim(slug, scene, bad, good, h, dur, fps)(f); return b
    return deco

def world(c, s=1.):
    """One even color of light from everywhere."""
    w = b3d.C.scene.world or D_().worlds.new('w'); b3d.C.scene.world = w; w.use_nodes = True; t = w.node_tree; b = next((n for n in t.nodes if n.type == 'BACKGROUND'), None) or t.nodes.new('ShaderNodeBackground'); o = next((n for n in t.nodes if n.type == 'OUTPUT_WORLD'), None) or t.nodes.new('ShaderNodeOutputWorld'); b.inputs[0].default_value = col(c); b.inputs[1].default_value = s; t.links.new(b.outputs[0], o.inputs[0])
def ground(c): return box((0, 0, -.05), (60, 60, .1), mat(c, .85), bevel=0)

def camera(loc, target, lens=50.):
    """Aims a new camera at a point and returns it."""
    cam(loc, target, lens); return b3d.C.scene.camera

# ---------- textures ----------
def image(a, data=False, name='t'):
    """A numpy picture (rows from the top, 0..1) as a Blender image."""
    h, w = a.shape[:2]; i = D_().images.new(name, w, h, float_buffer=False); i.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; q = np.ones((h, w, 4), np.float32); q[..., :3] = a[::-1, :, :3]; i.pixels.foreach_set(q.ravel()); i.update(); return i
def texmat(a, rough=.5, data=False, interp='Linear', ext='REPEAT', **k):
    i = image(a) if isinstance(a, np.ndarray) else a; return mat(nodes=lambda g: dict(base=g('ShaderNodeTexImage', {0: g('ShaderNodeTexCoord').outputs['UV']}, image=i, interpolation=interp, extension=ext).outputs[0]), rough=rough, **k)
def uvs(o, uv):
    """uv: one (u, v) for each face corner, or a function of (face index, vertex index)."""
    l = o.data.uv_layers.new(name='uv') if not o.data.uv_layers else o.data.uv_layers[0]
    if callable(uv): uv = [uv(p.index, v) for p in o.data.polygons for v in p.vertices]
    l.data.foreach_set('uv', np.asarray(uv, np.float32).ravel()); return o
def checker(n=8, w=1024, a='#f3efe6', b='#2b6f8f', letters=True):
    """A UV test picture: numbered checker tiles."""
    c = 476/n; s = f'<rect width="476" height="476" fill="{a}"/>'+''.join(f'<rect x="{i*c}" y="{j*c}" width="{c}" height="{c}" fill="{b}"/>' for i in range(n) for j in range(n) if (i+j) % 2)
    if letters: s += ''.join(f'<text x="{i*c+c/2}" y="{j*c+c*.66}" font-size="{c*.46}" font-weight="700" text-anchor="middle" fill="{a if (i+j)%2 else b}">{"ABCDEFGHJKLMNPQRSTUVWXYZ"[j]}{i+1}</text>' for i in range(n) for j in range(n))
    return svg(s, w, w)[..., :3]
