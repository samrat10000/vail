"""Measures the dragon's body: tightest bend against its thickness, places where it passes through itself, and shake of the head. No rendering."""
import os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get('SRC','chase.py')); s = open(p, encoding='utf8').read(); s = s[:s.index('JAW = lambda t')]
i = s.index('    for o, i_, l in SK: put('); s = s[:i]+'    global CL; CL = c; return\n'+s[i:]; __file__ = p; exec(compile(s, p, 'exec'), globals())
R = max((np.percentile(np.linalg.norm(l[:, 1:], axis=1), 60) for o, i_, l in SK), key=float)*DS; big = max(SK, key=lambda k: len(k[1])); R = float(np.percentile(np.linalg.norm(big[2][:, 1:], axis=1), 60))*DS
print('BODY length %.0f radius about %.1f points %d' % (ARC.max(), R, len(ARC)))
o_ = np.argsort(ARC); 

a = np.arange(20, ARC.max()-4, 12.); Q = []; bad = 0
for fr in range(360, 636):
    dragpose(fr/24.); c = CL[o_]; Q.append(np.stack([np.interp(a, ARC[o_], c[:, i]) for i in range(3)], 1)); b = np.arange(8, ARC.max()-2, 4.); q = np.stack([np.interp(b, ARC[o_], c[:, i]) for i in range(3)], 1); D = np.linalg.norm(q[:, None]-q[None], axis=2); bad += bool(((D < 1.8*R) & (np.abs(b[:, None]-b[None]) > 3.2*R)).any())
Q = np.array(Q); j = np.linalg.norm(Q[3:]-3*Q[2:-1]+3*Q[1:-2]-Q[:-3], axis=2)
print('JIT', os.environ.get('SRC'), 'frames passing through itself', bad, 'of 276')
for lo in range(0, 273, 24): print('JIT %.0f s  shake median %.2f  worst %.2f at frame %d arc %.0f' % (15+lo/24., np.median(j[lo:lo+24]), j[lo:lo+24].max(), 361+lo+j[lo:lo+24].max(1).argmax(), a[j[lo:lo+24].max(0).argmax()]))
