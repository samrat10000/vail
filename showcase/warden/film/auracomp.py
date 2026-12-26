# auracomp.py RAWDIR OUT.mp4|OUT.jpg [frame]   adds the aura to the frames of one shot (png picture, exr depth and index, json numbers)
import sys, os, json, glob, subprocess, numpy as np, moderngl, OpenEXR
from PIL import Image; from scipy.ndimage import gaussian_filter, distance_transform_edt, median_filter, map_coordinates
H_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H_); import power; RAW, OUT = sys.argv[1], sys.argv[2]
ctx = moderngl.create_standalone_context(); ctx.disable(moderngl.BLEND); V = '#version 330\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'; P = ctx.program(vertex_shader=V, fragment_shader=open(H_+'/aura.frag').read()); quad = ctx.vertex_array(P, [(ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()), '2f', 'p')])
n3 = np.load(H_+'/../../moonfall/film/tex/noise3.npy'); n3 = np.stack([gaussian_filter(n3[..., i].astype('f4')/255, .45, mode='wrap') for i in range(4)], -1); m_ = n3.mean((0, 1, 2)); n3 = (.5*0+m_+(n3-m_)*1.12).clip(0, 1); T3 = ctx.texture3d((128,)*3, 4, n3.astype('f4').tobytes(), dtype='f4'); T3.build_mipmaps(); T3.filter = (moderngl.LINEAR_MIPMAP_LINEAR, moderngl.LINEAR); T3.repeat_x = T3.repeat_y = T3.repeat_z = True
def tex(a): a = np.ascontiguousarray(a[::-1].astype('f4')); t = ctx.texture((a.shape[1], a.shape[0]), 1 if a.ndim == 2 else a.shape[2], a.tobytes(), dtype='f4'); t.repeat_x = t.repeat_y = False; return t
FB = {}; A_ = np.array([.62, .82, 1.15], 'f4'); INK = 1/24.
NZ = [gaussian_filter(np.random.default_rng(i).random((256, 256)).astype('f4'), 5, mode='wrap') for i in (1, 2)]; NZ = [(z-z.min())/np.ptp(z) for z in NZ]
def nz2(W, H, t):
    y, x = np.mgrid[0:H, 0:W]; k = 432/H*1.1; i = lambda v: (v.astype(int)) % 256; f = lambda z, u, v: map_coordinates(z, [v % 256, u % 256], order=1, mode='wrap'); return np.stack([f(z, x*k, y*k+t*150) for z in NZ], -1)
def run(sz, uni, tx):
    if sz not in FB: t = ctx.texture(sz, 4, dtype='f4'); FB[sz] = (t, ctx.framebuffer([t]))
    t, fb = FB[sz]; fb.use(); T3.use(0); P['N3'].value = 0
    for i, (k, v) in enumerate(tx.items()):
        v.use(i+1)
        if k in P: P[k].value = i+1
    for k, v in uni.items():
        if k in P: P[k].value = v
    quad.render(); return np.frombuffer(t.read(), 'f4').reshape(sz[1], sz[0], 4)[::-1, :, :3].copy()
def field(m, k, H, unit, smooth=1.2):
    s = m[::k, ::k]
    if not s.any(): return np.full(m.shape, 99, 'f4')
    f = (distance_transform_edt(~s)-distance_transform_edt(s))*k/H*2/unit; f = gaussian_filter(f.astype('f4'), smooth*H/432/(k/2)); return np.asarray(Image.fromarray(f).resize((m.shape[1], m.shape[0]), Image.BICUBIC))
def stream(S, W, H, dep):
    w, h = W//4, H//4; y, x = np.mgrid[1:-1:h*1j, -1:1:w*1j]; a = W/H; S = np.array([p for p in S if p[2] > .1], float)
    if len(S) < 3: return np.stack([np.full((H, W), 99., 'f4')]+[np.zeros((H, W), 'f4')]*3, -1)
    n0 = len(S); k = 72; o = np.linspace(0, n0-1, k); S = np.stack([gaussian_filter(np.interp(o, np.arange(n0), S[:, i]), 2.2, mode='nearest') for i in range(4)], -1); T_ = np.gradient(S[:, :2]*(a, 1), axis=0); T_ /= np.hypot(*T_.T)[:, None]+1e-9
    vx = x[..., None]*a-S[:, 0]*a; vy = y[..., None]-S[:, 1]; d2 = np.hypot(vx, vy)/S[:, 3]; best = d2.min(-1); w_ = np.exp(-(d2**2-best[..., None]**2)*5.); w_ /= w_.sum(-1, keepdims=True); U = (w_*o/(n0-1)).sum(-1); side = (w_*(vx*T_[:, 1]-vy*T_[:, 0])/S[:, 3]).sum(-1); SG = np.tanh(side*6); Z = (w_*S[:, 2]).sum(-1)
    up = lambda z: np.asarray(Image.fromarray(z.astype('f4')).resize((W, H), Image.BICUBIC)); vis = up(Z)*.97 < dep; return np.stack([up(best*SG), up(U), np.ones((H, W)), vis*1.], -1)
