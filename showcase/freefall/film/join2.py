"""join2.py TAG OUT.mp4 [WIDTH] : joins every shot that is completely rendered, in order, at 24 fps"""
import sys, os, subprocess, tempfile
T = os.path.abspath('../work/move/'+sys.argv[1]+'/p').replace('\\', '/'); TT = [2.2, 2., 1.8, 3., 3.4, 3., 3.2, 2., 3.6, 5., 2.2, 3., 2., 3.2, 4.4]; F = 24; L = []; done = []
for n, t in enumerate(TT, 1):
    a = int(round(sum(TT[:n-1])*F)); fs = [f'{T}/{i:04d}.png' for i in range(a, a+int(round(t*F)))]; miss = [f for f in fs if not os.path.exists(f)]
    if len(miss) <= 1: L += [f for f in fs if f not in miss]; done.append(n)
f = tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False); f.write(''.join(f"file '{p}'\nduration {1/F:.6f}\n" for p in L)); f.close(); w = sys.argv[3] if len(sys.argv) > 3 else '720'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f.name, '-vf', f'scale={w}:-2:flags=lanczos', '-r', str(F), '-c:v', 'libx264', '-crf', '23', '-maxrate', '5M', '-bufsize', '5M', '-preset', 'medium', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', sys.argv[2]], check=True); print('shots', done, 'frames', len(L), '%.1f s' % (len(L)/F))
