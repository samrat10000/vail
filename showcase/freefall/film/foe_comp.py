"""foe_comp.py DIR OUT.png : lays the aura (same shader as Veil's, own colour) round an enemy, then hands over to the poster grade"""
import sys, json, os, subprocess, numpy as np, moderngl, OpenEXR
from pathlib import Path; from scipy.ndimage import gaussian_filter as gf, distance_transform_edt
src = (Path(__file__).resolve().parents[2]/'hunt/film/ccomp.py').read_text(encoding='utf8'); I, O_ = sys.argv[1], sys.argv[2]; sys.argv[2] = I
g = {'__name__': 'x', '__file__': str(Path(__file__).resolve().parents[2]/'hunt/film/ccomp.py')}; exec(compile(src, 'ccomp', 'exec'), g); run = g['run']
J = json.load(open(I+'/out.json')); ch = OpenEXR.File(I+'/out.exr', separate_channels=True).channels(); f = lambda e: next(v.pixels for k, v in ch.items() if k.endswith(e)).astype('f4'); y = np.nan_to_num(np.stack([f('Combined.'+q) for q in 'RGB'], -1)); idx = next(v.pixels for k, v in ch.items() if 'Index' in k).astype('f4'); z = next(v.pixels for k, v in ch.items() if 'epth' in k).astype('f4'); z = z[..., 0] if z.ndim == 3 else z
H, W = z.shape; s = H/1920; cx, cy, cz = J['core']; unit = 1/(cz*18/J['lens']); h0 = gf((np.abs(idx-1) < .3).astype('f4'), 2*s); hero = h0 > .42; soft = np.clip((h0-.18)/.5, 0, 1)[..., None]; soft = soft*soft*(3-2*soft); d = (distance_transform_edt(~hero)-distance_transform_edt(hero))/H*2/unit; d = gf(d.astype('f4'), 2.5*s); au = J['amt']; vis = gf(((z > cz-3)|hero).astype('f4'), 1.5*s)[..., None]
fall = np.exp(-np.maximum(d, 0)/2.1)[..., None]
u = dict(aspect=W/H, unit=unit, time=float(os.environ.get('AT', 9.3)), coreP=0., aura=au, cover=.05*au, low=3.2, grow=.50, calm=.35, change=0., beam=0., streamK=0., burstK=0., ringK=0., ringBK=0., core=(cx, cy), feet=(cx, cy), flow=(.10, 1.), closeup=0)
a0, a1 = run(W, H, dict(u, layer=0), d)*vis, run(W, H, dict(u, layer=1), d)*vis; c = np.array(J['col'], 'f4'); tint = lambda a: np.clip(a[..., 2:], 0, 4)**1.55*c*.62+np.clip(a[..., :1], 0, 4)**1.6*np.array([.9, .38, .16], 'f4')*.9; y = y+tint(a0)*(1-soft)*fall+tint(a1)*.22
OpenEXR.File({'type': OpenEXR.scanlineimage}, {'RGB': y.astype('f4')}).write(I+'/lit.exr')
subprocess.run([sys.executable, str(Path(__file__).resolve().parents[3]/'social/pinterest/night/grade.py'), I+'/lit.exr', O_, os.environ.get('EV', '1.0'), 'bloom=.8', 'sat=1.06', 'con=.3', 'grain=.8'], check=True)
