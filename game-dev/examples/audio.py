from flat import *
DK = rect(0, 0, 476, 360, '#141a26'); G_, R_, B_, Y_, P_ = '#46d07f', '#ff6b5e', '#5fb4ff', '#ffd23f', '#c79bff'
def wave(x, y, w, h, f, c, n=None, sw=1.6):
    """Draws a waveform as vertical bars. f(u) is the loudness at 0..1."""
    n = n or int(w/3); r = np.random.default_rng(int(x+y)); return ''.join(rect(x+i*w/n, y-max(abs(f(i/n))*h*(.45+.55*r.random()), .8), w/n*.62, 2*max(abs(f(i/n))*h*(.45+.55*r.random()), .8), c, 1) for i in range(n))
def headtop(x, y, a=0, s=1.): return f'<g transform="translate({x} {y}) rotate({a}) scale({s})"><path d="M-6-25L0-36L6-25Z" fill="#e3ab84"/><circle r="26" fill="#3b2418"/><path d="M-26-6q-9 6 0 14M26-6q9 6 0 14" fill="#e3ab84" stroke="#b97a55" stroke-width="2"/><path d="M-30-12Q0-40 30-12" stroke="#6b7690" stroke-width="0" fill="none"/></g>'
def meter(x, y, v, c, n): return rect(x, y, 22, 110, '#2a3346', 4)+rect(x, y+110-110*v, 22, 110*v, c, 4)+txt(x+11, y+130, n, 15, '#dfe5ef', 'middle')
def rings(x, y, c, n=3, r0=16, dr=14, o=.8): return ''.join(circ(x, y, r0+i*dr, 'none', 1, c, 3-.6*i).replace('/>', f' stroke-opacity="{o*(1-i/n):.2f}"/>') for i in range(n))
def wolf(x, y, s=1.): return f'<g transform="translate({x} {y}) scale({s})"><path d="M-22-10L-16-30L-4-20H4L16-30L22-10L10 14L0 24L-10 14Z" fill="#8f9bb0"/><path d="M-10 14L0 24L10 14L0 6Z" fill="#dfe5ef"/><circle cx="-9" cy="-4" r="3" fill="{Y_}"/><circle cx="9" cy="-4" r="3" fill="{Y_}"/></g>'
def floor_(): return DK+''.join(circ(150, 190, r, 'none', 1, '#26304a', 1.5) for r in (60, 105, 150))
@still('spatial-audio', 'A wolf growls to your right, seen from above', 'Mono: equal in both ears, it could be anywhere', '3D sound: louder and earlier in the right ear')
def _(g): return svg(floor_()+headtop(150, 190)+wolf(268, 140)+rings(268, 140, Y_ if g else '#77839b', 3, 32, 15)+meter(368, 110, .3 if g else .62, B_, 'Left')+meter(416, 110, .86 if g else .62, R_ if not g else G_, 'Right'), W, H)[..., :3]
@still('hrtf', 'A sound behind you, on headphones', 'Volume panning: front and back sound the same', 'HRTF: ear shape filters tell front from back')
def _(g):
    o = DK; 
    for i, (n, yy) in enumerate((('In front', 34), ('Behind', 194))):
        o += rect(18, yy, 150, 140, '#1f2839', 10)+headtop(93, yy+78, 0, .8)+wolf(93, yy+18 if i == 0 else yy+126, .5)+txt(30, yy+(130 if i == 0 else 24), n, 14.5, '#dfe5ef'); f = (lambda u: .55+.0*u) if not g else ((lambda u: .5+.22*math.exp(-((u-.62)/.09)**2)-.26*math.exp(-((u-.8)/.05)**2)) if i == 0 else (lambda u: .56-.40*smooth(.42, .7, np.array(u))-.12*math.exp(-((u-.5)/.05)**2)))
        o += rect(186, yy, 272, 140, '#1f2839', 10)+path([(198+u*248, yy+122-float(f(u))*130) for u in np.linspace(0, 1, 90)], 'none', G_ if g else R_, 4.5)+txt(200, yy+22, 'What the ear receives', 13.5, '#aab6c8')+txt(200, yy+134, 'low', 12, '#77839b')+txt(446, yy+134, 'high', 12, '#77839b', 'end')
    return svg(o, W, H)[..., :3]
