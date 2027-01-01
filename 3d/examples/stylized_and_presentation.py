"""Stylized looks and ways to present a 3D model."""
from props import *
import props
TC = lambda g, o='Object': g('ShaderNodeTexCoord').outputs[o]
def toon(c, steps=((.0, .42), (.30, .42), (.31, 1.), (1., 1.)), L=(-.45, -.62, .65), rim=True):
    """Flat cel shading: light is a ramp with hard steps, drawn as emission."""
    c = col(c)[:3]; L = np.array(L)/np.linalg.norm(L); m = D_().materials.new('toon'); m.use_nodes = True; t = m.node_tree; [t.nodes.remove(n) for n in list(t.nodes) if n.type != 'OUTPUT_MATERIAL']; q = N(t); nn = q('ShaderNodeNewGeometry').outputs['Normal']; d = q('ShaderNodeVectorMath', {0: nn, 1: tuple(L)}, operation='DOT_PRODUCT').outputs['Value']; sh = q('ShaderNodeValToRGB', {0: d}); cr = sh.color_ramp; cr.interpolation = 'CONSTANT'; cs = (tuple(a*b for a, b in zip(c, (.34, .34, .52))), c, tuple(min(1, a*1.18+.10) for a in c)); cr.elements[0].position = 0; cr.elements[0].color = (*cs[0], 1); cr.elements[1].position = .18; cr.elements[1].color = (*cs[1], 1); e = cr.elements.new(.93); e.color = (*cs[2], 1); em = q('ShaderNodeEmission', {0: sh.outputs[0], 1: 1.}); t.links.new(em.outputs[0], t.nodes['Material Output'].inputs[0]); return m
def fox(mk, line=None):
    """A sitting cartoon fox. mk(color) makes each material. line: thickness of an inverted-hull outline."""
    o, w, k, g_ = mk('#e8702a'), mk('#fbf1de'), mk('#2a1c1a'), mk('#3fae6a'); O = []; S_ = lambda *a: O.append(skinned(*a))
    def skinned(F, lo, d, m): return skin(F, lo, d, m)
    lo, hi = (-1.3, -1.0, -.02), (1.5, 1.1, 2.35); P, d = space(lo, hi, 150); x, y, z = P; X = np.abs(x)
    B = ell(P, (0, .12, .55), (.46, .44, .60)); B = smin(B, ell((X, y, z), (.30, .10, .24), (.26, .42, .26)), .1); B = smin(B, ell((X, y, z), (.19, -.30, .30), (.11, .12, .34)), .08); O.append(skin(B, lo, d, o))
    H = ell(P, (0, -.12, 1.42), (.56, .48, .44)); H = smin(H, ell((X, y, z), (.30, -.22, 1.30), (.26, .28, .22)), .12); H = smin(H, seg(P, (0, -.45, 1.32), (0, -.80, 1.26), .17, .07), .14); E = seg((X, y, z), (.34, -.02, 1.72), (.46, .02, 2.16), .19, .03); H = smin(H, E, .05); O.append(skin(H, lo, d, o))
    T = np.minimum.reduce([seg(P, a, b, r1, r2) for a, b, r1, r2 in (((.3, .4, .2), (.85, .45, .25), .14, .24), ((.85, .45, .25), (1.12, .35, .75), .24, .26), ((1.12, .35, .75), (1.0, .25, 1.2), .26, .12))]); O.append(skin(T, lo, d, o)); O.append(skin(seg(P, (1.06, .28, 1.08), (.96, .22, 1.34), .19, .02), lo, d, w))
    O.append(ball((0, -.24, .62), .30, w, 48, (.85, .75, 1.25))); O += [ball((s*.27, -.47, 1.24), .19, w, 48, (1.05, .8, .72)) for s in (-1, 1)]; O.append(ball((0, -.86, 1.30), .075, k, 32)); O += [ball((s*.23, -.56, 1.50), .068, k, 32, (1, .6, 1.35)) for s in (-1, 1)]; [ball((s*.235+.018, -.605, 1.535), .02, mk('#ffffff'), 16) for s in (-1, 1)]; O += [ball((s*.19, -.42, .06), .12, k, 32, (1, 1.3, .55)) for s in (-1, 1)]
    if line:
        b = D_().materials.new('ln'); b.use_nodes = True; t = b.node_tree; q = N(t); [t.nodes.remove(n) for n in list(t.nodes) if n.type == 'BSDF_PRINCIPLED']; ge = q('ShaderNodeNewGeometry').outputs['Backfacing']; mx = q('ShaderNodeMixShader', {0: ge, 1: q('ShaderNodeBsdfTransparent'), 2: q('ShaderNodeEmission', {0: col('#1d1420'), 1: 1.})}) if 0 else q('ShaderNodeMixShader', {0: ge, 1: q('ShaderNodeBsdfTransparent').outputs[0], 2: q('ShaderNodeEmission', {0: col('#1d1420')}).outputs[0]}); t.links.new(mx.outputs[0], t.nodes['Material Output'].inputs[0])
        for a in O:
            me = a.data.copy(); c = bpy.data.objects.new('hull', me); b3d.C.scene.collection.objects.link(c); c.matrix_world = a.matrix_world.copy(); c.location = a.location; c.scale = a.scale; c.rotation_euler = a.rotation_euler; n = len(me.vertices); v = np.empty(n*3, np.float32); me.vertices.foreach_get('co', v); nr = np.empty(n*3, np.float32); me.vertices.foreach_get('normal', nr); nr = nr.reshape(-1, 3); v = v.reshape(-1, 3); ctr = v.mean(0); sg = np.sign((nr*(v-ctr)).sum()); sc = np.array(a.scale); nr = nr*sg/sc; me.vertices.foreach_set('co', (v+nr*line).ravel()); me.materials.clear(); me.materials.append(b); me.update()
            if sg > 0: 
                import bmesh; bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.reverse_faces(bm, faces=bm.faces[:]); bm.to_mesh(me); bm.free()
            # with flipped faces the far side faces the camera from behind, so the near side stays clear
            c.visible_shadow = False
    return O
