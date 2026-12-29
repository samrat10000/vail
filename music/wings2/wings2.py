"""WINGS 2: the opener rebuilt to feel like the reference (own notes, no guitar).   python wings2.py stems | mix REF.wav
stems: renders each layer. mix: finds layer levels so that loudness by band, before and after every kick, matches REF (levels only; nothing is copied)."""
import sys, tempfile
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.optimize import nnls
HERE = Path(__file__).resolve().parent; MODE = sys.argv[1]; REF = sys.argv[2] if len(sys.argv) > 2 else ''; VAR_ = sys.argv[3] if len(sys.argv) > 3 else 'a'; _f = __file__
OP = HERE.parent/'openers/openers.py'; sys.argv = [str(OP), 'wings']; __file__ = str(OP); exec(OP.read_text(encoding='utf-8').split('def wings():')[0]); __file__ = _f; HERE = Path(_f).resolve().parent
TMP = Path(tempfile.gettempdir())/'veil-wings2'; TMP.mkdir(exist_ok=True); MAIN, DROP, END = 1, 5, 9; LEN = at(END)+7; NS = int(LEN*SR); RNG = R
# own bass line, a new root on almost every kick (F minor): (beat, length, note)
BL = [[(0, 1.5, 29), (1.5, 1, 32), (2.5, 1.5, 27)], [(0, 1.5, 25), (1.5, 1, 25), (2.5, 1.5, 32)], [(0, 1.5, 29), (1.5, 1, 27), (2.5, 1.5, 34)], [(0, 1.5, 25), (1.5, 1, 27), (2.5, 1.5, 24)]]
BD = [[(0, 1.5, 25), (1.5, 1, 29), (2.5, 1.5, 32)], [(0, 1.5, 27), (1.5, 1, 34), (2.5, 1.5, 24)], [(0, 1.5, 29), (1.5, 1, 25), (2.5, 1.5, 27)], [(0, 1.5, 22), (1.5, 1, 25), (2.5, 1.5, 24)]]
# the wail: very few, very long notes that lean on each other
WL = [(0, 4, 68), (4, 2.5, 67), (6.5, 1.5, 68), (8, 4, 72), (12, 2.5, 68), (14.5, 1.4, 67)]; WD = [(0, 2.5, 77), (2.5, 5.5, 75), (8, 2.5, 72), (10.5, 1.5, 73), (12, 4, 72)]
VO = [(1, 0, 72, .3), (1, .5, 72, .3), (1, 1, 79, 2.6), (2, 1, 80, 1.4), (2, 2.5, 79, 1.4), (3, 0, 75, .3), (3, .5, 75, .3), (3, 1, 84, 2.8), (4, 0, 82, 1.4), (4, 1.5, 79, 1.7)]
VD = [(5, 0, 84, 2.4), (5, 2.5, 80, 1.4), (6, 0, 82, .3), (6, .5, 82, .3), (6, 1, 79, 2.8), (7, 0, 84, 1.4), (7, 1.5, 87, 2.4), (8, 0, 85, 1.4), (8, 1.5, 84, .9), (8, 2.5, 79, 1.4)]
def bass(m, t, d, rel=.05):
    n = int((d+rel)*SR); x = np.arange(n)/SR; f = hz(m)*(1+.35*np.exp(-x*45)); ph = 2*np.pi*np.cumsum(f)/SR; e = shape(n, d, .012, rel)
    put('sub', np.sin(ph)*e, t)
    lo = .6*np.sin(2*ph+.5)+.75*np.sin(3*ph+1.1)+.4*np.sin(2.012*ph)+.35*np.sin(4*ph)+.3*np.sin(3.015*ph); put('punch', np.tanh(1.6*lo)*e, t)                       # the body a small speaker can play
    for p, det in ((-.7, .994), (.7, 1.006)): s = sum(np.sin(k*ph*det+k*k*.7)/k**.8 for k in range(3, 30)); s = np.tanh(1.8*s); put('growl', filt(filt(s, 150, 'high'), 1500, 'low')*e, t, 1, p)
