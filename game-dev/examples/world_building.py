from flat import *
import functools
SK = sky2('#86b4d0', '#f3e6cc', 360)
def house(x, y, s=1., c='#e8dcc0', r='#a34a35'): return f'<g transform="translate({x:.1f} {y:.1f}) scale({s})">'+rect(-26, -34, 52, 34, c)+path([(-33, -32), (0, -60), (33, -32)], r)+rect(-7, -20, 14, 20, '#5b3b24')+rect(-21, -26, 10, 10, '#ffe08a')+rect(11, -26, 10, 10, '#ffe08a')+'</g>'
def crate(x, y, s, c='#a8703f'): return rect(x-s/2, y-s, s, s, c, 2)+rect(x-s/2+s*.14, y-s*.86, s*.72, s*.72, 'none', 1, 1, '#7a4d28', s*.08)+line(x-s*.34, y-s*.14, x+s*.34, y-s*.86, '#7a4d28', s*.08)
def ridge(seed, y, a, c, n=60, x0=0, x1=476, base=360):
    q = noise(4, 256, 40, seed, 4)[1]; return path([(x0, base)]+[(x0+(x1-x0)*i/n, y-a*(q[int(i*250/n)]-.5)*2) for i in range(n+1)]+[(x1, base)], c)
@functools.lru_cache(None)
def terrain(erode=False, n=256):
    y, x = np.mgrid[0:n, 0:n]/n; h = noise(n, n, 90, 5, 6)*.7+.55*np.exp(-(((x-.55)/.3)**2+((y-.42)/.28)**2)); h = (h-h.min())/np.ptp(h)
    if erode:
        r = np.random.default_rng(2); H_ = h*60
        for _ in range(60):
            P = r.random((3000, 2))*(n-3)+1; V = np.zeros_like(P); w = np.ones(3000); sd = np.zeros(3000)
            for k in range(46):
                i = P.astype(int); gy, gx = np.gradient(H_) if k % 12 == 0 else (gy, gx); G = np.stack([gy[i[:, 0], i[:, 1]], gx[i[:, 0], i[:, 1]]], 1); V = V*.35-G*.65; l = np.linalg.norm(V, axis=1, keepdims=True)+1e-6; Q = np.clip(P+V/l, 1, n-2); j = Q.astype(int); dh = H_[i[:, 0], i[:, 1]]-H_[j[:, 0], j[:, 1]]; cap = np.maximum(dh, .01)*l[:, 0]*5*w; d = np.where(sd > cap, (sd-cap)*.10, -np.minimum((cap-sd)*.14, np.maximum(dh, 0)*.6)); np.add.at(H_, (i[:, 0], i[:, 1]), d*.55); sd -= d; w *= .975; P = Q
            H_ = H_*.94+ndi.uniform_filter(H_, 3)*.06
        h = H_/60
    return h
def hill(h_, c1=(.36, .47, .24), z=.55):
    """Draws a height map as a 3D view from a low angle, column by column."""
    h = fit(h_[..., None].astype(np.float32), 512, 512, Image.BICUBIC)[..., 0]; n = 512; gy, gx = np.gradient(ndi.gaussian_filter(h, .5)*n*.55); nrm = 1/np.sqrt(1+gx**2+gy**2); L = np.clip((gx*.62+gy*-.12+.62)*nrm, 0, 1.2); st = 1-nrm; col = mix(np.array(c1), np.array([.47, .42, .37]), smooth(.10, .32, st)[..., None]); col = mix(col, np.array([.95, .96, .98]), (smooth(.70, .82, h)*smooth(.55, .3, st))[..., None]); col = col*(.32+.95*L[..., None]); im = np.zeros((H, W, 3)); yy = np.linspace(0, 1, H)[:, None, None]; im[:] = mix(np.array([.50, .68, .82]), np.array([.95, .90, .80]), np.clip(yy*1.7, 0, 1)); top = np.full(W, H); X = np.arange(W)
    for d in np.linspace(1, 0, 520):
        iy = d*(n-1); sc = 1/(.75+.75*(1-d)); u = ((X/W-.5)/sc/1.0+.5)*(n-1); ok = (u >= 0) & (u < n-1); hh = ndi.map_coordinates(h, [np.full(W, iy), np.clip(u, 0, n-1)], order=1); C = np.stack([ndi.map_coordinates(col[..., k], [np.full(W, iy), np.clip(u, 0, n-1)], order=1) for k in range(3)], 1); s = (H*(.50+.56*d)-hh*H*.62*sc*z/.55*float(smooth(1., .82, np.array(d)))).astype(int); C = mix(np.array([.74, .80, .84]), C, .45+.55*d)
        if d == 1: buf = np.full(W, H)
        up_ = np.minimum(buf, H); m = (Y_ := np.arange(H)[:, None]) >= s; m &= Y_ < buf; m &= ok; im = np.where(m[..., None], C[None], im); buf = np.minimum(buf, np.where(ok, s, buf))
    return np.clip(im, 0, 1)
@still('hydraulic-erosion', 'A mountain made from noise', 'Raw noise: soft lumps, no water ever ran here', 'Eroded: sharp ridges, valleys, washed-out soil')
def _(g): return hill(terrain(g))
@still('world-partition', 'A game map from above, player in the center', 'One giant level: all 64 cells in memory', 'Split in cells: only 9 near the player load')
def _(g):
    im = np.zeros((H, W, 3))+np.array([.10, .13, .18]); q = noise(336, 336, 110, 8, 4); q2 = noise(336, 336, 20, 3, 3); land = np.where(q[..., None] < .44, np.array([.28, .55, .72]), np.where(q[..., None] < .48, np.array([.88, .80, .58]), mix(np.array([.48, .65, .32]), np.array([.24, .43, .26]), smooth(.5, .72, q+q2*.2-.1)[..., None]))); land = fit(land.astype(np.float32), 504, 504, Image.BICUBIC); im[18:522, 18:522] = land; px, py = 4.45, 3.4; o = ''
    for j in range(8):
        for i in range(8):
            near = max(abs(i-4), abs(j-3)) <= 1; x, y = 12+i*42, 12+j*42; o += (rect(x, y, 42, 42, '#0f1420', 0, .86) if g and not near else '')+rect(x, y, 42, 42, 'none', 0, 1, ('#46d07f' if near else '#3b4660') if g else '#ff6b5e', 2.4 if (near or not g) else 1)
    v = .16 if g else 1.; o += circ(12+px*42, 12+py*42, 9, '#fff', 1, '#c2452d', 4)+txt(408, 40, 'Memory', 15, '#dfe5ef', 'middle')+rect(384, 54, 48, 240, '#26304a', 5)+rect(384, 54+240*(1-v), 48, 240*v, '#46d07f' if g else '#ff6b5e', 5)+txt(408, 324, '3 GB' if g else '20 GB', 18, '#fff', 'middle', 700); return draw(im, o)