FX = dict(loc=(-1.1, -5.4, 1.7), target=(.14, 0, 1.08), lens=60)
def flatstage(ex, bg='#9fd3c7', fl='#7fbfae'):
    b3d.reset(); world(bg, 1.); ex(); cyl((.15, .05, -.03), 1.65, .05, glow(fl, 1.), 96); camera(FX['loc'], FX['target'], FX['lens'])
@pair3d('toon-ramp', 'A cartoon fox for a children\'s app', 'Smooth shading: it looks like a plastic figure', 'Toon ramp: two flat tones with a hard edge', e=1.)
def _(g):
    if g: flatstage(lambda: fox(toon))
    else: stage(lambda: fox(lambda c: mat(c, .4)), '#9fd3c7', **FX)
@pair3d('inverted-hull', 'The same fox in flat colors', 'No outline: paws, tail, and body run together', 'Inverted hull: a dark line around every part', e=1.)
def _(g): flatstage(lambda: fox(toon, .026 if g else None))

def chair(m1, m2, m3):
    """A mid-century lounge chair."""
    n = 40; prof = [(-.60, .42), (-.30, .38), (.10, .36), (.36, .44), (.50, .70), (.62, 1.05), (.72, 1.42)]; t = np.linspace(0, 1, len(prof)); q = np.linspace(0, 1, n); Y = ndi.gaussian_filter1d(np.interp(q, t, [p[0] for p in prof]), 2., mode='nearest'); Z = ndi.gaussian_filter1d(np.interp(q, t, [p[1] for p in prof]), 2., mode='nearest'); W_ = .56+.05*np.sin(q*pi)
    for th, off, m in ((.045, 0., m1), (.13, .085, m2)):
        v = [(s*w*(1-.03*(off > 0)), y-off*.55*(z > .6), z+off*(z < .75)*.9) for y, z, w in zip(Y, Z, W_) for s in np.linspace(-1, 1, 17)]; o = mesh(v, [(j*17+i, j*17+i+1, (j+1)*17+i+1, (j+1)*17+i) for j in range(n-1) for i in range(16)], m, smooth=True); mod(o, 'SOLIDIFY', thickness=th, offset=0); mod(o, 'BEVEL', width=.02 if th < .1 else .05, segments=4)
    [tube([(s*.40, -.38, .37), (s*.56, -.58, .02)], .028, m3, radii=(1.1, .7)) for s in (-1, 1)]; [tube([(s*.38, .30, .38), (s*.52, .62, .02)], .028, m3, radii=(1.1, .7)) for s in (-1, 1)]; [tube([(s*.58, -.35, .42), (s*.66, -.36, .70), (s*.66, .1, .74), (s*.62, .58, .76)], .030, m3) for s in (-1, 1)]
