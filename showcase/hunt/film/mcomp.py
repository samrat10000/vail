"""comp.py KIND IN.exr OUT.png [key=value]: storm sky, distance haze taken from that sky, bolts, rain, chest star glow, grade."""
import sys, json, os, numpy as np, OpenEXR
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter as gf, median_filter, minimum_filter, zoom, map_coordinates as mc
K0, I, O = sys.argv[1:4]; K = 'wyrm'; kv = dict(x.split('=') for x in sys.argv[4:]); F = lambda n, d: float(kv.get(n, d)); ch = OpenEXR.File(I, separate_channels=True).channels()
g3 = lambda q: next(v.pixels for k, v in ch.items() if k.endswith('Combined.'+q)); idx = next(v.pixels for k, v in ch.items() if 'Index' in k).astype('f4'); x = np.nan_to_num(np.stack([g3(q) for q in 'RGB'], -1).astype('f4')); z = next(v.pixels for k, v in ch.items() if 'epth' in k).astype('f4'); z = z[..., 0] if z.ndim == 3 else z
H, W = z.shape; s = H/1920; rg = np.random.default_rng(int(F('seed', 40+int(K0)))); yy, xx = np.mgrid[0:1:H*1j, 0:1:W*1j].astype('f4')
# the sky belongs to the world: every pixel is looked up where the reference camera would see it, so it turns with the camera
js = json.load(open(I[:-4]+'.json')); HM = np.array(js['H']); a0, a1 = 18/js['lens'], 18/js['lens0']; asp = W/H; fr, tm, FLS, IMP = js['f'], js['t'], js['flash'], js['imp']
def look(u, v, M, a, b): d = np.stack([(u*2-1)*a*asp, (1-v*2)*a, -np.ones_like(u)], -1)@M.T; w = np.minimum(d[..., 2], -.12); return (d[..., 0]/-w/(b*asp)+1)/2, (1-d[..., 1]/-w/b)/2
sx, sy = look(xx, yy, HM, a0, a1); sx, sy = sx.astype('f4'), sy.astype('f4')
def fb(n, o=7, ax=1., r=.55):
    out = 0; a = 1; t = 0
    for i in range(o): m = n*2**i; g = rg.normal(size=(int(m*1.78/ax)+4, m+4)).astype('f4'); out = out+a*mc(g, [sy*(g.shape[0]-4)+1, (sx+tm*.006)*(g.shape[1]-4)+1], order=3, mode='grid-wrap'); t += a*a; a *= r
    return out/t**.5
def warp(im, dx, dy): return mc(im, [np.clip(yy*(H-1)+dy*H, 0, H-1), np.clip(xx*(W-1)+dx*H, 0, W-1)], order=1)
T = dict(wyrm=dict(lo=(.030, .045, .068), mid=(.16, .22, .30), hi=(.80, .92, 1.05), glow=(1.0, 1.25, 1.5), L=190, bolt=(3.0, 4.2, 6.4), rain=1.),
         ray=dict(lo=(.006, .008, .030), mid=(.045, .040, .16), hi=(.34, .34, .95), glow=(.45, .55, 1.6), L=230, bolt=(2.2, 2.6, 6.4), rain=.5),
         roc=dict(lo=(.070, .022, .014), mid=(.40, .13, .05), hi=(1.35, .72, .30), glow=(2.0, .95, .34), L=230, bolt=(6., 3.9, 2.4), rain=0),
         maw=dict(lo=(.10, .19, .23), mid=(.34, .52, .56), hi=(.95, 1.10, 1.08), glow=(1.05, 1.30, 1.22), L=190, bolt=(4.0, 5.8, 5.6), rain=0))[K]
