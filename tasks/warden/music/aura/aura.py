"""Three original 'aura' sketches.  python aura.py a|b|c OUT.wav"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; rng = np.random.default_rng(11); W = sys.argv[1]
T = lambda d: np.arange(int(d*SR))/SR
m = lambda n: 440*2**((n-69)/12)
def filt(x, f, k='low', o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x, axis=0)
def sat(x, g): return np.tanh(x*g)/np.tanh(g)
def edge(x, a=.002, r=.02):
    x = x.copy(); n, q = max(1, int(a*SR)), int(r*SR); x[:n] *= np.linspace(0, 1, n); x[-q:] *= np.linspace(1, 0, q); return x
class Mix:
    def __init__(s, L): s.n = int(L*SR); s.b = {}
    def put(s, b, t, x, g=1., pan=0.):
        y = s.b.setdefault(b, np.zeros((s.n, 2))); i = int(t*SR); x = x[:max(0, s.n-i)]; a = (pan+1)*np.pi/4
        y[i:i+len(x)] += np.outer(x*g, (np.cos(a)*1.414, np.sin(a)*1.414))
def verb(x, d, bright=4500, pre=.02):
    t = T(d); o = []
    for c in (0, 1): ir = filt(rng.normal(size=len(t)), bright)*np.exp(-t*6.9/d); ir /= np.sqrt((ir**2).sum()); o.append(np.concatenate([np.zeros(int(pre*SR)), fftconvolve(x[:, c], ir)])[:len(x)])
    return np.stack(o, 1)
def kick(d=.45, lo=46, hi=210, k=.028, dec=.15, click=.5): t = T(d); return edge(sat(np.sin(2*np.pi*(lo*t+(hi-lo)*k*(1-np.exp(-t/k))))*np.exp(-t/dec), 2.6)+click*filt(rng.normal(size=len(t)), [1200, 7000], 'band')*np.exp(-t/.005), .0005)
def bass(notes, d, g=3.5, dec=1.2):
    """notes: [(start fraction, midi)] glides between them"""
    t = T(d); f = np.full(len(t), m(notes[0][1]))
    for a, n in notes[1:]: i = int(a*len(t)); q = min(int(.09*SR), len(t)-i); f[i:i+q] = np.geomspace(f[i-1], m(n), q); f[i+q:] = m(n)
    p = 2*np.pi*np.cumsum(f)/SR; x = sat(np.sin(p)+.18*np.sin(2*p), g); return edge(filt(x, 1800)*np.exp(-t/(d*dec)), .004, .05)
def clap(): t = T(.35); n = filt(rng.normal(size=len(t)), [800, 7000], 'band'); return sat(n*sum(np.where(t >= o, np.exp(-(t-o).clip(0)/(.007 if o < .025 else .09)), 0) for o in (0, .011, .023, .031)), 2)
def hat(d=.05): t = T(d); return filt(rng.normal(size=len(t)), 7800, 'high')*np.exp(-t/(d*.3))
def cow(n, d=.5): t = T(d); f = m(n); x = np.sign(np.sin(2*np.pi*f*t))+.8*np.sign(np.sin(2*np.pi*f*1.5*t+.4)); x = filt(x, [f*.8, min(f*9, 9000)], 'band'); return edge(sat(x*(.7*np.exp(-t/.05)+.3*np.exp(-t/.22)), 1.8), .001)
FORM = {'ah': ((700, 130, 1.), (1100, 150, .7), (2600, 250, .28)), 'oh': ((450, 100, 1.), (800, 120, .55), (2500, 250, .10)), 'oo': ((330, 90, 1.), (700, 110, .28), (2300, 200, .04))}
def choir(n, d, v='ah', a=.5, r=.9):
    t = T(d); out = np.zeros((len(t), 2)); 
    for j in range(5):
        f = m(n)*2**(rng.normal()*.09/12); vb = np.cumsum(1+.0045*np.sin(2*np.pi*(4.7+rng.random())*t+rng.random()*6)*np.clip(t/1.2, 0, 1)+.0012*np.sin(2*np.pi*.6*t+j))/SR; x = np.zeros(len(t))
        for k in range(1, int(min(45, 5200/f))+1):
            A = sum(g*np.exp(-.5*((f*k-c)/b)**2) for c, b, g in FORM[v])+.05/k; 
            if A > .004: x += A*k**-.35*np.sin(2*np.pi*f*k*vb+rng.random()*6.28)
        pn = (j-2)*.4; o = int(rng.random()*.05*SR); x = np.concatenate([np.zeros(o), x])[:len(t)]; out[:, 0] += x*(1-pn*.8); out[:, 1] += x*(1+pn*.8)
    br = filt(rng.normal(size=len(t)), [1500, 6000], 'band')*.05; e = np.clip(t/a, 0, 1)**1.4*np.clip((d-t)/r, 0, 1); return (out*.13+br[:, None])*e[:, None]
def piano(n, d=4., v=1.):
    t = T(d); f = m(n); x = np.zeros(len(t))
    for k in range(1, 17):
        fk = f*k*np.sqrt(1+.0004*k*k)
        if fk > 9000: break
        for dt in (-.35, .4): x += np.sin(2*np.pi*(fk+dt*k**.3)*t+k)*k**(-1.25-.5*(1-v))*(.75*np.exp(-t*(1.2+.55*k))+.25*np.exp(-t*(.35+.12*k)))
    return edge(x*.4+.12*v*filt(rng.normal(size=len(t)), 900)*np.exp(-t/.018), .0015, .3)
def braam(ns, d, top=1700): t = T(d); x = sum(((m(n)*q*t+rng.random()) % 1)*2-1 for n in ns for q in (.996, 1, 1.005)); e = np.clip(t/.05, 0, 1)*np.exp(-t/(d*.45)); lo, hi = filt(x, 350), filt(x, top); return edge(sat((lo*(1-e)+hi*e)*e/len(ns)*.8, 2.2), .01, .2)
def drum(d=1.6, f=62): t = T(d); return edge(sat(np.sin(2*np.pi*(f*t+f*1.4*.035*(1-np.exp(-t/.035))))*np.exp(-t/.33)+.55*np.sin(2*np.pi*f*1.59*t)*np.exp(-t/.14)+.5*filt(rng.normal(size=len(t)), 1500)*np.exp(-t/.05), 1.7), .0006, .2)
def blast(d=4.): t = T(d); n = rng.normal(size=len(t)); return edge(sat(filt(n, [120, 5000], 'band')*np.exp(-t/.14)*2+filt(n, 400)*np.exp(-t/.7)*2.4+np.sin(2*np.pi*(34*t+7*(1-np.exp(-t/.07))))*np.exp(-t/.7), 1.5), .0005, .5)
def rise(d): t = T(d); return filt(rng.normal(size=len(t)), 900, 'high')*(t/d)**3
def wide(M, b, t, x, g=1.): y = M.b.setdefault(b, np.zeros((M.n, 2))); i = int(t*SR); x = x[:max(0, M.n-i)]; y[i:i+len(x)] += x*g
def duck(M, ts, depth, rel):
    e = np.ones(M.n); q = int(rel*SR)
    for t in ts: i = int(t*SR); s = e[i:i+q]; s[:] = np.minimum(s, np.linspace(1-depth, 1, q)[:len(s)]**1.5)
    return e[:, None]
def out(x, L):
    x = filt(x, 30, 'high'); x = x-.4*filt(x, 75)+.45*filt(x, [300, 6000], 'band'); x = np.tanh(x/np.abs(x).max()*1.35); q = int(1.2*SR); x[-q:] *= np.linspace(1, 0, q)[:, None]**1.5
    wavfile.write(sys.argv[2], SR, (x/np.abs(x).max()*.82*32767).astype('i2'))

if W == 'a':      # slowed night-drive phonk: one cold riff, then a steady heavy beat
    B = 60/112; bar = 4*B; L = 8*bar+1.6; M = Mix(L); D = 2*bar; E_ = 8*bar; K = []
    riff = [(0, 62), (.75, 62), (1.5, 65), (2, 62), (2.75, 60), (3.5, 57)], [(0, 62), (.75, 62), (1.5, 68), (2, 67), (2.75, 65), (3.5, 61)]
    for b in range(8):
        for p, n in riff[b % 2]: t = b*bar+p*B; M.put('cow' if b > 1 else 'far', t, cow(n), .5, -.15); M.put('cow' if b > 1 else 'far', t, cow(n+12, .3), .14, .35)
        wide(M, 'pad', b*bar, choir(50 if b % 2 == 0 else 49, bar+.5, 'oo', .3, .5), .55); wide(M, 'pad', b*bar, choir(57, bar+.5, 'oo', .3, .5), .35)
    for i in range(6*4):
        t = D+i*B; M.put('dr', t, kick(), 1.) if i % 4 != 2 else M.put('dr', t+B/2, kick(), 1.); K.append(t if i % 4 != 2 else t+B/2); q = [38, 38, 34, 33][(i//4) % 4]-12+12*0
        M.put('ba', t+B/2, bass([(0, q+12)] if i % 4 < 3 else [(0, q+12), (.4, q+17)], B*.95, 6.), .75)
        if i % 4 == 2: M.put('dr', t, clap(), .95)
        for h in (0, .25, .5, .75): M.put('dr', t+h*B, hat(.04), .11, .25)
    M.put('dr', D, blast(), .6); M.put('dr', D-1.2, rise(1.2), .25); M.put('dr', E_, blast(3), .8); M.put('dr', E_, kick(), 1.); M.put('ba', E_, bass([(0, 26)], 1.6), .6)
    b = M.b; b['far'] = filt(b['far'], 1100)*.9; mel = b['cow']+b['far']; mel = np.tanh(mel*2.2)*.42; x = b['dr']+(np.tanh(b['ba']*1.6)*.7+b['pad']*.9+mel+.3*verb(mel, 2.2, 3000))*duck(M, K, .85, .3); x[int(D*SR):] = np.tanh(x[int(D*SR):]*1.3)
elif W == 'b':    # god aura: slow choir, giant drums, very few hits
    B = 60/72; bar = 4*B; L = 4*bar+3.2; M = Mix(L); chords = ([38, 50, 57, 62, 65], [34, 50, 58, 62, 65], [31, 50, 55, 62, 67], [33, 49, 57, 61, 64])
    for c, ns in enumerate(chords):
        for n in ns[1:]: wide(M, 'ch', c*bar, choir(n, bar+.7, 'oh' if c < 1 else 'ah', .9 if c == 0 else .25, .8), (.45, .75, .85, 1.)[c]*(.8 if n > 60 else 1))
        M.put('lo', c*bar, bass([(0, ns[0])], bar, 1.6, 2.), .35+.08*c)
    for c in range(1, 4):
        t = c*bar; M.put('dr', t, drum(2., 52), 1.15); M.put('dr', t, blast(3), .35+.1*c); M.put('br', t, braam([chords[c][0], chords[c][0]+12, chords[c][0]+19], 2.6), .55)
        for p, g in ((1.5, .5), (2, .85), (3, .6), (3.5, .7)): M.put('dr', t+p*B, drum(1.2, 66), g, (-1)**int(p*2)*.3)
    for i in range(8): M.put('dr', 3.*bar+3*B+i*B/8, drum(.5, 80), .25+.07*i, -.4+.1*i)
    for t in (0, .28, 2*B, 2*B+.28): M.put('dr', t, drum(.8, 46), .45)
    M.put('dr', bar-1.6, rise(1.6), .22); e = 4*bar
    for n in (26, 38, 50, 57, 62, 69): wide(M, 'ch', e, choir(n, 3.2, 'ah', .04, 2.6), .9)
    M.put('dr', e, blast(3.2), .9); M.put('dr', e, drum(2.4, 46), 1.3); M.put('br', e, braam([26, 38, 45], 3.), .6)
    b = M.b; mel = b['ch']; K = [c*bar+p*B for c in (1, 2, 3) for p in (0, 2, 3)]+[4*bar]; x = 1.7*(b['dr']+.35*verb(b['dr'], 2.6, 2500))+(b['lo']+.9*b['br']+.62*mel+.42*verb(mel, 3.8))*duck(M, K, .8, .55)
else:             # cold aura: lonely piano, then the floor drops
    B = 60/68; bar = 4*B; L = 5*bar+1.2; M = Mix(L); D = 2*bar; E_ = 4*bar; K = []
    tune = [(0, 62), (1.5, 65), (2.5, 63)], [(0, 62), (1.5, 68), (2.5, 67)]
    for c in range(5):
        for p, n in tune[c % 2] if c < 4 else [(0, 62), (2, 50)]: M.put('pi', c*bar+p*B, piano(n, 5., .35), .42 if c < 2 else .5, .15); M.put('pi', c*bar+p*B, piano(n-12, 3., .6), .16 if c < 2 else .3, -.15)
        r = [38, 34, 38, 33, 38][c]; M.put('pi', c*bar, piano(r, 5., .7), .45, -.2)
    for t in np.arange(0, D-.5, 2*B): M.put('dr', t, kick(.4, 40, 80, .03, .12, 0), .45); M.put('dr', t+.27, kick(.4, 38, 75, .03, .12, 0), .32)
    for c in (2, 3):
        t0 = c*bar; r = (38, 33)[c-2]-12+12
        for p in (0, 1.75, 2.5) if c == 2 else (0, .75, 1.75, 2.5): M.put('dr', t0+p*B, kick(), 1.05); K.append(t0+p*B)
        M.put('ba', t0, bass([(0, r), (.62, r+3), (.8, r+(-2 if c == 2 else 1))], bar*.98, 3., 1.6), .62)
        for p in (2,): M.put('dr', t0+p*B, clap(), .75)
        for h in range(16): M.put('dr', t0+h*B/4, hat(.05), .16 if h % 2 == 0 else .07, .25)
        for h in range(6): M.put('dr', t0+3.5*B+h*B/12, hat(.03), .08+.02*h, -.3)
        for n in ((38, 50, 57, 62), (38, 51, 58, 62))[c-2]: wide(M, 'ch', t0, choir(n, bar+.4, 'oh', .15, .5), .85)
    M.put('dr', D, blast(), .8); M.put('dr', D-1.4, rise(1.4), .2); M.put('dr', E_, blast(3), .7); M.put('ba', E_, bass([(0, 26)], 2.4), .5)
    b = M.b; i, j = int((D-.35)*SR), int(D*SR); f = np.ones((M.n, 1)); f[i:j] = np.linspace(1, 0, j-i)[:, None]**.5
    mel = b['pi']*f; x = b['dr']+(b['ba']+b['ch']+.3*verb(b['ch'], 2.6)+mel+.6*verb(mel, 4.2, 1800)*f)*duck(M, K, .7, .28)
out(x, L)
