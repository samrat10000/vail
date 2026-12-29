"""Sound for FREEFALL: KILL ZONE Slowed (one jump, under the street crash) and CC0 recordings at natural speed or close to it. Writes work/FREEFALL-sound.wav plus music and effects parts."""
import subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 48000; DUR = 44.0; N = int(DUR*SR); t = np.arange(N)/SR; db = lambda v: 10**(v/20); C = {}
S = [0]+list(np.cumsum([2.2, 2., 1.8, 3., 3.4, 3., 3.2, 2., 3.6, 5., 2.2, 3., 2., 3.2])); at = lambda n, s: S[n-1]+s
def rd(p, r=1.):
    if (p, r) not in C: C[p, r] = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-af', f'aresample={SR},asetrate={int(SR*r)},aresample={SR}', '-f', 'f32le', '-'], stdout=subprocess.PIPE).stdout, 'f4').reshape(-1, 2)
    return C[p, r]
# ---- music: first drop on the sword launch, second drop on the rage aura
x = rd('../../../music/ncs-killzone/killzone-slowed.mp3'); lo = np.abs(sosfilt(butter(4, 160, fs=SR, output='sos'), x.mean(1)))
def drop(a, b): w = lo[int(a*SR):int(b*SR)]; return a+np.argmax(w > .9)/SR
D1, D2 = drop(20.6, 21.5), drop(87.9, 88.8); J = at(11, .12); T1, T2 = at(3, .60), at(12, .05); print('song drops %.3f %.3f, on reel %.2f %.2f, jump %.2f' % (D1, D2, T1, T2, J))
a, b = int((D1-T1)*SR), int((D2-T2)*SR); K = int(J*SR); m = np.zeros((N, 2), 'f4'); m[:K] = x[a:a+K]; m[K:] = x[b+K:b+N]; f = int(.012*SR); w = np.linspace(0, 1, f)[:, None]; m[K-f:K] = x[a+K-f:a+K]*(1-w)+x[b+K-f:b+K]*w
m *= (db(-10+np.interp(t, [0, 4.78, 4.8, 29.3, 29.33, 31.43, 31.45, 44], [-2.5, -1, .5, -.5, -3, -3, 2, 2]))*np.clip(t/.04, 0, 1))[:, None]
# ---- effects: time, file, level dB, speed, pan -1..1, song steps back dB, longest seconds, peak offset (None = find it)
W = '../../warden/work/sfx/raw/'; O = '../sound/'; E = []
def e(T, n, g=0., r=1., p=0., dk=0., L=3., pk=True): E.append((T, (O if n in ('clash_a', 'draw', 'punch') else W)+n+('.wav' if n in ('clash_a', 'draw', 'punch') else '.mp3'), g, r, p, dk, L, pk))
def clang(T, g=0., r=1., p=0.): g -= 3.5; e(T, 'clash_a', g, r, p, -3, 1.); e(T, 'metalhit_1', g-9, r*1.12, p, 0, 1.6); e(T, 'thud_1', g-3, 1., 0, 0, .4)
def punch(T, g=0., big=False): e(T, 'punch', g, .92, 0, -5, 1.); e(T, 'boom_2', g-3, 1., 0, 0, 2.5); (e(T, 'explosion_3', g, .9, 0, -9, 4.), e(T, 'thunder_4', g-3, 1., 0, 0, 5.)) if big else None
e(at(2, .62), 'draw', -5, 1., 0, 0, 2.2); [e(at(2, .5+.06*i), 'metaltap_1', -17, 1+.05*i, (-1)**i*.6, 0, .5) for i in range(6)]
for s, p in ((.60, -.5), (.78, .5), (1.2, .2), (1.5, -.2)): e(at(3, s), 'whoosh_2', -4, .8, p, 0, 1.)
e(at(3, .60), 'boom_2', -5, 1., 0, 0, 2.)
for s, p in ((.45, -.6), (.75, .5), (1.05, -.5), (1.95, .6)): e(at(4, s), 'whoosh_2', -4, .75+.1*abs(p), p, 0, 1.)
clang(at(4, 1.26), 0, 1., .4); clang(at(4, 2.32), 1, .92, -.4)
for s, g, r, p in ((.40, 0, 1.05, .1), (1.02, 0, .96, -.2), (1.42, 0, 1.12, .2), (1.92, 1, 1., 0), (2.50, 2, .85, .1)): clang(at(5, s), g, r, p); e(at(5, s-.10), 'whoosh_2', -9, 1., p, 0, .5)
e(at(5, 2.6), 'zap_5', -13, 1., 0, 0, .9, False)
clang(at(6, .30), -2, 1.); e(at(6, .56), 'chainrattle_2', -3, 1., .2, 0, 1.8); e(at(6, 1.15), 'whoosh_3', -5, 1., -.3, 0, 1.2); punch(at(6, 1.62), 0)
e(at(7, .35), 'rockfall_3', -6, .9, .4, 0, 2.); e(at(7, .50), 'thunder_2', -2, 1., -.4, -4, 4.); e(at(7, 1.0), 'rumble_1', -5, 1., 0, 0, 4., False); e(at(7, 1.7), 'boom_4', 0, .9, 0, -4, 4.); e(at(7, 1.75), 'creature_2', -7, .62, 0, 0, 3.)
e(at(8, .15), 'whoosh_3', -2, .7, .2, 0, 1.5); punch(at(8, .50), 2, True); e(at(8, .55), 'debris_1', -3, 1., 0, 0, 3.5)
clang(at(9, .55), -1, 1.05, .3); e(at(9, 1.2), 'whoosh_2', -4, .8, .5, 0, 1.); e(at(9, 1.7), 'rockhit_1', -3, .9, -.3, -3, 2.); clang(at(9, 2.55), -1, .95, .1); e(at(9, 3.05), 'rockhit_1', -2, .85, .2, -3, 2.); e(at(9, 1.4), 'whoosh_3', -6, .8, 0, 0, 1.5)
for s, r, p in ((.32, 1.05, -.4), (2.12, 1., -.4), (2.42, 1.1, -.3), (3.16, .9, -.2)): clang(at(10, s), 0, r, p)
for s, g in ((.86, 1), (1.60, 0), (3.92, 1), (4.62, 3)): punch(at(10, s), g-1); e(at(10, s-.12), 'whoosh_3', -6, .8, .4, 0, .8); e(at(10, s+.03), 'rockfall_2', -5, .9, .4, 0, 1.5)
e(at(10, 1.38), 'chainrattle_2', -5, 1.1, .3, 0, 1.); e(at(10, 2.66), 'cablesnap_1', -3, .9, .2, 0, .6); e(at(10, 3.2), 'zap_5', -11, 1., 0, 0, .8, False)
punch(at(11, .12), 3, True); e(at(11, .16), 'debris_1', -2, .9, 0, 0, 2.); [e(at(11, s), 'metalslam_2', -5, 1.15+.05*i, (-1)**i*.6, 0, .8) for i, s in enumerate((.52, .62, .72, .80, .88, 1.0))]; e(at(11, 1.5), 'rumble_2', -4, 1., 0, 0, .7, False); e(at(11, 1.5), 'zap_3', -15, 1., 0, 0, .65, False)
e(at(12, .05), 'thunder_4', 4, 1., 0, -4, 5.); e(at(12, .05), 'explosion_3', 2, .85, 0, 0, 4.); e(at(12, .1), 'debris_1', -4, 1., .3, 0, 3.); e(at(12, .4), 'zap_3', -12, 1., .3, 0, 2.3, False); e(at(12, 1.3), 'thunder_3', -5, 1., -.4, 0, 3.); e(at(12, 2.9), 'whoosh_3', -1, .8, 0, 0, 1.4)
punch(at(13, .56), 2, True); e(at(13, .56), 'metalhit_1', -7, .8, 0, 0, 2.); e(at(13, 1.1), 'whoosh_3', -4, .7, 0, 0, 1.6)
e(at(14, .60), 'whoosh_3', -3, .65, .3, 0, 1.); punch(at(14, .72), 4, True); e(at(14, .74), 'thunder_2', 1, 1., 0, 0, 4.); e(at(14, 1.30), 'boom_4', 0, .85, 0, 0, 4.); e(at(14, 1.32), 'debris_1', -1, .85, .3, 0, 4.); e(at(14, 1.9), 'rockfall_3', -5, .8, .4, 0, 2.)
e(at(15, .55), 'thud_3', -8, 1., 0, 0, .5); e(at(15, .82), 'zap_2', -9, 1., -.3, 0, 1.6, False); e(at(15, 1.15), 'boom_1', -5, 1., -.2, 0, 4.); e(at(15, 1.6), 'shimmer_2', -10, .8, -.3, 0, 2.5)
fx = np.zeros((N+SR*8, 2), 'f4'); duck = np.zeros(N)
for T, n, g, r, p, dk, L, pk in E:
    y = rd(n, r); v = np.abs(y).max(1); h = 240; v = v[:len(v)//h*h].reshape(-1, h).max(1); on = int(np.where(v > (.6 if pk else .3)*v.max())[0][0]*h) if pk else 0; pre = min(on, int((.22 if 'whoosh' in n or 'draw' in n else .012)*SR)); y = y[on-pre:on-pre+int(L*SR)+pre].copy()
    y /= np.sqrt((y[:int(.35*SR)]**2).mean())+1e-9; k = np.arange(len(y))/SR; Le = len(y)/SR; y *= (np.clip(k/.004, 0, 1)*np.clip((Le-k)/(Le*.4), 0, 1)**1.5)[:, None]; y *= np.array((min(1, 1-p*.7), min(1, 1+p*.7)), 'f4')
    i = int(T*SR)-pre; o = max(0, -i); q = min(len(y)-o, len(fx)-i-o); fx[i+o:i+o+q] += y[o:o+q]*db(g-18); s = t-T
    if dk: duck = np.minimum(duck, dk*np.where(s < -.03, 0, np.where(s < 0, (s+.03)/.03, np.exp(-np.maximum(s-.08, 0)/.22))))
fx = fx[:N]
# ---- beds: wind in the sky and the dive, rain at the end
env = lambda P: np.interp(t, [q[0] for q in P], [q[1] for q in P])[:, None]
wd = rd(W+'windflight_1.mp3'); wd = np.tile(wd[14*SR:40*SR], (2, 1))[:N]; wd = wd/np.sqrt((wd**2).mean()); fx += wd*db(-27)*env([(0, 1), (18, 1), (20.6, 2.2), (24, 2.), (29.2, 1.4), (29.4, .15), (34.4, .15), (36.4, .9), (39.4, .5), (40, .1), (44, .1)])
ra = np.tile(rd(W+'rain_1.mp3'), (2, 1))[SR:SR+N]; ra = ra/np.sqrt((ra**2).mean()); fx += ra*db(-29)*env([(0, 0), (38., 0), (39.6, 1), (44, 1)])
fade = (np.clip((43.92-t)/.35, 0, 1)**1.2)[:, None]; end = env([(0, 1), (42.6, 1), (43.8, .35), (44, 0)]); m = m*db(duck)[:, None]*fade*end; fx = fx*fade
for n, v in (('music', m), ('fx', fx), ('raw', m+fx)): wavfile.write(f'../work/FREEFALL-{n}.wav', SR, v.astype('f4'))
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '../work/FREEFALL-raw.wav', '-af', 'volume=-1dB,alimiter=limit=0.84:attack=3:release=90:level=0', '-ar', '48000', '-c:a', 'pcm_s16le', '../work/FREEFALL-sound.wav'], check=True)
q = int(SR*.5)
for n, v in (('music', m), ('fx', fx)): print(n, ' '.join('%.0f' % (20*np.log10(np.sqrt((v[i:i+q]**2).mean())+1e-6)) for i in range(0, N-q+1, q)))
