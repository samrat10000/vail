"""Four VEIL tracks from the same signal (tap tap, one long note).  python tracks.py scary|sad|fight|divine   writes veil-NAME.wav
Recorded instruments and singers only; credits in ../samples/CREDITS.txt (the choir needs a credit line, and is not for adverts)."""
import functools, json, re, subprocess, sys, tempfile, wave
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d, uniform_filter1d

SM = Path('C:/Users/cross/studio/five-oclock/shared/theme/samples'); HERE = Path(__file__).resolve().parent
SR = 48000; NAME = sys.argv[1]; BPM, BARS, LOUD = dict(scary=(60, 16, .17), sad=(66, 18, .11), fight=(96, 32, .235), divine=(60, 22, .19))[NAME]; Q = 60/BPM; BAR = 4*Q; R = np.random.default_rng(sum(map(ord, sys.argv[1])))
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

L = BARS*BAR+6; S = {k: np.zeros((int(L*SR), 2), np.float32) for k in ('strings', 'low', 'rhythm', 'drums', 'bells', 'brass', 'choir', 'far')}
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

def root(r): return r+12 if r < 38 else r
def tune(notes, b0, *parts):
    """notes: (bar offset, beat, midi, beats). parts: functions (midi, time, seconds)"""
    for i, q, m, d in notes:
        for f in parts: f(m, at(b0+i, q), d*Q-.03)
def pad(b, r, ch, g, bars=1, att=.7, rel=1., low=.38):
    sect('low', CB, r, at(b), bars*BAR, low, att=att*.7, rel=rel)
    for i, m in enumerate(ch): sect('strings', VC if m < 58 else VN, m, at(b), bars*BAR, g, (-.25, 0, .3)[i % 3], att, rel)
CUTS = []                                                      # (from, to, level): moments when everything stops

def scary():
    # an empty place; a heartbeat that is really the two taps; it gets closer; nothing; it is here
    sect('low', CB, 38, 0, 6*BAR, .5, att=3., rel=2.); sing(MEN, 38, .5, 4*BAR, .60, 0, 3., 2., 200, .4)
    put('drums', filt(read(pc('gongHit_f.wav')), 420, 'low'), .1, .34)
    for b, m in ((2, 74), (3, 75), (4, 74), (6, 75), (7, 76), (8, 75)): sect('strings', VNT, m, at(b), BAR, .07+.008*b, .25, 1.4, 1.4, .8)
    for b, m in ((2, 62), (4, 56), (6, 62), (8, 56)): put('bells', note(HP, m, 1., .003, 3), at(b, 2), .30, .4); put('bells', note(HP, m, 1., .003, 3), at(b, 2.5), .24, .4)      # tap tap on the harp; the answer is a wrong note
    for b in (3, 7): put('bells', note(TB, 62, 4, .002, 3), at(b), .22, -.3)
    for b in range(5, 14):
        u = (b-5)/8
        for q in ((0, .32) if b < 9 else (0, .32, 2, 2.32)): drum(at(b, q), .34+.62*u); timp(at(b, q), 38, .22+.30*u, 1)
    sing(MEN, 38, at(5), 5*BAR, .74, 0, 1.6, 2., 220, .4); sing(MEN, 53, at(6), 3*BAR, .16, 0, 2.5, 2., 430, .7); sing(MEN, 44, at(8), 2*BAR, .24, 0, 2., 2., 330, .7)
    braam(at(5), 26, 1.4*BAR, .13); braam(at(9), 26, 1.5*BAR, .22); braam(at(12), 27, 1.4*BAR, .28)
    # closer: voices and violins pile up a half-step at a time
    sect('low', CB, 38, at(7), 7*BAR-1.5*Q, .55, att=1., rel=.3); sect('low', VCT, 39, at(9), 5*BAR-1.5*Q, .24, att=2.5, rel=.3)
    for i, m in enumerate((69, 70, 74, 75, 76, 80)):
        b = 9+.75*i; d = at(14, 2.5)-at(b)
        sect('strings', VNT, m, at(b), d, .13, (-.4, .4)[i % 2], 2.2, .15, .5); sing(WOM, m, at(b), d, .11, 0, 2.6, .2, 2600, .5)
    for m, b in ((50, 10), (51, 11), (56, 12)): sing(MEN, m, at(b), at(14, 2.5)-at(b), .24, 0, 2., .2, 1400, .6)
    for e in range(10): timp(at(14, e/4), 38, .16+.05*e, 1)
    rise(at(14, 2.5), .55); CUTS.append((at(14, 2.5), at(15), .008)); tone('far', WOM, 75, at(14, 2.6), 1.1*Q, .07, 0, .1, .3, 0, .5, 1800)
    # it is here
    big(at(15), 2.4); big(at(15), 1.2); timp(at(15), 38, 1.6); put('drums', read(pc('gongHit_fff.wav')), at(15), .55, 0, 0); braam(at(15), 26, 1.0*BAR, .44)
    for m in (38, 50, 51, 56): sing(MEN, max(43, m), at(15), .7*BAR, .42, 0, .03, 2.5)
    for m in (74, 75, 80, 81): sing(WOM, m, at(15), .6*BAR, .22, 0, .03, 2.); sect('strings', VNT, m, at(15), .6*BAR, .28, .1, .02, 2.)
    sing(MEN, 38, at(16), 1.2*BAR, .62, 0, 1., 3., 210, .3); sect('low', CB, 38, at(16), 1.2*BAR, .35, att=1., rel=3.)
    for q in (2, 2.5): timp(at(16, q), 38, .36, 1)

