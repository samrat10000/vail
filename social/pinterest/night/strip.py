"""strip.py NAME TAG:y0 [TAG:y0 ...] : blend full-width strips into fin/out.exr (first run keeps fin/out.before.exr)"""
import sys, os, shutil, numpy as np, OpenEXR
n = sys.argv[1]; W = 'work/night/%s/' % n; rd = lambda p: OpenEXR.File(p, separate_channels=True).channels()
os.path.exists(W+'fin/out.before.exr') or shutil.copy(W+'fin/out.exr', W+'fin/out.before.exr')
F = rd(W+'fin/out.before.exr'); A = np.stack([F[k].pixels for k in 'RGB'], -1).astype('f4'); H = len(A); L = lambda a: np.log1p(np.maximum(a[:, ::3, 1], 0))
for t in sys.argv[2:]:
    t, y = t.split(':'); c = rd(W+t+'/out.exr'); P = np.stack([c[k].pixels for k in 'RGB'], -1).astype('f4'); h = len(P); y = round(float(y)*H)
    best = min((np.median(np.abs(L(A[y+j:y+j+h])-L(P))), j) for j in range(-4, 5) if 0 <= y+j <= H-h); y += best[1]; print(t, 'align', best); r = np.arange(h); a = np.ones(h)
    if y > 0: a = np.minimum(a, np.clip(r/40, 0, 1))
    if y+h < H: a = np.minimum(a, np.clip((h-1-r)/40, 0, 1))
    A[y:y+h] = A[y:y+h]*(1-a)[:, None, None]+P*a[:, None, None]
OpenEXR.File({'compression': OpenEXR.ZIP_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'RGB': A.astype(np.float16)}).write(W+'fin/out.exr')
