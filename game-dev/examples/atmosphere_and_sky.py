from kit import *
from scenes import *
import lighting as LG
VAL = lambda: shot('val', lambda: valley(), ALL)
VCAM = np.array([2.5, -9, 3.4])
def rays(h, w, fov=1.1, pitch=.22):
    """Unit view directions for a camera looking along +y, tilted up by pitch."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); X = (x-w/2+.5)/w*fov; Y = (h/2-y-.5)/w*fov; d = np.stack([X, np.cos(pitch)-Y*np.sin(pitch), np.sin(pitch)+Y*np.cos(pitch)], -1); return d/np.linalg.norm(d, axis=-1, keepdims=True)
def atmo(d, s, ray=1., mie=1., n=20, m=8):
    """Single scattering through an Earth-like atmosphere. d: view directions, s: sun direction."""
    R, A = 6360., 6420.; bR = np.array([5.8e-3, 13.5e-3, 33.1e-3])*ray; bM = 4e-3*mie; o = np.array([0, 0, R+.2]); mu = (d @ s); far = lambda P, D: (lambda b: -b+np.sqrt(np.maximum(b*b-((P*P).sum(-1)-A*A), 0)))((P*D).sum(-1))
    T = far(np.broadcast_to(o, d.shape), d); ds = T/n; tR = tM = 0; SR = SM = 0; g = .76
    for i in range(n):
        P = o+d*((i+.5)*ds)[..., None]; h = np.maximum(np.linalg.norm(P, axis=-1)-R, 0); hR, hM = np.exp(-h/8)*ds, np.exp(-h/1.2)*ds; tR = tR+hR; tM = tM+hM; L = far(P, np.broadcast_to(s, P.shape)); dl = L/m; lR = lM = 0
        for j in range(m): q = P+s*((j+.5)*dl)[..., None]; hh = np.linalg.norm(q, axis=-1)-R; lR = lR+np.exp(-np.maximum(hh, -2)/8)*dl; lM = lM+np.exp(-np.maximum(hh, -2)/1.2)*dl
        a = np.exp(-(bR*(tR+lR)[..., None]+1.1*bM*(tM+lM)[..., None])); SR = SR+a*hR[..., None]; SM = SM+a*hM[..., None]
    return 22*(SR*bR*(3/(16*np.pi)*(1+mu*mu))[..., None]+SM*bM*(3/(8*np.pi)*((1-g*g)*(1+mu*mu))/((2+g*g)*np.maximum(1+g*g-2*g*mu, 1e-4)**1.5))[..., None]), np.exp(-(bR*tR[..., None]+1.1*bM*tM[..., None])), mu
def hills(o, c=(.012, .012, .02), y0=430, lay=3, tint=None):
    """Dark ridges with pines at the bottom of a sky picture (linear light)."""
    x = np.arange(W); Y = np.arange(H)[:, None]
    for k in range(lay):
        h = y0+k*34-46*noise(1, W, 170-40*k, 20+k, 3)[0]+8*noise(1, W, 14, 30+k, 2)[0]
        if k == lay-1:
            r = np.random.default_rng(4)
            for p in r.uniform(0, W, 46): s = r.uniform(18, 52); h = np.minimum(h, h[int(p)]-s+np.abs(x-p)*3.4+5*((np.abs(x-p)*.9) % 3)/3)
        m = np.clip(Y-h, 0, 1)[..., None]; f = (lay-1-k)/lay; o = mix(o, np.array(c)+(tint if tint is not None else 0)*f*.5, m)
    return o
@still('rayleigh-scattering', 'The sky over a forest at sunset', 'Fixed blue sky: the hour of day never shows', 'Rayleigh: long light paths lose blue, leave red')
def _(g):
    d = rays(180, 238, 1.25, .27); s = np.array([.12, 1, .035]); s /= np.linalg.norm(s); L, T, mu = atmo(d, s); S0 = np.array([.12, 1., 1.0]); S0 /= np.linalg.norm(S0)
    if not g: L, _t, _m = atmo(d, S0, 1., .3); L = L*.55
    L = fit(L.astype(np.float32)); mu = fit(mu[..., None].astype(np.float32))[..., 0]; T = fit(T.astype(np.float32)); sun = smooth(.99955, .9998, mu)[..., None]*(T*60 if g else 9); return view(hills(L+sun, tint=np.array([.35, .16, .12]) if g else np.array([.12, .2, .34])), 1.9 if g else 1.1, .1)
@still('mie-scattering', 'A hazy afternoon sky, looking toward the sun', 'No haze term: the sun is a dot in clean blue', 'Mie: dust and droplets glow around the sun')
def _(g):
    d = rays(180, 238, 1.25, .3); s = np.array([.18, 1, .34]); s /= np.linalg.norm(s); L, T, mu = atmo(d, s, 1., 2.6 if g else 0.); L = fit(L.astype(np.float32)); mu = fit(mu[..., None].astype(np.float32))[..., 0]; return view(hills(L+smooth(.99965, .99985, mu)[..., None]*40, tint=np.array([.4, .42, .42]) if g else np.array([.1, .17, .3])), .62, .1)
def dist(r): return np.where(r['z'] < 5000, np.linalg.norm(r['pos']-VCAM, axis=-1, keepdims=True), 1e5)
@still('aerial-perspective', 'A mountain valley, 2 to 400 meters away', 'No air: far peaks are as dark as near trees', 'Aerial perspective: distance fades to sky blue')
def _(g):
    r = VAL(); D = dist(r); sk = D > 9e4; c = r['rgb']
    if g: t = np.exp(-D/np.array([210., 165., 120.])*1.0); c = np.where(sk, c, c*t+np.array([.30, .44, .66])*(1-t)*1.15)
    return view(c, 1.)
@still('height-fog', 'The valley at dawn', 'Even fog: peaks and valley floor fade alike', 'Height fog: thick by the lake, clear above it')
def _(g):
    r = VAL(); D = np.minimum(dist(r), 900); p = r['pos']; sk = r['z'] > 5000; d = np.where(sk, 0, p-VCAM)/np.maximum(D, 1e-3); vz = np.where(sk, .25, d[..., 2:]); 
    if g: b, h0, k = .30, -1.0, 1/3.2; q = k*vz*D; q = np.where(np.abs(q) < 1e-4, 1e-4, q); tau = .055*np.exp(-(VCAM[2]-h0)*k)*3.2*D*(1-np.exp(-q))/q
    else: tau = np.where(sk, .75, .0085*D)
    a = 1-np.exp(-np.clip(tau, 0, 20)); return view(r['rgb']*(1-a)+a*np.array([.80, .74, .70]), .95)
@still('fog-color-matching', 'The valley in light fog', 'Neutral gray fog: hills look cut out of the sky', 'Fog takes the sky color: hills melt into it')
def _(g):
    r = VAL(); D = dist(r); sk = D > 9e4; x, y = grid(); c = r['rgb']; hz = c[190:215].mean((0, 1)) if True else 0; row = np.median(np.where(sk, c, np.nan)[:150], axis=0) if False else 0; sx = ndi.gaussian_filter1d(c[60:90].mean(0), 40, axis=0)[None]*np.array([1.05, 1.03, 1.0]); a = 1-np.exp(-(D/95)**1.15); q = np.array([.17, .17, .17]) if not g else sx*np.ones_like(c); base = c
    if g: base = np.where(sk, c, c)
    return view(np.where(sk, mix(c, q, (smooth(-60, 240, y)*.0)[..., None]) , c*(1-a)+q*a), 1.)
NE = [((-1.0, 4.4, 2.95), (1., .06, .16), 3.0), ((1.3, 3.2, 2.85), (1., .55, .10), 1.6), ((.95, 7., 3.2), (.05, .55, 1.), 3.6), ((.1, 12.6, 7.6), (.35, .10, 1.), 7.), ((-1.5, 1.2, 1.35), (1., .72, .42), .5), ((-1.5, 3., 1.35), (1., .72, .42), .6), ((1.6, 2.4, 1.35), (.4, .7, 1.), .5), ((1.6, 7.2, 1.35), (1., .72, .42), .8)]
@still('volumetric-fog', 'A neon alley on a foggy night', 'Flat fog: one gray veil, lamps do not affect it', 'Volumetric fog: each sign lights the air near it')
def _(g):
    r = LG.AL(); o = np.array([0, -2.6, 1.25]); D = np.minimum(np.linalg.norm(r['pos']-o, axis=-1), 24); d = (r['pos']-o)/np.linalg.norm(r['pos']-o, axis=-1, keepdims=True); a = np.exp(-.055*D)[..., None]; f = 0
    if g:
        for p, c, k in NE: q = np.array(p)-o; t0 = (d*q).sum(-1); h = np.sqrt(np.maximum((q*q).sum(-1)-t0*t0, .012)); f = f+(np.arctan((D-t0)/h)-np.arctan(-t0/h))[..., None]/h[..., None]*np.array(c)*k*.016
    else: f = (1-a)*np.array([.115, .115, .12])
    return view(r['rgb']*a+f, 1.25)
CC = dict(loc=(1.9, -4.4, 1.5), target=(-.7, 5, 1.9), lens=26)
def chapel(power=9.):
    """A dark stone chapel with tall windows on the left and benches."""
    reset('#8fb4e6', .10); st = lambda ax: brick('#7a6f60', '#9c9080', '#4c453b', s=.7, bw=1.1, rh=.5, ms=.012, axes=ax); w = st('yz'); box((0, 5, -.05), (7, 24, .1), stone('#4f4a42', '#7b7466'), bevel=0); box((0, 5, 6.3), (7, 24, .3), wood('#2a1a0f', '#54361f', axis=1), bevel=0); box((3.2, 5, 3.1), (.4, 24, 6.4), w, bevel=0); box((0, 13, 3.1), (7, .4, 6.4), st('xz'), bevel=0); box((0, -6.8, 3.1), (7, .4, 6.4), w, bevel=0)
    box((-3.2, 5, .75), (.5, 24, 1.5), w, bevel=0); box((-3.2, 5, 5.5), (.5, 24, 1.6), w, bevel=0); ys = [-6+2.6*i for i in range(9)]; [box((-3.2, y, 3.1), (.5, 1.35, 3.4), w, bevel=.02) for y in ys]; [box((0, y, 5.95), (6.4, .3, .4), wood('#1f130a', '#432a17'), bevel=.02) for y in ys]
    for y in (1.2, 3., 4.8, 6.6, 8.4):
        for x in (-1.75, 1.5): m = wood('#3a2413', '#74492a'); box((x, y, .46), (2., .42, .07), m); box((x, y+.22, .78), (2., .06, .5), m); [box((x+q*.95, y, .4), (.08, .46, .8), m) for q in (-1, 1)]
    lathe((0, 11.4, 0), [(1e-3, 0), (.9, 0), (.9, .1), (.7, .15), (.6, 1.0), (.8, 1.1), (1e-3, 1.12)], stone('#a29682', '#d2c7b0')); person((-.15, 7.2, 0), 1.78, rot=math.pi); light('SUN', Vector(sun_dir(36, -78))*30, (0, 0, 0), power, '#ffe2b4', .5); cam(**CC)
CRY = lambda: shot('chapel', lambda: chapel(), ALL)
def shafts(n, jit, seed=2):
    r = CRY(); o = np.array(CC['loc']); z, P = light_map('chapel', lambda: chapel(), 36, -78, (0, 4, 2.5), 26, 1024); D = np.minimum(np.linalg.norm(r['pos']-o, axis=-1), 19); d = (r['pos']-o)/np.linalg.norm(r['pos']-o, axis=-1, keepdims=True); j = jit if jit is not None else .5; s = 0
    for i in range(n): t = (i+j)/n*D; s = s+shadow(z, P(o+d*t[..., None]), .05)*np.exp(-.02*t)
    return s/n*D, D
@still('god-rays', 'Morning sun in a stone chapel', 'Even haze: the air has no shape', 'God rays: windows cut the light into beams')
def _(g):
    r = CRY(); q = np.random.default_rng(1).random((H, W)); s, D = shafts(56, q); s = ndi.gaussian_filter(s, 1.3); D = np.minimum(D, 19); s = s if g else D*s.mean()/D.mean(); return view(r['rgb']*np.exp(-.03*D)[..., None]*.85+s[..., None]*np.array([1., .74, .44])*.07, 1.7)
def bn():
    import ray_tracing as RT; return np.tile(RT.blue_noise(), (6, 7))[:H, :W]
@still('ray-march-jitter', 'The same beams with only 8 steps per ray', 'Even steps: beams break into hard slices', 'Jittered start and blur: 8 steps look smooth')
def _(g):
    r = CRY(); s, D = shafts(8, bn() if g else None)
    if g: s = atrous(np.repeat(s[..., None], 3, -1).astype(np.float32), r['normal'], r['pos'], 4)[..., 0] if False else ndi.gaussian_filter(s, 4.)
    return view(r['rgb']*np.exp(-.03*np.minimum(D, 19))[..., None]*.85+s[..., None]*np.array([1., .74, .44])*.07, 1.7)

def vol3(n=96, beta=1.9, seed=1):
    """A tiling 3D noise block, values spread evenly from 0 to 1."""
    f = f'{CACHE}/vol{n}-{beta}-{seed}.npy'
    if os.path.exists(f): return np.load(f)
    k = np.fft.fftfreq(n)*n; kk = np.sqrt(k[:, None, None]**2+k[None, :, None]**2+k[None, None, :]**2); kk[0, 0, 0] = 1; a = np.fft.ifftn(np.fft.fftn(np.random.default_rng(seed).normal(size=(n, n, n)))*np.where(kk >= 1.9, kk**-beta, 0)).real; v = (np.argsort(np.argsort(a.ravel()))/a.size).reshape(n, n, n).astype(np.float32); np.save(f, v); return v
def clouds(s, light=True, phase=True, detail=True, cover=.56, pitch=.24, sunc=(1., .93, .82), h=270, w=357, steps=56, seed=1, eros=.42, soft=False):
    """Marches rays through a cloud layer 1.4 to 3.2 km up. Returns (light, how much sky shows through)."""
    V = vol3(seed=seed); V = ndi.gaussian_filter(V, 2.6, mode='wrap') if soft else V; V = np.clip((V-V.mean())/V.std()*.29+.5, 0, 1); V2 = vol3(64, 1.2, 7); d = rays(h, w, 1.25, pitch); s = np.array(s, float); s /= np.linalg.norm(s); smp = lambda A, P, L: ndi.map_coordinates(A, [(P[..., i]/L*A.shape[0]) % A.shape[0] for i in range(3)], order=1, mode='grid-wrap'); lo, hi = 1.4, 3.2
    def den(P, full=True):
        t = np.clip((P[..., 2]-lo)/(hi-lo), 0, 1); pr = smooth(0, .12, t)*(1-smooth(.35, 1., t)); q = smp(V, P*np.array([1, 1, 1.35]), 9.5); c = q*pr-(1-cover); c = np.clip(c/cover*1.6, 0, 1)
        if detail and full: c = np.clip(c-eros*(1-c)*smp(V2, P, .75), 0, 1)
        return c*((P[..., 2] > lo) & (P[..., 2] < hi))
    dz = np.maximum(d[..., 2], .03); t0 = lo/dz; t1 = np.minimum(hi/dz, t0+9); ds = (t1-t0)/steps; T = np.ones((h, w)); Lr = np.zeros((h, w, 3)); mu = d @ s; hg = lambda g: (1-g*g)/(1+g*g-2*g*mu)**1.5; ph = (.55*hg(.8)*.9+.45*hg(-.15)) if phase else np.ones_like(mu); jt = np.random.default_rng(3).random((h, w)); amb = np.array([.34, .46, .66])
    for i in range(steps):
        P = d*(t0+(i+jt)*ds)[..., None]; c = den(P); m = (c > .002) & (T > .02)
        if not m.any(): continue
        q = P[m]; od = 0
        if light:
            for j in range(6): od = od+den(q+s*(.06*(j+.5)*(1+j*.5)), j < 2)*.06*(1+j*.5)
        sig = 11.; a = np.exp(-c[m]*sig*ds[m]); li = np.exp(-sig*od*.8)+.18*np.exp(-sig*od*.12) if light else np.ones(len(q)); hz = np.clip((q[:, 2]-lo)/(hi-lo), 0, 1); Lr[m] += (T[m]*(1-a))[:, None]*(li[:, None]*ph[m][:, None]*np.array(sunc)*1.9+amb*(.35+.6*hz)[:, None]*(1 if light else 1.1)); T[m] *= a
    f = np.exp(-np.clip(t0-3, 0, 99)*.055)[..., None]; return fit((Lr*f).astype(np.float32)), fit((1-(1-T)[..., None]*f).astype(np.float32))
def skybg(s, e=.5): L, T, mu = atmo(rays(180, 238, 1.25, .24), np.array(s)/np.linalg.norm(s), 1., .5); return fit(L.astype(np.float32))*e
@still('volumetric-clouds', 'Afternoon clouds over a forest', 'Painted layer: flat stains, no light or depth', 'Volumetric: lit tops, dark bases, real depth')
def _(g):
    s = (-.75, .35, .62); b = skybg(s, .6)
    if g: L, T = clouds(s); return view(hills(b*T+L, tint=np.array([.12, .2, .32])), .82, .04)
    d = rays(H, W, 1.25, .24); P = d*(1.6/np.maximum(d[..., 2:], .03)); n = vol3(); q = ndi.map_coordinates(n[:, :, 20], [(P[..., 1]*10) % 96, (P[..., 0]*10) % 96], order=1, mode='grid-wrap'); a = smooth(.5, .8, q)*np.exp(-np.clip(P[..., 1]-4, 0, 99)*.08); return view(hills(mix(b, np.array([.95, .97, 1.]), a[..., None]*.9), tint=np.array([.12, .2, .32])), .82, .04)
@still('cloud-erosion', 'One cloud bank, shaped two ways', 'Large noise only: smooth, melted blobs', 'Detail erosion: edges break into fine billows')
def _(g): s = (-.75, .35, .62); L, T = clouds(s, detail=g, cover=.46 if not g else .60, pitch=.34, seed=5, eros=1.1, steps=80, soft=True); return view(hills(skybg(s, .6)*T+L, tint=np.array([.12, .2, .32])), .82, .04)
@still('silver-lining', 'Storm clouds in front of a low sun', 'Light scatters evenly: gray, lifeless edges', 'Forward scattering: thin edges near the sun blaze')
def _(g): s = (.1, 1, .34); L, T = clouds(s, phase=g, cover=.62, pitch=.27, sunc=(1., .80, .55), seed=9); return view(hills(skybg(s, .8)*T+L, tint=np.array([.3, .25, .25])), .62, .12)
@still('star-field', 'A clear night over a pine forest', 'Same-size random dots: looks like spilled salt', 'Few bright, many faint, and a Milky Way band')
def _(g):
    x, y = grid(); sk = mix(np.array([.012, .020, .042]), np.array([.03, .05, .075]), smooth(0, 440, y)[..., None]); r = np.random.default_rng(5); o = np.zeros((H, W, 3))
    if not g:
        for a, b in zip(r.integers(3, W-3, 420), r.integers(3, H-3, 420)): o[b-1:b+2, a-1:a+2] = .7
        return view(hills(sk+o, (.004, .005, .01)), 1.1, .0)
    u = (x-W*.5)*.80+(y-H*.35)*.60; v = -(x-W*.5)*.60+(y-H*.35)*.80; band = np.exp(-(v/(78+30*np.sin(u/150)))**2); n = noise(H, W, 120, 8, 6); n2 = noise(H, W, 60, 11, 6); dust = smooth(.5, .66, n2)*np.exp(-((v+10)/34)**2); mw = band*(.45+1.1*n)*(1-.85*dust); sk = sk+mw[..., None]*np.array([.10, .105, .135])*.75+(np.exp(-(((x-W*.62)/90)**2+((y-H*.5)/70)**2))*mw)[..., None]*np.array([.16, .10, .06])*.6
    N_ = 9000; X, Y = r.uniform(0, W-1, N_), r.uniform(0, H-1, N_); keep = r.random(N_) < .25+.75*band[Y.astype(int), X.astype(int)]; X, Y = X[keep], Y[keep]; fl = .012*(r.random(len(X))+1e-4)**(-1/1.35); fl = np.minimum(fl, 9); T = r.uniform(0, 1, len(X)); C_ = np.where((T < .2)[:, None], [1., .72, .5], np.where((T > .7)[:, None], [.68, .8, 1.], [1., .97, .93])); im = np.zeros((H, W, 3)); fx, fy = X % 1, Y % 1; iy, ix = Y.astype(int), X.astype(int)
    for dy, wy in ((0, 1-fy), (1, fy)):
        for dx, wx in ((0, 1-fx), (1, fx)): np.add.at(im, (np.minimum(iy+dy, H-1), np.minimum(ix+dx, W-1)), C_*(fl*wx*wy)[:, None])
    return view(hills(sk+blur(im, .55)*2.6, (.004, .005, .01), tint=np.array([.01, .016, .03])), 1.25, .10)
@still('moonlight', 'The valley and its cabin at night', 'Day image darkened: just an underexposed photo', 'Moonlight: cool, low color, warm window, stars')
def _(g):
    r = VAL(); c = r['rgb']; sk = r['z'] > 5000; x, y = grid()
    if not g: return view(c*.11, 1., .0)
    e = r['emit']; b = c-e; b = mix(lum(b), b, .35)*np.array([.42, .66, 1.12])*.42; D = np.minimum(dist(r), 900); a = 1-np.exp(-D/330); b = b*(1-a)+a*np.array([.018, .035, .075]); q = np.random.default_rng(2); st = np.zeros((H, W, 3)); X, Y = q.integers(0, W, 700), q.integers(0, 260, 700); st[Y, X] = (.05*(q.random(700)+.001)**-.8)[:, None]*np.array([.8, .9, 1.]); d = np.hypot(x-560, y-62); mo = smooth(25, 23, d)*(.8+.3*noise(H, W, 14, 3, 3)); sky_ = np.array([.014, .028, .062])+blur(np.minimum(st, 2), .6)*.8+mo[..., None]*np.array([1.5, 1.6, 1.7])+np.exp(-d/70)[..., None]*np.array([.03, .05, .09]); return view(np.where(sk, sky_, b+e*1.1), 1.5, .12)
def blade(x, y, h, b): return f'<path d="M{x-1.6:.1f} {y}Q{x+b*.3:.1f} {y-h*.6:.1f} {x+b:.1f} {y-h*(1-abs(b)/h*.25):.1f}Q{x+b*.35+1.5:.1f} {y-h*.55:.1f} {x+1.8:.1f} {y}z"/>'
@anim('wind-system', 'A farm on a windy day', 'Every element moves on its own: no wind is felt', 'One wind: gust, flag, smoke, and grass agree', dur=4, fps=10, colors=64)
def _(g, t):
    T = 4.; w = 2*np.pi/T; gust = lambda x: .55+.45*np.sin(w*t*1-(x/476)*3.0) if g else 0; r = np.random.default_rng(3)
    o = '<defs><linearGradient id="s" x2="0" y2="1"><stop stop-color="#7fa6c9"/><stop offset="1" stop-color="#e3dccb"/></linearGradient></defs><rect width="476" height="300" fill="url(#s)"/><path d="M0 210q110-46 230-12t246-20v122H0z" fill="#9aa86a"/>'
    for i, cx in enumerate((60, 210, 380)): dx = ((t/T+i*.33) % 1)*(476+160)-80 if g else cx+(26*np.sin(w*t+i*2)); o += f'<g fill="#fff" fill-opacity=".75" transform="translate({dx:.1f} {46+i*17})"><ellipse rx="44" ry="12"/><ellipse cx="-12" cy="-9" rx="22" ry="13"/><ellipse cx="14" cy="-6" rx="18" ry="10"/></g>'
    o += '<path d="M150 206v-58l48-30 48 30v58z" fill="#a8473a"/><path d="M142 152l56-36 56 36-7 8-49-31-49 31z" fill="#4a2f28"/><rect x="184" y="166" width="28" height="40" fill="#5a2a22"/><rect x="216" y="112" width="13" height="26" fill="#6d5a50"/>'
    for i in range(14):
        a = ((i/14+t/T*2) % 1); gx = gust(222); bx = 222+a*170*(.5+gx*.5)*(a**.4) if g else 222-a*60*(1 if i % 2 else -1)*np.sin(w*t+i)*.6; o += f'<circle cx="{bx:.1f}" cy="{110-a*(46 if g else 96):.1f}" r="{5+a*17:.1f}" fill="#f4f0ea" fill-opacity="{.62*(1-a):.2f}"/>'
    P_ = [(350+u*70, 92+(u*(9*np.sin(u*7-w*t*4)*(gust(350)+.35)+20*(1-gust(350)))) if g else 92+u*(8*np.sin(u*6+w*t*2)+34)) for u in np.linspace(0, 1, 14)]; P_ = [(350+(x-350)*(1 if g else -.75), y) for x, y in P_]; o += '<path d="M350 88V216" stroke="#5d534a" stroke-width="4"/>'+'<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P_)+'L'+'L'.join(f'{x:.1f} {y+34:.1f}' for x, y in P_[::-1])+'z" fill="#d9a321"/>'
    for i in range(2): x0 = (292, 440)[i]; b = (gust(x0)*13 if g else (9 if i else -9)*np.sin(w*t*(1+i)+i)); o += f'<path d="M{x0-3} 214q0-30 {b*.4:.1f}-50h5q-1 24 3 50z" fill="#5a4130"/><ellipse cx="{x0+b:.1f}" cy="146" rx="{25+b*.15:.1f}" ry="31" fill="#55753b"/><ellipse cx="{x0+b*1.35-6:.1f}" cy="134" rx="17" ry="17" fill="#6d8f49"/>'
    o += '<g fill="#6f8a3c">'
    for x, k in zip(r.uniform(-8, 484, 330), r.random(330)): y = 226+k*78; h = 20+k*26; b = (gust(x)*h*.75+1.5*np.sin(w*t*3+x)) if g else h*.35*np.sin(w*t*r.integers(1, 3)+r.uniform(0, 6)); o += blade(x, y, h, b)
    return svg(o+'</g>', W, 450)[..., :3]
def streaks(n, L, wd, ang, seed, op, col_='#dfe9ff'): r = np.random.default_rng(seed); return [(x, y, L*q, wd, ang, op, col_) for x, y, q in zip(r.uniform(-40, 516, n), r.uniform(0, 1, n), r.uniform(.8, 1.2, n))]
@anim('layered-rain', 'A neon alley in the rain', 'One layer of thick lines: scratches on glass', 'Three depths, thin streaks, splashes, sign glow', dur=1.2, fps=15)
def _(g, t):
    r = LG.AL(); key = '_bg'
    if not hasattr(_, key) if False else 'rain' not in BG: BG['rain'] = view(r['rgb']*.95+(.02 if True else 0)*np.array([.5, .6, .9]), 1.3)[40:490]; BG['glow'] = np.clip(blur(BG['rain'], 26)*1.7+.12, 0, 1)
    o = BG['rain']; T = 1.2; s = ''
    if not g:
        for x, y, L, w_, a, op, c in streaks(60, 46, 2.4, 0, 1, .7): yy = ((y+t/T) % 1)*(300+60)-50; s += f'<path d="M{x:.0f} {yy:.0f}v{L:.0f}" stroke="#fff" stroke-width="2.4" stroke-opacity=".62"/>'
        return draw(o, s)
    for k, (n, L, w_, op, v) in enumerate(((330, 13, .6, .34, 2), (130, 32, .95, .42, 3), (34, 74, 1.7, .34, 4))):
        for x, y, l, *_q in streaks(n, L, w_, 0, 10+k, op): yy = ((y+v*t/T) % 1)*(300+100)-80; s += f'<path d="M{x-yy*.09:.1f} {yy:.1f}l{-l*.09:.1f} {l:.1f}" stroke="#fff" stroke-width="{w_}" stroke-opacity="{op}"/>'
    a = svg(s, W, 450)[..., 3:]; o = np.clip(o+a*BG['glow']*1.25, 0, 1); q = np.random.default_rng(8); s = ''
    for i in range(70):
        ph = (q.random()+t/T*2) % 1; y = 168+132*q.random()**.8; x = 238+(q.random()-.5)*2*(24+(y-150)*1.5); k = (y-130)/110
        if ph < .38: p = ph/.38; s += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{9*k*p+1:.1f}" ry="{3*k*p+.4:.1f}" fill="none" stroke="#e6efff" stroke-opacity="{.75*(1-p):.2f}"/><path d="M{x:.0f} {y:.0f}l{-3*k:.1f} {-7*k*p:.1f}M{x:.0f} {y:.0f}l{3.4*k:.1f} {-6*k*p:.1f}" stroke="#e6efff" stroke-opacity="{.6*(1-p):.2f}"/>'
    return draw(o, s)
BG = {}
@anim('layered-snowfall', 'Snow falling on a cabin in the pines', 'Same size, straight down: falling dots', 'Near flakes big and fast, far ones small, drifting', dur=4, fps=10)
def _(g, t):
    if 'snow' not in BG: r = VAL(); c = r['rgb']-r['emit']; up = smooth(.35, .75, r['normal'][..., 2:]); sk = r['z'] > 5000; L = lum(r['dd']+r['di']); c = np.where(sk, np.array([.42, .47, .54]), mix(lum(c)*np.array([.8, .92, 1.1]), L*.22+np.array([.16, .19, .24]), up*.85)); a = 1-np.exp(-np.minimum(dist(r), 900)/120); BG['snow'] = view(c*(1-a)+a*np.array([.42, .47, .54])+r['emit'], 1.25)[50:500]
    r = np.random.default_rng(4); T = 4.; s = ''
    if not g:
        for x, y in zip(r.uniform(0, 476, 110), r.random(110)): s += f'<circle cx="{x:.0f}" cy="{((y+t/T) % 1)*306-3:.1f}" r="2.6" fill="#fff"/>'
        return draw(BG['snow'], s)
    for n, R, v, op, dr in ((330, .9, 1, .75, 16), (110, 2.0, 2, .9, 30), (20, 5.2, 3, .55, 60)):
        for x, y, p in zip(r.uniform(-40, 516, n), r.random(n), r.uniform(0, 6.28, n)): u = (y+v*t/T) % 1; s += f'<circle cx="{x+dr*(u-.5)+R*4*np.sin(2*np.pi*v*t/T+p):.1f}" cy="{u*320-10:.1f}" r="{R*(.7+.6*((p*7) % 1)):.1f}" fill="#fff" fill-opacity="{op}"/>'
    return draw(BG['snow'], s)
@anim('dust-motes', 'A sunbeam in an old tavern', 'Empty beam: the air feels like a vacuum', 'Dust motes: slow specks light up in the beam', dur=4, fps=10)
def _(g, t):
    if 'dust' not in BG:
        p = svg('<path d="M88 62L118 60L186 262L72 290z" fill="#fff"/>')[..., 3:]; p = blur(p, 9)[75:525]; BG['beam'] = p; BG['dust'] = view(LG.SUN()['rgb']*4.2+LG.LAMP()['rgb']*1., 1.)[75:525]
    o = np.clip(BG['dust']+BG['beam']*np.array([1., .72, .42])*.17, 0, 1)
    if not g: return o
    r = np.random.default_rng(6); T = 4.; s = ''
    for i in range(230): x, y, p, q = r.uniform(50, 215), r.uniform(-20, 250), r.uniform(0, 6.28), r.integers(1, 3); X = x+9*np.sin(2*np.pi*t/T+p); Y = y+7*np.cos(2*np.pi*q*t/T/1+p*2); R = .5+1.5*r.random()**4; s += f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="{R:.2f}" fill="#fff" fill-opacity="{.45+.5*np.sin(2*np.pi*q*t/T+p*3)**2:.2f}"/>'
    return np.clip(o+svg(s, W, 450)[..., 3:]*BG['beam']*np.array([1., .86, .6])*1.1, 0, 1)
@anim('heat-shimmer', 'A desert highway at noon', 'Still air: a cool, crisp morning', 'Heat shimmer: the horizon wobbles and mirrors', dur=2, fps=12)
def _(g, t):
    if 'road' not in BG:
        a = svg('''<defs><linearGradient id="k" x2="0" y2="1"><stop stop-color="#3f7fc0"/><stop offset="1" stop-color="#dbe6e4"/></linearGradient><linearGradient id="d" x2="0" y2="1"><stop stop-color="#e2bd86"/><stop offset="1" stop-color="#c08a4e"/></linearGradient></defs><rect width="476" height="150" fill="url(#k)"/><path d="M0 140l54-34 40 14 62-38 50 30 44-16 60 34 58-26 50 22 58-20v44H0z" fill="#a9876c"/><path d="M0 140l54-34 6 34zM156 82l20 58h-60zM318 104l16 36h-44z" fill="#8f6d58"/><rect y="140" width="476" height="160" fill="url(#d)"/><path d="M231 140h14L400 300H76z" fill="#55514f"/><path d="M237 140h2l8 160h-18z" fill="#e8c65a"/><path d="M214 146l5-1M262 146l-5-1" stroke="#fff"/>'''+''.join(f'<g transform="translate({x} {y}) scale({s})" fill="#4f7043"><rect x="-4" y="-44" width="8" height="46" rx="4"/><path d="M-4-20h-11v-14" stroke="#4f7043" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M4-14h11v-16" stroke="#4f7043" stroke-width="6" fill="none" stroke-linecap="round"/></g>' for x, y, s in ((66, 214, 1.1), (424, 196, .9), (330, 160, .45), (150, 164, .5)))+'<g transform="translate(238 143)"><rect x="-9" y="-11" width="18" height="11" rx="2" fill="#b8352b"/><rect x="-7" y="-10" width="14" height="5" fill="#dfeaf2"/><circle cx="-5" cy="-2" r="1.6" fill="#fff6c8"/><circle cx="5" cy="-2" r="1.6" fill="#fff6c8"/></g>', W, 450)[..., :3]; BG['road'] = a
    a = BG['road']; 
    if not g: return a
    x, y = grid(450, W); hz = 214.; w = np.exp(-((y-hz)/46)**2)*(y > 90); ph = 2*np.pi*t/2; n = lambda f, k, s: np.sin(y*f+k*ph+2.2*np.sin(x*.021*s+k*ph)); dx = w*(1.5*n(.42, -2, 1)+1.0*n(.83, -3, 1.7)); dy = w*(1.0*n(.37, -2, 1.3)); m = smooth(hz+1, hz+4, y)*smooth(hz+30+3*np.sin(x*.05+ph), hz+16, y)*smooth(170, 60, np.abs(x-W/2)); b = sample(a, x+dx, y+dy); f = sample(a, x+dx*1.8, 2*hz-y+dy*2-2); return mix(b, f, (m*.72)[..., None])
@still('weather-transition', 'A storm rolling in, as settings over 60 seconds', 'Everything flips at once: weather like a switch', 'Staged: clouds, then wind, then rain, then puddles')
def _(g):
    o = '<rect width="476" height="360" fill="#141b29"/>'; T = [('Clouds', '#a9b7cc', 0, 18), ('Wind', '#7fd1c7', 6, 24), ('Rain', '#5aa9ff', 18, 34), ('Puddles', '#c58bff', 26, 58)]
    for i in range(5): x = 104+i*88; o += f'<path d="M{x} 40V318" stroke="#2c3750"/><text x="{x}" y="342" fill="#93a1ba" font-size="14" text-anchor="middle">{i*15} s</text>'
    for i, (n, c, a, b) in enumerate(T):
        y = 104+i*70
        if not g: a, b = 14.6, 15
        X = lambda s: 104+s*88/15; P_ = [(X(s), y-52*smooth(a, b, np.float64(s))) for s in np.linspace(0, 60, 121)]; o += f'<text x="16" y="{y-8}" fill="#e8ecf4" font-weight="600">{n}</text><path d="M104 {y}H456" stroke="#3a4763"/><path d="M'+'L'.join(f'{p:.1f} {q:.1f}' for p, q in P_)+f'L456 {y}H104z" fill="{c}" fill-opacity=".28"/><path d="M'+'L'.join(f'{p:.1f} {q:.1f}' for p, q in P_)+f'" fill="none" stroke="{c}" stroke-width="3.5"/>'
    return svg(o)[..., :3]

def deepwood():
    """A traveler among tall trunks, 7 m away. The forest goes on for 90 m."""
    import random; r = random.Random(12); reset('#c9d6d8', .9); bk = [stone(a, b, 1.2, .95) for a, b in (('#2e2721', '#5a4d40'), ('#3a3028', '#66594a'), ('#27231f', '#4d443a'))]; gr = mat('#3d4a26', .95, nodes=lambda g: dict(base=g.mix(nz(g, .9, 8, .7), '#2b3a1c', '#6b5a2e'), bump=nz(g, 7, 8, .7)), bs=.9)
    heightfield(lambda X, Y: .35*np.sin(X*.23+Y*.11)*np.cos(Y*.17)*np.clip((np.abs(X)+np.maximum(Y-8, 0)*.3)/6, 0, 1), -60, 60, -6, 100, 260, gr); P = []
    while len(P) < 210:
        y = 3.2+86*r.random()**1.35; x = r.uniform(-1, 1)*(3.+y*.62)
        if abs(x) < .9+.035*y and y < 30 or any((x-a)**2+(y-b)**2 < 1.9 for a, b in P): continue
        P.append((x, y)); R = r.uniform(.16, .38); o = lathe((x, y, -.4), [(R*1.5, 0), (R*1.08, .55), (R*.95, 2.), (R*.72, 18)], r.choice(bk), 20); o.rotation_euler = (r.uniform(-.03, .03), r.uniform(-.04, .04), r.uniform(0, 6))
        if y < 45 and r.random() < .7:
            for _ in range(3): a, z = r.uniform(0, 6.28), r.uniform(3.2, 8); b = cyl((x+.5*math.cos(a), y+.5*math.sin(a), z), .025, 1.0, bk[0], 8); b.rotation_euler = (0, 1.25, a)
    person((0, 7.0, 0), 1.75, rot=.35, cape='#b3161f'); light('SUN', (-3, -2, 8), (0, 0, 0), 1.1, '#fff2dc', .25); cam((0, 0, 1.55), (0, 8, 2.05), 38)
@still('depth-fog', 'A traveler in a forest 90 meters deep', 'Fog from 0 m: the traveler fades too', 'Fog from 8 m: clear hero, trees fade in layers')
def _(g):
    r = shot('deepwood', deepwood, ('z', 'pos'), spp=40); D = np.where(r['z'] < 5000, np.linalg.norm(r['pos']-np.array([0, 0, 1.55]), axis=-1, keepdims=True), 1e5); a = np.clip((D-8)/(62-8), 0, 1)**.62 if g else np.clip(D/20, 0, 1)**.62; return view(r['rgb']*(1-a)+a*np.array([.60, .68, .69]), 1., .03)
