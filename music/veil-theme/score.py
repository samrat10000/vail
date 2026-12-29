"""VEIL theme, test 1: "Still there?"  Original score from recorded instruments only (VSCO 2 CE, CC0). CPU only, about a minute.
The idea is Veil's signal: two short notes (tap tap), then one long note (I'm here). D minor, 84 BPM.
Dread (bars 1-4), sorrow (5-8), the drive (9-16), one breath of silence, the god theme (17-24), the answer (25-28).
usage: python score.py [VOICES_DIR]    writes theme.wav, and theme-with-voices.wav when a folder of voice lines is given"""
import functools, re, subprocess, sys, tempfile, wave
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d

SM = Path('C:/Users/cross/studio/five-oclock/shared/theme/samples'); HERE = Path(__file__).resolve().parent
SR = 48000; Q = 60/84; BAR = 4*Q; R = np.random.default_rng(7)
N = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}

CACHE = Path(tempfile.gettempdir())/'veil-score-cache'; CACHE.mkdir(exist_ok=True)
@functools.lru_cache(maxsize=300)
def read(p):
    c = CACHE/(re.sub(r'\W', '_', str(p))[-90:]+'.npy')
    if c.exists(): return np.load(c)
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-threads', '1', '-i', str(p), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'])
    a = np.frombuffer(b, '<f4').reshape(-1, 2).copy(); e = np.abs(a).max(1); i = np.argmax(e > .02*e.max())
    a = a[max(0, i-int(.004*SR)):]; np.save(c, a); return a
def bank(d, sh):
    o = {}
    for p in sorted((SM/d).glob('*.wav')):
        m = re.search(r'_([A-G])(#?)(\d)_', p.name)
        if m: o[12*(int(m[3])+1)+N[m[1]]+bool(m[2])+sh] = p
    return o
VC, VCT, VCS, VN, VNT, VNS, CB, HP = (bank(*x) for x in (('cello_sus', 12), ('cello_trem', 12), ('cello_spic', 12), ('vln_sus', 12), ('vln_trem', 12), ('vln_spic', 12), ('bass_sus', 12), ('harp', 0)))
TB = {60: SM/'perc/TB_hit_C4_v4_rr1.wav', 67: SM/'perc/TB_hit_G4_v4_rr1.wav', 72: SM/'perc/TB_hit_C5_v4_rr1.wav', 77: SM/'perc/TB_hit_F5_v3_rr1.wav'}
pc = lambda n: SM/'perc'/n; tm = lambda n: SM/'timp'/('Timpani%s_rr1_Sum.wav' % n)

def pitch(a, st):
    if abs(st) < .01: return a
    r = Fraction(2**(st/12)).limit_denominator(300); return signal.resample_poly(a, r.denominator, r.numerator, axis=0).astype(np.float32)
@functools.lru_cache(maxsize=500)
def src(p, st): return pitch(read(p), st)
def long(a, n):
    """hold a bowed note longer than its recording: cross-fade the steady middle, no audible loop point"""
    f = int(.7*SR); a0, a1 = int(.8*SR), int(len(a)*.72)
    if len(a) >= n or a1-a0 < 2.2*f: return a[:n]
    y = a[:a1]; seg = a[a0:a1]; u = np.linspace(0, np.pi/2, f)[:, None]
    while len(y) < n: y = np.concatenate([y[:-f], y[-f:]*np.cos(u)+seg[:f]*np.sin(u), seg[f:]])
    return y[:n]
def note(bk, m, d, att=.01, rel=.4, layer=0, swell=0.):
    k = sorted(bk, key=lambda k: abs(k-m))[layer]; n = int((d+rel)*SR)
    a = long(src(bk[k], m-k+round(float(R.uniform(-.05, .05)), 2)), n).copy(); t = np.arange(len(a))/SR
    e = np.clip(t/att, 0, 1)**1.3*np.where(t > d, np.exp(-(t-d)/(rel/4)), 1)
    if swell: e *= 1+swell*np.sin(np.pi*np.clip(t/d, 0, 1))
    e[-240:] *= np.linspace(1, 0, min(240, len(e))) if len(e) >= 240 else 1
    return a*e[:, None].astype(np.float32)
