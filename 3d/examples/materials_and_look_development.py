"""Materials and look development: shader choices on real objects."""
from props import *
TC = lambda g, o='Object': g('ShaderNodeTexCoord').outputs[o]
def ball_on(m, extra=None, **k): stage(lambda: (ball((0, 0, .98), .95, m, 128), extra and extra()), **k)
def principled(m): return m.node_tree.nodes.get('Principled BSDF')

@pair3d('index-of-refraction', 'A real diamond next to a fake one', 'IOR 1.1: almost air, no sparkle', 'IOR 2.42: diamond bends light into flashes', e=1.05, spp=90, bounces=14)
def _(g):
    def ex():
        def gem(loc, s, rot):
            k = 16; A = np.arange(k)*2*pi/k; v = [(0, 0, -.86)]; rings = ((.50, -.36, .5), (1., -.02, 0), (1., .04, 0), (.80, .20, .5), (.56, .32, 0)); 
            for r, z, o in rings: v += [(r*math.cos(a+o*2*pi/k)*s, r*math.sin(a+o*2*pi/k)*s, z*s) for a in A]
            v[0] = (0, 0, -.86*s); F = [(0, 1+(i+1) % k, 1+i) for i in range(k)]
            for j in range(len(rings)-1): a, b = 1+j*k, 1+(j+1)*k; F += [f for i in range(k) for f in ((a+i, a+(i+1) % k, b+i), (a+(i+1) % k, b+(i+1) % k, b+i))]
            F.append(tuple(1+(len(rings)-1)*k+i for i in range(k))); m = mat('#ffffff', 0., Transmission_Weight=1., IOR=2.42 if g else 1.1); principled(m).inputs['Transmission Dispersion Scale'].default_value = 1. if g else 0.; o = outward(mesh(v, F, m, loc)); o.rotation_euler = rot; return o
        gem((-.05, 0, .88), .98, (.42, .12, .2)); gem((1.35, -.4, .36), .40, (.95, .3, .5)); box((0, 0, -.02), (6, 4, .05), mat('#16181d', .25), bevel=0); [box((x, 1.1, 1.2), (.05, .05, 2.4), glow(c, 9), bevel=0) for x, c in ((-1.9, '#ff8a4a'), (-.9, '#ffffff'), (.6, '#6ab4ff'), (1.9, '#ffffff'))]; [light('POINT', (x, y, z), power=p, size=.03) for x, y, z, p in ((-1.5, -2, 3, 160), (1.6, -2.4, 2.6, 130), (.2, 1, 3.4, 160))]
    stage(ex, '#14171c', key=200, rim=160, fill=10, env=.15, loc=(0, -4.5, 2.0), target=(.2, 0, .74), lens=62)

@pair3d('subsurface-radius', 'A candle and a hand-sized wax pear', 'Radius near zero: wax looks like painted plaster', 'Radius 8 mm, red longest: light glows inside', e=1.05, spp=48)
def _(g):
    def ex():
        k = dict(Subsurface_Weight=1., Subsurface_Radius=(1., .42, .18), Subsurface_Scale=.20) if g else dict()
        w = mat('#e9a24c', .38, Coat_Weight=.25, **k); pr = [(1e-3, .0), (.30, .02), (.50, .18), (.56, .42), (.48, .70), (.30, .98), (.20, 1.16), (.10, 1.28), (1e-3, 1.30)]; z = np.linspace(0, 1, 40); q = np.array(pr); t = np.linspace(0, 1, len(pr)); R = ndi.gaussian_filter1d(np.interp(z, t, q[:, 0]), 1.4, mode='nearest'); Z = np.interp(z, t, q[:, 1]); R[0] = R[-1] = 1e-3; lathe((.55, 0, 0), list(zip(R, Z)), w, 64); tube([(.55, 0, 1.27), (.56, 0, 1.42), (.62, 0, 1.52)], .025, mat('#4a2f18', .7))
        c = mat('#e0503a', .4, **({**k, 'Subsurface_Scale': .25} if g else {})); lathe((-.62, -.1, 0), [(1e-3, 0), (.34, 0), (.34, 1.30), (.31, 1.36), (.24, 1.30), (1e-3, 1.24)], c, 64); cyl((-.62, -.1, 1.30), .012, .16, mat('#1a1410'), 12); f = lathe((-.62, -.1, 1.38), [(1e-4, 0), (.035, .05), (.042, .10), (.025, .20), (1e-4, .28)], glow('#ffb04a', 26)); f.visible_shadow = False; light('POINT', (-.62, -.1, 1.50), power=14, color='#ff9b45', size=.03); light('AREA', (1.9, 2.4, 1.2), (.55, 0, .6), 110, '#ffd9a0', .7)
    stage(ex, '#3a4250', key=70, rim=30, fill=6, env=.12, loc=(0, -4.8, 1.7), target=(0, 0, .80), lens=60)

