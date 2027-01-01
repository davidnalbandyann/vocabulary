"""Files and 3D printing: scale, axes, compression, and real printed layers."""
from props import *
import props
def layers(F, lo, d, h, m, loc=(0, 0, 0), sag=None, axis=2, r=.5):
    """Cuts a field into printed layers: every layer is a strand with a round edge, like real filament."""
    n = F.shape[axis]; z = lo[axis]+np.arange(n)*d; k = np.round((z-lo[axis])/h); c = np.clip(((k*h)/d).round().astype(int), 0, n-1); G = np.take(F, c, axis=axis); u = (z-lo[axis]-k*h)/(h/2); b = (1-np.sqrt(np.clip(1-u*u, 0, 1)))*h*r; sh = [1, 1, 1]; sh[axis] = n; G = G+b.reshape(sh); return skin(G, lo, d, m, loc)
PLA = lambda c: mat(c, .38, Coat_Weight=.15)
def bed(c='#24282e'): box((0, .1, -.04), (3.4, 2.6, .08), mat(c, .5), bevel=.03); [box((x, .1, .002), (.008, 2.5, .003), mat('#4a515b', .6), bevel=0) for x in np.linspace(-1.5, 1.5, 11)]; [box((0, y, .002), (3.2, .008, .003), mat('#4a515b', .6), bevel=0) for y in np.linspace(-1.0, 1.2, 8)]
def easychair(s=1., loc=(0, 0, 0), rot=0.):
    e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); b4 = set(D_().objects); y = cloth('#e2a72e', 45); box((0, 0, .44), (.95, .85, .24), y, bevel=.09); box((0, .38, .82), (.95, .2, .75), y, bevel=.09); [box((q*.52, 0, .58), (.18, .88, .44), y, bevel=.08) for q in (-1, 1)]; [cyl((a*.40, b*.32, .15), .03, .3, wood(), 16) for a in (-1, 1) for b in (-1, 1)]; [setattr(o, 'parent', e) for o in D_().objects if o not in b4 and o is not e]; e.scale = (s,)*3; e.location = loc; e.rotation_euler = (0, 0, rot)
@pair3d('real-world-scale', 'An armchair placed in a living room with AR', 'Wrong units: the chair is as tall as a toy', 'Meters: the seat is at knee height', e=1.)
def _(g):
    def ex(): box((0, 1.7, 1.5), (7, .1, 3), mat('#b9cfc6', .9), bevel=0); box((0, 1.63, .07), (7, .04, .14), mat('#f4f0e6', .6), bevel=0); box((0, 0, -.022), (7, 5, .06), wood('#9c6a3e', '#cf9a63'), bevel=0); easychair(1. if g else .24, (-.45, .1 if g else -.2, 0), .35); person((.75, .2, 0), 1.72, rot=-.3); cyl((-1.75, 1.1, .9), .03, 1.8, metal('#3a3a3c', .4)); lathe((-1.75, 1.1, 1.65), [(.28, 0), (.18, .32)], glow('#ffe2ac', 2.), 48); box((1.9, 1.3, .9), (.7, .4, 1.8), wood('#5a3520', '#8c5a34'), bevel=.02)
    stage(ex, '#b9cfc6', loc=(-.3, -5.6, 1.5), target=(0, 0, .88), lens=46)
@pair3d('apply-scale', 'A rounded street sign, stretched from a cube', 'Scale left at 4 x 1: round edges become ovals', 'Scale applied first: every edge has one radius', e=1.)
def _(g):
    def ex():
        e = mat('#1f6fb5', .22, Coat_Weight=.7); w = mat('#f4f2ea', .35); m0 = outward(box((0, 0, 0), (1, 1, 1), e, bevel=0)); m1 = outward(box((0, 0, 0), (1, 1, 1), w, bevel=0))
        for o, s, y, r in ((m1, (2.75, .24, 1.25), 0, .17), (m0, (2.55, .26, 1.05), -.03, .15)):
            v = [q.co[:] for q in o.data.vertices]
            if g: [setattr(q, 'co', tuple(a*b for a, b in zip(q.co, s))) for q in o.data.vertices]; r_ = min(r, .115)
            else: o.scale = s; r_ = .24
            o.location = (0, y, 1.35); mod(o, 'BEVEL', width=r_ if g else r_, segments=8, limit_method='NONE', use_clamp_overlap=False); [setattr(p, 'use_smooth', True) for p in o.data.polygons]
        text('HARBOR ST', (0, -.20, 1.33), .36, w, ext=.006); [cyl((x, .1, .55), .05, 1.2, metal('#8f979e', .3)) for x in (-.9, .9)]
    stage(ex, '#b9c7a5', loc=(-.9, -5.2, 1.7), target=(0, 0, 1.06), lens=56)
