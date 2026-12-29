"""python srgrade.py EXRDIR OUTDIR   night grade of every finished frame. PART=n,k shares the work"""
import sys, os
from pathlib import Path
ME = Path(__file__).resolve().parent; ENG = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine'); args = sys.argv[1:]; os.makedirs(args[1], exist_ok=True)
sys.path = [p for p in sys.path if Path(p or '.').resolve() != ME]; sys.argv = ['comp.py', args[0], args[1]]; sys.path.insert(0, str(ENG/'moonfall/film')); import comp; from comp import *
src = (ENG/'skybreak/film/finish.py').read_text(encoding='utf8'); exec(src[src.index('def develop'):src.index('def storm_bolts')]); import json as js_; from scipy.ndimage import maximum_filter
import importlib.util as iu_, math as mt_; from scipy.ndimage import distance_transform_edt as edt, binary_closing; CC = ME.parents[1]/'hunt/film/ccomp.py'; AU_ = None
def aura(img, z, idx, J):
    """the same blue flame as in THE HUNT, behind him and a little over the edges of the cloth"""
    global AU_
    if AU_ is None: sp_ = iu_.spec_from_file_location('ccomp', CC); AU_ = iu_.module_from_spec(sp_); sp_.loader.exec_module(AU_)
    H, W = z.shape; s = H/1920; cx, cy, cz = J['core']; au = J['aura']; gf = gaussian_filter; m0 = np.abs(idx-1) < .3; q_ = max(2, round(11*s)); yy_, xx_ = np.mgrid[-q_:q_+1, -q_:q_+1]; m0 = m0|(binary_closing(np.pad(m0, q_, 'edge'), xx_**2+yy_**2 <= q_*q_)[q_:-q_, q_:-q_]&~(np.abs(idx-3) < .3)); h0 = gf(m0.astype('f4'), max(.8, 2.2*s)); hero = h0 > .42      # rain in front of him must not punch holes
    if au <= .01 or cz < 1 or not hero.any(): return img
    soft = np.clip((h0-.18)/.5, 0, 1)[..., None]; soft = soft*soft*(3-2*soft); unit = 1/(cz*mt_.tan(mt_.radians(J['fov']/2))); d = gf(((edt(~hero)-edt(hero))/H*2/unit).astype('f4'), 2.5*s)
    u = dict(aspect=W/H, unit=unit, time=J['t']*1.9, coreP=(.6 if J['chest'] < -.15 else 0.)*au, aura=au, cover=.06*au, low=3.2, grow=.40+.30*au, calm=.4, change=0., beam=0., streamK=0., burstK=0., ringK=0., ringBK=0., core=(cx, cy), feet=(cx, cy), flow=tuple(J['flow']), closeup=0)
    vis = gf(((z > cz-1.6)|hero).astype('f4'), 2*s)[..., None]; f0, f1 = (AU_.run(W, H, dict(u, layer=i), d)*vis for i in (0, 1)); fx, fy = J['flow'][0], -J['flow'][1]; U_ = unit*H/2; n = 12
    f0 = sum(np.roll(gf(f0, (1.1*s+.5, 1.1*s+.5, 0)), (int(round(fy*U_*.9*(i/n)**1.3)), int(round(fx*U_*.9*(i/n)**1.3))), (0, 1))*(1-i/n)**1.1 for i in range(n))/5.4
    REACH = float(os.environ.get('REACH', 1.3)); near = np.exp(-np.maximum(d, 0)/REACH)[..., None]; f0 = np.maximum(f0-float(os.environ.get('CUT', .30)), 0)*(.12+.88*near); f1 = f1*near       # flames stay on him: no haze over the street
    return img+(f0*(1-soft*.99)*.80+f1*.20)*np.clip(.050/unit, .22, 1.)*float(os.environ.get('AUK', 1.2))
n_, k_ = map(int, os.environ.get('PART', '1,0').split(','))
for f in sorted(Path(args[0]).glob('[0-9][0-9][0-9].exr'))[k_::n_]:
    if (OUT/f'{f.stem}.png').exists(): continue
    rgba, dep, idx = load(f.stem); dep = maximum_filter(dep, size=max(3, int(dep.shape[0]*.012))); img = np.nan_to_num(rgba[..., :3]).clip(0, 300); H, W = dep.shape; hz = (1-np.exp(-np.maximum(0, np.minimum(dep, 80.)-6)*.013))[..., None]; glow_ = gaussian_filter(np.minimum(img, 6), (H*.07, H*.07, 0)); img = img*(1-hz*.6)+(np.array([.016, .034, .050], 'f4')+glow_*.55)*hz
    J = js_.loads(f.with_suffix('.json').read_text()); img = aura(img, dep, idx, J) if 'aura' in J else img
    Image.fromarray(develop(img, int(f.stem), J['ev'])).save(OUT/f'{f.stem}.png')
print('finished')
