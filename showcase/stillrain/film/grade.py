"""Night grade. python grade.py EXRDIR OUTDIR SHOT...   wet haze with neon in it, then the film look"""
import sys, os
from pathlib import Path
ME = Path(__file__).resolve().parent; ENG = Path(os.environ.get('VAIL_ENGINE') or Path.home()/'.claude/skills/vail/engine'); args = sys.argv[1:]
import importlib.util; sp = importlib.util.spec_from_file_location('rainshots', ME/'shots.py'); sh_ = importlib.util.module_from_spec(sp); sp.loader.exec_module(sh_)
sys.path = [p for p in sys.path if Path(p or '.').resolve() != ME]; sys.argv = ['comp.py', args[0], args[1]]; sys.path.insert(0, str(ENG/'moonfall/film')); import comp; from comp import *
src = (ENG/'skybreak/film/finish.py').read_text(encoding='utf8'); exec(src[src.index('def develop'):src.index('def storm_bolts')])
for w in args[2:]:
    n = int(w); s = sh_.S[n]; rgba, dep, idx = load(f'{n:02}'); from_ = __import__('scipy.ndimage', fromlist=['x']); dep = from_.maximum_filter(dep, size=max(3, int(dep.shape[0]*.012))); img = np.nan_to_num(rgba[..., :3]).clip(0, 300); H, W = dep.shape
    hz = (1-np.exp(-np.maximum(0, np.minimum(dep, 80.)-6)*.013))[..., None]; glow_ = gaussian_filter(np.minimum(img, 6), (H*.07, H*.07, 0)); img = img*(1-hz*.6)+(np.array([.016, .034, .050], 'f4')+glow_*.55)*hz
    Image.fromarray(develop(img, n, s.get('ev', 1.15))).save(OUT/f'{n:02}-{s["name"]}.png'); print('done', n, flush=True)
