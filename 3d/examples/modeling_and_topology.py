"""Modeling and topology: real meshes with their real edges drawn on top."""
from props import *
import props
RED = '#e0352b'; GRN = '#1c9a55'
def grid(f, nu, nv, cu=False):
    """A quad mesh from f(u, v) -> (x, y, z), u and v in 0..1."""
    U = np.linspace(0, 1, nu+1)[:-1 if cu else None]; V = np.linspace(0, 1, nv+1); v = [f(a, b) for b in V for a in U]; n = len(U); return v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(nv) for i in range(nu)]
WIRE = '#d9cdb8'

# ---- an eye: rings of edges against a plain grid
def lid(x, z):
    """Depth of the skin around an eye opening."""
    r = math.hypot(x/1.0, z/.62); y = -.42*math.exp(-(r*.75)**2)-.20*math.exp(-((z-.78-.10*x)/.20)**2)*(.6+.4*math.cos(x))+.10*math.exp(-((z-.52)/.07)**2)*math.exp(-(x/.8)**2); return y
@pair3d('edge-loop', 'The same eye socket, modeled twice', 'A plain grid: edges cut across the eyelid', 'Edge loops: rings that follow the eyelid', e=1.0)
def _(g):
    def ex():
        m = mat('#c98d6b', .5, Subsurface_Weight=.15, Subsurface_Radius=(.1, .04, .02)); up = 1.15
        a, b = .50, .27
        if g:
            def f(u, v):
                t = 2*pi*u; k = v**.85; R = 1.0/max(abs(math.cos(t))/1.25, abs(math.sin(t))/.95); rx, rz = a*math.cos(t), b*math.sin(t)*(1-.15*math.cos(t)); s = k*k*(3-2*k)*.6+k*.4; x = rx*(1-k)+R*math.cos(t)*k; z = rz*(1-k)+R*math.sin(t)*k; return x, lid(x, z)+(.07*(1-k)**8), z+up
            v, fc = grid(f, 32, 10, True); o = mesh(v, [q[::-1] for q in fc], m, smooth=True)
        else:
            n, k = 22, 17; V = [(-1.25+2.5*i/n, -.95+1.9*j/k) for j in range(k+1) for i in range(n+1)]; inside = lambda x, z: (x/a)**2+(z/b)**2 < 1
            fc = []; vs = [(x, lid(x, z), z+up) for x, z in V]
            for j in range(k):
                for i in range(n):
                    q = (j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i)
                    if not inside(-1.25+2.5*(i+.5)/n, -.95+1.9*(j+.5)/k): fc.append(q)
            o = mesh(vs, fc, m, smooth=True)
        edges(o, .016, '#2a130c'); ball((0, .02, up), .42, mat('#f2eee6', .08, Coat_Weight=1.), 48); ball((0, -.33, up), .17, mat('#3f7f8c', .1, Coat_Weight=1.), 40, (1, .5, 1)); ball((0, -.405, up), .075, mat('#050505', .05), 24, (1, .4, 1))
        box((0, .6, up), (4, .1, 3), mat('#20242c', .9), bevel=0)
    stage(ex, loc=(-.5, -4.4, 1.35), target=(0, 0, 1.15), lens=72)