@pair3d('glass-absorption-depth', 'A hand-blown green bottle', 'Color painted on the surface: even and thin', 'Color by depth: thick base dark, thin wall pale', e=1.05, spp=70, bounces=14)
def _(g):
    def ex():
        out = [(1e-3, 0), (.52, 0), (.60, .06), (.62, .3), (.58, .9), (.40, 1.25), (.20, 1.45), (.17, 1.95), (.23, 1.98), (.23, 2.06)]; inn = [(.17, 2.06), (.12, 1.95), (.14, 1.45), (.34, 1.2), (.53, .9), (.56, .55), (.50, .38), (.2, .44), (1e-3, .48)]; m = mat('#ffffff' if g else '#4fae7c', 0., Transmission_Weight=1., IOR=1.5)
        if g: t = m.node_tree; q = N(t); v = q('ShaderNodeVolumeAbsorption', {0: col('#06b85c'), 1: 3.4}); t.links.new(v.outputs[0], t.nodes['Material Output'].inputs['Volume'])
        lathe((0, 0, .02), out+inn, m, 96); lathe((1.15, -.3, .02), [(1e-3, 0), (.26, 0), (.30, .03), (.34, .62), (.325, .63), (.285, .09), (1e-3, .11)], m, 64)
    stage(ex, '#d8cfc0', loc=(0, -5.0, 1.7), target=(.2, 0, .98), lens=58, rim=420)

