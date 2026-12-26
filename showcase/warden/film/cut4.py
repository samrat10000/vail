# Version 4 of the edit, after Sam's notes of 25 December 2026. Runs after cut3.py: new awakening, flight, clear story beats, narrator.
LAST = ['9H']
def new(i, *a, **k):
    """same as C, but takes the place of an old shot with the same name"""
    C(i, *a, **k); q = SH.pop(); q['cuts'] = []; j = next((n for n, x in enumerate(SH) if x['id'] == i), None)
    if j is None: k_ = next((n for n, x in enumerate(SH) if x['id'] == LAST[0]), len(SH)-1); SH.insert(k_+1, q)
    else: SH[j] = q
    LAST[0] = i; return q
def after(i, *Q): j = next(n for n, x in enumerate(SH) if x['id'] == i); SH[j+1:j+1] = Q
def drop(*I): SH[:] = [q for q in SH if q['id'] not in I]
# ---- 9: his own power comes home. The first god held it. It flows back as an aura, covers him, and changes him from the boots to the hood
DB = (-2.4, -16.8); GC = (0, 1640, 640)
def pw(W, t, bow, **k): aw(W, t, bow=bow, burst=1, **k)
def strm(end, r1=1.1, wob=0., t=0.):
    L = []
    for i in range(33): u = i/32; g = (300**(1-u)-1)/299; p = mix(end, GC, g); d = 1640*g; L.append((add(p, (.07*d*sin(5*u+t*.7), 0, .16*d*sin(pi*u)+.02*d*sin(9*u+t))), lp(r1, 52, g**.9)))
    return L
def bits(W, t, c, k, n=16, r=3., seed=0):
    """broken stone leaves the ground around him"""
    for i in range(n): a = i*2.4+seed; q = r*(.45+.55*((i*7) % 10)/10); s = .07+.16*((i*3) % 7)/7; bx, by = cos(a+t*.12)*q, sin(a+t*.12)*q; bx += (0 if by > .2 or abs(bx) > 1.5 else (1.5-abs(bx))*(1 if bx > 0 else -1)); W.boulder(i, (c[0]+bx, c[1]+by, .05+k*(.35+1.9*((i*5) % 9)/9)+.05*sin(t*1.7+i)), s, (t*.5*k+i, t*.3*k+i*2, i))
def f(W, t, u):
    g = ss(t, .5, 2.8); pw(W, t, 1-.5*ss(t, 1, 3.4)); W.body('Veil', (DB[0], DB[1], .18), 78, -90); W.aura(0, dim=.35*g, core=(DB[0], DB[1], .4), gaura=.75*g*(1+.12*sin(t*9)), gcore=GC, ggrow=.45+.55*g, gblk=150.); W.light((DB[0]-1.2, DB[1]-2.4, 1.6), 60+90*g); W.glowl((DB[0]+1.5, DB[1]+6, 5), 900*g)
q = new('9H', 4, lambda t: (keys((0, (-1.5, -20.3, .42)), (4, (-1.8, -19.5, .36)))(t), keys((0, (-2.2, -14, .85)), (1.2, (-2.1, -14, 1.2)), (3.2, (-1.5, -14, 2.0)))(t), keys((0, 24.), (4, 22.))(t), 0), {'Veil': [(0, 0, 0, 0, 'dead')]}, [], [(0, 'chainsgiant'), (.6, 'stonemove'), (1, 'rise')], f, 'He lies dead. Behind him the first god begins to burn'); q['aura'] = 1
def f(W, t, u):
    h = 1.55; k = ss(t, .25, h)**1.4; e = max(0, t-h); pw(W, t, .5-.2*ss(t, 0, 2)); W.body('Veil', (DB[0], DB[1], .18+.05*ss(e, .1, .8)), 78, -90); c = (DB[0], DB[1], .45); bits(W, t, DB, .5*ss(e, 0, 1)); W.aura(1.1*ss(e, 0, .35), dim=.35+.2*k, core=c, coreP=2.2*exp(-e*2.2) if e > 0 else 0, cover=.8*ss(e, 0, .3), low=1.6, rays=.3+.3*k, hitE=t-h, hitK=.6, bolts=.7*ss(e, 0, .2), boltR=3.6, emb=.6*ss(e, 0, .5), gaura=.7, gcore=GC, gblk=150., stream=strm(c, 1.5, 0, t), streamK=.9, strmT=k*1.02, calm=.5, ringK=2.2*exp(-e*2.6)*(e > 0), ringR=1+16*(1-exp(-e*1.6)), feet=(DB[0], DB[1], .05), flash=.55*exp(-e*9)*(e > 0)); W.glowl(add(c, (0, -1, 1.2)), 900*ss(e, 0, .1)*(.55+.45*exp(-e*3)), (DB[0]+2, DB[1]+9, 7), 1400*k); W.shake = .07*exp(-e*4)*(e > 0)
q = new('9I', 3.4, lambda t: (keys((0, (.6, -24.2, 1.5)), (3.4, (.1, -23.2, 1.3)))(t), keys((0, (-.8, -10, 3.2)), (1.55, (-1.6, -14, 1.6)), (3.4, (-1.9, -15, 1.4)))(t), keys((0, 22.), (3.4, 26.))(t), 0), {'Veil': [(0, 0, 0, 0, 'dead')], **CR}, [(.5, 'Bram', 'Down! Get down!')], [(0, 'waterrise'), (1.5, 'slam'), (1.55, 'burst')], f, 'The aura leaves the god and crosses the valley into him'); q['aura'] = 1
def f(W, t, u):
    k = ss(t, .3, 4.2); z = lp(.2, 1.75, k)+.04*sin(t*2.1); pw(W, t, .3); W.body('Veil', (DB[0], DB[1], z), 78+18*k, lp(-90, -72, k), 5*sin(t*1.3)); c = (DB[0], DB[1], z+.1); bits(W, t, DB, ss(t, .2, 3.6)); W.aura(dim=.58, k=1.1+.25*sin(t*7)*.3, core=c, coreP=.25+.35*max(0, sin(t*2*pi*1.05))**8, bolts=.35+.4*k, boltR=2.6, emb=.4+.5*k, rays=.3, cover=.35+.25*k, low=2.2, gaura=.55, gcore=GC, gblk=150., stream=strm(c, 1.6, 0, t), streamK=.7, strmT=1.05, calm=.1, feet=(DB[0], DB[1], .05)); W.glowl(add(c, (-.4, -1.1, -.9)), 420, add(c, (.6, 1.4, .9)), 520); W.gold(ss(t, 1, 4)); W.light(add(c, (-2.4, -2.8, 1.8)), 110)
