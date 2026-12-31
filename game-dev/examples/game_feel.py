from flat import *
SKY = sky2('#7db3cf', '#f2e6ca')
def brickblock(x, y, w, h=200, c='#7c5a43', t='#6a9a4a'): return rect(x, y, w, h, c)+''.join(rect(x+((k % 2)*18)+i*36, y+16+k*20, 30, 2, '#664833') for k in range(6) if y+16+k*20 < y+h-6 for i in range(int(w//36)) if x+((k % 2)*18)+i*36+30 < x+w)+rect(x, y-2, w, 11, t, 3)
def hero(x, y, p=None, h=72, face=1, **k): return body(joints(x, y, h, p or IDLE, face), h, face, **k)
IDLE = dict(ua1=8, fa1=18, ua2=-10, fa2=6, th1=6, sh1=-3, th2=-7, sh2=-12, lean=2)
JUMP = dict(lean=8, th1=62, sh1=-20, th2=-18, sh2=-58, ua1=128, fa1=150, ua2=-50, fa2=-20); FALL = dict(lean=2, th1=38, sh1=-6, th2=-14, sh2=-48, ua1=140, fa1=160, ua2=-130, fa2=-150)
SW = lambda a: dict(lean=6+10*max(0, a), th1=34, sh1=4, th2=-30, sh2=-38, ua1=110-a*50, fa1=130-a*60, ua2=70-a*20, fa2=100-a*40)
def slime(x, y, sx=1., sy=1., c='#8a5fc7', hurt=False): return f'<g transform="translate({x:.1f} {y:.1f}) scale({sx:.3f} {sy:.3f})"><path d="M-46 0Q-50-62 0-66Q50-62 46 0Z" fill="{c}"/><path d="M-26-46Q-14-58 2-56" stroke="#fff" stroke-opacity=".6" stroke-width="6" stroke-linecap="round" fill="none"/>'+('<path d="M-24-34l12 8M-12-34l-12 8M8-34l12 8M20-34l-12 8" stroke="#1d1230" stroke-width="4" stroke-linecap="round"/><ellipse cx="0" cy="-12" rx="8" ry="6" fill="#1d1230"/>' if hurt else circ(-18, -30, 5, '#1d1230')+circ(12, -30, 5, '#1d1230')+'<path d="M-10-14q7 6 14 0" stroke="#1d1230" stroke-width="3.5" fill="none"/>')+'</g>'
def sword(x, y, a, L=62): return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})"><rect x="3" y="-10" width="5" height="20" rx="2" fill="#d6a83c"/><path d="M8-4H{L-8}L{L} 0L{L-8} 4H8z" fill="#eef4f9"/></g>'
def spark(x, y, k, s=1.): return ''.join(line(x+math.cos(a)*(8+26*k)*s, y+math.sin(a)*(8+26*k)*s, x+math.cos(a)*(20+40*k)*s, y+math.sin(a)*(20+40*k)*s, '#fff3c4', 5*(1-k)+.5) for a in np.linspace(.2, 6.48, 9)[:-1])
def swing(x, y, u, h=120):
    """u: 0 raised, 1 hit, more: follow through."""
    a = -112+min(u, 1.35)*118; J = joints(x, y, h, SW(u)); hd = J['ch']+.31*h*np.array([math.cos(math.radians(a*.62+6)), math.sin(math.radians(a*.62+6))]); J['e1'], J['h1'] = ik2(J['ch'], hd, .165*h, .16*h, -1); J['e2'], J['h2'] = ik2(J['ch'], hd-[3, 3], .165*h, .16*h, -1); return sword(*hd, a, 84)+body(J, h)

def fight(t, T, stop, react, x=172):
    """One sword hit. Time freezes for `stop` seconds at contact."""
    c = .5; a = t if t < c else c if t < c+stop else t-stop; u = 0 if a < .32 else smooth(.32, .5, np.array(a))*1. if a <= c else 1+min((a-c)*3.2, .35); b = max(0, a-c); return float(u), b, c <= t < c+stop
@anim('hit-stop', 'A sword hit on a slime', 'No pause: the sword passes through like air', 'Hit stop: 0.15 s freeze sells the impact', dur=1.6, fps=20, colors=96)
def _(g, t):
    u, b, fr = fight(t, 1.6, .15 if g else 0, 1); kb = 58*(1-math.exp(-b*6)) if t > .5 else 0; o = SKY+rect(0, 246, 476, 60, '#6a9a4a')+rect(0, 246, 476, 7, '#83b45c'); jx = 4*math.sin(t*150) if fr else 0; s = (1.22, .8) if fr else (1+.18*math.exp(-b*6)*math.cos(b*22), 1-.18*math.exp(-b*6)*math.cos(b*22)) if b > 0 else (1, 1)
    return svg(o+slime(292+kb+jx, 248, *s, c='#ffffff' if fr else '#8a5fc7', hurt=(b > 0 or fr) and b < .5)+swing(172, 248, u)+(spark(252, 200, .25 if fr else min(b*5, 1)) if (fr or 0 < b < .2) else ''), W, 450)[..., :3]
def shake(a, seed=0):
    f = lambda k: math.sin(a*61+k)+.6*math.sin(a*97+k*2.3)+.3*math.sin(a*151+k*3.1); return f(1+seed), f(4+seed), f(7+seed)
@anim('screen-shake', 'A cannon firing from a castle wall', 'Constant shaking: it hurts to look at', 'Short kick that fades in a third of a second', dur=2., fps=20, colors=80)
def _(g, t):
    c = .4; a = t-c; k = (max(0, 1-a/.38)**2 if a > 0 else 0) if g else 1.; sx, sy, r = shake(t); A = (9 if g else 7)*k; o = f'<g transform="translate({sx*A:.1f} {sy*A*.8:.1f}) rotate({r*k*.7:.2f} 238 150)">'+'<g transform="translate(-40 -40)">'+sky2('#7a9cc0', '#f0dfc0').replace('width="476" height="300"', 'width="560" height="400"')+'</g>'+path([(-40, 210), (60, 150), (150, 200), (260, 130), (380, 196), (520, 150), (520, 340), (-40, 340)], '#8a9f8a')+rect(-40, 218, 330, 130, '#8b8171')+''.join(rect(-40+i*56, 194, 34, 30, '#9b917f') for i in range(6) if i != 4)+''.join(rect(-30+i*52+(j % 2)*22, 236+j*20, 36, 3, '#756b5c') for i in range(6) for j in range(4)); rc = -20*math.exp(-a*7) if a > 0 else 0
    o += f'<g transform="translate({rc:.1f} 0)">'+circ(196, 210, 17, '#4a3020')+circ(196, 210, 6, '#8a6a45')+'<path d="M160 176L268 158L272 182L166 206Q150 190 160 176Z" fill="#2b3039"/><path d="M262 156l12-2 5 32-12 2z" fill="#434a56"/></g>'
    if 0 < a < .14: o += path([(280, 170), (330, 140), (318, 162), (366, 168), (320, 178), (336, 202), (280, 178)], '#ffe08a')+circ(290, 172, 18, '#fff6d8')
    if a > 0: o += circ(286+a*640, 168-a*60+a*a*120, 9, '#1d2026')+''.join(circ(296+i*14+a*50, 168+8*math.sin(i*2)-a*22, 10+i*2+a*26, '#e6e2d8', max(0, .75-a*.8)) for i in range(6))
    return svg(o+'</g>', W, 450)[..., :3]
def level(cam, objs=''):
    o = f'<g transform="translate({-cam*.35:.1f} 0)">'+''.join(tree(-100+i*150, 236, 120, i % 5, ('#8fb08a', '#9dbd96', '#abc9a3')) for i in range(12))+'</g>'; return SKY+o+f'<g transform="translate({-cam:.1f} 0)">'+rect(-400, 246, 2600, 70, '#7c5a43')+rect(-400, 244, 2600, 11, '#6a9a4a')+''.join(rect(-300+i*110, 270+(i % 2)*12, 34, 3, '#664833') for i in range(22))+''.join(rect(-240+i*220, 212, 34, 34, '#b98d5c', 3)+rect(-234+i*220, 218, 22, 22, 'none', 2, 1, '#8a6238', 3) for i in range(11))+objs+'</g>'
def runpath(t):
    """Runs right, stops, darts left, stops. Returns x, facing, speed."""
    P = [(0, 0), (.2, 0), (1.15, 300), (1.5, 300), (2.1, 130), (2.4, 130), (3.0, 0), (3.2, 0)]
    for (a, x), (b, y) in zip(P, P[1:]):
        if t <= b: return x+(y-x)*(t-a)/(b-a), (1 if y >= x else -1), abs(y-x)/(b-a)
    return 0, 1, 0
def follow(f, T=3.2, k=7.):
    c = f(0); s = 0; 
    for _ in range(2):
        s = 0; out = []
        while s < T+.02: out.append(c); c += (f(s)-c)*(1-math.exp(-k/60)); s += 1/60
    return out
@anim('camera-smoothing', 'A hero who runs, stops, and turns', 'Camera locked: the whole world jerks', 'Camera trails softly, then settles', dur=3.2, fps=12, colors=80)
def _(g, t):
    x, f, v = runpath(t); C = follow(lambda s: runpath(min(s, 3.2))[0]); cam = (C[int(t*60)] if g else x)-238; return svg(level(cam, hero(x, 246, run(x/92 % 1) if v else IDLE, 92, f)), W, 450)[..., :3]
@anim('camera-look-ahead', 'A hero running toward a pit', 'Centered: the spikes show up too late', 'Look-ahead: more space in front of the hero', dur=2.8, fps=12, colors=80)
def _(g, t):
    x = 60+t*190; ld = 128*smooth(0, .7, np.array(t)) if g else 0; cam = x-238+ld; sp = 640; o = ''.join(path([(sp+i*20, 246), (sp+10+i*20, 206), (sp+20+i*20, 246)], '#c9ced6', '#7a828e', 1.5) for i in range(4))
    j = float(np.clip((x-(sp-52))/190, 0, 1)); y = 246-math.sin(math.pi*j)*104; p = JUMP if 0 < j < 1 else run(x/92 % 1); return svg(level(cam, o+hero(x, y, p, 92))+(tag(454, 16, 'seen 0.6 s before' if not g else 'seen 1.3 s before', '#a3262b' if not g else '#12753f', anchor='end') if x+(238-ld) > 0 and sp < cam+476 and x < sp else ''), W, 450)[..., :3]
def ledge(g, ghost=''): return SKY+brickblock(-20, 190, 236)+brickblock(372, 190, 130)
@anim('coyote-time', 'Pressing jump just after leaving a ledge', 'Late by 0.05 s: the jump is ignored', 'Coyote time: a jump in the first 0.1 s counts', dur=2., fps=15, colors=80)
def _(g, t):
    v = 175; x0 = 40; e = (216-x0)/v; pr = e+.06; x = x0+v*t; o = ledge(g)
    if t < e: y, p = 190, run(x/80 % 1)
    elif t < pr or not g: a = t-e; y, p = 190+.5*900*a*a, FALL
    else: a = t-pr; y0 = 190+.5*900*.06**2; y = y0-430*a+.5*900*a*a; p = JUMP if a < .5 else FALL; land = a > .3 and y > 190 and x > 372; y, p = (190, run(x/80 % 1)) if land else (y, p)
    k = pr <= t < pr+.35; o += hero(x, min(y, 400), p, 80)+rect(12, 246, 200, 40, '#111820', 8, .92)+rect(24, 253, 62, 26, '#ffd23f' if k else '#3a4454', 5)+txt(55, 271, 'Jump', 14, '#111' if k else '#8fa0b8', 'middle')+(txt(98, 271, 'pressed late' if t >= pr else '', 14, '#fff')); return svg(o, W, 450)[..., :3]
@anim('jump-buffering', 'Pressing jump just before landing', 'Early by 0.1 s: the press is lost', 'Buffered: the jump fires on touchdown', dur=1.8, fps=15, colors=80)
def _(g, t):
    G = 900; T0 = .72; pr = T0-.1; x = 60+t*170; o = SKY+brickblock(-20, 220, 520); f = lambda a, v0: v0*a-.5*G*a*a; h0 = .5*G*T0*T0*.55
    if t < T0: y = h0-.5*G*.55*t*t; p = FALL
    elif g: a = t-T0; y = f(a, 420); p = JUMP if y > 0 and a < .55 else FALL; y, p = (y, p) if y > 0 else (0, run(x/80 % 1))
    else: y, p = 0, run(x/80 % 1)
    k = pr <= t < pr+.32; o += hero(x, 220-y, p, 80)+rect(12, 246, 200, 40, '#111820', 8, .92)+rect(24, 253, 62, 26, '#ffd23f' if k else '#3a4454', 5)+txt(55, 271, 'Jump', 14, '#111' if k else '#8fa0b8', 'middle')+(txt(98, 271, 'pressed early', 14, '#fff') if t >= pr else ''); return svg(o, W, 450)[..., :3]
def ptraj(v, gu, gd, cut=None, x0=0, sp=150, dt=1/60):
    x, y, P, t = x0, 0, [(x0, 0)], 0
    while True:
        if cut is not None and t >= cut and v > 120: v = 120
        v -= (gu if v > 0 else gd)*dt; y += v*dt; x += sp*dt; t += dt
        if y <= 0: P.append((x, 0)); return P, t
        P.append((x, y))
@still('variable-jump-height', 'A quick tap and a long press', 'Tap and hold give the same tall jump', 'Tap: a hop. Hold: a full leap')
def _(g):
    o = sky2('#7db3cf', '#f2e6ca', 360)+brickblock(-20, 262, 520, 120)+rect(64, 236, 26, 26, '#b98d5c', 3)+rect(336, 120, 60, 142, '#8b8171')+rect(332, 116, 68, 10, '#b0a592')
    for x0, cut, n, k in ((10, .06, 'Tap 0.05 s', 0), (236, None, 'Hold 0.3 s', 1)):
        P, _t = ptraj(580, 1000, 1000, cut if g else None, x0, 118); o += path([(x, 262-y) for x, y in P], 'none', '#fff', 5, 'stroke-dasharray="1 11"')+hero(P[len(P)//2][0], 262-P[len(P)//2][1], JUMP, 78)+tag(x0+14, 306, n, '#1f6fd6' if k else '#7a4d9f')
    return svg(o, W, H)[..., :3]
@still('fall-gravity', 'Height of one jump over time', 'Same gravity up and down: a floaty moon jump', 'Falls 1.8x faster: quick, heavy landing')
def _(g):
    o = sky2('#7db3cf', '#f2e6ca', 360)+brickblock(-20, 290, 520, 100); P, T = ptraj(660, 1000, 1000*(1.8 if g else 1), None, 44, 285); n = len(P); o += path([(x, 290-y) for x, y in P], 'none', '#fff', 4, 'stroke-opacity=".7"')+''.join(f'<g opacity="{.38+.62*(i/n)}">'+hero(P[i][0], 290-P[i][1], JUMP if i < n*.6 else FALL, 62)+'</g>' for i in range(4, n-1, 10))+tag(454, 20, f'{T:.2f} s in the air', '#111820', anchor='end'); return svg(o, W, H)[..., :3]
@still('corner-correction', 'Jumping beside a block, 4 pixels off', 'Head clips the corner: the jump dies', 'Nudged 4 px sideways: the jump continues')
def _(g):
    o = sky2('#7db3cf', '#f2e6ca', 360)+brickblock(-20, 300, 520, 90)+brickblock(250, 92, 150, 60)+rect(300, 58, 26, 26, '#f0b429', 13)
    pts = [(214, 300), (221, 230), (228, 176)]+([(231, 164), (226, 160)] if not g else [(222, 150), (218, 100), (222, 60)]); o += path(pts, 'none', '#fff', 4, 'stroke-dasharray="2 9"')
    if g: o += f'<g opacity=".45">{hero(230, 238, JUMP, 92)}</g>'+hero(212, 118, JUMP, 92)+arrow(254, 176, 222, 176, '#12753f', 7)
    else: o += hero(238, 246, JUMP, 92)+path([(250, 146), (268, 160), (256, 164), (270, 180), (248, 172), (240, 188), (238, 170), (224, 172), (236, 158)], '#ffd23f', '#d23b32', 2)
    return svg(o, W, H)[..., :3]
@still('animation-canceling', 'Dodging while an attack is still playing', 'Locked in: dodge waits for the full swing', 'Cancel window: dodge starts right after the hit')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); X = lambda f: 26+f*7.1; o += txt(26, 34, 'Attack animation, 45 frames', 15); 
    for a, b, c, n in ((0, 12, '#5b6f95', 'wind-up'), (12, 17, '#e2483d', 'hit'), (17, 45, '#3b4660', 'recovery')): o += rect(X(a), 46, (b-a)*7.1-2, 40, c, 5)+(txt(X((a+b)/2), 72, n, 14, '#fff', 'middle'))
    st = 19 if g else 45; o += line(X(18), 98, X(18), 214, '#ffd23f', 3, '5 5')+txt(X(18)+8, 116, 'dodge pressed', 14, '#ffd23f')+(rect(X(17), 46, 14*7.1, 40, '#46d07f', 5, .45, '#46d07f', 2) if g else '')+rect(X(st), 140, 17*7.1-2, 40, '#2f9e63' if g else '#a3452f', 5)+txt(X(st)+58, 166, 'dodge', 15, '#fff', 'middle')
    o += (rect(X(19), 192, 26*7.1, 6, '#e2483d', 3)+txt(X(32), 216, '26 frames of waiting', 14, '#ff8a80', 'middle')) if not g else txt(X(20), 210, 'starts 1 frame later', 14, '#7fe0a5')
    o += rect(0, 318, 476, 50, '#2b3448'); o += (swing(120, 318, 1.2, 84)+f'<g transform="translate(296 318) rotate(-38)">{hero(0, 0, dict(lean=34, th1=70, sh1=-20, th2=20, sh2=-60, ua1=40, fa1=100), 78)}</g>') if g else swing(120, 318, 1.3, 84); o += path([(330, 318), (356, 250), (420, 236), (452, 268), (460, 318)], '#6f3b46')+circ(386, 266, 5, '#ffd23f')+circ(414, 264, 5, '#ffd23f')+path([(372, 290), (382, 304), (392, 290), (402, 304), (412, 290), (422, 304), (432, 290)], 'none', '#fff', 4); return svg(o, W, H)[..., :3]
@anim('juice', 'A hero picks up a coin', 'The coin disappears and a number changes', 'Pop, sparkle, rising +10, and a counter bump', dur=1.8, fps=15, colors=96)
def _(g, t):
    x = 60+t*190; hit = (258-x+0); T = (240-60)/190; a = t-T; o = SKY+brickblock(-20, 236, 520); n = 120+(10 if a > 0 else 0); s = 1+(.35*math.exp(-a*7)*math.cos(a*18) if (a > 0 and g) else 0); by = 176+(4*math.sin(t*6) if g else 0); c = lambda x, y, w: f'<ellipse cx="{x}" cy="{y:.1f}" rx="{w:.1f}" ry="16" fill="#f0b429" stroke="#a8741a" stroke-width="3"/>'
    if a <= 0: o += c(256, by, 16*(abs(math.cos(t*5))*.85+.15) if g else 16)
    elif g:
        if a < .5: k = a/.5; o += circ(256, 176, 14+46*k**.5, 'none', 1, '#fff3c4', 7*(1-k)+.3)+''.join(path([(256+math.cos(q)*d+math.cos(z)*r_, 176+math.sin(q)*d+math.sin(z)*r_) for z, r_ in [(j*math.pi/4, (9 if j % 2 == 0 else 3)*(1-k)) for j in range(8)]], '#ffd95a') for q in np.linspace(0, 5.5, 8) for d in [18+50*k**.5])
        if a < .85: o += f'<g opacity="{min(1, (.85-a)*4):.2f}">'+txt(256, 150-56*(1-math.exp(-a*5)), '+10', 26, '#fff', 'middle', 700).replace('<text', '<text stroke="#7a4d12" stroke-width="6" paint-order="stroke"')+'</g>'
    o += hero(x, 236, run(x/80 % 1), 88)+f'<g transform="translate(400 38) scale({s:.3f})">'+rect(-54, -20, 112, 40, '#111820', 20, .85)+circ(-32, 0, 11, '#f0b429', 1, '#a8741a', 2)+txt(12, 7, n, 20, '#fff', 'middle', 700)+'</g>'; return svg(o, W, 450)[..., :3]
@still('haptics', 'Controller vibration during a sword fight', 'One buzz for all: the hand stops noticing', 'Each event has its own strength and length')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); r = np.random.default_rng(1); E = [('footstep', .12, .04), ('parry', .55, .06), ('hit', 1., .14), ('low health', .3, .5)]
    o += '<g transform="translate(238 66)"><path d="M-92-30Q-116-26-124 18Q-132 62-108 60Q-92 58-74 22H74Q92 58 108 60Q132 62 124 18Q116-26 92-30Q80-36 62-28H-62Q-80-36-92-30Z" fill="#e6e8ee"/><circle cx="-34" cy="8" r="13" fill="#3a4454"/><circle cx="34" cy="8" r="13" fill="#3a4454"/><path d="M-82-12h9v-9h9v9h9v9h-9v9h-9v-9h-9z" fill="#3a4454"/>'+circ(68, -20, 5, '#3a4454')+circ(68, 2, 5, '#3a4454')+circ(57, -9, 5, '#3a4454')+circ(79, -9, 5, '#3a4454')+'</g>'
    for i, (n, a, d) in enumerate(E):
        x0 = 30+i*112; L = 88; amp = (lambda u: 1.) if not g else [lambda u: .16 if u < .10 else 0, lambda u: .6 if u < .12 else .35*(1-u*4) if .14 < u < .25 else 0, lambda u: math.exp(-u*4.2), lambda u: .42 if (u < .13 or .24 < u < .37) else 0][i]; P = [(x0+u*L, 226-50*amp(u)*math.sin(u*150)) for u in np.linspace(0, 1, 260)]; o += rect(x0-6, 164, L+12, 144, '#232d40', 8)+path(P, 'none', '#ff8a5e' if not g else ('#7fd0ff', '#ffd23f', '#ff6b5e', '#c79bff')[i], 2)+txt(x0+L/2, 298, n, 14.5, '#fff', 'middle')
    return svg(o+txt(238, 340, 'Same 0.5 s for each event', 13, '#8fa0b8', 'middle'), W, H)[..., :3]
@still('input-latency', 'From button press to picture, 60 fps', 'Queue of 3 frames: the jump shows after 117 ms', 'No queue, late input: the jump shows after 50 ms')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); L = [('input waits', 8, '#5b6f95'), ('game logic', 17, '#2f7fd6'), ('drawing', 17, '#8a63d2'), ('waiting in queue', 50, '#a3452f'), ('screen', 25, '#3b8f6a')] if not g else [('input waits', 2, '#5b6f95'), ('game logic', 15, '#2f7fd6'), ('drawing', 17, '#8a63d2'), ('waiting in queue', 0, '#a3452f'), ('screen', 16, '#3b8f6a')]; x = 0; X = lambda m: 150+m*2.55
    for i, (n, d, c) in enumerate(L): y = 30+i*50; o += txt(138, y+23, n, 14.5, '#dfe5ef' if d else '#5f6b80', 'end')+rect(X(0), y+4, 306, 28, '#232d40', 5)+(rect(X(x), y+4, max(d*2.55-1, 3), 28, c, 4)+(txt(X(x+d/2), y+23, d, 14, '#fff', 'middle') if d > 6 else '') if d else ''); x += d
    return svg(o+line(X(x), 26, X(x), 292, '#ffd23f', 3, '6 5')+txt(min(X(x), 410), 326, f'{x} ms', 26, '#ffd23f', 'middle', 700)+txt(X(0), 326, 'press', 14.5, '#8fa0b8'), W, H)[..., :3]
