"""Measures the dragon's body: tightest bend against its thickness, places where it passes through itself, and shake of the head. No rendering."""
import os, sys
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), os.environ.get('SRC','chase.py')); s = open(p, encoding='utf8').read(); s = s[:s.index('JAW = lambda t')]
i = s.index('    for o, i_, l in SK: put('); s = s[:i]+'    global CL; CL = c; return\n'+s[i:]; __file__ = p; exec(compile(s, p, 'exec'), globals())
R = max((np.percentile(np.linalg.norm(l[:, 1:], axis=1), 60) for o, i_, l in SK), key=float)*DS; big = max(SK, key=lambda k: len(k[1])); R = float(np.percentile(np.linalg.norm(big[2][:, 1:], axis=1), 60))*DS
print('BODY length %.0f radius about %.1f points %d' % (ARC.max(), R, len(ARC)))
o_ = np.argsort(ARC); 


a = np.array([0, 44, 92, 188, 300.]); prev = None
for k in np.r_[np.arange(358*2, 366*2), np.arange(393*2, 402*2), np.arange(561*2, 567*2)]:
    dragpose(k/48.); c = CL[o_]; q = np.stack([np.interp(a, ARC[o_], c[:, i]) for i in range(3)], 1)
    if prev is not None: print('JIT %.1f' % (k/2.), ' '.join('(%5.1f %5.1f %5.1f)' % tuple(x) for x in q-prev), 'head', np.round(head(k/48.), 1))
    prev = q
