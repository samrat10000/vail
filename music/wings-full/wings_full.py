"""WINGS, the full track (about 2 minutes), from ../openers/openers.py.   python wings_full.py
Writes wings-full.wav (everything) and wings-guitar.wav (the same song on electric guitar alone).
The guitar is real: recorded notes (CC0), see guitar.py."""
import sys, tempfile, time, wave
from multiprocessing import Pool
from pathlib import Path
import numpy as np
from scipy import signal
sys.path.insert(0, str(Path(__file__).resolve().parent))
import guitar as GT
HERE = Path(__file__).resolve().parent; OP = HERE.parent/'openers/openers.py'
sys.argv = [str(OP), 'wings']; _file = __file__; __file__ = str(OP)
exec(OP.read_text(encoding='utf-8').split('def wings():')[0])              # the opener's instruments, unchanged
__file__ = _file; HERE = Path(_file).resolve().parent; BAR = 4*Q; TMP = Path(tempfile.gettempdir())/'veil-wings-full'; TMP.mkdir(exist_ok=True); T0 = 0.

def put(bus, a, t, g=1., pan=0.):
    a = np.asarray(a, np.float32); a = np.repeat(a[:, None], 2, 1) if a.ndim == 1 else a
    B = BUS.setdefault(bus, np.zeros((NS, 2), np.float32)); i = max(0, int((t-T0)*SR)); n = min(len(a), NS-i)
    if n > 0: B[i:i+n] += a[:n]*np.float32(g)*np.array([min(1, 1-pan), min(1, 1+pan)], np.float32)

# ---- the guitar (recorded notes; see guitar.py)
def chug(r, t, g=1.):
    for b in ('rhyL', 'rhyR'):
        for j, o in enumerate((0, 7)): y = GT.play('gtr_di', [(.17, r+o)], R, vib=0, rel=.05); x = np.arange(len(y))/SR; put(b, GT.filt(y, 1100, 'low', 1)*np.exp(-x*16)*1.5, t+.004*j+R.uniform(0, .006), g*(1, .8)[j])
def power(r, t, d, g=1., buses=('rhyL', 'rhyR'), strum=.005):
    for b in buses:
        late = R.uniform(0, .007)
        for j, o in enumerate((0, 7, 12)): put(b, GT.play('gtr_di', [(d, r+o)], R, vib=0, rel=.06), t+strum*j+late, g*(1, .8, .6)[j])
def lick(notes, t, g=1., bend=0., bus='lead', shake=.35): put(bus, GT.play('gtr_di', notes, R, scoop=bend, vib=shake), t+R.uniform(-.004, .006), g)
def lead(m, t, d, g=1., bend=2., bus='lead', shake=.35): lick([(d, m)], t, g, bend if d > .75 else 0, bus, shake)
def clean(m, t, g=1., pan=0.): put('clean', GT.filt(GT.play('gtr_di', [(2.4, m)], R, vib=0, rel=.3), 5200, 'low'), t, g*.048, pan)

# ---- the song: F minor, then one step higher at the end
CH = ((29, (60, 65, 68, 72)), (25, (61, 65, 68, 72)), (32, (60, 63, 68, 75)), (24, (60, 64, 67, 70)))
CB = ((25, (61, 65, 68, 72)), (27, (58, 63, 67, 70)), (29, (60, 65, 68, 72)), (24, (60, 64, 67, 70)))
TA = ((0, 0, 72, .22, 1), (0, .5, 72, .22, 1), (0, 1, 79, 1.9, 5), (0, 3, 77, .45, 2), (0, 3.5, 75, .45, 1), (1, 0, 77, .22, 1), (1, .5, 77, .22, 1), (1, 1, 80, 1.9, 3), (1, 3, 79, .9, 2),
      (2, 0, 75, .22, 1), (2, .5, 75, .22, 1), (2, 1, 84, 1.45, 7), (2, 2.5, 82, .7, 2), (2, 3.25, 79, .7, 2), (3, 0, 79, .22, 1), (3, .5, 79, .22, 1), (3, 1, 82, 1.45, 3), (3, 2.5, 80, .45, 1), (3, 3, 76, .95, 2))
TB = ((0, 0, 80, .22, 1), (0, .5, 80, .22, 1), (0, 1, 84, 1.9, 4), (0, 3, 82, .45, 1), (0, 3.5, 80, .45, 1), (1, 0, 79, .22, 1), (1, .5, 79, .22, 1), (1, 1, 87, 1.45, 5), (1, 2.5, 84, .7, 1), (1, 3.25, 82, .7, 1),
      (2, 0, 84, .22, 1), (2, .5, 84, .22, 1), (2, 1, 80, 1.9, 2), (2, 3, 79, .45, 1), (2, 3.5, 77, .45, 1), (3, 0, 79, 1.4, 3), (3, 1.5, 82, .95, 2), (3, 2.5, 76, 1.4, 1))
