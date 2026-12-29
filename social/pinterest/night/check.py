"""python night/check.py NAME...: whole view and four 100% crops into work/view"""
import sys
from PIL import Image
for n in sys.argv[1:]:
    im = Image.open(f'work/night/{n}/fin/out.png').convert('RGB'); w, h = im.size; im.resize((900, 1350), 3).save(f'work/view/{n}.png'); s = Image.new('RGB', (1800, 1800))
    for i, (x, y) in enumerate(((.30, .12), (.30, .40), (.05, .62), (.55, .62))): s.paste(im.crop((int(x*w), int(y*h), int(x*w)+900, int(y*h)+900)), ((i % 2)*900, (i//2)*900))
    s.save(f'work/view/{n}_c.png'); print(n, w, h)
