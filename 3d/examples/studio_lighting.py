"""Studio lighting for product renders and portraits."""
from props import *
import props
def dark(extra, bg='#14161b', **k): stage(extra, bg, lights=False, **{**dict(env=.05), **k})
def perfume(loc=(0, 0, 0), liquid='#e8a15c'):
    """A heavy square perfume bottle."""
    gl = mat('#ffffff', 0., Transmission_Weight=1., IOR=1.5); x, y, z = loc; box((x, y, z+.56), (1.0, .42, 1.1), gl, bevel=.07); box((x, y, z+.55), (.82, .27, .84), mat(liquid, 0., Transmission_Weight=1., IOR=1.34), bevel=.05); cyl((x, y, z+1.13), .15, .09, metal('#d9b46a', .15), bevel=.01); box((x, y, z+1.38), (.42, .36, .40), mat('#101114', .12, Coat_Weight=1.), bevel=.03); text('NOIR', (x, y-.216, z+.55), .17, mat('#fff8ea', .4), ext=.002, font='Newsreader-500')
def watch(loc=(0, 0, 1), m=None):
    """A wrist watch standing upright and facing the camera."""
    x, y, z = loc; st = m or metal('#d7dade', .16); lathe((x, y, z), [(.70, .10), (.82, .08), (.86, 0), (.86, -.14), (.74, -.20), (1e-3, -.20)], st, 128, rot=(pi/2, 0, 0)); lathe((x, y-.02, z), [(1e-3, .0), (.70, .0), (.70, .05)], mat('#0e1a2e', .25, Coat_Weight=.6), 96, rot=(pi/2, 0, 0))
    for i in range(12): a = i*pi/6; b = box((x+.56*math.sin(a), y-.05, z+.56*math.cos(a)), (.045, .03, .15 if i % 3 else .2), metal('#f0e6cf', .15), bevel=.004); b.rotation_euler = (0, a, 0)
    for a, l, w in ((-1.05, .36, .055), (1.05, .52, .038)): b = box((x+l/2*math.sin(a), y-.075, z+l/2*math.cos(a)), (w, .015, l), metal('#f5f5f5', .12), bevel=.003); b.rotation_euler = (0, a, 0)
    cyl((x, y-.08, z), .045, .03, st, rot=(pi/2, 0, 0)); cyl((x+.93, y+.05, z), .07, .13, st, rot=(0, pi/2, 0), bevel=.01); le = mat('#3a2015', .55)
    for s in (-1, 1): mod(box((x, y+.10, z+s*1.15), (.66, .10, .75), le, bevel=.03), 'SUBSURF', levels=0)
def black_set(extra, loc, target, lens, bg='#000000'):
    """A black studio with a glossy floor. Lamps stay out of the picture."""
    b3d.reset(); world(bg, 1. if bg != '#000000' else 0.); extra(); box((0, 0, -.05), (14, 14, .1), mat('#050506', .8), bevel=0); camera(loc, target, lens)
def round_off(p, n=3):
    """Cuts the corners of a profile again and again until it is a smooth curve."""
    for _ in range(n): p = [p[0]]+[tuple(.75*a+.25*b if k == 0 else .25*a+.75*b for a, b in zip(u, v)) for u, v in zip(p, p[1:]) for k in (0, 1)]+[p[-1]]
    return p
def hide(f, *a):
    b4 = set(D_().objects); f(*a); [setattr(o, 'visible_camera', False) for o in D_().objects if o not in b4]

