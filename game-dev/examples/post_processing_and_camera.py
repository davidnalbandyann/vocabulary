from flat import *
import scenes as SC, lighting as LG
from scenes import view
def chart(f, col='#ffd23f', h=112, w=150, x=314, y=236, lab='Output'):
    """Small curve chart: scene brightness in stops across, screen brightness up."""
    P = [(x+10+(w-20)*u, y+h-20-(h-36)*float(np.clip(f(u), 0, 1))) for u in np.linspace(0, 1, 60)]; return rect(x, y, w, h, '#0d1117', 8, .88)+line(x+10, y+h-20, x+w-10, y+h-20, '#556070', 1.5)+line(x+10, y+h-20, x+10, y+16, '#556070', 1.5)+path(P, 'none', col, 3)+txt(x+w/2, y+h-6, 'scene light', 11, '#b8c2d0', 'middle')
W_ = np.array([1., 1., 1.])
def sunhall(): return LG.TV()['rgb']
@still('hdr-rendering', 'A tavern window and lamp, both very bright', 'Clipped at 1.0: window and beam are flat white', 'HDR: values above 1.0 kept, detail survives')
def _(g): x = LG.TV()['rgb']*7; return inset(srgb(np.clip(x*1.25, 0, 1)) if not g else agx(bloom(x, .03), .42), (26, 236, 116, 74), (222, 12), 2.1)
@still('tone-mapping', 'Neon signs in a dark alley', 'Clamp: signs burn into flat blobs of color', 'Tone mapped: glow rolls off, color stays')
def _(g):
    x = bloom(LG.AL()['rgb'], .07)*2.4; return draw(srgb(x), chart(lambda u: min(u*1.9, 1), '#ff6b5e')) if not g else draw(agx(x, .75), chart(lambda u: 1-math.exp(-u*3.2)))
@still('filmic-curve', 'A ruined temple in hard sun', 'Straight line: weak blacks, harsh highlights', 'Filmic S-curve: soft toe, soft shoulder')
def _(g): x = LG.RU()['rgb']*1.15; return draw(np.clip(.09+srgb(x*1.1)*.95, 0, 1), chart(lambda u: .09+u*.98, '#ff6b5e')) if not g else draw(aces(x, .72), chart(lambda u: smooth(.06, .98, u**.86)))
@still('agx', 'A neon sign, very bright and very saturated', 'ACES: hot red turns orange, blue turns purple', 'AgX: bright color fades to white, keeps its hue')
def _(g):
    x, y = grid(); X = x/1.5; Y = y/1.5; o = np.zeros((H, W, 3), np.float32)+.004
    for i, c in enumerate(('#ff0a12', '#ff7a00', '#00c040', '#0a30ff', '#c000ff')):
        yy = 48+i*66; m = smooth(18.5, 16.5, abs(Y-yy))*smooth(24, 27, X)*smooth(452, 449, X); p = 2.**(-3+11*(X-26)/424); o += (m*p)[..., None]*lin(np.array([int(c[j:j+2], 16) for j in (1, 3, 5)])/255)
    im = agx(o) if g else aces(o); return draw(im, txt(28, 352, 'dim', 14)+txt(238, 352, 'brighter', 14, a='middle')+txt(450, 352, '256x white', 14, a='end'))

@still('auto-exposure', 'Walking out of a dark cellar into the sun', 'Exposure locked for indoors: the yard is white', 'Eye adaptation: exposure settles on the yard')
def _(g): return view(LG.RU()['rgb'], 1.0 if g else 14)
@still('exposure-value', 'A sunny ruin, with real light units', 'EV100 8, an indoor setting: seven stops too bright', 'EV100 15, set for sun: correct at first try')
def _(g):
    x = LG.RU()['rgb']*1.05; im = agx(x*(2**7 if not g else 1)); o = rect(14, 296, 448, 52, '#0d1117', 9, .92)
    for i, (e, n) in enumerate(((0, 'moon'), (4, 'candle'), (8, 'room'), (12, 'overcast'), (15, 'sun'))): X = 44+e*25.4; o += line(X, 304, X, 314, '#8fa0b8', 2)+txt(X, 330, n, 12.5, '#c8d2e0', 'middle')+txt(X, 344, e, 11, '#8fa0b8', 'middle')
    X = 44+(15 if g else 8)*25.4; return draw(im, o+f'<path d="M{X} 314l-8-15h16z" fill="{"#46d07f" if g else "#ff6b5e"}"/>')
