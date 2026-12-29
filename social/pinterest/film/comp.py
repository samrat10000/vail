"""Sky pass, energy effects and grade. python comp.py EXRDIR OUTDIR SHOT [SHOT...]   SHOT is 8 for a still or 08_024 for a frame

Reads the Blender EXR of each shot, draws the sky at the same camera, adds the light
effects in screen space anchored to Veil's projected position, and writes a PNG.
"""
import sys, json, numpy as np, moderngl, OpenEXR
from math import radians, tan, sin, cos, pi
from pathlib import Path
from PIL import Image
from scipy.signal import fftconvolve
from scipy.ndimage import gaussian_filter, distance_transform_edt, zoom
HERE = Path(__file__).parent; sys.path.insert(0, str(HERE))
from shots import SHOTS, basis
from timeline import at, REF, FPS
import vfx
EX, OUT, WANT = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3:]
OUT.mkdir(parents=True, exist_ok=True)

ctx = moderngl.create_standalone_context(); ctx.disable(moderngl.BLEND)
VERT = '#version 330\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'

def noise3(n=128):
    """RGBA tileable noise: r Perlin-Worley, g gradient-like fbm, b Worley fbm."""
    f = HERE/'tex/noise3.npy'
    if f.exists(): return np.load(f)
    from scipy.spatial import cKDTree
    q = np.random.default_rng(3); g = (np.stack(np.meshgrid(*[np.arange(n)]*3, indexing='ij'), -1)+.5)/n
    def worley(c):
        j = (np.stack(np.meshgrid(*[np.arange(c)]*3, indexing='ij'), -1).reshape(-1, 3)+q.random((c**3, 3)))/c
        return 1-np.clip(cKDTree(j, boxsize=1).query(g.reshape(-1, 3), workers=12)[0].reshape(n, n, n)*c, 0, 1)
    k = np.fft.fftfreq(n)*n; r = np.sqrt(k[:, None, None]**2+k[None, :, None]**2+k[None, None, :]**2); r[0, 0, 0] = 1
    amp = np.where((r >= 3) & (r < 40), r**-2.75, 0)
    p = np.fft.ifftn(np.fft.fftn(q.normal(size=(n,)*3))*amp).real; p = (p/p.std()*.155+.5).clip(0, 1)
    w = .625*worley(5)+.25*worley(11)+.125*worley(22); b = .6*worley(9)+.28*worley(18)+.12*worley(36)
    st = lambda a: ((a-a.mean())/a.std()*.17+.5).clip(0, 1)
    pw = st(.5*p+.75*st(w))
    a = (np.stack([pw, p, st(b), st(w)], -1)*255).astype('u1'); np.save(f, a); return a

n3 = noise3(); T3 = ctx.texture3d((128,)*3, 4, n3.tobytes()); T3.filter = (moderngl.LINEAR, moderngl.LINEAR)
T3.build_mipmaps(); T3.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); T3.repeat_x = T3.repeat_y = T3.repeat_z = True
mc = np.asarray(Image.open(HERE/'tex/moon_color.png')); TM = ctx.texture((4096, 2048), 1, mc.tobytes()); TM.build_mipmaps()
mh = np.load(HERE/'tex/moon_height.npy').astype('f4'); TH = ctx.texture((4096, 2048), 1, mh.tobytes(), dtype='f4'); TH.build_mipmaps()
quad = ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes())
def prog(src): p = ctx.program(vertex_shader=VERT, fragment_shader=src); return p, ctx.vertex_array(p, [(quad, '2f', 'p')])
SKY = prog((HERE/'sky.frag').read_text()); FX = prog((HERE/'fx.frag').read_text()); PIN = prog((HERE/'pin.frag').read_text())

def run(P, size, uni, tex):
    p, vao = P; W, H = size; t = ctx.texture(size, 4, dtype='f4'); fb = ctx.framebuffer([t]); fb.use()
    for i, (k, v) in enumerate(tex.items()):
        v.use(i)
        if k in p: p[k].value = i
    for k, v in uni.items():
        if k in p: p[k].value = v
    # tiles keep each GPU submission short, so the desktop stays responsive
    ctx.enable_direct(0x0C11)
    for y in range(0, H, 48):
        fb.scissor = (0, y, W, min(48, H-y)); vao.render(); ctx.finish()
    fb.scissor = None
    a = np.frombuffer(t.read(), 'f4').reshape(H, W, 4)[::-1].copy(); fb.release(); t.release(); return a

def tex2(a):
    a = np.ascontiguousarray(a[::-1].astype('f4')); t = ctx.texture((a.shape[1], a.shape[0]), 1 if a.ndim == 2 else a.shape[2], a.tobytes(), dtype='f4')
    t.repeat_x = t.repeat_y = False; return t

