from kit import *
from scenes import *
TV = lambda: shot('tav', lambda: tavern(), ALL)
SUN = lambda: shot('tav-sun', lambda: tavern(lamps=False), ALL)
LAMP = lambda: shot('tav-lamp', lambda: tavern(sun=False, fill=.02), ALL)
RU = lambda: shot('ru', lambda: ruins(), ALL)
RSUN = lambda: shot('ru-sun', lambda: ruins(skys=1e-5), ALL)
RSKY = lambda: shot('ru-sky', lambda: ruins(power=0), ALL)
CU = lambda: shot('curt', lambda: curtain(), ALL)
AL = lambda: shot('alley', lambda: alley(), ALL)
seen = lambda r: (r['z'] < 1000)

@still('global-illumination', 'A tavern with one sunlit window', 'Direct light only: most of the room is black', 'Global illumination: bounced sun fills the room')
def _(g): r = SUN(); return view(r['rgb'] if g else direct(r), 7)

@still('color-bleeding', 'A white marble urn beside a red velvet curtain', 'Gray bounce light: the urn ignores the curtain', 'Color bleeding: red light spills onto the urn')
def _(g): r = CU(); return view(r['rgb'] if g else direct(r) + lum(r['di'])*r['albedo'] + lum(r['gi'])*r['gc'], .32)

@still('multi-bounce-indirect-light', 'A tavern lit only by its window', 'One bounce: corners and ceiling go dead', 'Eight bounces: light reaches every corner')
def _(g): return view(SUN()['rgb'] if g else shot('tav-1b', lambda: tavern(lamps=False), bounces=1)['rgb'], 7)

@still('lightmap-texel-density', 'Sunlight and shadow on a temple floor', '2 texels per meter: blocky, stair-stepped light', '32 texels per meter: clean baked shadows')
def _(g):
    r = shot('ru-low', lambda: ruins(traveler=False, cam_kw=dict(loc=(0, -.5, 1.6), target=(-1.2, 5, .5), lens=28)), ALL); L = r['dd']+r['di']; d = 32 if g else 2
    q = np.floor(r['pos']*d+.01).astype(int); a = np.abs(r['normal']).argmax(-1); q[np.arange(q.shape[0])[:, None], np.arange(q.shape[1]), a] //= max(d, 1); k = (q[..., 0]*73856093) ^ (q[..., 1]*19349663) ^ (q[..., 2]*83492791) ^ (a*7919); _, i = np.unique(k, return_inverse=True); i = i.ravel(); n = np.bincount(i); M = np.stack([np.bincount(i, L[..., c].ravel())/n for c in range(3)], -1)[i].reshape(L.shape)
    return view(np.where(seen(r), M*r['albedo'] + (r['gd']+r['gi'])*r['gc'], r['rgb']), 1.1)

@still('light-probe', 'A traveler standing in the shade of a temple wall', 'No probe nearby: lit as if still in the sun', 'Light probe: takes the shade of the spot')
def _(g):
    r = shot('ru-shade', lambda: ruins(cam_kw=dict(loc=(.4, -.2, 1.5), target=(-1.1, 5, 1.25), lens=38), traveler=False, extra=lambda: person((-1.25, 3.7, 0), 1.8, rot=math.pi+.5)), ALL); p = r['pos']; m = (np.hypot(p[..., 0]+1.25, p[..., 1]-3.7) < .55) & (p[..., 2] > .02) & (p[..., 2] < 1.95)
    amb = np.array([1.5, 1.25, .95])*(.75+.35*r['normal'][..., 2:]); return view(np.where(m[..., None] & (not g), r['albedo']*amb, r['rgb']), 1.6)

@still('light-leaking', 'A dark tavern floor at dusk', 'Light leaking: glow slips between the boards', 'Sealed: a solid slab under the floor blocks it')
def _(g):
    kw = dict(loc=(-.6, -2.6, 1.6), target=(.2, 1.2, .35), lens=24)
    return view((shot('seal', lambda: tavern(fill=3, sun=False, cam_kw=kw)) if g else shot('leak', lambda: tavern(fill=3, sun=False, slab=False, cam_kw=kw)))['rgb'], 3)

