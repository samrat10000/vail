"""Labelled option sheet. python sheet.py OUT.jpg IMG..."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
F = sys.argv[2:]; w, h = 480, 720; n = 4; r = -(-len(F)//n); S = Image.new('RGB', (n*w+(n+1)*12, r*(h+58)+12), (14, 14, 16)); d = ImageDraw.Draw(S); f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 30)
for i, p in enumerate(F):
    x, y = 12+(i % n)*(w+12), 12+(i//n)*(h+58); S.paste(Image.open(p).convert('RGB').resize((w, h), Image.LANCZOS), (x, y)); d.text((x+6, y+h+8), f'{i+1}. '+Path(p).stem[3:].replace('-', ' ').upper(), font=f, fill=(240, 240, 240))
S.save(sys.argv[1], quality=90)
