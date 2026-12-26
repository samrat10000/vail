# Rough sound for the whole episode: computer voices, simple effects, place-holder music. Writes four stems and a mix.
import os, sys, subprocess, json, wave, re, numpy as np; from scipy.signal import fftconvolve, butter, sosfilt, resample_poly; import shots
SR = 44100; W = os.path.abspath(sys.argv[1]); os.makedirs(W+'/tts', exist_ok=True); N = int(shots.TOTAL*SR); R = np.random.default_rng(4); HERE = os.path.dirname(os.path.abspath(__file__)); MU = os.path.join(HERE, '../../../tasks/warden/music/aura')
BYT = json.load(open(os.path.join(HERE, '../work/voice/bytext.json'), encoding='utf8')); VO = dict(VO=('David', 0, .88), Veil=('David', -1, 1.0), Warden=('David', -4, .86), Mira=('Zira', 1, 1.2), Tess=('Zira', 0, .88), Bram=('David', -2, .8), Ines=('Zira', 0, 1.02), Kit=('David', 2, 1.17), Yuna=('Zira', -1, .95), Judge=('David', 0, .92))
def rd(p):
    w = wave.open(p); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)/32768; x = x.reshape(-1, w.getnchannels()).mean(1); f = w.getframerate(); return resample_poly(x, SR, f) if f != SR else x
def voices():
    L = [(q['id'], i, who, s) for q in shots.SH for i, (t, who, s) in enumerate(q['say'])]; J = []
    for a, i, who, s in L:
        n, r, p = VO[who]; J.append(dict(f='%s/tts/%s_%d.wav' % (W, a, i), v='Microsoft %s Desktop' % n, r=r, s=s))
    seen = W+'/tts/seen.json'; old = json.load(open(seen)) if os.path.exists(seen) else {}; now = {k['f']: [k['v'], k['r'], k['s']] for k in J}; J = [k for k in J if old.get(k['f']) != now[k['f']] or not os.path.exists(k['f'])]
    if not J: return
    H = [J[i::4] for i in range(4) if J[i::4]]; P = []
    for n, j in enumerate(H): open(W+'/tts%d.json' % n, 'w', encoding='utf8').write(json.dumps(j)); P.append(n)
    open(W+'/tts.json', 'w', encoding='utf8').write(json.dumps(J)); ps = "Add-Type -AssemblyName System.Speech; $j = Get-Content -Raw -Encoding UTF8 '%s/ttsNN.json' | ConvertFrom-Json; foreach ($k in $j) { $s = New-Object System.Speech.Synthesis.SpeechSynthesizer; $s.SelectVoice($k.v); $s.Rate = $k.r; $s.SetOutputToWaveFile($k.f); $s.Speak($k.s); $s.Dispose() }" % W
    Q = [subprocess.Popen(['powershell', '-NoProfile', '-Command', ps.replace('ttsNN', 'tts%d' % n)]) for n in P]
    if any([p.wait() for p in Q]): raise SystemExit('voices failed')
    json.dump(now, open(seen, 'w'))
