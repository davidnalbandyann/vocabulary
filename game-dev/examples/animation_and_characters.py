from flat import *
import functools
BG = sky2('#9cc3dc', '#f3e7cf', 360); FL = lambda y=300, c='#c7b48f': rect(0, y, 476, 360-y, c)+rect(0, y, 476, 4, '#a8946f')
ROOM = f'<defs>{lg("rm", "#e9dfcc", "#d6c7ab")}</defs><rect width="476" height="360" fill="url(#rm)"/>'
def dot(p, c='#1f6fd6', r=5): return circ(p[0], p[1], r, '#fff', 1, c, 3)
def bones(J, c='#1f6fd6'):
    o = ''.join(line(*J[a], *J[b], c, 3) for a, b in (('hip', 'ch'), ('ch', 'hd'), ('ch', 'e1'), ('e1', 'h1'), ('ch', 'e2'), ('e2', 'h2'), ('hip', 'k1'), ('k1', 'f1'), ('hip', 'k2'), ('k2', 'f2'))); return o+''.join(dot(J[k], c) for k in J)
def reach(J, h, hand, t, l=None, bend=-1):
    e, w = ('e1', 'h1') if hand == 1 else ('e2', 'h2'); J[e], J[w] = ik2(J['ch'], t, .165*h, .16*h, bend); return J
def stand(J, h, leg, t, bend=-1): k, f = ('k1', 'f1') if leg == 1 else ('k2', 'f2'); J[k], J[f] = ik2(J['hip'], t, .25*h, .25*h, bend); return J

def armmesh(deg, smoothw):
    """A forearm mesh of 14 by 40 quads bent at the elbow. Weights are either all-or-nothing or blended."""
    a = math.radians(deg); n, m = 40, 9; P = np.zeros((n+1, m+1, 2)); w = np.zeros(n+1)
    for i in range(n+1):
        x = i/n*330-165; r = 38+9*math.exp(-((x+80)/50)**2)-9*max(0, x)/165-3*math.exp(-(x/26)**2); w[i] = smooth(-46, 46, x) if smoothw else float(x > 0)
        for j in range(m+1): y = (j/m*2-1)*r; p = np.array([x, y]); q = np.array([x*math.cos(a)+y*math.sin(a), -x*math.sin(a)+y*math.cos(a)]); P[i, j] = p*(1-w[i])+q*w[i]
    return P+np.array([210, 250]), w
@still('skin-weights', 'An arm mesh bending at the elbow', 'Each point follows one bone: the elbow folds', 'Weights blend over the joint: a smooth bend')
def _(g):
    P, w = armmesh(82, g); o = ROOM
    for i in range(P.shape[0]-1):
        c = mix(np.array([70, 130, 220]), np.array([240, 120, 60]), (w[i]+w[i+1])/2)
        for j in range(P.shape[1]-1): o += path([P[i, j], P[i+1, j], P[i+1, j+1], P[i, j+1], P[i, j]], f'rgb({c[0]:.0f},{c[1]:.0f},{c[2]:.0f})', '#1b2230', .9)
    a = math.radians(82); return svg(o+line(45, 250, 210, 250, '#fff', 4)+line(210, 250, 210+165*math.cos(a), 250-165*math.sin(a), '#fff', 4)+dot((45, 250), '#111', 7)+dot((210, 250), '#111', 7)+tag(60, 306, 'upper arm bone', '#2f62b5')+tag(290, 120, 'forearm bone', '#b54e1f'), W, H)[..., :3]
@still('dual-quaternion-skinning', 'A forearm with the wrist turned 170 degrees', 'Linear blend: the wrist collapses like candy wrap', 'Dual quaternions: the wrist keeps its thickness')
def _(g):
    o = ROOM; n, m = 46, 22; P = np.zeros((n+1, m+1, 3)); tw = math.radians(168)
    for i in range(n+1):
        u = i/n; x = 40+u*330; r = 44-11*u; w = float(smooth(.28, .78, np.array(u)))
        for j in range(m+1):
            a = 2*math.pi*j/m; p0 = np.array([math.cos(a), math.sin(a)])*r; p1 = np.array([math.cos(a+tw), math.sin(a+tw)])*r; q = np.array([math.cos(a+tw*w), math.sin(a+tw*w)])*r if g else p0*(1-w)+p1*w; P[i, j] = (x, 180+q[0], q[1])
    Q = []
    for i in range(n):
        for j in range(m): q = [P[i, j], P[i+1, j], P[i+1, j+1], P[i, j+1]]; z = sum(k[2] for k in q); e1, e2 = q[1]-q[0], q[3]-q[0]; nn = np.cross(e1, e2); nn = nn/(np.linalg.norm(nn)+1e-6); s = .55+.45*abs(nn[2])*.7+.25*(-nn[1] if nn[2] > 0 else nn[1]); Q.append((z, q, s, j))
    for z, q, s, j in sorted(Q, key=lambda k: k[0]): c = np.clip(np.array([228, 170, 132] if j % 4 else [178, 74, 58])*s, 0, 255); o += path([k[:2] for k in q]+[q[0][:2]], f'rgb({c[0]:.0f},{c[1]:.0f},{c[2]:.0f})', '#5a2f20', .5)
    o += '<g transform="translate(366 180)"><path d="M0-32Q34-40 54-30L92-26Q100-22 92-17L58-15L98-9Q104-4 97 1L58 2L92 8Q97 13 90 17L52 17L72 24Q74 30 66 31L36 31Q14 36 0 32Z" fill="#e3ab84" stroke="#5a2f20"/><path d="M22-34L40-62Q50-66 52-56L40-32Z" fill="#e3ab84" stroke="#5a2f20"/></g>'
    return svg(o+'<path d="M196 82a70 24 0 0 1 96 0" stroke="#1f6fd6" stroke-width="5" fill="none"/><path d="M298 90l-20-3 12-14z" fill="#1f6fd6"/>', W, H)[..., :3]

def lever(): return rect(318, 196, 60, 104, '#59616e', 6)+rect(326, 206, 44, 30, '#333a45', 4)+line(348, 214, 306, 156, '#8c939f', 9)+circ(304, 152, 12, '#d23b32')
@still('inverse-kinematics', 'A character reaching for a lever', 'Fixed animation: the hand grabs air', 'IK: elbow and shoulder solve so the hand lands')
def _(g):
    h = 210; J = joints(196, 300, h, dict(lean=6, ua1=60, fa1=98, ua2=-14, fa2=6, th1=12, sh1=-2, th2=-14, sh2=-20))
    if g: J['hip'][0] += 0; reach(J, h, 1, (303, 154), bend=1) if np.hypot(*(J['ch']-np.array([303, 154]))) < h*.325 else None
    if g: s = np.array([303, 154])-J['ch']; J['e1'], J['h1'] = ik2(J['ch'], (303, 154), .19*h, .185*h, -1)
    return svg(ROOM+FL()+lever()+body(J, h)+circ(303, 153, 24, 'none', 1, '#1f9d55' if g else '#d23b32', 4), W, H)[..., :3]
