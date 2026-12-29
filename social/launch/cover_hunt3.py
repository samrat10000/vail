"""THE HUNT cover with 3D letters and rich colour. cover_hunt3.py fire|ice OUT"""
import sys; ST, OUT_ = sys.argv[1:3]; src = open('cover_hunt.py', encoding='utf8').read(); src = src[:src.index("def imp(")]
PAL = dict(fire="np.array([.62, .10, 1.45], 'f4')*1.15+np.array([.05, .0, .11], 'f4')", ice="np.array([1.9, .30, .22], 'f4')*1.15+np.array([.12, .0, .06], 'f4')")[ST]; i = src.index("np.array([1.75, .52, .13], 'f4')*1.2+np.array([.07, .006, .012], 'f4')"); src = src.replace("np.array([1.75, .52, .13], 'f4')*1.2+np.array([.07, .006, .012], 'f4')", PAL); src = src.replace("np.array([1.1, .38, .10], 'f4')*.75", "np.array(%s, 'f4')*1.1" % ('[1.0, .22, 1.1]' if ST == 'fire' else '[1.2, .30, .16]')); sys.argv = ['x', '026', '', '', '']; src = src.replace('C = np.clip((Y-blur(Y, 90))*3.2+Y*1.05, 0, 1.3)', 'Yb = blur(Y, 4.5); C = np.clip((Yb-blur(Yb, 90))*2.6+Yb*.95, 0, 1.2)*(.42+.58*st(yy, 0, 620))[..., None]'); exec(src)
hot = np.array([1.5, .15, 1.0] if ST == 'fire' else [1.6, .62, .10], 'f4'); a = a+(far*np.exp(-(((xx-560)/520)**2+((yy-760)/330)**2))[..., None]*(1-.8*glow))*hot*.55                      # burning light behind the head
Y = (a@np.array([.3, .59, .11], 'f4'))[..., None]; m = near[..., None]*(1-hm); a = a*(1-m)+(Y+(a-Y)*1.75+np.array([-.02, .02, .07], 'f4')*st(Y, .05, .6))*m; ey = np.exp(-(((xx-715)/70)**2+((yy-1000)/70)**2))[..., None]
eye = np.unravel_index(np.argmax(blur((a[..., 2]*near*(xx > 600)).astype('f4'), 16)), (H, W)); print('eye', eye); g_ = np.exp(-np.hypot(xx-eye[1], (yy-eye[0]))/95)[..., None]; a = a+g_*np.array([.0, .42, 1.0], 'f4')*.75
mouth = np.exp(-(((xx-500)/170)**2+((yy-1520)/210)**2))[..., None]*near[..., None]; a = a+mouth*np.array([1.2, .12, .10], 'f4')*.30*(Y < .35)                                    # heat deep in the throat
LG = Image.new('L', (W, H)); DL = ImageDraw.Draw(LG); rg = np.random.default_rng(12)
def bolt(p, e, w, dep):
    P = [np.array(p, float), np.array(e, float)]; am = np.linalg.norm(P[1]-P[0])*.13
    for _ in range(6): P = [x for u, v in zip(P, P[1:]) for x in (u, (u+v)/2+rg.normal(size=2)*am)]+[P[-1]]; am *= .55
    for i, (u, v) in enumerate(zip(P, P[1:])): DL.line((*u, *v), fill=255, width=max(1, int(w*(1-.5*i/len(P)))))
    for _ in range(3 if dep else 0): i = rg.integers(8, len(P)-20); t = P[i+12]-P[i]; bolt(P[i], P[i]+t/np.linalg.norm(t)*rg.uniform(120, 300)+rg.normal(size=2)*60, w*.5, dep-1)
bolt((150, -20), (60, 900), 9, 1); bolt((900, -20), (1030, 860), 10, 1); bolt((560, -20), (430, 330), 6, 1)
lg = blur(np.asarray(LG).astype('f4')/255, 1.)*(1-near); lc = np.array([1.0, .62, 1.0] if ST == 'fire' else [1., .80, .50], 'f4'); a = np.clip(a, 0, 1)+lg[..., None]*1.2+(blur(lg, 10)[..., None]*2.2+blur(lg, 60)[..., None]*2.6)*lc*np.array([1., .55, 1.] if ST == 'fire' else [1., .6, .5])
g = np.asarray(Image.open(f'work4/type_{ST}.png')).astype('f4')/255; al = np.zeros((H, W), 'f4'); rgb = np.zeros((H, W, 3), 'f4'); y0 = 128; al[y0:y0+760] = g[..., 3]; rgb[y0:y0+760] = g[..., :3]; vis = 1-near
sd = (np.clip(blur(shift(al, (22, 0), order=1), 20)*1.6, 0, 1)*vis)[..., None]; a = np.clip(a, 0, 1.2)*(1-.82*sd); a = a+((blur(al, 34)*vis)[..., None])*(np.array([1., .25, .05], 'f4') if ST == 'fire' else np.array([.05, .35, 1.], 'f4'))*.35; k = (al*vis)[..., None]; a = a*(1-k)+rgb*k; hi = np.clip(rgb.min(-1)-.75, 0, 1)*al*vis; a = a+blur(hi, 10)[..., None]*1.6
q = np.random.default_rng(7); sp = np.zeros((H, W), 'f4'); im = Image.new('L', (W, H)); D = ImageDraw.Draw(im)
for _ in range(120): x, y, s_ = q.uniform(0, W), q.uniform(0, 1500), q.random()**3; an = q.uniform(-2.2, -.9); l = 4+34*s_; D.line((x, y, x+np.cos(an)*l, y+np.sin(an)*l), fill=int(120+135*q.random()), width=int(1+4*s_))
sp = np.asarray(im).astype('f4')/255*(1-.75*al); col = np.array([1., .55, .15] if ST == 'ice' else [1., .45, .95], 'f4'); a = a+(blur(sp, 1)[..., None]*1.1+blur(sp, 9)[..., None]*1.5)*col
a *= (1-.40*st(yy, 1700, 1920))[..., None]; a = np.clip(a, 0, 1); a = a+(a-blur(a, 1.4))*.25; Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')).save(OUT_, quality=95)
