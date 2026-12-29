"""CROWN OF CANDLES: gothic portrait. Raven collar, gold half mask, a crown of black candles melting into the hair"""
import sys; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
q = rnd(33); g = np.random.default_rng(53)
silver(); metal('gold', (.92, .60, .22), (.030, .010, .004), r=.20, scale=2.4, wear=.5, hammer=.10); engraved('goldm', (.80, .50, .17), (1., .72, .32), scale=1.5, r=.24, deep=.016, dark=(.05, .014, .004)); brocade('coat', (.040, .0025, .007), (.17, .012, .020), .7); satin('wine', (.20, .004, .014), (.05, .001, .003)); hide_('laceb', (.014, .010, .012))
k = pbr('raven', (.006, .006, .010), .30, 0, .6, sheen=.1); k.b.inputs['Coat Weight'].default_value = .35; g_ = k.n('NewGeometry'); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .35; k.l(k.mix(lw.outputs['Facing'], (.006, .006, .010), (.012, .022, .055)), k.b.inputs['Base Color'])
pbr('waxk', (.020, .012, .014), .30, 0, .5, coat=.25, sub=.05); pbr('waxr', (.34, .006, .014), .32, 0, .5, coat=.25, sub=.25); emit('flame', (1., .58, .18), 15.); pbr('wick', (.01, .01, .01), .9)
skinmat('skin', (.66, .55, .51), .12); hairmat('hair', (.014, .008, .012), (.055, .018, .028), .28); facemats((.74, .34, .03)); pbr('lip', (.16, .003, .010), .22, coat=.6)
G = empty('Root', (0, 0, -4.6))
P = Person(G, dict(top='coat', sleeve='coat', hand='laceb', pants='coat', skin='skin'), hip=(0, 0, 2.7), hands=((-1.9, -.4, 2.4), (1.32, -1.15, 3.66)), poles=((-1, .5, -.2), (1.2, .1, -.9)), hand=('fist', 'palm'), hand_dir=(None, ((-.42, -.30, 1.), (.62, .85, .30))), head=(6, 0, -9), seed=6, step=.012, boots=False)
C_, HB = P.C, P.HB; HB.location.z += .10
for o in [*P.th, *P.sh, *P.ft]:
    for c in o.children: c.hide_render = True
bpy.context.view_layer.update()
# ---- face: amber eyes, dark lids, wine lips; gold mask over one side
eyes(HB, 'iris', tilt=.20, z=.0, w=.122, h=.148, brow='lash', brow_tilt=.16)
for s in (-1, 1):
    mesh('Wing', [(s*x, facey(s*x, z)-.006, z) for x, z in ((.335, .045), (.40, .03), (.55, .155), (.425, .09))], [(0, 1, 2, 3)], 'lash', HB, False)
    for i in range(4): x = .15+.055*i; tubes('Lash', [(spline([(s*x, facey(s*x, -.13)-.006, -.128), (s*(x+.012), facey(s*x, -.17)-.018, -.168), (s*(x+.02), facey(s*x, -.2)-.010, -.20-.012*i)], 10), np.linspace(.006, .0015, 10))], 'lash', HB, 6)
xs = np.linspace(-.125, .125, 25); up_ = [(x, -.362+.016*(1-abs(x)/.125)+.010*abs(sin(x*25))) for x in xs]; dn_ = [(x, -.366-.052*(1-(x/.125)**2)) for x in xs]
for a, b in ((up_, [(x, -.368-.003*cos(x*25)) for x in xs]), ([(x, -.374) for x in xs], dn_)):
    v = [(x, facey(x, z)-.006-.016*sin(pi*t)*(1-(x/.13)**2), z0+(z1-z0)*t) for t in np.linspace(0, 1, 7) for (x, z0), (_, z1) in zip(a, b) for z in ((z0+z1)/2,)]; mesh('Lip', v, npa([(j*25+i, j*25+i+1, (j+1)*25+i+1, (j+1)*25+i) for j in range(6) for i in range(24)]), 'lip', HB)