@still('foot-ik', 'A traveler standing on uneven stone steps', 'Flat pose: one foot floats, one sinks in', 'Foot IK: each foot finds its own step')
def _(g):
    h = 200; o = BG+path([(0, 360), (0, 318), (176, 318), (176, 268), (300, 268), (300, 226), (476, 226), (476, 360)], '#8b8171')+''.join(rect(x, y, w, 7, '#b0a592') for x, y, w in ((0, 318, 178), (174, 268, 128), (298, 226, 178)))+''.join(path([(a, b), (a+c, b+d)], 'none', '#6f6657', 2) for a, b, c, d in ((40, 330, 24, 22), (120, 340, 30, 6), (220, 290, 26, 26), (350, 250, 14, 34), (420, 268, 30, 12), (260, 330, 40, 10)))
    if g: J = joints(176, 318, h, dict(lean=5, ua1=14, fa1=30, ua2=-14, fa2=8)); J['hip'] += 0; d = np.array([0, 20.]); J = {k: v+(d if k in ('hip', 'ch', 'hd', 'e1', 'e2', 'h1', 'h2') else 0) for k, v in J.items()}; stand(J, h, 1, (212, 264), 1*-1); stand(J, h, 2, (142, 314), -1)
    else: J = joints(176, 292, h, dict(lean=2, th1=20, sh1=16, th2=-18, sh2=-24, ua1=14, fa1=30, ua2=-14, fa2=8))
    m = body(J, h); c = '#1f9d55' if g else '#d23b32'; return svg(o+m+''.join(circ(J[f][0]+6, J[f][1], 24, 'none', 1, c, 4) for f in ('f1', 'f2')), W, H)[..., :3]
@still('full-body-ik', 'Picking up a coin near the ground', 'Arm-only IK: the arm stretches like rubber', 'Full-body IK: knees, hips, and spine help')
def _(g):
    h = 200; t = np.array([330., 288.]); o = ROOM+FL()+circ(332, 293, 9, '#f0b429', 1, '#a8741a', 3)
    if not g: J = joints(196, 300, h, dict(lean=4, th1=10, th2=-10, sh2=-14)); J['h1'] = t-np.array([4, 6]); J['e1'] = (J['ch']+J['h1'])/2+np.array([-4, 6.]); return svg(o+body(J, h), W, H)[..., :3]
    J = joints(238, 300, h, dict(lean=82, head=-34, th1=88, sh1=-26, th2=20, sh2=-70, ua2=-30, fa2=-20)); J['e1'], J['h1'] = ik2(J['ch'], t-np.array([4, 6]), .165*h, .16*h, 1); return svg(o+body(J, h), W, H)[..., :3]
@anim('look-at', 'A guard as a bird flies past', 'Head locked: the guard looks asleep', 'Look-at: eyes lead, then the head follows', dur=3.6, fps=12, colors=96)
def _(g, t):
    T = 3.6; u = t/T; bx = 238+190*math.cos(2*math.pi*u); by = 62+18*math.sin(4*math.pi*u); d = math.sin(2*math.pi*u) < 0; hx = float(np.clip((bx-238)/190, -1, 1)); lag = float(np.clip(math.cos(2*math.pi*(u-.07)), -1, 1)); yaw = lag*20 if g else 0; ey = hx*9 if g else 0; tilt = lag*5 if g else 0
    o = sky2('#8fb7d6', '#efe3c9')+path([(0, 300), (0, 190), (40, 190), (40, 170), (90, 170), (90, 190), (130, 190), (130, 170), (180, 170), (180, 190), (296, 190), (296, 170), (346, 170), (346, 190), (386, 190), (386, 170), (436, 170), (436, 190), (476, 190), (476, 300)], '#93866f')
    f = 12*math.sin(t*22); s = 1 if d else -1; s = -s; o += f'<g transform="translate({bx:.1f} {by:.1f}) scale({-s} 1)"><path d="M-20 0Q0-12 22-2L32 2L22 5Q0 12-20 0L-34-6L-30 6Z" fill="#27313f"/><path d="M-6-3Q-4-{16+f:.0f}-18-{22+f:.0f}Q6-{18+f:.0f} 10-3Z" fill="#3c4a5e"/></g>'
    o += '<path d="M150 300Q152 232 198 222L278 222Q324 232 326 300Z" fill="#3e5a86"/><path d="M186 226L238 262L290 226L278 214H198Z" fill="#c8ced8"/>'+f'<g transform="rotate({tilt:.1f} 238 214)"><rect x="222" y="186" width="32" height="34" fill="#c98f68"/><ellipse cx="238" cy="158" rx="44" ry="50" fill="#e3ab84"/><g transform="translate({yaw:.1f} 0)"><ellipse cx="220" cy="156" rx="10" ry="7.5" fill="#fff"/><ellipse cx="256" cy="156" rx="10" ry="7.5" fill="#fff"/>{circ(220+ey*.55, 156-(2.5 if g else 0), 5, "#22160e")}{circ(256+ey*.55, 156-(2.5 if g else 0), 5, "#22160e")}<path d="M208 142q12-6 22 0M246 142q12-6 22 0" stroke="#4a2c1a" stroke-width="4" fill="none"/><path d="M238 160l5 14h-9" stroke="#b97a55" stroke-width="3" fill="none"/><path d="M222 186q16 8 32 0" stroke="#8a4a35" stroke-width="4" fill="none"/></g><path d="M190 150Q190 96 238 94Q286 96 286 150Q286 132 238 130Q190 132 190 150Z" fill="#8d97a6"/><path d="M188 146h100v9H188z" fill="#667080"/></g>'
    return svg(o, W, 450)[..., :3]

