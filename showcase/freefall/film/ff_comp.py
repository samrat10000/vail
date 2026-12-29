"""ff_comp.py DIR OUT.png : sky behind (SKYBREAK's volumetric clouds), one aura per fighter in his own colour, film grade"""
import sys, os, json, subprocess, numpy as np, OpenEXR
from pathlib import Path; from scipy.ndimage import gaussian_filter as gf, distance_transform_edt, zoom, minimum_filter
SC = Path(__file__).resolve().parents[2]; src = (SC/'hunt/film/ccomp.py').read_text(encoding='utf8'); I, O_ = sys.argv[1], sys.argv[2]; sys.argv[2] = I; g = {'__name__': 'x', '__file__': str(SC/'hunt/film/ccomp.py')}; exec(compile(src, 'ccomp', 'exec'), g); run, ctx, T3, quad = g['run'], g['ctx'], g['T3'], g['quad']; import moderngl
import runpy, glob, time
PROG = {}
def one(js, ex, outp, lit):
    global dummy
    J = json.load(open(js)); ch = OpenEXR.File(ex, separate_channels=True).channels(); f = lambda e: next(v.pixels for k, v in ch.items() if k.endswith(e)).astype('f4'); y = np.minimum(np.nan_to_num(np.stack([f('Combined.'+q) for q in 'RGB'], -1)), 40); idx = next(v.pixels for k, v in ch.items() if 'Index' in k).astype('f4'); z = next(v.pixels for k, v in ch.items() if 'epth' in k).astype('f4'); z = z[..., 0] if z.ndim == 3 else z; H, W = z.shape; s = H/1920
    if J.get('sky'):
        K = J['sky']; al = f('Combined.A')[..., None]; vs = '#version 330\nin vec2 p;out vec2 uv;void main(){uv=p*.5+.5;gl_Position=vec4(p,0,1);}'; P = PROG.get('p') or PROG.setdefault('p', ctx.program(vertex_shader=vs, fragment_shader=(SC/'skybreak/film/day.frag').read_text(encoding='utf8').replace('60.*smoothstep(.99985', ('0.' if K.get('moon') else '60.')+'*smoothstep(.99985'))); q = ctx.vertex_array(P, [(ctx.buffer(np.array([-1, -1, 3, -1, -1, 3], 'f4').tobytes()), '2f', 'p')]); ty = 18/J['lens']; tx = ty*W/H
        def tex(a): a = np.ascontiguousarray(a[::-1].astype('f4')); t = ctx.texture((a.shape[1], a.shape[0]), 1 if a.ndim == 2 else 3, a.tobytes(), dtype='f4'); t.repeat_x = t.repeat_y = False; return t
        sun = np.array(K['sun'], float); sun /= np.linalg.norm(sun); u = dict(eye=tuple(J['eye']), R=tuple(J['R']), U=tuple(J['U']), F=tuple(J['F']), sun=tuple(sun), off=(*map(float, K['off']), 0.), dir=(0., 1., 0.), tanF=(tx, ty), time=3.+J.get('t', 0) % 100, cover=float(K['cover']), hole=float(K.get('hole', 0)), hc=(0., 0., 0.), hr=100., steps=420, alt=float(K['alt']), storm=float(K['storm']), flash=float(K['flash']), cs=1., Mr=1., M=(0., 0., -9e5), Md=(0., 0., 1.), H0=(0., 0., 0.), H1=(0., 0., 0.), phase=float(K.get('phase', 300)), rg=(0., 0., 1., 0.), rip=1., tun=0., gold=0., tt=0., sm=0, cone=0., wisp=0., trail=0., spray=0., fire=0., spin=0.)
        zz = np.where(al[..., 0] > .004, minimum_filter(np.where(al[..., 0] > .5, z, 1e6), 3), 1e6); T3.use(0); D_ = tex(np.minimum(zz, 1e6)); D_.use(1); B = tex(np.zeros((4, 4, 3))); B.use(2); [P.__getitem__(n).__setattr__('value', v) for n, v in (('N3', 0), ('Depth', 1), ('Bolt', 2)) if n in P]; t = ctx.texture((W, H), 4, dtype='f4'); fb = ctx.framebuffer([t]); fb.use(); [setattr(P[k], 'value', v) for k, v in u.items() if k in P]; out = []
        for fr in (0, 1):
            acc = 0
            for j in ((-.25, -.12, .0), (.25, .12, .5), (.12, -.25, .25), (-.12, .25, .75)):
                for n, v in (('front', fr), ('J', j)):
                    if n in P: P[n].value = v
                ctx.enable_direct(0x0C11)
                for yy in range(0, H, 48): fb.scissor = (0, yy, W, min(48, H-yy)); q.render(); ctx.finish()
                fb.scissor = None; acc = acc+np.frombuffer(t.read(), 'f4').reshape(H, W, 4)[::-1].copy()
            out.append(acc/4)
        [x.release() for x in (fb, t, D_, B, q)]
        back = out[0][..., :3]; fr = out[1]; dark = K.get('dark', .55 if K['storm'] else 1.); y = back*dark*(1-al)+y*fr[..., 3:4]+fr[..., :3]*al*dark
    if J.get('haze'):                                                             # city air: warm glow low, deep blue high, thickening with distance
        K, lo, hi, amt = J['haze']; tt = 18/J['lens']; yy, xx = np.mgrid[0:H, 0:W]; d_ = np.array(J['F'])+((xx+.5)/W*2-1)[..., None]*tt*W/H*np.array(J['R'])+(1-(yy+.5)/H*2)[..., None]*tt*np.array(J['U']); dz = d_[..., 2]/np.linalg.norm(d_, axis=-1); t = np.exp(-np.clip(dz, 0, 1)*3.2)[..., None]; A = np.array(hi)*(1-t)+np.array(lo)*t; f_ = 1-np.exp(-np.minimum(z, 4000)/K); f_ = f_*(al[..., 0]+(1-al[..., 0])*J.get('hs', .3)) if J.get('sky') else f_; y = y*(1-f_[..., None]*amt)+A*f_[..., None]
    ty = 18/J['lens']; COL = {'1': None, '2': (1.10, .50, .12), '3': (1.25, .075, .018)}
    for n, au in J['amt'].items():
        if n not in J['core']: continue
        cx, cy, cz = J['core'][n]; h0 = gf((np.abs(idx-int(n)) < .3).astype('f4'), max(.8, 2*s)); hero = h0 > .42
        if not hero.any(): continue
        unit = 1/(max(cz, 1.)*ty); soft = np.clip((h0-.18)/.5, 0, 1)[..., None]; soft = soft*soft*(3-2*soft); d = gf(((distance_transform_edt(~hero)-distance_transform_edt(hero))/H*2/unit).astype('f4'), 2.5*s); zn = np.median(z[hero]); vis = gf(((z > zn*.93)|hero).astype('f4'), 1.5*s)[..., None]; fx = np.array(J['flow'], float); fx /= np.linalg.norm(fx)
        u = dict(aspect=W/H, unit=unit, time=9.3+2*int(n)+J.get('t', 0) % 100, coreP=0., aura=float(au), cover=.05*au, low=3.2, grow=.55, calm=.35, change=0., beam=0., streamK=0., burstK=0., ringK=0., ringBK=0., core=(cx, cy), feet=(cx, cy), flow=tuple(fx), closeup=0); fall = np.exp(-np.maximum(d, 0)/2.)[..., None]; a0, a1 = run(W, H, dict(u, layer=0), d)*vis, run(W, H, dict(u, layer=1), d)*vis
        if COL[n] is None: t_ = lambda a: np.clip(a, 0, 5)**1.25*.75
        else: c = np.array(COL[n], 'f4'); t_ = lambda a: np.clip(a[..., 2:], 0, 4)**1.55*c*.62+np.clip(a[..., :1], 0, 4)**1.6*np.array([.9, .38, .16], 'f4')*.9
        y = y+t_(a0)*(1-soft)*fall*.85+t_(a1)*(1-soft)*.22
    if J.get('ink'):                                                                # one frame of flat ink at the biggest blow
            q_ = (y@np.array([.3, .6, .1], 'f4')); m = gf(q_, 1.5*s); y = np.where((m > .16)[..., None], np.array([1.1, .10, .03], 'f4')*2.2, .004)*(1-.0*q_[..., None]); y = np.where((q_ > 1.6)[..., None], 6., y)
    OpenEXR.File({'type': OpenEXR.scanlineimage}, {'RGB': y.astype('f4')}).write(lit); a_ = sys.argv; sys.argv = ['grade.py', lit, outp, str(float(os.environ.get('EV', 1))*J['ev']*1.15), 'bloom=.9', 'sat=1.04', 'con=.3', 'grain=.8']+J['grade']; runpy.run_path(str(SC.parent/'social/pinterest/night/grade.py')); sys.argv = a_; os.remove(lit)

if __name__ == '__main__' and not os.path.isdir(O_): one(I+'/pos.json', I+'/out.exr', O_, I+'/lit.exr')
elif __name__ == '__main__':                                                      # follow a render: finish every frame as it arrives, then drop the raw file
    n, k = [int(x) for x in os.environ.get('PART', '1,0').split(',')]; quiet = 0
    while True:
        fs = [f for f in sorted(glob.glob(I+'/[0-9][0-9][0-9][0-9].exr')) if int(os.path.basename(f)[:4]) % n == k and os.path.exists(f[:-4]+'.json')]
        if not fs:
            if os.path.exists(I+'/ALL') or os.environ.get('ONCE'): break
            time.sleep(2); continue
        for f in fs:
            b = os.path.basename(f)[:4]; one(f[:-4]+'.json', f, O_+'/%s.png' % b, I+'/lit%d.exr' % k)
            if not os.environ.get('KEEPRAW'): os.remove(f)