# ---- a car wing
@pair3d('edge-flow', 'The same front wing of a sports car', 'Straight grid: jagged wheel arch and lumps', 'Edge flow follows the arch: a clean curve', e=.9)
def _(g):
    def ex():
        m = mat('#b3161c', .16, .0, Coat_Weight=1.); R = .62; cx, cz = -.1, .62
        y = lambda x, z: -.55-.16*math.sin(min(1, max(0, (z-.3)/.95))*pi*.9)-.13*math.exp(-((math.hypot(x-cx, z-cz)-.72)/.10)**2)+.5*max(0, z-1.28)**1.6*3
        top = lambda x: 1.52-.06*(x+.2)**2
        if g:
            def f(u, v):
                t = pi*(1-u); k = v; ex_ = max(abs(math.cos(t))/1.45, math.sin(t)/(.92)); q = 1/ex_; r = R+(q-R)*k**1.15; x = cx+r*math.cos(t); z = cz+r*math.sin(t); return x, y(x, z), z
            v, fc = grid(f, 26, 7); mm = mesh(v, fc, m, smooth=True)
        else:
            n, k = 22, 10; vs = [(-1.55+2.9*i/n, 0, .62+.92*j/k) for j in range(k+1) for i in range(n+1)]; vs = [(x, y(x, z), z) for x, _, z in vs]; fc = [(j*(n+1)+i, j*(n+1)+i+1, (j+1)*(n+1)+i+1, (j+1)*(n+1)+i) for j in range(k) for i in range(n) if math.hypot(-1.55+2.9*(i+.5)/n-cx, .62+.92*(j+.5)/k-cz) > R]; mm = mesh(vs, fc, m, smooth=True)
        mod(mm, 'SUBSURF', levels=1, render_levels=1); edges(mm, .010, '#2b0406')
        tyre = mat('#16171a', .8); torus((cx, -.42, .52), .40, .13, tyre, (pi/2, 0, 0)); cyl((cx, -.44, .52), .30, .16, metal('#c9ccd2', .2), rot=(pi/2, 0, 0)); [box((cx+.15*math.cos(a), -.53, .52+.15*math.sin(a)), (.30, .05, .05), metal('#8c9098', .25), rot=(0, -a, 0)) for a in np.arange(5)*2*pi/5]; box((0, .3, .8), (4, .6, 1.2), mat('#0b0c0e', .9), bevel=0)
    stage(ex, '#8f959c', loc=(-1.5, -4.6, 1.5), target=(-.1, 0, .98), lens=56)

def badmesh(o, ratio=.16, seed=2):
    """Collapses a mesh into uneven triangles, like a careless boolean or a raw scan."""
    o.modifiers.clear(); mod(o, 'TRIANGULATE'); mod(o, 'DECIMATE', ratio=ratio); return bake_mods(o)
@pair3d('quad-topology', 'The same monkey head, smoothed by two subdivision steps', 'Messy triangles: the smooth surface is lumpy', 'Clean quads: highlights flow without a wobble', e=1.)
def _(g):
    def ex():
        a = monkey((-.0, 0, 1.15), .98, mat('#2d6fb0', .14, Coat_Weight=1.), (-.1, 0, .35))
        if not g: badmesh(a, .42)
        q = edges(a, .012, '#0b1a2a'); mod(a, 'SUBSURF', levels=3, render_levels=3)
        q.hide_render = True; im = monkey((1.28, .2, .52), .38, mat('#dfe4ea', .6), (-.1, 0, .35))
        if not g: badmesh(im, .42)
        edges(im, .012, '#10233a')
    stage(ex, loc=(0, -5.2, 1.5), target=(.12, 0, 1.05), lens=62)