def mini(x, y, p, h=64, **k): return body(joints(x, y, h, p), h, **k)
@still('motion-matching', 'Choosing the next animation for a sharp left turn', 'Plays the run clip: feet slide around the turn', 'Searches clips: picks the closest path and pose')
def _(g):
    o = rect(0, 0, 476, 360, '#1a2130'); base = [(60+40*k*.9, 0) for k in range(5)]
    def tr(x, y, c, f, w=5): P = [(x+k*9, y-f(k)) for k in range(9)]; return path(P, 'none', c, w)+circ(*P[0], 6, c)
    want = lambda k: k**2*.72; o += txt(24, 34, 'What the player wants', 15)+rect(24, 46, 190, 126, '#232d40', 10)+tr(66, 156, '#ffd23f', want, 6)+mini(176, 164, run(.1), 84)
    L = [('Run straight', lambda k: 0, run(.1), 8.4), ('Run, wide left', lambda k: k**2*.3, run(.35), 3.9), ('Run, sharp left', lambda k: k**2*.66, {**run(.12), 'lean': 24}, .6)]
    for i, (n, f, p, c) in enumerate(L):
        y = 46+i*104; hit = (i == 2) if g else (i == 0); o += rect(244, y, 212, 92, '#232d40', 10, 1, '#46d07f' if hit and g else '#ff6b5e' if hit else None, 4)+tr(262, y+70, '#5fb4ff', f, 5)+mini(376, y+84, p, 62)+txt(258, y+22, n, 13.5)+(txt(446, y+48, f'{c}', 17, '#46d07f' if hit else '#8fa0b8', 'end') if g else '')
    o += (txt(24, 214, 'Cost of each clip:', 15)+txt(24, 238, 'path difference', 14, '#aab6c8', w=500)+txt(24, 258, '+ pose difference', 14, '#aab6c8', w=500)+txt(24, 292, 'Lowest cost wins,', 14, '#46d07f')+txt(24, 312, 'checked every 0.1 s', 14, '#46d07f')) if g else txt(24, 214, 'A rule picks the clip:', 15)+txt(24, 240, 'speed > 4 = run', 15, '#ff8a80')+txt(24, 266, 'The turn is ignored.', 14, '#aab6c8', w=500)
    return svg(o, W, H)[..., :3]

IDLE = dict(ua1=6, fa1=14, ua2=-8, fa2=6, th1=5, sh1=-3, th2=-6, sh2=-12, lean=1)
@anim('cross-fade', 'A runner who stops', 'No blend: the pose snaps in one frame', 'Cross-fade: run melts into idle in 0.25 s', dur=2.4, fps=15, colors=96)
def _(g, t):
    s = 1.2; b = float(np.clip((t-s)/.27, 0, 1)) if g else float(t >= s); b = b*b*(3-2*b); b2 = float(np.clip((t-2.1)/.27, 0, 1)) if g else float(t >= 2.25); q = b*(1-b2); p = lerp(run(t*1.6667), IDLE, q); sc = min(t, s+.12)*230; o = sky2('#9cc3dc', '#f3e7cf')+''.join(pine(((i*130-sc*.4) % 650)-80, 246, 110, '#7fa58e', '#6b927c') for i in range(5))+rect(0, 244, 476, 60, '#b7a271')+''.join(rect(((i*80-sc) % 640)-80, 262+i % 3*9, 34, 4, '#9a8657', 2) for i in range(8))
    return svg(o+f'<ellipse cx="238" cy="252" rx="46" ry="6" fill="#6b5b36" fill-opacity=".5"/>'+body(joints(238, 250, 168, p), 168)+tag(238, 16, 'idle' if q > .5 else 'run', anchor='middle'), W, 450)[..., :3]
@still('blend-space', 'The same character at rising speed', 'Two clips only: walk flips to run at 3 m/s', 'Blend space: walk and run mix by speed')
def _(g):
    o = BG+FL(262); 
    for i in range(6):
        u = i/5; k = smooth(.0, 1., np.array(u)) if g else float(u > .5); p = lerp({**walk(.19), 'y': 0}, {**run(.19)}, float(k)); o += body(joints(48+i*76, 262, 112, p), 112)+txt(48+i*76, 296, f'{1+i*1.0:.0f} m/s', 13, '#3a3222', 'middle')
    o += rect(38, 318, 400, 10, '#8b7a55', 5)+''.join(circ(48+i*76, 323, 8, c, 1, '#fff', 2) for i, c in enumerate(['#2f7fd6', '#2f7fd6', '#2f7fd6', '#d2572b', '#d2572b', '#d2572b'] if not g else ['#2f7fd6', '#4f78b8', '#736f98', '#936679', '#b35e57', '#d2572b']))
    return svg(o+txt(40, 350, 'walk', 14, '#1f5fa8')+txt(436, 350, 'run', 14, '#b5431c', 'end'), W, H)[..., :3]
@still('animation-state-machine', 'Code that decides which animation plays', 'Flags pile up: jumping while dead is possible', 'One state at a time, with named transitions')
def _(g): return code('''func _process():
!  if is_running and not is_jumping:
!    if not is_hit or is_blocking:
      play("run")
!  if is_jumping and not is_dead:
    play("jump")
!  if is_hit and not is_jumping:
    play("hit")   # fights with "run"
# 5 flags = 32 combinations
# most of them were never tested''') if not g else code('''enum State { IDLE, RUN, JUMP, HIT, DEAD }

+const NEXT = {
+  State.IDLE: [State.RUN, State.JUMP, State.HIT],
+  State.RUN:  [State.IDLE, State.JUMP, State.HIT],
+  State.JUMP: [State.IDLE, State.HIT],
+  State.HIT:  [State.IDLE, State.DEAD],
+  State.DEAD: [],
+}
func go(to):
  if to in NEXT[state]:
    state = to
    play(CLIP[to], blend = 0.15)''')
@anim('root-motion', 'A traveler walking past fence posts', 'Moved by code: feet skate on the ground', 'Root motion: the step moves the body, feet stick', dur=2.4, fps=15, colors=96)
def _(g, t):
    h = 170; u = (t/1.2) % 1; P = [joints(0, 0, h, walk(k/60)) for k in range(61)]
    def adv(uu):
        d = 0; n = int(uu*60)
        for k in range(n): a, b = P[k], P[k+1]; f = 'f1' if a['f1'][1] > a['f2'][1] else 'f2'; d += -(b[f][0]-a[f][0])
        return d
    full = adv(1); s = (int(t/1.2)*full+adv(u)) if g else t/1.2*full*5/3; o = sky2('#a8cbb8', '#f1ead0')+rect(0, 246, 476, 60, '#a89463')
    sp = full*2/3; M = int(476/sp)+3; o += ''.join(rect((i*sp-s) % (sp*M)-sp, 190, 12, 62, '#6d4c30', 2) for i in range(M))+rect(0, 204, 476, 8, '#80593a')+''.join(rect((i*sp/2-s) % (sp*M)-sp, 270, 26, 5, '#8a7748', 2) for i in range(2*M))
    return svg(o+'<ellipse cx="238" cy="252" rx="50" ry="6" fill="#5e5130" fill-opacity=".5"/>'+body(joints(238, 250, h, walk(u)), h), W, 450)[..., :3]
