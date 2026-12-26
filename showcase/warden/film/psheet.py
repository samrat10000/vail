# portrait contact sheet, no stretching: psheet.py OUT.jpg HEIGHT files...
import sys
from PIL import Image
I = [Image.open(f).convert('RGB') for f in sys.argv[3:]]; h = int(sys.argv[2]); I = [i.resize((round(i.width*h/i.height), h)) for i in I]
o = Image.new('RGB', (sum(i.width for i in I), h)); x = 0
for i in I: o.paste(i, (x, 0)); x += i.width
o.save(sys.argv[1], quality=92)