def bp(x, lo, hi): return sosfilt(butter(2, [lo, hi], 'band', fs=SR, output='sos'), x)
T = lambda d: np.arange(int(d*SR))/SR
nz = lambda d: R.standard_normal(int(d*SR))
env = lambda t, a, d: np.minimum(1, t/a)*np.exp(-t/d)
def ring(fs, d, dec): t = T(d); return sum(a*np.sin(2*np.pi*f*t)*np.exp(-t/(dec*k)) for f, a, k in fs)
def swell(d, f=.5): t = T(d)/d; return np.minimum(1, t/f)*np.minimum(1, (1-t)/.12)
def fx(n, L):
    t = T(L); knock = lambda f, d=.05: np.sin(2*np.pi*f*T(.3)*(1+.3*np.exp(-T(.3)*60)))*np.exp(-T(.3)/d)+.3*bp(nz(.3), 300, 2500)*np.exp(-T(.3)/.012)
    hum = lambda f: sum(np.sin(2*np.pi*f*k*t+k)/k for k in (1, 2, 3)); room = lambda lo, hi, g=1: bp(nz(L), lo, hi)*g
    boom = lambda f, d: np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-T(d)*9)))/SR)*np.exp(-T(d)/(d*.3)); fade = np.minimum(1, np.minimum(t/.15, (L-t)/.15)).clip(0)
    c = {'crowd': lambda: room(250, 2600, .55)*(1+.3*np.sin(t*1.7))*fade, 'crowdlow': lambda: room(200, 1100, .25)*fade, 'cheer': lambda: bp(nz(4), 400, 3500)*swell(4, .12)*.9, 'laugh': lambda: bp(nz(1.4), 500, 2200)*(np.abs(np.sin(T(1.4)*17)))*np.exp(-T(1.4)*1.8)*.6, 'laugh2': lambda: bp(nz(1.2), 900, 2800)*np.abs(np.sin(T(1.2)*17))*np.exp(-T(1.2)*1.8)*.15,
     'busgroan': lambda: hum(47)*.25*fade, 'drop': lambda: bp(nz(.4), 100, 900)*T(.4)*2, 'thud': lambda: boom(48, 1.2)*1.1, 'clink': lambda: ring([(2130, .5, 1), (3480, .35, .7), (5210, .2, .4)], 1, .22), 'clink2': lambda: ring([(2130, .5, .5), (3480, .3, .4)], .3, .1), 'clinksoft': lambda: .4*ring([(1830, .5, 1), (3080, .3, .7)], .7, .12),
     'clinkbig': lambda: ring([(612, .5, 1.4), (1377, .45, 1), (2130, .4, .8), (3480, .2, .5)], 6, 1.6), 'clinkring': lambda: .35*ring([(612, .5, 1.4), (1377, .4, 1)], 6, 2.4), 'beep': lambda: .25*np.sin(2*np.pi*880*T(.35))*swell(.35, .05), 'beepok': lambda: np.concatenate([.2*np.sin(2*np.pi*f*T(.1)) for f in (990, 1320)]), 'nosignal': lambda: np.concatenate([.18*np.sin(2*np.pi*f*T(.18))*swell(.18, .1) for f in (660, 520, 420)]), 'buzz': lambda: .3*np.sign(np.sin(2*np.pi*155*T(1.1)))*(np.sin(2*np.pi*1.6*T(1.1)) > 0)*.4,
     'steps': lambda: sum_at([(k*.42, .35*knock(95, .03)) for k in range(int(min(L, 6)/.42))], L), 'run': lambda: sum_at([(k*.23, .5*knock(90, .03)) for k in range(int(min(L, 3)/.23))], L), 'mop': lambda: bp(nz(1.6), 500, 3000)*np.abs(np.sin(T(1.6)*2))*.3, 'rain': lambda: room(1200, 7000, .16)*fade, 'rainroom': lambda: room(500, 2600, .07)*fade, 'phonecrowd': lambda: bp(nz(4), 900, 2600)*swell(4, .1)*.1,
     'taptable': lambda: .4*knock(210, .02), 'tap': lambda: knock(185, .05)*1.1, 'taplow': lambda: knock(120, .06), 'tapmetal': lambda: ring([(420, .5, 1), (1130, .3, .6)], .5, .08), 'scrape': lambda: scr(1.7, 320, 1900), 'scrapemetal': lambda: scr(1.4, 900, 3600)*.7, 'scrapebig': lambda: scr(4.2, 45, 420)*2.4+boompad(4.2)*.5, 'tapcough': lambda: bp(nz(.8), 200, 1500)*(R.random(int(.8*SR)) > .3)*np.abs(np.sin(T(.8)*21))*.4, 'drip': lambda: drip(), 'pour': lambda: bp(nz(3), 700, 3200)*swell(3)*.18,
     'snap': lambda: bp(nz(.2), 1500, 7000)*np.exp(-T(.2)/.015)*1.4, 'boxdrop': lambda: ring([(520, .5, 1), (1240, .5, .7), (2710, .3, .5)], 1, .14), 'creak': lambda: .25*np.sin(2*np.pi*np.cumsum(330+60*np.sin(T(1.2)*19))/SR)*swell(1.2), 'door': lambda: .4*knock(150, .05), 'doorshut': lambda: boom(80, .5)*.8, 'van': lambda: (hum(58)*.09+room(80, 500, .16))*fade, 'buckle': lambda: ring([(1650, .3, 1), (2900, .3, .7)], .3, .04), 'buckle1': lambda: .25*ring([(1650, .3, 1), (2900, .3, .7)], .6, .1), 'ratchet': lambda: sum_at([(k*.05, .4*ring([(2300, .4, 1)], .1, .012)) for k in range(12)], .9),
     'crack': lambda: bp(nz(.5), 800, 6000)*np.exp(-T(.5)/.05)*1.3, 'lift': lambda: (hum(41)*.12+room(100, 700, .12))*fade, 'cable': lambda: .15*ring([(240, .5, 2), (361, .4, 2)], 3, .8), 'shaftroom': lambda: room(60, 300, .14)*fade, 'echo': lambda: sum_at([(k*1.15, .55*.72**k*lowp(knock(120, .06), 700/(1+k*.3))) for k in range(9)], 12), 'rev': lambda: drip()[::-1]*1.2, 'heat': lambda: bp(nz(3), 2500, 8000)*swell(3)*.12, 'beast': lambda: beast(), 'clang': lambda: ring([(180, .6, 1.2), (417, .5, 1), (913, .3, .7)], 2, .5),
     'stampede': lambda: sum_at([(R.random()*min(L, 9), .22*knock(R.uniform(60, 130), .03)) for _ in range(150)], L)+room(80, 700, .12)*fade, 'waterrise': lambda: bp(nz(9), 90, 900)*swell(9, .8)*.8+.3*np.sin(2*np.pi*np.cumsum(40+30*T(9)/9)/SR)*swell(9, .8), 'bassout': lambda: room(2000, 6000, .05)*fade, 'crash': lambda: bp(nz(.9), 300, 6000)*np.exp(-T(.9)/.12)*.8+padto(boom(70, .6), .9)*.5, 'winch': lambda: .2*np.sign(np.sin(2*np.pi*np.cumsum(90+240*T(2.4)/2.4)/SR))*swell(2.4, .8)*.6, 'crackrun': lambda: sum_at([(k*.13+R.random()*.05, .6*bp(nz(.2), 500, 5000)*np.exp(-T(.2)/.02)) for k in range(18)], 3), 'hold': lambda: boompad(6)*.5,
     'reel': lambda: .15*np.sign(np.sin(2*np.pi*np.cumsum(500-120*T(2.4))/SR))*swell(2.4, .1)*.5, 'ropecatch': lambda: bp(nz(.35), 400, 3000)*np.exp(-T(.35)/.05), 'slide': lambda: bp(nz(1.8), 300, 2200)*swell(1.8, .2)*.4, 'ropestrain': lambda: .12*np.sin(2*np.pi*np.cumsum(130+14*np.sin(t*3.1)+9*np.sin(t*7.7))/SR)*(.4+.6*np.abs(np.sin(t*1.3)))*fade, 'jerk': lambda: knock(140, .05)*.9+padto(bp(nz(.2), 500, 3000)*np.exp(-T(.2)/.02), .3)*.4, 'ropelong': lambda: scr(2.4, 180, 1300)*.8, 'heave': lambda: bp(nz(.8), 200, 1600)*swell(.8, .3)*.4, 'breath': lambda: sum_at([(k*1.5, bp(nz(.9), 500, 2400)*swell(.9)*.08) for k in range(5)], 8), 'breathbig': lambda: bp(nz(2.4), 350, 2600)*swell(2.4, .8)*.55, 'dropsfall': lambda: sum_at([(R.random()*.35, .35*drip()) for _ in range(40)], 1.2),
     'rumble': lambda: boompad(min(L, 9))*.7, 'wallfold': lambda: sum_at([(R.random()*6.5, .5*boom(R.uniform(40, 80), .9)) for _ in range(34)], 9), 'air': lambda: bp(nz(3), 120, 900)*swell(3)*.4, 'prison': lambda: (room(40, 160, .5)+.12*np.sin(2*np.pi*55*t)*(1+.4*np.sin(t*.7)))*fade, 'chainsfar': lambda: sum_at([(R.random()*4, .16*ring([(R.uniform(180, 420), .5, 1), (R.uniform(600, 1100), .3, .7)], 1.4, .3)) for _ in range(24)], 6), 'chainsgiant': lambda: sum_at([(R.random()*7, .3*ring([(R.uniform(60, 150), .6, 1.4), (R.uniform(260, 500), .3, .9)], 2.5, .5)) for _ in range(40)], 10), 'stonemove': lambda: bp(nz(3.4), 35, 320)*swell(3.4)*1.7, 'boomsoft': lambda: boom(34, 3)*.8,
     'oceandent': lambda: bp(nz(6), 60, 500)*swell(6, .7)*.8, 'jaws': lambda: scr(6, 40, 300)*2+boompad(6)*.4, 'gravshift': lambda: np.sin(2*np.pi*np.cumsum(90-58*T(3)/3)/SR)*swell(3, .1)*.8, 'calmhit': lambda: ring([(306, .5, 2), (612, .4, 2), (918, .2, 1.5)], 4, .9)*.6, 'columnbuild': lambda: bp(nz(L), 70, 600)*(t/L)**1.5*1.1, 'columnfall': lambda: bp(nz(1.5), 80, 2400)*(T(1.5)/1.5)**2*1.8, 'hit': lambda: boom(40, .16)*1.6, 'chainstop': lambda: ring([(74, .8, 2), (171, .6, 1.4), (433, .3, .8)], 3, .8), 'heart': lambda: sum_at([(k*.95+d, .8*knock(52, .07)) for k in range(int(L/.95)) for d in (0, .22)], L),
     'whoosh': lambda: bp(nz(1.1), 160, 1500)*swell(1.1, .45)*1.3, 'slam': lambda: padto(boom(31, 3.2)*1.5, 3.2)+padto(bp(nz(1.6), 60, 3500)*np.exp(-T(1.6)/.22)*1.2, 3.2), 'chaintaut': lambda: padto(ring([(92, .7, 1.6), (211, .6, 1.2), (537, .35, .8), (1180, .2, .5)], 2.6, .5), 2.6)+padto(bp(nz(.5), 300, 5000)*np.exp(-T(.5)/.05), 2.6), 'burst': lambda: padto(sum_at([(R.random()**2*1.1, .5*drip()) for _ in range(120)], 1.8), 1.8)+padto(bp(nz(1.4), 200, 6000)*np.exp(-T(1.4)/.2), 1.8)+padto(boom(44, 1.6), 1.8),
     'dripslow': lambda: sum_at([(k*1.35+R.random()*.5, .35*drip()) for k in range(int(L/1.6))], L), 'stitch': lambda: sum_at([(k*.42, .22*ring([(700*1.06**k, .5, 1), (1400*1.06**k, .3, .7)], .9, .2)) for k in range(14)], 7), 'irons': lambda: sum_at([(.3, fx('clang', 2)), (1.1, fx('clang', 2))], 4)*.6, 'rise': lambda: .28*np.sin(2*np.pi*np.cumsum(110*2**(T(5)/5*1.6))/SR)*swell(5, .85), 'chainfall': lambda: sum_at([(k*.12+R.random()*.1, .5*ring([(R.uniform(55, 160), .6, 1.2), (R.uniform(250, 600), .3, .8)], 1.8, .35)) for k in range(30)], 6), 'gone': lambda: bp(nz(1.2), 60, 500)[::-1]*np.exp(-T(1.2)*3)[::-1]*1.2, 'hum': lambda: .1*np.sin(2*np.pi*61*T(4))*swell(4), 'stretch': lambda: .22*np.sin(2*np.pi*np.cumsum(70-34*T(8)/8)/SR)*swell(8, .7)}
    return np.asarray(c[n](), float) if n in c else np.zeros(441)   # new names live in sfx5.py
