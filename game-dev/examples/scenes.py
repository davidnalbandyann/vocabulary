"""Shared 3D scenes. Every example that needs a place to look at uses one of these."""
import math, random
import numpy as np
import b3d
from b3d import *
from kit import noise

def barrel(loc, s=1., rot=(0, 0, 0)):
    z = np.linspace(-.42, .42, 14); r = .30 + .07*np.cos(z/.42*math.pi/2); w = wood('#4a2d18', '#8a5a34', axis=2)
    objs = [lathe(loc, [(1e-3, -.40), (.27, -.40)] + [(a, b) for a, b in zip(r, z)] + [(.27, .40), (1e-3, .40)], w, 40)]
    for q in (-.27, .27, -.38, .38): objs.append(lathe(loc, [(np.interp(q-.025, z, r)+.006, q-.025), (np.interp(q-.025, z, r)+.014, q-.02), (np.interp(q+.025, z, r)+.014, q+.02), (np.interp(q+.025, z, r)+.006, q+.025)], metal('#3a3633', .5), 40))
    for o in objs: o.rotation_euler = rot; o.scale = (s, s, s)
    return objs
def mug(loc, m=None):
    p = [(1e-3, 0), (.055, 0), (.06, .01), (.052, .13), (.046, .13), (.05, .02), (1e-3, .018)]; m = m or metal('#c9b48a', .3); lathe(loc, p, m); torus((loc[0]+.075, loc[1], loc[2]+.07), .035, .008, m, rot=(math.pi/2, 0, 0))
def candle(loc, h=.14, lit=True, power=6):
    lathe(loc, [(1e-3, 0), (.07, 0), (.075, .012), (.03, .018), (1e-3, .02)], metal('#b08a4a', .35)); lathe(loc, [(.022, .015), (.022, h), (.018, h+.004), (1e-3, h-.004)], mat('#efe2c4', .5, Subsurface_Weight=.4))
    if lit:
        f = lathe((loc[0], loc[1], loc[2]+h+.012), [(1e-4, 0), (.007, .012), (.0085, .022), (.005, .042), (1e-4, .058)], glow('#ffb04a', 60)); f.visible_shadow = False
        light('POINT', (loc[0], loc[1], loc[2]+h+.045), power=power, color='#ff9b45', size=.02)