def sad():
    # one cello, a harp; then the same words from the violins, with women far behind; the taps get no answer until the last bar
    CH = ((38, (57, 62, 65)), (34, (58, 62, 65)), (41, (57, 60, 65)), (36, (55, 60, 64)), (31, (58, 62, 67)), (41, (57, 62, 65)), (39, (58, 63, 67)), (33, (57, 61, 64)))
    A = ((0, 0, 62, .5), (0, .5, 62, .5), (0, 1, 69, 3), (1, 0, 70, .5), (1, .5, 70, .5), (1, 1, 65, 3), (2, 0, 65, .5), (2, .5, 65, .5), (2, 1, 72, 2), (2, 3, 69, 1), (3, 0, 67, 4),
         (4, 0, 67, .5), (4, .5, 67, .5), (4, 1, 74, 2), (4, 3, 70, 1), (5, 0, 69, 3), (5, 3, 65, 1), (6, 0, 67, 2), (6, 2, 63, 2), (7, 0, 64, 2), (7, 2, 61, 2))
    for ps in (0, 1):
        for i, (r, ch) in enumerate(CH):
            b = 1+8*ps+i; pad(b, r, ch, .085+.03*ps, att=.8, rel=1.2, low=.26+.10*ps)
            for j, m in enumerate((root(r), ch[0], ch[1], ch[2], ch[1]+12, ch[2], ch[1], ch[0])): put('bells', note(HP, m+(12 if m < 57 else 0), .5, .003, 2.2), at(b, j/2), (.26 if j == 0 else .17)*(1+.1*ps), .35-.1*(j % 3), .014)
            if ps: sing(WOM, ch[2]+(12 if ch[2] < 66 else 0), at(b), BAR, .17+.022*i, 0, 1., 1.3, 1900, .5); sing(MEN, root(r) if root(r) > 42 else root(r)+12, at(b), BAR, .16+.012*i, 0, 1., 1.2, 900, .4)
    solo = lambda g, sh, bk, pan: (lambda m, t, d: put('strings', note(bk, m+sh, d, .07, .55, 0, .4), t, g, pan))
    tune(A, 1, solo(.25, -12, VC, -.12)); tune(A, 9, solo(.24, -12, VC, -.2), lambda m, t, d: sect('strings', VN, m+12, t, d, .40, .12, .09, .6, .4), lambda m, t, d: d > 1.2*Q and tone('brass', HN, m-12, t, d, .30, -.2, .15, .6))
    pad(17, 38, (57, 62, 65), .10, 2, 1., 3.)
    for j, m in enumerate((50, 57, 62, 65, 69, 74)): put('bells', note(HP, m, .8, .003, 3), at(17, j/2), .20, .3)
    for q in (0, .5): put('bells', note(HP, 62, .8, .003, 3), at(18, q), .34, 0)
    put('strings', note(VC, 57, 1.1*BAR, .5, 3., 0, .3), at(18, 1), .36, -.1); sing(WOM, 69, at(18, 1), BAR, .13, 0, .9, 3., 1500, .4)

