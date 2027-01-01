"""Hair, scattering, 3D type, and procedural motion graphics."""
from props import *
import props
def strands(P, N_, L, m, r0=.006, seg=8, curl=0., grav=.0, clump=None, seed=1, comb=None, taper=True):
    """Hair as real curves. P, N_: roots and directions (n, 3). L: lengths. clump: (k, amount) pulls strands to k guides."""
    g = np.random.default_rng(seed); n = len(P); t = np.linspace(0, 1, seg)[None, :, None]; D = N_.copy()
    if comb is not None: D = D+comb; D /= np.linalg.norm(D, axis=1)[:, None]
    Q = P[:, None]+D[:, None]*L[:, None, None]*t+np.array([0, 0, -1.])*(grav*L[:, None, None]*t**2)
    if clump:
        from scipy.spatial import cKDTree
        k, a = clump; idx = g.choice(n, min(k, n), replace=False); _, j = cKDTree(P[idx]).query(P); Q = Q*(1-a*t**1.3)+Q[idx][j]*(a*t**1.3)
        if curl: ph = (g.random(len(idx))*6.28)[j][:, None, None]; u = np.cross(D, [0, 0, 1.]); u /= np.linalg.norm(u, axis=1)[:, None]+1e-6; w = np.cross(D, u); Q = Q+curl*t*(np.cos(t*9+ph)*u[:, None]+np.sin(t*9+ph)*w[:, None])
    c = D_().hair_curves.new('h'); c.add_curves([seg]*n); c.position_data.foreach_set('vector', Q.astype(np.float32).ravel()); R = (r0*(1-.85*t if taper else np.ones_like(t))*np.ones((n, 1, 1))).astype(np.float32); a = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', R.ravel()); o = bpy.data.objects.new('hair', c); b3d.C.scene.collection.objects.link(o); c.materials.append(m); return o
def hairmat(a, b, rough=.35):
    """Strand color varies from hair to hair and lightens toward the tip."""
    m = D_().materials.new('hr'); m.use_nodes = True; t = m.node_tree; q = N(t); h = q('ShaderNodeHairInfo'); c = q.mix(q.math('ADD', q.math('MULTIPLY', h.outputs['Random'], .6), q.math('MULTIPLY', h.outputs['Intercept'], .4)), a, b); s = q('ShaderNodeBsdfHairPrincipled', {'Color': c, 'Roughness': rough, 'Radial Roughness': .4}, parametrization='COLOR'); t.links.new(s.outputs[0], t.nodes['Material Output'].inputs[0]); return m
def sphere_pts(n, seed=1, zmin=-1.):
    g = np.random.default_rng(seed); v = g.normal(size=(n*3, 3)); v /= np.linalg.norm(v, axis=1)[:, None]; return v[v[:, 2] > zmin][:n]
def cat(fur, c='#d98a4a'):
    """A round kitten head and body made of balls. fur(center, radius, scale, part) adds the hair."""
    sk = mat('#b5703a', .8); P_ = [((0, .15, .55), .62, (1, .95, .9), 'b'), ((0, -.12, 1.38), .52, (1.08, .92, .92), 'h')]
    for a, r, s, k in P_: ball(a, r, sk, 48, s); fur(a, r, s, k)
    for s in (-1, 1): mesh([(s*.16, -.10, 1.78), (s*.50, -.08, 1.62), (s*.43, -.10, 2.10), (s*.33, .05, 1.72)], [(0, 1, 2), (1, 3, 2), (3, 0, 2)], sk); ball((s*.20, -.555, 1.43), .085, mat('#7fbf4a', .05, Coat_Weight=1.), 32); ball((s*.20, -.625, 1.43), .045, mat('#050505', .05, Coat_Weight=1.), 24, (.55, .6, 1.2)); ball((s*.30, -.42, .10), .15, sk, 32, (1, 1.3, .7)); fur((s*.30, -.42, .10), .15, (1, 1.3, .7), 'p')
    ball((0, -.62, 1.28), .045, mat('#d9706f', .3), 24, (1.3, .7, .8)); [tube([(s*.10, -.60, 1.22+.03*i), (s*.42, -.70, 1.24+.07*i), (s*.66, -.64, 1.20+.10*i)], .004, mat('#fff', .4), res=6) for s in (-1, 1) for i in (-1, 0, 1)]
