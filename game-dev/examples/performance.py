from flat import *
DK = rect(0, 0, 476, 360, '#141a26'); G_, R_, B_, Y_, P_, O_, T_ = '#46d07f', '#ff6b5e', '#5fb4ff', '#ffd23f', '#c79bff', '#ff9a5e', '#5fd6c9'
def bar(x, y, w, h, c, t='', fs=13, fg='#10151f'): return rect(x, y, max(w-1.5, 1), h, c, 3)+(txt(x+w/2, y+h/2+fs*.36, t, fs, fg, 'middle') if t and w > len(t)*fs*.5 else '')
def vlabel(x, y, t): return f'<text transform="translate({x} {y}) rotate(-90)" font-size="13.5" font-weight="600" fill="#aab6c8" text-anchor="middle">{t}</text>'
@still('frame-budget', 'One frame of a 60 fps game, 16.7 ms', 'Nobody set limits: 23.4 ms, so it misses', 'Each part has a limit: 14.6 ms, with room left')
def _(g):
    N = ('Shadows', 'Objects', 'Lighting', 'Effects', 'Post', 'Interface'); C = (P_, B_, Y_, O_, T_, '#e6e8ee'); A = (6.1, 5.2, 4.6, 4.3, 2.2, 1.0) if not g else (3.0, 4.2, 3.0, 2.2, 1.6, .6); L = (3.2, 4.4, 3.2, 2.4, 1.7, .7); o = DK; X = lambda m: 24+m*17.6; x = 0
    for n, c, a in zip(N, C, A): o += bar(X(x), 40, a*17.6, 58, c); x += a
    o += line(X(16.7), 24, X(16.7), 112, '#fff', 3, '6 5')+txt(X(16.7), 18, '16.7 ms', 13.5, '#fff', 'middle')+txt(24, 122, f'{x:.1f} ms', 17, G_ if g else R_, 'start', 700)
    for i, (n, c, a, l) in enumerate(zip(N, C, A, L)): y = 142+i*34; o += txt(100, y+17, n, 14, '#dfe5ef', 'end')+rect(112, y, 250, 24, '#1f2839', 4)+bar(112, y, a*38, 24, c)+(line(112+l*38, y-3, 112+l*38, y+27, '#fff', 3) if g else '')+txt(456, y+17, f'{a:.1f}'+(f' / {l:.1f}' if g else ' ms'), 13.5, '#dfe5ef', 'end')
    return svg(o, W, H)[..., :3]