@anim('knockback', 'A slime takes three hits', 'It stands still: no sign that hits land', 'Each hit pushes it back, the third the most', dur=2.7, fps=15, colors=80)
def _(g, t):
    o = SKY+rect(0, 246, 476, 60, '#6a9a4a')+rect(0, 246, 476, 7, '#83b45c'); X = 262; hx = 158; y = 248; f = 0; s = 0
    for i, d in enumerate((36, 40, 120)):
        a = t-(.45+i*.62)
        if a > 0:
            s = i
            if g: X += d*(1-math.exp(-a*(8 if i < 2 else 4))); f = max(f, math.exp(-a*9)); hx = 158+(sum((36, 40, 120)[:i+1]) if i < 2 else 76)*smooth(.1, .4, np.array(a)) if i < 2 else hx; y = 248-(84*math.sin(math.pi*min(a/.6, 1)) if i == 2 else 12*math.sin(math.pi*min(a/.22, 1)))
    ph = t-.45; k = (ph % .62)/.62; u = smooth(.72, .99, np.array(k)) if ph < 1.25 and t > .1 else 0; u = float(u) if ph < 1.24 else 0; af = k*.62 if ph > 0 and ph < 1.9 else 9; u = 1.25 if af < .16 else u
    return svg(o+slime(X, y, 1+.2*f, 1-.2*f, hurt=f > .1)+swing(hx, 248, u, 112)+(spark(hx+82, 200, min(af*6, 1), .9) if af < .16 else ''), W, 450)[..., :3]