def furon(a, r, s, k, n, L, m, seed=3, **kw):
    v = sphere_pts(n, seed); P = np.array(a)+v*r*np.array(s); D = v/np.array(s); D /= np.linalg.norm(D, axis=1)[:, None]
    if k == 'h': keep = ~((D[:, 1] < -.5) & (np.abs(np.abs(P[:, 0])-.20) < .10) & (np.abs(P[:, 2]-1.43) < .09)) & ~((np.abs(P[:, 0]) < .07) & (np.abs(P[:, 2]-1.28) < .06) & (D[:, 1] < 0)); P, D = P[keep], D[keep]
    sc = {'h': np.where((D[:, 1] < -.55), .35, 1.), 'p': .45, 'b': 1.15}[k]*np.ones(len(P)); g = np.random.default_rng(seed); return strands(P, D, L*sc*(.7+.5*g.random(len(P))), m, seed=seed, **kw)
CATV = dict(loc=(-.9, -5.0, 1.7), target=(0, 0, 1.06), lens=62)
@pair3d('hair-clumping', 'A kitten, about 90,000 hairs', 'Every hair stands alone: a dandelion', 'Clumps: hairs lean together into small tufts', e=1.05, spp=40)
def _(g):
    def ex(): m = hairmat('#b5652a', '#f0c088'); cat(lambda a, r, s, k: furon(a, r, s, k, {'b': 42000, 'h': 40000, 'p': 5000}[k], .24, m, grav=.35, comb=np.array([0, .25, -.55]), r0=.0030, clump=(int(700*(1 if k != 'p' else .15)), .80) if g else None))
    stage(ex, '#7f9fa0', **CATV)
@pair3d('fur-density', 'A bear cub plush', 'Sparse hair: the skin shows through', 'Dense undercoat: the skin disappears', e=1.05, spp=40)
def _(g):
    def ex():
        m = hairmat('#3b2415', '#a8774a'); sk = mat('#c98f7a', .7)
        def f(a, r, s, n, L=.13): ball(a, r, sk, 48, s); furon(a, r, s, 'x' if 0 else 'b', int(n*(1. if g else .07)), L, m, grav=.25, comb=np.array([0, .1, -.4]), r0=.0036, clump=(900, .35))
        f((0, .1, .55), .58, (1, .9, 1), 34000); f((0, -.05, 1.38), .46, (1.05, .95, .95), 30000); [f((s*.36, .0, 1.76), .16, (1, .6, 1), 5000, .07) for s in (-1, 1)]; [f((s*.55, -.15, .72), .17, (1, 1, 1.9), 7000, .10) for s in (-1, 1)]; [f((s*.34, -.45, .17), .19, (1, 1.4, .9), 7000, .09) for s in (-1, 1)]; ball((0, -.50, 1.28), .20, mat('#d9b08a', .9), 32, (1.1, .8, .8)); ball((0, -.67, 1.34), .06, mat('#15100c', .15), 24, (1.3, .7, .9)); [ball((s*.18, -.53, 1.50), .05, mat('#0a0806', .05, Coat_Weight=1.), 24) for s in (-1, 1)]
    stage(ex, '#c7b48f', **CATV)
