"""Cover for the second reel: left half dead (red), right half alive (blue), the god behind, a heartbeat that comes back. Output 1080x1920."""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
W, H = 1080, 1920; FN = 'C:/Windows/Fonts/'; rng = np.random.default_rng(11); rd = lambda p: np.asarray(Image.open(p).convert('RGB')).astype('f4')/255
blur = lambda a, s: nd.gaussian_filter(a, (s, s)+(0,)*(a.ndim-2)); lum = lambda a: a@np.array([.3, .59, .11], 'f4'); yy, xx = np.mgrid[0:H, 0:W].astype('f4'); st = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1)); mixc = lambda a, b, m: a*(1-m[..., None])+b*m[..., None]; scr = lambda a, b: 1-(1-a)*(1-np.clip(b, 0, 1))
v = rd('work2/v8.png'); Lv = lum(v)
# ---- Veil: hand outline, bright rim cut away
P = [[(430,930),(455,870),(500,825),(548,803),(600,830),(645,880),(668,940),(680,1010),(692,1040),(722,1068),(712,1100),(712,1390),(735,1550),(758,1680),(772,1745),(700,1765),(592,1782),(575,1690),(545,1500),(538,1400),(525,1500),(490,1690),(472,1776),(305,1745),(318,1660),(352,1600),(366,1440),(378,1380),(385,1130),(356,1085),(375,1045),(402,1030),(405,985)],
     [(258,1015),(374,1115),(360,1150),(180,1388),(150,1385),(0,1262),(0,1235),(70,1160),(110,1130)], [(805,1022),(965,1160),(1010,1215),(1062,1280),(1010,1340),(900,1392),(870,1370),(720,1130),(740,1085)]]
m = Image.new('L', (W, H)); [ImageDraw.Draw(m).polygon(p, fill=255) for p in P]; m = np.asarray(m) > 0; sat = v.max(-1)-v.min(-1); blue = (v[..., 2]-v[..., 0])
band = m & ~nd.binary_erosion(m, iterations=16); bad = band & ((blur(blue, 1.2) > .16) & (blur(Lv, 1.2) > .20)); m = nd.binary_opening(m & ~bad, np.hypot(*np.mgrid[-9:10, -9:10]) <= 9); lb, n = nd.label(m); sz = nd.sum(m, lb, range(1, n+1)); m = np.isin(lb, [i+1 for i, s in enumerate(sz) if s > 9000]); m = nd.binary_fill_holes(m); m = nd.binary_erosion(m, iterations=2); M = blur(m.astype('f4'), 1.6)
# ---- the god, bigger, behind him
s = 1.12; g0 = Image.open('work2/g40.png').convert('RGB'); GX, GY = 634, 330; big = g0.resize((int(W*s), int(H*s)), 3); ox, oy = int(540-GX*s), int(318-GY*s); cv = Image.new('RGB', (W, H)); cv.paste(big, (ox, oy)); god = np.asarray(cv).astype('f4')/255
gm = (1-st(xx, ox+W*s-330, ox+W*s-25))*blur(((xx-ox >= 0) & (xx-ox < W*s) & (yy-oy >= 0)).astype('f4'), 30)*(1-st(yy, 640, 900)); god = np.clip((god-.10)*1.25, 0, 1); god = np.clip(god+(god-blur(god, 4))*.8, 0, 1); bg = mixc(v, 1-(1-v*.42)*(1-god*.95), gm)
bg = np.clip(bg+(bg-blur(bg, 3))*.4, 0, 1); hole = blur(m.astype('f4'), 9)[..., None]
# ---- two worlds: a torn line between them
ys = np.linspace(-40, H+40, 34); jx = 540+rng.normal(size=34)*46; jx[13:26] = 540; J = np.interp(np.arange(H), ys, jx)[:, None]; R = st(xx-J, -7, 7); L = np.clip(lum(bg), 0, 1); c = L**1.18
red = np.stack([np.clip(c*1.75, 0, 1), np.clip(c**2.1*.95, 0, 1), np.clip(c**2.6*.78, 0, 1)], -1); red = np.clip((red-.03)*1.04, 0, 1)*np.array([1, .80, .74], 'f4')
bl = np.clip(lum(bg)[..., None]+(bg-lum(bg)[..., None])*1.35, 0, 1); bl = np.clip(bl*np.array([.82, 1.0, 1.16], 'f4'), 0, 1); bl = bl**1.10
o = mixc(red, bl, R); r = np.hypot((xx-540)/800, (yy-1000)/1180); o *= (1-.62*st(r, .55, 1.2))[..., None]
# ---- lightning
def bolt(p, q, rough=.20, depth=7):
    L_ = [np.array(p, float), np.array(q, float)]
    for _ in range(depth):
        N = []
        for a, b in zip(L_[:-1], L_[1:]): d = b-a; N += [a, (a+b)/2+np.array([-d[1], d[0]])*rng.normal()*rough]
        L_ = N+[L_[-1]]
    return [tuple(x) for x in L_]
