from kit import *
from scenes import *
import lighting as LG, reflections as RF
RU = LG.RU

@still('path-tracing', 'A gallery with spotlights over each painting', 'Direct light only, as in a basic raster pass', 'Path tracing: bounces and floor glow included')
def _(g): r = shot('hall-pt', lambda: RF.hall(.3), ALL, spp=40); return view(r['rgb'] if g else direct(r), 1.7)
@still('denoising', 'A lantern-lit tavern at 6 rays per pixel', 'Raw result: grain hides the whole room', 'Denoised: same 6 rays, readable picture')
def _(g): return agx((shot('dn1', lambda: tavern(sun=False, fill=.02), spp=6) if g else shot('dn0', lambda: tavern(sun=False, fill=.02), spp=6, denoise=False, clamp=0))['rgb']*4.5)

def one_light(seed, cache={}):
    """One random lamp out of 40 per pixel: the honest noise of a 1-sample frame."""
    r = RU(); p, c = LG.lights(40, 5); P = r['pos'][::2, ::2]; Nn = r['normal'][::2, ::2]; R = np.random.default_rng(seed); i = R.integers(0, 40, P.shape[:2]); d = p[i]-P; q = (d*d).sum(-1, keepdims=True); L = c[i]*np.clip((d*Nn).sum(-1, keepdims=True), 0, None)/np.sqrt(q)/(q+.05)*np.exp(-q/14)*40; sk = r['z'][::2, ::2] < 1000
    return np.where(sk, r['albedo'][::2, ::2]*L*.55, np.array([.004, .006, .015])).astype(np.float32)
@anim('temporal-accumulation', 'A temple lit by 40 lamps, 1 random lamp per pixel', 'Each frame starts over: constant sparkle', 'Accumulation: 32 frames blend into one', dur=2.6, fps=12)
def _(g, t):
    k = round(t*12); one_light.h = one_light(0) if k == 0 else one_light.h if hasattr(one_light, 'h') else 0
    x = one_light(k)
    if g: one_light.h = x if k == 0 else one_light.h+(x-one_light.h)/min(k+1, 32); x = one_light.h
    return fit(agx(np.minimum(x, 12)), 476, 360)[30:330]
def pano_env(auto):
    def f(): LG.with_env(LG.pano(), 2.4); w = b3d.C.scene.world; w.cycles.sampling_method = 'AUTOMATIC' if auto else 'NONE'
    return f
@still('importance-sampling', 'A still life lit by a sky photo with a tiny bright sun', 'Random directions: most rays miss the sun', 'Importance sampling: more rays go to the sun')
def _(g): return agx((shot('is1', lambda: LG.still_life(pano_env(True)), spp=16, denoise=False, clamp=0) if g else shot('is0', lambda: LG.still_life(pano_env(False)), spp=16, denoise=False, clamp=0))['rgb']*.8)
@still('multiple-importance-sampling', 'Four steel plates under four lights of different size', 'One strategy: large lights turn to noise on shiny steel', 'MIS: two strategies combined, clean everywhere')
def _(g):
    def b():
        reset('#0a0c12', .2); box((0, 2.2, 1), (6, .1, 5), mat('#4a4d55', .9), bevel=0)
        for i, (x, s, c) in enumerate(((-1.35, .04, '#ff7a5a'), (-.5, .13, '#ffd27a'), (.4, .26, '#8fe0b0'), (1.45, .42, '#7ab0ff'))): o = ball((x, 1.0, 2.1), s, glow(c, 9/(s*s)/3))
        L_, E_ = Vector((0, 1.0, 2.1)), Vector((0, -4.6, 2.2))
        for i, ro in enumerate((.05, .12, .22, .36)):
            c = Vector((0, .35-i*.62, .98-i*.26)); n = ((L_-c).normalized()+(E_-c).normalized()).normalized(); o = box(c, (3.9, .56, .03), mat('#c8ccd2', ro, 1.)); o.rotation_euler = (math.atan2(-n.y, n.z), 0, 0)
        cam((0, -4.6, 2.2), (0, .2, 1.05), 40)
    def nee(s): s.cycles.direct_light_sampling_type = 'NEXT_EVENT_ESTIMATION'
    return agx((shot('mis1b', b, spp=16, denoise=False, clamp=0) if g else shot('mis0b', b, spp=16, denoise=False, clamp=0, setup=nee))['rgb']*1.1)
