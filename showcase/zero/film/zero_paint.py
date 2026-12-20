"""Faces of the Zero: the vampire's acting dials on a sun-burnt man. No fangs, no glow, brown eyes, stubble, a scar.
python zero_paint.py OUTDIR SIZE NAME...   (names from lastbow/film/faces.py) writes NAME.png"""
import sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
LB = Path(__file__).resolve().parents[2]/'lastbow/film/faces.py'; s = LB.read_text(encoding='utf8'); s = s[:s.index("if __name__ == '__main__'")]
def sub(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a); s = s.replace(a, b)
i = s.index('    for x_, l in ((.28, .027'); j = s.index('    for x, y, s in ((xl, yl, -1)'); s = s[:i]+s[j:]                                             # fangs out
sub('np.stack([.22+.70*g, .004+.06*g**2.4, .015+.06*g**2.4], -1)', 'np.stack([.16+.50*g, .085+.30*g, .045+.12*g], -1)'); sub('/(.0125*p[\'pup\']*k+.001)', '/(.024*p[\'pup\']*k+.001)'); sub('/(.048*k*(.45+.55*p[\'pup\']))', '/(.026*k*p[\'pup\']+.001)'); sub('over((34, 2, 8), eye*soft', 'over((20, 10, 6), eye*soft')
sub('(.55+.30*dk)*blob', '(.26+.26*dk)*blob'); sub('(.40+.35*dk)*blob', '(.22+.30*dk)*blob'); sub('over((158, 88, 98), .80*mask(lip_u', 'over((166, 106, 100), .62*mask(lip_u'); sub('over((182, 108, 116), .80*mask(lip_l', 'over((186, 124, 116), .62*mask(lip_l')
ns = dict(__name__='faces'); exec(compile(s, 'faces', 'exec'), ns); FACE, paint = ns['FACE'], ns['paint']
def man(k, Z):
    f = paint(FACE[k], Z)[0].astype('f4'); yy, xx = np.mgrid[0:Z, 0:Z].astype('f4')/Z; V = 1-yy; U = xx
    white = np.clip((f.min(-1)-.735)/.06, 0, 1)*(((V > .42) & (V < .60)) | ((V > .12) & (V < .30) & (abs(U-.5) < .17))); out = f*np.array([.84, .645, .50], 'f4'); out = out*(1-white[..., None]*.9)+f*np.array([.97, .94, .89], 'f4')*white[..., None]*.9
    g = np.random.default_rng(4); n = np.asarray(Image.fromarray((g.random((Z//2, Z//2))*255).astype('u1')).resize((Z, Z), Image.BICUBIC), 'f4')/255
    jaw = np.clip((.30-V)/.08, 0, 1)*np.clip((V-.03)/.06, 0, 1)*np.clip((abs(U-.5)-.02)/.10+.55, 0, 1)+.7*np.exp(-((V-.288)/.012)**2-((U-.5)/.085)**4); skin = f.min(-1) > .42; st = jaw*(.16+.5*(n > .63))*skin; out = out*(1-st[..., None]*.62)+np.array([.13, .085, .07])*st[..., None]*.62
    m = Image.new('L', (Z, Z)); d = ImageDraw.Draw(m); d.line([(x*Z, (1-y)*Z) for x, y in ((.742, .685), (.728, .62), (.735, .575))], fill=255, width=int(.0075*Z), joint='curve'); d.line([(x*Z, (1-y)*Z) for x, y in ((.742, .475), (.752, .42), (.744, .37))], fill=255, width=int(.0075*Z), joint='curve'); m = np.asarray(m.filter(ImageFilter.GaussianBlur(Z*.0011)), 'f4')[..., None]/255
    out = out*(1-m*.85)+np.array([.90, .60, .50])*m*.9; return Image.fromarray((np.clip(out, 0, 1)*255+.5).astype('u1'))
if __name__ == '__main__':
    O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True)
    for k in sys.argv[3:]: man(k, int(sys.argv[2])).save(O/f'{k}.png'); print('painted', k)