def tavern(sun=True, lamps=True, banner='#b3151f', sun_power=60., fill=2.5, extra=None, slab=True, cam_kw={}):
    reset('#8fb4e0', fill)
    if slab: box((0, 0, -.12), (6.8, 6.8, .1), mat('#1a120b'), bevel=0)
    fl = wood('#3d2614', '#7a4c2a', axis=1, rough=.5)
    for i in range(26): box((-3.25+i*.26, 0, -.03+.004*math.sin(i*5)), (.25, 6.4, .06), fl, bevel=.006)
    pl = stone('#b8a88c', '#d8c9ab', 1.2, .9, .25); br = brick('#6b4a38', '#94694c', s=1.6, axes='xz'); tb = wood('#2c1a0e', '#59371e', axis=2); tbx = wood('#2c1a0e', '#59371e', axis=0)
    box((0, 3.1, 1.5), (6.6, .2, 3), pl, bevel=0); box((3.3, 0, 1.5), (.2, 6.4, 3), pl, bevel=0); box((0, 0, 3.05), (6.8, 6.6, .1), tbx, bevel=0); box((0, -3.3, 1.5), (6.8, .2, 3), pl, bevel=0)
    for a, b, c, d in ((-3.0, -.35, 0, 3), (1.35, 3.2, 0, 3), (-.35, 1.35, 0, .95), (-.35, 1.35, 2.25, 3)): box((-3.3, (a+b)/2, (c+d)/2), (.2, b-a, d-c), pl, bevel=0)
    for y in (-.35, .5, 1.35): box((-3.27, y, 1.6), (.12, .07, 1.35), tb)
    box((-3.27, .5, 1.6), (.1, 1.7, .06), tb); box((-3.2, .5, .93), (.35, 1.85, .07), tb)
    for x in (-3.15, -1.0, 1.15, 3.12): box((x, 2.97, 1.5), (.18, .12, 3), tb)
    for y in (-1.5, .6, 2.6): box((0, y, 2.88), (6.6, .2, .24), tbx, bevel=.02)
    box((0, 2.98, .45), (6.4, .06, .9), wood('#3a2413', '#6e4527', axis=2), bevel=0); box((0, 2.95, .92), (6.4, .1, .07), tbx)
    # hanging banner, near the right wall
    f = lambda X, Y: .06*np.sin(X*9)+.02*np.sin(X*23+Y); o = heightfield(f, -.62, .62, -1.05, .95, 60, cloth(banner)); o.rotation_euler = (math.pi/2, 0, 0); o.location = (2.1, 2.82, 1.75); box((2.1, 2.82, 2.72), (1.5, .05, .05), tbx)
    ball((2.1, 2.72, 1.95), .2, metal('#d9a93a', .35), sc=(1, .15, 1))
    # table and bench
    for i in range(4): box((.1, .55+i*.23, .78), (2.3, .22, .06), wood('#5a3618', '#a0683a', axis=0, rough=.35), bevel=.012)
    for x in (-.85, 1.05):
        for y in (.62, 1.18): box((x, y, .38), (.1, .1, .76), tb)
    box((.1, -.02, .44), (2.0, .3, .06), wood('#4a2c15', '#8a5a34')); [box((x, -.02, .21), (.08, .24, .42), tb) for x in (-.7, .9)]
    mug((-.25, .75, .81)); mug((.42, .68, .81)); 
    lathe((.1, 1.05, .81), [(1e-3, 0), (.09, 0), (.13, .02), (.17, .07), (.16, .072), (.11, .025), (1e-3, .02)], stone('#3f5f6b', '#6f98a5', 3, .35, .1)); [ball((.1+.07*math.cos(a), 1.05+.07*math.sin(a), .885), .048, mat(c, .35, Subsurface_Weight=.1)) for a, c in ((0, '#c23b22'), (2.1, '#c98a1b'), (4.2, '#7d9a2c'))]
    candle((.78, 1.0, .81), lit=lamps); lathe((-.62, 1.05, .81), [(1e-3, 0), (.05, 0), (.055, .02), (.055, .16), (.045, .2), (.018, .24), (.018, .31), (.022, .315), (.012, .32), (1e-3, .32)], glass('#2f6b3a', .02))
    for l, r in (((-2.55, 2.45, .42), 0), ((-1.75, 2.5, .42), 1), ((-2.2, 2.4, 1.24), 2)): barrel(l, rot=(0, 0, r))
    barrel((2.75, .55, .38), .9, (math.pi/2, 0, .4))
    box((2.45, 1.9, .25), (.9, .55, .5), wood('#4a2c15', '#7d4f2a'), rot=(0, 0, -.12), bevel=.02); [box((2.45+x, 1.9, .26), (.06, .58, .53), metal('#7a6a4a', .45), rot=(0, 0, -.12)) for x in (-.33, .33)]; box((2.42, 1.6, .33), (.12, .05, .16), metal('#d0a040', .3), rot=(0, 0, -.12))
    # shelf with bottles
    box((-.05, 2.86, 1.62), (1.7, .26, .05), tbx); rnd = random.Random(4)
    for i in range(9): c = rnd.choice(['#2f6b3a', '#7a3b14', '#3a5a7a', '#8a7a2a']); x = -.75+i*.175; s = rnd.uniform(.8, 1.15); lathe((x, 2.86, 1.645), [(1e-3, 0), (.045*s, 0), (.05*s, .02), (.05*s, .15*s), (.016, .21*s), (.016, .27*s), (1e-3, .27*s)], glass(c, .05), 24)
    # lantern
    if lamps:
        for x in (-1.5,): lathe((x, .75, 2.1), [(.0851, 0), (.0851, .2)], glow('#ffa850', 9)); lathe((x, .75, 2.08), [(1e-3, 0), (.11, 0), (.11, .02), (1e-3, .025)], metal('#2f2b28', .5)); lathe((x, .75, 2.3), [(.12, 0), (.03, .1), (1e-3, .1)], metal('#2f2b28', .5)); cyl((x, .75, 2.65), .008, .5, metal('#2f2b28')); light('POINT', (x, .75, 2.2), power=45, color='#ffa04a', size=.09)
    if sun: light('SUN', (-6, .5, 5), (-.2, .9, .3), power=sun_power, color='#ffe2b8', size=.6)
    if extra: extra()
    cam(**{**dict(loc=(-.15, -2.85, 1.55), target=(.1, 1.4, 1.12), lens=24), **cam_kw})

def neon(txt, loc, color, s=.5, power=18, rot=(math.pi/2, 0, 0)):
    cu = D.curves.new('t', 'FONT'); cu.body = txt; cu.size = s; cu.extrude = .015; cu.bevel_depth = .012; cu.align_x = 'CENTER'; o = D.objects.new('t', cu); o.location = loc; o.rotation_euler = rot; C = b3d.C; C.scene.collection.objects.link(o); cu.materials.append(glow(color, power)); return o