def draw(lines, w): im = Image.new('L', (W*2, H*2)); D = ImageDraw.Draw(im); [D.line([(x*2, y*2) for x, y in l], fill=int(255*k), width=max(1, int(w*2*k)), joint='curve') for l, k in lines]; return np.asarray(im.resize((W, H), 3)).astype('f4')/255
def glow(o, a, col, core=(1, 1, 1), g=1.): h = sum(blur(a, s_)*k for s_, k in ((5, 1.1), (16, 1.5), (48, 2.1))); o = scr(o, h[..., None]*np.array(col, 'f4')*g); return mixc(o, np.array(core, 'f4')*np.ones_like(o), np.clip(a, 0, 1))
tear = [(float(J[y, 0]), y) for y in range(0, 806, 22)]; o = glow(o, draw([(tear, 1)], 7), (.75, .55, 1.), g=.8)
lines = []
for a, b in (((560, 0), (1080, 520)), ((1000, 0), (820, 640)), ((700, 860), (1080, 640)), ((760, 1010), (1010, 560)), ((900, 1400), (1080, 1010))):
    l = bolt(a, b); lines.append((l, .85)); [lines.append((bolt(l[i], np.array(l[i])+rng.normal(size=2)*150), .38)) for i in rng.integers(20, len(l)-10, 3)]
o = glow(o, draw(lines, 6), (.10, .42, 1.), g=.8)
# ---- heartbeat: flat on the left, exploding on the right
Y0 = 938; o = glow(o, draw([([(0, Y0), (470, Y0)], 1)], 9), (1., .05, .03), (1, .80, .74), 1.1)
q = [(640, Y0), (712, Y0), (735, Y0-46), (757, Y0+34), (782, Y0-330), (822, Y0+190), (856, Y0-120), (884, Y0), (938, Y0), (958, Y0-40), (976, Y0+26), (1000, Y0-235), (1032, Y0+130), (1056, Y0), (1080, Y0)]; o = glow(o, draw([(q, 1)], 11), (.08, .55, 1.), g=1.25)
# ---- the figure: ash on the dead side, lit on the living side
f = v.copy(); hz = blur(np.minimum(v, .55), 24); f = np.clip((f-hz*np.array([.10, .16, .34], 'f4'))*1.32, 0, 1); f = np.clip(f+(f-blur(f, 2.2))*.9, 0, 1); lf = lum(f)[..., None]; dead = np.clip(lf*np.array([1.02, .62, .58], 'f4')*1.10, 0, 1); live = np.clip(lf+(f-lf)*.92, 0, 1); live = np.clip(live*np.array([1.02, 1.06, 1.18], 'f4')+np.array([0, .012, .04], 'f4'), 0, 1); hair = m & (yy < 1062) & (v[..., 0] > .42) & (yy > 805) & (abs(xx-545) < 130); hr = blur(hair.astype('f4'), 1.5); live = mixc(live, np.clip(lf*np.array([1.08, 1.16, 1.28], 'f4')*1.12, 0, 1), hr); dead = mixc(dead, np.clip(lf*np.array([1.12, .84, .80], 'f4'), 0, 1), hr)
R2 = st(xx-545, -16, 16); fig = mixc(dead, live, R2)
for w_, k in ((5, .95), (20, .50)):                                        # edge light from each world
    e = np.clip(m.astype('f4')-blur(m.astype('f4'), w_), 0, 1)*2*k; fig = scr(fig, e[..., None]*mixc(np.ones((H, W, 3), 'f4')*np.array([1., .10, .06], 'f4'), np.ones((H, W, 3), 'f4')*np.array([.16, .58, 1.], 'f4'), R2))