def filt(a, f, k): return signal.sosfilt(signal.butter(2, f, k, fs=SR, output='sos'), a, axis=0).astype(np.float32)

L = 28*BAR+5; S = {k: np.zeros((int(L*SR), 2), np.float32) for k in ('strings', 'low', 'rhythm', 'drums', 'bells')}
at = lambda b, q=0.: (b-1)*BAR+q*Q
def put(s, a, t, g=1., pan=0., loose=.010):
    i = max(0, int((t+(R.normal(0, loose) if loose else 0))*SR)); n = min(len(a), len(S[s])-i)
    if n > 0: S[s][i:i+n] += a[:n]*g*np.array([min(1, 1-pan), min(1, 1+pan)], np.float32)
def sect(s, bk, m, t, d, g, pan=0., att=.12, rel=.6, swell=.25):
    """a section: two different recordings per note, a little apart in time and place"""
    for l, (dt, p) in enumerate(((0, -.13), (.018, .13))): put(s, note(bk, m, d, att*(1+.3*l), rel, l, swell), t+dt, g*(.62 if l else .75), pan+p)
def drum(t, g, deep=1):
    put('drums', filt(src(pc('BDrumNewhit_v7_rr%d_Sum.wav' % R.integers(1, 3)), -3. if deep else 1.), 1300 if deep else 2600, 'low'), t, g, 0, .004)
TUNED = {'1_Hit_v3': 41.45, '2_Hit_v4': 46.82, '3_Hit_v4': 49.49, '4_Hit_v4': 52.46, '5_Hit_v4': 54.60}   # measured, not the names
def timp(t, m, g, soft=0):
    k = min(TUNED, key=lambda k: abs(TUNED[k]-m)); put('drums', src(tm(k.replace('v4', 'v3') if soft else k), round(m-TUNED[k], 2)), t, g, .12, .004)
def rise(t, g, w='Long'): a = filt(read(pc('susCymb1-cresc-%s_v1.wav' % w)), 280, 'high'); k = np.argmax(np.convolve(np.abs(a).max(1), np.ones(2400)/2400, 'same')); put('drums', a, t-k/SR, g, 0, 0)

# 1-4 DREAD: a floor of bass, a cold half-step in the violins, the two taps with no answer
sect('low', CB, 38, 0, 4*BAR, .55, att=2.5, rel=1.5); sect('low', VC, 38, BAR, 3*BAR, .20, att=2.5, rel=1.5)
for b, m in ((2, 86), (3, 87), (4, 86)): sect('strings', VNT, m-12, at(b), BAR, .10+.025*(b-2), .2, .9, .9, .6)
for b in (1, 3): timp(at(b, 1), 50, .40, 1); timp(at(b, 1.5), 50, .46, 1)
put('bells', note(TB, 62, 4, .002, 3), at(2), .20, -.2); put('bells', note(TB, 62, 4, .002, 3), at(4), .24, -.2)
put('drums', filt(read(pc('gongHit_f.wav')), 500, 'low'), at(1), .30)
# 5-8 SORROW: one cello line over a thin bed. Room for speech
for b, r, ch in ((5, 38, (57, 62, 65)), (6, 34, (58, 62, 65)), (7, 41, (57, 60, 65)), (8, 36, (55, 60, 64))):
    sect('low', CB, r, at(b), BAR, .38, att=.5, rel=.9)
    for i, m in enumerate(ch): sect('strings', VC if m < 58 else VN, m, at(b), BAR, .11, (-.25, 0, .3)[i], .7, 1.)
    for i, m in enumerate((r+12, ch[0], ch[1], ch[2])): put('bells', note(HP, m+12, .5, .003, 2), at(b, i), .16, .35)
