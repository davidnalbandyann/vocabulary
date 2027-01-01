"""Frame, registry, 2D drawing, and image effects for the game-dev and 3d examples.

@still / @anim register one term. The function returns a panel image: float RGB, 0..1, already in display space.
It is called once with good=False and once with good=True, so the scene is shared and only the term changes.
"""
import io, os, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '../..'))
CACHE = os.path.join(ROOT, '.cache/game'); os.makedirs(CACHE, exist_ok=True)
FONTS = os.path.join(CACHE, 'fonts')
W, H = 714, 540  # default panel in pixels (476 x 360 CSS px at 1.5x)
REG = {}

def _fonts():
    if os.path.isdir(FONTS): return
    from fontTools.ttLib import TTFont
    from fontTools.varLib import instancer
    os.makedirs(FONTS + '.tmp', exist_ok=True)
    for fam, pkg, ws in [('Inter', 'inter/files/inter-latin-wght-normal.woff2', (400, 500, 600, 700)),
                         ('Newsreader', 'newsreader/files/newsreader-latin-wght-normal.woff2', (500,)),
                         ('Bricolage', 'bricolage-grotesque/files/bricolage-grotesque-latin-wght-normal.woff2', (500, 700, 800)),
                         ('JetBrains Mono', 'jetbrains-mono/files/jetbrains-mono-latin-wght-normal.woff2', (500,))]:
        for w in ws:
            f = TTFont(f'{ROOT}/node_modules/@fontsource-variable/{pkg}'); f = instancer.instantiateVariableFont(f, {'wght': w}); f.flavor = None
            for r in f['name'].names:
                if r.nameID in (1, 16): r.string = fam
                if r.nameID in (2, 17): r.string = 'Regular'
            f['OS/2'].usWeightClass = w; f.save(f'{FONTS}.tmp/{fam}-{w}.ttf')
    os.rename(FONTS + '.tmp', FONTS)
_fonts()

# ---------- registry ----------
def _reg(kind, slug, scene, bad, good, h, **k):
    def d(f):
        src = sys.modules[f.__module__].__file__; area = os.path.basename(src)[:-3].replace('_', '-')
        REG[f'{area}/{slug}'] = dict(kind=kind, folder=os.path.basename(os.path.dirname(os.path.dirname(src))), area=area, slug=slug, scene=scene, bad=bad, good=good, h=h, f=f, **k); return f
    return d
def still(slug, scene, bad, good, h=H): return _reg('still', slug, scene, bad, good, h)
def anim(slug, scene, bad, good, h=450, dur=2.4, fps=25, colors=200): return _reg('anim', slug, scene, bad, good, h, dur=dur, fps=fps, colors=colors)

# ---------- 2D ----------
def svg(body, w=W, h=H, bg=None, vw=476):
    """Draws SVG in a 476-wide coordinate space. Returns RGBA float."""
    import resvg_py
    vh = h * vw / w
    s = f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {vw} {vh}" font-family="Inter" font-size="15">' + (f'<rect width="{vw}" height="{vh}" fill="{bg}"/>' if bg else '') + body + '</svg>'
    png = bytes(resvg_py.svg_to_bytes(svg_string=s, font_dirs=[FONTS], skip_system_fonts=True))
    return np.asarray(Image.open(io.BytesIO(png)).convert('RGBA'), np.float32) / 255
def over(img, layer):
    a = layer[..., 3:]; return img[..., :3] * (1 - a) + layer[..., :3] * a
def draw(img, body): return over(img, svg(body, img.shape[1], img.shape[0]))
def tag(x, y, t, fill='#111', fg='#fff', s=14, anchor='start'):
    """A readable label chip in CSS px."""
    w = len(t) * s * .56 + 16; x0 = {'start': x, 'middle': x - w / 2, 'end': x - w}[anchor]
    return f'<rect x="{x0}" y="{y}" width="{w}" height="{s+11}" rx="5" fill="{fill}" fill-opacity=".9"/><text x="{x0+w/2}" y="{y+s+3.4}" font-size="{s}" font-weight="600" fill="{fg}" text-anchor="middle">{t}</text>'
def inset(img, box, at, zoom, color='#ffd23f'):
    """Magnifies box=(x,y,w,h) in CSS px with hard pixels and pastes it at=(x,y)."""
    k = img.shape[1] / 476; x, y, w, h = [int(v * k) for v in box]; out = img.copy()
    c = np.asarray(Image.fromarray(to8(img[y:y+h, x:x+w])).resize((int(w*zoom), int(h*zoom)), 0), np.float32) / 255
    X, Y = int(at[0]*k), int(at[1]*k); c = c[:img.shape[0]-Y, :img.shape[1]-X]; out[Y:Y+c.shape[0], X:X+c.shape[1]] = c
    r = lambda a, b, c, d, s: f'<rect x="{a}" y="{b}" width="{c}" height="{d}" fill="none" stroke="{color}" stroke-width="{s}"/>'
    return draw(out, r(*box, 1.5) + r(*at, c.shape[1]/k, c.shape[0]/k, 2.5))