def voice(T, b, sh=0, g=1.): [ghost(m+sh, at(b+i, q), d*Q, g, s) for i, q, m, d, s in T]
def solo(T, b, sh=0, g=1., bus='lead'):
    """one pick stroke per phrase: after a long note the next small steps are pulled off or slid on the same string"""
    i = 0
    while i < len(T):
        k, q, m, d, _ = T[i]; run = [(q, m, d)]; j = i+1
        while d > 1 and j < len(T) and T[j][0] == k and abs(T[j][2]-run[-1][1]) <= 5 and len(run) < 3: run.append((T[j][1], T[j][2], T[j][3])); j += 1
        L = [((run[x+1][0] if x+1 < len(run) else r[0]+r[2]*(.97 if r[2] > .3 else .8))-r[0]) for x, r in enumerate(run)]
        lick([(l*Q, r[1]+sh) for l, r in zip(L, run)], at(b+k, q), g, 2 if d > 1.8 else 1 if d > 1 else 0, bus); i = j
def bar(b, r, pad, u, i=0, riff=0, fill=0, sh=0, dbl=0):
    """one bar of the drop: deep bass, kick on 1, 2-and, 3-and, snare on 3"""
    r += sh; pad = tuple(p+sh for p in pad)
    for s, e in ((0, 1.5), (1.5, 2.5), (2.5, 4)): sub(r, at(b, s), (e-s)*Q-.03, 1.); kick(at(b, s), 1., 1, 50)
    wall(pad, at(b), 3.95*Q, .7+.35*u, (1100, 2400+1300*u)); choir(pad[:3], at(b), 3.9*Q, .26+.16*u)
    snare(at(b, 2), .8+.15*u); i % 2 and kick(at(b, 3.75), .7, .5); i % 4 == 1 and snare(at(b, 3.5), .3)
    for e in range(16): hat(at(b, e/4), (.6 if e % 4 == 2 else .32), 38 if e % 8 == 6 else 90, .3 if e % 2 else -.3)
    if i % 2: [hat(at(b, q), .4, 110) for q in (3.33, 3.67)]
    if fill: [snare(at(b, 3+e/8), .2+.08*e) for e in range(8)]
    G = r+12 if r+12 >= 36 else r+24
    if riff == 1: [power(G, at(b, s), (e-s)*Q-.05, .8) for s, e in ((0, 1.5), (1.5, 2.5), (2.5, 4))]
    if riff == 2:
        power(G, at(b), 1.0*Q); power(G, at(b, 1.5), .75*Q); power(G, at(b, 2.5), .9*Q)
        for q in (1., 1.25, 2.25, 3.5, 3.75): chug(G, at(b, q))
    if dbl: [kick(at(b, q), .55, .3) for q in (.5, .75, 1.75, 2.75, 3.25, 3.5)]
def quiet(b, r, pad, g=1.):
    ar = (r+24, pad[0], pad[1], pad[2], pad[3], pad[2], pad[1], pad[2])
    for e in range(16): clean(ar[e % 8]+(12 if e in (9, 12) else 0), at(b, e/4), g*(1. if e % 4 == 0 else .7), (-.4, .4)[e % 2])

def s_open():
    boom(0, .9); ghost(72, .0, 1.5*Q, .9, 5); lead(60, 0, 1.5*Q, .8, 3, 'only'); wall((53, 60, 63, 68), 0, 3.4*Q, .5, (300, 900)); sub(29, 0, 3.3*Q, .42, 2, growl=.15)
    for q, m, d in ((1.5, 72, .22), (2, 72, .22), (2.5, 79, .95)): ghost(m, at(0, q), d*Q, .9, 2); lead(m-12, at(0, q), d*Q, 1, 1, 'only')
    [hat(at(0, q/4), .3+.04*q) for q in range(4, 14)]; suck(at(0, 3.45), 2.2*Q, 1.); back(80, at(0, 3.45), 1.5*Q, .7); CUTS.append((at(0, 3.47), at(1)))
    boom(at(1), 1.1); crash(at(1), .25); power(41, at(0), 3.3*Q, .55)
    for i in range(4): bar(1+i, *CH[i], .1, i, 0)
    voice(TA, 1); solo(TA, 1, -12, 1, 'only'); [power(CH[i][0]+12, at(1+i, a), d*Q, .75, ('onlyL', 'onlyR')) for i in range(4) for a, d in ((0, 1.45), (1.5, .95), (2.5, 1.45))]
