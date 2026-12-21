"""Trace the ROCKSTAR print of photo 08 into a clean texture for the jacket front (sleeve, chest, sleeve).
The photo is straightened by its four jacket corners, then white print, black text and plain jacket are split by tone,
upscaled and smoothed, so edges are sharp at film size. Writes tex/print.png: RGB print colour, alpha where printed."""
import sys, numpy as np
from PIL import Image, ImageFilter
SRC, OUT = sys.argv[1], sys.argv[2]
W, H = 2048, 888                                             # model front: x -2.025..2.025, z 2.22..3.975
quad = (65, 515, 60, 1080, 665, 1072, 665, 467)            # photo corners (TL, BL, BR, TR), centred on the V: the photo is turned a little, the print is symmetric about the zip
im = Image.open(SRC).convert('RGB').transform((W, H), Image.QUAD, quad, Image.BICUBIC)
a = np.asarray(im).astype(float)/255; mx, mn = a.max(2), a.min(2); L = .3*a[..., 0]+.59*a[..., 1]+.11*a[..., 2]; sat = (mx-mn)/np.maximum(mx, 1e-3)
white = ((L > .42) & (sat < .42)).astype(np.uint8)*255
m = Image.fromarray(white).filter(ImageFilter.GaussianBlur(3))
m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(9))       # close the thin dark lines the necklace chains draw across the print
m = m.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.MaxFilter(5))       # drop specks
m = np.asarray(m.filter(ImageFilter.GaussianBlur(2.5))) > 128; m[:40] = False; m[790:] = False      # sky above the shoulders, shirt hem below the jacket
txt = Image.fromarray(((L < .30) & m).astype(np.uint8)*255).filter(ImageFilter.GaussianBlur(1.5)); txt = np.asarray(txt) > 110
out = np.zeros((H, W, 4), np.uint8); out[m] = (236, 233, 226, 255); out[m & txt] = (12, 12, 12, 255)
Image.fromarray(out).save(OUT); print('print', m.mean().round(3), 'text', (m & txt).mean().round(4))
