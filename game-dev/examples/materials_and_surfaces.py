from kit import *
from scenes import *
import shadows_and_occlusion as SO
from shadows_and_occlusion import cobbles, relief
def pair(slug, scene, bad, good, b, a, e=1., **k):
    """Material ball pair: b and a build the bad and good material."""
    kw = k.pop('kw', {}); spp = k.pop('spp', 32)
    @still(slug, scene, bad, good)
    def _(g): return view(shot(f'ball-{slug}-{int(g)}', (lambda: studio(a, **kw)) if g else (lambda: studio(b, **kw)), spp=spp, **k)['rgb'], e, .05)
rust = lambda g, lo, hi: g.ramp(g.math('ADD', nz(g, 1.6, 10, .7), g.math('MULTIPLY', nz(g, 9, 6), .2)), (.56, lo), (.62, hi))
pair('metallic-roughness', 'A rusty steel ball', 'Metallic 0.5 everywhere: looks like gray plastic', 'Mask: steel is metal 1.0, rust is metal 0.0',
  lambda: mat(nodes=lambda g: dict(base=rust(g, '#a9adb2', '#7a3a1c'), metal=.5, rough=.5)), lambda: mat(nodes=lambda g: dict(base=rust(g, '#c4c8cc', '#7a3a1c'), metal=rust(g, 1., 0.), rough=rust(g, .22, .9), bump=rust(g, 0., 1.)), bs=.4))
def skin(relief_):
    def f(g): c = _o(g, 2.6); v = g('ShaderNodeTexVoronoi', {'Vector': c, 'Scale': 3.}, feature='DISTANCE_TO_EDGE').outputs[0]; h = g.ramp(v, (.02, 0.), (.2, 1.)); return dict(base=g.ramp(h, (0., '#173028'), (.7, '#4f8a5a')), bump=h if relief_ else None)
    return mat(nodes=f, rough=.32, bs=1.)
_o = b3d._obj
pair('normal-map', 'A dragon-scale ball', 'Color only: scales look printed on', 'Normal map: each scale catches the light', lambda: skin(False), lambda: skin(True))
def leather(fine): return mat(nodes=lambda g: dict(base=g.ramp(nz(g, 3, 6), (.3, '#4a2412'), (.7, '#7d4424')), rough=.42, bump=g.math('ADD', g.math('MULTIPLY', nz(g, 2.2, 3), 1.2), g.math('MULTIPLY', g('ShaderNodeTexVoronoi', {'Vector': _o(g), 'Scale': 34.}, feature='DISTANCE_TO_EDGE').outputs[0], 1.1 if fine else 0.))), bs=.9)
pair('detail-normal-map', 'A close view of worn leather', 'Large folds only: smooth like rubber up close', 'Detail normal: fine grain added on top', lambda: leather(False), lambda: leather(True), kw=dict(cam_kw=dict(loc=(-.5, -2.9, 1.7), target=(-.1, 0, 1.2), lens=70)))
pair('roughness-map', 'A polished steel ball that people have touched', 'One roughness value: flawless and fake', 'Roughness map: smudges and wear in the shine', lambda: mat('#b9bdc4', .16, 1.), lambda: mat('#b9bdc4', metal=1., nodes=lambda g: dict(rough=g.math('ADD', g.ramp(nz(g, 2.4, 9, .62, dist=1.2), (.42, .1), (.62, .42)), g.math('MULTIPLY', g.ramp(nz(g, 1.1, 3), (.45, 0.), (.6, 1.)), .12)))))
pair('dielectric-specular', 'A red plastic ball', 'Red highlight: plastic turns into painted metal', 'White highlight: plastic reflects light untinted', lambda: mat('#c01a1a', .22, .85), lambda: mat('#c01a1a', .22, 0.))
@still('displacement', 'A stone ball with deep cracks', 'Normal map: shading changes, outline stays round', 'Displacement: the outline itself is broken')
def _(g):
    def b(real):
        def H_(P): return 0
        def ex():
            m = mat(nodes=lambda n: dict(base=n.ramp(nz(n, 3, 9), (.3, '#57504a'), (.7, '#9a9084')), bump=None if real else n.ramp(n('ShaderNodeTexVoronoi', {'Vector': _o(n), 'Scale': 3.4}, feature='DISTANCE_TO_EDGE').outputs[0], (.0, 0.), (.16, 1.))), rough=.9, bs=1.); o = ball((0, 0, 1.12), .8, m, 420 if real else 128)
            if real:
                from scipy.spatial import cKDTree
                n = len(o.data.vertices); v = np.empty(n*3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); u = v/np.linalg.norm(v, axis=1, keepdims=True); S_ = np.random.default_rng(3).normal(0, 1, (70, 3)); S_ /= np.linalg.norm(S_, axis=1, keepdims=True); d, _i = cKDTree(S_).query(u, k=2); h = smooth(.0, .16, d[:, 1]-d[:, 0]); h = h*(.75+.25*np.sin(_i[:, 0]*2.4)); fine = np.sin(u[:, 0]*31+3*np.sin(u[:, 1]*17))*np.sin(u[:, 2]*27+2*np.sin(u[:, 0]*23)); o.data.vertices.foreach_set('co', (u*(.70+.14*h+.006*fine)[:, None]).astype(np.float32).ravel())
        studio(lambda: stone('#57504a', '#9a9084'), extra=ex, shape='none')
    return view((shot('disp1', lambda: b(True)) if g else shot('disp0', lambda: b(False)))['rgb'], 1., .05)
