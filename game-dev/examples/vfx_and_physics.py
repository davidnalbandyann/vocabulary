from flat import *
import functools
from animation_and_characters import verlet
NIGHT = f'<defs>{lg("nt", "#101626", "#2a2f45")}</defs><rect width="476" height="360" fill="url(#nt)"/>'
def field2(n, xs, ys, rs, al, cols):
    """Draws soft round sprites in order. Returns premultiplied color and alpha."""
def puff(n=96, seed=1, det=5):
    y, x = np.mgrid[-1:1:n*1j, -1:1:n*1j]; r = np.hypot(x, y); q = noise(n, n, n/4, seed, det); return np.clip(smooth(1.0, .15, r+(q-.5)*1.1)*1.0, 0, 1).astype(np.float32), (np.clip(.62-.42*y-.2*x+(q-.5)*1.3, .05, 1.2)).astype(np.float32)
def stamp(im, sp, x, y, s, rot=0, col=(1, 1, 1), a=1., shade=None, add=False):
    """Blends one sprite, scaled to s pixels wide, onto a linear image."""
    s = max(int(s), 2); al, sh = sp; al = ndi.rotate(al, rot, reshape=False, order=1) if rot else al; f = lambda q: np.asarray(Image.fromarray(q).resize((s, s), Image.BILINEAR)); al, sh = f(al), f(sh); X, Y = int(x-s/2), int(y-s/2); x0, y0, x1, y1 = max(X, 0), max(Y, 0), min(X+s, im.shape[1]), min(Y+s, im.shape[0])
    if x1 <= x0 or y1 <= y0: return
    A = (al[y0-Y:y1-Y, x0-X:x1-X]*a)[..., None]; C = np.array(col)*(sh[y0-Y:y1-Y, x0-X:x1-X][..., None] if shade is None else 1); p = im[y0:y1, x0:x1]; p[:] = p+C*A if add else p*(1-A)+C*A

def camp(): return svg(NIGHT+''.join(pine(x, 300, h, '#1a2a2a', '#142021') for x, h in ((30, 190), (92, 150), (400, 170), (452, 210), (350, 120)))+'<path d="M0 292q240-16 476 0v70H0z" fill="#2a2a26"/>'+line(196, 318, 282, 300, '#4a3020', 14)+line(196, 300, 282, 318, '#5d3d28', 14)+''.join(rock_(x) for x in (178, 300, 206, 274, 240)), W, H)[..., :3]
def rock_(x): return f'<ellipse cx="{x}" cy="{326-abs(x-238)*.05:.0f}" rx="13" ry="8" fill="#6b665e"/>'
@anim('particle-system', 'A campfire at night', 'One particle type: orange balls floating up', 'Flames, embers, and smoke, each with its own life', h=450, dur=2, fps=12, colors=128)
def _(g, t):
    T = 2.; im = lin(camp()[60:510]).astype(np.float32); X, Y = grid(450, W); fl = 1+.12*math.sin(t*math.pi*5)+.08*math.sin(t*math.pi*9); r = np.random.default_rng(3); oy = -60
    if not g:
        o = ''
        for i in range(26): p, x = (t/T+r.random()) % 1, r.uniform(-28, 28); o += circ(238+x, (306-40)-p*150, 8, '#ff8a2a', 1-p)
        return draw(srgb(im), o)
    glow_ = np.exp(-np.hypot((X-357)/1.35, Y-(455+oy))/170)[..., None]; im = im*(1+glow_*np.array([9, 4.2, 1.6])*fl)+glow_*np.array([.05, .02, .005]); sp = [puff(96, k, 3) for k in range(4)]
    for i in range(9): p, x, k = (t/T+r.random()) % 1, r.normal(0, 14), r.integers(0, 4); stamp(im, sp[k], 357+x*1.5+p*46, 330+oy-p*280, 60+p*190, i*40, (.10, .095, .10), .34*min(p*5, 1)*(1-p))
    for i in range(46): p, x, k = (t/T*2+r.random()) % 1, r.normal(0, 19), r.integers(0, 4); q = 1-p; c = mix(np.array([1.6, .16, .02]), np.array([2.6, 1.5, .45]), max(0, q-abs(x)/50)); stamp(im, sp[k], 357+x*1.5*(q**.7)+6*math.sin(p*7+i), 452+oy-p*(165-abs(x)*2.4), 26+66*q*min(1, p*6+.4), i*50+p*90, c, .34*min(p*8, 1)*q**.5, 1, True)
    o = ''
    for i in range(20): p, x, h = (t/T+r.random()) % 1, r.uniform(-26, 26), r.uniform(.6, 1.2); o += circ(238+x+22*math.sin(p*6+i)*p, 262-p*230*h, 1.9*(1-p*.6), '#ffc06a', (1-p)**.7)
    return draw(srgb(np.clip(bloom(im, .12, .8, (4, 14, 34)), 0, 1)), o)
@still('gpu-particles', 'Code that moves 200,000 snowflakes', 'CPU loop: 200,000 updates sent every frame', 'Compute shader: data never leaves the GPU')
def _(g): return code('''# every frame, on the CPU
!for p in particles:        # 200,000
!    p.velocity.y -= 1.5 * dt
!    p.position += p.velocity * dt
!    if p.age > p.life:
!        respawn(p)

!gpu.upload(particles)      # 9.6 MB
gpu.draw_instanced(flake, 200000)''') if not g else code('''// compute shader, on the GPU
@workgroup_size(64)
fn update(@builtin(global_invocation_id)
          id: vec3u) {
+  var p = particles[id.x];
+  p.velocity.y -= 1.5 * dt;
+  p.position += p.velocity * dt;
+  if (p.age > p.life) { p = respawn(id.x); }
+  particles[id.x] = p;
}
// then draw straight from the buffer''')
def boom_frame(p, seed=2):
    """One frame of a painted-looking explosion, 0..1. Returns linear color and alpha."""
    n = 220; y, x = np.mgrid[-1:1:n*1j, -1:1:n*1j]; r = np.hypot(x, y); e = 1-(1-p)**3; q = noise(n, n, 46, seed, 5); q2 = noise(n, n, 20, seed+4, 4); R = .18+.66*e; d = R-r+(q-.5)*(.5+.5*p); al = smooth(0, .10, d)*smooth(1., .62, p+(q2-.5)*.75*p); heat = np.clip(1.25-p*1.9+(q2-.5)*.9+d*.35, 0, 1)[..., None]; sm = np.array([.10, .085, .08])*(.6+1.5*np.clip(.5-y*.5-x*.3+(q-.5)*1.8, 0, 1))[..., None]; fire = mix(np.array([1.1, .12, .02]), np.array([2.4, 1.6, .7]), smooth(.35, .95, heat)); return mix(sm, fire, smooth(.12, .5, heat)), al