@still('floating-origin', 'A ship 16 km from the center of the map', 'Position numbers run out: the hull zigzags', 'World shifts back to zero: the hull is smooth')
def _(g):
    import re
    o = SK+rect(0, 262, 476, 100, '#3d7f9d')+''.join(path([(x, 276+k*24) for x in (20+k*50, 70+k*50)], 'none', '#7fb6cc', 3) for k in range(4))+rect(0, 262, 476, 3, '#a9d2de'); q = 1 if g else 13; f = lambda P: [(round(x/q)*q, round(y/q)*q) for x, y in P]; C = [(88+t*300, 214+62*math.sin(math.pi*min(1, .5*t/.14 if t < .14 else 1))-(t*4)) for t in np.linspace(0, 1, 30)]
    hull = [(74, 206)]+[(74+22*t, 206+64*t**.7) for t in np.linspace(0, 1, 12)]+[(350-0+34*t, 270-74*t**1.4) for t in np.linspace(0, 1, 14)]; sail = lambda x, w, y0, y1: [(x, y0)]+[(x+w*math.sin(math.pi*t)*1., y0+(y1-y0)*t) for t in np.linspace(0, 1, 16)]+[(x, y1)]
    o += line(160, 206, 160, 50, '#5b3b24', 7)+line(262, 206, 262, 34, '#5b3b24', 7)+path(f(sail(163, 60, 62, 186)), '#f7efdc', '#cdbf9f', 2)+path(f(sail(265, 72, 46, 186)), '#f7efdc', '#cdbf9f', 2)+path(f([(262, 34), (300, 26), (292, 34), (302, 44), (262, 46)]), '#c2452d')+path(f(hull), '#7a4a2a', '#4f2f1a', 3)+path(f([(80+t*298, 222-6*t) for t in np.linspace(0, 1, 20)]), 'none', '#e2b45c', 5)+''.join(circ(*f([(120+k*52, 240)])[0], 7, '#ffe08a', 1, '#4f2f1a', 3) for k in range(5)); return svg(o+tag(454, 316, 'x = 16,384 m' if not g else 'x = 12 m', '#a3262b' if not g else '#12753f', anchor='end'), W, H)[..., :3]
@still('procedural-content-generation', 'A village placed by rules', 'Random points: houses in the river, on the road', 'Rules: along the road, off water, facing it')
def _(g):
    x, y = grid(); X, Y = x/1.5, y/1.5; rv = 330+36*np.sin(Y/62)+14*np.sin(Y/23); rd = 190+44*np.sin(X/92+.6); n = noise(H, W, 26, 4, 3); im = mix(np.array([.47, .62, .31]), np.array([.57, .70, .38]), n[..., None]); im = mix(im, np.array([.86, .77, .55]), smooth(44, 38, abs(X-rv))[..., None]); im = mix(im, np.array([.27, .55, .74]), smooth(34, 32, abs(X-rv))[..., None]); im = mix(im, np.array([.80, .70, .50]), smooth(15, 13, abs(Y-rd))[..., None]); r = np.random.default_rng(5); fr = lambda y: 330+36*math.sin(y/62)+14*math.sin(y/23); fd = lambda x: 190+44*math.sin(x/92+.6); o = line(290, fd(290), 378, fd(378), '#7a5632', 26)+''.join(line(294+k*9, fd(294+k*9)-13, 294+k*9, fd(294+k*9)+13, '#5b3f24', 1.5) for k in range(10)); B = []
    if not g: B = [(r.uniform(20, 456), r.uniform(20, 340), r.uniform(0, 180)) for _ in range(20)]
    else:
        for sx in range(34, 470, 44):
            for s in (-1, 1): px, py = sx, fd(sx)+s*40; a = math.degrees(math.atan(44/92*math.cos(sx/92+.6))); (abs(px-fr(py)) > 62) and B.append((px, py, a))
    T = [(r.uniform(6, 470), r.uniform(6, 354)) for _ in range(130)]; T = [t for t in T if not g or (abs(t[0]-fr(t[1])) > 52 and abs(t[1]-fd(t[0])) > 74)]; T = T[:58]
    o += ''.join(circ(a+2, b+3, 9, '#2c4a26', .5)+circ(a, b, 9, '#3f7040')+circ(a-3, b-3, 4, '#5a8c52') for a, b in T)+''.join(f'<g transform="translate({a:.0f} {b:.0f}) rotate({c:.0f})"><rect x="-15" y="-10" width="34" height="26" fill="#2c4a26" fill-opacity=".45"/><rect x="-17" y="-13" width="34" height="13" fill="#c2593f"/><rect x="-17" y="0" width="34" height="13" fill="#8f3c2b"/></g>' for a, b, c in B); return draw(im, o)