def lift(t): z = lp(.2, 1.75, ss(t, .3, 4.2)); a = radians(lp(-108, -72, ss(t, 0, 4.6)*.6+.4*t/4.6)); r = lp(3.5, 3.9, u_(t, 4.6)); return (DB[0]+cos(a)*r, DB[1]+sin(a)*r, lp(.35, 1.0, ss(t, 0, 4.6))), (DB[0], DB[1], lp(.55, 1.95, ss(t, .3, 4.2))), 25, 2.5*sin(t*.7)
def u_(t, d): return min(1, max(0, t/d))
q = new('9J', 4.6, lift, {'Veil': [(0, 0, 0, 0, 'dead'), (1, 0, 0, 0, 'limp')]}, [(2.4, 'Yuna', 'His heart. I can hear it from here.')], [(0, 'rise'), (.4, 'heart'), (1, 'waterrise')], f, 'It wraps him and lifts him. The stones around him leave the floor'); q['aura'] = 1
HC = (DB[0], DB[1], 1.95); BT1, BT2 = 2.55, 2.95
def ch(t): return lp(0, 1, .75*u_(t-.7, 4.3)+.25*ss(t, .7, 5))
def f(W, t, u):
    k = ch(t); up = ss(t, 0, 3.6); done = ss(t, 5., 5.5); pw(W, t, .3); A = {}
    for n in ('Veil', 'Warden'): W.body(n, HC, 20-20*up*.6, lp(-34, -4, up), 0)
    W.change(k if t < 5.1 else 1.4); c = CH_star(W); W.seams(1.3*ss(t, 3.2, 5.2)*(1-.25*sin(t*17)*.4)); bits(W, t, DB, 1+.5*done, 18, 3.4); b1, b2 = exp(-abs(t-BT1)*9), exp(-abs(t-BT2)*9); W.bands(1+.9*(1-ss(t, BT1-.5, BT1)**2)); hit = exp(-max(0, t-5.2)*3)*(t > 5.2)
    W.aura(dim=.62, k=1.15+.25*done+.6*hit, core=c, coreP=(.12+.12*b1+.12*b2) if t < 5 else .95+1.6*hit, cover=lp(.55, .80, ss(t, .3, 2))*(1-.86*ss(t, 4.9, 5.7)), low=3.2, change=1.*(t < 5.3), gaura=.45*(1-.6*done), gcore=GC, gblk=150., stream=strm(c, 1.8, 0, t), streamK=.55*(1-done), strmT=1.05, closeup=0, grow=1+.35*done, bolts=.45+.5*ss(t, .5, 4.5)+.9*hit, boltR=2.4+2*hit, boltUp=.55, emb=.7+.8*done, rays=.35+.5*done+.7*hit, hitE=t-5.2, hitK=.8, ink=1, feet=(DB[0], DB[1], .05), flash=.35*hit*hit+.10*(b1+b2)); W.glowl(add(HC, (-.9, -1.5, -1+2*k)), 330+500*hit, add(HC, (1.1, 1.3, .8)), 620+500*hit); W.light(add(HC, (-1.7, -2.6, 1.4)), 50+25*done); W.shake = .018*(b1+b2)+.05*hit
def ck4(t):
    k = ch(t); z = lp(-.95, .46, ss(k, .02, .95)); q = ss(t, 5.05, 6.6); a = radians(lp(lp(-118, -84, ss(t, 0, 5.2)), -90, q)); r = lp(lp(2.5, 2.05, k), 4.6, q); return add(HC, (cos(a)*r, sin(a)*r, lp(z*.9-.12, -.95, q))), add(HC, (0, 0, lp(z*.92, .12, q))), lp(27, 24, q), lp(-5, 0, ss(t, 0, 5))
q = new('9K', 7, ck4, {'Veil': [(0, 0, 0, 0, 'limp'), (3, 0, 0, 0, 'risen')], 'Warden': [(0, 0, 0, 0, 'limp'), (3, 0, 0, 0, 'risen'), (4.9, 0, 0, 0, 'risen'), (5.5, 0, 0, 0, 'power')]}, [], [(0, 'waterrise'), (.7, 'rise'), (BT1, 'clang'), (BT2, 'clang'), (4.4, 'breathbig'), (5.15, 'slam')], f, 'The aura covers him. Boots, iron, cloth, hood: it changes him slowly, from the ground up'); q['aura'] = 1
def CH_star(W): return tuple(W.starpos())
def f(W, t, u):
    e = max(0, t-.35); z = 2+240*max(0, t-.5)**2; p = (DB[0], DB[1], z); pw(W, t, .25); W.body('Warden', p, 0, 0); W.star(1); W.aura(1.5, dim=.5, core=add(p, (0, -.3, .3)), coreP=1.6, cover=.5, low=8, grow=2.4, flowv=(0, 0, -1), gaura=.4, gcore=GC, gblk=150., beam=1.35*ss(t, .1, .4)*(1-ss(t, 1.5, 2.2)), beamw=2.2, feet=(DB[0], DB[1], .05), ringK=2.*exp(-e*1.5)*(e > 0), ringR=2+46*(1-exp(-e*1.3)), flash=.35*exp(-abs(t-.4)*8), calm=1., rays=.9, bolts=1.4*(1-ss(t, .9, 1.5)), boltR=9, hitE=t-.35, hitK=1.8, hitP=(DB[0], DB[1], .3)); W.glowl((DB[0], DB[1]-1, 4), 6000*ss(t, .1, .4)); W.shake = .16*exp(-e*2)*(e > 0)
q = new('9N', 2.4, lambda t: (keys((0, (3.4, -28.2, 1.3)), (2.4, (3.1, -29.6, 1.5)))(t), keys((0, (-1.4, -15, 4.5)), (2.4, (-1.2, -15, 9.)))(t), 20, 0), {'Warden': [(0, 0, 0, 0, 'power'), (.5, 0, 0, 0, 'fly')], **CR}, [], [(.3, 'slam'), (.35, 'whoosh')], f, 'It goes off like a pillar, up through the hanging ocean. He goes with it'); q['aura'] = 1
LP = (-2.1, -16.6); LT = 1.15
def f(W, t, u):
    e = t-LT; kf = max(0, -e/LT); DV = (20, 92, 44); p = (LP[0]+DV[0]*kf, LP[1]+DV[1]*kf, DV[2]*kf); pw(W, t, .25); st_ = ss(e, 1.5, 3.1); W.fly('Warden', p, 46*(1-ss(e, 2.1, 3.0)), 0 if e > 0 else 28); W.star(1); c = CH_star(W); E_ = max(0, e); W.crater((LP[0], LP[1], 0), e, .55, .0); hit = exp(-E_*3)*(e > 0)
    for i in range(20):
        a = i*2.4; a = a if sin(a) > -.35 else -a; v = 2.2+3.4*((i*7) % 10)/10; r = .9+v*E_*.9; s = .10+.26*((i*3) % 8)/8; zz = max(s*.35, (4.2+4*((i*5) % 9)/9)*E_-4.9*E_*E_); W.boulder(i, (LP[0]+cos(a)*r, LP[1]+sin(a)*r, zz), s, (i+E_*5, i*2+E_*3, i)) if e > 0 else 0
    W.seams(1.6*hit+.55*(1+.3*sin(t*13))*(e > 0)); W.aura(dim=.55, k=1.6 if e < 0 else .85+1.1*hit+.45*st_, core=c, coreP=2.2 if e < 0 else .55+2.4*hit+.25*st_, cover=.55 if e < 0 else .10+.7*hit, low=9 if e < 0 else 2.6+1.4*st_, grow=2.4 if e < 0 else 1.1+.9*hit+.7*st_, flowv=DV if e < 0 else (0, 0, 1), calm=1.2 if e < 0 else 1.1*hit, cracks=(e > 0)*(.95*exp(-E_*.55)+.25), crackL=9*(1-exp(-E_*4.5)), bolts=.5 if e < 0 else 1.6*exp(-E_*2.2)+.55+.35*st_, boltR=2.2 if e < 0 else 4.6, emb=0 if e < 0 else .7+.9*st_, rays=.8 if e < 0 else .35+.8*hit+.45*st_, hitE=e, hitK=1.5, hitP=(LP[0], LP[1], .15), ink=1, feet=(LP[0], LP[1], .04), ringK=2.6*exp(-E_*1.7)*(e > 0), ringR=1+26*(1-exp(-E_*1.5)), gaura=.35, gcore=GC, gblk=150., flash=.40*exp(-E_*13)*(e > 0), beam=.9*exp(-E_*4)*(e > 0), beamw=.8); W.glowl((LP[0], LP[1]-1.4, .8), 40+380*hit+40*st_, (LP[0]+.6, LP[1]+1.7, 2.6), 150+900*hit+420*ss(e, .2, 1)); W.light((LP[0]-2.2, LP[1]-2.8, 2.4), 55*ss(e, 0, .4)); W.shake = .13*exp(-E_*3.2)*(e > 0)+.012*(e < 0)
