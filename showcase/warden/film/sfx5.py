"""sfx5.py OUT.wav [FIRST LAST]   real recorded effects (work/sfx/raw, all CC0), layered and in stereo, mixed under the voices.
Each cue of shots.py becomes layers: (sound, dB, seconds later, pitch, longest, low cut, high cut, pan, echo). Beds run under whole shots."""
import os, sys, glob, subprocess, wave, zlib, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly
import shots
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); RAW = HERE+'/../work/sfx/raw/'; S = {q['id']: q for q in shots.SH}; ids = [q['id'] for q in shots.SH]; A, B = (sys.argv[2:4]+['9H', '11R'])[:2] if len(sys.argv) > 3 else ('9H', '11R')
T0 = S[A]['t0']; T1 = S[B]['t0']+S[B]['d']; N = int((T1-T0+.05)*SR); C = {}; MISS = set()
def load(n):
    """n: 'rockhit' picks by turn, 'rockhit:2' a certain one. Starts at its first loud moment, peak 1"""
    c, _, i = n.partition(':'); fs = sorted(glob.glob(RAW+c+'_*.mp3'))
    if not fs: MISS.add(c); return None
    i = int(i) if i else C.setdefault('#'+c, 0)+1; C['#'+c] = i % len(fs); f = fs[(i-1) % len(fs)]
    if f not in C:
        x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-t', '40', '-i', f, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-'], capture_output=True).stdout, np.float32).reshape(-1, 2)
        e = np.abs(x).max(1); p = e.max() or 1; k = np.flatnonzero(e > p*.06)[0]; C[f] = x[max(0, k-90):]/p
    return C[f]
def cut(x, lo, hi):
    if lo: x = sosfilt(butter(2, lo, 'high', fs=SR, output='sos'), x, axis=0)
    if hi: x = sosfilt(butter(2, hi, 'low', fs=SR, output='sos'), x, axis=0)
    return x
def pitch(x, k):
    if k == 1: return x
    t = np.arange(0, len(x)-1, k); return np.stack([np.interp(t, np.arange(len(x)), x[:, c]) for c in (0, 1)], 1)
def pan(x, p): m = .55; l, r = np.cos((p+1)*np.pi/4)*1.414, np.sin((p+1)*np.pi/4)*1.414; return np.stack([x[:, 0]*(1-abs(p)*m)+x[:, 1]*abs(p)*m, x[:, 1]*(1-abs(p)*m)+x[:, 0]*abs(p)*m], 1)*(l, r)
ECHO = dict(kitchen=.12, van=.05, stadium=.55, entrance=.30, lift=.45, deep=.95, prison=1.); ROOM = [1.]   # how much the place answers
F = np.zeros((N, 2), 'f4'); E = np.zeros((N, 2), 'f4')
def lay(t, n, db=0, dt=0., k=1., most=9., lo=30, hi=0, p=0., echo=.25, fade=.0):
    x = load(n)
    if x is None: return
    x = pitch(x[:int(most*k*SR)+1], k); x = cut(x, lo, hi).copy(); x /= np.abs(x).max()+1e-9; m = min(len(x), int(.25*SR)); x[-m:] *= np.linspace(1, 0, m)[:, None]
    if fade: m = min(len(x), int(fade*SR)); x[:m] *= np.linspace(0, 1, m)[:, None]**1.5
    x = pan(x, p)*10**(db/20); i = int((t-T0+dt)*SR)
    if i < 0: x = x[-i:]; i = 0
    x = x[:max(0, N-i)]; F[i:i+len(x)] += x; E[i:i+len(x)] += x*echo*ROOM[0]
