import sys, glob, os; from PIL import Image, ImageDraw
o, w, c = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); F = sys.argv[4:]; h = w*9//16; S = Image.new('RGB', (w*c, h*((len(F)+c-1)//c)))
for i, f in enumerate(F): m = Image.open(f).convert('RGB').resize((w, h)); ImageDraw.Draw(m).text((5, 3), os.path.basename(f)[:-4], fill=(255, 230, 0)); S.paste(m, (i % c*w, i//c*h))
S.save(o, quality=88)