def alley(wet=True, rain=False, neons=True, extra=None, cam_kw={}, puddle=.5, rough=None, world='#101a33', ws=.25):
    from b3d import D
    reset(world, ws)
    def fl(g):
        c = _obj(g, 1.); p = g.ramp(nz(g, .55, 3, .5, c), (puddle-.04, 1.), (puddle+.06, 0.)); t = g('ShaderNodeTexBrick', {'Vector': c, 'Color1': col('#2b2b2e'), 'Color2': col('#3a393b'), 'Mortar': col('#141416'), 'Scale': 1., 'Mortar Size': .012, 'Mortar Smooth': .4, 'Brick Width': .32, 'Row Height': .16}); n = nz(g, 14, 6, .6, c)
        dry = rough if rough is not None else (.32 if wet else .8); r = g.math('SUBTRACT', dry, g.math('MULTIPLY', p, dry-.02)) if wet else dry
        h = g.math('MULTIPLY', g.math('SUBTRACT', g.math('MULTIPLY', n, .5), t.outputs[1]), g.math('SUBTRACT', 1., p) if wet else 1.); return dict(base=t.outputs[0], rough=r, bump=h)
    box((0, 6, -.05), (8, 24, .1), mat(nodes=fl, bs=.5), bevel=0)
    bl = brick('#5a3a34', '#7a4c40', s=1.5, axes='yz'); br = brick('#3c4150', '#525868', s=1.5, axes='yz'); dk = metal('#2a2c30', .5); con = stone('#5d5f63', '#7d7f82', 1, .8, .2)
    for y0 in (0, 5, 10, 15): h = 6+(y0*7 % 5); box((-2.4-(y0 % 2)*.25, y0+1, h/2), (1.4, 4.96, h), bl if y0 % 2 else con, bevel=.02); box((2.5+(y0 % 2)*.2, y0+1, h/2+.6), (1.4, 4.96, h+1), br if y0 % 2 else bl, bevel=.02)
    box((0, 19, 5), (9, 1, 12), con)
    for x, y, c, s in ((-1.68, 1.2, '#ffd9a0', 5), (-1.68, 3.0, '#ffd9a0', 5), (1.78, 2.4, '#9fd4ff', 4), (1.78, 7.2, '#ffd9a0', 6), (-1.68, 8.5, '#ffb8d0', 4)):
        X = x; box((X, y, 1.35), (.08, 1.15, 1.35), dk); w = box((X+(.05 if x < 0 else -.05), y, 1.35), (.02, 1.0, 1.2), glow(c, s if neons else 0), bevel=0); [box((X+(.07 if x < 0 else -.07), y+q, 1.35), (.03, .03, 1.2), dk) for q in (-.17, .17)]
    if neons:
        neon('RAMEN', (-1.0, 4.6, 2.85), '#ff2a55', .5, 22, (math.pi/2, 0, .25)); neon('HOTEL', (.95, 7.2, 3.1), '#23c8ff', .6, 22, (math.pi/2, 0, -.25)); neon('24H', (1.3, 3.4, 2.75), '#ffb52a', .42, 18, (math.pi/2, 0, -.4)); neon('BAR', (.1, 13, 7.6), '#a04bff', 1.1, 24, (math.pi/2, 0, .2))
        for l, c, p in (((-1.1, 4.1, 2.9), '#ff2a55', 60), ((1.15, 6.0, 3.6), '#23c8ff', 70), ((1.3, 3.2, 2.7), '#ffb52a', 30), ((-1.0, 8, 3.8), '#a04bff', 80)): light('AREA', l, (0, l[1]-1.5, .4), p, c, .8, .35).visible_glossy = False
    # clutter
    for l, s in (((-1.35, 2.2, .32), (.55, .8, .64)), ((-1.42, 2.1, .82), (.4, .5, .36)), ((1.5, 5.2, .5), (.6, 1.1, 1.0))): box(l, s, wood('#4a3420', '#7a5a38') if s[0] < .6 else metal('#2f5a4a', .45), bevel=.02)
    [cyl((1.45, 1.55+i*.5, .28), .2, .56, metal('#52606a', .4)) for i in range(2)]; [box((-1.62, y, 3.6), (.5, .7, .5), metal('#8a8d90', .5), bevel=.03) for y in (2.4, 6.4)]; [cyl((-1.62, y, 3), .05, 7, dk) for y in (.4, 5.4)]; [cyl((1.72, y, 3), .06, 7, dk) for y in (4.4, 8.6)]
    for i, y in enumerate((2.6, 5.5, 8.4)): # cables and paper lanterns
        for k in range(9): t = k/8; x = -1.7+3.4*t; z = 4.4-.5*math.sin(math.pi*t); (ball((x, y, z-.16), .11, glow('#ff7a3a', 7 if neons else 0), 20, (1, 1, 1.15)) if k % 2 and i < 2 else None)
    if extra: extra()
    cam(**{**dict(loc=(0, -2.6, 1.25), target=(0, 5, 1.55), lens=26), **cam_kw})
def _obj(g, s): return b3d._obj(g, s)

def person(loc, h=1.75, m=None, rot=0., hood=True, cape='#7a1f28', coat='#2f3a4a'):
    """A cloaked traveler, about h meters tall. Reads clearly as a figure at any distance."""
    s = h/1.75; X, Y, Z = loc; k = m or cloth(cape, 30); c2 = m or cloth(coat, 30); boot = m or mat('#2a1d14', .5); P = lambda a, b, c: (X+s*(a*math.cos(rot)-b*math.sin(rot)), Y+s*(a*math.sin(rot)+b*math.cos(rot)), Z+s*c); r = []
    n = 40; prof = [(.30, .30), (.27, .5), (.235, .8), (.215, 1.1), (.215, 1.28), (.17, 1.42), (.07, 1.5)]
    v = [(R*(1+.09*math.sin(a*7)*(1-j/6))*math.cos(a)*s, R*.72*(1+.09*math.sin(a*7)*(1-j/6))*math.sin(a)*s, z*s) for j, (R, z) in enumerate(prof) for a in [2*math.pi*i/n for i in range(n)]]
    f = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)]; o = mesh(v, f, k, loc, smooth=True, sub=1); o.rotation_euler = (0, 0, rot); r.append(o)
    for q in (-.1, .1): r += [lathe(P(q, 0, 0), [(1e-3, .02*s), (.07*s, .02*s), (.07*s, .1*s), (.06*s, .34*s), (.075*s, .6*s)], c2, 20), ball(P(q, -.05, .05), .075*s, boot, 20, (.9, 1.6, .7))]
    r += [ball(P(0, -.02, 1.6), .105*s, m or mat('#c08a68', .5, Subsurface_Weight=.2), 28, (.92, 1, 1.15))]
    if hood: r += [ball(P(0, .025, 1.615), .135*s, k, 28, (.95, .95, 1.15))]
    r += [box(P(0, .2, 1.12), (.34*s, .18*s, .42*s), m or wood('#4a3018', '#80552e'), rot=(0, 0, rot), bevel=.05*s), cyl(P(0, .2, 1.38), .075*s, .42*s, m or cloth('#b89a5a', 30), rot=(0, math.pi/2, rot))]; return r