def fallp(t): k = max(0, 1-t/LT); return (LP[0]+20*k, LP[1]+92*k, .9+44*k)
q = new('9L', 5.4, lambda t: (keys((0, (-1.3, -21.6, .5)), (LT, (-1.25, -20.7, .95)), (LT+.5, (-1.35, -20.5, .92)), (LT+2.4, (-1.7, -20.0, .80)), (5.4, (-2.1, -19.6, .45)))(t), add(fallp(t), (0, 0, .15 if t < LT else -.30+.65*ss(t, LT+2.2, 5))), keys((0, 34.), (LT*.8, 27.), (LT, 23.), (5.4, 24.))(t), 1.5*sin(t*2)+7*exp(-max(0, t-LT)*4)*(t > LT)*cos(t*30)), {'Warden': [(0, 0, 0, 0, 'drop'), (LT, 0, 0, 0, 'drop'), (LT+.07, 0, 0, 0, 'fist'), (LT+1.25, 0, 0, 0, 'fist'), (LT+1.95, 0, 0, 0, 'firm'), (LT+2.15, 0, 0, 0, 'firm'), (LT+3.0, 0, 0, 0, 'power')]}, [], [(0, 'whoosh'), (.5, 'whoosh'), (LT, 'slam'), (LT+.02, 'crash'), (LT+.1, 'burst'), (LT+.6, 'chainfall')], f, 'He comes down like a falling star. The floor breaks under his fist'); q['aura'] = 1
# ================================================================ the story beats that nobody could follow
def Qs(i): return next(q for q in SH if q['id'] == i)
def say(i, *L):
    """lines in clip seconds. VO is Veil telling the story: heard, lips closed"""
    q = Qs(i); q['say'] = list(L); q['say0'] = [(s+q.get('in', 0), w, l) for s, w, l in L]
def length(i, d): q = Qs(i); q.setdefault('src', q['d']); q['d'] = d
# ---- 1: he holds the bus with his own hands, close, and the arena is full
def busy(t): return lp(.62, 1.46, ss(t, .2, 1.5)) if t < 1.6 else 1.46
def f(W, t, u):
    z = busy(t); W.set('bus', (.4, 0, z+.012*sin(t*31)), (1.4*sin(t*1.7), 1.6*sin(t*1.1), 0)); W.score(cnt(-1, 6.6, 2000, 9000)(t)); W.rain(t); W.put('drone0', (-3.4+t*.35, -3.2, 3.6+.1*sin(t*2)), (0, 0, 150)); W.put('drone1', (4.6, 2-t*.3, 5), (0, 0, -60)); W.shake = .012*exp(-abs(t-1.4)*3); W.light((-1.6, -3.4, .7), 90); W.light((0, -.9, .5), 14, True)
q = new('1A', 5.6, lambda t: (keys((0, (1.5, -3.3, .42)), (2.4, (.9, -3.9, .5)), (5.6, (-3.6, -8.6, 1.9)))(t), keys((0, (.1, 0, 1.45)), (2.4, (.1, 0, 1.6)), (5.6, (.6, 1, 2.1)))(t), keys((0, 21.), (2.4, 19.), (5.6, 20.))(t), 2*sin(t*.8)), {'Teen': [(0, 0, 0, 0, 'strain'), (.4, 0, 0, 0, 'strain'), (1.5, 0, 0, 0, 'armsup')]}, [], [(0, 'crowd'), (0, 'busgroan'), (1.5, 'cheer')], f, 'A boy lifts a city bus over his head', 'stadium')
def f(W, t, u): z = 1.46-.42*exp(-abs(t-1.35)*6); W.set('bus', (.4, 0, z), (2*sin(t*2), 2.2*sin(t*1.3), 0)); W.score('11,400 KG'); W.rain(t); W.shake = .03*exp(-abs(t-1.35)*5); W.light((-1.8, -3.2, 1.1), 90)
q = new('1C', 5.1, lambda t: (keys((0, (-2.6, -4.2, .5)), (5.1, (-1.5, -3.6, .45)))(t), (.1, 0, 1.55), 21, -3), {'Teen': [(0, 0, 0, 0, 'armsup'), (1.1, 0, 0, 0, 'strain'), (1.7, 0, 0, 0, 'armsup'), (3, 0, 0, 0, 'onehand')]}, [], [(0, 'crowd'), (1.2, 'drop'), (1.35, 'thud'), (2.2, 'cheer')], f, 'It slips. Then he holds it with one hand', 'stadium')
say('1A', (.4, 'Judge', 'Nine thousand kilos!'), (2.6, 'VO', 'In my city, everybody can lift something.'))
say('1C', (.2, 'Judge', 'Eleven thousand, four hundred!'), (2.9, 'VO', 'Your number is your life.'))
say('1D', (.5, 'Judge', 'Okay. Follow that. Next!'), (3.2, 'VO', 'This is me. This is what I can lift.'))
say('1E', (1.8, 'VO', 'One broken link from an old chain.'))
say('1F', (.7, 'VO', 'Zero point nine kilos.'))
say('1H', (.6, 'VO', 'So I took the job nobody wants.'), (3.2, 'VO', 'I became a carrier.'))
# ---- 2: the tap, the job, the hook, the link. Each one is shown and said
say('2A', (1, 'Mira', 'You sleep like a broken chair.')); say('2B', (.8, 'Mira', 'Two million people watched you drop it.'))
say('2C', (1.6, 'Veil', 'Two million and one.'), (3.4, 'Mira', "I didn't laugh."))
say('2D', (.5, 'VO', 'My sister. Mira.'), (2.4, 'Mira', 'No water again. Whole building.'))
say('2E', (.5, 'Mira', 'This is our last glass.'), (3, 'Mira', 'It goes in your bottle. You work.'))
def f(W, t, u): kt(W, t); W.hold('alert', 'Veil', 'r', (-6, 0, 6), 1.55, (0, -.14, .20)); W.crain(t); p = PROPLOC(W); W.light(add(p, (0, .5, .1)), 3)
def PROPLOC(W): return tuple(W.hand('Veil', 'r'))
q = new('2K', 5.4, lambda t: (AL[0], AL[1], 50, 0), {'Veil': [(0, -.9, .35, 0, 'phone')], 'Mira': [(0, .15, .75, -20, 'relaxed')]}, [], [(.1, 'buzz'), (2.6, 'buzz')], f, 'His phone: HALDEN DEEPWELL. CARRIER NEEDED. 40 MIN', 'kitchen')
AL = [(0, 0, 0), (0, 0, 1)]
SH.remove(q); after('2E', q)
say('2K', (.4, 'Veil', 'Deepwell. They need a carrier.'), (2.6, 'Mira', 'Say yes. We need water money.'))
def f(W, t, u): ks(W, t); W.put('box', (.12, -.14, 1.3 if t < 3.6 else max(1.115, 1.3-(t-3.6)**2*4.9)), (0, 4*sin(t*3) if t < 3.6 else 5*exp(-max(0, t-3.8)*9)*cos(t*40), 0))
say('2F', (.3, 'Mira', 'And take your lunch.'), (2.5, 'Veil', 'The hook. It broke.'))
say('2G', (.5, 'Mira', 'Then use your link.'), (2, 'Veil', "It's too weak. You saw the video."), (4.4, 'Mira', 'Give me the link.'), (7, 'Veil', "It doesn't hold anything."))
say('2J', (.2, 'VO', 'Two taps means: are you there?'), (3.6, 'VO', "One long scrape means: I'm here."))
# ---- 3: who they are and what a carrier does
length('3A', 13.4); say('3A', (.4, 'VO', 'Six of us. Tess leads. Bram lifts. Ines flies the drones.'), (4.6, 'VO', 'Yuna keeps us breathing. Kit goes first.'), (7.6, 'VO', 'I carry the ropes. I hold the line.'), (10.2, 'Tess', 'Something is blocking the deep intake. We clear it. We come home.'))
Qs('3A')['cuts'] = [(1.6, 2.7, 'Tess', 20, 1.5, 42), (2.7, 3.6, 'Bram', 16, 1.6, 42), (3.6, 4.6, 'Ines', -14, 1.6, 42), (4.6, 5.9, 'Yuna', 14, 1.6, 42), (5.9, 7.4, 'Kit', -14, 1.6, 42), (7.4, 10., 'Veil', -18, 1.6, 42), (11.2, 13.4, 'Tess', 20, 1.5, 42)]
# ---- 5 and 6: no more silent stretches
say('4F', (.6, 'VO', 'Water does not fall up. That day it did.'), (3.4, 'Kit', 'Veil? You okay?'))
say('5B', (.6, 'Bram', 'Move! Move, move, move!'), (3, 'VO', 'They had lived down there for a hundred years.'))
say('5E', (.4, 'Bram', 'Winches are gone!'), (2.4, 'Tess', 'Hold on to something!'))
say('6B', (.3, 'VO', 'A carrier has one job.')); say('6D', (.4, 'Kit', 'Veil! Are you there?'))
say('6E', (.8, 'VO', "Two pulls. He is asking: are you there?"), (4.4, 'VO', "One long pull. I'm here."))
say('6I', (.4, 'VO', 'I hung my lunch on an old iron loop.'), (3, 'VO', 'My link touched it. And the whole well felt it.'))
# ---- 7: the roof breaks by chance, and the first god is behind it
Qs('7A').update(do=lambda W, t, u: (d7(W, t, 0, fl=.8), setattr(W, 'brk', t-.9), setattr(W, 'shake', .05*ss(t, .6, 2)*(1-.6*ss(t, 7, 9.5))), W.pour(t-1.6, (0, -8), (19, 10), 27, 26, (.3, 2.2), seed=5, gap=.22)), d=10.4, src=11, **{'in': .2})
say('7A', (.6, 'Tess', 'The roof! Back! Get back!'), (4.6, 'VO', 'Then the roof came down.'), (7.4, 'Ines', "That isn't rock behind there."))
Qs('7A')['cuts'] = [(3.2, 4.4, 'Kit', 22, 1.8, 40)]
# ---- 8: why he runs for the lunch box, and why he does not let go
say('8B', (.8, 'Tess', 'Down is sideways! Grab something!'), (3.6, 'Kit', 'I got you! I got you!'))
say('8C', (.3, 'VO', 'Everything was falling. Everything. Except my lunch.')); length('8C', 6.2)
say('8D', (.2, 'VO', 'The box hung on my link. My link hung on the chain.'), (3.6, 'VO', 'Near the link, down was still down.'), (6.1, 'Veil', "It's the link! It holds the floor!")); length('8D', 8.6)
say('8E', (.4, 'Tess', 'The lift! Go! Go!'), (2.8, 'VO', 'Someone had to stay and hold it.'))
say('8I', (.3, 'VO', 'Six go down. Six come back.'), (3, 'VO', 'I counted five in the lift. Good enough.'))
# the rocks: many, heavy, by chance, and they bury him
def h8r(W, t, T, n=26, s=(.5, 2.6)): h8(W, t, 60); W.pour(T, (DB[0]-.3, DB[1]), (5, 4), 30, n, s, seed=9, gap=.16)
Qs('8G')['do'] = lambda W, t, u: (h8(W, t, 60), [W.boulder(i, ((sin(i*2.4)*(9-5*ss(t, 0, 8))+DB[0]), DB[1]+cos(i*1.9)*(8-4*ss(t, 0, 8)), 15+(i*7 % 13)*1.4-3*ss(t, 3, 9)), .7+2.2*((i*5) % 7)/7, (t*.4+i, t*.3+i*2, i)) for i in range(26)], setattr(W, 'shake', .02))
Qs('8H')['do'] = lambda W, t, u: (h8(W, t, 60, ch=ss(t, .4, 3.4)-.03*exp(-max(0, t-3.4)*2)*(t > 3.4)*sin((t-3.4)*18)), [W.boulder(i, ((sin(i*2.4)*4+DB[0]), DB[1]+cos(i*1.9)*4, 13+(i*7 % 13)*1.4), .7+2.2*((i*5) % 7)/7, (t*.4+i, t*.3+i*2, i)) for i in range(26)])
def f(W, t, u):
    h8(W, t, 60); e = t-.5; W.pour(e, (DB[0]-.2, DB[1]), (4.4, 3.6), 24, 26, (.5, 2.7), seed=9, gap=.15); W.shake = .05*ss(e, 1.5, 2.2)*exp(-max(0, e-4.6)*1.4)+.02; k = ss(t, 2.35, 2.75)
    if t > 2.35: W.body('Veil', (DB[0], DB[1], lp(.62, .18, k)), 78, -90*k)