# ---- a hole in a curved shell
def shell_hole(g, m, wire=False):
    R = 1.; up = 1.05; r = .34; n = 48; cyl_ = lambda a, z: (R*math.sin(a), -R*math.cos(a)+.3, z+up)
    if g:
        def f(u, v):
            t = 2*pi*u; c, s = math.cos(t), math.sin(t); q = 1/max(abs(c)/1.25, abs(s)/.80); k = [0, .04, .16, .36, .62, 1.][int(round(v*5))]; rr = r+(q-r)*k; return cyl_(rr*c, rr*s)
        v, fc = grid(f, n, 5, True); o = mesh(v, fc, m, smooth=True)
    else:
        cols = np.linspace(-1.25, 1.25, 15); v = []; ix = {}
        def p(a, z):
            k = (round(float(a), 4), round(float(z), 4)); ix.setdefault(k, len(v)); v.append(cyl_(a, z)) if ix[k] == len(v) else None; return ix[k]
        fc = [(p(a, -.8), p(b, -.8), p(b, .8), p(a, .8)) for a, b in list(zip(cols, cols[1:]))[:2]+list(zip(cols, cols[1:]))[-2:]]; mid = cols[2:-2]; hole = lambda t: p(r*math.cos(t), r*math.sin(t))
        for s in (-1, 1): fc.append((p(mid[0], 0), *[p(c, s*.8) for c in mid], p(mid[-1], 0), *[hole(s*t) for t in np.linspace(0, pi, n//2+1)]))
        o = outward(mesh(v, fc, m, smooth=True))
    s = mod(o, 'SOLIDIFY', thickness=.09, offset=-1); return o
@pair3d('n-gon', 'A round window cut into a curved steel hull', 'Two huge n-gons: dents and smears in the steel', 'Only quads around the hole: an even curve', e=.9)
def _(g):
    def ex():
        o = shell_hole(g, metal('#aeb6bf', .22)); edges(o, .008, '#0e1319'); box((0, .9, 1), (1.4, .1, 1.3), mat('#0b1a26', .8), bevel=0)
    stage(ex, loc=(-.7, -4.7, 1.5), target=(0, 0, 1.05), lens=66)

@pair3d('pole', 'The flat top of a polished brass button', '12 edges meet at one pole: a pinched star', 'Quads across the top: an even mirror', e=.95)
def _(g):
    def ex():
        chrome = mat('#f2b53a', .07, 1.); n = 12; ring = [(math.cos(2*pi*(i+.5)/n), math.sin(2*pi*(i+.5)/n)) for i in range(n)]; top = 1.12
        def button(loc, sc, m):
            v = [(a*r, b*r, z) for r, z in ((1, 0), (1, .55), (.86, .72)) for a, b in ring]; F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(2) for i in range(n)]; T = 2*n
            if g: q = [(.34*a, .34*b, top-.08) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]; v += q; c = 3*n; F += [(c, c+1, c+2, c+3)]+[(T+1+3*i-1, T+(1+3*i) % n, c+i, c+i) for i in range(0)]; k = lambda i: T+i % n; F += [f for i in range(4) for f in ((k(3*i+1), k(3*i+2), c+(i+1) % 4, c+i) if False else (k(3*i+1), k(3*i+2), c+i), (k(3*i+2), k(3*i+3), c+(i+1) % 4, c+i), (k(3*i+3), k(3*i+4), c+(i+1) % 4))]
            else: v += [(0, 0, top)]; F += [(T+i, T+(i+1) % n, 3*n) for i in range(n)]
            o = outward(mesh(v, F, m, loc, smooth=True)); o.scale = (sc,)*3; return o
        sub(button((-.2, 0, .1), 1.12, chrome), 4); edges(button((1.35, -.75, .1), .34, mat('#eee', .7)), .03, '#4d3206')
    stage(ex, '#3b4250', loc=(0, -4.3, 3.9), target=(.1, 0, .45), lens=60)

def sub(o, n=3): mod(o, 'SUBSURF', levels=n, render_levels=n); return o
def cutbox(s, cuts):
    """Box with extra edge loops at the given fractions from each edge. s is the size."""
    def ax(L, c): h = L/2; return sorted({round(q, 5) for q in (-h, h, *( [-h+c, h-c] if c else []))})
    X, Y, Z = [ax(a, cuts) for a in s]; idx = {}; v = []; F = []
    def p(a, b, c):
        if (a, b, c) not in idx: idx[(a, b, c)] = len(v); v.append((a, b, c))
        return idx[(a, b, c)]
    for A, B, C_, pf in ((X, Y, Z, lambda a, b, c: p(a, b, c)), (X, Z, Y, lambda a, b, c: p(a, c, b)), (Y, Z, X, lambda a, b, c: p(c, a, b))):
        for w in (C_[0], C_[-1]):
            for i in range(len(A)-1):
                for j in range(len(B)-1): F.append((pf(A[i], B[j], w), pf(A[i+1], B[j], w), pf(A[i+1], B[j+1], w), pf(A[i], B[j+1], w)))
    return v, F
@pair3d('support-loop', 'A camera body, smoothed by the same subdivision', 'No support loops: the box melts into an egg', 'Support loops near each edge hold the shape', e=.95)
def _(g):
    def ex():
        c = .045 if g else 0; bl = mat('#24272c', .45); sil = metal('#c9ccd0', .25)
        for s, l, m in (((2.1, .62, 1.05), (0, 0, .62), bl), ((2.1, .62, .30), (0, 0, 1.31), sil), ((.62, .5, .26), (0, 0, 1.58), sil)):
            v, F = cutbox(s, c); o = outward(mesh(v, F, m, l, smooth=True)); sub(o, 4)
        for x, r, z in ((-.72, .17, 1.52), (.74, .13, 1.52)): cyl((x, 0, z), r, .14, sil)
        for r, y, h, m in ((.50, -.42, .3, sil), (.44, -.62, .22, bl), (.36, -.74, .06, sil)): cyl((0, y, .66), r, h, m, rot=(pi/2, 0, 0))
        ball((0, -.66, .66), .32, mat('#0b1026', .03, Coat_Weight=1.), 48, (1, .42, 1))
    stage(ex, loc=(-1.4, -4.8, 2.1), target=(0, 0, .85), lens=62)

@pair3d('crease-weight', 'A dagger from a low cage with the same subdivision', 'Crease 0 everywhere: blade like a soap bar', 'Crease 1 on the cutting edge and the ridge', e=.9)
def _(g):
    def ex():
        prof = [(0, .0), (.16, .0), (.15, .5), (.13, 1.1), (.0, 1.75)]; w = [.17, .165, .15, .13, .001]; t = [.055, .055, .05, .045, .001]; z = [0, .35, .8, 1.3, 1.85]; v = []; F = []
        for a, b, c in zip(w, t, z): v += [(-a, 0, c), (0, -b, c), (a, 0, c), (0, b, c)]
        for j in range(4): F += [(j*4+i, j*4+(i+1) % 4, (j+1)*4+(i+1) % 4, (j+1)*4+i) for i in range(4)]
        F.append((3, 2, 1, 0)); o = mesh(v, F, metal('#d4d9df', .14), (0, 0, .0), smooth=True)
        if g:
            at = o.data.attributes.new('crease_edge', 'FLOAT', 'EDGE')
            for e in o.data.edges: a, b = e.vertices; at.data[e.index].value = 1. if (a % 4 == b % 4) or a < 4 and b < 4 else 0.
        sub(o, 4); gd = metal('#c79a3e', .25); wd = wood('#2a1408', '#5b2f16', axis=2); R = (0, .9, 0); objs = [o, box((0, 0, -.06), (.72, .14, .12), gd, bevel=.03), cyl((0, 0, -.42), .075, .62, wd), ball((0, 0, -.78), .11, gd)]+[torus((0, 0, -.2-i*.1), .078, .012, gd, k=8) for i in range(6)]
        M = __import__('mathutils').Matrix; T = M.Translation((-.62, -.35, .62)) @ M.Rotation(1.12, 4, 'Y') @ M.Rotation(.35, 4, 'Z')
        for q in objs: b3d.C.view_layer.update(); q.matrix_world = T @ q.matrix_world
        box((0, .2, .08), (2.6, 1.1, .16), wood('#3b2415', '#6e4527', axis=0), bevel=.02)
    stage(ex, '#6a7078', loc=(-.2, -4.4, 2.5), target=(-.12, 0, .70), lens=52)

@pair3d('subdivision-surface', 'A rubber duck from one coarse cage', 'The raw cage: every face is visible', 'Subdivision surface, level 3: one smooth skin', e=1.)
def _(g):
    def ex():
        F, lo, d, P = duck(64); o = skin(F, lo, d, mat('#f4c21a', .22, Coat_Weight=.6, Subsurface_Weight=.15), (0, 0, .02), smooth=False); active(o); mod(o, 'REMESH', mode='VOXEL', voxel_size=.19); bake_mods(o)
        for p in o.data.polygons: p.use_smooth = g
        if g: q = mod(o, 'SUBSURF', levels=3, render_levels=3)
        else: edges(o, .010, '#6a4a00')
        beak = mat('#e8641b', .3); bb = ell(P, (0, -.80, 1.42), (.22, .26, .07)); bb = smin(bb, ell(P, (0, -.74, 1.50), (.14, .2, .09)), .08); q = skin(bb, lo, d, beak, (0, 0, .02)); [ball((s*.2, -.50, 1.68), .062, mat('#111', .05), 24) for s in (-1, 1)]
    stage(ex, '#9fc3cf', loc=(-1.9, -4.4, 1.9), target=(0, .05, .95), lens=56)
def duck(n=64):
    (P, d) = space((-1.2, -1.3, -.1), (1.2, 1.6, 2.2), n); x, y, z = P; X = np.abs(x); q = (X, y, z); F = ell(q, (0, .15, .52), (.72, .95, .52)); F = smin(F, ell(q, (0, -.35, 1.50), (.46, .46, .44)), .22); F = smin(F, seg(q, (0, .85, .7), (0, 1.25, 1.12), .28, .08), .2); F = smin(F, ell(q, (.62, .25, .66), (.18, .55, .28)), .06); F = smax(F, -(z-.02), .05); return F, (-1.2, -1.3, -.1), d, q

@pair3d('boolean', 'A dice block from one cube', 'Dots laid on top: flat stickers, square corners', 'Boolean: round pits cut out, corners cut off', e=1.)
def _(g):
    def ex():
        m = mat('#c9182b', .12, Coat_Weight=1.); w = mat('#f6f1e8', .35); up = .98; E = 1.; pips = {'f': [(0, 0), (.5, .5), (-.5, -.5), (.5, -.5), (-.5, .5)], 's': [(0, 0), (.5, .5), (-.5, -.5)], 't': [(.5, .5), (-.5, -.5), (.5, -.5), (-.5, .5), (.5, 0), (-.5, 0)]}; M = __import__('mathutils').Matrix; T = M.Translation((0, 0, up)) @ M.Rotation(.62, 4, 'Z'); s = 1.5; h = s/2; pos = []
        for a, b in pips['f']: pos.append(((a*.8*h, -h, b*.8*h), 'y'))
        for a, b in pips['s']: pos.append(((-h, a*.8*h, b*.8*h), 'x'))
        for a, b in pips['t']: pos.append(((a*.8*h, b*.8*h, h), 'z'))
        o = outward(box((0, 0, 0), (s,)*3, m, bevel=0)); o.matrix_world = T
        if g:
            bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1.24*h*1.13); c = b3d.C.object; c.matrix_world = T; mod(o, 'BOOLEAN', operation='INTERSECT', object=c); bake_mods(o); c.hide_render = True
            bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=4, radius=.14); base = b3d.C.object; vs = np.array([v.co for v in base.data.vertices]); fs = np.array([p.vertices[:] for p in base.data.polygons]); base.hide_render = True
            cut = fastmesh(np.concatenate([vs+np.array(p)*1.02 for p, _ in pos]), np.concatenate([fs+i*len(vs) for i in range(len(pos))]), w); cut.matrix_world = T; mod(o, 'BOOLEAN', operation='DIFFERENCE', object=cut, material_mode='TRANSFER'); bake_mods(o); cut.hide_render = True
            [setattr(p, 'use_smooth', False) for p in o.data.polygons]
        else:
            for p, a in pos: q = cyl((0, 0, 0), .138, .012, w, rot=dict(y=(pi/2, 0, 0), x=(0, pi/2, 0), z=(0, 0, 0))[a], bevel=.001); b3d.C.view_layer.update(); q.matrix_world = T @ M.Translation(p) @ q.matrix_world
    stage(ex, '#3f5d55', loc=(0, -4.9, 2.6), target=(0, 0, .9), lens=62)

@pair3d('retopology', 'A scanned ogre bust, to be animated', 'Raw scan: triangle soup nobody can animate', 'Retopology: few, even quads along the forms', e=1.)
def _(g):
    def ex():
        F, lo, d, P = ogre(2, 100, raw=True); m = mat('#c7bfb2', .6)
        if g: o = requad(F, lo, d, m, (0, 0, 1.38)); print('QUADS', len(o.data.polygons)); edges(o, .009, '#14202e')
        else: o = skin(F, lo, d, m, (0, 0, 1.38)); print('TRIS', len(o.data.polygons)); edges(o, .0035, '#14202e')
        [ball((s*.285, -.60, 1.505), .112, mat('#e8b93a', .08), 32) for s in (-1, 1)]
    stage(ex, loc=(-1.5, -5.2, 1.7), target=(0, 0, 1.28), lens=64)

def pot_parts(hole=False):
    n = 40; p = [(.001, .02), (.45, .02), (.62, .2), (.72, .5), (.66, .8), (.44, 1.0), (.36, 1.04)]; z = np.linspace(0, 1, 18); q = np.array(p); t = np.linspace(0, 1, len(p)); pr = [(np.interp(a, t, q[:, 0]), np.interp(a, t, q[:, 1])) for a in z]
    v = [(r*math.cos(2*pi*i/n), r*math.sin(2*pi*i/n), h) for r, h in pr for i in range(n)]; r_ = lambda j, i: 8 <= j <= 11 and 27 <= i <= 31; F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(17) for i in range(n) if not (hole and r_(j, i))]; return v, F, n