@pair3d('flyaway-hairs', 'A bun of brown hair from behind', 'A perfect outline: it looks like a wig', 'Flyaways: a few loose hairs catch the light', e=1.1, spp=48)
def _(g):
    def ex():
        m = hairmat('#2f1a0e', '#8a5630', .28); sk = mat('#d9a27c', .5, Subsurface_Weight=.2, Subsurface_Scale=.2); ball((0, 0, 1.25), .66, mat('#2f1a0e', .8), 64, (1, 1.05, 1.05)); tube([(0, .05, .2), (0, .05, 1.0)], .27, sk); lathe((0, .08, -.25), [(1.15, 0), (.95, .30), (.45, .52), (.34, .56)], cloth('#3f6f7f', 40), 64); [ball((s*.67, -.05, 1.12), .12, sk, 32, (.4, .8, 1.2)) for s in (-1, 1)]; v = sphere_pts(16000, 4, -.55); v = v[~((v[:, 1] > .25) & (v[:, 2] < .1))]; P = np.array([0, 0, 1.25])+v*.66*np.array([1, 1.05, 1.05]); B = np.array([0, -.42, 1.90]); g_ = np.random.default_rng(1); t = np.linspace(0, 1, 12)[None, :, None]; S0 = P[:, None]; d = B-P; Q = P[:, None]+d[:, None]*t; c = Q-np.array([0, 0, 1.25]); rr = np.linalg.norm(c/np.array([1, 1.05, 1.05]), axis=2, keepdims=True); Q = np.array([0, 0, 1.25])+c*np.maximum(1, .69/rr)*(1+.02*g_.random((len(P), 1, 1)))
        def raw(Q, r0): c = D_().hair_curves.new('h'); n, sg = Q.shape[:2]; c.add_curves([sg]*n); c.position_data.foreach_set('vector', Q.astype(np.float32).ravel()); a = c.attributes.get('radius') or c.attributes.new('radius', 'FLOAT', 'POINT'); a.data.foreach_set('value', np.full(n*sg, r0, np.float32)); o = bpy.data.objects.new('h', c); b3d.C.scene.collection.objects.link(o); c.materials.append(m)
        raw(Q, .0042); n = 12000; a0 = g_.random(n)*6.28; ph = g_.random(n)*6.28; s = np.linspace(0, 1, 24)[None]; A = a0[:, None]+s*4.5; q = ph[:, None]+A*.9; rb = .17+.02*g_.random((n, 1)); R = .21+rb*np.cos(q)*.95; raw(np.stack([R*np.cos(A), np.full_like(A, 0)-.50+R*np.sin(A)*.55-.02, 2.02+rb*np.sin(q)+R*np.sin(A)*.35], -1), .0042); torus((0, -.40, 1.84), .17, .035, mat('#d9475a', .5), (.55, 0, 0))
        if g:
            k = 420; v = sphere_pts(k, 9, -.3); P = np.array([0, 0, 1.25])+v*.67*np.array([1, 1.05, 1.05]); d = np.cross(v, g_.normal(size=(len(v), 3))); d /= np.linalg.norm(d, axis=1)[:, None]; strands(P, v*.45+d*.8, .20+.28*g_.random(len(v)), m, .0026, 12, grav=.5, seed=5); v = sphere_pts(160, 12); P = np.array([0, -.50, 2.05])+v*np.array([.36, .25, .24]); d = np.cross(v, g_.normal(size=(len(v), 3))); strands(P, v*.6+d*.5, .10+.22*g_.random(len(v)), m, .0026, 12, grav=.3, seed=6)
        light('AREA', (1.8, 2.6, 3.2), (0, 0, 1.5), 420, '#ffdca8', .8)
    stage(ex, '#4b5560', loc=(-.5, -5.2, 1.8), target=(0, 0, 1.34), lens=58)