pair('clear-coat', 'A ball in metallic car paint', 'No coat: a dull satin finish', 'Clear coat: sharp gloss over soft metal flakes', lambda: mat('#0f4f8a', .42, .8), lambda: mat('#0f4f8a', .42, .8, Coat_Weight=1., Coat_Roughness=.02))
pair('anisotropy', 'A lathe-turned steel ball', 'Isotropic: round highlights, like cast metal', 'Anisotropic: highlights stretch across the grooves', lambda: mat('#c8ccd0', .3, 1.), lambda: mat('#c8ccd0', .3, 1., Anisotropic=.92, nodes=lambda g: dict(bump=g('ShaderNodeTexNoise', {'Vector': _o(g, (.4, .4, 60.)), 'Scale': 4.}).outputs[0]), bs=.05))
pair('sheen', 'A ball covered in dark velvet', 'No sheen: velvet looks like matte paint', 'Sheen: tiny fibers glow along the edges', lambda: mat('#3a0d2c', .95), lambda: mat('#3a0d2c', .95, Sheen_Weight=1., Sheen_Roughness=.35, Sheen_Tint='#ff9fc8'))
pair('thin-film-iridescence', 'A beetle-shell ball', 'One flat green: the shell looks painted', 'Thin film: color shifts with the viewing angle', lambda: mat('#1c4a34', .18, .9), lambda: mat('#2a2f34', .16, .95, Thin_Film_Thickness=430., Thin_Film_IOR=1.6))
pair('subsurface-scattering', 'A jade ball with a lamp behind it', 'Opaque: jade looks like painted stone', 'Subsurface: light glows through the thin rim', lambda: mat('#4fae7c', .25), lambda: mat('#4fae7c', .25, Subsurface_Weight=1., Subsurface_Scale=.22, Subsurface_Radius=(.5, 1., .6)), kw=dict(key=45, rim=420, fill=6, env=.08), e=.8)
def vol(real):
    m = glass('#ffffff' if real else '#bfe3c4', 0., 1.5)
    if real: t = m.node_tree; g = N(t); a = g('ShaderNodeVolumeAbsorption', {0: col('#3fae62'), 1: 2.6}); t.links.new(a.outputs[0], t.nodes['Material Output'].inputs['Volume'])
    return m
@still('absorption', 'Green glass blocks from thin to thick', 'Surface tint: every thickness has one color', "Absorption: thicker glass is deeper and darker")
def _(g):
    def b(r): reset('#e6ecf5', .9); box((0, .6, -.05), (5, 4, .1), mat('#d9d4ca', .6), bevel=0); box((0, 2.2, 1), (5, .1, 3), mat('#e9e4da', .8), bevel=0); m = vol(r); [box((x, 0, h/2+.003), (.5, w, h), m, bevel=.03) for x, w, h in ((-1.2, .08, 1.0), (-.4, .3, 1.0), (.4, .75, 1.0), (1.2, 1.5, 1.0))]; light('AREA', (-2, 1.8, 3.2), (0, 0, .3), 160, '#fff4e2', 1.2); cam((0, -4.3, 1.7), (0, 0, .5), 50)
    return view((shot('abs1', lambda: b(True), bounces=16, spp=48) if g else shot('abs0', lambda: b(False), bounces=16, spp=48))['rgb'], .75)