@still('motion-warping', 'One vault animation, a taller wall', 'Played as recorded: the hand misses the edge', 'Motion warping: the path bends to hit the edge')
def _(g):
    top = 172; o = BG+FL(306)+rect(288, top, 190, 140, '#8b8171')+rect(284, top-4, 194, 12, '#b0a592'); h = 128; off = 0 if not g else 1
    A = joints(62, 306, h, run(.12)); B = joints(166, 306-(66 if g else 34), h, dict(lean=20, th1=70, sh1=-10, th2=-30, sh2=-64, ua1=132, fa1=150, ua2=110, fa2=140)); C_ = joints(262, 306-(112 if g else 58), h, dict(lean=30, th1=40, sh1=-30, th2=0, sh2=-36, ua1=80, fa1=100, ua2=40, fa2=60)); t = (296, top-3) if g else (296, top+48); C_['e1'], C_['h1'] = ik2(C_['ch'], t, .165*h, .16*h, 1)
    pts = [J['hip'] for J in (A, B, C_)]; q = [(1-u)**2*pts[0]+2*u*(1-u)*(2*pts[1]-(pts[0]+pts[2])/2)+u*u*pts[2] for u in np.linspace(0, 1, 20)]
    return svg(o+path(q, 'none', '#1f6fd6', 4, 'stroke-dasharray="2 9"')+f'<g opacity=".45">{body(A, h)}</g><g opacity=".7">{body(B, h)}</g>'+body(C_, h)+circ(296, top-2, 20, 'none', 1, '#1f9d55' if g else '#d23b32', 4), W, H)[..., :3]

@anim('procedural-animation', 'A robot spider crossing rubble', 'Baked walk: legs pass through the rocks', 'Procedural: each foot steps onto real ground', dur=3.2, fps=12, colors=80)
def _(g, t):
    T = 3.2; per = 420.; s = t/T*per; r = np.random.default_rng(3); gy = lambda x: 232-26*math.sin(2*math.pi*x/per)-18*math.sin(2*math.pi*x/per*3+1)-(7*abs(math.sin(2*math.pi*x/per*7))); o = sky2('#e3b98a', '#f6e6c8')+path([(0, 300)]+[(x, gy(x+s)) for x in range(0, 480, 4)]+[(476, 300)], '#7d5b43')+path([(x, gy(x+s)) for x in range(0, 480, 4)], 'none', '#a77d5c', 5); cx = 238; wx = cx+s; hts = [gy(wx+d) for d in (-90, -45, 0, 45, 90)]; by = (sum(hts)/5-62) if g else 150; tl = math.degrees(math.atan2(hts[4]-hts[0], 180)) if g else 0; st = 70.; back = ''; fr = ''
    for i, (hx, rest, ph) in enumerate(((-30, -104, 0), (-12, -48, .5), (12, 36, .25), (30, 92, .75))):
        for side in (0, 1):
            p = (ph+.5*side) % 1; u = (wx/st+p) % 1; n = math.floor(wx/st+p); 
            if g: plant = lambda k: (k-p+.5)*st+rest+side*14; w = float(np.clip((u-.7)/.3, 0, 1)); w = w*w*(3-2*w); X = plant(n)*(1-w)+plant(n+1)*w; Y = gy(X)-26*math.sin(math.pi*w); X -= s
            else: X = cx+rest+side*14-(u-.5)*st*(1 if u < .7 else 0)+(0 if u < .7 else (u-.85)*st*2.3); Y = 226-(20*math.sin(math.pi*(u-.7)/.3) if u > .7 else 0)
            a = np.array([cx+hx, by+4+hx*math.tan(math.radians(tl))]); k, f = ik2(a, (X, Y), 74, 84, -1 if X > a[0] else 1); k = np.array([k[0], k[1]]); c = '#38414f' if side == 0 else '#667386'; q = line(*a, *k, c, 8)+line(*k, *f, c, 6)+circ(*k, 6, '#e2572b')+circ(*f, 4, '#1a1f28')
            if side == 0: back += q
            else: fr += q
    return svg(o+back+f'<g transform="rotate({tl:.1f} {cx} {by:.1f})"><ellipse cx="{cx}" cy="{by:.1f}" rx="54" ry="27" fill="#d9dee6"/><path d="M{cx-54} {by:.1f}a54 27 0 0 0 108 0z" fill="#aab3c0"/><circle cx="{cx+34}" cy="{by-5:.1f}" r="9" fill="#1a1f28"/><circle cx="{cx+36}" cy="{by-6:.1f}" r="4" fill="#4fd3ff"/></g>'+fr, W, 450)[..., :3]

@still('additive-animation', 'A runner hit in the shoulder', 'Full hit clip: the run stops for half a second', 'Additive: the flinch is added onto the run')
def _(g):
    o = BG+FL(286); 
    for i in range(4):
        p = run(.12+i*.21); a = [0, 1, .5, .1][i]
        if g: p = {**p, 'lean': p['lean']-26*a, 'head': p['head']+22*a, 'ua1': p['ua1']-34*a, 'fa1': p['fa1']+22*a}
        elif i in (1, 2): p = dict(lean=-20, head=18, ua1=-40, fa1=30, ua2=30, fa2=70, th1=14, sh1=4, th2=-12, sh2=-22)
        J = joints(66+i*114, 286, 142, p); o += body(J, 142)+(f'<path d="M{J["ch"][0]+34:.0f} {J["ch"][1]:.0f}l22-14-4 13 20 1-18 10 10 14-20-7-10 14 0-18-16-4z" fill="#f0b429" stroke="#c2452d" stroke-width="2"/>' if i == 1 else '')+txt(66+i*114, 316, ('0.0 s', '0.1 s', '0.3 s', '0.5 s')[i], 14, '#3a3222', 'middle')
    return svg(o, W, H)[..., :3]
@still('layered-blending', 'Reloading a crossbow while running', 'Whole-body clip: the legs stop to reload', 'Split at the spine: legs run, arms reload')
def _(g):
    o = BG+FL(286); 
    for i in range(3):
        L = run(.1+i*.24) if g else dict(IDLE); U = dict(ua1=[40, 60, 34][i], fa1=[96, 108, 84][i], ua2=[52, 30, 46][i], fa2=[100, 62, 96][i], lean=10 if g else 2, head=8); J = joints(86+i*150, 286, 178, {**L, **U}); h1, h2 = J['h1'], J['h2']; bow = line(h2[0]-16, h2[1]+6, h2[0]+46, h2[1]-6, '#5b3b20', 7)+f'<path d="M{h2[0]+36:.0f} {h2[1]-32:.0f}q18 28 2 54" stroke="#3a2716" stroke-width="5" fill="none"/>'; o += bow+body(J, 178)+(path([J['hip']+[-22, -2], J['hip']+[22, -2]], 'none', '#1f6fd6', 4) if g else '')
    return svg(o, W, H)[..., :3]

