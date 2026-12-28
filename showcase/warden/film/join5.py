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
BT = reels5.BT; BEATS = name == 'teaser'; DROP = 54.857   # the teaser is cut to the song
SAY = {'teaser': [(.1, (T, 0, 3.3), 'In this city, everyone is born with a power.', .08, 1.18, 1), (3.02, (T, 3.45, 5.0), 'She throws trucks.', .2, 1, 1), (4.66, (T, 5.05, 7.0), 'He stops the rain.', .2, 1, 1), (8.02, (T, 7.05, 9.5), 'Mine... is a broken chain.', .5, 1, 1),
  (11.52, (T, 9.6, 12.4), 'So they sent me to the bottom of the world.', .2, 1, 1), (14.2, 'emo/7B_1', "They're chained up.", .3, .95, 0), (15.5, (T, 12.45, 16), 'And something down there... bowed to me.', .4, 1, 1), (42*BT+.05, 'emo/11L_0', 'Still here.', .4, 1.1, 0)],
 'change': [(.1, 'emo/9D_0', 'I was dead for four minutes.', .3, 1, 1), (4*BT+.05, 'emo/9C_0', 'Two taps. Are you there?', .3, 1, 0), (4.75, 'emo/9D_1', 'Then something remembered my name.', .3, 1.4, 1), (6.8, 'emo/9I_0', 'Down! Get down!', .15, 1.32, 0), (20*BT-1.23, 'emo/9K_0', 'Remember me.', .3, 1.1, 1), (22*BT+.3, 'emo/9L_0', 'That is not a carrier.', .3, .9, 0),
  (26*BT+.04, 'emo/11E_0', "We're falling!", .3, 1.32, 0), (29*BT+.12, 'emo/11E_1', "I've got you.", .3, 1.1, 0), (32*BT+.05, 'emo/11G_0', 'Mountains came at me.', .3, 1, 1), (35*BT+.05, 'emo/11G_1', 'I stopped going around them.', .3, 1, 1), (40*BT+.05, 'emo/11K_0', 'It hit back.', .3, 1, 1), (42*BT+.1, 'emo/11T_0', 'Still there?', .3, 1.25, 0), (44*BT+.05, 'emo/11L_0', 'Still here.', .4, 1.15, 0)]}[name]
# extra hits that belong to the reel's own cutting: (second, cue)
B = [p[0] for p in P if p[1] is None]; pics = [p[0] for p in P if p[0] >= 17 and p[0] < B[0]] if name == 'teaser' else []
ADD = [(t, 'cuthit') for t in pics]+([(20*BT, 'descend'), (20*BT, 'stones'), (24*BT, 'farchain'), (28*BT, 'wake'), (16*BT+.02, 'clink2'), (32*BT, 'drop'), (B[0], 'stop'), (41*BT, 'tap1'), (41.5*BT, 'tap1'), (B[-1], 'title')] if BEATS else [(20*BT, 'suck'), (41*BT, 'taplow'), (41.5*BT, 'taplow'), (B[-1], 'title')])
N = int(END*SR); sfx5.N = N; sfx5.T0 = 0.; sfx5.HOLD.clear()
def place(i): s = SH[i]['sets']; return 'prison' if 'prison' in s else s[-1]
def swell(t, d, db):
    """air pulled in, loudest exactly at t and gone right after it"""
    x = sfx5.load('reverseswell:1'); e = np.convolve((x**2).mean(1), np.ones(2205)/2205, 'same'); pk = int(np.argmax(e)); y = x[max(0, pk-int(d*SR)):pk].copy(); m = len(y); y *= (np.linspace(0, 1, m)**1.5*np.minimum(1, (m-np.arange(m))/300))[:, None]; y *= 10**(db/20)/(np.abs(y).max()+1e-9); i = int(t*SR)-m; sfx5.F[i:i+m] += y; sfx5.E[i:i+m] += y*.2
