"""strip.py TAG OUT N... : one row per shot"""
import sys, glob, os; from PIL import Image, ImageDraw
T, o_ = '../work/move/'+sys.argv[1], sys.argv[2]; TT = [2, 3, 4, 3, 3, 3, 3, 5, 3, 3, 2, 3, 4, 3]; F = int(os.environ.get('FPS', 12)); R = []
for n in map(int, sys.argv[3:]): a = sum(TT[:n-1])*F; R.append((n, [f for f in sorted(glob.glob(T+'/p/*.png')) if a <= int(os.path.basename(f)[:4]) < a+TT[n-1]*F]))
m = max(len(r) for _, r in R); w, h = (150, 267) if m > 9 else (200, 356); m = min(m, 15); im = Image.new('RGB', (w*m, h*len(R)))
for y, (n, r) in enumerate(R):
    for x, f in enumerate(r[:m]): p = Image.open(f).convert('RGB').resize((w-2, h-2), 3); ImageDraw.Draw(p).text((4, 4), '%d  %.2f' % (n, int(os.path.basename(f)[:4])/F-sum(TT[:n-1])), fill='white'); im.paste(p, (x*w, y*h))
im.save(o_, quality=90)