def blue_noise(n=128, seed=0):
    f = f'{CACHE}/bn{n}.npy'
    if os.path.exists(f): return np.load(f)
    a = np.random.default_rng(seed).random((n, n))
    for _k in range(60): h = a-ndi.gaussian_filter(a, 1.5, mode='wrap'); a = (np.argsort(np.argsort(h.ravel()))/n/n).reshape(n, n)
    np.save(f, a); return a
@still('blue-noise-sampling', 'A soft shadow drawn with 1 ray per pixel', 'White noise: random clumps look blotchy', 'Blue noise: same ray count, even fine grain')
def _(g):
    import shadows_and_occlusion as SO
    z, uv = SO.obase(); n = z.shape[0]; a = np.tile(blue_noise(), (6, 7))[:H, :W] if g else np.random.default_rng(3).random((H, W)); b = np.roll(a, (37, 61), (0, 1)) if g else np.random.default_rng(4).random((H, W)); rr = np.sqrt(a)*26; X = np.clip(uv[0]+rr*np.cos(b*6.283), 0, n-1).astype(int); Yy = np.clip(uv[1]+rr*np.sin(b*6.283), 0, n-1).astype(int); v = (uv[2]-.16 <= z[Yy, X]).astype(np.float32); return inset(view(yard_lit(v, SO.YO()), 1, .02), (92, 156, 82, 58), (246, 194), 2.7)
@still('firefly-clamping', 'A glass decanter in lamplight', 'Unclamped: a few extreme rays leave white dots', 'Clamped: dots gone, tiny loss of sparkle')
def _(g):
    def b(): LG.still_life(lambda: None); lathe((.42, -.1, 0), [(1e-3, 0), (.2, 0), (.22, .03), (.22, .3), (.07, .46), (.06, .7), (.08, .72)], glass('#ffffff'), 64); light('POINT', (-1.2, -.6, 1.3), power=60, color='#ffb060', size=.03); light('AREA', (2, -1, 1.6), (0, 0, .2), 22, '#8fb8ff', .3); reset
    def c(s): s.cycles.caustics_reflective = s.cycles.caustics_refractive = True; s.cycles.blur_glossy = 0
    return agx((shot('ff1', b, spp=90, denoise=False, clamp=.6, setup=c) if g else shot('ff0', b, spp=90, denoise=False, clamp=0, setup=c))['rgb']*1.3)