def code(text, h=H, title=None):
    """A code panel. Lines starting with '!' are highlighted red, '+' green, '#' are comments."""
    ls = text.strip('\n').split('\n'); y = 34; o = ''
    fs = min(14.5, 436 / (max(len(l.lstrip('!+')) for l in ls) * .602)); lh = min(fs * 1.62, (h/2 - 40) / len(ls))
    for l in ls:
        c = '#e6e8ee'; b = l
        if l[:1] in '!+' and l: b = ' ' * 0 + l[1:]; o += f'<rect x="0" y="{y-lh*.72}" width="476" height="{lh}" fill="{"#7a2230" if l[0]=="!" else "#1c5a3c"}"/>'
        if b.lstrip().startswith(('#', '//', '--')): c = '#8fa0b8'
        b = b.replace('&', '&amp;').replace('<', '&lt;')
        o += f'<text xml:space="preserve" x="20" y="{y}" font-family="JetBrains Mono" font-size="{fs}" fill="{c}">{b}</text>'; y += lh
    return svg(o, W, h, '#161a22')[..., :3]

# ---------- image effects (linear light in, unless noted) ----------
LUM = np.array([.2126, .7152, .0722], np.float32)
lum = lambda x: (x[..., :3] @ LUM)[..., None]
def srgb(x): x = np.clip(x, 0, 1); return np.where(x <= .0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4, where=x > 0, out=np.zeros_like(x)) - .055)
def lin(x): x = np.clip(x, 0, 1); return np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)
def aces(x, e=1.):  # Stephen Hill's fit of the ACES output transform
    x = np.maximum(x[..., :3], 0) * e
    a = np.array([[.59719, .35458, .04823], [.07600, .90834, .01566], [.02840, .13383, .83777]], np.float32); b = np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]], np.float32)
    v = x @ a.T; v = (v * (v + .0245786) - .000090537) / (v * (.983729 * v + .4329510) + .238081); return srgb(v @ b.T)
def agx(x, e=1., punch=1.0):  # Benjamin Wrensch's minimal AgX
    x = np.maximum(x[..., :3], 0) * e
    m = np.array([[.842479062253094, .0423282422610123, .0423756549057051], [.0784335999999992, .878468636469772, .0784336], [.0792237451477643, .0791661274605434, .879142973793104]], np.float32)
    v = np.clip((np.log2(np.maximum(x @ m, 1e-10)) + 12.47393) / 16.5, 0, 1)
    v = 15.5*v**6 - 40.14*v**5 + 31.96*v**4 - 6.868*v**3 + .4298*v**2 + .1191*v - .00232
    i = np.array([[1.19687900512017, -.0528968517574562, -.0529716355144438], [-.0980208811401368, 1.15190312990417, -.0980434501171241], [-.0990297440797205, -.0989611768448433, 1.15107367264116]], np.float32)
    v = np.maximum(v, 0) ** 1.08; g = lum(v); v = g + (v - g) * (punch + .1); return np.clip(v @ i, 0, 1)
tm = agx
def blur(x, s): return np.stack([ndi.gaussian_filter(x[..., c], s, mode='nearest') for c in range(x.shape[-1])], -1)
def bloom(x, amt=.12, th=1., sizes=(4, 12, 34, 80)):
    b = np.minimum(np.maximum(x[..., :3] - th, 0), 60); small = b[::2, ::2]; acc = 0
    for s in sizes: acc = acc + blur(small, s / 2)
    acc = np.repeat(np.repeat(acc, 2, 0), 2, 1)[:x.shape[0], :x.shape[1]]; return x[..., :3] + acc * amt
