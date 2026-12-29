"""voices2.py VOICES_DIR   theme2 with test lines. Music never drops out: a small early dip with a slow return, deeper for choir and brass, mostly in the band of speech"""
import subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d
SR = 48000; BAR = 240/84; Q = 60/84; at = lambda b, q=0.: (b-1)*BAR+q*Q; C = Path(tempfile.gettempdir())/'veil-score-cache'; H = Path(__file__).resolve().parent
front, back = np.load(C/'front.npy'), np.load(C/'back.npy'); n = len(front); V = np.zeros(n)
LINES = (('8F_1', at(5, 1)), ('8F_2', at(6, 2)), ('8F_3', at(7, 2)), ('8D_1', at(10, .5)), ('8I_0', at(13, 0)), ('8I_1', at(14, 1)), ('9J_0', at(19, .5)), ('9M_0', at(35, 3.4)))
for f, t in LINES:
    a = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(Path(sys.argv[1])/(f+'.wav')), '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-']), '<f4'); a = a/np.sqrt(np.mean(a[np.abs(a) > .02]**2))*.19; i = int(t*SR); V[i:i+len(a)] += a
on = np.convolve(np.abs(V) > .004, np.ones(SR//10), 'same') > .5; d = SR//100; o = on[::d]; lead, tail = 45, 110
w = np.array([o[max(0, i-tail):i+lead].any() for i in range(len(o))], float); s = signal.sosfiltfilt(signal.butter(1, .6, fs=100, output='sos'), w).clip(0, 1); s = np.interp(np.arange(n), np.arange(len(s))*d, s)[:, None]
bp = lambda x, lo=450, hi=4200: signal.sosfiltfilt(signal.butter(1, (lo, hi), 'band', fs=SR, output='sos'), x, axis=0)
def dip(x, mid, rest): m = bp(x); return m*10**(-mid*s/20)+(x-m)*10**(-rest*s/20)
bed = (dip(front, 11, 5)+dip(back, 7.5, 3))*.84; v = signal.sosfilt(signal.butter(2, 90, 'high', fs=SR, output='sos'), V)[:, None]*1.2
x = bed+v; p = np.abs(x).max(1); k = 288; g0 = np.minimum(1, .89/np.maximum(maximum_filter1d(p, 2*k+1, mode='constant'), 1e-6)); g = signal.sosfiltfilt(signal.butter(1, 9, fs=SR, output='sos'), g0); x = x*np.minimum(g, g0)[:, None]
o = wave.open(str(H/'theme2-with-voices.wav'), 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((np.clip(x, -1, 1)*32000).astype('<i2').tobytes()); o.close()
bv, bb, raw = bp(v)[:, 0], bp(bed).mean(1), (front+back)*.84; L = lambda y, i, j: 20*np.log10(np.sqrt(np.mean(y[i:j]**2))+1e-9)
for f, t in LINES: i = int(t*SR); j = i+SR; print('%s at %5.1f s: voice %+.1f dB over the music in the speech band, music dips %.1f dB' % (f, t, L(bv, i, j)-L(bb, i, j), L(bed, i, j)-L(raw, i, j)))