@pair3d('softbox-size', 'A glazed vase. The light has the same power', 'Small lamp: a hard dot and a knife-edge shadow', 'Large softbox up close: long glow, soft shadow', e=1.)
def _(g):
    def ex():
        R = ndi.gaussian_filter1d(np.interp(np.linspace(0, 1, 60), [0, .1, .4, .65, .82, .92, 1], [.34, .48, .74, .60, .26, .24, .34]), 2.5, mode='nearest'); lathe((0, 0, 0), [(1e-3, 0)]+list(zip(R, np.linspace(0, 1.75, 60)))+[(.28, 1.74), (.2, 1.5), (1e-3, 1.5)], mat('#1f5f6b', .07, Coat_Weight=.5), 128); tube([(0, 0, 1.5), (.1, 0, 2.1), (.35, 0, 2.55)], .018, mat('#4c6b32')); r = random.Random(2); [ball((.08+.05*i, r.uniform(-.06, .06), 1.95+.1*i), .085, mat('#f2c6cf', .7), 16, (1, .6, 1)) for i in range(7)]
        if g: softbox((-2.3, -1.5, 2.2), (0, 0, .9), 2.2, 2.6, 330)
        else: softbox((-2.3*1.3, -1.5*1.3, 2.9), (0, 0, .9), .12, .12, 480)
    dark(ex, '#b9a892', loc=(0, -5.4, 1.7), target=(0, 0, 1.12), lens=54, env=.16)

@pair3d('strip-light', 'A black wine bottle on a dark table', 'One round lamp: the shape gets lost in the black', 'Two strip lights: long clean lines show the curve', e=1.05)
def _(g):
    def ex():
        pr = [(1e-3, 0), (.36, 0), (.40, .04), (.40, 1.25), (.37, 1.42), (.18, 1.72), (.145, 1.85), (.145, 2.28), (.165, 2.29), (.165, 2.37), (1e-3, 2.37)]; lathe((0, 0, 0), pr, mat('#050706', .04, Coat_Weight=1.), 128); lathe((0, 0, .42), [(.404, 0), (.404, .56)], mat('#efe7d6', .7), 128); text('CASA', (0, -.408, .78), .17, mat('#1c1a17'), ext=.001, font='Newsreader-500'); text('RIBERA', (0, -.408, .60), .10, mat('#9c2f2a'), ext=.001, font='Newsreader-500'); lathe((0, 0, 1.9), [(.15, 0), (.15, .40), (.17, .40), (.17, .48), (1e-3, .49)], metal('#8c1f24', .3), 64)
        if g: hide(softbox, (-1.55, -.6, 1.3), (0, 0, 1.2), .28, 2.9, 75); hide(softbox, (1.5, -.1, 1.3), (0, 0, 1.2), .22, 2.9, 60)
        else: light('AREA', (0, -3.4, 2.6), (0, 0, 1.2), 150, '#fff', .35)
    black_set(ex, (0, -5.8, 1.5), (0, 0, 1.18), 58, '#0b0d11')

@pair3d('dark-field-lighting', 'A crystal glass against black', 'Front light: the glass almost disappears', 'Dark field: light from behind draws bright edges', e=1.05, spp=70, bounces=14)
def _(g):
    def ex():
        gl = mat('#ffffff', 0., Transmission_Weight=1., IOR=1.5); lathe((0, 0, .02), round_off([(1e-3, .03), (.10, .035), (.42, .0), (.44, .015), (.12, .07), (.05, .14), (.04, .5), (.05, .92), (.2, 1.02), (.46, 1.30), (.52, 1.62), (.44, 2.1), (.425, 2.1), (.50, 1.62), (.44, 1.32), (.18, 1.07), (1e-3, 1.04)]), gl, 128)
        if g: [hide(softbox, (s*1.9, 1.1, 1.2), (0, 0, 1.1), 1.0, 2.8, 90) for s in (-1, 1)]
        else: softbox((.6, -4.2, 2.4), (0, 0, 1.1), 1.0, 1.0, 160)
    black_set(ex, (0, -5.4, 1.4), (0, 0, 1.06), 58, '#020203')

