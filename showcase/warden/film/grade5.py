"""grade5.py: the film finish (rule R44). Deep blacks, richer colour, soft glow on lamps, dark edges, a little grain"""
import numpy as np
from scipy.ndimage import gaussian_filter
def grade(img, t=0., k=1.):
    H, W = img.shape[:2]; x = np.clip(img, 0, 1).astype('f4'); s = H/432; l = x@np.array([.2126, .7152, .0722], 'f4')
    h = np.maximum(x-.62, 0); m = 2
    small = h[::m, ::m]; g = lambda r: np.repeat(np.repeat(gaussian_filter(small, (r*s/m, r*s/m, 0)), m, 0), m, 1)[:H, :W]
    x = 1-(1-x)*(1-g(5)*.35)*(1-g(26)*np.array([.62, .42, .40], 'f4'))   # glow, a little warmer far from the lamp
    p = .30; c = 1.32; y = np.where(x < p, p*(x/p)**c, 1-(1-p)*((1-x)/(1-p))**(c*.92)); x = x+(y-x)*k   # deep blacks, bright lights
    l = (x@np.array([.2126, .7152, .0722], 'f4'))[..., None]; sat = 1.30-.22*np.clip(l, 0, 1); x = l+(x-l)*sat
    d = np.clip(1-l*2.6, 0, 1); x = x*(1-d*np.array([.10, .02, -.06], 'f4')); b = np.clip((l-.45)*1.6, 0, 1); x = x*(1+b*np.array([.035, .005, -.03], 'f4'))
    v = np.mgrid[-1:1:H*1j, -1:1:W*1j]; r2 = v[0]**2*.8+v[1]**2*.75; x = x*(1-.36*np.clip(r2-.28, 0, 1.2))[..., None]
    n = np.random.default_rng(int(t*1000) % 99991).normal(size=(H, W)).astype('f4'); n = gaussian_filter(n, .55*max(1, s*.45)); n /= n.std()+1e-6
    return np.clip(x+(n*.007*(1-.6*np.clip(l[..., 0], 0, 1)))[..., None], 0, 1)
