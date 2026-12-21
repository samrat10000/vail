"""marker ink over a render: python3 ink.py BEAUTY.png PASS.exr OUT.png [width_px]"""
import sys, numpy as np, bpy
from PIL import Image, ImageFilter
b, p, out = sys.argv[1:4]; w = int(sys.argv[4]) if len(sys.argv) > 4 else 3
im = bpy.data.images.load(p); W, H = im.size; a = np.array(im.pixels[:], 'f4').reshape(H, W, 4)[::-1]
n, d, cov = a[..., :2]*2-1, a[..., 2], a[..., 3]
def sob(x):
    gx = np.zeros_like(x); gy = np.zeros_like(x); gx[:, 1:-1] = x[:, 2:]-x[:, :-2]; gy[1:-1] = x[2:]-x[:-2]; return np.hypot(gx, gy)
def gf(x, r):
    """separable gaussian blur in numpy"""
    k = np.exp(-np.arange(-int(3*r), int(3*r)+1)**2/(2*r*r)); k /= k.sum(); x = np.asarray(x, 'f4')
    x = np.apply_along_axis(lambda v: np.convolve(np.pad(v, len(k)//2, 'edge'), k, 'valid'), 0, x); return np.apply_along_axis(lambda v: np.convolve(np.pad(v, len(k)//2, 'edge'), k, 'valid'), 1, x)
cov = (gf(cov, 1.2) > .5).astype('f4'); n = np.stack([gf(n[..., 0], 2.5), gf(n[..., 1], 2.5)], -1); d = gf(np.where(a[..., 3] > .5, d, 2.), 2.5)
dd = np.where(cov > .5, d, 2.)
sil = sob(cov) > .3; inner = ((sob(n[..., 0])+sob(n[..., 1]) > .45) | (sob(dd)/np.maximum(dd, .05) > .05)) & (cov > .5)
def grow(e, r): return gf(e.astype('f4'), r) > .12
k_ = np.maximum(gf(grow(sil, w*.28).astype('f4'), .8), gf(grow(inner, w*.18).astype('f4'), .6)*.9)
B = Image.open(b).convert('RGB').resize((W, H)); k = k_[..., None]
o = np.asarray(B, 'f4')*(1-k*.94)+np.array([6, 6, 8])*k*.94; Image.fromarray(o.clip(0, 255).astype('uint8')).save(out)