@still('screen-space-gi', 'The urn again, with the red curtain just outside the frame', 'Screen-space GI: red bounce gone, curtain unseen', 'With an off-screen fallback: red bounce stays')
def _(g):
    r = shot('curt-off', lambda: curtain(1.32), ALL); L = lum(r['di']); return view(r['rgb'] if g else direct(r) + L*r['albedo']*np.array([.62, .68, .74]) + lum(r['gi'])*r['gc'], .32)

@anim('real-time-gi', 'A tavern while the window shutter closes', 'Baked GI: bounced light stays after the sun goes', 'Real-time GI: the bounce fades with the sun', dur=3.2, fps=8)
def _(g, t):
    s = SUN(); l = LAMP(); k = smooth(.5, 1.5, t) - smooth(2.4, 3.1, t); k = 1-.97*k; d = direct(s); ind = s['rgb']-d
    return fit(view(l['rgb']*.6 + d*k + ind*(k if g else 1), 5, .08), 476, 300 if False else 360)[30:330]

@still('sky-light', 'A sunlit temple under an open sky', 'Sun only: shadows are black, like on the Moon', 'Sky light: blue sky fills the shadows')
def _(g): r = RU(); return view(np.where(seen(r) & (not g), RSUN()['rgb'], r['rgb']), 1.2)

@still('skylight-occlusion', 'The covered side of a temple', 'Flat ambient: every shadow is equally bright', 'Occluded skylight: covered corners go darker')
def _(g):
    r = shot('ru-in', lambda: ruins(cam_kw=dict(loc=(-1.0, -2.4, 1.5), target=(-3.8, 5, 1.6), lens=28)), ALL); s = shot('ru-in-sun', lambda: ruins(skys=1e-5, cam_kw=dict(loc=(-1.0, -2.4, 1.5), target=(-3.8, 5, 1.6), lens=28)), ALL)
    return view(r['rgb'] if g else np.where(seen(r), s['rgb'] + r['albedo']*np.array([.36, .45, .58]), r['rgb']), 1.3)

@still('spherical-harmonics', 'A traveler between a warm sunset and a blue sky', 'One flat ambient color: the figure looks cut out', 'SH ambient: warm left, blue top, dark below')
def _(g):
    r = shot('hero-flat', lambda: hero(None, coat='#8a8f98', cape='#a08f86'), ALL); n = r['normal']; x, y, z = n[..., :1], n[..., 1:2], n[..., 2:]
    E = np.array([.30, .34, .42]) + x*np.array([-.62, -.24, .02]) + z*np.array([.02, .12, .34]) + (x*x-.33)*np.array([.22, .06, .0]) + (z*z-.33)*np.array([.0, .03, .08]); flat = np.array([.30, .34, .42]); ao = np.clip(lum(r['dd']+r['di'])/np.percentile(lum(r['dd']+r['di']), 97), .25, 1)**.4
    return view(r['albedo']*np.maximum(E if g else flat, .01)*ao*1.9 + r['emit']*.5)

def pano():
    """A 360 degree HDR photo of our own valley, used as the light source for the next two examples."""
    def s(sc): c = sc.camera.data; c.type = 'PANO'; getattr(c, 'cycles', c); setattr(c, 'panorama_type', 'EQUIRECTANGULAR') if hasattr(c, 'panorama_type') else setattr(c.cycles, 'panorama_type', 'EQUIRECTANGULAR')
    return render('pano', lambda: valley(cam_kw=dict(loc=(3, 6, 2.4), target=(3, 30, 2.4))), 1024, 512, 48, setup=s, clamp=0)['rgb']
def with_env(img, rot=0.):
    im = b3d.D.images.new('e', img.shape[1], img.shape[0], float_buffer=True); a = np.ones(img.shape[:2]+(4,), np.float32); a[..., :3] = img[::-1]; im.pixels.foreach_set(a.ravel()); t = b3d.C.scene.world.node_tree; n = N(t); e = n('ShaderNodeTexEnvironment', {0: n('ShaderNodeMapping', {0: n('ShaderNodeTexCoord').outputs['Generated'], 2: (0, 0, rot)})}); e.image = im; t.links.new(e.outputs[0], t.nodes['Background'].inputs[0]); t.nodes['Background'].inputs[1].default_value = 1.