def room(door=False): return rect(20, 60, 200, 240, '#1f2839')+rect(236, 60, 220, 240, '#1f2839')+rect(220, 40, 16, 280, '#7c8496')+(rect(220, 150, 16, 60, '#1f2839') if door else '')
@still('sound-occlusion', 'A band playing in the next room', 'Wall ignored: as clear as in the same room', 'Occluded: quieter, and the high notes are gone')
def _(g):
    o = DK+room()+headtop(110, 130, 90)+txt(346, 124, 'band', 15, '#dfe5ef', 'middle')+f'<g transform="translate(346 90)"><circle r="16" fill="{P_}"/><path d="M-4 8V-9L9-12V5" stroke="#141a26" stroke-width="3" fill="none"/><circle cx="-7" cy="8" r="4" fill="#141a26"/><circle cx="6" cy="5" r="4" fill="#141a26"/></g>'+''.join(line(326-i*20, 150, 316-i*20, 150, P_, 4) for i in range(4))+''.join(line(206-i*20, 150, 196-i*20, 150, P_, 4 if not g else 1.8) for i in range(2))
    o += rect(34, 182, 172, 104, '#141a26', 6)+rect(250, 182, 192, 104, '#141a26', 6); r = np.random.default_rng(2)
    for x0, w, k in ((40, 160, 1), (258, 178, 0)):
        for i in range(16): v = (.55+.45*r.random())*(1-.02*i); v = v*(.72*math.exp(-(i/4.2)**1.6)+.02) if k and g else v; o += rect(x0+i*w/16, 268-72*v, w/16-3, 72*v, (G_ if g else R_) if k else P_, 1)
    return svg(o+txt(40, 281, 'low', 11.5, '#8fa0b8')+txt(200, 281, 'high', 11.5, '#8fa0b8', 'end')+txt(120, 330, 'What you hear', 14, '#dfe5ef', 'middle')+txt(346, 330, 'What they play', 14, '#dfe5ef', 'middle'), W, H)[..., :3]
@still('sound-obstruction', 'A guard talks behind a pillar in your room', 'Treated as a full wall: everything is muffled', 'Obstructed: direct path dull, echoes still clear')
def _(g):
    o = DK+rect(20, 30, 436, 300, '#1f2839', 4, 1, '#7c8496', 8)+rect(212, 142, 52, 72, '#7c8496', 4)+headtop(96, 178, 90)+wolf(0, -99)+circ(384, 178, 22, '#e3ab84')+f'<path d="M362 176a22 22 0 0 1 44 0q-22-10-44 0z" fill="{B_}"/>'+txt(384, 226, 'guard', 14.5, '#dfe5ef', 'middle')+txt(96, 226, 'you', 14.5, '#dfe5ef', 'middle')
    o += line(356, 178, 268, 178, Y_, 4)+line(206, 178, 136, 178, '#7a6a35', 3, '3 9'); c = G_ if g else '#4a4f5e'; o += path([(368, 158), (238, 42), (120, 152)], 'none', c, 4 if g else 2.5, '' if g else 'stroke-dasharray="3 9"')+path([(368, 200), (238, 318), (120, 206)], 'none', c, 4 if g else 2.5, '' if g else 'stroke-dasharray="3 9"'); return svg(o+txt(238, 98, 'echo: clear' if g else 'echo: muffled', 14.5, c if g else R_, 'middle')+txt(238, 272, 'echo: clear' if g else 'echo: muffled', 14.5, c if g else R_, 'middle')+txt(172, 164, 'dull', 14, '#cbb768', 'middle'), W, H)[..., :3]