@still('ray-offset', 'Planets rendered far from the world origin', 'No offset: rays hit the surface they left', 'Ray offset: start slightly above the surface')
def _(g):
    O = np.float32(6000.); x, y = grid(); d = np.stack([(x-W/2)/500, (H/2-y)/500, np.ones_like(x)], -1).astype(np.float32); d /= np.linalg.norm(d, axis=-1, keepdims=True); o = np.full(3, O, np.float32); S_ = [((-.75, -.1, 4.2), 1.05, '#c8703a'), ((1.25, .35, 5.2), .8, '#4f86b8'), ((.42, -.85, 3.2), .32, '#cfcac0'), ((0, -101.2, 5), 100., '#3b3f58')]
    def hit(o, d):
        T = np.full(d.shape[:2], 1e9, np.float32); I = np.full(d.shape[:2], -1)
        for i, (c, R_, _c) in enumerate(S_): oc = o-(np.array(c, np.float32)+O); b = (oc*d).sum(-1); q = (oc*oc).sum(-1)-np.float32(R_*R_); D = b*b-q; s = np.sqrt(np.maximum(D, 0)); t = np.where(-b-s > 0, -b-s, -b+s); k = (D > 0) & (t > 0) & (t < T); T = np.where(k, t, T); I = np.where(k, i, I)
        return T, I
    T, I = hit(o, d); P = (o+d*T[..., None]).astype(np.float32); C_ = np.array([S_[i][0] for i in range(4)], np.float32)[np.maximum(I, 0)]+O; n = P-C_; n /= np.linalg.norm(n, axis=-1, keepdims=True); L = np.array([-.55, .62, -.56], np.float32); L /= np.linalg.norm(L); Q = P+n*np.float32(.02 if g else 0); _t, J = hit(Q, np.broadcast_to(L, P.shape)); v = (J < 0)
    alb = np.array([col(s[2])[:3] for s in S_])[np.maximum(I, 0)]*(.6+.8*noise(H, W, 26, 3, 5)[..., None]); c = alb*(np.clip((n*L).sum(-1), 0, 1)*v*3.2+.10)[..., None]; st = (np.random.default_rng(1).random((H, W)) > .9985)[..., None]*.8+np.array([.006, .008, .02]); return agx(np.where((I < 0)[..., None], st, c))