def plain(img, J, tag):
    """a shot without the aura: only the lights of the world and the bent space"""
    H, W = img.shape[:2]; c = OpenEXR.File('%s/x%s.exr' % (RAW, tag), separate_channels=True).channels(); dep = next(v.pixels for k, v in c.items() if 'depth' in k).astype('f4'); x = power.lights(J, W, H, dep); hot = np.maximum(img-.72, 0)*1.5+np.minimum(x, 1.6)*.35; ry = J.get('rays', 0)
    if ry: x = x+power.rays(hot, J, W, H, 1.1*ry)
    return power.warp(1-(1-img)*np.exp(-np.maximum(x, 0)*1.15), J, W, H)
def frame(tag):
    J = json.load(open('%s/%s.json' % (RAW, tag))); img = np.asarray(Image.open('%s/%s.png' % (RAW, tag)).convert('RGB')).astype('f4')/255; H, W = img.shape[:2]
    if not (J.get('aura') or J.get('gaura') or J.get('beam') or J.get('ringK') or J.get('coreP') or J.get('streamK') or J.get('burstK') or J.get('bolts') or J.get('cracks') or J.get('emb') or J.get('hitE', -1) >= 0): return plain(img, J, tag) if J.get('ev') or J.get('rays') else img
    c = OpenEXR.File('%s/x%s.exr' % (RAW, tag), separate_channels=True).channels(); g = lambda s: next(v.pixels for k, v in c.items() if s in k).astype('f4'); dep, idx = g('depth'), g('index'); fx0 = np.zeros((H, W, 3), 'f4'); fx1 = fx0.copy(); a = W/H
    m = (idx > .5) & (idx < 1.5); soft = gaussian_filter(m.astype('f4'), .85)[..., None]; blk = J['blk']; core = J.get('core_s', [0, 0, 5]); unit = blk/(core[2]*J['ty']); feet = J.get('feet_s', core)
    base = dict(aspect=a, unit=unit, time=J['time'], coreP=J.get('coreP', 0.), aura=J.get('aura', 0.), cover=J.get('cover', 0.), low=J.get('low', 3.4), beam=J.get('beam', 0.), beamw=J.get('beamw', 1.), ringR=J.get('ringR', 1.), ringK=J.get('ringK', 0.), change=J.get('change', 0.), streamK=J.get('streamK', 0.), strmT=J.get('strmT', 1.), calm=J.get('calm', 0.), grow=J.get('grow', 1.), core=tuple(core[:2]), feet=tuple(feet[:2]), flow=tuple(J.get('flow', (0, 1))), closeup=int(J.get('closeup', 0)), burstK=J.get('burstK', 0.), burstP=tuple(J.get('burstP_s', (0, 0))[:2]), burstU=60./(max(1, J.get('burstP_s', (0, 0, 1000))[2])*J['ty']), ringBK=J.get('ringBK', 0.), ringBP=tuple(J.get('ringP_s', (0, 0))[:2]), ringBR=J.get('ringBR', 0.)/100, ringBU=100./(max(1, J.get('ringP_s', (0, 0, 1000))[2])*J['ty']))
    fld = field(m, 2 if H < 1000 else 4, H, unit); t = dict(Far=tex(fld))
    if base['change']:
        y, x = np.mgrid[1:-1:H*1j, -1:1:W*1j]; X = np.array(J['eye'])+dep[..., None]*(x[..., None]*J['tx']*np.array(J['R'])+y[..., None]*J['ty']*np.array(J['U'])+np.array(J['F'])); b = ((X-np.array(J['O']))@np.array(J['A'])-J['T'])/blk; t['Body'] = tex(np.where(m, b, 99))
    if base['streamK']: t['Str'] = tex(stream(J['stream_s'], W, H, dep))
    vis = np.clip((dep-core[2]+2.6)/1.9, 0, 1).astype('f4')[..., None]; vis = gaussian_filter(vis*vis*(3-2*vis), (.7, .7, 0))   # fades over the floor instead of stopping at a line
    fx0 += run((W, H), dict(base, layer=0, burstK=0., ringBK=0.), t)*vis; fx1 += run((W, H), dict(base, layer=1), t)*np.maximum(vis, soft)
    if base['burstK'] or base['ringBK']: fx0 += run((W, H), dict(base, layer=0, aura=0., beam=0., ringK=0., streamK=0.), t)*gaussian_filter((dep > 900).astype('f4')[..., None], (.7, .7, 0))

    if J.get('gaura'):
        gm = median_filter((idx > 4.5) & (idx < 5.5), 5); gs = gaussian_filter(gm.astype('f4'), 1.5*H/432)[..., None]; gc = J['gcore_s']; gu = J.get('gblk', 150.)/(gc[2]*J['ty']); z = dict(base, unit=gu, core=tuple(gc[:2]), aura=J['gaura'], cover=0., change=0., streamK=0., beam=0., ringK=0., coreP=0., burstK=0., ringBK=0., low=2.5, flow=(0, 1), closeup=0, calm=-.35, grow=J.get('ggrow', .8)); gt = dict(Far=tex(field(gm, 2, H, gu, 2.6))); gv = (dep > gc[2]*.72).astype('f4')[..., None]; gv = gaussian_filter(gv, (1.4*H/432, 1.4*H/432, 0)); fx0 += run((W, H), dict(z, layer=0), gt)*gv*(1-.86*gs); fx0 += run((W, H), dict(z, layer=1), gt)*gv
    sat_ = lambda f: np.maximum(0, f.mean(-1, keepdims=True)+(f-f.mean(-1, keepdims=True))*1.45); lin = lambda f: lin0(sat_(f)); lin0 = lambda f: (1-np.exp(-.95*(f+(f.max(-1, keepdims=True)-f)*np.clip((f.max(-1, keepdims=True)-1.6)/5., 0, .6))))**(1/2.2)
    def bloom(f): h = np.maximum(f-1.0, 0); k = H/432; return f+gaussian_filter(h, (3*k, 3*k, 0))*.30+gaussian_filter(h, (14*k, 14*k, 0))*.30
    toe = lambda f, k: f*(lambda l: l/(l+k))(f.max(-1, keepdims=True)+1e-6); fx0, fx1 = toe(fx0, .16), toe(fx1, .16)
    fx0, fx1 = bloom(fx0*(.55+.45*np.clip(fx0.max(-1, keepdims=True)*1.6, 0, 1))), bloom(fx1); img = img*(1-J.get('dim', 0)*(1-.12*soft)); img = 1-(1-img)*(1-lin(fx0)*(1-soft*.97)); img = 1-(1-img)*(1-lin(fx1)); fl = J.get('flash', 0); img = img+(np.array([.80, .91, 1.], 'f4')-img)*np.minimum(fl, .8)*(img.mean(-1, keepdims=True)*.6+.4)
    if J.get('dark'): img = img*(1-J['dark'])
    if os.environ.get('CLEAN'): return np.asarray(Image.open('%s/%s.png' % (RAW, tag)).convert('RGB')).astype('f4')/255
    x_ = power.lights(J, W, H, dep)*(1-.72*soft); ry = J.get('rays', 0)
    if x_.any() or ry: hot = np.maximum(lin(fx0)-.62, 0)*1.3+np.minimum(x_, 1.6)*.35; x_ = x_+(power.rays(hot, J, W, H, 1.0*ry)*A_*(1-.88*soft) if ry else 0); img = 1-(1-np.clip(img, 0, 1))*np.exp(-np.maximum(x_, 0)*1.15)
    img = power.bend(img, J, W, H, fld if m.any() else None, nz2(W, H, J['time']))
    img = power.warp(img, J, W, H)
    t = J.get('hitE', -1)
    if J.get('ink') and 0 <= t < 2*INK: img = power.impact(img, J, W, H, m, t >= INK)
    return img
if __name__ == '__main__':
    if os.environ.get('RB') == '1' and not os.environ.get('CLEAN'): import grade5; frame0 = frame; frame = lambda tag: grade5.grade(frame0(tag), json.load(open('%s/%s.json' % (RAW, tag)))['time'])
    F = sorted(os.path.basename(f)[:-5] for f in glob.glob(RAW+'/*.json')); u8 = lambda a: (np.clip(a, 0, 1)*255+.5).astype('u1')
    if OUT.endswith('.jpg'): Image.fromarray(u8(frame(sys.argv[3] if len(sys.argv) > 3 else F[0]))).save(OUT, quality=92)
    else:
        a = frame(F[0]); fps = sys.argv[3] if len(sys.argv) > 3 else '12'; p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (a.shape[1], a.shape[0]), '-r', fps, '-i', '-', '-c:v', 'libx264', '-crf', '14', '-pix_fmt', 'yuv420p', OUT+'.part.mp4'], stdin=subprocess.PIPE)
        for f in F: p.stdin.write(u8(frame(f)).tobytes())
        p.stdin.close(); p.wait(); os.replace(OUT+'.part.mp4', OUT)
    print('aura', OUT)
