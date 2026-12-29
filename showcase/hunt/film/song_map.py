"""Tempo, beat phase and loudness map of the song."""
import subprocess, sys, numpy as np
sr = 22050; x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', sys.argv[1], '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], stdout=subprocess.PIPE).stdout, 'f4')
n, h = 1024, 256; F = np.abs(np.fft.rfft(np.lib.stride_tricks.sliding_window_view(x, n)[::h]*np.hanning(n).astype('f4'), axis=1)); fr = np.fft.rfftfreq(n, 1/sr); lo = F[:, fr < 130].mean(1); on = np.maximum(np.diff(np.log1p(F*10), axis=0), 0).sum(1); fps = sr/h
best = max((on[np.clip(((ph+np.arange(0, len(on)/fps-1, 60/b))*fps).astype(int), 0, len(on)-1)].mean(), b, ph) for b in np.arange(156, 164.01, .05) for ph in np.arange(0, 60/b, .02)); print('tempo, phase', [round(float(v), 3) for v in best])
for i in range(int(len(x)/sr)): print('%3d rms %.3f low %5.1f' % (i, np.sqrt((x[i*sr:(i+1)*sr]**2).mean()), lo[int(i*fps):int((i+1)*fps)].mean()), end='\n' if i % 4 == 3 else ' | ')
