"""ccomp.py DIR OUTDIR [every] : finish of the chase. Aura (shader of THE WARDEN, own colours), rain, glow, film grade. EXR + JSON in, PNG out."""
import sys, os, json, glob, numpy as np, moderngl, OpenEXR
from pathlib import Path; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as gf, distance_transform_edt, median_filter
R_ = Path(__file__).resolve().parents[2]; I, O = sys.argv[1], sys.argv[2]; os.makedirs(O, exist_ok=True)
ctx = moderngl.create_standalone_context(); ctx.disable(moderngl.BLEND)
P = ctx.program(vertex_shader='#version 330\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}', fragment_shader=(R_/'warden/film/aura.frag').read_text(encoding='utf8')); quad = ctx.vertex_array(P, [(ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()), '2f', 'p')])
n3 = np.load(R_/'moonfall/film/tex/noise3.npy'); n3 = np.stack([gf(n3[..., i].astype('f4')/255, .45, mode='wrap') for i in range(4)], -1); m_ = n3.mean((0, 1, 2)); n3 = (m_+(n3-m_)*1.12).clip(0, 1); T3 = ctx.texture3d((128,)*3, 4, n3.astype('f4').tobytes(), dtype='f4'); T3.build_mipmaps(); T3.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); T3.repeat_x = T3.repeat_y = T3.repeat_z = True
FB = {}
def run(W, H, uni, far):
    if (W, H) not in FB: t = ctx.texture((W, H), 4, dtype='f4'); FB[W, H] = (t, ctx.framebuffer([t]))
    t, fb = FB[W, H]; fb.use(); T3.use(0); P['N3'].value = 0; a = np.ascontiguousarray(far[::-1].astype('f4')); x = ctx.texture((W, H), 1, a.tobytes(), dtype='f4'); x.repeat_x = x.repeat_y = False; x.use(1); P['Far'].value = 1
    for k, v in uni.items():
        if k in P: P[k].value = v
    quad.render(); o = np.frombuffer(t.read(), 'f4').reshape(H, W, 4)[::-1, :, :3].copy(); x.release(); return o