def mask(p):                                             # left half: brow, cheek, a scrolled edge
    x, y, z = p[..., 0], p[..., 1], p[..., 2]; f = su(box(p, (0, 0, 0), (.60, .59, .60), .20), ell(p, (0, -.50, -.36), (.30, .16, .20)), .12); d = np.maximum(f-.040, -(f-.004)); e = .05+.05*np.sin(z*9+.6); lo = -.18-.30*np.clip(-x-.18, 0, .5)+.05*np.sin(x*18); hi = .50+.04*np.cos(x*16); d = np.maximum(np.maximum(d, x-e), np.maximum(lo-z, z-hi)); d = np.maximum(d, y+.02); eye = np.hypot((x+.235)/.165, (z-.012-.12*(-x-.235))/.150)-1; return np.maximum(d, -eye*.15)
sculpt('MaskG', mask, (-.75, -.85, -.75), (.25, .1, .7), .0075, 'goldm', HB)
R = [(-.235+.175*cos(a), facey(-.235+.175*cos(a), .012+.158*sin(a))-.046, .012+.12*(-.175*cos(a)*-1)*-1*0+.158*sin(a)) for a in np.linspace(0, 2*pi, 60)]; tubes('EyeRim', [(R, .013)], 'gold', HB, 10)
for a in np.linspace(.2, 2.9, 8): x, z = -.235+.235*cos(a), .02+.225*sin(a); rivets([(x, facey(x, z)-.042, z)], [(0, -1, 0)], .017, 'ruby', HB)
# ---- hair: centre part, heavy waves down both sides
sculpt('Scalp', lambda p: np.maximum(box(p, (0, .04, .05), (.650, .625, .640), .23), -np.maximum(np.maximum(np.abs(p[..., 0])-.53+.55*np.clip(p[..., 2]-.05, 0, 1), p[..., 2]-.53), p[..., 1]+.30)), (-.75, -.75, -.75), (.75, .8, .8), .014, 'hair', HB); L = []
for s in (-1, 1):
    for i in range(130):
        t = i/129; y = -.60+.95*t; ph = g.uniform(-.25, .25); ln = .95-.1*t+g.uniform(-.12, .12); wv = lambda z: .085*sin(z*4.6+ph+t*.8); z_ = np.linspace(.10, .10-ln, 9); C = [(s*.02, y*.75+.05, .70), (s*(.30+.05*t), y*.9, .700), (s*(.565), y, .50), (s*.665, y, .28)]+[(s*(.70+.05*q.random()+wv(z)+.16*k_/8), min(y, .4)-.05-.22*min(1, k_/4)*(t < .5)-(.03 if t < .2 else 0), z) for k_, z in enumerate(z_)]; L.append(ribbon(C, g.uniform(.022, .050), .020, (.15*s, 1, 0)))
locks('Hair', L, 'hair', HB)
# ---- candle crown: gold thorn band, 17 black candles, wax running into the hair
cn, dr, fl, wk = [], [], [], []; ph = np.linspace(0, 1, 18)[:-1]; bx, by = rrect(ph, .60, .57, 5.); rr2_ = np.linspace(0, 1, 260); gx, gy = rrect(rr2_, .665, .640, 5.)
for k_, (r, z, a0) in enumerate(((.030, .665, 0), (.026, .715, 1.6), (.022, .690, 3.1))): tubes('Band', [(np.stack([gx*(1+.02*np.sin(rr2_*2*pi*21+a0)), gy*(1+.02*np.sin(rr2_*2*pi*21+a0)), z+.028*np.sin(rr2_*2*pi*21+a0)], 1), r)], 'gold', HB, 10)
spikes([((x*1.02, y*1.02, .69), (x, y, g.uniform(-.3, .8)), .024, .17) for x, y in zip(*rrect(np.linspace(0, 1, 47)[:-1], .665, .640, 5.))], 'gold', HB)
def drip(x, y, z0, nx, ny, L_, r, m): 
    P_ = [(x, y, z0+.01), (x+nx*.045, y+ny*.045, z0-.02), (x+nx*.05, y+ny*.05, z0-.12), (x+nx*.055, y+ny*.055, z0-L_)]; dr.append((spline(P_, 24), np.r_[np.linspace(r*.8, r*.75, 17), r*.85, r*1.1, r*1.25, r*1.2, r*.95, r*.55, r*.08], m))