@still('aim-assist', 'Aiming a bow with a thumbstick', 'Raw stick: the arrow misses by a hair', 'Assist: a small cone pulls the shot onto target')
def _(g):
    o = sky2('#8fb4c9', '#ece2c8', 360)+rect(0, 284, 476, 80, '#7f9a55')+pine(420, 290, 170, '#6f9478', '#5f826a')+pine(26, 290, 130, '#6f9478', '#5f826a'); J = joints(84, 292, 150, dict(lean=-2, th1=20, sh1=6, th2=-18, sh2=-26, ua1=86, fa1=86, ua2=70, fa2=110)); c = J['ch']; T = np.array([368., 150.]); a = math.atan2(T[1]-c[1], T[0]-c[0]); b = a-.105; J['e1'], J['h1'] = ik2(c, c+46*np.array([math.cos(a), math.sin(a)]), 25, 24, 1)
    o += path([c, c+300*np.array([math.cos(a-.15), math.sin(a-.15)]), c+300*np.array([math.cos(a+.15), math.sin(a+.15)])], '#12753f').replace('/>', ' fill-opacity=".22"/>') if g else ''
    o += ''.join(circ(*T, r, q) for r, q in ((38, '#f4efe2'), (29, '#d23b32'), (19, '#f4efe2'), (9, '#d23b32')))+rect(362, 188, 12, 100, '#6b4326'); d = a if g else b; e = c+(286 if g else 350)*np.array([math.cos(d), math.sin(d)]); o += line(*c, *(c+350*np.array([math.cos(b), math.sin(b)])), '#fff', 3, '4 9')+(line(*c, *T, '#12753f', 4) if g else ''); hd = J['h1']; dg = math.degrees(d); o += f'<g transform="translate({hd[0]:.0f} {hd[1]:.0f}) rotate({dg:.0f})"><path d="M-6-52Q26 0-6 52" stroke="#5b3b20" stroke-width="6" fill="none"/><path d="M-6-52V52" stroke="#efe9da" stroke-width="1.5"/></g><g transform="translate({e[0]:.0f} {e[1]:.0f}) rotate({dg:.0f})"><path d="M-60 0H-6" stroke="#4a3020" stroke-width="5"/><path d="M4 0l-16-7v14z" fill="#3a414d"/><path d="M-60 0l-9-7h13l7 7-7 7h-13z" fill="#2f7fd6"/></g>'; return svg(o+body(J, 150), W, H)[..., :3]
