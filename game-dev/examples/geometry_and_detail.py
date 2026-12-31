from kit import *
from scenes import *
import lighting as LG, reflections as RF
from materials_and_surfaces import ground, leafy
T_ = lambda a, b: (lambda im, g: draw(im, tag(464, 322, b if g else a, s=14, anchor='end', fill='#000')))
def urn(n, k): z = np.linspace(0, 1, k); r = np.interp(z, [0, .04, .08, .16, .3, .52, .72, .82, .9, 1], [.30, .32, .16, .13, .36, .50, .34, .18, .19, .30]); return [(max(a, .01), b*1.6) for a, b in zip(ndi.gaussian_filter1d(r, k/60, mode='nearest'), z)], n
URN = lambda loc, n, k, m: (lambda p: tri(lathe(loc, p[0], m, p[1])))(urn(n, k))
LODS = [(64, 60), (30, 26), (16, 12), (8, 7)]; TC = [2*a*(b-1) for a, b in LODS]
@pair3d('level-of-detail', 'Stone urns along a path, triangle edges shown', 'Full mesh everywhere: far urns are solid wire', 'LODs: fewer triangles as distance grows', post=T_(f'{TC[0]*8:,} triangles', f'{sum(TC[i]*2 for i in range(4)):,} triangles'))
def _(g):
    day(38, -40); box((0, 10, -.05), (40, 60, .1), mat('#6f7d55', .9), bevel=0)
    for i, y in enumerate((0, 3.4, 8.5, 17)):
        n, k = LODS[i if g else 0]
        for x in (-1.25, 1.25): URN((x, y, 0), n, k, wired('#cdbfa6', w=.9))
    cam((0, -3.9, 1.7), (0, 2.5, .75), 34)
def village(f):
    r = np.random.default_rng(3); pts = [(x*7+r.uniform(-1.2, 1.2), y*7+r.uniform(-1.2, 1.2), r.uniform(-.5, .5)) for x in range(-4, 5) for y in range(0, 6)]; CO = ['#e8743b', '#3aa0c9', '#e9c13f', '#7c5cc4', '#58b368', '#d64f7b', '#c9cdd4', '#8a5a34']; M = [mat(c, .7) for c in CO]
    for i, (x, y, a) in enumerate(pts):
        c = (lambda k: M[(i*5+k*3) % 8]) if not f else (lambda k: M[((x > -10.5)*1+(x > 10.5)*1)+3*(y > 17.5)]); R = lambda p: (x+p[0]*math.cos(a)-p[1]*math.sin(a), y+p[0]*math.sin(a)+p[1]*math.cos(a), p[2]); q = lambda l, s, k, t=0: setattr(box(R(l), s, c(k), bevel=0), 'rotation_euler', (0, 0, a))
        q((0, 0, 1.2), (4, 3, 2.4), 0); o = mesh([(-2.3, -1.9, 2.3), (2.3, -1.9, 2.3), (2.3, 1.9, 2.3), (-2.3, 1.9, 2.3), (-2.3, 0, 4.2), (2.3, 0, 4.2)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], c(1), (x, y, 0)); o.rotation_euler = (0, 0, a); q((1.2, .4, 4), (.6, .6, 1.8), 2); q((-.8, -1.55, .9), (.9, .1, 1.8), 3); q((.9, -1.55, 1.3), (1, .1, .9), 4)
@pair3d('hlod', 'A far village, one color per draw call', 'Every wall, roof, and door is its own draw call', 'HLOD: each block is merged into one far mesh', post=T_('270 draw calls', '6 draw calls'))
def _(g): day(40, 40); box((0, 20, -.05), (300, 300, .1), mat('#59683f', .95), bevel=0); village(g); cam((0, -30, 21), (0, 13, 0), 34)
@still('virtual-geometry', 'A scanned temple, each color is one triangle cluster', 'Fixed clusters: far stone packs too much detail', 'Virtual geometry: clusters stay one screen size')
def _(g):
    r = shot('ru-low', lambda: ruins(power=0), ALL) if False else LG.RU(); p = r['pos']; n = np.abs(r['normal']); d = r['z'][..., 0]; ax = n.argmax(-1); uv = np.where((ax == 0)[..., None], p[..., 1:], np.where((ax == 1)[..., None], p[..., [0, 2]], p[..., :2])); lv = np.floor(np.log2(np.maximum(d, .5)/3.2)) if g else np.full(d.shape, -2.); s = .16*2.**lv; q = uv/s[..., None]; c = np.floor(q); f = q-c; up = f.sum(-1) > 1; h = (c[..., 0]*73.13+c[..., 1]*179.7+up*37.7+ax*11.3+lv*7.7); h = np.sin(h)*43758.5; h = h-np.floor(h); H_ = np.stack([.5+.45*np.cos(6.283*(h+k)) for k in (0, .33, .67)], -1); L = lum(r['dd']+r['di']); L = np.clip(L/np.percentile(L[d < 1000], 85), 0, 1)**.5*.75+.25; e = np.minimum(np.minimum(f.min(-1), (1-f).min(-1)), np.abs(f.sum(-1)-1)/1.41) < .02; o = lin(H_*.85+.1)*L*(1-.6*e[..., None]); return srgb(np.where((d < 1000)[..., None], o, np.array([.25, .4, .65])))
