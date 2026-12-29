"""VEIL theme, test 2: darker and bigger, with brass and choir. Recorded instruments and singers only; see ../samples/CREDITS.txt.
Same idea: tap tap, one long note. D minor, 84 BPM. Dread 1-4, sorrow 5-8, drive 9-16, a far voice in the silence,
god theme 17-24, god theme with everything 25-32, answer 33-36.   python score2.py   then   python voices2.py VOICES_DIR"""
import functools, json, re, subprocess, sys, tempfile, wave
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
@functools.lru_cache(maxsize=2000)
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
    a = long(src(bk[k], m-k+float(R.choice((-.04, 0, .04)))), n).copy(); t = np.arange(len(a))/SR
    e = np.clip(t/att, 0, 1)**1.3*np.where(t > d, np.exp(-(t-d)/(rel/4)), 1)
    if swell: e *= 1+swell*np.sin(np.pi*np.clip(t/d, 0, 1))
    e[-240:] *= np.linspace(1, 0, min(240, len(e))) if len(e) >= 240 else 1
    return a*e[:, None].astype(np.float32)
def filt(a, f, k): return signal.sosfilt(signal.butter(2, f, k, fs=SR, output='sos'), a, axis=0).astype(np.float32)

L = 36*BAR+5; S = {k: np.zeros((int(L*SR), 2), np.float32) for k in ('strings', 'low', 'rhythm', 'drums', 'bells', 'brass', 'choir', 'far')}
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

# ---- brass and singers: keys are the measured pitches, levels are evened out, slow starts are trimmed or placed early
SB = HERE.parent/'samples'
def mbank(d):
    o = {}
    for n, v in json.loads((SB/d/'pitch.json').read_text()).items(): k = v['midi']; o[k+(.001 if k in o else 0)] = (SB/d/n, .08/v['rms'], v['peak_at'])
    return o
HN, TR, TU, TP, TRS, TUS, MEN, WOM = (mbank(d) for d in ('horn', 'tbn', 'tuba', 'tpt', 'tbn_stac', 'tuba_stac', 'men', 'women'))
def tone(s, bk, m, t, d, g, pan=0., att=.03, rel=.35, layer=0, swell=.15, dark=0, early=.5):
    k = sorted(bk, key=lambda k: abs(k-m))[layer]; p, lv, pk = bk[k]; a = src(p, round(m-k, 2)); a = a[int(max(0, pk-.16)*SR):]; lead = min(pk, .16)*early
    n = int((d+lead+rel)*SR); a = long(a, n)*lv; x = np.arange(len(a))/SR; D = d+lead; e = np.clip(x/att, 0, 1)*np.where(x > D, np.exp(-(x-D)/(rel/4)), 1)*(1+swell*np.sin(np.pi*np.clip(x/D, 0, 1)))
    q = min(480, len(a)); e[-q:] *= np.linspace(1, 0, q); a = (a*e[:, None]).astype(np.float32); a = filt(filt(a, dark, 'low'), dark, 'low') if dark else a; put(s, a, t-lead, g, pan, .006)
def sing(bk, m, t, d, g, pan=0., att=.12, rel=.8, dark=0, swell=.25):
    """two groups of singers, left and right, on neighbouring recordings"""
    for l, p in ((0, -.3), (1, .3)): tone('choir', bk, m, t+.012*l, d, g*.7, pan+p, att*(1+.4*l), rel, l, swell, dark, .8)
def brass(bk, m, t, d, g, pan=0., att=.02, rel=.3): tone('brass', bk, m, t, d, g*.75, pan-.1, att, rel, 0); tone('brass', bk, m, t+.011, d, g*.55, pan+.12, att, rel, 1)
def braam(t, m, d, g):
    for k, bk in ((m, TU), (m+12, TR), (m+19, TR), (m+24, HN)): tone('brass', bk, k, t, d, g*(.9 if bk is TU else .6), 0, .05, 1.2, 0, .5); tone('brass', bk, k-.12, t+.02, d, g*.4, .2, .08, 1.2, 1, .5)