def still_life(env):
    reset(); env(); box((0, 0, -.05), (3.4, 2.2, .1), wood('#5a3618', '#a0683a', rough=.45), bevel=.02); g = metal('#e8c060', .12); lathe((-.42, .1, 0), [(1e-3, 0), (.2, 0), (.21, .02), (.05, .07), (.04, .2), (.06, .24), (.2, .34), (.25, .5), (.24, .66), (.225, .66), (.23, .5), (.17, .36), (1e-3, .28)], g, 96); ball((.42, -.1, .24), .24, mat('#d8d2c6', .8)); ball((.12, .45, .17), .17, metal('#f0f0f0', .02)); cam((.1, -2.3, .85), (0, 0, .3), 45, 5.6)
@still('image-based-lighting', 'A gold cup, a chalk ball, and a chrome ball outdoors', 'Plain gray surroundings: the metal looks like clay', 'Image-based lighting: the valley lights it all')
def _(g): p = pano(); return view((shot('ibl', lambda: still_life(lambda: with_env(p, 2.4))) if g else shot('ibl0', lambda: still_life(lambda: with_env(np.full((8, 16, 3), .55, np.float32)))))['rgb'], .8)
@still('hdri-environment', 'The same still life, lit by a photo of the sky', 'Clipped 8-bit photo: no sun power, no shadow', 'True HDRI: the sun stays bright, casts a shadow')
def _(g): p = pano(); return view((shot('ibl', lambda: still_life(lambda: with_env(p, 2.4))) if g else shot('ibl-ldr', lambda: still_life(lambda: with_env(np.clip(p, 0, 1), 2.4))))['rgb'], .8)

def flat_sky(): t = b3d.C.scene.world.node_tree; b = t.nodes['Background']; [t.links.remove(l) for l in list(b.inputs[0].links)]; b.inputs[0].default_value = col('#5f9ae8'); b.inputs[1].default_value = .8; light('SUN', (-30, -30, 26), (0, 0, 0), 4, '#ffffff', .5)
@still('physical-sun-and-sky', 'A log cabin by a mountain lake', 'Flat blue backdrop and a separate white sun', 'Physical sky: sun height sets every color')
def _(g): return view((shot('val-low', lambda: valley(elev=7, rot=-118, strength=.32)) if g else shot('val-flat', lambda: valley(sun=False, extra=flat_sky)))['rgb'], 1.)
@still('time-of-day-lighting', 'The same valley at two times of day', 'Noon: short shadows and flat slopes', 'Golden hour: long shadows reveal the land')
def _(g): return view((shot('val-gold', lambda: valley(elev=9, rot=-105, strength=.3, cam_kw=dict(loc=(6, -12, 7), target=(-2, 30, 2), lens=28))) if g else shot('val-noon', lambda: valley(elev=80, rot=-125, strength=.12, cam_kw=dict(loc=(6, -12, 7), target=(-2, 30, 2), lens=28))))['rgb'], 1.)

def bay(area):
    reset('#0c1016', .3); box((0, 4, -.05), (10, 16, .1), mat(nodes=lambda g: dict(base=g.ramp(nz(g, 1.5, 8), (.3, '#4a4d50'), (.7, '#74787a')), rough=g.math('MULTIPLY_ADD', nz(g, 2.5, 6), .3, .05), bump=nz(g, 30, 3)), bs=.03), bevel=0); w = metal('#5a6a72', .5); box((0, 9, 2), (10, .2, 4), w); [box((-4.6+i*.8, 8.85, 2), (.1, .1, 4), w) for i in range(12)]
    [box((x, 5.6, z), (1.3, 1.3, 1.3), mat(c, .5, bump=None), bevel=.04) for x, z, c in ((-2.4, .65, '#c4622a'), (-2.3, 1.96, '#2f6f7a'), (2.6, .65, '#c4a22a'))]
    for x in (-1.6, 0, 1.6):
        box((x, 3.6, 2.6), (.09, 3.4, .05), glow('#dff2ff', 12), bevel=0).visible_diffuse = False
        o = light('AREA' if area else 'POINT', (x, 3.6, 2.56), (x, 3.6, 0), 60 if area else 60, '#dff2ff', .1 if area else .06, 3.4)
    b3d.D.objects; cam((0, -1.6, 1.3), (0, 4.5, .85), 26)
