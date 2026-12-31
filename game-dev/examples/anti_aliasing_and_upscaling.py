from flat import *
import functools
lw, lh = 238, 180   # the game renders at this size; panels show it enlarged 3x with hard pixels
@functools.lru_cache(None)
def big(dx=0., name=True):
    """A harbor full of thin ropes and masts, drawn 8 times larger than the game renders."""
    o = sky2('#bcd6e6', '#f6ecd6', 360)+'<path d="M0 214L90 196L190 208L300 190L476 206V240H0z" fill="#8aa0a8"/><rect y="236" width="476" height="130" fill="#3d7f96"/>'+''.join(line(x, y, x+w, y, '#79b3c2', 1.5) for x, y, w in zip(*np.random.default_rng(2).uniform([[0], [246], [20]], [[460], [356], [70]], (3, 60))))
    for x, h, c in ((92, 188, '#c2452d'), (330, 206, '#1f5c6b')):
        x += dx if x < 200 else 0; o += path([(x-66, 238), (x+74, 232), (x+52, 270), (x-48, 270)], c)+path([(x-66, 238), (x+74, 232), (x+72, 239), (x-63, 245)], '#f5efe2')+line(x, 240, x+6, 240-h, '#5b3f26', 4)+path([(x+10, 226), (x+8, 250-h), (x+64, 222)], '#fbf6ea')+path([(x-4, 226), (x+1, 262-h), (x-46, 228)], '#efe4cc')+line(x+6, 240-h, x+74, 232, '#2a2f36', 1.1)+line(x+6, 240-h, x-66, 238, '#2a2f36', 1.1)+''.join(line(x+5-k*.2, 240-h+k*18, x-60+k*3, 238, '#2a2f36', .8) for k in range(1, 5))
    o += path([(196, 300), (290, 300), (290, 270), (243, 244), (196, 270)], '#9c5a3c')+path([(190, 274), (243, 242), (296, 274)], 'none', '#5a2f1e', 5)+rect(208, 278, 70, 16, '#f4ead2')+(txt(243, 291, 'HARBOR CAFE', 10, '#4a2618', 'middle', 700) if name else '')
    return svg(o, 1904, 1440)[..., :3]
def shot(jx=.5, jy=.5, src=None, k=8): s = big() if src is None else src; return s[int(jy*k)::k, int(jx*k)::k]
def up(x, k=3): return nearest(x, W, H)
ZB = ((196, 150, 92, 66), (12, 12), 2.1)
def show(x, box=(44, 52, 78, 60), at=(290, 10)): return inset(up(x), box, at, 2.25)

def _h(i, b):
    f, r = 1., 0.
    while i > 0: f /= b; r += f*(i % b); i //= b
    return r
def supers(n): return sum(shot((i+.5)/n, (j+.5)/n) for i in range(n) for j in range(n))/n/n
@still('supersampling', 'A harbor with ropes and masts', '1 sample per pixel: ropes break into dashes', '16 samples per pixel: ropes stay whole')
def _(g): return show(supers(4) if g else shot())

def edges(l, t=.07): return abs(np.diff(l, axis=0, append=l[-1:])) > t, abs(np.diff(l, axis=1, append=l[:, -1:])) > t
def fxaa(x):
    """A compact FXAA: find edges by brightness, then blur along each edge."""
    l = lum(x)[..., 0]; p = np.pad(l, 1, 'edge'); n, s, w, e, m = p[:-2, 1:-1], p[2:, 1:-1], p[1:-1, :-2], p[1:-1, 2:], l; mx, mn = np.max([n, s, w, e, m], 0), np.min([n, s, w, e, m], 0); a = (mx-mn) > np.maximum(.04, mx*.1); hz = abs(n+s-2*m) >= abs(w+e-2*m); q = blur(x, .85); Xh = (np.roll(x, 1, 1)+np.roll(x, -1, 1)+x*2)/4; nb = np.where(hz[..., None], np.where((abs(n-m) > abs(s-m))[..., None], np.roll(x, 1, 0), np.roll(x, -1, 0)), np.where((abs(w-m) > abs(e-m))[..., None], np.roll(x, 1, 1), np.roll(x, -1, 1))); y = x*.5+nb*.22+q*.28; return np.where(a[..., None], y, x)