def extra(t, n):
    l = sfx5.lay
    if n == 'cuthit': l(t, 'thud:2', -5, 0, .6, 1, 30, 900, 0, .2); l(t, 'boom:2', -9, 0, .9, 1.2, 28, 900, 0, .3); l(t, 'whoosh2', -13, -.1, 1.3, .8, 90, 0, .4*(-1)**pics.index(t), .2)
    elif n == 'taps': [l(t+k*.45, 'knock:1', -8, 0, .7, .4, 60, 0, 0, .8) for k in (0, 1)]
    elif n == 'title': l(t, 'boom:2', -5, 0, .6, 5, 26, 700, 0, .6); l(t, 'chaindrop:2', -11, 0, .5, 3, 60, 0, .1, .6)
    elif n == 'tap1': l(t, 'knock:1', -8, 0, .7, .4, 60, 0, 0, .9)
    elif n == 'descend': swell(t, 1.5, -9); l(t, 'subdrop:1', -5, 0, .55, 4, 24, 150, 0, .1); l(t, 'boom:2', -8, 0, .6, 4, 26, 800, 0, .5)
    elif n == 'drop': swell(t, 2.2, -7); l(t, 'explosion:2', -7, 0, .75, 4, 30, 2400, 0, .4); l(t, 'thunder:4', -10, 0, .8, 3, 60, 6000, 0, .4); l(t, 'subdrop:1', -6, 0, .8, 3, 24, 130, 0, .05)
    elif n == 'suck': swell(t-.02, 2.2, -8)
    elif n == 'stones': l(t, 'rockfall:1', -8, 0, .6, 2.6, 50, 5000, -.4, .5); l(t, 'debris:1', -14, .3, .8, 2.4, 120, 0, .5, .5); l(t, 'rockhit:2', -11, 2*BT, .6, 2, 45, 0, .3, .6)
    elif n == 'farchain': l(t, 'chaindrag', -13, 0, .5, 3, 45, 4000, -.4, .7, .15)
    elif n == 'wake': l(t, 'boom:2', -11, 0, .5, 3, 26, 600, 0, .6); l(t, 'rumble:3', -13, 0, .7, 2.2, 28, 400, 0, .3, .5)
    elif n == 'stop': l(t, 'boom:2', -4, 0, .55, 5, 26, 900, 0, .7); l(t, 'thunder:4', -13, 0, .7, 3, 60, 4000, 0, .6)
    else: sfx5.cue(dict(id='x', t0=t, d=1.), t, n)
_r = np.random.default_rng(5); _q = np.arange(int(2.6*SR))/SR; IR = np.stack([_r.standard_normal(len(_q)) for _ in (0, 1)], 1)*(np.exp(-_q/.62)*np.minimum(1, _q/.02))[:, None]; IR[:int(.03*SR)] = 0; IR = sfx5.cut(IR, 120, 3800); IR /= np.sqrt((IR**2).sum(0))
def fresh(): sfx5.F = np.zeros((N, 2), 'f4'); sfx5.E = np.zeros((N, 2), 'f4')
def wet(): return sfx5.F+np.stack([fftconvolve(sfx5.E[:, c], IR[:, c])[:N] for c in (0, 1)], 1)*.55
def curve(pts): return 10**(np.interp(np.arange(N)/SR, *zip(*pts))/20)[:, None]
CROWD = [(0, -13), (1.2, -13), (2.8, -12), (4.2, -8), (4.8, -13), (6.2, -7), (7.6, -6), (8.3, -16), (10.2, -16), (10.5, -10), (11.4, -9)]   # one crowd for the whole stadium, dB
def scene(qs, after):
    """everything heard in one place. It opens at its first cut and closes at its last one: nothing of it is heard in the next place. Before black it rings out"""
    fresh(); a0 = qs[0][0]; e0 = qs[-1][0]+qs[-1][3]-qs[-1][2]; pl = place(qs[0][1]); sfx5.ROOM[0] = sfx5.ECHO[pl]
    for n, db, p_, lo, hi in sfx5.PLACE[pl]: sfx5.bed(a0-.1, e0+.4, n, db, p_, lo, hi, 0, 0, .1, .2)
    own = pl == 'stadium' and BEATS
    if own: x = sfx5.F.copy(); fresh(); sfx5.bed(a0-.1, e0+.4, 'crowdcheer:3', -4, 1., 120, 0, 0, .25, .1, .2); sfx5.F *= curve(CROWD); sfx5.E *= curve(CROWD); sfx5.F += x
    for off, i, a, b in qs:
        sfx5.ROOM[0] = sfx5.ECHO[place(i)]; q = dict(SH[i]); s = off-a; q['t0'], q['d'] = s, b+.3
        for n, db, k, lo, hi, p in sfx5.BEDS.get(i, []): z = n == 'zapbed'; sfx5.bed(off-.12, off+b-a+.12, 'rumble:3' if z else n, db, k, 28 if z else lo, 260 if z else hi, p, .15, .24, .24); [sfx5.zap(off+x, (-.7, .7, .2)[int(x) % 3], -17) for x in np.arange(.3, b-a, 1.15)] if z else 0
        done = set()
        for t, n in q['fx']:
            if n in ('prison', 'rainroom', 'shaftroom') or own and n in ('crowd', 'crowdlow'): continue
            if own and n in ('cheer', 'biglaugh'): keep = sfx5.F.copy(), sfx5.E.copy(); fresh(); (sfx5.cue(q, s+t, n) if a-.12 <= t < b-.04 else 0); sfx5.F = keep[0]+sfx5.F*(.4 if n == 'cheer' else .7); sfx5.E = keep[1]+sfx5.E*.4
            elif a-.12 <= t < b-.04: sfx5.cue(q, s+t, n)
            elif t < a and n in sfx5.LONG and t+sfx5.LONG[n][0] > a and n not in done: done.add(n); sfx5.cue(q, off, n)
    t = np.arange(N)/SR; op = np.clip((t-a0+.03)/.06, 0, 1) if a0 else 1; cl = np.clip((e0+(1.1 if after is None else .10)-t)/(1.1 if after is None else .16), 0, 1); return wet()*((op*np.sin(cl*np.pi/2)**2)[:, None])
