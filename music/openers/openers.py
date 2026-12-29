"""Three original 15-second openers.   python openers.py wings|gate|blade   writes opener-NAME.wav
Style: slow, very deep distorted bass, a high floating voice, everything ducks under the kick, silence, then the drop.
Own melodies and chords. Drums and bass are generated here; voices, strings and gong are recordings (../samples/CREDITS.txt)."""
import functools, json, re, subprocess, sys, tempfile, wave
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.ndimage import maximum_filter1d
HERE = Path(__file__).resolve().parent; SB = HERE.parent/'samples'; SM = Path('C:/Users/cross/studio/five-oclock/shared/theme/samples')
SR = 48000; NAME = sys.argv[1]; BPM, LEN = dict(wings=(64, 18.6), gate=(60, 18.5), blade=(70, 17.6))[NAME]; Q = 60/BPM; R = np.random.default_rng(7)
NS = int(LEN*SR); BUS = {}; KICKS = []
CACHE = Path(tempfile.gettempdir())/'veil-score-cache'; CACHE.mkdir(exist_ok=True)
at = lambda b, q=0.: (b*4+q)*Q
hz = lambda m: 440*2**((m-69)/12)

@functools.lru_cache(maxsize=200)
def read(p):
    c = CACHE/(re.sub(r'\W', '_', str(p))[-90:]+'.npy')
    if c.exists(): return np.load(c)
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(p), '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'])
    a = np.frombuffer(b, '<f4').reshape(-1, 2).copy(); e = np.abs(a).max(1); i = np.argmax(e > .02*e.max())
    a = a[max(0, i-int(.004*SR)):]; np.save(c, a); return a
def filt(a, f, k, o=2): return signal.sosfilt(signal.butter(o, f, k, fs=SR, output='sos'), a, axis=0)
def put(bus, a, t, g=1., pan=0.):
    if a.ndim == 1: a = np.repeat(a[:, None], 2, 1)
    B = BUS.setdefault(bus, np.zeros((NS, 2))); i = max(0, int(t*SR)); n = min(len(a), NS-i)
    if n > 0: B[i:i+n] += a[:n]*g*np.array([min(1, 1-pan), min(1, 1+pan)])
def shape(n, d, att, rel):
    t = np.arange(n)/SR; e = np.clip(t/att, 0, 1)*np.where(t > d, np.exp(-(t-d)/(rel/4)), 1); k = min(480, n); e[-k:] *= np.linspace(1, 0, k); return e
def mbank(d): return {v['midi']+i*1e-4: (SB/d/n, .08/v['rms'], v['peak_at']) for i, (n, v) in enumerate(json.loads((SB/d/'pitch.json').read_text()).items())}
WOM, MEN, HN, TU, TR = (mbank(d) for d in ('women', 'men', 'horn', 'tuba', 'tbn'))
def sbank(d):
    o = {}
    for p in sorted((SM/d).glob('*.wav')):
        m = re.search(r'_([A-G])(#?)(\d)_', p.name)
        if m: o[12*(int(m[3])+2)+dict(C=0, D=2, E=4, F=5, G=7, A=9, B=11)[m[1]]+bool(m[2])] = (p, 1., 0.)
    return o