@pair3d('dispersion', 'A prism on a white table in a beam of sun', 'No dispersion: a plain white streak', 'Dispersion: the beam splits into a rainbow', e=1.)
def _(g):
    def ex():
        gl = mat('#ffffff', 0., Transmission_Weight=1., IOR=1.52); T = pi/3; v = [(.62*math.sin(a*2*T), y, .62*math.cos(a*2*T)) for y in (-.45, .45) for a in range(3)]; o = outward(mesh(v, [(0, 1, 2), (3, 4, 5), (0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5)], gl, (-.25, 0, .33))); mod(o, 'BEVEL', width=.012, segments=3)
        # the light path on the table, drawn as emission: white in, spread colors out
        W2, H2 = 900, 300; y, x = np.mgrid[0:H2, 0:W2]; u = x/W2; a = np.zeros((H2, W2, 3), np.float32); c = H2/2
        import colorsys
        if g:
            for i, l in enumerate(np.linspace(0, 1, 60)): r = np.clip([1.6-abs(l*4-0)*1.2+max(0, l*4-3.3)*.7, 1.5-abs(l*4-1.6)*.95, 1.5-abs(l*4-3.0)*1.0], 0, 1); off = (l-.5)*190*u; a += (np.exp(-((y-c-off)/(5+4*u))**2)[..., None]*np.array(r))*.16
        else: a += np.exp(-((y-c)/(13+5*u))**2)[..., None]*1.
        a *= (1-smooth(.75, 1., u))[..., None]*smooth(0, .03, u)[..., None]; t = image(np.clip(a, 0, 1).astype(np.float32)); m = mat('#f1eee8', .6, nodes=lambda q: dict()); q = N(m.node_tree); p = principled(m); tx = q('ShaderNodeTexImage', {0: TC(q, 'UV')}, image=t).outputs[0]; m.node_tree.links.new(tx, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.7
        pl = uvs(mesh([(.05, -.95, .004), (2.5, -.95, .004), (2.5, .95, .004), (.05, .95, .004)], [(0, 1, 2, 3)], m), [(0, 0), (1, 0), (1, 1), (0, 1)]); pl.rotation_euler = (0, 0, -.28); pl.location = (0, 0, -.0035); pl.visible_shadow = False; b = mesh([(-3.4, -.012, .005), (-.42, -.022, .005), (-.42, .022, .005), (-3.4, .012, .005)], [(0, 1, 2, 3)], glow('#ffffff', 2.4)); b.rotation_euler = (0, 0, .20); b.location = (0, -.02, 0)
    stage(ex, '#f1eee8', key=40, rim=30, fill=6, env=.16, loc=(.1, -3.9, 3.0), target=(.28, 0, .12), lens=50)

@pair3d('car-paint-flakes', 'The hood of a metallic blue car', 'One flat coat: it looks like toy plastic', 'Flakes under clear coat: depth and sparkle', e=1.)
def _(g):
    def ex():
        def n(q):
            if not g: return dict()
            v = q('ShaderNodeTexVoronoi', {'Vector': TC(q), 'Scale': 130.}); c = q('ShaderNodeVectorMath', {0: v.outputs['Color'], 1: (.5, .5, .5)}, operation='SUBTRACT'); s = q('ShaderNodeVectorMath', {0: c, 3: .55}, operation='SCALE'); nn = q('ShaderNodeVectorMath', {0: q('ShaderNodeVectorMath', {0: q('ShaderNodeNewGeometry').outputs['Normal'], 1: s}, operation='ADD')}, operation='NORMALIZE'); return dict(normal=nn, base=q.mix(q('ShaderNodeLayerWeight', {0: .35}).outputs['Facing'], '#2f74e8', '#0a1748'))
        m = mat('#1f4fb0', .30 if g else .35, .85 if g else 0., nodes=n, Coat_Weight=1. if g else 0., Coat_Roughness=.03)
        f = lambda X, Y: .75+.20*np.cos(X*.95)-.10*Y**2+.055*np.exp(-((np.abs(X)-.55+.1*Y)/.10)**2)-.05*np.exp(-((np.abs(X)-.72+.1*Y)/.14)**2); heightfield(f, -1.7, 1.7, -1.3, 1.5, 220, m); box((0, -1.36, .42), (3.3, .1, .66), mat('#0d0f13', .3), bevel=.02); ball((0, -1.18, .86), .085, metal('#e8eaee', .08), 32, (1, 1, .35))
    stage(ex, '#8a9097', key=420, rim=260, fill=30, loc=(.2, -3.7, 2.35), target=(0, -.15, .74), lens=50)

@pair3d('thread-weave', 'A linen armchair cushion, close up', 'A flat photo of cloth: no threads, no fuzz', 'Woven threads with height and a soft fuzzy rim', e=1.)
def _(g):
    def ex():
        def n(q):
            c = TC(q); s = q('ShaderNodeSeparateXYZ', {0: c}); a = q.math('SINE', q.math('MULTIPLY', s.outputs[0], 130.)); b = q.math('SINE', q.math('MULTIPLY', s.outputs[2], 130.)); ck = q.math('GREATER_THAN', q.math('MULTIPLY', q.math('SINE', q.math('MULTIPLY', s.outputs[0], 65.)), q.math('SINE', q.math('MULTIPLY', s.outputs[2], 65.))), 0.); h = q.mix(ck, q.math('ABSOLUTE', a).outputs[0], q.math('ABSOLUTE', b).outputs[0]); sl = nz(q, 9, 3); h2 = q.math('ADD', h, q.math('MULTIPLY', sl, .9)); return dict(base=q.mix(h, '#7d5a34', '#e0bd8a'), bump=h2)
        m = mat('#c9a878', .95, nodes=n, bs=.9, Sheen_Weight=.8, Sheen_Roughness=.35) if g else mat('#c9a878', .6, nodes=lambda q: dict(base=q.mix(nz(q, 30, 3), '#b8935f', '#dcc096')))
        nn = 90; f = lambda u, v, s: ((u*2-1)*1.15*(1-.07*(1-(2*v-1)**2)), s*.46*((1-abs(2*u-1)**2.6)*(1-abs(2*v-1)**2.6))**.55, (v*2-1)*.95*(1-.07*(1-(2*u-1)**2)))
        for s in (-1, 1): v = [f(i/nn, j/nn, s) for j in range(nn+1) for i in range(nn+1)]; F = [(j*(nn+1)+i, j*(nn+1)+i+1, (j+1)*(nn+1)+i+1, (j+1)*(nn+1)+i) for j in range(nn) for i in range(nn)]; o = mesh(v, F, m, (0, 0, 1.0), smooth=True); o.rotation_euler = (-.22, .12, .25)
        box((0, .55, .9), (3.4, .3, 2.0), cloth('#3f5d55', 40), bevel=.12); box((0, 0, -.05), (3.4, 1.8, .22), cloth('#3f5d55', 40), bevel=.08)
    stage(ex, '#8b877d', loc=(-.5, -3.6, 1.5), target=(0, 0, .98), lens=62)

@pair3d('brushed-metal', 'A brushed steel pan lid', 'Plain rough metal: a gray blob of light', 'Anisotropic brushing: light fans out in two rays', e=1.)
def _(g):
    def ex():
        def n(q):
            t = q('ShaderNodeTangent', direction_type='RADIAL', axis='Z').outputs[0]; s = q('ShaderNodeSeparateXYZ', {0: TC(q)}); r = q('ShaderNodeVectorMath', {0: q('ShaderNodeCombineXYZ', {0: s.outputs[0], 1: s.outputs[1]})}, operation='LENGTH').outputs['Value']; st = q('ShaderNodeTexNoise', {'Vector': q('ShaderNodeCombineXYZ', {0: q.math('MULTIPLY', r, 60.)}), 'Scale': 1., 'Detail': 8.}).outputs[0]; return dict(rough=q.math('MULTIPLY_ADD', st, .22, .20), Tangent=t)
        m = mat('#c3c7cc', .32, 1., nodes=n if g else None, Anisotropic=.9 if g else 0., **{'Anisotropic Rotation': .25} if g else {})
        if g: q = N(m.node_tree); t = q('ShaderNodeTangent', direction_type='RADIAL', axis='Z').outputs[0]; m.node_tree.links.new(t, principled(m).inputs['Tangent'])
        O = [lathe((0, 0, 0), [(1e-3, .30), (.2, .298), (.6, .25), (1.0, .14), (1.2, .03), (1.25, .0), (1.25, -.05)], m, 160), lathe((0, 0, .29), [(1e-3, 0), (.13, 0), (.09, .05), (.08, .14), (.20, .22), (.21, .28), (.17, .31), (1e-3, .32)], mat('#15171b', .35, Coat_Weight=.5), 48)]
        for o in O: o.rotation_euler = (.55, 0, 0); o.location = (0, o.location[1]-(.155 if o is O[1] else 0), .75+(o.location[2]*.85 if o is O[1] else 0))
        cyl((0, .35, .3), .9, .5, mat('#23262c', .4), rot=(.55, 0, 0))
    stage(ex, '#57605f', key=300, rim=240, fill=20, loc=(0, -4.6, 2.2), target=(0, 0, .82), lens=60)

@pair3d('noise-octaves', 'The same cratered moon, built from one noise', '1 octave: soft blobs, like a wet sponge', '9 octaves: large, medium, and tiny detail', e=1.1)
def _(g):
    def ex():
        d = 9. if g else 0.; o = ball((0, 0, 1.0), .92, mat('#9a958c', .95, nodes=lambda q: dict(base=q.ramp(q('ShaderNodeTexNoise', {'Vector': b3d._obj(q, 1.), 'Scale': 2.2, 'Detail': d, 'Roughness': .58}).outputs[0], (.35, '#5d5952'), (.68, '#cfc8ba')))), 256); v = np.array([q.co[:] for q in o.data.vertices]); n = v/np.linalg.norm(v, axis=1)[:, None]; r = np.random.default_rng(1); h = 0; a = 1.
        G = r.random((32, 32, 32))
        for k in range(8 if g else 1): h = h+a*(ndi.map_coordinates(G, ((n*.5+.5)*(3.2*2**k)+k*5.3).T % 32, order=2, mode='grid-wrap')-.5); a *= .52
        R = .92*(1+.13*h)
        if g:
            for i in range(46): c = r.normal(size=3); c /= np.linalg.norm(c); s = .05+.20*r.random()**2.5; q = np.arccos(np.clip(n @ c, -1, 1))/s; R = R-.25*s*np.clip(1-q*q, 0, 1)**.6*.35+.05*s*np.exp(-((q-1.08)/.16)**2)
        o.data.vertices.foreach_set('co', (n*R[:, None]).astype(np.float32).ravel()); o.data.update()
    stage(ex, '#07080b', key=420, rim=14, fill=0, env=.02, loc=(0, -5.2, 1.3), target=(0, 0, 1.0), lens=72)

@pair3d('domain-warping', 'A slab of polished marble', 'Straight noise bands: wood, or a bad print', 'Domain warping: veins fold and swirl', e=1.)
def _(g):
    def ex():
        def n(q):
            c = b3d._obj(q, 1.)
            if g: w = q('ShaderNodeTexNoise', {'Vector': c, 'Scale': 1.5, 'Detail': 6.}).outputs[1]; c = q('ShaderNodeVectorMath', {0: c, 1: q('ShaderNodeVectorMath', {0: w, 3: 1.5}, operation='SCALE')}, operation='ADD'); w2 = q('ShaderNodeTexNoise', {'Vector': c, 'Scale': 3.0, 'Detail': 8.}).outputs[1]; c = q('ShaderNodeVectorMath', {0: c, 1: q('ShaderNodeVectorMath', {0: w2, 3: .45}, operation='SCALE')}, operation='ADD')
            s = q('ShaderNodeSeparateXYZ', {0: c}); v = q.math('ABSOLUTE', q.math('SINE', q.math('MULTIPLY', q.math('ADD', s.outputs[0], q.math('MULTIPLY', s.outputs[2], .6)), 5.2))); cl = q.ramp(nz(q, 2.0, 5), (.3, '#e9e6df'), (.7, '#c9cac9')); return dict(base=q.mix(q.ramp(v, (.0, 1.), (.05, .55), (.35, 0.)), cl, '#3c4a4f'))
        m = mat('#eee', .08, nodes=n, Coat_Weight=.6); box((0, .1, 1.05), (2.9, .14, 1.9), m, bevel=.02); box((0, -.45, .04), (3.2, 1.3, .1), m, bevel=.02); lathe((.95, -.5, .09), [(1e-3, 0), (.14, 0), (.18, .05), (.2, .25), (.12, .42), (.09, .5), (.11, .55), (.08, .55), (1e-3, .5)], metal('#b98a4a', .2), 48); tube([(.95, -.5, .6), (.92, -.48, .95), (.75, -.5, 1.2)], .012, mat('#4a6b3a')); [ball((.95-.05*i, -.5+.03*(-1)**i, .9+.09*i), .07, mat('#d98a9a', .6), 16, (1, .6, 1)) for i in range(4)]
    stage(ex, '#b7a894', loc=(-.6, -4.8, 1.5), target=(0, 0, .92), lens=56)

@pair3d('roughness-breakup', 'A black lacquered piano lid', 'One roughness value: perfect and fake', 'Breakup: fingerprints, smears, and fine dust', e=1.05)
def _(g):
    def ex():
        k = 900; y, x = np.mgrid[0:k, 0:k].astype(np.float32); r = np.random.default_rng(6); R = np.full((k, k), .06, np.float32)
        if g:
            R += .10*np.clip(noise(k, k, 180, 1, 4)-.45, 0, 1)*2
            for i in range(15): cx, cy = r.uniform(.15, .85)*k, r.uniform(.12, .75)*k; a = r.uniform(-.6, .6); u = (x-cx)*math.cos(a)+(y-cy)*math.sin(a); v = -(x-cx)*math.sin(a)+(y-cy)*math.cos(a); e = np.hypot(u/15, v/21); rings = .5+.5*np.sin(np.hypot(u, v*.8+4)*1.5); R += .55*rings*smooth(1., .75, e)*r.uniform(.6, 1)
            for i in range(5): cx, cy = r.uniform(.2, .8)*k, r.uniform(.3, .8)*k; a = r.uniform(-.4, .4); u = (x-cx)*math.cos(a)+(y-cy)*math.sin(a); v = -(x-cx)*math.sin(a)+(y-cy)*math.cos(a); R += .30*np.exp(-(v/36)**2)*smooth(190, 90, np.abs(u))*(.5+.5*noise(k, k, 14, i, 2))
        a = np.repeat(np.clip(R, 0, 1)[..., None], 3, 2); im = image(a, True); m = mat('#050506', nodes=lambda q: dict(rough=q('ShaderNodeTexImage', {0: TC(q, 'UV')}, image=im).outputs[0]), IOR=1.6); uvs(mesh([(-2.4, -1.5, .5), (2.4, -1.5, .5), (2.4, 1.8, .5), (-2.4, 1.8, .5)], [(0, 1, 2, 3)], m), [(0, 0), (1.4, 0), (1.4, 1), (0, 1)]); candle((-.95, .7, .5), .5, True, 10); candle((-.55, .95, .5), .36, True, 8); lathe((1.15, .8, .5), [(1e-3, 0), (.22, 0), (.26, .1), (.2, .45), (.1, .6), (.14, .72), (.1, .72), (1e-3, .6)], mat('#9c2f3a', .15, Coat_Weight=1.), 48); [box((x, 1.7, z), (.50, .02, .42), glow('#cfe0ff', 1.6), bevel=0) for x in (-.05, .50) for z in (.86, 1.33)]; light('AREA', (0, 3.0, 1.7), (0, 0, .5), 260, '#cfe0ff', 1.4)
    stage(ex, '#4a3f38', key=40, rim=40, fill=5, env=.12, loc=(0, -2.9, 1.75), target=(0, .25, .55), lens=40)

@pair3d('albedo-range', 'A white mug and a lump of coal by a window', 'Albedo 1.0 and 0.0: the coal becomes a black hole', 'Albedo 0.8 and 0.04: both keep their form', e=1.0, bounces=10)
def _(g):
    def ex():
        w, b = ((.80, .79, .77, 1), (.04, .038, .036, 1)) if g else ((1., 1., 1., 1), (0., 0., 0., 1)); mw = mat(w, .5); mb = mat(b, .75); 
        if not g: principled(mb).inputs['Specular IOR Level'].default_value = 0.
        lathe((-.72, 0, 0), [(1e-3, 0), (.42, 0), (.46, .03), (.46, .92), (.43, .94), (.41, .92), (.41, .08), (1e-3, .06)], mw, 96); torus((-.22, 0, .48), .25, .055, mw, (pi/2, 0, 0))
        F, lo, d, P = None, None, None, None; r = np.random.default_rng(4); (x, y, z), d = space((-.75, -.7, -.05), (.75, .7, 1.2), 100); F = ell((x, y, z), (0, 0, .46), (.56, .46, .46))
        for i in range(24): v = r.normal(size=3); v /= np.linalg.norm(v); F = smax(F, x*v[0]+y*v[1]+(z-.46)*v[2]-r.uniform(.30, .44), .008)
        F = np.maximum(F, .20-z); skin(F, (-.75, -.7, -.05), d, mb, (.68, 0, -.20))
    stage(ex, '#8f8a80', key=980, rim=60, fill=8, loc=(0, -4.8, 1.7), target=(0, 0, .52), lens=66)

@pair3d('material-layering', 'An old army toolbox', 'One green paint over everything', 'Layers: steel, primer, paint, rust, dust', e=1.)
def _(g):
    def ex():
        def n(q):
            if not g: return dict(base='#5b6b3f', rough=.5)
            c = b3d._obj(q, 1.); geo = q('ShaderNodeNewGeometry'); bev = q('ShaderNodeBevel', {0: .075}, samples=8); dt = q('ShaderNodeVectorMath', {0: bev.outputs[0], 1: geo.outputs['Normal']}, operation='DOT_PRODUCT').outputs['Value']; edge = q.math('SUBTRACT', 1., dt); n1 = nz(q, 7, 9, .7, c); chip = q.math('ADD', q.math('MULTIPLY', edge, 9.), q.math('MULTIPLY', q.math('SUBTRACT', n1, .5), 1.9)); k1 = q.ramp(chip, (.27, 0.), (.29, 1.)); k0 = q.ramp(chip, (.17, 0.), (.19, 1.)); rust = q.ramp(nz(q, 16, 8, .7, c), (.35, '#5a2410'), (.65, '#b5591f')); stl = '#a9adb0'; r2 = q.ramp(nz(q, 4, 6, .6, c), (.48, 1.), (.54, 0.)); met = q.mix(r2, stl, rust); paint = q.ramp(nz(q, 3, 5, .6, c), (.3, '#4b5a33'), (.7, '#6b7c4b')); b = q.mix(k1, q.mix(k0, paint, '#a8552f'), met); up = q('ShaderNodeSeparateXYZ', {0: geo.outputs['Normal']}).outputs[2]; dust = q.math('MULTIPLY', q.ramp(up, (.6, 0.), (.95, 1.)), q.ramp(nz(q, 5, 6, .6, c), (.35, 0.), (.7, .75))); return dict(base=q.mix(dust, b, '#b8a888'), rough=q.math('ADD', .48, q.math('MULTIPLY', dust, .4)), bump=q.math('SUBTRACT', 1., k0))
        m = mat('#5b6b3f', .5, nodes=n, bs=.35); st = metal('#8f9498', .35); box((0, 0, .42), (1.9, .9, .78), m, bevel=.035); box((0, 0, .93), (1.96, .96, .26), m, bevel=.045); tube([(-.42, 0, 1.05), (-.40, 0, 1.28), (.40, 0, 1.28), (.42, 0, 1.05)], .035, m); [box((x, -.48, .80), (.2, .06, .30), st, bevel=.015) for x in (-.55, .55)]; text('U.S. 1943', (0, -.455, .36), .24, mat('#e8e2c8', .7), ext=.002)
    stage(ex, '#8c8778', loc=(-1.5, -4.2, 1.9), target=(0, 0, .62), lens=62)

@pair3d('normal-vs-displacement', 'A cobbled stone ball', 'Bump only: the outline stays a perfect circle', 'Displacement: stones break the outline and shade', e=1.05)
def _(g):
    def ex():
        o = ball((0, 0, 1.0), .88, None, 600); v = np.array([q.co[:] for q in o.data.vertices]); n = v/np.linalg.norm(v, axis=1)[:, None]; k = 300; i = np.arange(k)+.5; ph = np.arccos(1-2*i/k); th = pi*(1+5**.5)*i; r = np.random.default_rng(2); P = np.stack([np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)], 1)+r.normal(size=(k, 3))*.035; P /= np.linalg.norm(P, axis=1)[:, None]
        from scipy.spatial import cKDTree
        d_, j = cKDTree(P).query(n, k=2); e = np.clip((d_[:, 1]-d_[:, 0])/.085, 0, 1); h = (1-(1-e)**2.6)*(.75+.25*r.random(k)[j[:, 0]]); c = h
        a = o.data.attributes.new('h', 'FLOAT', 'POINT'); a.data.foreach_set('value', h.astype(np.float32)); b = o.data.attributes.new('id', 'FLOAT', 'POINT'); b.data.foreach_set('value', r.random(k)[j[:, 0]].astype(np.float32))
        def nn(q): hh = q('ShaderNodeAttribute', attribute_name='h').outputs['Fac']; cc = q.ramp(q('ShaderNodeAttribute', attribute_name='id').outputs['Fac'], (0., '#6e6a62'), (1., '#b3aa98')); return dict(base=q.mix(q.ramp(hh, (.15, 0.), (.45, 1.)), '#3a342c', cc), **({} if g else dict(bump=q.math('MULTIPLY', hh, 2.4))))
        o.data.materials.append(mat('#888', .85, nodes=nn, bs=1.))
        if g: o.data.vertices.foreach_set('co', (n*(.84+.085*h)[:, None]).astype(np.float32).ravel()); o.data.update()
    stage(ex, '#7d8f86', key=420, fill=10, loc=(0, -4.9, 1.5), target=(0, 0, .96), lens=66)