@still('distance-attenuation', 'A waterfall heard from 1 to 50 meters away', 'Straight line: loud too long, then it cuts off', 'Halves with each doubling, then a gentle fade')
def _(g):
    o = DK+path([(0, 40), (70, 40), (70, 150), (0, 150)], '#4c5568')+path([(38, 40), (72, 40), (76, 150), (38, 150)], '#8fd0ea')+''.join(line(44+i*7, 46, 45+i*7, 146, '#dff4fb', 2) for i in range(4))+rect(0, 150, 476, 10, '#33405a'); f = (lambda m: max(0, 1-(m-1)/36)) if not g else (lambda m: (1/m)**.72*float(smooth(50, 32, np.array(m))))
    for m in (6, 16, 28, 40): x = 66+m*7.8; v = f(m); o += body(joints(x, 150, 62, dict(ua1=8, fa1=18), -1), 62, -1)+rings(x, 74, G_ if g else R_, 3, 8, 11*v+2, v)
    o += path([(66+m*7.8, 316-126*f(m)) for m in np.linspace(1, 50, 200)], 'none', G_ if g else R_, 5)+line(66, 316, 456, 316, '#55606f', 2)+''.join(txt(66+m*7.8, 340, f'{m} m', 13, '#aab6c8', 'middle') for m in (1, 10, 20, 30, 40, 50))+f'<text transform="translate(48 256) rotate(-90)" font-size="13.5" font-weight="600" fill="#aab6c8" text-anchor="middle">Loudness</text>'; return svg(o, W, H)[..., :3]
@still('reverb-zone', 'One hand clap in three places', 'Same echo in a closet, a yard, and a cave', 'Each place has its own length and strength')
def _(g):
    o = DK; T = (('Closet', .10, .28, '#c98b4a'), ('Yard', .16, .12, '#7fa35a'), ('Cave', .95, .62, '#7a86a8'))
    for i, (n, d, m, c) in enumerate(T):
        y = 16+i*112; o += rect(16, y, 444, 102, '#1f2839', 8); o += rect(28, y+12, 104, 78, '#2b3650', 6)
        o += (rect(50, y+20, 60, 66, c, 2)+line(80, y+20, 80, y+86, '#7a4f25', 2)+circ(75, y+54, 2.5, '#fff')+circ(85, y+54, 2.5, '#fff')) if i == 0 else (rect(28, y+62, 104, 28, c, 0)+tree(58, y+70, 52)+tree(104, y+72, 44, 3)) if i == 1 else path([(30, y+90), (30, y+44), (56, y+20), (92, y+16), (124, y+36), (130, y+90)], c)+path([(56, y+90), (58, y+58), (78, y+42), (100, y+56), (104, y+90)], '#141a26')
        if not g: d, m = .4, .5
        o += rect(150, y+51-34, 7, 68, '#fff', 2)+wave(162, y+51, 284, 34, lambda u: m*math.exp(-u*3.4/d), G_ if g else R_, 70)+txt(446, y+24, f'{n}, {dict(zip(("Closet","Yard","Cave"),("0.2 s","0.3 s","3 s")))[n] if g else "1.2 s"}', 14, '#dfe5ef', 'end')
    return svg(o, W, H)[..., :3]
@still('convolution-reverb', 'A bell in a cathedral', 'Simple echoes: a few equal copies, metallic', 'Convolution: a recording of the real room')
def _(g):
    o = DK+path([(16, 170), (16, 90), (60, 34), (104, 90), (104, 170)], '#3a4663')+path([(46, 170), (46, 112), (60, 92), (74, 112), (74, 170)], Y_, None, 1, 'fill-opacity=".7"')+circ(60, 70, 9, Y_, .7)+txt(60, 194, 'cathedral', 14, '#dfe5ef', 'middle'); r = np.random.default_rng(3)
    o += rect(124, 24, 336, 146, '#1f2839', 8)+txt(138, 46, 'Echo of one clap', 14, '#aab6c8')+rect(140, 60, 5, 100, '#fff')
    o += ''.join(rect(140+38*(i+1), 110-46*.74**i, 5, 92*.74**i, R_, 1) for i in range(7)) if not g else rect(160, 74, 4, 72, G_)+rect(171, 84, 4, 54, G_)+rect(188, 80, 4, 62, G_)+wave(196, 110, 254, 40, lambda u: .85*math.exp(-u*3.1), G_, 100)
    o += rect(16, 208, 444, 134, '#1f2839', 8)+txt(30, 230, 'Bell in the game', 14, '#aab6c8')+wave(30, 284, 416, 44, (lambda u: math.exp(-u*7)+.0+.42*sum(math.exp(-(u-.13*k)*22)*.8**k for k in range(1, 6) if u > .13*k)) if not g else (lambda u: math.exp(-u*2.3)), R_ if not g else G_, 130); return svg(o, W, H)[..., :3]