@anim('flipbook-texture', 'An explosion made of one sprite', 'One still picture: it only grows and fades', 'Flipbook: 24 drawn frames play in order', dur=1.8, fps=14, colors=128)
def _(g, t):
    im = lin(svg(sky2('#7f9bb5', '#e6d3b5')+'<path d="M0 236q240-14 476 0v70H0z" fill="#7a6a4d"/>'+rect(330, 180, 70, 62, '#8a5a34', 3)+line(330, 180, 400, 242, '#5f3b20', 4)+rect(76, 200, 56, 44, '#5f6b78', 3), W, 450)[..., :3]).astype(np.float32); p = min(max(t-.12, 0)/1.35, 1)
    if t < .12: return srgb(im)
    if g: c, a = boom_frame(min(int(p*24)/24, .999)); s = 470
    else: c, a = boom_frame(.24); a = a*(1-p); s = 150+330*p
    s = int(s); f = lambda q: np.asarray(Image.fromarray(q.astype(np.float32)).resize((s, s), Image.BILINEAR)); a = f(a)[..., None]; c = np.stack([f(c[..., k]) for k in range(3)], -1); X, Y = 357-s//2, 262-s//2; y0, y1 = max(Y, 0), min(Y+s, 450); x0, x1 = max(X, 0), min(X+s, W); q = im[y0:y1, x0:x1]; A = a[y0-Y:y1-Y, x0-X:x1-X]; q[:] = q*(1-A)+c[y0-Y:y1-Y, x0-X:x1-X]*A; return srgb(np.clip(bloom(im, .08, 1., (6, 20)), 0, 1))
@still('soft-particles', 'Dust rolling through a ruined temple', 'Hard cut where each dust card meets the stone', 'Soft particles: dust fades out near surfaces')
def _(g):
    import lighting as LG; from scenes import view
    r = LG.RU(); z = r['z'][..., 0]; im = r['rgb'].copy()*1.2; rr = np.random.default_rng(5); cards = [(rr.uniform(-40, 754), 372+rr.uniform(-60, 60), d) for d in (13, 11, 9, 7.6, 6.4, 5.4, 4.6, 3.9)]; X, Y = grid()
    for i, (x, y, d) in enumerate(cards):
        for k in range(3):
            s = int(2100/d); al, sh = puff(96, i*3+k, 4); A = np.zeros((H, W), np.float32); B = A.copy(); t = np.zeros((H, W, 3), np.float32); cx = (x+k*300) % 900-90; stamp(t, (al, sh), cx, y+(9-d)*14, s, 0, (1, 0, 0), 1., 1); stamp(t, (np.ones_like(al), sh), cx, y+(9-d)*14, s, 0, (0, 1, 0), .0001, 1); A = t[..., 0]*.62; f = np.clip((z-d)/1.6, 0, 1) if g else (z > d).astype(np.float32); A = (A*f)[..., None]; im = im*(1-A)+np.array([.78, .60, .40])*(.75+.25*k/3)*A
    return view(im, 1., .03)
@still('particle-lighting', 'Smoke drifting past a lamp', 'Unlit smoke: gray fog, the lamp has no effect', 'Lit smoke: warm on the lamp side, dark behind')
def _(g):
    im = lin(svg(NIGHT+rect(0, 318, 476, 50, '#1b1e28')+rect(92, 120, 9, 200, '#0c0f16')+rect(78, 84, 37, 40, '#ffd9a0', 5)+path([(70, 84), (96, 62), (123, 84), (70, 84)], '#0c0f16')+''.join(rect(260+i*74, 190-(i*31 % 40), 60, 130+(i*31 % 40), '#141827') for i in range(3)), W, H)[..., :3]).astype(np.float32); X, Y = grid(); L = (144, 156); d = np.hypot(X-L[0], Y-L[1]); im = im+(np.exp(-d/70)*.35)[..., None]*np.array([1, .6, .25]); r = np.random.default_rng(4)
    P = sorted([(r.normal(420, 120), r.normal(300, 62), r.uniform(120, 230), r.integers(0, 9)) for _ in range(44)], key=lambda p: -p[0])
    for x, y, s, k in P:
        al, sh = puff(96, int(k), 5)
        if not g: stamp(im, (al, sh), x, y, s, 0, (.20, .20, .215), .20, 1); continue
        n = 96; yy, xx = np.mgrid[-1:1:n*1j, -1:1:n*1j]; q = np.hypot(x-L[0], y-L[1]); lx, ly = (L[0]-x)/q, (L[1]-y)/q; w = np.clip(.42+.62*(xx*lx+yy*ly)+(noise(n, n, 20, int(k), 4)-.5)*1.2, .0, 1.3); c = w*(2.2*math.exp(-q/150)); lit = np.stack([c*1.0+.016, c*.52+.018, c*.2+.028], -1); t = np.zeros((H, W, 3), np.float32); al2 = al*.26
        for ch in range(3): p = im[..., ch:ch+1]; stamp(p, (al2, lit[..., ch].astype(np.float32)), x, y, s, 0, (1,), 1.)
    return srgb(np.clip(bloom(im, .06, .9), 0, 1))