@still('local-exposure', 'A dark tavern with a sunny window', 'One exposure: the corners sink into black', 'Local exposure: corners lift, window holds')
def _(g):
    x = LG.TV()['rgb']*6; 
    if g: L = np.log2(lum(x)[..., 0]+1e-3); b = L.astype(np.float32); s = blur(np.clip(b, -8, 5)[..., None], 42)[..., 0]; m = -1.6; x = x*2.**np.clip((m-s)*.55, -1.2, 2.2)[..., None]
    return view(x, 1., .06)
@still('bloom', 'A neon alley', 'Threshold low, amount high: a foggy mess', 'Only very bright pixels glow, and gently')
def _(g): x = LG.AL()['rgb']; return agx(bloom(x, .07, 2., (4, 14, 40)) if g else bloom(x*1.0, .75, .02, (20, 50, 90)), 1.4)
def ghosts(sx, sy, k=1.): 
    o = '<defs><radialGradient id="gh"><stop offset="0" stop-color="#fff" stop-opacity=".1"/><stop offset=".82" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>'; cx, cy = 238, 180
    for q, r, c in ((-.35, 24, '#ffb37a'), (-.62, 13, '#9be7ff'), (-1.0, 46, '#a8ffcf'), (-1.35, 20, '#ffd27a'), (.45, 9, '#ff9ad0')): X, Y = cx+(sx-cx)*q, cy+(sy-cy)*q; o += circ(X, Y, r*k, c, .16)+circ(X, Y, r*k, 'none', 1, c, .8)
    return o
def valley_sun():
    x = LG.shot('val-low', None, SC.ALL)['rgb'] if False else SC.fit(LG.pano()[96:352, 330:842].astype(np.float32), 800, 540)[:, :W]; return x
def sunset():
    x, y = grid(); X, Y = x/1.5, y/1.5; t = np.clip(Y/250, 0, 1)[..., None]; s = mix(np.array([.10, .16, .34]), np.array([1.0, .42, .14]), t**1.6); d = np.hypot(X-352, (Y-128)); s = s+np.array([1., .62, .3])*(1.4*np.exp(-d/46))[..., None]+np.array([1., .85, .6])*60*smooth(17, 15, d)[..., None]
    for i, (b, a, f, c) in enumerate(((206, 24, 62, (.30, .15, .13)), (238, 20, 40, (.13, .07, .08)), (276, 13, 26, (.03, .02, .035)))): r = b+a*np.sin(X/f+i*2)+a*.4*np.sin(X/f*2.7+i)+a*.16*np.sin(X/f*7); m = smooth(-1, 1, Y-r)[..., None]; s = mix(s, np.array(c)*(1+.6*np.exp(-d/90))[..., None], m)
    o = svg(''.join(pine(a, b, h, '#05060a', '#030407') for a, b, h in ((40, 330, 150), (92, 340, 110), (446, 336, 130), (398, 344, 90), (6, 340, 120))), W, H); return over(s, np.concatenate([lin(o[..., :3]), o[..., 3:]], -1)).astype(np.float32)
@still('lens-flare', 'A low sun over forest hills', 'Loud rings and discs hide half the view', 'Faint ghosts in one line through the center')
def _(g):
    x = agx(bloom(sunset(), .1), 1.1)
    if g: l = svg(ghosts(352, 128, .8), W, H); return np.clip(x+l[..., :3]*l[..., 3:]*.55, 0, 1)
    o = ''; 
    for q, r, c in ((-.3, 60, '#ff8a3a'), (-.8, 44, '#39c7ff'), (-1.2, 88, '#6bff8a'), (-1.7, 40, '#ffe14a'), (.4, 34, '#ff4ab0'), (1., 96, '#ffb04a')): X, Y = 238+114*q, 180-52*q; o += circ(X, Y, r, c, .34)+circ(X, Y, r, 'none', 1, c, 5)
    o += ''.join(line(352, 128, 352+math.cos(a)*300, 128+math.sin(a)*300, '#fff1c9', 3) for a in np.linspace(0, 6.28, 13)); return draw(x, o)