def fight():
    acc = (0, 3, 6); CH = ((38, (62, 65, 69)), (38, (62, 65, 69)), (34, (62, 65, 70)), (34, (61, 65, 70)), (31, (62, 67, 70)), (39, (63, 67, 70)), (33, (61, 64, 69)), (33, (61, 64, 69)))
    T = ((0, 0, 74, .5), (0, .5, 74, .5), (0, 1, 81, 3), (1, 0, 79, .5), (1, .5, 79, .5), (1, 1, 77, 3), (2, 0, 82, .5), (2, .5, 82, .5), (2, 1, 86, 2), (2, 3, 82, 1), (3, 0, 85, 2), (3, 2, 82, 2),
         (4, 0, 79, .5), (4, .5, 79, .5), (4, 1, 86, 3), (5, 0, 87, 1), (5, 1, 82, 1), (5, 2, 79, 2), (6, 0, 81, .5), (6, .5, 81, .5), (6, 1, 85, 3), (7, 0, 88, 2), (7, 2, 85, 2))
    def groove(b, r, ch, p, end=16):
        """p 0..1: how much of the orchestra is awake"""
        R12 = root(r); sect('low', CB, r, at(b), BAR*end/16-.05, .60+.15*p, att=.02, rel=.25)
        for e in range(end):
            a = e/2 in acc or e == 14; g = 1. if a else .42
            put('rhythm', note(VCS, R12+(12 if e in (5, 11) else 1 if e == 15 else 0), .11, .002, .13, e % 2), at(b, e/4), g*(.85+.25*p), -.2, .004)
            if p > .2: put('rhythm', note(VNS, (R12+24, ch[1]+12, ch[2]+12, ch[1]+12)[e % 4], .09, .002, .12, e % 2), at(b, e/4), g*(.26+.12*p), .32, .004)
            if a: tone('brass', TUS, R12, at(b, e/4), .17, .42+.22*p, 0, .002, .1, e % 2, 0); tone('brass', TRS, R12+12, at(b, e/4), .16, .28+.22*p, .15, .002, .1, e % 2, 0)
            if a and p > .6: tone('brass', TRS, R12+19, at(b, e/4), .16, .24, -.15, .002, .1, 0, 0)
        for q, g in ((0, 1.), (.75, .42), (1.5, .8), (2.25, .42), (2.5, .36), (3, .85), (3.5, .5), (3.75, .4)):
            if q*4 < end: (big if q == 0 else drum)(at(b, q), g*(.75+.3*p)); q in (.75, 2.5, 3.75) and drum(at(b, q), .3+.15*p, 0)
        for q, k in ((0, R12), (1.5, R12), (3, R12+7)): q*4 < end and timp(at(b, q), k, .40+.12*p)
    crash(at(1), 1.); braam(at(1), 26, 1.4*BAR, .40)                                             # starts on the hit, no waiting
    for i in range(8): groove(1+i, *CH[i], .12+.05*i, 16 if i < 7 else 14)
    for i in (2, 3, 6, 7): sing(MEN, 50 if i < 4 else 57, at(1+i), .45*Q, .36, 0, .02, .25); sing(MEN, 50 if i < 4 else 57, at(1+i, .5), .45*Q, .36, 0, .02, .25); sing(MEN, 57 if i < 4 else 61, at(1+i, 1), 1.6*Q, .40, 0, .02, .4)
    rise(at(9), .5); crash(at(9), .8); hn = lambda g: (lambda m, t, d: brass(HN, m-12, t, d, g, -.25)); vn = lambda g: (lambda m, t, d: sect('strings', VN, m-12, t, d, g, .1, .03, .4, .25))
    for i in range(8):
        groove(9+i, *CH[i], .6); [sect('strings', VN, m, at(9+i), BAR, .15, .2, .05, .4) for m in CH[i][1]]; sing(MEN, CH[i][1][0]-12 if CH[i][1][0]-12 > 42 else 50, at(9+i), BAR, .28, 0, .05, .4)
    tune(T, 9, hn(.54), vn(.34), lambda m, t, d: brass(TR, m-24, t, d, .28, .25)); rise(at(13), .35, 'Median')
    # the fall: almost nothing left, only drums and the men
    crash(at(17), .9); braam(at(17), 26, 1.8*BAR, .36)
    for b in (17, 18, 19, 20):
        u = (b-17)/3; sect('low', CB, 38 if b < 19 else 39, at(b), BAR, .55, att=.02, rel=.3); (big if b > 17 else drum)(at(b), .9)
        for q, g in ((.5, .8), (1.5, .5), (2, .7), (2.5, .7), (3.5, .5)): drum(at(b, q), g*(.6+.4*u)); timp(at(b, q), 38 if b < 19 else 39, .30+.15*u)
        for q, d in ((0, .4), (.5, .4), (1, 2.2)): sing(MEN, 50 if b < 19 else 51, at(b, q), d*Q, .42+.12*u, 0, .02, .3); sing(MEN, 57 if b < 19 else 58, at(b, q), d*Q, .26+.12*u, 0, .02, .3)
        if b > 18: sect('strings', VNT, 74 if b < 20 else 76, at(b), BAR, .20, .2, .5, .2, .6)
    for e in range(16): e >= 8 and drum(at(20, e/4), .25+.04*e, e % 2)
    rise(at(21), .6); crash(at(21), 1.15)
    for i in range(8):
        groove(21+i, *CH[i], 1.); [sect('strings', VN, m, at(21+i), BAR, .16, .2, .05, .4) for m in CH[i][1]]; brass(TU, CH[i][0], at(21+i), BAR-.05, .40); sing(MEN, root(CH[i][0]) if root(CH[i][0]) > 42 else 50, at(21+i), BAR, .36, 0, .04, .4)
    tune(T, 21, hn(.56), vn(.36), lambda m, t, d: sect('strings', VN, m, t, d, .38, .15, .03, .4, .25), lambda m, t, d: brass(TR, m-24, t, d, .30, .25), lambda m, t, d: brass(TP, m, t, d, .24, .1), lambda m, t, d: sing(WOM, m, t, d, .46, 0, .025, .4), lambda m, t, d: sing(MEN, m-24, t, d, .32, 0, .025, .4))
    crash(at(25), .8); rise(at(25), .4, 'Median'); rise(at(29), .5); crash(at(29), .8)
    # climb by half-steps, then tap, tap, one long hit
    for k in range(8):
        b, q, m = 29+k//4*1, k % 4, 38+k; t = at(b, q); groove_g = .7+.05*k
        for x in range(4): put('rhythm', note(VCS, m, .11, .002, .13, x % 2), at(b, q+x/4), .9 if x == 0 else .5, -.2, .004); put('rhythm', note(VNS, m+24, .09, .002, .12, x % 2), at(b, q+x/4), .38 if x == 0 else .24, .3, .004)
        big(t, groove_g); drum(at(b, q+.5), .55, 0); timp(t, m, .5); sect('low', CB, m-(12 if m > 40 else 0), t, Q*.95, .7, att=.01, rel=.15); brass(TR, m+12, t, Q*.9, .40, .2); brass(HN, m+19, t, Q*.9, .34, -.2); sing(MEN, m+12, t, Q*.9, .40, 0, .02, .2); sing(WOM, m+36, t, Q*.9, .28, 0, .02, .2)
    def stab(t, d, g):
        big(t, 1.2*g); timp(t, 38, .8*g); sect('low', CB, 38, t, d, .8*g, att=.005, rel=.12)
        for m, bk in ((38, TU), (50, TR), (57, TR), (62, HN), (65, HN), (74, TP)): brass(bk, m, t, d, .42*g, 0, .005, .15 if d < 1 else 1.4)
        for m in (62, 65, 69, 74, 81): sect('strings', VN, m, t, d, .28*g, 0, .005, .12 if d < 1 else 1.4)
        for m, bk in ((50, MEN), (57, MEN), (62, MEN), (69, WOM), (74, WOM), (77, WOM), (81, WOM)): sing(bk, m, t, d, .32*g, 0, .012, .15 if d < 1 else 1.8)
    stab(at(31), .22, .95); stab(at(31, .5), .22, .95); crash(at(31, 1), 1.2); stab(at(31, 1), 1.0*BAR, 1.05); braam(at(31, 1), 26, 1.0*BAR, .4); CUTS.append((at(31, .82), at(31, 1), .15))

