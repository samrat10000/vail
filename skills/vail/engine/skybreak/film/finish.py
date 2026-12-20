"""Sky, vapour and grade. python finish.py EXRDIR OUTDIR SHOT...   With SKYONLY=WxH in the environment it draws the sky without Veil."""
import sys, os, json
from pathlib import Path
ME = Path(__file__).resolve().parent; args = sys.argv[1:]; sys.path.insert(0, str(ME)); import flight
sys.argv = ['comp.py', args[0], args[1]]; import comp; from comp import *
from flight import at, vec, travel, FLY, REF, FPS
DAY = prog((ME/'day.frag').read_text())

def develop(x, n, ev):
    """Daylight print: halation, soft shoulder, gentle split tone, grain."""
    H, W = x.shape[:2]; k = H/1920; x = x*ev; hi = np.maximum(0, x-1.1).clip(0, 6)
    x = x+blur(hi, 5*k)*.14+blur(hi, 40*k)*.07+blur(x, 160*k)*.03
    x = np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14), 0, 1); Y = (x@np.array([.2126, .7152, .0722], 'f4'))[..., None]
    x = Y+(x-Y)*1.02; x = x*(1+(np.array([1.03, 1., .95], 'f4')-1)*Y)+(1-Y)**3*np.array([.000, .0025, .006], 'f4')
    yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; x = x*(1-.26*np.clip(xx**2*.5+yy**2*.8-.25, 0, 1))[..., None]; x = np.power(np.clip(x, 0, 1), 1/2.2).astype('f4')
    g = gaussian_filter(np.random.default_rng(n).normal(size=(H, W, 3)), (.75*max(k, .6),)*2+(0,)); g /= g.std(); g = g*.4+g.mean(-1, keepdims=True)*.9
    return (np.clip(x+g*.011, 0, 1)*255+.5).astype('u1')

def storm_bolts(size, s, at_px):
    """One thick channel comes down right beside him, smaller ones far off. Same three channels as MOONFALL's bolts()."""
    from PIL import ImageDraw
    from flight import STRIKES
    W, H = size; im = Image.new('F', size); d = ImageDraw.Draw(im)
    for t, seed, force in STRIKES:
        age = s-t
        if not 0 <= age < .6: continue
        q = np.random.default_rng(seed); e = force*(2.718**(-age*8))*(1 if age < .07 or age > .12 else .35)
        def grow(a, b, w, e, depth):
            P = [np.array(a, float), np.array(b, float)]; amp = np.hypot(*(P[1]-P[0]))*.12
            for _ in range(7):
                Q = [P[0]]
                for u, v in zip(P, P[1:]): t_ = v-u; nr = np.array([-t_[1], t_[0]])/(np.hypot(*t_)+1e-6); Q += [(u+v)/2+nr*q.normal(0, amp), v]
                P = Q; amp *= .53
            for i, (u, v) in enumerate(zip(P, P[1:])): f = 1-.55*i/len(P); d.line([*u, *v], fill=float(e*f), width=max(1, round(w*f)))
            if depth:
                for _ in range(4):
                    i = q.integers(6, len(P)-30); t_ = P[i+12]-P[i]; an = q.choice([-1, 1])*q.uniform(.35, .9); L = np.hypot(*(P[-1]-P[i]))*q.uniform(.22, .5); t_ = t_/(np.hypot(*t_)+1e-6)
                    grow(P[i], P[i]+L*np.array([t_[0]*cos(an)-t_[1]*sin(an), t_[0]*sin(an)+t_[1]*cos(an)]), w*.42, e*.5, depth-1)
        sd = 1 if seed % 2 else -1; x, y = at_px; w = H/1920*(5+9*force); near = force > .8
        m = (x+sd*W*(.06 if near else .30), y+H*(-.06 if near else -.2)); grow((x+sd*W*q.uniform(.1, .4), -30), m, w, e*1.3, 2); grow(m, (x+sd*W*q.uniform(.12, .35), H*(1.05 if near else .62)), w*.8, e*1.1, 1)
    a = np.asarray(im).copy(); k = H/1920; g = gaussian_filter(a, 14*k); b = np.asarray(Image.fromarray(gaussian_filter(a[::4, ::4], 24*k)).resize((W, H), Image.BICUBIC))
    return np.stack([gaussian_filter(a, .9*k), g*9, b*26], -1).astype('f4')

