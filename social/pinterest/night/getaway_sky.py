"""Builds work/night/getaway/sky.exr: a lit cratered moon, real star field, milky band and thin moonlit cloud. Plane: x -48..48, z 0..96 at y = 110."""
import numpy as np, OpenEXR, sys
from scipy.ndimage import gaussian_filter as gf, zoom, map_coordinates
R = np.random.default_rng(11); N = 3900; PX = N/96; f4 = 'f4'
def fbm(n, base, octv=7, rough=.55, seed=0, sx=1., sy=1.):
    r = np.random.default_rng(seed); o = np.zeros((n, n), f4); a = 1.
    for i in range(octv):
        m = r.normal(size=(int(base*sy*2**i)+4, int(base*sx*2**i)+4)).astype(f4); yy = np.linspace(1, m.shape[0]-3, n, dtype=f4); xx = np.linspace(1, m.shape[1]-3, n, dtype=f4)
        if m.shape[0] > n: break
        t = zoom(m, (n/m.shape[0], n/m.shape[1]), order=3 if i < 6 else 1)[:n, :n]; o[:t.shape[0], :t.shape[1]] += a*t; a *= rough
    return (o-o.mean())/o.std()
sst = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
# ---- moon, drawn at double size and brought down for clean edges
mr = 13.6*PX; S = int(mr*2*2*1.02); yy, xx = np.mgrid[1:-1:S*1j, -1:1:S*1j].astype(f4)*1.02; rr = np.hypot(xx, yy); zz = np.sqrt(np.clip(1-rr*rr, 0, 1)); h = np.zeros((S, S), f4); alb = np.zeros((S, S), f4); pxr = S/2/1.02
rad = np.r_[R.uniform(.05, .12, 14), .012*(R.random(5200)**(-1/1.9))]; rad = np.clip(np.r_[rad[:14], rad[14:]*.55], .0055, .085)
for r in np.sort(rad)[::-1]:
    v = R.normal(size=3); v /= np.linalg.norm(v); v[2] = abs(v[2]); cx, cy = v[0], v[1]; w = int(r*2.4*pxr)+2; ix, iy = int((cx/1.02+1)/2*S), int((1-cy/1.02)/2*S); a, b, c, d = max(0, iy-w), min(S, iy+w), max(0, ix-w), min(S, ix+w)
    if a >= b or c >= d: continue
    X, Y, Z = xx[a:b, c:d], yy[a:b, c:d], zz[a:b, c:d]; q = np.sqrt((X-v[0])**2+(Y-v[1])**2+(Z-v[2])**2)/r; fr = R.uniform(.35, 1.); bowl = np.where(q < 1, (q*q-1)*.9+.0, 0)+.42*np.exp(-((q-1)/.20)**2)+.10*np.exp(-np.maximum(q-1, 0)*2.2)*(q > 1)
    if r > .045: bowl = np.maximum(bowl, -.55)+.35*np.exp(-(q/.16)**2)
    h[a:b, c:d] = h[a:b, c:d]*np.where(q < .95, .35, 1)+bowl*r*.16*fr
    if r < .03 and R.random() < .10: alb[a:b, c:d] += .16*np.exp(-(q/1.3)**2)
n1, n2, n3 = fbm(S, 3, 9, .55, 1), fbm(S, 9, 8, .6, 2), fbm(S, 40, 6, .7, 3); mare = np.zeros((S, S), f4)
for x, y, a, b in ((-.38, .42, .30, .24), (-.52, .02, .34, .40), (.18, .46, .20, .17), (.36, .22, .21, .17), (.58, .30, .10, .13), (.52, -.02, .15, .17), (-.18, -.30, .20, .13), (.10, .16, .12, .08)): mare = np.maximum(mare, sst(1.18-np.hypot((xx-x)/a, (yy-y)/b)+.20*n1+.09*n2, 0, .34))
h = h*(1-.72*mare)+(.0016*n2+.0011*n3)*(1-.6*mare); alb += .60-.30*mare+.040*n1*(1-mare)+.030*n2+.018*n3
for x, y, k_, ln in ((-.12, -.70, 26, .95), (-.33, .15, 16, .34), (-.60, .12, 12, .22)):          # bright young craters with rays
    d = np.hypot(xx-x, yy-y); an = np.arctan2(yy-y, xx-x); ray = np.zeros_like(d)
    for j in range(k_): ray += np.exp(-(((an-R.uniform(-np.pi, np.pi)+np.pi) % (2*np.pi)-np.pi)/R.uniform(.012, .045))**2)*np.exp(-d/(ln*R.uniform(.25, .6)))
    alb += np.clip(ray, 0, 1.2)*.13*(.7+.3*n2)*(d > .02)+.24*np.exp(-(d/.045)**2)