def rough_gold(dist):
    m = mat('#e8b84a', 1., 1.); [setattr(n, 'distribution', dist) for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED']; return m
pair('energy-compensation', 'A very rough gold ball', 'Single bounce: rough gold loses light, goes dull', 'Energy compensation: rough gold stays bright', lambda: rough_gold('GGX'), lambda: rough_gold('MULTI_GGX'), 1.2)
@still('ggx', 'A black billiard ball under one lamp', 'Blinn-Phong: a round dot with a hard edge', 'GGX: a bright core with a long, soft glow')
def _(g):
    x, y = grid(); u, v = (x-W/2)/205, (H/2-y)/205; r2 = u*u+v*v; n = np.stack([u, v, np.sqrt(np.maximum(1-r2, 0))], -1); L = np.array([-.5, .55, .68]); L /= np.linalg.norm(L); h = L+np.array([0, 0, 1]); h /= np.linalg.norm(h); nh = np.clip(n @ h, 0, 1); a = .16
    D = a*a/(np.pi*(nh*nh*(a*a-1)+1)**2) if g else (2/a**2)/(2*np.pi)*nh**(2/a**2-2)*1.; fr = .04+.96*(1-n[..., 2])**5; s = D*.16+fr*(.25+.5*smooth(-.2, .9, n[..., 1])); num = svg('<circle cx="262" cy="196" r="46" fill="#f3efe6"/><text x="262" y="219" font-family="Bricolage" font-weight="800" font-size="62" text-anchor="middle" fill="#111">8</text>'); b = np.full((H, W, 3), .012)+np.clip(n @ L, 0, 1)[..., None]*.012; b = mix(b, lin(num[..., :3])*np.clip(n @ L, .05, 1)[..., None], num[..., 3:]); fl = np.array([.02, .16, .09])*(1.3-.9*np.clip(np.hypot(u+.3, v+.2)/2.2, 0, 1))[..., None]*(.85+.3*noise(H, W, 3, 1)[..., None])*np.clip(np.hypot((u-.35), (v+.35))/1.25, .25, 1)[..., None]**2
    return view(np.where((r2 < 1)[..., None], b+s[..., None]*np.array([1, .95, .86]), fl), 1.1, .04)

def ground(img, pitch=.62, height=230):
    """Lays a top-down picture on the floor and looks at it at an angle."""
    x, y = grid(); f = 620; a = pitch; Y = (y-H/2)/f; X = (x-W/2)/f; dz = -(np.sin(a)+Y*np.cos(a)); dy = np.cos(a)-Y*np.sin(a); t = height/np.maximum(-dz, 1e-3); return X*t, dy*t
@still('parallax-occlusion-mapping', 'A cobbled street seen at a low angle', 'Flat texture: the stones look printed', 'Parallax occlusion: near stones hide the gaps')
def _(g):
    f = f'{CACHE}/pom{g}.npy'
    if os.path.exists(f): return np.load(f)
    a, c = cobbles(1400, 1400, 74, 4); u, v = ground(None, .52, 190); D = 34.; n = 0; U, V = u+700, v+60; x, y = grid(); Y = (y-H/2)/620; dz = -(np.sin(.52)+Y*np.cos(.52)); dy = np.cos(.52)-Y*np.sin(.52); dx = (x-W/2)/620; h = np.zeros_like(U)
    if g:
        lay = np.zeros_like(U); done = np.zeros(U.shape, bool); U0, V0 = U.copy(), V.copy()
        for k in range(48): z = 1-k/48; uu = U0+dx/-dz*D*(1-z)*1.; vv = V0+dy/-dz*D*(1-z); q = ndi.map_coordinates(a, [vv, uu], order=1, mode='grid-wrap'); m = ~done & (q >= z); U = np.where(m, uu, U); V = np.where(m, vv, V); done |= m
        U = np.where(done, U, U0+dx/-dz*D); V = np.where(done, V, V0+dy/-dz*D)
    lit = relief(a, c, (-.75, .25, .5), D*.9, g); o = srgb(sample(lit, U % 1399, V % 1399, mode='grid-wrap'))*np.clip(1.15-V/2600, .5, 1)[..., None]; np.save(f, o); return o
@still('height-blend', 'Sand drifting over cobblestones', 'Plain blend: sand fades in like a ghost', 'Height blend: sand fills the gaps first')
def _(g):
    a, c = cobbles(H, W); x, y = grid(); m = np.clip((x/W-.12)*1.25+.25*(noise(H, W, 90, 3, 3)-.5), 0, 1); sh = .12*noise(H, W, 34, 8, 2)+.05*np.sin((x+y*.5+16*noise(H, W, 60, 2))/7); sc = np.array([.62, .47, .28])*(.85+.3*noise(H, W, 3, 6)[..., None]); s = m*1.3-.15+sh
    if g: t = smooth(-.05, .05, s-a); hh = np.where(s > a, s, a)
    else: t = m; hh = mix(a, .5+sh, m)
    return srgb(relief(hh, mix(c, sc, t[..., None]), (-.7, -.4, .55), 26, g)*1.05)
@still('triplanar-mapping', 'A tall sea rock with a banded stone texture', 'Mapped from above: stretched streaks on the sides', 'Triplanar: three projections, no stretching')
def _(g):
    def b(tri):
        reset(); sky(32, 60, .16, False); light('SUN', Vector(sun_dir(38, -50))*30, (0, 0, 0), 4, '#ffe9cc', .5); a, c = cobbles(700, 700, 60, 9); im = b3d.D.images.new('c', 700, 700); im.colorspace_settings.name = 'Non-Color'; px = np.ones((700, 700, 4), np.float32); px[..., :3] = np.clip(np.where(a[..., None] < .16, .035, c*2.*(.35+.9*a[..., None])), 0, 1); im.pixels.foreach_set(px.ravel()); im.update()
        def f(n): t = n('ShaderNodeTexImage', {0: _o(n, .55)}, projection='BOX' if tri else 'FLAT', projection_blend=.3 if tri else 0.); t.image = im; return dict(base=t.outputs[0])
        m = mat(nodes=f, rough=.9); r = np.random.default_rng(2); o = lathe((0, 0, 0), [(1.5*(1-.55*z/3.4)*(1+.10*math.sin(z*5)), z) for z in np.linspace(0, 3.2, 90)]+[(.4, 3.36), (1e-3, 3.4)], m, 140); n = len(o.data.vertices); v = np.empty(n*3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); an = np.arctan2(v[:, 1], v[:, 0]); k = 1+.16*np.sin(an*3+v[:, 2])+.08*np.sin(an*7-v[:, 2]*2)+.04*np.sin(an*13+v[:, 2]*7); v[:, :2] *= k[:, None]; o.data.vertices.foreach_set('co', v.ravel()); box((0, 0, .12), (80, 80, .02), mat('#12343c', .05, IOR=1.33, nodes=lambda g: dict(bump=nz(g, 3., 4))), bevel=0); cam((0, -7.2, 2.1), (0, 0, 1.6), 42)
    return view((shot('tri1c', lambda: b(True)) if g else shot('tri0c', lambda: b(False)))['rgb'], 1.)

TIL = lambda: (lambda a, c: (a, c))(*cobbles(300, 300, 50, 4))
def leafy(n, seed=1, tile=True):
    """A square of forest floor that wraps at its edges, with one easy-to-spot patch."""
    r = np.random.default_rng(seed); base = mix(np.array([.16, .11, .06]), np.array([.24, .22, .09]), noise(n, n, 30, 3, 4, True)[..., None])*(.7+.6*noise(n, n, 5, 4, 2, True)[..., None]); x, y = grid(n, n)
    for i in range(110):
        c = r.uniform(0, n, 2); a = r.uniform(0, 6.3); L_ = r.uniform(9, 17); dx = (x-c[0]+n/2) % n-n/2; dy = (y-c[1]+n/2) % n-n/2; u = dx*np.cos(a)+dy*np.sin(a); v = -dx*np.sin(a)+dy*np.cos(a); m = smooth(.12, 0, (u/L_)**2+(v/(L_*.42*(1-np.clip(u/L_, -1, 1)*.4)))**2-.9); base = mix(base, np.array([[.42, .17, .04], [.50, .30, .06], [.30, .12, .04], [.20, .22, .06]])[r.integers(0, 4)]*(.7+.5*(v > 0))[..., None]*r.uniform(.7, 1.2), m[..., None])
    dx, dy = x-n*.63, y-n*.36; d = np.hypot(dx, dy); base = mix(base, np.array([.75, .10, .06]), smooth(23, 21, d)[..., None])
    for a, b_, s in ((-8, -6, 4), (7, -8, 3), (3, 7, 5), (-9, 7, 3), (12, 4, 2.5)): base = mix(base, np.array([.9, .85, .75]), smooth(s+1, s, np.hypot(dx-a, dy-b_))[..., None])
    return base
@still('tileable-texture', 'A forest floor texture repeated in a grid', 'Edges do not match: a grid of seams appears', 'Tileable: edges wrap, so no seams')
def _(g):
    n = 238; t = leafy(n); b = leafy(n+90)[60:60+n, 45:45+n]*np.clip(.72+.5*grid(n, n)[0]/n, 0, 2)[..., None]; q = t if g else b; return srgb(np.tile(q, (3, 3, 1))[:H, :W]*1.9)
@still('stochastic-texturing', 'A wide forest floor built from one small texture', 'Plain repeat: the same mushroom every 2 meters', 'Texture bombing: random offsets hide the repeat')
def _(g):
    n = 238; t = leafy(n); u, v = ground(None, .72, 560); u, v = u+3000, v+200
    if not g: o = sample(t, u % n, v % n, mode='grid-wrap')
    else:
        s = 150.; o = 0; w = 0; q = u/s-v/s/np.sqrt(3); r_ = v/s*2/np.sqrt(3); iq, ir = np.floor(q), np.floor(r_)
        for a in (0, 1):
            for b in (0, 1):
                ci, cj = iq+a, ir+b; cx, cy = (ci+cj/2)*s, cj*s*np.sqrt(3)/2; k = np.clip(1-np.hypot(u-cx, v-cy)/s, 0, 1)**7+1e-9; h = np.sin(ci*127.1+cj*311.7)*43758.5; an = (h-np.floor(h))*6.283; h2 = np.sin(ci*269.5+cj*183.3)*43758.5; of = (h2-np.floor(h2))*n; U, V = u-cx, v-cy; x_ = U*np.cos(an)-V*np.sin(an)+of; y_ = U*np.sin(an)+V*np.cos(an)+of*1.7; o = o+sample(t, x_ % n, y_ % n, mode='grid-wrap')*k[..., None]; w = w+k
        o = o/w[..., None]
    return srgb(o*1.8*np.clip(1.2-v/3600, .45, 1.1)[..., None])
@still('atlas-padding', 'Game map tiles taken from one texture atlas', 'No padding: neighbor colors bleed in as lines', 'Padding: tile edges are extended, no lines')
def _(g):
    T = 64; r = np.random.default_rng(4); cols = {'g': '#5f9a45', 'w': '#3b86c4', 's': '#e2c47c', 'p': '#c9a06a'}; M = ['ggggggggww', 'gggpggggww', 'gggpggsww' + 'w', 'ppppppsww' + 'w', 'gggpggssww', 'gggpgggsww', 'gggpgggsss', 'gggppppppp']; pad = 0; img = np.zeros((8*T, 10*T, 3)); nb = lin(np.array([[232, 40, 200], [20, 20, 30]])/255)
    for j, row in enumerate(M):
        for i, k in enumerate(row):
            c = np.array(col(cols[k])[:3]); n = noise(T, T, 7, i*13+j, 2)[..., None]; t = c*(.75+.5*n)
            if k == 'w': t = t*(1+.35*(np.sin(grid(T, T)[1]/5+4*n[..., 0]) > .8)[..., None])
            if k == 'g' and r.random() < .4:
                X, Y = grid(T, T); a, b = r.uniform(18, 46, 2); d = np.hypot(X-a, Y-b); t = np.where((np.hypot(X-a-4, Y-b-6) < 16)[..., None], t*.6, t); t = np.where((d < 15)[..., None], np.array(col('#2f6b34')[:3])*(1.3-d/22)[..., None], t)
            if not g: q = r.integers(0, 2); t[:3] = mix(t[:3], nb[q], .62); t[:, -3:] = mix(t[:, -3:], nb[1-q], .5)
            img[j*T:(j+1)*T, i*T:(i+1)*T] = t
    return srgb(fit(img[:485].astype(np.float32), W, H)*1.05)
@still('trim-sheet', 'Building a wooden cabinet', 'Six unique textures, each used once: 24 MB', 'Trim sheet: one shared strip texture: 4 MB')
def _(g):
    def plank(x, y, w, h, c, v=False, s=0): r = np.random.default_rng(int(x*7+y*13+s)); return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}"/>'+''.join(f'<path d="{f"M{x+a:.0f} {y}q{r.uniform(-3,3):.1f} {h/2} 0 {h}" if v else f"M{x} {y+a:.0f}q{w/2} {r.uniform(-3,3):.1f} {w} 0"}" stroke="#2a160a" stroke-opacity=".28" fill="none"/>' for a in np.arange(4, (w if v else h)-2, 6))
    S_ = [('#8a5a34', 26), ('#6b4226', 18), ('#a9743f', 34), ('#b58a3c', 10), ('#54321c', 22)]; o = '<rect width="476" height="360" fill="#e9e3d6"/>'
    cab = plank(262, 60, 180, 18, S_[1][0])+plank(270, 78, 164, 206, S_[4][0], True)+plank(278, 88, 72, 118, S_[2][0], True)+plank(354, 88, 72, 118, S_[2][0], True)+plank(278, 216, 148, 58, S_[0][0])+f'<path d="M262 78h180M262 284h180" stroke="{S_[3][0]}" stroke-width="5"/><circle cx="342" cy="148" r="4" fill="#e6bd62"/><circle cx="362" cy="148" r="4" fill="#e6bd62"/><rect x="336" y="238" width="32" height="7" rx="3" fill="#e6bd62"/>'+plank(262, 284, 180, 16, S_[1][0])+''.join(f'<path d="M{x} 300h16l-3 18h-10z" fill="#3a2212"/>' for x in (272, 416))
    o += cab
    if g:
        y = 78; ys = []
        for c, h in S_: o += plank(34, y, 160, h*1.35, c); ys.append(y+h*.67); y += h*1.35+6
        o += f'<rect x="28" y="72" width="172" height="{y-72}" fill="none" stroke="#16181d" stroke-width="2"/><text x="114" y="60" text-anchor="middle" font-weight="600">1 texture, 5 strips</text>'+''.join(f'<path d="M202 {a:.0f}C232 {a:.0f} 230 {b} 256 {b}" stroke="#12753f" stroke-width="2.5" fill="none"/>' for a, b in zip(ys, (244, 68, 150, 80, 180)))
    else:
        k = 0
        for j in range(3):
            for i in range(2): c = [S_[1][0], S_[4][0], S_[2][0], S_[2][0], S_[0][0], S_[3][0]][k]; o += plank(40+i*82, 76+j*82, 70, 70, c, i == 1)+f'<rect x="{40+i*82}" y="{76+j*82}" width="70" height="70" fill="none" stroke="#c0282d" stroke-width="2"/>'; k += 1
        o += '<text x="116" y="60" text-anchor="middle" font-weight="600">6 textures</text>'
    return svg(o)[..., :3]