def rockm(o, amp=.2):
    n = len(o.data.vertices); v = np.empty(n*3, np.float32); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3); u = v/np.linalg.norm(v, axis=1, keepdims=True); from scipy.spatial import cKDTree; S_ = np.random.default_rng(5).normal(0, 1, (26, 3)); S_ /= np.linalg.norm(S_, axis=1, keepdims=True); d = (u @ S_.T); f = np.min(np.where(d > .05, (.80+.12*np.sin(np.arange(26)*2.1))/np.maximum(d, .05), 9), 1); f = np.minimum(f, 1.15)*(1+.012*np.sin(u[:, 0]*23+4*np.sin(u[:, 1]*13))*np.sin(u[:, 2]*19)); o.data.vertices.foreach_set('co', (v*f[:, None]).astype(np.float32).ravel()); o.data.update(); return o
@pair3d('mesh-simplification', 'A sculpted boulder cut to about 1% of its triangles', 'Points merged on a grid: edges and faces collapse', 'Error-based: triangles stay where edges matter')
def _(g):
    def ex():
        o = rockm(ball((0, 0, 1.05), 1., wired('#a79f92', w=1.2), 220)); o.data.polygons.foreach_set('use_smooth', [False]*len(o.data.polygons))
        if g: m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .0052
        else:
            me = o.data; n = len(me.vertices); v = np.empty(n*3, np.float32); me.vertices.foreach_get('co', v); v = v.reshape(-1, 3); q = np.round(v/.2).astype(int); _u, inv = np.unique(q, axis=0, return_inverse=True); inv = inv.ravel(); c = np.stack([np.bincount(inv, v[:, i])/np.bincount(inv) for i in range(3)], -1); F = {}; 
            for p in me.polygons:
                t = list(dict.fromkeys(int(inv[i]) for i in p.vertices))
                if len(t) > 2: F[tuple(sorted(t))] = t
            m2 = mesh(c, list(F.values()), wired('#a79f92', w=1.2), (0, 0, 1.05)); tri(m2); o.hide_render = True
    studio(None, extra=ex, shape='none', cam_kw=dict(loc=(0, -5.2, 2.), target=(0, 0, 1.0), lens=66))
def gizmo(b, seg=3, wn=False, sm=None):
    """A field-radio shaped prop: boxes and dials."""
    m = mat('#5d6b4a', .38, .3); d = mat('#23262b', .4); br = metal('#b99a5a', .3); B = lambda l, s, mm=m: box(l, s, mm, bevel=b, seg=seg) if b else box(l, s, mm, bevel=0)
    B((0, 0, .62), (1.7, .7, 1.05)); B((0, 0, 1.2), (1.35, .5, .14)); B((-.38, -.37, .62), (.72, .08, .72), d); [B((.42, -.38, z), (.5, .07, .16), d) for z in (.84, .62)]
    for x in (.26, .58): cyl((x, -.4, .33), .1, .14, br, 32, bevel=b*.6 if b else 1e-4, rot=(math.pi/2, 0, 0))
    [B((-.38, -.42, .36+i*.13), (.6, .03, .035), br) for i in range(5)]; cyl((.62, .1, 1.7), .018, .9, br, 16); [B((x, 0, 1.36), (.08, .1, .22), d) for x in (-.45, .3)]; B((-.08, 0, 1.47), (.86, .12, .07), d)