def ruins(sun=(35, -50), power=5., skyc=None, fogd=0., traveler=True, extra=None, cam_kw={}, skys=.09, sunsize=.53, sunc='#ffe6c4', ground=True):
    """Sandstone temple hall with columns. sun = (elevation, azimuth) in degrees."""
    reset(); sky(max(sun[0], 4), sun[1]+180, skys, False); s1 = stone('#8d7452', '#c9ad80', .8, .9, .5); s2 = brick('#a88c62', '#c7aa7c', '#6d5a40', s=.55, bw=1.2, rh=.6, ms=.012, rough=.9, bs=.6, axes='xz'); s3 = brick('#a88c62', '#c7aa7c', '#6d5a40', s=.55, bw=1.2, rh=.6, ms=.012, rough=.9, bs=.6, axes='yz'); fl = brick('#9a815c', '#b89c70', '#5f4e38', s=.7, bw=.8, rh=.8, ms=.012, off=0., rough=.8, bs=.5)
    if ground: box((0, 8, -.1), (60, 60, .2), fl, bevel=0)
    col_p = [(1e-3, 0), (.62, 0), (.62, .22), (.55, .26), (.56, .38), (.47, .46), (.45, .6), (.40, 3.9), (.44, 4.0), (.58, 4.25), (.6, 4.45), (1e-3, 4.45)]
    for x in (-2.7, 2.7):
        for i, y in enumerate((0, 3, 6, 9, 12)):
            if (x > 0 and i == 2): lathe((x, y, 0), [(r, z*(.4 if z > 1 else 1)) for r, z in col_p[:8]] + [(1e-3, 1.7)], s1, 40); cyl((x-1.0, y-.7, .4), .42, 1.8, s1, rot=(math.pi/2, 0, 1.1)); continue
            lathe((x, y, 0), col_p, s1, 40); box((x, y, 4.58), (1.3, 1.3, .3), s1, bevel=.03)
        for y in (1.5, 4.5, 7.5, 10.5):
            if not (x > 0 and y in (4.5, 7.5)): box((x, y, 5.0), (1.1, 2.94, .6), s3, bevel=.04)
    for x in (-4.6, 4.6): box((x, 6, 1.1 if x > 0 else 2.6), (.6, 16, 2.2 if x > 0 else 5.2), s3, bevel=.03)
    box((-2.35, 14, 2.9), (3.1, .8, 5.8), s2, bevel=.03); box((2.35, 14, 2.9), (3.1, .8, 5.8), s2, bevel=.03); box((0, 14, 4.9), (1.8, .8, 1.8), s2, bevel=.03)
    rnd = random.Random(2)
    for i in range(46):
        q = rnd.uniform(.05, .28); x = rnd.choice([-1, 1])*rnd.uniform(1.5, 4); box((x, rnd.uniform(-1, 13), q*.4), (q*1.5, q, q), s1, rot=(rnd.random(), rnd.random(), rnd.random()*3), bevel=q*.12)
    for k in range(3): box((0, 11.4+k*.5, .09+k*.18), (4.4-k*.5, .9, .18), s1, bevel=.02)
    if traveler: person((-.5, 4.2, 0), 1.8, rot=math.pi+.2)
    e, a = [math.radians(q) for q in sun]; d = Vector((math.cos(e)*math.sin(a), -math.cos(e)*math.cos(a), math.sin(e)))
    if power: light('SUN', d*30, (0, 0, 0), power, sunc, sunsize)
    if fogd: fog((0, 6, 4), (30, 34, 9), fogd, aniso=.55)
    if extra: extra()
    cam(**{**dict(loc=(.9, -4.6, 1.5), target=(-.1, 6, 2.0), lens=26), **cam_kw})

def pine(loc=(0, 0, 0), h=5., seed=0, tint='#2f5a33'):
    """One joined pine tree mesh. Copy it for a forest."""
    r = random.Random(seed); v = []; f = []; nn = np.random.default_rng(seed)
    for i in range(260):
        t = (i/260)**.85; z = h*(.14+.86*t); R = h*.24*(1-t)**.85*r.uniform(.75, 1.1)+.03; a = i*2.399; c, s = math.cos(a), math.sin(a); w = R*.34+.02
        for k in range(3):
            b = len(v); u0, u1 = k/3, (k+1)/3; dz = lambda u: -R*.55*u*u+R*.10*u; jag = r.uniform(.8, 1.2)
            for u, ww in ((u0, w*(1-u0)*1.1*jag+.01), (u1, w*(1-u1)*.7+.004)): v += [(c*R*u-s*ww, s*R*u+c*ww, z+dz(u)-.25*ww), (c*R*u, s*R*u, z+dz(u)+.06*R), (c*R*u+s*ww, s*R*u-c*ww, z+dz(u)-.25*ww)]
            f += [(b, b+1, b+4, b+3), (b+1, b+2, b+5, b+4)]
    m = mat(nodes=lambda g: dict(base=g.ramp(nz(g, 7, 4), (.35, '#142b1a'), (.7, tint))), rough=.75)
    o = mesh(v, f, m, loc); cyl_ = lathe(loc, [(h*.028, -.3), (h*.02, h*.4), (.005, h*.95)], wood('#2a1b10', '#54391f', axis=2), 10); cyl_.parent = o; cyl_.location = (0, 0, 0); return o