def big(t, g):
    for dt, x in ((0, 1.), (.017, .7), (.034, .5)): drum(t+dt, x*g)
def crash(t, g): put('drums', read(pc('gongHit_fff.wav')), t, .55*g, 0, 0); put('drums', read(pc('cymbal-crash1_ff_rr1.wav')), t, .30*g, 0, 0)

# 1-4 DREAD: men far below everything, a cold half-step above, two taps with no answer
sect('low', CB, 38, 0, 4*BAR, .55, att=2.5, rel=1.5); sect('low', CB, 26+12, BAR, 3*BAR, .3, att=2.5, rel=1.5)
sing(MEN, 38, .3, 2*BAR-.3, .62, 0, 2., 1.5, 210, .4); sing(MEN, 53, at(2), BAR, .13, 0, 1.2, 1.2, 420, .6); sing(MEN, 38, at(3), 2*BAR, .74, 0, 1.2, 1.5, 230, .4); sing(MEN, 45, at(3), 2*BAR, .24, 0, 1.8, 1.5, 300, .5); sing(MEN, 53, at(3), 2*BAR, .20, 0, 1.6, 1.4, 480, .6); sing(MEN, 46, at(4), BAR, .22, 0, .9, 1.2, 420, .5)
for b, m in ((2, 74), (3, 75), (4, 74)): sect('strings', VNT, m, at(b), BAR, .10+.03*(b-2), .2, .9, .9, .6)
for b in (1, 3): timp(at(b, 1), 38, .46, 1); timp(at(b, 1.5), 38, .54, 1)
for b in (2, 4): put('bells', note(TB, 62, 4, .002, 3), at(b), .22, -.2)
put('drums', filt(read(pc('gongHit_f.wav')), 500, 'low'), at(1), .30); braam(at(4, 2), 26, 1.2*BAR, .16)
# 5-8 SORROW: the cello alone, a breath of women behind it. Room for speech
for b, r, ch in ((5, 38, (57, 62, 65)), (6, 34, (58, 62, 65)), (7, 31, (58, 62, 67)), (8, 33, (57, 61, 64))):
    sect('low', CB, r, at(b), BAR, .38, att=.5, rel=.9)
    for i, m in enumerate(ch): sect('strings', VC if m < 58 else VN, m, at(b), BAR, .11, (-.25, 0, .3)[i], .7, 1.)
    for i, m in enumerate((r+12, ch[0], ch[1], ch[2])): put('bells', note(HP, m+12, .5, .003, 2), at(b, i), .15, .35)
    sing(WOM, ch[2]+(12 if ch[2] < 66 else 0), at(b), BAR, .085, 0, 1.1, 1.4, 1500, .5); sing(MEN, ch[0]-12+(12 if ch[0]-12 < 43 else 0), at(b), BAR, .11, 0, 1., 1.2, 900, .4)
