"""Camera and rendering: lenses, sampling, passes, and compositing."""
from props import *
import props
TC = lambda g, o='Object': g('ShaderNodeTexCoord').outputs[o]
def city(seed=2, n=7, s=1.):
    """A small block of houses with warm windows."""
    r = random.Random(seed); P_ = ['#d98a5b', '#e7c27a', '#8fa7a0', '#c9604a', '#dfd3bd', '#6f8591', '#b98ba0']
    for i in range(-n, n+1):
        for j in range(-n, n+1):
            if i % 3 == 0 or j % 3 == 0: continue
            h = r.uniform(.5, 1.5); x, y = i*.78, j*.78; box((x, y, h/2), (.62, .62, h), mat(r.choice(P_), .8), bevel=.01); box((x, y, h+.02), (.66, .66, .05), mat('#5b5f63', .8), bevel=.005)
            for k in range(int(h/.24)):
                for q in (-.17, 0., .17): z = .16+k*.24; w = glow('#ffd38a', 1.6) if r.random() < .25 else mat('#25333d', .15); box((x+q, y-.312, z), (.09, .01, .13), w, bevel=0); box((x-.312, y+q, z), (.01, .09, .13), w, bevel=0)
def car(loc, c, rot=0., s=.1):
    x, y, z = loc; R = math.cos(rot), math.sin(rot); T = lambda a, b: (x+a*R[0]-b*R[1], y+a*R[1]+b*R[0])
    for (l, w, h, zz, m) in ((4.2, 1.8, .75, .65, mat(c, .2, Coat_Weight=1.)), (2.2, 1.6, .65, 1.25, mat('#1a2026', .1))): o = box((*T(0, 0), z+zz*s), (l*s, w*s, h*s), m, bevel=.18*s); o.rotation_euler = (0, 0, rot)
    for a in (-1.3, 1.3):
        for b in (-.85, .85): cyl((*T(a*s, b*s), z+.33*s), .33*s, .2*s, mat('#111', .8), 16, rot=(pi/2, 0, rot))

@pair3d('tilt-shift', 'A toy town seen from above', 'Normal lens: a city street from a tower', 'Tilt-shift blur: the same city becomes a toy', e=1.05, spp=64)
def _(g):
    b3d.reset(); world('#bcd3e8', .9); ground('#6f7377'); city(); light('SUN', (-4, -5, 7), (0, 0, 0), 4.2, '#fff0d8', .02); r = random.Random(5)
    for i in range(-2, 3):
        for j in range(14): 
            if r.random() < .5: car((i*2.34+r.choice((-.09, .09)), -5+j*.72, 0), r.choice(['#d9362b', '#f2c230', '#2f6fd0', '#f2f2f2', '#2fa06a']), pi/2, .10)
    for i in range(36): x, y = r.choice((-2, -1, 0, 1, 2))*2.34+r.choice((-.36, .36)), r.uniform(-5, 4); ball((x, y, .30), .13, mat('#4f8a45', .9), 12); cyl((x, y, .1), .02, .2, mat('#5b4030'))
    c = camera((1.2, -7.4, 5.6), (0, -.6, .2), 44)
    if g: c.data.dof.use_dof = True; c.data.dof.focus_distance = float(np.linalg.norm(np.array((1.2, -7.4, 5.6))-np.array((0, -1.0, .4)))); c.data.dof.aperture_fstop = .055

