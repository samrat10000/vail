import os; from PIL import Image, ImageDraw, ImageFont
N = ['Arms swept back', 'Arms wide open', 'Both arms ahead', 'One arm ahead (Superman)', 'Calm float', 'Looks back', 'Backwards, guard up', 'Leans into a turn', 'Knee up, fists low', 'Arms open, behind']
f, g = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 84), ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 34); w, h = 540, 660; o = Image.new('RGB', (w*2, (h+64)*5), (22, 26, 36)); d = ImageDraw.Draw(o)
for i, n in enumerate(N):
    x, y = i % 2*w, i//2*(h+64); p = '../work/poses/%02d.png' % (i+1); im = Image.open(p).convert('RGBA').resize((w, h), 3); bg = Image.new('RGBA', (w-6, h), (44, 62, 98, 255)); bg.alpha_composite(im.crop((3, 0, w-3, h))); o.paste(bg.convert('RGB'), (x+3, y)); d.text((x+22, y+10), str(i+1), font=f, fill='white', stroke_width=4, stroke_fill='black'); d.text((x+18, y+h+10), n, font=g, fill='white')
o.save('../work/poses/FLYING-POSES.jpg', quality=92)