def forest(pts, seeds=3, h=5.):
    base = [pine((0, 0, -500), h, s) for s in range(seeds)]; r = random.Random(3)
    for x, y, z in pts:
        b = r.choice(base); s = r.uniform(.6, 1.2); q = copy(b, (x, y, z-.05), (0, 0, r.random()*6.28), s)
        for ch in b.children: k = copy(ch, (0, 0, 0)); k.parent = q
def ridge(X, Y, seed=0, amp=1., sc=1.):
    """Ridged fractal mountains on arbitrary coordinates."""
    from scipy import ndimage as ndi
    r = np.random.default_rng(seed); o = 0; a = 1.; w = 1.
    for k in range(7):
        g = r.random((64, 64)); u = np.stack([(Y*sc*2**k*.11+17*k) % 64, (X*sc*2**k*.11+9*k) % 64]); n = 1-np.abs(2*ndi.map_coordinates(g, u, order=3, mode='grid-wrap')-1); n = np.clip(n, 0, 1)**2*w; o = o+a*n; w = np.clip(n*1.6, 0, 1); a *= .5
    return o*amp
def land(X, Y):
    """Height of the valley at a point."""
    n = ridge(X, Y, 5, 1, .22); v = np.abs(X+6*np.sin(Y*.035))/22; near = 1.6*noise_xy(X, Y, .12)+.5*noise_xy(X, Y, .5); return near+np.clip(v-.45, 0, 3)**1.4*9*(.5+n)*np.clip((Y+12)/40, .15, 1.6)-3.4*np.exp(-((X-4)**2/90+(Y-28)**2/420))-.5
def noise_xy(X, Y, f, seed=8):
    from scipy import ndimage as ndi
    g = np.random.default_rng(seed).random((64, 64)); return ndi.map_coordinates(g, np.stack([(Y*f+20) % 64, (X*f+20) % 64]), order=3, mode='grid-wrap')
def valley(elev=24., rot=-125., strength=.2, trees=True, cabin=True, water=True, sun=True, extra=None, cam_kw={}, snow=.0, grass=('#3d4f22', '#7a8038'), haze=1., fogd=0., mount=True):
    reset(); sky(elev, rot, strength, sun, haze)
    def gr(g):
        c = _obj(g, 1.); nrm = g('ShaderNodeNewGeometry').outputs[1]; up = g('ShaderNodeSeparateXYZ', {0: nrm}).outputs[2]; hz = g('ShaderNodeSeparateXYZ', {0: g('ShaderNodeNewGeometry').outputs[0]}).outputs[2]; n = nz(g, 1.2, 8, .65, c)
        gr_ = g.ramp(n, (.3, grass[0]), (.7, grass[1])); rk = g.ramp(nz(g, .8, 10, .7, c), (.3, '#4a4642'), (.7, '#8b847a')); b = g.mix(g.ramp(g.math('ADD', up, g.math('MULTIPLY', n, .12)), (.78, 1.), (.88, 0.)), gr_, rk); line = g.math('ADD', hz, g.math('MULTIPLY', n, 6.)); return dict(base=g.mix(g.math('MULTIPLY', g.ramp(g.math('DIVIDE', line, 40.), (.42, 0.), (.55, 1.)), g.ramp(up, (.55, 0.), (.75, 1.))), b, '#e8eef5'), bump=nz(g, 6, 8, .7, c))
    gm = mat(nodes=gr, rough=.92, bs=.5); heightfield(land, -70, 70, -14, 130, 420, gm)
    if mount: heightfield(lambda X, Y: ridge(X*.35, Y*.35, 11, 62, .42)*np.clip((Y-150)/90, 0, 1)-6, -260, 260, 130, 420, 420, gm)
    if water: box((3, 34, -.75), (90, 90, .02), mat('#0f2a30', .04, IOR=1.33, nodes=lambda g: dict(bump=nz(g, 1.6, 4))), bevel=0).data.materials[0]
    if trees:
        r = np.random.default_rng(6); p = np.stack([r.uniform(-60, 60, 2600), r.uniform(2, 118, 2600)], 1); z = land(p[:, 0], p[:, 1]); dens = noise_xy(p[:, 0], p[:, 1], .09, 3); k = (z > -.5) & (z < 17) & (dens > .47) & (np.abs(p[:, 0]-1) > 3+.06*p[:, 1]) & ~((np.abs(p[:, 0]+6) < 5.5) & (np.abs(p[:, 1]-17) < 6)); forest([(a, b, c) for (a, b), c in zip(p[k], z[k])][:900])
    if cabin: house((-7.5, 17, float(land(np.array([-7.5]), np.array([17.]))[0])-.05))
    if fogd: fog((0, 50, 3), (150, 130, 12), fogd)
    if extra: extra()
    cam(**{**dict(loc=(2.5, -9, 3.4), target=(-1, 30, 3.2), lens=30), **cam_kw})
