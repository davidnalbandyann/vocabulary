from flat import *
from scipy.spatial import cKDTree
GR = ('#4f7a34', '#66913f', '#86ab4d', '#a3bd5c')
def leaf(x, y, s, a, c, vein=None): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f}) scale({s:.3f})"><path d="M0 0C16-12 42-14 62 0C42 14 16 12 0 0Z" fill="{c}"/>' + (f'<path d="M0 0H58M14 0l10-8M14 0l10 8M28 0l10-8M28 0l10 8M42 0l7-5M42 0l7 5" stroke="{vein}" stroke-width="1.4" fill="none"/>' if vein else '') + '</g>'

@anim('vertex-wind', 'A tree and tall grass in a steady breeze', 'Whole tree tilts like a sign on a hinge', 'Trunk leans, branches sway, leaves flutter', dur=3.6, fps=10, colors=56)
def _(g, t):
    w = 2*np.pi*t/3.6; r = np.random.default_rng(4); o = sky2()+'<path d="M0 232q130-34 260-12t216-14v94H0z" fill="#8fae5d"/>'; X, Y = 238, 238; body_ = ''; tl = 9*np.sin(w)
    bend = lambda x, y, ph=0: ((x+((Y-y)/190)**2*(17+11*np.sin(w)) + (1.6+min(abs(x-X)/90, 1)*4.5)*np.sin(2*w+ph)*((Y-y)/190), y+min(abs(x-X)/90, 1)*4*np.sin(2*w+ph+1))) if g else (x, y)
    T = [bend(X, Y-k*12) for k in range(12)]; body_ += path([(a-9+k*.55, b) for k, (a, b) in enumerate(T)]+[(a+9-k*.55, b) for k, (a, b) in list(enumerate(T))[::-1]], '#5a4130')
    for i in range(9): a = -2.85+i*.32; ph = i*1.3; e = bend(X+math.cos(a)*78, Y-108+math.sin(a)*62, ph); m = bend(X, Y-78-i % 3*12); body_ += line(*m, *e, '#5a4130', 4)
    for k, c in enumerate(('#3f6b33', '#568541', '#76a552')):
        for i in range(70): a, q = r.uniform(0, 6.28), r.random()**.55; x, y = X+math.cos(a)*q*92-k*5, Y-132+math.sin(a)*q*62-k*7; ph = math.floor((a+3.2)/.5)*1.3; p = bend(x, y, ph); f = (13*np.sin(4*w+i*2.4) if g else 0); body_ += leaf(*p, .42, r.uniform(0, 360)+f, c)
    o += f'<g transform="rotate({0 if g else tl:.2f} {X} {Y})">{body_}</g>'
    for x, k in zip(r.uniform(-8, 484, 130), r.random(130)): h = 22+k*26; b = (h*(.34+.2*np.sin(w-x/70)+.05*np.sin(3*w+x)) if g else math.tan(math.radians(tl))*h); o += f'<g fill="{GR[int(k*3.99)]}">'+blade(x, 246+k*58, h, b)+'</g>'
    return svg(o, W, 450)[..., :3]