def hide_tubes(sc):
    for o in sc.objects:
        if o.type == 'MESH' and o.data.materials and abs(o.location.z-2.6) < .01: o.visible_glossy = False
@still('area-light', 'A cargo bay with three long tube lights', 'Point lights: small round glints on the floor', 'Area lights: long reflections match the tubes')
def _(g): return view((shot('bay-a', lambda: bay(True)) if g else shot('bay-p', lambda: bay(False), setup=hide_tubes, clamp=30.))['rgb'], 1.1)

@still('ies-light-profile', 'A brick wall with three wall lamps', 'Plain cone lights: even, computer-made circles', 'IES profiles: real beam shapes with scallops')
def _(g):
    def b(): reset('#1a2438', .3); box((0, 1, 1.6), (8, .3, 3.6), brick('#7d5a44', '#a8806a', s=1.4, axes='xz'), bevel=0); box((0, -1, -.05), (8, 4, .1), stone(), bevel=0); [lathe((x, .72, 2.75), [(1e-3, .0), (.07, 0), (.09, .16), (.05, .2), (1e-3, .2)], metal('#3a3632', .4)) for x in (-1.5, 0, 1.5)]; light('AREA', (0, -4, 5), (0, 1, 1), 300, size=6); cam((0, -3.6, 1.6), (0, 1, 1.55), 38)
    r = shot('wall', b, ALL); p = r['pos']; E = 0
    for x in (-1.5, 0, 1.5):
        d = np.array([x, .7, 2.72]) - p; D = np.linalg.norm(d, axis=-1, keepdims=True); c = d[..., 2:]/D; a = np.degrees(np.arccos(np.clip(c, -1, 1))); nl = np.clip((r['normal']*d).sum(-1, keepdims=True)/D, 0, 1)*.8+.2
        I = smooth(48, 40, a) if not g else 1.5*np.exp(-(a/19)**2) + .55*np.exp(-((a-39)/5.5)**2) + .28*np.exp(-((a-57)/6)**2) + .05*smooth(90, 60, a); E = E + I*nl/(D*D+.12)
    return view(r['albedo']*(E*np.array([1, .72, .42])*2.6 + np.array([.03, .045, .08])))

@still('light-cookie', 'A temple courtyard in full sun', 'Bare sun: a large empty patch of light', 'Light cookie: leaf shadows break up the sun')
def _(g):
    r = RU(); s = RSUN(); k = RSKY(); d = [math.cos(math.radians(35))*math.sin(math.radians(-50)), -math.cos(math.radians(35))*math.cos(math.radians(-50)), math.sin(math.radians(35))]; p = r['pos']; u = p[..., 0]-p[..., 2]*d[0]/d[2]; v = p[..., 1]-p[..., 2]*d[1]/d[2]
    n = noise(600, 600, 60, 3, 2); m = noise(600, 600, 15, 5, 2); f = smooth(.46, .56, .55*n+.45*m); c = ndi.map_coordinates(ndi.gaussian_filter(f, 1.2), [(v*38+100) % 599, (u*38+250) % 599], order=1)[..., None]
    return view(np.where(seen(r), (s['rgb']*(mix(.06, 1, c) if g else 1)) + k['rgb'], r['rgb']), 1.25)

@still('emissive-lighting', 'A wet alley with neon signs', 'Glowing texture only: signs light nothing', 'Emissive lighting: signs color walls and street')
def _(g): r = AL(); d = r['emit']; return view(r['rgb'] if g else np.maximum(d, 0) + r['albedo']*np.array([.045, .05, .07]), 1.2)

@still('practical-light', 'A tavern at night', 'No visible source: gray light from nowhere', 'Practicals: the lantern and candle do the work')
def _(g): return view(LAMP()['rgb'], 4) if g else view(shot('tav-fill', lambda: tavern(sun=False, lamps=False, fill=.1, extra=lambda: light('AREA', (0, -2, 2.7), (0, 1, .5), 60, '#e8ecf2', 2.5)))['rgb'], 1.6)

