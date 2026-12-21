"""Grade. python develop.py EXRDIR OUTDIR SHOT...   depth haze, moonlight in the air, bent air, then the film look of SKYBREAK"""
import sys, os, json
from pathlib import Path
ME = Path(__file__).resolve().parent; ENG = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine'); args = sys.argv[1:]
import importlib.util; sp = importlib.util.spec_from_file_location('bowshots', ME/'shots.py'); bow = importlib.util.module_from_spec(sp); sp.loader.exec_module(bow)
sys.path = [p for p in sys.path if Path(p or '.').resolve() != ME]; sys.argv = ['comp.py', args[0], args[1]]; sys.path.insert(0, str(ENG/'moonfall/film')); import comp; from comp import *
src = (ENG/'skybreak/film/finish.py').read_text(encoding='utf8'); exec(src[src.index('def develop'):src.index('def storm_bolts')])
from scipy.ndimage import map_coordinates
def grade(tag, sh, seed):
    rgba, dep, idx = load(tag); img = np.nan_to_num(rgba[..., :3]).clip(0, 400); H, W = dep.shape; J = json.loads((EX/f'{tag}.json').read_text()); C = np.array(J['cam']); ty = tan(radians(J['fov'])/2); tx = ty*W/H
    def px(p): v = C[:3, :3].T@(np.array(p)-C[:3, 3]); return (v[0]/-v[2]/tx*.5+.5)*W, (.5-v[1]/-v[2]/ty*.5)*H, -v[2]
    yy, xx = np.mgrid[0:H, 0:W].astype('f4'); m, lit = sh['moon'], sh['lit']; hz = (1-np.exp(-np.maximum(0, np.minimum(dep, 70.)-15)*.0105))[..., None]; img = img*(1-hz*.75)+(np.array([.030, .050, .085], 'f4')*m+np.array([.060, .028, .011], 'f4')*lit)*hz
    wx, wy, wz = px((0, -27, 9.2))
    if wz > 0:                                                                   # moonlight hanging in the air of the hall, broken up by the window bars
        s_ = np.where(dep > 60, img.max(-1), 0).clip(0, 3); acc = np.zeros((H, W), 'f4')
        for i in range(40): z = 1-.8*i/40; acc += map_coordinates(s_, [wy+(yy-wy)*z, wx+(xx-wx)*z], order=1, mode='constant')*.955**i
        img = img+gaussian_filter(acc/40, 2*H/1920)[..., None]*np.array([.42, .62, 1.], 'f4')*.42*min(1.4, m)
    for at_, big, amp in sh.get('rings', [(sh['air'], 1., 1.)] if 'air' in sh else []):                # rings of bent air round a hit
        cx, cy, z = px(at_); u = H*.5/(z*ty); dx, dy = xx-cx, yy-cy; r = np.hypot(dx, dy)+1e-3
        for R, A in ((.50, .6), (.95, .8), (1.5, .3)):
            R, A = R*big, A*amp; wd = u*.16; e = (r-R*u)/wd; e = e*np.exp(-e*e)*W*.035*A; img = np.stack([map_coordinates(img[..., i], [yy+dy/r*e*(1+.1*(i-1)), xx+dx/r*e*(1+.1*(i-1))], order=1, mode='nearest') for i in range(3)], -1)*(1+.16*A*np.exp(-((r-R*u)/(wd*.6))**2))[..., None]
    x = develop(img, seed, sh['ev']).astype('f4')/255; x = x*(1-.22*(1-x)**3*lit-.05*(1-x)**3); return (np.clip(x, 0, 1)*255+.5).astype('u1')
if args[2] == 'film':                                                             # python develop.py EXRDIR OUTDIR film TAG...
    sp = importlib.util.spec_from_file_location('bowfilm', ME/'film.py'); fm = importlib.util.module_from_spec(sp); sp.loader.exec_module(fm)
    for tag in args[3:]:
        n, f = map(int, tag.split('_')); t = f/fm.FPS; sh = fm.light(n, t); sh['rings'] = [(p, (.35+2.6*u)*a, max(0, 1-u/1.1)**1.5*min(1, a+.2)) for u, p, a in fm.air(n, t)]
        Image.fromarray(grade(tag, sh, n*1000+f)).save(OUT/f'{tag}.png'); print('done', tag, flush=True)
else:
    for w in args[2:]: n = int(w); Image.fromarray(grade(f'{n:02}', bow.S[n], n)).save(OUT/f'{n:02}-{bow.S[n]["name"]}.png'); print('done', n, flush=True)