@pair3d('manifold-mesh', 'A teapot for 3D printing. Red marks open edges', 'Holes and open rims: no clear inside', 'Watertight: every edge joins two faces', e=1.)
def _(g):
    def ex():
        cyl((0, 0, .155), .62, .31, wood('#4a2d18', '#8a5a34'), bevel=.02); m = mat('#e9e4da', .3, Coat_Weight=.5); v, F, n = pot_parts(not g); o = mesh(v, F, m, (0, 0, .3), smooth=True); red = glow('#ff2a1c', 3.5)
        def openline(pts, cyc=True): tube(pts, .018, red, cyc, smooth=False)
        q = lambda j, i: tuple(np.array(v[j*n+i % n])*(1.004, 1.004, 1)+(0, 0, .3))
        if g: lathe((0, 0, .3), [(.36, 1.04), (.37, 1.07), (.33, 1.10), (.2, 1.17), (.05, 1.2), (.05, 1.24), (.10, 1.3), (.08, 1.37), (1e-3, 1.4)], m, 48); mod(o, 'SOLIDIFY', thickness=.05)
        else:
            openline([q(8, i) for i in range(27, 33)]+[q(j, 32) for j in range(9, 13)]+[q(12, i) for i in range(31, 26, -1)]+[q(j, 27) for j in range(11, 8, -1)]); openline([(.36*math.cos(a), .36*math.sin(a), 1.34) for a in np.linspace(0, 2*pi, 60)[:-1]])
        sp = tube([(.55, 0, .62), (.95, 0, .75), (1.05, 0, 1.15), (1.28, 0, 1.32)], .13, m, radii=(1.5, 1.05, .7, .6)); sp.data.use_fill_caps = g
        openline([(1.28+.078*math.cos(a)*.6, .078*math.sin(a), 1.32+.078*math.cos(a)*-.8) for a in np.linspace(0, 2*pi, 30)[:-1]]) if not g else None
        tube([(-.55, 0, 1.15), (-.95, 0, 1.22), (-1.15, 0, .95), (-.95, 0, .6), (-.6, 0, .55)], .06, m)
    stage(ex, '#4a5563', loc=(0, -5.2, 2.3), target=(.05, 0, .9), lens=58)