# ---------- small physics ----------
def verlet(P, sticks, steps, pin=None, grav=.32, floor=None, drag=.99, it=14, wind=None, limits=()):
    P = np.array(P, float); Q = P.copy(); out = [P.copy()]; L = [np.linalg.norm(P[a]-P[b]) for a, b in sticks]
    for s in range(steps):
        V = (P-Q)*drag; Q = P.copy(); P = P+V; P[:, 1] += grav
        if wind: P += wind(s, P)
        for _ in range(it):
            for (a, b), l in zip(sticks, L): d = P[b]-P[a]; n = np.linalg.norm(d)+1e-6; c = d*(n-l)/n/2; P[a] += c; P[b] -= c
            for a, b, m in limits:
                d = P[b]-P[a]; n = np.linalg.norm(d)+1e-6
                if n < m: c = d*(n-m)/n/2; P[a] += c; P[b] -= c
            if floor is not None: hit = P[:, 1] > floor; P[hit, 1] = floor; Q[hit, 0] += (P[hit, 0]-Q[hit, 0])*.35
            if pin: pin(s, P)
        out.append(P.copy())
    return out
KJ = ['hip', 'ch', 'hd', 'k1', 'k2', 'f1', 'f2', 'e1', 'e2', 'h1', 'h2']; SK = [(0, 1), (1, 2), (0, 3), (0, 4), (3, 5), (4, 6), (1, 7), (1, 8), (7, 9), (8, 10)]
@functools.lru_cache(None)
def rag():
    J = joints(150, 180, 130, dict(lean=6, ua1=20, fa1=40, ua2=-30, fa2=-10, th1=10, sh1=0, th2=-14, sh2=-20)); P = [J[k] for k in KJ]; st = {'n': 0}
    def w(s, X): return np.stack([np.where(np.isin(np.arange(11), (1, 2, 7, 9)), .95, .62)*(s < 10), np.zeros(11)], 1)
    n = lambda a, b: np.linalg.norm(np.array(P[a])-P[b])
    def pin(s, X): m = (X[:, 0] < 212) & (X[:, 1] > 178) & (np.arange(11) != 2); X[m, 1] = np.minimum(X[m, 1], 178)
    return verlet(P, SK, 84, pin, .42, 256, .992, 16, w, [(1, 3, n(1, 3)*.55), (1, 4, n(1, 4)*.55), (0, 2, n(0, 2)*.9), (0, 5, n(0, 5)*.45), (0, 6, n(0, 6)*.45), (3, 4, 9), (5, 6, 12), (1, 9, 14), (1, 10, 14)])
@anim('ragdoll', 'A stunt dummy knocked off a crate', 'Death clip: falls stiff and ends in midair', 'Ragdoll: joints go limp and find the ground', dur=2.4, fps=15, colors=96)
def _(g, t):
    o = sky2('#c9b9a2', '#efe5d2')+rect(0, 254, 476, 50, '#8c7858')+rect(76, 184, 136, 72, '#8a5a34', 3)+''.join(line(76, 184+k*24, 212, 184+k*24, '#5f3b20', 3) for k in range(4))+line(80, 188, 208, 252, '#5f3b20', 4); dm = dict(coat='#e0b13a', coat2='#a87f22', leg='#e0b13a', leg2='#a87f22', skin='#f0cf74', hair='#a87f22', scarf='#2b2f36', boot='#2b2f36'); f = max(0, t-.4)*34
    if g: R = rag(); a = R[min(int(f), len(R)-1)]; J = {k: a[i] for i, k in enumerate(KJ)}; return svg(o+body(J, 130, c=dm), W, 450)[..., :3]
    J = joints(150, 180, 130, dict(lean=6, ua1=20, fa1=40, ua2=-30, fa2=-10, th1=10, sh1=0, th2=-14, sh2=-20)); q = min(max(0, t-.4)/.5, 1); return svg(o+f'<g transform="translate({q*70:.1f} {-10*math.sin(math.pi*q)+0:.1f}) rotate({88*q*q:.1f} 158 180)">{body(J, 130, c=dm)}</g>', W, 450)[..., :3]
@anim('physical-animation', 'A guard hit by three thrown sacks', 'Animation only: the sacks have no effect', 'Physical: joints give way, then pull back', dur=3, fps=12, colors=96)
def _(g, t):
    o = ROOM+rect(0, 262, 476, 40, '#a8946f'); hits = ((.35, 0, 1), (1.3, 1, -1), (2.2, 0, 1)); k = lambda a, w: math.exp(-a*3.4)*math.sin(a*w)*(a > 0); ln = sum(s*k(t-T, 8) for T, _, s in hits)*34 if g else 0; hd = sum(s*k(t-T-.08, 9) for T, _, s in hits)*44 if g else 0; ar = sum(s*k(t-T-.05, 7) for T, _, s in hits)*70 if g else 0; J = joints(238, 264, 190, dict(lean=ln, head=hd, ua1=10-ar, fa1=24-ar*1.4, ua2=-12-ar*.8, fa2=2-ar*1.3, th1=8+ln*.12, sh1=-6, th2=-12, sh2=-18)); o += body(J, 190, c=dict(coat='#4a5d7a', coat2='#33435a', scarf='#c8ced8'))
    for T, hi, s in hits:
        a = t-T; y0 = 128
        if a < 0: x = 238-s*(26-a*640); y = y0+abs(a)*0
        else: x = 238-s*(26+a*70); y = min(y0+a*a*620, 254)
        if -.36 < a < 1.: o += f'<path d="M{x-17:.1f} {y+12:.1f}q-6-22 12-24q18-2 22 8q6 18-6 18z" fill="#b08a56" stroke="#7a5c34" stroke-width="2"/>'
    return svg(o, W, 450)[..., :3]