@still('fxaa', 'The same harbor on a low-end laptop', 'No filter: stair steps on every edge', 'FXAA: one cheap pass softens the steps')
def _(g): return show(fxaa(shot()) if g else shot())
def mlaa(x):
    """Morphological anti-aliasing, the idea behind SMAA: measure each stair step, then blend by the slope it implies."""
    o = x.copy(); 
    for T in (0, 1):
        a = x if T == 0 else x.transpose(1, 0, 2); out = o if T == 0 else o.transpose(1, 0, 2); l = lum(a)[..., 0]; eh, ev = edges(l); h, w = l.shape
        for y in range(h-1):
            i = 0; row = eh[y]
            while i < w:
                if not row[i]: i += 1; continue
                j = i
                while j < w and row[j]: j += 1
                L = j-i; el = (i > 0) and (1 if ev[y, i-1] else -1 if ev[y+1, i-1] else 0); er = (j < w) and (1 if ev[y, j-1] else -1 if ev[y+1, j-1] else 0)
                if L < 60 and L > 1 and (el or er):
                    for q in range(L):
                        u = (q+.5)/L; v = 0.
                        if el and u < .5: v += el*(.5-u)
                        if er and u >= .5: v += er*(u-.5)
                        # v > 0: the lower color covers part of the upper pixel; v < 0: the other way round
                        if v > 0: out[y, i+q] = a[y, i+q]*(1-v)+a[y+1, i+q]*v
                        elif v < 0: out[y+1, i+q] = a[y+1, i+q]*(1+v)+a[y, i+q]*-v
                i = j
    return o
@still('smaa', 'A shop sign next to sloped roofs', 'FXAA: smooths edges, but smears the sign too', 'SMAA: follows edge shapes, letters stay crisp')
def _(g):
    o = rect(0, 0, 476, 360, '#e9dfc9')+path([(-10, 150), (238, 20), (486, 150)], '#a8482f')+path([(-10, 150), (238, 20), (486, 150), (486, 168), (238, 40), (-10, 168)], '#5a2417')+rect(56, 178, 364, 120, '#1e4d46', 8)+txt(238, 226, 'BAKERY', 44, '#fff3d6', 'middle', 700)+txt(238, 262, 'fresh bread from 6 am', 24, '#fff3d6', 'middle', 500)+line(56, 330, 470, 306, '#5a2417', 5)
    s = svg(o, 1904, 1440)[..., :3]; m = (s[1::2, 1::2]+s[::2, ::2]+s[1::2, ::2]+s[::2, 1::2])/4; x = shot(src=s); T = np.s_[88:134, 28:210]; t = s.reshape(180, 8, 238, 8, 3).mean((1, 3)); x[T] = t[T]
    if g: y = mlaa(x); y[T] = mix(x[T], y[T], .35); return inset(up(y), (150, 196, 92, 40), (262, 12), 2.2)
    return inset(up(fxaa(fxaa(x))), (150, 196, 92, 40), (262, 12), 2.2)