def load(tag):
    c = OpenEXR.File(str(EX/f'{tag}.exr'), separate_channels=True).channels()
    g = lambda s: next(v.pixels for k, v in c.items() if k.endswith(s)).astype('f4')
    return np.stack([g('Combined.'+q) for q in 'RGBA'], -1), g('Depth.Z'), g('IndexOB.X')

def blur(a, s):
    """Gaussian on colour, done at low resolution for wide radii."""
    k = max(1, int(s/4)); H, W = a.shape[:2]
    if k == 1: return gaussian_filter(a, (s, s, 0))
    h, w = H//k, W//k; b = np.asarray([np.asarray(Image.fromarray(a[..., i]).resize((w, h), Image.BOX)) for i in range(3)])
    b = gaussian_filter(b, (0, s/k, s/k)); return np.stack([np.asarray(Image.fromarray(x).resize((W, H), Image.BICUBIC)) for x in b], -1)

def bokeh(a, r):
    """Out-of-focus background through a round iris, not a gaussian smear."""
    m = int(r)+2; y, x = np.mgrid[-m:m+1, -m:m+1]; k = np.clip(r+.5-np.hypot(x, y), 0, 1)*(1+.25*np.hypot(x, y)/r); k = (k/k.sum()).astype('f4'); p = np.pad(a, ((m, m), (m, m), (0, 0)), 'edge')
    return np.stack([fftconvolve(p[..., i], k, 'valid') for i in range(3)], -1).clip(0).astype('f4')

def bolts(n, size, moon, rad, s):
    """Branching lightning, fractured by midpoint displacement. r: channel, g and b: light it throws into cloud."""
    W, H = size; im = Image.new('F', (W, H)); 
    if n in (8, 9, 21, 22):
        from PIL import ImageDraw
        q = np.random.default_rng(23); d = ImageDraw.Draw(im)
        def grow(a, b, w, e, depth):
            P = [np.array(a, float), np.array(b, float)]; amp = np.hypot(*(P[1]-P[0]))*.17
            for _ in range(7):
                Q = [P[0]]
                for u, v in zip(P, P[1:]):
                    t = v-u; nrm = np.array([-t[1], t[0]])/(np.hypot(*t)+1e-6); Q += [(u+v)/2+nrm*q.normal(0, amp), v]
                P = Q; amp *= .52
            for i, (u, v) in enumerate(zip(P, P[1:])):
                f = 1-.7*i/len(P); d.line([*u, *v], fill=float(e*f), width=max(1, round(w*f)))
            if depth:
                for _ in range(3 if depth > 1 else 2):
                    i = q.integers(8, len(P)-30); t = P[i+12]-P[i]; an = q.choice([-1, 1])*q.uniform(.35, .9); L = np.hypot(*(P[-1]-P[i]))*q.uniform(.25, .55)
                    t = t/(np.hypot(*t)+1e-6); t = np.array([t[0]*cos(an)-t[1]*sin(an), t[0]*sin(an)+t[1]*cos(an)]); grow(P[i], P[i]+t*L, w*.5, e*.45, depth-1)
        nine = ((.62, .80, 1.25, 3.3, 3.2, 1.0), (2.45, 2.2, 1.3, 3.0, 2.6, .8), (-.95, -.72, 1.5, 2.9, 1.8, .42), (-2.25, -2.5, 1.2, 2.6, 2.0, .55), (1.62, 1.50, 1.6, 2.4, 1.3, .25))
        eight = ((.7, .95, .5, 1.5, 3., 1.), (-1.1, -.8, .45, 1.4, 2.4, .8), (2.6, 2.4, .4, 1.2, 2., .6), (-2.5, -2.2, .5, 1.3, 2.2, .7))
        f = lambda a, r: (moon[0]+rad*r*sin(a), moon[1]-rad*r*cos(a))
        for i, (a0, a1, r0, r1, w, e) in enumerate(nine if n != 8 else eight):
            # each channel strikes on its own clock, flickers once more and dies within a few frames
            if n == 9 and s < i*.16: continue
            ph = s/(.62, .83, .71, .54, .97)[i]+i*.37; age = (ph % 1)*(.62, .83, .71, .54, .97)[i]; q = np.random.default_rng(23+i*7+int(ph)*101)
            e *= np.exp(-age*9)+.55*(age > .10)*np.exp(-(age-.10)*11)+.10; grow(f(a0, r0), f(a1, r1), w*H/1920, e, 2)
    a = np.asarray(im).copy(); k = H/1920
    g = gaussian_filter(a, 16*k); b = np.asarray(Image.fromarray(gaussian_filter(a[::4, ::4], 22*k)).resize((W, H), Image.BICUBIC))
    return np.stack([gaussian_filter(a, .7*k), g*16, b*46], -1).astype('f4')