SAD = ((5, 0, 62, .5), (5, .5, 62, .5), (5, 1, 69, 3), (6, 0, 70, .5), (6, .5, 70, .5), (6, 1, 65, 3), (7, 0, 65, .5), (7, .5, 65, .5), (7, 1, 72, 2), (7, 3, 69, 1), (8, 0, 67, 2), (8, 2, 64, 2))
for b, q, m, d in SAD: sect('strings', VC, m-12, at(b, q), d*Q-.03, .23, -.15, .06, .5, .35)
# 9-16 THE DRIVE: 3+3+2, a layer more every two bars
RT = (38, 38, 34, 34, 43, 43, 33, 33); acc = (0, 3, 6)
for i, r in enumerate(RT):
    b = 9+i; up = i/7
    for e in range(16):
        a = e/2 in acc or (i > 3 and e in (3, 9)); g = (1.05 if a else .46)*(.72+.45*up)*(1 if e % 2 == 0 or i > 1 else 0)
        if b == 16 and e >= 12: continue
        if g: put('rhythm', note(VCS, r+(12 if r < 38 else 0)+(12 if e in (10, 14) else 0), .13, .003, .16, e % 2), at(b, e/4), g, -.2, .005)
        if g and i > 1: put('rhythm', note(VNS, r+24+(12 if r < 38 else 0)+(7 if e in (6, 12) else 0), .1, .003, .14, e % 2), at(b, e/4), g*.40, .32, .005)
    sect('low', CB, r, at(b), BAR-(Q if b == 16 else .05), .56+.20*up, att=.04, rel=.25)
    for q, g in ((0, .75), (1.5, .5), (3, .5))[:3 if b < 16 else 2]: drum(at(b, q), g*(.95+.35*up))
    if i > 1: timp(at(b, 1.5), r+12, .42+.25*up); timp(at(b, 3) if b < 16 else at(b, 2), r+(19 if r < 38 else 12), .36+.25*up)
    if i > 3:
        for q in (.75, 2.25, 2.75, 3.5): (b < 16 or q < 3) and drum(at(b, q), .28+.12*up, 0)
for b, ch in ((11, (65, 70)), (13, (67, 70)), (15, (69, 73))):
    for m in ch: sect('strings', VN, m, at(b), 2*BAR-(Q if b == 15 else 0), .17+.03*(b-11), .2, 1.6, .3, .7)
for b, q, m, d in ((13, 0, 62, .5), (13, .5, 62, .5), (13, 1, 70, 3), (14, 0, 69, 2), (14, 2, 67, 2), (15, 0, 69, .5), (15, .5, 69, .5), (15, 1, 76, 3), (16, 0, 73, 3)): sect('strings', VC, m-12, at(b, q), d*Q-.04, .36, -.12, .04, .2, .3)
rise(at(16, 2.9), .5)
# 17-24 THE GOD THEME: the same signal, now enormous
for t, g in ((at(17), 1.), (at(21), .75)):
    put('drums', read(pc('gongHit_fff.wav')), t, .62*g, 0, 0); put('drums', read(pc('cymbal-crash1_ff_rr1.wav')), t, .34*g, 0, 0); drum(t, 1.3*g); drum(t+.02, .9*g); timp(t, 38 if t < at(20) else 43, .8*g)