@pair3d('bevel', 'A field radio, same shapes and materials', 'Perfect corners: razor sharp and fake', 'Bevels: rounded edges catch a line of light', e=.95)
def _(g): studio(None, extra=lambda: gizmo(.028 if g else 0), shape='none', cam_kw=dict(loc=(-1.7, -4.2, 2.1), target=(0, 0, .82), lens=62))
@pair3d('weighted-normals', 'A beveled steel crate with one bevel segment', 'Averaged normals: flat faces look puffy', 'Weighted normals: big faces read as flat', e=.95)
def _(g):
    def ex():
        m = mat('#8b98a6', .24, .85)
        for l, s, r in (((0, 0, .62), (1.7, 1.1, 1.1), 0), ((.15, .1, 1.42), (.9, .7, .5), .5)):
            o = box(l, s, m, rot=(0, 0, r), bevel=0); b = o.modifiers.new('b', 'BEVEL'); b.width = .05; b.segments = 1; b.harden_normals = False; o.data.polygons.foreach_set('use_smooth', [True]*6)
            if g: w = o.modifiers.new('w', 'WEIGHTED_NORMAL'); w.weight = 100
    studio(None, extra=ex, shape='none', cam_kw=dict(loc=(-2.1, -4.1, 2.3), target=(0, 0, .8), lens=60))
@pair3d('smoothing-groups', 'A machined brass gear', 'Everything smoothed: smears around hard edges', 'Hard edges split: crisp teeth, smooth rim', e=.95)
def _(g):
    def ex():
        n = 14; pr = []
        for i in range(n):
            for a, r in ((0, .78), (.12, .78), (.2, 1.), (.42, 1.), (.5, .78)): t = 2*math.pi*(i+a)/n; pr.append((r*math.cos(t), r*math.sin(t)))
        N_ = len(pr); inn = [(.3*math.cos(math.atan2(y, x)), .3*math.sin(math.atan2(y, x))) for x, y in pr]; v = [(x, y, z) for z in (-.17, .17) for x, y in pr]+[(x, y, z) for z in (-.17, .17) for x, y in inn]; q = lambda a, b, i: a*N_+i % N_ if b is None else 0
        f = [(i, (i+1) % N_, N_+(i+1) % N_, N_+i) for i in range(N_)]+[(2*N_+(i+1) % N_, 2*N_+i, 3*N_+i, 3*N_+(i+1) % N_) for i in range(N_)]+[(N_+i, N_+(i+1) % N_, 3*N_+(i+1) % N_, 3*N_+i) for i in range(N_)]+[((i+1) % N_, i, 2*N_+i, 2*N_+(i+1) % N_) for i in range(N_)]
        o = mesh(v, f, mat('#d2a24a', .26, 1.), (0, 0, 1.1), smooth=True); o.rotation_euler = (math.radians(68), .12, .35); g and o.data.set_sharp_from_angle(angle=math.radians(32)); lathe((0, .5, 0), [(1e-3, 0), (.5, 0), (.5, .06), (.12, .1), (.1, .9), (1e-3, .9)], mat('#2a2a2c', .5))
    studio(None, extra=ex, shape='none', cam_kw=dict(loc=(-.6, -5, 1.8), target=(0, 0, 1.08), lens=66))
@pair3d('silhouette-detail', 'A cart wheel against the sky, 240 triangles each', 'Triangles spent on face detail: rim is a hexagon', 'Triangles spent on the outline: the rim is round')
def _(g):
    day(28, -35, 4.5); box((0, 6, -.05), (60, 60, .1), mat('#6d7546', .95), bevel=0); w = wood('#4a2d18', '#8f6038'); n = 28 if g else 7
    o = lathe((0, 0, 1.12), [(.86, -.07), (1.04, -.07), (1.04, .07), (.86, .07), (.86, -.07)], w, n, rot=(math.pi/2, 0, .3), smooth=False); [setattr(box((0, 0, 1.12), (1.86, .08, .08), w, bevel=0), 'rotation_euler', (__import__('mathutils').Euler((math.pi/2, 0, .3)).to_matrix() @ __import__('mathutils').Euler((0, 0, i*math.pi/4)).to_matrix()).to_euler()) for i in range(4)]; cyl((0, 0, 1.12), .18, .24, w, 16 if g else 8, rot=(math.pi/2, 0, .3), bevel=.001)
    if not g: [ball((.95*math.cos(a)*math.cos(.3)+.075*math.sin(.3), .95*math.cos(a)*math.sin(.3)-.075*math.cos(.3), 1.12+.95*math.sin(a)), .045, metal('#3a3633', .5), 8) for a in np.linspace(0, 6.283, 14, endpoint=False)]
    cam((.4, -4.2, .75), (0, 0, 1.12), 50)