@pair3d('face-orientation', 'A toy robot. The engine hides faces seen from behind', 'Flipped faces: panels vanish, insides show', 'All faces point outward: the body is solid', e=1.)
def _(g):
    def ex():
        def cull(c, r=.3, me=.0):
            m = mat(c, r, me); t = m.node_tree; q = N(t); out = t.nodes.get('Material Output'); s = out.inputs[0].links[0].from_socket; mx = q('ShaderNodeMixShader', {0: q('ShaderNodeNewGeometry').outputs['Backfacing'], 1: s, 2: q('ShaderNodeBsdfTransparent')}); t.links.new(mx.outputs[0], out.inputs[0]); return m
        R = cull('#e2502b'); B = cull('#2f6ea5'); G = cull('#cfd4da', .25, .8)
        def bx(l, s, m, flip=()):
            x, y, z = [a/2 for a in s]; v = [(a, b, c) for a in (-x, x) for b in (-y, y) for c in (-z, z)]; F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]; return mesh(v, [f[::-1] if (i in flip and not g) else f for i, f in enumerate(F)], m, l)
        bx((0, 0, 1.0), (.95, .62, .85), R, (2,)); bx((0, 0, 1.78), (.72, .58, .52), G, (5, 0)); [bx((s*.27, 0, .30), (.3, .4, .58), B, (2,) if s > 0 else ()) for s in (-1, 1)]; [bx((s*.66, 0, 1.05), (.22, .3, .8), B, (2, 0) if s < 0 else ()) for s in (-1, 1)]
        if g: [cyl((s*.17, -.3, 1.82), .09, .06, glow('#ffe08a', 3), rot=(pi/2, 0, 0)) for s in (-1, 1)]; box((0, -.33, 1.05), (.55, .04, .4), mat('#1b2530', .2))
        else: [cyl((s*.17, -.3, 1.82), .09, .06, glow('#ffe08a', 3), rot=(pi/2, 0, 0)) for s in (-1, 1)]
        cyl((0, 0, 2.18), .025, .28, mat('#999', .3)); ball((0, 0, 2.34), .07, mat('#d92b2b', .2))
    stage(ex, '#c9b98e', loc=(-2.0, -4.9, 2.2), target=(0, 0, 1.22), lens=52)

