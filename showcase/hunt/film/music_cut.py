"""Sound for THE HUNT: Royalty Funk (one cut, on a downbeat at the river crash) and real thunder recordings (sound/SOURCES.csv, CC0). Writes work/THE-HUNT-sound.wav and thunder/music parts."""
import subprocess, numpy as np
from scipy.io import wavfile
SR = 48000; DUR = 26.5; N = int(DUR*SR); t = np.arange(N)/SR; db = lambda v: 10**(v/20)
rd = lambda p, r=1.: np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-af', f'asetrate={int(48000*r)},aresample={SR}' if r != 1 else f'aresample={SR}', '-f', 'f32le', '-'], stdout=subprocess.PIPE).stdout, 'f4').reshape(-1, 2)
x = rd('../../music/ncs-royaltyfunk/royaltyfunk.mp3')
# song 48.0 = kick, 60.0 = chain thrown, 64.5 = river; there it jumps to 138.0, also a downbeat, where the drums stop
J = 22.99; K = int((J-.004)*SR); m = np.zeros((N, 2), 'f4'); a = int(round((48-6.49)*SR)); m[:K] = x[a:a+K]; b = int(round((138-J)*SR)); f = int(.006*SR); m[K:] = x[K+b:N+b]; w = np.linspace(0, 1, f)[:, None]; m[K-f:K] = m[K-f:K]*(1-w)+x[K-f+b:K+b]*w
m[:int(.03*SR)] *= np.linspace(0, 1, int(.03*SR))[:, None]; m *= db(-7.5)
# time of the crack, recording, speed, level dB, how far the song steps back dB, seconds it lasts
HITS = [(.50, 1, 1., -1, -4, 5.), (4.32, 3, 1., 0, -3, 5.), (6.50, 2, 1., -7, -2, 2.5), (9.00, 4, 1., 0, -4, 5.), (12.30, 2, 1., -1, -5, 3.5), (14.83, 1, 1., 0, -4, 4.), (16.56, 4, 1., -1, -4, 4.),
        (18.96, 4, 1., 4, -8, 4.5), (18.95, 2, 1., 5, 0, 3.5), (22.97, 4, 1., 5, -11, 6.), (22.97, 1, 1., 2, 0, 6.), (25.70, 3, 1., 0, 0, 2.)]      # untouched speed: slowed thunder sounds like an explosion
th = np.zeros((N+SR*8, 2), 'f4'); duck = np.zeros(N)
for T, n, r, g, dk, L in HITS:
    y = rd(f'sound/thunder_{n}.mp3', r); e = np.abs(y).max(1); h = 240; e = e[:len(e)//h*h].reshape(-1, h).max(1); on = int(np.where(e > .30*e.max())[0][0]*h); p0 = max(0, on-int(.02*SR)); y = y[p0:p0+int(L*SR)].copy(); y /= np.sqrt((y[:SR]**2).mean())+1e-9
    k = np.arange(len(y))/SR; y *= (np.clip(k/.004, 0, 1)*np.clip((L-k)/(L*.45), 0, 1)**1.5)[:, None]; i = int((T-.02)*SR); q = min(len(y), len(th)-i); th[i:i+q] += y[:q]*db(g-17)
    s = t-T; duck = np.minimum(duck, dk*np.where(s < -.03, 0, np.where(s < 0, (s+.03)/.03, np.exp(-np.maximum(s-.25, 0)/.45)))); print('%.2f thunder_%d crack found at %.2f s' % (T, n, on/SR))
m *= db(duck)[:, None]; fade = (np.clip((DUR-t)/.45, 0, 1)**1.2)[:, None]; th = th[:N]*fade; m *= fade
for n, v in (('music', m), ('thunder', th), ('sound-raw', m+th)): wavfile.write(f'work/THE-HUNT-{n}.wav', SR, v.astype('f4'))
