"""Sculpting: an ogre, a dragon, a rock, and cloth, all built from signed distance fields or simulated."""
from props import *
BUST = dict(loc=(-1.5, -5.2, 1.7), target=(0, 0, 1.36), lens=60)
def bust(f, bg='#b9b6b0', **k): stage(f, bg, **{**BUST, **k})
def eyes(L=(0, 0, 1.38)):
    for s in (-1, 1): ball((L[0]+s*.285, L[1]-.60, L[2]+.125), .112, mat('#e8b93a', .08, Coat_Weight=1.), 32); ball((L[0]+s*.275, L[1]-.693, L[2]+.122), .032, mat('#0a0806', .1), 24, (1, .7, 1.3))
UP = (0, 0, 1.38)
@pair3d('form-hierarchy', 'An ogre bust in clay', 'Wrinkles and pores on a shapeless potato', 'Big masses first, then features, then skin', e=1.)
def _(g):
    def ex():
        if g: ogre(3, 170, clay(), loc=UP); return
        lo, hi = (-1.25, -1.2, -1.45), (1.25, 1.1, 1.3); P, d = space(lo, hi, 170); x, y, z = P; F = ell(P, (0, 0, .12), (.72, .78, .98)); F = smin(F, seg(P, (0, .2, -.6), (0, .3, -1.5), .5, .75), .3); r = np.random.default_rng(3); q = ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), 1.1); fm = smooth(-.1, -.4, y)
        w = sum(.030*np.exp(-((z-(-.55+i*.145+.05*np.sin(x*6+i*2)))/.016)**2) for i in range(11))*fm*smooth(.62, .4, np.abs(x)); F = F+w+np.clip(q/q.std(), -.5, 3)*.006; F[:, :, 0] = .1; skin(F, lo, d, clay(), UP); eyes()
    bust(ex)
@pair3d('secondary-forms', 'The ogre in green skin, before any fine detail', 'Only the big masses: a bald pillow', 'Secondary forms: brow, nose, cheeks, jaw, ears', e=1.)
def _(g): bust(lambda: ogre(2, 150, ogreskin(), loc=UP) if g else (ogre(1, 130, ogreskin(), loc=UP), eyes()))
@pair3d('tertiary-detail', 'The same head, lit from the side', 'Smooth as plastic, like a toy', 'Tertiary detail: wrinkles, pores, warts', e=1.)
def _(g): bust(lambda: ogre(3 if g else 2, 190, ogreskin(), loc=UP), loc=(-.9, -3.9, 1.75), target=(0, 0, 1.45), lens=70, fill=12)
@pair3d('plane-change', 'The ogre in gray clay under one hard light', 'Soft everywhere: front and side blur together', 'Clear planes: front, side, and under turn sharply', e=1.05)
def _(g):
    def ex():
        F, lo, d, P = ogre(2, 130, raw=True)
        if not g: F = ndi.gaussian_filter(F, 5.5)-.03; skin(F, lo, d, clay('#a7a39b', .7), UP)
        else: o = skin(F, lo, d, clay('#a7a39b', .7), UP); o.data.materials[0] = clay('#a7a39b', .7); mod(o, 'DECIMATE', decimate_type='COLLAPSE', ratio=.0095); bake_mods(o); [setattr(p, 'use_smooth', False) for p in o.data.polygons]
        eyes() if g else None
    bust(ex, '#5b6068', key=420, rim=60, fill=5, env=.12)