@pair3d('up-axis', 'A robot exported from one program into another', 'Z-up file read as Y-up: it lies on its back', 'Axis converted on export: it stands', e=1.)
def _(g):
    def ex():
        e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); b4 = set(D_().objects); a = mat('#3fa58f', .22, Coat_Weight=.8); b = metal('#aab2ba', .3); k = mat('#1c2026', .4); w = mat('#f2ead8', .3, Coat_Weight=.5); box((0, 0, 1.05), (.78, .5, .70), a, bevel=.08); box((0, -.26, 1.10), (.42, .04, .28), w, bevel=.02); [cyl((x, -.29, 1.10), .045, .03, glow(c, 2.5), rot=(pi/2, 0, 0)) for x, c in ((-.11, '#ffca3a'), (0, '#ff5a3a'), (.11, '#5ac8ff'))]; cyl((0, 0, 1.45), .10, .12, b); box((0, 0, 1.72), (.62, .48, .46), w, bevel=.10); box((0, -.245, 1.73), (.48, .04, .20), k, bevel=.03); [ball((s*.12, -.265, 1.73), .05, glow('#63f0ff', 5), 24) for s in (-1, 1)]; cyl((0, 0, 2.03), .015, .2, b); ball((0, 0, 2.14), .05, glow('#ff5a3a', 3), 24)
        for s in (-1, 1): ball((s*.48, 0, 1.28), .15, b, 32); tube([(s*.50, 0, 1.26), (s*.66, -.03, .98), (s*.62, -.20, .76)], .075, k); ball((s*.62, -.22, .74), .12, a, 32); cyl((s*.20, 0, .58), .09, .36, k); box((s*.22, -.06, .14), (.32, .52, .28), a, bevel=.06)
        [setattr(o, 'parent', e) for o in D_().objects if o not in b4 and o is not e]
        if not g: e.rotation_euler = (-pi/2, 0, 0); e.location = (0, 1.0, .27)
        for v, c in (((1, 0, 0), '#ff4a4a'), ((0, -1, 0), '#4acb5a'), ((0, 0, 1), '#3f8cff')): o_ = np.array((-1.55, -.6, .03)); tube([tuple(o_), tuple(o_+np.array(v)*.45)], .02, glow(c, 1.4), res=12); ball(tuple(o_+np.array(v)*.48), .045, glow(c, 1.4), 16)
    stage(ex, '#8c86a8', loc=(-1.6, -4.9, 2.1), target=(0, .1, .98), lens=54)
@pair3d('geometry-quantization', 'A ceramic cat for a web shop. Both files have the same points', '6 bits: points snap to a grid, the glaze ripples', '14 bits: smooth, and the file is still small', e=1.)
def _(g):
    def ex():
        lo, hi = (-1.0, -1.0, 0), (1.3, .9, 2.35); P, d = space(lo, hi, 130); x, y, z = P; X = np.abs(x); F = ell(P, (0, .1, .55), (.60, .55, .62)); F = smin(F, ell(P, (0, .0, 1.05), (.40, .38, .55)), .2); F = smin(F, ell(P, (0, -.14, 1.55), (.46, .40, .38)), .08); F = smin(F, seg((X, y, z), (.26, -.05, 1.82), (.34, -.02, 2.16), .15, .025), .05); F = smin(F, ell((X, y, z), (.12, -.46, 1.46), (.14, .12, .10)), .05); F = smin(F, ell((X, y, z), (.22, -.38, .16), (.15, .24, .15)), .08); T = np.minimum.reduce([seg(P, a, b, r1, r2) for a, b, r1, r2 in (((.35, .35, .14), (.85, .1, .14), .13, .13), ((.85, .1, .14), (.95, -.25, .2), .13, .11), ((.95, -.25, .2), (.78, -.45, .32), .11, .08))]); F = smin(F, T, .08); F = np.maximum(F, .01-z); F = ndi.gaussian_filter(F, 1.); o = skin(F, lo, d, mat('#3f86a8', .06, Coat_Weight=1.), (0, 0, 0))
        if not g: n = len(o.data.vertices); v = np.empty(n*3, np.float32); o.data.vertices.foreach_get('co', v); st = 2.35/63; v = np.round(v/st)*st*.55+v*.45 if 0 else np.round(v/st)*st; o.data.vertices.foreach_set('co', v); o.data.update()
        w = mat('#f5efe0', .15, Coat_Weight=1.); k = mat('#15202a', .1, Coat_Weight=1.); [ball((s*.17, -.50, 1.63), .055, k, 24, (1, .5, 1.2)) for s in (-1, 1)]; ball((0, -.60, 1.50), .035, mat('#e58a8a', .2), 16, (1.3, .7, .9))
    stage(ex, '#d9b48c', loc=(-.7, -5.0, 1.8), target=(.1, 0, 1.06), lens=62)