def divine():
    # a single high line, then the men, then the whole sky; no fast notes at all
    CH = ((38, (62, 65, 69)), (34, (62, 65, 70)), (41, (60, 65, 69)), (36, (60, 64, 67)), (31, (62, 67, 70)), (34, (62, 65, 70)), (39, (63, 67, 70)), (33, (61, 64, 69)))
    T = ((0, 0, 74, .5), (0, .5, 74, .5), (0, 1, 81, 3), (1, 0, 82, .5), (1, .5, 82, .5), (1, 1, 77, 3), (2, 0, 77, .5), (2, .5, 77, .5), (2, 1, 84, 2), (2, 3, 81, 1), (3, 0, 79, 4),
         (4, 0, 79, .5), (4, .5, 79, .5), (4, 1, 86, 3), (5, 0, 84, 1), (5, 1, 82, 3), (6, 0, 82, 2), (6, 2, 79, 2), (7, 0, 81, 2), (7, 2, 85, 2))
    sing(WOM, 74, .2, .45*Q, .20, 0, .1, .8, 3000, .3); sing(WOM, 74, at(1, .7), .45*Q, .20, 0, .1, .8, 3000, .3); sing(WOM, 81, at(1, 1.4), 2*BAR-1.4*Q, .24, 0, .4, 1.6, 3000, .5)
    sect('low', CB, 38, at(1, 2), 3.5*BAR, .34, att=3., rel=1.5); sing(MEN, 38, at(2), 3*BAR, .5, 0, 2.5, 1.5, 230, .4); put('bells', note(TB, 62, 5, .002, 3), at(3), .28, -.2)
    for q, m, d in ((0, 82, 2), (2, 81, 1), (3, 77, 1)): sing(WOM, m, at(3, q), d*Q, .22, 0, .2, 1., 3000, .3)
    sing(WOM, 79, at(4), 2*Q, .22, 0, .2, .8, 3000, .3); sing(WOM, 76, at(4, 2), 2*Q, .22, 0, .2, .8, 3000, .3); sing(MEN, 57, at(4), BAR, .24, 0, 1., .8, 1400, .5); sing(MEN, 61, at(4, 2), 2*Q, .20, 0, .5, .8, 1400, .5); rise(at(5), .22, 'Median')
    for ps in (0, 1):
        B0 = 5+(8 if ps else 0)-(0 if not ps else 0)
        for i, (r, ch) in enumerate(CH if ps else CH):
            b = B0+i; u = .55+.05*i if not ps else 1.+.03*i; pad(b, r, ch, .17*u, att=.35, rel=.9, low=.62*u)
            sing(MEN, root(r) if root(r) > 42 else 50, at(b), BAR, .46*u, 0, .25, 1.); sing(MEN, ch[0], at(b), BAR, .26*u, 0, .3, 1.); brass(HN, ch[0]-(0 if ps else 12), at(b), BAR, .22*u, -.2, .2, .8); brass(TR, root(r) if r != 31 else 43, at(b), BAR, .26*u, .2, .15, .8)
            for j in range(8): put('bells', note(HP, (root(r)+12, ch[0], ch[1], ch[2], ch[0]+12, ch[1]+12, ch[2]+12, ch[0]+24)[j], .5, .003, 2.5), at(b, j/2), .20, .4-.1*j)
            if ps: brass(TU, r, at(b), BAR, .46, 0, .1, .7); [sing(WOM, m+(12 if m < 67 else 0), at(b), BAR, .18, 0, .2, 1.) for m in ch[1:]]
            if ps or i > 3: big(at(b), .55*u); timp(at(b), root(r), .36*u)
            if ps: drum(at(b, 2), .6); drum(at(b, 2.5), .7); timp(at(b, 2.5), root(r)+7, .30)
    v = lambda sh, g: (lambda m, t, d: sect('strings', VN, m+sh, t, d, g, .1, .07, .8, .35))
    tune(T, 5, v(-12, .26), lambda m, t, d: sing(WOM, m, t, d, .26, 0, .07, .9, 4500, .4), lambda m, t, d: sect('strings', VC, m-24, t, d, .22, -.25, .07, .8, .35)); rise(at(13), .6); crash(at(13), 1.1); rise(at(17), .4, 'Median'); crash(at(17), .7)
    tune(T, 13, v(0, .42), v(-12, .34), lambda m, t, d: sing(WOM, m, t, d, .50, 0, .05, .9), lambda m, t, d: sing(MEN, m-24, t, d, .36, 0, .05, .9), lambda m, t, d: brass(HN, m-12, t, d, .52, -.25, .04, .6), lambda m, t, d: brass(TP, m, t, d, .16, .1, .05, .6), lambda m, t, d: d > Q and put('bells', note(TB, m-12, 3, .002, 2.5), t, .17, -.3))