@functools.lru_cache(None)
def cape(n=3.0, fps=15):
    h = 178; cols, rows = 1, 11; dt = 4; total = int(n*fps)*dt; P0 = [(0, 0)]; res = []
    def anchor(f): t = f/dt/fps; J = joints(238, 262, h, run(t*1.6667)); return J['ch']+np.array([-7, 2.])
    a0 = anchor(0); P = [(a0[0]-k*7, a0[1]+k*4) for k in range(12)]; st = [(k, k+1) for k in range(11)]
    def pin(s, X): X[0] = anchor(s+1-total if s >= total else s+1)
    w = lambda s, X: np.stack([-.20-.16*np.sin(s*.21+np.arange(12)*.55), .02+.18*np.cos(s*.33+np.arange(12)*.6)], 1)
    R = verlet(P, st, total*2, pin, .12, None, .965, 20, w); return R[total::dt]
@anim('cloth-simulation', 'A running hero in a long cape', 'Rigid cape: a board glued to the back', 'Simulated: the cape trails, lifts, and folds', dur=3, fps=15, colors=80)
def _(g, t):
    h = 178; J = joints(238, 262, h, run(t*1.6667)); sc = t/3*600; o = sky2('#e6a35f', '#f8e3b8')+''.join(pine(((i*150-sc*.5) % 750)-100, 258, 130, '#a8794e', '#94683f') for i in range(5))+rect(0, 256, 476, 50, '#8a6a42')+''.join(rect(((i*75-sc) % 600)-70, 274+i % 3*8, 40, 4, '#6f5231', 2) for i in range(8))
    if g: K = cape(); C_ = K[min(int(round(t*15)), len(K)-1)]; q = np.gradient(C_, axis=0); nn = np.stack([-q[:, 1], q[:, 0]], 1)/(np.linalg.norm(q, axis=1)[:, None]+1e-6); wd = np.linspace(3, 24, 12)[:, None]*(1+.25*np.sin(np.arange(12)*1.1+t*12.566))[:, None]; pts = [*(C_+nn*wd*.5), *(C_-nn*wd*.9)[::-1]]; o += path(pts, '#7a1f2b', '#7a1f2b', 5)+path([*(C_+nn*wd*.1)], 'none', '#a83344', 4)
    else: a = J['ch']; o += f'<g transform="rotate({run(t*1.6667)["lean"]:.1f} {a[0]:.1f} {a[1]:.1f})">'+path([a+[-6, 0], a+[-14, 96], a+[-52, 96], a+[-10, -2]], '#7a1f2b', '#7a1f2b', 5)+'</g>'
    return svg(o+body(J, h, c=dict(coat='#2f4a6b', coat2='#22364f', scarf='#7a1f2b')), W, 450)[..., :3]

def head2d(o='', hair=''): return '<path d="M204 252h68v60h-68z" fill="#c98f68"/><path d="M130 360Q136 300 204 288H272Q340 300 346 360Z" fill="#2f6b62"/><ellipse cx="238" cy="182" rx="74" ry="90" fill="#e3ab84"/><path d="M280 116Q322 170 300 226Q282 268 238 272Q286 240 288 186Z" fill="#c98f68" fill-opacity=".6"/>'+o+hair
FACE = '<ellipse cx="210" cy="182" rx="13" ry="8" fill="#fff"/><ellipse cx="266" cy="182" rx="13" ry="8" fill="#fff"/><circle cx="211" cy="182" r="6.5" fill="#33502f"/><circle cx="267" cy="182" r="6.5" fill="#33502f"/><path d="M194 164q16-9 30 0M252 164q16-9 30 0" stroke="#4a2c1a" stroke-width="5" fill="none"/><path d="M238 184l7 26h-13" stroke="#b97a55" stroke-width="3.5" fill="none"/><path d="M216 236q22 10 44 0" stroke="#a4503f" stroke-width="5" fill="none"/>'
@still('strand-hair', 'A long side-parted haircut', 'Solid mesh: hair like a plastic helmet', 'Strands: 2,600 hairs, stray ends, soft shine')
def _(g):
    r = np.random.default_rng(3); bg = '<rect width="476" height="360" fill="#8fa3a8"/>'
    if not g: return svg(bg+'<path d="M150 178Q138 72 238 70Q342 72 328 190Q340 280 322 318Q300 330 290 300Q306 236 296 160Q250 156 222 112Q200 150 180 164Q172 236 188 300Q176 330 152 318Q138 270 150 178Z" fill="#5b2f1a"/>'.replace('"#5b2f1a"/>', '"#3b1c0e" transform="translate(0 6)"/>')+head2d(FACE)+'<path d="M150 190Q138 72 238 70Q342 72 328 190Q340 280 322 318Q300 330 292 300Q306 236 298 164Q250 156 222 112Q200 150 178 168Q172 236 186 300Q176 330 152 318Q138 270 150 190Z" fill="#7a4022"/><path d="M176 118Q206 84 252 86Q300 92 312 128Q280 104 242 106Q206 108 176 118Z" fill="#b87a4c"/>', W, H)[..., :3]
    back = ''; fr = ''
    for i in range(2600):
        s = -1 if r.random() < .42 else 1; u = r.random(); d = r.random(); px, py = 222+r.normal(0, 2.5)+s*d*3, 88+d*24; ex = 238+s*(58+u*40)+r.normal(0, 5); ey = 306+r.normal(0, 16)+u*8; m = 238+s*(66+u*34); my = 128+d*34-u*30; c = np.array([88, 46, 26])*(.55+.9*r.random()); hl = r.random() < .16; c = c*1.55 if hl else c
        q = f'<path d="M{px:.1f} {py:.1f}C{px+s*34:.1f} {py-18+d*10:.1f} {m:.1f} {my-34:.1f} {m+s*2:.1f} {my+40:.1f}S{ex+s*14:.1f} {ey-70:.1f} {ex:.1f} {ey:.1f}" stroke="rgb({min(c[0],255):.0f},{min(c[1],255):.0f},{min(c[2],255):.0f})" stroke-width="{1.5 if u<.6 else 1.1}" fill="none"/>'
        fr += q
    cap = '<path d="M158 170Q150 78 222 80Q318 78 318 170Q290 140 240 118Q226 108 222 100Q206 140 158 170Z" fill="#3b1e10"/>'
    im = svg(bg+head2d(FACE)+cap+fr, W, H)[..., :3]; x, y = grid(); X, Y = x/1.5, y/1.5; band = np.exp(-((Y-(118+((X-238)/90)**2*26))/9)**2)*smooth(100, 70, abs(X-238)); hairm = (im[..., 0] > im[..., 2]*1.6) & (lum(im)[..., 0] < .42) & (Y < 190); return np.clip(im+(band*hairm)[..., None]*np.array([.42, .30, .20])*(.4+.9*noise(H, W, 3, 2)[..., None]), 0, 1)