@pair3d('kitbashing', 'A desert scout ship', 'Made from scratch: plain, empty shapes', 'Kitbashed: reused parts add real-looking detail', e=.95)
def _(g):
    day(34, -45, 4.6); heightfield(lambda X, Y: .18*np.sin(X*.9+.6*np.sin(Y*.7))+.03*np.sin(X*7+2*np.sin(Y*2))-.2, -30, 30, -8, 60, 420, mat('#c9955f', .95)); m = mat('#c9c3b4', .5, .2, nodes=lambda n: dict(base=n.ramp(nz(n, 1.3, 8), (.35, '#9f9686'), (.65, '#d6cfbf')))); o_ = mat('#b5502a', .5); k = metal('#5b5a58', .4)
    box((0, 0, 1.25), (4.2, 1.5, .9), m, bevel=.12); mesh([(-2.1, -.6, .9), (-2.1, .6, .9), (-2.1, .6, 1.6), (-2.1, -.6, 1.6), (-3.6, 0, 1.0)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], m); [box((x, y, .35), (.25, .25, 1.1), k) for x in (-1.3, 1.4) for y in (-.6, .6)]; box((-.9, 0, 1.85), (1.3, .9, .5), mat('#27384a', .08), bevel=.1)
    if g:
        for y in (-.98, .98): lathe((1.2, y, 1.35), [(1e-3, -1.1), (.24, -1.1), (.36, -.9), (.38, .3), (.3, .7), (.34, .9), (.27, 1.0), (.2, .8)], k, 40, rot=(0, math.pi/2, 0)); [torus((1.2+x, y, 1.35), .38, .025, o_, rot=(0, math.pi/2, 0)) for x in (-.7, -.3, .1)]
        [cyl((x, -.79, 1.32), .17, .1, k, 24, rot=(math.pi/2, 0, 0)) for x in (-1.6, -1.15)]; [box((-.6+i*.27, -.78, 1.1), (.2, .08, .34), k) for i in range(3)]; [cyl((.1, -.82, 1.6-.1*i), .03, 3.2-.5*i, k, 12, rot=(0, math.pi/2, 0)) for i in range(3)]; box((.9, 0, 1.78), (1.3, .8, .24), k); [box((.45+i*.22, 0, 1.92), (.1, .7, .12), o_) for i in range(5)]; lathe((1.75, .3, 1.7), [(1e-3, .55), (.28, .68), (.42, .85), (.4, .85), (.26, .7), (1e-3, .58)], m, 40, rot=(-.5, .2, 0)); cyl((1.75, .3, 1.95), .03, .6, k); cyl((.25, -.3, 2.4), .012, 1.3, k); wheel((-1.9, -.8, 1.35), .3, m=k); box((1.95, 0, 1.25), (.35, 1.2, .6), k); barrel((.2, -1.05, .95), .6, rot=(0, math.pi/2, 0)); box((-2.0, -.78, 1.0), (.5, .06, .18), o_)
    person((-3.1, -1.6, -.05), 1.75, rot=.6); cam((-3.2, -8, 1.9), (-.3, 0, 1.3), 42)