@pair3d('wall-thickness', 'A glass cup of tea', 'Zero thickness: it bends light like a block', 'Real wall thickness: rim, base, and edges', e=1.05, spp=48)
def _(g):
    def ex():
        gl = glass('#ffffff', 0., 1.5); tea = mat('#8a2f06', 0., Transmission_Weight=1., IOR=1.33)
        out = [(1e-3, 0), (.34, 0), (.42, .04), (.52, .3), (.56, .7), (.58, 1.1)]; inn = [(.53, 1.1), (.51, .7), (.47, .32), (.36, .12), (1e-3, .10)]
        lathe((0, 0, .06), out+[(.57, 1.125), (.54, 1.125)]+inn if g else out, gl, 96)
        lathe((0, 0, .06), [(1e-3, .102), (.355, .122), (.465, .32), (.505, .7), (.508, .82), (1e-3, .82)] if g else [(1e-3, .01), (.33, .01), (.41, .05), (.51, .3), (.55, .7), (.553, .82), (1e-3, .82)], tea, 96)
        torus((.66, 0, .66), .24, .045, gl, (pi/2, 0, 0))
        lathe((0, 0, 0), [(1e-3, 0), (.5, 0), (.95, .1), (.95, .125), (.5, .035), (1e-3, .035)], mat('#f4f1ea', .2, Coat_Weight=1.), 96)
        box((0, 2.2, 1.0), (3, .02, .10), mat('#222')) 
    stage(ex, '#d8b98a', loc=(0, -4.6, 1.75), target=(.05, 0, .58), lens=74)

