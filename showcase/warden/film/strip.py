import subprocess, sys, shots, os; from PIL import Image, ImageDraw; from concurrent.futures import ThreadPoolExecutor
C, O, ids = sys.argv[1], sys.argv[2], sys.argv[3:]; D = {q['id']: q['d'] for q in shots.SH}; w, h = 256, 144; n = 4
def g(a):
    i, k = a; t = D[i]*(.06+.88*k/(n-1)); r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', '%.2f' % t, '-i', '%s/%s.mp4' % (C, i), '-frames:v', '1', '-vf', 'scale=%d:%d' % (w, h), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return i, k, t, Image.frombytes('RGB', (w, h), r) if len(r) == w*h*3 else Image.new('RGB', (w, h), (90, 0, 0))
S = Image.new('RGB', (w*n*2, h*((len(ids)+1)//2)))
with ThreadPoolExecutor(6) as p:
    for i, k, t, m in p.map(g, [(i, k) for i in ids for k in range(n)]): ImageDraw.Draw(m).text((4, 2), '%s %.1f' % (i, t), fill=(255, 230, 0)); j = ids.index(i); S.paste(m, (w*(n*(j % 2)+k), h*(j//2)))
S.save(O, quality=88)