@pair3d('bright-field-lighting', 'Two glasses for a shop catalog', 'White room: pale edges melt into the backdrop', 'Black cards at the sides: dark, clear outlines', e=.92, spp=70, bounces=14)
def _(g):
    b3d.reset(); world('#ffffff', .9 if not g else .02); gl = mat('#ffffff', 0., Transmission_Weight=1., IOR=1.5); lathe((-.50, 0, .0), [(1e-3, 0), (.36, 0), (.40, .05), (.46, 1.45), (.43, 1.45), (.37, .16), (1e-3, .14)], gl, 128); lathe((.62, .1, .0), round_off([(1e-3, .03), (.10, .035), (.38, .0), (.40, .015), (.12, .07), (.05, .14), (.04, .5), (.05, .84), (.2, .92), (.42, 1.16), (.47, 1.42), (.41, 1.85), (.395, 1.85), (.45, 1.42), (.40, 1.18), (.18, .97), (1e-3, .94)]), gl, 128)
    box((0, 2.2, 1.0), (5.2 if g else 30, .05, 6), glow('#ffffff', .9), bevel=0); fl = box((0, 0, -.02), (30, 30, .03), mat('#ffffff', .25, emit=None), bevel=0); light('AREA', (0, -1, 4), (0, 0, 0), 190 if g else 20, '#ffffff', 2.5)
    if g: [setattr(box((s*2.0, 0, 1.2), (.04, 3.2, 4.0), mat('#010101', 1.), bevel=0), 'visible_camera', False) for s in (-1, 1)]
    camera((0, -5.2, 1.15), (.02, 0, .88), 62)

@pair3d('light-linking', 'A black headphone on a dark set', 'A brighter key also burns the backdrop', 'Light linked to the product: the set stays dark', e=1.)
def _(g):
    def ex():
        bk = mat('#0b0c0f', .38, Coat_Weight=.2); before = set(D_().objects); P_ = [(1.0*math.sin(t), 0, 1.15+.98*math.cos(t)) for t in np.linspace(-pi*.58, pi*.58, 40)]; tube(P_, .075, bk); tube([(p[0]*.95, 0, 1.15+(p[2]-1.15)*.95) for p in P_[9:-9]], .10, mat('#17191e', .8))
        for s in (-1, 1): lathe((s*.92, 0, .82), [(1e-3, .0), (.36, .0), (.46, .05), (.50, .16), (.44, .26), (.28, .31), (1e-3, .32)], bk, 96, rot=(0, s*pi/2, 0)); lathe((s*.92, 0, .82), [(.18, 0), (.44, 0), (.46, -.08), (.40, -.18), (.2, -.17)], mat('#1b1d22', .85), 64, rot=(0, s*pi/2, 0)); torus((s*1.20, 0, .82), .30, .012, metal('#d9a25a', .2), (0, pi/2, 0))
        prod = [o for o in D_().objects if o not in before]; r = bpy.data.objects.new('rig', None); b3d.C.scene.collection.objects.link(r); [setattr(o, 'parent', r) for o in prod]; r.rotation_euler = (0, 0, -.75); box((0, 1.5, 1.4), (6, .1, 3.6), mat('#7b2f22', .8), bevel=0); box((0, 0, -.022), (6, 4, .06), mat('#7b2f22', .5), bevel=0)
        before = set(D_().objects); softbox((-2.0, -2.2, 2.6), (0, 0, 1.0), 1.5, 1.5, 620 if True else 0); L = [o for o in D_().objects if o not in before]
        if g: c = D_().collections.new('only'); [c.objects.link(o) for o in prod]; [setattr(o.light_linking, 'receiver_collection', c) for o in L]
        light('AREA', (1.5, -2, 4), (0, 1, 1), 70, '#ffb48a', 2.)
    dark(ex, '#7b2f22', loc=(0, -5.4, 1.6), target=(0, 0, 1.06), lens=58, env=.05)