def sum_at(P, d):
    o = np.zeros(int((d+3)*SR))
    for t, x in P: i = int(t*SR); e = min(len(o), i+len(x)); o[i:e] += x[:e-i]
    return o[:int(d*SR)]
def padto(x, d): o = np.zeros(int(d*SR)); o[:min(len(o), len(x))] = x[:len(o)]; return o
def lowp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def scr(d, lo, hi): t = T(d); g = np.interp(t, np.arange(0, d+.03, .02), R.uniform(.35, 1, len(np.arange(0, d+.03, .02)))); return bp(nz(d), lo, hi)*g*swell(d, .15)*.9
def boompad(d): t = T(d); return (np.sin(2*np.pi*38*t)+.6*np.sin(2*np.pi*57*t+.6)+bp(nz(d), 30, 120)*1.5)*swell(d, .4)*.5
def drip(): t = T(.25); return np.sin(2*np.pi*np.cumsum(900+900*np.exp(-t*30))/SR)*np.exp(-t/.035)*.4
def tight(x, most=.34):
    """computer voices rest too long at a full stop: keep a third of a second"""
    h = SR//100; e = np.abs(x[:len(x)//h*h]).reshape(-1, h).max(1) > .012; keep = np.ones(len(x), bool); i = 0
    while i < len(e):
        j = i
        while j < len(e) and not e[j]: j += 1
        if (j-i)*h > most*SR: a = int(i*h+most*SR/2); keep[a:int(j*h-most*SR/2)] = False
        i = max(j, i+1)
    return x[keep]
