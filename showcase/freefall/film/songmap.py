"""songmap.py SONG LO HI : tempo, beat phase, and level of bass / middle / treble for every half second"""
import subprocess, sys, numpy as np
sr = 22050; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], stdout=subprocess.PIPE).stdout, 'f4')
n, h = 1024, 256; F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[::h]*np.hanning(n).astype('f4'), axis=1)); fr = np.fft.rfftfreq(n, 1/sr); fps = sr/h
on = np.maximum(np.diff(np.log1p(F*10), axis=0), 0).sum(1); q = np.arange(0, len(on)/fps-1, .01)
best = sorted(((on[np.clip(((ph+np.arange(0, len(on)/fps-1, 60/b))*fps).astype(int), 0, len(on)-1)].mean(), round(float(b), 2), round(float(ph), 3)) for b in np.arange(float(sys.argv[2]), float(sys.argv[3]), .05) for ph in np.arange(0, 60/b, .02)), reverse=True)[:3]; print('tempo, phase', best)
B = [F[:, a].mean(1) for a in (fr < 130, (fr >= 200) & (fr < 2000), fr > 5000)]; k = int(fps/2)
for i in range(0, int(len(x)/sr*2)-1):
    if i % 8 == 0: print('\n%5.1f ' % (i/2), end='')
    print('%4.0f/%3.0f/%3.1f' % tuple(b[int(i/2*fps):int(i/2*fps)+k].mean() for b in B), end=' ')