def grade(x, cfg, n):
    """Photographic finish: halation, veiling glare, soft shoulder that bleaches hot blue, lens falloff, grain."""
    H, W = x.shape[:2]; k = H/1920
    hi = np.maximum(0, x-.55).clip(0, 8)
    x = x+blur(hi, 4*k)*.22*np.array([1.05, .98, .95], 'f4')+blur(hi, 24*k)*.11+blur(hi, 120*k)*.075
    x = x*cfg.get('ev', 1.35)
    Y = (x@np.array([.2126, .7152, .0722], 'f4'))[..., None]
    x = Y+(x-Y)*.86                                                   # night vision is close to colourless
    peak = x.max(-1, keepdims=True); t = np.clip((peak-.55)/3.2, 0, 1)**.8; x = x+(peak-x)*t*.72   # hot light goes white, not cyan
    x = np.clip(x*(2.51*x+.03)/(x*(2.43*x+.59)+.14), 0, 1)
    yy, xx = np.mgrid[-1:1:H*1j, -1:1:W*1j]; x = x*(1-.34*np.clip(xx**2*.55+yy**2*.8-.22, 0, 1))[..., None]
    x = np.power(x, 1/2.2).astype('f4')
    s = 1.0008                                                        # a hair of lateral colour fringing
    for i, z in ((0, .9985/s), (1, .9985), (2, .9985*s/1.0)):
        x[..., i] = np.asarray(Image.fromarray(x[..., i]).transform((W, H), Image.AFFINE, (z, 0, W*(1-z)/2, 0, z, H*(1-z)/2), Image.BICUBIC))
    rng = np.random.default_rng(n); g = gaussian_filter(rng.normal(size=(H, W, 3)), (.75*max(k, .6),)*2+(0,)); g /= g.std(); g = g*.45+g.mean(-1, keepdims=True)*.9
    lum = x.mean(-1, keepdims=True); x = x+g*.017*(.35+1.6*np.clip(lum, 0, 1)**.5*(1-np.clip(lum, 0, 1)))
    return (np.clip(x, 0, 1)*255+.5).astype('u1')

