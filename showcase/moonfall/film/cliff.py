"""Sculpt the cliff blade as a fractured distance field. Writes tex/cliff.npz (verts, faces)."""
import numpy as np, sys
from pathlib import Path
from scipy.spatial import cKDTree
from skimage.measure import marching_cubes
rng = np.random.default_rng(5)
T = Path(__file__).parent/'tex'
# index space -> world, dense around the boots
def warp(n, lo, hi, k):
    u = np.linspace(np.arcsinh(lo/k), np.arcsinh(hi/k), n); return k*np.sinh(u)
X, Y, Z = warp(330, -16, 66, 5.), warp(230, -34, 34, 5.), warp(270, -52, 3, 6.)
x, y, z = np.meshgrid(X.astype('f4'), Y.astype('f4'), Z.astype('f4'), indexing='ij')
dep = np.maximum(0, -z)
d = np.maximum(0, x-1.6)
top = -.36*d-.10*np.abs(y)*np.minimum(1, np.abs(y)/2)-.02*d*np.sin(d*.5)
f = np.maximum(z-top, -(x+2.3-1.05*dep**.80*(dep>0)))*.9
half = 1.9+.14*np.maximum(0, x)+.30*dep**.95
f = np.maximum(f, (np.abs(y)-half)*.75)
band = np.abs(f) < 4.5
P = np.stack([x[band], y[band], z[band]], -1); g = f[band]
near = np.linalg.norm(P*[1, 1, 1.4], axis=1)
flat = np.clip((near-1.2)/3.5, .10, 1)                # keep the landing patch standable
for size, amp, n in ((9., 2.3, 5000), (3.4, .95, 30000), (1.3, .34, 160000), (.5, .12, 260000)):
    lo, hi = [-18, -36, -54], [68, 36, 5]
    c = rng.uniform(lo, hi, (n, 3)) if size > 1 else rng.normal(0, 1, (n, 3))*[9, 7, 7]+[2, 0, -4]
    # slate: cells are squashed across the bedding plane
    A = np.array([[.94, 0, .34], [0, 1, 0], [-.34*2.1, 0, .94*2.1]])
    _, i = cKDTree(c@A.T).query(P@A.T, workers=12)
    nrm = rng.normal(0, 1, (n, 3)); nrm /= np.linalg.norm(nrm, axis=1)[:, None]
    off = rng.uniform(-1, 1, n)
    g = g+amp*flat*(np.einsum('ij,ij->i', P-c[i], nrm[i])/size*1.1+off[i]*.55)
f[band] = g
v, t, _, _ = marching_cubes(f, 0)
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
e = np.concatenate([t[:, :2], t[:, 1:]]); _, lab = connected_components(coo_matrix((np.ones(len(e)), e.T), (len(v),)*2))
keep = lab == np.bincount(lab).argmax(); t = t[keep[t[:, 0]]]; v = v[keep]; t = (np.cumsum(keep)-1)[t]
def back(a, i): k = np.floor(i).astype(int).clip(0, len(a)-2); return a[k]+(a[k+1]-a[k])*(i-k)
V = np.stack([back(X, v[:, 0]), back(Y, v[:, 1]), back(Z, v[:, 2])], -1)
h = V[(np.abs(V[:, 0]) < 1.1) & (np.abs(V[:, 1]) < .6) & (V[:, 2] > -2), 2]
V[:, 2] -= np.percentile(h, 92); print(len(V), len(t), 'landing', np.percentile(h, [5, 50, 95]).round(2))
m = (np.abs(V[:, 0]) < 1.9) & (np.abs(V[:, 1]) < 1.3) & (V[:, 2] > -.02); V[m, 2] = -.02+.15*(V[m, 2]+.02)
np.savez(T/'cliff.npz', v=V.astype('f4'), f=t[:, ::-1].astype('i4'))
