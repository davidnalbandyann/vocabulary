"""Rigging and deformation: real bones, weights, and constraints, computed here."""
from props import *
import props
def norm_(a): return a/np.linalg.norm(a)
def rotm(ax, t): ax = norm_(np.array(ax, float)); K = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3)+math.sin(t)*K+(1-math.cos(t))*K@K
def capsule(R, L, n=72, k=150, x0=0.):
    """A limb along x. R(t) is its radius. Returns points (k+1, n, 3) and faces."""
    T = np.linspace(0, 1, k+1); A = np.linspace(0, 2*pi, n, endpoint=False); P = np.stack([np.stack([np.full(n, x0+t*L), R(t, A)*np.cos(A), R(t, A)*np.sin(A)], 1) for t in T]); F = [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(k) for i in range(n)]; F += [tuple(range(n))[::-1], tuple(k*n+i for i in range(n))]; return P, F
def limb(P, F, m, loc=(0, 0, 0)): o = mesh([tuple(q) for q in P.reshape(-1, 3)], F, m, loc, smooth=True); mod(o, 'SUBSURF', levels=1, render_levels=1); return o
def bone(a, b, m, w=.06):
    """The octahedral bone shape that 3D programs draw."""
    a, b = np.array(a, float), np.array(b, float); d = b-a; l = np.linalg.norm(d); d /= l; u = norm_(np.cross(d, (0, 1, .01))); v = np.cross(d, u); c = a+d*l*.16; V = [a, c+u*w, c+v*w, c-u*w, c-v*w, b]; o = outward(mesh([tuple(q) for q in V], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (5, 2, 1), (5, 3, 2), (5, 4, 3), (5, 1, 4)], m)); ball(tuple(a), w*.55, m, 16); return o