@still('anamorphic-flare', 'Headlights on a wet night road', 'Round glow: looks like any game', 'Anamorphic: thin blue streaks, wide-film look')
def _(g):
    o = '<defs>'+lg('n', '#070b16', '#1b2740')+'</defs><rect width="476" height="360" fill="url(#n)"/><path d="M0 214L70 186L130 200L200 176L280 198L350 180L476 206V360H0z" fill="#090d15"/><path d="M214 214L262 214L476 350V360H0V350z" fill="#141a26"/><path d="M236 216h4l10 144h-24z" fill="#5a6374" fill-opacity=".4"/>'+''.join(rect(20+i*46, 188-(i*37 % 22), 20, 40, '#0c111c')+rect(25+i*46, 196-(i*37 % 22), 4, 5, '#ffcf7a')+rect(33+i*46, 206-(i*37 % 22), 4, 5, '#ffcf7a') for i in range(10) if abs(i-4.5) > 1.2)+'<path d="M158 262q4-34 26-40h108q22 6 26 40v28H158z" fill="#1c2230"/><path d="M190 228h96l12 26H178z" fill="#2b3a52"/><rect x="172" y="286" width="24" height="16" rx="4" fill="#05070b"/><rect x="280" y="286" width="24" height="16" rx="4" fill="#05070b"/>'
    x = lin(svg(o, W, H)[..., :3]); X, Y = grid(); e = np.zeros((H, W, 3), np.float32)
    for cx in (180, 296): e += 34*smooth(11, 8, np.hypot(X/1.5-cx, (Y/1.5-268)*1.25))[..., None]*np.array([1., .95, .85])
    x = x+e+e[::-1][np.clip(np.arange(H)-0, 0, H-1)]*0; rf = np.exp(-((Y/1.5-322)/34)**2)[..., None]*sum(np.exp(-((X/1.5-c)/13)**2) for c in (180, 296))[..., None]*np.array([.5, .47, .4])*.5; x = x+rf*(Y/1.5 > 292)[..., None]
    if g: s = np.stack([ndi.gaussian_filter(e[..., c], (1.1, 120), mode='constant') for c in range(3)], -1)+.5*np.stack([ndi.gaussian_filter(e[..., c], (2.2, 40), mode='constant') for c in range(3)], -1); return agx(bloom(x, .05, 1, (4, 14))+s*np.array([.16, .48, 1.5])*1.5)
    return agx(bloom(x, .22, 1, (8, 24, 44)))

def dof(img, coc, n=60, shape='disc', thr=0):
    """Gathers samples on a disc or hexagon, scaled per pixel by the circle of confusion."""
    x, y = grid(img.shape[0], img.shape[1]); acc = 0; w = 0; P = []
    for i in range(n): r = math.sqrt((i+.5)/n); a = i*2.39996; k = 1. if shape == 'disc' else math.cos(math.pi/6)/math.cos((a % (math.pi/3))-math.pi/6); P.append((r*math.cos(a)*k, r*math.sin(a)*k))
    for a, b in P:
        X, Y = np.clip(x+a*coc, 0, W-1).astype(int), np.clip(y+b*coc, 0, H-1).astype(int); c = coc[Y, X]; m = np.clip(c-np.hypot(a, b)*coc+1.5, 0, 1)*(1+0*c); m = np.where(coc < 1, 1, m)[..., None]; acc = acc+img[Y, X]*m; w = w+m
    return acc/np.maximum(w, 1e-4)
def hero_hall(): return LG.HK('mot2', LG.LANT)
@still('depth-of-field', 'An apple bowl on a tavern table', 'Everything sharp: the eye has no place to rest', 'Focus on the table, soft background')
def _(g):
    r = SC.shot('tav-close', lambda: SC.tavern(cam_kw=dict(loc=(-.1, -.95, 1.22), target=(.12, 1.05, .9), lens=34)), SC.ALL); x = r['rgb']*6
    if g: z = r['z'][..., 0]; f = 1.72; x = dof(np.minimum(x, 40), np.clip(abs(1/f-1/np.maximum(z, .3))*62, 0, 17), 90)
    return view(x, 1., .06)
