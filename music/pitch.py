"""pitch.py FOLDER...   real pitch (midi), level, start delay and length of each recording; writes samples/FOLDER/pitch.json"""
import json, re, subprocess, sys
from pathlib import Path
import numpy as np
S = Path(__file__).resolve().parent/'samples'; N = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}; SR = 22050
for d in sys.argv[1:]:
    out = {}
    for p in sorted((S/d).glob('*.wav')):
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-threads', '1', '-i', str(p), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']), '<f4')
        e = np.sqrt(np.convolve(x**2, np.ones(441)/441, 'same')); on = int(np.argmax(e > .05*e.max())); full = int(np.argmax(e > .7*e.max())); end = len(e)-int(np.argmax(e[::-1] > .1*e.max()))
        s = x[full:full+int(1.5*SR)] if 'stac' not in d else x[on+400:on+400+int(.35*SR)]
        s = s*np.hanning(len(s)); f = np.fft.rfft(s, 4*len(s)); a = np.fft.irfft(np.abs(f)**2); a /= a[0]; w = np.correlate(np.hanning(len(s))[::8], np.hanning(len(s))[::8], 'full')
        lo, hi = SR//1100, min(SR//27, len(s)-1); q = a[lo:hi]/np.interp(np.arange(lo, hi), np.arange(len(w)//2+1)*8, w[len(w)//2:]/w.max()).clip(.2)
        pk = np.flatnonzero((q[1:-1] > q[:-2]) & (q[1:-1] >= q[2:]))+1; good = pk[q[pk] > .88*q[pk].max()]; k = good[0]; y0, y1, y2 = q[k-1:k+2]; lag = lo+k+.5*(y0-y2)/(y0-2*y1+y2)
        m = 69+12*np.log2(SR/lag/440); g = re.search(r'[_-]([A-Ga-g])(#?)(\d)[_.]', p.name); named = 12*(int(g[3])+1)+N[g[1].lower()]+bool(g[2])
        r = float(np.sqrt(np.mean(x[full:max(full+1, min(end, full+SR))]**2))); out[p.name] = dict(midi=round(float(m), 2), rms=round(r, 4), peak_at=round((full-on)/SR, 3), dur=round((end-on)/SR, 2)); print('%-34s named %d real %.2f (%+.2f) rms %.3f rise %.2f long %.1f' % (p.name[-34:], named, m, m-named, r, (full-on)/SR, (end-on)/SR))
    (S/d/'pitch.json').write_text(json.dumps(out, indent=1))