def coins(ss_shade, ss_edge):
    """Shaded gold discs with a fine hammered surface. Edge coverage and shading are sampled separately."""
    acc = 0; ne = 4 if ss_edge else 1; ns = 4 if ss_shade else 1; y, x = np.mgrid[0:lh, 0:lw].astype(np.float32); bg = np.array([.10, .14, .20])
    def shade(X, Y, cx, cy, R): u, v = (X-cx)/R, (Y-cy)/R; q = 26; nx = u*.8+.5*np.sin(X*2.1+Y*.9)*1.; ny = v*.8+.5*np.sin(Y*2.4-X*.7); n = 1/np.sqrt(1+nx*nx+ny*ny); s = np.clip((-.45*nx-.5*ny+.74)*n, 0, 1); return np.array([.62, .42, .12])*(.25+.75*s)[..., None]+(s**60)[..., None]*np.array([1.6, 1.4, 1.])
    img = np.zeros((lh, lw, 3))+bg
    for cx, cy, R in ((70, 70, 46), (160, 100, 58), (60, 144, 26)):
        cov = 0; sh = 0
        for i in range(ne):
            for j in range(ne): cov = cov+(np.hypot(x+(i+.5)/ne-cx, y+(j+.5)/ne-cy) < R)
        for i in range(ns):
            for j in range(ns): sh = sh+np.clip(shade(x+(i+.5)/ns, y+(j+.5)/ns, cx, cy, R), 0, 1)
        img = mix(img, sh/ns/ns, (cov/ne/ne)[..., None])
    return img
@still('msaa', 'Three hammered gold coins', 'No MSAA: coin outlines are stair steps', 'MSAA 4x: outlines smooth, sparkle inside stays')
def _(g): return inset(up(np.clip(coins(False, g), 0, 1)), (62, 32, 74, 56), (288, 12), 2.3)

@still('temporal-anti-aliasing', 'The harbor, camera standing still', 'One frame: ropes break up and flicker', 'TAA: 16 slightly shifted frames, averaged')
def _(g): return show(sum(shot(_h(i, 2) if False else _h(i+1, 2), _h(i+1, 3)) for i in range(16))/16 if g else shot())
@still('sub-pixel-jitter', 'One pixel on the edge of a red roof, 8 frames', 'Always the center: 8 frames, same wrong answer', 'Jittered: 6 of 8 samples hit, so 75% red')
def _(g):
    o = rect(0, 0, 476, 360, '#cfe0ea')+path([(0, 240), (330, 0), (476, 0), (476, 360), (0, 360)], '#c2452d'); P = 244; x0, y0 = 30, 58; o += ''.join(line(x0+i*P, 0, x0+i*P, 360, '#1a2230', 1.5)+line(0, y0+i*P, 476, y0+i*P, '#1a2230', 1.5) for i in (0, 1)); o += rect(x0, y0, P, P, 'none', 0, 1, '#111', 5); n = 0
    red = lambda x, y: y > 240-240/330*x
    pts = [(.5+.0*i, .5) for i in range(8)] if not g else [(_h(i, 2), _h(i, 3)) for i in range(1, 9)]
    for i, (a, b) in enumerate(pts): X, Y = x0+a*P, y0+b*P; n += red(X, Y); o += circ(X, Y, 11, '#ffd23f' if red(X, Y) else '#fff', 1, '#111', 2.5)+(txt(X, Y+5, i+1, 13, '#111', 'middle', 700) if g else '')
    c = n/8; col = lambda q: '#%02x%02x%02x' % tuple(int(a*(1-q)+b*q) for a, b in zip((207, 224, 234), (194, 69, 45))); J.append((g, n)); return svg(o+rect(316, 92, 144, 172, '#111820', 10, .94)+txt(388, 122, 'Pixel result', 15, a='middle')+rect(346, 136, 84, 84, col(c), 6, 1, '#fff', 2)+txt(388, 248, f'{round(c*100)}% red', 18, a='middle'), W, H)[..., :3]
J = []

def fly(n, mv, clamp=True, a=.1, still_=True):
    """Runs a small temporal accumulation loop while a boat sails left to right."""
    h = None
    for i in range(n):
        d = -20+i*3.; s = big_boat(d); jx, jy = _h(i % 8+1, 2), _h(i % 8+1, 3); c = s[int(jy*8)::8, int(jx*8)::8]
        if h is None: h = c; continue
        if mv: m = mask(d); pm = np.roll(h, 1.5 and 0, 1); sh = 3./2; X, Y = np.meshgrid(np.arange(lw, dtype=np.float32), np.arange(lh, dtype=np.float32)); w = sample(h, X-sh*m, Y); pm = w
        else: pm = h
        if clamp: lo = ndi.minimum_filter(c, (3, 3, 1)); hi = ndi.maximum_filter(c, (3, 3, 1)); pm = np.clip(pm, lo, hi)
        h = pm*(1-a)+c*a
    return h
