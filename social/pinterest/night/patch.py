"""patch.py NAME x0 y0 : feather work/night/NAME/patch/out.exr into fin/out.exr at fraction x0,y0 (top left)"""
import sys, numpy as np, OpenEXR, shutil, os
n = sys.argv[1]; W = 'work/night/%s/' % n; rd = lambda p: OpenEXR.File(p, separate_channels=True).channels()
os.path.exists(W+'fin/out.before.exr') or shutil.copy(W+'fin/out.exr', W+'fin/out.before.exr')
F = rd(W+'fin/out.before.exr'); P = rd(W+'patch/out.exr'); A = {k: F[k].pixels.copy() for k in 'RGB'}; H, Wd = A['R'].shape; h, w = P['R'].pixels.shape
x, y = round(float(sys.argv[2])*Wd), round(float(sys.argv[3])*H); g = lambda m: np.clip(np.minimum(np.arange(m), np.arange(m)[::-1])/14, 0, 1); a = g(h)[:, None]*g(w)
best = min(((np.abs(np.log1p(np.maximum(F['G'].pixels[y+j:y+j+h, x+i:x+i+w], 0))-np.log1p(np.maximum(P['G'].pixels, 0)))[:, :25].mean(), i, j) for i in range(-3, 4) for j in range(-3, 4))); print('align', best); x += best[1]; y += best[2]
for k in 'RGB': A[k][y:y+h, x:x+w] = A[k][y:y+h, x:x+w]*(1-a)+P[k].pixels*a
OpenEXR.File({'compression': OpenEXR.ZIP_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'RGB': np.stack([A[k] for k in 'RGB'], -1).astype(np.float16)}).write(W+'fin/out.exr')