for w in WANT:
    n = int(w.split('_')[0]); still = '_' not in w; tag = f'{n:02}' if still else w; tf = EX/f'{tag}.time'
    s_ = int(w.split('_')[1])/FPS if not still else float(tf.read_text()) if tf.exists() else REF[n]
    cfg = at(n, s_); c = cfg['cam']; rgba, dep, idx = load(tag); H, W = dep.shape
    R, U, F = basis(c); ty = tan(radians(c['fov'])/2); tx_ = ty*W/H
    el, az, mr = cfg['moon']; el, az = radians(el), radians(az)
    md = (-sin(az)*cos(el), -cos(az)*cos(el), sin(el))
    chest = np.array([0, 0, cfg['z']+3.2])
    def proj(p):
        v = np.asarray(p, float)-np.array(c['pos']); z = v@np.array(F); return (v@np.array(R)/z/tx_, v@np.array(U)/z/ty, z)
    cx, cy, cz = proj(chest); fx0 = proj((0, 0, cfg['z'])); unit = 1/(cz*ty)      # NDC-y per world unit at Veil
    front_star = cfg['yaw'] != 0
    sp = EX/f'{tag}.json'
    if front_star and sp.exists(): cx, cy, _ = proj(json.loads(sp.read_text()))
    dT = tex2(dep); size = (W, H)
    uni = dict(steps=900, detail=.0026 if n in (1, 12) else .0045, eye=tuple(c['pos']), R=R, U=U, F=F, moonDir=md, tanF=(tx_, ty), moonR=radians(mr), time=cfg['T'], moonBlur=float(cfg.get('moonblur', 0)),
               focusSky=1. if n in (2, 3, 6) else 0., heave=float(cfg.get('heave', 0)), veil=tuple(chest),
               **{k: float(cfg.get(k, 0)) for k in ('vortex', 'beam', 'ring', 'storm', 'crown', 'pull', 'black', 'crack')}); uni['black'] = max(uni['black'], float(cfg.get('void', 0)))
    mp = proj(np.array(c['pos'])+np.array(md)*1e4); mpx = ((mp[0]*.5+.5)*W, (.5-mp[1]*.5)*H)
    ep = proj((0, -34, -20)); eyepx = ((ep[0]*.5+.5)*W, (.5-ep[1]*.5)*H)
    tex = dict(N3=T3, moonC=TM, moonH=TH, Depth=dT, Bolt=tex2(bolts(n, size, mpx if n != 8 else eyepx, tan(radians(mr))/ty*H/2 if n != 8 else .20*H, s_)))
    AA = [(-.25, -.12, .0), (.12, -.25, .25), (.25, .12, .5), (-.12, .25, .75), (.0, .0, .9), (.3, .3, .4)]
    AA = [(x, y, (j+s_*7.13) % 1) for x, y, j in (AA if still or n in (1, 12) else AA[:3])]; FA = AA[::2]
    back = sum(run(SKY, size, dict(uni, front=0, J=j), tex)[..., :3] for j in AA)/len(AA)
    fr = sum(run(SKY, size, dict(uni, front=1, J=j), tex) for j in FA)/len(FA)
    if n in (2, 3, 6, 10): back = bokeh(back, {2: 32, 3: 19, 6: 15, 10: 4.5}[n]*H/1920)*(.55 if n == 2 else 1)
    if n == 38: rgba = rgba*(1-np.clip((dep-29)/22, 0, 1)**.7*(np.abs(idx-2) < .5))[..., None]      # the table fades into the backdrop
    if n == 38: back = vfx.studio_back(H, W)
    elif n > 30: back = back*np.array(cfg.get('sky', (1, 1, 1)), 'f4')
    elif n == 23: back = vfx.pfp_back(H)
    elif n > 20: back = vfx.behind(back, n, mpx, tan(radians(mr))/ty*H/2, ((cx*.5+.5)*W, (.5-cy*.5)*H))
    # silhouette field for the aura
    veilmask = (np.abs(idx-1) < .5) & (rgba[..., 3] > .3)
    k = 4; small = veilmask[::k, ::k]; far = distance_transform_edt(~small).astype('f4')*k/H*2/unit if small.any() else np.full(small.shape, 99, 'f4')
    sm = gaussian_filter(far, 2.5); fT = tex2(np.asarray(Image.fromarray(sm).resize((W, H), Image.BICUBIC)))
    fu = dict(aspect=W/H, core=(cx, cy), feet=fx0[:2], hoodP=proj((0, 0, cfg['z']+5.8))[:2], unit=unit, time=cfg['T'], shot=7 if n > 20 else n, coreP=float(cfg['core'] if front_star else 0), roll=radians(c['roll']),
              beam=float(cfg.get('beam', 0)), ring=float(cfg.get('ring', 0)), aura=float(cfg.get('aura', 0)), pull=float(cfg.get('pull', 0)), crown=float(cfg.get('crown', 0)),
              storm=float(cfg.get('storm', 0)), frost=float(cfg.get('frost', 0)), tipk=float(cfg.get('tip', 0)), beamw=float(cfg.get('beamw', 1)), ringR=float(cfg.get('ringr', 10.4)), ringK=float(cfg.get('ringk', 1)), glint=float(cfg.get('glint', 1)), moonP=proj(np.array(c['pos'])+np.array(md)*1e4)[:2])
    ft = dict(N3=T3, Far=fT)
    behind = run(FX, size, dict(fu, layer=0), ft); over = run(FX, size, dict(fu, layer=1), ft)
    if n > 30:
        fr = fr.copy(); fr[..., :3] *= np.array(cfg.get('sky', (1, 1, 1)), 'f4')
        if 'pin' in cfg:
            dp, ht, pw, rc = cfg['pin']; au = run(PIN, size, dict(aspect=W/H, unit=unit, time=cfg['T']*.37, power=pw, reach=rc, core=(cx, cy), deep=dp, hot=ht), ft)[..., :3]
            behind = behind.copy(); behind[..., :3] += au; back = back*(1-.55*np.clip(au.max(-1, keepdims=True), 0, 1))
        if 'tint' in cfg:                                          # the heart light and halation take the aura's colour
            over = over.copy(); l = over[..., :3].max(-1, keepdims=True); over[..., :3] = l*np.array(cfg['tint'])+np.maximum(l-.5, 0)*.8
    a = rgba[..., 3:4]; img = back+behind[..., :3]
    img = img*(1-a)+rgba[..., :3]*cfg.get('gain', 1.)
    img = img*np.where(a > .02, 1-a+a*fr[..., 3:4], 1)+fr[..., :3]*a
    img = img+over[..., :3]
    if n == 23: img = vfx.pfp_front(img)
    elif n > 30: img = vfx.pin_front(img, cfg, sm, k, H, W, ((cx*.5+.5)*W, (.5-cy*.5)*H), unit*H/2, a[..., 0])
    elif n > 20: img = vfx.front(img, n, ((cx*.5+.5)*W, (.5-cy*.5)*H), mpx, (np.abs(idx-5) < .5).astype('f4'))
    Image.fromarray(grade(img, cfg, n if still else n*1000+int(w.split('_')[1]))).save(OUT/(f'{n:02}-{cfg["name"]}.png' if still else f'{tag}.png')); print('comp', w, flush=True)