@still('bokeh', 'City lights behind a street sign', 'Gaussian blur: lights fade into fog', 'Bokeh: each light becomes a clean disc')
def _(g):
    r = np.random.default_rng(4); x = np.zeros((H, W, 3), np.float32)+np.array([.012, .016, .035]); 
    for _ in range(95): a, b = r.integers(10, W-10), int(np.clip(r.normal(270, 120), 8, H-8)); c = np.array([(1, .55, .2), (1, .8, .5), (.4, .7, 1), (1, .25, .3), (.3, 1, .7)][r.integers(0, 5)]); x[b-3:b+3, a-3:a+3] += c*r.uniform(6, 26)
    k = np.full((H, W), 34.*1.0)
    if g: yy, xx = np.mgrid[-34:35, -34:35]; ker = (np.hypot(xx, yy) < 30).astype(np.float32); ker = ker*(1+.5*(np.hypot(xx, yy) > 26)); ker /= ker.sum(); from scipy.signal import fftconvolve; x = np.stack([fftconvolve(x[..., c], ker, 'same') for c in range(3)], -1)
    else: x = blur(x, 22)
    return draw(agx(np.maximum(x, 0)*3.2), rect(226, 214, 12, 160, '#2b3039')+rect(118, 96, 232, 124, '#0f7a5a', 14)+rect(125, 103, 218, 110, 'none', 10, 1, '#f4f7f2', 4)+txt(234, 148, 'Harbor St', 34, '#f4f7f2', 'middle', 700)+txt(234, 188, 'Ferry terminal 400 m', 17, '#d5eadf', 'middle'))

def road(shift, blur_px=0):
    """A side-scrolling coast road, drawn wide and sampled at an offset."""
    r = np.random.default_rng(3); return ''.join(pine(60+i*118-shift, 232, 96+(i*31 % 40)) for i in range(-3, 9))+''.join(rect(-200+i*64-shift*1.6, 262, 8, 26, '#f3efe6')+rect(-200+i*64-shift*1.6, 266, 8, 6, '#d23b32') for i in range(16))+rect(-300, 272, 1200, 4, '#c9ccd1')
def car(x=128, y=300, spin=0.):
    wh = lambda cx: circ(cx, y+4, 25, '#15171b')+circ(cx, y+4, 15, '#c9ced6')+(''.join(line(cx, y+4, cx+14*math.cos(spin+k*1.257), y+4+14*math.sin(spin+k*1.257), '#5a626e', 4) for k in range(5)))
    return f'<ellipse cx="{x+110}" cy="{y+29}" rx="126" ry="7" fill="#1b1d22" fill-opacity=".5"/><path d="M{x} {y+8}q-4-36 34-42l28-30q8-8 24-8h50q18 0 32 14l24 24q38 4 44 22 4 14 0 22z" fill="#d8322a"/><path d="M{x+44} {y-36}l22-24q6-5 14-5h22v29zM{x+110} {y-65}h24q12 0 20 9l18 20h-62z" fill="#1d2b3a"/><path d="M{x+4} {y-6}h230" stroke="#a11f1a" stroke-width="3"/>'+rect(x+226, y-16, 12, 8, '#fff3c0', 3)+wh(x+52)+wh(x+186)
RB = sky2('#4f9fd6', '#f7e4c0', 360)+'<path d="M0 214q120-16 240-6t236-8v60H0z" fill="#3b86a8"/><path d="M0 226h476v40H0z" fill="#8fa65a"/><rect y="262" width="476" height="100" fill="#4a4e57"/>'
def moving(n, amt, body_=road): return sum(lin(svg(RB+body_(i/n*amt), W, H)[..., :3]) for i in range(n))/n
@still('motion-blur', 'A car at 120 km per hour', 'No blur: the car could be parked', 'Blur along the motion: speed in one frame')
def _(g):
    x = moving(24, 46)+0 if g else moving(1, 0); x = x if not g else x; dash = lambda s: ''.join(rect(-60+i*110-s, 332, 60, 6, '#f1ead6') for i in range(8)); c = [svg(dash(i/16*70 if g else 0)+car(spin=i/16*2.2 if g else 0), W, H) for i in range(16 if g else 1)]; return srgb(sum(mix(x, lin(q[..., :3]), q[..., 3:]) for q in c)/len(c))