@still('ambisonics', 'You turn your head left in a recorded forest', 'Stereo bed: the stream turns with your head', 'Ambisonics: the stream stays where it is')
def _(g):
    o = rect(0, 0, 476, 360, '#1b2b24')
    for i, (cx, a) in enumerate(((120, 0), (356, -90))):
        o += circ(cx, 168, 104, '#24392f', 1, '#35523f', 3)+''.join(pine(cx+math.cos(q)*92, 168+math.sin(q)*92+18, 40, '#3f7050', '#2f573d') for q in (-2.4, -1.9, 2.4, 1.9, -.95, .95)); q = 0 if (i == 0 or g) else -90; sx, sy = cx+84*math.cos(math.radians(q)), 168+84*math.sin(math.radians(q)); o += rings(sx, sy, B_, 3, 14, 12)+path([(sx-16, sy-10), (sx-5, sy-3), (sx+4, sy-11), (sx+16, sy-4)], 'none', B_, 5)+path([(sx-16, sy+3), (sx-5, sy+10), (sx+4, sy+2), (sx+16, sy+9)], 'none', B_, 5)+headtop(cx, 168, a)+txt(cx, 306, ('Facing forward', 'After turning left')[i], 15, '#dfe5ef', 'middle')
        o += txt(cx, 330, 'stream: right ear' if i == 0 else ('stream: behind you' if g else 'stream: still right ear'), 14, '#9fd8b4' if (g or i == 0) else R_, 'middle')
    return svg(o, W, H)[..., :3]
@still('procedural-audio', 'Engine sound while the car speeds up', 'One loop: the same hum at every speed', 'Built live: pitch and load follow the engine')
def _(g):
    x, y = grid(); X, Y = x/1.5, y/1.5; u = np.clip((X-60)/396, 0, 1); rpm = np.interp(u, [0, .3, .32, .62, .64, 1], [.22, .85, .5, .92, .56, 1.]); f0 = rpm*27 if g else np.full_like(u, 15.); F = (316-Y); s = 0
    for k in range(1, 11): s = s+np.exp(-((F-f0*k)/2.6)**2)*(.95/k**.45)*(.5+.6*rpm if g else .72)
    s = s+(.10+.12*rpm*noise(H, W, 3, 2)); m = (X > 60) & (X < 456) & (Y > 110) & (Y < 316); c = np.clip(s, 0, 1)[..., None]; ram = mix(mix(np.array([.06, .07, .14]), np.array([.55, .12, .45]), np.clip(c*2, 0, 1)), np.array([1., .86, .4]), np.clip(c*2-1, 0, 1)); im = np.where(m[..., None], ram, np.array([.078, .10, .15])); o = txt(60, 34, 'Engine speed', 14, '#aab6c8')+path([(60+q*396, 96-52*float(np.interp(q, [0, .3, .32, .62, .64, 1], [.22, .85, .5, .92, .56, 1.]))) for q in np.linspace(0, 1, 120)], 'none', Y_, 4)+f'<text transform="translate(44 214) rotate(-90)" font-size="14" font-weight="600" fill="#aab6c8" text-anchor="middle">Pitch of the sound</text>'+txt(258, 342, 'time', 14, '#aab6c8', 'middle'); return draw(im, o)
def lanes(names, y0=70, h=44, x=112): return ''.join(txt(x-12, y0+i*h+h/2+1, n, 14, '#dfe5ef', 'end')+rect(x, y0+i*h, 348, h-8, '#1f2839', 5) for i, n in enumerate(names))
@still('adaptive-music', 'Music while sneaking, then fighting', 'One track for all: calm music during the fight', 'Layers join as danger rises, then drop out')
def _(g):
    o = DK+txt(100, 34, 'Danger', 14, '#dfe5ef', 'end')+path([(112, 44), (190, 44), (228, 30), (262, 12), (366, 12), (398, 40), (460, 44)], 'none', R_, 4)+lanes(('Strings', 'Bass', 'Drums', 'Brass'), 70, 58); f = [(0, 1), (0, 1), (0, 1), (0, 1)]; C = (B_, P_, Y_, R_); S = [(0, 1)] if not g else 0
    for i in range(4):
        a, b = ((0, 1) if i == 0 else (2, 2)) if not g else ((0, 1), (.22, .84), (.33, .78), (.43, .73))[i]; w = (min(b, 1)-a)*348
        if a < 1: o += rect(112+a*348, 70+i*58, w, 50, C[i], 5, .28)+wave(114+a*348, 95+i*58, w-4, 20, lambda u, i=i: (.5+.3*math.sin(u*40)) if i < 2 else (1. if int(u*w/9) % 2 == 0 else .2) if i == 2 else .6+.4*math.sin(u*14), C[i])
    return svg(o+txt(164, 326, 'sneaking', 14, '#8fa0b8', 'middle')+txt(312, 326, 'fight', 14, '#8fa0b8', 'middle')+txt(434, 326, 'safe', 14, '#8fa0b8', 'middle'), W, H)[..., :3]