@pair3d('layer-height', 'A printed ogre bust, 8 cm tall', '0.8 mm layers: steps all over the skull', '0.15 mm layers: the lines almost disappear', e=1.)
def _(g):
    def ex(): bed(); F, lo, d, P = ogre(2, 260, raw=True); layers(F, lo, d, .022 if g else .085, PLA('#e0702f'), (0, 0, 1.44)); [ball((s*.285, -.60, 1.565), .112, PLA('#e0702f'), 32) for s in (-1, 1)]
    stage(ex, '#b9c4cc', loc=(-1.2, -5.0, 2.3), target=(0, 0, 1.38), lens=60, fill=12)
@pair3d('overhang-angle', 'The letter T, printed standing up', '90 degree overhang: strands sag into the air', '45 degree slope: each layer rests on the last', e=1.)
def _(g):
    def ex():
        bed(); lo, hi = (-1.15, -.45, 0), (1.15, .45, 1.95); (x, y, z), d = space(lo, hi, 210); X = np.abs(x); st = np.maximum(X-.25, z-1.8); tp = np.maximum(X-.95, np.abs(z-1.58)-.25) if not g else np.maximum(np.maximum(X-.95, z-1.83), (1.0-z+(X-.25)*1.0)*.707); F = np.maximum(np.minimum(st, tp), np.abs(y)-.28); F = ndi.gaussian_filter(F, .8); F[:, :, 0] = .05; F[:, :, -1] = .05; m = PLA('#2f8fbf'); layers(F, lo, d, .045, m)
        if not g:
            r = random.Random(4)
            for s in (-1, 1):
                for i in range(26): a = r.uniform(.28, .55); b = r.uniform(.70, .95); y_ = r.uniform(-.26, .26); dp = r.uniform(.05, .34)*(1 if r.random() < .8 else 1.9); tube([(s*a, y_, 1.345), (s*(a+b)/2, y_+r.uniform(-.03, .03), 1.345-dp), (s*b, y_, 1.345)], .021, m, res=8)
                [tube([(s*r.uniform(.5, .9), r.uniform(-.25, .25), 1.34), (s*r.uniform(.5, .95), r.uniform(-.25, .25), 1.1), (s*r.uniform(.5, .95), r.uniform(-.25, .25), r.uniform(.7, 1.0))], .016, m, res=8) for _ in range(5)]
    stage(ex, '#d6cbb8', loc=(-1.2, -4.9, 1.5), target=(0, 0, .96), lens=60)