def s_drop1():
    boom(at(5), .9); crash(at(5), .3)
    for i in range(4): bar(5+i, *CB[i], .45, i, 1, fill=i == 3)                                    # the guitar walks in under the voice
    voice(TB, 5, 0, .95); solo(TB, 5, -12, 1, 'only'); [lead(m, at(5+i, q), d*Q, .7, 2) for i, q, m, d in ((1, 3, 70, .9), (3, 2.5, 64, 1.4))]
def s_break():
    boom(at(9), .8)
    for i in range(4):
        r, p = CH[i]; quiet(9+i, r, p, 1.); choir((p[0], p[1], p[2]), at(9+i), 3.95*Q, .30, .6, 1.4); sub(r, at(9+i), 3.9*Q, .30, 1.6, growl=.05, rel=.4); wall(p, at(9+i), 3.95*Q, .3, (300, 700), .5, .8)
    for i, q, m, d in ((0, 0, 72, 2.4), (0, 2.5, 75, 1.4), (1, 0, 77, 3.4), (2, 0, 75, .4), (2, .5, 75, .4), (2, 1, 80, 2.8), (3, 0, 79, 1.9), (3, 2, 76, 1.9)): ghost(m, at(9+i, q), d*Q, .62, 2, 3800)
    for i in range(4):                                                                         # the climb: muted strings, drums getting closer
        b = 13+i; r, p = CB[i]; u = (i+1)/4; G = r+12 if r+12 >= 36 else r+24
        N = 16 if i < 3 else 14
        for e in range(N): chug(G, at(b, e/4), (.55+.45*u)*(1. if e % 4 == 0 else .7)); e % 2 == 0 and hat(at(b, e/4), .2+.25*u)
        sub(r, at(b), N/4*Q-.03, .35+.4*u, 2.6, growl=.3*u); choir(p[:3], at(b), N/4*Q, .22+.2*u, .3, .3); wall(p, at(b), N/4*Q, .3+.5*u, (300+300*i, 900+600*i), .1, .1)
        for q in range(4 if i < 2 else 0): kick(at(b, q), .5+.2*i, .5, 50)
        if i > 1: [snare(at(b, q/(2 if i == 2 else 4)), .25+.45*q/(8 if i == 2 else 14)+(.1 if i == 3 else 0)) for q in range(8 if i == 2 else 14)]
        lead(p[3], at(b), (3.8 if i < 3 else 3.3)*Q, .45+.12*i, 1)
    for i, q, m, d in ((0, 1, 80, 2.8), (1, 1, 82, 2.8), (2, 1, 84, 2.8), (3, 0, 79, .22), (3, .5, 79, .22), (3, 1, 88, 2.3)): ghost(m, at(13+i, q), d*Q, .75, 3)
    suck(at(16, 3.45), 3.4*Q, 1.4); CUTS.append((at(16, 3.47), at(17)))
def s_drop2():
    boom(at(17), 1.2); crash(at(17), .4); boom(at(21), .8); crash(at(21), .3)
    for i in range(8): bar(17+i, *(CH+CB)[i], .8, i, 2, fill=i in (3, 7))
    solo(TA, 17, -12, 1.); [ghost(m, at(17+i, q), d*Q, .55, s) for i, q, m, d, s in TA if d > 1]                  # the guitar takes the song, the voice answers
    solo(TB, 21, -12, 1.); solo(TB, 21, 0, .45, 'lead2'); voice(TB, 21, 0, .85)