VNS, VCS, VN = sbank('vln_spic'), sbank('cello_spic'), sbank('vln_sus')
def play(bk, m, d, up=0, scoop=0., stime=.14, att=.02, rel=.4, lay=0, vib=0.):
    """a recorded note at pitch m. up: use a lower singer and speed it up (the bright, small, ghostly voice). scoop: slide in from below."""
    k = sorted(bk, key=lambda k: abs(k-(m-up)))[lay]; p, lv, pk = bk[k]; a = read(p); a = a[int(max(0, pk-.12)*SR):]*lv; n = int((d+rel)*SR); t = np.arange(n)/SR
    st = m-k-scoop*np.exp(-t/stime*2.2)+vib*np.sin(2*np.pi*5.1*t)*np.clip((t-.35)/.5, 0, 1); pos = np.cumsum(2**(st/12)); end = len(a)*.72; lo = min(.5*SR, end*.3)
    f = min(.3*SR, (end-lo)*.4)                                                                 # past the recording: cross-faded loop of the steady part
    if pos[-1] > end:
        per = end-lo-f; x = np.where(pos < end-f, pos, lo+np.mod(pos-lo, per)); u = np.where((pos >= end-f) & (x-lo < f), (x-lo)/f, 1.); alt = x+per
        rd = lambda y: np.stack([np.interp(y, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
        o = rd(x)*np.sin(u*np.pi/2)[:, None]+rd(alt)*np.cos(u*np.pi/2)[:, None]
    else: o = np.stack([np.interp(pos, np.arange(len(a)), a[:, c]) for c in (0, 1)], 1)
    return o*shape(n, d, att, rel)[:, None]

# ---- the ghost voice, choir and pads
def ghost(m, t, d, g=1., scoop=3., dark=0):
    for lay, dt, det, pan, gg in ((0, 0, 0, 0, .8), (1, .014, .09, -.55, .5), (0, .023, -.09, .55, .5)):
        a = play(WOM, m+det, d, 5, scoop, .13, .012, .35, lay, .16); put('voice', filt(a, dark, 'low') if dark else a, t+dt, g*gg, pan)
    put('voice', filt(play(WOM, m-12, d, 0, scoop, .13, .02, .4, 0, .1), 300, 'high'), t, g*.38)
def choir(ms, t, d, g, att=.05, rel=.9, bk=None):
    for i, m in enumerate(ms):
        b = bk or (WOM if m > 63 else MEN)
        for lay, p in ((0, -.45), (1, .45)): put('choir', play(b, m+.05*(lay*2-1), d, 0, 0, .1, att, rel, lay), t+.013*lay, g*.6, p*(1 if i % 2 else -1))
def saw(f, n, ph): x = (f*np.arange(n)/SR+ph) % 1; dt = f/SR; y = 2*x-1; a = x < dt; y[a] -= -(1-x[a]/dt)**2; b = x > 1-dt; y[b] -= ((x[b]-1)/dt+1)**2; return y
def wall(ms, t, d, g, cut=(900, 2600), att=.02, rel=.5):
    """wide stack of slightly out-of-tune saws; the filter opens over the note"""
    n = int((d+rel)*SR); o = np.zeros((n, 2))
    for m in ms:
        for j, det in enumerate((-.17, -.1, -.04, .05, .11, .18)): s = saw(hz(m+det), n, R.random()); p = (-.8, .5, -.2, .2, -.5, .8)[j]; o += s[:, None]*np.array([1-p, 1+p])/2
    lo, hi = filt(o, cut[0], 'low'), filt(o, cut[1], 'low'); u = np.clip(np.arange(n)/SR/d, 0, 1)[:, None]; put('wall', (lo*(1-u)+hi*u)*shape(n, d, att, rel)[:, None], t, g*.05)

# ---- bass and drums (generated)
def sub(m, t, d, g=1., drive=3.2, slide=0., rel=.12, growl=.5):
    n = int((d+rel)*SR); x = np.arange(n)/SR; f = hz(m+slide*np.clip((x-d*.7)/(d*.3), 0, 1)); ph = 2*np.pi*np.cumsum(f)/SR
    body = np.sin(ph); dirt = np.tanh(drive*(body+.35*np.sin(2*ph+.4)))                             # overtones, so a phone speaker plays it too
    reese = sum(np.sin(k*ph*r+k)/k for r in (1, 1.006, .994) for k in range(1, 14)); reese = filt(filt(np.tanh(1.3*reese), 85, 'high'), 620, 'low')
    e = shape(n, d, .006, rel)*(.80+.20*np.exp(-x*2)); put('sub', body*.62*e, t, g); put('dirt', (filt(dirt, 80, 'high')*.30+reese*growl*.34)*e, t, g)
def kick(t, g=1., duck=1, low=46):
    x = np.arange(int(.42*SR))/SR; f = low+150*np.exp(-x*42)+420*np.exp(-x*260); y = np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*8.5)
    y = np.tanh(2.6*y)*.75+filt(R.standard_normal(len(x)), 3200, 'high')*np.exp(-x*320)*.16; y[-480:] *= np.linspace(1, 0, 480); put('drums', y, t, g); duck and KICKS.append((t, duck))
def snare(t, g=1.):
    x = np.arange(int(.5*SR))/SR; z = R.standard_normal((len(x), 2)); e = sum(np.where(x > d, np.exp(-(x-d)*k), 0)*a for d, k, a in ((0, 190, .7), (.011, 190, .6), (.022, 17, 1.)))
    y = filt(filt(z, 900, 'high'), 7800, 'low')*e[:, None]*.34+(np.sin(2*np.pi*(178*x+5*np.exp(-x*50)*-.4))*np.exp(-x*22))[:, None]*.5; put('snare', np.tanh(1.5*y), t, g)
def hat(t, g=1., k=70, pan=.2): x = np.arange(int(.25*SR))/SR; put('hats', filt(R.standard_normal(len(x)), 7200, 'high', 4)*np.exp(-x*k)*.22, t, g*R.uniform(.8, 1.1), pan)
def boom(t, g=1., secs=2.6, low=33):
    x = np.arange(int(secs*SR))/SR; f = low+70*np.exp(-x*11); y = np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*3.2/secs))
    z = filt(R.standard_normal((len(x), 2)), 900, 'low')*np.exp(-x*7)[:, None]*1.4; put('boom', y[:, None]*.8+np.tanh(z), t, g)
