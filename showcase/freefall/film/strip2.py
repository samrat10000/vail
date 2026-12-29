"""strip2.py TAG OUT FPS N... : pictures of each shot in rows of twelve"""
import sys, glob, os; from PIL import Image, ImageDraw
T, o_, F = '../work/move/'+sys.argv[1], sys.argv[2], int(sys.argv[3]); TT = [2.2, 2., 1.8, 3., 3.4, 3., 3.2, 2., 3.6, 5., 2.2, 3., 2., 3.2, 4.4]; C = 12; w, h = 158, 281; I = []
for n in map(int, sys.argv[4:]):
    a = int(round(sum(TT[:n-1])*F)); L = [(n, (i-a)/F, f'{T}/p/{i:04d}.png') for i in range(a, a+int(round(TT[n-1]*F))) if os.path.exists(f'{T}/p/{i:04d}.png')]; st = int(os.environ.get('STEP', 1)); L = L[::st]; I += L+[None]*(-len(L) % C)
im = Image.new('RGB', (w*C, h*(len(I)//C)))
for k, x in enumerate(I):
    if x: p = Image.open(x[2]).convert('RGB').resize((w-2, h-2), 3); ImageDraw.Draw(p).text((4, 4), '%d  %.2f' % x[:2], fill='white'); im.paste(p, (k % C*w, k//C*h))
im.save(o_, quality=88)
