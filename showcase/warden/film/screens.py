"""makes the pictures for the live screens of POWER NIGHT from the face previews (work/f5)"""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np
W,H=1024,576
F=lambda s:ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf',s); F2=lambda s:ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',s)
def bg(c):
    y,x=np.mgrid[0:H,0:W]; d=np.hypot((x-700)/W,(y-250)/H); k=np.clip(1-d*1.05,.06,1)**1.5; a=np.array(c)[None,None]*k[...,None]
    ang=np.arctan2(y-250,x-700); a=a*(1+.28*(np.sin(ang*18)>0))[...,None]; return Image.fromarray(np.clip(a,0,255).astype('u1'))
def fin(im,n):
    a=np.asarray(im).astype(float).copy(); a[::4]*=.55; a[:,::4]*=.8; Image.fromarray(a.astype('u1')).save('screens/%s.png'%n)
def person(n,c,power):
    src=Image.open('../work/f5/%s/face.png'%n.lower()).convert('RGB'); w,h=src.size; t=src.copy(); K=(255,0,255)
    for p in [(2,2),(w-3,2),(2,h//3),(w-3,h//3),(w//2,4),(2,int(h*.48)),(w-3,int(h*.46)),(2,int(h*.55)),(w-3,int(h*.55))]: ImageDraw.floodfill(t,p,K,thresh=26)
    m=Image.fromarray(np.where((np.asarray(t)==np.array(K)).all(-1),0,255).astype('u1')).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); s=1.36*H/h; sz=(int(w*s),int(h*s)); im=bg(c); im.paste(src.resize(sz).point(lambda v:min(255,int(v*1.35))),(W-int(sz[0]*.88),-int(H*.10)),m.resize(sz))
    d=ImageDraw.Draw(im); d.text((44,250),n.upper(),font=F(116),fill=(255,250,240)); d.rectangle((48,392,400,400),fill=tuple(c)); d.text((48,416),power,font=F2(44),fill=(255,250,240)); d.text((48,44),'POWER NIGHT 2030',font=F2(32),fill=(255,250,240)); d.ellipse((48,206,70,228),fill=(255,40,30)); d.text((82,198),'LIVE',font=F2(32),fill=(255,250,240)); fin(im,n)
person('Rosa',(255,120,20),'STRENGTH'); person('Soren',(30,165,255),'STOPS RAIN'); person('Dash',(150,50,255),'SPEED')
for n,c,l1,l2 in (('one',(255,215,140),'VEIL','POWER: ?'),('Veil',(255,170,60),'VEIL','ONE LAST NAME')):
    im=bg([v*.45 for v in c]); d=ImageDraw.Draw(im); d.text((W/2,235),l1,font=F(230),fill=(255,248,230),anchor='mm'); d.text((W/2,420),l2,font=F2(66),fill=tuple(c),anchor='mm'); fin(im,n)
im=Image.new('RGB',(W,H),(3,4,8)); d=ImageDraw.Draw(im); d.text((W/2,H/2),'GOOD NIGHT',font=F2(60),fill=(70,60,50),anchor='mm'); fin(im,'off')
s=Image.new('RGB',(W*3//2,H)); [s.paste(Image.open('screens/%s.png'%n).resize((W//2,H//2)),(i%3*W//2,i//3*H//2)) for i,n in enumerate(['Rosa','Soren','Dash','one','Veil','off'])]; s.save('../work/screens.jpg')
