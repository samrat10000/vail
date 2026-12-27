"""join5.py teaser|change OUT.mp4 CLIPS   cuts the reel from its rendered shots, builds the real-sound mix with the voices (no music), word captions and the title card.
CLIPS/segs.json holds the seconds that were rendered for each shot. W=1080 for the final size."""
import os, sys, json, wave, subprocess, numpy as np
os.environ.update(OPEN='1', RB='1'); name, out, src = sys.argv[1:4]; sys.argv = sys.argv[:1]
import shots, reels5, sfx5
from scipy.signal import fftconvolve
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SR = 44100; HERE = os.path.dirname(os.path.abspath(__file__)); V_ = HERE+'/../work/voice/'; SH = {q['id']: q for q in shots.SH}; WW = int(os.environ.get('W', 540)); HH = WW*16//9
P = []; o = 0.
for i, a, b in reels5.REELS[name]: P.append((round(o, 3), i, a, b)); o += b-a
END = o
# what is said: (second in the reel, file or part of the new take, words, longest pause kept, loudness, narrator?)
T = 'reels/take1'
SAY = {'teaser': [(.05, (T, 0, 3.3), 'In this city, everyone is born with a power.', .08, 1, 1), (2.88, (T, 3.45, 5.0), 'She throws trucks.', .2, 1, 1), (4.25, (T, 5.05, 7.0), 'He stops the rain.', .2, 1, 1), (7.1, (T, 7.05, 9.5), 'Mine... is a broken chain.', .5, 1, 1),
  (10.95, (T, 9.6, 12.4), 'So they sent me to the bottom of the world.', .2, 1, 1), (13.6, 'emo/7B_1', "They're chained up.", .3, .95, 0), (14.85, (T, 12.45, 16), 'And something down there... bowed to me.', .4, 1, 1), (21.6, 'emo/11L_0', 'Still here.', .4, 1.1, 0)],
 'change': [(.1, 'emo/9D_0', 'I was dead for four minutes.', .3, 1, 1), (2.1, 'emo/9C_0', 'Two taps. Are you there?', .3, 1, 0), (4.5, 'emo/9D_1', 'Then something remembered my name.', .3, 1, 1), (6.45, 'emo/9I_0', 'Down! Get down!', .15, 1.32, 0), (9.35, 'emo/9K_0', 'Remember me.', .3, 1.1, 1), (12.3, 'emo/9L_0', 'That is not a carrier.', .3, .9, 0),
  (14.35, 'emo/11E_0', "We're falling!", .3, 1.32, 0), (16.2, 'emo/11E_1', "I've got you.", .3, 1.1, 0), (17.8, 'emo/11G_0', 'Mountains came at me.', .3, 1, 1), (19.5, 'emo/11G_1', 'I stopped going around them.', .3, 1, 1), (22.85, 'emo/11K_0', 'It hit back.', .3, 1, 1), (24.05, 'emo/11T_0', 'Still there?', .3, .9, 0), (25., 'emo/11L_0', 'Still here.', .4, 1.15, 0)]}[name]
# extra hits that belong to the reel's own cutting: (second, cue)
B = [p[0] for p in P if p[1] is None]; pics = [p[0] for p in P if p[0] >= 17 and p[0] < B[0]] if name == 'teaser' else []
ADD = [(t, 'cuthit') for t in pics]+([(8.15, 'clink2'), (B[0]+.3, 'taps'), (B[-1], 'title')] if name == 'teaser' else [(23.55, 'taplow'), (23.9, 'taplow'), (B[-1], 'title')])
N = int(END*SR); sfx5.N = N; sfx5.T0 = 0.; sfx5.HOLD.clear()
def place(i): s = SH[i]['sets']; return 'prison' if 'prison' in s else s[-1]
def extra(t, n):
    l = sfx5.lay
    if n == 'cuthit': l(t, 'thud:2', -5, 0, .6, 1, 30, 900, 0, .2); l(t, 'boom:2', -9, 0, .9, 1.2, 28, 900, 0, .3); l(t, 'whoosh2', -13, -.1, 1.3, .8, 90, 0, .4*(-1)**pics.index(t), .2)
    elif n == 'taps': [l(t+k*.45, 'knock:1', -8, 0, .7, .4, 60, 0, 0, .8) for k in (0, 1)]
    elif n == 'title': l(t, 'boom:2', -5, .12, .6, 5, 26, 700, 0, .6); l(t, 'chaindrop:2', -11, .12, .5, 3, 60, 0, .1, .6)
    else: sfx5.cue(dict(id='x', t0=t, d=1.), t, n)
