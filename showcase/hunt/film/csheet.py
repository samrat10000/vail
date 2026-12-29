"""csheet.py DIR OUT.png [step] : numbered contact sheet"""
import sys, glob, os; from PIL import Image, ImageDraw
f = sorted(glob.glob(sys.argv[1]+'/[0-9][0-9][0-9].png'))[::int(sys.argv[3]) if len(sys.argv) > 3 else 1]; w, h, n = 170, 302, 9; s = Image.new('RGB', (w*n, h*-(-len(f)//n)))
for i, x in enumerate(f): m = Image.open(x).convert('RGB').resize((w, h)); ImageDraw.Draw(m).text((4, 4), os.path.basename(x)[:3], fill='yellow'); s.paste(m, (w*(i % n), h*(i//n)))
s.save(sys.argv[2])