@still('per-object-motion-blur', 'Camera tracks a cyclist as a train passes', 'Camera blur only: the fast train stays sharp', 'Per object: the train streaks, the rider is sharp')
def _(g):
    bg = sky2('#a9c3d6', '#e9e2d0', 360)+''.join(rect(i*62-10, 60+(i*47 % 70), 52, 180, ('#8f9dab', '#a3afba', '#7f8f9f')[i % 3])+''.join(rect(i*62-2+(k % 3)*15, 72+(i*47 % 70)+(k//3)*22, 8, 11, '#d9e2ea') for k in range(18)) for i in range(9))
    tr = lambda s: '<g transform="translate(%.1f 0)">' % (-s)+''.join(rect(-420+i*300, 148, 292, 106, '#1f6f5c', 12)+rect(-420+i*300, 206, 292, 12, '#f2c23d')+''.join(rect(-402+i*300+k*46, 164, 32, 32, '#d8ecf2', 4) for k in range(6)) for i in range(4))+'</g>'
    n = 22 if g else 1; x = sum(lin(svg(bg+tr(i/n*130), W, H)[..., :3]) for i in range(n))/n; J = joints(236, 292, 128, dict(lean=42, head=-34, th1=62, sh1=-12, th2=28, sh2=-34, ua1=52, fa1=70, ua2=58, fa2=74)); o = rect(0, 254, 476, 110, '#5d626b')+rect(0, 254, 476, 8, '#8b9099')+''.join(circ(c, 306, 33, 'none', 1, '#15171b', 5)+''.join(line(c, 306, c+31*math.cos(k*.785), 306+31*math.sin(k*.785), '#8a919c', 1) for k in range(8)) for c in (186, 300))+path([(186, 306), (232, 306), (284, 262), (218, 262), (186, 306)], 'none', '#e2572b', 5)+path([(232, 306), (214, 252)], 'none', '#e2572b', 5)+path([(300, 306), (280, 246), (292, 240)], 'none', '#e2572b', 5)+rect(202, 246, 26, 6, '#15171b', 3); J = {k: v+np.array([216-236, 246-J['hip'][1]]) if False else v for k, v in J.items()}; d = np.array([216., 244.])-J['hip']; J = {k: v+d for k, v in J.items()}; J['h1'] = np.array([290., 240.]); J['e1'] = ik2(J['ch'], J['h1'], 22, 22, 1)[0]; J['h2'] = np.array([288., 240.]); J['e2'] = J['e1']; J['f1'] = np.array([240., 318.]); J['k1'] = ik2(J['hip'], J['f1'], 42, 42, -1)[0]; J['f2'] = np.array([224., 294.]); J['k2'] = ik2(J['hip'], J['f2'], 36, 36, -1)[0]
    return draw(srgb(x), o+body(J, 128))
@still('chromatic-aberration', 'A temple view with a game menu', 'Strong, over the text: hurts to read', 'Faint, corners only, drawn under the text')
def _(g):
    ui = rect(22, 214, 190, 122, '#0f141d', 10, .86)+''.join(txt(44, 250+i*30, t, 19, '#fff' if i == 0 else '#b9c3d2', w=700 if i == 0 else 500) for i, t in enumerate(('Continue', 'Load game', 'Settings')))+rect(30, 236, 5, 19, '#f0b429', 2); x = crisp(); return draw(ca(x, 3.), ui) if g else ca(draw(x, ui), 22) if False else np.stack([np.roll(draw(x, ui)[..., c], s, 1) for c, s in ((0, 7), (1, 0), (2, -7))], -1)
@still('vignette', 'A traveler in a sunny yard', 'Black corners: like looking through a pipe', 'Corners 25% darker: you just look at the center')
def _(g): x, y = grid(); r = np.hypot((x-W/2)/(W/2), (y-H/2)/(H/2)); v = 1-.27*smooth(.55, 1.45, r) if g else 1-smooth(.62, 1.02, r); return crisp()*v[..., None]
@still('film-grain', 'A lamp-lit room at night', 'Heavy colored noise over everything', 'Fine gray grain, strongest in the midtones')
def _(g):
    x = view(LG.LAMP()['rgb'], 4); r = np.random.default_rng(1)
    if g: n = blur(r.normal(0, 1, (H, W, 1)).astype(np.float32), .7)*2.2; l = lum(x); return np.clip(x+n*.034*(.25+3*l*(1-l)), 0, 1)
    return np.clip(x+nearest(r.normal(0, .15, (H//3, W//3, 3)), W, H), 0, 1)
@still('lens-distortion', 'A tiled hall seen through a wide lens', 'Strong barrel: straight walls bow like a fishbowl', 'Slight barrel, 2%: a lens, not a mistake')
def _(g):
    import reflections as RF; x = view(RF.HR()['rgb'], 1.7); X, Y = grid(); u, v = (X-W/2)/(W/2), (Y-H/2)/(W/2); k = .02 if g else .42; r2 = u*u+v*v; s = (1+k*r2)/(1+k*(1+(H/W)**2)); return sample(x, u*s*W/2+W/2, v*s*W/2+H/2)
@still('sharpening', 'A brick temple wall, close up', 'Too strong: white halos around every edge', 'Light and contrast-aware: crisp, no halos')
def _(g):
    b = fit(crisp()[150:420, 60:417], W, H); s = blur(b, 2.2 if not g else 1.1); d = b-s
    if g: mx = ndi.maximum_filter(b, (5, 5, 1)); mn = ndi.minimum_filter(b, (5, 5, 1)); return np.clip(np.clip(b+d*1.1, mn, mx), 0, 1)
    return np.clip(b+d*4.2, 0, 1)
@still('focal-length', 'The same traveler, same size on screen', '16 mm, very near: the temple shrinks away', '70 mm, far back: the temple looms behind')
def _(g):
    f = 70 if g else 16; d = 1.75*f/36*476/215; c = dict(loc=(.0, 4.2-d, 1.15), target=(.0, 12, 1.15), lens=f); return view(SC.shot(f'ru-f{f}', lambda: SC.ruins(cam_kw=CAMF['c'])) ['rgb'], 1.2) if False else _fl(f, c)
CAMF = {}
def _fl(f, c):
    b = lambda: SC.ruins(cam_kw=c); return view(SC.shot(f'ru-fl{f}', b)['rgb'], 1.2)
def lut_apply(x, tint_s, tint_h, sat, con):
    l = lum(x); x = np.clip((x-.5)*con+.5, 0, 1); x = l+(x-l)*sat; return np.clip(x+np.array(tint_s)*(1-l)**2+np.array(tint_h)*l**2, 0, 1)
@still('color-lut', 'A cabin by a lake, one LUT over the frame', 'LUT at 100%: greens gone, skin and wood too', 'LUT at 40%: teal shadows, colors still true')
def _(g):
    x = view(LG.shot('val-gold', lambda: LG.valley(elev=9, rot=-105, strength=.3, cam_kw=dict(loc=(6, -12, 7), target=(-2, 30, 2), lens=28)))['rgb'], .5) if False else view(SC.shot('t-valley', lambda: SC.valley())['rgb'], 1.); y = lut_apply(x, (-.10, .05, .16), (.16, .04, -.14), .35, 1.5); return mix(x, y, .4 if g else 1.)
@still('white-balance', 'A candle-lit tavern', 'Set to daylight 6,500 K: orange over everything', 'Set to 3,200 K: whites near white, still warm')
def _(g): x = LG.LAMP()['rgb']*4; return view(x*np.array([.62, 1.0, 1.95]) if g else x, 2.4)
@still('post-process-order', 'Where each effect runs in the frame', 'Bloom after tone mapping: nothing left to glow', 'Linear HDR effects first, display effects last')
def _(g):
    L = ['Tone mapping', 'Bloom', 'Motion blur', 'Film grain', 'Anti-aliasing', 'Color LUT'] if not g else ['Anti-aliasing', 'Motion blur', 'Bloom', 'Tone mapping', 'Color LUT', 'Film grain']; hd = {'Bloom', 'Motion blur', 'Anti-aliasing'}; o = rect(0, 0, 476, 360, '#12161f'); seen = False
    for i, n in enumerate(L):
        y = 20+i*56; ok = (n not in hd) or not seen; seen |= n == 'Tone mapping'; c = '#e0a13a' if n == 'Tone mapping' else '#2f7fd6' if n in hd else '#6a5acd'; bad = (n in hd and not ok) or (not g and n == 'Film grain'); o += rect(96, y, 300, 42, c, 9, 1, '#ff5a4f' if bad else None, 4)+txt(246, y+28, n, 19, '#fff', 'middle')+(arrow(246, y+43, 246, y+55, '#8793a5', 2) if i < 5 else '')+(txt(410, y+28, 'late' if n in hd else 'early', 16, '#ff8a80') if bad else '')
    return svg(o+(line(76, 24, 76, 176, '#5fb4ff', 4)+f'<text transform="translate(60 104) rotate(-90)" font-size="15" font-weight="600" fill="#5fb4ff" text-anchor="middle">HDR light</text>'+line(76, 246, 76, 340, '#a99cff', 4)+f'<text transform="translate(60 292) rotate(-90)" font-size="15" font-weight="600" fill="#a99cff" text-anchor="middle">Display</text>' if g else ''), W, H)[..., :3]

def forge():
    """A white-hot sword on an anvil, with sparks. The light spans many stops."""
    from scenes import reset, box, cyl, ball, mesh, mat, metal, stone, wood, glow, light, cam, torus, nz
    import math, random
    reset('#1a2438', .22); r = random.Random(6); st = mat('#4b4e54', .38, metal=1.); wl = stone('#3d3a3a', '#6b6460', 1.4)
    box((0, 2.2, 1.6), (9, .2, 4.4), wl, bevel=0); box((0, 0, -.05), (9, 8, .1), stone('#2f2b29', '#57504a'), bevel=0); cyl((0, 0, .26), .46, .52, wood('#3a2415', '#6e4a2c', axis=2), 48)
    box((0, 0, .60), (.72, .44, .16), st, bevel=.03); box((0, 0, .76), (.44, .28, .22), st, bevel=.03); box((.06, 0, .96), (1.10, .40, .20), st, bevel=.025); ball((-.62, 0, .99), .15, st, 48, (2.1, 1.0, .62))
    def hot(g):
        x = g('ShaderNodeSeparateXYZ', {0: g('ShaderNodeTexCoord').outputs['Object']}).outputs[0]; return g.ramp(g.math('ADD', x, g.math('MULTIPLY', nz(g, 9, 3), .16)), (.18, '#ffd9a0'), (.40, '#ff9a3a'), (.66, '#ff3a08'), (.92, '#3a0802'))
    def blade():
        m = mat('#1a1513', .5); t = m.node_tree; p = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); from b3d import N; g = N(t); h = hot(g); t.links.new(h.outputs[0] if hasattr(h, 'outputs') else h, p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 26; return m
    L, w = 1.45, .075; P = [(-L, 0, 0), (-L+.22, -w, 0), (.95, -w, 0), (.95, w, 0), (-L+.22, w, 0)]; V = P+[(-L+.22, 0, .022), (.95, 0, .022)]; o = mesh(V, [(0, 1, 5), (1, 2, 6, 5), (0, 5, 4), (5, 6, 3, 4), (2, 3, 6), (0, 4, 3, 2, 1)], blade()); o.location = (.25, 0, 1.075); o.rotation_euler = (0, 0, .16)
    a = .16; c = (.25+1.02*math.cos(a), 1.02*math.sin(a), 1.085); box(c, (.07, .42, .07), metal('#b08a4a', .3), rot=(0, 0, a), bevel=.015); cyl((.25+1.27*math.cos(a), 1.27*math.sin(a), 1.085), .038, .42, mat('#3a1f14', .8), 24, rot=(0, math.pi/2, a)); ball((.25+1.51*math.cos(a), 1.51*math.sin(a), 1.085), .065, metal('#b08a4a', .3), 24)
    sp = glow('#ffb050', 60); q = glow('#ff6a18', 22)
    for _ in range(90): an = r.uniform(.1, 3.0); d = abs(r.gauss(0, .55))+.08; z = 1.1+d*math.sin(an)*1.15-.45*d*d; ball((-.35+d*math.cos(an)*1.35, r.uniform(-.35, .25), max(.03, z)), r.uniform(.004, .013), sp if r.random() < .5 else q, 8)
    light('AREA', (-.35, -.1, 1.6), (-.3, .6, .6), 46, '#ff7a2a', .5); light('AREA', (-.3, -.9, 1.35), (.0, 0, .8), 22, '#ff8a3a', .4); light('AREA', (3.4, -2.2, 3.4), (0, 0, .8), 90, '#7fa4ff', 1.2); cam((-.35, -4.2, 1.75), (.0, 0, .98), 50)
@still('aces-tone-mapping', 'A blacksmith pulls a sword from the fire', 'Reinhard: nothing clips, but all of it looks gray', 'ACES: deep blacks, rich glow, white-hot core')
def _(g):
    import scenes; x = bloom(scenes.shot('forge-sword', forge, spp=64)['rgb'], .06)*1.9; return aces(x, .75) if g else srgb(x/(1+x))