def boat_svg(x): return path([(x-66, 208), (x+74, 200), (x+50, 246), (x-48, 246)], '#c2452d')+path([(x-66, 208), (x+74, 200), (x+72, 209), (x-63, 216)], '#f5efe2')+line(x, 210, x+4, 44, '#5b3f26', 5)+path([(x+9, 198), (x+8, 56), (x+66, 190)], '#fbf6ea')+path([(x-5, 198), (x, 70), (x-46, 200)], '#e8b23a')
@functools.lru_cache(4)
def sea(): return svg(sky2('#7fb4d2', '#f3e6cc', 360)+'<path d="M0 206L60 168L120 190L210 150L300 196L380 160L476 198V240H0z" fill="#5f7f72"/>'+''.join(rect(20+i*42, 196-(i*29 % 20), 24, 34, ('#e8dcc4', '#d9b08c', '#c9d2d6')[i % 3])+rect(27+i*42, 204-(i*29 % 20), 6, 8, '#3a4a55') for i in range(11))+'<rect y="226" width="476" height="140" fill="#2f7189"/>'+''.join(line(x, y, x+w, y, '#74aebf', 2) for x, y, w in zip(*np.random.default_rng(2).uniform([[0], [236], [20]], [[460], [356], [70]], (3, 50)))), 1904, 1440)[..., :3]
def big_boat(d): return over(sea(), svg(boat_svg(180+d), 1904, 1440))
def mask(d): m = svg(boat_svg(180+d), lw, lh)[..., 3]; return ndi.maximum_filter(m, 5) > .3
@still('motion-vectors', 'A boat sailing right, frame 30', 'No motion vectors: the boat smears as it moves', 'Motion vectors: history follows the boat')
def _(g): return up(fly(30, g, False if not g else True, .12))
@still('history-clamping', 'The town just behind a passing boat', 'Old history kept: a ghost boat trails behind', 'History limited to nearby colors: no ghost')
def _(g): return up(fly(30, True, g, .06))
@still('temporal-upscaling', 'The harbor drawn at a quarter of the pixels', 'Stretched from 540p: soft and jagged', 'Temporal upscaling: detail from past frames')
def _(g):
    s = big(); 
    if not g: return inset(fit(np.clip(s[8::16, 8::16], 0, 1), W, H, Image.BILINEAR), (44, 52, 78, 60), (290, 10), 2.25)
    k = 16; h, w = 360, 476; acc = np.zeros((h, w, 3)); wt = np.zeros((h, w, 1)); yy, xx = np.mgrid[0:90, 0:119]
    for i in range(32):
        jx, jy = _h(i+1, 2), _h(i+1, 3); px = np.clip((xx*16+jx*16).astype(int), 0, 1903); py = np.clip((yy*16+jy*16).astype(int), 0, 1439); c = s[py, px]; X, Y = px//4, py//4; np.add.at(acc, (Y, X), c); np.add.at(wt, (Y, X), 1.)
    f = lambda a: ndi.gaussian_filter(a, (.8, .8, 0)); r = f(acc)/np.maximum(f(wt), 1e-4); return inset(np.clip(fit(r.astype(np.float32), W, H, Image.BICUBIC), 0, 1), (44, 52, 78, 60), (290, 10), 2.25)
