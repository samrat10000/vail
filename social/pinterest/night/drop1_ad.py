"""drop1_ad.py IN.png OUT.png : ad type and product call-outs. Positions are fractions of the picture (made for VIEW=full)"""
import sys; from PIL import Image, ImageDraw, ImageFont
im = Image.open(sys.argv[1]).convert('RGB'); w, h = im.size; k = 3; o = Image.new('RGBA', (w*k, h*k)); d = ImageDraw.Draw(o); W, H = o.size; F = lambda n, s: ImageFont.truetype('C:/Windows/Fonts/'+n, int(s*W)); wt = (250, 248, 244, 255)
def call(px, py, tx, ty, a, b, al):
    d.line([(px*W, py*H), (tx*W, py*H if abs(ty-py) < .004 else ty*H)], fill=wt, width=int(.0022*W)); r = .0062*W; d.ellipse([px*W-r, py*H-r, px*W+r, py*H+r], fill=wt)
    x = tx*W+(.012*W if al == 'l' else -.012*W); an = 'l' if al == 'l' else 'r'; d.text((x, ty*H-.001*H), a, font=F('impact.ttf', .029), fill=wt, anchor=an+'b'); d.text((x, ty*H+.004*H), b, font=F('arialbd.ttf', .0145), fill=wt, anchor=an+'t')
call(.350, .240, .245, .262, 'STORM HOOD', 'deep cut, raw seam', 'r'); call(.665, .553, .770, .588, 'RAW PINK', 'big raw hoodie', 'l'); call(.345, .600, .240, .600, 'HIP CHAIN', 'double link', 'r'); call(.635, .640, .770, .675, 'BLACKWASH', 'wide leg pants', 'l'); call(.280, .818, .205, .818, 'CRATER 01', 'moon rock sole', 'r')
d.text((.06*W, .925*H), 'SOLES CUT FROM THE MOON.', font=F('impact.ttf', .062), fill=wt, anchor='lm'); d.text((.062*W, .957*H), 'VEIL  /  DROP 01', font=F('arialbd.ttf', .020), fill=wt, anchor='lm'); d.text((.94*W, .957*H), 'THENIXSAM STUDIO', font=F('arialbd.ttf', .020), fill=wt, anchor='rm')
im.paste(o.resize((w, h), Image.LANCZOS), (0, 0), o.resize((w, h), Image.LANCZOS)); im.save(sys.argv[2])
