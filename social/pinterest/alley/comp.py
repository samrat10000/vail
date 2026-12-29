"""Black and white grade, light bloom, lens and grain; the red thread keeps its colour. comp.py IN.exr OUT.png [EV]"""
import sys, numpy as np, OpenEXR
from PIL import Image
from scipy.ndimage import gaussian_filter
c = OpenEXR.File(sys.argv[1], separate_channels=True).channels(); x = np.stack([next(v.pixels for k, v in c.items() if k.endswith('Combined.'+q)) for q in 'RGB'], -1).astype('f4')*float(sys.argv[3] if len(sys.argv) > 3 else 1); H, W = x.shape[:2]; k = H/3240
red = np.clip((x[..., 0]-2.0*np.maximum(x[..., 1], x[..., 2]))/(x[..., 0]+1e-4)*4-.4, 0, 1)*(x[..., 0] > .004); red = gaussian_filter(red, 1.1*k)[..., None]
Y = (x@np.array([.30, .59, .11], 'f4'))[..., None]; hot = np.minimum(Y, 9.); bloom = sum(w*gaussian_filter(hot, (s*k, s*k, 0)) for w, s in ((.10, 7), (.055, 30), (.035, 110), (.022, 330))); Y = Y*.90+bloom
c = Y*np.array([.975, 1., 1.035], 'f4')*(1-red)+x*np.array([1.7, .75, .75], 'f4')*red
c = np.clip(c*(2.51*c+.03)/(c*(2.43*c+.59)+.14), 0, 1)**(1/2.2); G = c@np.array([.30, .59, .11], 'f4'); c = c+((G-gaussian_filter(G, 26*k))*.18+(G-gaussian_filter(G, 1.5*k))*.30)[..., None]   # on brightness only, so red never throws a teal edge
yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; c *= (1-.34*np.clip(xx**2*.55+yy**2*.75-.22, 0, 1))[..., None]; g = np.random.default_rng(5).normal(size=(H, W)); g = gaussian_filter(g, max(.5, .9*k)); g /= g.std(); c = c+(g*.020)[..., None]*(1-.5*c)
Image.fromarray((np.clip(c, 0, 1)*255+.5).astype('u1')).save(sys.argv[2]); print(sys.argv[2], W, H, 'median', float(np.median(c)))