def s_alone():
    # everything leaves; one guitar
    [power(r, at(25, q), d*Q, .8, strum=.016) for q, r, d in ((0, 41, 3.95), (4, 37, 1.95), (6, 36, 1.4))]; boom(at(25), .8)
    for q, ns, bd in ((0, ((.4, 72),), 0), (.5, ((.4, 72),), 0), (1, ((2.45, 79), (.5, 77)), 2), (4, ((1.45, 80), (.5, 79), (.25, 77), (.25, 75), (.5, 76)), 1), (7, ((.22, 72),), 0), (7.25, ((.22, 72),), 0)): lick([(d*Q, m) for d, m in ns], at(25, q), .95, bd)
    choir((53, 60, 65), at(25, 1), 5*Q, .22, 1.5, 1.); suck(at(26, 3.45), 2.4*Q, 1.2); CUTS.append((at(26, 3.5), at(27)))
    # one step higher: all of it
    boom(at(27), 1.3); crash(at(27), .5); boom(at(31), .9); crash(at(31), .35)
    for i in range(8): bar(27+i, *(CH+CB)[i], 1., i, 2, fill=i in (3, 7), sh=2, dbl=i > 3)
    solo(TA, 27, -10, 1.); solo(TA, 27, 2, .55, 'lead2'); voice(TA, 27, 2, .9); solo(TB, 31, -10, 1.); solo(TB, 31, 2, .55, 'lead2'); voice(TB, 31, 2, 1.)
    t = at(35)
    for s, d in ((0, .2), (.5, .2), (1, 3.2)):                                                    # tap, tap, and the last long one
        x = t+s*Q; big = d > 1; boom(x, 1.2 if big else .8, 3.4 if big else .42); kick(x, 1., .5, 50); sub(31, x, d*Q, 1., rel=1.6 if big else .1); power(43, x, d*Q, 1.); wall((55, 62, 67, 74), x, d*Q, 1., (3200, 500), rel=2.5 if big else .1); choir((55, 62, 67, 74), x, d*Q, .5, .01, 3. if big else .12)
        lead(79 if big else 74, x, d*Q, .9, 3 if big else .3); ghost(86 if big else 79, x, d*Q, .8, 3)
    crash(t+Q, .5); gong(t+Q, .35)
PARTS = dict(open=(s_open, 0, 5), drop1=(s_drop1, 5, 9), brk=(s_break, 9, 17), drop2=(s_drop2, 17, 25), end=(s_alone, 25, 36.2)); TOTAL = int((at(36)+6.5)*SR)
def work(n):
    global NS, T0, BUS, KICKS, CUTS, R
    f, a, b = PARTS[n]; T0 = at(a); NS = min(int((at(b-a)+6)*SR), TOTAL-int(T0*SR)); BUS.clear(); KICKS.clear(); CUTS.clear(); R = np.random.default_rng(len(n)*7+a)
    s = time.time(); f(); [np.save(TMP/('%s-%s.npy' % (n, k)), v) for k, v in BUS.items()]; return n, list(BUS), list(KICKS), list(CUTS), time.time()-s

# ---- the amp: tight low end, two stages of drive at 4x speed, a speaker cabinet
def amp(x, gain): return GT.amp(x, gain)
def echo(x, beats, fb, cut=2600): D = int(beats*Q*SR); e = np.zeros_like(x); [e.__setitem__(slice(k*D, None), e[k*D:]+(x[:-k*D][:, ::-1] if k % 2 else x[:-k*D])*fb**k) for k in (1, 2, 3)]; return x+filt(e, cut, 'low')
db = lambda z: 20*np.log10(np.sqrt(np.mean(z**2))+1e-9)
def save(name, y): w = wave.open(str(HERE/name), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1)*32000).astype('<i2').tobytes()); w.close()
def master(mix, ref, level):
    mix = filt(mix, 26, 'high'); f = np.ones(TOTAL); k = int(3.5*SR); f[-k:] = np.linspace(1, 0, k)**1.6; mix *= f[:, None]; K = level/np.sqrt(np.mean(mix[int(at(ref)*SR):int(at(ref+6)*SR)]**2)); y = np.tanh(mix*K)
    p = np.abs(y).max(1); h = int(.005*SR); a = np.minimum(1, .86/np.maximum(maximum_filter1d(p, 2*h+1), 1e-6)); y *= np.minimum(signal.sosfiltfilt(signal.butter(1, 12, fs=SR, output='sos'), a), a)[:, None]; y *= min(1, .87/np.abs(signal.resample_poly(y, 4, 1, axis=0)).max()); print('  limiter %.1f dB, clipped %.2f%%' % (20*np.log10(max(1, p.max()/.86)), 100*np.mean(np.abs(mix*K) > 1))); return y, K