def scratch(q, rot, sc=26., th=.006):
    """Hairline scratches in one direction: a thin slice through a stretched noise."""
    v = q('ShaderNodeMapping', {0: TC_(q), 2: rot, 3: (1.3, sc, sc)}); n = nz(q, 1.6, 2, .5, v); d = q.math('ABSOLUTE', q.math('SUBTRACT', n, .5)); return q.ramp(d, (0., 1.), (th, 0.))
def TC_(q): return q('ShaderNodeTexCoord').outputs['Object']

@pair3d('surface-imperfections', 'A brass diving helmet in a harbor museum', 'Factory perfect: a shiny toy, just computed', 'Dents, scratches, haze, and tarnish: a real one', e=1., spp=48)
def _(g):
    def brass(q):
        big = nz(q, 2.6, 4, .55); dent = q.ramp(nz(q, 3.4, 1, .4), (.56, 0.), (.74, 1.)); sc = q.math('MAXIMUM', q.math('MAXIMUM', scratch(q, (.3, .5, .2)), scratch(q, (1.1, -.4, 1.3), 30)), scratch(q, (-.6, .9, 2.2), 22)); hz_ = nz(q, 9, 6, .65); spot = q.ramp(nz(q, 7, 7, .7), (.56, 0.), (.68, 1.))
        base = q.mix(q.math('MULTIPLY', spot, .75), q.mix(big, '#a86c26', '#d3a04c'), '#4a3317'); return dict(base=base, rough=q.math('ADD', q.math('ADD', q.math('MULTIPLY', hz_, .36), .02), q.math('ADD', q.math('MULTIPLY', spot, .25), q.math('MULTIPLY', sc, .2))), bump=q.math('ADD', q.math('MULTIPLY', dent, -1.0), q.math('MULTIPLY', sc, -.045)))
    def ex():
        m = mat(metal=1., nodes=brass, bs=.55) if g else mat('#c99640', .10, metal=1.); gl = mat('#0c1a1f', .04, Coat_Weight=1.)
        ball((0, 0, 1.18), .74, m, 128, (1, 1, 1.04)); lathe((0, 0, 0), [(1e-3, 0), (.98, 0), (1.02, .05), (.98, .12), (.80, .30), (.66, .42), (.64, .52), (.70, .55), (.70, .62), (.60, .66), (1e-3, .66)], m, 128)
        [ball((.90*math.cos(a), .90*math.sin(a), .215), .045, m, 20) for a in np.linspace(0, 2*pi, 20, endpoint=False)]
        def port(az, el, r):
            n = np.array((math.cos(el)*math.sin(az), -math.cos(el)*math.cos(az), math.sin(el))); c = np.array((0, 0, 1.2)); rt = (pi/2-el, 0, az); P = tuple(c+n*.72); torus(P, r, .055, m, rt, 96); cyl(tuple(c+n*.745), r, .05, gl, 64, rot=rt); u = np.array((math.cos(az), math.sin(az), 0)); v = np.cross(n, u)
            [ball(tuple(c+n*.765+r*(u*math.cos(a)+v*math.sin(a))), .024, m, 16) for a in np.linspace(0, 2*pi, 8, endpoint=False)]
            return c, n, u, v
        port(0, 0, .30); port(1.25, 0, .22); port(-1.25, 0, .22); c, n, u, v = port(0, .98, .19)
        tube([(.55, .3, 1.62), (.72, .36, 1.84), (.95, .40, 1.86)], .07, m); cyl((.97, .40, 1.86), .10, .08, m, 32, rot=(0, pi/2, 0))
    stage(ex, '#3b5560', key=300, rim=240, loc=(-1.3, -4.9, 1.9), target=(0, 0, .96), lens=56)