@pair3d('scatter-collision', 'Sprinkles on a donut', 'Random scatter: sprinkles cut through each other', 'Minimum distance and random turns: none collide', e=1.05)
def _(g):
    def ex():
        torus((0, 0, .46), .92, .42, mat('#c98a4a', .7, nodes=lambda q: dict(base=q.ramp(q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeTexCoord').outputs['Object']}).outputs[2], (.30, '#b8702f'), (.5, '#f0cf96'), (.7, '#b8702f')))), (0, 0, 0)); u = np.linspace(0, 2*pi, 181); K = 40; v = []
        for a in u[:-1]:
            e = .62+.16*math.sin(a*5)+.09*math.sin(a*9+1); 
            for j in range(K+1): b = -e+(pi+2*e)*j/K; rr = .92+(.455)*math.cos(b); v.append((rr*math.cos(a), rr*math.sin(a), .46+.455*math.sin(b)))
        o = mesh(v, [(i*(K+1)+j, ((i+1) % 180)*(K+1)+j, ((i+1) % 180)*(K+1)+j+1, i*(K+1)+j+1) for i in range(180) for j in range(K)], mat('#f0779a', .16, Coat_Weight=1.), smooth=True); r = np.random.default_rng(5); cs = [mat(c, .3, Coat_Weight=.4) for c in ('#ffffff', '#ffd23f', '#4fc3f7', '#7ed957', '#7c4dff')]; pts = []; tr = 0
        while len(pts) < 190 and tr < 60000:
            tr += 1; a = r.random()*6.283; b = r.uniform(.30, pi-.30)
            if not g: a = (r.integers(0, 11)+.5*r.normal()*.34)/11*6.283
            p = np.array([(.92+.475*math.cos(b))*math.cos(a), (.92+.475*math.cos(b))*math.sin(a), .46+.475*math.sin(b)])
            if g and pts and min(np.linalg.norm(p-q) for q, _, _ in pts) < .155: continue
            pts.append((p, a, b))
        for i, (p, a, b) in enumerate(pts): nn = np.array([math.cos(b)*math.cos(a), math.cos(b)*math.sin(a), math.sin(b)]); d = np.cross(nn, r.normal(size=3)) if g else np.array([0, .9, .35])+.15*r.normal(size=3); d /= np.linalg.norm(d); tube([tuple(p-d*.062), tuple(p), tuple(p+d*.062)], .021, cs[i % 5], res=8); [ball(tuple(p+d*.062*s), .021, cs[i % 5], 12) for s in (-1, 1)]
        cyl((0, 0, .0), 1.75, .06, mat('#f3efe6', .2, Coat_Weight=.6), 96, bevel=.02)
    stage(ex, '#8fc1c9', loc=(0, -3.9, 3.4), target=(0, 0, .36), lens=56)
@pair3d('instance-variation', 'A box of 48 chocolates', 'One copy 48 times: a stamped grid', 'Small random turns, sizes, and tones: handmade', e=1.05)
def _(g):
    def ex():
        r = random.Random(7); base = ['#3a1d10', '#5a2d16', '#8a4f28', '#f0e2c6']; box((0, 0, .06), (3.5, 2.7, .12), mat('#7c1f2e', .5), bevel=.02); [box(l, s, mat('#7c1f2e', .5), bevel=.02) for l, s in (((0, -1.33, .2), (3.5, .06, .4)), ((0, 1.33, .2), (3.5, .06, .4)), ((-1.73, 0, .2), (.06, 2.7, .4)), ((1.73, 0, .2), (.06, 2.7, .4)))]; ms = [mat(c, .22, Coat_Weight=.5) for c in base]; zz = mat('#f0e2c6', .3)
        for i in range(8):
            for j in range(6):
                x, y = -1.47+.42*i, -1.05+.42*j; k = r.choice((0, 0, 1, 1, 2, 3)) if g else 1; s = r.uniform(.86, 1.08) if g else 1.; a = r.uniform(-.5, .5) if g else 0.; e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); cup = lathe((0, 0, 0), [(.15, 0), (.185, .10)], mat('#d9b46a', .35, .9), 32); q = ball((0, 0, .09), .155, ms[k], 32, (1, 1, .85+(r.uniform(-.1, .15) if g else 0))); q.parent = e; cup.parent = e
                for z in range(4): t = -.09+.06*z; L_ = math.sqrt(max(0, .15**2-t*t)); f = tube([(-L_*.9, t, .09+.05), (0, t, .09+.136*math.sqrt(max(0, 1-(t/.155)**2))), (L_*.9, t, .09+.05)], .009, zz if k != 3 else ms[0], res=6); f.parent = e
                e.location = (x+(r.uniform(-.02, .02) if g else 0), y+(r.uniform(-.02, .02) if g else 0), .13); e.rotation_euler = (r.uniform(-.14, .14) if g else 0, r.uniform(-.14, .14) if g else 0, a); e.scale = (s,)*3
    stage(ex, '#cbb9a5', loc=(-.7, -3.6, 3.7), target=(0, -.05, .1), lens=48)

@pair3d('extrusion-depth', '3D letters for a solo album', 'Depth as long as the letter: it becomes a tunnel', 'Depth at 30% of the height: solid and readable', e=1.)
def _(g):
    def ex():
        d = .17 if g else .95; o = text('SOLO', (0, 0, .62), 1.15, mat('#f4c430', .42), ext=d, bev=.02, font='Inter-700'); m2 = mat('#d9372b', .35)
        o.rotation_euler = (pi/2, 0, .42); light('AREA', (3, -4, 2), (0, 0, .8), 120, '#fff', 2)
    stage(ex, '#2f8f83', loc=(0, -6.4, 2.5), target=(-.05, .1 if g else .2, .98 if g else 1.0), lens=82 if g else 70)
@pair3d('type-bevel', 'Gold numbers for an anniversary card', 'No bevel: the edges are dead and the gold is flat', 'Rounded bevel: every edge draws a bright line', e=1.)
def _(g):
    def ex(): text('50', (0, 0, .95), 1.75, metal('#e0a83a', .14), ext=.16 if g else .24, bev=.08 if g else 0., rot=(pi/2, 0, .22)); [softbox((x, -3.5, 2.5), (0, 0, 1), .4, 2.6, 130) for x in (-2.6, 2.8)]
    stage(ex, '#6b1f33', loc=(0, -5.4, 1.5), target=(0, 0, 1.52), lens=84)
@pair3d('balloon-inflation', 'The word WOW as foil balloons', 'Plain bevel: cast metal, not a balloon', 'Pillow shape with puckered seams: real foil', e=1.)
def _(g):
    def ex():
        from PIL import ImageFont, ImageDraw
        import kit
        k = 150; im = Image.new('L', (k*4, int(k*1.5)), 0); dr = ImageDraw.Draw(im); f = ImageFont.truetype(f'{kit.FONTS}/Bricolage-800.ttf', int(k*1.15)); dr.text((k*2, int(k*.75)), 'WOW', 255, f, anchor='mm', stroke_width=5); M_ = np.asarray(im) > 128; D_t = ndi.distance_transform_edt(M_); h, w = M_.shape; px = 3.5/w; n = 34; zs = np.linspace(-.40, .40, n); mx = D_t.max()
        if g: y, x = np.mgrid[0:h, 0:w]; iy, ix = ndi.distance_transform_edt(M_, return_indices=True, return_distances=False); ang = np.arctan2(iy-y, ix-x); puck = 1-.17*np.exp(-D_t/5.)*(.5+.5*np.sin((ix+iy*1.3)*.55)); H_ = .30*np.sqrt(np.clip(1-(1-np.clip(D_t/mx, 0, 1))**2.2, 0, 1))*puck
        else: r_ = np.minimum(D_t, 9)/9; H_ = .085*np.sqrt(np.clip(1-(1-r_)**2, 0, 1))
        H_ = ndi.gaussian_filter(H_, .8); pad = np.where(M_, 0, -ndi.distance_transform_edt(~M_)*px); F = np.abs(zs)[None, None, :]-(H_+np.maximum(pad, -.3))[..., None]; F = ndi.gaussian_filter(F, (.7, .7, .7)); from skimage import measure
        v, fc, _, _ = measure.marching_cubes(np.pad(F, 1, constant_values=.2), 0.); v -= 1; V = np.stack([(v[:, 1]-w/2)*px, v[:, 2]*(.8/(n-1))-.40, (h/2-v[:, 0])*px+1.05], 1); o = fastmesh(V, fc, metal('#ff5fa2', .10)); o = outward(o) or o; [setattr(p, 'use_smooth', True) for p in o.data.polygons]; [tube([(x, .0, .45), (x+.05, .05, .0), (x-.04, .1, -.3)], .008, mat('#fff', .5), res=6) for x in (-1.05, 0, 1.05)]; [softbox((x, -3.6, 3.2), (0, 0, 1), .7, 1.8, 130) for x in (-2.4, 2.6)]
    stage(ex, '#9fd0e8', loc=(-.5, -5.0, 1.6), target=(0, 0, .98), lens=63)

@pair3d('procedural-clutter', 'A wizard\'s bookshelf, filled by a script', 'Random points: things float and cut each other', 'Rules: stand, lean, stack, and stay on the shelf', e=1.05, spp=44)
def _(g):
    def ex():
        r = random.Random(11); W_ = wood('#3a2114', '#7a4b2a'); X0, X1 = -1.42, 1.42; rows = (.10, .86, 1.62); C_ = ['#7d2e2a', '#2f5147', '#3a4468', '#b08a3e', '#6a4a33', '#8d7a5c', '#53304a', '#c7b48c']
        [box((0, .1, z-.03), (3.0, .62, .06), W_, bevel=.008) for z in rows+(2.38,)]; [box((s*1.49, .1, 1.22), (.07, .62, 2.50), W_, bevel=.008) for s in (-1, 1)]; box((0, .43, 1.22), (3.0, .04, 2.5), wood('#24140c', '#4a2c1a'), bevel=0)
        paper = mat('#e6d9b8', .9); cork = mat('#a87b4a', .9); mt = {c: mat(c, .55) for c in C_}; gls = [mat(c, .05, Transmission_Weight=.85, IOR=1.45) for c in ('#3f8f6a', '#c98a2e', '#4a78b0')]
        def put(f, loc, rot=(0, 0, 0)):
            b4 = set(D_().objects); e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); f(); [setattr(o, 'parent', e) for o in D_().objects if o not in b4 and o is not e]; e.location = loc; e.rotation_euler = rot
        def book(t, h, d, c): box((0, 0, h/2), (t, d, h), mt[c], bevel=.006); box((0, .012, h/2+.006), (t*.72, d*.94, h), paper, bevel=0); [box((0, -d/2-.001, h*k), (t*1.01, .006, .014), mt['#b08a3e'], bevel=0) for k in (.2, .8)]
        def jar(s, k): lathe((0, 0, 0), [(1e-3, 0), (.95*s, 0), (s, .1*s), (s, 1.9*s), (.55*s, 2.4*s), (.55*s, 2.7*s), (1e-3, 2.7*s)], gls[k], 40); cyl((0, 0, 2.85*s), .50*s, .4*s, cork, 24); box((0, -s*1.0, 1.1*s), (1.0*s, .012, .7*s), paper, bevel=0)
        def skull(): ball((0, 0, .17), .15, mat('#e5dcc3', .6), 40, (.9, 1.1, .95)); box((0, -.07, .05), (.15, .14, .10), mat('#e5dcc3', .6), bevel=.025); [ball((s*.055, -.145, .16), .038, mat('#1a120c', .9), 20) for s in (-1, 1)]
        def candle(): cyl((0, 0, .015), .10, .03, metal('#b98a3e', .25), 40); cyl((0, 0, .15), .045, .24, mat('#f1e6cc', .5, Subsurface_Weight=.4, Subsurface_Scale=.05), 32); ball((0, 0, .31), .022, glow('#ffb04a', 30), 16, (1, 1, 1.9))
        I = []  # (row, x, y, z, rotation, maker)
        for k, z in enumerate(rows):
            x = X0+.03; n = 0
            while x < X1-.16:
                u = r.random()
                if u < .58:
                    for _ in range(r.randint(3, 6)):
                        t, h, d, c = r.uniform(.045, .10), r.uniform(.36, .58), r.uniform(.30, .38), r.choice(C_)
                        if x+t > X1-.16: break
                        I.append((x+t/2, -.16+d/2+r.uniform(0, .05), z, (0, 0, 0), lambda t=t, h=h, d=d, c=c: book(t, h, d, c))); x += t+.004
                    a = r.uniform(.16, .30); t, h, d, c = .06, .46, .34, r.choice(C_)
                    if x+h*math.sin(a)+t < X1: I.append((x+h*math.sin(a)+t/2*math.cos(a), .02, z+t/2*math.sin(a), (0, -a, 0), lambda t=t, h=h, d=d, c=c: book(t, h, d, c))); x += h*math.sin(a)+t+.05
                elif u < .76:
                    zz = z; b_ = .46
                    if x+b_ > X1: break
                    for _ in range(r.randint(2, 4)): t, c = r.uniform(.05, .09), r.choice(C_); q = r.uniform(-.12, .12); I.append((x+b_/2-.20, .02, zz+t/2, (0, pi/2, q), lambda t=t, c=c: book(t, .40, .30, c))); zz += t+.002
                    if r.random() < .6 and zz < z+.28: I.append((x+b_/2, .02, zz, (0, 0, r.uniform(-.5, .5)), skull))
                    x += b_+.05
                elif u < .93:
                    for _ in range(r.randint(1, 3)):
                        s = r.uniform(.07, .115)
                        if x+2*s > X1: break
                        I.append((x+s, r.uniform(-.06, .10), z, (0, 0, r.uniform(-.5, .5)), lambda s=s, k_=r.randrange(3): jar(s, k_))); x += 2*s+r.uniform(.01, .05)
                else: I.append((x+.11, -.08, z, (0, 0, 0), candle)); x += .26
        q = random.Random(3)
        for x, y, z, rot, f in I:
            if g: put(f, (x, y, z), rot)
            else: put(f, (q.uniform(X0+.15, X1-.15), q.uniform(-.1, .12), q.uniform(.14, 2.0)), (q.uniform(-.5, .5), q.uniform(-.9, .9), q.uniform(-.6, .6)))
        light('AREA', (-.6, -2.6, 2.9), (0, 0, 1.2), 90, '#ffcf96', 1.2)
    stage(ex, '#4b4036', key=170, rim=60, fill=40, loc=(-.35, -5.0, 1.5), target=(0, 0, 1.24), lens=62)