q = new('8J', 6.6, lambda t: (keys((0, (3.6, -23.6, .9)), (2.4, (2.6, -22.6, .75)), (6.6, (.4, -20.6, .5)))(t), keys((0, (-2.8, -17, 7)), (1.7, (-2.6, -17, 2.2)), (6.6, (-2.4, -16.8, .4)))(t), keys((0, 20.), (6.6, 27.))(t), 2*sin(t*3)), {'Veil': [(0, VX, VY, -90, 'press'), (2.3, VX, VY, -90, 'press'), (2.36, 0, 0, 0, 'dead')]}, [(.3, 'Tess', 'Veil! Let go!'), (5.2, 'Kit', 'No.')], [(0, 'columnfall'), (1.5, 'columnfall'), (2.2, 'hit'), (2.3, 'slam'), (2.6, 'crash'), (3, 'crash'), (3.3, 'thud'), (3.9, 'crash'), (4.4, 'thud')], f, 'The whole sky of stone comes down on him')
# ---- 9: he lies dead among the stones
def dead(W, t, **k): h9(W, t, bow=1, **k); W.body('Veil', (DB[0], DB[1], .18), 78, -90); W.put('link', (DB[0]-1.05, DB[1]-.66, .06), (84, 0, 30)); W.put('box', (-.6, -18.5, .32), (0, 66, 30), .8); rest(W)
def rest(W, n=15):
    for i in range(n): a = i*2.4; r = 1.25+1.9*((i*7) % 10)/10; s = .16+.75*((i*3) % 8)/8; W.boulder(i, (DB[0]+cos(a)*(r+.5)*1.25, DB[1]+.5+abs(sin(a))*r*.9 if sin(a) > -.35 else DB[1]-1.7-.5*((i*3) % 5)/5, s*.33), s if sin(a) > -.35 else .2, (i, i*2, i*3))