@pair3d('two-point-perspective', 'A concrete tower for an architecture firm', 'Camera tilted up: the walls fall backward', 'Lens shifted up: every vertical stays vertical', e=1.)
def _(g):
    b3d.reset(); world('#a9c6e4', .9); ground('#9aa09a'); cn = stone('#b9b3a8', '#dad5ca', 1.5, .9, .05); gl = mat('#16242e', .06, Coat_Weight=1.); wm = glow('#ffd590', 1.5); r = random.Random(3)
    for k in range(11): z = .62*k; box((0, 0, z+.53), (3.1, 2.5, .18), cn, bevel=.01); box((0, 0, z+.22), (2.8, 2.2, .46), gl, bevel=0); [box((x, -1.13, z+.22), (.30, .03, .40), wm, bevel=0) for x in np.linspace(-1.2, 1.2, 7) if r.random() < .22]; [box((x, -1.20, z+.22), (.06, .12, .46), cn, bevel=0) for x in np.linspace(-1.5, 1.5, 9)]; [box((-1.50, y, z+.22), (.12, .06, .46), cn, bevel=0) for y in np.linspace(-1.2, 1.2, 7)]
    box((3.6, 2.5, 1.5), (2.2, 2.2, 3.0), mat('#c77a55', .8), bevel=.01); box((-4.2, 2.6, 2.0), (2.4, 2.2, 4.0), mat('#7f8c86', .8), bevel=.01); [pine((x, y, 0), h, i) for i, (x, y, h) in enumerate(((2.3, -1.7, 1.5), (-2.7, -1.0, 1.9), (3.1, -.6, 2.0)))]; [person((x, -2.6, 0), .34, rot=.4) for x in (-.9, .1)]; light('SUN', (-5, -6, 6), (0, 0, 3), 4.0, '#ffe9c9', .01)
    L_ = (-4.6, -8.2, 1.0)
    if g: d = (4.6, 8.2); c = camera(L_, (0, 0, 1.0), 23); c.data.shift_y = .30
    else: camera(L_, (0, 0, 3.75), 23)

@pair3d('orthographic-camera', 'A tiny room for an app illustration', 'Wide lens: near corner swells, walls splay out', 'Orthographic: parallel edges stay parallel', e=1.05)
def _(g):
    def ex():
        wl = mat('#f2c9a8', .9); fl = wood('#a8703f', '#cf9a63'); box((0, 0, -.045), (2.2, 2.2, .1), fl, bevel=.01); box((0, 1.06, .75), (2.2, .08, 1.5), wl, bevel=.01); box((-1.06, 0, .75), (.08, 2.2, 1.5), mat('#e9b690', .9), bevel=.01); tl = cloth('#2f7f79', 30); box((-.30, .62, .22), (1.2, .55, .26), tl, bevel=.07); box((-.30, .86, .44), (1.2, .16, .5), tl, bevel=.07); [box((-.30+s*.62, .62, .30), (.14, .58, .36), tl, bevel=.05) for s in (-1, 1)]; cyl((.05, -.15, .02), .62, .02, mat('#f6efe0', .95), 64); cyl((.05, -.15, .24), .28, .03, mat('#fff', .4), 48); cyl((.05, -.15, .13), .025, .22, metal('#c9a04a')); lathe((.05, -.15, .255), [(1e-3, 0), (.05, 0), (.07, .1), (.06, .1), (1e-3, .02)], mat('#d9573b', .3), 24); cyl((.80, .80, .62), .018, 1.2, metal('#c9a04a')); lathe((.80, .80, 1.1), [(.17, 0), (.10, .2)], glow('#ffe0a0', 3.), 48); box((-.95, -.45, .45), (.16, .75, .9), wood('#8a5730', '#b57d4a'), bevel=.01); [box((-.90, -.72+i*.075, .30+.3*(i > 3)), (.14, .05, .2), mat(c, .7), bevel=.003) for i, c in enumerate(('#d9573b', '#e9b64a', '#3e8f86', '#f2ead8', '#5b6fb5', '#d98a9a', '#2b3a4a', '#e9b64a'))]; lathe((.82, -.75, 0), [(1e-3, 0), (.12, 0), (.16, .22), (.13, .22), (1e-3, .18)], mat('#f2ead8', .5), 32); [tube([(.82, -.75, .2), (.82+.10*math.cos(a), -.75+.10*math.sin(a), .5), (.82+.26*math.cos(a), -.75+.26*math.sin(a), .62)], .028, mat('#4f8a4a', .6), radii=(.6, 1.3, .2)) for a in np.linspace(0, 6.28, 9)[:-1]]; art = svg('<rect width="476" height="360" fill="#f7efe0"/><circle cx="170" cy="180" r="90" fill="#e4572e"/><path d="M200 300L330 80 440 300Z" fill="#2b4f7f"/>', 476, 360)[..., :3]; uvs(mesh([(-.65, 1.01, .85), (.0, 1.01, .85), (.0, 1.01, 1.33), (-.65, 1.01, 1.33)], [(0, 1, 2, 3)], texmat(art)), [(0, 0), (1, 0), (1, 1), (0, 1)])
    d = np.array((1, -1, .82)); b3d.reset(); world('#9cc4d4', .8); ex(); light('AREA', (3.5, -4.5, 5), (0, 0, .4), 420, '#fff0dc', 2.5); camera(tuple(np.array((-.05, .05, .5))+d*(9 if g else 1.75)), (-.05, .05, .5), 50 if g else 20)
    if g: c = b3d.C.scene.camera.data; c.type = 'ORTHO'; c.ortho_scale = 3.9

