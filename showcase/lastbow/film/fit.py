"""Make fit.json from audit files: how much wider and how far sideways the camera must go to keep both fighters in the picture.  python fit.py AUDITDIR"""
import json, sys
from pathlib import Path
import numpy as np
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
H = Path(__file__).resolve().parent; out = {}
for n in (1, 3, 4, 7):
    R = json.loads(Path(sys.argv[1], f'audit_{n}.json').read_text()); lo = np.array([min(r['veil_x'][0], r['foe_x'][0]) for r in R]); hi = np.array([max(r['veil_x'][1], r['foe_x'][1]) for r in R]); f = np.array([r['f'] for r in R]); F = np.arange(f[-1]+2)
    lo, hi = np.interp(F, f, lo), np.interp(F, f, hi); x = gaussian_filter1d((lo+hi)/2, 7, mode='nearest')*(.9 if n == 3 else .7); need = np.maximum(hi-x, x-lo)/.98
    s = np.maximum(1, gaussian_filter1d(maximum_filter1d(need, 13, mode='nearest'), 5, mode='nearest')); out[str(n)] = dict(s=[round(float(v), 4) for v in s], x=[round(float(v), 4) for v in x]); print('shot', n, 'wider by', s.min().round(2), '-', s.max().round(2))
(H/'fit.json').write_text(json.dumps(out))