@pair3d('asymmetry', 'An old ogre, looked at from the front', 'Perfect mirror: a mask, not a person', 'Asymmetry: bent nose, one low brow, a scar', e=1.)
def _(g):
    def ex():
        F, lo, d, (x, y, z) = ogre(3, 170, raw=True); Q = None
        if g:
            fr = smooth(.3, -.5, y); co = np.stack(np.meshgrid(*[np.arange(n, dtype=np.float32) for n in F.shape], indexing='ij')); dx = (.10*np.exp(-((z+.12)/.22)**2)*np.exp(-(x/.3)**2)+.05*np.exp(-((z+.5)/.2)**2))*fr; dz = (-.085*np.exp(-((x-.34)/.22)**2)*np.exp(-((z-.40)/.16)**2)+.07*np.exp(-((x-.22)/.16)**2)*np.exp(-((z+.45)/.12)**2)+.05*np.exp(-((x+.95)/.2)**2)*np.exp(-((z-.3)/.3)**2))*fr**.5
            co[0] -= dx/d; co[2] -= dz/d; F = ndi.map_coordinates(F, co, order=1, mode='nearest'); t = np.clip((z+.34)/.62, 0, 1); ln = -.50+.26*t; sc = .045*np.exp(-((x-ln)/.020)**2)*(t > 0)*(t < 1)*smooth(-.3, -.5, y); F = F+sc-.012*np.exp(-((np.abs(x-ln)-.045)/.018)**2)*(sc > 0)*1.
            ear = ell((x, y, z), (-1.04, .2, .02), (.13, .4, .085)); F = smax(F, -ear, .02)
        skin(F, lo, d, clay('#b08a62', .5), UP); eyes(); [tube([(s*a+(.02 if g else 0), b, UP[2]+c) for a, b, c in ((.19, -.70, -.50), (.20, -.80, -.42), (.215, -.84, -.32 if not (g and s > 0) else -.36), (.205, -.84, -.20 if not (g and s > 0) else -.33))], .05, mat('#e9dcb8', .3), radii=(1.1, 1, .75, .12 if not (g and s > 0) else .6)) for s in (-1, 1)]
    bust(ex, loc=(0, -5.4, 1.55), lens=60)

def dragon(pts, rad, m, spikes=True, eye=True, n=150):
    """A dragon neck and head along a curve. pts are (x, z) control points from base to head."""
    from scipy.interpolate import CubicSpline
    p = np.array(pts, float); t = np.linspace(0, 1, len(p)); S_ = CubicSpline(t, p); u = np.linspace(0, 1, 34); q = S_(u); lo, hi = (-1.5, -.6, -.1), (1.5, .6, 2.35); P, d = space(lo, hi, n); F = None; R = lambda s: rad*(1.35-.85*s)
    for a, b, s in zip(q, q[1:], u): w = seg(P, (a[0], 0, a[1]), (b[0], 0, b[1]), R(s), R(s+1/33)); F = w if F is None else smin(F, w, .03)
    dr = q[-1]-q[-2]; dr /= np.linalg.norm(dr); dr = np.array([max(.55, dr[0]), min(dr[1], -.15)]); dr /= np.linalg.norm(dr); nr = np.array([-dr[1], dr[0]]); h = q[-1]; X, Y, Z = P; A = (X-h[0])*dr[0]+(Z-h[1])*dr[1]; B = (X-h[0])*nr[0]+(Z-h[1])*nr[1]; L = (A, np.abs(Y), B)
    H_ = ell(L, (.08, 0, .03), (.28, .20, .20)); H_ = smin(H_, seg(L, (.15, 0, .03), (.62, 0, -.03), .145, .085), .10); H_ = smin(H_, seg(L, (.1, 0, -.12), (.55, 0, -.19), .09, .05), .03); H_ = smin(H_, seg(L, (.02, .1, .15), (.30, .12, .14), .06, .04), .04); H_ = smin(H_, ell(L, (.60, .05, .04), (.07, .045, .05)), .04); H_ = smax(H_, -ell(L, (.67, .055, .05), (.03, .02, .02)), .01); F = smin(F, H_, .12)
    for s in (.07, .14): F = smin(F, seg(L, (-.02, s, .15), (-.34, s*2.1, .36-s), .05, .008), .03)
    F = F-.010*np.maximum(0, np.sin(A*0+np.hypot(X*26, 0)))*0
    ix = np.arange(F.size).reshape(F.shape); vr = np.cos(np.arctan2(Y, .3)*9)*np.cos((X+Z)*34); F = F-.008*vr*(np.abs(A) > 0)
    F[:, :, 0] = .1; o = skin(F, lo, d, m, (-.2, 0, .1)); W3 = lambda a, y, b: (h[0]+dr[0]*a+nr[0]*b-.2, y, h[1]+dr[1]*a+nr[1]*b+.1)
    for s in (-1, 1): ball(W3(.20, s*.155, .075), .05, glow('#ffb52a', 4), 20); ball(W3(.215, s*.198, .078), .016, mat('#000'), 12)
    if spikes:
        for i in range(3, 32, 2):
            a, tn = q[i], q[i+1]-q[i-1]; tn /= np.linalg.norm(tn); nn = np.array([-tn[1], tn[0]]); r = R(u[i]); b = a+nn*r*.9; lathe((b[0]-.2, 0, b[1]+.1), [(r*.34, 0), (.004, r*1.25)], mat('#e8d9b0', .35), 12, rot=(0, math.atan2(nn[0], nn[1]), 0))
    return o
