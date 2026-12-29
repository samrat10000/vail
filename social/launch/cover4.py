"""Loud cover: a real film frame, tilted and close, with a giant flat title standing behind Veil. Output 1080x1920."""
import numpy as np, math
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as nd
W, H = 1080, 1920; BONE = np.array([246, 240, 226], 'f4')/255
blur = lambda a, s: nd.gaussian_filter(a, (s, s)+(0,)*(a.ndim-2)); st = lambda x, a, b: (lambda t: t*t*(3-2*t))(np.clip((x-a)/(b-a), 0, 1)); yy, xx = np.mgrid[0:H, 0:W].astype('f4')
def font(px, style): f = ImageFont.truetype('C:/Windows/Fonts/bahnschrift.ttf', px); f.set_variation_by_name(style); return f
def word(t, w, h, cx, cy, ang, style='Bold Condensed'):
    f = font(700, style); g = Image.new('L', (9000, 1200)); ImageDraw.Draw(g).text((60, 60), t, font=f, fill=255); g = g.crop(g.getbbox()).resize((w, h), 1); c = Image.new('L', (W, H)); c.paste(g, (int(cx-w/2), int(cy-h/2))); return np.asarray(c.rotate(ang, 3, center=(cx, cy))).astype('f4')/255
def view(im, z, c, to, ang):
    a = math.radians(ang); co, s = math.cos(a)/z, math.sin(a)/z                 # output pixel -> source pixel
    return im.transform((W, H), Image.AFFINE, (co, -s, c[0]-co*to[0]+s*to[1], s, co, c[1]-s*to[0]-co*to[1]), 3)
P20 = [(515,50),(560,58),(615,68),(650,100),(680,150),(705,195),(720,235),(760,228),(820,225),(845,250),(880,285),(915,305),(945,340),(985,375),(990,430),(990,490),(975,530),(830,580),(800,540),(755,480),(745,440),(725,438),(720,475),(690,540),(660,590),(600,640),(575,670),(575,740),(500,835),(410,875),(335,800),(310,770),(350,700),(335,600),(355,590),(340,540),(345,470),(280,480),(220,570),(180,593),(110,565),(55,540),(20,465),(45,405),(80,345),(125,290),(160,258),(270,247),(310,265),(360,305),(385,250),(420,190),(430,140),(455,95),(480,65)]
def make(n, poly, z, c, to, ang, tilt, ty, th, sub_y):
    im = Image.open(f'work3/n/{n}.png').convert('RGB'); m = Image.new('L', (W*2, H*2)); ImageDraw.Draw(m).polygon([((x*.72+130)*2, (y*.72+760)*2) for x, y in poly], fill=255); m = m.resize((W, H), 1)
    a = np.asarray(view(im, z, c, to, ang)).astype('f4')/255; m = np.asarray(view(m, z, c, to, ang)).astype('f4')/255; m = np.clip((blur(m, 2.0)-.45)/.4, 0, 1)
    L = (a@np.array([.3, .59, .11], 'f4'))[..., None]; a = np.clip(L+(a-L)*1.18, 0, 1); a = np.clip((a-.05)*1.10, 0, 1); a = np.clip(a+(a-blur(a, 2.5))*.5, 0, 1); f = np.clip(a*1.22+(a-blur(a, 12))*.35, 0, 1); a = a*(1-m[..., None])+f*m[..., None]
    base = a.copy(); T = word('DEAD', 1010, th, W/2, ty, tilt); line = np.clip((L[..., 0]-blur(L[..., 0], 14))*4-.35, 0, 1)*(1-m)                # streaks fly in front of the letters
    t = (T*(1-m)*(1-line*.9))[..., None]; shade = blur(m, 22)[..., None]*.30; a = a*(1-t)+BONE*(1-shade)*t
    a *= (1-.80*st(yy, 1330, 1720))[..., None]; S = word('FOR 4 MINUTES', 860, 118, W/2, sub_y, tilt, 'Bold Condensed')[..., None]; a = a*(1-S)+BONE*S
    a += np.random.default_rng(3).normal(size=(H, W, 1))*.012; return Image.fromarray((np.clip(a, 0, 1)*255).astype('u1'))
if __name__ == '__main__':
    A = make(20, P20, 1.42, (500, 1000), (552, 960), -4, 5, 500, 640, 1590); B = make(20, P20, 1.42, (500, 1000), (552, 960), 8, 0, 480, 640, 1600)
    A.save('work3/loudA.png'); B.save('work3/loudB.png'); s = Image.new('RGB', (1760, 1000), (24, 24, 24))
    for i, q in enumerate((A, B)): s.paste(q.resize((551, 980), 1), (10+561*i, 10)); s.paste(q.resize((169, 300), 1), (1140, 10+320*i))
    s.paste(Image.open('VEIL-cover-broken-chain.jpg').resize((169, 300), 1), (1330, 10)); s.save('work3/loud.png')
