from kit import *
from scenes import *
import atmosphere_and_sky as AS
G9 = 9.81
def spectrum(n, L, wind=9., wd=.6, seed=1, spread=4, cut=0.):
    """Phillips-style ocean spectrum: random waves whose sizes match the wind."""
    k = np.fft.fftfreq(n, L/n)*2*np.pi; kx, ky = np.meshgrid(k, k); kk = np.hypot(kx, ky); kk[0, 0] = 1; Lw = wind*wind/G9; c = (kx*np.cos(wd)+ky*np.sin(wd))/kk; P = np.exp(-1/(kk*Lw)**2)/kk**4*np.abs(c)**spread*np.where(c < 0, .1, 1)*np.exp(-(kk*.02)**2); P[0, 0] = 0; r = np.random.default_rng(seed); return (r.normal(size=(n, n))+1j*r.normal(size=(n, n)))*np.sqrt(P), kx, ky, kk
def fft_ocean(n=512, L=110., wind=9., amp=1., t=0., chop=1.15, seed=1):
    """Height, sideways pull, and fold amount (Jacobian) of an ocean tile at time t."""
    h0, kx, ky, kk = spectrum(n, L, wind, seed=seed); w = np.sqrt(G9*kk); f = h0*np.exp(1j*w*t)+np.conj(np.roll(h0[::-1, ::-1], 1, (0, 1)))*np.exp(-1j*w*t); I = lambda q: np.fft.ifft2(q).real*n*n; h = I(f); s = amp/h.std(); h = h*s; dx, dy = [-I(-1j*q/kk*f)*s*chop*-1 for q in (kx, ky)]; d = L/n; Jxx = 1+np.gradient(dx, d, axis=1); Jyy = 1+np.gradient(dy, d, axis=0); Jxy = np.gradient(dx, d, axis=0); return h, dx, dy, Jxx*Jyy-Jxy*Jxy
def warp(h, dx, dy, L, *extra):
    """Moves the grid sideways, then resamples it to a plain height tile."""
    n = h.shape[0]; X, Y = grid(n, n); x, y = X.copy(), Y.copy()
    for _i in range(6): x = X-ndi.map_coordinates(dx, [y, x], order=1, mode='grid-wrap')*n/L; y = Y-ndi.map_coordinates(dy, [y, x], order=1, mode='grid-wrap')*n/L
    return [ndi.map_coordinates(q, [y, x], order=1, mode='grid-wrap') for q in (h, *extra)]