def crate(wear, dirt):
    def m_():
        def f(g):
            nrm = g('ShaderNodeNewGeometry').outputs[1]; bv = g('ShaderNodeBevel', {'Radius': .075}, samples=8); dt = g('ShaderNodeVectorMath', {0: bv, 1: nrm}, operation='DOT_PRODUCT').outputs[1]; e = g.math('SUBTRACT', 1., dt); n = nz(g, 9, 8, .7); w = g.math('MULTIPLY', g.ramp(g.math('ADD', g.math('MULTIPLY', e, 9.), g.math('MULTIPLY', n, .55)), (.40, 0.), (.47, 1.)), 1. if wear else 0.); ao = g('ShaderNodeAmbientOcclusion', {'Distance': .35}, samples=8).outputs[1]; dr = g.math('MULTIPLY', g.ramp(g.math('ADD', ao, g.math('MULTIPLY', n, .5)), (.72, 1.), (1.12, 0.)), .9 if dirt else 0.)
            b = g.mix(w, '#2f6f5e', '#b9bcc0'); return dict(base=g.mix(dr, b, '#2a1d10'), metal=w, rough=g.math('ADD', g.math('MULTIPLY', w, -.12), g.math('ADD', .42, g.math('MULTIPLY', dr, .45))))
        return mat(nodes=f)
    def ex():
        m = m_(); B = lambda l, s, **k: box(l, s, m, bevel=.018, **k); z0 = .52; B((0, 0, z0), (1.5, 1.0, .9))
        for x in (-.72, .72):
            for y in (-.47, .47): B((x, y, z0), (.14, .14, 1.0))
        for z in (.06, .98): [B((0, y, z), (1.6, .12, .12)) for y in (-.48, .48)]; [B((x, 0, z), (.12, 1.0, .12)) for x in (-.73, .73)]
        B((0, -.53, .55), (.5, .06, .28)); [cyl((x, -.56, .55), .035, .05, m, rot=(math.pi/2, 0, 0)) for x in (-.19, .19)]; B((.42, -.52, .55), (.05, .05, .8)); B((-.42, -.52, .55), (.05, .05, .8)); lathe((0, 0, 1.0), [(1e-3, 0), (.2, 0), (.2, .05), (.12, .07), (1e-3, .07)], m)
    return lambda: studio(None, extra=ex, shape='none', cam_kw=dict(loc=(-2.0, -3.6, 1.9), target=(0, 0, .52), lens=62))