@anim('pivot-painter', 'A palm in the wind, seen from the front', 'One pivot: the crown slides as a single piece', 'Pivot painter: every frond hinges on its own', dur=3.6, fps=10, colors=56)
def _(g, t):
    w = 2*np.pi*t/3.6; o = sky2('#4aa3c9', '#f8e6bb')+'<rect y="214" width="476" height="30" fill="#2b8ca3"/><path d="M0 244q220-22 476 4v60H0z" fill="#e8cf96"/>'; lean = 9*np.sin(w); cx, cy = 238+30+lean, 112
    o += path([(238+30*(k/12)**2+lean*(k/12)**2-8+k*.25, 262-k*12.5) for k in range(13)]+[(238+30*(k/12)**2+lean*(k/12)**2+8-k*.25, 262-k*12.5) for k in range(12, -1, -1)], '#8a6a45')
    for j, a in enumerate((-172, -148, -122, -95, -66, -38, -12, 14, 166)):
        ph = j*1.7; d = (8*np.sin(w+ph)+4*np.sin(2*w+ph*2)) if g else 0; c = ('#2f7a4a', '#3f9458', '#56a862')[j % 3]; P = []; A = math.radians(a+d); L = 112; dr = 1 if math.cos(A) > 0 else -1
        x, y, ang = cx+(0 if g else 7*np.sin(2*w)), cy, A
        for k in range(15): P.append((x, y, ang)); x += math.cos(ang)*L/14; y += math.sin(ang)*L/14; ang += dr*(.085+(.02*np.sin(2*w+ph-k*.25) if g else 0))
        o += path([(p[0], p[1]) for p in P], 'none', '#2a5f3a', 3)
        for k, (x, y, q) in enumerate(P[1:]):
            l = 30*math.sin(math.pi*(k+2)/17)
            for s in (-1, 1): o += path([(x, y), (x+math.cos(q+s*.9)*l, y+math.sin(q+s*.9)*l+l*.25), (x+math.cos(q)*7, y+math.sin(q)*7)], c)
    for dx, dy in ((-9, 5), (8, 7), (0, 10)): o += circ(cx+dx, cy+dy, 8, '#5b3d22')
    return svg(o, W, 450)[..., :3]

def field(X, hs, bend, colr, ys, seed=1):
    o = ''; r = np.random.default_rng(seed)
    for i in np.argsort(ys): o += f'<g fill="{colr[i]}">'+blade(X[i], ys[i], hs[i], bend[i], 1.6+hs[i]*.03)+'</g>'
    return o
@still('grass-clumping', 'A meadow made of 2,600 blades', 'Even random blades: a green carpet', 'Clumps: tufts share height, color, and lean')
def _(g):
    r = np.random.default_rng(3); n = 2600; X = r.uniform(-14, 490, n); d = r.random(n)**1.25; Y = 158+d*218; s = .32+d*1.05; hs = 38*s*r.uniform(.85, 1.15, n); b = hs*r.normal(.12, .16, n); C = [GR[1]]*n
    if g:
        c = np.stack([r.uniform(-20, 496, 170), 150+r.random(170)**1.25*230], 1); q, k = cKDTree(c*[1, 2.2]).query(np.stack([X, Y*2.2], 1)); hh = r.uniform(.45, 1.75, 170)[k]; ln = r.normal(.1, .3, 170)[k]; cc = r.integers(0, 5, 170)[k]; pull = .38; ox = X-c[k, 0]; X = X-ox*pull; hs = hs*hh*np.clip(1.2-q/40, .45, 1.2); b = hs*(ln+ox/60+r.normal(0, .06, n)); P = ('#4a7233', '#5f8b3b', '#7ba347', '#9bb255', '#b9b565'); C = [P[i] for i in cc]
    o = sky2('#8fbbdc', '#f4ead0', 360)+'<path d="M0 158q120-40 210-14t266-22v240H0z" fill="#7d9b66"/><path d="M0 172q200-26 476-8v200H0z" fill="#3f5f2c"/>'+pine(60, 160, 60, '#5f8069', '#4e6e5a')+pine(92, 158, 44, '#5f8069', '#4e6e5a')+pine(398, 148, 52, '#5f8069', '#4e6e5a')
    return svg(o+field(X, hs, b, C, Y), W, H)[..., :3]