@anim('attack-telegraph', 'A giant about to strike', 'No warning: the club just lands', 'Raise, flash, and marked ground, then the hit', dur=2.4, fps=15, colors=96)
def _(g, t):
    T = 1.3; r0 = .45 if g else T-.07; k = float(smooth(r0, r0+.3, np.array(t))) if g else 0; d = float(smooth(T-.07, T, np.array(t))); up_ = float(smooth(1.85, 2.3, np.array(t))); a = (-20-112*k)*(1-d)+(38*d) if t < 1.85 else 38+(-58)*up_; sh = 6*math.exp(-(t-T)*9)*math.sin(t*120) if t > T else 0; o = f'<g transform="translate(0 {sh:.1f})">'+SKY+rect(-10, 246, 500, 70, '#8f8257')+rect(-10, 246, 500, 7, '#a89a68')
    warn = g and T-.75 < t < T; o += f'<ellipse cx="176" cy="262" rx="72" ry="12" fill="#e2483d" fill-opacity="{.35+.3*math.sin(t*22):.2f}"/><ellipse cx="176" cy="262" rx="72" ry="12" fill="none" stroke="#e2483d" stroke-width="3"/>' if warn else ''
    px = 176-(110*float(smooth(T-.42, T-.1, np.array(t))) if g else 0); hurt = (not g) and t > T; o += hero(px, 262, (dict(lean=-80, th1=80, sh1=60, th2=60, sh2=40, ua1=150, fa1=160) if hurt else run(t*2) if g and T-.42 < t < T-.1 else IDLE), 80, 1 if not (g and T-.42 < t < T-.1) else -1)
    sx, sy = 338, 128; o += f'<g transform="translate({sx} {sy}) scale(-1 1) rotate({a:.1f})"><path d="M0 0H92" stroke="#7d9468" stroke-width="30" stroke-linecap="round"/><path d="M84-10L190-24Q216-8 190 22L84 10Z" fill="#6b4326"/>'+(circ(196, 0, 26, '#fff6c9', .85) if g and T-.32 < t < T-.17 else '')+'</g><path d="M300 262V150Q300 92 366 90Q436 92 436 160V262H398V214H340V262Z" fill="#8fa878"/><path d="M300 196H436V226H300Z" fill="#6b4a2e"/><circle cx="350" cy="76" r="36" fill="#8fa878"/><circle cx="334" cy="70" r="6" fill="#fff"/><circle cx="332" cy="70" r="3" fill="#1d1a10"/><path d="M322 58l22 6" stroke="#4d5f3c" stroke-width="6"/><path d="M324 94h24" stroke="#4d5f3c" stroke-width="5"/><path d="M334 94l3-10 5 10z" fill="#fff"/>'
    if T < t < T+.35: q = (t-T)/.35; o += ''.join(circ(176+s*(20+90*q)*w, 258-24*q*w, 16*(1-q)+4, '#d8cba0', 1-q) for s in (-1, 1) for w in (.5, .8, 1.1))
    return svg(o+'</g>', W, 450)[..., :3]