for b, q, m, d in ((5, 0, 62, .5), (5, .5, 62, .5), (5, 1, 69, 3), (6, 0, 70, .5), (6, .5, 70, .5), (6, 1, 65, 3), (7, 0, 67, .5), (7, .5, 67, .5), (7, 1, 74, 2), (7, 3, 70, 1), (8, 0, 69, 2), (8, 2, 61, 2)): sect('strings', VC, m-12, at(b, q), d*Q-.03, .23, -.15, .06, .5, .35)
# 9-16 THE DRIVE: low brass bites with the drums, men chant the two taps
acc = (0, 3, 6)
for i, r in enumerate((38, 38, 34, 34, 31, 31, 33, 33)):
    b = 9+i; up = i/7; R12 = r+12 if r < 38 else r
    for e in range(16):
        a = e/2 in acc or (i > 3 and e in (3, 9)); g = (1.05 if a else .46)*(.72+.45*up)*(1 if e % 2 == 0 or i > 1 else 0)
        if b == 16 and e >= 12: continue
        if g: put('rhythm', note(VCS, R12+(12 if e in (10, 14) else 0), .13, .003, .16, e % 2), at(b, e/4), g, -.2, .005)
        if g and i > 1: put('rhythm', note(VNS, R12+24+(7 if e in (6, 12) else 0), .1, .003, .14, e % 2), at(b, e/4), g*.40, .32, .005)
        if e/2 in acc and i > 0:
            tone('brass', TUS, R12, at(b, e/4), .2, .40+.35*up, 0, .003, .12, e % 2, 0); tone('brass', TRS, R12+12, at(b, e/4), .18, .26+.34*up, .15, .003, .1, e % 2, 0)
            if i > 3: tone('brass', TRS, R12+19, at(b, e/4), .18, .15+.25*up, -.15, .003, .1, 0, 0)
    sect('low', CB, r, at(b), BAR-(Q if b == 16 else .05), .56+.20*up, att=.04, rel=.25)
    for q, g in ((0, .75), (1.5, .5), (3, .5))[:3 if b < 16 else 2]: (big if q == 0 else drum)(at(b, q), g*(.95+.35*up))
    if i > 1: timp(at(b, 1.5), R12, .42+.25*up); timp(at(b, 3) if b < 16 else at(b, 2), R12+7, .36+.25*up)
    if i > 3:
        for q in (.75, 2.25, 2.75, 3.5): (b < 16 or q < 3) and drum(at(b, q), .28+.12*up, 0)
    if i > 1:
        for q, d in ((0, .42), (.5, .42), (1, 1.9)): sing(MEN, R12+12 if R12 < 45 else R12, at(b, q), d*Q, .20+.22*up, 0, .03, .3); i > 3 and sing(MEN, R12+7, at(b, q), d*Q, .14+.18*up, 0, .03, .3)
for b in (9, 13): braam(at(b), 26 if b == 9 else 31, 1.3*BAR, .30 if b == 9 else .36)
for b, ch in ((11, (65, 70)), (13, (67, 70)), (15, (69, 73))):
    for m in ch: sect('strings', VN, m, at(b), 2*BAR-(Q if b == 15 else 0), .17+.03*(b-11), .2, 1.6, .3, .7); b > 11 and sing(WOM, m, at(b), 2*BAR-(Q if b == 15 else 0), .10+.03*(b-11), 0, 1.6, .2, 0, .9)
for b, q, m, d in ((13, 0, 62, .5), (13, .5, 62, .5), (13, 1, 70, 3), (14, 0, 69, 2), (14, 2, 67, 2), (15, 0, 69, .5), (15, .5, 69, .5), (15, 1, 76, 3), (16, 0, 73, 3)): sect('strings', VC, m-12, at(b, q), d*Q-.04, .32, -.12, .04, .2, .3); brass(HN, m-12, at(b, q), d*Q-.04, .20+.03*(b-13), -.2)
rise(at(16, 2.9), .55)
tone('far', WOM, 81, at(16, 2.55), 1.35*Q, .10, 0, .15, .3, 0, .6, 2600)                              # a far voice alone in the silence
# 17-32 THE GOD THEME, twice: horns and men first, then everyone
CH = ((38, (62, 65, 69)), (34, (62, 65, 70)), (31, (62, 67, 70)), (39, (63, 67, 70)), (38, (62, 65, 69)), (34, (61, 65, 70)), (31, (62, 67, 70)), (33, (61, 64, 69)))
GOD = ((0, 0, 74, .5), (0, .5, 74, .5), (0, 1, 81, 3), (1, 0, 82, .5), (1, .5, 82, .5), (1, 1, 77, 3), (2, 0, 79, .5), (2, .5, 79, .5), (2, 1, 86, 2), (2, 3, 82, 1), (3, 0, 82, 2), (3, 2, 79, 1), (3, 3, 75, 1),
       (4, 0, 81, .5), (4, .5, 81, .5), (4, 1, 86, 3), (5, 0, 85, .5), (5, .5, 85, .5), (5, 1, 82, 3), (6, 0, 82, .5), (6, .5, 82, .5), (6, 1, 86, 2), (6, 3, 82, 1), (7, 0, 81, 2), (7, 2, 85, 2))
