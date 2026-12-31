from kit import *
from scenes import *
AL = lambda: shot('alley', lambda: alley(), ALL)
ACAM = dict(loc=(0, -2.6, 1.25), target=(0, 5, 1.55), lens=26)
def ssr(r, camkw, steps=90, maxd=14):
    """Real screen-space reflection: march each mirrored ray through the depth buffer."""
    p = r['pos']; v = p-np.array(camkw['loc']); v /= np.linalg.norm(v, axis=-1, keepdims=True); n = np.array([0, 0, 1.])*np.ones_like(p); d = v-2*(v*n).sum(-1, keepdims=True)*n; fl = (np.abs(p[..., 2]) < .03) & (r['z'][..., 0] < 100); out = np.zeros_like(p); hit = np.zeros(p.shape[:2], bool); z = r['z'][..., 0]; Zc = project(p, **camkw)[2]; t = .05
    for k in range(steps):
        t = .05+maxd*(k/steps)**1.7; x, y, zz = project(p+d*t, **camkw); ok = fl & ~hit & (x >= 0) & (x < W-1) & (y >= 0) & (y < H-1) & (zz > .1); X, Y_ = np.clip(x, 0, W-1).astype(int), np.clip(y, 0, H-1).astype(int); s = Zc[Y_, X]; h = ok & (s < zz) & (zz-s < .12+t*.09); out[h] = r['rgb'][Y_[h], X[h]]; hit |= h
    return out, hit, fl
def parts():
    r = AL(); m = np.load(f'{CACHE}/ssr.npz') if os.path.exists(f'{CACHE}/ssr.npz') else None
    if m is None: o, h, f = ssr(r, ACAM); np.savez(f'{CACHE}/ssr.npz', o=o, h=h, f=f); m = dict(o=o, h=h, f=f)
    return r, m['o'], m['h'], m['f']
@still('screen-space-reflections', 'A rainy alley with neon signs', 'No reflections: a wet street that looks dry', 'SSR: the street mirrors what is on screen')
def _(g):
    r, o, h, f = parts(); dry = (r['dd']+r['di'])*r['albedo']; return view(np.where(f[..., None], dry+np.where(h[..., None], blur(o.astype(np.float32), 1.2), .01)*lum(r['gc'])*2.6 if g else dry, r['rgb']), 1.4)
@still('hybrid-reflections', 'Neon signs reflected in a puddle, seen from above', 'SSR alone: signs off screen vanish from puddles', 'Hybrid: ray tracing fills in what SSR misses')
def _(g):
    kw = dict(loc=(0, -.4, 1.9), target=(0, 3.4, .1), lens=26); r = shot('alley-down', lambda: alley(cam_kw=kw, puddle=.56), ALL); o, h, f = ssr(r, kw); dry = (r['dd']+r['di'])*r['albedo']; return view(r['rgb'] if g else np.where(f[..., None], dry+np.where(h[..., None], o, .02)*lum(r['gc']), r['rgb']), 1.3)

def trophy(leak):
    def e():
        m = metal('#f4f4f4', .03); ball((.1, .62, 1.12), .3, m, 96)
        if leak:
            for o in b3d.D.objects:
                if o.type == 'MESH': o.visible_glossy = False
    tavern(extra=e, sun_power=30, cam_kw=dict(loc=(.1, -1.2, 1.35), target=(.1, 1, 1.1), lens=38))
@still('reflection-probe', 'A chrome globe on a tavern table', 'No probe: the globe reflects open sky indoors', 'Reflection probe: the globe reflects the tavern')
def _(g):
    a = shot('tro', lambda: trophy(False))['rgb']; b = shot('tro-x', lambda: trophy(True))['rgb']; x, y = grid(); cx, cy, d = project(np.array([.1, .62, 1.12]), (.1, -1.2, 1.35), (.1, 1, 1.1), 38); R_ = .3*38/36*W/np.sqrt(d*d-.09); m = smooth(R_+.7, R_-.7, np.hypot(x-cx, y-cy))[..., None]
    return view(a if g else mix(a, b*.16*mix(.45, 1.25, smooth(cy+R_, cy-R_, y))[..., None], m), 3)