def house(loc, rot=.35, s=1.):
    """Small log cabin, about 4 m wide."""
    X, Y, Z = loc; P = lambda a, b, c: (X+s*(a*math.cos(rot)-b*math.sin(rot)), Y+s*(a*math.sin(rot)+b*math.cos(rot)), Z+s*c); lg = wood('#4a2d18', '#8a5c36', axis=0); rf = brick('#5d2f24', '#7a4030', '#2a1712', s=2.2, bw=.4, rh=.22); w = 4.; d = 3.
    for i in range(9): z = .12+i*.24; cyl(P(0, -d/2, z), .125*s, w*s+.3, lg, 12, rot=(0, math.pi/2, rot)); cyl(P(0, d/2, z), .125*s, w*s+.3, lg, 12, rot=(0, math.pi/2, rot)); cyl(P(-w/2, 0, z+.1), .125*s, d*s+.3, lg, 12, rot=(math.pi/2, 0, rot)); cyl(P(w/2, 0, z+.1), .125*s, d*s+.3, lg, 12, rot=(math.pi/2, 0, rot))
    for q in (-1, 1): g = mesh([(q*w/2*s, -d/2*s, 0), (q*w/2*s, d/2*s, 0), (q*w/2*s, 0, 1.25*s)], [(0, 1, 2)], lg, P(0, 0, 2.2)); g.rotation_euler = (0, 0, rot); o = box(P(0, q*.95, 2.72), (w*s+.9, 2.35*s, .12*s), rf, rot=(0, 0, 0)); o.rotation_euler = (-q*.70, 0, 0); o.rotation_euler.rotate_axis('Z', 0); o.matrix_world = __import__('mathutils').Matrix.Translation(P(0, q*.95, 2.72)) @ __import__('mathutils').Matrix.Rotation(rot, 4, 'Z') @ __import__('mathutils').Matrix.Rotation(-q*.70, 4, 'X')
    box(P(.9, -d/2-.12, .95), (.8*s, .1*s, 1.75*s), wood('#2f1c0e', '#5a3a20', axis=2), rot=(0, 0, rot)); box(P(-.8, -d/2-.12, 1.25), (.9*s, .08*s, .75*s), glow('#ffbe6a', 5), rot=(0, 0, rot)); [box(P(-.8+a, -d/2-.17, 1.25+b), (e*s, .05*s, f*s), wood('#2f1c0e', '#5a3a20'), rot=(0, 0, rot)) for a, b, e, f in ((0, 0, .05, .75), (0, 0, .9, .05), (0, .4, 1.05, .09), (0, -.4, 1.05, .09), (-.48, 0, .09, .8), (.48, 0, .09, .8))]; box(P(1.2, .5, 3.4), (.55*s, .55*s, 1.6*s), stone(), rot=(0, 0, rot), bevel=.03)

def studio(m, extra=None, shape='ball', bg='#b9b6b0', key=260, rim=160, fill=30, cam_kw={}, kc='#fff1dc', rc='#cfe0ff', env=.25):
    """Material ball on a turned pedestal: a cut-away shell around an inner core, lit like a product shot."""
    reset('#dfe6f0', env); f = lambda X, Y: np.where(Y > 1.2, (np.clip(Y-1.2, 0, 3))**2*1.2, 0); heightfield(f, -7, 7, -5, 3.4, 90, mat(bg, .8))
    m = m() if callable(m) else m
    if shape == 'ball':
        o = ball((0, 0, 1.12), .8, m, 128); dk = mat('#2a2a2c', .5); lathe((0, 0, 0), [(1e-3, 0), (.72, 0), (.74, .04), (.70, .09), (.5, .14), (.42, .2), (.44, .32), (.40, .36), (1e-3, .36)], m, 96); torus((0, 0, .355), .42, .025, dk)
    if extra: extra()
    light('AREA', (-3.2, -2.6, 4.2), (0, 0, 1), key, kc, 1.6); light('AREA', (3.4, 1.4, 2.6), (0, 0, 1.1), rim, rc, .5, 2.4); light('AREA', (2.4, -4, 1.6), (0, 0, 1), fill, '#ffffff', 2.5)
    cam(**{**dict(loc=(0, -5.2, 1.75), target=(0, 0, .98), lens=58), **cam_kw})

ALL = ('z', 'normal', 'dd', 'di', 'albedo', 'gd', 'gi', 'gc', 'emit', 'env', 'pos')
def shot(key, build, passes=(), spp=24, **k):
    """render(), plus denoised light passes when all passes are requested."""
    if passes != ALL: return render(key, build, passes=passes, spp=spp, **k)
    import kit, os; from glob import glob
    r = render(key, build, passes=passes, spp=spp, **k); src = max(glob(f'{b3d.CACHE}/{glob_key(key)}-????????.npz'), key=os.path.getmtime); f = src[:-4]+'.clean.npy'
    if os.path.exists(f): d = np.load(f)
    else: d = np.stack([kit.atrous(r[p], r['normal'], r['pos'], 5 if p in ('di', 'gi') else 4) for p in ('dd', 'di', 'gd', 'gi')]).astype(np.float16); np.save(f, d)
    for p, v in zip(('dd', 'di', 'gd', 'gi'), d): r[p] = v.astype(np.float32)
    return r
