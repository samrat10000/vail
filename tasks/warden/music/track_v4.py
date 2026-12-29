"""Original dark glitch track, 14 s. Shape: pulses, hit 2.8, chaos, tape stop 8.2, silence, slam 8.8, tail.
python glitch.py OUT.wav"""
import sys, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR = 48000; L = 14.; N = int(SR*L); B = .45; rng = np.random.default_rng(7)
T = lambda d: np.arange(int(d*SR))/SR
def filt(x, f, k='low', o=2): return sosfilt(butter(o, f, k, fs=SR, output='sos'), x)
def sat(x, g): return np.tanh(x*g)/np.tanh(g)
bus = {k: np.zeros((N, 2)) for k in ('drum', 'bass', 'mus', 'fx')}
def put(b, t, x, g=1., pan=0.):
    i = int(t*SR); x = x[:max(0, N-i)]; a = (pan+1)*np.pi/4
    bus[b][i:i+len(x)] += np.outer(x*g, (np.cos(a)*1.414, np.sin(a)*1.414))
def edge(x, a=.002, r=.01):
    n, m = int(a*SR), int(r*SR); x = x.copy(); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); return x
def kick(d=.35, top=170, lo=44): t = T(d); return edge(sat(np.sin(2*np.pi*(lo*t+(top-lo)*.03*(1-np.exp(-t/.03))))*np.exp(-t/.14), 3)+.25*rng.normal(size=len(t))*np.exp(-t/.003), .0005)
def punch(d=.3): t = T(d); return edge(sat(np.sin(2*np.pi*(50*t+190*.022*(1-np.exp(-t/.022))))*np.exp(-t/.10), 3.5)+.55*filt(rng.normal(size=len(t)), [1500, 7000], 'band')*np.exp(-t/.006), .0004)
def bass(f, d, f2=None, g=4): t = T(d); w = f+((f2 or f)-f)*np.clip(t/d*1.5-.5, 0, 1); p = 2*np.pi*np.cumsum(w)/SR; return edge(filt(sat(np.sin(p)+.25*np.sin(2*p), g), 1400)*np.exp(-t/(d*1.6)), .004, .03)
def clap(): t = T(.28); n = filt(rng.normal(size=len(t)), [900, 6500], 'band'); e = sum(np.where(t >= o, np.exp(-(t-o)/(.008 if o < .025 else .075)), 0) for o in (0, .011, .022, .03)); return sat(n*e, 2)
def hat(d=.05): t = T(d); return filt(rng.normal(size=len(t)), 7500, 'high')*np.exp(-t/(d*.28))
def boom(d=3.5): t = T(d); s = np.sin(2*np.pi*(33*t+85*.09*(1-np.exp(-t/.09))))*np.exp(-t/1.1); n = filt(rng.normal(size=len(t)), 900)*np.exp(-t/.35)*2; c = rng.normal(size=len(t))*np.exp(-t/.02); return edge(sat(s*1.4+n*.6+c*.7, 2.2), .0005, .3)
def blast(d=4.): t = T(d); n = rng.normal(size=len(t)); x = filt(n, [120, 5200], 'band')*np.exp(-t/.16)*2.2+filt(n, 420)*np.exp(-t/.75)*2.6+n*np.exp(-t/.012)+np.sin(2*np.pi*(34*t+100*.07*(1-np.exp(-t/.07))))*np.exp(-t/.6); return edge(sat(x, 1.6), .0004, .4)
def crush(x, bits, hold): y = np.repeat(x[::hold], hold)[:len(x)]; q = 2**bits; return np.round(y*q)/q
def bell(f, d=.42): t = T(d); return edge(sum(a*np.sign(np.sin(2*np.pi*f*m*t))*np.exp(-t/(d*k)) for m, a, k in ((1, .5, .35), (1.482, .35, .22)))*.6, .001)
def stab(fs, d, cut=2600):
    t = T(d); x = sum(((f*q*t) % 1)*2-1 for f in fs for q in (.994, 1., 1.007)); e = np.exp(-t/(d*.55)); return edge(sat(filt(x/len(fs)/2, cut)*e, 2.5), .003, .03)