def effects(t0, t1):
    """one bus for the part of the reel between two blacks; it stops dead at its end"""
    sfx5.F = np.zeros((N, 2), 'f4'); sfx5.E = np.zeros((N, 2), 'f4'); qs = [p for p in P if t0 <= p[0] < t1-1e-6]; j = 0
    while j < len(qs):
        k = j
        if qs[j][1] is None: j += 1; continue
        while k+1 < len(qs) and qs[k+1][1] and place(qs[k+1][1]) == place(qs[j][1]): k += 1
        e = qs[k][0]+qs[k][3]-qs[k][2]; sfx5.ROOM[0] = sfx5.ECHO[place(qs[j][1])]; [sfx5.bed(qs[j][0], e+.2, n, db, p_, lo, hi, 0, 0, .08, .25) for n, db, p_, lo, hi in sfx5.PLACE[place(qs[j][1])]]; j = k+1
    for off, i, a, b in qs:
        if i is None: continue
        sfx5.ROOM[0] = sfx5.ECHO[place(i)]; q = dict(SH[i]); s = off-a; q['t0'], q['d'] = s, b+.15
        for n, db, k, lo, hi, p in sfx5.BEDS.get(i, []): z = n == 'zapbed'; sfx5.bed(off-.03, off+b-a+.12, 'rumble:3' if z else n, db, k, 28 if z else lo, 260 if z else hi, p, .15, .06, .12); [sfx5.zap(off+x, (-.7, .7, .2)[int(x) % 3], -17) for x in np.arange(.3, b-a, 1.15)] if z else 0
        done = set()
        for t, n in q['fx']:
            if n in ('prison', 'rainroom', 'shaftroom'): continue
            if a-.12 <= t < b: sfx5.cue(q, s+t, n)
            elif t < a and n in sfx5.LONG and t+sfx5.LONG[n][0] > a and n not in done: done.add(n); sfx5.cue(q, off, n)
    for t, n in ADD:
        if t0 <= t < t1-1e-6: sfx5.ROOM[0] = .8; extra(t, n)
    r = np.random.default_rng(5); t = np.arange(int(2.6*SR))/SR; ir = np.stack([r.standard_normal(len(t)) for _ in (0, 1)], 1)*(np.exp(-t/.62)*np.minimum(1, t/.02))[:, None]; ir[:int(.03*SR)] = 0; ir = sfx5.cut(ir, 120, 3800); ir /= np.sqrt((ir**2).sum(0))
    X = sfx5.F+np.stack([fftconvolve(sfx5.E[:, c], ir[:, c])[:N] for c in (0, 1)], 1)*.55; k = int(.05*SR); e = min(N, int(t1*SR)); X[max(0, e-k):e] *= np.linspace(1, 0, k)[-(e-max(0, e-k)):, None]; X[e:] = 0; return X
cutsat = [0.]+B+([] if name == 'change' else [])+[END]; cutsat = sorted(set(cutsat)); X = sum(effects(a, b) for a, b in zip(cutsat, cutsat[1:]))
for th, w in sfx5.HOLD:   # the world stops just before the hits that matter
    b = int(th*SR); a = max(0, b-int((w+.12)*SR)); m = np.full(b-a, .05); k = min(len(m), int(.12*SR)); m[:k] = np.linspace(1, .05, k); X[a:b] *= m[:, None]
