"""sheet.py TAG OUT.png [columns]  every finished frame of work/TAG/R on one sheet"""
import glob, sys; from PIL import Image, ImageDraw
F = sorted(glob.glob(f'../work/{sys.argv[1]}/R/*.png')); n = int(sys.argv[3]) if len(sys.argv) > 3 else 8; W = Image.new('RGB', (243*n, 432*-(-len(F)//n))); print(len(F))
for k, f in enumerate(F): im = Image.open(f).resize((243, 432)); ImageDraw.Draw(im).text((4, 4), f[-7:-4], fill=(255, 255, 0)); W.paste(im, (243*(k % n), 432*(k//n)))
W.save(sys.argv[2])