@still('blend-shapes', 'A smile built from blend shapes', 'Only the mouth moves: a smile that feels false', 'Cheeks, lids, and brows join in: a real smile')
def _(g):
    m = '<path d="M196 226Q238 278 280 226Q238 242 196 226Z" fill="#8a2f2a"/><path d="M203 230Q238 248 273 230Q238 243 203 230Z" fill="#fff"/><path d="M196 226Q238 278 280 226" stroke="#a4503f" stroke-width="4" fill="none"/>'
    if not g: f = FACE[:FACE.index('<path d="M216 236')]+m
    else: f = '<path d="M196 185Q210 170 224 185Q210 180 196 185ZM252 185Q266 170 280 185Q266 180 252 185Z" fill="#fff"/><path d="M196 186Q210 168 224 186M252 186Q266 168 280 186" stroke="#3a2214" stroke-width="5" fill="none"/><path d="M204 181a7 7 0 0 1 13 0zM260 181a7 7 0 0 1 13 0z" fill="#33502f"/><path d="M194 157q16-13 30-3M252 154q16-10 30 3" stroke="#4a2c1a" stroke-width="5" fill="none"/><path d="M238 184l7 24h-13" stroke="#b97a55" stroke-width="3.5" fill="none"/><path d="M186 206Q200 190 220 204M256 204Q276 190 290 206" stroke="#c98f68" stroke-width="4" fill="none"/><ellipse cx="200" cy="212" rx="18" ry="11" fill="#e88a70" fill-opacity=".5"/><ellipse cx="276" cy="212" rx="18" ry="11" fill="#e88a70" fill-opacity=".5"/><path d="M188 180l-11-6M189 187l-12 1M288 180l11-6M287 187l12 1" stroke="#b97a55" stroke-width="2.5"/>'+m.replace('278', '284')
    hair = '<path d="M160 176Q150 74 238 74Q326 74 316 176Q306 130 270 118Q214 128 160 176Z" fill="#5b2f1a"/>'; sl = ''.join(txt(18, 42+i*42, n, 12.5, '#dfe6ee')+rect(18, 50+i*42, 92, 7, '#46545c', 3)+rect(18, 50+i*42, 92*v, 7, '#f0b429' if v else '#46545c', 3) for i, (n, v) in enumerate((('Smile', .9), ('Cheek raise', .8*g), ('Lid tighten', .7*g), ('Brow lift', .3*g))))
    return svg('<rect width="476" height="360" fill="#6f8890"/><rect x="8" y="16" width="112" height="176" rx="8" fill="#1d262b" fill-opacity=".88"/>'+f'<g transform="translate(58 0)">{head2d(f, hair)}</g>'+sl, W, H)[..., :3]
@still('eye-shading', 'A close-up of an eye', 'Flat texture: a painted ball, no life', 'Wet highlight, lid shadow, dark rim, depth')
def _(g):
    x, y = grid(); X, Y = (x/1.5-238)/110, (y/1.5-186)/110; skin = np.array([.80, .56, .43])*(.9+.12*noise(H, W, 5, 3, 2)[..., None])*(1-.10*np.clip(X, -1, 2)[..., None]); r = np.hypot(X, Y); a = np.arctan2(Y, X); up_ = -.62*np.clip(1-(X/1.62)**2, 0, 1)**.8; lo = .46*np.clip(1-(X/1.62)**2, 0, 1)**.9; m = smooth(-.012, .012, Y-up_)*smooth(.012, -.012, Y-lo); sc = np.array([.93, .90, .88])*np.ones((H, W, 1))
    if g: v = noise(H, W, 34, 5, 4); vn = np.exp(-(abs(v-.5)/.012)**2)*smooth(.7, 1.5, abs(X)); sc = sc*(1-.42*smooth(.55, 1.6, abs(X)))[..., None]; sc = mix(sc, np.array([.78, .35, .30]), (vn*.45)[..., None]); sc = mix(sc, np.array([.83, .50, .44]), smooth(1.25, 1.55, abs(X))[..., None])
    ir = .50; f = noise(1, 720, 7, 4, 3)[0]; fi = f[((a+math.pi)/(2*math.pi)*719).astype(int)]; f2 = noise(1, 720, 2.2, 9, 2)[0][((a+math.pi)/(2*math.pi)*719).astype(int)]
    if g: px, py = X-.03, Y+.0; rp = np.hypot(px, py); b = .55+.7*fi+.35*f2; col = mix(np.array([.62, .42, .16]), np.array([.14, .34, .36]), smooth(.19, .34, rp+.06*(fi-.5))[..., None])*b[..., None]; col = col*(1-.80*smooth(.38, .51, r))[..., None]*(1+1.0*np.clip(.55*Y+.3*X+.1, 0, 1)*smooth(.16, .4, r))[..., None]; col = np.where((rp < .185)[..., None], .012, mix(np.array([.012]*3), col, smooth(.18, .215, rp)[..., None])); e = mix(col, sc, smooth(ir-.03, ir+.035, r)[..., None])
    else: col = np.ones((H, W, 3))*np.array([.24, .46, .50]); col = np.where((r < .19)[..., None], .03, col); e = np.where((r < ir)[..., None], col, sc)
    if g: sh = 1-.62*np.exp(-np.clip(Y-up_, 0, 9)/.15); e = e*sh[..., None]; w = np.exp(-((Y-lo+.022)/.012)**2); e = e+w[..., None]*.35; hl = smooth(.015, -.015, np.maximum(abs(X+.17)-.085, abs(Y+.20)-.10)); e = mix(e, np.ones(3), (hl*(.94-.0*X))[..., None]); e = e+(.35*np.exp(-(((X-.2)/.11)**2+((Y-.2)/.07)**2)))[..., None]
    crease = np.exp(-((Y-(up_-.17-.05*np.cos(X)))/.035)**2)*smooth(1.6, 1.2, abs(X)); skin = skin*(1-.35*crease[..., None]); im = mix(skin, e, m[..., None]); o = path([(238+110*q, 186+110*(-.62*max(1-(q/1.62)**2, 0)**.8)) for q in np.linspace(-1.62, 1.62, 60)], 'none', '#2a1710', 7 if g else 5)
    rr = np.random.default_rng(1); o += ''.join(f'<path d="M{238+110*q:.1f} {186-68*max(1-(q/1.62)**2,0)**.8:.1f}q{q*12:.1f} -14 {q*26+rr.normal(0,2):.1f} {-27-rr.random()*10:.1f}" stroke="#20110b" stroke-width="2.6" fill="none"/>' for q in np.linspace(-1.45, 1.55, 44 if g else 16)); o += ''.join(line(238-150+i*3.4, 70-26*math.sin(i/90*math.pi)+rr.normal(0, 5), 238-150+i*3.4+15, 58-26*math.sin(i/90*math.pi)+rr.normal(0, 4), '#3b2114', 2.6) for i in range(90)); return draw(np.clip(im, 0, 1), o)