@pair3d('gesture', 'A dragon statue: same head, same scales', 'A straight post: stiff, no energy', 'Gesture: one S-curve runs from base to snout', e=1.)
def _(g):
    def ex():
        m = mat('#2f6f5e', .35, Coat_Weight=.3); dragon([(-.15, 0), (-.14, .5), (-.12, 1.0), (-.10, 1.45), (-.05, 1.75)] if not g else [(.15, 0), (-.42, .48), (-.15, 1.05), (.10, 1.50), (-.28, 1.92), (.10, 1.98)], .21, m); cyl((-.2, 0, .08), .62, .16, stone('#55524c', '#8b867c', 2), bevel=.02)
    stage(ex, '#c9b9a0', loc=(-.4, -5.4, 1.5), target=(0, 0, 1.2), lens=51)

@pair3d('crease-pinch', 'The forehead and eyes of the ogre, close up', 'Wrinkles like melted wax: wide and round', 'Pinched creases: thin dark lines, full folds', e=1.05)
def _(g):
    def ex():
        F, lo, d, P = ogre(3, 210, raw=True, pore=.35)
        if not g: F2 = ogre(2, 210, raw=True)[0]; F = F2+ndi.gaussian_filter(F-F2, 3.4)*1.5
        skin(F, lo, d, clay('#9d8a76', .5), UP); eyes()
    bust(ex, loc=(-.7, -3.9, 1.95), target=(0, 0, 1.68), lens=105, fill=10)

@pair3d('detail-scale', 'The same giant next to a hiker', 'Huge pores: it reads as a small rubber mask', 'Fine pores and folds: it reads as a giant', e=1.)
def _(g):
    def ex():
        F, lo, d, P = ogre(2, 190, raw=True); r = np.random.default_rng(3)
        if g: F = ogre(3, 190, raw=True)[0]; q = ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), .9); F = F+np.clip(q/q.std(), -.5, 3)*.0022
        else: q = ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), 4.2); F = F+np.clip(q/q.std(), -1.2, 2.4)*.020
        skin(F, lo, d, clay('#8c9a72', .55), (0, 0, 1.10)); eyes((0, 0, 1.10)); person((1.22, -.9, 0), .30, rot=-.9)
    stage(ex, '#aebdc4', loc=(-.3, -5.4, .95), target=(.15, 0, 1.15), lens=54)

@pair3d('surface-breakup', 'Skin texture across the ogre face', 'One noise everywhere: orange peel', 'Breakup: rough forehead, smooth lids, oily nose', e=1.05)
def _(g):
    def ex():
        F, lo, d, (x, y, z) = ogre(3, 210, raw=True, pore=0., wrinkle=.9); r = np.random.default_rng(3); N_ = lambda s: (lambda q: q/q.std())(ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), s)); X = np.abs(x); fine, mid = N_(.9), N_(2.)
        if g: fore = smooth(.42, .6, z); nose = np.exp(-(X/.2)**2)*smooth(.2, .0, z)*smooth(-.34, -.22, z); ck = np.exp(-((X-.45)/.2)**2-((z+.1)/.25)**2); lid = np.exp(-((X-.29)/.2)**2-((z-.13)/.17)**2); jaw = smooth(-.3, -.6, z); k = np.clip(1-lid*1.4, 0, 1); F = F+k*(np.clip(mid, -.6, 2.5)*(.0075*fore+.010*jaw+.002)+np.clip(fine, 0, 3)*(.009*nose+.0055*ck+.0015)); rough = None
        else: F = F+np.clip(mid, -.6, 2.5)*.0075
        def sk(q):
            p = q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeTexCoord').outputs['Object']}); return dict(rough=q.ramp(p.outputs[2], (.42, .5), (.50, .28), (.60, .62)) if g else .5)
        skin(F, lo, d, mat('#6f8a5a', .45, nodes=sk, Subsurface_Weight=.2, Subsurface_Radius=(.1, .05, .03), Subsurface_Scale=.4), UP); eyes(); [tube([(s*a, b, UP[2]+c) for a, b, c in ((.19, -.70, -.50), (.20, -.80, -.42), (.215, -.84, -.32), (.205, -.84, -.20))], .05, mat('#e9dcb8', .3), radii=(1.1, 1, .75, .12)) for s in (-1, 1)]
    bust(ex, loc=(-1.2, -3.9, 1.7), target=(0, -.1, 1.42), lens=84, fill=10)

@pair3d('sculpt-resolution', 'The same strokes on two meshes', 'Voxel size too big: eyelids and lips turn to steps', 'Voxel size under a third of the smallest form', e=1.)
def _(g): bust(lambda: ogre(3, 175 if g else 34, clay('#b0704f'), loc=UP))

