"""cuts.py TAG OUT FPS : five pictures before and five after every cut"""
import sys, os; from PIL import Image, ImageDraw
T, o_, F = '../work/move/'+sys.argv[1]+'/p', sys.argv[2], int(sys.argv[3]); TT = [2.2, 2., 1.8, 3., 3.4, 3., 3.2, 2., 3.6, 5., 2.2, 3., 2., 3.2, 4.4]; w, h = 116, 206; W = w*8+16; im = Image.new('RGB', (W*2, (h+14)*7)); d = ImageDraw.Draw(im); s = max(1, F//12)
for n in range(1, 15):
    b = int(round(sum(TT[:n])*F)); c, r = (n-1) % 2, (n-1)//2; d.text((c*W+4, r*(h+14)+1), f'CUT {n} -> {n+1}', fill='yellow')
    for k, o in enumerate((-4*s, -3*s, -2*s, -1, 0, s, 2*s, 4*s)):
        f = next((g for g in (f'{T}/{b+o+q:04d}.png' for q in (0, 1, -1)) if os.path.exists(g)), None)
        if f: im.paste(Image.open(f).convert('RGB').resize((w-2, h-2), 3), (c*W+k*w+(6 if k > 3 else 0), r*(h+14)+14))
im.save(o_, quality=92)