cr = []                                                                     # light breaks out of the living side
for a, b in (((548, 1090), (700, 1210)), ((560, 1160), (610, 1390)), ((560, 1240), (700, 1330)), ((640, 1110), (690, 1385)), ((790, 1070), (900, 1230)), ((770, 1120), (860, 1290))): l = bolt(a, b, .24, 6); cr.append((l, .75)); cr.append((bolt(l[len(l)//2], np.array(l[len(l)//2])+rng.normal(size=2)*50, .25, 5), .45))
cr = draw(cr, 4)*m; fig = glow(fig, cr, (.08, .45, 1.), g=.8); base = mixc(o, fig, M); halo = blur(m.astype('f4'), 26)*(1-M); base = scr(base, halo[..., None]*mixc(np.ones((H, W, 3), 'f4')*np.array([.62, .05, .02], 'f4'), np.ones((H, W, 3), 'f4')*np.array([.10, .42, .95], 'f4'), R)*.75)
# ---- embers and sparks
sp = Image.new('RGB', (W, H)); D = ImageDraw.Draw(sp)
for _ in range(170): x, y = rng.uniform(0, W), rng.uniform(0, H); a = rng.uniform(1, 3.6); D.ellipse([x-a, y-a*1.6, x+a, y+a*1.6], fill=(255, 96, 40) if x < 540 else (150, 215, 255))
sp = np.asarray(sp).astype('f4')/255*(1-M*.8)[..., None]; base = scr(scr(base, sp), blur(sp, 7)*2.2); Image.fromarray((np.clip(base, 0, 1)*255).astype('u1')).save('work2/no-text.png')
# ---- title
def fit(t, w, h, y, font='impact.ttf', x=None): f_ = ImageFont.truetype(FN+font, 500); b = f_.getbbox(t); im = Image.new('L', (b[2]-b[0]+8, b[3]-b[1]+8)); ImageDraw.Draw(im).text((4-b[0], 4-b[1]), t, font=f_, fill=255); o_ = Image.new('L', (W, H)); o_.paste(im.resize((w, h), 3), ((W-w)//2 if x is None else x, y)); return np.asarray(o_).astype('f4')/255
sh = lambda a, dx, dy: nd.shift(a, (dy, dx), order=1); A = fit('DEAD', 980, 320, 1352); B = fit('FOR 4 MINUTES', 980, 142, 1700)
ck = Image.new('L', (W, H)); D = ImageDraw.Draw(ck)
for a, b, w_ in (((540, 1340), (575, 1700), 9), ((330, 1345), (190, 1560), 6), ((250, 1450), (330, 1672), 5), ((760, 1350), (705, 1560), 6), ((930, 1345), (985, 1520), 5), ((640, 1500), (850, 1672), 5), ((60, 1560), (230, 1610), 4)): D.line(bolt(a, b, .22, 5), fill=255, width=w_)
ck = np.asarray(ck).astype('f4')/255; T = np.maximum(A, B); crack = ck*A; T1 = T*(1-crack); base *= (1-.72*st(yy, 1290, 1420)*(1-st(yy, 1850, 1920)*.4))[..., None]*(1-0*xx[..., None])
sd = np.clip(blur(sh(T, 0, 16), 20)*1.8, 0, 1); base *= (1-.8*sd)[..., None]; gl = sum(blur(T, s_)*k for s_, k in ((14, .8), (44, 1.1))); base = scr(base, gl[..., None]*mixc(np.ones((H, W, 3), 'f4')*np.array([.95, .05, .02], 'f4'), np.ones((H, W, 3), 'f4')*np.array([.04, .36, 1.], 'f4'), st(xx, 440, 640))*.75)
ol = blur(nd.grey_dilation(T, size=(15, 15)), 1.1); base = base*(1-ol[..., None])+np.array([.018, .008, .022], 'f4')*ol[..., None]
g_ = np.where(yy < 1690, (yy-1352)/320, (yy-1700)/142).clip(0, 1); S = st(xx, 480, 600); top = np.ones((H, W, 3), 'f4'); lo = mixc(np.ones((H, W, 3), 'f4')*np.array([1., .13, .08], 'f4'), np.ones((H, W, 3), 'f4')*np.array([.16, .60, 1.], 'f4'), S); face = mixc(top, lo, st(g_, .18, 1.0)); bv = np.clip(T-sh(T, 3, 5), 0, 1)*.35; face = np.clip(face+bv[..., None], 0, 1); base = mixc(base, face, T1)
base = glow(base, np.clip(crack*st(xx, 520, 600), 0, 1)*.8, (.10, .55, 1.), (.85, .96, 1.), .55)
base = np.clip(base+rng.normal(size=(H, W, 1))*.012, 0, 1); im = Image.fromarray((base*255).astype('u1')); im.save('VEIL-cover-dead-4-minutes.png'); im.save('VEIL-cover-dead-4-minutes.jpg', quality=94)
a = Image.new('RGB', (1560, 1000), (20, 20, 20)); a.paste(im.resize((562, 1000), 3), (0, 0)); a.paste(im.resize((112, 200), 3), (580, 0)); a.paste(im.crop((200, 750, 900, 1450)).resize((560, 560), 3), (580, 220)); a.paste(Image.open('VEIL-cover-broken-chain.jpg').resize((225, 400), 3), (1160, 0)); a.paste(im.resize((225, 400), 3), (1160, 420)); a.save('work2/check.png')