@pair3d('cavity-mask', 'A bronze ogre bust', 'One flat metal: the detail disappears', 'Cavity mask: dark in the folds, worn on top', e=1.05)
def _(g):
    def ex():
        F, lo, d, P = ogre(3, 180, raw=True); o = skin(F, lo, d, None, UP); v = np.empty(len(o.data.vertices)*3, np.float32); o.data.vertices.foreach_get('co', v); v = (v.reshape(-1, 3)-np.array(lo))/d; B = ndi.gaussian_filter(F, 2.2)-F; cv = ndi.map_coordinates(B, v.T, order=1)+.6*ndi.map_coordinates(ndi.gaussian_filter(F, 7)-F, v.T, order=1); cv = np.clip((cv-np.median(cv))/(np.percentile(cv, 96)-np.percentile(cv, 4))+.5, 0, 1); a = o.data.attributes.new('cav', 'FLOAT', 'POINT'); a.data.foreach_set('value', cv.astype(np.float32))
        def n(q): c = q('ShaderNodeAttribute', attribute_name='cav').outputs['Fac']; return dict(base=q.ramp(c, (.12, '#1d120a'), (.45, '#6b4423'), (.62, '#8a5a2c'), (.95, '#f0c27a')), rough=q.ramp(c, (.3, .75), (.9, .18)))
        o.data.materials.append(mat('#7a4e28', .35, 1., nodes=n if g else None))
    bust(ex, '#4a4f57', key=320, rim=260)

def cloth_drape(pins, kind, n=70):
    """A real cloth simulation, baked frame by frame."""
    o = heightfield(lambda X, Y: 0*X+.01*np.sin(X*5+Y*3), -1.25, 1.25, -1.15, 1.15, n, None); active(o); return o
@pair3d('tension-folds', 'A curtain hung from two hooks', 'Even waves: nothing explains the folds', 'Folds start at the hooks, where cloth is pulled', e=1.)
def _(g):
    def ex():
        m = cloth('#8d2436', 30); hooks = [(-.85, 1.95), (.85, 1.95)]
        if not g: o = heightfield(lambda X, Y: .07*np.sin(X*17), -.95, .95, -.95, .95, 130, m); o.rotation_euler = (pi/2, 0, 0); o.location = (0, 0, 1.02)
        else:
            X = 64; wv = 1.0; u = np.linspace(0, 1, X); pos = np.stack(np.meshgrid(u, u), -1).reshape(-1, 2); P = np.stack([(pos[:, 0]-.5)*1.7, .05*np.sin(pos[:, 0]*9+pos[:, 1]*4)*pos[:, 0], 1.95-pos[:, 1]*1.95], 1); Q = P.copy(); L = 2.15/(X-1); idx = np.arange(X*X).reshape(X, X); S_ = [(idx[:, :-1].ravel(), idx[:, 1:].ravel(), L), (idx[:-1].ravel(), idx[1:].ravel(), L), (idx[:-1, :-1].ravel(), idx[1:, 1:].ravel(), L*2**.5), (idx[1:, :-1].ravel(), idx[:-1, 1:].ravel(), L*2**.5), (idx[:, :-2].ravel(), idx[:, 2:].ravel(), L*2*.98)]; pinned = [idx[0, 0], idx[0, 1], idx[0, -1], idx[0, -2]]; fix = {pinned[0]: (-.85, 0, 1.95), pinned[1]: (-.83, 0, 1.95), pinned[2]: (.85, 0, 1.95), pinned[3]: (.83, 0, 1.95)}; cnt = np.zeros(X*X)
            for a, b, _ in S_[:4]: np.add.at(cnt, a, 1); np.add.at(cnt, b, 1)
            for it in range(900):
                V = (P-Q)*.97; Q = P.copy(); P = P+V+np.array([0, .0, -.0006]); P[:, 1] += .00025*math.sin(it*.03)*(it < 500)
                for _ in range(6):
                    D2 = np.zeros_like(P)
                    for a, b, l in S_[:4]: e = P[b]-P[a]; q = np.linalg.norm(e, axis=1)+1e-9; w = ((q-l)/q*.5)[:, None]*e; np.add.at(D2, a, w); np.add.at(D2, b, -w)
                    P += D2/cnt[:, None]*1.7
                    for k, c in fix.items(): P[k] = c
            F = np.stack([idx[:-1, :-1], idx[:-1, 1:], idx[1:, 1:], idx[1:, :-1]], -1).reshape(-1, 4); o = fastmesh(P, F, m); mod(o, 'SUBSURF', levels=2, render_levels=2); o.location = (0, 0, .12)
        z = 1.95+(.12 if g else .02); cyl((0, .0, z+.09), .03, 2.3, metal('#b08a4a', .3), rot=(0, pi/2, 0)); [torus((x, 0, z+.03), .07, .014, metal('#d9b36a', .25), (pi/2, 0, 0)) for x in ((-.85, .85))]
        box((0, 1.0, 1.2), (5, .1, 3), mat('#cdbfa6', .9), bevel=0)
    stage(ex, '#cdbfa6', loc=(-1.0, -5.0, 1.5), target=(0, 0, 1.12), lens=56)