@pair3d('modular-kit', 'A castle wall built from three reusable pieces', 'Odd sizes placed by eye: gaps and overlaps', 'Modular kit: every piece snaps to a 2 m grid')
def _(g):
    day(34, -30, 4.4); box((0, 10, -.05), (80, 60, .1), mat('#66713f', .95), bevel=0); s = brick('#8a8172', '#aba08d', '#5e564a', s=.62, axes='xz'); r = np.random.default_rng(8); j = (lambda a: 0.) if g else (lambda a: float(r.uniform(-a, a)))
    def wall(x): x += j(.24); z = j(.17); y = j(.22); w = 2+j(.2); box((x, y, 1.5+z), (w, .8, 3), s, bevel=.02); box((x, y, 3.08+z), (w, 1.0, .18), s, bevel=.02); [box((x+q*w/2, y, 3.42+z), (.56, .8, .5), s, bevel=.02) for q in (-.5, .5)]
    def tower(x): x += j(.25); z = j(.15); y = j(.2); box((x, y, 2.4+z), (2, 2, 4.8), s, bevel=.02); box((x, y, 4.88+z), (2.3, 2.3, .2), s, bevel=.02); [box((x+a, y-.95, 5.24+z), (.5, .3, .54), s, bevel=.02) for a in (-.9, 0, .9)]
    def gate(x): x += j(.1); z = j(.12); y = j(.1); [box((x+q*.78, y, 1.1+z), (.44, .9, 2.2), s, bevel=.02) for q in (-1, 1)]; box((x, y, 2.6+z), (2, .9, .8), s, bevel=.02); box((x, y+.2, 1.1+z), (1.12, .1, 2.2), wood('#3a2413', '#6e4626', axis=2)); box((x, y, 3.08+z), (2, 1.0, .18), s, bevel=.02); [box((x+q, y, 3.42+z), (.56, .8, .5), s, bevel=.02) for q in (-.5, .5)]
    tower(-6); wall(-4); wall(-2); gate(0); wall(2); wall(4); tower(6); person((1.6, -1.6, 0), 1.75, rot=2.5); cam((-1.2, -13, 2.6), (0, 0, 2.2), 38)

def plan(kind, g):
    """A top-down map of a town: which objects get drawn."""
    r = np.random.default_rng(11); B = []; cx, cy = 238, 318; wall = (120, 356, 170, 12)
    while len(B) < 130:
        x, y = r.uniform(10, 466), r.uniform(10, 344); s = r.choice([5, 5, 5, 9, 16, 22]); 
        if all(abs(x-a)+abs(y-b) > (s+t)*.95 for a, b, t in B) and np.hypot(x-cx, y-cy) > 34 and not (105 < x < 372 and 158 < y < 196): B.append((x, y, s))
    inside = lambda x, y, s: y < cy and abs(x-cx) < (cy-y)*.75+s*1.2; seen = lambda x, y, s: any(y+q > 170 or not (120 < cx+(x+p-cx)*(170-cy)/(y+q-cy+1e-6) < 356) for p in (-s/2, s/2) for q in (-s/2, s/2)); near = lambda x, y, s: np.hypot(x-cx, y-cy) < {5: 110, 9: 170, 16: 270, 22: 400}[int(s)]
    ok = {'frustum': lambda *a: inside(*a) if g else True, 'occ': lambda *a: inside(*a) and (seen(*a) or not g), 'dist': lambda *a: inside(*a) and (near(*a) or not g)}[kind]; n = 0
    o = f'<path d="M{cx} {cy}L{cx-239} 0H{cx+239}Z" fill="#f5e6b0" fill-opacity=".16"/>'
    for x, y, s in B:
        k = ok(x, y, s); n += k; c = '#ff9a4a' if k else '#5b6a85'; o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s*.55:.1f}" fill="{c}"/>' if s < 12 else f'<g transform="rotate({(x*7) % 40-20:.0f} {x:.0f} {y:.0f})"><rect x="{x-s*.7:.0f}" y="{y-s*.5:.0f}" width="{s*1.4:.0f}" height="{s}" fill="{c}"/><path d="M{x-s*.7:.0f} {y:.0f}h{s*1.4:.0f}" stroke="#00000055"/></g>'
    if kind == 'occ': o += f'<rect x="{wall[0]}" y="162" width="236" height="12" fill="#c9c3b4"/><text x="238" y="190" text-anchor="middle" font-size="13" fill="#c9c3b4">castle wall</text>'+(f'<path d="M120 162L{cx-(cx-120)*(cy-0)/(cy-162):.0f} 0H{cx+(cx-120)*cy/(cy-162):.0f}L356 162Z" fill="#000" fill-opacity=".32"/>' if g else '')
    if kind == 'dist' and g: o += ''.join(f'<circle cx="{cx}" cy="{cy}" r="{q}" fill="none" stroke="#fff" stroke-opacity=".45" stroke-dasharray="4 5"/>' for q in (110, 170, 270))
    o += f'<path d="M{cx} {cy-13}l10 22h-20z" fill="#fff"/>'+tag(464, 326, f'{n} of 130 drawn', s=15, anchor='end', fill='#000'); return svg(o, bg='#1b2536')[..., :3]