def hall(gloss=None, mirror=False):
    """A museum hall with a polished floor and large paintings."""
    reset('#ffffff', .02); w = mat('#8e2f35', .8); fl = mat(nodes=lambda g: dict(base=g('ShaderNodeTexChecker', {0: b3d._obj(g, .5), 1: col('#d8d0c2'), 2: col('#3d3a38'), 3: 2.}).outputs[0]), rough=.9 if gloss is None else gloss) if not mirror else mat('#ffffff', gloss, 1.); box((0, 5, -.05), (6, 14, .1), fl, bevel=0); box((0, 12, 2), (6, .2, 4), w, bevel=0); box((0, -2, 2), (6, .2, 4), w, bevel=0); box((0, 5, 4.05), (6, 14, .1), mat('#e9e4da', .9), bevel=0)
    gd = metal('#c9973a', .3)
    for x in (-3.05, 3.05): box((x, 5, 2), (.1, 14, 4), w, bevel=0); box((x*.98, 5, .18), (.1, 14, .36), mat('#efe9dc', .5), bevel=0)
    for x, y, c, e in ((-2.96, 2.5, '#2f7f9e', '#e8d9a8'), (-2.96, 6, '#d98a2b', '#5a1f3a'), (-2.96, 9.5, '#3f7f5f', '#f0e6c8'), (2.96, 2.5, '#e8d9a8', '#a83a28'), (2.96, 6, '#24406e', '#f2b23a'), (2.96, 9.5, '#7a3a7a', '#f0c8b0')):
        s = -1 if x > 0 else 1; box((x, y, 2), (.08, 2.0, 1.6), gd, bevel=.02); box((x+s*.05, y, 2), (.02, 1.75, 1.35), mat(c, .6), bevel=0); box((x+s*.065, y+.25, 1.7), (.01, 1.0, .7), mat(e, .6), bevel=0); ball((x+s*.07, y-.4, 2.3), .22, mat(e, .6), sc=(.05, 1, 1)); light('SPOT', (x*.45, y, 3.9), (x, y, 1.9), 120, '#ffe7c4', .08, angle=60)
    box((0, 11.8, 2), (2.6, .1, 2.2), gd, bevel=.03); box((0, 11.73, 2), (2.3, .04, 1.9), mat('#e9c46a', .6), bevel=0); box((0, 11.7, 1.5), (2.3, .03, .8), mat('#264653', .6), bevel=0); ball((.4, 11.68, 2.4), .3, mat('#c8442f', .6), sc=(1, .05, 1)); light('SPOT', (0, 9.8, 3.9), (0, 12, 1.9), 170, '#ffe7c4', .08, angle=60)
    box((0, 6, .28), (.7, 2.2, .5), mat('#2a2724', .4), bevel=.05); cam((0, -1.6, 1.55), (0, 6, 1.15), 22)
HC = dict(loc=(0, -1.6, 1.55), target=(0, 6, 1.15), lens=22)
HR = lambda: shot('hall', lambda: hall(), ALL)
HM = lambda: shot('hall-m', lambda: hall(0., True), ALL)
def hall_pano():
    def s(sc): sc.camera.location = (0, 5, 1.6); c = sc.camera.data; look(sc.camera, (0, 12, 1.6)); c.type = 'PANO'; setattr(c if hasattr(c, 'panorama_type') else c.cycles, 'panorama_type', 'EQUIRECTANGULAR')
    return render('hall-pano', lambda: hall(), 1024, 512, 24, setup=s)['rgb']
def floor_reflect(img, k): r = HR(); p = r['pos']; fl = (np.abs(p[..., 2]) < .02)[..., None]; return np.where(fl, r['rgb']*(1-k)+img*k, r['rgb'])
@still('parallax-corrected-cubemap', 'A museum hall with a polished floor', 'Plain cubemap: reflections slide off their objects', 'Box projection: reflections line up with walls')
def _(g):
    r = HR(); p = r['pos']; v = p-np.array(HC['loc']); d = v*np.array([1, 1, -1]); d /= np.linalg.norm(d, axis=-1, keepdims=True); c = np.array([0, 5, 1.6])
    if g: lo, hi = np.array([-3, -1.9, 0.]), np.array([3, 11.9, 4.]); t = np.where(d > 0, (hi-p)/np.where(np.abs(d) < 1e-6, 1e-6, d), (lo-p)/np.where(np.abs(d) < 1e-6, -1e-6, d)).min(-1, keepdims=True); d = p+d*np.maximum(t, 0)-c; d /= np.linalg.norm(d, axis=-1, keepdims=True)
    P = hall_pano(); u = (.5+np.arctan2(d[..., 0], d[..., 1])/2/np.pi)*1023; w = (.5-np.arcsin(np.clip(d[..., 2], -1, 1))/np.pi)*511; return view(floor_reflect(sample(P, u, w), .5), 1.7)
