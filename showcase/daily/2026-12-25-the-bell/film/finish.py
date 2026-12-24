"""THE BELL, finish.  python finish.py EXRDIR OUTDIR TAG...
Dusk air by depth (warm toward the sun, cool away from it), a soft sun bloom, then SKYBREAK's film print: halation, shoulder, split tone, vignette, grain."""
import sys, json, numpy as np, OpenEXR
from pathlib import Path
from PIL import Image
from scipy.ndimage import gaussian_filter
EX, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)

def load(tag):
    c = OpenEXR.File(str(EX/f'{tag}.exr'), separate_channels=True).channels()
    g = lambda s: next(v.pixels for k, v in c.items() if k.endswith(s)).astype('f4')
    return np.stack([g('Combined.'+q) for q in 'RGB'], -1), g('Depth.Z'), g('IndexOB.X')

def blur(a, s):
    k = max(1, int(s/4)); H, W = a.shape[:2]
    if k == 1: return gaussian_filter(a, (s, s, 0))
    h, w = H//k, W//k; b = np.asarray([np.asarray(Image.fromarray(a[..., i]).resize((w, h), Image.BOX)) for i in range(3)])
    b = gaussian_filter(b, (0, s/k, s/k)); return np.stack([np.asarray(Image.fromarray(x).resize((W, H), Image.BICUBIC)) for x in b], -1)

def develop(x, n, ev):
    """Daylight print from SKYBREAK's finish.py: halation, soft shoulder, gentle split tone, grain."""
    H, W = x.shape[:2]; k = H/1920; x = x*ev; hi = np.maximum(0, x-1.1).clip(0, 6)
    x = x+blur(hi, 5*k)*.14+blur(hi, 40*k)*.07+blur(x, 160*k)*.03
    x = np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14), 0, 1); Y = (x@np.array([.2126, .7152, .0722], 'f4'))[..., None]
    x = Y+(x-Y)*1.02; x = x*(1+(np.array([1.03, 1., .95], 'f4')-1)*Y)+(1-Y)**3*np.array([.000, .0025, .006], 'f4')
    yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; x = x*(1-.26*np.clip(xx**2*.5+yy**2*.8-.25, 0, 1))[..., None]; x = np.power(np.clip(x, 0, 1), 1/2.2).astype('f4')
    g = gaussian_filter(np.random.default_rng(n).normal(size=(H, W, 3)), (.75*max(k, .6),)*2+(0,)); g /= g.std(); g = g*.4+g.mean(-1, keepdims=True)*.9
    return (np.clip(x+g*.011, 0, 1)*255+.5).astype('u1')

EV = {1: .95, 2: .92, 3: .90, 4: .90}
for tag in sys.argv[3:]:
    img, dep, idx = load(tag); img = np.nan_to_num(img).clip(0, 300); H, W = dep.shape; J = json.loads((EX/f'{tag}.json').read_text())
    M = np.array(J['cam']); R = M[:3, :3]; ty = np.tan(np.radians(J['fov'])/2); tx = ty*W/H
    yy, xx = np.mgrid[0:H, 0:W].astype('f4'); u, v = (xx+.5)/W*2-1, 1-(yy+.5)/H*2
    ray = np.stack([u*tx, v*ty, -np.ones_like(u)], -1)@R.T; ray /= np.linalg.norm(ray, axis=-1, keepdims=True)
    sd = np.array(J['sun']); cs = np.clip(ray@sd, -1, 1)
    sky = dep > 1e4; d = np.where(sky, 400., dep)
    hz = (1-np.exp(-np.maximum(0, d-8)*.0065))[..., None]*.85                         # air between us and it
    air = np.array([.62, .46, .32], 'f4')*(.10+.55*np.clip(cs, 0, 1)[..., None]**6)+np.array([.10, .12, .15], 'f4')*.35
    img = np.where(sky[..., None], img, img*(1-hz)+air*hz*1.3)
    sp = np.clip(cs, 0, 1)**40                                                         # glare round the sun, only where the sun is in the frame or near it
    img = img+(sp*1.2*sky)[..., None]*np.array([1, .72, .45], 'f4')
    n = int(tag[:2]); f = int(tag.split('_')[1]) if '_' in tag else 0
    Image.fromarray(develop(img, n*1000+f, EV.get(n, .92))).save(OUT/f'{tag}.png'); print('done', tag, flush=True)