@still('frustum-culling', 'A town from above: orange objects are drawn', 'Everything is drawn, even behind the camera', 'Frustum culling: only what the camera could see')
def _(g): return plan('frustum', g)
@still('occlusion-culling', 'The same town with a castle wall in the way', 'Hidden houses are drawn, then covered up', 'Occlusion culling: skip what the wall hides')
def _(g): return plan('occ', g)
@still('distance-culling', 'The same town: dots are small props', 'Tiny far props are still drawn', 'Distance culling: small things vanish sooner')
def _(g): return plan('dist', g)
@still('instancing', 'Code that draws 5,000 trees', 'One draw call per tree: 5,000 calls', 'Instancing: one call, 5,000 copies')
def _(g): return code('''for tree in trees:            # 5,000
!   bind_mesh(tree.mesh)
!   bind_material(tree.material)
!   set_uniform("model", tree.matrix)
!   draw(tree.mesh.index_count)

# The CPU sends the same mesh
# and material 5,000 times.''' if not g else '''+matrices = buffer([t.matrix for t in trees])

bind_mesh(pine)
bind_material(pine_mat)
+bind_buffer("models", matrices)
+draw_instanced(pine.index_count,
+               instance_count=5000)

# The shader reads its own matrix
# with the instance number.''')
@still('indirect-draw', 'Code that draws only the visible rocks', 'GPU results wait for the CPU: a stall', 'Indirect draw: the GPU fills in the count itself')
def _(g): return code('''dispatch(cull_rocks)      # on the GPU
!wait_for_gpu()
!count = read_back(visible_count)

for i in range(count):    # on the CPU
!   draw(rocks[i])

# The CPU sits idle until the GPU
# answers, then the GPU waits.''' if not g else '''+dispatch(cull_rocks)     # on the GPU
#   writes visible rocks to a list
#   writes instance_count to `args`

+barrier(args, INDIRECT_ARGUMENT)
+draw_indexed_indirect(args)

# The CPU never learns the count.
# It sends the same two commands
# for 100 rocks or 100,000.''')

