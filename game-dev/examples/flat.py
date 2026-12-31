"""Shared 2D drawing: gradients, plants, and a jointed character that every animation example uses."""
import math
import numpy as np
from kit import *

def lg(i, *stops, x=0, y=1):
    n = len(stops)-1; return f'<linearGradient id="{i}" x2="{x}" y2="{y}">' + ''.join(f'<stop offset="{k/n:.3f}" stop-color="{c}"/>' for k, c in enumerate(stops)) + '</linearGradient>'
def sky2(c='#6fa3cf', d='#f2e3c6', h=300): return f'<defs>{lg("sk2", c, d)}</defs><rect width="476" height="{h}" fill="url(#sk2)"/>'
def path(p, fill='none', st=None, w=1, extra=''): return f'<path d="M' + 'L'.join(f'{a:.1f} {b:.1f}' for a, b in p) + f'" fill="{fill}"' + (f' stroke="{st}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"' if st else '') + f' {extra}/>'
def txt(x, y, t, s=14, c='#e6e8ee', a='start', w=600): t = str(t).replace('&', '&amp;').replace('<', '&lt;'); return f'<text x="{x}" y="{y}" font-size="{s}" fill="{c}" text-anchor="{a}" font-weight="{w}">{t}</text>'
def rect(x, y, w, h, c, r=0, o=1, st=None, sw=1): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{max(w,0):.1f}" height="{max(h,0):.1f}" rx="{r}" fill="{c}" fill-opacity="{o}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>'
def circ(x, y, r, c, o=1, st=None, sw=1): return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(r,0):.1f}" fill="{c}" fill-opacity="{o}"' + (f' stroke="{st}" stroke-width="{sw}"' if st else '') + '/>'
def line(x, y, X, Y, c, w=2, dash=''): return f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{X:.1f}" y2="{Y:.1f}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"' + (f' stroke-dasharray="{dash}"' if dash else '') + '/>'
def arrow(x, y, X, Y, c, w=3):
    a = math.atan2(Y-y, X-x); s = 4+w*2; return line(x, y, X-s*.7*math.cos(a), Y-s*.7*math.sin(a), c, w) + f'<path d="M{X:.1f} {Y:.1f}L{X-s*math.cos(a-.45):.1f} {Y-s*math.sin(a-.45):.1f}L{X-s*math.cos(a+.45):.1f} {Y-s*math.sin(a+.45):.1f}Z" fill="{c}"/>'
def blade(x, y, h, b, w=2.4): return f'<path d="M{x-w:.1f} {y:.1f}Q{x-w*.3+b*.25:.1f} {y-h*.6:.1f} {x+b:.1f} {y-h+abs(b)*.25:.1f}Q{x+w*.8+b*.3:.1f} {y-h*.55:.1f} {x+w:.1f} {y:.1f}Z"/>'
def pine(x, y, h, c='#2f5a3c', d='#234631', b=0):
    o = rect(x-h*.03, y-h*.16, h*.06, h*.16, '#4d3524')
    for i in range(5): z = y-h*(.1+i*.17); w = h*(.27-i*.045); o += f'<path d="M{x-w+b*i*.1:.1f} {z:.1f}Q{x:.1f} {z+h*.045:.1f} {x+w+b*i*.1:.1f} {z:.1f}L{x+b*(i+1)*.12:.1f} {z-h*.26:.1f}Z" fill="{c}"/><path d="M{x+b*i*.1:.1f} {z+h*.02:.1f}L{x+w+b*i*.1:.1f} {z:.1f}L{x+b*(i+1)*.12:.1f} {z-h*.26:.1f}Z" fill="{d}"/>'
    return o
def tree(x, y, h, seed=0, c=('#4c7a3a', '#5f9147', '#7bab55'), b=0):
    r = np.random.default_rng(seed); o = f'<path d="M{x-h*.045} {y}Q{x-h*.01:.1f} {y-h*.3:.1f} {x-h*.03+b*.4:.1f} {y-h*.55:.1f}h{h*.06:.1f}Q{x+h*.02:.1f} {y-h*.3:.1f} {x+h*.05:.1f} {y}Z" fill="#5a4130"/>'
    for k in range(3):
        for _ in range(9): a, q = r.uniform(0, 6.28), r.uniform(0, 1)**.6; o += circ(x+b+math.cos(a)*q*h*.25-k*h*.02, y-h*.67+math.sin(a)*q*h*.19-k*h*.035, h*(.13-.022*k), c[k])
    return o

# ---------- the character ----------
# Angles in degrees. 0 points down for limbs, positive swings forward (to the right).
REST = dict(lean=0, head=0, ua1=8, fa1=16, ua2=-8, fa2=8, th1=4, sh1=-4, th2=-6, sh2=-12, y=0)
def joints(x, y, h=150, p=REST, face=1):
    """Hip is placed so the lower foot touches y. Returns a dict of joint positions."""
    p = {**REST, **p}; L = dict(th=.25*h, sh=.25*h, sp=.29*h, ua=.165*h, fa=.16*h, nk=.05*h); d = lambda a: np.array([math.sin(math.radians(a))*face, math.cos(math.radians(a))])
    k1, k2 = d(p['th1'])*L['th'], d(p['th2'])*L['th']; f1, f2 = k1+d(p['sh1'])*L['sh'], k2+d(p['sh2'])*L['sh']; hip = np.array([x, y-max(f1[1], f2[1])-h*.02-p['y']])
    ch = hip-d(-p['lean'])*L['sp']; ch = hip+np.array([math.sin(math.radians(p['lean']))*face, -math.cos(math.radians(p['lean']))])*L['sp']; hd = ch+np.array([math.sin(math.radians(p['lean']+p['head']))*face, -math.cos(math.radians(p['lean']+p['head']))])*(L['nk']+h*.075)
    e1, e2 = ch+d(p['ua1'])*L['ua'], ch+d(p['ua2'])*L['ua']; return dict(hip=hip, ch=ch, hd=hd, k1=hip+k1, k2=hip+k2, f1=hip+f1, f2=hip+f2, e1=e1, e2=e2, h1=e1+d(p['fa1'])*L['fa'], h2=e2+d(p['fa2'])*L['fa'])