@pair3d('light-falloff', 'Three cups in a row. The lamp moves, the exposure is fixed on the first', 'Lamp close: the third cup sinks into the dark', 'Lamp three times farther: all three are even', e=1.)
def _(g):
    def ex():
        for i, c in enumerate(('#d9573b', '#e9b64a', '#3e8f86')): x = -1.35+1.35*i; lathe((x, 0, 0), [(1e-3, 0), (.30, 0), (.36, .04), (.44, .80), (.42, .81), (.34, .09), (1e-3, .07)], mat(c, .3, Coat_Weight=.5), 96); torus((x+.50, 0, .42), .20, .045, mat(c, .3, Coat_Weight=.5), (pi/2, 0, 0)); cyl((x, 0, .70), .405, .02, mat('#2b160c', .15), 64)
        k = 3.2 if g else 1.; dx, dz = .95, 1.0; light('AREA', (-1.35-dx*k, -.7*k, .5+dz*k), (-1.35, 0, .45), 46*k*k, '#fff3df', .5*k)
    dark(ex, '#8c8479', loc=(0, -5.8, 1.9), target=(0, 0, .48), lens=56, env=.03)

@pair3d('gobo', 'A plain wall behind a clay pot', 'Even light: a flat wall with no story', 'Gobo: leaf shadows suggest a window and a garden', e=1.)
def _(g):
    def ex():
        w = mat('#e3b591', .9); box((0, 1.2, 1.6), (7, .1, 4.2), w, bevel=0); box((0, 0, -.022), (7, 5, .06), mat('#c98f68', .8), bevel=0); R = ndi.gaussian_filter1d(np.interp(np.linspace(0, 1, 50), [0, .1, .45, .8, .9, 1], [.28, .36, .58, .40, .36, .44]), 2, mode='nearest'); lathe((-.35, 0, 0), [(1e-3, 0)]+list(zip(R, np.linspace(0, 1.15, 50)))+[(.38, 1.14), (.3, .9), (1e-3, .9)], mat('#a8452c', .75), 96); box((.75, -.1, .16), (.9, .6, .32), mat('#f1e6d4', .8), bevel=.02); ball((.72, -.1, .50), .18, mat('#dfa13a', .5), 48)
        light('SUN', (-5, -5.2, 4.8), (0, 0, .6), 4.2 if g else 3.2, '#ffe2bd', .012)
        if g:
            r = np.random.default_rng(8); D0 = np.array([-5, -5.2, 4.2]); D0 = D0/np.linalg.norm(D0); m = mat('#111', 1.)
            for st in range(5):
                o = np.array([-1.7+st*.95, 1.1, 2.9-.35*(st % 2)])+D0*2.9; a0 = r.uniform(-2.2, -1.2)
                for i in range(15): t = i/14; c = o+np.array([math.cos(a0)*t*1.9, 0, math.sin(a0)*t*1.9]); s = 1 if i % 2 else -1; an = a0+s*(.95-.45*t); L_ = .62*(1-.6*t); ux = np.array([math.cos(an), 0, math.sin(an)]); vx = np.array([-math.sin(an), 0, math.cos(an)]); mesh([tuple(c+ux*L_*q+vx*L_*.13*z) for q, z in ((0, 0), (.3, 1), (.65, .8), (1, 0), (.65, -.8), (.3, -1))], [tuple(range(6))], m).visible_camera = False
    dark(ex, '#e3b591', loc=(0, -5.2, 1.5), target=(0, 0, 1.05), lens=42, env=.35)