@still('premultiplied-alpha', 'A torch flame with smoke, in daylight', 'All additive: the smoke glows like a ghost', 'Premultiplied: flame adds light, smoke blocks')
def _(g):
    im = lin(svg(sky2('#7fb0d4', '#f1e4c6', 360)+'<path d="M0 262q240-18 476 0v100H0z" fill="#86a05c"/>'+pine(60, 268, 120)+pine(420, 266, 140)+path([(222, 250), (254, 250), (246, 352), (230, 352)], '#5f3b20')+rect(216, 236, 44, 18, '#3a3f49', 4), W, H)[..., :3]).astype(np.float32); r = np.random.default_rng(6)
    for i in range(34): p = r.random(); al, sh = puff(96, i % 7, 5); c = (.07, .065, .07); x = 357+p*70+r.normal(0, 14+p*26); y = 236-p*230; s = 70+p*120; stamp(im, (al, sh), x, y, s, i*37, c, .34*(1-p*.6), None if g else 1, not g) if g else stamp(im, (al, sh), x, y, s, i*37, (.42, .42, .44), .22*(1-p*.6), 1, True)
    for i in range(60): p = r.random(); al, sh = puff(96, i % 7, 3); x0 = r.normal(0, 13); q = 1-p; stamp(im, (al, sh), 357+x0*q, 350-p*130, 26+58*q, i*50, mix(np.array([1.5, .16, .02]), np.array([2.4, 1.4, .4]), max(0, q-abs(x0)/40)), .22, 1, True)
    return srgb(np.clip(bloom(im, .05, .95, (4, 14)), 0, 1))