@still('beat-synced-transition', 'Switching from exploring to boss music', 'Cut at once: the beat stumbles mid-bar', 'Waits for the next bar, with a drum fill')
def _(g):
    o = DK+txt(24, 40, 'Boss appears', 15, Y_)+line(202, 48, 202, 262, Y_, 3, '5 5'); X = lambda b: 24+b*26.75; sw = 9.6 if False else (202-24)/26.75; e = 8 if g else sw
    for b in range(17): o += line(X(b), 78 if b % 4 == 0 else 92, X(b), 236, '#6b7690' if b % 4 == 0 else '#333d54', 2 if b % 4 == 0 else 1.2)
    o += rect(X(0), 104, X(e)-X(0), 50, '#2f7fd6', 5)+txt(X(e/2), 135, 'Exploring', 15.5, '#fff', 'middle')+rect(X(e), 168, X(16)-X(e), 50, '#c2452d', 5)+txt(X((16+e)/2), 199, 'Boss theme', 15.5, '#fff', 'middle')
    if g: o += rect(X(7)+2, 104, X(8)-X(7)-2, 50, Y_, 4)+txt(X(7.5), 278, 'fill', 14.5, Y_, 'middle')+line(X(7.5), 160, X(7.5), 262, Y_, 2)
    for k in range(17-math.ceil(e)): b = e+k*4; o += circ(X(b), 193, 0, '#fff')
    o += ''.join(circ(X(b), 248, 5 if b % 4 else 8, B_ if b < e else R_) for b in ([*range(int(math.ceil(e)))]+[e+k for k in range(int(16-e)+1)])); return svg(o+txt(238, 312, 'Beats line up with the grid' if g else 'Beats no longer match the grid', 16, G_ if g else R_, 'middle'), W, H)[..., :3]
@still('ducking', 'A captain shouts orders during a battle', 'All at full volume: the words are buried', 'Music and guns dip 9 dB while the captain speaks')
def _(g):
    o = DK+lanes(('Voice', 'Music', 'Guns'), 40, 84); d = lambda u: 1-.66*float(smooth(.26, .30, np.array(u))*smooth(.76, .66, np.array(u))) if g else 1.; sp = lambda u: (.35+.65*abs(math.sin(u*46)))*(abs(math.sin(u*13)) > .25) if .3 < u < .68 else 0
    o += rect(112+.3*348, 24, .38*348, 252, '#fff', 0, .06)+wave(114, 78, 344, 30, sp, G_ if g else '#8b94a8')+wave(114, 162, 344, 34, lambda u: (.8+.2*math.sin(u*50))*d(u), P_)+wave(114, 246, 344, 34, lambda u: (1. if (u*9) % 1 < .34 else .25)*d(u), R_)
    return svg(o+rect(112, 296, 348, 40, '#1f2839', 6)+(txt(286, 322, '"Fall back to the bridge!"', 17, '#fff', 'middle') if g else txt(286, 322, '"F... b... t... ...ge!"', 17, R_, 'middle')), W, H)[..., :3]
