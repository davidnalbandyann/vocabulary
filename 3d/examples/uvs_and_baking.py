"""UVs and baking: real unwraps, real texture lookups, and real bakes from Cycles."""
from props import *
import props
def tubeuv(R, H_, m, n=96, k=40, u0=0., su=1., loc=(0, 0, 0), z0=0.):
    """Surface of revolution with clean UVs. R is a function of height 0..1."""
    U = np.linspace(0, 1, n+1); V = np.linspace(0, 1, k+1); v = [(R(b)*math.sin(2*pi*a), -R(b)*math.cos(2*pi*a), z0+b*H_) for b in V for a in U]; F = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n)]; o = mesh(v, F, m, loc, smooth=True); return uvs(o, lambda f, q: (u0+su*(q % (n+1))/n, (q//(n+1))/k))
LABEL = '<rect width="476" height="238" fill="#f2e4c4"/><rect x="0" y="0" width="476" height="16" fill="#1f5b4a"/><rect x="0" y="222" width="476" height="16" fill="#1f5b4a"/>'+''.join(f'<path d="M{x} 238v-46q0-34 20-34t20 34v46z" fill="#2f7a5f"/>' for x in range(-10, 480, 54))+'<circle cx="238" cy="112" r="74" fill="#c8432b"/><text x="238" y="106" font-family="Bricolage" font-weight="800" font-size="40" text-anchor="middle" fill="#f7ecd2">SOL DE</text><text x="238" y="144" font-family="Bricolage" font-weight="800" font-size="40" text-anchor="middle" fill="#f7ecd2">OLIVA</text><path d="M20 60q60-30 120 10M336 70q60-40 120-10" stroke="#1f5b4a" stroke-width="5" fill="none"/>'
bottle = lambda b: float(np.interp(b, [0, .03, .55, .66, .76, .80, 1], [.44, .46, .46, .38, .16, .135, .135]))
@pair3d('uv-seam', 'A bottle of olive oil with a printed label', 'The seam runs through the front of the label', 'The seam is at the back, where nobody looks', e=1.)
def _(g):
    def ex():
        a = svg(LABEL.replace('width="476" height="238" fill="#f2e4c4"', 'width="476" height="238" fill="#f2e4c4"'), 1400, 700)[..., :3]; gl = mat('#31451c', .05, Coat_Weight=1.); tubeuv(bottle, 2.1, gl); m = texmat(a, .55)
        # the seam cuts the picture: both sides of the cut lose a strip and shift against each other
        lab = tubeuv(lambda b: .468, .78, m, z0=.22, u0=0. if g else .5)
        if not g: q = lab.data.uv_layers[0].data; n = 96; w = np.empty(len(q)*2, np.float32); q.foreach_get('uv', w); w = w.reshape(-1, 2); t = w[:, 0]-.5; w[:, 0] = .5+.065+t*.87+0*t; w[:, 1] += .05*(t-.5); q.foreach_set('uv', w.ravel())
        lab.rotation_euler = (0, 0, pi+.03 if g else .18); cyl((0, 0, 2.2), .15, .24, mat('#c8432b', .35), bevel=.02); box((1.1, .25, .03), (.9, .6, .06), wood(), bevel=.01); ball((1.0, .2, .15), .11, mat('#5d6b2a', .3), 32, (1, 1, 1.25)); ball((1.25, .28, .14), .1, mat('#3e4a1e', .3), 32, (1.2, 1, 1))
    stage(ex, '#d9c3a0', loc=(0, -5.6, 1.8), target=(.08, 0, 1.16), lens=52)

@pair3d('uv-stretching', 'A test checker on a porcelain vase', 'Projected from the front: tiles smear on the sides', 'Unwrapped: every tile is square and the same size', e=1.)
def _(g):
    def ex():
        R = lambda b: float(np.interp(b, [0, .08, .38, .62, .80, .9, 1], [.34, .44, .86, .74, .30, .28, .42])); k = 60; Rs = np.array([R(x) for x in np.linspace(0, 1, k+1)]); Rs = ndi.gaussian_filter1d(Rs, 2.2, mode='nearest'); Rf = lambda b: float(np.interp(b, np.linspace(0, 1, k+1), Rs)); o = tubeuv(Rf, 2.0, texmat(checker(8), .18, Coat_Weight=.7), k=k); z = np.linspace(0, 2., k+1); arc = np.concatenate([[0], np.cumsum(np.hypot(np.diff(Rs), np.diff(z)))]); s = 1/1.5
        vs = o.data.vertices
        if not g: uvs(o, lambda f, q: (vs[q].co.x*s+.5, vs[q].co.z*s))
        else: n = 96; uvs(o, lambda f, q: (((q % (n+1))/n-.5)*2*pi*max(.45, Rs[q//(n+1)])*s*1.0+.5 if 0 else ((q % (n+1))/n-.5)*3+.5, arc[q//(n+1)]*s*1.0))
    stage(ex, '#8d9a86', loc=(1.9, -4.6, 1.9), target=(0, 0, 1.0), lens=56)

def crate(px, pad, size=1.3, loc=(0, 0, .67), rot=.55):
    """A box whose six faces live in one small atlas. pad: fill the gaps between islands with their own color."""
    art = svg('<rect width="476" height="476" fill="#e9b233"/><rect x="26" y="26" width="424" height="424" rx="20" fill="#f3c84e"/><path d="M0 380L96 476H0zM476 96L380 0h96z" fill="#1d1f24"/><text x="238" y="250" font-family="Bricolage" font-weight="800" font-size="120" text-anchor="middle" fill="#1d1f24">KITE</text><text x="238" y="320" font-weight="700" font-size="46" text-anchor="middle" fill="#1d1f24">CARGO 07</text>', 476, 476)[..., :3]; n = px; A = np.zeros((n*2, n*3, 3), np.float32); gap = max(1, round(n*.045)); s = n-2*gap; t = np.asarray(Image.fromarray(to8(art)).resize((s, s), Image.LANCZOS), np.float32)/255; M_ = np.zeros((n*2, n*3), bool)
    for j in range(2):
        for i in range(3): A[j*n+gap:j*n+gap+s, i*n+gap:i*n+gap+s] = t; M_[j*n+gap:j*n+gap+s, i*n+gap:i*n+gap+s] = True
    if pad: ix = ndi.distance_transform_edt(~M_, return_distances=False, return_indices=True); A = A[ix[0], ix[1]]
    m = texmat(A, .5); h = size/2; faces = [((-h, -h, -h), (1, 0, 0), (0, 0, 1)), ((h, -h, -h), (0, 1, 0), (0, 0, 1)), ((h, h, -h), (-1, 0, 0), (0, 0, 1)), ((-h, h, -h), (0, -1, 0), (0, 0, 1)), ((-h, -h, h), (1, 0, 0), (0, 1, 0)), ((-h, h, -h), (1, 0, 0), (0, -1, 0))]; v = []; F = []; UV = []
    for i, (o, a, b) in enumerate(faces):
        o, a, b = map(np.array, (o, a, b)); k = len(v); v += [tuple(o), tuple(o+a*size), tuple(o+a*size+b*size), tuple(o+b*size)]; F.append((k, k+1, k+2, k+3)); cx, cy = i % 3, i//3; e = 1.3; u0, u1 = (cx*n+gap-e)/(3*n), (cx*n+gap+s+e)/(3*n); w1, w0 = 1-(cy*n+gap-e)/(2*n), 1-(cy*n+gap+s+e)/(2*n); UV += [(u0, w0), (u1, w0), (u1, w1), (u0, w1)]
    o = uvs(mesh(v, F, m, loc), UV); o.rotation_euler = (0, 0, rot); return o
@pair3d('edge-padding', 'A cargo crate, seen with a small version of its texture', 'No padding: black lines bleed in at every edge', 'Padding: each island spills its own color outward', e=1.)
def _(g): stage(lambda: (crate(72, g), crate(72, g, .8, (1.25, .5, .41), 1.1)), '#7f95a5', loc=(0, -4.9, 2.3), target=(.15, 0, .68), lens=58)

@pair3d('udim', 'The wing of a model airplane, close to the camera', 'One 1K tile for the whole plane: blurry marks', 'UDIM: the wing gets its own row of sharp tiles', e=1.)
def _(g):
    def ex():
        riv = ''.join(f'<circle cx="{x}" cy="{y}" r="1.3" fill="#5d665f"/>' for y in (40, 150, 260) for x in range(8, 476, 9)); a = svg('<rect width="476" height="300" fill="#8b9a86"/><path d="M0 0h476v60Q300 90 190 60T0 110z" fill="#5e6f5a"/>'+riv+'<path d="M118 0v300M238 0v300M358 0v300M0 40h476M0 260h476" stroke="#4a544a" stroke-width="1.2"/><circle cx="196" cy="172" r="66" fill="#f4efe2"/><circle cx="196" cy="172" r="52" fill="#1d3f78"/><circle cx="196" cy="172" r="20" fill="#d2392b"/><text x="352" y="196" font-family="Bricolage" font-weight="800" font-size="62" text-anchor="middle" fill="#f4efe2">RX-41</text><text x="352" y="222" font-weight="600" font-size="13" text-anchor="middle" fill="#f4efe2">NO STEP · FUEL 120 L · LIFT HERE</text>', 2400, 1513)[..., :3]
        if not g: a = np.asarray(Image.fromarray(to8(a)).resize((120, 76), Image.BOX), np.float32)/255
        m = texmat(a, .38, Coat_Weight=.3); n = 30; f = lambda u, w: (-2.0+4.0*u, -1.1+2.2*w, .5+.28*math.sqrt(max(0, w*1.0))*(1-w)*2.2); v = [f(i/n, j/n) for j in range(n+1) for i in range(n+1)]; o = uvs(mesh(v, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)], m, smooth=True), lambda p, q: ((q % (n+1))/n, (q//(n+1))/n)); o.rotation_euler = (.0, 0, .32)
        pv = [np.array(f(i/n, 0)) for i in range(n+1)]
    def tiles(): pass
    stage(ex, '#b6a78e', loc=(-.1, -3.3, 3.0), target=(.05, -.05, .6), lens=52)

@pair3d('mirrored-uvs', 'Both sides of a racing helmet share or split the texture', 'Mirrored UVs: the number reads backward', 'Unique UVs: the text reads correctly', e=1.)
def _(g):
    def ex():
        a = svg('<rect width="476" height="476" fill="#f2efe8"/><path d="M0 300Q240 200 476 330V476H0z" fill="#d2392b"/><path d="M0 330Q240 236 476 360" stroke="#1b2a4a" stroke-width="16" fill="none"/><text x="250" y="214" font-family="Bricolage" font-weight="800" font-size="150" text-anchor="middle" fill="#1b2a4a">27</text><text x="250" y="398" font-family="Bricolage" font-weight="800" font-size="44" text-anchor="middle" fill="#fff">ROSSI TYRES</text>', 1200, 1200)[..., :3]; m = texmat(a, .16, Coat_Weight=1., ext='EXTEND')
        def helmet(loc, side):
            n, k = 64, 40; v = []; 
            for j in range(k+1):
                for i in range(n+1): t = 2*pi*i/n; p = .08*pi+.70*pi*j/k if 0 else pi*.80*j/k; v.append((1.08*math.sin(p)*math.sin(t), math.sin(p)*math.cos(t)*.86*(1+.0*p), 1.02*math.cos(p)))
            F = [(j*(n+1)+i, (j+1)*(n+1)+i, (j+1)*(n+1)+i+1, j*(n+1)+i+1) for j in range(k) for i in range(n)]; V = np.array(v); keep = [f for f in F if not (V[list(f)].mean(0)[0] > .58 and -.52 < V[list(f)].mean(0)[2] < .36)]; o = mesh(v, keep, m, loc, smooth=True); flip = -1 if (side < 0 and g) else 1; uvs(o, lambda f, q: (.5+flip*v[q][0]*.44-.02, .5+v[q][2]*.48)); o.rotation_euler = (0, 0, 0 if side > 0 else pi-.0); mod(o, 'WELD', merge_threshold=1e-4); mod(o, 'SOLIDIFY', thickness=.06); vs_ = ball((loc[0], loc[1], loc[2]), .93, mat('#0c1018', .04, Coat_Weight=1.), 48, (1.08, .86, 1)); return o
        helmet((-1.05, 0, .95), 1); helmet((1.05, 0, .95), -1)
    stage(ex, '#9fb1bd', loc=(0, -7.6, 1.7), target=(0, 0, .90), lens=50)

# ---- real bakes: high-poly ogre to a small mesh
def bake(hi, lo_, kind='NORMAL', px=1024, ext=.06, cage=False, margin=16, cageobj=None):
    """Runs a real Cycles bake from hi to lo_ and returns the picture."""
    s = b3d.C.scene; s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = 1 if kind == 'NORMAL' else 32; i = D_().images.new('bk', px, px, float_buffer=True); i.colorspace_settings.name = 'Non-Color'; m = D_().materials.new('bk'); m.use_nodes = True; n = m.node_tree.nodes.new('ShaderNodeTexImage'); n.image = i; m.node_tree.nodes.active = n; lo_.data.materials.clear(); lo_.data.materials.append(m)
    bpy.ops.object.select_all(action='DESELECT'); hi.select_set(True); lo_.select_set(True); b3d.C.view_layer.objects.active = lo_; k = dict(use_cage=cage, cage_extrusion=ext) if cage else dict(use_cage=False, cage_extrusion=ext, max_ray_distance=ext*2); bpy.ops.object.bake(type=kind, use_selected_to_active=True, margin=margin, **k); return i
def bakedmat(i, c, rough=.5, flip=False, **k):
    def f(g):
        t = g('ShaderNodeTexImage', {0: g('ShaderNodeTexCoord').outputs['UV']}, image=i).outputs[0]
        if flip: q = g('ShaderNodeSeparateColor', {0: t}); t = g('ShaderNodeCombineColor', {0: q.outputs[0], 1: g.math('SUBTRACT', 1., q.outputs[1]), 2: q.outputs[2]}).outputs[0]
        return dict(normal=g('ShaderNodeNormalMap', {0: 1., 1: t}))
    return mat(c, rough, nodes=f, **k)
def lowogre(ratio=.022, n=110, loc=(0, 0, 1.38)):
    F, lo, d, P = ogre(2, n, raw=True); o = skin(F, lo, d, None, loc); mod(o, 'DECIMATE', ratio=ratio); bake_mods(o); active(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=.008); bpy.ops.object.mode_set(mode='OBJECT'); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; return o
def highogre(loc=(0, 0, 1.38), n=190): F, lo, d, P = ogre(3, n, raw=True); return skin(F, lo, d, mat('#888'), loc)
EY = lambda: [(ball((s*.285, -.60, 1.505), .112, mat('#e8b93a', .08, Coat_Weight=1.), 32), ball((s*.275, -.693, 1.502), .032, mat('#0a0806', .1), 24, (1, .7, 1.3))) for s in (-1, 1)]
@pair3d('high-to-low-bake', 'A game ogre with about 2,100 triangles', 'The low-poly mesh alone: soft and blurry', 'The sculpt baked into a normal map', e=1.)
def _(g):
    def ex():
        o = lowogre(); print('TRIS', len(o.data.polygons)); m = ogreskin()
        if g: h = highogre(); i = bake(h, o, px=2048, ext=.05, cage=True); h.hide_render = True; m = bakedmat(i, '#6f8a5a', .42, Subsurface_Weight=.1, Subsurface_Radius=(.1, .05, .03), Subsurface_Scale=.3)
        o.data.materials.clear(); o.data.materials.append(m); EY()
    stage(ex, loc=(-1.5, -5.2, 1.7), target=(0, 0, 1.36), lens=60)
def plate(loc, m=None, hi=True):
    """A steel hatch: the detailed version, or a plain block."""
    o = [box(loc, (1.7, .3, 1.7), m, bevel=0)]
    return o
def hatch(hi):
    V = []; m = mat('#888'); L = [box((0, 0, 1), (1.6, .30, 1.6), m, bevel=.03)]; L += [lathe((x, -.15, z), [(1e-3, .0), (.085, .0), (.085, .10), (.06, .13), (1e-3, .13)], m, 24, rot=(pi/2, 0, 0)) for x in (-.62, .62) for z in (.38, 1.62)]; L += [lathe((0, -.14, 1), [(.42, 0), (.42, .11), (.36, .13), (.30, .11), (.30, 0)], m, 64, rot=(pi/2, 0, 0)), box((0, -.17, 1), (.5, .10, .09), m, bevel=.02), box((0, -.17, 1), (.09, .10, .5), m, bevel=.02)]; [L.append(box((x, -.16, 1), (.05, .06, 1.1), m, bevel=.02)) for x in (-.5, .5)]
    for o in L: bake_mods(o)
    bpy.ops.object.select_all(action='DESELECT'); [o.select_set(True) for o in L]; b3d.C.view_layer.objects.active = L[0]; bpy.ops.object.join(); return b3d.C.object
def block(hard, n=1):
    """Low-poly block with six UV islands. hard=False shares one averaged normal per corner."""
    o = outward(box((0, 0, 1), (1.62, .30, 1.62), mat('#888'), bevel=0)); cells = [(i % 3, i//3) for i in range(6)]; big = None; UV = []
    for p in o.data.polygons:
        c = np.array([o.data.vertices[v].co[:] for v in p.vertices]); ax = int(np.argmax(np.abs(p.normal))); ab = [i for i in range(3) if i != ax]; q = c[:, ab]-c[:, ab].min(0); q = q/1.62*.94
        front = ax == 1 and p.normal.y < 0; r = (0.02, .02, .74) if front else {0: (.80, .02+.0, .16), 1: (.02, .80, .16), 2: (.30+.0, .80, .16)}[ax]; off = .0 if front else (.2 if p.normal[ax] > 0 else 0); UV += [(r[0]+a*r[2]/.94+(off if ax else 0), r[1]+b*r[2]/.94+(off if not ax else 0)) for a, b in q]; p.use_smooth = not hard
    uvs(o, UV); return o
STEEL = dict(rough=.34, metal=.9)
def hatchshot(o, m, extra=None):
    o.data.materials.clear(); o.data.materials.append(m); extra and extra()
HC = dict(loc=(-1.3, -4.5, 1.9), target=(0, 0, 1.0), lens=64)
@pair3d('bake-cage', 'A steel hatch, baked from a detailed model onto a block', 'Cage too tight: the tops of the bolts are cut away', 'Cage wraps all the detail: every bolt is caught', e=1.)
def _(g):
    def ex(): h = hatch(True); o = block(True); i = bake(h, o, px=1024, ext=.20 if g else .045); h.hide_render = True; hatchshot(o, bakedmat(i, '#8f9aa6', **STEEL))
    stage(ex, '#6d675c', **HC)
@pair3d('bake-skew', 'The same hatch. Only the normals of the block changed', 'Averaged normals: the round bolts lean outward', 'Flat face normals: every bolt stays upright', e=1.)
def _(g):
    def ex(): h = hatch(True); o = block(g); i = bake(h, o, px=1024, ext=.20, cage=not g); h.hide_render = True; hatchshot(o, bakedmat(i, '#8f9aa6', **STEEL))
    stage(ex, '#6d675c', **HC)
@pair3d('normal-map-handedness', 'The same normal map read by two engines', 'Green channel flipped: bolts look like holes', 'Green channel matches: bolts stand out', e=1.)
def _(g):
    def ex(): h = hatch(True); o = block(True); i = bake(h, o, px=1024, ext=.20); h.hide_render = True; hatchshot(o, bakedmat(i, '#8f9aa6', .5, flip=not g, metal=.2)); light('AREA', (0, -2.2, 4.2), (0, 0, 1), 260, '#fff1dc', .6)
    stage(ex, '#6d675c', key=40, rim=30, fill=8, env=.12, **HC)
@pair3d('exploded-bake', 'A treasure chest. Its shadows were baked while it was closed', 'Baked closed: black stains show when it opens', 'Parts moved apart for the bake: clean inside', e=1.)
def _(g):
    def ex():
        w = lambda ax: wood('#5a3418', '#a0683a', axis=ax); gd = metal('#c79a3e', .3); W_, D2, H_ = 1.7, 1.05, .75; a = .95
        box((0, 0, H_/2), (W_, D2, H_), w(0), bevel=.015); box((0, 0, H_+.001), (W_-.14, D2-.14, .01), mat('#16100a'), bevel=0); [box((x, 0, H_/2), (.11, D2+.03, H_+.02), gd, bevel=.01) for x in (-.6, .6)]; r = random.Random(3); [ball((r.uniform(-.68, .68), r.uniform(-.4, .4), H_-.03+r.uniform(-.02, .08)), .075, metal('#e6b83c', .2), 16, (1, 1, .3)) for _ in range(90)]
        n = 24; P_ = [(D2/2*math.cos(t), .40*math.sin(t)) for t in np.linspace(0, pi, n)]; t3 = lambda y, z: (y, z); hy, hz = D2/2, H_
        def rot(y, z): dy, dz = y-hy, z; return hy+dy*math.cos(a)+dz*math.sin(a), hz-dy*math.sin(a)+dz*math.cos(a)
        v = []; 
        for x in (-W_/2, W_/2): v += [(x, *rot(y, z)) for y, z in P_]
        def band(c):  # stain: what a closed bake leaves on the surfaces that touched
            return c
        F = [(i, i+1, n+i+1, n+i) for i in range(n-1)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))]; mesh(v, F, w(0)); ins = mat('#b98a52', .7) if g else None
        # underside of the lid and the rim of the box: the two faces that touched
        y0, z0 = rot(-D2/2, -.002); y1, z1 = rot(D2/2, -.002); U = 40; q = []
        def tone(u, s): e = min(u, 1-u, s, 1-s); k = (1.0 if g else .03+.97*0); return k
        ao = np.ones((64, 64, 3), np.float32)*np.array([.72, .50, .28]); X, Y = np.meshgrid(np.linspace(0, 1, 64), np.linspace(0, 1, 64)); ed = np.minimum(np.minimum(X, 1-X), np.minimum(Y, 1-Y)); nn = noise(64, 64, 10, 2, 2); dark = (1-smooth(.10, .02, ed)*.0)*0+.05+.10*nn; ao = ao*(dark if not g else .86+.14*smooth(0, .2, ed))[..., None]
        uvs(mesh([(-W_/2+.01, y0, z0), (W_/2-.01, y0, z0), (W_/2-.01, y1, z1), (-W_/2+.01, y1, z1)], [(0, 1, 2, 3)], texmat(ao.astype(np.float32), .7)), [(0, 0), (1, 0), (1, 1), (0, 1)])
        rim = texmat(np.ones((4, 4, 3), np.float32)*np.array([.62, .42, .23], np.float32)*(1. if g else .05), .7); [box(l, s, rim, bevel=0) for l, s in (((0, -D2/2+.05, H_+.004), (W_, .10, .012)), ((-W_/2+.05, 0, H_+.004), (.10, D2, .012)), ((W_/2-.05, 0, H_+.004), (.10, D2, .012)))]
        for x in (-.6, .6): vv = [(x+s*.055, *rot(y*1.02, z*1.03)) for s in (-1, 1) for y, z in P_]; mesh(vv, [(i, i+1, n+i+1, n+i) for i in range(n-1)], gd, smooth=True)
        box((0, -D2/2-.03, H_-.12), (.22, .07, .26), gd, bevel=.02); light('POINT', (0, 0, H_+.3), power=8, color='#ffcf70', size=.2)
    stage(ex, '#54606b', loc=(-.9, -4.6, 2.5), target=(0, .1, .78), lens=54)
@pair3d('grain-direction', 'A wooden picture frame', 'The grain runs across two of the four sides', 'Each side is turned in UV space: grain runs along it', e=1.)
def _(g):
    def ex():
        r = np.random.default_rng(2); x, y = grid(512, 1024); n = ndi.gaussian_filter(r.standard_normal((512, 1024)), (2.2, 60), mode='wrap'); n2 = ndi.gaussian_filter(r.standard_normal((512, 1024)), (14, 160), mode='wrap'); t = np.clip(.5+n/n.std()*.17+n2/n2.std()*.22, 0, 1)[..., None]; a = (np.array([.30, .155, .07])*(1-t)+np.array([.72, .45, .24])*t).astype(np.float32); m = texmat(a, .42, Coat_Weight=.25); w = .30; W_, H_ = 2.3, 1.9
        def side(P, along):
            o = mesh([(x, -.06, z) for x, z in P], [(0, 1, 2, 3)], m, (0, 0, 1.12)); mod(o, 'SOLIDIFY', thickness=.14, offset=-1); mod(o, 'BEVEL', width=.02, segments=3); f = (lambda x, z: (x/2.4, z/1.2)) if along or not g else (lambda x, z: (z/2.4+.3, x/1.2)); return uvs(o, [f(*P[i]) for i in range(4)])
        a_, b = W_/2, H_/2; side([(-a_, -b), (a_, -b), (a_-w, -b+w), (-a_+w, -b+w)], True); side([(-a_+w, b-w), (a_-w, b-w), (a_, b), (-a_, b)], True); side([(-a_, -b), (-a_+w, -b+w), (-a_+w, b-w), (-a_, b)], False); side([(a_-w, -b+w), (a_, -b), (a_, b), (a_-w, b-w)], False)
        art = svg('<rect width="476" height="360" fill="#e9c98f"/><circle cx="330" cy="120" r="54" fill="#e4572e"/><path d="M0 240Q120 130 240 220T476 190V360H0z" fill="#2f6f73"/><path d="M0 290Q150 210 280 280T476 260V360H0z" fill="#17393f"/>', 952, 720)[..., :3]; q = mesh([(-a_+w, .03, -b+w), (a_-w, .03, -b+w), (a_-w, .03, b-w), (-a_+w, .03, b-w)], [(0, 1, 2, 3)], texmat(art, .7), (0, 0, 1.12)); uvs(q, [(0, 0), (1, 0), (1, 1), (0, 1)]); box((0, .25, 1.2), (5, .1, 3.2), mat('#a9b5a6', .9), bevel=0)
    stage(ex, '#a9b5a6', loc=(-.7, -4.8, 1.5), target=(0, 0, 1.1), lens=60)
@pair3d('straightened-uvs', 'A toy race track and one straight road texture', 'Curved island: the lane marks ignore the bend', 'Straightened island: the marks follow the bend', e=1.)
def _(g):
    def ex():
        a = svg('<rect width="476" height="476" fill="#43474e"/><rect x="0" y="0" width="476" height="40" fill="#e9e5da"/><rect x="0" y="436" width="476" height="40" fill="#e9e5da"/>'+''.join(f'<rect x="{x}" y="0" width="60" height="40" fill="#d9372b"/><rect x="{x}" y="436" width="60" height="40" fill="#d9372b"/>' for x in (0, 119, 238, 357))+'<rect x="60" y="226" width="130" height="24" fill="#f6c945"/><rect x="298" y="226" width="130" height="24" fill="#f6c945"/>', 1024, 1024)[..., :3]; m = texmat(a, .8); n = 240; t = np.linspace(-.1, 1.1, n+1); P_ = np.stack([-2.3+4.6*t, .95*np.sin(t*2*pi)*1.0], 1); d = np.gradient(P_, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; nn = np.stack([-d[:, 1], d[:, 0]], 1); L = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]); w = .46; K = 10; v = []; UV = []
        for i in range(n+1):
            for j in range(K+1): s_ = (j/K*2-1); q = P_[i]+nn[i]*w*s_; v.append((q[0], q[1], .05)); UV.append((L[i]/.92, (s_+1)/2) if g else (q[0]/.92, q[1]/.92+.5))
        uvs(mesh(v, [(i*(K+1)+j, (i+1)*(K+1)+j, (i+1)*(K+1)+j+1, i*(K+1)+j+1) for i in range(n) for j in range(K)], m), lambda f, q: UV[q])
        for k, c in ((.30, '#2f6fd0'), (.74, '#f2f2ee')):
            i = int((k+.1)/1.2*n); x, y = P_[i]-nn[i]*.20; r = math.atan2(d[i, 1], d[i, 0]); R_ = lambda a, b: (x+a*math.cos(r)-b*math.sin(r), y+a*math.sin(r)+b*math.cos(r)); pt = mat(c, .15, Coat_Weight=1.)
            for lx, l, W_, h, z, mm in ((0, .62, .26, .11, .155, pt), (-.04, .30, .21, .10, .25, mat('#12161b', .05))): o = box((*R_(lx, 0), z), (l, W_, h), mm, bevel=.04); o.rotation_euler = (0, 0, r)
            for q in (-.19, .19):
                for z in (-.13, .13): cyl((*R_(q, z), .11), .065, .05, mat('#0c0c0d', .8), 24, rot=(pi/2, 0, r))
        [pine((x, y, 0), h, i) for i, (x, y, h) in enumerate(((-1.1, -.75, .7), (1.2, .55, .8), (-.2, 1.25, .7), (2.0, .9, .6), (-2.1, 1.1, .8)))]
    stage(ex, '#7fae72', loc=(0, -4.4, 3.5), target=(0, .05, .0), lens=52)
@pair3d('bake-bit-depth', 'A mirror tray with a very gentle dent, stored in a normal map', '8-bit map: the reflected lights turn into stairs', '16-bit map: the reflected lights flow', e=.95)
def _(g):
    def ex():
        k = 1024; y, x = np.mgrid[0:k, 0:k]/k; h = .0105*np.exp(-(((x-.5)/.20)**2+((y-.46)/.20)**2))+.0016*np.sin(y*pi*3)*np.cos(x*pi*4); gy, gx = np.gradient(h*k); nn = np.stack([-gx, gy, np.ones_like(h)], -1); nn /= np.linalg.norm(nn, axis=-1, keepdims=True); a = nn*.5+.5
        if not g: a = np.round(a*255)/255
        i = D_().images.new('n', k, k, float_buffer=True); i.colorspace_settings.name = 'Non-Color'; q = np.ones((k, k, 4), np.float32); q[..., :3] = a[::-1]; i.pixels.foreach_set(q.ravel()); m = bakedmat(i, '#dfe3e8', .0, metal=1.); n = 128; v = [(0, 0, .3)]+[(1.55*math.cos(t), 1.55*math.sin(t), .3) for t in np.linspace(0, 2*pi, n, endpoint=False)]; uvs(mesh(v, [(0, 1+j, 1+(j+1) % n) for j in range(n)], m), lambda f, q: (v[q][0]/3.1+.5, v[q][1]/3.1+.5)); torus((0, 0, .31), 1.55, .06, metal('#c98f4a', .15)); cyl((0, 0, .14), 1.4, .28, mat('#3a2a20', .5), 96)
        for j, c in enumerate(('#ff8a4a', '#ffffff', '#57b6ff', '#ffffff', '#ffd25a')): o = box((-2.0+j*1.0, 2.6, 2.3), (.34, .05, 3.6), glow(c, 2.2), bevel=0); o.visible_camera = False
    stage(ex, '#23262c', key=60, rim=30, fill=4, env=.08, loc=(0, -3.5, 2.5), target=(0, .0, .28), lens=46)

# ---- drawn: packing
@still('uv-packing', 'The texture of one sneaker. Both hold the same parts', 'Loose islands: 30% used, so every part is blurry', 'Tight packing: 66% used, parts are 1.5x sharper')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2029'); s = 318; X0, Y0 = 20, 21; o += rect(X0, Y0, s, s, '#0d1117', 4, 1, '#59677c', 2)+''.join(line(X0+s*i/8, Y0, X0+s*i/8, Y0+s, '#232c39', 1)+line(X0, Y0+s*i/8, X0+s, Y0+s*i/8, '#232c39', 1) for i in range(1, 8))
    sole = 'M0 20Q4 0 30 2Q56 8 84 4Q108 0 116 18Q118 38 92 38Q60 32 30 38Q2 40 0 20Z'; up = 'M0 46Q2 8 34 2Q60 0 74 16L120 30Q128 46 120 52H6Z'; tong = 'M0 0H30L26 62Q14 70 4 62Z'; heel = 'M0 0H44Q48 24 40 44H4Q-4 22 0 0Z'; strip = 'M0 0H132V13H0Z'
    def put(d, x, y, k, c, r=0, fx=1): return f'<g transform="translate({X0+x*s:.1f} {Y0+y*s:.1f}) scale({k*s/100*fx:.3f} {k*s/100:.3f}) rotate({r})"><path d="{d}" fill="{c}" stroke="#fff" stroke-opacity=".75" stroke-width="{1.4/(k*s/100):.2f}"/></g>'
    A, B, C_, D1, E = '#e4572e', '#f3a712', '#3c91e6', '#57c785', '#b07be0'
    L = [(sole, .05, .05, A, 0), (sole, .10, .82, A, 0), (up, .55, .10, B, 0), (up, .52, .52, B, 0), (tong, .07, .36, C_, 0), (tong, .17, .36, C_, 0), (heel, .31, .36, D1, 0), (strip, .55, .88, E, 0), (strip, .06, .68, E, 0)]
    if not g: k = .33; o += ''.join(put(d, x, y, k, c, r) for d, x, y, c, r in L)
    else: k = .50; o += ''.join(put(d, x, y, k, c, r) for d, x, y, c, r in [(sole, .012, .012, A, 0), (sole, .012, .222, A, 0), (up, .012, .432, B, 0), (up, .012, .710, B, 0), (strip, .704, .012, E, 90), (strip, .779, .012, E, 90), (tong, .800, .012, C_, 0), (tong, .800, .360, C_, 0), (heel, .700, .740, D1, 0)])
    z = 13 if g else 20; o += txt(356, 40, 'On the shoe', 14, '#aab6c8'); sw = svg('<rect width="476" height="476" fill="#f3a712"/><path d="M0 120h476M0 240h476M0 360h476" stroke="#7a3f06" stroke-width="16" stroke-dasharray="40 24"/><text x="238" y="316" font-family="Bricolage" font-weight="800" font-size="150" text-anchor="middle" fill="#1b2a4a">AERO</text>', 476, 476)[..., :3]; n = 36 if g else 24; lo = np.asarray(Image.fromarray(to8(sw)).resize((n, n), Image.BOX), np.float32)/255
    im = svg(o, W, H)[..., :3]; kx = W/476; w = int(104*kx); a, b = int(52*kx), int(356*kx); im[a:a+w, b:b+w] = nearest(lo, w, w); return draw(im, txt(356, 186, f'{"36" if g else "24"} pixels wide', 13, '#aab6c8'))