SD = {'Veil': [(0, 0, 0, 0, 'dead')]}
q = new('9A', 5.6, lambda t: (keys((0, (1.6, -21.6, 1.7)), (5.6, (-.5, -19.9, .8)))(t), keys((0, (-2.2, -16.8, .4)), (5.6, (-2.6, -16.9, .25)))(t), keys((0, 25.), (5.6, 31.))(t), 0), SD, [(.6, 'Kit', 'Veil?'), (2.8, 'Kit', 'Veil!')], [(0, 'dripslow'), (1.2, 'thud')], lambda W, t, u: (dead(W, t), W.light((-1.2, -19.4, 2.6), 110)), 'Stones. Dripping water. He does not move')
YK = {'Yuna': [(0, 3, -20, -60, 'run'), (1.5, -2.55, -17.75, 180, 'pulse')], 'Tess': [(0, 2, -21.4, -60, 'walk'), (3, -.6, -18.6, -50, 'relaxed')]}
q = new('9B', 8, lambda t: (keys((0, (-3.6, -20.6, 1.1)), (8, (-3.3, -19.9, .95)))(t), (-2.3, -17.2, .62), keys((0, 27.), (8, 32.))(t), 0), {**SD, **YK}, [(1.6, 'Tess', 'Is he breathing?'), (3.6, 'Yuna', 'No.'), (5.2, 'Tess', 'Then make him!')], [(0, 'run'), (2, 'dripslow')], lambda W, t, u: (dead(W, t), W.light((-3.6, -19.4, 2.4), 110)), 'Yuna finds no heartbeat'); q['cuts'] = [(3.3, 5., 'Yuna', 30, 1.5, 42, .3)]
CW9 = {'Yuna': [(0, -3.2, -17.9, 185, 'down')], 'Tess': [(0, -.4, -18.4, 140, 'down')], 'Bram': [(0, .9, -17.6, 110, 'down')], 'Ines': [(0, .8, -19, 130, 'down')]}
q = new('9C', 12.4, lambda t: (keys((0, (-3.9, -20.2, .8)), (12.4, (-3.4, -19.6, .62)))(t), keys((0, (-1.9, -17.3, .62)), (12.4, (-1.9, -17.2, .45)))(t), keys((0, 27.), (12.4, 32.))(t), 0), {**SD, **CW9, 'Kit': [(0, .6, -19.4, 120, 'walk'), (1.8, -1.75, -17.85, 180, 'tapdown')]}, [(3.6, 'Kit', 'Two taps. Are you there?'), (6.4, 'Yuna', 'Kit. Stop.'), (9.6, 'Kit', 'Answer me.')], [(2.6, 'taplow'), (3.05, 'taplow'), (8.6, 'taplow'), (9.05, 'taplow')], lambda W, t, u: (dead(W, t), W.light((-3.4, -19.6, 2.2), 110)), 'Tap tap. He waits. Tap tap'); q['cuts'] = [(3.4, 5.6, 'Kit', 34, 1.4, 42, .3), (6.2, 7.8, 'Yuna', -30, 1.5, 42, .3), (9.4, 11., 'Kit', 40, 1.35, 44, .3)]
def f(W, t, u): dead(W, t); W.gold(ss(t, 2.4, 6.2)); h = (DB[0]-1.05, DB[1]-.66, .1); W.one((h[0], h[1], .1+.10*max(0, t-.8)**1.5)); W.light(add(h, (0, -.6, .4)), 10*ss(t, 1.5, 4), True); W.aura(.35*ss(t, 3, 6.4), core=(DB[0], DB[1], .3), low=1.4, calm=-.3, dim=.2*ss(t, 3, 6)); W.light((-1.6, -19, 2), 70)
q = new('9D', 6.6, lambda t: (keys((0, (-3.3, -18.9, .32)), (6.6, (-2.6, -19.3, .55)))(t), keys((0, (-3.3, -17.3, .2)), (6.6, (-2.5, -16.9, .4)))(t), keys((0, 46.), (6.6, 30.))(t), 0), SD, [(1.4, 'VO', 'I was dead for four minutes.'), (4, 'VO', 'Then something remembered my name.')], [(.8, 'rev'), (2.4, 'stitch')], f, 'A drop rises. The thread his sister sewed begins to burn'); q['aura'] = 1
say('9H', (1.1, 'VO', 'The first god had kept something for me.'))
say('9I', (1.5, 'Bram', 'Down! Get down!')); say('9J', (.5, 'VO', 'It was mine. My own power. It wanted to come home.')); say('9N', (.9, 'Kit', 'Where is he?!')); say('9L', (3.3, 'Yuna', 'That is not a carrier.'))
# ================================================================ 11: he flies. No swinging. Moves from SKYBREAK: launch, chase, roll, break through
def spline(*K):
    """smooth path through (second, point): speed never stops at a key"""
    T = [k[0] for k in K]; P = [k[1] for k in K]; n = len(K)
    def f(t):
        t = min(T[-1], max(T[0], t)); i = max(0, min(n-2, next((j for j in range(n-1) if t <= T[j+1]), n-2))); h = T[i+1]-T[i]; u = (t-T[i])/h
        def tan(j): a, b = max(0, j-1), min(n-1, j+1); return tuple((y-x)/(T[b]-T[a]) for x, y in zip(P[a], P[b]))
        m0, m1 = tan(i), tan(i+1); a = 2*u**3-3*u*u+1; b = u**3-2*u*u+u; c = -2*u**3+3*u*u; d = u**3-u*u; return tuple(a*p+b*h*q+c*r+d*h*s for p, q, r, s in zip(P[i], m0, P[i+1], m1))
    return f
def vel(P, t, e=.04): a, b = P(t-e), P(t+e); return tuple((y-x)/(2*e) for x, y in zip(a, b))
def nrm(v): l = sum(x*x for x in v)**.5+1e-9; return tuple(x/l for x in v)
def crs(a, b): return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def fr3(P, t): f = nrm(vel(P, t)); r = nrm(crs(f, (0, 0, 1))); return f, r, crs(r, f)
def off(P, t, back, side, up): f, r, u = fr3(P, t); p = P(t); return tuple(p[i]-f[i]*back+r[i]*side+u[i]*up for i in range(3))
def fl_(W, t, P, bank=0., k=1., near=7., **kw):
    kw = {**dict(bolts=.35, boltR=2.2, boltUp=1, rays=.35), **kw}
    """Veil flies along P: hood first, face down, aura torn back along the way he came"""
    f, r, u = fr3(P, t); W.flyv('Warden', P(t), f, bank); W.star(1); c = CH_star(W); W.aura(**{**dict(k=.95*k, dim=.12, core=c, coreP=.5, cover=.10, low=4, grow=1.05, calm=1.5, flowv=tuple(-x for x in f)), **kw}); p = P(t); W.glowl(tuple(p[i]-f[i]*1.6+u[i]*1.3 for i in range(3)), 420, tuple(p[i]+r[i]*2.2+u[i]*.4 for i in range(3)), 520); W.light(tuple(p[i]-r[i]*2.4+u[i]*2.-f[i]*1.5 for i in range(3)), 700)
LL = (-1.2, -15.2)
CB4 = lambda t: ((9+3*sin(t*1.3), 34+22*(1-exp(-t*1.2)), 11+1.5*sin(t*2)), (30+8*sin(t*2), 30, 40+14*sin(t*1.7)))
PA = spline((0, (LL[0], LL[1], 1)), (1.0, (LL[0], LL[1], 1.02)), (1.35, (0, -8, 5)), (2.2, (4, 14, 15)), (3.4, (8.6, 40, 15.5)), (4.8, (10.5, 52, 13)))
def f(W, t, u):
    ft(W, t, bow=.3); cr(W, *CB4(t*.5)); e = t-1.05
    if e < 0: W.fly('Warden', (LL[0], LL[1], 0), 178, 0); W.star(1); W.aura(.8+.9*ss(t, .3, 1), core=CH_star(W), coreP=0, low=3.2, dim=.3, calm=.4+ss(t, .4, 1), feet=(LL[0], LL[1], .05)); W.glowl((LL[0], LL[1]-1.4, 1.6), 260+500*ss(t, .4, 1), (LL[0]+1, LL[1]+1.6, 1), 500)
    else: fl_(W, t, PA, 20*sin(t*2), 1.15, feet=(LL[0], LL[1], .05), ringK=2.2*exp(-e*2.2), ringR=1+22*(1-exp(-e*1.8)), hitE=e, hitP=(LL[0], LL[1], .2), hitK=1.2, rays=.5, flash=.3*exp(-e*10), beam=.6*exp(-e*5), beamw=.7)
    W.crater((LL[0], LL[1], 0), e, .8, .5*exp(-max(0, e))); W.shake = .10*exp(-max(0, e)*3)*(e > 0)+.008
def cam11(t):
    p = keys((0, (-3.4, -19.6, .7)), (1.0, (-3.2, -19.4, .6)), (1.5, (-2.4, -18.4, 1.6)))(t); g = keys((0, (LL[0], LL[1], 1.2)), (1.0, (LL[0], LL[1], 1.3)), (1.5, (0, -6, 6)))(t); k = ss(t, 1.25, 1.9); tt = max(1.4, t); return mix(p, off(PA, tt, 3.4, 1.2*sin(t), 1.1), k), mix(g, off(PA, tt, -4, 0, .3), k), lp(24, 20, k), 9*sin(t*2)*k