def beast(): t = T(2.4); return .35*np.sin(2*np.pi*np.cumsum(170+70*np.sin(t*5)*np.exp(-t)-25*t)/SR)*swell(2.4)*(1+.5*np.sin(t*90))
def put(S, t, x, g=1.):
    i = int(t*SR); x = x[:max(0, N-i)]; S[i:i+len(x)] += x*g
if __name__ == '__main__':
    voices()
    V, F, M = np.zeros(N), np.zeros(N), np.zeros(N); SUB = []
    LOUD = {**{k: 1.32 for k in '9I_0 9N_0 11B_0 11C_0 11E_0 11F_1 11I_0 11J_0 11N_0'.split()}, **{k: .80 for k in '9L_0 11T_0 11K_1 11R_0 11Q_1 11Q_2'.split()}}
    _t = np.arange(int(1.7*SR))/SR; CAVE = np.random.default_rng(8).standard_normal(len(_t))*np.exp(-_t/.42)*np.minimum(1, _t/.03); CAVE[:int(.045*SR)] = 0; CAVE = lowp(CAVE, 2600); CAVE /= np.sqrt((CAVE**2).sum())
    prev = 0; nxt = {q['id']: (p['t0']+min([l[0] for l in p['say']] or [p['d']])) for q, p in zip(shots.SH, shots.SH[1:])}
    for q in shots.SH:
        for i, (t, who, s) in sorted(enumerate(q['say']), key=lambda k: k[1][0]):
            r = '%s/../voice/lines/%s' % (W, BYT.get({'VO': 'Veil', 'Warden': 'Veil'}.get(who, who)+'|'+s, '-')); r5 = '%s/../voice/emo/%s_%d.wav' % (W, q['id'], i); r = r5 if os.path.exists(r5) else r; real = os.path.exists(r); x = rd(r if real else '%s/tts/%s_%d.wav' % (W, q['id'], i)); k = 1 if real else VO[who][2]
            if k != 1: x = np.interp(np.arange(0, len(x), k**.6), np.arange(len(x)), x)
            nzr = np.flatnonzero(np.abs(x) > .01); x = x[nzr[0]:nzr[-1]]; x = x if real else tight(x); x = x/np.sqrt(np.mean(x**2))*.085; d = len(x)/SR
            late = max(0, prev+.12-q['t0']-t); t += late   # nobody talks over the line before: a late line waits
            if late > .5: print('LATE', q['id'], i, 'by %.1f' % late)
            end = q['t0']+t+d; over = end-q['t0']-q['d']
            if over > .3 and (who != 'VO' or end > nxt.get(q['id'], 1e9)+.1): print('RUNS OVER', q['id'], i, 'by %.1f' % over)
            prev = end
            if r == r5:   # a scream stays louder than a whisper; the cave answers everybody who really speaks, the narrator is close and dry
                x = x*LOUD.get('%s_%d' % (q['id'], i), 1.)
                if who != 'VO': put(V, q['t0']+t, fftconvolve(x, CAVE), .16)
            put(V, q['t0']+t, x); SUB.append((q['t0']+t, q['t0']+t+max(d+.35, 1.1), who, s))
        if 'camf' in q: q['fx'] = q['fx']+[(0, 'prison' if 'prison' in q['sets'] else 'rainroom')]
        for t, n in q['fx']:
            x = fx(n, q['d']-t); x = x[:int((q['d']-t)*SR)] if n in ('hit',) else x; put(F, q['t0']+t, x*.32)
    S = {q['id']: q for q in shots.SH}; ot = {}
    def loop(x, n):
        """as long as needed: the sketch runs again under its own last three seconds"""
        f = 3*SR; y = x.copy()
        while len(y) < n: u = np.linspace(0, 1, f); y = np.concatenate([y[:-f], y[-f:]*np.cos(u*np.pi/2)+x[:f]*np.sin(u*np.pi/2), x[f:]])
        return y[:n]
    S5 = os.environ.get('SCORE') or '%s/../music5/WARDEN-score-A-main.wav' % W; new = os.environ.get('RB') == '1' and os.path.exists(S5); cov = {'9H', '11A', '11K', '11L', '11P'}
    if os.environ.get('NOMUSIC'): new, cov, S5 = True, {m[0] for m in shots.MUS}, ''
    if new and S5: x = rd(S5); x = x/np.sqrt(np.mean(x**2))*.125; k_ = int(.05*SR); x[-k_:] *= np.linspace(1, 0, k_); put(M, S['9H']['t0'], x)
    for a, b, lab, f, db in shots.MUS:
        if new and a in cov: continue
        x = rd('%s/%s.wav' % (MU, f)); x = x/np.sqrt(np.mean(x**2))*.11; t0 = max(0, S[a]['t0']-.8); d = S[b]['t0']+S[b]['d']+.8-t0; x = loop(x, int(d*SR)); e = np.minimum(1, np.minimum(np.arange(len(x))/SR/1.6, (len(x)-np.arange(len(x)))/SR/1.6)); put(M, t0, x*np.sin(e*np.pi/2)*10**(db/20))
    # under speech the bed (effects and music) is pulled to 11 dB below the voice, only as far as needed, and comes back softly
    H = SR//50; nb = len(V)//H; pw = lambda x: np.convolve((x[:nb*H].reshape(nb, H)**2).mean(1), np.ones(13)/13, 'same')**.5; ev, eb = pw(V), pw(F+M); on = ev > .012; hold = np.convolve(on, np.ones(15), 'same') > 0
    lev = np.interp(np.arange(nb), np.flatnonzero(on), ev[on]) if on.any() else ev; g = np.where(hold, np.minimum(1, .28*np.maximum(lev, .05)/np.maximum(eb, 1e-5)), 1.); g = np.array([g[max(0, i-6):i+9].min() for i in range(nb)]); g = np.convolve(np.pad(g, 9, 'edge'), np.hanning(19)/np.hanning(19).sum(), 'valid'); G = np.interp(np.arange(len(V)), np.arange(nb)*H+H/2, g)
    # rule R52: the world holds its breath just before the biggest hits
    DROP = {'9K': (5.15, .55), '9L': (1.15, .38), '11C': (1.05, .3), '11I': (1.95, .42), '11O': (1.48, .5)} if os.environ.get('RB') == '1' else {}
    for i_, (th, w_) in DROP.items():
        h_ = S[i_]['t0']+th; a, b = int((h_-w_-.12)*SR), int(h_*SR); m_ = np.full(b-a, .06); k_ = int(.12*SR); m_[:k_] = np.linspace(1, .06, k_); m_[-int(.004*SR):] = np.linspace(.06, 1, int(.004*SR)); G[a:b] *= m_; e_ = int(.9*SR); M[b:b+e_] *= np.linspace(.45, 1, e_)
    for n, x in (('voices', V), ('effects', F), ('music', M), ('bed', (F+M)*G), ('mix', V*1.15+(F+M)*G)):
        x = np.tanh(x*1.25)/1.02 if n == 'mix' else x; w = wave.open('%s/%s.wav' % (W, n), 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1)*32000).astype(np.int16).tobytes()); w.close(); print(n, 'peak %.2f rms %.3f' % (np.abs(x).max(), np.sqrt(np.mean(x**2))))
    ts = lambda t: '%d:%02d:%05.2f' % (t//3600, t//60 % 60, t % 60)
    H = "[Script Info]\nPlayResX: 1280\nPlayResY: 720\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, OutlineColour, BackColour, Bold, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV\nStyle: Sub,Arial,34,&H00FFFFFF,&H00000000,&H80000000,0,1,2,1,2,80,80,42\nStyle: Info,Consolas,19,&H0000D7FF,&H00000000,&H80000000,0,1,1.5,0,7,14,14,10\nStyle: Mus,Consolas,19,&H00FFC890,&H00000000,&H80000000,0,1,1.5,0,9,14,14,10\n[Events]\nFormat: Layer, Start, End, Style, Text\n"
    L = ['Dialogue: 0,%s,%s,Sub,%s' % (ts(a), ts(b), ('{\\an4\\pos(860,600)}' if S['2K']['t0'] <= a < S['2K']['t0']+S['2K']['d'] else '')+(('{\\i1}'+s) if w == 'VO' else s.replace('. ', '.\\N', 1) if S['2K']['t0'] <= a < S['2K']['t0']+S['2K']['d'] else s)) for a, b, w, s in SUB]+['Dialogue: 0,%s,%s,Info,%s  %d:%02d  %s' % (ts(q['t0']), ts(q['t0']+q['d']), q['id'], q['t0']//60, q['t0'] % 60, q['note']) for q in shots.SH if q['id'] != '10E']+['Dialogue: 0,%s,%s,Mus,MUSIC SLOT: %s' % (ts(S[a]['t0']), ts(S[b]['t0']+S[b]['d']), l) for a, b, l, f, g in shots.MUS if a in S and b in S]
    open(W+'/rough.ass', 'w', encoding='utf8').write(H+'\n'.join(L)+'\n')