for i, (x, y) in enumerate(zip(bx, by)):
    fr = -y/.57; h = .62+.62*max(0, .5+.5*fr)*(1-.45*abs(x)/.6)+g.uniform(-.10, .16); r = g.uniform(.085, .125); m = 'waxr' if i % 4 == 1 else 'waxk'; x, y = x*.93, y*.93; z0 = .68; lean = npa([x*.10, y*.08, 0]); cn.append(([(x, y, z0), tuple(npa([x, y, z0+h*.5])+lean*.5), tuple(npa([x, y, z0+h])+lean), tuple(npa([x, y, z0+h])+lean), tuple(npa([x, y, z0+h-.04])+lean)], [r*1.12, r*1.02, r, r*.76, .001], m)); t_ = npa([x, y, z0+h])+lean; fl.append(t_); n_ = npa([x, y])/math.hypot(x, y)
    for _ in range(10): a = g.uniform(0, 2*pi); ln = h*g.uniform(.15, 1.0); c_ = npa([cos(a), sin(a)])*r; dr.append(([(t_[0]+c_[0], t_[1]+c_[1], t_[2]-.01), tuple(t_-lean*ln/h*.5+npa([c_[0]*1.07, c_[1]*1.07, -ln*.6])), tuple(t_-lean*ln/h+npa([c_[0]*1.12, c_[1]*1.12, -ln]))], [.022, .022, .034], m))
for i in range(74):
    t = i/74; x, y = [float(w[0]) for w in rrect(npa([t]), .680, .655, 5.)]
    if y < -.35 and abs(x) < .50: ln = g.uniform(.10, .30)
    else: ln = g.uniform(.3, 1.15)
    nx, ny = x/math.hypot(x, y), y/math.hypot(x, y); drip(x, y, .665, nx*.6, ny*.6, ln, g.uniform(.022, .042), 'waxr' if g.random() < .28 else 'waxk')
for m in ('waxk', 'waxr'): tubes('Candles', [(a, b) for a, b, c in cn if c == m], m, HB, 30); tubes('Drips', [(a, b) for a, b, c in dr if c == m], m, HB, 10)
tubes('Flames', [([(x, y, z+.02), (x, y, z+.065), (x+.004, y, z+.13), (x+.014, y, z+.27)], [.012, .036, .029, .001]) for x, y, z in fl], 'flame', HB, 14); tubes('Wicks', [([(x, y, z-.06), (x, y, z+.05)], .009) for x, y, z in fl], 'wick', HB, 6); bpy.context.view_layer.update()
for i in range(0, 17, 2): p = HB.matrix_world@V(tuple(fl[i]+npa([0, 0, .18]))); point('F', p, 7, (1, .55, .22), .06)
# ---- raven feather collar, three rings deep
F_ = []
for ri, (n, r0, L0, up, w) in enumerate(((54, .74, 1.75, 1.70, .20), (60, .82, 1.75, 1.05, .20), (64, .88, 1.55, .50, .19), (66, 1.02, 1.25, .0, .17))):
    for i in range(n):
        o_ = (1.12, 1.02, .82, .66)[ri]; a = 1.5*pi+o_+(2*pi-2*o_)*(i+.5*(ri % 2))/(n-1); d = npa([cos(a), sin(a)*.8, 0]); b = npa([cos(a)*r0*1.12, sin(a)*r0*.72, .94-.05*ri]); l = L0*g.uniform(.86, 1.12)*(1+.22*max(0, sin(a))); C = [b-npa([0, 0, .10]), b+d*l*.30+npa([0, 0, up*l*.38]), b+d*l*.62+npa([0, 0, up*l*.66-.02]), b+d*l*.98+npa([0, 0, up*l*.74-.16*l])]; F_.append((C, w*g.uniform(.85, 1.1), (-sin(a), cos(a), g.uniform(-.2, .2))))