@pair3d('sweep', 'A bent copper pipe on a wall', 'Straight pieces: thin elbows and dark gaps', 'Sweep: one profile carried along one curve', e=1.)
def _(g):
    def ex():
        cu = metal('#c8703a', .2); P = [(-1.5, 0, .5), (-.7, 0, .5), (-.7, 0, 1.45), (.15, 0, 1.45), (.15, 0, .85), (.9, 0, .85), (.9, 0, 1.75), (1.6, 0, 1.75)]; r = .1
        if g:
            pts = [P[0]]; 
            for a, b, c in zip(P, P[1:], P[2:]):
                a, b, c = map(np.array, (a, b, c)); u = (a-b)/np.linalg.norm(a-b); w = (c-b)/np.linalg.norm(c-b); R = .24; ctr = b+(u+w)*R
                for t in np.linspace(0, pi/2, 14): pts.append(tuple(ctr-w*R*math.cos(t)-u*R*math.sin(t)))
            tube(pts+[P[-1]], r, cu, smooth=False)
        else:
            for a, b in zip(P, P[1:]):
                a, b = np.array(a), np.array(b); c = (a+b)/2; L = np.linalg.norm(b-a); cyl(tuple(c), r, L-.02, cu, rot=(0, pi/2 if abs(a[0]-b[0]) > .01 else 0, 0), bevel=.002, n=14)
        wl = brick('#c9c2b4', '#ded7c9', '#8f887b', s=1.1, axes='xz', bs=.5); box((0, .5, 1.1), (5, .3, 3), wl, bevel=0)
        for x, z in ((-1.15, .5), (-.28, 1.45), (.52, .85), (1.3, 1.75)): torus((x, 0, z), .105, .022, metal('#8a8f96', .35), (0, pi/2, 0)); box((x, .2, z), (.06, .32, .06), metal('#8a8f96', .35))
        cyl((-1.05 if False else -.7, -.16, 1.0), .03, .14, metal('#999'), rot=(pi/2, 0, 0)); torus((-.7, -.24, 1.0), .13, .025, mat('#b3161c', .3), (pi/2, 0, 0)); box((-.7, -.24, 1.0), (.25, .03, .03), mat('#b3161c', .3))
    stage(ex, loc=(-.9, -4.8, 1.6), target=(.02, 0, 1.08), lens=52)

@pair3d('even-edge-spacing', 'A bending rubber tentacle with the same 30 rings', 'Crowded and sparse rings: kinks at the bends', 'Even spacing: the bend stays round', e=1.)
def _(g):
    def ex():
        n = 30; rnd = np.random.default_rng(4); t = np.linspace(0, 1, n+1) if g else np.concatenate([np.linspace(0, .10, 11), np.linspace(.13, .47, 3), np.linspace(.50, .58, 9), np.linspace(.80, 1, 8)])[:n+1]; pth = lambda s: np.array([-1.2+1.15*s*1.0+.95*math.sin(s*4.6)*.95, .0+.25*math.sin(s*7), .18+2.0*s-.62*math.sin(s*6.3)*s]); k = 20; v = []
        for s in t:
            p = pth(s); d = pth(s+1e-3)-pth(s-1e-3); d /= np.linalg.norm(d); a = np.cross(d, (0, 1, 0)); a /= np.linalg.norm(a); b = np.cross(d, a); R = .34*(1-s)**.8+.035; v += [tuple(p+R*(math.cos(q)*a+math.sin(q)*b)) for q in np.arange(k)*2*pi/k]
        F = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(len(t)-1) for i in range(k)]; o = mesh(v, F, mat('#7c3fa0', .3, Coat_Weight=.6), smooth=True); edges(o, .010, '#1d0a2a')
    stage(ex, '#8fb0a8', loc=(-.2, -5.6, 1.9), target=(-.35, 0, 1.25), lens=46)