def zoomblur(x, cx, cy, amt, N=14):
    """streaks towards the vanishing point, done at half size because it is all blur"""
    H0, W0 = x.shape[:2]; cx, cy = min(max(cx, -W0), 2*W0), min(max(cy, -H0), 2*H0); p_, q_ = H0//4//2*2, W0//3//2*2; src = x; x = np.pad(x, ((p_, p_), (q_, q_), (0, 0)), 'edge'); cx += q_; cy += p_          # edges repeat, so nothing dark is pulled in
    H, W = x.shape[:2]; h, w = H//2, W//2; ch = [Image.fromarray(x[..., i].astype('f4')).resize((w, h), Image.BOX) for i in range(3)]; cx, cy = cx/2, cy/2; o = []
    for c in ch:
        a = np.zeros((h, w), 'f4')
        for k in range(N): z = 1-amt*(k+.5)/N; a += np.asarray(c.transform((w, h), Image.AFFINE, (z, 0, cx*(1-z), 0, z, cy*(1-z)), Image.BILINEAR))
        o.append(np.asarray(Image.fromarray(a/N).resize((W, H), Image.BICUBIC)))
    b = np.stack(o, -1); yy, xx = np.mgrid[0:H, 0:W]; m = np.clip(np.hypot(xx-cx*2, yy-cy*2)/(W0*.35)-.15, 0, 1)[..., None]; return (x*(1-m)+b*m)[p_:p_+H0, q_:q_+W0]
def overdrive(img, rgba, c, px):
    """ring, star flash and ball of light round his chest. All glass and light, no vapour."""
    from scipy.ndimage import map_coordinates
    H, W = img.shape[:2]; q = px((0, 0, 0)); cx, cy = (q[0]*.5+.5)*W, (.5-q[1]*.5)*H; yy, xx = np.mgrid[0:H, 0:W].astype('f4'); dx, dy = xx-cx, yy-cy; r = np.hypot(dx, dy)+1e-3; unit = H*.5/(q[2]*tan(radians(c['cam']['fov'])/2))
    def warp(x, R, wd, amp, ca=.08):
        e = (r-R)/wd; e = e*np.exp(-e*e)*amp*np.clip(np.minimum(np.minimum(xx, W-1-xx), np.minimum(yy, H-1-yy))/(W*.16), 0, 1); return np.stack([map_coordinates(x[..., i], [yy+dy/r*e*(1+ca*(i-1)), xx+dx/r*e*(1+ca*(i-1))], order=1, mode='mirror') for i in range(3)], -1)
    R, f = c['ring']
    if f > 0: R *= unit; wd = W*.05+R*.16; img = warp(img, R, wd, W*.16*f); img = img*(1+.35*f*np.exp(-((r-R)/(wd*.5))**2))[..., None]
    R, f = c['ball']
    if f > 0:
        R *= unit; ins = 1/(1+np.exp((r-R)/(W*.004))); img = warp(img, R*.93, R*.20+W*.02, W*.13*f, .12); u = np.clip(r/R, 0, 1); glow = ins*(.16+.9*u**7)*f; img = img*(1-.35*ins[..., None]*f)+glow[..., None]*np.array([.62, .92, 1.15], 'f4')*1.7
    g = c['flare']
    if g > 0:
        k = W/1080; s = 70*k*(1+g); star = 9*np.exp(-(r/(26*k*(1+1.6*g)))**2)+1.3*np.exp(-r/(90*k*(1+g)))
        for a, b, L in ((dx, dy, 900), (dy, dx, 1300)): star += 5*np.exp(-np.abs(a)/(L*k*.28*(.3+g)))*np.exp(-(b/((2.5+7*g)*k))**2)+.55*np.exp(-np.abs(a)/(L*k*.5*(.3+g)))*np.exp(-(b/((14+40*g)*k))**2)
        img = img+(star*g)[..., None]*np.array([.62, .84, 1.12], 'f4')
    return img+c['whiteout']*np.array([1., 1., 1.02], 'f4')