@functools.lru_cache(None)
def fluid(T=2.4, fps=12, n=150, m=119):
    """Stable fluids: move smoke by a velocity field, add swirl, then remove any inflow or outflow."""
    dt = 4; N = int(T*fps); warm = 150; u = np.zeros((n, m)); v = u.copy(); d = u.copy(); yy, xx = np.mgrid[0:n, 0:m].astype(float); kx = np.fft.fftfreq(m)*2*np.pi; ky = np.fft.fftfreq(n)*2*np.pi; K = kx[None]**2+ky[:, None]**2; K[0, 0] = 1; out = []
    adv = lambda q: ndi.map_coordinates(q, [yy-v, xx-u], order=1, mode='constant')
    for s in range(warm+N*dt//2):
        a = s*.13; src = np.exp(-(((xx-m*.40)/5)**2+((yy-n*.93)/4)**2)); d = np.minimum(d+src*.5, 1.4); v = v-src*.34-d*.030; u = u+src*.05*math.sin(a)+.0016*(1-yy/n)+.0
        w = np.gradient(v, axis=1)-np.gradient(u, axis=0); ab = abs(w); gy, gx = np.gradient(ab); l = np.hypot(gx, gy)+1e-5; u = u+.24*(gy/l)*w; v = v-.24*(gx/l)*w
        U, V = np.fft.fft2(u), np.fft.fft2(v); D = (1j*kx[None]*U+1j*ky[:, None]*V); u = np.real(np.fft.ifft2(U+1j*kx[None]*D/K)); v = np.real(np.fft.ifft2(V+1j*ky[:, None]*D/K)); u, v, d = adv(u)*.997, adv(v)*.997, adv(d)*.994
        if s >= warm and (s-warm) % 2 == 0: out.append(d.copy())
    return out
@anim('fluid-simulation', 'Smoke from a cottage chimney', 'Scrolling noise: smoke slides up like wallpaper', 'Simulated: hot smoke rolls, curls, and spreads', dur=2.4, fps=12, colors=72)
def _(g, t):
    im = lin(svg(sky2('#5d7fa3', '#e9c9a4')+'<path d="M0 270q240-18 476 0v40H0z" fill="#59653e"/>'+pine(30, 280, 120, '#3f5a48', '#334b3c')+pine(440, 280, 150, '#3f5a48', '#334b3c')+path([(80, 300), (80, 268), (300, 268), (300, 300)], '#7d4a36')+path([(64, 272), (190, 216), (316, 272)], '#4a3028')+rect(174, 196, 32, 50, '#6d5a50')+rect(168, 190, 44, 10, '#57473f'), W, 450)[..., :3]).astype(np.float32)
    if g:
        F = fluid(); N = 29; k = min(int(round(t*12)), len(F)-1); a = F[k]; b = F[k-29] if k >= 29 else a; d = a; q = fit(d[..., None].astype(np.float32), int(119*3.9), int(150*3.9), Image.BICUBIC)[..., 0]; A = np.zeros((450, W), np.float32); X0 = 285-int(119*.40*3.9); Y0 = 292-int(150*.93*3.9); ys = max(Y0, 0); A[ys:min(Y0+q.shape[0], 450), X0:X0+q.shape[1]] = q[ys-Y0:450-Y0+0 if Y0+q.shape[0] > 450 else q.shape[0]]
        gx = np.gradient(ndi.gaussian_filter(A, 5), axis=1); a = 1-np.exp(-A*2.6); sh = np.clip(.42-gx*9, .15, .95)
    else:
        n = noise(450, 220, 30, 3, 4, True); n = np.roll(n, -int(t/2.4*450), 0); n = np.tile(n, (1, 1)); Y, X = np.mgrid[0:450, 0:220]; w = 26+(292-Y)*.12; mk = smooth(1, .55, abs(X-110)/np.maximum(w, 1))*(Y < 290)*smooth(-60, 120, Y); a = np.zeros((450, W), np.float32); a[:, 175:395] = np.clip((n-.32)*2.4, 0, 1)*mk; sh = np.full((450, W), .42)
    m = np.zeros((450, W)); m[:288] = 1; a = np.clip(a, 0, 1)*m*.88; return srgb(im*(1-a[..., None])+np.array([.80, .74, .72])*sh[..., None]*a[..., None])

def voro(pts, w, h, x0, y0):
    """Voronoi cells clipped to a rectangle, as polygons."""
    from scipy.spatial import Voronoi
    P = np.array(pts); a = [P]; 
    for ax, v in ((0, x0), (0, x0+w), (1, y0), (1, y0+h)): q = P.copy(); q[:, ax] = 2*v-q[:, ax]; a.append(q)
    V = Voronoi(np.concatenate(a)); return [V.vertices[V.regions[V.point_region[i]]] for i in range(len(P))]
def order(p): c = p.mean(0); return p[np.argsort(np.arctan2(p[:, 1]-c[1], p[:, 0]-c[0]))]
@functools.lru_cache(None)
def pieces(g):
    r = np.random.default_rng(4); x0, y0, w, h = 206, 74, 92, 180; hit = np.array([206., 160.])
    if g:
        P = [hit+np.array([abs(r.normal(0, 26)), r.normal(0, 30)]) for _ in range(46)]+[(r.uniform(x0, x0+w), r.uniform(y0, y0+h)) for _ in range(18)]; P = [p for p in P if x0 < p[0] < x0+w and y0 < p[1] < y0+h]; C = [order(q) for q in voro(P, w, h, x0, y0)]
    else: C = [np.array([(x0+i*30.6, y0+j*45), (x0+i*30.6+30.6, y0+j*45), (x0+i*30.6+30.6, y0+j*45+45), (x0+i*30.6, y0+j*45+45)]) for i in range(3) for j in range(4)]
    out = []
    for q in C:
        c = q.mean(0); d = c-hit; D = np.linalg.norm(d); k = math.exp(-D/(52 if g else 130)); v = np.array([330*k+20, d[1]*3.0*k-120*k]); out.append((q-c, c, v, r.uniform(-300, 300)*k, r.random(), D))
    return out
@anim('voronoi-fracture', 'A cannonball hits a stone wall', 'Pre-cut squares: the wall turns into toy blocks', 'Voronoi: small shards at the hit, big ones away', dur=2.2, fps=15, colors=96)
def _(g, t):
    o = sky2('#a9c0cf', '#eee0c4')+rect(0, 254, 476, 50, '#8d8062'); T = .4; a = t-T; bx = 206-(T-t)*760 if a < 0 else 206+min(a*150, 90); by = 160 if a < 0 else min(160+a*a*420, 244)
    for q, c, v, s, k, D in sorted(pieces(g), key=lambda p: -p[5]):
        go = max(0, a-D/1500) if a > 0 else 0; fall = max(0, a-.12-D/420) if g else go; p = c+v*go+np.array([0, 1])*(430*go*go if np.hypot(*v) > 90 else 330*fall*fall); lim = 252-np.abs(q[:, 1]).max()*.8; ld = a > 0 and p[1] > lim; 
        if ld: p = np.array([c[0]+v[0]*min(go, .62), lim+0])
        th = math.radians(s*min(go, .6)); R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]]); z = 150+k*46; o += path([*(q @ R.T+p), (q @ R.T+p)[0]], f'rgb({z:.0f},{z*.95:.0f},{z*.86:.0f})' if a > 0 else '#b1a899', '#5f594e' if a > 0 else '#b1a899', 1.6)
    if a > 0: r = np.random.default_rng(8); o += ''.join(circ(206+r.uniform(0, 160)*min(a*2.4, 1)**.5, 170+r.normal(0, 46)+a*30, (10+r.random()*24)*min(a*4, 1)**.5, '#cfc4ae', max(0, .5-a*.42)) for _ in range(20))
    return svg(o+circ(bx, by, 16, '#23272e')+circ(bx-5, by-6, 4, '#6d7683')+(''.join(line(bx-26-k*16, by-6+k*6, bx-50-k*20, by-6+k*6, '#fff', 3) for k in range(3)) if a < 0 else ''), W, 450)[..., :3]
def crate2(x, y, s, k):
    c = '#a8703f'; o = rect(x-s/2, y-s, s, s, c, 2)+''.join(line(x-s/2, y-s+s*q, x+s/2, y-s+s*q, '#7a4d28', 2.5) for q in (.25, .5, .75))+rect(x-s/2, y-s, s*.12, s, '#8a5a34')+rect(x+s/2-s*.12, y-s, s*.12, s, '#8a5a34')+rect(x-s/2, y-s, s, s*.12, '#8a5a34')+rect(x-s/2, y-s*.12, s, s*.12, '#8a5a34')
    if k >= 1: o += path([(x-s*.1, y-s), (x-s*.02, y-s*.76), (x-s*.16, y-s*.55), (x+s*.02, y-s*.3)], 'none', '#3a2212', 3.5)+path([(x+s*.5, y-s*.7), (x+s*.24, y-s*.6), (x+s*.3, y-s*.4)], 'none', '#3a2212', 3)
    if k >= 2: o += path([(x+s*.02, y-s*.99), (x+s*.4, y-s*.99), (x+s*.36, y-s*.62), (x+s*.1, y-s*.52), (x+s*.02, y-s*.7), (x+s*.02, y-s*.99)], '#2a180c')+path([(x-s*.4, y-s*.5), (x-s*.1, y-s*.42), (x-s*.14, y-s*.2), (x-s*.38, y-s*.26), (x-s*.4, y-s*.5)], '#2a180c')+path([(x+s*.5, y-s*.95), (x+s*.72, y-s*1.12)], 'none', '#8a5a34', 9)
    return o