@still('footstep-surface-detection', 'Walking from grass over planks to gravel', 'One step sound for every floor', 'Each floor picks its own step sounds')
def _(g):
    o = sky2('#8fb9d2', '#f2e8d0', 360); S = (('grass', '#6a9a4a'), ('wood', '#9a6a3c'), ('gravel', '#8d8a84')); r = np.random.default_rng(2)
    for i, (n, c) in enumerate(S):
        x = i*158.7; o += rect(x, 178, 159, 182, '#141a26')+rect(x, 178, 159, 22, c)+(f'<g fill="#5a873c">'+''.join(blade(x+4+k*8, 182, 13, 3*math.sin(k), 1.6) for k in range(20))+'</g>' if i == 0 else ''.join(rect(x+k*32, 178, 30, 22, '#a8764a', 1) for k in range(5)) if i == 1 else ''.join(circ(x+r.random()*155+3, 184+r.random()*12, 3+r.random()*4, ('#a5a19a', '#76726c')[k % 2]) for k in range(46)))+hero_(x+80, 180, i)+txt(x+80, 226, n, 15.5, '#fff', 'middle')
        for k in range(2):
            f = (lambda u: math.exp(-u*9)) if not g else [(lambda u: .42*math.sin(math.pi*u)**.6*(.6+.4*math.sin(u*70))), (lambda u: math.exp(-u*7)*(1.) if u < .9 else 0), (lambda u: .85*(.25+.75*abs(math.sin(u*57+3*math.sin(u*19))))*math.exp(-u*1.6))][i]; o += wave(x+14+k*70, 286, 58, 38, f, R_ if not g else ('#8fd46a', '#ffb45e', '#c9ced6')[i], 20)
    return svg(o, W, H)[..., :3]