@still('planar-reflection', 'A gallery with a mirror-polished floor', 'Low-resolution probe: a vague smear of color', 'Planar reflection: the hall drawn again, flipped')
def _(g):
    if g: return view(floor_reflect(HM()['rgb'], .5), 1.7)
    m = HM()['rgb']; return view(floor_reflect(blur(m, 17), .5), 1.7)
@still('glossy-reflections', 'A waxed gallery floor', 'Mirror-sharp everywhere: it reads as water', 'Roughness blurs reflections as they stretch away')
def _(g): return view(floor_reflect((shot('hall-g', lambda: hall(.22, True), ALL, spp=48) if g else HM())['rgb'], .5), 1.7)
@still('fresnel', 'A black billiard ball in a mountain valley', 'Same reflection everywhere: chrome, not plastic', 'Fresnel: dark in the middle, mirror at the edge')
def _(g):
    import lighting as LG
    p = LG.pano(); h, w = p.shape[:2]; x, y = grid(); u, v = (x-W/2)/214, (H/2-y)/214; r2 = u*u+v*v; at = lambda d: sample(np.minimum(p, 9), ((np.arctan2(d[..., 0], d[..., 1])/6.2832+.42) % 1)*(w-1), (np.arccos(np.clip(d[..., 2], -1, 1))/np.pi)*(h-1), mode='grid-wrap')
    n = np.stack([u, -np.sqrt(np.maximum(1-r2, 0)), v], -1); d = np.stack([(x-W/2)/900, np.ones_like(x), (H/2-y)/900], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True); c = np.clip(-(d*n).sum(-1), 0, 1); R = d+2*c[..., None]*n; F = (.04+.96*(1-c)**5) if g else np.full(c.shape, .45); num = svg('<circle cx="238" cy="172" r="52" fill="#f3efe6"/><text x="238" y="198" font-family="Bricolage" font-weight="800" font-size="70" text-anchor="middle" fill="#111">8</text>'); L = np.clip(n @ np.array([-.4, -.5, .77]), .12, 1)[..., None]; b = mix(np.full((H, W, 3), .012), lin(num[..., :3])*.75, num[..., 3:])*L; o = b*(1-F[..., None])+at(R)*F[..., None]; bg = blur(at(d), 9); m = np.clip((1-np.sqrt(r2))*214+.5, 0, 1)[..., None]; return view(mix(bg*.8, o, m), .95, .05)
    r = HR(); v = r['pos']-np.array(HC['loc']); c = np.abs(v[..., 2:])/np.linalg.norm(v, axis=-1, keepdims=True); return view(floor_reflect(HM()['rgb'], .04+.96*(1-c)**5*1.35 if g else .35), 1.7)
@still('specular-anti-aliasing', 'A hammered bronze shield', 'Raw highlights: single pixels sparkle and flicker', 'Specular AA: tiny bumps blend into soft sheen')
def _(g):
    def b(k):
        reset('#30384a', .5); m = mat('#c98a4a', metal=1., nodes=lambda n: dict(rough=.12 if not k else .36, bump=n('ShaderNodeTexVoronoi', {'Vector': b3d._obj(n), 'Scale': 60.}).outputs[0]), bs=.8 if not k else .42); ball((0, 0, 0), 1, m, 128, (1, .28, 1)); torus((0, -.02, 0), 1, .06, metal('#8a5a2a', .3), rot=(math.pi/2, 0, 0)); ball((0, -.25, 0), .22, metal('#e0b050', .2), 64, (1, .7, 1)); light('SUN', (3, -4, 5), (0, 0, 0), 5, '#fff0d8', 1.); light('AREA', (-3, -3, 1), (0, 0, 0), 120, '#8fc0ff', .6); cam((0, -4, .2), (0, 0, 0), 62)
    r = shot('shield-aa', lambda: b(True), spp=96, clamp=0) if g else shot('shield-raw', lambda: b(False), spp=1, denoise=False, clamp=0); return inset(view(r['rgb'], 1.0, .03), (120, 90, 60, 45), (8, 8), 2.6)