HK = lambda n, f: shot('hero-'+n, lambda: hero(f), ALL)
white = lambda r: lum(r['dd']+r['di'])*r['albedo']+lum(r['gd']+r['gi'])*r['gc']+lum(r['emit']+r['env'])  # same lights, all neutral white
LANT = lambda: light('POINT', (.72, -.5, 1.2), power=46, color='#ff9d45', size=.06)
@still('motivated-lighting', 'A traveler beside a lantern', 'Key light comes from the wrong side', 'Motivated: the light comes from the lantern')
def _(g): return view((HK('mot2', LANT) if g else HK('unmot', lambda: light('AREA', (-2.4, -1.6, 1.9), (0, 0, 1.2), 85, '#e6efff', .6)))['rgb'], 1.5)
@still('rim-light', 'A dark-cloaked traveler against dark wood', 'No rim: the hood melts into the background', 'Rim light: a cool edge separates the figure')
def _(g): a = HK('low', lambda: light('AREA', (1.8, -2.5, 2.2), (0, 0, 1.2), 14, '#ffd9b0', .8))['rgb']; b = HK('rim', lambda: (light('AREA', (-1.7, 1.7, 2.5), (0, 0, 1.4), 170, '#8fc4ff', .5), light('AREA', (1.7, 1.9, 2.3), (0, 0, 1.4), 60, '#8fc4ff', .4)))['rgb']; return view(a + (b if g else 0), 1.3)
@still('bounce-card', 'A traveler lit hard from one side', 'Key only: half of the figure is lost', 'Bounce card: soft fill opens the dark side')
def _(g): a = HK('key', lambda: light('AREA', (2.6, -.9, 2.2), (0, 0, 1.2), 130, '#ffe2bd', .4))['rgb']; b = HK('fill', lambda: light('AREA', (-1.9, -2, 1.4), (0, 0, 1.2), 32, '#ffe9d2', 1.8))['rgb']; return view(a + (b if g else 0), 1.2)

@still('light-portal', 'A room lit through one small window, 12 samples per pixel', 'No portal: rays miss the window, so heavy noise', 'Light portal: rays aim at the window, less noise')
def _(g):
    def por():
        l = light('AREA', (-3.18, .5, 1.6), (0, .5, 1.6), 1, size=1.3, size_y=1.7); (setattr(l.data.cycles, 'is_portal', True))
    r = shot('portal', lambda: tavern(sun=False, lamps=False, fill=14, extra=por), denoise=False, spp=12, clamp=0) if g else shot('noportal', lambda: tavern(sun=False, lamps=False, fill=14), denoise=False, spp=12, clamp=0)
    return agx(r['rgb']*2.2)

def lights(n, seed=3):
    r = np.random.default_rng(seed); p = np.stack([r.uniform(-4, 4, n), r.uniform(-3, 13, n), r.uniform(.15, 3.2, n)], 1); c = np.array([[1, .45, .12], [1, .7, .3], [.3, .6, 1], [1, .25, .3]])[r.integers(0, 4, n)]; return p.astype(np.float32), c.astype(np.float32)