for w in args[2:]:
    n = int(w.split('_')[0]); still = '_' not in w; s_ = REF[n] if still else int(w.split('_')[1])/FPS; cfg = at(n, s_); c = cfg['cam']; tag = f'{n:02}' if still else w; K = 4 if still else int(os.environ.get('AA', 2))
    rgba, dep, idx = load(tag); H, W = dep.shape
    soft = (rgba[..., 3] > .003) & (dep > 3500)                                     # blurred edges have no depth of their own: borrow the nearest solid pixel's
    if soft.any() and (dep < 3500).any(): i = distance_transform_edt(dep > 3500, return_distances=False, return_indices=True); dep = np.where(soft, dep[i[0], i[1]], dep)
    R, U, F = basis(c); ty = tan(radians(c['fov'])/2); tx_ = ty*9/16; h = travel(cfg); eye, *hp = [tuple(v) for v in json.loads((EX/f'{tag}.json').read_text())]
    def px(p): v = np.array(p)-np.array(eye); z = v@np.array(F); return v@np.array(R)/z/tx_, v@np.array(U)/z/ty, z
    off = np.array(h)*cfg['fly']; ph = cfg['still_alt']-cfg['alt']+h[2]*(cfg['speed']*21); ph = cfg['alt']+(h[2]*cfg['speed']*21 if n not in (1, 3, 4, 13) else 300)
    uni = dict(tun=float(cfg.get('tun', 0)), gold=float(cfg.get('gold', 0)), tt=float(cfg['s']), rip=float(cfg.get('rip', 1)), sm=int(os.environ.get('SM', cfg.get('sm', 0))), steps=420, eye=tuple(eye), R=R, U=U, F=F, sun=vec(*cfg['sun']), dir=h, tanF=(tx_, ty), time=cfg['T'], H0=hp[1], H1=hp[2], phase=float(ph), rg=tuple(map(float, cfg['rg'])), hc=(*map(float, cfg['hc']), 0.), M=tuple(map(float, cfg['M'])), Md=tuple(np.array(cfg['Md'])/np.linalg.norm(cfg['Md'])),
               **{k: float(cfg[k]) for k in ('cone', 'wisp', 'cover', 'hole', 'alt', 'storm', 'hr', 'cs', 'spray', 'fire', 'Mr', 'flash', 'trail')})
    q = px(hp[0]); B = storm_bolts((W, H), s_, ((q[0]*.5+.5)*W, (.5-q[1]*.5)*H)) if cfg['storm'] else np.zeros((4, 4, 3), 'f4')
    tex = dict(N3=T3, Depth=tex2(np.minimum(dep, 1e6)), Bolt=tex2(B)); fr_ = 0 if still else (s_*FPS*.618) % 1
    AA = [(-.25, -.12, .0), (.25, .12, .5), (.12, -.25, .25), (-.12, .25, .75)][:K]; move = lambda i: tuple(map(float, off+np.array(h)*(0 if still else cfg['v']*((i+.5)/K-.5)*.5/FPS)))   # sky samples spread across the open shutter
    back = sum(run(DAY, (W, H), dict(uni, front=0, off=move(i), J=(j[0], j[1], (j[2]+fr_) % 1)), tex)[..., :3] for i, j in enumerate(AA))/K
    fr = sum(run(DAY, (W, H), dict(uni, front=1, off=move(i), J=(j[0], j[1], (j[2]+fr_) % 1)), tex) for i, j in enumerate(AA))/K
    if 'blur' in cfg: back = bokeh(back, cfg['blur']*H/1920)
    SM = int(os.environ.get('SM', cfg.get('sm', 0))); hd = np.array(h); ux, uy = (np.arange(W)+.5)/W*2-1, 1-(np.arange(H)+.5)/H*2
    if SM == 9:                                                                       # shock fronts bend the light behind them, no vapour at all
        from scipy.ndimage import map_coordinates
        D = np.array(F)+ux[None, :, None]*tx_*np.array(R)+uy[:, None, None]*ty*np.array(U); D = D/np.linalg.norm(D, axis=-1, keepdims=True); E = np.array(eye, float); dx, dy, gl = np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W)); dh = D@hd
        for j in range(4):
            b = (j+(cfg['T']*5) % 1)*6.-1.; t_ = (-b-E@hd)/np.where(abs(dh) < 1e-3, 1e-3, dh); P_ = E+D*t_[..., None]; G_ = P_+hd*b; r = np.linalg.norm(G_, axis=-1); Rr = 1.9+1.25*max(b+1.5, 0)**.72; wd = .34+.085*(b+1.5); q_ = (r-Rr)/wd
            e = np.where(t_ > 0, q_*np.exp(-q_*q_), 0)*np.exp(-max(b, 0)*.085)*(1 if b > -1.4 else 0); gx, gy = (G_@np.array(R))/np.maximum(r, .01), (G_@np.array(U))/np.maximum(r, .01); dx += e*gx; dy -= e*gy; gl += np.where(t_ > 0, np.exp(-(q_*1.6)**2), 0)*np.exp(-max(b, 0)*.12)
        yy, xx = np.mgrid[0:H, 0:W]; A_ = .17*W
        back = np.stack([map_coordinates(back[..., i], [yy+dy*A_*(1+.05*(i-1)), xx+dx*A_*(1+.05*(i-1))], order=1, mode='nearest') for i in range(3)], -1)*(1+.16*gl[..., None])
    if SM == 10:                                                                      # light echo: his own silhouette smeared back along the flight line
        from scipy.ndimage import map_coordinates
        yy, xx = np.mgrid[0:H, 0:W].astype('f4'); lum = rgba[..., :3].max(-1)*1.2+.16*rgba[..., 3]; edge = np.clip(rgba[..., 3]-gaussian_filter(rgba[..., 3], W*.012), 0, 1)*1.4+lum; z0 = px((0, 0, 0)); acc = np.zeros((H, W), 'f4'); sol = np.zeros((H, W), 'f4')
        for j in range(1, 61):
            b = j*.40; q_ = px(tuple(-hd*b)); 
            if q_[2] < .5: break
            sc = q_[2]/z0[2]; cx, cy = (q_[0]*.5+.5)*W, (.5-q_[1]*.5)*H; c0x, c0y = (z0[0]*.5+.5)*W, (.5-z0[1]*.5)*H; hit = j % 10 == 0
            m_ = map_coordinates(edge, [(yy-cy)*sc+c0y, (xx-cx)*sc+c0x], order=1, mode='constant'); f_ = np.exp(-b*.085); acc += m_*f_*(.9 if hit else .035); 
            if hit: sol = np.maximum(sol, map_coordinates(rgba[..., 3], [(yy-cy)*sc+c0y, (xx-cx)*sc+c0x], order=1, mode='constant')*f_*.45)
        back = back*(1-sol[..., None]*.75)+acc[..., None]*np.array([.16, .52, 1.25], 'f4')*1.5+(acc[..., None]**2)*np.array([.25, .4, .5], 'f4')
    if cfg.get('mglow', 0) > 0:                                                        # the meteor while it is still a spark in the sky
        g_ = px(cfg['M']); k_ = W/1080; yy, xx = np.mgrid[0:H, 0:W].astype('f4'); dx, dy = xx-(g_[0]*.5+.5)*W, yy-(.5-g_[1]*.5)*H; r_ = np.hypot(dx, dy); e_ = cfg['mglow']; z_ = cfg['mr_px']*H
        back = back+(e_*(7*np.exp(-(r_/(5*k_+z_*.5))**2)+1.1*np.exp(-r_/(20*k_+z_*1.2))+1.6*np.exp(-np.abs(dx)/(80*k_))*np.exp(-(dy/(2.2*k_))**2)+.8*np.exp(-np.abs(dy)/(60*k_))*np.exp(-(dx/(2.2*k_))**2)))[..., None]*np.array([1.5, .62, .20], 'f4')
    if cfg.get('zoom'): vp = px(tuple(np.array(eye)+hd*1e4*(1 if hd@np.array(F) > 0 else -1))); back = zoomblur(back, (vp[0]*.5+.5)*W, (.5-vp[1]*.5)*H, cfg['zoom'])
    a = rgba[..., 3:4]; img = back*(1-a)+rgba[..., :3]*fr[..., 3:4]+fr[..., :3]*a
    if 'ring' in cfg: img = overdrive(img, rgba, cfg, px)
    if ('ring' not in cfg or cfg.get('lens')) and cfg['core'] > .5 and (cfg['heading'] > 90 or n == 6) and q[2] > 0:             # the star seen through a lens
        fu = dict(aspect=9/16, core=q[:2], unit=1/(q[2]*ty), coreP=float(cfg['core']), roll=radians(c['roll']), aura=0., beam=0., ring=0., pull=0., crown=0., storm=0., frost=0., shot=n)
        seen = 1.
        if n == 8:                                                                    # his back hides the star during the barrel roll
            ah, ac, ab = radians(cfg['heading']), radians(90-cfg['climb']), radians(cfg['bank']+cfg['pose'].get('twist', (0, 0, 0))[2]); v = (sin(ab), -cos(ab)*cos(ac), -cos(ab)*sin(ac)); e = np.array(eye)/np.linalg.norm(eye)
            seen = float(np.clip((np.dot((v[0]*cos(ah)-v[1]*sin(ah), v[0]*sin(ah)+v[1]*cos(ah), v[2]), e)-.05)/.45, 0, 1))
        img = img+run(FX, (W, H), dict(fu, layer=1), dict(N3=T3, Far=tex2(np.zeros((4, 4), 'f4'))))[..., :3]*1.6*min(1, (cfg['core']-.5)*3)*seen
    if cfg.get('white'): img = img+cfg['white']*np.array([1, .86, .66], 'f4')
    pic = develop(img, n if still else n*1000+int(w.split('_')[1]), cfg['ev'])
    if cfg.get('neg'): f_ = 1-pic.astype('f4')/255; pic = (np.clip(f_*np.array([1.06, .95, .74], 'f4'), 0, 1)*255+.5).astype('u1')
    Image.fromarray(pic).save(OUT/(f'{n:02}-{cfg["name"]}.png' if still else f'{w}.png')); print('done', w, flush=True)