def bed(a, b, n, db, k=1., lo=40, hi=0, p=0., echo=.1, fi=.4, fo=.5):
    x = load(n)
    if x is None: return
    x = cut(pitch(x[int(.3*SR):] if len(x) > 3*SR else x, k), lo, hi); L = int((b-a)*SR); f = min(SR//2, len(x)//4); y = x
    while len(y) < L: u = np.linspace(0, np.pi/2, f)[:, None]; y = np.concatenate([y[:-f], y[-f:]*np.cos(u)+x[:f]*np.sin(u), x[f:]])
    y = y[:L]/(np.sqrt((y[:L]**2).mean())+1e-9)*.1; t = np.arange(L)/SR; y = y*(np.minimum(1, t/fi)*np.minimum(1, (L/SR-t)/fo))[:, None]; y = pan(y, p)*10**(db/20); i = int((a-T0)*SR)
    if i < 0: y = y[-i:]; i = 0
    y = y[:max(0, N-i)]; F[i:i+len(y)] += y; E[i:i+len(y)] += y*echo*ROOM[0]
HOLD = []   # the world stops just before the hits that matter
def big(t, w=1., stone=True, hold=0.):
    """the big hit: air pulled in, crack, body, sub, debris to both sides, tail"""
    lay(t, 'subdrop:1', -7+3*w, 0, .8, 3.5, 24, 130, 0, .05); lay(t, 'explosion:2', -7+2*w, 0, .75, 5, 30, 2400, 0, .5); lay(t, 'thunder:4', -15+3*w, 0, .8, 4, 60, 6000, 0, .4); lay(t, 'thud:2', -4, 0, .6, 1, 30, 900, 0, .2)
    if stone: lay(t, 'rockhit', -5, 0, .8, 3, 60, 0, -.2, .4); lay(t, 'rockcrack', -8, .015, .75, 2, 90, 0, .3, .4); lay(t, 'debris', -10, .10, .85, 5, 120, 0, -.6, .35); lay(t, 'rockfall', -12, .25, 1., 6, 150, 0, .6, .35)
    if hold: HOLD.append((t, hold))
def metal(t, w=1.): lay(t, 'metalhit:5', -5+2*w, 0, .7, 4, 40, 0, .15, .4); lay(t, 'metalslam', -5, 0, .8, 3, 40, 0, -.2, .4); lay(t, 'chaindrop:2', -11, .03, .8, 3, 100, 0, .4, .3); lay(t, 'thud:1', -4, 0, .7, 1, 30, 700, 0, .1)
def whoosh(t, p=0., k=.8, db=-8): lay(t, 'whoosh2', db, -.12, k*1.6, 1.6, 70, 0, p, .2, .25); lay(t, 'flyby:1', db-9, -.2, 1.5, 1.6, 90, 5000, -p, .15, .5)
def zap(t, p=0., db=-13): lay(t, 'zap', db, 0, .85, 1.6, 150, 0, p, .3)
def giantchain(t, db=-8, p=0.): lay(t, 'chaindrag', db, 0, .5, 7, 45, 5000, p, .5); lay(t, 'chainrattle', db-3, .4, .55, 6, 60, 6000, -p, .5)
def cue(q, t, n):
    i = q['id']; h = lambda s: (zlib.crc32((i+n+s).encode()) % 200)/100-1; p = h('p')*.6
    if n == 'slam': big(t, 1.3 if i in ('9L', '11O', '9K') else .9, i not in ('9K', '9N', '11F'), {'9K': .55, '9L': .38, '11C': .3, '11I': .42, '11O': .5}.get(i, 0)); metal(t, .6) if i == '11F' else None
    elif n == 'crash': lay(t, 'concrete', -7, 0, .8, 3, 60, 0, p, .35); lay(t, 'rockfall', -10, .05, .9, 5, 100, 0, -p, .35); lay(t, 'debris', -12, .15, 1.1, 4, 200, 0, p*1.3, .3)
    elif n == 'burst': lay(t, 'waterbig', -8, 0, .7, 3, 60, 0, p, .35); lay(t, 'zap', -13, .02, .8, 2, 200, 0, -p, .35)
    elif n == 'whoosh': whoosh(t, p, .7+.2*abs(h('k')))
    elif n in ('chainsgiant', 'chainsfar'): giantchain(t, -9 if n == 'chainsgiant' else -17, p)
    elif n == 'chainfall': [lay(t, 'chaindrop', -8-k % 3*2, .28*k+.1*h(str(k)), .5+.1*(k % 3), 3, 45, 0, (-.7, .5, 0, .7)[k % 4], .5) for k in range(8)]; giantchain(t, -13)
    elif n == 'chaintaut': lay(t, 'chaindrop:2', -5, 0, .45, 4, 40, 0, 0, .5); lay(t, 'metalgroan:2', -10, .1, .6, 4, 50, 0, .2, .4); lay(t, 'cablesnap', -9, 0, .5, 1, 80, 0, -.2, .4)
    elif n == 'clang': lay(t, 'metalhit', -8, 0, .6, 3, 60, 0, p, .45); lay(t, 'lockclick:1', -8, 0, .5, .8, 100, 0, p, .3)
    elif n == 'clinkbig': lay(t, 'chime', -8, 0, .35, 6, 60, 0, 0, .6); lay(t, 'metalhit:3', -9, 0, .5, 6, 40, 0, .1, .6)
    elif n == 'stonemove': lay(t, 'rockfall', -9, 0, .45, 5, 35, 2500, p, .5, .5); lay(t, 'rumble:3', -9, 0, .7, 5, 28, 500, 0, .3, .4)
    elif n == 'jaws': lay(t, 'metalgroan:2', -6, 0, .4, 6, 35, 3500, -.2, .6, .4); lay(t, 'rockfall', -12, .3, .4, 6, 35, 1800, .3, .5, .5)
    elif n == 'gravshift': lay(t, 'subdrop:1', -5, 0, .55, 5, 22, 160, 0, .1); lay(t, 'reverseswell', -16, -.9, .7, 1.4, 80, 4000, 0, .4)
    elif n == 'rise': lay(t, 'reverseswell', -13, 0, .6, 5, 90, 6000, 0, .5, .5); lay(t, 'shimmer', -19, .2, .7, 5, 200, 0, .4, .6, .6)
    elif n == 'waterrise': lay(t, 'waterflow', -14, 0, .6, 6, 60, 2500, p, .4, 1.); lay(t, 'underwater:1', -15, 0, .8, 6, 40, 900, -p, .3, .8)
    elif n == 'rumble': lay(t, 'rumble:1', -9, 0, .8, 6, 26, 400, 0, .2, .4)
    elif n == 'thud': lay(t, 'thud:2', -4, 0, .7, 1, 35, 0, 0, .3); lay(t, 'bodyfall:1', -8, 0, .8, 1.5, 50, 0, .1, .2)
    elif n == 'snap': lay(t, 'cablesnap', -3, 0, .6, 1.2, 80, 0, -.3, .5); lay(t, 'metalhit:1', -9, .01, .9, 2, 150, 0, .3, .4); lay(t, 'thunder:4', -15, 0, 1.6, .5, 400, 0, 0, .3)
    elif n == 'creak': lay(t, 'metalgroan:1', -9, 0, .7, 3, 60, 0, p, .35)
    elif n == 'breathbig': lay(t, 'cloth', -17, 0, .8, 2, 120, 0, 0, .15)
    elif n == 'heart': [(lay(t, 'heartbeat:1', -5, .95*k, .75, .9, 28, 700, 0, .1)) for k in range(int((q['d']-t+q['t0'])/.95))]
    elif n == 'ropestrain': bed(t, q['t0']+q['d'], 'ropecreak:1', -6, .6, 50, 0, -.2, .3)
    elif n == 'heave': lay(t, 'cloth', -13, 0, .7, 1.5, 80, 0, p, .2); lay(t, 'chaindrop:3', -10, .1, .55, 2, 50, 0, -p, .4)
    elif n in ('tap', 'taplow', 'tapmetal'): lay(t, 'knock:1', -9 if i != '11R' else -11, 0, .7, .4, 60, 2500 if i == '11K' else 0, 0, .8 if i == '11K' else .25)
    elif n in ('dropsfall', 'dripslow'): lay(t, 'drip:3', -14, 0, 1., q['d'], 200, 0, p, .5); lay(t, 'waterbig:2', -14, .1, 1.1, 2, 150, 0, -p, .4) if n == 'dropsfall' else None
    elif n == 'steps': [lay(t, 'thud:3', -13, .52*k, .95+.05*(k % 2), .4, 60, 3000, 0, .4) for k in range(5)]
    elif n in SMALL: [lay(t+d, *a) for d, a in SMALL[n]]
    elif n in LONG: bed(t, min(q['t0']+q['d'], t+LONG[n][0]), *LONG[n][1:])
    else: MISS.add('cue '+n)
# small things: [(seconds later, (sound, dB, extra, pitch, longest, low cut, high cut, pan, echo))]
SMALL = dict(
 freeze=[(-.25, ('reverseswell', -9, 0, 1.2, 1.2, 120, 0, 0, .4)), (0, ('glassbreak:1', -19, 0, .7, 1.2, 800, 0, .3, .5)), (0, ('chime', -10, 0, .45, 5, 60, 0, 0, .8)), (0, ('subdrop:1', -8, 0, .6, 3, 25, 130, 0, .1))], dropsteps=[(.078+.156*k, ('drip', -8, 0, .8+.05*k, .7, 150, 0, -.4+.06*k, .5)) for k in range(13)]+[(.078+.156*k, ('chime', -21, 0, .9+.07*k, 1.2, 300, 0, -.4+.06*k, .6)) for k in range(13)],
 rainback=[(.55, ('waterbig:2', -8, 0, .9, 3, 90, 0, -.2, .4)), (.6, ('waterbig:1', -12, 0, 1.1, 3, 150, 0, .4, .4))], spoton=[(0, ('metalslam:1', -10, 0, .8, 2.5, 60, 0, -.2, .6)), (0, ('buzz:2', -26, 0, .7, 1.2, 100, 1500, 0, .3))], biglaugh=[(0, ('crowdlaugh', -4, 0, 1., 4.5, 120, 0, 0, .35)), (.25, ('crowdlow:1', -13, 0, 1.05, 4, 200, 0, .2, .3))], tremble=[(0, ('shimmer', -20, 0, 1.3, 3, 400, 0, .1, .5)), (.9, ('chime', -15, 0, .6, 4, 120, 0, 0, .8)), (0, ('rumble:3', -17, 0, .8, 2.6, 28, 300, 0, .2))], dripfall=[(0, ('drip:1', -12, 0, 1.1, 1, 200, 0, 0, .5)), (.07, ('drip:2', -14, 0, 1.2, 1, 200, 0, .1, .5))],
 cheer=[(0, ('crowdcheer:2', -9, 0, 1., 6, 120, 0, 0, .3))], drop=[(0, ('metalhit:2', -9, 0, .8, 1.5, 60, 0, 0, .4))], clink=[(0, ('metaltap:1', -8, 0, 1.2, 1, 200, 0, 0, .4))], clink2=[(0, ('metaltap:1', -13, 0, 1.4, .6, 200, 0, .1, .4))], beep=[(0, ('beep:1', -16, 0, .9, .6, 200, 0, .1, .2))],
 laugh=[(0, ('crowdlow:1', -11, 0, 1.05, 3, 200, 0, 0, .3))], laugh2=[(0, ('crowdlow:1', -22, 0, 1.2, 1.5, 700, 4000, .2, .1))], phonecrowd=[(0, ('crowdcheer:1', -22, 0, 1.1, 3.5, 700, 3800, .2, .05))], mop=[(0, ('mop:2', -13, 0, 1, 1.8, 100, 0, -.2, .4))], taptable=[(0, ('knock:1', -14, 0, 1.1, .3, 100, 0, .1, .2))], tapcough=[(0, ('metalgroan:1', -17, 0, 1.3, .9, 200, 0, -.2, .2)), (.5, ('drip:1', -15, 0, 1.1, .8, 200, 0, -.2, .2))],
 drip=[(0, ('drip:3', -13, 0, 1, 1., 200, 0, 0, .5))], pour=[(0, ('pour:2', -13, 0, 1, 3, 150, 0, .1, .15))], buzz=[(0, ('buzz:2', -24, 0, .6, .5, 120, 900, .1, .05)), (.75, ('buzz:2', -24, 0, .6, .5, 120, 900, .1, .05))], boxdrop=[(0, ('metalhit:2', -10, 0, 1.1, 1.2, 100, 0, .1, .25)), (0, ('knock:1', -9, 0, .8, .4, 60, 0, .1, .2))], clinksoft=[(0, ('metaltap:1', -14, 0, 1.1, .8, 200, 0, 0, .4))],
 door=[(0, ('lockclick:2', -9, 0, 1, 2.4, 60, 0, .2, .25))], doorshut=[(0, ('metalslam', -8, 0, .8, 3, 40, 0, 0, .5)), (0, ('thud:1', -6, 0, .7, 1, 30, 0, 0, .3))], scrape=[(0, ('metalgroan:1', -14, 0, .8, 1.6, 200, 0, .1, .25))], scrapemetal=[(0, ('metalgroan:1', -12, 0, .9, 1.5, 150, 0, .1, .4))], scrapebig=[(0, ('metalgroan:2', -5, 0, .4, 5, 30, 3500, 0, .9)), (0, ('rockfall', -10, 0, .4, 5, 30, 1500, .3, .8))],
 buckle=[(0, ('lockclick:1', -12, 0, 1.2, .4, 200, 0, .1, .2))], ratchet=[(k*.09, ('lockclick:1', -15, 0, 1.5, .08, 300, 0, .1, .1)) for k in range(9)], beepok=[(0, ('beep:2', -17, 0, 1, .4, 200, 0, .2, .2)), (.16, ('beep:2', -17, 0, 1.3, .4, 200, 0, .2, .2))], nosignal=[(k*.3, ('beep:2', -18, 0, .8-.1*k, .3, 200, 0, .1, .1)) for k in range(3)],
 crack=[(0, ('cablesnap', -4, 0, .8, .8, 80, 0, 0, .3)), (0, ('rockcrack:1', -13, 0, 1.2, .6, 200, 0, .2, .3))], cable=[(0, ('metalgroan:2', -15, 0, .9, 3, 80, 0, -.3, .5))], echo=[(k*1.1, ('knock:1', -10-5*k, 0, .7-.03*k, .4, 60, 2600-300*k, .15*(-1)**k, .9)) for k in range(6)], rev=[(0, ('reverseswell', -18, 0, 1.4, 1.2, 200, 0, 0, .4))],
 beast=[(0, ('creature:1', -7, 0, .75, 2.6, 80, 0, 0, .6)), (.4, ('clicks:1', -14, 0, .9, 2, 200, 0, .3, .4))], winch=[(0, ('winch:1', -9, 0, 1.2, 2.6, 80, 0, .3, .5))], reel=[(0, ('winch:2', -10, 0, 1.6, 2.4, 100, 0, .1, .4))], crackrun=[(k*.22, ('rockcrack', -9-k % 3*2, 0, .8+.06*k, .7, 80, 0, -.7+.2*k, .5)) for k in range(8)], ropecatch=[(0, ('ropecreak:1', -7, 0, 1., .8, 80, 0, 0, .4)), (0, ('cloth:2', -8, 0, 1, .7, 80, 0, 0, .3))], jerk=[(0, ('ropecreak:2', -7, 0, .9, .5, 80, 0, 0, .4)), (0, ('thud:3', -8, 0, .9, .4, 50, 0, 0, .3))], ropelong=[(0, ('ropecreak:3', -6, 0, .7, 3, 60, 0, 0, .5))], slide=[(0, ('cloth:2', -8, 0, .7, 1.8, 80, 0, .2, .4)), (0, ('debris:1', -16, 0, 1.2, 1.8, 200, 0, .3, .4))],
 breath=[(k*1.5, ('cloth:3', -22, 0, .8, 1, 200, 3000, 0, .1)) for k in range(4)], clinkring=[(0, ('chime', -12, 0, .5, 5, 80, 0, 0, .8))], calmhit=[(0, ('chime', -10, 0, .35, 6, 50, 0, 0, .8)), (0, ('subdrop:1', -9, 0, .6, 3, 25, 120, 0, .1))], boomsoft=[(0, ('boom:2', -9, 0, .7, 4, 26, 700, 0, .6))], chainstop=[(0, ('chaindrop:2', -5, 0, .4, 3, 40, 0, 0, .7)), (0, ('thud:1', -5, 0, .6, 1, 30, 0, 0, .4))], hit=[(0, ('thud:2', -2, 0, .55, 1, 28, 900, 0, 0.))],
 wallfold=[(k*.7, ('rockhit', -7-k % 3*2, 0, .6+.05*k, 3, 40, 0, (-.8, .6, -.2, .8, 0)[k % 5], .7)) for k in range(9)]+[(0, ('rockfall:1', -7, 0, .6, 9, 40, 0, -.3, .6)), (1.4, ('debris:1', -9, 0, .7, 8, 60, 0, .5, .6))], stitch=[(k*.42, ('metaltap:1', -17, 0, .9+.05*k, .8, 300, 0, .3*(-1)**k, .8)) for k in range(14)], columnfall=[(0, ('rockhit', -4, 0, .55, 4, 35, 0, 0, .7)), (.1, ('rockfall:2', -6, 0, .7, 6, 40, 0, .3, .6)), (0, ('subdrop:1', -5, 0, .7, 3, 24, 130, 0, .1))])
# long things: (most seconds, sound, dB, pitch, low cut, high cut, pan, echo)
LONG = dict(crowd=(99, 'crowdcheer:3', -5, 1., 120, 0, 0., .3), crowdlow=(99, 'crowdlow:2', -9, 1., 150, 0, 0., .3), busgroan=(99, 'metalgroan:2', -9, .6, 40, 2500, .1, .4), rain=(99, 'rain:1', -13, 1., 250, 0, 0., .1), rainroom=(99, 'roomtone:1', -17, 1., 60, 5000, 0., .05), van=(99, 'van:1', -9, 1., 40, 3500, 0., .05), lift=(99, 'liftmotor:3', -7, .8, 40, 5000, 0., .3), shaftroom=(99, 'roomplant:1', -13, .8, 40, 3000, 0., .4), heat=(3, 'zap:2', -20, .8, 800, 0, .2, .2), stampede=(9, 'run:2', -6, 1.3, 60, 0, -.2, .4), bassout=(99, 'roomtone:2', -22, 1.2, 1500, 0, 0., .1), hold=(6, 'rumble:3', -8, .7, 28, 500, 0., .3),
 run=(3, 'run:2', -9, 1., 70, 0, 0., .4), air=(3, 'windflight:3', -9, .7, 60, 1800, 0., .4), oceandent=(6, 'underwater:1', -5, .5, 28, 700, 0., .5), columnbuild=(99, 'rockfall:2', -9, .5, 35, 2000, 0., .5), hum=(4, 'buzz:1', -24, .5, 50, 500, 0., .2), stretch=(8, 'metalgroan:2', -13, .35, 30, 1500, 0., .7))
PLACE = dict(stadium=[('crowdlow:2', -15, 1., 120, 0)], kitchen=[('roomtone:1', -20, 1., 60, 6000)], van=[('van:1', -13, 1., 40, 3000)], entrance=[('rain:1', -21, 1., 300, 6000), ('roomplant:2', -22, .8, 40, 900)], lift=[('liftmotor:3', -12, .8, 40, 4000)], deep=[('roomcave:1', -15, .8, 40, 5000), ('roomplant:1', -20, .7, 35, 900)], prison=[('roomcave:2', -14, .8, 35, 5000), ('rumble:1', -17, .7, 26, 200)])
BEDS = dict(  # shot: (sound, dB, pitch, low cut, high cut, pan, from, to)
 **{k: [('zapbed', -9, .7, 150, 5000, .1)] for k in ('9J', '9K', '11L', '11M')}, **{k: [('windflight', -5, 1., 90, 0, 0.), ('zapbed', -15, .7, 200, 5000, .3)] for k in ('11C', '11G', '11H', '11I')},
 **{'11B': [('metalgroan:2', -7, .8, 60, 0, -.3), ('metalgroan:1', -12, .6, 60, 0, .4)], '11E': [('metalgroan:2', -6, .7, 50, 0, .3), ('windflight', -10, .9, 80, 0, -.2)], '11F': [('metalgroan:2', -13, .9, 60, 0, .3)], '11A': [('rumble:1', -5, .7, 26, 500, 0.)], '11J': [('windflight', -7, 1.1, 90, 0, 0.)], '11N': [('rumble:1', -8, .8, 26, 500, 0.)], '11Q': [('underwater:1', -13, .7, 50, 1200, 0.)]})
def main():
    place = lambda q: 'prison' if 'prison' in q['sets'] else q['sets'][-1]; qs = shots.SH[ids.index(A):ids.index(B)+1]; j = 0
    while j < len(qs):   # one bed for as long as the place stays the same
        k = j
        while k+1 < len(qs) and place(qs[k+1]) == place(qs[j]): k += 1
        [bed(qs[j]['t0']-.25, qs[k]['t0']+qs[k]['d']+.25, n, db, p_, lo, hi, 0, 0, .3, .3) for n, db, p_, lo, hi in PLACE[place(qs[j])]]; j = k+1
    for q in qs:
        ROOM[0] = ECHO[place(q)]
        for n, db, k, lo, hi, p in BEDS.get(q['id'], []): bed(q['t0']-.1, q['t0']+q['d']+.15, 'rumble:3' if n == 'zapbed' else n, db, k, 28 if n == 'zapbed' else lo, 260 if n == 'zapbed' else hi, p, .15, .25, .3); [zap(q['t0']+x, (-.7, .7, .2)[j % 3], -17) for j, x in enumerate(np.arange(.5, q['d'], 1.15))] if n == 'zapbed' else None
        for t, n in q['fx']:
            if n not in ('prison', 'rainroom', 'shaftroom'): cue(q, q['t0']+t, n)
    r = np.random.default_rng(5); t = np.arange(int(2.6*SR))/SR; ir = np.stack([r.standard_normal(len(t)) for _ in (0, 1)], 1)*(np.exp(-t/.62)*np.minimum(1, t/.02))[:, None]; ir[:int(.03*SR)] = 0; ir = cut(ir, 120, 3800); ir /= np.sqrt((ir**2).sum(0)); ir = ir.astype('f4'); W = np.stack([fftconvolve(E[:, c], ir[:, c])[:N] for c in (0, 1)], 1); X = F+W*.55
    for th, w in HOLD:
        b = int((th-T0)*SR); a = max(0, b-int((w+.12)*SR)); m = np.full(b-a, .05); k = int(.12*SR); m[:k] = np.linspace(1, .05, k); m[-130:] = np.linspace(.05, 1, 130); X[a:b] *= m[:, None]
    w = wave.open(HERE+'/../work/'+('audio7' if os.environ.get('OPEN') == '1' else 'audio5')+'/voices.wav'); w.setpos(int(T0*w.getframerate())); V = np.frombuffer(w.readframes(N), np.int16)/32000.; V = np.pad(V, (0, N-len(V)))
    H = SR//50; nb = N//H; on = np.convolve((V[:nb*H].reshape(nb, H)**2).mean(1)**.5, np.ones(9)/9, 'same') > .010; eb = np.convolve((X[:nb*H]**2).mean(1).reshape(nb, H).mean(1), np.ones(9)/9, 'same')**.5; g = np.where(np.convolve(on, np.ones(11), 'same') > 0, np.minimum(1, .034/np.maximum(eb, 1e-5)), 1.); g = np.array([g[max(0, j-4):j+7].min() for j in range(nb)]); g = np.convolve(np.pad(g, 8, 'edge'), np.hanning(17)/np.hanning(17).sum(), 'valid'); X *= np.interp(np.arange(N), np.arange(nb)*H+H/2, g)[:, None]
    M = X*.62+V[:, None]*1.2; e = np.abs(M).max(1); from_ = np.maximum(1, e/.80); k = int(.004*SR)
    from scipy.ndimage import maximum_filter1d, uniform_filter1d
    M = M/uniform_filter1d(maximum_filter1d(from_, 2*k+1), 2*k+1)[:, None]; M = np.clip(M, -.89, .89)   # a limiter, not distortion
    for f, y in ((sys.argv[1], M), (sys.argv[1].replace('.wav', '-effects.wav'), X*.5/max(.5, np.abs(X).max()))):
        o = wave.open(f, 'wb'); o.setnchannels(2); o.setsampwidth(2); o.setframerate(SR); o.writeframes((y*32000).astype(np.int16).tobytes()); o.close()
    print('peak %.2f rms %.3f' % (np.abs(M).max(), np.sqrt((M**2).mean())), 'side/mid %.2f' % (np.std(M[:, 0]-M[:, 1])/np.std(M.sum(1))), 'missing', sorted(MISS))
if __name__ == '__main__': main()