@pair3d('clay-render', 'Review the shape of a chair', 'Full materials: wood and fabric hide the form', 'Clay render: one gray, only the shape speaks', e=1.)
def _(g):
    def ex(): c = mat('#c4c0b8', .75); r = (c, c, c) if g else (wood('#4a2712', '#b0743e'), mat('#b8452f', .9, nodes=lambda q: dict(base=q.mix(q.math('GREATER_THAN', q.math('SINE', q.math('MULTIPLY', q.math('ADD', q('ShaderNodeSeparateXYZ', {0: TC(q)}).outputs[0], q('ShaderNodeSeparateXYZ', {0: TC(q)}).outputs[2]), 42.)), .1), '#b8452f', '#f0c65a'))), metal('#d2a24a', .15)); chair(*r); box((0, 0, -.02), (30, 30, .02), c if g else mat('#3f6f6a', .6), bevel=0)
    stage(ex, '#c4c0b8' if g else '#3f6f6a', loc=(-2.6, -4.2, 1.9), target=(0, .05, .68), lens=58)
@pair3d('matcap', 'A sculptor checks a monster while working', 'Flat viewport color: the folds can\'t be seen', 'Matcap: a painted ball lights every fold at once', e=1.)
def _(g):
    b3d.reset(); world('#3a3f47', 1.); m = D_().materials.new('mc'); m.use_nodes = True; t = m.node_tree; [t.nodes.remove(n) for n in list(t.nodes) if n.type == 'BSDF_PRINCIPLED']; q = N(t)
    if g:
        k = 256; y, x = np.mgrid[0:k, 0:k]/(k-1)*2-1; r = np.sqrt(x*x+y*y).clip(0, .999); nz_ = np.sqrt(1-r*r); n_ = np.stack([x, -y, nz_], -1); ld = np.array([-.55, .62, .56]); df = (n_ @ ld).clip(0, 1); a = np.array([.13, .035, .025])+df[..., None]*np.array([.72, .26, .16]); h = norm3(ld+np.array([0, 0, 1.])); a += (((n_ @ h).clip(0, 1))**26)[..., None]*np.array([.75, .62, .5]); a += (np.clip(1-nz_, 0, 1)**2.5*np.clip(x*.7-y*-.4, 0, 1))[..., None]*np.array([.25, .45, .9]); i = image(np.clip(a, 0, 1).astype(np.float32)**(1/1.6)); nn = q('ShaderNodeVectorTransform', {0: q('ShaderNodeNewGeometry').outputs['Normal']}, vector_type='NORMAL', convert_from='WORLD', convert_to='CAMERA').outputs[0]; s = q('ShaderNodeSeparateXYZ', {0: nn}); uv = q('ShaderNodeCombineXYZ', {0: q.math('MULTIPLY_ADD', s.outputs[0], .49, .5), 1: q.math('MULTIPLY_ADD', s.outputs[1], .49, .5)}); c = q('ShaderNodeTexImage', {0: uv}, image=i).outputs[0]
    else: c = col('#8a4a3a')
    t.links.new(q('ShaderNodeEmission', {0: c}).outputs[0], t.nodes['Material Output'].inputs[0]); F, lo, d, P = ogre(3, 190, raw=True); skin(F, lo, d, m, (0, 0, 1.38)); [ball((s*.285, -.60, 1.505), .112, m, 32) for s in (-1, 1)]; camera((-1.5, -5.2, 1.7), (0, 0, 1.34), 60)