def pile(x, y, s, sd=1): r = np.random.default_rng(sd); return ''.join(f'<g transform="translate({x+r.normal(0, s*.42):.1f} {y-r.random()*s*.22:.1f}) rotate({r.uniform(-32, 32):.0f})">{rect(-s*.36*q, -5, s*.72*q, 10, ("#8a5a34", "#a8703f", "#7a4d28")[i % 3], 1)}</g>' for i, q in enumerate(r.uniform(.4, 1.1, 13)))
@still('damage-states', 'A crate taking four hits', 'Looks new until it vanishes', 'Cracks, then holes, then a pile of planks')
def _(g):
    o = BG_()+''.join(crate2(58+i*112, 262, 82, i if g else 0) if i < 3 else (pile(404, 262, 74) if g else rect(361, 180, 82, 82, 'none', 3, 1, '#7a7360', 2).replace('/>', ' stroke-dasharray="6 6"/>')) for i in range(4))
    for i, h in enumerate((100, 66, 33, 0)): x = 66+i*112; o += rect(x-36, 292, 72, 11, '#4c4636', 5)+rect(x-36, 292, 72*h/100, 11, '#3fae6a' if h > 50 else '#e08a2a', 5)+txt(x, 326, f'{h}%', 15, '#3a3222', 'middle')
    return svg(o, W, H)[..., :3]
def BG_(): return sky2('#9cc3dc', '#f3e7cf', 360)+rect(0, 258, 476, 110, '#c7b48f')+rect(0, 258, 476, 4, '#a8946f')
@anim('restitution', 'A bowling ball, a tennis ball, and a beach ball', 'Same bounce for all: they feel identical', 'Each has its own bounce, spin, and weight', dur=3, fps=15, colors=80)
def _(g, t):
    o = sky2('#b7d0dc', '#f3ead6')+rect(0, 254, 476, 50, '#b98d5c')+''.join(line(x, 254, x-20, 304, '#9a7247', 2) for x in range(0, 520, 60)); t = max(0, t-.15)
    for x, r, e, G, k in ((90, 26, .12, 900, 0), (238, 17, .72, 900, 1), (384, 44, .62, 260, 2)):
        if not g: e, G = .6, 900
        h = 180; T = math.sqrt(2*h/G); y = 0; v = 0; s = t
        if s < T: y = h-.5*G*s*s
        else:
            s -= T; v = math.sqrt(2*G*h)*e
            while v > 12 and s > 2*v/G: s -= 2*v/G; v *= e
            y = v*s-.5*G*s*s if v > 12 else 0
        sq = 0; Y = 254-r-max(y, 0); o += f'<ellipse cx="{x}" cy="258" rx="{r*(1-.4*y/200):.1f}" ry="5" fill="#5f4527" fill-opacity=".5"/>'+circ(x, Y, r, ('#22262e', '#d9e04a', '#f4f0e6')[k])
        o += (circ(x+8, Y-10, 3, '#000')+circ(x+14, Y-6, 3, '#000')+circ(x+8, Y-2, 3, '#000')+circ(x-9, Y-11, 5, '#666f7d')) if k == 0 else (f'<path d="M{x-15} {Y-8:.1f}Q{x} {Y+2:.1f} {x+15} {Y-8:.1f}" stroke="#fff" stroke-width="2.5" fill="none"/>' if k == 1 else ''.join(f'<path d="M{x} {Y:.1f}L{x+r*math.cos(a):.1f} {Y+r*math.sin(a):.1f}A{r} {r} 0 0 1 {x+r*math.cos(a+1.047):.1f} {Y+r*math.sin(a+1.047):.1f}Z" fill="{c}"/>' for a, c in ((0, '#e2483d'), (2.094, '#2f7fd6'), (4.189, '#f0b429'))))
    return svg(o, W, 450)[..., :3]
@still('continuous-collision', 'An arrow at 90 m per second and a thin door', 'Checked once per step: the arrow skips the door', 'Continuous: the whole path is checked')
def _(g):
    o = BG_()+rect(262, 96, 22, 162, '#6d4527', 2)+rect(262, 130, 22, 8, '#3a3f49')+rect(262, 214, 22, 8, '#3a3f49'); ar = lambda x, y, op: f'<g opacity="{op}"><path d="M{x-74} {y}H{x-8}" stroke="#4a3020" stroke-width="5"/><path d="M{x} {y}l-18-8v16z" fill="#4b5563"/><path d="M{x-74} {y}l-10-8h14l8 8-8 8h-14z" fill="#d23b32"/></g>'
    if not g: o += ar(120, 170, .5)+ar(224, 170, .5)+ar(352, 170, .5).replace('.5', '1', 1)+ar(440, 170, .5)
    else: o += rect(46, 162, 216, 16, '#1f9d55', 0, .28)+ar(120, 170, .45)+ar(270, 170, 1)+circ(262, 170, 20, 'none', 1, '#1f9d55', 4)
    return svg(o+''.join(line(x, 292, x, 306, '#3a3222', 3)+txt(x, 328, n, 14, '#3a3222', 'middle') for x, n in (((120, 'step 1'), (224, 'step 2'), (352, 'step 3'), (440, 'step 4')) if not g else ((120, 'step 1'), (262, 'hit in between')))), W, H)[..., :3]
