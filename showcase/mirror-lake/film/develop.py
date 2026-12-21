"""Film print for the stills: halation round bright things, a soft bloom, cold shadows, vignette, grain.
python3 develop.py RAW.png OUT.png [seed]   (RAW is the 16-bit AgX render)"""
import sys, numpy as np
from PIL import Image, ImageFilter


def box(a, r, ax):
    r = max(1, int(r)); c = np.cumsum(np.pad(a, [(r+1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode='edge'), axis=ax)
    n = a.shape[ax]; return (np.take(c, range(2*r+1, 2*r+1+n), axis=ax) - np.take(c, range(0, n), axis=ax))/(2*r+1)


def blur(a, r):
    """near-gaussian blur: three box passes each way"""
    b = r*.58
    for _ in range(3): a = box(box(a, b, 0), b, 1)
    return a


def develop(x, seed=0):
    H, W = x.shape[:2]; k = H/1920
    lum = x @ np.array([.2126, .7152, .0722], 'f4')
    hi = np.clip(x - .72, 0, None)
    x = x + blur(hi, 6*k)*np.array([.55, .30, .22], 'f4')*.9 + blur(hi, 28*k)*np.array([.35, .38, .50], 'f4')*.35   # halation (warm) and bloom (cool)
    Y = (x @ np.array([.2126, .7152, .0722], 'f4'))[..., None]
    x = x + (1-Y)**4*np.array([-.004, .0, .010], 'f4') + Y**2*np.array([.012, .006, -.008], 'f4')   # cold shadows, a touch warm in the highs
    x = Y + (x - Y)*.94
    yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; x = x*(1 - .30*np.clip(xx**2*.55 + yy**2*.65 - .2, 0, 1))[..., None]
    rng = np.random.default_rng(seed); g = rng.normal(size=(H, W, 1)).astype('f4')*.8 + rng.normal(size=(H, W, 3)).astype('f4')*.35
    x = x + g*(.018*(1-Y)*(.4+Y))
    return (np.clip(x, 0, 1)*255 + .5).astype('u1')


if __name__ == '__main__':
    a = np.asarray(Image.open(sys.argv[1]).convert('RGB'), dtype='f4')/255
    im = Image.open(sys.argv[1])
    if im.mode in ('I;16', 'I;16B', 'I'):
        a = np.asarray(im, dtype='f4')/65535
    Image.fromarray(develop(a, int(sys.argv[3]) if len(sys.argv) > 3 else 0)).save(sys.argv[2])
