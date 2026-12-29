"""Cover for the teaser: chosen frame, clearer figure, title behind the hood and under the lightning. Output 1080x1920."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage as nd
W, H = 1080, 1920; F = 'C:/Windows/Fonts/'; rng = np.random.default_rng(4)
src = np.asarray(Image.open('work/f06.png').convert('RGB')).astype('f4')/255
blur = lambda a, s: nd.gaussian_filter(a, (s, s)+(0,)*(a.ndim-2)); lum = lambda a: a@np.array([.3, .59, .11], 'f4')
yy, xx = np.mgrid[0:H, 0:W].astype('f4'); st = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1))
# figure mask: hand outline, then the bright rim is cut away
P = [(440,915),(520,903),(580,908),(612,930),(605,965),(612,1010),(630,1050),(632,1078),(700,1100),(820,1115),(862,1135),(864,1190),(850,1215),(848,1300),(838,1325),(720,1305),(700,1350),(690,1400),(700,1480),(715,1560),(722,1640),(728,1675),(690,1765),(610,1755),(548,1745),(543,1680),(450,1775),(400,1812),(370,1817),(330,1795),(262,1700),(300,1650),(385,1580),(415,1475),(400,1420),(395,1370),(380,1310),(285,1240),(340,1175),(360,1110),(352,1080),(362,1010),(400,950)]
m = Image.new('L', (W, H)); ImageDraw.Draw(m).polygon(P, fill=255); m = np.asarray(m) > 0
band = m & ~nd.binary_erosion(m, iterations=14); L = lum(src); m = nd.binary_opening(m & ~(band & (blur(L, 1.5) > .66)), iterations=2); M = blur(m.astype('f4'), 1.6)[..., None]
# figure: take the blue haze out, keep hair, chain and cracks bright
haze = blur(np.minimum(src, .62), 26); k = (.66*(1-st(yy, 1330, 1560)))[..., None]; fig = np.clip((src-haze*k*np.array([.95, .95, .92], 'f4'))/(1-.50*k), 0, 1)
fig = np.clip(fig*1.12, 0, 1); hi = st(L, .74, .92)[..., None]; fig = fig*(1-hi)+np.maximum(fig, src)*hi
# background: richer blue, darker top and sides, orange kept as an accent
g = src.copy(); gl = lum(g)[..., None]; g = np.clip(gl+(g-gl)*1.18, 0, 1); g = np.clip(g+(g-blur(g, 3))*.5, 0, 1)
g *= (1-.62*np.exp(-((yy-560)/330)**4)*(1-.0*xx))[..., None]; r = np.hypot((xx-540)/760, (yy-1250)/1150); g *= (1-.55*st(r, .62, 1.25))[..., None]
base = g*(1-M)+fig*M; bloom = blur(np.clip(base-.7, 0, 1), 34); base = 1-(1-base)*(1-np.clip(bloom*.9, 0, 1)*(1-.75*M))
Image.fromarray((np.clip(base, 0, 1)*255).astype('u1')).save('work/clean_dark.png')
c = src.copy(); c = np.clip(lum(c)[..., None]+(c-lum(c)[..., None])*1.15, 0, 1); c *= (1-.45*st(r, .7, 1.3))[..., None]; Image.fromarray((np.clip(c*(1-M)+fig*M, 0, 1)*255).astype('u1')).save('VEIL-cover-no-text.png')
# title
def line(t, w, y, font):   # text as a mask of an exact width, its top at y
    f = ImageFont.truetype(F+font, 400); b = f.getbbox(t); im = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8)); ImageDraw.Draw(im).text((4-b[0], 4-b[1]), t, font=f, fill=255); s = w/im.width; im = im.resize((w, int(im.height*s)), 3); o = Image.new('L', (W, H)); o.paste(im, ((W-w)//2, y)); return np.asarray(o).astype('f4')/255, im.height
def fit(t, w, h, y, font):
    f = ImageFont.truetype(F+font, 500); b = f.getbbox(t); im = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8)); ImageDraw.Draw(im).text((4-b[0], 4-b[1]), t, font=f, fill=255); o = Image.new('L', (W, H)); o.paste(im.resize((w, h), 3), ((W-w)//2, y)); return np.asarray(o).astype('f4')/255
T = np.maximum(fit('BROKEN', 930, 285, 350, 'impact.ttf'), fit('CHAIN', 930, 295, 660, 'impact.ttf'))
# one jagged break runs through both words; the two sides slide apart
ys = np.linspace(300, 990, 24); jag = np.interp(np.arange(H), ys, np.interp(ys, [300, 480, 640, 800, 990], [418, 462, 560, 640, 672])+rng.normal(size=24)*17); right = xx > jag[:, None]
sh = lambda a, dx, dy: nd.shift(a, (dy, dx), order=1); T = np.maximum(sh(T*(~right), -9, 9), sh(T*right, 9, -9))
for q0 in ((95, 420), (262, 600), (905, 400), (760, 610), (880, 900), (1000, 690)):   # small cracks inside the letters
    p = [np.array(q0, float)]; a = rng.uniform(0, 6.28)
    for _ in range(5): a += rng.normal()*.6; p.append(p[-1]+np.array([np.cos(a), np.sin(a)])*rng.uniform(14, 32))
    im = Image.new('L', (W, H)); ImageDraw.Draw(im).line([tuple(q) for q in p], fill=255, width=4); T = np.clip(T-np.asarray(im)/255., 0, 1)
S, sh_ = line('EVERYONE HAS A POWER. MINE IS A', 900, 278, 'ariblk.ttf')
vis = 1-M[..., 0]; T *= vis
sd = np.clip(blur(np.maximum(sh(T, 0, 14), S), 16)*1.7, 0, 1); ol = nd.grey_dilation(T, size=(13, 13)); ol = blur(ol, 1.2)*vis
o = base*(1-.80*sd*vis)[..., None]; o = o*(1-ol)[..., None]+np.array([.008, .02, .07], 'f4')*ol[..., None]
glow = blur(T, 26)*1.1*vis; o = 1-(1-o)*(1-glow[..., None]*np.array([.05, .30, .85], 'f4')*.75)
v = st((yy-338) % 314, 40, 300)[..., None]; face = np.array([1., 1., 1.], 'f4')*(1-v)+np.array([.42, .74, 1.], 'f4')*v; bev = np.clip(sh(T, 0, 5)-T, 0, 1)+0; edge = np.clip(T-sh(T, 2, 4), 0, 1)[..., None]; face = face*(1-edge*.0)+edge*.12
o = o*(1-T[..., None])+np.clip(face, 0, 1)*T[..., None]
sg = np.clip(nd.grey_dilation(S, size=(7, 7)), 0, 1)[..., None]; o = o*(1-sg*.85); o = o*(1-S[..., None])+np.array([1., .80, .36], 'f4')*S[..., None]
# the film's own lightning passes over the letters
bolt = np.clip(L-blur(L, 14)-.10, 0, 1)*3.2; bolt = np.clip(bolt, 0, 1)*st(L, .5, .75)*(1-st(yy, 830, 930))*vis*(1-T)*(1-S); bb = np.clip(blur(nd.grey_dilation(bolt, size=(3, 3)), .9)*1.15, 0, 1); halo = np.clip(blur(bb, 7)*1.7, 0, 1)*.4
o = o*(1-.70*halo*T)[..., None]+(halo*T)[..., None]*np.array([.02, .16, .75], 'f4')*.70; o = o*(1-bb[..., None])+bb[..., None]*np.array([.93, .97, 1.], 'f4')
o = np.clip(o+rng.normal(size=(H, W, 1))*.010, 0, 1); im = Image.fromarray((o*255).astype('u1')); im.save('VEIL-cover-broken-chain.png'); im.convert('RGB').save('VEIL-cover-broken-chain.jpg', quality=94)
a = Image.new('RGB', (1500, 900), (20, 20, 20)); a.paste(im.resize((506, 900), 3), (0, 0)); a.paste(im.crop((0, 240, 1080, 1680)).resize((360, 480), 3), (530, 0)); a.paste(im.resize((112, 200), 3), (530, 500)); a.paste(Image.open('VEIL-cover-no-text.png').resize((506, 900), 3), (940, 0)); a.save('work/check.png')
