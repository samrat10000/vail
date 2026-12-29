"""tojpg.py IN.png OUT.jpg : best quality JPG under 3.3 MB (the browser upload drops bigger files)"""
import sys, io
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB')
for q in range(96, 70, -1):
    b = io.BytesIO(); im.save(b, 'JPEG', quality=q, subsampling=0, optimize=True)
    if b.tell() < 3.3e6: break
open(sys.argv[2], 'wb').write(b.getvalue()); print(q, b.tell(), im.size)