def norm3(a): return a/np.linalg.norm(a)

@pair3d('cutaway', 'How a coffee machine works', 'Closed: you see a box and have to believe the text', 'Cutaway: one corner is gone, and all is visible', e=1.)
def _(g):
    def ex():
        red = mat('#c9352c', .18, Coat_Weight=1.); st = metal('#c9ced3', .2); br = metal('#c98a45', .22); bk = mat('#191c20', .4); cu = mat('#f2b233', .6)
        body = outward(box((0, 0, 1.15), (1.5, 1.0, 1.7), red, bevel=0)); mod(body, 'BEVEL', width=.09, segments=5); bake_mods(body); inn = outward(box((0, 0, 1.15), (1.38, .88, 1.58), None, bevel=0)); inn.hide_render = True; b = mod(body, 'BOOLEAN', operation='DIFFERENCE', object=inn, solver='EXACT'); bake_mods(body)
        if g: c = outward(box((.12, -.60, 1.32), (1.9, 1.0, 1.5), cu, bevel=0)); c.data.materials.clear(); c.data.materials.append(cu); c.hide_render = True; mod(body, 'BOOLEAN', operation='DIFFERENCE', object=c, solver='EXACT', material_mode='TRANSFER'); bake_mods(body)
        lathe((-.32, .05, .86), [(1e-3, 0), (.24, .02), (.28, .1), (.28, .62), (.24, .70), (1e-3, .72)], br, 64); box((.38, .15, 1.38), (.46, .44, .86), mat('#5fb4e8', .05, Transmission_Weight=.85, IOR=1.33), bevel=.03); cyl((.36, .0, .66), .15, .26, bk, rot=(0, pi/2, 0)); cyl((.18, .0, .66), .09, .14, st, rot=(0, pi/2, 0)); pc = metal('#d98250', .25); tube([(.38, .10, .96), (.50, -.06, .84), (.42, 0, .74)], .028, pc); tube([(.10, 0, .66), (-.10, -.05, .66), (-.30, .0, .72), (-.32, .05, .88)], .028, pc); a = np.linspace(0, 8*pi, 120); tube([(-.32+.17*math.cos(t), .05+.17*math.sin(t), 1.62+.16*t/(8*pi)) for t in a], .018, pc); tube([(-.32, -.12, 1.55), (-.05, -.30, 1.60), (0, -.42, 1.3), (0, -.50, .95), (0, -.60, .86)], .030, pc)
        lathe((0, -.66, .62), [(1e-3, .0), (.14, 0), (.17, .05), (.17, .18), (.20, .2), (.20, .26), (1e-3, .26)], st, 64); tube([(0, -.80, .74), (0, -1.15, .70)], .035, bk, radii=(.8, 1.15)); box((0, -.55, .12), (1.3, 1.0, .18), bk, bevel=.04); box((0, -.62, .215), (1.1, .6, .02), st, bevel=.005); lathe((0, -.66, .23), [(1e-3, 0), (.09, 0), (.13, .17), (.115, .17), (1e-3, .03)], mat('#fff', .2, Coat_Weight=.6), 48); [box((s*.6, .3, .18), (.14, .14, .3), bk, bevel=.02) for s in (-1, 1)]
        if not g: cyl((.45, -.52, 1.62), .09, .06, st, rot=(pi/2, 0, 0)); cyl((-.45, -.52, 1.62), .14, .05, mat('#f6f2e8', .3), rot=(pi/2, 0, 0)); text('BRUNO', (0, -.505, 1.30), .17, mat('#f6ead2', .4), ext=.006)
    stage(ex, '#d8c9b0', loc=(-1.5, -5.3, 2.3), target=(0, -.1, .98), lens=58)