@pair3d('gradient-light', 'A matte black phone back with a glossy camera bar', 'Even panel: reflections are flat white blocks', 'Panel that fades: reflections roll off softly', e=1.)
def _(g):
    def ex():
        r = bpy.data.objects.new('rig', None); b3d.C.scene.collection.objects.link(r); before = set(D_().objects); gl = mat('#07090d', .03, Coat_Weight=1., IOR=1.7); box((0, 0, 0), (1.05, .09, 2.05), gl, bevel=.045, seg=8); [lathe((x, -.045, z), [(1e-3, .05), (.15, .05), (.19, .06), (.21, .04), (.21, 0)], metal('#8c9097', .12), 64, rot=(pi/2, 0, 0)) for x, z in ((-.24, .72), (.24, .72), (0, .36))]; [lathe((x, -.097, z), [(1e-3, .01), (.10, .004), (.14, 0)], mat('#050a18', .02, Coat_Weight=1.), 48, rot=(pi/2, 0, 0)) for x, z in ((-.24, .72), (.24, .72), (0, .36))]
        [setattr(o, 'parent', r) for o in D_().objects if o not in before and o is not r]; r.location = (0, 0, 1.15); r.rotation_euler = (-.10, .28, .42)
        def panel(c, w, h, rot, p):
            v = []; F = []; a = np.linspace(0, 1, 256)[None, :, None]; im = np.ones((8, 256, 3), np.float32)*(np.ones_like(a) if not g else (np.sin(a*pi/2)**0*(smooth(0., 1., a)**1.7)))*(1. if not g else 1.5); m = mat('#000000'); q = N(m.node_tree); t = q('ShaderNodeTexImage', {0: q('ShaderNodeTexCoord').outputs['UV']}, image=image(np.clip(im/1.5, 0, 1).astype(np.float32), True)).outputs[0]; pr = m.node_tree.nodes.get('Principled BSDF'); m.node_tree.links.new(t, pr.inputs['Emission Color']); pr.inputs['Emission Strength'].default_value = p*1.5; o = uvs(mesh([(-w/2, 0, -h/2), (w/2, 0, -h/2), (w/2, 0, h/2), (-w/2, 0, h/2)], [(0, 1, 2, 3)], m, c), [(0, 0), (1, 0), (1, 1), (0, 1)]); o.rotation_euler = rot; o.visible_camera = False
        panel((3.2, -2.6, 1.3), 3.0, 3.4, (0, 0, pi/2+.75), 3.6); light('AREA', (-2, 1.5, 3), (0, 0, 1), 240, '#9fb8ff', 1.)
    dark(ex, '#2a2f3a', loc=(0, -4.9, 1.5), target=(0, 0, 1.12), lens=62, env=.06)

@pair3d('kicker', 'A black coffee grinder on a black set', 'Key light only: the dark side melts into the set', 'Kicker from behind: a thin edge cuts it out', e=1.05)
def _(g):
    def ex():
        bk = mat('#0c0d10', .33, Coat_Weight=.3); lathe((0, 0, 0), [(1e-3, 0), (.52, 0), (.55, .03), (.55, .10), (.40, .16), (.38, .95), (.46, 1.05), (.46, 1.30), (1e-3, 1.30)], bk, 96); gl = mat('#ffffff', 0., Transmission_Weight=1., IOR=1.45); lathe((0, 0, 1.30), [(.30, 0), (.52, .62), (.50, .62), (.28, .02)], gl, 96); r = random.Random(3); [ball((rr*math.cos(a), rr*math.sin(a), 1.38+h), .05, mat('#3b1e10', .35), 12, (1.3, .8, .7)) for h in np.linspace(0, .34, 7) for a, rr in [(r.uniform(0, 7), r.uniform(0, .24+h*.5)) for _ in range(26)]]; lathe((0, 0, 1.92), [(1e-3, .06), (.50, .05), (.54, 0), (1e-3, 0)], bk, 96); ball((0, 0, 2.02), .07, metal('#d8a860', .2), 32); cyl((0, -.48, 1.16), .11, .1, metal('#d8a860', .2), rot=(pi/2, 0, 0)); softbox((-2.0, -2.2, 2.4), (0, 0, 1.1), .9, .9, 150)
        if g: hide(softbox, (1.5, 1.35, 1.9), (0, 0, 1.1), .4, 2.2, 190)
    black_set(ex, (.25, -5.6, 1.6), (0, 0, 1.07), 58, '#050608')

