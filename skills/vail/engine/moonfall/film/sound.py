"""MOONFALL score and effects, synthesised from scratch. python sound.py OUT.wav

Cues follow SHOTS.md and the times in timeline.py. The wind bed wraps round, so the loop has no seam.
"""
import sys, wave, numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
SR, D = 48000, 24.0; NS = int(SR*D); B = np.zeros((NS, 2)); WET = np.zeros((NS, 2)); rng = np.random.default_rng(81)

def band(x, lo, hi): return sosfilt(butter(2, [lo, hi], btype='band', fs=SR, output='sos'), x, axis=0)
def put(t, v, l, pan=0., wet=.25):
    a = int(t*SR); n = min(len(v), NS-a); s = v[:n, None]*l*np.array([min(1, 1-pan), min(1, 1+pan)]) if v.ndim == 1 else v[:n]*l
    B[a:a+n] += s; WET[a:a+n] += s*wet
def T(d): return np.arange(int(d*SR))/SR
def env(u, d, at, rel): return np.minimum(1, u/at)*np.minimum(1, np.maximum(0, d-u)/rel)
def tone(f, d, at=.01, dec=3., harm=((1, 1.),), f1=None):
    u = T(d); ph = 2*np.pi*(f*u if f1 is None else f*u+.5*(f1-f)*u*u/d); return sum(a*np.sin(k*ph) for k, a in harm)*env(u, d, at, min(.2, d*.3))*np.exp(-dec*u/d)
def hiss(d, lo, hi, at=.01, dec=3., rel=.1): u = T(d); v = band(rng.normal(size=len(u)), lo, hi); return v/v.std()*env(u, d, at, min(rel, d*.4))*np.exp(-dec*u/d)
def boom(t, l, f=58, d=2.4): put(t, np.tanh(2.2*tone(f, d, .004, 5, f1=f*.45)), l, wet=.15); put(t, hiss(d, 40, 260, .004, 5), l*.45, wet=.5); put(t, hiss(.12, 900, 7000, .002, 5), l*.16, wet=.4)
def riser(t, d, l, f0, f1): u = T(d); n = hiss(d, f0, f1, d*.98, 0, .01)*(u/d)**2.4; put(t, n, l, wet=.4)
def chain(t, l, pan):                                              # struck links: inharmonic, short
    for _ in range(3):
        f = rng.uniform(1700, 4200); put(t+rng.uniform(0, .03), tone(f, .28, .001, 8, ((1, 1), (1.47, .6), (2.09, .5), (2.76, .3))), l*.33, pan, .35)
