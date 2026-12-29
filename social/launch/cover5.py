"""Second reel cover: Veil bursting at the camera (real frame), heavy two-line title like the BROKEN CHAIN cover, standing behind him. Ink edge as on the first cover."""
from cover4 import *
def imp(t, w, h, y, ang):
    f = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', 600); b = f.getbbox(t); g = Image.new('L', (b[2]-b[0], b[3]-b[1])); ImageDraw.Draw(g).text((-b[0], -b[1]), t, font=f, fill=255); c = Image.new('L', (W, H)); c.paste(g.resize((w, h), 1), ((W-w)//2, y)); return np.asarray(c.rotate(ang, 3, center=(W/2, 600))).astype('f4')/255
def make2(tilt, vy, z, l1, l2, name):
    im = Image.open('work3/n/20.png').convert('RGB'); m = Image.new('L', (W*2, H*2)); ImageDraw.Draw(m).polygon([((x*.72+130)*2, (y*.72+760)*2) for x, y in P20], fill=255); m = m.resize((W, H), 1); c, to = (500, 1000), (552, vy)
    a = np.asarray(view(im, z, c, to, -4)).astype('f4')/255; m = np.asarray(view(m, z, c, to, -4)).astype('f4')/255; m = np.clip((blur(m, 2.0)-.45)/.4, 0, 1)
    L = (a@np.array([.3, .59, .11], 'f4'))[..., None]; a = np.clip(L+(a-L)*(1.12+.35*(1-st(yy, 500, 900)))[..., None], 0, 1); a = np.clip((a-.05)*1.10, 0, 1); a = np.clip(a+(a-blur(a, 2.5))*.5, 0, 1); f = np.clip(a*1.2+(a-blur(a, 12))*.35, 0, 1); a = a*(1-m[..., None])+f*m[..., None]
    a *= (1-.28*(1-st(yy, 560, 900))*(1-m))[..., None]                                    # calmer sky so the title carries
    line = np.clip((L[..., 0]-blur(L[..., 0], 14))*4-.45, 0, 1)*(1-m); sy = yy+(xx-W/2)*math.tan(math.radians(tilt))
    for t, (y, h) in zip(('DEAD FOR', '4 MINUTES'), (l1, l2)):
        T = imp(t, 990, h, y, tilt); g = st(sy, y+h*.25, y+h*1.02)[..., None]; col = np.array([1, 1, 1], 'f4')*(1-g)+np.array([.40, .74, 1.], 'f4')*g
        vis = 1-m; T = T*vis; sd = np.clip(blur(nd.shift(T, (14, 0), order=1), 16)*1.7, 0, 1)*vis; ol = blur(nd.grey_dilation(T, size=(13, 13)), 1.2)*vis          # ink edge, shadow and glow exactly as in cover.py
        a = a*(1-.80*sd)[..., None]; a = a*(1-ol)[..., None]+np.array([.008, .02, .07], 'f4')*ol[..., None]; a = 1-(1-a)*(1-(blur(T, 26)*1.1*vis)[..., None]*np.array([.05, .30, .85], 'f4')*.45)
        a = a*(1-ol*(1-T))[..., None]+np.array([.008, .02, .07], 'f4')*(ol*(1-T))[..., None]; e = np.clip(T-nd.shift(T, (4, 2), order=1), 0, 1)[..., None]; k = T[..., None]; a = a*(1-k)+np.clip(col+e*.12, 0, 1)*k
    a *= (1-.6*st(yy, 1560, 1900))[..., None]; a += np.random.default_rng(3).normal(size=(H, W, 1))*.012; im = Image.fromarray((np.clip(a, 0, 1)*255).astype('u1')); im.save(name, quality=95); return im
if __name__ == '__main__':
    A = make2(0, 1185, 1.52, (232, 322), (582, 322), 'VEIL-cover-dead-bold-ink.jpg'); B = make2(4, 1040, 1.52, (110, 340), (478, 340), 'work3/boldB.png'); s = Image.new('RGB', (1760, 1000), (24, 24, 24))
    for i, q in enumerate((A, B)): s.paste(q.resize((551, 980), 1), (10+561*i, 10)); s.paste(q.resize((169, 300), 1), (1140, 10+320*i))
    s.paste(Image.open('VEIL-cover-broken-chain.jpg').resize((169, 300), 1), (1330, 10)); s.save('work3/bold.png')