def hero_(x, y, i): return body(joints(x, y, 118, walk(.1+.3*i)), 118)
@still('sound-variation', 'Eight steps on a stone floor', 'The same file 8 times: sounds like a machine', '5 recordings, small pitch and volume changes')
def _(g):
    o = DK; r = np.random.default_rng(6)
    for i in range(8):
        x, y = 22+(i % 4)*110, 30+(i//4)*156; k = [2, 0, 3, 1, 4, 0, 2, 3][i] if g else 0; p = 1+(r.uniform(-.06, .06) if g else 0); v = 1+(r.uniform(-.2, .05) if g else 0); C = ('#5fb4ff', '#46d07f', '#ffd23f', '#c79bff', '#ff9a5e')[k] if g else R_; o += rect(x, y, 102, 136, '#1f2839', 8)
        q = np.random.default_rng(40+k); a, b, c = q.uniform(5, 11), q.uniform(.18, .5), q.uniform(.2, .7); o += wave(x+10, y+58, 84, 40*v, lambda u: math.exp(-u*a)+c*math.exp(-abs(u-b)*16), C, 26)+txt(x+51, y+124, f'step {"ABCDE"[k]}' + (f', {(p-1)*100:+.0f}%' if g else ''), 13.5, '#dfe5ef', 'middle')
    return svg(o, W, H)[..., :3]
@still('doppler-effect', 'A motorcycle passes at 100 km per hour', 'Fixed pitch: it only gets louder and quieter', 'Doppler: high while coming, low while leaving')
def _(g):
    o = sky2('#8fb9d2', '#f2e8d0', 360)+rect(0, 150, 476, 26, '#5d626b')+rect(0, 176, 476, 190, '#141a26')+body(joints(238, 148, 78, dict(ua1=8, fa1=16)), 78); xs = []
    for i in range(7): x0 = 66+i*0; 
    bx = 352; o += (''.join(circ(bx-i*13*1.0, 128, 20+i*24, 'none', 1, '#c2452d', 2.5).replace('/>', f' stroke-opacity="{.75-.1*i:.2f}"/>') for i in range(6)) if g else ''.join(circ(bx, 128, 20+i*24, 'none', 1, '#c2452d', 2.5).replace('/>', f' stroke-opacity="{.75-.1*i:.2f}"/>') for i in range(6)))+circ(bx-20, 146, 13, '#1d2026')+circ(bx+24, 146, 13, '#1d2026')+path([(bx-28, 126), (bx-4, 122), (bx+16, 124), (bx+24, 144), (bx-14, 144), (bx-28, 126)], '#c2452d')+circ(bx+2, 104, 9, '#22262e')+line(bx, 112, bx-6, 124, '#35496b', 10)+line(bx+2, 114, bx+16, 122, '#35496b', 5)
    f = lambda u: 1/(1-.082*math.cos(math.atan2(.09, (.5-u)))) if g else 1.; o += line(40, 268, 440, 268, '#3b4660', 1.5, '5 6')+path([(40+u*400, 268-(f(u)-1)*760) for u in np.linspace(0, 1, 140)], 'none', G_ if g else R_, 6)+txt(440, 204, 'Pitch you hear', 14.5, '#dfe5ef', 'end')+txt(90, 342, 'coming', 14, '#aab6c8', 'middle')+txt(240, 342, 'passing', 14, '#aab6c8', 'middle')+txt(392, 342, 'leaving', 14, '#aab6c8', 'middle'); return svg(o, W, H)[..., :3]
@still('ambient-soundscape', 'One minute in a harbor town', 'One 10 s loop: the same gull every 10 seconds', 'A quiet bed plus single sounds at random times')
def _(g):
    o = DK; r = np.random.default_rng(9); L = ('Waves', 'Gulls', 'Ropes', 'Bell'); C = (B_, '#e6e8ee', '#ffb45e', Y_); o += lanes(L, 24, 72)
    o += wave(114, 56, 344, 22, lambda u: .5+.3*math.sin(u*(19 if g else 37.7)), C[0])
    for i, T in enumerate(([.06, .11, .39, .66, .70, .93], [.2, .33, .52, .81], [.47])):
        if not g: T = [(k+[.35, .6, .85][i])/6 for k in range(6)]
        for q in T: s = r.uniform(.6, 1.2) if g else 1; o += wave(112+q*336, 56+(i+1)*72, 20*s, 24*s, lambda u, i=i: math.sin(math.pi*u) if i == 0 else math.exp(-u*3), C[i+1] if g else R_, 7)
    if not g: o += ''.join(line(112+k*58, 18, 112+k*58, 306, '#55606f', 1.5, '4 5') for k in range(1, 6))
    return svg(o+txt(112, 334, '0 s', 13.5, '#aab6c8')+txt(460, 334, '60 s', 13.5, '#aab6c8', 'end'), W, H)[..., :3]
@still('voice-limiting', '40 arrows land within one second', 'All 40 play: a distorted wall of noise', 'Nearest 6 play: clear, separate hits')
def _(g):
    o = DK+headtop(110, 170, 90, .8); r = np.random.default_rng(4); P = [(r.uniform(24, 226), r.uniform(24, 336)) for _ in range(44)]; P = [p for p in P if math.hypot(p[0]-110, p[1]-170) > 36][:40]; P.sort(key=lambda p: math.hypot(p[0]-110, p[1]-170)); o = DK+rect(12, 12, 226, 336, '#1f2839', 8)+headtop(110, 170, 90, .8)
    for i, (x, y) in enumerate(P): on = (i < 6) or not g; o += line(x, y, x-6, y-20, '#c9a06a' if on else '#4a556d', 3.5)+(circ(x, y, 9, 'none', 1, G_ if g else R_, 2.5) if on else '')
    o += rect(250, 12, 214, 336, '#1f2839', 8)+txt(264, 40, 'Output', 15, '#aab6c8')+line(258, 98, 456, 98, '#fff', 1.5, '5 5')+line(258, 262, 456, 262, '#fff', 1.5, '5 5')+txt(264, 92, 'maximum', 12, '#aab6c8')
    if not g: o += ''.join(rect(262+i*4, 98, 2.8, 164, R_) for i in range(48))
    else: T = [.02, .17, .31, .50, .66, .83]; o += wave(262, 180, 190, 66, lambda u: max([math.exp(-(u-t)*17)*(1-.12*i) for i, t in enumerate(T) if u >= t]+[0.02]), G_, 64)
    return svg(o, W, H)[..., :3]
@still('loudness-target', 'Four sounds in one game', 'No target: players reach for the volume knob', 'Mixed to a target: steady talk, blasts stand out')
def _(g):
    o = DK; N = ('Talk 1', 'Talk 2', 'Music', 'Blast'); V = (.34, .74, .93, .62) if not g else (.55, .55, .42, .84); Y = lambda v: 300-250*v; o += rect(60, Y(.60), 400, Y(.50)-Y(.60), G_, 0, .2)+txt(64, Y(.96), 'green band: target for speech', 13.5, G_)
    for i, (n, v) in enumerate(zip(N, V)): x = 82+i*96; o += rect(x, Y(v), 62, 300-Y(v), (B_, B_, P_, R_)[i], 5)+txt(x+31, 324, n, 15, '#dfe5ef', 'middle')
    return svg(o+line(60, 300, 460, 300, '#55606f', 2)+f'<text transform="translate(40 180) rotate(-90)" font-size="14" font-weight="600" fill="#aab6c8" text-anchor="middle">Loudness</text>', W, H)[..., :3]