def bvh2d():
    r = np.random.default_rng(6); T = []
    for cx, cy, n, s in ((95, 105, 22, 34), (210, 215, 24, 38), (345, 110, 26, 40), (400, 255, 14, 26), (80, 265, 14, 26)):
        for _k in range(n): c = np.array([cx, cy])+r.normal(0, s*.55, 2); T.append(c+r.normal(0, 7, (3, 2)))
    T = np.array(T); 
    def build(ix, dep): b = (*T[ix].min((0, 1)), *T[ix].max((0, 1))); return dict(b=b, d=dep, ix=ix) if len(ix) <= 4 else (lambda ax: (lambda o: dict(b=b, d=dep, k=[build(o[:len(o)//2], dep+1), build(o[len(o)//2:], dep+1)]))(ix[np.argsort(T[ix].mean(1)[:, ax])]))(int((b[3]-b[1]) > (b[2]-b[0])))
    return T, build(np.arange(len(T)), 0)
@still('bvh', 'One ray crossing a field of 100 triangles', 'No BVH: the ray tests all 100 triangles', 'BVH: boxes rule out nearly everything first')
def _(g):
    T, root = bvh2d(); o = np.array([12., 338.]); e = np.array([464., 22.]); d = e-o
    def hb(b): t0, t1 = 0, 1; t = [((b[a]-o[a])/d[a], (b[a+2]-o[a])/d[a]) for a in (0, 1)]; lo = max(min(x) for x in t); hi = min(max(x) for x in t); return lo <= hi and hi >= 0 and lo <= 1
    tested = set(); boxes = []; n = [0]
    def walk(q):
        n[0] += 1; h = hb(q['b']); boxes.append((q['b'], q['d'], h))
        if h: [walk(k) for k in q['k']] if 'k' in q else tested.update(q['ix'].tolist())
    walk(root) if g else tested.update(range(len(T))); s = ''.join(f'<path d="M{t[0][0]:.1f} {t[0][1]:.1f}L{t[1][0]:.1f} {t[1][1]:.1f} {t[2][0]:.1f} {t[2][1]:.1f}z" fill="{"#ff6b4a" if i in tested else "#46536b"}"/>' for i, t in enumerate(T))
    s += ''.join(f'<rect x="{b[0]-2-(5-k):.1f}" y="{b[1]-2-(5-k):.1f}" width="{b[2]-b[0]+4+2*(5-k):.1f}" height="{b[3]-b[1]+4+2*(5-k):.1f}" rx="3" fill="none" stroke="{"#5fe0a8" if h else "#5a6a86"}" stroke-width="{1.8 if h else 1}" {"" if h else "stroke-dasharray=\'3 3\'"}/>' for b, k, h in boxes)
    s += f'<path d="M{o[0]} {o[1]}L{e[0]} {e[1]}" stroke="#ffe08a" stroke-width="3"/><circle cx="{o[0]}" cy="{o[1]}" r="6" fill="#ffe08a"/>'+tag(464, 322, f'{n[0]+len(tested) if g else len(T)} tests: {n[0]} boxes + {len(tested)} triangles' if g else f'{len(T)} tests: all triangles', s=15, anchor='end', fill='#000'); return svg(s, bg='#161d2b')[..., :3]
@still('tlas-and-blas', 'Code that updates 500 moving barrels for ray tracing', 'Rebuilds every mesh tree on every frame', 'Refits one top tree; mesh trees are reused')
def _(g): return code('''# every frame
for barrel in barrels:          # 500
!   blas = build_blas(barrel.triangles)
!   scene.add(blas)
!tlas = build_tlas(scene)

# 500 copies of the same 12,000
# triangles sorted again and again
# to move them a few centimeters''' if not g else '''# once, at load
+barrel_blas = build_blas(barrel.triangles)

# every frame
for i, barrel in enumerate(barrels):  # 500
+   instances[i] = (barrel_blas,
+                   barrel.transform)
+tlas = build_tlas(instances)

# 1 mesh tree + 500 matrices''')
@still('ray-query', 'HLSL that asks one question: is this point in shadow?', 'Full pipeline: runs hit shaders to answer yes or no', 'Ray query: stops at the first hit, in place')
def _(g): return code('''RayDesc ray = MakeShadowRay(pos, sunDir);
Payload p; p.lit = 0;

!TraceRay(scene, RAY_FLAG_NONE, 0xFF,
!         0, 1, 0, ray, p);
// finds the CLOSEST hit, then runs
// that object's material shader

return p.lit;''' if not g else '''RayDesc ray = MakeShadowRay(pos, sunDir);
+RayQuery<RAY_FLAG_CULL_NON_OPAQUE |
+  RAY_FLAG_SKIP_PROCEDURAL_PRIMITIVES |
+  RAY_FLAG_ACCEPT_FIRST_HIT_AND_END_SEARCH> q;

+q.TraceRayInline(scene, 0, 0xFF, ray);
+q.Proceed();
return q.CommittedStatus()
       == COMMITTED_NOTHING;''')
@still('ray-traced-refraction', 'A glass decanter in front of a striped cloth', 'Alpha blending: glass is just a pale film', 'Ray-traced: glass bends and flips the stripes')
def _(g):
    def b(real):
        reset('#dfe8f5', .7); f = lambda n: dict(base=n.ramp(n('ShaderNodeTexWave', {'Vector': b3d._obj(n), 'Scale': 1.7}, bands_direction='X').outputs[1], (.5, '#f0e6d2'), (.52, '#b3322b'))); box((0, 1.1, .8), (3.4, .05, 1.8), mat(nodes=f, rough=.9), bevel=0); box((0, .2, -.03), (3.4, 2, .06), wood('#4a2c15', '#8a5a34', rough=.35)); m = glass('#f4fbff', 0, 1.5) if real else mat('#e8f4ff', .05, Alpha=.22)
        lathe((-.35, 0, 0), [(1e-3, 0), (.3, 0), (.33, .04), (.33, .42), (.25, .6), (.09, .72), (.08, 1.0), (.12, 1.04), (.10, 1.04), (.06, 1.0), (.07, .72), (.22, .58), (.30, .42), (.30, .08), (1e-3, .07)], m, 96); ball((.5, -.05, .26), .26, m, 96); light('AREA', (-2, -2, 3), (0, 0, .4), 90, '#fff2dc', 1.); cam((0, -2.7, .85), (0, 0, .52), 48)
    return view((shot('rfr1', lambda: b(True), bounces=12, spp=40) if g else shot('rfr0', lambda: b(False), spp=40))['rgb'], .9)