def cpair(slug, scene, bad, good, a, b):
    @still(slug, scene, bad, good)
    def _(g): return view(shot(f'crate2-{(b if g else a)}', crate(*(b if g else a)), spp=32)['rgb'], .9, .04)
cpair('edge-wear', 'A painted metal supply crate', 'Even paint: the crate looks brand new', 'Edge wear: corners rubbed down to bare metal', (0, 0), (1, 0))
cpair('grime-mask', 'The same crate after a year in the field', 'No dirt: creases are as clean as faces', 'Grime mask: dirt collects in the corners', (1, 0), (1, 1))
@still('decals', 'A brick wall in a back street', 'Bare tiling brick: no history, no scale', 'Decals: posters, cracks, stains, and paint')
def _(g):
    import lighting as LG
    def b(): reset('#8fa6c4', .8); box((0, 1, 1.6), (8, .3, 3.6), brick('#7d5a44', '#a8806a', s=1.4, axes='xz'), bevel=0); box((0, -1, -.05), (8, 4, .1), stone(), bevel=0); light('SUN', (-6, -7, 8), (0, 1, 1), 3.2, '#ffe9cc', .5); cam((0, -3.6, 1.6), (0, 1, 1.55), 38)
    r = shot('wall-day', b, ALL); o = r['rgb']
    if g:
        n = noise(H, W, 5, 3, 3)[..., None]; st = svg('<path d="M96 40c-10 60 8 90-4 160 14 30 26-20 20-70 8-30 2-60 6-90z" fill="#000"/><path d="M300 0c-6 70 10 120 0 200 22 10 22-90 16-200z" fill="#000"/>'); o = o*(1-.62*blur(st[..., 3:], 6)*(.5+n)); d = svg('''<g opacity=".93"><g transform="translate(60 150) rotate(-2)"><rect width="78" height="108" fill="#e8d9b4"/><rect x="7" y="8" width="64" height="58" fill="#b8352b"/><circle cx="39" cy="37" r="19" fill="#f0c04a"/><text x="39" y="84" font-size="15" font-weight="700" text-anchor="middle">CIRCUS</text><text x="39" y="98" font-size="9" text-anchor="middle">Saturday, 8 pm</text></g><g transform="translate(146 160) rotate(3)"><path d="M0 0h70v66l-16 12 6 12H0z" fill="#d7e2dc"/><text x="35" y="26" font-size="15" font-weight="700" text-anchor="middle" fill="#1d3b5a">LOST CAT</text><path d="M20 62c0-16 30-16 30 0zM22 48l3-10 7 7zM41 45l7-7 2 11z" fill="#222"/></g><path d="M268 236c20-70 34-70 40-6 8-60 30-66 34 0 14-50 30-60 36-6M262 254q70-14 128-4" stroke="#39b8c9" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M308 244v26M342 236v34M378 236v18" stroke="#39b8c9" stroke-width="3"/></g><path d="M236 60l10 24-8 18 16 22-6 26 14 18M246 84l18 8M238 102l-14 12 4 14" stroke="#1a100b" stroke-width="2.6" fill="none"/>'''); a = d[..., 3:]*(.45+.62*smooth(.32, .5, n)); sh = np.clip(lum(r['dd']+r['di'])/np.percentile(lum(r['dd']+r['di']), 60), .5, 1.2); o = o*(1-a)+lin(d[..., :3])*a*.9*sh*(.8+.4*lum(r['albedo'])/.18)
    return view(o, 1.0)