q = new('11C', 4.6, cam11, {**RC, 'Warden': [(0, 0, 0, 0, 'hero'), (.5, 0, 0, 0, 'fist'), (1.0, 0, 0, 0, 'fist'), (1.16, 0, 0, 0, 'fly')]}, [(.1, 'Kit', 'They are falling! Veil!'), (2.6, 'Kit', 'He can fly?!')], [(.4, 'rise'), (1.05, 'slam'), (1.1, 'whoosh'), (1.3, 'burst')], f, 'He bends his knees. The floor breaks. He flies'); q['aura'] = 1
def hold_(t): c, r = CB4(2.4+t*.4); k = ss(t, 1.7, 3.2); return add(c, (0, 0, -.6*k)), tuple(x*(1-k) for x in r)
def f(W, t, u):
    c, r = hold_(t); ft(W, t, bow=.3); cr(W, c, r); k = ss(t, .9, 1.7); p = mix(add(c, (-9, -16, 3)), add(c, (-2.9, -1.2, .9)), k); W.body('Warden', p, lp(120, 96, k), lp(48, 6, k)); W.star(1); W.aura(1.1, core=CH_star(W), coreP=.7, cover=.10, low=lp(5, 3, k), calm=1.2-.8*k, grow=1., flowv=mix((-9, -14, 2.5), (0, 0, 1), k), dim=.1, flash=.25*exp(-abs(t-1.7)*9)); W.glowl(add(p, (-1.2, -1.4, .6)), 380, add(p, (.6, -1.4, 1.4)), 420); W.light(add(c, (-1.2, -3.2, 2.4)), 260); W.shake = .06*exp(-abs(t-1.7)*7)
q = new('11E', 5.4, lambda t: (add(hold_(t)[0], keys((0, (3.4, -5.2, 2.5)), (5.4, (1.2, -5.6, 2.0)))(t)), add(hold_(t)[0], keys((0, (-1.8, 0, 1.3)), (5.4, (-1.3, 0, 1.3)))(t)), 25, 5*sin(t*1.3)*(1-ss(t, 1.7, 3))), {**RC, 'Warden': [(0, 0, 0, 0, 'fly'), (.9, 0, 0, 0, 'fly'), (1.6, 0, 0, 0, 'catch')]}, [(.2, 'Yuna', "We're falling! We're falling!"), (2.3, 'Warden', "I've got you."), (3.9, 'Bram', 'He is holding the whole lift.')], [(0, 'gravshift'), (.9, 'whoosh'), (1.7, 'chaintaut'), (1.75, 'thud')], f, 'He catches the falling lift with his hands'); q['aura'] = 1
def f(W, t, u):
    q_ = ss(t, .2, 2.9); a = hold_(5.4)[0]; cp = mix(a, (10.5, -20.5, .1), q_); cp = add(cp, (0, 0, 5*sin(pi*q_)+.0)); ft(W, t, bow=.3); cr(W, cp, (0, 0, 40*(1-q_))); e = t-2.9; p = add(cp, (-2.9, -1.2, .9+.5*ss(e, .4, 2))); W.body('Warden', p, 96, lp(18, 0, ss(t, 2, 3))); W.star(1); W.aura(1.0, core=CH_star(W), coreP=.7, cover=.08, low=3.2, calm=.5, flowv=(0, .8*(1-q_), 1), dim=.1, feet=(p[0], p[1], .05), ringK=1.2*exp(-max(0, e)*2.5)*(e > 0), ringR=1+12*(1-exp(-max(0, e)*2)))
    W.glowl(add(p, (-1.5, 1.5, .6)), 260, add(p, (.8, 1.6, 1.4)), 260); W.light((7.4, -25, 3), 70); W.shake = .07*exp(-abs(e)*6)
q = new('11F', 5.2, lambda t: (keys((0, (3.2, -25.4, 1.1)), (5.2, (4.8, -26.2, 1.2)))(t), keys((0, (9, 10, 13)), (1.4, (9.4, -8, 9)), (3, (9, -20.6, 1.7)), (5.2, (8.6, -20.8, 1.5)))(t), keys((0, 30.), (3, 24.), (5.2, 28.))(t), 0), {**RC, 'Warden': [(0, 0, 0, 0, 'catch'), (3, 0, 0, 0, 'catch'), (4, 0, 0, 0, 'power')]}, [(.3, 'Kit', 'Come on. Come on. Come on.'), (3.4, 'Tess', 'Everybody out! Move!')], [(0, 'whoosh'), (2.9, 'slam'), (3, 'creak')], f, 'He sets them down on the ledge like a cup on a table'); q['aura'] = 1
# he meets the falling mountains in the air
HP = [(.75, (6, 26, 16)), (1.75, (-14, 58, 26)), (2.8, (16, 96, 24)), (3.85, (-6, 140, 40))]
PB = spline((0, (3, -10, 8)), *HP, (5.2, (10, 200, 62)))
def f(W, t, u):
    ft(W, t, bow=.3); n = 0; near = 9; fl = 0
    for k, (t1, c) in enumerate(HP):
        s = (5.5, 7.5, 9, 13)[k]; e = t-t1+.10; g = nrm(vel(PB, t1)); c = tuple(c[i]+g[i]*2 for i in range(3))
        if e < 0: W.boulder(n, add(c, tuple(-x*e*(16 if a_ != 1 else -14) for a_, x in enumerate(g))), s, (t*.7+k, t*.5, k)); n += 1
        elif e < 1.5:
            for j in range(5): d = (sin(j*2.1+k)*10+g[0]*14, cos(j*1.7+k)*9+g[1]*14, 7*cos(j*2.6)+4); W.boulder(n, add(add(c, tuple(x*e for x in d)), (0, 0, -4.9*e*e)), s*(.34+.10*(j % 3)), (t*5+j, t*3, j)); n += 1
            fl = max(fl, exp(-e*8)); W.shake = max(W.shake, .22*exp(-e*6))
    fl_(W, t, PB, 40*sin(t*2.4), 1.05+.5*fl, flash=.30*fl, ringK=0, low=5, hitE=min([t-t1+.10 for t1, _ in HP if t-t1+.10 >= 0] or [-1]), hitK=1.1, bolts=.35+1.1*fl)
q = new('11G', 4.9, lambda t: (off(PB, t, 3.4+.8*sin(t*1.9), 1.3*sin(t*1.5), 1.0+.5*sin(t*.8)), off(PB, t, -3, 0, .3), 20, 14*sin(t*1.9)), {'Warden': [(0, 0, 0, 0, 'fly')]}, [(.3, 'VO', 'Mountains came at me.'), (2.7, 'VO', 'I stopped going around them.')], [(t1, 'crash') for t1, _ in HP]+[(t1, 'slam') for t1, _ in HP]+[(0, 'whoosh'), (2.2, 'whoosh')], f, 'He flies straight through them'); q['aura'] = 1
PC = spline((0, (16, 60, 30)), (.6, (40, 150, 60)), (1.8, (190, 420, -30)), (3.0, (470, 640, 40)), (4.2, (640, 900, 330)), (5.4, (980, 1060, 470)), (6.4, (1300, 1240, 640)))
def f(W, t, u):
    ft(W, t, bow=.3); fl_(W, t, PC, 60*sin(t*1.35)+360*ss(t, 2.7, 3.9), 1.1, low=6, grow=1.15)
    for i in range(22): c = PC((i+.7)*.27); W.boulder(i, add(c, (28*sin(i*2.4), 24*cos(i*1.7), 22*sin(i*3.1)+9)), 3+7*(i % 4), (t*.6+i, i, t*.4))
