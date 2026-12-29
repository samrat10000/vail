"""cold air: distance turns to pale blue, the sky is painted behind, then the shared grade"""
import sys, subprocess, numpy as np, OpenEXR; from pathlib import Path; from scipy.ndimage import gaussian_filter as gf, zoom
a = sys.argv; ch = OpenEXR.File(a[1], separate_channels=True).channels(); g = lambda e: next(v.pixels for k, v in ch.items() if k.endswith(e)).astype('f4'); x = np.stack([g('Combined.'+q) for q in 'RGB'], -1); z = g('Depth.Z'); H, W = z.shape; r = np.random.default_rng(4)
yy, xx = np.mgrid[:H, :W].astype('f4'); u, v = xx/W, yy/H; sky = z > 900
c0, c1 = np.array([.36, .51, .65], 'f4'), np.array([.022, .060, .125], 'f4'); t = np.clip(v/.72, 0, 1)[..., None]**1.15; S = c1*(1-t)+c0*t
n = sum(zoom(r.random((5*2**i+2, 4*2**i+2)), (H/(5*2**i+2), W/(4*2**i+2)), order=1 if i > 4 else 3)[:H, :W].astype('f4')*.55**i for i in range(5)); n = np.pad(n, ((0, H-n.shape[0]), (0, W-n.shape[1])), 'edge'); n = (n-n.min())/(n.max()-n.min()); S = S*(.80+.45*n[..., None]); S += np.exp(-(((u-.5)/.34)**2+((v-.36)/.24)**2))[..., None]*np.array([.34, .43, .47], 'f4')
f = np.clip(z-21.2, 0, 60); low = np.exp(-np.clip((.80-v)/.25, 0, 9)**2)*.6; k = (1-np.exp(-f*.10))*(1+low); k = np.clip(k, 0, .93); fog = S*.92; x = np.where(sky[..., None], S, x*(1-k[..., None])+fog*k[..., None])
OpenEXR.File({'type': OpenEXR.scanlineimage}, {'RGB': x.astype('f4')}).write(a[1].replace('out.exr', 'graded.exr')); subprocess.run([sys.executable, str(Path(__file__).with_name('grade.py')), a[1].replace('out.exr', 'graded.exr'), a[2]]+(a[3:] or ['1']), check=True)