def wail(m, t, d, prev):
    """a stack of slightly different voices and saws gliding from the last note; later crushed together"""
    n = int((d+.25)*SR); x = np.arange(n)/SR; r = RNG
    for j in range(7):
        det = (j-3)*.055; vib = .10*np.sin(2*np.pi*(4.6+.23*j)*x+j)*np.clip((x-.3)/.6, 0, 1); p = m-12+det+vib+(prev-m)*np.exp(-(x/.075)**1.5); ph = np.cumsum(hz(p))/SR+r.random(); s = 2*(ph % 1)-1
        put('wail_s', filt(filt(s, 480, 'high'), 5200, 'low')*shape(n, d, .06, .25), t, .3, (j-3)/4)
    sc = (m-prev)*.9 if abs(m-prev) < 8 else 3
    for lay in (0, 1, 0, 1):                                                                    # recorded: singers low and high, violins, cellos
        j = r.uniform(-.06, .06); put('wail', play(WOM, m+j, d, 5, sc, .1, .05, .25, lay, .12), t+r.uniform(0, .02), 1.3, (-.5, .5)[lay]); put('wail', play(WOM, m-12+j, d, 0, sc, .1, .05, .25, lay, .12), t+r.uniform(0, .02), 1.3, (.4, -.4)[lay])
        put('wail', play(VN, m+j, d, 0, sc, .1, .06, .25, lay, .1)*4, t+r.uniform(0, .025), 1., (.6, -.6)[lay]); put('wail', play(MEN, m-12+j, d, 0, sc, .1, .06, .25, lay, .1), t+r.uniform(0, .02), .8, (.2, -.2)[lay])
def thump(t, g=1.):
    n = int(.5*SR); x = np.arange(n)/SR; y = np.sin(2*np.pi*np.cumsum(44+115*np.exp(-x*30))/SR)*np.exp(-x*7)*np.clip(x/.004, 0, 1); put('kick', np.tanh(2.4*y), t, g); put('tick', filt(filt(RNG.standard_normal(n), 900, 'high'), 5000, 'low')*np.exp(-x*90), t, g); KICKS.append((t, 1.))
def stems():
    boom(0, .9); ghost(72, 0, 1.5*Q, .9, 5); [ghost(m, at(0, q), d*Q, .9, 2) for q, m, d in ((1.5, 72, .22), (2, 72, .22), (2.5, 79, .95))]; bass(29, 0, 3.4*Q); wail(68, 0, 3.4*Q, 60); suck(at(0, 3.45), 2.4*Q, 1.); CUTS.append((at(0, 3.5), at(1)))
    for B0, BB, W in ((MAIN, BL, WL), (DROP, BD, WD)):
        for i in range(4):
            for q, l, m in BB[i]:
                if not (B0 == MAIN and i == 3 and q == 2.5): bass(m, at(B0+i, q), l*Q-.02); thump(at(B0+i, q))
                else: bass(m, at(B0+i, q), 1.*Q); thump(at(B0+i, q))
            snare(at(B0+i, 2), 1.); [hat(at(B0+i, e/2), .7 if e % 2 else .4, 30, .3*(-1)**e) for e in range(8)]; [hat(at(B0+i, q), .35, 90) for q in (2.75, 3.25, 3.75)]
            pc_ = ((53, 60, 65, 68), (53, 56, 61, 68), (53, 60, 63, 68), (51, 55, 60, 67))[i]; choir(pc_, at(B0+i), 3.95*Q, .5, .3, .8)
        prev = 60
        for q, l, m in W: wail(m, at(B0, q), l*Q-.03 if not (B0 == MAIN and q == 14.5) else 1.*Q, prev); prev = m
    [ghost(m, at(b, q), d*Q, 1., 3 if d > 1 else 1) for b, q, m, d in VO+VD]
    suck(at(DROP, -.5), 2.*Q, 1.2); CUTS.append((at(DROP, -.5), at(DROP))); boom(at(MAIN), 1.); boom(at(DROP), 1.3); crash(at(DROP), .4); back(84, at(DROP, -.5), 1.4*Q, .6)
    t = at(END); boom(t, 1.2); thump(t); bass(29, t, 2*Q, 1.8); wail(77, t, 2*Q, 75); choir((53, 60, 65, 72), t, 2*Q, .6, .02, 3.); ghost(84, t, 2*Q, .9, 3)
    for k, v in BUS.items(): np.save(TMP/(k+'.npy'), v.astype(np.float32))
    np.save(TMP/'k.npy', np.array(KICKS)); np.save(TMP/'c.npy', np.array(CUTS))
