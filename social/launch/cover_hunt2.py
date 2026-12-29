"""THE HUNT cover, other lettering: slash, forged, gothic, giant. cover_hunt2.py STYLE OUT"""
import sys; ST, OUT_ = sys.argv[1:3]; src = open('cover_hunt.py', encoding='utf8').read(); src = src[:src.index("def imp(")]; sys.argv = ['x', '026', '', '', '']; exec(src)
WF = 'C:/Windows/Fonts/'; r = np.random.default_rng(4); vis = (1-near)
def nz(s, k=0): n = gf(np.random.default_rng(k).normal(size=(H, W)).astype('f4'), s); return n/n.std()
def txt(t, font, w, h, y, x=None, sp=0):
    F = ImageFont.truetype(WF+font, 500); xs = 0; g = Image.new('L', (6000, 900)); D = ImageDraw.Draw(g)
    for c in t: D.text((200+xs, 100), c, font=F, fill=255); xs += F.getlength(c)+sp
    g = g.crop(g.getbbox()); c = Image.new('L', (W, H)); c.paste(g.resize((w, h), 1), ((W-w)//2 if x is None else x, y)); return np.asarray(c).astype('f4')/255
def under(a, T, k=.75, dy=16, s=18): d_ = (np.clip(blur(shift(T, (dy, 0), order=1), s)*1.8, 0, 1)*vis)[..., None]; return a*(1-k*d_)
def lay(a, T, col): k = (T*vis)[..., None]; return a*(1-k)+np.clip(col, 0, 1)*k
a = a*(1-.25*(1-st(yy, 700, 1000))*(1-near))[..., None]
def bevel(T, s=7, k=5.): b = blur(T, s); gy, gx = np.gradient(b); return np.clip(-(gy*.85+gx*.5)*s*k, -1, 1)
if ST == 'slash':
    T = np.maximum(txt('HUNTED', 'BarlowCondensed-Black.otf', 960, 270, 215, sp=6), txt('BY A DRAGON', 'BarlowCondensed-Black.otf', 960, 215, 520, sp=6)); cut = np.zeros((H, W), 'f4'); edge = np.zeros((H, W), 'f4')
    for i, x0 in enumerate((265, 455, 645, 835)):                                 # four claws dragged across the words
        t = np.clip((yy-150-18*i)/(640), 0, 1); cx = x0+95-t*250+22*np.sin(t*3+i)+nz(5, i)*1.6; w = 15*np.clip(np.sin(t*3.1416), 0, 1)**.6+nz(3, 9+i)*1.4; cut = np.maximum(cut, np.clip(w-np.abs(xx-cx), 0, 1)*(t > 0)*(t < 1)); edge = np.maximum(edge, np.exp(-np.maximum(np.abs(xx-cx)-w, 0)/9)*(t > 0)*(t < 1))
    side = sum(((xx-(x0+95-np.clip((yy-150-18*i)/640, 0, 1)*250)) > 0).astype(int) for i, x0 in enumerate((265, 455, 645, 835))); T2 = 0*T
    for q_, (dy, dx) in enumerate(((0, -5), (9, -2), (-7, 0), (10, 3), (0, 6))): T2 = np.maximum(T2, shift(T, (dy, dx), order=1)*(side == q_))            # each strip knocked a little out of line
    T = T2*(1-cut); a = under(a, T2, .8); a = a+(cut*T2*vis)[..., None]*np.array([1.2, .30, .04], 'f4')+(blur(cut*T2, 14)*vis)[..., None]*np.array([.9, .22, .03], 'f4')*.6; a = lay(a, T, np.ones(3)*(.965-.05*np.clip(nz(1.2, 20), 0, 3))[..., None]*np.array([1., .985, .95])-edge[..., None]*np.array([.05, .35, .6]))
elif ST == 'forged':
    T = np.maximum(txt('HUNTED', 'PERTIBD.TTF', 980, 270, 205, sp=8), np.maximum(txt('BY A', 'PERTIBD.TTF', 230, 74, 520, sp=20), txt('DRAGON', 'PERTIBD.TTF', 980, 270, 625, sp=8))); T = np.clip((blur(T, 1.)+nz(3, 2)*.05-.42)/.16, 0, 1); b = bevel(T, 6, 6.); b2 = bevel(T, 16, 5.); L_ = .72+.36*b+.26*b2+.10*nz(7, 5)+.05*nz(1.4, 6); C_ = np.stack([L_*1.0, L_*1.01, L_*1.05], -1)+np.clip(b, 0, 1)[..., None]*np.array([.35, .42, .5])+np.clip(-b, 0, 1)[..., None]*np.array([.55, .16, .02])*.9
    vein = np.clip(1-np.abs(nz(26, 8)+.35*nz(9, 9))*13, 0, 1)*T*(nz(60, 3) > -.3); a = under(a, T, .85, 18, 20); a = lay(a, np.clip(grey_dilation(T, size=(15, 15)), 0, 1), np.array([.015, .01, .015])*np.ones((H, W, 1))); a = lay(a, T, C_); a = a+((vein*1.2+blur(vein, 7)*1.3)*vis*T)[..., None]*np.array([1.2, .32, .04])
elif ST == 'gothic':
    T = np.maximum(txt('Hunted', 'OLDENGL.TTF', 1020, 400, 170), txt('by a dragon', 'OLDENGL.TTF', 960, 225, 600)); T = np.clip((blur(grey_dilation(T, size=(7, 7)), .8)-.35)/.3, 0, 1); a = under(a, T, .85, 10, 22); a = lay(a, T, np.ones((H, W, 3))*np.array([1., .985, .95]))
elif ST == 'giant':
    T = np.maximum(txt('RUN', 'FRAHV.TTF', 1000, 610, 200, sp=-6), 0); T = np.clip((T+nz(1.3, 2)*.05-.42)/.16, 0, 1); sc = np.clip(nz(2.2, 30)*.5+nz(16, 31)*.7-1.25, 0, 1); a = under(a, T, .8, 14, 26); a = lay(a, T*(1-.85*sc), np.array([1., .98, .94])*np.ones((H, W, 1))); s_ = txt('A DRAGON IS HUNTING HIM', 'BarlowCondensed-Bold.otf', 990, 58, 112, sp=14); a = lay(a, s_, np.ones((H, W, 3)))
a *= (1-.45*st(yy, 1700, 1920))[..., None]; a += np.random.default_rng(3).normal(size=(H, W, 1))*.011; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).save(OUT_, quality=95)