MIX = dict(voice=(3.6, .75, 1.3), choir=(3.4, .6, 1.7), wall=(2.6, .4, 2.0), sub=(0, 0, 1.05), dirt=(1.2, .12, 2.0), drums=(.9, .07, 1.5), snare=(1.9, .45, 1.9), hats=(1., .15, 2.0), boom=(2.6, .2, .8), hall=(2.5, .3, 1.6), air=(2., .4, 1.1), clean=(3.4, .6, 1.9))
def main():
    s = time.time(); global BUS
    with Pool(3) as p: res = p.map(work, PARTS, chunksize=1)
    print('parts', ' '.join('%s %.0fs' % (r[0], r[4]) for r in res)); names = sorted({b for r in res for b in r[1]}); kicks = [k for r in res for k in r[2]]; cuts = [c for r in res for c in r[3]]
    def load(b):
        o = np.zeros((TOTAL, 2), np.float32)
        for r in res:
            if b in r[1]: v = np.load(TMP/('%s-%s.npy' % (r[0], b))); i = int(at(PARTS[r[0]][1])*SR); v = v[:TOTAL-i]; o[i:i+len(v)] += v
        return o
    duck = np.ones(TOTAL); x = np.arange(int(.5*SR))/SR
    for t, d in kicks: i = int(t*SR); n = min(len(x), TOTAL-i); duck[i:i+n] = np.minimum(duck[i:i+n], 1-.78*d*np.clip(1-x[:n]/.34, 0, 1)**1.4)
    duck = signal.sosfiltfilt(signal.butter(1, 60, fs=SR, output='sos'), duck)[:, None]; gt = np.ones(TOTAL); k = int(.012*SR)
    for a, b in cuts: i, j = int(a*SR), int((b-.002)*SR); gt[i:i+k] = np.linspace(1, 0, k); gt[i+k:j] = 0
    gt = gt[:, None]; band = np.zeros((TOTAL, 2), np.float32); L = {}
    gl = lambda b: load(b).mean(1) if b in names else np.zeros(TOTAL, np.float32); stereo = lambda l, r, w=.85: np.stack([l+(1-w)*r, r+(1-w)*l], 1)
    from concurrent.futures import ThreadPoolExecutor
    def one(n):
        y = load(n)
        if n == 'voice': y = filt(echo(y, .75, .34), 230, 'high')
        if n in ('choir', 'wall'): y = filt(y, 130, 'high')
        if n == 'clean': y = echo(y+.35*np.roll(y, int(.013*SR), 0)[:, ::-1], .75, .4)
        a, w, g = MIX[n]; y = room(y, a, w) if w else y; return n, (y*g*(duck if n not in ('drums', 'snare', 'boom', 'hall') else 1)*gt).astype(np.float32)
    lp = lambda x: echo(np.repeat(x[:, None], 2, 1), .75, .30, 3000)
    G = {'rL': (('rhyL',), 8), 'rR': (('rhyR',), 8), 'oL': (('onlyL',), 8), 'oR': (('onlyR',), 8), 'ld': (('lead',), 20), 'l2': (('lead2',), 20), 'on': (('only',), 20)}
    [GT.cabinet(q) for q in (8, 20)]
    with ThreadPoolExecutor(3) as ex:
        A = dict(zip(G, ex.map(lambda k: amp(gl(G[k][0][0]), G[k][1]).astype(np.float32), G)))
        for n, y in ex.map(one, [n for n in names if n in MIX]): L[n] = y; band += y
    rhy = room(stereo(A['rL'], A['rR']), 1.3, .10); ld = room(lp(A['ld']), 2.8, .34)*.9; l2 = room(lp(A['l2'])*np.array([.45, 1.]), 2.8, .4)
    sd = 1-(1-duck)*.45; rhy, ld, l2 = rhy*GR*sd*gt, ld*GL*sd*gt, l2*GL*.8*sd*gt; L.update(rhythm=rhy, lead=ld, lead2=l2); mix = band+rhy+ld+l2
    mid = filt(filt(mix, 330, 'high', 1), 950, 'low', 1); top = filt(mix, 2400, 'high'); mix = mix-.28*mid+.75*top+.5*filt(np.tanh(9*filt(mix, 1500, 'high'))/9, 3200, 'high')
    y, K = master(mix, 28, .285); save('wings-full.wav', y)
    for b in range(0, 37): i, j = int(at(b)*SR), min(TOTAL, int(at(b+1)*SR)); print('bar %2d %5.1fs %6.1f | ' % (b, at(b), db(y[i:j])), ' '.join('%s %.0f' % (n, db(v[i:j]*K)) for n, v in L.items() if db(v[i:j]*K) > -40))
    # guitar alone: the parts the voice sang are played on the same lead guitar
    ol = room(lp(A['on']), 3., .4); g = rhy/GR*.55+room(stereo(A['oL'], A['oR']), 1.6, .15)*.5*gt+(ld/GL)*1.05+l2/GL+ol*.95*gt+L['clean']*2.3; z, _ = master(g, 28, .20); save('wings-guitar.wav', z)
    print('guitar', ' '.join('%.0f' % db(z[int(at(b)*SR):int(at(b+1)*SR)]) for b in range(37))); print('total %.0fs' % (time.time()-s))
GR, GL = .44, .51
if __name__ == '__main__': main()