@pair3d('shrinkwrap', 'A leather strap on a cactus-shaped pot', 'The strap cuts in and floats away', 'Shrinkwrap: it hugs the surface, 3 mm off', e=1.)
def _(g):
    def ex():
        n = 180; rad = lambda a, z: (.78+.10*math.cos(9*a))*(math.sin(min(1, max(0, (z+.05)/1.9))*pi)**.42); z = np.linspace(0, 1.75, 50); v = [(rad(a, q)*math.cos(a), rad(a, q)*math.sin(a), q) for q in z for a in np.arange(n)*2*pi/n]; F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(49) for i in range(n)]; o = mesh(v, F, mat('#3f7d4e', .45), smooth=True); ball((0, 0, 1.72), .22, mat('#e65b87', .5), 24, (1, 1, .6))
        k = 360; R = (lambda a, q: rad(a, q)+.03) if g else (lambda a, q: .80); S = [(R(a, q)*math.cos(a), R(a, q)*math.sin(a), q) for w in np.linspace(-.10, .10, 7) for a in np.arange(k)*2*pi/k for q in [.85+w+.22*math.sin(a+.6)]]; F = [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(6) for i in range(k)]; st = mesh(S, F, mat('#8a4a1f', .45), smooth=True); mod(st, 'SOLIDIFY', thickness=.03, offset=1)
        for w in (-.075, .075): tube([(1.0*(R(a, .85+w+.22*math.sin(a+.6))+.035)*math.cos(a), (R(a, .85+w+.22*math.sin(a+.6))+.035)*math.sin(a), .85+w+.22*math.sin(a+.6)) for a in np.arange(k)*2*pi/k], .008, mat('#f0dcae', .7), True, 3, False)
    stage(ex, '#d9b27c', loc=(0, -4.9, 1.9), target=(0, 0, .92), lens=60)

@pair3d('lattice-deform', 'The same paint tube, bent for an ad', 'Rotated pieces: the body breaks at each joint', 'Lattice: one cage bends everything together', e=1.)
def _(g):
    def ex():
        M = __import__('mathutils').Matrix; cols = ['#e4362f', '#f3efe6']; ang = 1.15
        def bend(p):
            x, y, z = p; L = 2.2; k = ang/L; t = z*k; R = 1/k; return (R-(R-x)*math.cos(t), y, (R-x)*math.sin(t))
        def part(f, m):
            v, F = f; 
            if g: v = [bend(p) for p in v]
            o = mesh(v, F, m, (-.75, 0, .14), smooth=True); return o
        def loft(a, b, n=14, k=48, r=lambda s: (.42, .42)):
            v = [(r(a+(b-a)*j/n)[0]*math.cos(q), r(a+(b-a)*j/n)[1]*math.sin(q), a+(b-a)*j/n) for j in range(n+1) for q in np.arange(k)*2*pi/k]; return v, [(j*k+i, j*k+(i+1) % k, (j+1)*k+(i+1) % k, (j+1)*k+i) for j in range(n) for i in range(k)]
        body = lambda s: (.44, max(.03, .44*(1-max(0, (.9-s)/.9)**1.3))) if s < 1.5 else (.44-.30*((s-1.5)/.14), .44-.30*((s-1.5)/.14)) if s < 1.64 else (.14, .14)
        parts = [(0, .5, cols[0]), (.5, 1.05, cols[1]), (1.05, 1.64, cols[0]), (1.64, 1.75, '#c9ccd0')]; objs = [part(loft(a, b, 16, r=body), mat(c, .25, Coat_Weight=.5)) for a, b, c in parts]; cap = part(loft(1.72, 2.1, 6, r=lambda s: (.24, .24) if s < 2.09 else (.01, .01)), mat('#22262c', .4))
        if not g:
            for o, a in zip(objs+[cap], (0, .28, .62, .95, 1.1)): z0 = [0, .5, 1.05, 1.64, 1.72][(objs+[cap]).index(o)]; q = bend((0, 0, z0)); o.matrix_world = M.Translation((q[0]-.75, 0, q[2]+.14)) @ M.Rotation(a, 4, 'Y') @ M.Translation((0, 0, -z0))
    stage(ex, '#e9c46a', loc=(0, -5.2, 1.5), target=(.0, 0, 1.0), lens=60)