q = new('11H', 5.6, lambda t: (off(PC, t, keys((0, 2.6), (.8, 4.6), (2.2, 2.2), (3.4, 4.2), (5.6, 3.4))(t), 2.2*sin(t*1.3), .9+1.0*cos(t*1.1)), off(PC, t, -2.5, 0, .2), 18, 22*sin(t*1.25)), {'Warden': [(0, 0, 0, 0, 'fly')]}, [(.8, 'VO', 'I remembered how to fly.'), (3.6, 'VO', 'I had done this before.')], [(0, 'whoosh'), (.4, 'burst'), (1.5, 'whoosh'), (2.8, 'whoosh'), (4, 'whoosh')], f, 'Across the whole valley, low, fast, one roll between the peaks'); q['aura'] = 1
PD = spline((0, (900, 1000, 440)), (1.6, (1210, 1190, 560)), (2.1, (1330, 1270, 600)), (3.6, (1640, 1480, 640))); BM = (1330, 1270, 600)
def f(W, t, u):
    ft(W, t, bow=.3); e = t-1.95; sp = lambda i: (sin(i*2.4), cos(i*1.9), sin(i*3.3))
    if e < 0: W.boulder(0, BM, 74, (t*.1, .3, t*.07)); [W.boulder(1+i, add(BM, tuple(110*x for x in sp(i))), 9+i % 4*5, (t+i, i, t)) for i in range(12)]
    else: [W.boulder(i, add(BM, tuple(x*(16+95*e)*(.6+.5*(i % 3)) for x in sp(i))), 13+i % 5*7, (t*2+i, t*1.4, i)) for i in range(26)]
    fl_(W, t, PD, 200*t if e < 0 else 30, 1.3, low=6, grow=1.2, flash=.5*exp(-abs(e)*7), coreP=1.2, calm=1.8, hitE=e, hitK=2.2, ink=1, bolts=.4+1.4*exp(-abs(e)*2)); W.shake = .8*exp(-max(0, e)*3)*(e > 0)
q = new('11I', 3.4, lambda t: (off(PD, t, keys((0, 2.8), (1.6, 4.4), (3.4, 6.))(t), 1.2, 1.1), off(PD, t, -3, 0, .3), 19, 10*sin(t*2)), {'Warden': [(0, 0, 0, 0, 'fly')]}, [(.2, 'Kit', 'Go around! Go around!')], [(0, 'whoosh'), (1.9, 'slam'), (1.95, 'crash'), (2.1, 'crash'), (2.2, 'burst')], f, 'It throws a mountain in his way. He goes through the mountain'); q['aura'] = 1
say('11J', (1.5, 'Kit', 'No!')); say('11K', (.5, 'VO', 'It hit back.'), (2.6, 'VO', 'And very far away, I heard two taps.'))
# the finish: he hangs in the air, chains come out of both bands, and he closes the god like a door
HOV = (1352, 1262, 662)
def pulse(t, i, k): return lambda u: .03+.06*k+.75*((u*3-t*1.5-i*.21) % 1.)**9+.3*np_exp(-u*60)
def np_exp(x): import numpy as n_; return n_.exp(x)
def pull2(W, t, k, q_, big=160, near=False):
    ft(W, t, 1, bow=.3, close=k); W.body('Warden', add(HOV, (0, 0, .25*sin(t*1.7))), 125, lp(8, -16, k)); W.star(1); c = CH_star(W)
    for i, (d, s) in enumerate((('r', 1), ('l', -1), ('r', .35), ('l', -.35))): h = W.fist(d); W.chain(i, h, mix(tuple(h), mix(tuple(h), jawp(k, s), .06) if near else add(jawp(k, s), (0, 0, 0 if near else (0, 0, 190, -190)[i])), q_), 0, 1+(26 if near else big)*q_, pulse(t, i, k))
    W.glowl(add(HOV, (-1.6, -1.8, .8)), 420+500*k, add(HOV, (1.6, 1.4, 1)), 460); return c
def f(W, t, u): c = pull2(W, t, 0, ss(t, 1.1, 2.4)); W.aura(1.1+.5*ss(t, .4, 1.2), core=c, coreP=0, low=3.4, calm=.7, dim=.25, grow=1.2, flash=.3*exp(-abs(t-1.1)*8)); W.light(add(HOV, (-2, -3, 3)), 320); W.shake = .05*exp(-abs(t-2.4)*5)
q = new('11L', 5, lambda t: (add(HOV, keys((0, (-3.0, -3.0, .6)), (1.4, (-2.2, -6.6, .4)), (5, (-1.8, -10.5, -.6)))(t)), mix(add(HOV, (0, 0, .4)), (2250, 1900, 560), .012*ss(t, .8, 3)), keys((0, 27.), (5, 23.))(t), 0), {'Warden': [(0, 0, 0, 0, 'power'), (.8, 0, 0, 0, 'power'), (1.2, 0, 0, 0, 'cast')]}, [(.2, 'Warden', 'Still here.')], [(1.1, 'whoosh'), (1.2, 'chainsgiant'), (2.4, 'chaintaut'), (2.5, 'slam')], f, 'Four chains leave his iron bands and grow as big as towers'); q['aura'] = 1
def f(W, t, u): k = .45*ss(t, .5, 5); c = pull2(W, t, k, 1, near=True); W.aura(bolts=.5+k, boltR=2.6, boltUp=1, emb=.8, rays=.4, k=1.3+k, core=c, coreP=.9+k, cover=.10+.3*k, low=3.2, calm=.6, dim=.35, grow=1.1); W.seams(1.2*ss(t, .5, 4)); W.light(add(HOV, (-2.4, -1.6, 2.6)), 200); W.shake = .014+.02*k
q = new('11M', 5, lambda t: (add(HOV, keys((0, (3.6, -2.2, .1)), (5, (2.9, -1.7, .3)))(t)), add(HOV, (0, 0, .35)), 26, 1.2*sin(t*17)), {'Warden': [(0, 0, 0, 0, 'cast'), (1.2, 0, 0, 0, 'haul'), (2.4, 0, 0, 0, 'cast'), (3.4, 0, 0, 0, 'haul')]}, [(.4, 'VO', 'It is only a rope.'), (2.8, 'VO', 'And I know how to pull a rope.')], [(0, 'ropestrain'), (.6, 'heave'), (1, 'jaws'), (2.8, 'heave')], f, 'The same pull. The one he used for Kit'); q['aura'] = 1
def f(W, t, u):
    k = lp(.45, 1, ss(t, 0, 1.5)**2); c = pull2(W, t, k, 1); e = max(0, t-1.5); W.aura(1.6*(1-.4*ss(e, 1, 3)), core=c, coreP=0, low=4, calm=.8, dim=.25, grow=1.2, flash=.65*exp(-e*6)*(t > 1.48)); W.shake = 2.2*exp(-e*3)*(t > 1.45); [W.boulder(i, add(mix((1500, 1500, 500), (2500, 1700, 900), (i % 7)/6), (70*sin(i*4), 90*cos(i*3), 90*sin(i*2)-(29.4*max(0, t-1.7)**2))), 16+i % 4*9, (i+t*.3, i, t*.2)) for i in range(26)]
q = new('11O', 5, lambda t: (add(HOV, keys((0, (-1.4, -8, .2)), (1.5, (-1.8, -8.4, .3)), (5, (-2.6, -10., .8)))(t)), mix(add(HOV, (0, 0, .4)), (2250, 1900, 560), .010), keys((0, 28.), (1.5, 25.), (5, 23.))(t), 0), {'Warden': [(0, 0, 0, 0, 'haul')]}, [(2.4, 'VO', 'Closed.')], [(0, 'jaws'), (1.45, 'slam'), (1.5, 'clinkbig'), (1.5, 'crash'), (2.2, 'dropsfall')], f, 'The jaws slam shut. Everything that was falling up falls down'); q['aura'] = 1
# the first god: thanks him, comes apart, climbs, becomes one star, and is gone with a wave that shakes the ocean
def f(W, t, u):
    un = min(1, max(0, (t-3.6)/3.6)); e = t-7.1; ft(W, t, 1, bow=lp(.3, .8, ss(t, .3, 1.8))*(1-ss(t, 2.4, 3.6)), close=1, free=ss(t, 1.6, 4.4), gone=t > 7.25, unmake=un); st = (0, 1600, 180+1130+0); y = max(0, e); sp = (0+900*y**2, 1600+2600*y**2, 1310+700*y*y)
    W.aura(.35, core=CH_star(W), coreP=0, gaura=(.35+.75*ss(t, 2.6, 4.4))*(t < 7.2), gcore=(0, 1640, 640+500*ss(un, .5, .9)), gblk=150., dim=.18*ss(t, 3, 5), beamp=(0, 1600, 1310), burstP=st if e < 0 else sp, burstK=6*ss(un, .72, 1)*(1 if e < 0 else exp(-e*1.1)), ringP=(0, 1600, 1310), ringBK=2.6*exp(-y*1.2)*(e > 0), ringBR=60+2300*(1-exp(-y*.9)), flash=.75*exp(-abs(e)*6)); W.shake = .10*exp(-y*2)*(e > 0)+.02*un
    W.light((-.4, -20.6, 3), 160)