def axes(y, h, lab): return line(60, y+h, 456, y+h, '#55606f', 1.5)+txt(60, y-8, lab, 14, '#c8d2e0')
@still('dynamic-resolution', 'A 20 second fight, 60 fps target', 'Fixed 4K: frames miss the 16.7 ms limit', 'Resolution drops in the fight, time stays flat')
def _(g):
    u = np.linspace(0, 1, 90); r = np.random.default_rng(2); load = 13.2+10.5*np.exp(-((u-.55)/.16)**4)+r.normal(0, .35, 90); k = np.minimum(1, 15.6/load); res = np.sqrt(k) if g else np.ones(90); ms = load*(res**2) if g else load; o = rect(0, 0, 476, 360, '#121722')+axes(46, 140, 'Frame time'); Y = lambda m: 186-(m-8)*8; o += ''.join(rect(60+q*396, Y(m), 4.0, 186-Y(m), '#ff5a4f' if m > 16.7 else '#3fbf7f') for q, m in zip(u*.99, ms))+line(60, Y(16.7), 456, Y(16.7), '#fff', 1.5, '5 5')+txt(52, Y(16.7)+5, '16.7', 13, '#fff', 'end'); o += axes(236, 90, 'Render height')+path([(60+q*396, 326-(s*2160-1000)*.075) for q, s in zip(u, ndi.gaussian_filter1d(res, 2))], 'none', '#5fb4ff', 4)+txt(52, 326-(1160)*.075+5, '4K', 13, '#fff', 'end')+txt(52, 326-(440)*.075+5, '1440p', 13, '#fff', 'end')
    return svg(o, W, H)[..., :3]
@still('frame-generation', 'Button press to picture, on a time line', 'From 30 fps: smooth, but reacts after 100 ms', 'From 60 fps: smooth, and reacts after 50 ms')
def _(g):
    b = 16.7 if g else 33.3; o = rect(0, 0, 476, 360, '#121722'); X = lambda t: 24+t*3.25; o += txt(24, 34, 'Real frames', 15)+txt(24, 144, 'What the screen shows', 15)
    n = int(133/b)
    for i in range(n): o += rect(X(i*b), 48, b*3.25-5, 50, '#2f7fd6', 6)+txt(X(i*b+b/2), 80, f'R{i+1}', 17, '#fff', 'middle')
    for i in range(int(133/(b/2))): t = i*b/2; real = i % 2 == 0; o += rect(X(t), 158, b/2*3.25-4, 50, '#2f7fd6' if real else '#8a63d2', 5)+(txt(X(t+b/4), 189, 'R' if real else 'G', 15, '#fff', 'middle'))
    e = 50 if g else 100; o += circ(X(0)+4, 268, 7, '#ffd23f')+rect(X(0)+4, 264, e*3.25, 8, '#3fbf7f' if g else '#ff5a4f', 4)+path([(X(e)+4, 254), (X(e)+20, 268), (X(e)+4, 282)], '#3fbf7f' if g else '#ff5a4f')+txt(28, 252, 'Press', 14, '#ffd23f')+txt(X(e)+4, 246, f'{e} ms', 19, '#fff', 'middle'); return svg(o+rect(24, 316, 16, 16, '#2f7fd6', 3)+txt(48, 329, 'rendered', 14)+rect(130, 316, 16, 16, '#8a63d2', 3)+txt(154, 329, 'generated in between', 14), W, H)[..., :3]