W_ = json.load(open(V_+'reels/words.json')); V = np.zeros(N); CAP = []; prev = 0
_t = np.arange(int(1.7*SR))/SR; CAVE = np.random.default_rng(8).standard_normal(len(_t))*np.exp(-_t/.42)*np.minimum(1, _t/.03); CAVE[:int(.045*SR)] = 0; CAVE = sfx5.cut(CAVE[:, None], 0, 2600)[:, 0]; CAVE /= np.sqrt((CAVE**2).sum())
for t, f, text, gap, lv, vo in SAY:
    f, a, b = f if isinstance(f, tuple) else (f, 0, 99); w = wave.open(V_+f+'.wav'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16)/32768.; x = x[int(a*SR):int(b*SR)].copy(); ws = []
    for s, e, c in W_[f]:
        if not a-.05 <= s < b: continue
        if c.startswith("'") and ws: ws[-1][1] = e-a
        else: ws.append([max(0, s-a), e-a])
    H = 441; en = np.sqrt((x[:len(x)//H*H].reshape(-1, H)**2).mean(1)); on = en > max(.004, en.max()*.03); idx = np.flatnonzero(on); keep = np.zeros(len(on), bool); lo, hi = max(0, idx[0]-2), min(len(on), idx[-1]+8); keep[lo:hi] = True; p = lo   # long pauses become short ones
    while p < hi:
        q = p
        while q < hi and not on[q]: q += 1
        if (q-p)*.01 > gap and q < hi: m = int(gap*50); keep[p+m:q-m] = False
        p = max(q, p+1)
    mp = np.cumsum(keep)*.01; y = x[:len(on)*H].reshape(-1, H)[keep].ravel(); fd = 200; y[:fd] *= np.linspace(0, 1, fd); y[-fd:] *= np.linspace(1, 0, fd); y = y/np.sqrt(np.mean(y**2))*.085*lv; i = int(t*SR); y = y[:N-i]; V[i:i+len(y)] += y
    if not vo: z = fftconvolve(y, CAVE)[:N-i]*.16; V[i:i+len(z)] += z
    end = t+len(y)/SR; tw = text.split(); at = lambda s: t+float(mp[min(len(mp)-1, int(s*100))]); st = [at(s) for s, e in ws]
    if len(st) != len(tw): print('WORDS', text, len(st), len(tw)); st = list(np.linspace(t, end-.2, len(tw)))
    print('%5.2f-%5.2f %s%s' % (t, end, text, '  OVERLAP' if t < prev-.02 else '')); prev = end; CAP.append((tw, st, end, vo))
H = SR//50; nb = N//H; pw = lambda x: np.convolve((x[:nb*H].reshape(nb, H)**2).mean(1), np.ones(9)/9, 'same')**.5; on = pw(V) > .010; eb = pw(X.mean(1)*1.); g = np.where(np.convolve(on, np.ones(11), 'same') > 0, np.minimum(1, .036/np.maximum(eb, 1e-5)), 1.); g = np.array([g[max(0, j-4):j+7].min() for j in range(nb)]); h = np.hanning(17); g = np.convolve(np.pad(g, 8, 'edge'), h/h.sum(), 'valid')
X *= np.interp(np.arange(N), np.arange(nb)*H+H/2, g)[:, None]; M = X*.62+V[:, None]*1.25; tmp = out[:-4]; 
if os.environ.get('STEMS'):   # separate tracks at the level they have in the mix, for whoever writes the music
    for n_, y_ in (('voices', np.repeat(V[:, None]*1.25, 2, 1)), ('effects', X*.62)): w = wave.open(tmp+'-'+n_+'.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y_/max(1, np.abs(M).max())*32000).astype(np.int16).tobytes()); w.close()
w = wave.open(tmp+'-raw.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((M/max(1, np.abs(M).max())*32000).astype(np.int16).tobytes()); w.close(); print('missing sounds', sorted(sfx5.MISS))
# captions: up to three words at a time, the word being said is coloured
ts = lambda t: '%d:%02d:%05.2f' % (t//3600, t//60 % 60, t % 60); L = []
for ci, (tw, st, end, vo) in enumerate(CAP):
    G = [[0]]; end = min(end+.15, CAP[ci+1][1][0] if ci+1 < len(CAP) else 1e9)
    for k in range(1, len(tw)):
        c = [tw[j] for j in G[-1]]
        if len(c) == 3 or c[-1][-1] in '.,!?' or len(' '.join(c+[tw[k]])) > 13: G.append([k])
        else: G[-1].append(k)
    base, hot = ('&HFFFFFF&', '&HFFC46A&') if vo else ('&H8FE8FF&', '&HFFFFFF&')
    for n, g_ in enumerate(G):
        stop = min(end, st[G[n+1][0]]) if n+1 < len(G) else end
        for m, k in enumerate(g_):
            e = min(stop, st[g_[m+1]]) if m+1 < len(g_) else stop
            if e-st[k] > .02: L.append('Dialogue: 0,%s,%s,C,,0,0,0,,{\\an5\\pos(540,1370)}%s' % (ts(st[k]), ts(e), ' '.join('{\\c%s}%s' % (hot if j == k else base, tw[j]) for j in g_)))
open(tmp+'.ass', 'w', encoding='utf8').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: C,Arial Black,112,&H00FFFFFF,&H00000000,&H90000000,0,1,7,3,5,40,40,0\n[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n'+'\n'.join(L)+'\n')
# title card
I = Image.new('RGB', (1080, 1920)); d = ImageDraw.Draw(I); F1 = ImageFont.truetype('C:/Windows/Fonts/ariblk.ttf', 250); F2 = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 50)
def spaced(y, s, f, sp, c):
    wd = [d.textlength(k, font=f) for k in s]; x = 540-(sum(wd)+sp*(len(s)-1))/2
    for k, a in zip(s, wd): d.text((x, y), k, font=f, fill=c, anchor='ls'); x += a+sp
spaced(1000, 'VEIL', F1, 18, (120, 175, 255)); I = I.filter(ImageFilter.GaussianBlur(34)); d = ImageDraw.Draw(I); spaced(1000, 'VEIL', F1, 18, (244, 248, 255)); spaced(1130, 'EPISODE 1', F2, 16, (255, 255, 255)); spaced(1210, 'COMING SOON', F2, 16, (150, 185, 235)); I.save(tmp+'-title.png')
# picture
SG = json.load(open(src+'/segs.json')); FPS = 24; info = {}
def clip(i):
    if i not in info:
        f = src+'/'+i+'.mp4'; r = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(',')); fr = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=%d:%d:flags=lanczos' % (WW, HH), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(-1, HH, WW, 3)
        ks = [k for k in range(1, int(SH[i]['d']*r)+1) if any(a*r < k <= b*r for a, b in SG[i])]; assert abs(len(ks)-len(fr)) <= 1, (i, len(ks), len(fr)); info[i] = (r, ks, fr)
    return info[i]
card = np.asarray(I.resize((WW, HH), Image.LANCZOS)).astype('f4'); total = round(END*FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (WW, HH), '-r', '24', '-i', '-', '-i', os.path.basename(tmp)+'-raw.wav', '-vf', 'ass='+os.path.basename(tmp)+'.ass', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '44100', '-c:v', 'libx264', '-crf', os.environ.get('CRF', '18'), '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '192k', '-t', '%.3f' % END, '-movflags', '+faststart', os.path.basename(out)], stdin=subprocess.PIPE, cwd=os.path.dirname(os.path.abspath(out)))
for n in range(total):
    t = (n+.5)/FPS; off, i, a, b = [p for p in P if p[0] <= t][-1]
    if i is None: im = np.zeros((HH, WW, 3), np.uint8) if off != B[-1] else (card*min(1, max(0, (t-off-.12)/.25))).astype(np.uint8)
    else: r, ks, fr = clip(i); k = min(int(b*r), max(int(a*r)+1, int((a+t-off)*r)+1)); im = fr[min(len(fr)-1, int(np.argmin(np.abs(np.array(ks)-k))))]
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait(); print('length %.2f  cuts' % END, ' '.join('%.1f' % p[0] for p in P))