@still('clustered-lighting', 'A temple with 200 small lamps, colored by lights tested per pixel', 'Every pixel tests all 200 lights', 'Clustered: each pixel tests only nearby lights')
def _(g):
    r = RU(); p, c = lights(200); P = r['pos']; Z = np.clip(r['z'][..., 0], .1, 40); cx, cy = [q//40 for q in grid(P.shape[0], P.shape[1])]; cz = np.floor(np.log2(Z)*3); k = (cx*1e4+cy*100+cz+50).ravel(); _, i = np.unique(k, return_inverse=True); n = np.zeros(i.max()+1); m = np.bincount(i); cen = np.stack([np.bincount(i, P[..., a].ravel())/m for a in range(3)], 1); rad = np.sqrt(np.bincount(i, ((P.reshape(-1, 3)-cen[i])**2).sum(1))/m)*1.7
    for q in p: n += np.linalg.norm(cen-q, axis=1) < rad+1.7
    cnt = (n[i].reshape(Z.shape) if g else np.full(Z.shape, 200.)); t = np.clip(np.log2(cnt+1)/np.log2(201), 0, 1)[..., None]; heat = np.where(t < .5, mix(np.array([.05, .12, .5]), np.array([.1, .75, .5]), t*2), mix(np.array([.1, .75, .5]), np.array([1, .25, .08]), t*2-1)); base = lum(view(r['rgb'], 1.3)); o = heat*(.35+.9*base)
    return draw(o, tag(16, 316, f'average {cnt[Z < 39].mean():.0f} lights per pixel', s=16))

@still('restir', 'A temple lit by 300 lamps, 1 shadow ray per pixel', 'Picking a light at random: mostly noise', 'ReSTIR: reuses good picks from neighbors')
def _(g):
    f = f'{CACHE}/restir{g}.npy'; r = RU()
    if os.path.exists(f): return np.load(f)
    p, c = lights(300); P = r['pos'].reshape(-1, 3); Nn = r['normal'].reshape(-1, 3); h, w = r['pos'].shape[:2]; n = h*w; R = np.random.default_rng(1)
    def con(i): d = p[i]-P; q = (d*d).sum(1); return c[i]*(np.clip((d*Nn).sum(1), 0, None)/np.sqrt(q)/(q+.03)*np.exp(-q/9))[:, None]
    if not g: i = R.integers(0, 300, n); L = con(i)*300
    else:
        ph = lambda i: con(i).sum(1); s = np.zeros(n); y = np.zeros(n, int); 
        for _k in range(32): i = R.integers(0, 300, n); wi = ph(i)*300; s += wi; y = np.where(R.random(n)*s < wi, i, y)
        M = np.full(n, 32.); W_ = s/np.maximum(M*ph(y), 1e-9); X, Y = [q.ravel().astype(int) for q in grid(h, w)]
        for it in range(3):
            s = ph(y)*W_*M; m2 = M.copy(); yy = y.copy()
            for _k in range(5):
                a = np.clip(X+R.normal(0, 11, n).astype(int), 0, w-1); b = np.clip(Y+R.normal(0, 11, n).astype(int), 0, h-1); j = b*w+a; ok = ((Nn[j]*Nn).sum(1) > .9) & (np.linalg.norm(P[j]-P, axis=1) < .8); wi = np.where(ok, ph(y[j])*W_[j]*M[j], 0); s += wi; m2 += np.where(ok, M[j], 0); yy = np.where(R.random(n)*s < wi, y[j], yy)
            y = yy; M = np.minimum(m2, 640); W_ = s/np.maximum(m2*ph(y), 1e-9)
        L = con(y)*W_[:, None]
    o = np.where(seen(r), r['albedo']*L.reshape(h, w, 3)*.32, np.array([.004, .006, .015])); o = agx(np.minimum(o, 30)); np.save(f, o); return o

@still('physical-light-units', 'A candle and lantern in a sunlit tavern', 'Made-up numbers: a candle outshines the sun', 'Real units: 12.6 lumen candle, 100,000 lux sun')
def _(g): return view(SUN()['rgb']*4 + LAMP()['rgb']*(1 if g else 60))
@still('color-temperature', 'A tavern at sunset', 'Every light at 6,500 K: clean but lifeless', '1,900 K flames against 6,500 K window light')
def _(g): l = LAMP()['rgb']; s = SUN()['rgb']; return view(s*np.array([.55, .8, 1.35])*3 + (l if g else lum(l)*.8)*4.5) if g else view(white(SUN())*2.6 + white(LAMP())*2.4)
@anim('light-function', 'A tavern at night, lit by flame', 'Constant light: the flame looks like a bulb', 'Light function: brightness flickers unevenly', dur=2.4, fps=10)
def _(g, t):
    l = LAMP()['rgb']; w = 2*np.pi/2.4; f = 1 + (.16*np.sin(3*w*t)+.13*np.sin(7*w*t+1)+.12*np.sin(11*w*t+2.2)+.08*np.sin(17*w*t) if g else 0); f = max(.45, f); return fit(view(l*f, 4.2, .1), 476, 360)[30:330]