@pair3d('color-material-variants', 'One kettle, offered in four finishes', 'Four renders with new angles: you can\'t compare', 'Same camera, same light: only the finish changes', e=1.)
def _(g):
    def ex():
        F_ = [mat('#f0ece2', .2, Coat_Weight=1.), mat('#1b1d20', .6), metal('#c9824a', .22), mat('#3f7f73', .2, Coat_Weight=1.)]; r = random.Random(4)
        for i, m in enumerate(F_):
            x = -1.72+1.15*i; s = .60; z0 = 0; a = 0.
            if not g: s *= (.75, 1.15, .62, .95)[i]; a = (.9, -1.6, 2.7, -.5)[i]; z0 = 0.; 
            e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); b4 = set(D_().objects); R = ndi.gaussian_filter1d(np.interp(np.linspace(0, 1, 50), [0, .04, .4, .8, 1], [.60, .70, .66, .46, .36]), 2.2, mode='nearest'); lathe((0, 0, 0), [(1e-3, 0)]+list(zip(R, np.linspace(0, 1.05, 50)))+[(1e-3, 1.06)], m, 96); k = mat('#2a2420', .5); cyl((0, 0, 1.08), .30, .05, m, 64); ball((0, 0, 1.16), .07, k, 32); tube([(.52, 0, .42), (.78, 0, .60), (.84, 0, .90), (.98, 0, 1.0)], .07, m, radii=(1.5, 1, .7)); tube([(-.42, 0, .95), (-.60, 0, 1.25), (-.95, 0, 1.15), (-.92, 0, .60), (-.66, 0, .32)], .05, k)
            for o in D_().objects:
                if o not in b4 and o is not e: o.parent = e
            e.scale = (s,)*3; e.rotation_euler = (0, 0, a); e.location = (x, 0, z0)
    stage(ex, '#cfc3b4', loc=(0, -5.8, 1.5), target=(0, 0, .48), lens=47)

@anim3d('turntable', 'Show a camera model to a client', 'The model flips around: you never see its shape', 'Turntable: one slow, even turn at a fixed height', dur=4., fps=12, e=1., spp=10)
def _(g, t):
    def ex():
        e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); b4 = set(D_().objects); bk = mat('#1b1d20', .55); st = metal('#c9ccd0', .22); tn = mat('#9c5f34', .6); box((0, 0, .52), (1.7, .42, .62), tn, bevel=.05); box((0, 0, .90), (1.7, .42, .22), st, bevel=.05); box((0, 0, .18), (1.7, .42, .12), st, bevel=.04); lathe((.08, -.20, .54), [(1e-3, -.42), (.24, -.42), (.30, -.44), (.33, -.40), (.33, -.20), (.38, -.18), (.38, 0)], bk, 48, rot=(-pi/2, 0, 0)).scale = (1, 1, -1); lathe((.08, -.66, .54), [(1e-3, 0), (.20, .03), (.24, .0)], mat('#1d2f5c', .03, Coat_Weight=1.), 48, rot=(pi/2, 0, 0)); cyl((-.58, 0, 1.06), .14, .10, st, 32); cyl((.60, 0, 1.06), .11, .10, st, 32); cyl((.34, 0, 1.05), .06, .08, metal('#d9a24a'), 24); box((0, -.02, 1.07), (.42, .30, .14), st, bevel=.03); box((0, -.19, 1.07), (.26, .03, .08), mat('#0c1118', .05), bevel=.01); box((-.1, .22, .56), (.9, .03, .50), mat('#0d1422', .06, Coat_Weight=1.), bevel=.01); [cyl((.62, .22, .42+.17*i), .045, .03, st, 20, rot=(pi/2, 0, 0)) for i in range(3)]
        [setattr(o, 'parent', e) for o in D_().objects if o not in b4 and o is not e]; u = t/4.
        if g: e.rotation_euler = (0, 0, 2*pi*u)
        else: e.rotation_euler = (1.5*math.sin(2*pi*u*2+.4), 1.2*math.sin(2*pi*u*3), 2.6*math.sin(2*pi*u*2)); e.location = (.25*math.sin(2*pi*u*3), 0, .55+.35*math.sin(2*pi*u*2))
        cyl((0, 0, .05), 1.25, .1, mat('#f1ece2', .4), 96)
    stage(ex, '#8fa9a6', loc=(0, -5.0, 2.1), target=(0, 0, .62), lens=56)
