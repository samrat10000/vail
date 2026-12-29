"""Eye pictures for the hunter, painted anew: lids stay, the iris slides. python sreyes.py OUT -> eye0..eye8.png, glow0..glow8.png (0 = ahead, 8 = at Veil)"""
import sys; import numpy as np; from pathlib import Path; from PIL import Image, ImageDraw; from scipy.ndimage import gaussian_filter as gf
O = Path(sys.argv[1]); O.mkdir(parents=True, exist_ok=True); T = Path(__file__).resolve().parent/'tex'; f, g = [np.asarray(Image.open(T/n).convert('RGB'), 'f4')/255 for n in ('hunter_face.png', 'hunter_glow.png')]; Z = f.shape[0]; yy, xx = (np.mgrid[0:Z, 0:Z]+.5)/Z
U, W = (xx-.15)/.7*1200, (yy-.36)/.24*300                                   # the drawing board: 1200 x 300 over both eyes
UP = [(16, 141), (40, 131), (80, 124), (130, 121), (200, 122), (250, 130), (320, 150), (380, 181), (441, 222)]; DN = [(441, 222), (380, 232), (300, 237), (200, 230), (125, 212), (70, 186), (16, 141)]
sm = lambda a, b, x: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
for k in range(9):
    a, gl = f.copy(), g.copy(); off = 8-46*k/8
    for mir in (0, 1):
        u = 1200-U if mir else U; pts = [((((1200-x) if mir else x)/1200*.7+.15)*Z*4, (y/300*.24+.36)*Z*4) for x, y in UP+DN]; x0, x1, y0, y1 = [int(v) for v in (min(p[0] for p in pts)/4-8, max(p[0] for p in pts)/4+8, min(p[1] for p in pts)/4-8, max(p[1] for p in pts)/4+8)]
        im = Image.new('L', ((x1-x0)*4, (y1-y0)*4)); ImageDraw.Draw(im).polygon([(x-x0*4, y-y0*4) for x, y in pts], fill=255); M = gf(np.asarray(im.resize((x1-x0, y1-y0), Image.LANCZOS), 'f4')/255, .7)[..., None]; s = np.s_[y0:y1, x0:x1]; u_, w_ = u[s], W[s]; X = U[s]-((975 if mir else 225)+off); Y = (w_-172)*1.0; ar = .24*300/(.7*1200)*1200/300; Y = Y*(.24/300)/(.7/1200); r = np.hypot(X, Y); an = np.arctan2(Y, X)
        top = np.interp(u_, [p[0] for p in UP], [p[1] for p in UP]); white = np.array([.84, .76, .73]); c = white*(1-.0*w_[..., None])+(np.array([.40, .23, .24])-white)*(1-sm(6, 62, w_-top))[..., None]
        ray = .5+.5*np.cos(an*44+np.sin(an*7)*1.5); q = np.clip(r/100, 0, 1); iris = np.array([.62, .37, .05])*(.55+.75*q*(1-sm(.70, 1., q)))[..., None]+np.array([.42, .25, .03])*(ray*sm(.22, .5, q)*(1-sm(.70, .92, q)))[..., None]; iris = iris*(1-sm(.80, .97, q))[..., None]+np.array([.13, .02, .015])*sm(.80, .97, q)[..., None]; iris = iris*(.45+.55*sm(0, 46, w_-top))[..., None]
        slit = 1-sm(-1.5, 2.5, np.abs(X)-19*np.sqrt(np.clip(1-(Y/62)**2, 0, 1))); iris = iris*(1-slit[..., None])+.008*slit[..., None]; ii = (1-sm(100, 104, r))[..., None]; c = c*(1-ii)+iris*ii; hl = (1-sm(.85, 1.1, np.hypot((X+34)/18, (Y+22)/14)))[..., None]; c = c*(1-hl)+np.array([1, .95, .93])*hl
        a[s] = a[s]*(1-M)+c*M; e_ = (iris*np.array([1., .8, .5]))*ii*(1-slit[..., None])*.55; gl[s] = gl[s]*(1-M)+e_*M
    Image.fromarray((a.clip(0, 1)*255).astype('u1')).save(O/f'eye{k}.png'); Image.fromarray((gl.clip(0, 1)*255).astype('u1')).save(O/f'glow{k}.png')