@pair3d('macro-depth-of-field', 'A ladybug on a leaf, 7 mm long', 'Everything sharp: it looks as big as a car', 'Thin focus: now it reads as tiny', e=1.05, spp=70)
def _(g):
    def ex():
        lf = mat('#4f9a3f', .4, nodes=lambda q: dict(base=q.mix(nz(q, 3, 4), '#3f8a35', '#7cba55')), Subsurface_Weight=.3, Subsurface_Scale=.2); heightfield(lambda X, Y: .18*np.sin(X*.5+.3)-.09*Y**2+.05*np.exp(-(Y/.05)**2)+.028*np.abs(np.sin((X-np.abs(Y)*.9)*3.4))**6, -3.2, 3.4, -1.4, 1.4, 240, lf); rd = mat('#d3200f', .08, Coat_Weight=1.); bk = mat('#0b0b0c', .2, Coat_Weight=.6); z = .30; ball((0, 0, z), .56, rd, 96, (1.15, 1., .78)); ball((-.58, 0, z-.02), .28, bk, 48, (.8, 1.1, .8)); [ball((-.66, s*.17, z+.08), .07, mat('#f5f2e8', .3), 24) for s in (-1, 1)]; tube([(-.55, 0, z+.20), (0, 0, z+.445), (.64, 0, z+.05)], .012, bk); [ball((x, y, z+.436*math.sqrt(max(0, 1-(x/.644)**2-(y/.56)**2))), .095, bk, 24, (1, 1, .28)).__setattr__('rotation_euler', (-y*1.4, x*1.1, 0)) for x, y in ((-.22, -.24), (-.22, .24), (.12, -.30), (.12, .30), (.38, -.15), (.38, .15))]; [tube([(x, s*.38, .2), (x-.05, s*.66, .26), (x-.10, s*.80, .06)], .028, bk) for x in (-.3, 0, .3) for s in (-1, 1)]; [tube([(-.74, s*.1, z+.05), (-.95, s*.2, z+.18), (-1.08, s*.26, z+.16)], .016, bk) for s in (-1, 1)]; r = random.Random(2); [ball((x, y, .10+.18*math.sin(x*.5+.3)-.09*y*y+.02), rr, mat('#fff', 0., Transmission_Weight=1., IOR=1.33), 32, (1, 1, .8)) for x, y, rr in ((1.5, -.5, .13), (1.9, .3, .17), (-1.5, .5, .12), (1.15, .75, .09), (-1.9, -.35, .14), (2.6, -.2, .15))]; [tube([(x, 2.2+r.random(), -1), (x+.2, 2.3, 1), (x+r.uniform(-.5, .5), 2.4, 3)], .07, mat('#5d9a4a', .6)) for x in np.linspace(-3, 3, 8)]; [lathe((x, 2.6, h), [(1e-3, 0), (.3, .1), (.5, .35)], mat(c, .6), 24) for x, h, c in ((-1.5, 1.6, '#f2c230'), (1.1, 1.3, '#e86a8a'))]
    stage(ex, '#7fae72', loc=(-2.5, -3.2, 1.35), target=(-.05, 0, .35), lens=62)
    if g: c = b3d.C.scene.camera.data; c.dof.use_dof = True; c.dof.focus_distance = float(np.linalg.norm(np.array((-2.5, -3.2, 1.35))-np.array((-.5, -.2, .4)))); c.dof.aperture_fstop = .10