@still('wetness', 'A cobbled street after rain', 'Only shinier: stones look varnished, not wet', 'Wet: darker stone, gloss, and puddles in gaps')
def _(g):
    a, c = cobbles(H, W); x, y = grid(); L = (-.6, -.45, .6)
    if not g: return srgb(relief(a, c, L, 24, True, spec=.5, rough=.55)*1.05)
    lvl = .30+.42*(noise(H, W, 150, 12, 2)-.42); w = smooth(-.02, .03, lvl-a); hh = np.maximum(a, lvl); gy, gx = np.gradient(ndi.gaussian_filter(hh, 1.)*24); n = np.stack([-gx, -gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); base = relief(hh, c*np.array([.42, .42, .46]), L, 24, True, spec=1.1, rough=.42); rx = x/W+n[..., 0]*.8; ry = y/H+n[..., 1]*.8; sk = mix(np.array([.32, .42, .58]), np.array([.95, .80, .62]), smooth(.1, .9, ry+.15*np.sin(rx*7)+.3*noise(H, W, 120, 5, 3))[..., None]); wx = (np.abs((rx*3.2) % 1-.5) < .18) & (np.abs((ry*2.1) % 1-.5) < .3); sk = np.where(wx[..., None], sk*.18, sk); return srgb(mix(base+.06*sk, base*.35+.40*sk, w[..., None])*1.1)
@still('snow-accumulation', 'A stable yard after snowfall', 'White tint on everything, even under the eaves', 'Snow by slope: only upward, open faces get it')
def _(g):
    r = SO.Y(); z, uv = SO.base(); up = r['normal'][..., 2]; L = r['dd']+r['di']; sky_ = np.clip(lum(L)[..., 0]/np.percentile(lum(L)[r['z'] < 1000], 90), 0, 1); p = r['pos']; n = ndi.map_coordinates(noise(400, 400, 14, 5, 3), [(p[..., 1]*60) % 399, (p[..., 0]*60) % 399], order=1); m = smooth(.42, .62, up*.75+.35*n-.25*(1-sky_)+.05) if g else np.full(up.shape, .55); rr = dict(r); rr['albedo'] = mix(r['albedo'], np.array([.82, .86, .92]), m[..., None]); v = shadow(z, uv, .04, 1); return view(yard_lit(v, rr), .62)
@still('moss-mask', 'An abandoned temple', 'Clean stone: it could have been built yesterday', 'Moss mask: green on tops, ledges, and damp edges')
def _(g):
    import lighting as LG
    r = LG.RU(); p = r['pos']; up = r['normal'][..., 2]; q = lambda f, s: ndi.map_coordinates(noise(512, 512, 24, s, 5), [(p[..., 1]*f+p[..., 2]*f*.7) % 511, (p[..., 0]*f+p[..., 2]*f*.4) % 511], order=1); n = q(40, 3); d = q(150, 7); low_ = np.exp(-np.maximum(p[..., 2], 0)*1.1); m = smooth(.62, .82, n+.38*up*(p[..., 2] > .08)+.30*low_-.08*(up > .9)*(p[..., 2] < .08)+.2*(d-.5))*(r['z'][..., 0] < 1000); c = mix(np.array([.05, .085, .018]), np.array([.17, .22, .04]), d[..., None])
    return view(r['rgb'] if not g else r['rgb']*(1-m[..., None])+m[..., None]*(r['rgb']/np.maximum(r['albedo'], .02))*c, 1.2)
@still('texel-density', 'A yard where every object has its own texture', 'Mixed sizes: blurry barrels beside sharp stone', 'Matched: all objects share one texel density')
def _(g):
    kw = dict(loc=(.2, -.6, 1.15), target=(.95, 2.0, .5), lens=36); r = dict(shot('yard-tex', lambda: yard(cam_kw=kw), ALL)); z, P = SO.LM(); v = shadow(z, P(r['pos']+r['normal']*.02), .02, 1); a = r['albedo']; p = r['pos']; w = p[..., 1] < 4.9; bar = (p[..., 2] > .03) & (p[..., 0] > .7) & (p[..., 0] < 2.3) & w & (r['z'][..., 0] < 1000)
    d = np.where(bar, 9., np.where(p[..., 2] > .03, 60., 200.)) if not g else np.full(a.shape[:2], 90.); q = np.floor(p*d[..., None]+.01).astype(int); k = (q[..., 0]*73856093) ^ (q[..., 1]*19349663) ^ (q[..., 2]*83492791); _, i = np.unique(k, return_inverse=True); i = i.ravel(); m = np.bincount(i); r['albedo'] = np.stack([np.bincount(i, a[..., c].ravel())/m for c in range(3)], -1)[i].reshape(a.shape); return view(yard_lit(v, r))