def glob_key(k): return k
def view(x, e=1., b=.12): import kit; return kit.agx(kit.bloom(x * e, b))
def direct(r): return r['dd']*r['albedo'] + r['gd']*r['gc'] + r['emit'] + r['env']

def hero(lights, coat='#2f3a4a', cape='#7a1f28', bg='#0b0f18', extra=None, cam_kw={}):
    """The traveler, waist up, in front of a dark pine wall. lights() adds the lighting."""
    reset(bg, .15); person((0, 0, 0), 1.8, rot=.45, cape=cape, coat=coat); box((0, 3, 1.5), (9, .2, 5), wood('#1b120b', '#3a2617', axis=2), bevel=0); box((0, 0, -.05), (9, 8, .1), stone('#2a2723', '#4a453e'), bevel=0)
    lathe((.95, -.3, 0), [(1e-3, 0), (.3, 0), (.32, .05), (.3, .9), (.34, .95), (1e-3, .96)], stone('#4d4a45', '#8f897d', 2)); lathe((.95, -.3, .96), [(.11, .02), (.11, .28)], mat('#ffcf8a', .5) if not lights else glow('#ffb35a', 6)); [lathe((.95, -.3, .96), p, metal('#6a5a3a', .4)) for p in ([(1e-3, 0), (.14, 0), (.14, .025), (1e-3, .03)], [(.14, .28), (.05, .38), (1e-3, .39)])]
    lights and lights()
    if extra: extra()
    cam(**{**dict(loc=(.3, -3.1, 1.45), target=(.18, 0, 1.18), lens=50), **cam_kw})
def curtain(cam_x=0., col_='#c01722'):
    """A white marble urn in a sunny plaster room, next to a large red curtain."""
    reset('#9fc0ea', .6); w = mat('#e6e2da', .85); box((0, 2, 1.5), (8, .2, 4), w, bevel=0); box((0, 0, -.05), (8, 6, .1), mat('#ddd6c8', .6), bevel=0); box((3.2, 0, 1.5), (.2, 6, 4), w, bevel=0)
    o = heightfield(lambda X, Y: .09*np.sin(X*11)+.03*np.sin(X*27), -1.6, 1.6, -1.5, 1.6, 120, cloth(col_)); o.rotation_euler = (math.pi/2, 0, math.pi/2); o.location = (-1.25, .1, 1.45)
    box((.25, .5, .4), (.7, .7, .8), mat('#efece6', .5), bevel=.03); lathe((.25, .5, .8), [(1e-3, 0), (.16, 0), (.17, .03), (.07, .09), (.08, .14), (.22, .3), (.27, .45), (.25, .58), (.15, .7), (.13, .78), (.19, .86), (.17, .86), (.11, .78), (1e-3, .74)], mat('#f2efe9', .35)); [torus((.25+q*.27, .5, 1.36), .1, .02, mat('#f2efe9', .35), rot=(math.pi/2, 0, 0)) for q in (-1, 1)]
    light('SUN', (5, -4.5, 6), (0, 0, 0), 14, '#ffe9cc', .5); cam((.35+cam_x, -3.1, 1.35), (.05+cam_x, 1, 1.12), 40)

YS = (40, 48)  # sun of the yard: elevation, azimuth
def sun_dir(e, a): e, a = math.radians(e), math.radians(a); return np.array([math.cos(e)*math.sin(a), -math.cos(e)*math.cos(a), math.sin(e)])
def wheel(loc, R=.55, rot=(math.pi/2, 0, 0), m=None):
    m = m or wood('#4a2d18', '#8a5a34'); torus(loc, R, .035, m, rot); cyl(loc, .08, .12, m, rot=rot); from mathutils import Euler
    for i in range(5): o = box(loc, (R*2, .035, .035), m); o.rotation_euler = (Euler(rot).to_matrix() @ Euler((0, 0, i*math.pi/5)).to_matrix()).to_euler()
