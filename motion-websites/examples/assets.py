"""Renders the pictures that the motion website examples share, into design/examples/photos/site-*.
Usage: .venv/bin/python motion-websites/examples/assets.py [bottle burger cans cafe island] [--test]"""
import math, os, sys
R = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')); sys.path[:0] = [f'{R}/tools/game', f'{R}/game-dev/examples', f'{R}/3d/examples']
import bpy, numpy as np, b3d
from PIL import Image
from b3d import *
from props import text, tube, camera
from scenes import pine
pi = math.pi; OUT = f'{R}/design/examples/photos'; TMP = f'{R}/.cache/site'; os.makedirs(TMP, exist_ok=True)
want = [a for a in sys.argv[1:] if a[0] != '-'] or ['bottle', 'burger', 'cans', 'cafe', 'island']; test = '--test' in sys.argv
def shoot(name, w, h, spp=32, clear=True, look_='AgX - Punchy', e=0.):
    if keep and os.path.exists(f'{TMP}/{name}.png'): return Image.open(f'{TMP}/{name}.png')
    s = b3d.C.scene; s.render.engine = 'CYCLES'; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.max_bounces = 8; s.render.film_transparent = clear; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100
    s.view_settings.view_transform = 'AgX'; s.view_settings.look = look_; s.view_settings.exposure = e; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA' if clear else 'RGB'; s.render.filepath = f'{TMP}/{name}.png'; bpy.ops.render.render(write_still=True); return Image.open(f'{TMP}/{name}.png')