@anim('grass-interaction', 'A fox trotting through tall grass', 'Blades poke straight through the fox', 'Blades push aside, then rise behind it', dur=3.2, fps=10, colors=48)
def _(g, t):
    r = np.random.default_rng(6); T = 3.2; fx = -70+(t/T)*620; o = sky2('#e9b872', '#f8e7c2')+'<path d="M0 150q200-34 476-6v160H0z" fill="#8a9a4c"/>'; w = 2*np.pi*t/T; n = 230; X = r.uniform(-10, 486, n); k = r.random(n); Y = 178+k*126; hs = 46+k*34; o2 = ''
    leg = lambda x, p: line(x, 214, x+13*math.sin(w*4+p), 244, '#4a2415', 7)
    fox = f'<g transform="translate({fx:.1f} {2*math.sin(w*8):.1f})">{leg(-30, 0)}{leg(-20, 3.1)}{leg(26, 1.6)}{leg(34, 4.7)}<path d="M-44 200Q-86 190-104 {206+6*math.sin(w*4):.1f}Q-84 222-42 212Z" fill="#d9682b"/><path d="M-104 {206+6*math.sin(w*4):.1f}q10-7 18-6l-2 12z" fill="#fff3e2"/><ellipse cx="-4" cy="204" rx="46" ry="19" fill="#d9682b"/><path d="M26 200L46 176L54 160L62 172L70 160L72 178L92 190Q74 202 56 204Z" fill="#e47a37"/><path d="M92 190Q74 202 58 203L66 192Z" fill="#fff3e2"/><circle cx="70" cy="183" r="2.6" fill="#1c1009"/><circle cx="91" cy="190" r="2.6" fill="#1c1009"/></g>'
    dx = X-fx; near = np.exp(-(dx/48)**2); trail = np.where(dx < 0, np.exp(dx/90), 0)*(1-near); base = hs*(.12+.08*np.sin(w*2-X/60)); push = np.sign(dx+.01)*near*hs*1.15 if g else 0; b = base+push-(trail*hs*.55 if g else 0); hh = hs*(1-(.52*near+.3*trail)) if g else hs
    done = False
    for i in np.argsort(Y):
        if not done and Y[i] > 236: o2 += fox; done = True
        o2 += f'<g fill="{("#6d7f35", "#8b983f", "#a9ab4f", "#c4b860")[int(k[i]*3.99)] if i % 3 else "#5d7030"}">'+blade(X[i], Y[i], hh[i], b[i], 5)+'</g>'
    return svg(o+o2, W, 450)[..., :3]

@still('octahedral-impostor', 'Far pines, seen as the camera flies overhead', 'One flat card: from above it is a thin sliver', 'Octahedral impostor: a stored view per angle')
def _(g):
    r = np.random.default_rng(8); o = rect(0, 0, 476, 360, '#7f9a55')+''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{q*60:.0f}" ry="{q*38:.0f}" fill="{c}" fill-opacity=".5"/>' for x, y, q, c in zip(r.uniform(0, 476, 60), r.uniform(0, 360, 60), r.random(60), ['#8dab60', '#6f8a4b', '#a0b26a']*20))
    P = sorted([(x+r.uniform(-14, 14), y+r.uniform(-10, 10)) for y in range(30, 370, 56) for x in range(24, 480, 62)], key=lambda p: p[1])
    for x, y in P:
        if x > 330 and y < 122: continue
        s = r.uniform(.85, 1.15)*24; o += f'<ellipse cx="{x+13:.1f}" cy="{y+9:.1f}" rx="{s*1.0:.1f}" ry="{s*.7:.1f}" fill="#33441f" fill-opacity=".45"/>'
        if g:
            for k in range(5): q = s*(1-k*.19); n = 12; yy = y-k*4.6; o += path([(x+math.cos(a)*q*(1 if i % 2 else .72), yy+math.sin(a)*q*.86*(1 if i % 2 else .72)) for i in range(n*2) for a in [math.pi*i/n+k*.4]], ('#234a31', '#2c593a', '#376a45', '#447c50', '#5a925f')[k])
        else: o += path([(x-s, y+1.5), (x+s, y-3), (x+s, y-1), (x-s, y+4)], '#2f5f3e')
    o += rect(334, 12, 130, 104, '#111820', 8, .92)+txt(399, 32, '1 stored view' if not g else '64 stored views', 14, a='middle')
    if g: o += ''.join(rect(355+i*11, 40+j*9, 10, 8, f'hsl({140+i*3},{34+j*2}%,{24+j*3+i}%)') for i in range(8) for j in range(8))
    else: o += rect(377, 40, 44, 66, '#22303a')+pine(399, 102, 60)
    return svg(o, W, H)[..., :3]