aces = lambda c: np.clip(c*(2.51*c+.03)/(c*(2.43*c+.59)+.14), 0, 1)
def one(f):
    tag = f[-8:-4]; tag = os.path.basename(f)[:3]; J = json.load(open(f[:-4]+'.json')); ch = OpenEXR.File(f, separate_channels=True).channels(); g = lambda e: next(v.pixels for k, v in ch.items() if k.endswith(e)).astype('f4'); y = np.nan_to_num(np.stack([g('Combined.'+q) for q in 'RGB'], -1)); idx = next(v.pixels for k, v in ch.items() if 'Index' in k).astype('f4'); z = next(v.pixels for k, v in ch.items() if 'epth' in k).astype('f4'); z = z[..., 0] if z.ndim == 3 else z
    H, W = z.shape; s = H/1920; rg = np.random.default_rng(900+J['f']); cx, cy, cz = J['core']; ty = 18/J['lens']; yy, xx = np.mgrid[0:1:H*1j, 0:1:W*1j].astype('f4')
    h0 = gf((np.abs(idx-1) < .3).astype('f4'), max(1.1, 3.2*s)); hero = h0 > .42; soft = np.clip((h0-.18)/.5, 0, 1)[..., None]; soft = soft*soft*(3-2*soft); y = np.minimum(y, 30)
    if J['aura'] > 0 and cz > 1:                                    # flames that stream away from the flight, behind him and over the edges of the cloth
        unit = 1/(cz*ty); d = (distance_transform_edt(~hero)-distance_transform_edt(hero))/H*2/unit if hero.any() else np.hypot((xx*2-1-cx)*W/H, (1-yy*2-cy))/unit-2.2; d = gf(d.astype('f4'), 2.5*s); au = J['aura']
        u = dict(aspect=W/H, unit=unit, time=J['t']*1.9, coreP=(.9 if J['chest'] < -.15 else 0.)*au, aura=au, cover=.10*au, low=3.2, grow=.62+.42*au, calm=.4, change=0., beam=0., streamK=0., burstK=0., ringK=0., ringBK=0., core=(cx, cy), feet=(cx, cy), flow=tuple(J['flow']), closeup=0)
        vis = gf(((z > cz-6)|hero).astype('f4'), 2*s)[..., None]; f0 = run(W, H, dict(u, layer=0), d)*vis; f1 = run(W, H, dict(u, layer=1), d)*vis; fx, fy = J['flow'][0], -J['flow'][1]; U_ = unit*H/2; n_ = 14; f0 = sum(np.roll(gf(f0, (1.1*s+.5, 1.1*s+.5, 0)), (int(round(fy*U_*1.5*(i/n_)**1.3)), int(round(fx*U_*1.5*(i/n_)**1.3))), (0, 1))*(1-i/n_)**1.1 for i in range(n_))/6.2; small = np.clip(unit*H/2/26, .35, 1); y = y+(f0*(1-soft*.99)*.80+f1*.20)*np.clip(.050/unit, .30, 1.)
    # rain: near streaks long and soft, far ones fine; they fan out from where the camera flies
    a_ = rg.normal()*.03; L = np.zeros((H, W), 'f4')
    for k, (n_, ln, w, st) in enumerate(((420, 60, 1, .055), (110, 140, 2, .045), (18, 300, 4, .03))):
        im = Image.new('L', (W, H)); D = ImageDraw.Draw(im)
        for _ in range(n_): p = rg.random(2)*(W, H); v = (p-(W*.5, H*.42))/(H*.5); q = rg.uniform(.6, 1.3)*ln*s; D.line([*p, p[0]+(v[0]*.8+.12+a_)*q, p[1]+(v[1]*.8+.75)*q], fill=int(rg.uniform(60, 255)), width=max(1, round(w*s)))
        L += gf(np.asarray(im).astype('f4')/255, (.5+k*1.3)*s)*st
    y = y+L[..., None]*np.array([.55, .70, .90], 'f4')*(1+1.5*J['flash']); y = y*float(os.environ.get('EV', 1.15)); hot = np.minimum(np.maximum(y-.7, 0), 8); y = y+sum(w*np.stack([gf(hot[..., i], q*s) for i in range(3)], -1) for w, q in ((.10, 5), (.07, 20), (.05, 70)))
    Y = (y@np.array([.2126, .7152, .0722], 'f4'))[..., None]; t = aces(y)*.65+y*(aces(Y)/(Y+1e-5))*.35; c = np.clip(t, 0, 1)**(1/2.2); g_ = (c@np.array([.30, .59, .11], 'f4'))[..., None]; c = g_+(c-g_)*.92; g2 = g_[..., 0]; c = c+((g2-gf(g2, 16*s))*.16+(g2-gf(g2, 1.2*s))*.25)[..., None]
    c = c+.34*(c-.42)*np.clip(1-np.abs(c-.42)*1.2, 0, 1); vx, vy = xx*2-1, yy*2-1; c = c*(1-.32*np.clip(vx**2*.5+vy**2*.7-.2, 0, 1))[..., None]; gr = gf(rg.normal(size=(H, W)).astype('f4'), .7); c = c+(gr/gr.std()*.014)[..., None]
    if J.get('imp'):                                                # one frame of flat ink on the two biggest hits
        l = gf(c@np.array([.30, .59, .11], 'f4'), 1.2*s); M_ = lambda q, b=1.: np.clip(gf((np.abs(idx-q) < .3).astype('f4'), b*s+.4)*1.8-.4, 0, 1)[..., None]; dr, chn, hr = M_(2), M_(3), M_(1, 1.5); ink, pap = np.array([.012, .020, .035]), np.array([.80, .91, 1.])
        lines = np.clip((l-np.percentile(l[dr[..., 0] > .5], 86))*16+.5, 0, 1)[..., None] if (dr > .5).any() else 0*dr; back = np.clip((gf(l, 6*s)-.30)*14+.5, 0, 1)[..., None]
        c = ink*(1-back)+pap*back; c = c*(1-dr)+(ink*(1-lines)+pap*lines)*dr; halo = np.clip(gf(chn[..., 0]+hr[..., 0], 7*s)*4, 0, 1)[..., None]; c = c*(1-halo)+ink*halo; c = c*(1-chn)+np.array([.35, .75, 1.])*chn; c = c*(1-hr)+np.array([.20, .52, 1.])*hr
    Image.fromarray((np.clip(c, 0, 1)*255+.5).astype('u1')).save(O+'/'+tag+'.png', compress_level=1)
if __name__ == '__main__':
    n, k = [int(x) for x in os.environ.get('PART', '1,0').split(',')]; F_ = [f for f in sorted(glob.glob(I+'/[0-9][0-9][0-9].exr'))[k::n] if not os.path.exists(O+'/'+os.path.basename(f)[:3]+'.png')]; [one(f) for f in F_]; print('finished', len(F_))