def sheet(name, ims, cols, q=86):
    w, h = ims[0].size; S = Image.new(ims[0].mode, (w*cols, h*math.ceil(len(ims)/cols)))
    for i, im in enumerate(ims): S.paste(im, (i % cols*w, i//cols*h))
    S.save(f'{OUT}/site-{name}.webp', quality=q, method=6); print(name, S.size, os.path.getsize(f'{OUT}/site-{name}.webp')//1024, 'KB', flush=True)
def group(f):
    e = b3d.D.objects.new('r', None); b3d.C.scene.collection.objects.link(e); old = set(b3d.D.objects); f()
    for o in b3d.D.objects:
        if o not in old and o is not e and o.parent is None: o.parent = e
    return e
def product_light(k=1.):
    light('AREA', (-3, -4, 4), (0, 0, .8), 380*k, '#fff3e2', 2.2); light('AREA', (3.6, -1.5, 2.2), (0, 0, .8), 200*k, '#dbe8ff', .7, 3.); light('AREA', (0, 3.5, 3.4), (0, 0, .8), 320*k, '#ffffff', 2.5)
frames = lambda n, t=(0,): t if test else range(n)
keep = '--keep' in sys.argv  # reuse frames that are already in the cache folder

if 'bottle' in want:
    reset('#dfe3ee', .55)
    def b():
        g = glass('#ff9db0', 0., 1.45); box((0, 0, .62), (.98, .50, 1.16), g, bevel=.09, seg=6); box((0, 0, .60), (.84, .36, .94), glass('#d81844', 0., 1.34), bevel=.05, seg=4); gold = metal('#e7b45c', .16)
        cyl((0, 0, 1.25), .17, .12, gold, 64); box((0, 0, 1.56), (.52, .40, .48), mat('#2a0d16', .12, Coat_Weight=1.), bevel=.05, seg=6)
        box((0, -.262, .62), (.56, .012, .44), mat('#fff6ee', .5), bevel=.004); text('Noor', (0, -.272, .60), .20, mat('#8c1234', .4), font='InstrumentSerif-400' if os.path.exists(f'{__import__("kit").FONTS}/InstrumentSerif-400.ttf') else 'Bricolage-800', ext=.004); text('EAU DE PARFUM', (0, -.272, .48), .042, mat('#8c1234', .4), ext=.003)
    e = group(b); product_light(); camera((0, -5.2, 1.5), (0, 0, .90), 72); ims = []
    for i in frames(24, (0, 3)): e.rotation_euler = (0, 0, 2*pi*i/24); ims.append(shoot(f'bottle{i}', 240, 320, 48))
    sheet('bottle', ims, len(ims))

if 'burger' in want:
    r = random.Random(3)
    def bun_top():
        lathe((0, 0, 0), [(1e-3, 0), (.95, 0), (1.02, .08), (1.0, .2), (.86, .42), (.55, .60), (.25, .67), (1e-3, .69)], mat(rough=.38, nodes=lambda g: dict(base=g.ramp(nz(g, 2.5, 5), (.3, '#a8571c'), (.7, '#d98a3a'))), Coat_Weight=.35), 96, sub=1)
        s = mat('#fbe7bd', .5)
        for _ in range(70):
            a, q = r.random()*2*pi, r.random()**.6*.78; z = .69-.36*q**2.2; ball((q*math.cos(a), q*math.sin(a), z), .034, s, 12, (1, .62, .5), rot=(0, 0, r.random()*3))
    def wavy(R0, amp, n, m, t=.02, z=0.):
        k = 200; rings = [(0., 0.), (.5, .2), (.8, .6), (1., 1.)]; v = []; f = []
        for side in (0, t):
            for q, a in rings: v += [(max(q, .001)*(R0+.05*math.sin(5*th))*math.cos(th), max(q, .001)*(R0+.05*math.sin(5*th))*math.sin(th), z+side+a*amp*math.sin(n*th+1.3*math.sin(3*th))) for th in np.linspace(0, 2*pi, k, endpoint=False)]
        for s in range(2):
            for j in range(3):
                for i in range(k): a, b_ = (s*4+j)*k+i, (s*4+j)*k+(i+1) % k; f.append((a, b_, b_+k, a+k))
        for i in range(k): f.append((3*k+i, 3*k+(i+1) % k, 7*k+(i+1) % k, 7*k+i))
        return mesh(v, f, m, smooth=True)
    L = dict(top=bun_top, lettuce=lambda: wavy(1.08, .075, 17, mat('#4f9b2f', .45, Subsurface_Weight=.2, Coat_Weight=.3), .02, .05),
        tomato=lambda: [cyl((x, y, .05+.035*j), .50, .09, mat('#c9241a', .18, Coat_Weight=.8), 64, bevel=.03) for j, (x, y) in enumerate(((0, .46), (-.46, -.0), (.46, -.02), (0, -.44)))],
        cheese=lambda: (lambda o: [setattr(o, 'location', (0, 0, .07))])(heightfield(lambda X, Y: -.34*np.clip((np.maximum(np.hypot(X, Y)-.90, 0))*1.5, 0, 1)**1.2, -.88, .88, -.88, .88, 60, mat('#ffab1f', .3, Subsurface_Weight=.25, Coat_Weight=.3))),
        patty=lambda: lathe((0, 0, 0), [(1e-3, 0), (.9, 0), (1.0, .07), (1.01, .18), (.93, .28), (1e-3, .29)], mat(rough=.55, bs=.9, nodes=lambda g: dict(base=g.ramp(nz(g, 7, 8), (.3, '#2b130a'), (.75, '#6b3518')), bump=nz(g, 9, 8)), Coat_Weight=.4), 96),
        bottom=lambda: lathe((0, 0, 0), [(1e-3, 0), (.9, 0), (1., .08), (1.0, .2), (.95, .26), (1e-3, .27)], mat(rough=.45, nodes=lambda g: dict(base=g.ramp(nz(g, 2.5, 5), (.3, '#b96d2a'), (.7, '#e0a055')))), 96, sub=1))
    ims = []
    for k, f in L.items():
        if test and k not in ('top', 'cheese', 'lettuce'): continue
        reset('#e8ddd0', .4); product_light(1.); f(); camera((0, -6.4, 2.3), (0, 0, .2), 78); ims.append(shoot(f'burger-{k}', 420, 220, 48))
    sheet('burger', ims, 1)

if 'cans' in want:
    def can(c, c2, name):
        al = metal('#d5d8dc', .2); lathe((0, 0, 0), [(1e-3, .03), (.30, 0), (.36, .05), (.40, .12)], al, 96); lathe((0, 0, 0), [(.40, .12), (.40, 1.36)], mat(c, .28, .35, Coat_Weight=1., Coat_Roughness=.05), 128); lathe((0, 0, 0), [(.40, 1.36), (.33, 1.50), (.34, 1.53), (.31, 1.50), (1e-3, 1.49)], al, 96); torus((0, -.08, 1.515), .07, .014, al)
        t = text(name, (0, -.43, .44), .40, mat(c2, .35), rot=(pi/2, -pi/2, 0), ext=.002, font='Bricolage-800', align='LEFT')
    def slice_(rind, flesh, pith='#fff3d6'):
        def f(g):
            x = g('ShaderNodeSeparateXYZ', {0: b3d._obj(g, 1.)}); rr = g.math('SQRT', g.math('ADD', g.math('MULTIPLY', x.outputs[0], x.outputs[0]), g.math('MULTIPLY', x.outputs[2], x.outputs[2]))); an = g.math('ARCTAN2', x.outputs[0], x.outputs[2]); w = g.math('ABSOLUTE', g.math('SINE', g.math('MULTIPLY', an, 5.)))
            seg = g.math('MULTIPLY', g.math('GREATER_THAN', g.math('MULTIPLY', w, rr), .035), g.math('LESS_THAN', rr, .40)); return dict(base=g.mix(g.math('GREATER_THAN', rr, .455), g.mix(seg, pith, flesh), rind), bump=nz(g, 24, 4))
        o = cyl((0, 0, 0), .5, .14, mat(rough=.2, nodes=f, bs=.25, Subsurface_Weight=.15, Coat_Weight=.6), 96, bevel=.02); me = o.data
        for v in me.vertices: x, y, z = v.co; v.co = (x, z, y)
        me.flip_normals(); o.rotation_euler = (.25, .2, .5)
    def cherry():
        m = mat('#a3061f', .1, Coat_Weight=1.); ball((-.2, 0, -.15), .26, m, 64); ball((.26, .05, -.2), .24, m, 64); s = mat('#5f7d2a', .6); tube([(-.2, 0, .06), (-.1, 0, .35), (.1, 0, .5)], .014, s); tube([(.26, .05, 0), (.22, 0, .3), (.1, 0, .5)], .014, s)
    F = [('#ff7a1a', '#fff2d8', 'sol'), ('#b9d92b', '#1f4a1c', 'lima'), ('#ffd028', '#7a3b00', 'zest'), ('#c4123a', '#ffe3e6', 'kirsch')]; ims = []
    for c, d, n in F[:1] if test else F: reset('#e6e9f0', .4); can(c, d, n); product_light(.9); camera((0, -5.2, 1.7), (0, 0, .76), 76); ims.append(shoot(f'can-{n}', 200, 340, 64))
    sheet('cans', ims, len(ims)); ims = []
    for f in [lambda: slice_('#f57c0c', '#ff9a26'), lambda: slice_('#5d9a22', '#b4d94c'), lambda: slice_('#ffc91f', '#ffe164'), cherry][3 if test else 0:]: reset('#e6e9f0', .4); f(); product_light(.85); camera((0, -5, .9), (0, 0, 0), 120); ims.append(shoot(f'fruit{len(ims)}', 200, 200, 48))
    sheet('fruit', ims, len(ims))

if 'cafe' in want:
    reset('#4a68a8', 4.)
    br = brick('#7a4031', '#9c5b43', axes='xz'); wd = wood('#4a2c17', '#8a5730', axis=1); dk = mat('#16362f', .35, Coat_Weight=.5); cream = mat('#e9d9bd', .8); gold = metal('#e0ab55', .2)
    for x in (-4.55, 4.55): box((x, 0, 2.4), (3.1, .3, 4.8), br)
    box((0, 0, 3.75), (6.0, .3, 2.1), br)
    for s in (-1, 1):
        box((s*1.85, 0, .35), (2.3, .34, .7), dk); [box((s*1.85+q, 0, 1.68), (.09, .2, 2.0), dk) for q in (-1.1, 0, 1.1)]; box((s*1.85, 0, 2.66), (2.3, .3, .12), dk); box((s*1.85, 0, 1.7), (2.2, .02, 1.9), glass('#ffffff', 0., 1.05)); box((s*.70, 0, 1.35), (.12, .34, 2.7), dk)
    box((0, -.1, 3.0), (6.1, .36, .62), dk, bevel=.03); text('CAFE LUMEN', (0, -.34, 2.82), .46, mat('#ffd28a', .3, emit='#ffc36b', es=3.), ext=.03, font='Bricolage-800')
    box((0, -6, -.05), (16, 12, .1), stone('#2a2d33', '#4c5058', 2., rough=.35)); box((0, 4, -.04), (7.4, 8, .1), wd)
    box((-3.7, 4, 1.7), (.1, 8, 3.5), mat('#2f5a4f', .8)); box((3.7, 4, 1.7), (.1, 8, 3.5), mat('#2f5a4f', .8)); box((0, 8, 1.7), (7.4, .1, 3.5), cream); box((0, 4, 3.45), (7.4, 8, .1), mat('#d9c7a6', .9))
    box((0, 6.3, .55), (4.6, .7, 1.1), dk, bevel=.02); box((0, 6.3, 1.13), (4.8, .85, .07), wood('#6b4020', '#b07a45'), bevel=.02); r = random.Random(2)
    for z in (1.75, 2.35):
        box((0, 7.8, z), (5, .3, .05), wd)
        for i in range(20): x = -2.35+i*.247; cc = r.choice(('#d8693a', '#e9c15b', '#3f7f73', '#f0e6d2', '#9c3a2a')); lathe((x, 7.76, z+.03), [(1e-3, 0), (.075, 0), (.08, .2+.08*r.random()), (.03, .3), (.03, .36), (1e-3, .36)], mat(cc, .3), 20)
    box((-1.2, 6.25, 1.42), (.9, .5, .5), metal('#c9ccd0', .2), bevel=.05); ball((1.1, 6.2, 1.28), .13, mat('#f4ece0', .3)); cyl((1.1, 6.2, 1.18), .24, .03, mat('#f4ece0', .3))
    for x, y in ((-2.4, 2.2), (2.4, 2.2), (-2.5, 4.3), (2.5, 4.3)):
        cyl((x, y, .74), .46, .05, wood('#6b4020', '#b07a45'), 48); cyl((x, y, .37), .04, .72, gold, 16); cyl((x, y, .02), .26, .03, gold, 32); cyl((x+.1, y-.1, .82), .06, .09, mat('#f4ece0', .3), 24)
        for a in (-.75, .75): cyl((x+a*.9, y+.25, .46), .2, .05, mat('#b5482e', .8), 32); cyl((x+a*.9, y+.25, .22), .03, .44, gold, 12)
    for x, y in ((-2.4, 2.2), (2.4, 2.2), (-2.5, 4.3), (2.5, 4.3), (-1.2, 6.1), (0, 6.1), (1.2, 6.1)): cyl((x, y, 2.9), .008, 1.1, mat('#111111'), 8); ball((x, y, 2.28), .13, glow('#ffc678', 9.), 32); light('POINT', (x, y, 2.05), None, 26, '#ffb866', .13)
    light('AREA', (0, 4, 3.3), (0, 4, 0), 90, '#ffd9a0', 4.)
    light('AREA', (0, -9, 7), (0, 0, 1.6), 900, '#9db8ff', 6.)
    for x in (-5.0, 5.0): cyl((x, -2.5, 1.6), .05, 3.2, dk, 16); ball((x, -2.5, 3.3), .2, glow('#ffd9a0', 7.), 24); light('POINT', (x, -2.5, 3.0), None, 60, '#ffcf96', .2)
    for s in (-1, 1): lathe((s*1.05, -.75, 0), [(1e-3, 0), (.2, 0), (.28, .5), (1e-3, .5)], mat('#b5683f', .8), 32); [ball((s*1.05+.2*math.cos(a), -.75+.2*math.sin(a), .72+.1*(a % 1)), .2, mat('#2f6b38', .8), 16) for a in range(6)]
    doors = [group(lambda s=s: [box((-s*.32, 0, 1.2), (.06, .06, 2.4), dk), box((-s*.60, 0, 1.2), (.07, .06, 2.4), dk), box((-s*.04, 0, 1.2), (.07, .06, 2.4), dk), box((-s*.32, 0, .25), (.6, .06, .5), dk), box((-s*.32, 0, 2.36), (.6, .06, .09), dk), box((-s*.32, 0, 1.4), (.56, .02, 1.9), glass('#ffffff', 0., 1.05)), ball((-s*.55, -.08, 1.1), .04, gold)]) for s in (-1, 1)]
    doors[0].location = (-.64, 0, 0); doors[1].location = (.64, 0, 0); c = camera((0, -8.5, 1.75), (0, 0, 1.7), 30); ims = []
    for i in frames(40, (0, 20, 39)):
        u = i/39; y = -8.2+11.4*u; c.location = (0, y, 1.72-.1*u); b3d.look(c, (0, y+6, 1.72-.2*u)); a = min(1, max(0, (u-.38)/.24)); a = a*a*(3-2*a)*1.45; doors[0].rotation_euler = (0, 0, a); doors[1].rotation_euler = (0, 0, -a); ims.append(shoot(f'cafe{i}', 476, 300, 22, False, e=.35))
    sheet('cafe', ims, 1 if test else 8, 84)

if 'island' in want:
    reset('#ffffff', 1.); sky(9, -60, .13, haze=1.6)
    box((0, 0, -.12), (400, 400, .1), mat('#0d4a5c', .12, nodes=lambda g: dict(bump=nz(g, 1.4, 8)), bs=.35), bevel=0)
    rs = np.random.default_rng(5); ph = rs.random(12)*6
    def hill(X, Y):
        q = np.hypot(X, Y*1.25); n = sum(np.sin(X*f+ph[i])*np.cos(Y*f*1.1+ph[i+4])/f for i, f in enumerate((1.3, 2.7, 5.1, 9.))); return 1.15*np.clip(1-(q/3.6)**2, -1, 1)+.28*n*np.clip(1.3-q/4, 0, 1)-.1
    hi = lambda x, y: float(hill(np.array(x), np.array(y)))
    heightfield(hill, -5, 5, -5, 5, 260, mat(rough=.9, bs=.6, nodes=lambda g: dict(base=g.ramp(g.math('ADD', g('ShaderNodeSeparateXYZ', {0: b3d._obj(g)}).outputs[2], g.math('MULTIPLY', nz(g, 3, 6), .5)), (.38, '#6f675c'), (.62, '#5f7a34')), bump=nz(g, 5, 8))))
    z = hi(0, 0)-.05; w = mat('#f6f1e6', .6); rd = mat('#c8322b', .5); P = lambda q: .50-.20*q
    for i in range(6): lathe((0, 0, z), [(P(i/6), 3.4*i/6), (P((i+1)/6), 3.4*(i+1)/6)], rd if i % 2 else w, 64, smooth=True)
    cyl((0, 0, z+3.44), .44, .09, mat('#2b2f36', .5), 48); cyl((0, 0, z+3.72), .22, .5, glow('#ffdf9a', 7.), 32); lathe((0, 0, z+3.95), [(.34, 0), (.2, .2), (1e-3, .34)], rd, 48); light('POINT', (0, 0, z+3.7), None, 130, '#ffd48a', .2)
    hx, hy = 1.5, .2; hz = hi(hx, hy); box((hx, hy, hz+.32), (1.1, .8, .8), w); mesh([(hx-.65, hy-.5, hz+.7), (hx+.65, hy-.5, hz+.7), (hx+.65, hy+.5, hz+.7), (hx-.65, hy+.5, hz+.7), (hx-.65, hy, hz+1.25), (hx+.65, hy, hz+1.25)], [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5)], rd); [box((hx+q, hy-.41, hz+.38), (.2, .02, .26), glow('#ffc46b', 4.)) for q in (-.28, .28)]
    for i in range(26): a, q = rs.random()*2*pi, 1.3+rs.random()*1.2; x, y = q*math.cos(a), q*math.sin(a)*.8; (abs(x-hx) > .9 or abs(y-hy) > .8) and pine((x, y, hi(x, y)-.05), .55+.5*rs.random(), int(rs.integers(3)))
    K = np.array([(-9, -13, 1.1), (3.5, -9, 1.6), (8.0, 0.5, 3.4), (1.5, 7.5, 5.2), (-7.5, 3, 4.0), (-9.5, -6, 2.2)]); cr = lambda p, u: .5*(2*p[1]+(p[2]-p[0])*u+(2*p[0]-5*p[1]+4*p[2]-p[3])*u*u+(3*p[1]-p[0]-3*p[2]+p[3])*u**3)
    def path(u, smooth):
        u = u*5; i = min(4, int(u)); f = u-i; g = lambda j: K[max(0, min(5, j))]
        return cr([g(i-1), g(i), g(i+1), g(i+2)], f) if smooth else g(i)+(g(i+1)-g(i))*f
    c = camera((0, -9, 2), (0, 0, 2), 32); n = 36
    for name, sm, lk in (('flight', 1, 1), ('flight-corners', 0, 1), ('flight-ahead', 1, 0)):
        ims = []
        for i in frames(n, (0, 12, 24)):
            u = i/(n-1); p = path(u, sm); q = path(min(1, u+.02), sm); q = q if u < .98 else 2*p-path(u-.02, sm); c.location = p; b3d.look(c, (0, 0, 2.2) if lk else tuple(p+(q-p)/np.linalg.norm(q-p)*5+(0, 0, -.1))); ims.append(shoot(f'{name}{i}', 476, 300, 20, False, e=-.1))
        sheet(name, ims, 1 if test else 6, 84)
