# grid.py OUT.jpg COLS WIDTH files...   16:9 grid at real pixel size
import sys; from PIL import Image
c, w = int(sys.argv[2]), int(sys.argv[3]); F = sys.argv[4:]; h = w*9//16; o = Image.new('RGB', (c*w, h*((len(F)+c-1)//c)))
for i, f in enumerate(F): o.paste(Image.open(f).convert('RGB').resize((w, h)), ((i % c)*w, (i//c)*h))
o.save(sys.argv[1], quality=92)