a, b = fb(2), fb(2); n = fb(3, 8, 1.2); n = warp(n, a*.05, b*.035); n2 = warp(fb(7, 6), a*.04, b*.03); c = np.clip(.5+.26*n+.10*n2, 0, 1); ll = gf(c, 7*s); rel = np.clip((c-np.roll(ll, (int(9*s), int(5*s)), (0, 1)))*3.2, -.5, .8); _t = int(9*s)+1; rel[:_t] = rel[_t]; rel[:, :_t] = rel[:, _t:_t+1]
cx, cy = F('gx', .52), F('gy', .20); d = np.sqrt(((sx-cx)*.62)**2+(sy-cy)**2); G = np.exp(-(d/F('gr', .20))**1.5); C = lambda k: np.array(T[k], 'f4')
m = np.clip(c*1.15-.1+rel*.35, 0, 1)[..., None]; sky = C('lo')*(1-m)+C('mid')*m; sky = sky+C('hi')*(np.clip(c-.52, 0, 1)*2.0*(.18+G*1.4)+np.clip(rel, 0, 1)*.10)[..., None]+C('glow')*(G*F('glow', .42)*(.45+1.9*FLS)*(.35+.9*c))[..., None]
def bolt(p, q_, seed, w, dep=0):
    r = np.random.default_rng(seed); P = [np.array(p, float), np.array(q_, float)]; j = np.hypot(*(P[1]-P[0]))*.16
    for _ in range(7):
        Q = [P[0]]
        for u, v in zip(P, P[1:]): t = v-u; nn = np.array([-t[1], t[0]])/(np.hypot(*t)+1e-6); Q += [(u+v)/2+nn*r.normal()*j, v]
        P = Q; j *= .54
    out = [(P, w)]
    if dep < 2:
        for i in r.choice(len(P)-20, 5 if dep == 0 else 2, replace=False): t = np.array(q_)-np.array(p); an = r.normal()*.8; R = np.array([[np.cos(an), -np.sin(an)], [np.sin(an), np.cos(an)]]); out += bolt(P[i], P[i]+R@t*r.uniform(.15, .38), seed*7+int(i), w*.45, dep+1)
    return out
def draw(B):
    im = Image.new('F', (W*2, H*2)); D = ImageDraw.Draw(im)
    for P, w in B: D.line([(float(u)*W*2, float(v)*H*2) for u, v in zip(*look(np.array([q[0] for q in P]), np.array([q[1] for q in P]), np.linalg.inv(HM), a1, a0))], fill=min(1., w/2.2), width=max(1, int(round(w*2*s))), joint='curve')
    return np.asarray(im.resize((W, H), Image.LANCZOS)).clip(0)
Lb = np.zeros((H, W), 'f4')
if F('bolts', 1) and FLS > .02:
    for i, (p, q_) in enumerate(eval(kv.get('bl', dict(wyrm=['[((.62,-.02),(.80,.30))]','[]','[((.55,-.02),(.42,.26))]','[((.40,-.02),(.62,.60))]','[((.30,-.02),(.16,.30))]','[((.14,-.02),(.06,.40)),((.88,-.02),(.95,.34))]','[((.20,-.02),(.10,.7))]','[((.22,-.02),(.10,.34))]','[((.16,-.02),(.30,.22)),((.90,-.02),(.74,.36))]','[((.76,-.02),(.60,.34))]','[]'][int(K0)-1], ray='[((.62,-.02),(.80,.33)),((.12,-.02),(.05,.30))]', roc='[((.16,-.02),(.22,.36))]', maw='[((.70,-.02),(.55,.30)),((.22,-.02),(.08,.34))]')[K]))): Lb += draw(bolt(p, q_, dict(wyrm=11*int(K0), ray=31, roc=52, maw=73)[K]+i+int(F('bs', 0)), F('bw', 3.2)))
Lb = Lb*FLS*1.5; bl = Lb*1.+gf(Lb, 5*s)*1.4+gf(Lb, 26*s)*2.6+gf(Lb, 110*s)*5; sky = sky+C('bolt')*(bl*F('bk', .8)*(.75+.5*c))[..., None]
rg = np.random.default_rng(9000+int(K0)*500+fr); cov = np.clip(next(v.pixels for k, v in ch.items() if k.endswith('Combined.A')).astype('f4'), 0, 1); w_ = max(3, int(3*s)|1); idx = median_filter(np.round(idx), w_); z = median_filter(np.minimum(z, 1e6), w_); z = np.where(z > 1e5, minimum_filter(z, max(5, int(14*s)|1)), z); far = cov < .5; zz = z; tr = np.exp(-(np.maximum(zz-16, 0)/(T['L']*F('fog', 1)))**1.25); fogc = np.stack([gf(sky[..., i], 60*s) for i in range(3)], -1)*F('fk', .30); wisps = np.clip(.75+.35*n2+.2*n, .2, 1.4)
tr = tr**(1+(wisps-1)*F('wisp', .12)); tr = gf(tr, max(1., F('ts', 3)*s)); al = cov[..., None]; y = x*tr[..., None]+fogc*(1-tr[..., None])*al+sky*(1-al)
if js['run'] and F('zb', .055):                                                    # speed: everything away from him streaks outward from the far end of the canyon
    px, py = F('px', .50), F('py', .50); hero = np.clip(gf((np.abs(idx-1) < .3).astype('f4'), 1.*s)*1.7-.25, 0, 1); drg = gf((np.abs(idx-2) < .3).astype('f4'), 4*s); N_ = 20; ac = 0; dirb = F('dirb', 0); an = np.radians(F('dira', 0))
    rr = np.sqrt(((xx-px)*.56)**2+(yy-py)**2); am = .30*F('zb', .055)*np.clip((rr-F('zr', .16))/.38, 0, 1)**1.3*(1-F('dk', .65)*drg)*(1-gf(far.astype('f4'), 6*s)**2*.8); m0 = 1-hero; yb = np.minimum(y, 8)*m0[..., None]; wt = 0
    for i in range(N_):
        t_ = i/(N_-1)-.5; f_ = 1-am*t_; db = dirb*t_*(1-F('dk', .65)*drg); cc = [np.clip((py+(yy-py)*f_+db*np.sin(an)*.56)*(H-1), 0, H-1), np.clip((px+(xx-px)*f_+db*np.cos(an))*(W-1), 0, W-1)]; ac = ac+np.stack([mc(yb[..., j], cc, order=1) for j in range(3)], -1); wt = wt+mc(m0, cc, order=1)
    bgb = ac/np.maximum(wt, .02*N_)[..., None]; y = y*hero[..., None]+bgb*(1-hero[..., None])