feathers(F_, 'raven', C_, 60); F2 = []
for i in range(120): s = -1 if i % 2 else 1; k_ = i//2; x = s*(1.02+.70*g.random()); y = g.uniform(-.55, .5); z = .74-.42*(k_/60)-.25*(abs(x)-1.02); F2.append(([(x-s*.2, y, z+.05), (x+s*.15, y*1.1-.04, z+.08), (x+s*.42, y*1.25-.08, z-.10), (x+s*.60, y*1.35-.1, z-.50)], .16, (0, 1, .2)))
feathers(F2, 'raven', C_, 54, 'Shoulder')
sculpt('CoatLow', lambda p: box(p, (0, 0, -1.5), (1.04, .54, 1.2), .15)+folds(p, .03, 19, 1.7, .9), (-1.2, -.7, -2.8), (1.2, .7, -.2), .016, 'coat', C_)
# ---- choker with a big stone, gold chains, high lace neck, ruffled front
for z in (1.02, 1.12): tubes('Choker', [([(x, y, z) for x, y in zip(*rrect(np.linspace(0, 1, 120), .40, .385, 4.))], .030)], 'gold', C_, 10)
sculpt('Neckband', lambda p: np.maximum(box(p, (0, 0, 1.07), (.385, .370, .3), .12), np.abs(p[..., 2]-1.07)-.05), (-.5, -.5, .9), (.5, .5, 1.25), .01, 'wine', C_)
j = empty('Jewel', (0, -.62, .70), (0, 0, 0), C_); sculpt('Stone', lambda p: np.maximum(ell(p, (0, 0, 0), (.150, .10, .195)), -9), (-.2, -.15, -.25), (.2, .15, .25), .008, 'ruby', j); tubes('Bezel', [([(.158*cos(a), -.02, .203*sin(a)) for a in np.linspace(0, 2*pi, 70)], .026)], 'gold', j, 12); rivets([(.205*cos(a), -.02, .252*sin(a)) for a in np.linspace(0, 2*pi, 21)[:-1]], [(0, -1, 0)]*20, .026, 'gold', j); spikes([((.23*cos(a), -.02, .275*sin(a)), (cos(a), 0, sin(a)), .024, .15) for a in np.linspace(0, 2*pi, 13)[:-1]], 'gold', j)
t = np.linspace(0, 1, 80)[:, None]
for w, z, sag, r in ((.60, .92, .16, .030), (.72, .90, .46, .036), (.84, .86, .78, .030)): chain(npa([-w, -.56, z])+npa([2*w, 0, 0])*t+npa([0, 0, -sag])*4*t*(1-t)+npa([0, -.12, 0])*np.sin(t*pi), r, 'gold', C_)
def jab(k_): return lambda u, v: (((u-.5)*2)*(.17+.17*v+.04*k_)*(1+.05*sin(v*9)), -.60-.035*k_-.09*abs(sin(u*pi*3.5+k_))*(.3+v), .42-.34*k_-.46*v-.06*cos(u*pi*7+k_*2))
for k_ in range(5): f = jab(k_); drape('Jabot', f, 90, 24, 'wine', C_, .010); tubes('JEdge', [([f(u, 1) for u in np.linspace(0, 1, 140)], .010)], 'gold', C_, 6)
# ---- raised hand: lace glove, gold claw rings, holding a raven feather
h = P.ha[1]; m_ = empty('Mir', parent=h); m_.scale = (-1.05, 1.05, 1.05)
for x, sp1, l1 in ((-.29, -.16, .40), (-.10, -.05, .50), (.10, .05, .48), (.28, .16, .38)):
    a = npa([x+sp1*.60, -.06, -.18-l1*.55]); b = npa([x+sp1*1.02, -.12, -.18-l1*1.0]); tip = b+npa([sp1*.35, -.14, -.34]); tubes('Claw', [(spline([a, b, (b+tip)/2+npa([0, -.02, 0]), tip], 30), np.r_[np.linspace(.110, .096, 14), .096*(1-np.linspace(0, 1, 16)**1.3)+.003])], 'gold', m_, 18); ring(tuple(a), .106, .022, 'gold', m_, tuple(b-a)); c = npa([x+sp1*.25, -.02, -.18-l1*.15]); ring(tuple(c), .114, .020, 'gold', m_, tuple(b-a)); rivets([tuple(c+npa([0, .112, 0]))], [(0, 1, 0)], .042, 'ruby', m_)