def bricks(bias):
    """A brick street in perspective, sampled from a chosen mipmap level."""
    n = 1024; y, x = np.mgrid[0:n, 0:n]; row = y//64; bx = (x+(row % 2)*64) % 128; m = (np.minimum(bx, 128-bx) < 5) | (np.minimum(y % 64, 64-y % 64) < 5); r = np.random.default_rng(1).random((17, 9)); c = r[row, ((x+(row % 2)*64)//128) % 8]; t = np.where(m[..., None], np.array([.30, .27, .25]), mix(np.array([.52, .27, .20]), np.array([.74, .45, .33]), c[..., None])).astype(np.float32)*(.8+.4*noise(n, n, 8, 3, 3, True)[..., None]); M = [t]
    while M[-1].shape[0] > 4: a = M[-1]; M.append((a[::2, ::2]+a[1::2, ::2]+a[::2, 1::2]+a[1::2, 1::2])/4)
    X, Y = grid(); d = 300/np.maximum(Y-110, 1); u = (X-W/2)*d*.012*.9; v = d*4.2; dv = d*d/300*4.2; foot = np.maximum(d*.012*.9, dv*.35)*n/4*2; L = np.clip(np.log2(np.maximum(foot, 1e-3))+bias, 0, len(M)-1.01); o = np.zeros((H, W, 3), np.float32)
    for k in range(len(M)):
        w = np.clip(1-abs(L-k), 0, 1)[..., None]; a = M[k]; s = a.shape[0]; o += w*sample(a, (u*s/4) % s, (v*s/4) % s, mode='grid-wrap')
    return mix(np.array([.72, .82, .90]), o, smooth(112, 128, Y)[..., None])
@still('mip-bias', 'A brick street, upscaled from 1080p to 4K', 'Default bias: textures picked for 1080p, soft', 'Bias -1: textures picked for 4K, crisp')
def _(g): return inset(bricks(.0 if g else 2.), (190, 150, 86, 60), (270, 12), 2.2)
@still('native-resolution-ui', 'A health bar over an upscaled game', 'UI upscaled with the game: blurry letters', 'UI drawn last, at full screen resolution')
def _(g):
    import lighting as LG; from scenes import view
    x = view(LG.RU()['rgb'], 1.2); q = fit(x, W//2, H//2); hud = rect(20, 22, 206, 74, '#0f141d', 9, .85)+txt(34, 48, 'Mira, level 24', 16, '#fff')+rect(34, 58, 178, 10, '#3a1518', 5)+rect(34, 58, 128, 10, '#e2483d', 5)+txt(34, 87, '1,284 / 1,790 health', 12.5, '#e6e8ee', w=500)+rect(270, 300, 186, 38, '#0f141d', 9, .85)+txt(363, 325, 'Press E to open the gate', 13.5, '#ffe08a', 'middle')
    return draw(fit(q, W, H, Image.BICUBIC), hud) if g else np.clip(fit(draw(fit(x, W//3, H//3), hud), W, H, Image.BILINEAR), 0, 1)
@still('reactive-mask', 'Sparks from a grinder, after upscaling', 'No mask: thin sparks average away', 'Reactive mask: sparks use the newest frame')
def _(g):
    r = np.random.default_rng(5); bg = svg('<defs>'+lg('q', '#141a24', '#2a2f3a')+'</defs><rect width="476" height="360" fill="url(#q)"/>'+rect(0, 292, 476, 70, '#3a3f49')+rect(56, 236, 96, 58, '#2b5d86', 8)+circ(158, 250, 44, '#7a828e')+circ(158, 250, 44, 'none', 1, '#4b525d', 5)+circ(158, 250, 9, '#2b2f36')+rect(150, 288, 200, 14, '#9aa3ae', 2), W, H)[..., :3]; acc = 0
    def sp(k):
        q = np.random.default_rng(k); o = ''
        for _ in range(46): a = q.uniform(-1.15, .02); v = q.uniform(60, 290); t = q.uniform(.15, 1); X, Y = 196+math.cos(a)*v*t, 280+math.sin(a)*v*t+90*t*t*.6; l = 9+v*.07; b = math.atan2(math.sin(a)*v+90*1.2*t, math.cos(a)*v); o += line(X, Y, X+math.cos(b)*l, Y+math.sin(b)*l, ('#ffe9a8', '#ffb347', '#ff7a2a')[int(t*2.9)], 2.4)
        return svg(o+circ(196, 284, 13, '#fff6d8'), W, H)
    if g: x = lin(over(bg, sp(3)))
    else:
        for k in range(12): acc = acc+lin(over(bg, sp(k+3)))/12
        x = acc
    return srgb(np.clip(bloom(x*1.0, .10, .35, (4, 12)), 0, 1))