def body(J, h=150, face=1, c=dict(), cape=None, eye=True):
    """Draws joints as a clothed traveler: far limbs darker, near limbs on top."""
    k = {**dict(skin='#e3ab84', coat='#c2452d', coat2='#8f2f20', leg='#35496b', leg2='#26354f', boot='#3a2618', hair='#3b2418', scarf='#f0b429'), **c}; w = h*.085
    L = lambda a, b, col, W: line(*J[a], *J[b], col, W); foot = lambda f, col: f'<path d="M{J[f][0]-w*.6*face:.1f} {J[f][1]-w*.7:.1f}h{w*1.1*face:.1f}q{w*1.2*face:.1f} {w*.2:.1f} {w*1.2*face:.1f} {w*.95:.1f}h{-w*2.3*face:.1f}z" fill="{col}"/>'
    o = L('ch', 'e2', k['coat2'], w)+L('e2', 'h2', k['coat2'], w*.85)+circ(*J['h2'], w*.5, k['skin'])
    o += L('hip', 'k2', k['leg2'], w*1.15)+L('k2', 'f2', k['leg2'], w)+foot('f2', k['boot'])
    if cape: o += path([J['ch']]+cape+[J['ch']+np.array([0, h*.03])], '#7a1f2b')
    o += L('hip', 'k1', k['leg'], w*1.25)+L('k1', 'f1', k['leg'], w*1.05)+foot('f1', k['boot'])
    d = J['ch']-J['hip']; u = d/np.linalg.norm(d); n = np.array([-u[1], u[0]]); a, b = J['hip']-u*h*.03, J['ch']+u*h*.02
    o += path([a+n*w*.85, b+n*w*1.0, b-n*w*1.0, a-n*w*.85], k['coat'], k['coat'], w*.45)+path([J['hip']+n*w*1.0, J['hip']-n*w*1.0], 'none', k.get('belt', '#e0a13a'), w*.3)
    H = J['hd']; r = h*.075; o += line(*J['ch'], *H, k['skin'], w*.7)+circ(*H, r, k['skin'])+f'<path d="M{H[0]+r*.75*face:.1f} {H[1]-r*.55:.1f}A{r*1.08:.1f} {r*1.08:.1f} 0 1 {0 if face>0 else 1} {H[0]-r*.55*face:.1f} {H[1]+r*.75:.1f}Q{H[0]-r*.25*face:.1f} {H[1]-r*.3:.1f} {H[0]+r*.75*face:.1f} {H[1]-r*.55:.1f}Z" fill="{k["hair"]}"/>'
    if eye: o += circ(H[0]+r*.48*face, H[1]+r*.02, r*.13, '#1b1410')
    o += path([J['ch']+n*w*.7, J['ch']-n*w*.7], 'none', k['scarf'], w*.62)
    return o+L('ch', 'e1', k['coat'], w*1.05)+L('e1', 'h1', k['coat'], w*.9)+circ(*J['h1'], w*.55, k['skin'])
def walk(u, s=1.):
    """Walk pose, u is 0..1 through one cycle. s scales the stride."""
    w = 2*math.pi*u; a = math.sin(w); b = math.cos(w); return dict(lean=4*s, th1=26*s*a, sh1=26*s*a-6-34*s*max(0, b)*1., th2=-26*s*a, sh2=-26*s*a-6-34*s*max(0, -b), ua1=-24*s*a, fa1=-24*s*a+18, ua2=24*s*a, fa2=24*s*a+18, y=0)
def run(u):
    w = 2*math.pi*u; a = math.sin(w); b = math.cos(w); return dict(lean=13, head=-6, th1=12+42*a, sh1=12+42*a-22-62*max(0, b), th2=12-42*a, sh2=12-42*a-22-62*max(0, -b), ua1=-46*a, fa1=-46*a+82, ua2=46*a, fa2=46*a+82, y=5*abs(b))
def lerp(p, q, t): p, q = {**REST, **p}, {**REST, **q}; return {k: p[k]+(q[k]-p[k])*t for k in p}
def ik2(a, t, l1, l2, bend=1):
    """Two-bone inverse kinematics: joint position between a and target t."""
    a, t = np.array(a, float), np.array(t, float); d = t-a; D = min(max(np.linalg.norm(d), 1e-3), (l1+l2)*.999); u = d/max(np.linalg.norm(d), 1e-3); c = (l1*l1+D*D-l2*l2)/(2*l1*D); s = math.sqrt(max(0, 1-c*c)); return a+u*l1*c+np.array([-u[1], u[0]])*l1*s*bend, a+u*D