@still('acceleration-curve', 'Speed of a hero after pushing the stick', 'Takes 0.8 s to reach full speed: on ice', 'Full speed in 0.1 s, stops in 0.07 s')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); X = lambda t: 52+t*200; up_, dn = (.1, .07) if g else (.8, .75); P = []
    for t in np.linspace(0, 2, 200): v = min(t/up_, 1)**(.7 if g else 1.6) if t < 1.05 else max(0, (min(1.05/up_, 1))-(t-1.05)/dn); P.append((X(t), 214-150*v))
    o += rect(X(0), 226, 1.05*200, 18, '#ffd23f', 4)+txt(X(.52), 240, 'stick held', 13, '#111', 'middle')+txt(X(1.5), 240, 'let go', 13, '#8fa0b8', 'middle')+line(X(0), 214, X(2), 214, '#55606f', 2)+line(X(0), 64, X(2), 64, '#55606f', 1.5, '4 6')+txt(X(0), 52, 'full speed', 13, '#aab6c8')+path(P, 'none', '#46d07f' if g else '#ff7a5e', 5)+rect(0, 326, 476, 40, '#2b3448')
    xs = 0; last = 0; D = []; q = 0
    for i, t in enumerate(np.linspace(0, 2, 200)): v = (214-P[i][1])/150; q += v*2/200; D.append(q)
    for k in range(9): i = min(k*24, 199); o += f'<g opacity="{.35+.08*k:.2f}">'+hero(40+D[i]*330, 326, run(D[i]*3.3 % 1) if (214-P[i][1]) > 8 else IDLE, 58)+'</g>'
    return svg(o, W, H)[..., :3]
