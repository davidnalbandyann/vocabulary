from kit import *
from scenes import *
Y = lambda: shot('yard', lambda: yard(), ALL)
LM = lambda res=1024, ext=9: light_map('yard', lambda: yard(), *YS, (.2, 2, .5), ext, res)
def low(z, uv, k): return z[k//2::k, k//2::k], (uv[0]/k, uv[1]/k, uv[2])
def base(res=1024): z, P = LM(res); return z, P(Y()['pos'])

CK = dict(loc=(-.2, -2.5, 2.7), target=(-.55, 1.35, .42), lens=36)  # looks down at the traveler's long shadow
ZM = ((98, 158, 66, 46), (276, 218), 2.8)  # zoomed square: the shadow of the traveler's head
O_ = lambda: yard(cam_kw=CK, crates=False)
YO = lambda: shot('yard-open', O_, ALL)
def obase(k=1): z, P = light_map('yard-open', O_, *YS, (.2, 2, .5), 9, 1024); uv = P(YO()['pos']); return low(z, uv, k) if k > 1 else (z, uv)
@still('shadow-map', 'A traveler in a stable yard', 'Shadow map at 128 texels: jagged stair steps', 'Shadow map at 1,024 texels: clean outline')
def _(g): return inset(view(yard_lit(shadow(*obase(), .04, 1) if g else shadow(*obase(8), .12), YO())), *ZM)
@still('shadow-bias', 'The same yard, two bias settings', 'Bias too low: shadow acne stripes every surface', 'Tuned bias: surfaces stop shadowing themselves')
def _(g): return view(yard_lit(shadow(*obase(4), .075, 1) if g else shadow(*obase(4), .0), YO()))
@still('peter-panning', 'The same yard, two ways to cure shadow acne', 'Huge depth bias: shadows detach, objects float', 'Small normal bias: shadows stay attached')
def _(g):
    r = YO(); z, P = light_map('yard-open', O_, *YS, (.2, 2, .5), 9, 1024); return view(yard_lit(shadow(z, P(r['pos']+r['normal']*.025), .012, 1) if g else shadow(z, P(r['pos']), 1.0, 1), r))
@still('pcf-soft-shadows', 'The yard with a low-resolution shadow map', 'One lookup: hard, blocky shadow edge', 'PCF: 37 lookups averaged into a soft edge')
def _(g): return inset(view(yard_lit(shadow(*obase(6), .1, 1.6 if g else 0), YO())), *ZM)
@still('pcss', 'A fence and a traveler on cobbles', 'Same blur everywhere: contact points look mushy', 'PCSS: sharp at the feet, softer farther away')
def _(g):
    z, uv = obase()
    if not g: return view(yard_lit(shadow(z, uv, .08, 11), YO()))
    x, y, d = uv; n = z.shape[0]; s = 0; c = 0
    for i in range(-24, 25, 4):
        for j in range(-24, 25, 4): q = z[np.clip((y+j).astype(int), 0, n-1), np.clip((x+i).astype(int), 0, n-1)]; k = q < d-.06; s = s+q*k; c = c+k
    pen = np.where(c > 0, (d-s/np.maximum(c, 1))*n/9*.055, 0); pen = np.clip(ndi.gaussian_filter(pen, 2), .4, 18); L = [.4, 1, 2, 4, 8, 14]; S = [shadow(z, uv, .04+.004*r, r) for r in L]; f = np.interp(pen, L, range(6)); i = np.minimum(f.astype(int), 4); A = np.stack(S); a = np.take_along_axis(A, i[None], 0)[0]; b = np.take_along_axis(A, i[None]+1, 0)[0]; return view(yard_lit(a+(b-a)*(f-i), YO()))
@still('contact-shadows', 'A barrel and a wheel on cobblestones', 'Shadow map alone: small gaps at every base', 'Contact shadows: a short ray grounds each object')
def _(g):
    kw = dict(loc=(-.7, -.5, 1.05), target=(.72, 1.9, .3), lens=40); B = lambda: yard(cam_kw=kw, crates=False, traveler=False); r = shot('yard-close3', B, ALL); z, P = light_map('yard-empty', B, *YS, (.2, 2, .5), 9, 1024); uv = P(r['pos']); a = shadow(*low(z, uv, 5), .55, 1)
    return view(yard_lit(np.minimum(a, shadow(z, uv, .025, 1)) if g else a, r))

def ru_casc(sizes, res, blend=0., show=False):
    r = RUs(); p = r['pos']; d = r['z'][..., 0]; out = None; c = (.5, 2, 0); B = lambda: ruins(power=0); edges = [5.5, 11, 24]; V = []
    for i, s in enumerate(sizes):
        ctr = [(.2, -.5, 0), (0, 3, 0), (0, 7, 0), (0, 8, 0)][i if len(sizes) > 1 else 3]; z, P = light_map(f'ru{ctr[1]}', B, 35, -50, ctr, s, res); V.append(shadow(z, P(p+r['normal']*s/res*1.5), s/res*1.2, 1))
    if len(V) == 1: return V[0], None
    k = np.zeros_like(d); 
    for e in edges: k += (smooth(e-blend, e, d) if blend else (d > e))
    i = np.clip(np.floor(k), 0, 2).astype(int); f = k-i; A = np.stack(V); return np.take_along_axis(A, i[None], 0)[0]*(1-f)+np.take_along_axis(A, np.minimum(i+1, 3)[None], 0)[0]*f, k
RUs = lambda: shot('ru-sky', lambda: ruins(power=0), ALL)
def ru_lit(vis): r = RUs(); nl = np.clip((r['normal']*sun_dir(35, -50)).sum(-1, keepdims=True), 0, 1); return np.where(r['z'] < 1000, r['albedo']*(r['dd']+r['di']+nl*vis[..., None]*np.array([1.5, 1.2, .85])) + (r['gd']+r['gi'])*r['gc'], r['rgb'])
@still('cascaded-shadow-maps', 'A long temple hall in morning sun', 'One 512 map over 40 m: blurry near shadows', 'Four cascades of 512: sharp near, coarse far')
def _(g): return view(ru_lit(ru_casc((7, 14, 26, 40), 512)[0] if g else ru_casc((40,), 512)[0]), 1.2)
@still('cascade-blending', 'The seam where a sharp shadow map meets a coarse one', 'Hard switch: a visible line crosses the floor', 'Cascade blending: the change is spread out')
def _(g): v, k = ru_casc((7, 26, 40, 40), 256, 3.2 if g else 0); o = view(ru_lit(v), 1.2); return draw(o, '' if g else '<path d="M150 292l24 0m-8-6l8 6-8 6" stroke="#fff" stroke-width="3" fill="none"/>')
@still('virtual-shadow-map', 'The yard from the sun, split into 32 × 32 pages', 'Regular map: all 1,024 pages are drawn', 'Virtual map: only pages the camera sees')
def _(g):
    z, uv = base(); im = np.clip((z-z.min())/(np.percentile(z, 98)-z.min()), 0, 1)[..., None]*np.array([.75, .8, .9])*.8+.08; im = fit(im.astype(np.float32), 540, 540); n = 32; s = 540/n; h, *_ = np.histogram2d((uv[1]*n/1024).ravel(), (uv[0]*n/1024).ravel(), bins=n, range=[[0, n], [0, n]]); on = h > 3 if g else np.ones((n, n), bool); m = np.kron(on, np.ones((17, 17)))[..., None]; m = nearest(m, 540, 540); y, x = np.mgrid[0:540, 0:540]; ln = ((x % s < 1) | (y % s < 1))[..., None]
    o = np.where(m > 0, im*np.array([1.05, 1, .8])*1.25, im*.12); o = np.where(ln, np.where(m > 0, np.array([1, .7, .2]), .16), o); c = np.full((540, 714, 3), .06, np.float32); c[:, 87:627] = o; return draw(c, tag(238, 322, f'{int(on.sum()):,} pages rendered', s=15, anchor='middle'))
@still('ray-traced-shadows', 'A wagon wheel in low sun', 'Shadow map: thin spokes break into fragments', 'Ray-traced: every spoke casts a full shadow')
def _(g):
    kw = dict(loc=(-.55, .6, 1.0), target=(.0, 2.9, .28), lens=36); r = shot('yard-wheel', lambda: yard(cam_kw=kw), ALL); z, P = LM(); uv = P(r['pos']+r['normal']*.01); return view(shot('yard-wheel-rt', lambda: yard(4.2, cam_kw=kw))['rgb'] if g else yard_lit(shadow(*low(z, uv, 6), .06), r))

@still('distance-field-shadows', 'A 2D cave lit by a lantern', 'Hard cutoff: shadows look like cut paper', 'Distance field: edges soften with distance')
def _(g):
    h, w = 270, 357; x, y = grid(h, w); gnd = 200+14*noise(1, w, 40, 2, 2)[0][None]*1.6; solid = (y > gnd) | (y < 26+24*noise(1, w, 50, 4, 2)[0][None]); B = [(62, 150, 46, 12), (128, 112, 50, 12), (252, 128, 58, 12), (300, 176, 12, 40), (196, 190, 16, 26)]
    for a, b, c, d in B: solid = solid | ((x > a) & (x < a+c) & (y > b) & (y < b+d))
    sd = ndi.distance_transform_edt(~solid); lx, ly = 206, 92; dx, dy = lx-x, ly-y; D = np.hypot(dx, dy)+1e-4; dx, dy = dx/D, dy/D; v = np.ones((h, w)); t = np.full((h, w), 1.); px, py = x+0*D, y+0*D; ins = solid
    for _k in range(70): q = ndi.map_coordinates(sd, [y+dy*t, x+dx*t], order=1, mode='nearest'); on = t < D-3; v = np.where(on, np.minimum(v, np.clip(9*q/t, 0, 1) if g else (q > .4)), v); t = t+np.clip(q, .7, 9)*on
    v = np.where(ins, np.clip(1-ndi.distance_transform_edt(ins)/16, 0, 1)*.8, v); L = (v*v if g else v)/(1+(D/62)**2); tex = noise(h, w, 9, 7, 3); alb = np.where(ins[..., None], np.array([.42, .30, .25])*(.6+.8*tex[..., None]), np.array([.17, .2, .3])*(.7+.6*noise(h, w, 34, 9, 3)[..., None])); o = alb*(L[..., None]*np.array([1, .66, .32])*4.4+np.array([.10, .14, .26])); o = fit(srgb(o).astype(np.float32), W, H, Image.BICUBIC)
    return draw(np.clip(o, 0, 1), '<g transform="translate(274 122)"><path d="M0-60V-14" stroke="#1c1410" stroke-width="2"/><rect x="-8" y="-13" width="16" height="22" rx="3" fill="#ffe2a0"/><path d="M-11-13h22l-5-7h-12zM-10 9h20v4h-20z" fill="#3a2a1c"/></g><g transform="translate(106 200)" fill="#12151f"><path d="M-10 0q-3-34 10-40 13 6 10 40z" fill="#8c2f2c"/><circle cy="-42" r="9" fill="#a83a34"/></g>')
@still('capsule-shadow', 'A traveler standing in open shade', 'No shadow in soft light: the figure floats', 'Capsule shadow: a soft blob anchors the feet')
def _(g):
    r = Y(); e = shot('yard-empty', lambda: yard(traveler=False), ALL); p = r['pos']; me = (np.abs(r['pos']-e['pos']).sum(-1) > .02) & (np.hypot(p[..., 0]+.45, p[..., 1]-.8) < .6); amb = r['dd']+r['di']; b = e['dd']+e['di']; L = np.where(me[..., None], amb, b)
    if g: q = np.hypot(p[..., 0]+.45-.10, p[..., 1]-.8-.08); L = np.where(me[..., None], L, L*(1-.78*np.exp(-(q/.42)**2)-0*q)[..., None])
    return view(np.where(r['z'] < 1000, np.where(me[..., None], r['albedo'], e['albedo'])*L, r['rgb']), 2.1)
@anim('texel-snapping', 'A shadow edge while the camera drifts slowly', 'Unsnapped map: the shadow edge crawls', 'Texel snapping: the shadow edge holds still', dur=2., fps=12)
def _(g, t):
    z, uv = base(); k = 14; o = 0 if g else (t*6) % k; oy = 0 if g else (t*3.7) % k; Z = z[int(oy)::k, int(o)::k]; return fit(view(yard_lit(shadow(Z, ((uv[0]-int(o))/k, (uv[1]-int(oy))/k, uv[2]), .2))), 476, 360)[40:340]
@anim('cloud-shadows', 'A mountain valley under drifting clouds', 'No cloud shadows: the light never changes', 'Cloud shadows: patches of shade cross the land', dur=4., fps=12)
def _(g, t):
    r = shot('val', lambda: valley(), ALL); s = shot('val-sky', lambda: valley(sun=False), ('z',)); p = r['pos']; n = noise(512, 512, 64, 5, 3, True); f = smooth(.40, .56, ndi.map_coordinates(n, [(p[..., 1]*2.6) % 512, (p[..., 0]*2.6+t*128) % 512], order=1, mode='grid-wrap'))[..., None]
    a = r['rgb']; o = np.where(r['z'] < 1000, (s['rgb']+(a-s['rgb'])*(mix(.12, 1, f))) if g else a, a); return fit(view(o, .9), 476, 360)[30:330]

@still('ambient-occlusion', 'Crates and barrels in open shade', 'No occlusion: everything looks pasted together', 'Ambient occlusion: creases and gaps go darker')
def _(g): r = Y(); L = r['dd']+r['di']; return view(np.where(r['z'] < 1000, r['albedo']*(L if g else np.array([.42, .50, .58])*(.8+.2*r['normal'][..., 2:])), r['rgb']), 2.1)
@still('gtao', 'Screen-space occlusion in the same yard', 'Crude SSAO: dark halos ring every object', 'GTAO: only real creases darken')
def _(g):
    r = Y(); z = r['z'][..., 0]; L = lum(r['dd']+r['di']); hi = np.percentile(L[z < 1000], 92); ao = np.clip(L/hi, 0, 1)
    if not g:
        R = np.random.default_rng(2); x, y = grid(); a = 0
        for _k in range(26): q = R.normal(0, 1, 2); rad = 260*R.random()**.7/np.clip(z, 1, 30); X = np.clip(x+q[0]*rad, 0, W-1).astype(int); Yy = np.clip(y+q[1]*rad, 0, H-1).astype(int); a = a+(z[Yy, X] < z-.05)
        ao = np.clip(1.15-1.45*a/26, .02, 1)[..., None]
    return view(np.where(r['z'] < 1000, r['albedo']*np.array([.62, .66, .7])*ao, r['rgb']), 1.9)
@still('ambient-only-occlusion', 'The yard in full sun', 'AO on everything: sunlit stone looks dirty', 'AO on sky light only: the sun stays clean')
def _(g):
    r = Y(); z, uv = base(); v = shadow(z, uv, .04, 1); o = yard_lit(v)
    if g: return view(o)
    L = lum(r['dd']+r['di']); a = np.clip(L/np.percentile(L[r['z'] < 1000], 96), .02, 1)**1.5; return view(np.where(r['z'] < 1000, o*a, o))
@still('specular-occlusion', 'A gold cup and a chrome ball in a dark wooden box', 'No specular occlusion: metal glows in the dark', 'Specular occlusion: the box blocks reflections')
def _(g):
    def b(leak):
        reset('#cfe2ff', 1.1); w = wood('#3a2212', '#6e4527'); P = [box((0, .62, .5), (1.6, .06, 1.1), w), box((-.8, .1, .5), (.06, 1.1, 1.1), w), box((.8, .1, .5), (.06, 1.1, 1.1), w), box((0, .1, 1.05), (1.66, 1.1, .06), w), box((0, .1, -.03), (1.66, 1.1, .06), w)]; lathe((-.3, .2, 0), [(1e-3, 0), (.2, 0), (.21, .02), (.05, .07), (.04, .2), (.06, .24), (.2, .34), (.25, .5), (.24, .66), (.225, .66), (.23, .5), (.17, .36), (1e-3, .28)], metal('#e8c060', .2), 96); ball((.36, .2, .22), .22, metal('#f0f0f0', .1)); cam((.0, -2.6, .75), (0, 0, .48), 50)
        if leak:
            for o in P: o.visible_glossy = False
    return view((shot('nicheA', lambda: b(False)) if g else shot('nicheB', lambda: b(True)))['rgb'], 1.)

def cobbles(h, w, scale=54, seed=4):
    """Height and color of a cobblestone street, straight from above."""
    from scipy.spatial import cKDTree
    r = np.random.default_rng(seed); ny, nx = int(h/scale)+4, int(w/scale)+4; P = np.array([((i+.5*(j % 2)+r.uniform(-.2, .2)-1)*scale, (j+r.uniform(-.2, .2)-1)*scale) for j in range(ny) for i in range(nx)]); x, y = grid(h, w); d, i = cKDTree(P).query(np.stack([x+noise(h, w, 18, 1)*9, y+noise(h, w, 18, 2)*9], -1), k=2); e = (d[..., 1]-d[..., 0])/scale; H_ = smooth(.02, .55, e)**.7*(.85+.3*r.random(len(P))[i[..., 0]])+.10*noise(h, w, 7, 5, 3); C_ = np.array([[.36, .33, .30], [.42, .36, .29], [.30, .31, .33], [.46, .42, .36]])[r.integers(0, 4, len(P))][i[..., 0]]*(.7+.6*noise(h, w, 6, 6, 3)[..., None]); return H_, mix(np.array([.12, .10, .075])*(.6+.8*noise(h, w, 5, 9, 2)[..., None]), C_, smooth(.1, .32, H_)[..., None])
def relief(Hm, C_, L, depth=20, shadow_=True, amb=.16, spec=0., rough=.4):
    gy, gx = np.gradient(ndi.gaussian_filter(Hm, .8)*depth); n = np.stack([-gx, -gy, np.ones_like(gx)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); L = np.array(L, float); L /= np.linalg.norm(L); nl = np.clip(n @ L, 0, 1); v = np.ones_like(nl)
    if shadow_:
        x, y = grid(*Hm.shape); s = L[2]/np.hypot(L[0], L[1])
        for k in range(1, 46): t = k*1.4; q = ndi.map_coordinates(Hm*depth, [y+L[1]/np.hypot(L[0], L[1])*t, x+L[0]/np.hypot(L[0], L[1])*t], order=1, mode='nearest'); v = np.minimum(v, np.clip(1-(q-Hm*depth-t*s)*.7, 0, 1))
    o = C_*((nl*v)[..., None]*np.array([1.5, 1.25, .95])*2.2+amb*np.array([.8, .95, 1.2]))
    if spec: h_ = L+np.array([0, 0, 1]); h_ /= np.linalg.norm(h_); o = o+(spec*np.clip(n @ h_, 0, 1)**(2/rough**4)*v)[..., None]
    return o
@still('micro-shadowing', 'A cobblestone street from above in low sun', 'Normal map only: stones shaded, but no shadows', 'Micro-shadows: each stone shades its neighbor')
def _(g): a, c = cobbles(H, W); return srgb(relief(a, c, (-.75, -.35, .42), 30, g)*1.1)
