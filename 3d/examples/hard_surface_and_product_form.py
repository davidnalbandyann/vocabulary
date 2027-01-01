"""Hard-surface and product form: what makes a made object look engineered."""
from props import *
M4 = __import__('mathutils').Matrix
def prism(pts, h, m, loc=(0, 0, 0), rot=(0, 0, 0), bevel=0., seg=3, smooth=True, taper=1.):
    """Extrudes a closed outline (x, y) upward by h."""
    n = len(pts); v = [(x, y, 0) for x, y in pts]+[(x*taper, y*taper, h) for x, y in pts]; F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]+[tuple(range(n))[::-1], tuple(range(n, 2*n))]; o = mesh(v, F, m, loc); o.rotation_euler = rot
    if bevel: b = mod(o, 'BEVEL', width=bevel, segments=seg, limit_method='ANGLE', angle_limit=.8, harden_normals=True)
    if smooth:
        for p in o.data.polygons: p.use_smooth = len(p.vertices) == 4
    return o
def rrect(w, h, r, k=14, p=2.):
    """Rounded rectangle. p = 2 is a circular corner, higher p is a superellipse corner with the same feel of radius."""
    o = []
    for cx, cy, a0 in ((1, 1, 0), (-1, 1, pi/2), (-1, -1, pi), (1, -1, 3*pi/2)):
        for i in range(k+1): t = a0+pi/2*i/k; c, s = math.cos(t), math.sin(t); o.append((cx*(w/2-r)+r*math.copysign(abs(c)**(2/p), c), cy*(h/2-r)+r*math.copysign(abs(s)**(2/p), s)))
    return o