@pair3d('hero-angle', 'A small robot toy on a box cover', 'Eye-level from above: a toy on a table', 'Camera at its feet, wide lens: a giant', e=1.05)
def _(g):
    def ex():
        a = mat('#e2482d', .22, Coat_Weight=.8); b = metal('#aab2ba', .3); k = mat('#1c2026', .4); w = mat('#f2ead8', .3, Coat_Weight=.5); box((0, 0, 1.28), (.82, .52, .72), a, bevel=.07); box((0, -.27, 1.34), (.46, .05, .32), w, bevel=.02); [cyl((x, -.31, 1.36), .05, .03, glow(c, 2.5), rot=(pi/2, 0, 0)) for x, c in ((-.12, '#ffca3a'), (0, '#8ae05a'), (.12, '#5ac8ff'))]; cyl((0, 0, 1.70), .12, .12, b); box((0, 0, 1.96), (.56, .46, .44), w, bevel=.08); box((0, -.235, 1.98), (.44, .04, .16), k, bevel=.02); [ball((s*.11, -.25, 1.98), .05, glow('#63f0ff', 5), 24) for s in (-1, 1)]; cyl((0, 0, 2.28), .015, .24, b); ball((0, 0, 2.42), .05, glow('#ff5a3a', 3), 24)
        for s in (-1, 1): ball((s*.55, 0, 1.52), .19, b, 48); cyl((s*.66, -.02, 1.24), .09, .42, k); box((s*.68, -.05, .94), (.24, .30, .40), a, bevel=.05); [box((s*.68+q*.07, -.10, .70), (.05, .12, .14), b, bevel=.01) for q in (-1, 0, 1)]; cyl((s*.22, 0, .82), .10, .3, k); box((s*.23, 0, .48), (.30, .34, .48), a, bevel=.05); box((s*.25, -.07, .13), (.36, .56, .24), b, bevel=.05)
    b3d.reset(); world('#5f9cc4', .8); ex(); box((0, 0, -.05), (60, 60, .1), mat('#2f5f80', .7), bevel=0); light('AREA', (-3, -4, 4), (0, 0, 1.1), 420, '#fff0dc', 1.6); light('AREA', (3.2, 2.5, 3), (0, 0, 1.3), 260, '#cfe4ff', 1.2)
    if g: camera((-.85, -2.25, .16), (-.02, 0, 1.22), 24)
    else: camera((-1.8, -4.9, 3.7), (0, 0, 1.15), 54)

def room():
    """An attic room lit by one window."""
    w = mat('#ece4d6', .9); box((0, 1.6, 1.2), (4.2, .1, 2.6), w, bevel=0); box((1.9, 0, 1.2), (.1, 5, 2.6), w, bevel=0); box((-1.9, -.9, 1.2), (.1, 2.6, 2.6), w, bevel=0); box((-1.9, 1.35, 1.2), (.1, .6, 2.6), w, bevel=0); box((-1.9, .725, .35), (.1, .65, .7), w, bevel=0); box((-1.9, .725, 2.27), (.1, .65, .46), w, bevel=0); box((0, -2.9, 1.2), (4.2, .1, 2.6), w, bevel=0); box((0, 0, 2.5), (4.2, 6, .1), w, bevel=0); box((0, 0, -.05), (4.2, 6, .1), wood('#a98560', '#cdb08a'), bevel=0); [box((-1.88, .7, z), (.06, .9, .03), mat('#fff'), bevel=0) for z in (1.38,)]; cl = cloth('#b8402f', 40); box((.55, 1.0, .30), (1.7, .8, .32), cl, bevel=.09); box((.55, 1.38, .66), (1.7, .22, .7), cl, bevel=.09); [box((.55+s*.9, 1.0, .42), (.2, .85, .5), cl, bevel=.08) for s in (-1, 1)]; box((.2, 1.15, .62), (.4, .14, .36), cloth('#e9b64a', 40), bevel=.06); cyl((-.5, .1, .35), .36, .04, wood(), 48); cyl((-.5, .1, .17), .04, .32, metal()); lathe((-.5, .1, .37), [(1e-3, 0), (.10, 0), (.14, .12), (.07, .26), (.09, .30)], mat('#2f7f79', .2, Coat_Weight=.6), 32); [tube([(-.5, .1, .6), (-.5+.06*math.cos(a), .1+.06*math.sin(a), .9), (-.5+.24*math.cos(a), .1+.24*math.sin(a), 1.05)], .022, mat('#4f8a4a', .6), radii=(.5, 1.4, .2)) for a in np.linspace(0, 6.28, 8)[:-1]]
    light('SUN', (-6, 4.6, 6.2), (0, 0, 0), 11., '#ffecd0', .01); world('#bcd8f5', 1.4)