gy, gx = np.gradient(h*pxr); nx, ny, nz = xx-gx*1.5*zz.clip(.2), yy+gy*1.5*zz.clip(.2), zz.copy(); l = np.sqrt(nx*nx+ny*ny+nz*nz)+1e-6; L = np.array([-.60, .30, .76]); L /= np.linalg.norm(L); mu0 = np.clip((nx*L[0]+ny*L[1]+nz*L[2])/l, 0, 1); g0 = np.clip(xx*L[0]+yy*L[1]+zz*L[2], 0, 1); lit = (mu0/(mu0+zz.clip(.08))*1.25+.45*mu0)*sst(g0, .0, .10)
val = np.clip(alb, .08, 1.3)*lit; tint = np.stack([1.0-.02*mare, .90-.045*mare, .86-.0*mare], -1); moon = (val[..., None]**1.35*tint*1.10+np.array([.012, .007, .016])).astype(f4); ma = np.clip((1-rr)*pxr/1.5, 0, 1).astype(f4); moon *= ma[..., None]
dn = lambda im: im[:S//2*2, :S//2*2].reshape(S//2, 2, S//2, 2, -1).mean((1, 3)); moon, ma = dn(moon), dn(ma[..., None]); s2 = S//2
# ---- sky
z = np.linspace(96, 0, N, dtype=f4)[:, None]; x = np.linspace(-48, 48, N, dtype=f4)[None]; MX, MZ = float(sys.argv[2]), float(sys.argv[3]); dm = np.hypot(x-MX, z-MZ)
t = np.clip(z/66, 0, 1)[..., None]; sky = np.array([.085, .016, .062], f4)*(1-t)**2.0+np.array([.0045, .0036, .0130], f4)*np.ones((N, N, 1), f4)
b1, b2, b3 = fbm(N, 3, 8, .58, 21), fbm(N, 10, 7, .62, 22), fbm(N, 5, 8, .6, 23); u = (x*.80+(z-60)*.60)+16; band = np.exp(-((u+3.0*b1)/9.0)**2); dust = sst(b3+.5*b2-.8*np.exp(-((u-1)/3.)**2)*-1, .3, 1.7)*band; mw = band*(.55+.30*b2).clip(0)*(1-.85*dust); sky += mw[..., None]*np.array([.020, .013, .026], f4)
st = np.zeros((N, N, 3), f4)
def star(n, lo, pw, sig, dens=None, cap=6.):
    px, py = R.uniform(8, N-8, n), R.uniform(8, N-8, n); keep = np.ones(n, bool) if dens is None else R.random(n) < dens[py.astype(int), px.astype(int)]
    for X, Y in zip(px[keep], py[keep]):
        m = min(cap, lo*R.random()**(-1/pw)); tp = R.random(); c = np.array([1., .80, .62]) if tp < .22 else np.array([.70, .82, 1.]) if tp > .60 else np.array([1., .95, .95]); s = sig*(1+.22*np.log1p(m)); w = int(s*4)+2; i, j = int(Y), int(X); a, b, c0, d = max(0, i-w), min(N, i+w+1), max(0, j-w), min(N, j+w+1); yy_, xx_ = np.mgrid[a:b, c0:d]; e = np.exp(-((yy_-Y)**2+(xx_-X)**2)/(2*s*s))*m; st[a:b, c0:d] += e[..., None]*c
star(7000, .060, 1.15, .74); star(26000, .030, 1.8, .62, np.clip(mw*1.2, 0, 1)); star(60, .9, 1.6, 1.05, None, 5)
st += gf(st, (5, 5, 0))*1.2; vis = (sst(z, 8, 40)*(1-.80*np.exp(-(dm/21)**2)))[..., None]; sky += st*vis
glow = .070*np.exp(-np.maximum(dm-13.4, 0)/2.2)+.060*np.exp(-np.maximum(dm-13.4, 0)/9.)+.016*np.exp(-dm/34); sky += glow[..., None]*np.array([1., .66, .82], f4)
i0, j0 = int((96-MZ)*PX)-s2//2, int((MX+48)*PX)-s2//2; a0, a1 = max(0, i0), min(N, i0+s2); sl = (slice(a0, a1), slice(j0, j0+s2)); m2, a2 = moon[a0-i0:a1-i0], ma[a0-i0:a1-i0]; sky[sl] = sky[sl]*(1-.25*a2)+m2
c1 = fbm(N, 2.2, 9, .56, 31, 1., 3.4); c2 = fbm(N, 6, 8, .6, 32, 1., 3.); cl = sst(c1+.45*c2, .55, 2.3)*(.35+.65*np.exp(-((z-41)/9.)**2)); lit_ = (.030+.34*np.exp(-dm/9.5))[..., None]*np.array([1., .74, .84], f4); cl = (cl*.62)[..., None]; sky = sky*(1-cl)+cl*lit_
OpenEXR.File({'compression': OpenEXR.ZIP_COMPRESSION, 'type': OpenEXR.scanlineimage}, {'RGB': sky.astype('f2')}).write(sys.argv[1])
from PIL import Image; v = np.clip(sky[:2700]*1.0, 0, 1)**(1/2.2); Image.fromarray((v*255).astype('u1')).resize((1300, 900), 3).save(sys.argv[1][:-3]+'png'); Image.fromarray((np.clip(moon, 0, 1)**(1/2.2)*255).astype('u1')).save(sys.argv[1][:-4]+'_moon.png')