l = P.lo[1]
def cuff(t_, v): x, y = rrect(npa([t_]), .48+.30*v**1.3, .48+.30*v**1.3, 5.-1.8*v); w = 1+.09*v*cos(t_*2*pi*11); return (float(x[0])*w, float(y[0])*w, -.34-.44*v)
drape('Cuff', cuff, 400, 40, 'coat', l, .02); tubes('CuffRim', [([cuff(t_, 1) for t_ in np.linspace(0, 1, 420)], .020)], 'gold', l, 8); drape('CuffL', lambda a, v: tuple(npa(cuff(a, v*1.12))*npa([.90, .90, 1.])), 400, 30, 'wine', l, .01)
# ---- set: velvet curtain, falling feathers
def curt(u, v): x = -9+18*u; return (x, 3.2+.34*sin(x*3.1+.5*sin(x*.9))+.10*sin(x*8.3+1), -6+14*v)
k = pbr('velvet', (.075, .0018, .008), 1., 0, .0, sheen=.35); k.b.inputs['Sheen Roughness'].default_value = .4; k.b.inputs['Sheen Tint'].default_value = (.8, .05, .08, 1); lw = k.n('LayerWeight'); lw.inputs[0].default_value = .5; k.l(k.mix(lw.outputs['Facing'], (.030, .0006, .003), (.13, .003, .012)), k.b.inputs['Base Color']); o = drape('Curtain', curt, 1600, 8, 'velvet', None, .02)
F3 = []
for x, y, z, a, s in ((-1.95, -.6, 3.30, .8, .50), (1.95, -.9, 2.95, -1.1, .46), (1.75, -.4, 4.15, .3, .38), (-1.5, -.2, 4.35, 2.0, .34)): d = npa([sin(a), .1, cos(a)]); e = npa([cos(a), 0, -sin(a)]); p = npa([x, y, z]); F3.append(([p-d*s, p-d*s*.3+e*.05, p+d*s*.4+e*.06, p+d*s], .13, tuple(e+npa([0, .4, 0]))))
feathers(F3, 'raven', None, 56, 'Loose')
world((.35, .16, .14), .10); studio(.9, (1., .84, .66), (.65, .45, .50)); lamp('Key', (-5, -9, 6), (0, 0, 1), 2.0, 900, (1, .93, .86)); lamp('Fill', (6, -9, .5), (0, 0, 0), 4, 210, (1, .72, .66)); lamp('RimL', (-4.5, 2.4, 3.5), (0, 0, .8), 1.8, 620, (.70, .74, 1)); lamp('RimR', (4.5, 2.4, 3.5), (0, 0, .8), 1.8, 480, (1, .62, .42)); lamp('Curt', (0, .5, 6), (0, 3.4, 1.5), 4, 520, (1, .60, .48)); lamp('Low', (0, -7, -2.4), (0, 0, 0), 2.5, 90, (1, .80, .72))
camera((0, -24, .75), (0, 0, 1.10), 134, fstop=9, focus=(0, -.6, 1.3)); shoot()