def crackle(t, l, pan):
    u = T(.32); v = hiss(.32, 1400, 11000, .002, 6)*(rng.random(len(u)//240+1).repeat(240)[:len(u)] > .45); put(t, v, l, pan, .35)
def growl(t, d, l, f, pan):
    u = T(d); m = .55+.45*np.sin(2*np.pi*(27+4*np.sin(u*9))*u); s = np.tanh(3*np.sin(2*np.pi*(f*u+3*np.sin(u*13)/13))+1.5*band(rng.normal(size=len(u)), 90, 500)*6); put(t, band(s*m, 70, 900)*env(u, d, .08, .2), l, pan, .4)

# wind that wraps, with gusts. It drops out for the heartbeat and for the silence
w = band(np.concatenate([rng.normal(size=(NS, 2))]*2), 180, 1500)[NS:]; w /= w.std(); u = np.arange(NS)/SR
g = .55+.30*np.sin(2*np.pi*u*3/24+.4)+.15*np.sin(2*np.pi*u*7/24); lv = np.interp(u, [0, 3.95, 4.15, 5.9, 6.2, 12, 14, 18, 20, 20.001, 21.9, 23, 24], [1, 1, .18, .18, .8, .9, 1.5, 1.1, .6, 0, 0, .9, 1])
B += w*(g*lv*.020)[:, None]
for f in (73.4, 110.1): B += (np.sin(2*np.pi*round(f*24)/24*u)*np.interp(u, [0, 2, 3, 21.9, 23.2, 24], [1, 1, 0, 0, 1, 1])*.016)[:, None]      # rail hum
# 2: two short tugs and one long pull
for t in (2.35, 2.72): put(t, hiss(.10, 700, 5200, .004, 4), .05); put(t, tone(330, .5, .004, 5, ((1, 1), (2, .3))), .05)
put(3.10, hiss(.8, 300, 2600, .4, 1, .3), .045); put(3.10, tone(220, 1.3, .1, 2, ((1, 1), (2, .3), (3, .1))), .06)
# 3: heartbeat
for t in (4.15, 4.95, 5.65): put(t, tone(62, .24, .01, 4, f1=40), .34, wet=.05); put(t+.20, tone(55, .24, .01, 4, f1=36), .22, wet=.05)
put(5.72, tone(1760, 1.2, .003, 5, ((1, 1), (2.01, .3))), .035, wet=.8)
# 4: glass tone climbs, then cuts short of contact
u4 = T(1.72); ph = 2*np.pi*np.cumsum(392*2**(u4/1.72*1.6))/SR; put(6.1, sum(np.sin(k*ph)*a for k, a in ((1, 1), (2.003, .45), (3.01, .2)))*(u4/1.72)**1.6, .055, wet=.5); riser(6.4, 1.42, .05, 500, 6000)
# 5: the sky lands
boom(8.0, .62, 64, 2.6); put(8.0, hiss(1.95, 300, 4200, .02, 1.2, .4), .055, wet=.4); put(8.05, hiss(1.9, 35, 140, .1, 1, .4), .16)
# 6: one piano strike on D, stone underneath
riser(10.0, .42, .06, 300, 5000)
for k, a in ((1, 1), (2.001, .6), (3.004, .42), (4.01, .25), (5.02, .16), (6.04, .1)):
    for f in (73.42, 146.83, 220): put(10.42, tone(f*k, 3.2, .002, 4+k), .085*a, (k-3)*.08, .5)
boom(10.42, .50, 52, 1.6); crackle(10.46, .07, -.3); crackle(10.70, .05, .4); crackle(11.1, .045, -.5)
for _ in range(26): t = 10.6+rng.random()*1.3; put(t, hiss(.07, 900, 4200, .002, 5), .012+.02*rng.random(), rng.uniform(-.7, .7))
# 7 to 9: an octave, a climbing chord, then wide open
def pad(t, d, fs, l, at=.5, rel=.4):
    v = T(d)
    for j, f in enumerate(fs):
        for pan, dt in ((-.75, .997), (.75, 1.003)): put(t, sum(np.sin(2*np.pi*f*dt*k*v+j)*a for k, a in ((1, 1), (2, .4), (3, .22), (4, .1)))*env(v, d, at, rel)*(.85+.15*np.sin(v*5+j)), l, pan, .5)
pad(12.0, 2.1, (73.42, 146.83), .045); put(12.15, tone(587.3, 1.8, .15, 1.5, ((1, 1), (2, .3), (3, .2))), .035, wet=.8)
for j in range(7): put(12.3+j*.13, tone((1174.7, 1318.5, 1760, 1480, 1760, 2349, 2637)[j], .9, .003, 6, ((1, 1), (2.76, .3))), .020, (j-3)*.25, .8)
pad(14.0, 1.0, (73.42, 146.83, 220), .040, .2, .15); pad(14.9, 1.15, (87.31, 174.6, 261.6, 349.2), .040, .2, .15)
# 8: sigils, chains, hounds, the pull
put(14.0, tone(880, .6, .003, 4, ((1, 1), (1.5, .5), (2.76, .3))), .05, wet=.7); put(14.30, hiss(.55, 500, 5200, .12, 1.5), .055)
for j in range(15): chain(14.32+j*.040, .07, (-.45, .45)[j % 2])
growl(14.55, .8, .085, 92, -.5); growl(14.80, .7, .075, 78, .5); growl(15.35, .65, .10, 66, 0)
for t, l, p in ((14.0, .05, .6), (14.45, .07, -.4), (14.95, .06, .3), (15.45, .09, 0), (15.75, .06, -.6)): crackle(t, l, p)
riser(14.9, .56, .07, 200, 3000); boom(15.46, .55, 70, 1.5)
for j in range(6): chain(15.44+j*.018, .10, (-.4, .4)[j % 2])
# 9: crown
pad(16.0, 2.6, (73.42, 146.83, 220, 293.7, 440), .046, .12, .2); put(16.2, tone(1174.7, 2.3, .4, .5, ((1, 1), (2, .2))), .040, wet=.7); boom(16.0, .42, 50, 2.4)
for t, l, p in ((16.3, .06, .6), (16.75, .07, -.6), (17.2, .06, .4), (17.7, .08, -.2)): crackle(t, l, p); put(t+.06, hiss(1.1, 40, 300, .02, 3), l*1.6, p, .5)
# 10: everything narrows into the chest, then nothing
pad(18.5, 1.45, (73.42, 146.83, 220, 293.7), .045, .05, .02); riser(18.5, 1.46, .13, 250, 7000); put(18.5, tone(60, 1.46, 1.3, 0, ((1, 1), (2, .5)), f1=190), .20, wet=0)

ir = rng.normal(size=(int(2.6*SR), 2))*np.exp(-np.arange(int(2.6*SR))/SR*2.6)[:, None]; ir = band(ir, 180, 5200); ir /= np.sqrt((ir**2).sum(0))
B += fftconvolve(WET, ir, axes=0)[:NS]*.9
m = np.interp(u, [18.5, 19.9], [0, 1]); m[u >= 20] = 0; mid = B.mean(1, keepdims=True); B = B+(mid-B)*m[:, None]           # stereo closes to mono
k = np.ones(NS); k[(u >= 20) & (u < 21.0)] = 0; k[(u >= 19.985) & (u < 20)] = np.linspace(1, 0, ((u >= 19.985) & (u < 20)).sum()); k[(u >= 21) & (u < 21.7)] = 0; B *= k[:, None]
put(21.70, tone(88, .20, .003, 5, f1=48), .20, wet=0); put(21.70, hiss(.16, 300, 2400, .003, 5), .035, wet=0)                   # one soft sole
B = np.tanh(B*1.25); B *= .89/np.abs(B).max(); B[-240:] *= 1
with wave.open(sys.argv[1], 'wb') as f: f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR); f.writeframes((B*32767).astype('<i2').tobytes())
for a, b, n in ((0, 2, 'wind'), (4, 6, 'heart'), (8, 10, 'land'), (10, 12, 'ignite'), (14, 16, 'sea'), (16, 18.5, 'crown'), (20, 21.6, 'silence'), (22, 24, 'loop')): print(n, round(20*np.log10(np.sqrt((B[int(a*SR):int(b*SR)]**2).mean())+1e-9), 1), 'dB')