FL = lambda: np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32))
def tiles(n=512):
    x, y = grid(n, n); t = n/8; k = ((x//t+y//t) % 2); c = np.where(k[..., None] > 0, np.array([.72, .64, .50]), np.array([.10, .13, .20]))*(.8+.4*noise(n, n, 20, 3, 4, True)[..., None]); e = np.minimum(x % t, y % t); return c*np.where((e < 3)[..., None], .35, 1)
def floorplane(mode):
    X, Y = FL(); hz = 170; b = np.maximum(Y-hz+.5, .5); z = 420*1.4/b; wx = (X-W/2)/420*z; s = 512/4.; u, v = wx*s, z*s; t = tiles(); dz = z*z/(420*1.4)*s; du = z/420*s
    if mode == 'none': o = nearest(t, 512, 512)[(v.astype(int)) % 512, (u.astype(int)) % 512]
    else:
        P_ = [t]
        while P_[-1].shape[0] > 1: q = P_[-1]; P_.append((q[::2, ::2]+q[1::2, ::2]+q[::2, 1::2]+q[1::2, 1::2])/4)
        def mip(u, v, l):
            l = np.clip(l, 0, 9); i = np.floor(l).astype(int); f = (l-i)[..., None]; o = np.zeros((*u.shape, 3))
            S_ = [sample(p, (u/2**k-.5) % p.shape[1], (v/2**k-.5) % p.shape[0], mode='grid-wrap') for k, p in enumerate(P_)]+[None]; S_[-1] = S_[-2]; A = np.stack(S_); a = np.take_along_axis(A, i[None, ..., None], 0)[0]; b_ = np.take_along_axis(A, i[None, ..., None]+1, 0)[0]; return a+(b_-a)*f
        if mode == 'tri': o = mip(u, v, np.log2(np.maximum(np.maximum(du, dz), 1)))
        else: n = 16; l = np.log2(np.maximum(np.maximum(du, dz/n), 1)); o = sum(mip(u, v+dz*((k+.5)/n-.5), l) for k in range(n))/n
    sky_ = mix(np.array([.55, .68, .85]), np.array([.12, .26, .55]), np.clip(1-Y/hz, 0, 1)[..., None]); f = np.exp(-z/60)[..., None]; return srgb(np.where((Y > hz)[..., None], mix(np.array([.55, .68, .85]), o*1.2, f), sky_))
@still('mipmapping', 'A tiled plaza running to the horizon', 'No mipmaps: far tiles break into noise', 'Mipmaps: far tiles settle into an even tone')
def _(g): return inset(floorplane('tri' if g else 'none'), (196, 114, 64, 34), (258, 222), 3.1)
@still('anisotropic-filtering', 'The same plaza seen at a low angle', 'Mipmaps alone: the middle distance goes blurry', 'Anisotropic 16×: tiles stay sharp farther out')
def _(g): return inset(floorplane('an' if g else 'tri'), (196, 114, 64, 34), (258, 222), 3.1)
@still('texture-streaming', 'Two paintings, one near and one far', 'Fixed 64 px for both: the near one is a blur', 'Streaming: near gets 1,024 px, far gets 64 px')
def _(g):
    art = lambda n: (lambda im: nearest(fit(im, n, n, Image.BOX), W, W))(svg('<rect width="476" height="476" fill="#e8b45a"/><path d="M0 300q120-90 240-30t236-60v266H0z" fill="#2f5f6b"/><path d="M0 360q140-60 260 0t216-30v146H0z" fill="#17343f"/><circle cx="330" cy="130" r="62" fill="#c8432b"/><path d="M96 372V190l54-60 54 60v182z" fill="#f3e6cf"/><path d="M84 196l66-78 66 78z" fill="#8c2f2c"/><rect x="134" y="300" width="34" height="72" fill="#4a2413"/><rect x="118" y="216" width="22" height="30" fill="#2f5f6b"/><rect x="160" y="216" width="22" height="30" fill="#2f5f6b"/><text x="238" y="452" font-family="Bricolage" font-weight="800" font-size="46" text-anchor="middle" fill="#f3e6cf">HARBOR 1908</text>', W, W)[..., :3])
    X, Y = FL(); o = mix(np.array([.34, .30, .36]), np.array([.22, .19, .25]), (X/W)[..., None])*(.95+.1*noise(H, W, 4, 1)[..., None]); o = np.where((Y > 470)[..., None], np.array([.20, .13, .09]), o); f = lambda a, x, y, s: over(o, svg(f'<rect x="{x-9}" y="{y-9}" width="{s+18}" height="{s+18}" fill="#6b4a24"/><rect x="{x-4}" y="{y-4}" width="{s+8}" height="{s+8}" fill="#d9b15a"/>'))
    o = f(o, 26, 22, 270); q = fit(art(1024 if g else 64), 405, 405, Image.BICUBIC); o[33:438, 39:444] = q; o = f(o, 372, 110, 64); o[165:261, 558:654] = fit(art(64), 96, 96, Image.BICUBIC); return draw(o, tag(161, 322, '1,024 px' if g else '64 px', anchor='middle')+tag(404, 190, '64 px', anchor='middle'))
@still('collision-proxy', 'A castle gate and the shape used for physics', 'One box: the doorway is blocked for the player', 'Simple proxy: three boxes match how you move')
def _(g):
    b = '<rect width="476" height="360" fill="#a9c4dc"/><rect y="296" width="476" height="64" fill="#7a8a52"/><path d="M96 296V120h36V88h40v32h36V88h60v32h36V88h40v32h36v176h-92V214a50 50 0 0 0-100 0v82z" fill="#8f8675"/>'+''.join(f'<rect x="{x}" y="{y}" width="30" height="14" fill="#7c7363"/>' for x, y in ((108, 150), (150, 186), (112, 226), (330, 156), (300, 190), (338, 240), (210, 132), (256, 142)))+'<g transform="translate(238 296)"><path d="M-17 0q-5-56 17-66 22 10 17 66z" fill="#8c2f2c"/><circle cy="-70" r="13" fill="#a83a34"/></g>'
    q = [(96, 120, 284, 176)] if not g else [(96, 120, 92, 176), (288, 120, 92, 176), (188, 120, 100, 44)]; b += ''.join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{"#19c37d" if g else "#ff3b30"}" fill-opacity=".32" stroke="{"#0a7a4b" if g else "#b3140b"}" stroke-width="3"/>' for x, y, w, h in q); return svg(b)[..., :3]
@pair3d('pivot-point', 'A tavern door opened by 70 degrees', 'Pivot in the middle: the door spins in place', 'Pivot at the hinge: it swings like a door')
def _(g):
    reset('#0a0c12', .15); w = wood('#3a2413', '#7a5030', axis=2); pl = mat('#cdb892', .9, nodes=lambda n: dict(bump=nz(n, 8, 6))); [box((x, 1, 1.5), (2.6, .2, 3.2), pl, bevel=0) for x in (-1.9, 1.9)]; box((0, 1, 2.7), (1.3, .2, .9), pl, bevel=0); [box((x, .95, 1.1), (.14, .34, 2.3), wood('#2a180c', '#54351d', axis=2)) for x in (-.62, .62)]; box((0, .95, 2.3), (1.4, .34, .16), wood('#2a180c', '#54351d')); box((0, 2, -.05), (9, 9, .1), stone('#4a443b', '#7d7464'), bevel=0); box((0, 3.6, 1.5), (5, .1, 3.2), mat('#8a6238', .9), bevel=0)
    a = math.radians(-70); px = -.54 if g else 0.; C_ = lambda x, y, z: (px+(x-px)*math.cos(a)-y*math.sin(a), .93+(x-px)*math.sin(a)+y*math.cos(a), z); o = box(C_(0, 0, 1.12), (1.08, .07, 2.18), w, rot=(0, 0, a)); [box(C_(0, -.05, z), (1.02, .02, .09), metal('#2e2b28', .5), rot=(0, 0, a)) for z in (.5, 1.75)]; ball(C_(.42, -.09, 1.1), .04, metal('#d9b15a', .25), 24)
    light('POINT', (.3, 2.4, 2.0), power=170, color='#ffb25e', size=.15); light('AREA', (-2.6, -3, 3.4), (0, 1, 1), 130, '#a9c4ff', 1.4); cam((.55, -3.9, 1.75), (0, 1, 1.25), 40)
@still('quad-overdraw', 'A small far disc, enlarged: colors show repeated shading', 'Thin fan: many pixels are shaded 2 or 3 times', 'Compact triangles: less repeated work')
def _(g):
    n = 24; an = np.linspace(0, 2*np.pi, n, endpoint=False); R = 17; c = np.array([26.4, 20.3]); V = c+R*np.stack([np.cos(an), np.sin(an)], -1); T = []
    if not g: T = [(0, i, i+1) for i in range(1, n-1)]
    else:
        def cut(ix):
            if len(ix) < 3: return
            m = len(ix); a, b = ix[0], ix[m//2]; k = max(range(1, m-1), key=lambda i: 0) if False else m//2; T.append((ix[0], ix[m//3], ix[2*m//3])); cut(ix[0:m//3+1]); cut(ix[m//3:2*m//3+1]); cut(ix[2*m//3:]+[ix[0]])
        cut(list(range(n)))
    h, w = 40, 52; y, x = np.mgrid[0:h, 0:w]+.5; cost = np.zeros((h, w)); own = np.zeros((h, w), int); sh = 0; use = 0
    for ti, t in enumerate(T):
        a, b, d = V[list(t)]; e = lambda p, q: (q[0]-p[0])*(y-p[1])-(q[1]-p[1])*(x-p[0]); s = np.sign((b[0]-a[0])*(d[1]-a[1])-(b[1]-a[1])*(d[0]-a[0])); m = (s*e(a, b) >= 0) & (s*e(b, d) >= 0) & (s*e(d, a) >= 0); q = m.reshape(h//2, 2, w//2, 2).any((1, 3)); cost += np.kron(q, np.ones((2, 2))); own[m] = ti+1; sh += q.sum()*4; use += m.sum()
    P_ = np.array([[.07, .09, .14], [.12, .42, .52], [.95, .72, .2], [.95, .35, .15], [.9, .1, .2], [1, .6, .9]]); o = P_[np.clip(cost, 0, 5).astype(int)]; o = nearest(o+0., 714, 540); L = ''.join('<path d="M'+'L'.join(f'{V[i][0]*476/52:.1f} {V[i][1]*9:.1f}' for i in t)+'z" fill="none" stroke="#fff" stroke-opacity=".75" stroke-width="1.2"/>' for t in T); return draw(o, L+tag(12, 322, f'{len(T)} triangles, {sh/use:.2f} shades per pixel', fill='#000'))
