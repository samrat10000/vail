"""Paints the hunter's face from the vampire's: warmer skin, amber eyes, a scar, stubble.  python hunter_paint.py VAMPIRE_TEX OUTDIR"""
import sys
import numpy as np
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
A, O = map(Path, sys.argv[1:3]); O.mkdir(parents=True, exist_ok=True); f = np.asarray(Image.open(A/'face.png').convert('RGB'), 'f4')/255; g = np.asarray(Image.open(A/'face_glow.png').convert('RGB'), 'f4')/255; Z = f.shape[0]
red = np.clip((f[..., 0]-f[..., 1:].max(-1)-.22)/.2, 0, 1); yy, xx = np.mgrid[0:Z, 0:Z]/Z; V = 1-yy; red = red*((V > .40) & (V < .62)); amber = np.stack([f[..., 0], f[..., 0]*.58+.02, f[..., 0]*.13], -1)
skin = f*np.array([.90, .74, .62], 'f4'); skin = skin*(1-(red)[..., None])+amber*red[..., None]
white = np.clip((f.min(-1)-.74)/.1, 0, 1)*((V > .42) & (V < .60)); skin = skin*(1-white[..., None])+f*white[..., None]
m = Image.new('L', (Z, Z)); d = ImageDraw.Draw(m); P = [(.300, .70), (.288, .60), (.302, .44), (.292, .36)]; d.line([(x*Z, (1-y)*Z) for x, y in P], fill=255, width=int(.007*Z), joint='curve'); m = np.asarray(m.filter(ImageFilter.GaussianBlur(Z*.0012)), 'f4')[..., None]/255; eye = ((V > .455) & (V < .555))[..., None]; skin = skin*(1-m*.8*~eye)+np.array([.66, .40, .34])*m*.8*~eye
Image.fromarray((np.clip(skin, 0, 1)*255).astype('u1')).save(O/'hunter_face.png'); k = g.max(-1); Image.fromarray((np.stack([k, k*.55, k*.10], -1).clip(0, 1)*255).astype('u1')).save(O/'hunter_glow.png'); print('painted hunter')
