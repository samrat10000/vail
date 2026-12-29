from PIL import Image, ImageDraw, ImageFont
D_ = '../work/foes2/'; F = lambda s: ImageFont.truetype('C:/Windows/Fonts/impact.ttf', s)
for f, n in zip('AB', ('THE ECLIPSE', 'THE SERAPH')):
    a = Image.open(D_+f+'-full.png').convert('RGB').resize((1080, 1620), Image.LANCZOS); b = Image.open(D_+f+'-face.png').convert('RGB'); b = b.resize((1080, 1620), Image.LANCZOS).crop((0, 330, 1080, 1230)); o = Image.new('RGB', (1080, 2520)); o.paste(a, (0, 0)); o.paste(b, (0, 1620)); d = ImageDraw.Draw(o); d.text((48, 36), f, font=F(120), fill='white', stroke_width=4, stroke_fill='black'); d.text((150, 74), n, font=F(64), fill='white', stroke_width=3, stroke_fill='black'); o.save(D_+'OPTION-'+f+'.jpg', quality=93)