CH = ((38, (62, 65, 69)), (34, (62, 65, 70)), (41, (60, 65, 69)), (36, (60, 64, 67)), (43, (62, 67, 70)), (41, (62, 65, 69)), (34, (62, 65, 70)), (33, (61, 64, 69)))
for i, (r, ch) in enumerate(CH):
    b = 17+i; h = 1+.18*(i > 3)
    sect('low', CB, r, at(b), BAR, .72*h, att=.03, rel=.4); sect('low', VC, r+12 if r < 40 else r, at(b), BAR, .40*h, -.1, .05, .4)
    for j, m in enumerate(ch): sect('strings', VC if j == 0 else VN, m, at(b), BAR, .24*h, (-.35, .1, .35)[j], .10, .5, .2)
    for e in range(16):
        a = e/2 in acc; m = (r+24 if r < 40 else r+12, ch[0]+12, ch[1]+12, ch[2]+12)[e % 4]
        put('rhythm', note(VNS, m, .11, .003, .15, e % 2), at(b, e/4), (.24 if a else .15)*h, .3, .005); put('rhythm', note(VCS, r+(12 if r < 38 else 0), .13, .003, .16, e % 2), at(b, e/4), (.55 if a else .26)*h, -.2, .005)
    for q, g in ((0, .95), (.75, .4), (1.5, .75), (2.25, .4), (3, .8), (3.5, .45)): drum(at(b, q), g*h*.95)
    for q, k in ((0, r+(12 if r < 40 else 0)), (1.5, r+12), (3, r+(19 if r < 38 else 12))): timp(at(b, q), k, .42*h)
    for j in range(8): put('bells', note(HP, (ch[j % 3]+12*(1+j//3)), .4, .003, 1.4), at(b, j/2), .15, .4)
GOD = ((17, 0, 74, .5), (17, .5, 74, .5), (17, 1, 81, 3), (18, 0, 82, .5), (18, .5, 82, .5), (18, 1, 77, 3), (19, 0, 77, .5), (19, .5, 77, .5), (19, 1, 84, 2), (19, 3, 81, 1), (20, 0, 79, 2), (20, 2, 76, 2),
       (21, 0, 79, .5), (21, .5, 79, .5), (21, 1, 86, 3), (22, 0, 84, .5), (22, .5, 84, .5), (22, 1, 81, 3), (23, 0, 82, .5), (23, .5, 82, .5), (23, 1, 86, 2), (23, 3, 82, 1), (24, 0, 81, 2), (24, 2, 85, 2))
for b, q, m, d in GOD:
    sect('strings', VN, m, at(b, q), d*Q-.02, .46, .1, .035, .5, .3); sect('strings', VN, m-12, at(b, q), d*Q-.02, .36, -.1, .04, .5, .3); sect('strings', VC, m-24, at(b, q), d*Q-.02, .38, -.25, .04, .5, .3)
    if d >= 2: put('bells', note(TB, m-12, 3, .002, 2), at(b, q), .15, -.3)
rise(at(21), .42, 'Median'); rise(at(25), .5)
# 25-28 THE ANSWER: D major opens, falls away, and from far off: tap tap, one long note
put('drums', read(pc('gongHit_fff.wav')), at(25), .6, 0, 0); drum(at(25), 1.3); timp(at(25), 38, .8)
for m, bk, g in ((38, CB, .7), (50, VC, .4), (57, VC, .3), (62, VN, .28), (66, VN, .3), (69, VN, .28), (74, VN, .3), (81, VN, .26)): sect('strings' if m > 40 else 'low', bk, m, at(25), 1.5*BAR, g, att=.03, rel=3.5, swell=0)
put('bells', note(TB, 62, 5, .002, 3), at(25), .35)
for q in (1, 1.5): timp(at(27, q), 50, .34, 1)
sect('strings', VC, 62, at(27, 2), 1.3*BAR, .30, 0, .5, 2.5, .3); sect('low', CB, 38, at(27, 2), 1.3*BAR, .28, 0, .9, 2.5)

def hall(x, secs, wet):
    t = np.arange(int(secs*SR))/SR; r = np.random.default_rng(5); ir = r.standard_normal((len(t), 2))*np.exp(-6.9*t/secs)[:, None]
    dark = filt(ir, 1400, 'low'); ir = filt(ir, 5500, 'low')*np.exp(-t*1.6)[:, None]+dark*.8; ir = np.vstack([np.zeros((int(.028*SR), 2)), ir]); ir /= np.sqrt((ir**2).sum(0))
    return x+wet*signal.fftconvolve(x, ir, axes=0)[:len(x)]
def save(name, x): 
    w = wave.open(str(HERE/name), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32000).astype('<i2').tobytes()); w.close()
def limit(x, top=.89):
    """look-ahead limiter: rounds the drum peaks without squashing the swell"""
    p = np.abs(x).max(1); k = int(.006*SR); from_ = np.minimum(1, top/np.maximum(maximum_filter1d(p, 2*k+1, mode='constant'), 1e-6))
    g = signal.sosfiltfilt(signal.butter(1, 9, fs=SR, output='sos'), from_); return x*np.minimum(g, from_)[:, None]
mix = sum(ThreadPoolExecutor(2).map(lambda q: hall(S[q[0]], q[1], q[2]), (('strings', 3.2, .55), ('low', 2.2, .22), ('rhythm', 1.9, .32), ('drums', 3., .34), ('bells', 3.8, .6))))
mix = filt(mix, 28, 'high'); cut = int(at(16, 3.05)*SR), int((at(17)-.012)*SR)          # the held breath before the god theme
g = np.ones(len(mix)); k = int(.16*SR); g[cut[0]:cut[0]+k] = np.linspace(1, .05, k); g[cut[0]+k:cut[1]] = .05; g[-3*SR:] *= np.linspace(1, 0, 3*SR)**1.5
mix = mix*g[:, None]; mix = mix/np.sqrt(np.mean(mix[int(at(17)*SR):int(at(25)*SR)]**2))*.20; out = limit(mix); save('theme.wav', out)
db = lambda a, b: 20*np.log10(np.sqrt(np.mean(out[int(at(a)*SR):int(at(b)*SR)]**2)))
print('length %.1f s' % (len(out)/SR), {n: round(float(db(a, b)), 1) for n, a, b in (('dread', 1, 5), ('sorrow', 5, 9), ('drive', 9, 16), ('god', 17, 25), ('answer', 25, 28))}, 'god theme at %.2f s' % at(17))

if len(sys.argv) > 1:
    V = np.zeros(len(out), np.float32)
    LINES = (('8F_1', at(5, 1)), ('8F_2', at(6, 2)), ('8F_3', at(7, 2)), ('8D_1', at(10, .5)), ('8I_0', at(13, 0)), ('8I_1', at(14, 1)), ('9J_0', at(19, .5)), ('9M_0', at(27, 3.2)))
    for f, t in LINES:
        a = read(Path(sys.argv[1])/(f+'.wav')).mean(1); a = a/np.sqrt(np.mean(a[np.abs(a) > .02]**2))*.15; i = int(t*SR); V[i:i+len(a)] += a; print(f, 'at %.1f s' % t)
    on = np.convolve(np.abs(V) > .004, np.ones(SR//10), 'same') > 0
    # the music never drops out: a gentle dip that starts early and returns slowly, mostly in the band where words live
    lead, tail = int(.45*SR), int(1.1*SR); i = np.flatnonzero(on); want = np.zeros(len(V)); want[np.unique(np.clip(np.concatenate([i[::200]+d for d in range(-lead, tail, 200)]), 0, len(V)-1))] = 1
    want = (np.convolve(want, np.ones(401), 'same') > 0).astype(float); s = signal.sosfiltfilt(signal.butter(1, .55, fs=SR, output='sos'), want).clip(0, 1)
    mid = signal.sosfiltfilt(signal.butter(1, (450, 4200), 'band', fs=SR, output='sos'), out, axis=0); rest = out-mid
    bed = mid*10**(-7.5*s/20)[:, None]+rest*10**(-2.5*s/20)[:, None]; v = signal.sosfilt(signal.butter(2, 90, 'high', fs=SR, output='sos'), V)
    band = lambda x: signal.sosfilt(signal.butter(2, (450, 4200), 'band', fs=SR, output='sos'), x, axis=0)
    bv, bb = band(v*1.25), band(bed*.86).mean(1)
    for f, t in LINES:
        i = int(t*SR); j = i+int(1.0*SR); lv = lambda x: 20*np.log10(np.sqrt(np.mean(x[i:j]**2))+1e-9); print('  %s in the speech range: voice %+.1f dB above music' % (f, lv(bv)-lv(bb)))
    save('theme-with-voices.wav', limit(bed*.86+hall(np.stack([v, v], 1), 1.3, .10)*1.25)); m = on
    print('voice over music while speaking: %.1f dB; music dips %.1f dB there' % (20*np.log10(np.sqrt(np.mean((v[m]*1.25)**2))/np.sqrt(np.mean((bed[m]*.86)**2))), 20*np.log10(np.sqrt(np.mean(bed[m]**2))/np.sqrt(np.mean(out[m]**2)))))