@pair3d('print-orientation', 'A printed hook holds a heavy bag', 'Printed standing: it snaps between two layers', 'Printed lying down: layers run along the curve', e=1.)
def _(g):
    def ex():
        m = PLA('#d9472f'); a = np.linspace(-.15*pi, 1.0*pi, 40); C = [(0., 0., 2.45), (0., 0., 1.75)]+[(.38-.38*math.cos(pi-t) if 0 else .38+.38*math.cos(t+0), 0, 1.35-.0-.38*math.sin(t)) for t in a[::-1]]; lo, hi = (-.35, -.25, .7), (1.1, .25, 2.6); (x, y, z), d = space(lo, hi, 230); F = None
        for p, q in zip(C[:-1], C[1:]): s = seg((x, y, z), p, q, .15, .15); F = s if F is None else np.minimum(F, s)
        F = np.maximum(F, np.abs(y)-.15); dz = 0
        if g: layers(F, lo, d, .028, m, (-.35, 0, 0), axis=1)
        else:
            cut = 1.22; low = np.maximum(F, (z-cut)*1.0+.03*np.sin(x*40)*0); up = np.maximum(F, cut-z); k = x < .4
            A_ = np.where(k, np.maximum(F, cut-z), F); A1 = np.maximum(np.maximum(F, cut-z), x-.38); B_ = np.minimum(np.maximum(F, z-cut), np.maximum(F, .38-x)); layers(A1, lo, d, .040, m, (-.35, 0, 0)); o = layers(B_, lo, d, .040, m, (-.30, 0, -.42)); o.rotation_euler = (0, .28, 0)
        box((-.35, 0, 2.62), (1.5, .6, .14), wood(), bevel=.02); dz, dx, rt = (0, 0, 0) if g else (-.42, .36, .18)
        bg = cloth('#3f7f73', 40); e = bpy.data.objects.new('r', None); b3d.C.scene.collection.objects.link(e); O = [box((0, 0, .42), (1.15, .55, .70), bg, bevel=.12), box((0, -.29, .40), (.60, .05, .36), mat('#f2ead8', .8), bevel=.02), tube([(-.36, 0, .72), (-.22, 0, 1.02), (0, 0, 1.13), (.22, 0, 1.02), (.36, 0, .72)], .045, mat('#7a4a2a', .6))]; [setattr(o, 'parent', e) for o in O]; e.location = (.03+dx, 0, .01+dz+(.0 if g else .36)); e.rotation_euler = (0, rt, 0)
        if not g: e.location = (.35, 0, -.02)
    stage(ex, '#c9d2c4', loc=(-.5, -5.4, 1.5), target=(0, 0, 1.32), lens=54)
@pair3d('clearance', 'A printed jar with a slip-on lid', '0 mm gap: the lid stops at the rim', '0.3 mm gap: the lid slides down and closes', e=1.)
def _(g):
    def ex():
        bed(); a, b = PLA('#f0b52e'), PLA('#33475f'); lay = lambda pr, h: [(r+.010*(1 if r > .1 else 0)*math.cos(z/h*2*pi), z) for r, z in pr]; z = np.arange(0, 1.15, .006); body = [(1e-3, 0)]+[(.70+.011*math.cos(q/.045*2*pi)-(.07 if q > .95 else 0), q) for q in z]+[(.52, 1.15), (.52, .1), (1e-3, .1)]; lathe((0, 0, 0), body, a, 128); z = np.arange(0, .34, .006); lid = [(.655, 0)]+[(.755+.011*math.cos(q/.045*2*pi), q) for q in z]+[(1e-3, .34)]; o = lathe((0, 0, .90), lid, b, 128); ball((0, 0, 1.30), .10, b, 32) if g else None
        if not g: o.location = (.05, 0, 1.12); o.rotation_euler = (0, .16, 0); ball((.11, 0, 1.52), .10, b, 32)
        text('SUGAR', (0, -.725, .42), .22, b, ext=.01)
    stage(ex, '#b7c7d6', loc=(-.7, -4.9, 1.9), target=(0, 0, .74), lens=62)
@pair3d('infill', 'A printed egg, cut open', 'Solid: heavy, and it takes three times as long', 'Gyroid at 15%: light, and the shell is carried', e=1.)
def _(g):
    def ex():
        bed(); lo, hi = (-.95, -.95, 0), (.95, .95, 2.1); (x, y, z), d = space(lo, hi, 230); E_ = ell((x, y, z), (0, 0, .98), (.78-.0, .78, .98)); E_ = E_+.10*(z-.98)*np.clip(z-.98, 0, 1); E_ = np.maximum(E_, .04-z); w = 2*pi/.36; G = np.abs(np.sin(x*w)*np.cos(y*w)+np.sin(y*w)*np.cos(z*w)+np.sin(z*w)*np.cos(x*w))/w*.75-.014; sh = np.maximum(E_, -(E_+.055)); F = np.minimum(sh, np.maximum(E_, G)) if g else E_; F = np.maximum(F, -y-.02); F[:, :, 0] = .05; c = PLA('#57b894'); layers(F, lo, d, .030, c, r=.35)
    stage(ex, '#d9c5b4', loc=(-1.0, -4.9, 1.9), target=(0, 0, .98), lens=62)