@still('fixed-timestep', 'The same jump at 30 and 144 frames per second', 'Moved per frame: a faster PC jumps higher', 'Fixed 60 Hz steps: same jump on every machine')
def _(g):
    o = BG_()+rect(330, 128, 120, 130, '#8b8171')+rect(326, 124, 128, 9, '#b0a592')
    def arc(dt):
        x, y, v = 74., 0., 500.; P = [(x, 258)]
        while y >= 0 and x < 420: v -= 900*dt; y += v*dt; x += 190*dt; P.append((x, 258-max(y, 0)))
        return P
    for n, c, k in ((30, '#d2572b', 0), (144, '#1f6fd6', 1)):
        dt = 1/60 if g else 1/n; P = arc(dt) if g else [(74+(x-74)*(1.0 if k else .95), 258-(258-y)*(1.22 if k else .74)) for x, y in arc(1/60)]; P = [p for p in P if p[0] < 326 or p[1] < 124]; P = P[:next((i for i, p in enumerate(P) if p[0] > 330 and p[1] > 112), len(P))] ; o += path(P, 'none', c, 9 if g and k == 0 else 4)
    from animation_and_characters import joints as J_
    o += body(joints(66, 258, 92, run(.12)), 92)+rect(28, 292, 200, 54, '#fff', 8, .75)+line(42, 310, 66, 310, '#d2572b', 6)+txt(76, 315, '30 fps laptop', 14, '#2b2418')+line(42, 332, 66, 332, '#1f6fd6', 6)+txt(76, 337, '144 fps desktop', 14, '#2b2418'); return svg(o, W, H)[..., :3]
def truck(x, y, tilt, wy, c='#2f7a8f'):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({tilt:.2f})"><path d="M-92 0V-30H-10L8-62H52L74-32L96-26V0Z" fill="{c}"/><path d="M12-56H48L66-32H4Z" fill="#22333f"/><path d="M-92-30V-46H-14" stroke="{c}" stroke-width="6" fill="none"/>'+circ(-66, -38, 10, '#e07a2a')+circ(-46, -39, 11, '#d9691f')+circ(-27, -38, 10, '#e07a2a')+'</g>'
@anim('suspension', 'A pickup on a bumpy farm road', 'Fixed axles: the body copies every bump', 'Suspension: wheels follow, the body stays calm', dur=2.4, fps=12, colors=72)
def _(g, t):
    s = t/2.4*480; gy = lambda x: 240-13*abs(math.sin(math.pi*x/80))**3*(1.0+.5*math.sin(2*math.pi*x/480))-7*math.sin(2*math.pi*x/240); X = lambda q: gy(q+s); a, b = 238-58, 238+58; wa, wb = X(a)-20, X(b)-20
    if g: av = lambda q: sum(gy(q+s-k*6) for k in range(-14, 26))/40-20; ba, bb = av(a), av(b)
    else: ba, bb = wa, wb
    tl = math.degrees(math.atan2(bb-ba, b-a)); by = (ba+bb)/2-10; o = sky2('#8fb9d2', '#f4e6c6')+''.join(tree(((i*160-s*.333) % 480+0)-0 if False else ((i*160-s*1/3) % 640)-80, 236, 96, i % 4, ('#7d9c6a', '#8aa974', '#98b680')) for i in range(4))+path([(0, 304)]+[(x, X(x)) for x in range(0, 480, 3)]+[(476, 304)], '#8a6a45')+path([(x, X(x)) for x in range(0, 480, 3)], 'none', '#b08c5f', 4)
    if g: o += ''.join(line(w, y+0, w, q-4, '#e2b93c', 6) for w, y, q in ((a, wa, ba), (b, wb, bb)))
    wh = lambda x, y: circ(x, y, 21, '#1d2026')+circ(x, y, 11, '#c9ced6')+''.join(line(x, y, x+10*math.cos(s/21+k*1.2566), y+10*math.sin(s/21+k*1.2566), '#5a626e', 3) for k in range(5)); return svg(o+truck(238, by, tl, 0)+wh(a, wa)+wh(b, wb), W, 450)[..., :3]
@still('center-of-mass', 'A delivery van in a fast left turn', 'Center left in the middle: the van tips over', 'Center moved low: it leans but stays down')
def _(g):
    o = sky2('#a9bdd0', '#e9e2d2', 360)+rect(0, 288, 476, 80, '#5d626b')+rect(0, 288, 476, 5, '#8b9099'); r = 5 if g else 27; cy = -34 if g else -98; T = f'translate({238+66} 288) rotate({r}) translate(-66 0)'; o += f'<g transform="{T}">'+(rect(-76, -178, 152, 160, '#e9e4d8', 14)+rect(-60, -164, 120, 54, '#2a3946', 8)+rect(-76, -92, 152, 12, '#2f7a6b')+rect(-66, -62, 26, 14, '#fff3c0', 4)+rect(40, -62, 26, 14, '#fff3c0', 4)+rect(-32, -60, 64, 18, '#3a3f49', 3)+rect(-78, -24, 156, 10, '#3a3f49', 4)+rect(-76, -34, 24, 34, '#1d2026', 6)+rect(52, -34, 24, 34, '#1d2026', 6))+circ(0, cy, 15, '#fff', 1, '#111', 3)+f'<path d="M0 {cy}V{cy-15}A15 15 0 0 1 15 {cy}ZM0 {cy}V{cy+15}A15 15 0 0 1 -15 {cy}Z" fill="#111"/></g>'
    a = math.radians(r); px, py = 304+(-66)*math.cos(a)-cy*math.sin(a), 288+(-66)*math.sin(a)+cy*math.cos(a); return svg(o+arrow(px+20, py, px+118, py, '#d2572b', 6)+line(px, py+18, px, 288, '#111', 3, '6 6')+txt(24, 338, 'inside of the turn', 14, '#e6e8ee')+txt(452, 338, 'outside', 14, '#e6e8ee', 'end'), W, H)[..., :3]
@functools.lru_cache(None)
def jelly():
    n = 22; c = np.array([150., 80.]); R = 44; P = [c+R*np.array([math.cos(2*math.pi*i/n), math.sin(2*math.pi*i/n)]) for i in range(n)]; X = np.array(P); Q = X-np.array([1.35, 0]); L = 2*R*math.sin(math.pi/n); A0 = math.pi*R*R; out = []
    for s in range(200):
        V = (X-Q)*.996; Q = X.copy(); X = X+V; X[:, 1] += .20
        for _ in range(7):
            d = np.roll(X, -1, 0)-X; l = np.linalg.norm(d, axis=1, keepdims=True); c_ = d*(l-L)/l*.36; X += c_; X -= np.roll(c_, 1, 0); x, y = X.T; A = .5*np.sum(x*np.roll(y, -1)-np.roll(x, -1)*y); nn = np.roll(X, -1, 0)-np.roll(X, 1, 0); nn = np.stack([nn[:, 1], -nn[:, 0]], 1); X += nn/(np.linalg.norm(nn, axis=1, keepdims=True)+1e-6)*(A0-A)/A0*2.2; X[:, 1] = np.minimum(X[:, 1], 250)
        h = X[:, 1] >= 249.9; Q[h, 0] += (X[h, 0]-Q[h, 0])*.12; out.append(X.copy())
    return out