def sea(h, L, foam=None, cam_=(0, 0, 5.5), pitch=-.13, sun=(.35, 1, .28), deep=(.004, .035, .05), scat=(.02, .20, .19), fres=True, mirror=None, w=W, hh=H, sky_e=.75, sunk=1., rough=.0, fov=1.05):
    """Draws a height tile as open water: marches each view ray to the surface, then shades it."""
    n = h.shape[0]; d = AS.rays(hh, w, fov, pitch); o = np.array(cam_, float); mx = h.max(); smp = lambda A, x, y: ndi.map_coordinates(A, [(y/L*n) % n, (x/L*n) % n], order=1, mode='grid-wrap'); dz = np.minimum(d[..., 2], -1e-4); t = (o[2]-mx)/-dz; far = d[..., 2] > -.004; t = np.where(far, 1500, np.minimum(t, 1500))
    for _i in range(64): P = o+d*t[..., None]; g = P[..., 2]-smp(h, P[..., 0], P[..., 1]); t = t+np.clip(g*.45/np.maximum(-dz, .22), -.01*t, .02*t+.3)*(~far)
    P = o+d*t[..., None]; e = L/n; k = np.clip(t*fov/w/e*1.3, .8, 60); lev = [ndi.gaussian_filter(h, s, mode='wrap') if s else h for s in (0, 2, 6, 16)]; nx = ny = 0; ll = np.interp(np.log2(k), [0, 1.5, 3, 4.5], [0, 1, 2, 3]); 
    for i, A in enumerate(lev): wt = np.clip(1-np.abs(ll-i), 0, 1); gy, gx = np.gradient(A, e); nx = nx-smp(gx, P[..., 0], P[..., 1])*wt; ny = ny-smp(gy, P[..., 0], P[..., 1])*wt
    N = np.stack([nx, ny, np.ones_like(nx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); s = np.array(sun, float); s /= np.linalg.norm(s); c = np.clip(-(d*N).sum(-1), 0.02, 1); F = .02+.98*(1-c)**5; R = d+2*c[..., None]*N; R[..., 2] = np.abs(R[..., 2])+.01; R /= np.linalg.norm(R, axis=-1, keepdims=True)
    if mirror is None: S, T, mu = AS.atmo(R[::3, ::3], s, 1., .8, 12, 4); S = fit(S.astype(np.float32), w, hh); bg, _T, bm = AS.atmo(d[::3, ::3], s, 1., .8, 14, 5); bg = fit(bg.astype(np.float32), w, hh)
    mu = (R @ s); mb = (d @ s); al = np.maximum(.0009, .00002*t); gl = np.exp((mu-1)/al)*.0011/al*sunk; S = S*sky_e+gl[..., None]*np.array([1., .85, .62])*18; H_ = np.clip((P[..., 2]+mx*.4)/(mx*1.6), 0, 1)
    body = np.array(deep)+np.array(scat)*(H_**1.6*np.clip(.35+.65*(d[..., :2]*s[:2]).sum(-1), 0, 1)*np.clip(1-N[..., 2]*.6, 0, 1)*1.5)[..., None]; F = F[..., None] if fres else np.full((*F.shape, 1), .5); o_ = body*(1-F)+S*F
    if foam is not None: a = smp(foam, P[..., 0], P[..., 1]); a = a*np.clip(1.4-t/260, 0, 1); o_ = mix(o_, np.array([.72, .78, .82])*(.55+.45*np.clip((N @ s), 0, 1))[..., None], np.clip(a, 0, 1)[..., None])
    a = np.exp(-t/900)[..., None]; hz = bg*sky_e; o_ = np.where(far[..., None], hz+smooth(.99972, .99988, mb)[..., None]*30*sunk, o_*a+hz*(1-a)); return o_, P, N, t
def ship(o, x=560, y=222, s=1.): return draw(o, f'<g transform="translate({x*476/714} {y*476/714}) scale({s})" fill="#14161c"><path d="M-22-4H22l-6 10h-32z"/><path d="M-1-4v-40h2v40z"/><path d="M3-42q20 14 14 34H3zM-3-38q-16 12-12 30h12z" fill="#2a2320"/></g>')
def gerst(n, L, N_, st, seed=2, t=0.):
    r = np.random.default_rng(seed); X, Y = np.meshgrid(np.arange(n)*L/n, np.arange(n)*L/n); h = dx = dy = 0
    for i in range(N_): m = max(1, round(3.2*1.42**i)); a = 1.45+r.uniform(-.6, .6); kx = 2*np.pi/L*round(m*np.cos(a)); ky = 2*np.pi/L*max(1, round(m*np.sin(a))); k = np.hypot(kx, ky); A = 2.9/k**1.0*.11*(1.05-.03*i); p = kx*X+ky*Y+r.uniform(0, 6.3)+np.sqrt(G9*k)*t; h = h+A*np.cos(p); dx = dx-st*A*kx/k*np.sin(p); dy = dy-st*A*ky/k*np.sin(p)
    return h, dx, dy
@anim('gerstner-waves', 'A sailboat on a swell, cut open from the side', 'Sine wave: water only moves up and down', 'Gerstner wave: water circles, crests sharpen', dur=3, fps=12)
def _(g, t):
    L = 238.; k = 2*np.pi/L; A = 30; w = 2*np.pi/3; q = 1 if g else 0; e = lambda z: np.exp(k*z*.9); X = np.linspace(-80, 556, 320); ph = lambda x: k*x-w*t; pt = lambda x, z: (x-q*A*e(z)*np.sin(ph(x)), 150+ -z-A*e(z)*np.cos(ph(x))); P_ = [pt(x, 0) for x in X]
    o = '<defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#f3d9a8"/><stop offset="1" stop-color="#8fb6c9"/></linearGradient><linearGradient id="b" x2="0" y2="1"><stop stop-color="#2f8f98"/><stop offset="1" stop-color="#0b2f42"/></linearGradient></defs><rect width="476" height="300" fill="url(#a)"/><circle cx="392" cy="52" r="20" fill="#fff4d6"/>'
    x0 = 238.; bx, by = pt(x0, 0); sl = -np.degrees(np.arctan2(A*k*np.sin(ph(x0))*-1, 1-q*A*k*np.cos(ph(x0))*.9))*1.; o += f'<g transform="translate({bx:.1f} {by:.1f}) rotate({-sl*-1:.1f}) scale(1.15)"><path d="M-30-7H34l-10 16h-46z" fill="#7a2f26"/><path d="M-1-8v-66h3v66z" fill="#3a2a20"/><path d="M4-72q28 26 18 58H4zM-3-66q-20 20-16 50h16z" fill="#fbf3e2"/></g>'
    o += '<path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P_)+'L556 300H-80z" fill="url(#b)" fill-opacity=".93"/><path d="M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in P_)+'" fill="none" stroke="#dff5f2" stroke-width="3.5"/>'
    for z in (-26, -62, -98):
        for x in range(-40, 530, 52): a, b = pt(x, z); c = f'<ellipse cx="{x}" cy="{150-z}" rx="{A*e(z)*q:.1f}" ry="{A*e(z):.1f}"' if g else ''; o += (c+' fill="none" stroke="#bfe9ea" stroke-opacity=".35"/>' if g else f'<path d="M{x} {150-z-A*e(z):.1f}v{2*A*e(z):.1f}" stroke="#bfe9ea" stroke-opacity=".35"/>')+f'<circle cx="{a:.1f}" cy="{b:.1f}" r="3.6" fill="#ffe08a"/>'
    return svg(o, W, 450)[..., :3]
@still('fft-ocean', 'Open sea in a fresh breeze', 'Six waves: a pattern the eye spots at once', 'FFT ocean: thousands of waves from wind data')
def _(g):
    L = 110.
    if g: h, dx, dy, J = fft_ocean(L=L, amp=.62); h, J = warp(h, dx, dy, L, J); foam = smooth(np.percentile(J, 4), np.percentile(J, .6), J)
    else: h, dx, dy = gerst(512, L, 6, .9, 5); h, = warp(h, dx, dy, L); h = (h-h.mean())/h.std()*.62; foam = None
    return ship(view(sea(h, L, foam, cam_=(0, 0, 13), pitch=-.26, sunk=.35)[0], 1.1, .05), 560, 138, .7)
@still('whitecaps', 'The same storm sea, with and without foam', 'No foam: heavy seas look like melted plastic', 'Foam where crests fold over themselves')
def _(g):
    L = 130.; h, dx, dy, J = fft_ocean(L=L, amp=1.35, wind=14., chop=1.35, seed=4); old = fft_ocean(L=L, amp=1.35, wind=14., chop=1.35, seed=4, t=-1.1)[3]; h, J, O = warp(h, dx, dy, L, J, old); n = noise(512, 512, 7, 2, 4, True); p = lambda q: np.percentile(J, q); f = np.clip(smooth(p(9), p(1), J)+.4*smooth(p(6), p(.6), O), 0, 1)*(.45+.9*n)*smooth(.34, .56, noise(512, 512, 3, 9, 2, True)); return view(sea(h, L, f if g else None, cam_=(0, 0, 8), pitch=-.16, sun=(-.6, 1, .5), deep=(.006, .03, .04), scat=(.03, .15, .15), sunk=.12)[0], 1.0, .03)
@still('water-fresnel', 'A calm bay at sunset', 'One reflection strength: water like tinted foil', 'Fresnel: clear by your feet, mirror far away')
def _(g):
    L = 60.; h, dx, dy, J = fft_ocean(L=L, amp=.05, wind=4.5, seed=3); o, P, N, t = sea(h, L, None, cam_=(0, 0, 1.7), pitch=-.20, sun=(.15, 1, .10), fres=g, deep=(.0, .0, .0), scat=(0, 0, 0)); st = AS_bed(P[..., 0]+N[..., 0]*2.4, P[..., 1]+N[..., 1]*2.4); D = 1.1+.10*P[..., 1]; F = .02+.98*(1-np.clip(1.7/np.maximum(t, 1.7), 0.02, 1))**5; k = (np.exp(-D[..., None]*np.array([.55, .16, .12])*1.5)*(1-F[..., None])*(t < 900)[..., None]) if g else (np.exp(-D[..., None]*np.array([.55, .16, .12])*1.5)*.5*(t < 900)[..., None]); return view(o+st*k*.75, 1.25, .1)
def AS_bed(x, y, s=36.):
    """Sand and pebbles on the sea floor, by world position."""
    if 'bed' not in BG:
        import materials_and_surfaces as MS; a, c = MS.cobbles(900, 900, 46, 6); r = np.random.default_rng(3); k = noise(900, 900, 120, 3, 3); m = smooth(.44, .60, k)[..., None]; n = noise(900, 900, 3, 4)[..., None]; sand = np.array([.62, .50, .32])*(.82+.3*n)*(.9+.2*np.sin(grid(900, 900)[1]/7+5*noise(900, 900, 80, 2)))[..., None]; BG['bed'] = mix(sand, MS.relief(a, c*np.array([.9, .95, 1.])*1.2, (-.6, -.4, .6), 16), m)
    return sample(BG['bed'], (x*s) % 899, (y*s) % 899, mode='grid-wrap')
BG = {}
def cove(depth_k=1., refr=1., refl=True, foam='line', caus=True, t=0., clar=1., absorb=(.62, .13, .10), h=H, waves=.05):
    """A shallow beach seen from a low cliff: sand and rocks under clear water. All math, no 3D model."""
    d = AS.rays(h, W, 1.05, -.62); o = np.array([0, 0, 5.2]); sl = .115; y0 = 5.2; bed = lambda x, y: (y0+.9*np.sin(x*.55)+.45*np.sin(x*1.3+1)-y)*sl
    r = np.random.default_rng(12); RK = [(x, y, q) for x, y, q in ((-2.6, 7.2, .85), (-3.6, 8.0, 1.2), (2.9, 8.6, 1.0), (.4, 11.4, 1.3), (4.6, 12.6, 1.6), (-5.5, 12., 1.7), (-1.2, 9.2, .42), (1.6, 7.0, .36), (3.7, 6.6, .3))]
    def zb(x, y):
        z = np.minimum(bed(x, y), .62+.03*(y0-y))
        for a, b, q in RK: e = np.hypot(x-a, (y-b)*1.1)/q*(1+.13*np.sin(5*np.arctan2(y-b, x-a)+a)); z = np.maximum(z, np.where(e < 1.2, -abs(b-y0)*sl-.1+q*.85*np.sqrt(np.clip(1-(e/1.2)**2.4, 0, 1)), -99))
        return z
    def trace(P, D, n=70, st=.16):
        s = np.zeros(P.shape[:2]); hit = np.zeros(P.shape[:2], bool)
        for _i in range(n): Q = P+D*s[..., None]; g = Q[..., 2]-zb(Q[..., 0], Q[..., 1]); hit |= g < .004; s = s+np.where(hit, 0, np.clip(g*.55, .004, .6))
        return P+D*s[..., None], s
    def ground_(Q):
        x, y = Q[..., 0], Q[..., 1]; z = zb(x, y); e = .02; n = np.stack([zb(x-e, y)-zb(x+e, y), zb(x, y-e)-zb(x, y+e), np.full(x.shape, 2*e)], -1); n /= np.linalg.norm(n, axis=-1, keepdims=True); rock = z > np.minimum(bed(x, y), .62+.03*(y0-y))+.012; q = AS_bed(x, y, 60)[..., :1]/.5; sand = np.array([.66, .53, .35])*(.86+.2*noise_xy(x, y, 9., 3)+.10*noise_xy(x, y, 40., 5))[..., None]; rk = np.array([.20, .18, .165])*(.6+.9*noise_xy(x+z, y+z, 6., 7)+.3*noise_xy(x, y+z*2, 25., 5))[..., None]; s = np.array([-.55, -.25, .8]); s /= np.linalg.norm(s); wet = smooth(.16, .03, z)[..., None]; c = np.where(rock[..., None], rk, sand)*(1-.42*wet); l = np.clip((n @ s), 0, 1)[..., None]*np.array([1.25, 1.12, .92])+np.array([.30, .36, .46]); return c*l, z
    Q, s0 = trace(np.broadcast_to(o, d.shape)+d*3.5, d); c, z = ground_(Q); tw = -o[2]/np.minimum(d[..., 2], -1e-3); P = o+d*tw[..., None]; x, y = P[..., 0], P[..., 1]; sh = t*2*np.pi; wv = lambda f, a, k, p: (f*np.cos(a), f*np.sin(a), k, p); nx = ny = 0; ht = 0
    for f, a, k, p in ((3.1, 1.3, 1, 0), (4.7, 1.9, 1, 2), (6.3, 1.0, 2, 4), (9.1, 1.6, 2, 1), (13.7, 2.3, 3, 3), (17.3, .7, 3, 5)): ph = f*(np.cos(a)*x+np.sin(a)*y)+1.4*noise_xy(x, y, .7, 3)*3+sh*k+p; nx = nx-np.cos(ph)*waves*1.1; ny = ny-np.cos(ph)*waves*1.6*np.sin(a); ht = ht+np.sin(ph)/f
    N = np.stack([nx, ny, np.ones_like(nx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); eta = 1/1.33 if refr else 1.; co = -(d*N).sum(-1); k = np.sqrt(np.maximum(1-eta*eta*(1-co*co), 0)); D = eta*d+(eta*co-k)[..., None]*N if refr else d; U, su = trace(P, D); cu, zu = ground_(U); dep = np.maximum(-zu, 0)
    if caus:
        a, b = U[..., 0], U[..., 1]; w1 = 0
        for i in range(3): A, B = a*2.1*(1+.3*i)+1.6*np.sin(b*1.7*(1+.2*i)+sh+i*2), b*2.1*(1+.3*i)+1.6*np.sin(a*1.9*(1+.2*i)-sh+i); w1 = w1+1/(.10+np.abs(np.sin(A)+np.cos(B)))
        cu = cu*(1+np.clip((w1/3-1.9)*.28, -.14, 1.1)*np.clip(dep*2.2, 0, 1)*np.exp(-dep*.7))[..., None]
    T = np.exp(-np.array(absorb)*depth_k*(su+dep)[..., None]) if depth_k else np.full((*su.shape, 3), .55); body = np.array([.010, .16, .19]); wt = cu*T+body*(1-T) if depth_k else cu*.42+np.array([.03, .26, .38])*.58
    c1 = np.clip(co, 0, 1); F = .02+.98*(1-c1)**5; R = d+2*co[..., None]*N; sk = mix(np.array([.75, .86, .95]), np.array([.22, .42, .75]), np.clip(R[..., 2:]*1.1, 0, 1)); ss = np.array([-.35, .75, .56]); ss /= np.linalg.norm(ss); gl = np.exp(((R @ ss)-1)/.0016)[..., None]*5; wt = wt*(1-F[..., None])+(sk*1.1+gl)*F[..., None]*(1 if refl else 0)
    zz = zb(x, y); shore = -zz
    if foam:
        n = noise_xy(x, y, 5., 9)*.6+noise_xy(x, y, 14., 4)*.4; sw = .05*np.sin(sh); l1 = smooth(.13+sw, .02, shore)*smooth(.30, .55, n+.3*smooth(.09, .0, shore)); l2 = np.exp(-((shore-.24-.05*np.sin(sh+1)-.06*(noise_xy(x, y, 1.2, 2)-.5))/.022)**2)*smooth(.38, .6, n)*.8; wt = mix(wt, np.array([.93, .96, .97])*1.02, np.clip(l1+l2, 0, 1)[..., None])
    isw = (tw > 0) & (Q[..., 2] < 0) | (np.linalg.norm(Q-o, axis=-1) > tw+.0) & (tw > 0); return np.where(isw[..., None], wt, c)
@still('depth-based-water-color', 'A sandy cove from a low cliff', 'One flat tint: the sea floor has no depth', 'Depth color: clear at the edge, teal, then deep')
def _(g): return view(cove(depth_k=1. if g else 0), .82, .02)
@still('water-refraction', 'A tiled bath with rippling water', 'No bending: the tiles look dry under blue film', 'Refraction: every ripple bends the tile lines')
def _(g):
    d = AS.rays(H, W, 1.0, -.78); o = np.array([0, 0, 4.4]); P = o+d*(-4.4/d[..., 2:]); x, y = P[..., 0], P[..., 1]; nx = ny = 0
    for f, a, k in ((2.2, 1.2, .9), (3.3, 2.0, .8), (4.9, .6, .7), (7.1, 1.7, .5), (10.3, 2.6, .35)): ph = f*(np.cos(a)*x+np.sin(a)*y)+a*7+1.2*noise_xy(x, y, 1.1, 5); nx = nx-np.cos(ph)*k*np.cos(a); ny = ny-np.cos(ph)*k*np.sin(a)
    N = np.stack([nx*.11, ny*.11, np.ones_like(nx)], -1); N /= np.linalg.norm(N, axis=-1, keepdims=True); co = -(d*N).sum(-1); e = 1/1.33; k = np.sqrt(1-e*e*(1-co*co)); D = e*d+(e*co-k)[..., None]*N if g else d; Q = P+D*(1.15/-D[..., 2:]); u, v = Q[..., 0]*2.2, Q[..., 1]*2.2; fu, fv = u % 1, v % 1; iu, iv = np.floor(u), np.floor(v); h = np.sin(iu*127.1+iv*311.7)*43758.5; h = h-np.floor(h); star = np.abs(((u/4) % 1)-.5)+np.abs(((v/4) % 1)-.5); c = np.where((star < .26)[..., None], np.array([.78, .45, .10]), np.where((star < .40)[..., None], np.array([.92, .90, .82]), np.array([.05, .32, .46])))*(.82+.3*h)[..., None]; gr = np.minimum(np.minimum(fu, 1-fu), np.minimum(fv, 1-fv)) < .045; c = np.where(gr[..., None], np.array([.62, .66, .64]), c)
    q = 0
    for i in range(3): A = Q[..., 0]*2.3*(1+.3*i)+1.6*np.sin(Q[..., 1]*1.9+i*2); B = Q[..., 1]*2.3*(1+.3*i)+1.6*np.sin(Q[..., 0]*2.1+i); q = q+1/(.10+np.abs(np.sin(A)+np.cos(B)))
    c = c*(1+np.clip((q/3-1.9)*.26, -.15, 1.2))[..., None]*np.array([.60, .92, .97]); F = .02+.98*(1-np.clip(co, 0, 1))**5; R = d+2*co[..., None]*N; w_ = (np.abs((R[..., 0]*2.4+.2) % 1-.5) < .3)*(R[..., 1] > .55); c = c*(1-F)[..., None]+F[..., None]*(np.array([.5, .62, .7])+w_[..., None]*np.array([4., 3.8, 3.4])); return view(c, 1.05, .04)
@still('shoreline-foam', 'The waterline on a calm beach', 'No foam: water cuts the sand like a knife', 'Shoreline foam: broken white bands at the edge')
def _(g): return view(cove(foam='line' if g else None), .82, .02)
@anim('shoreline-waves', 'Small waves on a beach', 'Frozen edge: only the texture slides', 'Swash: water runs up the sand and drains back', dur=3, fps=8)
def _(g, t):
    x, y = grid(300, 476); T = 3.; ph = 2*np.pi*t/T; X, Y = x/60, (300-y)/60; k = .18*np.sin(X*1.7)+.10*np.sin(X*3.9+1); e = 2.1+k+(.55*np.sin(ph)+.08*np.sin(X*2.3+ph) if g else 0); mx = 2.1+k-.62 if g else e; n = noise(300, 476, 5, 3, 3); sand = np.array([.80, .66, .45])*(.88+.22*n)[..., None]; wet = smooth(mx-.05, mx+.10, Y)*(smooth(0, 1, .5) if False else 1); dr = (.55+.45*np.sin(ph+.9)) if g else 0; c = sand*(1-.40*wet*(1 if g else 0))[..., None]; c = c+wet[..., None]*np.array([.16, .22, .28])*(.55*dr if g else 0); D = np.maximum(Y-e, 0); d = np.exp(-D[..., None]*np.array([1.5, .42, .34])); w = c*d+np.array([.02, .30, .36])*(1-d); s = noise(300, 476, 26, 5, 3); rp = smooth(.52, .60, np.sin(Y*9-(ph if g else ph)*2+7*s)*.5+.5)*.09; w = w+rp[..., None]; f = noise(300, 476, 7, 8, 3); f1 = smooth(.16+.10*np.cos(ph)*(1 if g else 0), .0, np.abs(Y-e-.06))*smooth(.30, .52, f+.18); r2 = e+.55+.45*(((t/T) % 1) if g else 0)+.12*np.sin(X*2.7); f2 = np.exp(-((Y-r2)/.05)**2)*smooth(.4, .55, f)*(np.sin(np.pi*((t/T) % 1)) if g else .6); o = np.where((Y > e)[..., None], w, c); o = mix(o, np.array([.96, .98, .99]), np.clip(f1+f2, 0, 1)[..., None]); return fit(srgb(o).astype(np.float32), W, 450)
@still('underwater-fog', 'A sunken temple, seen while diving', 'Blue tint only: like air through colored glass', 'Underwater fog: red fades first, far turns dark')
def _(g):
    r = LG_(); D = np.minimum(np.linalg.norm(r['pos']-np.array([.9, -4.6, 1.5]), axis=-1, keepdims=True), 30); sk = r['z'] > 5000; c = r['rgb']; x, y = grid()
    if not g: return view(c*np.array([.28, .62, 1.15]), 1.1)
    dn = np.maximum(9-r['pos'][..., 2:], 0); c = np.where(sk, 0, c)*np.exp(-np.array([.26, .055, .042])*(D+dn*.45)); up = smooth(540, 0, y)[..., None]; wb = mix(np.array([.004, .045, .075]), np.array([.03, .26, .33]), up**1.5); a = 1-np.exp(-np.array([.16, .13, .115])*D); p = r['pos']; q = 0
    for i in range(3): A = p[..., 0]*1.5*(1+.3*i)+1.4*np.sin(p[..., 1]*1.3+i); B = p[..., 1]*1.5*(1+.3*i)+1.4*np.sin(p[..., 0]*1.2+i*2)+p[..., 2]; q = q+1/(.12+np.abs(np.sin(A)+np.cos(B)))
    c = c*(1+np.clip((q/3-1.7)*.5, -.2, 2)*np.clip(r['normal'][..., 2]+.25, 0, 1)*(~sk[..., 0]))[..., None]*2.4; u = (x-430)/(y+190); sh = (noise(1, 900, 34, 3, 3)[0][np.clip((u*420+450), 0, 899).astype(int)]); ray = smooth(.42, .8, sh)*smooth(470, 0, y); return view(c*(1-a)+wb*a+ray[..., None]*np.array([.03, .15, .16])*np.clip(D/12, .2, 1), 1.55)
def LG_(): import lighting; return lighting.RU()
def fl_tex(): return noise(300, 476, 9, 5, 4, False)
@anim('flow-map', 'A stream passing three rocks', 'Scrolling texture: water slides through the rocks', 'Flow map: the current parts around each rock', dur=2, fps=8, colors=72)
def _(g, t):
    x, y = grid(300, 476); RK = ((150, 130, 34), (285, 205, 28), (330, 88, 24)); U = 62.; u = np.full(x.shape, U); v = np.zeros(x.shape)
    if g:
        for a, b, R in RK: X, Y = x-a, y-b; r2 = np.maximum(X*X+Y*Y, R*R*.95); u = u-U*R*R*(X*X-Y*Y)/r2**2; v = v-U*R*R*2*X*Y/r2**2; wk = np.exp(-(Y/(R*.8))**2)*smooth(0, R*2, X)*np.exp(-np.maximum(X, 0)/(R*3.2)); u = u*(1-.62*wk)
    if 'ft' not in BG: a = noise(512, 512, 26, 3, 4, True); s = noise(512, 512, 10, 8, 3, True); BG['ft'] = np.stack([a, s], -1).astype(np.float32)
    T = 2.; ft = BG['ft']; S = lambda p, o: sample(ft, ((x-u*T*.5*p)*.55+o) % 512, ((y-v*T*.5*p)*1.5+o*1.7) % 512, mode='grid-wrap')
    if g: p0, p1 = (t/T*2) % 1, (t/T*2+.5) % 1; w = np.abs(2*p0-1); q = S(p0, 0)*(1-w)+S(p1, 130)*w; q = (q-.5)*1.25+.5
    else: q = sample(ft, (x-t/T*512/.55*.5)*.55*2 % 512 if False else ((x*.55-t/T*512*.25) % 512), (y*1.5) % 512, mode='grid-wrap'); 
    if not g: q = sample(ft, (x*.55+(-t/T*512)*.125) % 512, (y*1.5) % 512, mode='grid-wrap')
    c = mix(np.array([.02, .14, .16]), np.array([.10, .36, .36]), q[..., :1]); hl = smooth(.60, .74, q[..., 1]*.5+q[..., 0]*.5); c = c+hl[..., None]*np.array([.42, .5, .5]); sp = np.hypot(u, v)/U
    for a, b, R in RK:
        X, Y = x-a, y-b; d = np.hypot(X, Y*1.05)*(1+.07*np.sin(np.arctan2(Y, X)*5+a))
        if g: fo = (np.exp(-((d-R-3)/4.)**2)*(X < R*.5)+np.exp(-((np.abs(Y)-R*.75-.06*X)/4)**2)*(X > 0)*np.exp(-X/(R*2.6))*.85)*smooth(.38, .56, q[..., 1]); c = mix(c, np.array([.9, .95, .95]), np.clip(fo, 0, 1)[..., None])
        m = smooth(R+1, R-1, d); rk = np.array([.27, .25, .22])*(.55+.8*np.clip((-X*.5-Y*.8)/R*.5+.5, 0, 1)+.5*(noise(300, 476, 6, int(a), 3)-.5))[..., None]; sh = smooth(R+9, R, np.hypot(X-5, Y-7))*.4; c = mix(c*(1-sh)[..., None], rk, m[..., None])
    return fit(srgb(c).astype(np.float32), W, 450)
@anim('ripples', 'Rain on a dark pond with a floating leaf', 'Still texture: rain has no effect on the water', 'Ripples: each drop sends rings that cross', dur=2, fps=12)
def _(g, t):
    x, y = grid(300, 476); r = np.random.default_rng(5); T = 2.; pz = 1/(1-.55*(1-y/300)); X = (x-238)*pz; Y = (y-150)*pz*1.9; h = .8*noise(300, 476, 40, 3, 2) if not g else .5*noise(300, 476, 40, 3, 2)
    if g:
        for i in range(26): a, b, p = r.uniform(-330, 330), r.uniform(-420, 300), r.random(); ph = (t/T+p) % 1; R = 5+128*ph; d = np.hypot(X-a, Y-b); h = h+2.1*np.exp(-((d-R)/7)**2)*np.cos((d-R)*.42)*(1-ph)**1.5*min(1, ph*12)
    gy, gx = np.gradient(ndi.gaussian_filter(h, .8)); k = 210 if g else 60; sx, sy = x+gx*k, y+gy*k*.9
    if 'pond' not in BG: BG['pond'] = lin(svg('<defs><linearGradient id="p" x2="0" y2="1"><stop stop-color="#d8dcc8"/><stop offset=".55" stop-color="#6f8a7e"/><stop offset="1" stop-color="#16302f"/></linearGradient></defs><rect width="476" height="300" fill="url(#p)"/>'+''.join(f'<path d="M{q} 0l{w_} 0-{w_*.2:.0f} {hh} -{w_*.6:.0f} 0z" fill="#22382f" fill-opacity=".85"/>' for q, w_, hh in ((20, 26, 210), (92, 14, 160), (150, 34, 240), (262, 12, 150), (318, 28, 220), (392, 16, 180), (436, 30, 250))), 476, 300)[..., :3])
    c = sample(BG['pond'], sx, sy); c = c+np.clip(-gy*3.2, 0, 1)[..., None]*np.array([.5, .55, .5])*(1 if g else 0); o = fit(srgb(c).astype(np.float32), W, 450); b = 3*np.sin(2*np.pi*t/T) if g else 0; return draw(o, f'<g transform="translate({210+b*.4:.1f} {196+b*.5:.1f}) rotate({-14+b})"><path d="M-34 0Q-8-19 34-3Q0 16-34 0z" fill="#c8662a"/><path d="M-44 2L30-2M-14 0l8-8M0-1l9-8M-12 0l9 6M4-1l9 6" stroke="#7d3513" stroke-width="1.4" fill="none"/></g>')
