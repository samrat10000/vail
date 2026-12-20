"""Golden hour grade. python grade.py EXRDIR OUTDIR SHOT...   warm air toward the sun, black and white for the kill with only red left, then the film look"""
import sys, os, json
from pathlib import Path
ME = Path(__file__).resolve().parent; ENG = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine'); args = sys.argv[1:]
import importlib.util; sp = importlib.util.spec_from_file_location('zeroshots', ME/'shots.py'); sh_ = importlib.util.module_from_spec(sp); sp.loader.exec_module(sh_)
sys.path = [p for p in sys.path if Path(p or '.').resolve() != ME]; sys.argv = ['comp.py', args[0], args[1]]; sys.path.insert(0, str(ENG/'moonfall/film')); import comp; from comp import *
src = (ENG/'skybreak/film/finish.py').read_text(encoding='utf8'); exec(src[src.index('def develop'):src.index('def storm_bolts')])
for w in args[2:]:
    n = int(w); s = sh_.S[n]; tag = f'{n:02}'; rgba, dep, idx = load(tag); img = np.nan_to_num(rgba[..., :3]).clip(0, 300); H, W = dep.shape; J = json.loads((EX/f'{tag}.json').read_text()); C = np.array(J['cam']); ty = np.tan(np.radians(J['fov'])/2); tx = ty*W/H
    yy, xx = np.mgrid[0:H, 0:W].astype('f4'); D = np.stack([((xx+.5)/W*2-1)*tx, (1-(yy+.5)/H*2)*ty, -np.ones_like(xx)], -1); D /= np.linalg.norm(D, axis=-1, keepdims=True); D = D@C[:3, :3].T; mu = np.clip(D@np.array(J['sun']), 0, 1)[..., None]; far = dep > 1000
    dep = np.where(far, 0, np.minimum(dep, 260)); hz = (1-np.exp(-np.maximum(0, dep-8)*.0045))[..., None]; hz = gaussian_filter(hz, (H/1300, H/1300, 0)); air = np.array([.46, .315, .225], 'f4')*(.55+1.3*mu**5)+np.array([.10, .14, .20], 'f4')*(1-mu); img = img*(1-hz*.9)+air*hz
    img = img+np.array([1., .60, .28], 'f4')*(.15*mu**16)                                                                                          # the sun in the air and in the lens
    if s.get('mono'):
        k = s['mono']; r, g, b = img[..., 0], img[..., 1], img[..., 2]; red = np.clip((.30-np.maximum(g, b)/(r+1e-4))/.14, 0, 1)*np.clip((r-.015)/.03, 0, 1); red = gaussian_filter(red, H/1400); y = (img@np.array([.35, .5, .15], 'f4')); y = np.where(y > .18, .18*(y/.18)**1.25, .18*(y/.18)**1.35)
        img = np.repeat(y[..., None], 3, -1)*(1-red[..., None])*k+img*(1-k*(1-red[..., None])) if k < 1 else np.repeat(y[..., None], 3, -1)*(1-red[..., None])+img*np.array([1.5, .5, .5], 'f4')*red[..., None]
    out = develop(img, n, s.get('ev', .82))
    Image.fromarray(out).save(OUT/f'{tag}-{s["name"]}.png'); print('done', n, flush=True)