X = np.zeros((N, 2)); j = 0
while j < len(P):
    if P[j][1] is None: j += 1; continue
    k = j
    while k+1 < len(P) and P[k+1][1] and place(P[k+1][1]) == place(P[j][1]): k += 1
    X += scene(P[j:k+1], P[k+1][1] if k+1 < len(P) else None); j = k+1
for th, w in sfx5.HOLD:   # the world stops just before the hits that matter
    b = int(th*SR); a = max(0, b-int((w+.12)*SR)); m = np.full(b-a, .4); k = min(len(m), int(.12*SR)); m[:k] = np.linspace(1, .4, k); X[a:b] *= m[:, None]
fresh()
for t, n in ADD: sfx5.ROOM[0] = .8; extra(t, n)
X += wet()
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
H = SR//50; nb = N//H; pw = lambda x: np.convolve((x[:nb*H].reshape(nb, H)**2).mean(1), np.ones(9)/9, 'same')**.5; on = np.convolve(pw(V) > .010, np.ones(21), 'same') > 0
def smooth(g, w): h = np.hanning(w); return np.interp(np.arange(N), np.arange(nb)*H+H/2, np.convolve(np.pad(g, w//2, 'edge'), h/h.sum(), 'valid'))[:, None]
eb = pw(X.mean(1)); g = np.where(on, np.clip(.085/np.maximum(eb, 1e-5), .32, 1), 1.); X *= smooth(g, 41); tmp = out[:-4]   # effects step back under a voice, slowly, never more than 10 dB
MUS = np.zeros((N, 2)); SONG = HERE+'/../../../music/ncs-echoes/echoes-slowed.mp3'
# Echoes: (reel from, to, song second at "from", fade in, fade out), then the volume line (second, dB). Cuts and volume only
SCORE = {'teaser': ([(0, 40*BT, DROP-32*BT, .004, .05), (42*BT, END, DROP-3*BT, .03, 1.5)], [(0, -6), (4.5, -5.5), (7.9, -4.5), (8.3, -7.5), (11.3, -6), (13.5, -7), (14, -5), (15.4, -7), (17.9, -8), (18.2, -5), (18.26, -5.5), (22.86, -4.5), (23.9, -8), (25.5, -7), (25.68, -5), (25.7, -5), (END, -5)]),
 'change': ([(0, END, DROP-20*BT, .004, 1.5)], [(0, -8), (4.5, -8), (6.9, -6), (7.2, -4), (9.8, -4), (10.2, -7), (11.3, -6), (11.43, -5.5), (12.5, -6), (12.9, -11.5), (18.2, -11.5), (21.4, -11), (21.9, -6.5), (22.7, -7), (23, -14), (25, -14), (25.2, -10), (26.7, -8), (27, -5), (END, -5)])}
if name in SCORE:
    m = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', SONG, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, '<f4').reshape(-1, 2)
    for a, b, s_, fi, fo in SCORE[name][0]:
        i, j, k = round(a*SR), min(N, round(b*SR)), round(s_*SR); y = m[k:k+j-i].astype(float); u = np.arange(len(y))/SR; MUS[i:i+len(y)] += y*(np.minimum(1, u/fi)*np.clip((len(y)/SR-u)/fo, 0, 1))[:, None]
    MUS *= curve(SCORE[name][1])*10**(-3.5/20*smooth(on*1., 31))
FX = X*.62; VO = np.repeat(V[:, None]*1.25, 2, 1); M = FX+VO+MUS
if os.environ.get('STEMS'):   # separate tracks at the level they have in the mix, for whoever writes the music
    for n_, y_ in (('voices', VO), ('effects', FX), ('music', MUS)): w = wave.open(tmp+'-'+n_+'.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((y_/max(1, np.abs(M).max())*32000).astype(np.int16).tobytes()); w.close()
from scipy.io import wavfile
def lufs(f): e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr.split('Summary:')[1]; return float(e.split('I:')[1].split()[0]), float(e.split('Peak:')[1].split()[0])
gn = 1.
for _ in range(4):   # one steady gain and a peak limiter: nothing pumps
    wavfile.write(tmp+'-raw.wav', SR, (M*gn).astype('f4')); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', tmp+'-raw.wav', '-af', 'aresample=176400,alimiter=limit=.80:attack=3:release=80:level=0:latency=1,aresample=44100', '-c:a', 'pcm_s16le', tmp+'-mix.wav'], check=True); i_, pk = lufs(tmp+'-mix.wav'); gn *= 10**((-14-i_)/20)
print('mix %.1f LUFS, peak %.1f dB, gain %.1f dB' % (i_, pk, 20*np.log10(gn)), 'missing sounds', sorted(sfx5.MISS))
if os.environ.get('AUDIO'): sys.exit()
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
FPS = 24; info = {}; SRC = [(d, json.load(open(d+'/segs.json'))) for d in src.split(',')]
def clip(i):
    if i not in info:
        ks = []; fr = []
        for d, SG in SRC:
            f = d+'/'+i+'.mp4'
            if i not in SG: continue
            assert os.path.exists(f), f
            r = eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=r_frame_rate', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().strip(',')); y = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', 'scale=%d:%d:flags=lanczos' % (WW, HH), '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout, np.uint8).reshape(-1, HH, WW, 3)
            k_ = [k for k in range(1, int(SH[i]['d']*r)+1) if any(a*r < k <= b*r for a, b in SG[i])]; assert abs(len(k_)-len(y)) <= 1, (i, len(k_), len(y)); ks += k_[:len(y)]; fr += list(y[:len(k_)])
        info[i] = (r, ks, fr)
    return info[i]
card = np.asarray(I.resize((WW, HH), Image.LANCZOS)).astype('f4'); total = round(END*FPS)
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (WW, HH), '-r', '24', '-i', '-', '-i', os.path.basename(tmp)+'-mix.wav', '-vf', 'ass='+os.path.basename(tmp)+'.ass', '-ar', '44100', '-c:v', 'libx264', '-crf', os.environ.get('CRF', '18'), '-preset', 'medium', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '256k', '-t', '%.3f' % END, '-movflags', '+faststart', os.path.basename(out)], stdin=subprocess.PIPE, cwd=os.path.dirname(os.path.abspath(out)))
for n in range(total):
    t = (n+.5)/FPS; off, i, a, b = [p for p in P if p[0] <= t][-1]
    if i is None: im = np.zeros((HH, WW, 3), np.uint8) if off != B[-1] else (card*min(1, max(0, (t-off+.03)/.12))).astype(np.uint8)
    else: r, ks, fr = clip(i); k = min(int(b*r), max(int(a*r)+1, int((a+t-off)*r)+1)); m_ = int(np.argmin(np.abs(np.array(ks)-k))); im = fr[m_]; far = max(globals().get('far', 0), abs(ks[m_]-k))
    enc.stdin.write(im.tobytes())
    if n+1 == total or [p for p in P if p[0] <= (n+1.5)/FPS][-1][1] != i: info.clear()
enc.stdin.close(); enc.wait(); print('length %.2f  furthest missing frame %d  cuts' % (END, far), ' '.join('%.1f' % p[0] for p in P))