@functools.lru_cache(None)
def tail(g, T=2.4, fps=15):
    dt = 4; N = int(T*fps)*dt; h = 176
    def anc(f): t = (f % N)/dt/fps; J = joints(238, 256, h, run(t*1.6667)); return J['hd']+np.array([-15, -3.])
    P = [(anc(0)[0]-k*8, anc(0)[1]+k*2) for k in range(9)]
    def pin(s, X): X[0] = anc(s+1); X[1] = X[0]+np.array([-9, -2.])
    R = verlet(P, [(k, k+1) for k in range(8)], N*3, pin, .20, None, .95, 18, lambda s, X: np.array([[-.10, 0]])); return R[2*N::dt]
@anim('spring-bones', 'A runner with a ponytail and a pouch', 'Ponytail and pouch fixed: a toy figure', 'Spring bones: they swing late and settle', dur=2.4, fps=15, colors=80)
def _(g, t):
    h = 176; J = joints(238, 256, h, run(t*1.6667)); sc = t/2.4*560; o = sky2('#8fc1c9', '#f0ead2')+''.join(rect(((i*140-sc*.4) % 560)-90, 120+(i*37 % 40), 84, 140, ('#c9a27e', '#b98f74', '#d6b592')[i % 3], 3) for i in range(5) if True)+rect(0, 250, 476, 60, '#7a7f88')+''.join(rect(((i*140-sc) % 700)-100, 276, 60, 6, '#e8e4d6') for i in range(5)); N = int(2.4*15); T_ = tail(True)[int(round(t*15)) % N] if g else np.array([J['hd']+np.array([-15-k*8.2, -3+k*2.6]) for k in range(9)])
    w = [7, 11, 13, 13, 12, 10, 8, 5, 2]; q = np.gradient(T_, axis=0); nn = np.stack([-q[:, 1], q[:, 0]], 1)/(np.linalg.norm(q, axis=1)[:, None]+1e-6); W_ = np.array(w)[:, None]*.6; tl = path([*(T_+nn*W_), *(T_-nn*W_)[::-1]], '#a34a1e', '#a34a1e', 2)+circ(*T_[1], 6, '#f0b429'); sw = 26*math.sin(2*math.pi*(t*1.6667*2)-1.1) if g else 0; hp = J['hip']; pouch = f'<g transform="rotate({sw:.1f} {hp[0]-8:.1f} {hp[1]-2:.1f})">{line(hp[0]-8, hp[1]-2, hp[0]-10, hp[1]+14, "#5b3b20", 4)}<path d="M{hp[0]-22:.1f} {hp[1]+12:.1f}h26l3 22q-15 8-31 0z" fill="#8a5a34" stroke="#5b3b20" stroke-width="2"/></g>'
    return svg(o+tl+body(J, h, c=dict(hair='#a34a1e', coat='#2f7a6b', coat2='#1f5a4e', scarf='#efe4cc'))+pouch, W, 450)[..., :3]
@still('animation-retargeting', 'One sitting clip on a tall and a short character', 'Copied angles: the dwarf hovers over the bench', 'Retargeted: hips and hands fit each body')
def _(g):
    o = ROOM+FL(316)+rect(40, 236, 396, 14, '#8a5a34', 3)+rect(66, 250, 14, 68, '#6b4326')+rect(394, 250, 14, 68, '#6b4326'); S_ = dict(lean=4, th1=84, sh1=2, th2=78, sh2=-6, ua1=22, fa1=74, ua2=10, fa2=62)
    A = joints(150, 316, 236, S_); A = {k: v+np.array([0, 230-A['hip'][1]]) for k, v in A.items()}; B = joints(336, 316, 150, {**S_, **(dict(sh1=2, sh2=-6) if not g else dict(th1=80, sh1=4, th2=70, sh2=-12))}); y = 230 if g else 176; B = {k: v+np.array([0, y-B['hip'][1]]) for k, v in B.items()}
    dw = body(B, 150, c=dict(coat='#6a4fa0', coat2='#4c3778', hair='#a8461e', scarf='#d9dee6')); bx, by = B['hd']; beard = f'<path d="M{bx-6:.1f} {by+3:.1f}Q{bx-2:.1f} {by+36:.1f} {bx+9:.1f} {by+38:.1f}Q{bx+17:.1f} {by+16:.1f} {bx+12:.1f} {by+5:.1f}Z" fill="#a8461e"/>'
    return svg(o+body(A, 236)+dw+beard+('' if g else line(300, 176, 300, 232, '#d23b32', 3)+path([(293, 183), (300, 174), (307, 183)], 'none', '#d23b32', 3)+path([(293, 226), (300, 235), (307, 226)], 'none', '#d23b32', 3)), W, H)[..., :3]
@still('control-rig', 'Posing a character for a throw', 'Raw skeleton: rotate 11 joints one by one', 'Control rig: drag 5 handles, the rest follows')
def _(g):
    h = 236; J = joints(228, 326, h, dict(lean=-10, head=6, th1=36, sh1=20, th2=-26, sh2=-40, ua1=150, fa1=196, ua2=70, fa2=96)); o = '<rect width="476" height="360" fill="#3a414d"/>'+''.join(line(x, 326+(k*8), x+40, 326+k*8, '#4b5361', 1.5) for k in range(4) for x in range(0, 476, 60))+f'<g opacity="{.5 if not g else .92}">{body(J, h)}</g>'
    if not g: return svg(o+bones(J, '#ff8a4a')+tag(16, 14, '11 joints to rotate'), W, H)[..., :3]
    R = lambda p, r, c, k='c': (circ(p[0], p[1], r, 'none', 1, c, 5) if k == 'c' else path([(p[0]-r, p[1]-r), (p[0]+r, p[1]-r), (p[0]+r, p[1]+r), (p[0]-r, p[1]+r), (p[0]-r, p[1]-r)], 'none', c, 5)); return svg(o+R(J['h1'], 20, '#ffd23f', 's')+R(J['h2'], 20, '#ffd23f', 's')+R(J['f1']+[6, 0], 20, '#46d07f', 's')+R(J['f2']+[6, 0], 20, '#46d07f', 's')+f'<ellipse cx="{J["hip"][0]:.0f}" cy="{J["hip"][1]:.0f}" rx="52" ry="16" fill="none" stroke="#4fb4ff" stroke-width="5"/>'+tag(16, 14, '5 handles to drag'), W, H)[..., :3]
