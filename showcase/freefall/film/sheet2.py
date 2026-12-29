"""sheet2.py TAG OUT : all fifteen new shots, five a row"""
import sys, os; from PIL import Image, ImageDraw, ImageFont
T, o_ = '../work/shots/'+sys.argv[1], sys.argv[2]; f = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 34); w, h = 380, 676; o = Image.new('RGB', (w*5, h*3)); d = ImageDraw.Draw(o)
for n in range(1, 16):
    p = f'{T}/{n}.png'; x, y = (n-1) % 5*w, (n-1)//5*h
    if os.path.exists(p): o.paste(Image.open(p).convert('RGB').resize((w-4, h-4), 3), (x, y))
    d.text((x+10, y+6), str(n), font=f, fill='white', stroke_width=3, stroke_fill='black')
o.save(o_, quality=90)