@still('foliage-translucency', 'Leaves with the sun behind them', 'Opaque leaves: dark cutouts against the sun', 'Translucency: sun glows yellow-green through')
def _(g):
    r = np.random.default_rng(2); im = svg(f'<defs><radialGradient id="q" cx=".68" cy=".22" r=".95"><stop stop-color="#fff6d2"/><stop offset=".25" stop-color="#e9dd9d"/><stop offset="1" stop-color="#5a7a4e"/></radialGradient></defs><rect width="476" height="360" fill="url(#q)"/>'+''.join(circ(x, y, q*26+6, '#dfe8a8', .22) for x, y, q in zip(r.uniform(0, 476, 40), r.uniform(0, 360, 40), r.random(40))), W, H)[..., :3]; im = blur(im, 6); o = '<path d="M-10 60Q150 90 250 190T486 300" stroke="#2b1d12" stroke-width="7" fill="none"/>'; L = []
    for i in range(30): u = i/29; x, y = -10+u*496, 60+u*u*140+u*100; L.append((x, y, r.uniform(1.0, 1.75), r.uniform(20, 150) if i % 2 else r.uniform(-120, -10), r.random()))
    for x, y, s, a, k in L:
        if g: sh = 1-min(math.hypot(x-324, y-80)/420, 1); c = f'hsl({68+(1-sh)*26:.0f},{70+sh*18:.0f}%,{34+sh*24+k*7:.0f}%)'; v = '#5f7d1c'
        else: c = f'hsl(112,26%,{13+k*6:.0f}%)'; v = '#141d11'
        o += leaf(x, y, s, a, c, v)
    return np.clip(bloom(draw(im, o), .12, .85), 0, 1)

def canopy(n=3, seed=3):
    r = np.random.default_rng(seed); return ''.join(leaf(x, y, .55, a, '#fff') for x, y, a in zip(r.uniform(-30, 476, n), r.uniform(-20, 380, n), r.uniform(0, 360, n)))