@still('stick-dead-zone', 'A worn thumbstick, nobody touching it', 'No dead zone: the hero drifts on its own', 'Dead zone 0.15: small noise is ignored')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130')+circ(120, 150, 92, '#232d40', 1, '#4a566e', 3); r = np.random.default_rng(4); o += (circ(120, 150, 26, '#12753f', .55, '#46d07f', 3) if g else '')+line(28, 150, 212, 150, '#3b4660', 1.5)+line(120, 58, 120, 242, '#3b4660', 1.5)+''.join(circ(120+9+r.normal(0, 3.4), 150-6+r.normal(0, 3.4), 2.6, '#ffd23f') for _ in range(40))+txt(120, 276, 'stick reads 0.1 right', 14.5, '#dfe5ef', 'middle')
    o += rect(244, 40, 208, 220, '#7db3cf', 10)+rect(244, 214, 208, 46, '#6a9a4a', 0)+''.join(rect(260+i*48, 232, 26, 4, '#4f7a34', 2) for i in range(4)); 
    if g: o += hero(300, 214, IDLE, 96)
    else: o += ''.join(f'<g opacity="{a}">{hero(x, 214, walk(q), 96)}</g>' for x, a, q in ((284, .25, .1), (322, .5, .3), (366, 1, .6)))+arrow(290, 84, 402, 84, '#fff', 5)
    return svg(o+txt(348, 288, 'game shows', 14.5, '#8fa0b8', 'middle')+txt(120, 304, 'output: '+('0.0' if g else '0.1'), 17, '#7fe0a5' if g else '#ff8a80', 'middle'), W, H)[..., :3]
