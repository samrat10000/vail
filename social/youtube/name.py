"""Puts the block-letter name on the profile picture.  python name.py IN.png OUT.png"""
import sys, numpy as np, wall
from PIL import Image
x = np.asarray(Image.open(sys.argv[1]).convert('RGB').resize((1440, 1440), Image.LANCZOS)).astype('f4')/255; wall.W = wall.H = 1440
x = wall.letters(x, wall.word('THENIXSAM', 720, 1106, 940, 158, .135, 2.6, 3), 11, 14, 5); x = wall.letters(x, wall.word('STUDIO', 720, 1243, 330, 54, .18, 1.6, 8), 6, 7, 3)
Image.fromarray((np.clip(x, 0, 1)*255+.5).astype('u1')).resize((1080, 1080), Image.LANCZOS).save(sys.argv[2])