@still('alpha-to-coverage', 'Leaves against a bright sky, zoomed in', 'Alpha test: every edge pixel is on or off', 'Alpha to coverage: 4 samples soften the edge')
def _(g):
    m = svg(canopy(150), W, H)[..., 3]; a = m.reshape(H//6, 6, W//6, 6).mean((1, 3)); a = np.round(a*4)/4 if g else (a > .5).astype(np.float32); a = nearest(a[..., None], W, H); n = nearest(noise(H//6, W//6, 9, 1, 2)[..., None], W, H); return mix(np.array([.80, .89, .96]), np.array([.16, .32, .14])*(.7+.7*n), a)

BAY = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]])/16+1/32
@anim('dithered-lod-transition', 'A cart that switches to its far version', 'Hard switch: the cart pops in one frame', 'Dithered: pixels swap over a quarter second', dur=2.4, fps=15)
def _(g, t):
    def cart(full):
        s = rect(150, 128, 180, 62, '#8a5a34', 4 if full else 0)+(''.join(line(150, 128+k*15.5, 330, 128+k*15.5, '#5f3b20', 2) for k in range(1, 4))+''.join(rect(156+i*32, 104, 7, 30, '#6b4326') for i in range(6))+''.join(circ(168+i*24, 116-(i % 2)*7, 15, ('#d9a441', '#c98c31')[i % 2]) for i in range(7))+line(330, 176, 396, 206, '#5f3b20', 7) if full else rect(154, 104, 172, 26, '#c98c31')+path([(330, 172), (396, 202), (396, 208), (330, 182)], '#5f3b20'))
        for cx in (190, 292): n = 40 if full else 6; s += path([(cx+34*math.cos(2*math.pi*k/n), 206+34*math.sin(2*math.pi*k/n)) for k in range(n)]+[(cx+34, 206)], 'none' if full else '#6b4326', '#4a2d18', 8)+(''.join(line(cx, 206, cx+30*math.cos(k*math.pi/4), 206+30*math.sin(k*math.pi/4), '#5f3b20', 4) for k in range(8))+circ(cx, 206, 7, '#3b2412') if full else '')
        return svg(s, W, 450)
    bg = svg(sky2()+'<path d="M0 226q240-20 476 4v80H0z" fill="#8fa65a"/><ellipse cx="240" cy="242" rx="120" ry="9" fill="#5c7036"/>', W, 450)[..., :3]; q = np.clip((t-.55)/.55, 0, 1)-np.clip((t-1.75)/.55, 0, 1) if g else float(.8 <= t < 2.0); y, x = np.mgrid[0:450, 0:W]; m = (BAY[(y//3) % 4, (x//3) % 4] < q)[..., None]; return np.where(m, over(bg, cart(False)), over(bg, cart(True)))

def poisson(n, d, seed, w=476, h=360):
    r = np.random.default_rng(seed); P = []
    for _ in range(9000):
        p = (r.uniform(0, w), r.uniform(0, h))
        if all((p[0]-a)**2+(p[1]-b)**2 > d*d for a, b in P): P.append(p)
        if len(P) >= n: break
    return P
def top(x, y, s, k=0): return f'<ellipse cx="{x+s*.35:.1f}" cy="{y+s*.4:.1f}" rx="{s}" ry="{s*.9:.1f}" fill="#2a3a1c" fill-opacity=".4"/>'+''.join(circ(x+math.cos(a+k)*s*.42, y+math.sin(a+k)*s*.42, s*.6, c) for a, c in ((0, '#3b6a35'), (1.3, '#437540'), (2.5, '#3b6a35'), (3.8, '#4d8247'), (5, '#437540')))+circ(x-s*.18, y-s*.2, s*.42, '#6a9c55')
@still('poisson-disk-scattering', 'The same 95 trees on a map', 'Pure random: trees overlap and leave holes', 'Poisson disk: random, but never too close')
def _(g):
    r = np.random.default_rng(12); o = rect(0, 0, 476, 360, '#8ba65c')+''.join(f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{q*70+20:.0f}" ry="{q*40+14:.0f}" fill="{c}" fill-opacity=".45"/>' for x, y, q, c in zip(r.uniform(0, 476, 50), r.uniform(0, 360, 50), r.random(50), ['#97b266', '#7c974f']*25)); P = poisson(95, 34, 5) if g else [(r.uniform(0, 476), r.uniform(0, 360)) for _ in range(95)]
    for i, (x, y) in enumerate(sorted(P, key=lambda p: p[1])): o += top(x, y, 13+(i*7 % 5), i)
    return svg(o, W, H)[..., :3]

def hmap(): x, y = np.meshgrid(np.linspace(0, 1, W), np.linspace(0, 1, H)); z = noise(H, W, 210, 14, 6)*.9+.75*np.exp(-((x-.68)**2+(y-.3)**2)*9)-.32*np.exp(-((x-.12)**2+(y-.85)**2)*7); return (z-z.min())/(z.max()-z.min())
def terrain(rules, trees):
    z = hmap(); gy, gx = np.gradient(ndi.gaussian_filter(z, 1.5)*150); sl = np.hypot(gx, gy); sh = np.clip(.72-.55*(gx*.7+gy*.7), .25, 1.4)[..., None]; n = noise(H, W, 8, 2, 3)-.5; C = lambda *c: np.array(c, float)/255
    if rules: im = mix(C(214, 193, 139), C(116, 146, 74), smooth(.25, .29, z+n*.03)[..., None]); im = mix(im, C(122, 112, 100), smooth(.5, .75, sl+n*.25)[..., None]); im = mix(im, C(240, 244, 248), (smooth(.68, .74, z+n*.09)*(1-smooth(.8, 1.1, sl)))[..., None])
    else: im = np.broadcast_to(C(116, 146, 74), (H, W, 3)).copy()
    im = im*sh*(1+n[..., None]*.18); wa = z < .215; im[wa] = (C(52, 116, 146)*(.75+z[wa, None]*1.6)); return np.clip(im, 0, 1), z, sl
@still('biome-rules', 'An island valley seen from above', 'Trees anywhere: on cliffs, snow, and beach', 'Rules: forest on mild slopes, none on snow')
def _(g):
    im, z, sl = terrain(True, 0); P = poisson(900, 11, 4) ; o = ''; k = 0
    for i, (x, y) in enumerate(sorted(P, key=lambda p: p[1])):
        a, b = min(int(x*1.5), W-1), min(int(y*1.5), H-1); q = z[b, a]
        if q < .23: continue
        if g and not (.31 < q < .64 and sl[b, a] < .56): continue
        if not g and i % 2: continue
        s = 5.4 if g else 5.6; pal = q > .5 and g; o += circ(x+2.4, y+2.6, s, '#1c2a14', .45)+circ(x, y, s, '#2b5038' if pal else '#3a6a34')+circ(x-1.5, y-1.8, s*.5, '#4b7a55' if pal else '#639a4c')
    return draw(im, o)

@still('ground-cover', 'The foot of an old oak', 'Tree on bare grass: stands like a chess piece', 'Ground cover: roots, leaves, ferns, mushrooms')
def _(g):
    r = np.random.default_rng(5); o = sky2('#9cb98d', '#e6e6bd', 360)+''.join(f'<rect x="{x}" width="{w}" height="250" fill="#86a07a" fill-opacity=".55"/>' for x, w in ((20, 16), (84, 24), (360, 20), (430, 30), (140, 12)))+'<path d="M0 236q240-20 476 0v130H0z" fill="#6f8c42"/>'
    for x, k in zip(r.uniform(-5, 480, 700), r.random(700)): o += f'<g fill="{GR[int(k*2.9)]}">'+blade(x, 244+k*118, 8+k*10, r.normal(0, 4), 1.6)+'</g>'
    bark = ''.join(path([(204+i*12+3*math.sin(j*1.3+i), 250-j*22) for j in range(12)], 'none', '#3d2b1e', 2.4) for i in range(6))
    if g: o += '<path d="M196 262Q150 268 104 292Q150 286 190 288Q168 300 158 322Q196 296 226 290Q240 306 262 320Q258 300 272 284Q320 288 372 304Q324 270 284 258Z" fill="#5d4532"/>'
    o += '<path d="M192 -5h92Q276 130 280 200Q284 246 300 272Q240 286 178 272Q192 246 196 200Q200 130 192-5Z" fill="#5d4532"/><path d="M252-5h32Q276 130 280 200Q284 246 300 272Q276 278 256 279Q262 150 252-5Z" fill="#4a3626"/>'+bark
    if g:
        for i in range(150): a = r.normal(238, 84); y = 268+r.random()*70; o += leaf(a, y, r.uniform(.14, .26), r.uniform(0, 360), ('#a8622a', '#c98b3a', '#8a4a22', '#b5a04a')[i % 4])
        for fx, fy, s in ((132, 304, 1.), (344, 308, 1.15), (386, 330, .9), (96, 338, .9)):
            for a in range(-80, 81, 23): o += f'<g transform="translate({fx} {fy}) rotate({a}) scale({s})">'+''.join(path([(0, -k*6), (q*(17-k*1.7), -k*6-7), (0, -k*6-5)], '#3f7a3a' if a % 2 else '#4f9147') for k in range(1, 9) for q in (-1, 1))+'</g>'
        for x, y, s in ((206, 304, 1.), (222, 312, .7), (194, 314, .6), (288, 300, .8)): o += rect(x-3*s, y-12*s, 6*s, 14*s, '#f3e6cd', 2)+f'<path d="M{x-12*s} {y-10*s}Q{x} {y-30*s} {x+12*s} {y-10*s}Z" fill="#c8402f"/>'+circ(x-3*s, y-17*s, 2*s, '#fff')+circ(x+4*s, y-14*s, 1.5*s, '#fff')
        for x, k in zip(r.normal(238, 120, 90), r.random(90)): o += f'<g fill="{GR[int(k*3.9)]}">'+blade(x, 284+k*66, 20+k*18, r.normal(0, 9), 2.4)+'</g>' if abs(x-238) > 45 else ''
    return svg(o, W, H)[..., :3]

def rock(x, y, s, seed=0):
    r = np.random.default_rng(seed); n = 9; A = [math.pi*2*i/n+r.uniform(-.2, .2) for i in range(n)]; R = [s*r.uniform(.8, 1.1) for _ in A]; P = [(x+math.cos(a)*q, y+math.sin(a)*q*.72) for a, q in zip(A, R)]; c = (x-s*.18, y-s*.28); o = f'<ellipse cx="{x+s*.25:.1f}" cy="{y+s*.5:.1f}" rx="{s*1.15:.1f}" ry="{s*.38:.1f}" fill="#2a2116" fill-opacity=".4"/>'
    for i in range(n): m = (A[i]+.3); l = 48+22*(-math.sin(m)*.8-math.cos(m)*.5); o += path([c, P[i], P[(i+1) % n]], f'hsl(32,9%,{l:.0f}%)', f'hsl(32,9%,{l:.0f}%)', .6)
    return o
@still('debris-scattering', 'Rocks below a desert cliff', 'Same-size rocks, evenly spread: a rock garden', 'Clusters: a few big, many small, near the cliff')
def _(g):
    r = np.random.default_rng(21); o = sky2('#7fb2d6', '#f6e2bd', 360)+'<path d="M-5 40L70 24L118 52L170 44L212 96L236 180L262 226L-5 232Z" fill="#b5764a"/><path d="M-5 104L80 92L150 112L232 172L240 190L150 140L80 120L-5 134Z" fill="#9a5f3b"/><path d="M118 52L170 44L212 96L236 180L262 226L170 228L150 120Z" fill="#8d5434"/><path d="M0 222Q240 204 476 226V360H0z" fill="#dcb27c"/>'+''.join(f'<path d="M{x:.0f} {y:.0f}q40-9 90 0" stroke="#c99c66" stroke-width="2" fill="none"/>' for x, y in zip(r.uniform(-20, 440, 26), r.uniform(240, 356, 26))); P = []
    if g:
        for cx, cy, s in ((150, 252, 34), (258, 284, 22), (74, 306, 26), (392, 322, 11)):
            P.append((cx, cy, s))
            for _ in range(int(9+s*.9)): a, d = r.uniform(0, 6.28), s*(1.05+r.exponential(.75)); P.append((cx+math.cos(a)*d*1.35, cy+math.sin(a)*d*.5+s*.45, s*r.uniform(.08, .42)*(1 if d < s*2 else .5)))
    else: P = [(34+i*68+(j % 2)*26, 250+j*34, 11.5) for j in range(4) for i in range(7)]
    for i, (x, y, s) in enumerate(sorted(P, key=lambda p: p[1])): o += rock(x, max(y, 232), s, i)
    return svg(o, W, H)[..., :3]

@still('terrain-blending', 'A boulder half buried in moss', 'Hard line where the rock mesh cuts the ground', 'Blend: ground color and moss climb the rock')
def _(g):
    x, y = grid(); X, Y = x/1.5, y/1.5; n = noise(H, W, 26, 3, 5); f = noise(H, W, 5, 4, 3); gd = mix(np.array([.20, .28, .11]), np.array([.43, .52, .22]), np.clip(f*1.3-.15, 0, 1)[..., None])*(.75+.5*n[..., None])*np.clip(.65+(Y-190)/420, .5, 1.1)[..., None]; bg = mix(np.array([.55, .66, .62]), np.array([.80, .84, .72]), np.clip(Y/190, 0, 1)[..., None]); hz = 190+4*np.sin(X/40); im = mix(bg, gd, smooth(-3, 3, Y-hz)[..., None])
    ang = np.arctan2((Y-250)*1.15, X-238); R = 134+16*np.sin(ang*3+1)+9*np.sin(ang*5)+5*np.sin(ang*11+2); d = np.hypot(X-238, (Y-250)*1.15); base = 274+10*np.sin(X/38)+4*np.sin(X/11); inside = smooth(1.2, -1.2, d-R)*smooth(1.2, -1.2, Y-base); nz_ = np.sqrt(np.clip(1-(d/R)**2, 0, 1)); hh = noise(H, W, 60, 8, 6); gy, gx = np.gradient(hh*70+nz_*110); sh = np.clip(.62-.34*(gx*.7+gy), .2, 1.15); rk = np.array([.60, .57, .53])*(.72+.5*noise(H, W, 14, 9, 4))[..., None]*sh[..., None]
    sd = np.exp(-(np.maximum(Y-base, 0)/16)**2)*smooth(150, 100, abs(X-238-12))*smooth(-1, 1, Y-base); im = im*(1-.55*sd[..., None]) if not g else im*(1-.3*sd[..., None])
    if g: k = smooth(-.12, .16, (Y-base+58)/110+(n-.5)*1.25+(f-.5)*.5); rk = mix(rk, mix(np.array([.20, .28, .11]), np.array([.46, .55, .24]), np.clip(f*1.3-.1, 0, 1)[..., None])*(.55+.6*sh[..., None]), k[..., None]*.96)
    im = mix(im, rk, inside[..., None]); o = ''
    if g:
        r = np.random.default_rng(2); o = ''.join(f'<g fill="{GR[i % 3]}">'+blade(a, 274+10*math.sin(a/38)+4*math.sin(a/11)+r.uniform(0, 8), r.uniform(9, 24), r.normal(0, 5), 1.8)+'</g>' for i, a in enumerate(r.uniform(100, 376, 150)))
    return draw(np.clip(im, 0, 1), o)

@still('landscape-layers', 'A mountain valley from above', 'One grass layer over peaks and shore', 'Layers by height and slope: sand, rock, snow')
def _(g): return terrain(g, 0)[0]

@still('alpha-test-coverage', 'The same tree at 5, 40, and 120 meters', 'Plain mipmaps: far leaves vanish, tree goes bald', 'Preserved coverage: the crown stays full')
def _(g):
    r = np.random.default_rng(9); L = ''.join(leaf(x, y, .15, a, '#fff') for x, y, a in [(110+math.cos(q)*k*84, 98+math.sin(q)*k*70, r.uniform(0, 360)) for q, k in zip(r.uniform(0, 6.28, 230), r.random(230)**.5)]); m = svg(L, 672, 672, vw=224)[..., 3]; o = svg(sky2('#a9cbe4', '#f3ead2', 360)+'<path d="M0 262q240-14 476 0v100H0z" fill="#92aa5c"/>', W, H)[..., :3]; base = (m > .5).mean(); x0 = (4, 206, 350); sc = (208, 158, 124)
    for i, l in enumerate((1, 16, 32)):
        a = m.reshape(672//l, l, 672//l, l).mean((1, 3)); th = .5 if (not g or l == 1) else np.quantile(a, 1-base); a = (a >= max(th, 1e-3)).astype(np.float32); s = int(sc[i]*1.5); a = nearest(a[..., None], s, s); X, Y = int(x0[i]*1.5), int(276*1.5)-s; tr = svg(f'<path d="M104 224Q110 150 106 110L60 70L108 104L112 50L116 104L166 74L118 114Q116 150 124 224Z" fill="#5a4130"/>', s, s, vw=224); p = o[Y:Y+s, X:X+s]; p[:] = over(p, tr); n = nearest(noise(56, 56, 7, 3, 2)[..., None], s, s); p[:] = mix(p, np.array([.25, .44, .18])*(.6+.8*n), a)
    return draw(o, ''.join(tag(x, 300, t, anchor='middle') for x, t in ((108, '5 m'), (285, '40 m, zoomed'), (412, '120 m, zoomed'))))

@still('foliage-normals', 'A round bush in evening sun', 'Leaf card normals: random light and dark flakes', 'Sphere normals: one soft, round volume')
def _(g):
    r = np.random.default_rng(7); L = []; im = sky2('#8fb0cc', '#f6dcb0', 360)+'<path d="M0 266q240-16 476 0v100H0z" fill="#87994f"/><ellipse cx="262" cy="304" rx="160" ry="16" fill="#4d5c2a"/>'; o = ''; l = np.array([-.62, -.55, .56])
    for _ in range(900): v = r.normal(size=3); v /= np.linalg.norm(v); v[2] = abs(v[2]); L.append(v*np.array([1, 1, 1])*r.uniform(.72, 1.02))
    for v in sorted(L, key=lambda v: v[2]):
        n = v/np.linalg.norm(v) if g else (lambda q: q/np.linalg.norm(q))(r.normal(size=3)+np.array([0, 0, .5])); s = float(np.clip(n@l, 0, 1)); amb = .17+.12*(1-(v[1]+1)/2) if g else .2; k = amb+s*.85; c = np.clip(np.array([.62, .70, .26])*k+np.array([.10, .05, 0])*s, 0, 1)*255; x, y = 238+v[0]*132, 190+v[1]*108; o += leaf(x, y, .5, r.uniform(0, 360), f'rgb({c[0]:.0f},{c[1]:.0f},{c[2]:.0f})')
    return svg(im+o, W, H)[..., :3]