@pair3d('weathering', 'A shipping container after ten years at sea', 'Random rust: brown spots without a cause', 'Rust runs down, sun fades the top, mud climbs', e=1., spp=40)
def _(g):
    def paint(c, pale):
        def f(q):
            s = q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeNewGeometry').outputs[0]}); X, Y, Z = s.outputs; fine = nz(q, 9, 8, .7); rust = q.mix(nz(q, 14, 6, .7), '#3d1a0b', '#8a4218')
            if not g: r = q.ramp(nz(q, 4.2, 6, .62), (.55, 0.), (.60, 1.)); return dict(base=q.mix(r, c, rust), rough=q.math('ADD', .42, q.math('MULTIPLY', r, .45)), bump=q.math('MULTIPLY', r, .3))
            u = q('ShaderNodeCombineXYZ', {0: q.math('ADD', X, q.math('MULTIPLY', Y, .8))}); thin = nz(q, 8.5, 4, .6, u); ln = nz(q, 2.3, 2, .5, u); top = q.math('SUBTRACT', 1.34, Z)
            reach = q.math('MULTIPLY', q.ramp(ln, (.34, .30), (.60, 1.)), 1.15); st = q.math('MULTIPLY', q.ramp(thin, (.50, 0.), (.55, 1.)), q.ramp(q.math('SUBTRACT', reach, top), (0., 0.), (.30, 1.))); edge = q.ramp(q.math('ADD', top, q.math('MULTIPLY', fine, .28)), (.16, 1.), (.24, 0.)); low = q.ramp(q.math('ADD', Z, q.math('MULTIPLY', fine, .42)), (.38, 1.), (.56, 0.))
            r = q.math('MINIMUM', 1., q.math('ADD', q.math('MULTIPLY', st, .96), q.math('MULTIPLY', edge, .9))); fade = q.math('MULTIPLY', q.ramp(Z, (.45, 0.), (1., 1.)), .42)
            base = q.mix(q.math('MULTIPLY', low, .85), q.mix(r, q.mix(fade, c, pale), rust), '#5b4c3a'); return dict(base=base, rough=q.math('ADD', .42, q.math('MULTIPLY', q.math('MAXIMUM', r, low), .45)), bump=q.math('MULTIPLY', r, .3))
        return mat(nodes=f, bs=.3)
    def ex():
        m = paint('#b3261c', '#d08a76'); w = paint('#f3eee2', '#d9d2c4'); L, D__, z0, z1 = 1.45, .62, .14, 1.30
        def wall(a, b, n):
            a, b = np.array(a), np.array(b); t = (b-a)/np.linalg.norm(b-a); o = np.array((t[1], -t[0])); V = []; u = []
            for i in range(n): u += [(i+.0)/n, (i+.30)/n, (i+.50)/n, (i+.80)/n]
            for k, q in enumerate(u+[1.]): d = -.045 if (k % 4) in (2, 3) and q < 1 else 0.; p = a+(b-a)*q+o*d; V += [(p[0], p[1], z0), (p[0], p[1], z1)]
            mesh(V, [(2*i, 2*i+2, 2*i+3, 2*i+1) for i in range(len(V)//2-1)], m)
        wall((-L, -D__), (L, -D__), 15); wall((-L, D__), (-L, -D__), 6); box((0, 0, 1.30), (2*L, 2*D__, .03), m, bevel=0)
        for y in (-D__, D__): box((0, y, z1+.02), (2*L+.06, .10, .12), m, bevel=.01); box((0, y, z0-.03), (2*L+.06, .10, .14), m, bevel=.01)
        for x in (-L, L):
            box((x, 0, z1+.02), (.10, 2*D__, .12), m, bevel=.01); box((x, 0, z0-.03), (.10, 2*D__, .14), m, bevel=.01)
            for y in (-D__, D__): box((x, y, .72), (.13, .13, 1.2), m, bevel=.012); [box((x, y, z), (.17, .17, .13), m, bevel=.015) for z in (.10, 1.34)]
        text('NORDHAV', (.05, -D__-.012, .62), .44, w, ext=.004); text('NHV 204 817', (1.28, -D__-.012, 1.10), .11, w, ext=.004, align='RIGHT')
        box((0, .2, -.006), (9, 7, .05), stone('#5a5d5e', '#85888a', 1.2, .9, .2), bevel=0)
    b3d.reset(); world('#a9bccb', .75); ex(); box((0, 9, 3.), (60, .1, 7.), mat('#7f97a8', .9), bevel=0); light('SUN', (-4, -5, 6), (0, 0, 0), 3.4, '#ffe9cb', .03); box((0, 0, -.06), (60, 60, .05), stone('#5a5d5e', '#85888a', 1.2, .9, .2), bevel=0); camera((-2.5, -4.6, 1.75), (0, 0, .66), 50)
