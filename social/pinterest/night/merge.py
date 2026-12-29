"""merge.py NAME TAG:x0:y0 [TAG:x0:y0 ...] : feather crop renders work/night/NAME/TAG/out.exr into fin/out.exr at fractions x0,y0 (top left).
Crops may touch the picture border. Lines up to 3 px, starts from the current fin/out.exr, keeps the first original as fin/out.before.exr"""
import sys, numpy as np, OpenEXR, shutil, os
n = sys.argv[1]; W = 'work/night/%s/' % n; rd = lambda p: {k: v.pixels.copy() for k, v in OpenEXR.File(p, separate_channels=True).channels().items()}
os.path.exists(W+'fin/out.before.exr') or shutil.copy(W+'fin/out.exr', W+'fin/out.before.exr'); F = rd(W+'fin/out.exr'); H, Wd = F['R'].shape
for t in sys.argv[2:]:
    tag, x0, y0 = t.split(':'); P = rd(W+tag+'/out.exr'); h, w = P['R'].shape; x, y = round(float(x0)*Wd), round(float(y0)*H); lg = lambda a: np.log1p(np.maximum(a, 0)); m = 24
    ov = lambda i, j: (max(0, y+j), min(H, y+j+h), max(0, x+i), min(Wd, x+i+w))
    def err(i, j):
        a, b, c, d = ov(i, j); A, B = lg(F['G'][a:b, c:d]), lg(P['G'][a-y-j:b-y-j, c-x-i:d-x-i]); E = np.abs(A-B); L = []
        if c > 0: L.append(E[:, :m].mean())
        if d < Wd: L.append(E[:, -m:].mean())
        if a > 0: L.append(E[:m].mean())
        if b < H: L.append(E[-m:].mean())
        return np.mean(L)
    e, i, j = min((err(i, j), i, j) for i in range(-3, 4) for j in range(-3, 4)); a, b, c, d = ov(i, j); print(tag, 'edge difference %.4f shift %d %d' % (e, i, j)); rp = lambda k, lo, hi: np.minimum(np.clip(np.arange(k)/16, 0, 1) if lo else np.ones(k), np.clip(np.arange(k)[::-1]/16, 0, 1) if hi else np.ones(k)); al = rp(b-a, a > 0, b < H)[:, None]*rp(d-c, c > 0, d < Wd)
    for k in 'RGB': F[k][a:b, c:d] = F[k][a:b, c:d]*(1-al)+P[k][a-y-j:b-y-j, c-x-i:d-x-i]*al
OpenEXR.File({'compression': OpenEXR.ZIP_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'RGB': np.stack([F[k] for k in 'RGB'], -1).astype(np.float16)}).write(W+'fin/out.exr')