@pair3d('hdri-rotation', 'A scooter helmet lit by the same sky picture', 'Sun behind it: the front is dull and dark', 'Sky turned: the sun comes from the front left', e=.9)
def _(g):
    def ex():
        h = ball((0, 0, 1.02), .95, mat('#e8dfcc', .28, Coat_Weight=.6), 128, (.92, 1, 1.02)); torus((0, 0, 1.02), .945, .06, mat('#d9472f', .3, Coat_Weight=.5), (0, pi/2, 0)); box((0, -.62, 1.08), (1.5, .9, .36), mat('#0a0d14', .03, Coat_Weight=1.), bevel=.17, seg=8); lathe((0, 0, .05), [(.62, 0), (.74, .05), (.74, .14), (.6, .18)], mat('#16181c', .5), 96); [lathe((s*.86, 0, .98), [(1e-3, .08), (.16, .08), (.2, 0)], metal('#d9763a', .2), 48, rot=(0, s*pi/2, 0)) for s in (-1, 1)]; w = b3d.C.scene.world; q = N(w.node_tree); tc = q('ShaderNodeTexCoord').outputs['Generated']; mp = q('ShaderNodeMapping', {'Vector': tc, 'Rotation': (0, 0, math.radians(195) if g else 0)}).outputs[0]; s = q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeVectorMath', {0: mp}, operation='NORMALIZE')}); sky = q.ramp(q.math('MULTIPLY_ADD', s.outputs[2], .5, .5), (.0, '#3a3028'), (.485, '#6b5a4a'), (.5, '#f3c9a0'), (.56, '#8fb0d8'), (1., '#2b5a9c')); sd = np.array([.45, .80, .32]); sd /= np.linalg.norm(sd); dt = q('ShaderNodeVectorMath', {0: q('ShaderNodeVectorMath', {0: mp}, operation='NORMALIZE'), 1: tuple(sd)}, operation='DOT_PRODUCT').outputs['Value']; sun = q.ramp(dt, (.90, '#000'), (.985, '#806040'), (.992, '#ffffff')); em = q('ShaderNodeBackground', {0: sky, 1: .75}); e2 = q('ShaderNodeBackground', {0: sun, 1: 46.}); ad = q('ShaderNodeAddShader', {0: em, 1: e2}); w.node_tree.links.new(ad.outputs[0], next(n for n in w.node_tree.nodes if n.type == 'OUTPUT_WORLD').inputs[0])
    b3d.reset(); world('#8899aa', .5); ex(); box((0, 0, -.03), (30, 30, .06), mat('#8d8a84', .75), bevel=0); camera((0, -5.0, 1.45), (0, 0, .98), 60)

@pair3d('practical-light', 'A reading corner at night', 'The lamp is only a prop: light comes from nowhere', 'The lamp is the source: a warm pool, then dark', e=1.05)
def _(g):
    def ex():
        box((0, 1.5, 1.6), (7, .1, 4), mat('#39556b', .9), bevel=0); box((0, 0, -.022), (7, 5, .06), wood('#4a2c19', '#7c4e2e'), bevel=0); vl = cloth('#b9472f', 40); box((-.55, .45, .42), (1.35, 1.1, .36), vl, bevel=.12); box((-.55, .95, 1.0), (1.35, .3, 1.15), vl, bevel=.13); [box((-.55+s*.70, .40, .62), (.24, 1.15, .62), vl, bevel=.11) for s in (-1, 1)]; br = metal('#b98a45', .25); cyl((.85, .6, .02), .24, .05, br); cyl((.85, .6, 1.0), .022, 2.0, br); m = glow('#ffcf8a', 7.) if g else mat('#e8d8b8', .8); lathe((.85, .6, 1.70), [(.36, 0), (.22, .42)], m, 64); box((-.5, .2, .68), (.44, .32, .05), mat('#e9e2d0', .7), bevel=.01); cyl((1.25, .1, .26), .30, .03, wood(), 48); cyl((1.25, .1, .13), .03, .25, br); lathe((1.25, .1, .28), [(1e-3, 0), (.08, 0), (.10, .16), (.09, .16), (.07, .02)], mat('#f0eee8', .3), 32)
        if g: light('POINT', (.85, .6, 1.80), power=62, color='#ffb768', size=.16); light('AREA', (-3, -2, 3), (0, 0, 1), 16, '#6f9bff', 2)
        else: light('AREA', (0, -3.5, 3.6), (0, .5, .6), 260, '#ffffff', 2.5)
    dark(ex, '#39556b', loc=(.1, -5.4, 1.7), target=(.15, .4, 1.0), lens=46, env=.04)