def gong(t, g): put('hall', read(SM/'perc/gongHit_fff.wav'), t, g)
def crash(t, g): put('hall', read(SM/'perc/cymbal-crash1_ff_rr1.wav'), t, g)
def suck(t, d, g):
    """rising air that ends exactly at t"""
    n = int(d*SR); u = np.linspace(0, 1, n); z = R.standard_normal((n, 2)); o = filt(z, 700, 'high')*(1-u)[:, None]+filt(z, 3500, 'high')*u[:, None]; put('air', o*(u**3.2)[:, None]*.25, t-d, g)
def back(m, t, d, g): a = play(WOM, m, d, 5, 0, .1, .005, .9); a = room(np.vstack([a, np.zeros((SR//2, 2))]), 2.5, 1.)[:int(d*SR)][::-1]; put('voice', a*np.linspace(0, 1, len(a))[:, None]**1.6, t-d, g)
def room(x, secs, wet, pre=.02):
    t = np.arange(int(secs*SR))/SR; r = np.random.default_rng(5); z = r.standard_normal((len(t), 2)); ir = (filt(z, 6500, 'low')*np.exp(-t*1.5)[:, None]+filt(z, 1500, 'low'))*np.exp(-6.9*t/secs)[:, None]
    ir = filt(np.vstack([np.zeros((int(pre*SR), 2)), ir]), 160, 'high'); ir /= np.sqrt((ir**2).sum(0)); return x+wet*signal.oaconvolve(x, ir, axes=0)[:len(x)]
CUTS = []      # (from, to): real silence

def wings():
    # F minor. One voice falls out of nothing, silence, then the floor opens.
    boom(0, .9); ghost(72, .0, 1.5*Q, .9, 5); wall((53, 60, 63, 68), 0, 3.4*Q, .5, (300, 900)); sub(29, 0, 3.3*Q, .42, 2, growl=.15)
    ghost(72, at(0, 1.5), .22*Q, .8, 1); ghost(72, at(0, 2), .22*Q, .85, 1); ghost(79, at(0, 2.5), .95*Q, 1., 4); [hat(at(0, q/4), .3+.04*q) for q in range(4, 14)]
    suck(at(0, 3.45), 2.2*Q, 1.); back(80, at(0, 3.45), 1.5*Q, .7); CUTS.append((at(0, 3.47), at(1)))
    CH = (((29, 4),), ((37-12, 4),), ((32, 2.5), (36-12, 1.5))); PD = ((60, 65, 68, 72), (61, 65, 68, 72), (60, 63, 68, 75))
    for i in range(3):
        b = 1+i; q0 = 0
        for r, l in CH[i]:
            for s, e in ((0, 1.5), (1.5, 2.5), (2.5, 4)):
                s1, e1 = max(s, q0), min(e, q0+l)
                if e1 > s1: sub(r, at(b, s1), (e1-s1)*Q-.03, 1., slide=(2 if e1 == 4 and i == 0 else 0))
            q0 += l
        wall(PD[i], at(b), 3.95*Q, .85+.1*i, (1100, 2600+700*i)); choir(PD[i][:3], at(b), 3.9*Q, .34+.05*i)
        for q, g in ((0, 1.), (1.5, .9), (2.5, .95)): kick(at(b, q), g)
        if i: kick(at(b, 3.75), .7, .6)
        snare(at(b, 2), .8); snare(at(b, 3.5), .3) if i == 1 else None
        for e in range(16): hat(at(b, e/4), (.6 if e % 4 == 2 else .32), 38 if e % 8 == 6 else 90, .3 if e % 2 else -.3)
        for e in ((13.33, 14.67) if i else ()): hat(at(b, e/4), .4, 110)
    boom(at(1), 1.); crash(at(1), .25); boom(at(3), .6)
    for b, q, m, d, s in ((1, 0, 72, .22, 1), (1, .5, 72, .22, 1), (1, 1, 79, 1.9, 5), (1, 3, 77, .45, 2), (1, 3.5, 75, .45, 1), (2, 0, 77, .22, 1), (2, .5, 77, .22, 1), (2, 1, 80, 1.9, 3), (2, 3, 79, .9, 2),
                          (3, 0, 75, .22, 1), (3, .5, 75, .22, 1), (3, 1, 84, 1.45, 7), (3, 2.5, 82, .7, 2), (3, 3.25, 79, .7, 2)): ghost(m, at(b, q), d*Q, 1., s)
    t = at(4); suck(t, 1.3*Q, .7); boom(t, 1.1); kick(t, 1.); crash(t, .3); sub(29, t, 1.6*Q, .9, rel=1.2); wall((53, 60, 65, 72), t, 1.2*Q, .9, (2600, 500), rel=2.); choir((53, 60, 65, 72), t, 1.2*Q, .4, rel=2.4); ghost(77, t, 1.3*Q, .9, 3)

def gate():
    # D minor. Tap, tap, then a door the size of a mountain. Real silence. Again, bigger.
    def chord(r, ms, t, d, u):
        sub(r, t, d-.04, .95*u, 4., growl=.8); kick(t, .85*u, .7); wall(ms, t, d, .75*u, (1500, 3200), .01, .25); choir(ms, t, d, .52*u, .02, .5)
        for m, bk in ((r+12, TU), (r+24, TR), (r+31, TR), (ms[0], HN)): put('brass', play(bk, m, d, 0, 0, .1, .02, .3), t, .5*u)
    for t0, u in ((0, .82), (8, 1.)):
        for dt in (0, .5): kick(t0+dt, 1.*u, 0, 40); boom(t0+dt, .75*u, .42); snare(t0+dt, .35*u); choir((50, 57, 62), t0+dt, .13, .55*u, .008, .15)
        CUTS.append((t0+.17+.12, t0+.5)); CUTS.append((t0+.79, t0+1)); boom(t0+1, 1.1*u, 3.4); gong(t0+1, .32*u)
    A = ((26, (62, 65, 69), 2), (34-0, (62, 65, 70), 1), (29, (60, 65, 69), 1.5), (31, (62, 67, 70), 2.0))
    t = 1.
    for r, ms, d in A: chord(r, ms, t, d, .82); t += d
    for m, s, d in ((74, 1, 1.9), (77, 3, .95), (72, 4, 1.4), (74, 5.5, 1.95)): ghost(m, s, d, .62, 2)
    for e in range(26): e >= 6 and hat(1+e/4, .12+.014*e, 100, .4*(-1)**e)
    suck(7.5, 2., .9); CUTS.append((7.5, 8.))
    t = 9.
    for r, ms, d in ((34, (65, 70, 74), 2), (36, (67, 72, 76), 1), (31, (67, 70, 74), 1.5), (33, (64, 69, 73), 1.5)): chord(r, ms, t, d, 1.); t += d
    for m, s, d in ((81, 9, .22), (81, 9.5, .22), (86, 10, 1.), (84, 11, .95), (82, 12, 1.45), (81, 13.5, .7), (85, 14.25, .72)): ghost(m, s, d, .95, 3)
    for k in range(6): snare(11+k*.5 if k < 4 else 13.5+(k-4)*.75, .35+.06*k); 
    for e in range(24): hat(9+e/4, .4 if e % 2 else .25, 80, .35*(-1)**e)
    for q in (10., 12.75, 14.25): kick(q, .8, .7)
    suck(15., 1.4, .7); chord(26, (62, 66, 69, 74), 15., 1.1, 1.05); boom(15., 1.2, 3.4); gong(15., .4); ghost(86, 15., 1., .7, 2); CUTS.append((16.1, 16.1))

def blade():
    # D minor. Fast strings and a singer over street drums.
    CH = ((38-12, (62, 65, 69)), (34, (62, 65, 70)), (31, (62, 67, 70)), (33, (61, 64, 69)))
    def run(b, r, ch, g, n=16):
        for e in range(n):
            m = (ch[0], ch[2], ch[1], ch[2], ch[0]+12, ch[2], ch[1], ch[2])[e % 8]; a = 1 if e % 4 == 0 or e in (3, 6, 11, 14) else .55
            put('spic', play(VNS, m+12, .1, att=.002, rel=.12, lay=e % 2), at(b, e/4), 1.3*g*a, .35); put('spic', play(VCS, m-12, .12, att=.002, rel=.12, lay=e % 2), at(b, e/4), 1.7*g*a, -.3)
    boom(0, 1.); gong(0, .22); run(0, 26, CH[0][1], .8, 13); ghost(74, 0, .22*Q, .9, 1); ghost(74, .5*Q, .22*Q, .9, 1); ghost(81, Q, 2.2*Q, 1., 5)
    sub(26, 0, 3.1*Q, .5, 2.5, growl=.3); [hat(at(0, e/4), .2+.03*e) for e in range(13)]; suck(at(0, 3.3), 1.8*Q, 1.); CUTS.append((at(0, 3.32), at(1))); 
    for i in range(3):
        b = 1+i; r, ch = CH[(0, 1, 2)[i]]; run(b, r, ch, 1.); seg = ((0, .75, r), (.75, 1.75, r), (2.5, 1.5, r+(0 if i < 2 else 2)))
        for s, d, m in seg: sub(m, at(b, s), d*Q-.03, 1., 3.6, slide=(12 if i == 1 and s == 2.5 else 0)); kick(at(b, s), 1.)
        snare(at(b, 2), .95); kick(at(b, 3.5), .6, .5) if i else 0
        for e in range(32):
            if e % 4 == 0 or (e >= 24 and i != 1) or (12 <= e < 16 and i == 1) or e % 8 == 6: hat(at(b, e/8), .55 if e % 4 == 0 else .36, 90, .3*(-1)**(e//2))
        choir(ch, at(b), 3.9*Q, .36+.05*i, .05, .5); wall(ch, at(b), 3.9*Q, .42, (900, 2200))
        for m in (ch[0]+12, ch[2]+12): put('spic', play(VN, m, 3.9*Q, att=.08, rel=.4), at(b), .5, -.2)
        for q, d in ((0, .4), (2.5, 1.2)): [put('brass', play(bk, m, d*Q, att=.015, rel=.25), at(b, q), .5) for m, bk in ((r+12, TU), (r+24, TR), (ch[0], HN))]
    boom(at(1), 1.1); crash(at(1), .3)
    for b, q, m, d, s in ((1, 0, 74, .22, 1), (1, .5, 74, .22, 1), (1, 1, 81, 1.4, 4), (1, 2.5, 79, .45, 1), (1, 3, 77, .9, 2), (2, 0, 77, .22, 1), (2, .5, 77, .22, 1), (2, 1, 82, 1.4, 4), (2, 2.5, 81, .45, 1), (2, 3, 77, .9, 2),
                          (3, 0, 79, .22, 1), (3, .5, 79, .22, 1), (3, 1, 86, 1.4, 6), (3, 2.5, 85, 1.4, 1)): ghost(m, at(b, q), d*Q, .95, s)
    for e in range(8): snare(at(3, 3+e/8), .2+.07*e)
    t = at(4)
    for s, d, g in ((0, .2, .9), (.5, .2, .95), (1, 1.6, 1.15)):
        x = t+s*Q; boom(x, .9*g, .45 if d < 1 else 3.2); kick(x, g); sub(26, x, d*Q, g, 4., rel=.1 if d < 1 else 1.); choir((50, 57, 62, 69, 74), x, d*Q, .45*g, .01, .12 if d < 1 else 2.); wall((62, 65, 69, 74), x, d*Q, .7*g, (2600, 900), rel=.1 if d < 1 else 1.6)
        for m, bk in ((38, TU), (50, TR), (57, TR), (62, HN)): put('brass', play(bk, m, d*Q, att=.01, rel=.1 if d < 1 else 1.4), x, .7*g)
        for m in (74, 81): put('spic', play(VN, m, d*Q, att=.01, rel=.1 if d < 1 else 1.4), x, .7*g)
    ghost(86, t+Q, 1.4*Q, .9, 3); gong(t+Q, .35)
{'wings': wings, 'gate': gate, 'blade': blade}[NAME]()

# ---- mix: reverb, breathing under the kick, one loud but clean master
MIX = dict(voice=(3.6, .75, 1.35), choir=(3.4, .6, 1.7), wall=(2.6, .4, 2.0), sub=(0, 0, 1.15), dirt=(1.2, .12, 1.7), drums=(.9, .07, 1.35), snare=(1.9, .45, 1.9), hats=(1., .15, 2.2), boom=(2.6, .2, .8), hall=(2.5, .3, 1.6), air=(2., .4, 1.1), spic=(1.7, .32, 1.9), brass=(2.4, .35, 1.8))
FIX = dict(wings=dict(wall=1.2), gate=dict(voice=.8), blade=dict(spic=1.25, choir=1.2))[NAME]; duck = np.ones(NS); x = np.arange(int(.5*SR))/SR
for t, d in KICKS: i = int(t*SR); n = min(len(x), NS-i); duck[i:i+n] = np.minimum(duck[i:i+n], 1-.78*d*np.clip(1-x[:n]/.34, 0, 1)**1.4)
duck = signal.sosfiltfilt(signal.butter(1, 60, fs=SR, output='sos'), duck)
v = BUS['voice']; D = int(.75*Q*SR); e = np.zeros_like(v); [e.__setitem__(slice(k*D, None), e[k*D:]+(v[:-k*D][:, ::-1] if k % 2 else v[:-k*D])*.34**k) for k in (1, 2, 3)]; BUS['voice'] = filt(v+filt(e, 2600, 'low'), 230, 'high')
for n in ('choir', 'wall', 'brass'): BUS[n] = filt(BUS[n], 130, 'high') if n in BUS else None
gate_ = np.ones(NS); k = int(.012*SR)
for a, b in CUTS:
    i, j = int(a*SR), int((b-.002)*SR)
    if j > i+2*k: gate_[i:i+k] = np.linspace(1, 0, k); gate_[i+k:j] = 0
gate_ = gate_[:, None]; ST = {}
for n, y in BUS.items():
    if y is None: continue
    s, w, g = MIX[n]; y = room(y, s, w) if w else y; ST[n] = y*g*FIX.get(n, 1)*(duck[:, None] if n not in ('drums', 'snare', 'boom', 'hall') else 1)*gate_
mix = filt(sum(ST.values()), 26, 'high'); mid = filt(filt(mix, 330, 'high', 1), 950, 'low', 1); top = filt(mix, 2400, 'high')
mix = mix-.30*mid+1.15*top+.5*filt(np.tanh(9*filt(mix, 1500, 'high'))/9, 3200, 'high')*1.6                       # less boxy, more air and edge
f = np.ones(NS); f[-int(1.6*SR):] = np.linspace(1, 0, int(1.6*SR))**1.6; mix *= f[:, None]
lev = np.sqrt(np.mean(mix[int(at(1)*SR):int(at(3)*SR)]**2)); K = .27/lev; y = np.tanh(mix*K*1.0)/1.0          # warm clip, then a clean ceiling
p = np.abs(y).max(1); h = int(.005*SR); a = np.minimum(1, .86/np.maximum(maximum_filter1d(p, 2*h+1), 1e-6)); y = y*np.minimum(signal.sosfiltfilt(signal.butter(1, 12, fs=SR, output='sos'), a), a)[:, None]
w = wave.open(str(HERE/('opener-%s.wav' % NAME)), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1)*32000).astype('<i2').tobytes()); w.close()
db = lambda z: 20*np.log10(np.sqrt(np.mean(z**2))+1e-9); print(NAME, '%.1f s' % LEN, 'limiter %.1f dB' % (20*np.log10(max(1, p.max()/.86))), 'over 1.0 before clip: %.1f%%' % (100*np.mean(np.abs(mix*K) > 1)))
for a in np.arange(0, LEN-.5, 2*Q): i, j = int(a*SR), int((a+2*Q)*SR); print('%5.1fs %6.1f | ' % (a, db(y[i:j])), ' '.join('%s %.0f' % (n, db(z[i:j]*K)) for n, z in ST.items() if db(z[i:j]*K) > -50))