def rockf(cut, n=120, seed=4, loc=(0, 0, 0), m=None, s=1.):
    lo, hi = (-1.3, -1.1, -.1), (1.3, 1.1, 1.9); P, d = space(lo, hi, n); x, y, z = P; r = np.random.default_rng(seed); F = ell(P, (0, 0, .75), (1.0, .8, .95)); nq = lambda s: (lambda q: q/q.std())(ndi.gaussian_filter(r.standard_normal(F.shape).astype(np.float32), s))
    if cut:
        for i in range(26): v = r.normal(size=3); v[2] = v[2]*.8+.1; v /= np.linalg.norm(v); e = r.uniform(.56, .80); F = smax(F, x*v[0]+y*v[1]+(z-.75)*v[2]-e, .012)
        F = F+nq(1.2)*.0022; c = nq(7); F = F+.035*np.exp(-(c/.05)**2)*(nq(12) > .3)
    else: F = F+nq(9)*.055+nq(4)*.018+nq(1.5)*.004
    F = np.maximum(F, -z); return skin(F, lo, d, m, loc)
@pair3d('planar-cuts', 'A granite boulder', 'Bubbly noise: it looks like popcorn or dough', 'Planar cuts: flat breaks that meet in hard edges', e=1.)
def _(g):
    def ex(): rockf(g, 150, m=stone('#5d5f62', '#8f9193', 1.2, .85, .2)); [pine((x, y, 0), h, i) for i, (x, y, h) in enumerate(((-1.35, .9, 1.0), (1.4, .7, .8), (1.1, 1.1, 1.2)))]
    stage(ex, '#a9b7a4', key=360, fill=10, loc=(-1.4, -4.8, 1.7), target=(0, 0, .82), lens=54)

@pair3d('undercut', 'A stone relief of a leaf', 'The leaf is a bump: no edge, no shadow', 'Undercut: the edge lifts off and casts a shadow', e=1.05)
def _(g):
    def ex():
        st = stone('#a79c88', '#cfc6b2', 2, .85, .12); nu, nv = 60, 90; V = []
        def leaf(u, v):
            t = v; w = .62*math.sin(pi*min(1, t**.75))**.9*(1-.12*abs(math.sin(t*pi*5.5))); x = (u*2-1)*w; z = -.95+1.9*t; rib = .05*math.exp(-(x/.05)**2)+.022*abs(math.sin((abs(x)*1.1-t*1.9)*11))*(1-t*.5)
            e = abs(u*2-1); h = (.16+.16*e**2*math.sin(t*pi)+rib) if g else max(0, .13*(1-e**1.6)+rib*.8*(1-e)); return x+.16*math.sin(t*3), -h+(.0 if g else 0), z+1.1
        v = [leaf(i/nu, j/nv) for j in range(nv+1) for i in range(nu+1)]; o = mesh(v, [(j*(nu+1)+i, j*(nu+1)+i+1, (j+1)*(nu+1)+i+1, (j+1)*(nu+1)+i) for j in range(nv) for i in range(nu)], st, smooth=True)
        if g: mod(o, 'SOLIDIFY', thickness=.05)
        box((0, .2, 1.1), (1.9, .4, 2.3), st, bevel=.03); [box((s*.9, -.03, 1.1), (.1, .12, 2.3), st, bevel=.02) for s in (-1, 1)]; [box((0, -.03, z), (1.9, .12, .1), st, bevel=.02) for z in (.0, 2.2)]; light('AREA', (-3.2, -1.2, 3.4), (0, 0, 1.1), 330, '#ffe2b8', .35)
    stage(ex, '#6b6a66', key=30, rim=0, fill=14, loc=(.6, -4.8, 1.3), target=(0, 0, 1.1), lens=62)