if T['rain']:                                                       # rain: near streaks long and soft, far ones fine
    RA = F('ra', .16); rad = F('rrad', 0)
    for k, (n_, ln, w, st) in enumerate(((900, 70, 1, .10), (260, 150, 2, .09), (46, 330, 4, .055))):
        im = Image.new('L', (W, H)); D = ImageDraw.Draw(im)
        for _ in range(int(n_*T['rain']*F('rn', 1))):
            u, v = rg.uniform(-.1, 1.1)*W, rg.uniform(-.15, 1)*H; q_ = rg.uniform(.6, 1.3)*ln*s*F('rl', 1); fl = int(rg.uniform(70, 255)); wd = max(1, round(w*s))
            if rad: dx, dy = u-F('rx', .5)*W, v-F('ry', .5)*H; l = np.hypot(dx, dy)+1; q_ *= min(1.6, l/(.45*H)); D.line((u, v, u+dx/l*q_, v+dy/l*q_), fill=fl, width=wd)
            else: D.line((u, v, u+q_*RA, v+q_), fill=fl, width=wd)
        y = y+(gf(np.asarray(im).astype('f4')/255, (.5+k*1.3)*s)*st*F('rain', 1))[..., None]*(C('hi')*.6+.25)
E_ = F('ev', .80); y = y*E_*(1+(F('skye', .55)-1)*(1-cov))[..., None]; hot = np.minimum(y, 14); B = sum(w*np.stack([gf(hot[..., i], q_*s) for i in range(3)], -1) for w, q_ in ((.10, 4), (.07, 16), (.045, 55), (.03, 170))); y = y*.9+B
def aces(c): return np.clip(c*(2.51*c+.03)/(c*(2.43*c+.59)+.14), 0, 1)
Y = (y@np.array([.2126, .7152, .0722], 'f4'))[..., None]; t = aces(y)*.6+y*(aces(Y)/(Y+1e-5))*.4; c_ = np.clip(t, 0, 1)**(1/2.2); g = (c_@np.array([.30, .59, .11], 'f4'))[..., None]; c_ = g+(c_-g)*F('sat', 1.12); g2 = g[..., 0]; c_ += ((g2-gf(g2, 18*s))*.18+(g2-gf(g2, 1.2*s))*.35)[..., None]
c_ = c_+F('con', .46)*(c_-.42)*np.clip(1-np.abs(c_-.42)*1.2, 0, 1); vy, vx = yy*2-1, xx*2-1; c_ *= (1-.34*np.clip(vx**2*.5+vy**2*.7-.2, 0, 1))[..., None]; gr = gf(rg.normal(size=(H, W)).astype('f4'), .7); c_ += (gr/gr.std()*.016)[..., None]
if IMP:                                                             # one frame of flat ink on the biggest hits
    l = gf(c_@np.array([.30, .59, .11], 'f4'), 1.2*s); hero = np.clip(gf((np.abs(idx-1) < .3).astype('f4'), .8*s)*1.6-.3, 0, 1); k = np.clip((l-np.percentile(l, 62))*14+.5, 0, 1)[..., None]; c_ = np.array([.012, .020, .035])*(1-k)+np.array([.80, .91, 1.])*k; c_ = c_*(1-hero[..., None])+np.array([.18, .50, .98])*hero[..., None]*(.25+.75*np.clip((l-.25)*6, 0, 1))[..., None]
Image.fromarray((np.clip(c_, 0, 1)*255+.5).astype('u1')).save(O); print(O, 'mean %.0f' % float(np.clip(c_, 0, 1).mean()*255))