for ps in (0, 1):
    B0 = 17+8*ps; F = 1+.14*ps
    for i, (r, ch) in enumerate(CH):
        b = B0+i; h = F*(1+.10*(i > 3)); R12 = r+12 if r < 38 else r
        sect('low', CB, r, at(b), BAR, .72*h, att=.03, rel=.4); sect('low', VC, R12, at(b), BAR, .40*h, -.1, .05, .4)
        brass(TU, r, at(b), BAR-.05, .46*h); brass(TR, R12, at(b), BAR-.05, .34*h, .2); brass(TR, R12+7 if i != 3 else R12+7, at(b), BAR-.05, .24*h, .3)
        for j, m in enumerate(ch): sect('strings', VC if j == 0 else VN, m, at(b), BAR, .22*h, (-.35, .1, .35)[j], .10, .5, .2)
        sing(MEN, R12+(12 if R12 < 43 else 0), at(b), BAR, .40*h, 0, .06, .5); sing(MEN, ch[0]-(0 if ps else 12) if ch[0]-12 >= 43 else ch[0], at(b), BAR, .26*h, 0, .06, .5)
        if ps:
            for m in ch[1:]: sing(WOM, m+(12 if m < 67 else 0), at(b), BAR, .17*h, 0, .08, .6)
        for e in range(16):
            a = e/2 in acc; m = (R12+12, ch[0]+12, ch[1]+12, ch[2]+12)[e % 4]
            put('rhythm', note(VNS, m, .11, .003, .15, e % 2), at(b, e/4), (.24 if a else .15)*h, .3, .005); put('rhythm', note(VCS, R12, .13, .003, .16, e % 2), at(b, e/4), (.55 if a else .26)*h, -.2, .005)
            if a: tone('brass', TUS, R12, at(b, e/4), .2, .50*h, 0, .003, .12, e % 2, 0); tone('brass', TRS, R12+12, at(b, e/4), .18, .34*h, .15, .003, .1, e % 2, 0)
        for q, g in ((0, .95), (.75, .4), (1.5, .75), (2.25, .4), (3, .8), (3.5, .45)): (big if q in (0, 3) and ps or q == 0 else drum)(at(b, q), g*h*.85)
        for q, k in ((0, R12), (1.5, R12), (3, R12+7)): timp(at(b, q), k, .42*h)
        for j in range(8): put('bells', note(HP, ch[j % 3]+12*(1+j//3), .4, .003, 1.4), at(b, j/2), .13, .4)
        if i % 4 == 0: crash(at(b), (1. if i == 0 else .7)*F); braam(at(b), r-12 if r == 38 else r, .9*BAR, .22*F)
    for i, q, m, d in GOD:
        t = at(B0+i, q); D = d*Q-.02
        sect('strings', VN, m, t, D, .40, .1, .035, .5, .3); sect('strings', VN, m-12, t, D, .34, -.1, .04, .5, .3); sect('strings', VC, m-24, t, D, .34, -.25, .04, .5, .3)
        brass(HN, m-12, t, D, .50*F, -.25); brass(TR, m-24, t, D, .30*F, .25); sing(MEN, m-24, t, D, .36, 0, .03, .4)
        if ps: brass(TP, m, t, D, .24, .1); sing(WOM, m, t, D, .46, 0, .03, .5)
        if d >= 2: put('bells', note(TB, m-12, 3, .002, 2), t, .15, -.3)
    rise(at(B0+4), .42, 'Median'); rise(at(B0+8), .55)
# 33-36 THE ANSWER: the sky opens in D major, falls away; from far below, tap tap, and the men answer
crash(at(33), 1.1); big(at(33), 1.3); timp(at(33), 38, .8); H = 1.4*BAR
for m, bk, g in ((38, CB, .7), (50, VC, .4), (57, VC, .3), (62, VN, .28), (66, VN, .3), (69, VN, .28), (74, VN, .3), (81, VN, .26)): sect('strings' if m > 40 else 'low', bk, m, at(33), H, g, att=.03, rel=3.5, swell=0)
for m, bk, g in ((38, TU, .45), (50, TR, .32), (57, TR, .26), (62, HN, .32), (66, HN, .26)): brass(bk, m, at(33), H, g, 0, .02, 1.6)
for m, bk, g in ((50, MEN, .42), (57, MEN, .34), (62, MEN, .28), (69, WOM, .28), (74, WOM, .32), (78, WOM, .26), (81, WOM, .22)): sing(bk, m, at(33), 1.7*BAR, g, 0, .03, 3.5)
put('bells', note(TB, 62, 5, .002, 3), at(33), .35)
for q in (1, 1.5): timp(at(35, q), 38, .46, 1)
sing(MEN, 38, at(35, 2), 1.25*BAR, .62, 0, .5, 2.5, 230, .4); sing(MEN, 50, at(35, 2), 1.25*BAR, .22, 0, .6, 2.5, 420, .4); sect('low', CB, 38, at(35, 2), 1.3*BAR, .30, 0, .9, 2.5)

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
S['drums'] = np.tanh(S['drums']*1.1)/1.1
SET = (('strings', 3.2, .55), ('low', 2.2, .22), ('rhythm', 1.9, .32), ('drums', 3., .34), ('bells', 3.8, .6), ('brass', 2.8, .42), ('choir', 4.2, .70), ('far', 5., 1.3))
if __name__ == '__main__':
    B = dict(zip([q[0] for q in SET], ThreadPoolExecutor(2).map(lambda q: filt(hall(S[q[0]], q[1], q[2]), 28, 'high'), SET)))
    cut = int(at(16, 2.5)*SR), int((at(17)-.012)*SR); g = np.ones(len(B['low'])); k = int(.16*SR); g[cut[0]:cut[0]+k] = np.linspace(1, .012, k); g[cut[0]+k:cut[1]] = .012
    for n in B: B[n] = (B[n]*(1 if n == 'far' else g[:, None])).astype(np.float32)
    f = np.ones(len(g)); f[-3*SR:] = np.linspace(1, 0, 3*SR)**1.5; mix = sum(B.values()); i, j = int(at(25)*SR), int(at(33)*SR); K = .235/np.sqrt(np.mean(mix[i:j]**2)); lev = lambda x, a, b: round(float(20*np.log10(np.sqrt(np.mean(x[int(at(a)*SR):int(at(b)*SR)]**2))+1e-9)), 1)
    front = (B['choir']+B['brass'])*K*f[:, None]; back = sum(v for n, v in B.items() if n not in ('choir', 'brass'))*K*f[:, None]; np.save(CACHE/'front.npy', front.astype(np.float32)); np.save(CACHE/'back.npy', back.astype(np.float32))
    out = limit(front+back); save('theme2.wav', out); print('length %.1f s, god theme %.1f s, second pass %.1f s, answer %.1f s' % (len(out)/SR, at(17), at(25), at(33)))
    for n, a, b in (('dread', 1, 5), ('sorrow', 5, 9), ('drive', 9, 16), ('god 1', 17, 25), ('god 2', 25, 33), ('answer', 33, 36)): print('%-7s %6.1f dB |' % (n, lev(out, a, b)), ' '.join('%s %.0f' % (m, lev(B[m]*K, a, b)) for m in B))