RC = ((.15, -2.5, 1.35), (0, .9, .85), 24)
@pair3d('light-bounces', 'An attic room. The sun comes through one window', '0 bounces: black wherever the sun doesn\'t hit', '8 bounces: light fills the room from the floor', e=1.5, spp=160, bounces=8)
def _(g):
    b3d.reset(); room(); camera(*RC)
    def q(s): s.cycles.max_bounces = s.cycles.diffuse_bounces = s.cycles.glossy_bounces = 8 if g else 0
    b3d.SET.append(q)
@pair3d('noise-threshold', 'The same attic room, two render settings', 'Few samples: grain crawls over the walls', 'Renders until noise is below the threshold', e=1.5, spp=200, bounces=8)
def _(g):
    b3d.reset(); room(); camera(*RC)
    def q(s): s.cycles.samples = 260 if g else 3; s.cycles.use_denoising = g
    b3d.SET.append(q)
@pair3d('over-denoising', 'A teddy and a letter, cleaned by the denoiser', '1 sample, denoised: fur and text turn to paint', '400 samples, denoised: every thread survives', e=1.05, spp=200)
def _(g):
    def ex():
        f = cloth('#a8703f', 22); fu = mat('#a8703f', .95, nodes=lambda q: dict(base=q.mix(nz(q, 42, 6, .8), '#5d3517', '#d39a5c'), bump=nz(q, 42, 6, .8)), bs=.9); T = (-.55, .1, 0); P_ = [((0, 0, .46), .46, (1, .9, 1)), ((0, -.05, 1.08), .38, (1, .95, .92)), ((-.30, -.02, 1.38), .13, (1, .6, 1)), ((.30, -.02, 1.38), .13, (1, .6, 1)), ((-.46, -.10, .62), .17, (1.1, .9, 1.5)), ((.46, -.10, .62), .17, (1.1, .9, 1.5)), ((-.28, -.42, .17), .18, (1, 1.5, 1)), ((.28, -.42, .17), .18, (1, 1.5, 1))]; [ball(tuple(np.array(T)+c), r, fu, 48, s) for c, r, s in P_]; ball((-.55, -.24, 1.0), .16, cloth('#e2c08f', 50), 32, (1, .8, .8)); ball((-.55, -.38, 1.06), .05, mat('#15100c', .2), 24); [ball((-.55+s*.14, -.23, 1.18), .038, mat('#0c0a08', .05, Coat_Weight=1.), 24) for s in (-1, 1)]; lines = ['Dear Nora,', 'the sea is colder than', 'last year, but the whales', 'came back. I counted nine', 'before breakfast. Keep', 'the blue coat for me.', '', 'Yours, Tom']; a = svg('<rect width="476" height="560" fill="#f4ead2"/>'+''.join(f'<text x="44" y="{80+i*58}" font-family="Newsreader" font-weight="500" font-size="36" fill="#2a2f4a">{l}</text>' for i, l in enumerate(lines)), 952, 1120, )[..., :3]; o = uvs(mesh([(-.5, 0, -.6), (.5, 0, -.6), (.5, 0, .6), (-.5, 0, .6)], [(0, 1, 2, 3)], texmat(a, .8), (.68, -.25, .62)), [(0, 0), (1, 0), (1, 1), (0, 1)]); o.rotation_euler = (-.28, 0, -.12); box((.68, .05, .25), (.5, .2, .5), wood(), bevel=.02)
    stage(ex, '#7e8f99', lights=False, env=.02, loc=(0, -4.3, 1.4), target=(.02, 0, .76), lens=58); box((0, -2.2, 4.2), (9, 9, .1), mat('#f4efe6', .9), bevel=0); light('AREA', (-1.8, -2.6, 1.9), (-1.2, -2.2, 4.2), 620, '#fff0dc', .5)
    def q(s): s.cycles.samples = 400 if g else 1; s.cycles.denoising_input_passes = 'RGB'
    b3d.SET.append(q)