BANDS = ((25, 70), (70, 160), (160, 400), (400, 1200), (1200, 3500), (3500, 9000), (9000, 15000)); WAIL, VOICE = -29, -30; VAR = VAR_; SAW, DRV, AIR = dict(a=(.0, 1.6, 1.), b=(.0, 3.2, 1.), c=(.3, 2.2, 1.))[VAR]; STEPS = (.03, .06, .1, .15, .2, .3, .45, .6, .8)
def table(x, sr, hits):
    o = np.zeros((len(BANDS), len(STEPS)))
    for i, (a, b) in enumerate(BANDS):
        y = signal.sosfiltfilt(signal.butter(3, (a, b), 'band', fs=sr, output='sos'), x, axis=0); e = signal.sosfiltfilt(signal.butter(2, 40, fs=sr, output='sos'), (y**2).mean(1)).clip(1e-13)
        for j, s in enumerate(STEPS): o[i, j] = np.exp(np.mean([np.log(e[int((h+s)*sr)]) for h in hits if int((h+s)*sr) < len(e)]))
    return o
def crush(x, g, lo=300, hi=9000): return filt(filt(np.tanh(g*x/(np.percentile(np.abs(x), 99)+1e-9)), lo, 'high'), hi, 'low')
def mix():
    K = np.load(TMP/'k.npy'); C = np.load(TMP/'c.npy'); S = {p.stem: np.load(p).astype(float) for p in TMP.glob('*.npy') if p.stem not in 'kc'}
    x = np.arange(int(.5*SR))/SR; duck = np.ones(NS); sd = np.ones(NS)
    for t, _ in K:
        i = int((t-.012)*SR); n = min(len(x), NS-i); duck[i:i+n] = np.minimum(duck[i:i+n], .16+.84*np.clip(x[:n]/.26, 0, 1)**1.5); sd[i:i+n] = np.minimum(sd[i:i+n], .30+.70*np.clip(x[:n]/.22, 0, 1))
    lp = lambda v, f: signal.sosfiltfilt(signal.butter(1, f, fs=SR, output='sos'), v)[:, None]; duck, sd = lp(duck, 45), lp(sd, 60)
    v = S['voice']; D = int(.75*Q*SR); e = np.zeros_like(v)
    for k in (1, 2, 3, 4): e[k*D:] += (v[:-k*D][:, ::-1] if k % 2 else v[:-k*D])*.45**k
    v = filt(v+filt(e, 3000, 'low'), 260, 'high'); L = {}
    L['sub'] = S['sub']*sd; L['punch'] = room(S['punch'], .5, .08)*sd; L['growl'] = room(S['growl'], 1., .15)*np.sqrt(duck)
    nv = lambda q: q/np.std(q); w = filt(nv(S['wail'])*(1-SAW)+nv(S['wail_s'])*SAW, 420, 'high'); L['wail'] = crush(room(w, 3.2, .8), DRV, 420)*duck; L['voice'] = room(crush(v, 1.6, 260), 4.2, .95)*duck
    L['choir'] = room(filt(S['choir'], 180, 'high'), 3.5, .8)*duck
    # the wall: everything musical goes through a huge hall and is then driven hard, plus rain-like air; this fills the holes
    allm = w/np.std(w)+1.2*v/np.std(v)+.8*S['choir']/np.std(S['choir'])+.5*S['growl']/np.std(S['growl'])+.25*S['snare']/np.std(S['snare']); h = room(allm, 4.5, 3.)-allm
    L['wall_lo'] = crush(h, 1.2*DRV, 150, 900)*duck; L['wall_mid'] = crush(h, 2*DRV, 1100, 3600)*duck; L['wall_hi'] = crush(filt(h, 700, 'high'), 4*DRV, 3400, 8000)*duck
    z = np.random.default_rng(2).standard_normal((NS, 2)); slow = 1+.35*np.interp(np.arange(NS), np.arange(0, NS+9600, 9600), np.random.default_rng(3).uniform(-1, 1, NS//9600+2))[:, None]; L['air'] = filt(filt(z*slow, 3000, 'high'), 7000, 'low', 1)*duck*AIR
    L['kick'] = S['kick']; L['tick'] = room(S['tick'], .8, .3); L['snare'] = crush(room(S['snare'], 2.4, .9), 1.5, 200, 7000)*np.sqrt(duck); L['hats'] = room(S['hats'], 1.8, .5)*duck
    fx = room(S['boom'], 2.6, .25)*.5+room(S['hall'], 2.5, .3)+room(S['air'], 2., .4)*.8
    gt = np.ones(NS); k = int(.015*SR)
    for a, b in C: i, j = int(a*SR), int((b-.002)*SR); gt[i:i+k] = np.linspace(1, .0, k); gt[i+k:j] = 0
    for n, wd in dict(wall_lo=.6, wall_mid=.75, wall_hi=.8, air=.7, wail=.8, voice=.9, choir=.9, growl=.6, snare=.5).items(): m_ = L[n].mean(1, keepdims=True); L[n] = m_+wd*(L[n]-m_)      # the reference is not very wide
    b = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', REF, '-f', 'f32le', '-ac', '2', '-ar', str(SR), '-']); r = np.frombuffer(b, '<f4').reshape(-1, 2).astype(float)
    TG = {MAIN: table(r, SR, [2.49, 3.94, 5.40, 6.37, 7.82, 8.80, 10.26, 11.71, 13.17, 14.14]), DROP: table(r, SR, [19.48, 20.94, 21.90, 23.36, 24.33, 25.79, 27.24])}
    names = list(L); G = {}; lo = dict(sub=.2, punch=.1, voice=.35, wail=.35, kick=.25, choir=.25, snare=.15, hats=.2)
    for B0, T in TG.items():
        hits = [t for t, _ in K if at(B0) <= t < at(B0+4)-.1]; i0, i1 = int(at(B0)*SR), int((at(B0+4)+.9)*SR); P = {}
        for n in names: q = L[n][i0:i1]; L_ = q/np.sqrt(np.mean(q**2)); P[n] = table(L_, SR, [t-at(B0) for t in hits])
        HOLD = dict(wail=WAIL, voice=VOICE, choir=-34, snare=-33, hats=-45, kick=-26 if B0 == MAIN else -28); fixed = sum(P[n]*10**(v/10) for n, v in HOLD.items()); free = [n for n in names if n not in HOLD]      # musical parts: set by ear rules
        tgt = np.maximum(T-fixed, .12*T); A = np.stack([(P[n]/tgt).ravel() for n in free], 1); sc = 1/np.maximum(A.mean(0), 1e-9); W = np.ones(T.shape); W[-1] = .5; W = W.ravel()
        X, _ = nnls(np.vstack([A*sc*W[:, None], .12*np.eye(len(free))]), np.concatenate([W, .12*.25*np.ones(len(free))])); g = {n: np.sqrt(x*c) for n, x, c in zip(free, X, sc)}; g.update({n: 10**(v/20) for n, v in HOLD.items()})
        G[B0] = {n: g[n]/np.sqrt(np.mean(L[n][i0:i1]**2)) for n in names}; print('section', B0, ' '.join('%s %.0f' % (n, 20*np.log10(g[n]+1e-9)) for n in names))
    y = np.zeros((NS, 2)); u = np.clip((np.arange(NS)/SR-at(DROP)+.2)/.1, 0, 1)[:, None]; intro = np.where(np.arange(NS)/SR < at(MAIN)-.01, .75, 1.)[:, None]
    for n in names: y += L[n]*(G[MAIN][n]*(1-u)+G[DROP][n]*u)*intro
    y = (y+fx*.10*2.2)*gt[:, None]; f = np.ones(NS); f[-int(2*SR):] = np.linspace(1, 0, int(2*SR))**1.6; y = filt(y*f[:, None], 24, 'high'); y -= .5*filt(y, 5000, 'high', 1)
    y = np.tanh(y*1.9)/1.9*1.25; pk = np.abs(signal.resample_poly(y, 4, 1, axis=0)).max(); y *= .87/pk
    w = wave.open(str(HERE/('wings2-%s.wav' % VAR)), 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y*32767).astype('<i2').tobytes()); w.close()
    for B0, T in TG.items(): hits = [t for t, _ in K if at(B0) <= t < at(B0+4)-.1]; M = table(y, SR, hits); d = 10*np.log10(M/T); d -= np.median(d); print('final minus reference, section', B0); print(np.round(d, 0).astype(int))
stems() if MODE == 'stems' else mix()
