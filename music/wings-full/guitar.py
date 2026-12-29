"""Real electric guitar: recorded notes (../samples/gtr_*, CC0) played with slides, bends and finger vibrato.
di = plugged straight in, sent through amp() here; its tone is matched to the recorded amp (gtr_amp)."""
import functools, re, subprocess
from pathlib import Path
import numpy as np
from scipy import signal
SR = 48000; SB = Path(__file__).resolve().parent.parent/'samples'; NN = dict(c=0, d=2, e=4, f=5, g=7, a=9, b=11); hz = lambda m: 440*2**((m-69)/12)
def filt(a, f, k, o=2): return signal.sosfilt(signal.butter(o, f, k, fs=SR, output='sos'), a, axis=0)
@functools.lru_cache(maxsize=400)
def read(p):
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']); a = np.frombuffer(b, '<f4').astype(float); e = np.abs(a); i = np.argmax(e > .06*e.max()); return a[max(0, i-int(.002*SR)):]
def tuned(a, m):
    """real pitch of the recording, in semitones from its name"""
    x = a[int(.12*SR):int(.12*SR)+min(len(a)-int(.13*SR), int(.8*SR))]; x = x*np.hanning(len(x)); P = np.abs(np.fft.rfft(x, 2**19)); F = SR/2**19; f = hz(m); c = np.arange(-.9, .9, .01)
    s = [sum(np.sqrt(P[int(f*2**(q/12)*h/F)]) for h in range(1, 7)) for q in c]; return float(c[int(np.argmax(s))])
@functools.lru_cache(maxsize=9)
def bank(d):
    o = {}
    for p in sorted((SB/d).glob('*')):
        m = re.search(r'(?:^|_)([a-gA-G])([#b]?)(\d)_', p.name)
        if m and p.suffix in ('.wav', '.flac'):
            k = 12*(int(m[3])+1)+NN[m[1].lower()]+{'#': 1, 'b': -1, '': 0}[m[2]]; a = read(p); t = tuned(a, k); o.setdefault(k, []).append((a/np.sqrt(np.mean(a[:int(.3*SR)]**2)), k+t))
    return o
def play(d, notes, R, rel=.08, scoop=0., vib=.35, start=0., lay=None):
    """one pick stroke; notes = [(seconds, pitch), ...] on the same string: later ones are hammered, pulled or slid. Returns (sound, length)"""
    B = bank(d); m0 = notes[0][1]; top = max(q for _, q in notes); keys = sorted(B, key=lambda k: abs(k-m0)+(.3 if k > m0 else 0)); v = B[keys[0]]; a, real = v[R.integers(len(v)) if lay is None else lay % len(v)]
    L = sum(x for x, _ in notes); n = int((L+rel)*SR); t = np.arange(n)/SR; p = np.full(n, float(m0)); i = 0; last = 0.
    for j, (s, m) in enumerate(notes):
        if j: g = int(.028*SR); u = np.clip((np.arange(n-i)+g/2)/g, 0, 1); p[i:] = notes[j-1][1]+(m-notes[j-1][1])*u*u*(3-2*u)
        last = i/SR; i += int(s*SR)
        if s > .7 and vib: x = np.maximum(0, t-last-.38); w = np.clip(x/.5, 0, 1)*(t < last+s+rel); p += vib*w*.5*(1-np.cos(2*np.pi*(5.3+.25*np.sin(1.7*t))*x))
    if scoop: p -= scoop*(1-np.clip((t-.05)/.13, 0, 1)**1.4)                                      # pick first, then push the string up to the note
    pos = np.cumsum(2**((p-real+R.normal(0, .02))/12))+start*SR; y = np.interp(pos, np.arange(len(a)), a, right=0.); e = np.where(t > L, np.exp(-(t-L)/(rel/4)), 1); k = min(200, n); e[-k:] *= np.linspace(1, 0, k); return y*e
def drive(x, gain):
    if not np.any(x): return x
    x = x/(np.percentile(np.abs(x[np.abs(x) > 1e-4]), 99)+1e-9); x = filt(x, 150, 'high', 1); x = x+.5*filt(x, (600, 1600), 'band', 1); y = signal.resample_poly(x, 4, 1)
    y = np.tanh(gain*y+.1)-np.tanh(.1); y = signal.sosfilt(signal.butter(1, (60, 9000), 'band', fs=4*SR, output='sos'), y); y = np.tanh(2.2*y+.15)-np.tanh(.15); return filt(signal.resample_poly(y, 1, 4)[:len(x)], 60, 'high')
@functools.lru_cache(maxsize=4)
def cabinet(gain, ref='gtr_amp'):
    """the loudspeaker: compare our driven notes with the same notes through the recorded amp, keep the difference as a filter"""
    f = np.fft.rfftfreq(8192, 1/SR); A = np.zeros(len(f)); B = np.zeros(len(f))
    for k in sorted(set(bank(ref)) & set(bank('gtr_di'))):
        for (a, _), (b, _) in zip(bank('gtr_di')[k][:2], bank(ref)[k][:2]):
            n = min(len(a), len(b), 2*SR); 
            for x, T in ((drive(a[:n], gain), A), (b[:n], B)): _, P = signal.welch(x, SR, nperseg=8192); T += P/P.sum()
    o = np.geomspace(40, 20000, 120); g = np.array([np.sqrt(B[(f > q/1.09) & (f < q*1.09)].mean()/(A[(f > q/1.09) & (f < q*1.09)].mean()+1e-15)) if ((f > q/1.09) & (f < q*1.09)).any() else np.nan for q in o]); ok = np.isfinite(g)
    H = np.exp(np.interp(np.log(np.maximum(f, 30)), np.log(o[ok]), np.log(np.clip(g[ok], 1e-3, 30)))); H[f < 70] *= (f[f < 70]/70)**2
    c = np.fft.irfft(np.log(np.maximum(H, 1e-4))); w = np.zeros(8192); w[0] = 1; w[1:4096] = 2; w[4096] = 1; h = np.fft.irfft(np.exp(np.fft.rfft(c*w)))[:3000]; h[-600:] *= np.linspace(1, 0, 600); return h       # minimum phase: no pre-echo
def amp(x, gain, ref='gtr_amp'):
    if not np.any(x): return np.zeros(len(x))
    y = signal.oaconvolve(drive(x, gain), cabinet(gain, ref))[:len(x)]; return y/(np.percentile(np.abs(y[np.abs(y) > 1e-5]), 95)+1e-9)*.8