@still('cpu-bound-gpu-bound', 'A city scene runs at 38 fps', 'Guess: lower the resolution. Still 38 fps', 'Measure: the CPU is late, so fix the CPU')
def _(g):
    o = DK; D = [(26, 14), (26, 6)] if not g else [(26, 14), (13, 14)]; T = ('Before', 'After halving the resolution' if not g else 'After moving AI off the main thread')
    for i, (c, q) in enumerate(D):
        y = 24+i*164; m = max(c, q); o += rect(14, y, 448, 148, '#1f2839', 8)+txt(28, y+26, T[i], 14.5, '#dfe5ef')+txt(74, y+63, 'CPU', 14, '#aab6c8', 'end')+txt(74, y+107, 'GPU', 14, '#aab6c8', 'end')+bar(86, y+42, c*13.4, 32, O_, f'{c} ms', 14)+bar(86, y+86, q*13.4, 32, B_, f'{q} ms', 14)+(rect(86+q*13.4, y+86, (m-q)*13.4, 32, 'none', 3, 1, '#55678a', 2).replace('/>', ' stroke-dasharray="4 4"/>')+(txt(86+(q+m)/2*13.4, y+107, 'waits', 13, '#8fa0b8', 'middle') if m-q > 4 else '') if m > q+1 else '')+txt(448, y+26, f'{1000//m} fps', 17, (R_ if 1000//m < 60 else G_), 'end', 700)
    return svg(o, W, H)[..., :3]
@still('gpu-profiling', 'The frame costs 24 ms: why?', 'Total only: you guess what to change', 'Time per pass: hair shadows cost 9.8 ms')
def _(g):
    o = DK
    if not g: o += rect(24, 60, 428, 200, '#1f2839', 10)+txt(238, 130, 'GPU time', 17, '#aab6c8', 'middle')+txt(238, 200, '24.1 ms', 54, R_, 'middle', 700)+txt(238, 300, 'Lower everything?', 17, '#dfe5ef', 'middle')
    else:
        L = (('Shadow maps', 11.6, 0, P_), ('town', 1.8, 1, '#7a6aa8'), ('hair', 9.8, 1, R_), ('Objects', 4.1, 0, B_), ('Lighting', 3.9, 0, Y_), ('Fog', 1.6, 0, T_), ('Post', 2.0, 0, O_), ('Interface', .9, 0, '#e6e8ee')); x = 0
        for i, (n, a, d, c) in enumerate(L):
            y = 22+i*41; o += (rect(8, y-5, 460, 37, R_, 6, .18) if n == 'hair' else '')+txt(24+d*20, y+19, n, 14.5, '#fff' if n == 'hair' else '#dfe5ef')+bar(136+x*11.4, y, a*11.4, 27, c)+txt(456, y+19, f'{a}', 14.5, R_ if n == 'hair' else '#dfe5ef', 'end', 700 if n == 'hair' else 600); x += a if d or n != 'Shadow maps' else 0
    return svg(o, W, H)[..., :3]
def rocks(n, seed=2): r = np.random.default_rng(seed); return [(r.uniform(20, 440), r.uniform(0, 1), r.integers(0, 3)) for _ in range(n)]
@still('draw-call-batching', 'Forty crates in a yard', 'One draw call per crate: 40 orders to the GPU', 'Same material grouped: 2 orders, same picture')
def _(g):
    o = sky2('#9cc0d2', '#e9dfc8', 360)+rect(0, 74, 476, 160, '#a89a80'); k = 0; C = ('#a8703f', '#4f7f9a')
    for j in range(4):
        for i in range(10):
            s = 26+j*3; x, y = 40+i*44+(j % 2)*6, 104+j*38; m = int((i*7+j*3) % 5 == 0); o += rect(x-s/2, y-s, s, s, C[m], 2)+rect(x-s*.36, y-s*.86, s*.72, s*.72, 'none', 1, 1, ('#7a4d28', '#345a70')[m], 2.5)+(rect(x-s/2-2, y-s-2, s+4, s+4, 'none', 3, 1, ('#ffd23f', '#ffffff')[m] if g else f'hsl({(i*10+j*97)*9 % 360},90%,62%)', 2.5))
    o += rect(0, 236, 476, 130, '#141a26')+txt(20, 262, 'Orders sent by the CPU', 14, '#aab6c8')
    if not g: o += ''.join(bar(20+(k % 20)*22, 274+(k//20)*30, 21, 25, R_, '', 10) for k in range(40))
    else: o += bar(20, 274, 150, 55, C[0], '32 brown', 15, '#fff')+bar(174, 274, 100, 55, C[1], '8 blue', 15, '#fff')
    return svg(o, W, H)[..., :3]
@still('overdraw', 'Smoke over a street, heat map of repeated work', 'Big empty cards: pixels are painted 15 times', 'Tight, fewer cards: 3 times at most')
def _(g):
    x, y = grid(); X, Y = x/1.5, y/1.5; r = np.random.default_rng(7); C = np.ones((H, W)); o = ''
    for k in range(14 if not g else 9):
        cx, cy, s = 238+r.normal(0, 42), 170+r.normal(0, 30), 150+r.random()*70
        if not g: m = (abs(X-cx) < s*.72) & (abs(Y-cy) < s*.62); o += rect(cx-s*.72, cy-s*.62, s*1.44, s*1.24, 'none', 0, 1, '#fff', 1.2).replace('/>', ' stroke-opacity=".55"/>')
        else: a = np.linspace(0, 2*math.pi, 9); q = 238+(k % 3-1)*92+r.normal(0, 6), 180+(k//3-1)*70+r.normal(0, 6), 56; m = np.hypot(X-q[0], Y-q[1]) < q[2]; o += path([(q[0]+q[2]*math.cos(b), q[1]+q[2]*math.sin(b)) for b in a], 'none', '#fff', 1.2, 'stroke-opacity=".55"')
        C += m
    v = np.clip((C-1)/14, 0, 1); S_ = np.array([[.05, .10, .28], [.10, .42, .62], [.22, .74, .42], [.96, .85, .25], [.95, .35, .2], [1, .95, .95]]); f = v*5; i = np.clip(f.astype(int), 0, 4); im = S_[i]+(S_[i+1]-S_[i])*(f-i)[..., None]
    return draw(im, o+''.join(rect(130+k*18, 326, 18, 14, '#%02x%02x%02x' % tuple(int(c*255) for c in S_[min(int(k/12*5), 4)]+(S_[min(int(k/12*5)+1, 5)]-S_[min(int(k/12*5), 4)])*((k/12*5) % 1))) for k in range(12))+txt(122, 338, '1x', 14, '#fff', 'end')+txt(354, 338, '15x', 14, '#fff'))
@still('depth-prepass', 'Three houses, one in front of another', 'Drawn back to front: hidden walls are shaded', 'Depth first: only visible pixels are shaded')
def _(g):
    def hs(x, y, s, c, r): return rect(x-s*.5, y-s*.62, s, s*.62, c)+path([(x-s*.6, y-s*.6), (x, y-s*1.05), (x+s*.6, y-s*.6)], r)+rect(x-s*.12, y-s*.34, s*.24, s*.34, '#5b3b24')
    o = DK+txt(20, 30, 'Shading work', 14.5, '#aab6c8'); A = ((96, 1.5, '#9db0c4', '#6d8299'), (100, 1.85, '#d9c08f', '#a8804a'), (112, 2.3, '#e8dcc0', '#a34a35')); Z = [(118, 178, 104, *A[0][2:]), (164, 200, 124, *A[1][2:]), (112, 234, 140, *A[2][2:])]; o += rect(14, 44, 254, 206, '#86b4d0', 6)+rect(14, 206, 254, 44, '#7f9a55', 0)+''.join(hs(*z) for z in Z)
    for i, z in enumerate(Z):
        y = 44+i*70; o += rect(290, y, 172, 62, '#1f2839', 6)+f'<svg x="290" y="{y}" width="70" height="62" viewBox="{z[0]-z[2]*.62} {z[1]-z[2]*1.08} {z[2]*1.24} {z[2]*1.1}">'+(hs(*z) if not g or i == 2 else f'<clipPath id="pp{i}"><path clip-rule="evenodd" d="M-99-99H600V600H-99Z M{Z[2][0]-70} {Z[2][1]}V{Z[2][1]-84}H{Z[2][0]-84}L{Z[2][0]} {Z[2][1]-147}L{Z[2][0]+84} {Z[2][1]-84}H{Z[2][0]+70}V{Z[2][1]}Z"/></clipPath><g clip-path="url(#pp{i})">{hs(*z)}</g>')+'</svg>'+txt(374, y+38, ('100%' if not g else ('12%', '49%', '100%')[i]), 17, '#fff' if g or i == 2 else R_)
    w = (1.0 if not g else .62); o += rect(14, 286, 448, 34, '#1f2839', 5)+bar(14, 286, 448*w, 34, G_ if g else R_, f'{"2.8" if g else "4.5"} ms of shading', 15); return svg(o, W, H)[..., :3]
@still('async-compute', 'What the GPU does during shadow drawing', 'One queue: lighting math waits for shadows', 'Second queue: both run at once, 3.5 ms saved')
def _(g):
    o = DK; X = lambda m: 24+m*26; y1, y2 = 74, 164; o += txt(24, y1-12, 'Graphics queue', 14.5, '#aab6c8')+txt(24, y2-12, 'Compute queue', 14.5, '#aab6c8')+rect(24, y1, 430, 50, '#1f2839', 5)+rect(24, y2, 430, 50, '#1f2839', 5); A = [('Shadows', 5, P_), ('AO + fog', 4, T_), ('Objects', 4, B_), ('Post', 3, O_)] if not g else [('Shadows', 5.5, P_), ('Objects', 4, B_), ('Post', 3, O_)]; x = 0
    for n, a, c in A: o += bar(X(x), y1, a*26, 50, c, n, 14.5); x += a
    if g: o += bar(X(.5), y2, 4.6*26, 50, T_, 'AO + fog', 14.5)
    return svg(o+line(X(x), 40, X(x), 236, '#fff', 3, '6 5')+txt(min(X(x), 430), 272, f'{x} ms', 24, G_ if g else R_, 'middle', 700)+txt(238, 330, 'Shadows leave the GPU\u2019s math units idle', 14, '#8fa0b8', 'middle'), W, H)[..., :3]
def ftg(f, o='', lim=16.7, mx=70, y0=300, h=236):
    n = len(f); return o+''.join(rect(48+i*410/n, y0-min(v, mx)/mx*h, 410/n-1, min(v, mx)/mx*h, R_ if v > 34 else O_ if v > lim+2 else G_, 0) for i, v in enumerate(f))+line(48, y0-lim/mx*h, 458, y0-lim/mx*h, '#fff', 2, '6 5')+txt(44, y0-lim/mx*h+5, '16.7', 12, '#dfe5ef', 'end')+vlabel(22, y0-h/2, 'Frame time, ms')
@still('shader-precompilation', 'First minute of a new game', 'Shaders built on first use: a freeze each time', 'Built while loading: smooth from the start')
def _(g):
    r = np.random.default_rng(3); f = 13.4+r.random(90)*2; T = {9: ('fire', 66), 27: ('ice', 48), 41: ('boss', 70), 66: ('rain', 56)}
    if not g:
        for i, (n, v) in T.items(): f[i] = v; f[i+1] = 24
    return svg(DK+ftg(f)+''.join(txt(48+(i+.5)*410/90, 46 if v > 60 else 300-v/70*236-8, n, 14, R_ if not g else '#55678a', 'middle') if not g else txt(48+(i+.5)*410/90, 228, n, 14, '#dfe5ef', 'middle')+line(48+(i+.5)*410/90, 233, 48+(i+.5)*410/90, 250, '#dfe5ef', 1.5) for i, (n, v) in T.items())+txt(252, 334, 'first time each effect appears', 14, '#8fa0b8', 'middle'), W, H)[..., :3]
@still('frame-pacing', 'Both games show 30 frames per second', 'Uneven: 17 ms, then 50 ms. It stutters', 'Even: one new picture every 33 ms')
def _(g):
    o = DK; T = np.cumsum([0]+([33.3]*10 if g else [16.7, 50, 16.7, 50, 33.3, 16.7, 50, 16.7, 50, 33.3])); X = lambda t: 30+t*1.25; o += ''.join(line(X(k*16.67), 50, X(k*16.67), 170, '#2f3a52', 1.5) for k in range(21))
    for i in range(10): w = (T[i+1]-T[i])*1.25; o += bar(X(T[i]), 70, w, 70, (G_ if g else O_ if w < 30 else R_ if w > 50 else G_), f'{T[i+1]-T[i]:.0f}', 13)
    o += txt(30, 40, 'How long each picture stays on screen, ms', 14, '#aab6c8')+rect(0, 208, 476, 160, '#7db3cf')+rect(0, 316, 476, 50, '#6a9a4a')
    P = [30+t*1.2 for t in T[:9]]; ideal = [i*33.3*1.2+30 for i in range(9)]; o += ''.join(f'<g opacity="{.35+.65*(i/8):.2f}">'+body(joints(P[i] if not g else ideal[i], 318, 66, run(i*.17 % 1)), 66)+'</g>' for i in range(9)); return svg(o, W, H)[..., :3]
@still('one-percent-low', 'Two builds, both average 60 fps', 'Average only: the freezes stay hidden', '1% low shown: 14 fps, so the hitches are found')
def _(g):
    r = np.random.default_rng(8); f = 14.6+r.random(100)*1.4; f[[22, 58, 83]] = (71, 66, 70); o = DK
    if not g: return svg(o+rect(24, 40, 428, 130, '#1f2839', 10)+txt(48, 82, 'Average', 17, '#aab6c8')+txt(48, 142, '60 fps', 48, G_, 'start', 700)+txt(428, 132, 'passed', 20, G_, 'end')+rect(24, 196, 428, 120, '#1f2839', 10)+txt(48, 238, 'Players say', 15, '#aab6c8')+txt(48, 278, '"It keeps freezing in fights."', 19, '#fff'), W, H)[..., :3]
    return svg(o+rect(24, 14, 206, 74, '#1f2839', 8)+txt(38, 38, 'Average', 14, '#aab6c8')+txt(38, 74, '60 fps', 27, G_, 'start', 700)+rect(246, 14, 206, 74, '#1f2839', 8)+txt(260, 38, '1% low', 14, '#aab6c8')+txt(260, 74, '14 fps', 27, R_, 'start', 700)+ftg(f, y0=330, h=216), W, H)[..., :3]
@still('variable-rate-shading', 'How much work each part of a race gets', 'Every pixel shaded, even in the blurred road', 'Full detail in the middle, less in the blur')
def _(g):
    x, y = grid(); X, Y = x/1.5-238, y/1.5-150; o = sky2('#6fa0c4', '#f0dcc0', 160).replace('height="160"', 'height="160"')+ridge_(150)+rect(0, 150, 476, 212, '#6f8f4a')+path([(222, 150), (254, 150), (520, 360), (-44, 360)], '#565b64')+''.join(path([(238-1.5*k, 150+k*k*4.2), (238+1.5*k, 150+k*k*4.2), (238+2.2*k, 150+(k+.5)**2*4.2), (238-2.2*k, 150+(k+.5)**2*4.2)], '#f4f0e6') for k in range(1, 8)); cr = path([(176, 268), (190, 226), (206, 208), (270, 208), (286, 226), (300, 268), (300, 300), (176, 300)], '#c2452d')+path([(202, 228), (212, 213), (264, 213), (274, 228)], '#22333f')+rect(184, 248, 26, 12, '#ffb3a3', 3)+rect(266, 248, 26, 12, '#ffb3a3', 3)+rect(180, 298, 26, 16, '#1d2026', 4)+rect(270, 298, 26, 16, '#1d2026', 4)
    im = svg(o, W, H)[..., :3]; yy, xx = np.mgrid[0:H, 0:W].astype(float); cx, cy = W/2, 225; acc = 0
    for k in np.linspace(1, .84, 14): acc = acc+np.stack([ndi.map_coordinates(im[..., c], [cy+(yy-cy)*k, cx+(xx-cx)*k], order=1, mode='nearest') for c in range(3)], -1)/14
    im = draw(acc, cr); d = np.maximum(abs(X)/238, abs(Y+10)/190); bx, by = (x//42).astype(int), (y//42).astype(int); d2 = np.maximum(abs((bx+.5)*42/1.5-238)/238, abs((by+.5)*42/1.5-225)/250); lv = np.where(d2 < .5, 0, np.where(d2 < .76, 1, 2)) if g else np.zeros_like(bx); c = np.array([[.95, .30, .25], [.98, .80, .25], [.27, .80, .50]])[lv]; e = ((x % 42) < 1.5) | ((y % 42) < 1.5); im = im*.62+c*.38; im = np.where(e[..., None], im*.7+c*.3, im)
    return draw(im, rect(12, 322, 452, 28, '#111820', 6, .88)+''.join(rect(24+k*148, 329, 14, 14, q, 3)+txt(46+k*148, 341, n, 13.5) for k, (n, q) in enumerate((('every pixel', '#f24d40'), ('1 of 2 x 2', '#facc40'), ('1 of 4 x 4', '#45cc80')))))
def ridge_(y): q = noise(4, 256, 40, 5, 4)[1]; return path([(0, y+2)]+[(476*i/60, y-40*q[int(i*4)]) for i in range(61)]+[(476, y+2)], '#8fa8a0')
@still('object-pooling', 'Memory during a machine gun burst', 'New bullet each shot: cleanup freezes the game', '200 bullets made once and used again')
def _(g):
    o = DK; P = []; r = np.random.default_rng(1)
    for i in range(200): u = i/199; P.append((40+u*416, 160-(18+92*((u*3) % 1)) if not g else 160-34))
    o += txt(40, 34, 'Memory in use', 14.5, '#aab6c8')+path([*P, (456, 160), (40, 160)], P_).replace('/>', ' fill-opacity=".25"/>')+path(P, 'none', P_, 4)+line(40, 160, 456, 160, '#55606f', 2); f = 12+r.random(80)*2; 
    if not g:
        for k in (26, 53, 79): f[k] = 48
    o += txt(40, 196, 'Frame time', 14.5, '#aab6c8')+''.join(rect(40+i*5.2, 326-v*2.2, 4.2, v*2.2, R_ if v > 20 else G_) for i, v in enumerate(f))+line(40, 326-16.7*2.2, 456, 326-16.7*2.2, '#fff', 1.5, '5 5')+(''.join(txt(40+k*5.2-4, 214+4, 'cleanup', 13.5, R_, 'end') for k in (26, 53, 79)) if not g else ''); return svg(o, W, H)[..., :3]
@still('data-oriented-design', 'Moving 10,000 enemies each frame', 'Objects: positions hidden among unused data', 'Arrays: positions packed side by side')
def _(g):
    o = DK+txt(20, 34, 'What the CPU loads from memory', 14.5, '#aab6c8'); C = (G_, '#3a455e', '#3a455e', '#3a455e', '#3a455e', '#3a455e', '#3a455e', '#3a455e'); N = ('pos', 'name', 'items', 'AI', 'mesh', 'sound', 'team', 'log')
    for j in range(4):
        y = 50+j*50; o += rect(16, y-4, 444, 42, 'none', 6, 1, '#6b7690', 1.5)
        for i in range(8): p = g or i == 0; o += rect(20+i*55, y, 51, 34, G_ if p else '#2b3650', 4)+txt(45.5+i*55, y+22, f'pos {j*8+i+1}' if g else (f'pos {j+1}' if i == 0 else N[i]), 13, '#10151f' if p else '#8fa0b8', 'middle')
    o += txt(20, 276, 'Used from each load', 14, '#aab6c8')+txt(456, 276, '100%' if g else '12%', 16, G_ if g else R_, 'end', 700)+rect(20, 286, 436, 18, '#2b3650', 4)+rect(20, 286, 436*(1 if g else .125), 18, G_ if g else R_, 4)+txt(20, 336, 'each frame = one 64-byte load' if False else 'Each outlined row is one 64-byte load', 13.5, '#8fa0b8'); return svg(o, W, H)[..., :3]
@still('job-system', 'One frame on an 8-core processor', 'All on one core: 22 ms, seven cores sleep', 'Split into small jobs: 7 ms on all cores')
def _(g):
    o = DK; X = lambda m: 74+m*15.4; J = [('AI', 7, O_), ('Animation', 6, P_), ('Physics', 5, B_), ('Culling', 4, T_)]; r = np.random.default_rng(5)
    for k in range(8): o += txt(64, 40+k*34, f'Core {k+1}', 13, '#aab6c8', 'end')+rect(74, 22+k*34, 384, 27, '#1f2839', 4)
    if not g:
        x = 0
        for n, a, c in J: o += bar(X(x), 22, a*15.4, 27, c, n, 13); x += a
    else:
        for k in range(8): 
            x = 0
            for i, (n, a, c) in enumerate(J):
                for z in range(2): w = a/8*1.12*r.uniform(.8, 1.2); o += bar(X(x), 22+k*34, w*15.4, 27, c); x += w
        x = 7
    return svg(o+line(X(x), 14, X(x), 300, '#fff', 3, '6 5')+txt(X(x) if x > 9 else 110, 332, f'{x} ms', 22, G_ if g else R_, 'middle', 700)+(''.join(rect(190+i*70, 316, 13, 13, c, 3)+txt(207+i*70, 328, n[:7] if n != 'Animation' else 'Anim', 12.5, '#dfe5ef') for i, (n, a, c) in enumerate(J)) if g else ''), W, H)[..., :3]
@still('time-slicing', '60 enemies look for a path at once', 'All in one frame: a 90 ms freeze', '6 per frame: done in 10 frames, no freeze')
def _(g):
    r = np.random.default_rng(4); f = 9+r.random(40); w = np.zeros(40)
    if g: w[8:18] = 5
    else: w[8] = 81
    mx = 92; h = 250; y0 = 310; o = DK+vlabel(22, 180, 'Frame time, ms')+''.join(rect(48+i*10.3, y0-f[i]/mx*h, 9, f[i]/mx*h, '#55678a')+rect(48+i*10.3, y0-(f[i]+w[i])/mx*h, 9, w[i]/mx*h, G_ if g else R_) for i in range(40))+line(48, y0-16.7/mx*h, 458, y0-16.7/mx*h, '#fff', 2, '6 5')+txt(44, y0-16.7/mx*h+5, '16.7', 12, '#dfe5ef', 'end')
    return svg(o+(txt(150, 80, 'path search, 60 enemies', 14.5, R_) if not g else txt(130, 236, 'path search, 6 enemies each', 14.5, G_)), W, H)[..., :3]
@still('render-graph', 'Passes and the memory they need', 'By hand: 5 big textures live all frame', 'Render graph: life known, 2 textures are reused')
def _(g):
    o = DK; N = ('Depth', 'Shadow', 'Light', 'Bloom', 'Final'); T = ('depth', 'shadow mask', 'light', 'bloom', 'final'); L = [(0, 2), (1, 2), (2, 3), (3, 4), (4, 4)]; X = lambda i: 112+i*70
    o += ''.join(rect(X(i), 18, 64, 30, '#33405e', 5)+txt(X(i)+32, 38, n, 13, '#fff', 'middle') for i, n in enumerate(N)); C = (B_, P_, Y_, O_, G_)
    if not g: o += ''.join(txt(104, 82+k*42, t, 13, '#dfe5ef', 'end')+rect(X(0), 64+k*42, 344, 28, C[k], 4, .25)+rect(X(a), 64+k*42, (b-a)*70+64, 28, C[k], 4) for k, (t, (a, b)) in enumerate(zip(T, L)))
    else:
        for y, s in enumerate(([0, 3], [1, 2+0, 4])):
            pass
        R = [[(0, 0, 2), (3, 3, 4)], [(1, 1, 2)], [(2, 2, 3), (4, 4, 4)]]
        for k, q in enumerate(R): o += txt(104, 92+k*62, f'memory {k+1}', 13, '#dfe5ef', 'end')+rect(X(0), 70+k*62, 344, 36, '#1f2839', 4)+''.join(bar(X(a), 70+k*62, (b-a)*70+64, 36, C[t], T[t], 13) for t, a, b in q)
    v = 160 if not g else 96; o += txt(24, 306, 'Texture memory', 14, '#aab6c8')+rect(24, 316, 340, 22, '#1f2839', 4)+rect(24, 316, 340*v/160, 22, G_ if g else R_, 4)+txt(456, 334, f'{v} MB', 19, G_ if g else R_, 'end', 700); return svg(o, W, H)[..., :3]
@still('bindless-resources', 'Drawing 1,000 objects with different textures', 'Stops to plug in textures before every draw', 'All textures in one table, picked by number')
def _(g):
    return code("""for obj in objects:          # 1,000
!    bind_texture(0, obj.color)
!    bind_texture(1, obj.normal)
!    bind_texture(2, obj.rough)
!    draw(obj.mesh)
 
# 3,000 texture changes
# 1,000 draw calls""" if not g else """// CPU: once, for all textures
bind_table(all_textures)
draw_indirect(all_objects)
 
// Shader: each object has a number
+let m = materials[object.material];
+let c = textures[m.color_id];
+let color = sample(c, uv);""")
@still('streaming-pool', 'Texture memory while driving through a city', 'No limit: memory runs out and it crashes', 'Pool of 3 GB: old textures leave first')
def _(g):
    o = DK; mx = 6.; Y = lambda v: 290-v/mx*230; f = (lambda u: 1.2+u*5.6) if not g else (lambda u: min(1.2+u*5.6, 2.8+.1*math.sin(u*46))); E = 1. if g else .78; P = [(52+400*u, Y(f(u))) for u in np.linspace(0, E, 160)]; lim = 3. if g else 5.4; o += path([*P, (52+400*E, 290), (52, 290)], G_ if g else R_).replace('/>', ' fill-opacity=".22"/>')+path(P, 'none', G_ if g else R_, 5)+line(52, Y(lim), 452, Y(lim), '#fff', 2.5, '6 5')+txt(56, Y(lim)-8, 'pool limit, 3 GB' if g else 'all the memory there is', 14, '#fff')+line(52, 290, 452, 290, '#55606f', 2)+vlabel(30, 180, 'Memory, GB')+''.join(txt(52+400*u, 316, n, 13.5, '#aab6c8', 'middle') for u, n in ((.12, 'harbor'), (.42, 'old town'), (.74, 'station'), (.95, 'park')))
    if not g: x, y = P[-1]; o += path([(x+a*math.cos(q), y+a*math.sin(q)) for q, a in zip(np.linspace(0, 2*math.pi, 17), [28, 13]*8+[28])], Y_, R_, 3)+txt(x+34, y+34, 'crash', 16, Y_, 'middle', 700)
    return svg(o, W, H)[..., :3]