def heaven(b):
    # D major at last
    rise(at(b), .6); crash(at(b), 1.1); big(at(b), 1.2); timp(at(b), 38, .7); H = .95*BAR
    for m, bk, g in ((38, CB, .75), (50, VC, .4), (57, VC, .3), (62, VN, .3), (66, VN, .3), (69, VN, .3), (74, VN, .34), (81, VN, .30), (86, VN, .2)): sect('strings' if m > 40 else 'low', bk, m, at(b), H, g, att=.03, rel=4., swell=0)
    for m, bk, g in ((38, TU, .45), (50, TR, .34), (57, TR, .28), (62, HN, .34), (66, HN, .28), (74, TP, .16)): brass(bk, m, at(b), H, g*1.5, 0, .03, 2.)
    for m, bk, g in ((50, MEN, .44), (57, MEN, .36), (62, MEN, .30), (66, MEN, .24), (69, WOM, .30), (74, WOM, .36), (78, WOM, .30), (81, WOM, .28)): sing(bk, m, at(b), 1.1*BAR, g*1.35, 0, .04, 4.)
    put('bells', note(TB, 62, 5, .002, 3), at(b), .35)
{'scary': scary, 'sad': sad, 'fight': fight, 'divine': divine}[NAME]()
if NAME == 'divine': heaven(21)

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
WET = dict(scary=1.25, sad=1.1, fight=.72, divine=1.25)[NAME]
SET = (('strings', 3.2, .55), ('low', 2.2, .22), ('rhythm', 1.9, .32), ('drums', 3., .34), ('bells', 3.8, .6), ('brass', 2.8, .42), ('choir', 4.2, .70), ('far', 5., 1.3))
BAL = dict(scary=dict(bells=2.4), sad=dict(bells=4.5, low=1.4), fight=dict(drums=.58, strings=2., rhythm=1.6, brass=1.35, low=1.2), divine=dict(strings=1.9, bells=2.8, brass=1.3))[NAME]
for n in BAL: S[n] *= BAL[n]
SET = [q for q in SET if np.abs(S[q[0]]).max() > 0]; B = {}
for n, sec, w in SET: B[n] = filt(hall(S.pop(n), sec, w*WET), 28, 'high')
g = np.ones(len(B['low'])); k = int(.12*SR)
for a, b, lv in CUTS: i, j = int(a*SR), int((b-.012)*SR); k_ = min(k, (j-i)//2); g[i:i+k_] = np.linspace(1, lv, k_); g[i+k_:j] = lv
f = np.ones(len(g)); f[-3*SR:] = np.linspace(1, 0, 3*SR)**1.5
for n in B: B[n] = (B[n]*((1 if n == 'far' else g)*f)[:, None]).astype(np.float32)
mix = sum(B.values()); e = np.sqrt(uniform_filter1d((mix.astype(float)**2).mean(1), SR*4, mode='constant').clip(0)); K = LOUD/e.max(); mix *= K; pre = np.abs(mix).max(); out = limit(mix); save('veil-%s.wav' % NAME, out)
db = lambda x: 20*np.log10(np.sqrt(np.mean(x**2))+1e-9); nm = 'C C# D D# E F F# G G# A A# B'.split()
print('%s: %.1f s, limiter at most %.1f dB' % (NAME, len(out)/SR, max(0, 20*np.log10(pre/.89))))
for b in range(1, BARS+2, 2):
    i, j = int(at(b)*SR), min(len(out), int(at(b+2)*SR)); x = out[i:j].mean(1)
    if len(x) < SR: continue
    fr = np.fft.rfftfreq(len(x), 1/SR); p = np.abs(np.fft.rfft(x*np.hanning(len(x))))**2; c = np.zeros(12); q = (fr > 60) & (fr < 2000); np.add.at(c, np.round(69+12*np.log2(fr[q]/440)).astype(int) % 12, p[q]); c /= c.sum()
    print('  bar %2d %5.1fs %6.1f dB  %-22s' % (b, at(b), db(out[i:j]), ' '.join('%s%.0f' % (nm[t], 100*c[t]) for t in np.argsort(-c)[:4])), ' '.join('%s %.0f' % (n, db(B[n][i:j]*K)) for n in B if db(B[n][i:j]*K) > -60))