@pair3d('shadow-catcher', 'A 3D armchair placed on a photo-like floor', 'No shadow: the chair floats like a sticker', 'Shadow catcher: only its shadow shows', e=1.)
def _(g):
    def ex():
        y = cloth('#e2a72e', 45); before = set(D_().objects); box((0, 0, .44), (1.0, .9, .26), y, bevel=.10); box((0, .40, .92), (1.0, .22, .9), y, bevel=.10); [box((s*.56, 0, .62), (.2, .92, .5), y, bevel=.09) for s in (-1, 1)]; [cyl((a*.45, b*.34, .15), .03, .3, wood(), 16) for a in (-1, 1) for b in (-1, 1)]; new = [o for o in D_().objects if o not in before]
        L = [l for l in []]; r = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(r); [setattr(o, 'parent', r) for o in new]; r.rotation_euler = (0, 0, .5)
        if not g: [setattr(o, 'visible_shadow', False) or setattr(o, 'visible_diffuse', False) for o in new]
    b3d.reset(); world('#dfe7ee', .9); tl = mat('#cfd4d2', .7, nodes=lambda q: dict(base=q('ShaderNodeTexChecker', {0: TC(q), 1: col('#e9e4d8'), 2: col('#7d8f8b'), 3: 1.6}).outputs[0])); box((0, 1.5, -.05), (30, 30, .1), tl, bevel=0); box((0, 3.2, 2), (30, .1, 5), mat('#b7c4bd', .9), bevel=0); box((0, 3.1, .12), (30, .1, .24), mat('#f3efe6', .6), bevel=.01); ex(); light('SUN', (-4, -2.4, 5), (0, 0, 0), 4., '#fff0d8', .03); camera((.2, -5.0, 1.8), (0, 0, .62), 54)

@pair3d('frame-overscan', 'A hand-held shot of a lighthouse, stabilized later', 'No spare pixels: black wedges after the rotation', 'Rendered 16% larger: the crop stays full', e=1.05, post=lambda a, g: __import__('camera_and_rendering').turn(a, g))
def _(g):
    b3d.reset(); world('#86b4dd', .9); box((0, 0, -.1), (40, 40, .1), mat('#1f5f7f', .12, nodes=lambda q: dict(bump=nz(q, 3, 5))), bevel=0); F = heightfield(lambda X, Y: np.maximum(-.1, 1.0*np.exp(-((X/1.6)**2+(Y/1.3)**2))-.12+.10*np.sin(X*7+Y*3)*np.exp(-(X**2+Y**2)/3)), -2.6, 2.6, -2.2, 2.2, 160, stone('#5e5a50', '#8d8674', 2)); 
    for i in range(6): lathe((0, 0, .75+i*.36), [(.42-.03*i, 0), (.42-.03*(i+1), .36)], mat('#d2392b' if i % 2 else '#f6f2e8', .5), 64)
    cyl((0, 0, 2.95), .34, .06, mat('#22262b', .4), 48); cyl((0, 0, 3.14), .17, .32, glow('#ffe7a0', 4), 32); lathe((0, 0, 3.30), [(.24, 0), (.03, .22), (1e-3, .24)], mat('#d2392b', .4), 48); box((.75, .1, .92), (.6, .45, .36), mat('#f6f2e8', .8), bevel=.01); mesh([(.42, -.15, 1.1), (1.08, -.15, 1.1), (1.08, .35, 1.1), (.42, .35, 1.1), (.42, .1, 1.34), (1.08, .1, 1.34)], [(0, 1, 5, 4), (3, 4, 5, 2), (0, 4, 3), (1, 2, 5)], mat('#8c3a2c', .8)); light('SUN', (-5, -5, 4), (0, 0, 0), 4., '#ffe3bd', .02); c = camera((.4, -7.2, 1.7), (0, 0, 1.55), 48)
    if g: c.data.lens = 48/1.16