def stripes(n=9, a=.02, b=1.6):
    """Zebra world: bands of light that reflective surfaces pick up."""
    w = b3d.C.scene.world; t = w.node_tree; g = N(t); q = g('ShaderNodeSeparateXYZ', {0: g('ShaderNodeTexCoord').outputs['Generated']}); ang = g.math('ARCTAN2', q.outputs[0], q.outputs[1]); s = g.math('GREATER_THAN', g.math('SINE', g.math('MULTIPLY', ang, n)), 0.); t.links.new(g.mix(s, '#050608', '#ffffff'), t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = b
@pair3d('curvature-continuity', 'The corner of a chrome phone, under striped light', 'G1 corner: stripes jump from wide to thin', 'G2 corner: stripes stay even all the way round', e=.9)
def _(g):
    reset(); stripes(13); n = 260
    def prof(g):
        a = np.linspace(0, 1, n)
        if g: th = lambda s: 3*s*s-2*s**3; L = 2.0
        else: th = lambda s: np.clip((s-.36)/.28, 0, 1); L = 2.0
        t = th(a)*pi/2; x = np.cumsum(np.cos(t))*L/n; y = np.cumsum(np.sin(t))*L/n; return np.stack([x, y], 1)
    p = prof(g); mid = p[n//2]; p = p-mid; q = [(x+.0, y) for x, y in p]; c = mat('#dfe3e8', .0, 1.); v = []; ys = np.linspace(-.9, .9, 24)
    for z in ys:
        for x, y in q: v.append((x, y, z))
    F = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(23) for i in range(n-1)]; o = mesh(v, F, c, (0, 0, .95), smooth=True); o.rotation_euler = (0, 0, -pi/4)
    e = mesh([(x, y, .9+.0) for x, y in q]+[(-.9, .9, .9)], [tuple(range(n+1))], mat('#14161a', .25), (0, 0, .95)); e.rotation_euler = (0, 0, -pi/4)
    light('AREA', (-2, -4, 4), (0, 0, 1), 200, size=2); box((0, 3, 0), (9, .1, 6), mat('#3a3f47', .9), bevel=0).visible_glossy = False
    cam((0, -4.4, 2.3), (0, .15, 1.0), 62)

def earbuds(gap, off=0., wob=0.):
    w = mat('#f0eee9', .28, Coat_Weight=.4); r = rrect(1.9, 1.5, .62, 20, 2.6)
    prism(r, .62, w, (0, 0, .12), bevel=.10, seg=6); o = prism(r, .34, w, (off, 0, .74+gap), bevel=.10, seg=6); o.rotation_euler = (0, wob, 0); prism(rrect(1.7, 1.3, .55, 16, 2.6), .5, mat('#08090a', .9), (0, 0, .5))
    cyl((0, -.775, .58), .035, .03, glow('#57ff8a', 4), rot=(pi/2, 0, 0))
@pair3d('shut-line', 'The case of wireless earbuds', 'The gap is wide on one side and steps over', 'Shut line: one thin, even gap all the way', e=1.)
def _(g): stage(lambda: earbuds(.018) if g else earbuds(.055, .045, .035), '#7f95a8', loc=(-1.5, -4.6, 2.0), target=(0, 0, .58), lens=74)

def hull(blocks):
    m = mat('#9aa3ab', .5, .35); d = mat('#4d545c', .5, .4)
    for (x, y, sx, sy, h, c) in blocks: box((x, y, .5+h/2), (sx, sy, h), d if c else m, bevel=.008, seg=2)
    box((0, 0, .25), (4.4, 2.8, .5), m, bevel=.02); [box((x, 0, .505), (.012, 2.8, .012), mat('#2a2f35', .8), bevel=0) for x in (-1.5, 1.2)]
@pair3d('greebles', 'The hull of a cargo spaceship', 'Detail everywhere: gray noise, no scale', 'Greebles grouped, next to calm plating', e=1.)
def _(g):
    def ex():
        r = random.Random(5); B = []
        if not g:
            for i in range(26):
                for j in range(16): B.append((-2.1+i*.168+r.uniform(-.03, .03), -1.3+j*.17+r.uniform(-.03, .03), r.uniform(.07, .16), r.uniform(.07, .16), r.uniform(.03, .11), r.random() < .4))
        else:
            for cx, cy, n, R in ((-.72, .15, 70, .52), (.72, .62, 22, .26)):
                for k in range(n): a, q = r.uniform(0, 6.28), r.random()**.6*R; B.append((cx+q*math.cos(a)*1.25, cy+q*math.sin(a), r.uniform(.05, .2), r.uniform(.05, .2), r.uniform(.03, .2)*(1.3-q/R*.7), r.random() < .4))
            B += [(-.72, .15, 1.5, 1.2, .03, 1), (.72, .62, .75, .6, .03, 1), (.9, -.75, 1.2, .5, .035, 0)]
            tube([(-.1, .2, .58), (.1, .2, .62), (.25, .55, .62), (.45, .6, .58)], .035, metal('#b08a4a', .3))
        hull(B); [cyl((x, y, .5), .10, .05, glow('#ff6a2a', 5)) for x, y in ((1.75, -1.1), (1.75, 1.1))]
    stage(ex, '#20252e', key=420, rim=300, loc=(-1.6, -4.0, 2.9), target=(0, 0, .45), lens=50)

@pair3d('recess', 'The control panel of a synthesizer', 'Parts sit on top like stickers', 'Recess: pockets hold the screen and the pads', e=1.)
def _(g):
    def ex():
        bd = mat('#e5ded0', .45); o = outward(box((0, 0, .45), (2.7, 1.7, .5), bd, bevel=0)); dk = mat('#1c1f24', .35); pads = [(-.12+i*.34, -.45+j*.34) for i in range(4) for j in range(2)]; cols = ['#e4572e', '#f3a712', '#2e86ab', '#4f9d69']
        cuts = [(-.72, .42, .95, .5)]+[(x, y, .29, .29) for x, y in pads]+[(.42, .48, 1.2, .26)]
        if g:
            V = []; F = []
            for i, (x, y, w, h) in enumerate(cuts): q = [(x+a*w/2, y+b*h/2, z) for a in (-1, 1) for b in (-1, 1) for z in (.58, .9)]; k = len(V); V += q; F += [tuple(k+j for j in f) for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
            c = outward(mesh(V, F, mat('#b9b09c', .5))); mod(o, 'BOOLEAN', operation='DIFFERENCE', object=c, material_mode='TRANSFER'); bake_mods(o); c.hide_render = True
        mod(o, 'BEVEL', width=.012, segments=3, limit_method='ANGLE')
        z = .60 if g else .72; box((-.72, .42, z), (.9 if g else .95, .45 if g else .5, .03), mat('#0c2a33', .08, Coat_Weight=1., emit='#1fc7c0', es=.35), bevel=.006); text('128 BPM', (-.72, .46 if g else .36, z+.018), .15, glow('#8ffcf4', 3), (0, 0, 0), .002)
        for i, (x, y) in enumerate(pads): box((x, y, (.68 if g else .745)), (.24, .24, .13 if g else .08), mat(cols[i//2], .4), bevel=.03)
        for i in range(4): x = -.0+i*.28; cyl((x, .48, .70 if g else .78), .09, .2, dk, bevel=.02); box((x, .44, .81 if g else .89), (.014, .08, .01), mat('#fff'), bevel=0)
        cyl((-.95, -.28, .78), .26, .16, dk, bevel=.03); box((-.95, -.12, .865), (.02, .1, .01), mat('#ff7a3a'), bevel=0)
    stage(ex, '#7d8a80', loc=(-.9, -3.9, 3.2), target=(0, -.02, .5), lens=62)

def speaker(r1, r2, r3, lift=0.):
    b = mat('#2c6e6a', .35); gr = mat('#15181b', .7); s = metal('#d2d6da', .22); B = lambda l, z, m, r: box(l, z, m, bevel=max(r, .002), seg=8)
    B((0, 0, .98), (1.25, .85, 1.7), b, r1); [cyl((0, -.43, z), R, .06, s, rot=(pi/2, 0, 0), bevel=max(r3, .002)) for z, R in ((.68, .43), (1.42, .25))]; [lathe((0, -.46, z), [(1e-3, .0), (R*.3, .01), (R*.34, .03), (R*.9, -.05), (R*.95, .03), (R, .03)], gr, rot=(pi/2, 0, 0)) for z, R in ((.68, .38), (1.42, .2))]
    B((.44, -.43, 1.72), (.14, .05, .05), s, r3); [B((x, 0, .09), (.16, .5, .1), s, r2) for x in (-.4, .4)]; B((0, .0, 1.845), (.55, .2, .05), s, r2)
@pair3d('edge-hierarchy', 'A bookshelf speaker', 'Every edge has the same tiny radius', 'Edge hierarchy: large on the body, small on parts', e=1.)
def _(g): stage(lambda: speaker(.19, .035, .010) if g else speaker(.012, .012, .012), '#d9c7a8', loc=(-1.9, -4.4, 1.9), target=(0, 0, .95), lens=62)

@pair3d('taper', 'A lounge chair', 'Straight legs and slabs: blocky and heavy', 'Taper: legs and edges get thinner at the ends', e=1.)
def _(g):
    def ex():
        w = wood('#6b3d1c', '#b9793f', axis=2); f = cloth('#d98b2b', 30); t = .45 if g else 1.
        for x in (-.62, .62):
            for y, l in ((-.55, -.10), (.5, .14)):
                a = np.array((x, y, .62)); b = np.array((x*1.13 if g else x, y+(l if g else 0), 0.)); k = 20; v = [tuple(p+np.array((math.cos(q)*r, math.sin(q)*r, 0))) for p, r in ((b, .07*t), (a, .07)) for q in np.arange(k)*2*pi/k]; mesh(v, [(i, (i+1) % k, k+(i+1) % k, k+i) for i in range(k)], w, smooth=True)
        def slab(loc, rot, sx, sy, th, tp):
            o = box(loc, (sx, sy, th), f, bevel=0); 
            for q in o.data.vertices:
                if g and q.co.z < 0: q.co.x *= .9; q.co.y *= .9
                if g and q.co.y > 0 and tp: q.co.x *= .80; q.co.z *= .62
            mod(o, 'BEVEL', width=.05, segments=5); mod(o, 'SUBSURF', levels=1, render_levels=1); [setattr(p, 'use_smooth', True) for p in o.data.polygons]; o.rotation_euler = rot; return o
        slab((0, -.05, .72), (.06, 0, 0), 1.45, 1.35, .24, False); slab((0, .68, 1.32), (1.32, 0, 0), 1.45, 1.15, .22, True)
        for s in (-1, 1): box((s*.78, -.02, 1.02), (.09 if not g else .07, 1.2, .07 if not g else .045), w, bevel=.02); box((s*.78, -.5, .82), (.07 if not g else .05, .07, .4), w, bevel=.015); box((s*.78, .5, .82), (.07 if not g else .05, .07, .4), w, bevel=.015)
    stage(ex, '#9fb0a6', loc=(-2.4, -4.5, 2.0), target=(0, .1, .82), lens=56)

@pair3d('shadow-gap', 'A concrete plinth holding a bronze cast', 'Block meets floor: it looks stuck down', 'Shadow gap: a dark line makes it float', e=1.)
def _(g):
    def ex():
        c = stone('#9b9891', '#c3c0b8', 1.5, .8, .15); h = .09; 
        if g: box((0, 0, h/2), (1.05, 1.05, h), mat('#0a0a0b', .9), bevel=0)
        box((0, 0, .45+(h if g else 0)), (1.3, 1.3, .9), c, bevel=.006); z = .9+(h if g else 0)
        if g: box((0, 0, z+.02), (.62, .5, .045), mat('#0a0a0b', .9), bevel=0); z += .04
        box((0, 0, z+.07), (.8, .66, .14), mat('#1b1c1f', .3), bevel=.004); br = metal('#9c6a35', .28); pts = [(.26*math.cos(a)*(1+.3*math.sin(2*a)), .16*math.sin(a*2), z+.62+.38*math.sin(a)) for a in np.linspace(0, 2*pi, 30)[:-1]]; tube(pts, .085, br, True)
    stage(ex, '#d6d2ca', loc=(-1.6, -5.2, 1.7), target=(0, 0, 1.02), lens=54)

@pair3d('fillet', 'Where the handle joins a stoneware mug', 'Parts collide: a hard line at the join', 'Fillet: a small curve blends handle into wall', e=1.)
def _(g):
    def ex():
        (P, d) = space((-.9, -.75, -.05), (1.25, .75, 1.35), 170); x, y, z = P; r = np.sqrt(x*x+y*y); F = np.maximum(r-.62, np.abs(z-.62)-.60); F = smax(r-.62, np.abs(z-.62)-.60, .08)
        q = np.sqrt((np.sqrt((x-.62)**2+((z-.64)*.88)**2)-.33)**2+(y*.72)**2)-.078; F = smin(F, q, .16) if g else np.minimum(F, q); F = smax(F, -np.maximum(r-.53, .10-z), .03); skin(F, (-.9, -.75, -.05), d, mat('#2f5d8a', .18, Coat_Weight=.7, nodes=lambda g_: dict(base=g_.ramp(nz(g_, 40, 2), (.35, '#1f4566'), (.6, '#3c74a8')))), (0, 0, .03)); lathe((0, 0, .03), [(1e-3, 1.0), (.535, 1.0)], mat('#2a1208', .08, Coat_Weight=1.), 64)
    stage(ex, '#c9a98a', loc=(1.5, -3.9, 2.0), target=(.35, 0, .68), lens=78)

@pair3d('knurling', 'The focus ring and dial of a lens', 'Bare metal: nothing says where to grip', 'Knurling: a cut pattern you can feel', e=1.)
def _(g):
    def ex():
        bl = mat('#1b1d21', .42, .4); s = metal('#cfd3d8', .22); R = (pi/2, 0, 0)
        def ring(r, h, y, m, k=0, dia=False):
            if not g or not k: return cyl((0, y, 1.0), r, h, m, rot=R, n=160, bevel=.015)
            n = k*8; rows = 90; v = []
            for j in range(rows+1):
                for i in range(n):
                    a = i/n*k; b = j/rows*h/(2*pi*r/k); u = lambda q: abs((q % 1)-.5)*2; e = min(1, 8*min(j, rows-j)/rows); q = r-.03*e*(1-min(1, 1.5*min(u(a+b), u(a-b)))) if dia else r-.032*e*(u(a) < .42); t = 2*pi*i/n; v.append((q*math.cos(t), q*math.sin(t), -h/2+h*j/rows))
            o = mesh(v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(rows) for i in range(n)], m, (0, y, 1.0)); o.rotation_euler = R; return o
        ring(.84, .26, .62, s); ring(.80, .42, .28, bl); ring(.84, .44, -.10, bl, 60); ring(.80, .12, -.38, s); ring(.83, .20, -.54, s, 84, True); ring(.78, .10, -.70, bl)
        ball((0, -.62, 1.0), .60, mat('#1a1440', .02, Coat_Weight=1., Coat_Tint='#b0a0ff'), 64, (1, .30, 1)); [text(t, (x, -.765, 1.0+.69*0+z), .1, mat('#fff', .5), (pi/2, 0, 0), .001) for t, x, z in (('50 mm', 0, .655),)]
    stage(ex, '#8d8f94', loc=(-3.0, -3.5, 2.1), target=(0, -.1, .98), lens=62)

@pair3d('loft', 'The neck of a perfume bottle', 'Square body, round neck, a shelf in between', 'Loft: the square turns into the circle', e=1.05, spp=40)
def _(g):
    def ex():
        k = 96; A = np.arange(k)*2*pi/k
        def sec(t, w, z): p = 2+10*(1-t)**2; c, s = np.cos(A), np.sin(A); r = 1/(np.abs(c)**p+np.abs(s)**p)**(1/p); return [(w*r[i]*c[i], w*r[i]*s[i], z) for i in range(k)]
        S_ = [sec(0, .58, z) for z in (.02, .06, .5, .85)]
        S_ += [sec(smooth(0, 1, np.float64(u)), .58-(.58-.17)*float(smooth(0, 1, np.float64(u))), .85+.55*u) for u in np.linspace(.05, 1, 16)] if g else [sec(0, .58, .98), sec(0, .57, 1.0), sec(1, .18, 1.002), sec(1, .17, 1.01), sec(1, .17, 1.40)]
        v = [p for s in S_ for p in s]; n = len(S_); F = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(n-1) for i in range(k)]+[tuple(range(k))[::-1], tuple(range((n-1)*k, n*k))]; o = mesh(v, F, glass('#f6c9b0', 0., 1.45)); [setattr(p, 'use_smooth', len(p.vertices) == 4) for p in o.data.polygons]; mod(o, 'EDGE_SPLIT', split_angle=.8) if not g else None
        box((0, 0, .46), (.92, .92, .78), mat('#e07a4a', 0., Transmission_Weight=1., IOR=1.36), bevel=.04); gd = metal('#d9b36a', .18); cyl((0, 0, 1.43), .19, .07, gd); cyl((0, 0, 1.68), .25, .42, mat('#17181c', .12, Coat_Weight=1.), bevel=.02); box((0, -.6, .42), (.5, .01, .26), mat('#f7f2ea', .6), bevel=0) ; text('SOLENNE', (0, -.607, .39), .1, mat('#222', .5), ext=.001, font='Newsreader-500')
    stage(ex, '#cfa08c', loc=(-1.3, -4.6, 1.9), target=(0, 0, .95), lens=66)

@pair3d('crowned-surface', 'The same glossy refrigerator door in a room', 'Dead flat: one mirror, it looks like a cutout', 'Crowned: the face bulges slightly, light rolls', e=.9)
def _(g):
    def ex():
        m = mat('#1f5a4c', .09, Coat_Weight=1.); W_, H_ = 1.5, 2.3; n = 40; c = .09 if g else 0.
        def slab(z0, z1):
            f = lambda u, v: (-W_/2+W_*u, -.5-c*(1-(2*u-1)**2)*(1-.4*(2*v-1)**2)-(.06 if 1 else 0)*(1-abs(2*u-1)**24)*(1-abs(2*v-1)**24), z0+(z1-z0)*v); U = np.linspace(0, 1, n+1); v = [f(a, b) for b in U for a in U]; o = mesh(v, [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(n) for i in range(n)], m, smooth=True)
        slab(.1, 1.35); slab(1.38, 2.05); box((0, 0, 1.08), (1.48, .96, 1.94), m, bevel=.02); h = metal('#d8dbe0', .15); [tube([(.55, -.58-c, a), (.55, -.70-c, a+.04), (.55, -.70-c, b-.04), (.55, -.58-c, b)], .028, h) for a, b in ((.75, 1.25), (1.46, 1.8))]
        for x in (-2.2, -1.2, -.2, .9): softbox((x*1.6, -6.5, 2.2), (0, 0, 1.1), .55, 3.4, 90, '#fff4e2', True)
    stage(ex, '#c8bfae', loc=(-1.1, -4.3, 1.5), target=(0, 0, 1.08), lens=50, key=60)

@pair3d('character-line', 'The side of an electric car', 'A bare flank: the door looks like a balloon', 'Character line: one crisp crease, then it fades', e=.95)
def _(g):
    def ex():
        m = mat('#2a5bd7', .12, .2, Coat_Weight=1.); nx, nz_ = 900, 400; xs = np.linspace(-2.3, 2.3, nx); zs = np.linspace(.35, 1.5, nz_); X, Z = np.meshgrid(xs, zs); line_z = 1.02+.07*X; amp = .11*np.clip((X+2.1)/1.2, 0, 1)*np.clip((1.9-X)/1.6, 0, 1); d_ = Z-line_z; Y = -.55+.34*((Z-.88)/.6)**2
        if g: Y = Y-amp*np.where(d_ > 0, np.exp(-d_/.30), np.exp(d_/.10))
        v = np.stack([X, Y, Z], -1).reshape(-1, 3); i = np.arange(nx*nz_).reshape(nz_, nx); q = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); cx = v[q].mean(1); k = (np.hypot(cx[:, 0]+1.75, cx[:, 2]-.42) > .47); o = fastmesh(v, q[k], m)
        if g: o.data.edges.foreach_set if 0 else None
        box((0, .35, .9), (4.6, 1.2, 1.1), mat('#0a0b0d', .9), bevel=0); y = lambda x, z: float(np.interp(z, zs, Y[:, int((x+2.3)/4.6*(nx-1))]))
        [tube([(x+.05*(z-.4)*s, y(min(2.2, x+.05*(z-.4)*s), z)-.001, z) for z in np.linspace(.42, 1.48, 30)], .007, mat('#05060a', .9)) for x, s in ((-1.05, 1), (.75, 1))]; box((.42, y(.42, 1.15)-.01, 1.16), (.36, .03, .05), mat('#2a5bd7', .12, .2, Coat_Weight=1.), bevel=.014)
        prism([(-1.0, 0), (1.6, 0), (1.15, .5), (-.35, .5)], .02, mat('#0d1116', .05, Coat_Weight=1.), (0, -.3, 1.5), (pi/2-.35, 0, 0)); ty = mat('#121316', .8); torus((-1.75, -.28, .42), .33, .11, ty, (pi/2, 0, 0)); cyl((-1.75, -.36, .42), .26, .1, metal('#bfc4cb', .2), rot=(pi/2, 0, 0))
        softbox((0, -3.2, 4.6), (0, 0, .9), 5, .8, 300)
    stage(ex, '#8f9499', loc=(-1.4, -5.6, 1.5), target=(-.2, 0, .98), lens=52, key=120)

@pair3d('polished-chamfer', 'An aluminum smartwatch case', 'A plain edge: glass and metal just stop', 'Polished chamfer: a thin mirror line frames it', e=1.)
def _(g):
    def ex():
        al = mat('#3a3f47', .42, .9); r = rrect(1.35, 1.6, .46, 24, 2.8); T = M4.Translation((0, 0, .95)) @ M4.Rotation(.62, 4, 'X') @ M4.Rotation(.0, 4, 'Z'); O = []
        O.append(prism(r, .36, al, bevel=.10 if not g else .05, seg=5)); sc = lambda k: [(x*k, y*k) for x, y in r]
        if g: n = len(r); a = sc(.985); b = sc(.925); O.append(mesh([(x, y, .325) for x, y in sc(1.002)]+[(x, y, .385) for x, y in b], [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)], mat('#f1f3f6', .03, 1.), smooth=True))
        O.append(prism(sc(.915), .03, mat('#050608', .03, Coat_Weight=1.), (0, 0, .36 if g else .345), bevel=.01)); O.append(cyl((.70, .28, .18), .11, .12, al, rot=(0, pi/2, 0), bevel=.02))
        for s in (-1, 1): O.append(box((0, s*1.15, .12), (.95, .85, .12), mat('#c9532f', .6), bevel=.05))
        O.append(text('10:09', (0, -.06, .393 if g else .378), .42, glow('#ffffff', 2.2), (0, 0, 0), .0005, font='Inter-600')); O.append(text('TUE 14', (0, .34, .393 if g else .378), .14, glow('#ff7a4a', 2.5), (0, 0, 0), .0005, font='Inter-600'))
        b3d.C.view_layer.update()
        for o in O: o.matrix_world = T @ o.matrix_world
    stage(ex, '#a9adb3', loc=(-.9, -4.6, 2.2), target=(0, 0, 1.05), lens=72)

@pair3d('material-break', 'A cordless drill', 'One plastic everywhere: a toy', 'Material breaks: grip, body, and metal differ', e=1.)
def _(g):
    def ex():
        y = mat('#f2b01e', .45); bk = mat('#1d1f22', .75) if g else y; gr = mat('#26282c', .9, nodes=lambda q: dict(bump=q('ShaderNodeTexVoronoi', {'Vector': b3d._obj(q, 1.), 'Scale': 45.}).outputs[0]), bs=.9) if g else y; st = metal('#c5c9ce', .22) if g else y; rd = mat('#d3272b', .35) if g else y; R = (0, pi/2, 0)
        cyl((.05, 0, 1.35), .30, 1.15, y, rot=R, bevel=.06); cyl((-.62, 0, 1.35), .26, .22, bk, rot=R, bevel=.05); [box((-.40+i*.07, -.27, 1.35), (.03, .1, .22), bk, bevel=.01) for i in range(4)]
        cyl((.72, 0, 1.35), .24, .22, bk, rot=R, bevel=.03); lathe((.82, 0, 1.35), [(1e-3, 0), (.2, 0), (.2, .2), (.11, .36), (1e-3, .36)], st, rot=R); cyl((1.4, 0, 1.35), .035, .5, st, rot=R, bevel=.005)
        box((-.12, 0, .78), (.34, .30, .95), gr, rot=(0, .16, 0), bevel=.10); box((.12, 0, 1.02), (.12, .14, .2), rd, rot=(0, .16, 0), bevel=.03); box((-.15, 0, .22), (.92, .46, .34), bk, bevel=.07); box((-.15, 0, .41), (.84, .42, .06), y, bevel=.02); text('18V', (-.15, -.235, .16), .17, mat('#ffffff' if g else '#f2b01e', .5), ext=.004)
    stage(ex, '#8ea3ad', loc=(-1.0, -4.9, 1.7), target=(.2, 0, .82), lens=58)

@pair3d('micro-bevel', 'A hi-fi amplifier cut from aluminum', '8 mm rounding everywhere: soft, like soap', '1 mm micro-bevels: crisp, with a bright hairline', e=1., spp=48)
def _(g):
    def ex():
        b = .0055 if g else .045; al = mat('#b9bcc0', .26, metal=1.); dk = mat('#17191c', .38); br = metal('#c79a55', .22); B = lambda l, s, m=al, k=1.: box(l, s, m, bevel=min(b*k, min(s)*.46), seg=5)
        B((0, .10, .50), (2.3, 1.25, .60), dk); B((0, -.56, .50), (2.44, .10, .72)); [B((-.95+i*.19, .14, .84), (.10, 1.05, .09), dk) for i in range(11)]
        for x, r in ((.84, .225), (.36, .12), (.08, .12)):
            cyl((x, -.70, .50), r, .24, al, 96, bevel=b, rot=(pi/2, 0, 0)); box((x, -.823, .50+r*.62), (.018, .012, r*.5), dk, bevel=0)
        for x in (-.87, -.42): B((x, -.615, .55), (.40, .03, .30), dk, .6); box((x, -.632, .55), (.34, .006, .24), glow('#ffca7a', 1.5), bevel=0); tube([(x+.02, -.638, .46), (x+.09 if x < -.5 else x+.05, -.638, .63)], .005, dk, smooth=False)
        [cyl((-1.02+i*.14, -.63, .26), .034, .07, br, 32, bevel=min(b, .012), rot=(pi/2, 0, 0)) for i in range(5)]; [cyl((x, y, .09), .12, .18, br, 64, bevel=min(b, .05)) for x in (-.95, .95) for y in (-.40, .55)]
    stage(ex, '#5d6670', key=240, rim=260, loc=(-1.7, -4.5, 2.1), target=(0, -.05, .48), lens=66)

def hull(seams, mode, a='#c9ccce', b='#aeb3b8'):
    """Painted plates. mode 'tube' wraps the plates around the long axis, 'flat' lays them on a wing."""
    def f(q):
        s = q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeTexCoord').outputs['Object']}); X, Y, Z = s.outputs
        if not seams: return dict(base=col(a))
        v = q('ShaderNodeCombineXYZ', {0: Z, 1: q.math('MULTIPLY', q.math('ARCTAN2', Y, X), .46)}) if mode == 'tube' else q('ShaderNodeCombineXYZ', {0: X, 1: Y})
        big = q('ShaderNodeTexBrick', {'Vector': v, 'Color1': col(a), 'Color2': col(b), 'Mortar': col('#2a2e33'), 'Scale': 1., 'Mortar Size': .0036, 'Mortar Smooth': .1, 'Brick Width': .50, 'Row Height': .241}, offset=.37, offset_frequency=3, squash=.52, squash_frequency=2)
        return dict(base=big.outputs[0], rough=q.math('ADD', .34, q.math('MULTIPLY', big.outputs[1], .4)), bump=q.math('MULTIPLY', big.outputs[1], -1.))
    return mat(nodes=f, rough=.34, bs=.6)

@pair3d('panel-seams', 'A small rescue ship in a hangar', 'One smooth hull: a plastic toy of any size', 'Panel seams: built from plates, so it looks big', e=1., spp=48)
def _(g):
    def ex():
        T, F_ = hull(g, 'tube'), hull(g, 'flat'); og = mat('#e0662a', .35); dk = mat('#202429', .45); st = metal('#8d949c', .3); e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); b4 = set(D_().objects)
        R = ndi.gaussian_filter1d(np.interp(np.linspace(0, 1, 90), [0, .05, .2, .42, .7, .9, 1], [.03, .12, .27, .42, .44, .34, .28]), 3, mode='nearest'); Z = np.linspace(-1.6, 1.25, 90); o = lathe((0, 0, 0), [(1e-3, Z[0]-.02)]+list(zip(R, Z))+[(1e-3, Z[-1])], T, 128, rot=(0, pi/2, 0)); o.scale = (.78, 1.12, 1.)
        ball((-.62, 0, .20), .30, mat('#0e2230', .04, Coat_Weight=1.), 64, (1.75, .78, .72)); torus((1.27, 0, 0), .27, .045, st, (0, pi/2, 0)); cyl((1.24, 0, 0), .24, .05, glow('#63c8ff', 5), 48, rot=(0, pi/2, 0))
        for s in (-1, 1):
            P = [(.05, s*.34), (1.05, s*.34), (1.22, s*1.38), (.72, s*1.38)]; V = [(x, y, -.05+h) for h in (-.03, .03) for x, y in P]; mesh(V, [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], F_, bevel=.012)
            box((.97, s*1.40, -.02), (.72, .07, .30), og, bevel=.02); cyl((.60, s*.80, -.13), .11, .95, T, 48, rot=(0, pi/2, 0)); cyl((1.09, s*.80, -.13), .085, .04, glow('#63c8ff', 5), 32, rot=(0, pi/2, 0)); cyl((.10, s*.80, -.13), .07, .1, dk, 32, rot=(0, pi/2, 0))
        mesh([(.55, -.03, .28), (1.2, -.03, .24), (1.32, -.03, .80), (1.05, -.03, .80), (.55, .03, .28), (1.2, .03, .24), (1.32, .03, .80), (1.05, .03, .80)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], og, bevel=.01)
        [setattr(x, 'parent', e) for x in D_().objects if x not in b4 and x is not e]; e.location = (0, 0, .95); e.rotation_euler = (.0, .05, .42)
    stage(ex, '#3c4652', key=330, rim=260, loc=(-1.6, -4.9, 2.9), target=(.12, 0, .90), lens=51)
