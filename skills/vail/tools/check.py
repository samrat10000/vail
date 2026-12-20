"""Machine checks before anyone watches.
check.py frames DIR SHOT...      motion per frame: finds frozen frames, jumps, missing and broken files, and the seams between shots (give shots in cut order)
check.py film FILE FRAMES        finished film: size, frame count, silent, every frame decodes
"""
import sys, glob, subprocess, json
import numpy as np
from PIL import Image
k, *a = sys.argv[1:]; bad = 0
if k == 'frames':
    last = first = None
    for n in a[1:]:
        L = sorted(glob.glob(f'{a[0]}/{int(n):02}_*.png')); ids = [int(p[-7:-4]) for p in L]
        if not L: print(f'shot {n}: no frames'); bad += 1; continue
        st = ids[1]-ids[0] if len(ids) > 1 else 1; gone = sorted(set(range(0, ids[-1]+1, st))-set(ids)); I = [np.asarray(Image.open(p).convert('RGB').resize((108, 192), Image.BOX), 'f4') for p in L]; d = np.array([abs(x-y).mean() for x, y in zip(I, I[1:])]+[0])[:-1]
        # frozen means four near-identical frames in a row. White-outs and slow drifts are fine
        md = np.array([np.median(d[max(0, i-4):i+5]) for i in range(len(d))]); still = [ids[i+1] for i in range(len(d)) if d[i] < 1.0 and I[i+1].mean() < 235]; jump = [ids[i+1] for i in range(len(d)) if d[i] > 4*md[i]+12]; runs = any(all(x+j*st in still for j in range(4)) for x in still)
        print(f'shot {n}: {len(L)} frames, motion min {d.min():.1f} median {np.median(d):.1f} max {d.max():.1f}'+((', FROZEN at ' if runs else ', quiet at ')+str(still[:12]) if still else '')+(f', JUMP at {jump} (fine if it is a planned flash)' if jump else '')+(f', MISSING {gone[:12]}' if gone else '')); bad += bool(gone)+runs
        if last is not None: print(f'   seam into {n}: {abs(last-I[0]).mean():.1f}  (under 10 reads as one move, above 25 is a hard cut)')
        last = I[-1]; first = I[0] if first is None else first
    if last is not None and first is not None: print(f'   loop seam: {abs(last-first).mean():.1f}')
else:
    j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-show_entries', 'stream=codec_type,nb_read_frames,width,height,r_frame_rate', '-of', 'json', a[0]], capture_output=True, text=True).stdout)['streams']; e = subprocess.run(['ffmpeg', '-v', 'error', '-i', a[0], '-f', 'null', '-'], capture_output=True, text=True).stderr
    v = j[0]; print(j); ok = len(j) == 1 and v['codec_type'] == 'video' and int(v['nb_read_frames']) == int(a[1]) and (v['width'], v['height']) == (1080, 1920) and not e.strip(); print('decode:', e.strip() or 'clean'); bad = not ok
print('CHECK', 'FAILED' if bad else 'passed'); sys.exit(bool(bad))
