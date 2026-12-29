"""Measures the dragon's body: tightest bend against its thickness, places where it passes through itself, and shake of the head. No rendering."""
import os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chase.py'); s = open(p, encoding='utf8').read(); s = s[:s.index('JAW = lambda t')]
i = s.index('    for o, i_, l in SK: put('); s = s[:i]+'    global CL; CL = c; return\n'+s[i:]; __file__ = p; exec(compile(s, p, 'exec'), globals())
R = max((np.percentile(np.linalg.norm(l[:, 1:], axis=1), 60) for o, i_, l in SK), key=float)*DS; big = max(SK, key=lambda k: len(k[1])); R = float(np.percentile(np.linalg.norm(big[2][:, 1:], axis=1), 60))*DS
print('BODY length %.0f radius about %.1f points %d' % (ARC.max(), R, len(ARC)))
o_ = np.argsort(ARC); 
for t in [float(x) for x in np.r_[np.arange(6.5, 15, .5), np.arange(15, 26.5, .25)]]:
    dragpose(t); c = CL[o_]; a = np.arange(8, ARC.max()-2, 3.); q = np.stack([np.interp(a, ARC[o_], c[:, i]) for i in range(3)], 1); d1 = np.gradient(q, 3., axis=0); d2 = np.gradient(d1, 3., axis=0); k = np.linalg.norm(np.cross(d1, d2), axis=1)/(np.linalg.norm(d1, axis=1)**3+1e-9); D = np.linalg.norm(q[:, None]-q[None], axis=2); far = np.abs(a[:, None]-a[None]) > 3.2*R; hit = (D < 1.8*R) & far; g = lambda z: unit(head(z+.01)-head(z-.01))
    print('BODY t %5.1f tightest bend %5.1f at %3.0f | bent tighter than its thickness %3.0f%% | through itself %3.0f%%' % (t, 1/max(k.max(), 1e-6), a[k.argmax()], 100*(k > 1/R).mean(), 100*hit.any(1).mean()))