@anim('soft-body', 'A slime jumping off a ledge', 'Rigid ball: it lands like a billiard ball', 'Soft body: it squashes, wobbles, and settles', dur=2.4, fps=15, colors=72)
def _(g, t):
    o = sky2('#6d86a8', '#d9cbb8')+rect(0, 250, 476, 56, '#5b6b52')+rect(0, 122, 176, 190, '#77806a')+rect(0, 122, 180, 8, '#939c84'); P = jelly()[min(int(t*15*4), 199)]; c = P.mean(0)
    if not g: c = np.array([c[0], min(c[1], 206)]); P = c+44*np.array([[math.cos(a), math.sin(a)] for a in np.linspace(0, 2*math.pi, 40, endpoint=False)])
    m = [(P[i]+P[(i+1) % len(P)])/2 for i in range(len(P))]; d = f'M{m[-1][0]:.1f} {m[-1][1]:.1f}'+''.join(f'Q{P[i][0]:.1f} {P[i][1]:.1f} {m[i][0]:.1f} {m[i][1]:.1f}' for i in range(len(P))); w = np.ptp(P[:, 0])/88; h = np.ptp(P[:, 1])/88
    return svg(o+f'<path d="{d}Z" fill="#57c785" stroke="#2f8f5a" stroke-width="4"/><ellipse cx="{c[0]-16*w:.1f}" cy="{c[1]-20*h:.1f}" rx="{13*w:.1f}" ry="{7*h:.1f}" fill="#d8ffe6" fill-opacity=".8"/>'+circ(c[0]+6*w, c[1]-4*h, 5, '#12301f')+circ(c[0]+26*w, c[1]-4*h, 5, '#12301f')+f'<path d="M{c[0]+8*w:.1f} {c[1]+10*h:.1f}q{8*w:.1f} {8*h:.1f} {16*w:.1f} 0" stroke="#12301f" stroke-width="3.5" fill="none"/>', W, 450)[..., :3]
@still('surface-impact-effects', 'Arrows hitting wood, metal, and water', 'One gray puff for every surface', 'Splinters, sparks, and a splash')
def _(g):
    o = ''; r = np.random.default_rng(3); C = [('Wood', '#8a5a34', '#6b4326'), ('Metal', '#6d7683', '#525a66'), ('Water', '#2f7d9c', '#24647e')]; o = rect(0, 0, 476, 360, '#20242d')
    for i, (n, a, b) in enumerate(C):
        x = 8+i*155; cx = x+75; o += rect(x, 14, 150, 330, '#2d3340', 8)+rect(x, 218, 150, 126, a, 8)+(''.join(line(x+4, 238+k*24, x+146, 238+k*24, b, 3) for k in range(5)) if i == 0 else ''.join(circ(x+16+k*39, 326, 4, b) for k in range(4))+line(x+2, 304, x+148, 304, b, 3) if i == 1 else ''.join(line(x+12+k*22, 246+(k*37 % 80), x+44+k*20, 246+(k*37 % 80), '#5fa8c2', 3) for k in range(5)))+txt(cx, 42, n, 17, '#fff', 'middle')
        if not g: o += ''.join(circ(cx+r.normal(0, 20), 206+r.normal(0, 13), r.uniform(10, 20), '#b8bcc4', .5) for _ in range(12))
        elif i == 0: o += ''.join(circ(cx+r.normal(0, 14), 212+r.normal(0, 6), 9, '#c9a27e', .45) for _ in range(6))+''.join(f'<g transform="translate({cx+math.cos(q)*d:.1f} {214+math.sin(q)*d:.1f}) rotate({math.degrees(q):.0f})"><path d="M-11-2L10-3L15 0L8 3L-10 2Z" fill="{("#d9a066", "#b57a45", "#8a5a34")[k % 3]}"/></g>' for k, (q, d) in enumerate(zip(r.uniform(-2.9, -.25, 22), r.uniform(20, 92, 22))))
        elif i == 1: o += circ(cx, 216, 22, '#ffd98a', .35)+circ(cx, 216, 11, '#fff6d8')+''.join(line(cx+math.cos(q)*d, 216+math.sin(q)*d, cx+math.cos(q)*(d+l), 216+math.sin(q)*(d+l), c, 2.6) for q, d, l, c in zip(r.uniform(-3.0, -.14, 34), r.uniform(12, 72, 34), r.uniform(8, 26, 34), ['#fff1b8', '#ffb347', '#ff7a2a']*12))
        else: o += ''.join(f'<ellipse cx="{cx}" cy="{226+k*3}" rx="{24+k*20}" ry="{6+k*5}" fill="none" stroke="#c9ecf5" stroke-width="{3.4-k}" stroke-opacity="{1-k*.3}"/>' for k in range(3))+path([(cx-24, 224), (cx-30, 176), (cx-17, 204), (cx-12, 150), (cx-3, 198), (cx+4, 128), (cx+9, 196), (cx+20, 158), (cx+18, 206), (cx+32, 182), (cx+24, 224)], '#bfe6f2')+''.join(circ(cx+r.normal(0, 26), 156+r.normal(0, 26), r.uniform(2, 5), '#dff5fb') for _ in range(18))
        o += f'<path d="M{cx} 216L{cx-22} 132" stroke="#c9a06a" stroke-width="5"/><path d="M{cx-22} 132l-12-6 4 14 8 6 8-10 2-14z" fill="#d23b32"/>' if i < 2 else ''
    return svg(o, W, H)[..., :3]