@still('data-layers', 'The same square before and after a story event', 'Two full copies of the level to keep in sync', 'One level with a layer switched on')
def _(g):
    def sq(x, w, burnt): return f'<svg x="{x}" y="42" width="{w}" height="150" viewBox="0 0 220 150" preserveAspectRatio="xMidYMid slice">'+rect(0, 0, 220, 150, '#86b4d0' if not burnt else '#8a7f86')+rect(0, 112, 220, 40, '#b9a780')+house(56, 114, 1.1)+house(164, 114, 1.1, '#d9c7a4', '#5a7d8c')+rect(100, 94, 24, 20, '#9aa3ad')+rect(108, 74, 8, 22, '#9aa3ad')+(''.join(circ(30+k*26, 30+(k % 3)*14, 20, '#3b3436', .5) for k in range(8))+''.join(path([(a-9, b), (a-5, b-18), (a, b-9), (a+4, b-26), (a+10, b)], '#ff9a3c') for a, b in ((40, 60), (66, 66), (152, 60), (178, 66)))+crate(96, 122, 14, '#6b4a30') if burnt else '')+'</svg>'
    o = rect(0, 0, 476, 360, '#1a2130'); 
    if not g: o += txt(24, 30, 'square_peace', 14, '#dfe5ef')+txt(248, 30, 'square_attack', 14, '#dfe5ef')+sq(20, 212, False)+sq(244, 212, True)+''.join(rect(x, 214+k*32, 212, 26, '#26304a', 4)+txt(x+12, 232+k*32, n, 13.5, '#ff8a80') for x in (20, 244) for k, n in enumerate(('2 houses, fountain', 'lights, ground, sky', 'markers and sounds')))+txt(238, 336, 'every fix is made twice', 15, '#ff8a80', 'middle')
    else: o += txt(24, 30, 'square', 14, '#dfe5ef')+sq(20, 436, True)+''.join(rect(20, 214+k*42, 436, 34, '#26304a', 5)+txt(34, 236+k*42, n, 14.5, '#dfe5ef')+rect(400, 222+k*42, 40, 18, '#46d07f' if on else '#4a556d', 9)+circ(431 if on else 409, 231+k*42, 7, '#fff') for k, (n, on) in enumerate((('Base: houses, fountain', 1), ('Peace: market stalls', 0), ('Attack: fire, smoke, crates', 1))))
    return svg(o, W, H)[..., :3]