def glitch(d=.11):
    t = T(d); k = rng.integers(4)
    if k == 0: x = np.sign(np.sin(2*np.pi*rng.choice([310, 620, 1240, 2480])*t))*(np.sin(2*np.pi*rng.choice([30, 45, 60])*t) > 0)
    elif k == 1: x = np.repeat(rng.normal(size=len(t)//40+1), 40)[:len(t)]
    elif k == 2: x = np.sin(2*np.pi*np.cumsum(np.linspace(4200, 160, len(t)))/SR)
    else: x = np.tile(rng.normal(size=300), len(t)//300+1)[:len(t)]
    return x*0                                                        # v4: no digital glitch sounds
m = lambda n: 440*2**((n-69)/12)
# 0 - 2.8 the wait
t = T(2.75); put('bass', 0, filt(np.sin(2*np.pi*36.7*t)+.5*np.sin(2*np.pi*38.1*t)+.3*rng.normal(size=len(t)), 160)*np.linspace(0, .7, len(t)), .5)
for s in (.25, .5, 1.15, 1.4, 1.95, 2.15): put('drum', s, kick(.4, 95, 38), .55+.15*s/2)
for s in (.62, .95, 1.62, 1.72, 2.3, 2.36, 2.42, 2.46, 2.5): put('fx', s, glitch(.07), .16+.05*s, rng.uniform(-.8, .8))
r = T(1.5); y = filt(rng.normal(size=len(r)), 1200, 'high')*(r/1.5)**3; put('fx', 1.2, y, .30); put('fx', 1.2, np.sin(2*np.pi*np.cumsum(90+900*(r/1.5)**3)/SR)*(r/1.5)**3, .16)
# 2.8 - 8.2 the chaos: 12 beats
D = 2.8; put('fx', D, boom(2.6), .85)
roots = [38, 38, 34, 33]; tune = [74, None, 77, 74, 81, None, 80, 77, 74, 77, None, 69, 72, 73, 74, None, 74, 86, 77, None, 81, 80, 77, 73]
for b in range(12):
    s = D+b*B; ro = roots[b//3]; put('drum', s, punch(), 1.25)
    if b % 2: put('drum', s, clap(), .85)
    if b % 3 == 2: put('drum', s+.75*B, punch(.22), .95)
    put('bass', s, bass(m(ro-12), B*.95, m(ro-12+(5 if b % 4 == 3 else 0))), .40)
    if b % 3 == 0: put('mus', s, stab([m(ro+12), m(ro+19), m(ro+24), m(ro+27 if ro != 34 else ro+28)], B*1.3), .46)
    for h in range(4): put('drum', s+h*B/4, hat(.09 if h == 2 else .04), .20+.10*(h == 2), .3*(-1)**h)
    if b in (3, 7, 10, 11):
        for h in range(8): put('drum', s+B/2+h*B/16, hat(.03), .10+.02*h, -.5+h/7)
    if b:
        for q in rng.choice(8, 2+b//4, replace=False): put('fx', s+q*B/8, glitch(rng.choice([.03, .056, .11])), .42, rng.uniform(-.9, .9))
for i, n in enumerate(tune):
    if n: put('mus', D+i*B/2, crush(bell(m(n)), 5, 3), .30, .25*(-1)**i)
def verb(x, d, g):
    n = T(d); return np.stack([fftconvolve(x[:, c], filt(rng.normal(size=len(n)), 5000)*np.exp(-n/(d*.22))*.02)[:N] for c in (0, 1)], 1)*g
duck = np.ones(N)
for b in range(12): i = int((D+b*B)*SR); n = int(.26*SR); duck[i:i+n] = np.minimum(duck[i:i+n], np.linspace(0, 1, n)**1.4)
mix = bus['drum']+bus['fx']+(bus['bass']+bus['mus']+verb(bus['mus'], 1.2, 1.))*duck[:, None]
# broken playback: repeat tiny slices on chosen half beats
for b, k in ():                                                       # v4: no stutters
    i = int((D+b*B)*SR); n = int(B/2*SR); s = n//k; w = mix[i:i+s].copy(); f = np.minimum(1, np.minimum(np.arange(s), np.arange(s)[::-1])/40)[:, None]
    for j in range(k): mix[i+j*s:i+(j+1)*s] = w*f*(1 if k < 16 else 1-.4*j/k)
# tape stop into silence
i = int(7.95*SR); n = int(.33*SR); src = mix[int(7.3*SR):i].copy(); p = np.cumsum(np.linspace(1, 0, n)**1.3).astype(int); mix[i:i+n] = src[p]*np.linspace(1, .5, n)[:, None]; mix[i+n:] = 0
mix[:int(2.8*SR)] *= .55                                              # keep the wait quiet so the hit feels huge
mix = np.tanh(mix*.95)
# 8.8 the slam and what is left
E_ = np.zeros((N, 2)); t0 = int(8.8*SR)
def end(at, x, g, pan=0):
    i = int(at*SR); x = x[:N-i]; a = (pan+1)*np.pi/4; E_[i:i+len(x)] += np.outer(x*g, (np.cos(a)*1.414, np.sin(a)*1.414))
end(8.8, blast(), 1.5); end(8.8, punch(.4), 1.2); end(8.8, stab([m(26), m(38), m(45), m(50), m(53)], 1.6, 2600), .40); end(8.8, bass(m(26), 1.8), .28)
for i, (s, n) in enumerate(((10., 74), (10.45, 77), (10.9, 81), (11.8, 80), (12.25, 74))): end(s, crush(bell(m(n), .9), 6, 2), .20*.86**i, .4*(-1)**i)
for s in (9.55, 9.62, 11.45, 12.7, 12.76): end(s, glitch(.05), .10, rng.uniform(-.8, .8))
E_ += verb(E_, 3.2, .8); mix += np.tanh(E_*.9)
mix[-int(1.4*SR):] *= np.linspace(1, 0, int(1.4*SR))[:, None]**1.5
# phones cannot play deep sub: trim it and lift the range they can
mix = np.stack([filt(mix[:, c], 30, 'high')-.62*filt(mix[:, c], 80)+1.1*filt(mix[:, c], [260, 6000], 'band') for c in (0, 1)], 1); mix[:int(2.79*SR)] *= .7; mix = np.tanh(mix*.95/np.abs(mix).max()); mix *= .80/np.abs(mix).max()
wavfile.write(sys.argv[1], SR, (mix*32767).astype('i2'))
for a in np.arange(0, 14, .5): s = mix[int(a*SR):int((a+.5)*SR)]; print(f'{a:4.1f} {20*np.log10(np.sqrt((s**2).mean())+1e-6):6.1f} dB')