def turn(a, g):
    h, w = a.shape[:2]; t = math.radians(5.); y, x = np.mgrid[0:h, 0:w].astype(np.float32); cx, cy = w/2, h/2; k = 1/1.16 if g else 1.; u = ((x-cx)*math.cos(t)-(y-cy)*math.sin(t))*k+cx+w*.012*(0 if g else 1); v = ((x-cx)*math.sin(t)+(y-cy)*math.cos(t))*k+cy; return np.stack([ndi.map_coordinates(a[..., c], [v, u], order=1, mode='constant', cval=0.) for c in range(3)], -1).astype(a.dtype)

def balloons(mask=None):
    """Hot-air balloons at sunset. mask: every object is black, and the red balloon is white."""
    b3d.reset(); world('#f0b27a', 1.) if not mask else world('#000000', 0.)
    M = (lambda c, r=False, e=0: glow('#ffffff' if r else '#000000', 1.)) if mask else (lambda c, r=False, e=0: mat(c, .5, Sheen_Weight=.3))
    def one(x, y, z, s, cs, r=False):
        pr = np.array([(.06, -1.0), (.20, -.93), (.52, -.55), (.86, -.05), (1.0, .42), (.90, .86), (.58, 1.20), (.25, 1.34), (.001, 1.37)]); t = np.linspace(0, 1, len(pr)); q = np.linspace(0, 1, 40); R = ndi.gaussian_filter1d(np.interp(q, t, pr[:, 0]), 1.2, mode='nearest'); Z = np.interp(q, t, pr[:, 1]); n = 96; v = [(x+s*a*(1-.05*abs(math.cos(8*b)))*math.cos(b), y+s*a*(1-.05*abs(math.cos(8*b)))*math.sin(b), z+s*h) for a, h in zip(R, Z) for b in np.linspace(0, 2*pi, n, endpoint=False)]
        for k, c in enumerate(cs): F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(39) for i in range(n) if (i//6) % len(cs) == k]; mesh(v, F, M(c, r), smooth=True)
        box((x, y, z-1.62*s), (.30*s, .30*s, .24*s), M('#8a5730'), bevel=.01); [tube([(x+a*.13*s, y+b*.13*s, z-1.5*s), (x+a*.20*s, y+b*.20*s, z-.93*s)], .010*s, M('#3a2a1c'), res=6) for a in (-1, 1) for b in (-1, 1)]
    one(-.95, 0, 1.75, .95, ['#d8262b', '#e84a35'], True); one(1.05, .9, 2.25, .78, ['#e8702a', '#f4d9a8']); one(2.1, 5, 3.3, .6, ['#c9352f', '#f0b23a']); one(-2.9, 4.5, 3.4, .55, ['#7a4a8a', '#e9c46a'])
    for k, (c, h, y) in enumerate((('#b5563a', .75, 9), ('#8a3d33', .5, 6), ('#4a2a2a', .25, 3.5))): X = np.linspace(-9, 9, 120); Z = h+.35*np.sin(X*.9+k*2)+.15*np.sin(X*2.3+k); mesh([(a, y, -2) for a in X]+[(a, y, b) for a, b in zip(X, Z)], [(i, i+1, 120+i+1, 120+i) for i in range(119)], M(c))
    if not mask: light('SUN', (-5, -4, 3.4), (0, 0, 1), 3.4, '#ffd9a8', .03)
    camera((0, -6.6, 1.55), (.05, 0, 1.75), 48)
def recolor(a, g):
    from skimage.color import rgb2hsv as rgb_to_hsv, hsv2rgb as hsv_to_rgb
    h = rgb_to_hsv(np.clip(a, 0, 1))
    if g: m = b3d.render('cryptomatte-mask', lambda: balloons(True), W, H, 24, denoise=False, bounces=1)['rgb'][..., 0].clip(0, 1)
    else: m = smooth(.085, .05, np.minimum(h[..., 0], 1-h[..., 0]))*smooth(.45, .62, h[..., 1])
    q = h.copy(); q[..., 0] = (h[..., 0]+.60) % 1; b = hsv_to_rgb(q); b = np.clip(b*1.15+np.array([.02, .05, .08]), 0, 1); return (a*(1-m[..., None])+b*m[..., None]).astype(a.dtype)
@pair3d('cryptomatte', 'Red balloon to blue: one change after the render', 'Color key: other reds turn blue, edges stay ragged', 'Cryptomatte: an exact mask of that one balloon', e=1., post=recolor)
def _(g): balloons()

@pair3d('render-in-layers', 'The client wants the lamp dimmer, after the render', 'One flat file: dimming darkens the whole room', 'Light groups: only the lamp goes down', e=1., post=lambda a, g: a if g else a*.42)
def _(g):
    def ex():
        k = 1. if not g else .10; f = 1.; box((0, 1.3, 1.5), (7, .1, 4), mat('#2e6d6a', .9), bevel=0); tp = wood('#6b3f22', '#a56c3c'); box((0, .3, .42), (3.4, 1.3, .1), tp, bevel=.02); [box((s*1.5, .3, .18), (.1, 1.1, .4), tp, bevel=.01) for s in (-1, 1)]; br = metal('#c79a4a', .2); cyl((-.9, .35, .49), .22, .04, br); cyl((-.9, .35, .85), .02, .7, br); lathe((-.9, .35, 1.12), [(.42, 0), (.22, .42)], glow('#ffcf8a', 6*k), 64); light('POINT', (-.9, .35, 1.25), power=58*k, color='#ffb45e', size=.14); tube([(.95, .3, .47), (.95, .3, .62)], .03, br); m = mat('#101318', .2); box((.75, .45, 1.0), (1.25, .06, .78), m, bevel=.02); art = svg('<rect width="476" height="290" fill="#123a6b"/><circle cx="330" cy="100" r="46" fill="#ffd98a"/><path d="M0 200L120 90 210 180 300 110 476 230V290H0z" fill="#0a1d38"/><text x="30" y="58" font-size="34" font-weight="700" fill="#fff">21:40</text>', 952, 580)[..., :3]; i = image(art); q = mat('#000', .1); n = N(q.node_tree); pr = q.node_tree.nodes.get('Principled BSDF'); q.node_tree.links.new(n('ShaderNodeTexImage', {0: TC(n, 'UV')}, image=i).outputs[0], pr.inputs['Emission Color']); pr.inputs['Emission Strength'].default_value = 1.1; uvs(mesh([(.17, .415, .65), (1.33, .415, .65), (1.33, .415, 1.35), (.17, .415, 1.35)], [(0, 1, 2, 3)], q), [(0, 0), (1, 0), (1, 1), (0, 1)]); light('AREA', (.75, .1, 1.0), (.2, -1, .6), 9, '#6fa8ff', .8); lathe((-.2, .05, .47), [(1e-3, 0), (.12, 0), (.15, .26), (.135, .26), (.11, .03), (1e-3, .03)], mat('#d9573b', .3, Coat_Weight=.5), 48); light('AREA', (3, -3, 3.2), (0, 0, .8), 42, '#9fc4ff', 2)
    stage(ex, '#2e6d6a', lights=False, env=.05, loc=(0, -4.4, 1.5), target=(0, 0, .92), lens=50)