q = new('11Q', 9.4, lambda t: (keys((0, (.4, -24.6, 1.4)), (9.4, (.2, -23.6, 1.5)))(t), keys((0, (0, 1600, 640)), (3.6, (0, 1600, 640)), (6.8, (0, 1600, 1060)), (9.4, (0, 1600, 1000)))(t), keys((0, 21.), (6.8, 19.), (9.4, 21.))(t), 0), {'Warden': [(0, -.9, -17, 180, 'relaxed'), (3, -.9, -17, 180, 'up')], 'Kit': [(0, .6, -17.6, 180, 'up')], 'Tess': [(0, 2, -18, 180, 'up')]}, [(.6, 'VO', 'It bowed one last time.'), (2.8, 'Yuna', 'Its chains broke too.'), (7.9, 'Kit', 'Where did it go?')], [(0, 'stonemove'), (1.8, 'chainfall'), (3.8, 'chainsgiant'), (4, 'rise'), (7.1, 'slam'), (7.15, 'burst')], f, 'The giant bows, comes apart stone by stone, climbs into one star, and is gone'); q['aura'] = 1; q['cuts'] = [(7.9, 9.4, 'Kit', 18, 1.6, 40)]
SH[:] = SH
# ---- words that fit their pictures, and a voice in the long quiet stretches
say('3A', (.4, 'VO', 'Six of us. Tess leads. Bram lifts. Ines flies.'), (4.3, 'VO', 'Yuna keeps us breathing. Kit goes first.'), (7.8, 'VO', 'And I carry the ropes.'), (10.2, 'Tess', 'Something is blocking the deep intake. We clear it. We come home.'))
say('2D', (.2, 'VO', 'My sister. Mira.'), (2.2, 'Mira', 'No water again. Whole building.'))
say('4F', (.3, 'VO', 'Water does not fall up.'), (3.4, 'Kit', 'Veil? You okay?'))
say('6E', (.6, 'VO', 'Two pulls. Are you there?'), (4.4, 'VO', "One long pull. I'm here."))
say('6I', (.2, 'VO', 'I hung my lunch on an old iron loop.'), (3.1, 'VO', 'And the whole well felt it.'))
say('8D', (.2, 'VO', 'My link was holding the box. Near it, down was still down.'), (5.6, 'Veil', "It's the link! It holds the floor!"))
say('8I', (.3, 'VO', 'Six go down. Six come back.'), (3.2, 'VO', 'Five in the lift. Good enough.'))
say('9J', (.4, 'VO', 'It was mine. It wanted to come home.'))
say('9K', (4.6, 'VO', 'Remember me.'))
say('11E', (.1, 'Yuna', "We're falling!"), (2.2, 'Warden', "I've got you."), (3.7, 'Bram', 'He has the whole lift.'))
say('11F', (.3, 'Kit', 'Come on. Come on.'), (3.1, 'Tess', 'Everybody out! Move!'))
say('11K', (.3, 'VO', 'It hit back.'), (2.2, 'VO', 'And far away, I heard two taps.'))
def more(i, *L): q = Qs(i); say(i, *(list(q['say'])+list(L)))
more('6G', (4.6, 'Tess', 'Do not let go of that rope!')); more('7F', (7.4, 'VO', 'Nobody had ever bowed to me.')); more('8G', (3.8, 'Tess', 'Veil! Move! Now!')); more('10F', (2.6, 'VO', 'I told her I would be home for dinner.'))

# ---- 11J again: he flies at the god. One wave leaves the ring, and the whole sky throws him down. A crater in the mountain
def f(W, t, u):
    HB = 1.55; e = t-HB; E_ = max(0, e); ft(W, t, bow=.3); PJ = spline((0, add(HT, (14, 11, 9))), (.55, add(HT, (46, 36, 20))), (.8, add(HT, (42, 33, 19))), (HB, add(HT, (0, 0, .2))))
    if e < 0:
        if t < .62: fl_(W, t, PJ, 40*t, 1.2, low=6, grow=1.1)
        else: W.body('Warden', PJ(t), 500*(t-.6), 40, 300*(t-.6)); W.star(1); W.aura(.7, core=CH_star(W), coreP=.4, low=6, grow=1., calm=1.6, dim=.1, flowv=nrm(add(PJ(t-.1), tuple(-x for x in PJ(t)))), flash=.10*exp(-abs(t-.62)*12))
        W.glowl(add(PJ(t), (-1.5, -2, 1)), 500)
    else: W.fly('Warden', HT, 215, 0); W.star(1); W.aura(.9*exp(-E_*1.6)+.12, core=CH_star(W), coreP=.25, cover=.2*exp(-E_), low=2.4, calm=.6, dim=.15, cracks=(e > 0)*.8*exp(-E_*.8), crackL=8*(1-exp(-E_*4)), bolts=1.3*exp(-E_*1.6), boltR=4, hitE=e, hitK=1.5, hitP=add(HT, (0, 0, .2)), ink=1, feet=HT, ringK=2.4*exp(-E_*2), ringR=1+22*(1-exp(-E_*1.7)), flash=.5*exp(-E_*10)); W.glowl(add(HT, (-1.2, -1.6, 1)), 200+900*exp(-E_*3)); W.light(add(HT, (-3, -3, 3)), 160)
    isle(W); W.crater(HT, e, 1.0, 0); W.shake = .4*exp(-E_*3)*(e > 0)+.05*exp(-abs(t-.62)*8)
    for i in range(22): a = i*2.4; v = 5+9*((i*7) % 10)/10; s = .25+.8*((i*3) % 8)/8; W.boulder(i if i < 13 else i+3, add(HT, (cos(a)*(1+v*E_), sin(a)*(1+v*E_), max(s*.3-.3, (8+9*((i*5) % 9)/9)*E_-4.9*E_*E_))), s, (i+E_*4, i+E_*3, i)) if e > 0 else 0
q = new('11J', 3.6, lambda t: (add(HT, keys((0, (-7, -10, 2.4)), (1.5, (-6.6, -9.4, 2.2)), (3.6, (-4.4, -6.2, 2.0)))(t)), keys((0, add(HT, (14, 11, 9))), (.55, add(HT, (46, 36, 20))), (1.2, add(HT, (20, 16, 9))), (1.6, add(HT, (0, 0, .7))), (3.6, add(HT, (0, 0, .6))))(t), keys((0, 40.), (.6, 44.), (1.5, 24.), (3.6, 28.))(t), 4*sin(t*23)*exp(-abs(t-1.6)*2)), {'Warden': [(0, 0, 0, 0, 'fly'), (.6, 0, 0, 0, 'fly'), (.75, 0, 0, 0, 'fall'), (1.55, 0, 0, 0, 'fall'), (1.6, 0, 0, 0, 'beaten')]}, [(1.9, 'Kit', 'No!')], [(0, 'whoosh'), (.6, 'gravshift'), (.62, 'burst'), (1.55, 'slam'), (1.58, 'crash')], f, 'The god throws the whole sky at him. He goes into a mountain'); q['aura'] = 1
