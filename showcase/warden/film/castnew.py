# Cuts each actor's single take into lines. Finds the pauses, then fits pieces to lines by order and expected length.
import sys, subprocess, numpy as np, wave, os, shots
W = sys.argv[1]+'/new'; OUT = sys.argv[1]; SR = 44100; L = {}
for q in shots.SH:
    for i, (t, who, s) in enumerate(q['say']):
        if not os.path.exists('%s/lines/%s_%d.wav' % (OUT, q['id'], i)) and q['id'] != '11N': L.setdefault('Veil' if who == 'Warden' else who, []).append((q['id'], i, s))
for who, ln in L.items():
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', '%s/%s.mp3' % (W, who), '-ac', '1', '-ar', str(SR), '-f', 's16le', '-'], capture_output=True).stdout, np.int16).astype(np.float32)/32768
    h = SR//100; e = np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1, h)**2, 1)); e = np.convolve(e, np.ones(5)/5, 'same'); on = e > max(.004, np.percentile(e, 95)*.035); P = []; i = 0
    while i < len(on):
        if on[i]:
            j = i
            while j < len(on) and on[j:j+16].any(): j += 1
            if j-i > 7: P.append((i, j))
            i = j
        else: i += 1
    n, m = len(P), len(ln); need = np.array([len(s)*.062+.15 for *_, s in ln]); tot = sum(b-a for a, b in P)/100; need *= tot/need.sum(); C = np.full((m+1, n+1), 1e9); B = {}; C[0, 0] = 0
    for a in range(1, m+1):
        for b in range(a, n+1):
            for c in range(a-1, b):
                d = (P[b-1][1]-P[c][0])/100; gap = max([0]+[(P[k+1][0]-P[k][1])/100 for k in range(c, b-1)]); g0 = (P[c][0]-P[c-1][1])/100 if c else 1; v = C[a-1, c]+(np.log(d/need[a-1]))**2+gap*2.2+max(0, .6-g0)*2
                if v < C[a, b]: C[a, b] = v; B[a, b] = c
    b = n; R = []
    for a in range(m, 0, -1): c = B[a, b]; R.append((P[c][0], P[b-1][1])); b = c
    print(who, 'pieces', n, 'lines', m, 'cost %.2f' % C[m, n])
    for (sid, i, s), (a, b) in zip(ln, R[::-1]):
        y = x[max(0, a*h-int(.04*SR)):b*h+int(.09*SR)].copy(); k = int(.02*SR); y[:k] *= np.linspace(0, 1, k); y[-k:] *= np.linspace(1, 0, k); w = wave.open('%s/lines/%s_%d.wav' % (OUT, sid, i), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1)*32000).astype(np.int16).tobytes()); w.close(); print('   %-4s %.2fs  %s' % (sid, len(y)/SR, s))