def smooth(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def mix(a, b, t): return a * (1 - t) + b * t
def grid(h=H, w=W): y, x = np.mgrid[0:h, 0:w].astype(np.float32); return x, y
def sample(img, x, y, order=1, mode='nearest'): return np.stack([ndi.map_coordinates(img[..., c], [y, x], order=order, mode=mode) for c in range(img.shape[-1])], -1)
def fit(img, w=W, h=H, f=Image.LANCZOS): return np.stack([np.asarray(Image.fromarray(img[..., c].astype(np.float32)).resize((w, h), f)) for c in range(img.shape[-1])], -1)
def nearest(img, w, h): return img[(np.arange(h) * img.shape[0] // h)][:, (np.arange(w) * img.shape[1] // w)]
def noise(h, w, cell, seed=0, octaves=1, tile=False):
    """Smooth value noise, 0..1."""
    r = np.random.default_rng(seed); o = np.zeros((h, w), np.float32); a = 1; t = 0
    for _ in range(octaves):
        gh, gw = int(np.ceil(h / cell)), int(np.ceil(w / cell)); g = r.random((gh, gw)) if tile else r.random((gh + 3, gw + 3)); y, x = np.mgrid[0:h, 0:w] / cell
        o += a * np.clip(ndi.map_coordinates(g, [y, x], order=3, mode='grid-wrap' if tile else 'nearest'), 0, 1); t += a; a *= .5; cell = max(cell / 2, 1)
    return o / t
def to8(x): return (np.clip(x[..., :3], 0, 1) * 255 + .5).astype(np.uint8)

def atrous(img, nor, pos, levels=4, keep=3.):
    """Edge-aware denoiser (a-trous wavelet) guided by surface normal and position. keep limits blurring across light edges."""
    k1 = [1/16, 1/4, 3/8, 1/4, 1/16]; x = img.astype(np.float32); d0 = np.linalg.norm(np.gradient(pos, axis=1), axis=-1).clip(1e-4, .5)
    for l in range(levels):
        s = 2**l; L = lum(x)[..., 0]; m = blur(L[..., None], 1.5)[..., 0]; sd = np.sqrt(np.maximum(blur(((L-m)**2)[..., None], 2.5)[..., 0], 1e-10)); acc = 0; wt = 0
        for i in range(-2, 3):
            for j in range(-2, 3):
                sh = lambda a: np.roll(a, (i*s, j*s), (0, 1)); q = sh(pos); w = k1[i+2]*k1[j+2]*np.clip((sh(nor)*nor).sum(-1), 0, 1)**48*np.exp(-np.abs(((q-pos)*nor).sum(-1))/(d0*s*2+.004))*np.exp(-np.abs(sh(m)-m)/(keep*sd+1e-5)); acc = acc+sh(x)*w[..., None]; wt = wt+w
        x = np.where(wt[..., None] > 1e-3, acc/np.maximum(wt, 1e-3)[..., None], x).astype(np.float32)
    return x
# ---------- output ----------
def sheet(e, bad, good, scale=1.5):
    h = round(e['h'] / 1.5); k = scale
    lab = lambda x, c, t, s: f'<rect x="{x}" y="14" width="{66 if t=="✕ Bad" else 76}" height="26" rx="6" fill="{c}"/><text x="{x+(34 if t=="✕ Bad" else 35)}" y="32" font-size="14" font-weight="600" fill="#fff">{t[2:]}</text>' + (f'<path d="M{x+13} 23l8 8m0-8l-8 8" stroke="#fff" stroke-width="2.2"/>' if 'B' in t else f'<path d="M{x+13} 27l4 4 7-8" fill="none" stroke="#fff" stroke-width="2.2"/>') + f'<text x="{x+(76 if "B" in t else 86)}" y="32.2" font-size="15" font-weight="500" fill="#3c404a">{s}</text>'
    esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
    base = svg(lab(16, '#c0282d', '✕ Bad', esc(e['bad'])) + lab(508, '#12753f', '✓ Good', esc(e['good'])), int(1000*k), int((h + 66)*k), '#e9eaee', 1000)[..., :3]
    mask = svg(f'<rect width="476" height="{h}" rx="10" fill="#fff"/>', int(476*k), int(h*k))[..., 3:]
    for img, x in ((bad, 16), (good, 508)):
        img = np.clip(img[..., :3], 0, 1)
        if img.shape[:2] != mask.shape[:2]: img = np.asarray(Image.fromarray(to8(img)).resize((mask.shape[1], mask.shape[0]), Image.LANCZOS), np.float32) / 255
        Y, X = int(50*k), int(x*k); r = base[Y:Y+img.shape[0], X:X+img.shape[1]]; r[:] = r * (1 - mask) + img * mask
    return base
def save(key):
    e = REG[key]
    for l, n in ((e['bad'], 50), (e['good'], 49)):
        if len(l) > n: print(f'LONG CAPTION {key}: {l} ({len(l)})')
    out = f"{ROOT}/{e['folder']}/images/{key}"; os.makedirs(os.path.dirname(out), exist_ok=True)
    if e['kind'] == 'still':
        im = Image.fromarray(to8(sheet(e, e['f'](False), e['f'](True)))); p = out + '.png'
        im.quantize(palette=im.quantize(256, method=Image.Quantize.MEDIANCUT, kmeans=2), dither=Image.Dither.FLOYDSTEINBERG).save(p, optimize=True)
    else:
        p = out + '.gif'; n = round(e['dur'] * e['fps']); w, h = 1000, round(e['h'] / 1.5) + 66; h -= h % 2
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-r', str(e['fps']), '-i', '-', '-vf', f'split[a][b];[a]palettegen=max_colors={e["colors"]}:stats_mode=full[p];[b][p]paletteuse=dither=none:diff_mode=rectangle', '-loop', '0', p], stdin=subprocess.PIPE)
        for i in range(n):
            t = i / e['fps']; ff.stdin.write(to8(sheet(e, e['f'](False, t), e['f'](True, t), 1))[:h].tobytes())
        ff.stdin.close(); ff.wait()
    s = os.path.getsize(p); print(f"{key} {s//1024} KB" + ('  TOO LARGE' if s >= 2_000_000 else '')); return p