SKIN = lambda c='#d99a72': mat(c, .48, Subsurface_Weight=.35, Subsurface_Radius=(.1, .04, .02), Subsurface_Scale=.25)
stripe = lambda c1, c2, k=7.: (lambda q: dict(base=q.mix(q.math('GREATER_THAN', q.math('SINE', q.math('MULTIPLY', q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeTexCoord').outputs['Object']}).outputs[0], k)), 0.), c1, c2)))

def arm(mode, bend=2.05, hand=True, m=None):
    """A bent arm. mode: 'rigid' joint at one ring, 'soft' linear skinning, 'fixed' skinning plus a corrective shape."""
    R = lambda t, A: (.30+.05*math.exp(-((t-.18)/.14)**2)+(.045*math.exp(-((t-.62)/.12)**2))-.10*t-.03*math.exp(-((t-.5)/.05)**2))*(1+.10*np.sin(A)*math.exp(-((t-.24)/.14)**2)); L = 2.6; P, F = capsule(R, L); J = np.array([L*.5, 0, 0]); w = np.linspace(0, 1, P.shape[0]); w = {'rigid': (w > .5)*1., 'soft': smooth(.41, .59, w), 'fixed': smooth(.43, .57, w)}[mode][:, None, None]; M_ = rotm((0, 1, 0), -bend); Q = (P-J)@M_.T+J; O = P*(1-w)+Q*w
    if mode == 'fixed':
        t = np.linspace(0, 1, P.shape[0]); A = np.linspace(0, 2*pi, P.shape[1], endpoint=False); k = np.exp(-((t-.5)/.055)**2)[:, None]; out = np.clip(-np.sin(A), 0, 1)**1.2; inn = np.clip(np.sin(A), 0, 1); d = np.array([math.sin(bend/2), 0, -math.cos(bend/2)*1.]); dd = norm_(np.array([math.sin(bend/2), 0, -math.cos(bend/2)])); O = O+(k*out)[..., None]*dd*.17; b = np.exp(-((t-.26)/.13)**2)[:, None]*np.clip(np.sin(A), 0, 1); O[..., 2] += b*.13; O = O-(k*inn)[..., None]*(-dd)*.03
    return O, F, J, M_, L

@pair3d('corrective-shape', 'A strong arm bends at the elbow', 'Skinning alone: the elbow sinks in like a hose', 'Corrective shape: sharp elbow, full biceps', e=1.)
def _(g):
    def ex():
        sk = SKIN('#c98560'); O, F, J, M_, L = arm('fixed' if g else 'soft'); r = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(r); o = limb(O, F, sk); o.parent = r; e = (np.array([L, 0, 0])-J)@M_.T+J; d = norm_(e-J); 
        f = ball(tuple(e+d*.20), .27, sk, 48, (1, .85, 1)); f.parent = r; u = np.array([d[2], 0, -d[0]])
        for i in range(4): q = e+d*.30+np.array([0, -.165+.11*i, 0]); t = tube([tuple(q-u*.05), tuple(q+d*.13-u*.03), tuple(q+d*.12+u*.14), tuple(q-d*.02+u*.20)], .066, sk); t.parent = r
        t = tube([tuple(e+d*.05+u*.10+np.array([0, -.20, 0])), tuple(e+d*.20+u*.24+np.array([0, -.22, 0])), tuple(e+d*.24+u*.25+np.array([0, -.04, 0]))], .065, sk); t.parent = r; c = cloth('#2c5a7f', 40); s = lathe((0, 0, 0), [(.36, 0), (.42, .02), (.43, .42), (.36, .46)], c, 64, rot=(0, pi/2, 0)); s.location = (-.05, 0, 0); s.parent = r; b = ball((-.10, 0, .0), .44, c, 48); b.parent = r; r.location = (-.95, 0, .62); r.rotation_euler = (0, -.10, 0)
    stage(ex, '#b6a68c', loc=(-.3, -5.0, 1.5), target=(-.05, 0, 1.02), lens=58)

@pair3d('candy-wrapper', 'A forearm turns 170 degrees to show the palm', 'One bone does the whole twist: the wrist collapses', 'Four twist bones share it: the arm keeps its volume', e=1.)
def _(g):
    def ex():
        R = lambda t, A: .30-.11*smooth(.15, .8, t)+.05*math.exp(-((t-.2)/.18)**2); L = 2.3; P, F = capsule(R, L, 72, 160); T = np.linspace(0, 1, 161); tw = math.radians(172); O = np.empty_like(P); N_ = 5 if g else 1
        for j, t in enumerate(T):
            if g: a = tw*smooth(.12, .98, t); O[j] = P[j]@rotm((1, 0, 0), a).T
            else: w = smooth(.66, .94, t); O[j] = P[j]*(1-w)+(P[j]@rotm((1, 0, 0), tw).T)*w
        sk = SKIN('#e0a887'); r = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(r); o = limb(O, F, mat('#e0a887', .5, nodes=lambda q: dict())); ink = mat('#20406a', .6); o.parent = r
        for i in range(9):  # tattoo lines follow the skin and show the twist
            k = i*8; pts = [tuple(O[j, k]*np.array([1, 1.015, 1.015])) for j in range(14, 156, 3)]; t_ = tube(pts, .013, ink, res=6); t_.parent = r
        e = np.array([L, 0, 0]); q = ball(tuple(e+np.array([.26, 0, 0])), .25, sk, 48, (1.15, .45, 1)); q.parent = r
        for i in range(4): z = .17-.115*i; f = tube([(L+.45, 0, z), (L+.72, -.03, z*1.15), (L+.92-.05*abs(i-1.3), -.08, z*1.2)], .058, sk, radii=(1.1, 1, .75)); f.parent = r
        f = tube([(L+.12, -.03, -.18), (L+.34, -.10, -.34), (L+.52, -.14, -.40)], .066, sk, radii=(1.1, 1, .8)); f.parent = r; c = lathe((0, 0, 0), [(.34, -.1), (.42, 0), (.42, .30), (.35, .33)], cloth('#c8432b', 40), 64, rot=(0, pi/2, 0)); c.parent = r; r.location = (-1.55, 0, 1.0); r.rotation_euler = (0, -.08, .05)
    stage(ex, '#7f9a97', loc=(0, -4.9, 1.5), target=(.08, 0, 1.05), lens=58)

@pair3d('weight-painting', 'A dragon tail on five bones. Color shows who owns each point', 'Hard weights: every point has one bone, so it kinks', 'Blended weights: bones share points, so it curves', e=1.)
def _(g):
    def ex():
        L, K, N = 4.2, 5, 44; R = lambda t, A: (.46*(1-t)**.75+.03)*(1+.0*A); P, F = capsule(R, L, N, 200); T = np.linspace(0, 1, 201); sg = L/K; ang = math.radians(44); joints = [np.array([i*sg, 0, 0]) for i in range(K+1)]; B = []; M_ = np.eye(3); o_ = np.zeros(3); pos = [o_]
        for i in range(K): M_ = M_@rotm((0, 1, 0), -ang if i else .35); B.append((M_, pos[-1])); pos.append(pos[-1]+M_@np.array([sg, 0, 0]))
        x = T*K; W = np.stack([np.clip(1-np.abs(x-(i+.5)), 0, 1) if g else ((x >= i) & (x < i+1+(i == K-1)))*1. for i in range(K)], 1); 
        if g: W = W**1.0; W[x < .5, 0] = 1; W[x > K-.5, K-1] = 1
        W /= W.sum(1, keepdims=True); O = sum(W[:, i, None, None]*((P-joints[i])@B[i][0].T+B[i][1]) for i in range(K)); pal = np.array([[.86, .18, .14], [.96, .62, .12], [.30, .72, .32], [.16, .50, .86], [.56, .30, .78]], np.float32); col_ = (W@pal)
        o = mesh([tuple(q) for q in O.reshape(-1, 3)], F, None, (-1.35, 0, .55), smooth=True); a = o.data.color_attributes.new('w', 'FLOAT_COLOR', 'POINT'); q = np.ones((len(o.data.vertices), 4), np.float32); q[:, :3] = np.repeat(col_, N, 0)**2.2; a.data.foreach_set('color', q.ravel()); o.data.materials.append(mat(nodes=lambda q: dict(base=q('ShaderNodeVertexColor', layer_name='w').outputs[0]), rough=.35)); off = np.array([-1.35, -.62, .55]); bm = mat('#f3f0e8', .35); [bone(pos[i]+off, pos[i+1]+off, bm, .075) for i in range(K)]
        sp = mat('#efe4c8', .4)
        for j in range(8, 190, 11): c = O[j].mean(0); tg = norm_(O[j+2].mean(0)-O[j-2].mean(0)); n_ = np.array([-tg[2], 0, tg[0]]); r_ = .46*(1-T[j])**.75+.03; b = c-n_*r_*.9; tube([tuple(b+np.array([-1.35, 0, .55])), tuple(b-n_*r_*.55+np.array([-1.35, 0, .55])+tg*.05)], r_*.26, sp, radii=(1, .05))
    stage(ex, '#59636e', loc=(0, -5.6, 1.6), target=(-.05, 0, 1.28), lens=54)

def robotleg(hip, knee, ank, m, k, loc=(0, 0, 0)):
    o = np.array(loc); h, n, a = (np.array(v, float)+o for v in (hip, knee, ank)); tube([tuple(h), tuple(n)], .10, m, radii=(1.35, 1.)); tube([tuple(n), tuple(a)], .085, m, radii=(1.15, .8)); [ball(tuple(q), r, k, 32) for q, r in ((h, .15), (n, .135), (a, .10))]
@pair3d('pole-vector', 'A robot crouches. Hips and feet are in the same place', 'No pole target: the knees fold inward', 'Pole target in front: knees point over the toes', e=1.)
def _(g):
    def ex():
        a = mat('#e9a72c', .25, Coat_Weight=.7); k = metal('#8f979e', .3); d = mat('#22272e', .4); H_ = 1.02; box((0, .1, 1.72), (.82, .5, .66), a, bevel=.08); box((0, -.17, 1.78), (.44, .05, .26), d, bevel=.02); box((0, .08, 1.18), (.66, .36, .26), d, bevel=.05); ball((0, .06, 2.33), .27, mat('#f2ead8', .3, Coat_Weight=.5), 48); box((0, -.15, 2.35), (.36, .16, .14), d, bevel=.05); [ball((s*.09, -.235, 2.35), .04, glow('#6ff2ff', 5), 16) for s in (-1, 1)]
        for s in (-1, 1):
            h = np.array([s*.30, .08, 1.10]); an = np.array([s*.46, -.05, .16]); mid = (h+an)/2; l = .62; c = np.linalg.norm(an-h)/2; ht = math.sqrt(max(.01, l*l-c*c)); ax = norm_(an-h); pv = np.array([s*.30, -1., .05]) if g else np.array([-s*1., -.32, .0]); pv = norm_(pv-ax*np.dot(pv, ax)); kn = mid+pv*ht; robotleg(h, kn, an, a, k); box((s*.48, -.18, .08), (.28, .58, .16), d, bevel=.05); tube([(s*.50, .05, 1.90), (s*.74, -.10, 1.55), (s*.62, -.45, 1.35)], .075, a); ball((s*.62, -.47, 1.35), .11, k, 32)
            if g: tg = glow('#ff3f8e', 2.2); ball(tuple(kn+pv*.55), .065, tg, 24); tube([tuple(kn+pv*.14), tuple(kn+pv*.50)], .010, tg)
    stage(ex, '#5f7f8c', loc=(-1.7, -5.0, 1.9), target=(0, -.05, 1.18), lens=58)

@pair3d('joint-placement', 'A finger bends. The bones are drawn beside it', 'Joints between the creases: the finger bends like rubber', 'Joints at the knuckles: clear, flat segments', e=1.)
def _(g):
    def ex():
        L = 3.0; kn = [.0, .44, .74]; R = lambda t, A: (.33-.09*t)*(1+.075*sum(math.exp(-((t-c)/.035)**2) for c in kn[1:])*np.clip(np.sin(A), 0, 1))*math.sqrt(max(1e-3, 1-max(0, (t-.90)/.10)**2)); P, F = capsule(R, L, 72, 220); js = [0., .44, .74] if g else [0., .28, .56]; an = [0.12, .95, .72]; T = np.linspace(0, 1, 221); M_ = np.eye(3); pos = np.zeros(3); B = []
        for i in range(3): M_ = M_@rotm((0, 1, 0), an[i]); B.append((M_.copy(), pos.copy())); nx = js[i+1] if i < 2 else 1.; pos = pos+M_@np.array([(nx-js[i])*L, 0, 0])
        w = .035 if g else .17; W = np.zeros((221, 3)); s1, s2 = smooth(js[1]-w, js[1]+w, T), smooth(js[2]-w, js[2]+w, T); W[:, 0] = 1-s1; W[:, 1] = s1*(1-s2); W[:, 2] = s1*s2; O = sum(W[:, i, None, None]*((P-np.array([js[i]*L, 0, 0]))@B[i][0].T+B[i][1]) for i in range(3))
        if g:
            A = np.linspace(0, 2*pi, 72, endpoint=False)
            for i in (1, 2): O = O+(np.exp(-((T-js[i])/.030)**2)[:, None]*np.clip(np.sin(A), 0, 1))[..., None]*norm_(B[i][0][:, 2]+B[i-1][0][:, 2])*.07
        sk = SKIN('#d08f68'); off = np.array([-1.5, 0, 1.55]); limb(O+off, F, sk); nail = mat('#f0cdb8', .2, Coat_Weight=.5); j = 204; c = O[j, 18]+off; M3 = B[2][0]; nl = ball(tuple(c-M3[:, 2]*.03), .15, nail, 32, (1.25, 1.1, .32)); nl.rotation_euler = (0, sum(an), 0)
        ends = [B[i][1] for i in range(3)]+[pos]; bm = mat('#f7f4ea', .35); rd = glow('#ff3f6e', 1.6); oo = off+np.array([0, -.55, 0]); [bone(ends[i]+oo, ends[i+1]+oo, bm, .07) for i in range(3)]; [ball(tuple(ends[i]+oo), .075, rd, 24) for i in (1, 2)]; ball((-1.75, .05, 1.52), .52, sk, 48, (1, .9, .9))
    stage(ex, '#8b94a3', loc=(-.2, -5.2, 1.5), target=(-.2, 0, 1.02), lens=56)

@pair3d('volume-preservation', 'A rubber ball hits the floor in a cartoon rig', 'Squash only: the ball loses half of itself', 'Flatter means wider: the amount of rubber stays', e=1.)
def _(g):
    def ex():
        k = .52; w = 1/math.sqrt(k) if g else 1.; m = mat(nodes=lambda q: dict(base=q.ramp(q.math('FRACT', q.math('MULTIPLY', q('ShaderNodeSeparateXYZ', {0: q('ShaderNodeTexCoord').outputs['Generated']}).outputs[2], 3.)), (.0, '#d93a2b'), (.49, '#d93a2b'), (.5, '#f5ead2'), (1., '#f5ead2'))), rough=.25, Coat_Weight=.6)
        ball((-.15, 0, .62*k), .62, m, 96, (w, w, k)); gm = mat('#d93a2b', .3, Alpha=.16); [ball((-.15, 0, z), .62, mat('#f5ead2', .4, Alpha=a), 64) for z, a in ((1.95, .22),)]; dk = glow('#1c2c3a', .2); [tube([(x, .1, 1.55), (x, .1, 1.02)], .012, mat('#33475a', .8)) for x in (-.55, -.15, .25)]; r = random.Random(1); [ball((-.15+s*(1.0+r.random()*.4), r.uniform(-.3, .3), .05+.08*r.random()), .05+.05*r.random(), mat('#e9dcc2', .95), 16) for s in (-1, 1) for _ in range(5)]
    stage(ex, '#79a8b8', loc=(0, -5.0, 1.5), target=(0, 0, .98), lens=56)

@pair3d('control-shape', 'The rig that an animator has to grab', 'Bare bones: 40 tiny targets that look the same', 'Control shapes: big, colored, and on the outside', e=1.)
def _(g):
    def ex():
        bd = mat('#9fb4c9', .45, Alpha=.55) if 0 else mat('#a9b8c6', .5); J = dict(hip=(0, 0, 1.12), chest=(0, 0, 1.62), neck=(0, 0, 1.90), head=(0, 0, 2.3)); tube([(0, 0, 1.02), (0, 0, 1.25), (0, 0, 1.62), (0, 0, 1.82)], .25, bd, radii=(.95, .8, 1.15, .7)); ball((0, -.02, 2.17), .24, bd, 48, (.9, 1, 1.15)); tube([(0, 0, 1.8), (0, 0, 2.0)], .09, bd); L = []
        for s in (-1, 1): a, b, c = (s*.27, 0, 1.72), (s*.66, .05, 1.42), (s*.98, -.12, 1.16); tube([a, b, c], .085, bd, radii=(1.2, .9, .65)); ball(c, .085, bd, 24); h, k, f = (s*.13, 0, 1.05), (s*.20, -.06, .58), (s*.24, .04, .12); tube([h, k, f], .12, bd, radii=(1.25, .85, .55)); box((s*.25, -.08, .06), (.16, .40, .12), bd, bevel=.05); L += [(a, b), (b, c), (h, k), (k, f), ((s*.05, 0, 1.75), a)]
        L += [((0, 0, 1.05), (0, 0, 1.35)), ((0, 0, 1.35), (0, 0, 1.75)), ((0, 0, 1.78), (0, 0, 1.98)), ((0, 0, 1.98), (0, 0, 2.38))]
        if not g:
            bm = glow('#2b3440', .6); off = np.array([0, -.42, 0]); [bone(np.array(a)+off, np.array(b)+off, mat('#39424d', .5), .035) for a, b in L]
            for s in (-1, 1): [bone(np.array((s*.98, -.54, 1.16)), np.array((s*(1.10+.03*i), -.62, 1.24-.055*i)), mat('#39424d', .5), .012) for i in range(5)]
        else:
            Y, B_, R_ = (glow(c, 1.5) for c in ('#ffc928', '#2f8dff', '#ff3d4f')); ring = lambda c, r, m, rot=(0, 0, 0), w=.016: torus(c, r, w, m, rot); ring((0, 0, 1.08), .46, Y); ring((0, 0, 1.38), .36, Y); ring((0, 0, 1.68), .44, Y); ring((0, 0, 2.17), .36, Y)
            for s, m in ((-1, R_), (1, B_)):
                c = np.array((s*1.0, -.12, 1.14)); h = .17; E = [(a, b) for a in np.ndindex(2, 2, 2) for b in np.ndindex(2, 2, 2) if sum(abs(np.array(a)-np.array(b))) == 1 and a < b]; [tube([tuple(c+(np.array(a)-.5)*2*h), tuple(c+(np.array(b)-.5)*2*h)], .013, m, res=6) for a, b in E]; t = np.linspace(0, 2*pi, 40)[:-1]; tube([(s*.25+.20*math.cos(q), -.08+.36*math.sin(q), .03) for q in t], .016, m, cyclic=True); ball((s*.24, -.75, .60), .05, m, 20); ball((s*.80, .75, 1.44), .05, m, 20)
            t = np.linspace(0, 2*pi, 60)[:-1]; tube([(.85*math.cos(q), .62*math.sin(q), .012) for q in t], .016, glow('#f4f4f4', 1.3), cyclic=True)
    stage(ex, '#434c58', loc=(-.9, -5.6, 2.2), target=(0, 0, 1.22), lens=56)

@pair3d('facs', 'The same face, two kinds of smile', 'Only the mouth moves: a polite, empty smile', 'Cheeks push up and eyes narrow: a real smile', e=1.)
def _(g):
    def ex():
        (x, y, z), d = space((-1.15, -1.1, -1.2), (1.15, 1.05, 1.25), 200); X = np.abs(x); P = (X, y, z); F = ell((x, y, z), (0, .08, .22), (.86, .86, .88)); F = smin(F, ell(P, (0, -.22, -.42), (.60, .55, .50)), .25); up = .10 if g else 0.
        F = smax(F, -ell(P, (.32, -.84, .20), (.20, .16, .16)), .08); F = smin(F, ell(P, (.43, -.60, -.12+up), (.24, .20+.05*g, .18+.02*g)), .12); F = smin(F, ell((x, y, z), (0, -.92, -.06), (.13, .15, .13)), .06); F = smin(F, ell(P, (.12, -.86, -.10), (.08, .09, .07)), .04)
        cy = -.50+1.05*X**2; F = smin(F, seg(P, (0, -.74, -.43), (.36, -.62, -.28), .07, .03), .07); F = smin(F, seg(P, (0, -.74, -.60), (.36, -.62, -.34), .075, .03), .07); op = .065*np.clip(1-(X/.40)**2, 0, 1)**.5; F = smax(F, -np.maximum(np.maximum(np.abs(z-cy)-op-.004, X-.40), y+.42), .02)
        F = smin(F, ell(P, (.32, -.66, .20), (.19, .17, .175)), .02); o1 = .030 if g else .078; zc = .195-.035*g+(-.10*g)*(0)+(.30*(X-.32)**2*(-1 if 0 else 1))*0; F = smax(F, -np.maximum(np.maximum(np.abs(z-(zc+(.03-1.2*(X-.32)**2)*(1. if g else .0)))-o1*np.clip(1-((X-.32)/.155)**2, 0, 1)**.5, np.abs(X-.32)-.155), y+.62), .012)
        F = smin(F, ell(P, (.89, .06, .10), (.12, .09, .22)), .05)
        if g: fa = np.exp(-(y+.55)**2/.15); F = F+sum(.020*np.exp(-((z-(.16+k*.10*(X-.52)/.15*.9))/.010)**2)*smooth(.50, .55, X)*smooth(.72, .64, X)*(y < -.1) for k in (-1, 0, 1)); q = np.hypot(X-.02, (z+.28)*.9); F = F+.028*np.exp(-((q-.47)/.018)**2)*(z < .0)*(z > -.45)*(y < -.3)
        L_ = (0, 0, 1.18); skin(F, (-1.15, -1.1, -1.2), d, SKIN('#e3a57c'), L_); [ball((s*.32, -.645, 1.18+.20), .165, mat('#f8f6f0', .12, Coat_Weight=1.), 48) for s in (-1, 1)]; [ball((s*.32, -.775, 1.18+.195), .062, mat('#3a5f2c', .15), 32, (1, .6, 1)) for s in (-1, 1)]; [ball((s*.32, -.803, 1.18+.195), .032, mat('#050505', .05, Coat_Weight=1.), 24, (1, .6, 1)) for s in (-1, 1)]; te = mat('#fbf7ee', .2, Coat_Weight=.5); [box((i*.085, -.58-.05*(1-abs(i)/4), 1.18-.45+1.05*(i*.085)**2), (.08, .05, .11), te, bevel=.015) for i in range(-4, 5)]; box((0, -.44, 1.18-.45), (.8, .05, .3), mat('#4a1614', .8), bevel=.02); hr = mat('#4b2a17', .7); [tube([(s*.15, -.83, 1.18+.44+.02*g), (s*.32, -.80, 1.18+.50-.02*g), (s*.50, -.66, 1.18+.43-.02*g)], .045, hr, radii=(1, 1.1, .5)) for s in (-1, 1)]; ball((0, .18, 1.18+.42), .90, hr, 64, (1.0, .95, .86)); tube([(0, .15, .1), (0, .1, .8)], .34, SKIN('#e3a57c')); lathe((0, .15, -.05), [(.95, 0), (.75, .22), (.42, .34)], cloth('#2f6f73', 40), 64)
    stage(ex, '#d3b98f', loc=(-.9, -5.0, 1.4), target=(0, 0, 1.15), lens=68, fill=20)