def yard(power=0., traveler=True, skys=.09, extra=None, cam_kw={}, crates=True):
    """A stable yard: traveler, barrels, crates, a fence, and a wagon wheel on cobbles."""
    reset(); sky(YS[0], YS[1]+180, skys, False)
    def fl(g): c = _obj(g, 1.); v = g('ShaderNodeTexVoronoi', {'Vector': c, 'Scale': 5.5}, feature='DISTANCE_TO_EDGE').outputs[0]; k = g('ShaderNodeTexVoronoi', {'Vector': c, 'Scale': 5.5}).outputs[1]; h = g.ramp(v, (0., 0.), (.16, 1.)); return dict(base=g.mix(.07, g.mix(h, '#6e6353', '#ada18b'), k, 'SOFT_LIGHT'), bump=h)
    box((0, 3, -.05), (30, 30, .1), mat(nodes=fl, rough=.85, bs=.6), bevel=0); w = wood('#5a3a22', '#94683f'); w2 = wood('#5a3a22', '#94683f', axis=2)
    box((0, 5.2, 1.6), (12, .3, 3.2), brick('#a5825f', '#c4a27c', '#8f7a60', s=1.3, axes='xz'), bevel=0); box((1.1, 5.02, 1.1), (1.3, .1, 2.2), w2)
    if traveler: person((-.45, .8, 0), 1.8, rot=2.6)
    barrel((1.15, 1.5, .41)); barrel((1.75, 2.0, .41), rot=(0, 0, 1))
    if crates: box((-1.75, 2.2, .35), (.8, .8, .7), w, rot=(0, 0, .3), bevel=.02); box((-1.65, 2.25, .92), (.5, .5, .44), w, rot=(0, 0, .8), bevel=.02)
    wheel((.35, 2.6, .58), .55, (math.pi/2-.18, 0, .25))
    for i in range(5): cyl((2.7-.02*i, .2+i*.9, .55), .05, 1.1, w2)
    [box((2.67, 2.0, z), (.05, 3.9, .1), wood('#5a3a22', '#94683f', axis=1)) for z in (.45, .9)]
    if power: light('SUN', Vector(sun_dir(*YS))*30, (0, 0, 0), power, '#ffe6c4', .53)
    if extra: extra()
    cam(**{**dict(loc=(-.3, -3.9, 1.9), target=(.25, 1.7, .72), lens=32), **cam_kw})

def light_map(key, build, e, a, center, extent, res):
    """Depth image from the sun. Returns (depth, function that maps world points to texel x, y, depth)."""
    d = sun_dir(e, a); c = np.array(center, float); o = c + d*40
    def s(sc): cam(tuple(o), tuple(c), ortho=extent, clip=200)
    z = render(f'lm-{key}-{extent}-{res}', build, res, res, 1, ('z',), False, 0, s)['z'][..., 0]
    q = Vector(c-o).to_track_quat('-Z', 'Y').to_matrix(); M = np.array(q)
    def proj(p): v = (p-o) @ M; return (v[..., 0]/extent+.5)*res, (.5-v[..., 1]/extent)*res, -v[..., 2]
    return z, proj
def shadow(z, uv, bias=.03, pcf=0, order='box'):
    """1 = lit, 0 = in shadow. pcf is the filter radius in texels."""
    x, y, d = uv; n = z.shape[0]; out = 0; t = 0; r = int(np.ceil(pcf))
    for i in range(-r, r+1):
        for j in range(-r, r+1):
            if i*i+j*j > pcf*pcf+.5: continue
            X = np.clip((x+i).astype(int), 0, n-1); Y = np.clip((y+j).astype(int), 0, n-1); out = out + (d-bias <= z[Y, X]); t += 1
    return (out/t).astype(np.float32)
def yard_lit(vis, r=None, sky_=1., ao=None):
    """Combines the yard's sky light with sun light, using any shadow term."""
    r = r if r is not None else shot('yard', lambda: yard(), ALL); nl = np.clip((r['normal']*sun_dir(*YS)).sum(-1, keepdims=True), 0, 1); amb = (r['dd']+r['di']) if ao is None else ao
    return np.where(r['z'] < 1000, r['albedo']*(amb*sky_ + nl*vis[..., None]*np.array([1.45, 1.15, .8])*1.15) + (r['gd']+r['gi'])*r['gc']*sky_, r['rgb'])
def project(p, loc, target, lens, w=714, h=540):
    """World points to pixel x, y and view depth, for the camera made by cam()."""
    M = np.array((Vector(target)-Vector(loc)).to_track_quat('-Z', 'Y').to_matrix()); v = (p-np.array(loc)) @ M; f = lens/36*w; z = np.maximum(-v[..., 2], 1e-4); return w/2+v[..., 0]/z*f, h/2-v[..., 1]/z*f, -v[..., 2]

def pair3d(slug, scene, bad, good, e=1., bl=.06, spp=24, post=None, **kw):
    """Decorator for a still pair whose two sides are two Blender builds: b(g) with g False or True.
    The cache key includes the builder's own source, so edits always re-render."""
    import kit, inspect, hashlib
    def deco(b):
        q = hashlib.md5(inspect.getsource(b).encode()).hexdigest()[:6]
        def f(g):
            x = view(shot(f'{slug}-{q}-{int(g)}', lambda: b(g), spp=spp, **kw)['rgb'], e, bl); return post(x, g) if post else x
        f.__module__ = b.__module__; kit.still(slug, scene, bad, good)(f); return b
    return deco
def day(e=35, a=40, p=4., s=.12, haze=1.):
    """Sun and blue sky for simple outdoor sets."""
    reset(); sky(e, a+180, s, False, haze); light('SUN', Vector(sun_dir(e, a))*30, (0, 0, 0), p, '#ffe9cc', .5)
def wired(c='#b9b2a4', line='#12161f', w=1.1, rough=.7):
    """A plain surface with its triangle edges drawn on top."""
    return mat(nodes=lambda g: dict(base=g.mix(g('ShaderNodeWireframe', {'Size': w}, use_pixel_size=True).outputs[0], c, line)), rough=rough)
def tri(o):
    m = o.modifiers.new('t', 'TRIANGULATE'); return o