@still('screen-overlay-effect', 'A player walking through a blizzard', 'Frost over everything: the path is hidden', 'Frost at the edges only: cold, still playable')
def _(g):
    x, y = grid(); r = np.hypot((x-W/2)/(W/2), (y-H/2)/(H/2)); im = svg(sky2('#7f95ac', '#dfe6ec', 360)+path([(0, 220), (80, 130), (150, 190), (240, 90), (330, 180), (400, 120), (476, 200), (476, 360), (0, 360)], '#a9bac9')+'<path d="M0 240q240-24 476 0v120H0z" fill="#eef3f6"/>'+pine(60, 262, 130, '#53707a', '#435c66')+pine(420, 268, 150, '#53707a', '#435c66')+path([(210, 360), (228, 250), (246, 250), (282, 360)], '#cfdbe3')+rect(222, 214, 34, 38, '#7a4a30')+path([(214, 216), (239, 192), (264, 216)], '#f8fbfd')+rect(234, 230, 11, 13, '#ffcf6a')+body(joints(176, 312, 96, walk(.12)), 96, c=dict(coat='#c2452d')), W, H)[..., :3]
    c = np.random.default_rng(3).random((900, 2))*[W, H]; from scipy.spatial import cKDTree; D, _i = cKDTree(c).query(np.stack([x+noise(H, W, 22, 5)*22, y+noise(H, W, 22, 6)*22], -1).reshape(-1, 2), k=2); e = (D[:, 1]-D[:, 0]).reshape(H, W); f = np.exp(-e/2.2)*.65+.42*noise(H, W, 14, 4, 5); m = np.clip(smooth(.74, 1.28, r+(noise(H, W, 60, 2, 4)-.5)*.5)*1.15, 0, 1) if g else np.full((H, W), .92); a = np.clip(f+.32, 0, 1)*m; return im*(1-a[..., None])+np.array([.93, .97, 1.])*a[..., None]
@still('ribbon-trail', 'A sword swing, one frame', 'Sword only: the swing is hard to follow', 'Ribbon trail: the whole arc is visible')
def _(g):
    im = svg(NIGHT+rect(0, 306, 476, 60, '#1b1f2b'), W, H)[..., :3]; J = joints(188, 306, 200, dict(lean=16, head=-8, th1=48, sh1=6, th2=-34, sh2=-44, ua2=60, fa2=80)); c0 = J['ch']+np.array([0, 0.]); a1 = 24; hand = c0+58*np.array([math.cos(math.radians(a1)), math.sin(math.radians(a1))]); J['e1'], J['h1'] = ik2(J['ch'], hand, 33, 32, -1); J['e2'], J['h2'] = ik2(J['ch'], hand-[5, 4], 33, 32, -1); o = ''
    if g:
        X, Y = grid(); X, Y = X/1.5-c0[0], Y/1.5-c0[1]; R = np.hypot(X, Y); A = np.degrees(np.arctan2(Y, X)); u = (A+128)/(a1+128); m = smooth(0, .01, u)*smooth(1.0, .985, u)*(u > 0)*(u < 1); r0 = 92+44*np.clip(1-u, 0, 1)**1.2; e = np.clip((R-r0)/np.maximum(202-r0, 1), 0, 1); m = m*smooth(0, .25, e)*smooth(203, 200, R)*np.clip(u, 0, 1)**1.7*(.45+.55*e); im = mix(im, np.stack([.38+.6*u**2, .76+.22*u, np.ones_like(u)], -1).clip(0, 1), (m*.92)[..., None])
    sw = f'<g transform="translate({hand[0]:.1f} {hand[1]:.1f}) rotate({a1})"><rect x="8" y="-16" width="7" height="32" rx="3" fill="#d6a83c"/><path d="M15-6H126L144 0L126 6H15z" fill="#eef4f9"/><path d="M15 0H138" stroke="#9fb0bf" stroke-width="2"/></g>'
    return np.clip(bloom(draw(im, o+sw+body(J, 200, c=dict(coat='#4a5d7a', coat2='#33435a', scarf='#c2452d'))), .10, .85, (4, 14)), 0, 1)
@still('attack-and-decay', 'Brightness of a hit spark, over 0.4 seconds', 'Slow rise, even fade: a lamp, not a hit', 'Full in 1 frame, then a fast fall and long tail')
def _(g):
    o = rect(0, 0, 476, 360, '#121722'); f = (lambda u: math.exp(-u*5.2) if u > 0.02 else 1.) if g else (lambda u: math.sin(math.pi*u)); P = [(40+396*u, 196-150*f(u)) for u in np.linspace(0, 1, 120)]; P = ([(40, 196)] if g else [])+P; o += path([*P, (436, 196), (40, 196)], '#ffb347').replace('/>', ' fill-opacity=".22"/>')+path(P, 'none', '#ffb347', 5)+line(40, 196, 436, 196, '#55606f', 2)
    for i in range(7):
        u = i/6; k = f(u if not g else u*.96+.001); x = 52+i*62; o += (circ(x, 282, 9+30*k, '#ff8a2a', .28*k+.02)+''.join(line(x, 282, x+math.cos(a)*(8+(34 if a % 1 < .5 else 24)*k), 282+math.sin(a)*(8+(34 if int(a*10) % 2 else 24)*k), '#ffc46b', 1+3.4*k) for a in np.linspace(0, 6.28, 9)[:-1])+circ(x, 282, 3+11*k, '#fff3d0', min(1, .12+k)) if k > .02 else '')+txt(x, 346, f'{u*.4:.2f}', 12.5, '#aab6c8', 'middle')
    return svg(o, W, H)[..., :3]