@still('level-instances', 'Adding a chimney to a house used 6 times', 'Copies: the edit reaches only one house', 'Instances: edit once, all six change')
def _(g):
    o = SK+ridge(3, 200, 30, '#9db892')+rect(0, 200, 476, 160, '#7f9a55')
    for k in range(6):
        x, y = 90+(k % 3)*148, 196+(k//3)*138; ch = g or k == 1; o += (rect(x+20, y-112, 17, 40, '#7d5a4a')+rect(x+16, y-116, 25, 9, '#5f4337')+''.join(circ(x+30+i*9, y-130-i*13, 7+i*3, '#fff', .75-.2*i) for i in range(3)) if ch else '')+house(x, y, 1.75)
    return svg(o, W, H)[..., :3]
@still('spline-tool', 'A fence along a winding path', 'Straight pieces by hand: gaps and overlaps', 'Spline: posts and rails follow the curve')
def _(g):
    x, y = grid(); X, Y = x/1.5, y/1.5; f = lambda q: 190+78*np.sin(q/74+.4); im = mix(np.array([.48, .63, .32]), np.array([.58, .71, .39]), noise(H, W, 24, 6, 3)[..., None]); im = mix(im, np.array([.82, .72, .52]), smooth(27, 24, abs(Y-f(X))/np.sqrt(1+(78/74*np.cos(X/74+.4))**2))[..., None]); o = ''
    P = [(a, float(f(a))) for a in np.linspace(-20, 500, 600)]; N = []; s = 0
    for (a, b), (c, d) in zip(P, P[1:]): l = math.hypot(c-a, d-b); s += l; N.append((s, a-(d-b)/l*-44, b-(c-a)/l*44))
    if g:
        Q = [(float(np.interp(t, [q[0] for q in N], [q[1] for q in N])), float(np.interp(t, [q[0] for q in N], [q[2] for q in N]))) for t in np.arange(0, s, 21)]; C = [(a, b) for _, a, b in N]
        o += path([(a, b+5) for a, b in C], 'none', '#33502a', 6, 'stroke-opacity=".5"')+path([(a, b-12) for a, b in C], 'none', '#a9743f', 6)+path([(a, b-22) for a, b in C], 'none', '#c08a50', 6); L = Q
    else:
        L = []; r = np.random.default_rng(1)
        for t in np.arange(0, s, 63):
            a = np.array([np.interp(t, [q[0] for q in N], [q[i] for q in N]) for i in (1, 2)]); b = np.array([np.interp(t+58, [q[0] for q in N], [q[i] for q in N]) for i in (1, 2)]); d = (b-a)/max(np.linalg.norm(b-a), 1); th = r.normal(0, .19); d = np.array([d[0]*math.cos(th)-d[1]*math.sin(th), d[0]*math.sin(th)+d[1]*math.cos(th)]); b = a+d*58; o += line(a[0], a[1]+5, b[0], b[1]+5, '#33502a', 6)+line(a[0], a[1]-12, b[0], b[1]-12, '#a9743f', 6)+line(a[0], a[1]-22, b[0], b[1]-22, '#c08a50', 6); L += [tuple(a+d*k) for k in (2, 29, 56)]
    return draw(im, o+''.join(rect(a-3.5, b-32, 7, 38, '#7d5128', 1) for a, b in L))
@still('road-generation', 'A road from the valley to the pass', 'Straight up the slope: far too steep to drive', 'Steep ground costs more: the road winds up')
def _(g):
    n = 180; h = noise(n, n, 90, 21, 3)*.35; yy, xx = np.mgrid[0:n, 0:n]/n; h = h+np.clip(1.15-yy*1.05, 0, 1)*.95+.10*np.sin(xx*9); h = ndi.gaussian_filter(h, 3)*n*.55; a, b = (168, 40), (14, 132)
    if g:
        import heapq; D = np.full((n, n), 1e18); Pv = {}; D[a] = 0; q = [(0, a)]; S_ = [(i, j) for i in range(-3, 4) for j in range(-3, 4) if math.gcd(i, j) == 1]
        while q:
            d, p = heapq.heappop(q)
            if p == b: break
            if d > D[p]: continue
            for i, j in S_:
                c = (p[0]+i, p[1]+j)
                if 0 <= c[0] < n and 0 <= c[1] < n:
                    l = math.hypot(i, j); sl = abs(h[c]-h[p])/l; e = d+l*(1+max(0, sl-.13)*160+sl*2)
                    if e < D[c]-1e-9: D[c] = e; Pv[c] = p; heapq.heappush(q, (e, c))
        P = [b]; 
        while P[-1] != a: P.append(Pv[P[-1]])
        P = np.array(P, float); P = ndi.gaussian_filter1d(P, 1.2, axis=0, mode='nearest')
    else: P = np.linspace(b, a, 60)
    L = np.clip(.72+(np.gradient(h, axis=1)*.5-np.gradient(h, axis=0)*.12), .4, 1.15); k = (h-h.min())/np.ptp(h); c = mix(np.array([.46, .60, .32]), np.array([.72, .66, .55]), smooth(.45, .8, k)[..., None])*L[..., None]; im = fit(c.astype(np.float32), W, H, Image.BICUBIC); K = fit(h[..., None].astype(np.float32), W, H, Image.BICUBIC)[..., 0]; gm = np.hypot(*np.gradient(K)); im = mix(im, np.array([.36, .30, .22]), (smooth(1.3, .4, abs(((K/5) % 1)-.5)*5/np.maximum(gm, 1e-3))*.0+smooth(1.4, .5, np.minimum(K/5 % 1, 1-K/5 % 1)*5/np.maximum(gm, 1e-3))*.45)[..., None]); Q = [(p[1]*476/n, p[0]*360/n) for p in P]
    return np.clip(draw(im, path(Q, 'none', '#4a4238', 13)+path(Q, 'none', '#e9d9b0' if g else '#ff7a5e', 8)+house(40*2.64, 172*2, .8)+tag(400, 18, 'the pass', '#22301f', anchor='middle')), 0, 1)
@still('blockout', 'Testing a jump before the art is made', 'Art first: the gap is too wide, work is wasted', 'Blockout: plain boxes prove the jump works')
def _(g):
    gap = 118 if g else 214; x1 = 176; x2 = x1+gap; h = joints; P = [(x1-14+142*t, 214-74*math.sin(math.pi*t)) for t in np.linspace(0, 1, 30)]
    if g:
        o = rect(0, 0, 476, 360, '#c9d3dc')+''.join(line(x, 0, x, 360, '#b7c3ce', 1) for x in range(0, 480, 24))+''.join(line(0, y, 476, y, '#b7c3ce', 1) for y in range(0, 360, 24)); bx = lambda x, y, w, q, c: rect(x, y, w, q, c)+''.join(line(x+k, y, x+k, y+q, '#fff', 1) for k in range(24, int(w), 24))+''.join(line(x, y+k, x+w, y+k, '#fff', 1) for k in range(24, int(q), 24)); o += bx(-4, 214, x1+4, 150, '#e08a3c')+bx(x2, 214, 480-x2, 150, '#e08a3c')+bx(x2+88, 118, 48, 96, '#4f8fd0')
    else:
        o = SK+ridge(5, 220, 40, '#9fb7ad'); w = lambda x, q: rect(x, 214, q, 150, '#7f7768')+''.join(rect(x+((k % 2)*20)+i*42, 222+k*20, 38, 16, ('#8d8575', '#978f7f', '#847c6d')[(i+k) % 3], 2) for k in range(7) for i in range(int(q//42)))+rect(x, 206, q, 11, '#6d9a4c', 4)+''.join(path([(x+8+i*22, 214), (x+12+i*22, 240+(i*13 % 22)), (x+16+i*22, 214)], '#5c8840') for i in range(int(q//24))); o += w(-4, x1+4)+w(x2, 480-x2)+rect(x2+36, 96, 26, 112, '#a89e8b')+rect(x2+30, 88, 38, 12, '#bdb39f')+tree(60, 210, 88)
    o += path(P if g else [(162+150*t, 214-74*math.sin(math.pi*t)*1+max(0, t-.86)*500) for t in np.linspace(0, 1.06, 34)], 'none', '#12753f' if g else '#a3262b', 5, 'stroke-dasharray="2 10"')+body(joints(P[14][0], P[14][1]+14, 74, dict(lean=8, th1=62, sh1=-20, th2=-18, sh2=-58, ua1=128, fa1=150)), 74); return svg(o+tag((x1+x2)/2, 316, f'{gap/35:.1f} m gap', '#111820', anchor='middle'), W, H)[..., :3]
@still('landmark', 'Standing at a crossroads in the hills', 'Every direction looks alike', 'One tall tower: always know where to go')
def _(g):
    o = SK+ridge(6, 196, 36, '#a9c0b4')+ridge(9, 224, 26, '#8fae8c')
    if g: o += path([(318, 214), (324, 70), (356, 70), (362, 214)], '#c9b591')+path([(340, 70), (356, 70), (362, 214), (342, 214)], '#a5916f')+rect(314, 58, 52, 16, '#8f7a5a')+rect(326, 34, 28, 26, '#ffd23f')+path([(318, 34), (340, 6), (362, 34)], '#a34a35')+circ(340, 46, 34, '#ffe9a0', .35)
    o += ridge(12, 252, 14, '#7f9a55')+path([(190, 360), (222, 300), (120, 262), (128, 256), (236, 284), (330, 250), (340, 254), (262, 300), (300, 360)], '#d6c08d')+pine(40, 300, 90)+pine(438, 306, 110)+pine(96, 262, 46)+pine(404, 262, 50)+body(joints(246, 330, 84, dict(ua1=6, fa1=14)), 84, c=dict(coat='#c2452d')); return svg(o, W, H)[..., :3]
@still('signposting', 'A climbable wall in a canyon', 'All rock looks the same: where do I climb?', 'Pale worn edges mark the way up')
def _(g):
    im = np.zeros((H, W, 3)); n = noise(H, W, 60, 7, 5); x, y = grid(); s = noise(H, W, 14, 3, 4); im = mix(np.array([.40, .27, .20]), np.array([.66, .46, .33]), (n*.6+.4*np.clip((np.sin(y/19+n*5)+1)/2, 0, 1))[..., None])*(.75+.5*s[..., None]); L = [(110, 292, 84), (170, 240, 76), (108, 188, 82), (178, 138, 78), (122, 86, 86)]; o = ''.join(path([(a, b), (a+w, b-3), (a+w-6, b+11), (a+8, b+13)], '#e9dcc0' if g else '#9a6e50')+path([(a+8, b+13), (a+w-6, b+11), (a+w-12, b+20), (a+14, b+22)], '#4a3024') for a, b, w in L)
    o += ''.join(path([(a, b), (a+w, b-3), (a+w-6, b+11), (a+8, b+13)], '#9a6e50')+path([(a+8, b+13), (a+w-6, b+11), (a+w-12, b+20), (a+14, b+22)], '#4a3024') for a, b, w in ((300, 250, 70), (340, 170, 84), (270, 110, 60), (380, 96, 76), (20, 140, 60), (360, 300, 80)))+(''.join(path([(L[1][0]+14+k*13, 240), (L[1][0]+12+k*13, 258+(k*7 % 12))], 'none', '#e9dcc0', 4) for k in range(4))+path([(150, 80), (150, 30), (196, 42), (152, 56)], '#c2452d', '#5b3b24', 0) if g else '')+rect(0, 330, 476, 40, '#5a3f2e')+body(joints(76, 334, 96, dict(ua1=8, fa1=20, head=-14)), 96); return np.clip(draw(im, o), 0, 1)
@still('environmental-storytelling', 'An abandoned camp the player finds', 'A note explains it: "A bear attacked us"', 'Torn tent, claw marks, dropped lantern')
def _(g):
    o = sky2('#4a6078', '#d6a982', 360)+ridge(4, 210, 30, '#6d7f78')+pine(30, 262, 170, '#3f5a50', '#33493f')+pine(440, 262, 190, '#3f5a50', '#33493f')+rect(0, 254, 476, 110, '#6b6a48')
    if not g: o += path([(170, 262), (240, 162), (310, 262)], '#c98b4a')+path([(224, 262), (240, 176), (258, 262)], '#5b3b24')+rect(84, 214, 52, 40, '#f1e6c8', 2)+''.join(line(92, 224+k*7, 128, 224+k*7, '#8a7a5a', 2) for k in range(4))+rect(108, 254, 5, 26, '#5b3b24')+tag(24, 292, 'Note: "A bear attacked us and we ran."', '#111820')+circ(370, 268, 0, '#fff')
    else:
        o += path([(170, 262), (196, 224), (214, 214), (232, 230), (250, 186), (266, 206), (286, 226), (310, 262)], '#c98b4a')+path([(206, 262), (222, 226), (240, 250), (252, 204), (262, 262)], '#2e2118')+''.join(path([(268+k*9, 206+k*5), (258+k*9, 250)], 'none', '#2e2118', 4) for k in range(3))+line(250, 186, 262, 160, '#5b3b24', 5)
        o += rect(394, 60, 34, 204, '#5b3b24')+''.join(path([(398+k*9, 122), (394+k*9+6, 176)], 'none', '#f0d9b0', 5) for k in range(3))+''.join(f'<g transform="translate({a} {b}) rotate({c})"><ellipse rx="11" ry="9" fill="#3a3624"/><circle cx="-10" cy="-10" r="3.5" fill="#3a3624"/><circle cx="-3" cy="-14" r="3.5" fill="#3a3624"/><circle cx="5" cy="-14" r="3.5" fill="#3a3624"/><circle cx="12" cy="-9" r="3.5" fill="#3a3624"/></g>' for a, b, c in ((330, 290, -70), (376, 312, -60), (428, 326, -80)))
        o += f'<g transform="translate(120 302) rotate(76)"><rect x="-12" y="-16" width="24" height="30" rx="4" fill="#ffe08a"/><rect x="-14" y="-20" width="28" height="6" fill="#3a3f49"/><rect x="-14" y="12" width="28" height="6" fill="#3a3f49"/></g>'+circ(120, 302, 44, '#ffd98a', .22)+rect(48, 326, 34, 12, '#7a4d9f', 6)+f'<g transform="translate(196 318) rotate(20)">{rect(-20, -4, 40, 8, "#8d6239", 4)}</g>'+path([(20, 300), (34, 296), (48, 303), (36, 308)], '#e9dcc0')
    return svg(o, W, H)[..., :3]
@still('set-dressing', 'A blacksmith workshop', 'Only the big pieces: a showroom', 'Tools, soot, coal, and wear: someone works here')
def _(g):
    o = rect(0, 0, 476, 270, '#8d7a68')+''.join(rect(((k % 2)*28)-28+i*58, 4+k*26, 54, 22, ('#96836f', '#8a7765', '#9c8975')[(i*2+k) % 3], 2) for k in range(11) for i in range(10))+rect(0, 262, 476, 100, '#5a4a3c')+rect(38, 120, 120, 150, '#5f5048')+path([(34, 122), (62, 40), (134, 40), (162, 122)], '#4d413b')+rect(58, 178, 80, 46, '#1f1714', 4)+path([(64, 224), (74, 194), (84, 212), (96, 184), (108, 212), (120, 196), (132, 224)], '#ff9a3c')+rect(236, 252, 62, 40, '#6b4326')+path([(206, 226), (222, 218), (318, 218), (318, 232), (290, 238), (284, 254), (250, 254), (244, 238)], '#3a414d')+rect(364, 198, 100, 10, '#7a4d28')+rect(372, 208, 8, 66, '#6b4326')+rect(448, 208, 8, 66, '#6b4326')
    if g:
        o += ''.join(circ(98+(k*37 % 60)-30, 4+(k*23 % 40), 34, '#1d1512', .10) for k in range(12))+rect(210, 64, 140, 7, '#5b3b24')+''.join(line(224+k*22, 68, 224+k*22, 124-(k % 3)*8, '#6b4326', 5)+rect(215+k*22, 120-(k % 3)*8, 19, 11, '#59616e', 2) for k in range(6))+''.join(circ(170+k*9+(k % 3)*4, 268-(k % 4)*6, 7, ('#1f1c1c', '#2d2828')[k % 2]) for k in range(6))+rect(176, 290, 36, 40, '#6b4a2e', 4)+rect(176, 298, 36, 4, '#3a3f49')+f'<ellipse cx="194" cy="291" rx="17" ry="5" fill="#4f8fb0"/>'+line(262, 214, 306, 206, '#8d6239', 6)+rect(248, 206, 18, 13, '#59616e', 2)+path([(228, 217), (246, 213), (252, 218)], '#ff7a2a')+rect(376, 182, 26, 16, '#a8703f', 2)+rect(408, 178, 10, 20, '#c9ced6', 2)+path([(424, 198), (460, 192), (460, 198)], '#c9ced6')+rect(398, 96, 48, 60, '#6b4326', 5)+path([(404, 100), (440, 100), (442, 152), (402, 152)], '#7d5533')+''.join(line(222+k*18, 334-(k*13 % 26), 230+k*18, 330-(k*13 % 26), '#a9b0ba', 3) for k in range(9))+rect(0, 262, 476, 6, '#2a211b', 0, .6)+f'<ellipse cx="250" cy="318" rx="120" ry="16" fill="#3a2e25" fill-opacity=".6"/>'
    return svg(o, W, H)[..., :3]
@still('prop-clustering', 'Barrels and crates in a harbor yard', 'Spread evenly: a grid, like a warehouse list', 'Clusters: big, medium, small, then open floor')
def _(g):
    bar = lambda x, y, s: rect(x-s*.32, y-s*.9, s*.64, s*.9, '#8a5a34', s*.12)+rect(x-s*.36, y-s*.72, s*.72, s*.08, '#3a3f49')+rect(x-s*.36, y-s*.26, s*.72, s*.08, '#3a3f49'); sack = lambda x, y, s: path([(x-s*.4, y), (x-s*.46, y-s*.3), (x-s*.16, y-s*.62), (x-s*.2, y-s*.78), (x+s*.2, y-s*.78), (x+s*.16, y-s*.62), (x+s*.46, y-s*.3), (x+s*.4, y)], '#d6c08d')
    o = sky2('#9cc0d2', '#e9dfc8', 360)+rect(0, 150, 476, 40, '#5f8fa6')+rect(0, 184, 476, 180, '#a89a80')+''.join(line(0, 200+k*k*7, 476, 200+k*k*7, '#8f8269', 2) for k in range(5))+line(400, 184, 400, 30, '#5b3b24', 6)+path([(404, 40), (450, 160), (404, 160)], '#f1e6c8')
    if not g: L = [((bar, crate, sack)[(i+j) % 3], 60+i*90, 240+j*50, 40) for j in range(3) for i in range(5)]
    else: L = [(crate, 88, 236, 72), (crate, 150, 242, 54), (crate, 98, 164, 46), (bar, 196, 254, 50), (bar, 44, 262, 50), (sack, 128, 274, 36), (sack, 166, 282, 30), (sack, 84, 282, 28), (bar, 408, 296, 56), (crate, 448, 306, 40), (sack, 376, 312, 26)]
    return svg(o+''.join(f'<ellipse cx="{x}" cy="{y}" rx="{s*.55:.0f}" ry="{s*.12:.0f}" fill="#4a3f30" fill-opacity=".45"/>'+f(x, y, s) for f, x, y, s in L), W, H)[..., :3]
@still('value-hierarchy', 'A knight in front of a castle', 'All mid tones: the knight gets lost', 'Dark hero, mid castle, light sky')
def _(g):
    a, b, c, d = (('#8d9aa0', '#7f8b8c', '#87918a', '#828d92') if not g else ('#e9e2d0', '#a9b1ad', '#8d9688', '#1d2430')); o = rect(0, 0, 476, 360, a)+rect(250, 90, 190, 180, b)+''.join(rect(250+k*32, 74, 20, 20, b) for k in range(6))+rect(224, 50, 56, 220, b)+rect(410, 36, 60, 236, b)+''.join(rect(224+k*20, 38, 13, 14, b) for k in range(3))+''.join(rect(410+k*22, 24, 14, 14, b) for k in range(3))+ridge(7, 266, 14, c); J = joints(166, 326, 190, dict(ua1=70, fa1=82, ua2=10, fa2=30)); k = dict(coat=d, coat2=d, leg=d, leg2=d, skin=d, hair=d, scarf=d, belt=d, boot=d); 
    try: B = body(J, 190, c=k)
    except Exception: B = body(J, 190, c=dict(coat=d))
    hd = J['h1']; return svg(o+line(hd[0], hd[1]+90, hd[0], hd[1]-160, d, 7)+path([(hd[0], hd[1]-186), (hd[0]-9, hd[1]-156), (hd[0]+9, hd[1]-156)], d)+path([(hd[0], hd[1]-146), (hd[0]+66, hd[1]-134), (hd[0], hd[1]-108)], d if not g else '#c2452d')+B, W, H)[..., :3]
@still('silhouette-readability', 'Four enemies as black shapes', 'Same outline four times: which one is which?', 'Four outlines: known at a glance')
def _(g):
    o = rect(0, 0, 476, 360, '#e9dcc0')+rect(0, 296, 476, 70, '#cbb88f'); d = '#1d2027'; k = {q: d for q in ('coat', 'coat2', 'leg', 'leg2', 'skin', 'hair', 'scarf', 'belt', 'boot')}; f = lambda x, h, p: body(joints(x, 298, h, p), h, c=k)
    if not g: o += ''.join(f(66+i*114, 150, dict(ua1=(20, 34, 10, 28)[i], fa1=(60, 70, 40, 80)[i], ua2=-8))+rect(66+i*114-(24 if i % 2 else 22), 160, 44, 10, d, 3) for i in range(4))
    else:
        o += f(60, 176, dict(ua1=86, fa1=92, ua2=70, fa2=60))+f'<path d="M112 146Q152 200 112 256" stroke="{d}" stroke-width="7" fill="none"/>'+line(112, 146, 112, 256, d, 1.5)+path([(38, 146), (62, 100), (84, 146)], d)
        o += path([(140, 298), (140, 226), (156, 190), (196, 172), (240, 188), (262, 232), (262, 298), (232, 298), (228, 270), (178, 270), (172, 298)], d)+circ(204, 170, 22, d)+path([(188, 160), (176, 132), (198, 152)], d)+path([(218, 160), (232, 132), (210, 152)], d)+rect(250, 196, 24, 84, d, 10)
        o += path([(292, 298), (306, 214), (326, 176), (346, 214), (366, 298)], d)+circ(326, 172, 14, d)+path([(300, 172), (326, 112), (352, 172)], d)+path([(296, 174), (356, 174), (350, 166), (302, 166)], d)+line(376, 298, 368, 130, d, 6)+circ(367, 122, 13, d)
        o += circ(430, 268, 26, d)+circ(446, 238, 17, d)+path([(434, 226), (430, 200), (444, 222)], d)+path([(452, 226), (462, 202), (460, 228)], d)+path([(404, 268), (380, 246), (392, 278)], d)+line(420, 290, 418, 300, d, 9)+line(442, 290, 446, 300, d, 9)
    return svg(o, W, H)[..., :3]
@still('scale-reference', 'A stone gate in the desert', 'Nothing to compare: it could be 3 m or 60 m', 'A door, steps, and a traveler: it is huge')
def _(g):
    o = sky2('#8fb9d2', '#f4dfb8', 360)+ridge(8, 250, 18, '#d9b987')+rect(118, 60, 74, 220, '#b98e5e')+rect(284, 60, 74, 220, '#a87d50')+rect(104, 36, 268, 40, '#c79c6a')+rect(104, 70, 268, 8, '#8f6a42')+rect(0, 276, 476, 90, '#dcb981')+path([(192, 280), (284, 280), (360, 360), (120, 360)], '#cfa970')
    if g: o += rect(149, 262, 9, 18, '#3a2616', 3)+''.join(rect(146+k*22 % 60, 100+k*26, 5, 7, '#5b3b24') for k in range(6))+''.join(rect(192, 276+k*3, 92, 1.4, '#a07a4c') for k in range(5))+body(joints(236, 300, 21, walk(.1)), 21, c=dict(coat='#c2452d'))+''.join(path([(330+a, 150+b), (336+a, 146+b), (342+a, 150+b)], 'none', '#4a3a2a', 1.4) for a, b in ((0, 0), (14, -10), (28, 2)))+line(306, 276, 306, 262, '#6b4326', 1.6)+path([(306, 262), (316, 265), (306, 268)], '#c2452d')
    return svg(o, W, H)[..., :3]
@still('color-script', 'Five chapters of one adventure', 'Same colors in every chapter: no change of mood', 'Each chapter has its own color and mood')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); C = [('Home', '#ffd98a', '#f4a259', '#7a5a3a'), ('Forest', '#bfe0b0', '#5fa06a', '#1f4a38'), ('Loss', '#8fa0b8', '#54657f', '#1f2738'), ('Fire', '#ffb347', '#d2452d', '#3a1418'), ('Return', '#fdd6d0', '#e59aa8', '#6b4a78')]
    for i, (n, a, b, c) in enumerate(C):
        x = 12+i*92; a, b, c = (a, b, c) if g else ('#a9cbe0', '#7fae7a', '#3f5a48'); o += f'<svg x="{x}" y="28" width="84" height="250" viewBox="0 0 84 250">'+f'<linearGradient id="cs{i}{int(g)}" x2="0" y2="1"><stop stop-color="{b}"/><stop offset=".75" stop-color="{a}"/></linearGradient>'+rect(0, 0, 84, 250, f'url(#cs{i}{int(g)})')+circ((60, 24, 42, 58, 26)[i], (84, 60, 46, 70, 96)[i], 15, a)+path([(0, 250), (0, 170), (26, 138), (50, 168), (84, 146), (84, 250)], b)+path([(0, 250), (0, 206), (40, 194), (84, 210), (84, 250)], c)+pine(12, 214, 60, c, c)+circ(50, 172, 5, c)+path([(43, 202), (47, 176), (54, 176), (58, 202)], c)+'</svg>'+txt(x+42, 304, n, 14.5, '#dfe5ef', 'middle')
    return svg(o, W, H)[..., :3]
@still('sightline', 'Coming around a corner into a plaza', 'A wagon blocks the view of the exit', 'Clear line of sight to the gate')
def _(g):
    o = rect(0, 0, 476, 360, '#c9b48c')+''.join(line(x, 0, x, 360, '#bda67d', 1) for x in range(0, 480, 34))+''.join(line(0, y, 476, y, '#bda67d', 1) for y in range(0, 360, 34)); w = '#6d5a48'; o += rect(0, 0, 476, 24, w)+rect(0, 0, 24, 220, w)+rect(0, 210, 180, 24, w)+rect(452, 0, 24, 90, w)+rect(452, 166, 24, 200, w)+rect(0, 336, 476, 24, w)+rect(452, 90, 24, 76, '#ffd23f')+txt(442, 82, 'exit', 15, '#4a3a1a', 'end'); p = (176, 288); wag = (300, 196) if not g else (330, 288)
    if g: o += path([p, (452, 90), (452, 166)], '#12753f').replace('/>', ' fill-opacity=".35"/>')
    else: o += path([p, (272, 176), (322, 162), (318, 240)], '#a3262b').replace('/>', ' fill-opacity=".3"/>')
    o += f'<g transform="translate({wag[0]} {wag[1]}) rotate({24 if not g else 0})">'+rect(-46, -30, 92, 60, '#8a5a34', 4)+''.join(line(-46, -18+k*12, 46, -18+k*12, '#6b4326', 2) for k in range(4))+rect(-40, -38, 18, 8, '#2a211b', 2)+rect(22, -38, 18, 8, '#2a211b', 2)+rect(-40, 30, 18, 8, '#2a211b', 2)+rect(22, 30, 18, 8, '#2a211b', 2)+'</g>'+circ(230, 110, 34, '#7f97a8')+circ(230, 110, 24, '#5fa8c2')+circ(110, 90, 20, '#4f7f48')+circ(380, 60, 18, '#4f7f48')+circ(*p, 13, '#c2452d', 1, '#fff', 4); return svg(o, W, H)[..., :3]
@still('navigation-mesh', 'A guard walks from the door to the fire', 'Straight line: the guard gets stuck at a table', 'Navmesh: walkable area known, path goes around')
def _(g):
    o = rect(0, 0, 476, 360, '#8d6f4e')+''.join(line(0, y, 476, y, '#7d6143', 2) for y in range(24, 360, 26)); T = [(150, 70, 90, 150), (300, 150, 100, 130)]; a, b = (62, 180), (430, 96)
    if g:
        pg = [[(24, 24), (138, 24), (138, 336), (24, 336)], [(138, 24), (452, 24), (452, 58), (138, 58)], [(252, 58), (452, 58), (452, 138), (252, 138)], [(252, 138), (288, 138), (288, 336), (252, 336)], [(138, 232), (252, 232), (252, 336), (138, 336)], [(288, 292), (452, 292), (452, 336), (288, 336)], [(412, 138), (452, 138), (452, 292), (412, 292)]]; o += ''.join(path(p+[p[0]], '#5fc7e0', '#dff6fc', 2).replace('/>', ' fill-opacity=".42"/>') for p in pg)
    o += rect(0, 0, 476, 14, '#4a3a2c')+rect(0, 346, 476, 14, '#4a3a2c')+rect(0, 0, 14, 360, '#4a3a2c')+rect(462, 0, 14, 360, '#4a3a2c')+rect(0, 152, 14, 56, '#d6a05c')+''.join(rect(x, y, w, h, '#5b3b24', 6)+rect(x+6, y+6, w-12, h-12, '#75502f', 4)+circ(x+w*.3, y+h*.3, 9, '#d9d3c4')+circ(x+w*.65, y+h*.7, 9, '#d9d3c4') for x, y, w, h in T)+circ(434, 92, 20, '#ff9a3c')+circ(434, 92, 10, '#fff1b8')
    P = [a, (138, 232), (252, 232), (290, 128), (412, 104)] if g else [a, (136, 160)]; P = [a, (138, 58), (252, 58), (410, 88)] if g else P; o += path(P, 'none', '#12753f' if g else '#a3262b', 7)+(circ(*P[-1], 0, '#fff')); q = P[-1] if not g else (196, 58); 
    if not g: o += path([(136, 146), (144, 154), (156, 142), (150, 158), (164, 166), (148, 168), (144, 182), (138, 168)], '#ffd23f', '#a3262b', 2)
    return svg(o+circ(*q, 17, '#4f6f9f', 1, '#fff', 3)+circ(q[0], q[1], 9, '#3b2418')+(circ(*a, 17, 'none', 1, '#fff', 3) if g else ''), W, H)[..., :3]
@still('lock-and-key', 'Order of rooms in a small dungeon', 'Key first, then the door: no goal, no surprise', 'Door first: the player remembers it, then returns')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); door = lambda x, y: rect(x-24, y-30, 48, 60, '#8a3b2b', 5)+circ(x, y-4, 9, '#ffd23f')+path([(x-5, y+18), (x-3, y-2), (x+3, y-2), (x+5, y+18)], '#ffd23f'); key = lambda x, y: circ(x-13, y, 11, 'none', 1, '#ffd23f', 6)+line(x-2, y, x+24, y, '#ffd23f', 6)+line(x+16, y, x+16, y+11, '#ffd23f', 5)+line(x+24, y, x+24, y+11, '#ffd23f', 5); R_ = lambda x, y, c='#2b3650': rect(x-44, y-42, 88, 84, c, 8, 1, '#55678a', 2.5); st = lambda x, y: body(joints(x, y+30, 62, walk(.1)), 62)
    tr = lambda x, y: rect(x-24, y-10, 48, 28, '#8a5a34', 3)+rect(x-24, y-18, 48, 12, '#a8703f', 5)+rect(x-4, y-10, 8, 10, '#ffd23f')
    if not g: X = [(60, 180), (178, 180), (296, 180), (414, 180)]; o += ''.join(line(X[i][0]+44, 180, X[i+1][0]-44, 180, '#8fa0b8', 6) for i in range(3))+''.join(R_(*p) for p in X)+st(*X[0])+key(*X[1])+door(*X[2])+tr(*X[3])+''.join(txt(X[i][0], 250, i+1, 18, '#aab6c8', 'middle') for i in range(4))
    else: A, D, K, F, Z = (60, 110), (238, 110), (238, 268), (60, 268), (414, 110); o += line(104, 110, 194, 110, '#8fa0b8', 6)+line(282, 110, 370, 110, '#8fa0b8', 6)+arrow(60, 152, 60, 222, '#46d07f', 6)+line(104, 268, 194, 268, '#46d07f', 6)+arrow(238, 224, 238, 158, '#46d07f', 6)+''.join(R_(*p) for p in (A, D, K, F, Z))+st(*A)+door(*D)+key(*K)+tr(*Z)+slime_(60, 288)+txt(150, 98, '1 seen', 14.5, '#fff', 'middle')+txt(150, 256, '2 search', 14.5, '#46d07f', 'middle')+txt(252, 196, '3 return and open', 14.5, '#46d07f')
    return svg(o, W, H)[..., :3]
def slime_(x, y): return path([(x-26, y), (x-26, y-22), (x-12, y-38), (x+12, y-38), (x+26, y-22), (x+26, y)], '#8a5fc7')+circ(x-9, y-20, 4, '#1d1230')+circ(x+9, y-20, 4, '#1d1230')
@still('intensity-curve', 'How tense each minute of a mission is', 'Always at maximum: players get numb and tired', 'Peaks with rests: each peak is higher')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); f = (lambda u: .86+.05*math.sin(u*40)) if not g else (lambda u: float(np.interp(u, [0, .1, .24, .34, .52, .64, .72, .88, .94, 1], [.12, .2, .5, .16, .72, .3, .22, 1, .5, .1]))); q = np.array([f(u) for u in np.linspace(0, 1, 200)]); q = ndi.gaussian_filter1d(q, 5); P = [(50+400*i/199, 280-226*v) for i, v in enumerate(q)]; o += path([*P, (450, 280), (50, 280)], '#46d07f' if g else '#ff6b5e').replace('/>', ' fill-opacity=".2"/>')+path(P, 'none', '#46d07f' if g else '#ff6b5e', 5)+line(50, 280, 450, 280, '#55606f', 2)+f'<text transform="translate(34 170) rotate(-90)" font-size="14" font-weight="600" fill="#aab6c8" text-anchor="middle">Tension</text>'
    for u, n in ((.07, 'arrive'), (.24, 'ambush'), (.52, 'chase'), (.70, 'camp'), (.88, 'boss')): o += txt(50+400*u, 304, n, 14, '#dfe5ef', 'middle')
    return svg(o+txt(50, 334, '0 min', 13, '#8fa0b8')+txt(450, 334, '20 min', 13, '#8fa0b8', 'end'), W, H)[..., :3]
