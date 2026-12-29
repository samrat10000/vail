"""THE HUNT, movement. Run by hunt.py (same names) when ANIM=lo:hi:step is set. One scene is built per shot, then every frame moves it.
Rules used: strong poses, wind-up, fast strike, overshoot, hold (tasks/warden/RULEBOOK.md)."""
import json
def nearest(C, v, n=4000): return np.concatenate([np.argmin(((v[i:i+n, None].astype('f4')-C[None].astype('f4'))**2).sum(-1), 1) for i in range(0, len(v), n)])
FPS = 24; DUR = {1: 2., 2: 3., 3: 2.5, 4: 2., 5: 2.5, 6: 2., 7: 2., 8: 3., 9: 3., 10: 3., 11: 2.}[N_]
A3 = lambda x: np.array(x, 'f8')
def tw(t, *K):
    """keys (time, value, ease): s smooth, l linear, i accelerate, o fast then settle, b overshoot"""
    if t <= K[0][0]: return A3(K[0][1])
    for a, b in zip(K, K[1:]):
        if t <= b[0]:
            u = (t-a[0])/(b[0]-a[0]); e = b[2] if len(b) > 2 else 's'
            u = {'s': u*u*(3-2*u), 'l': u, 'i': u*u*u, 'o': 1-(1-u)**3, 'b': 1+2.2*(u-1)**3+1.2*(u-1)**2}[e]; return A3(a[1])+(A3(b[1])-A3(a[1]))*u
    return A3(K[-1][1])
def bump(t, t0, up=.04, down=.5): return 0. if t < t0 else (t-t0)/up if t < t0+up else max(0., 1-(t-t0-up)/down)**2
def flick(t, *ts):                                                   # lightning: one strike that stutters inside a quarter of a second, then fades
    o = 0.
    for t0 in ts:
        d = t-t0
        if d >= -.001: o = max(o, 1. if d < .06 else .55 if d < .13 else .8*np.exp(-(d-.13)*7))
    return float(o)
def shake(t, *ts):
    a = sum(bump(t, t0, .02, .45)*k for t0, k in ts); return a*A3((sin(t*71)+.5*sin(t*113+1), sin(t*63+2)+.5*sin(t*127), sin(t*83+4)+.4*sin(t*101)))
hh = lambda t, a=1.: a*A3((.05*sin(t*2.1+N_)+.02*sin(t*5.3), .03*sin(t*1.7+2), .05*sin(t*2.6+1)+.02*sin(t*4.7)))      # a hand holds the camera
B = {k: A3(SH[k]) for k in ('v', 'rot', 'L', 'R', 'legs', 'h', 'f')}; B['cam'], B['at'] = A3(cam_), A3(at_); off = lambda k, *d: B[k]+A3(d)
RIG0 = VV.rig.location.copy()
def P(t):
    """everything that moves, for one moment"""
    p = dict(v=B['v'], rot=B['rot'], L=B['L'], R=B['R'], legs=B['legs'], head=SH['head'], cam=B['cam'], at=B['at'], lens=SH['lens'], roll=SH['roll'], h=B['h'], f=B['f'], jaw=SH['jaw'], eye=1., scroll=0., flash=0., wave=1., wspd=5., chain=None, imp=0, hr=0.)
    kick = 5*sin(t*9); fly = lambda: p.update(v=p['v']+A3((.25*sin(t*3.1), 0, .22*sin(t*4.3+1))), rot=p['rot']+A3((2*sin(t*4.3), 5*sin(t*3.1+.6), 2*sin(t*2.3))), legs=p['legs']+A3((kick, -kick)))
    if N_ == 1:
        p.update(scroll=40*t, v=tw(t, (0, off('v', -1.5, 9, -4.)), (.5, B['v'], 'b'), (1.45, off('v', .1, -.3, .1)), (2., off('v', -1.2, -2.8, -.6), 'i')), rot=B['rot']+tw(t, (0, (14, 24, 0)), (.5, (0, 0, 0), 'b'), (1.5, (0, 0, 0)), (2., (6, -26, 0), 'i')),
                 h=tw(t, (0, off('h', 0, 46, -12)), (.62, off('h', 0, 14, -2)), (1.25, B['h'], 'o'), (1.5, off('h', 0, 5, 1)), (2., off('h', -1, -24, -6), 'i')), jaw=float(tw(t, (0, 4), (1.3, 6), (1.5, 2), (1.85, 40, 'o'), (2., 42))), eye=float(tw(t, (0, 0), (.62, 0), (.70, 1.5, 'l'), (.95, 1.))), flash=flick(t, .62))
        p['at'] = B['at']+tw(t, (0, (0, 0, -1.2)), (.6, (0, 0, 0), 'o'), (2., (-.2, 0, .3))); p['cam'] = B['cam']+tw(t, (0, (-2.2, -1.5, -1.2)), (.6, (0, 0, 0), 'o'), (2., (1.5, .4, .5)))+shake(t, (.04, .12)); fly()
    elif N_ == 2:
        p.update(scroll=36*t, h=tw(t, (0, off('h', 0, 14, -13)), (.9, off('h', 0, 2, -2), 'o'), (1.5, B['h']), (1.75, off('h', 0, 5, -4)), (1.98, off('h', -1.2, -6., 14), 'i'), (2.2, off('h', -1, -5, 11.5), 'o'), (3., off('h', 1, 6, -1))), jaw=float(tw(t, (0, 5), (.9, 34, 'o'), (1.75, 46), (1.92, 48), (2.0, 1, 'i'), (2.4, 3), (3., 24))),
                 v=tw(t, (0, off('v', -.4, 2, -1.5)), (1.4, B['v']), (1.78, off('v', .3, .6, -.5)), (2.02, off('v', -1., -1.6, 3.0), 'b'), (3., off('v', .2, -.5, 1.6))), rot=B['rot']+tw(t, (0, (0, 0, 0)), (1.78, (4, 8, 0)), (2.02, (-14, -34, 0), 'b'), (3., (0, 4, 0))), flash=flick(t, .25, 2.0))
        p['cam'] = B['cam']+tw(t, (0, (-5.5, -3, 3.5)), (1.6, (-.8, -.4, .3)), (3., (-1.2, 1.6, -4.0)))+shake(t, (2.0, .30)); p['roll'] = SH['roll']+float(tw(t, (0, -16), (1.6, 0), (3., 12))); fly()
    elif N_ == 3:
        p.update(scroll=42*t, h=tw(t, (0, off('h', -5, 26, -4)), (.55, off('h', -1, 6, 0), 'o'), (.72, off('h', -2, 9, 0)), (.92, off('h', 1.8, -3, -.5), 'i'), (1.25, off('h', -2, 6, 0), 'o'), (1.62, off('h', -2.5, 9, .5)), (1.84, off('h', 2.4, -5, -1), 'i'), (2.5, off('h', -1, 5, 0), 'o')), jaw=float(tw(t, (0, 10), (.55, 34, 'o'), (.82, 40), (.92, 2, 'i'), (1.05, 3), (1.5, 38, 'o'), (1.74, 44), (1.84, 1, 'i'), (2.05, 3), (2.5, 20))),
                 v=tw(t, (0, off('v', -3.0, 1, -1)), (.6, B['v'], 'b'), (.95, off('v', .5, -1.4, .9), 'o'), (1.5, off('v', 0, 0, 0)), (1.88, off('v', -.6, -2.2, 1.5), 'o'), (2.5, off('v', -.6, -.6, .6))), rot=B['rot']+tw(t, (0, (6, -34, 0)), (.6, (0, 0, 0), 'b'), (.95, (0, 12, 0), 'o'), (1.5, (0, 0, 0)), (1.88, (0, 26, 0), 'b'), (2.5, (0, 4, 0))), flash=flick(t, .92, 1.84))
        p['cam'] = B['cam']+tw(t, (0, (-4, -4, -2.5)), (.8, (0, 0, 0), 'o'), (2.5, (2.4, 2.4, 2.6)))+shake(t, (.92, .16), (1.84, .3)); p['roll'] = SH['roll']+float(tw(t, (0, -22), (.6, 0), (2.5, 5))); fly()
    elif N_ == 4:
        p.update(scroll=40*t, h=B['h']+A3((.7*sin(t*3), 0, .6*sin(t*4+1))), v=tw(t, (0, off('v', 0, -3, 0)), (.9, off('v', -.3, 7.5, .3)), (1.25, off('v', -.3, 8.5, .3)), (1.7, off('v', .4, -9, 1.2), 'i'), (2., off('v', .5, -15, 1.8), 'o')), jaw=float(tw(t, (0, 34), (.9, 42), (1.5, 40), (1.93, 7, 'i'), (2., 4, 'o'))), flash=flick(t, .2, 1.3), wave=.5)
        fly()
    elif N_ == 5:
        p.update(scroll=44*t, v=B['v']+tw(t, (0, (-1., 6, 5)), (.55, (0, 0, -.3), 'b'), (1.5, (.2, 0, .1)), (2.0, (0, -1, .2)), (2.5, (.8, -3.4, 2.4), 'i')), rot=B['rot']+tw(t, (0, (16, 14, 0)), (.55, (0, 0, 0), 'b'), (2., (0, 0, 0)), (2.5, (-18, -20, 0), 'i')), h=tw(t, (0, off('h', 4, 30, 14)), (.8, off('h', 0, 5, 1), 'o'), (1.7, B['h']), (1.95, off('h', 0, 5, 3)), (2.22, off('h', -3, -12, -5), 'i'), (2.5, off('h', -3, -9, -4), 'o')), jaw=float(tw(t, (0, 16), (.8, 40, 'o'), (1.7, 44), (2.1, 48), (2.22, 3, 'i'), (2.5, 6))), flash=flick(t, .5))
        p['cam'] = B['cam']+tw(t, (0, (4.5, -3.5, 7)), (.6, (0, 0, 0), 'o'), (2.5, (-2.4, 1.2, .5)))+shake(t, (2.22, .3))+shake(t, (.5, .08)); p['roll'] = SH['roll']+float(tw(t, (0, 8), (2.5, -3))); fly()
    elif N_ == 6:
        p.update(h=tw(t, (0, off('h', 0, 3.2, .6)), (2., off('h', 0, -.8, -.2))), jaw=float(tw(t, (0, 9), (1.1, 15), (2., 12))), cam=B['cam']+tw(t, (0, (5.5, -11, -3.5)), (1.2, (.8, -1.6, -.4), 'o'), (2., (0, .6, .15))), v=B['v']+A3((0, 0, .10*sin(t*2.2))), head=SH['head']+float(tw(t, (0, 8), (.3, 8), (1., 0))), flash=flick(t, .05), wave=.35, wspd=1.8)
        p['R'] = B['R']+tw(t, (0, (0, 0)), (1.3, (0, 0)), (1.9, (10, -5)))
    elif N_ == 7:
        p.update(chain=float(tw(t, (0, .0), (.55, .0), (.92, 1., 'i'), (2., 1.))), cswing=float(np.exp(-max(0, t-.92)*2.6)*sin(max(0, t-.92)*13)), h=tw(t, (0, off('h', 0, 6, 0)), (2., B['h'])), jaw=float(tw(t, (0, 7), (1.1, 9), (2., 26))), R=B['R']+tw(t, (0, (0, 0)), (.38, (0, 0)), (.50, (-3, 0)), (.60, (2.5, 0), 'b'), (.8, (0, 0))), cam=B['cam']+tw(t, (0, (0, -.5, .5)), (.5, (0, -.3, .4)), (1.1, (0, 0, 0), 'o'), (2., (.05, .25, -.1))), flash=flick(t, .92)*.7, wave=.4, wspd=2., eye=float(tw(t, (0, .8), (.92, .8), (1., 1.25, 'l'), (2., 1.)))); p['cam'] = p['cam']+shake(t, (.92, .03))
    elif N_ == 8:
        thr = lambda d: float(tw(t-d, (0, 0), (.42, -1.), (.60, 1.12, 'i'), (.80, 1., 'o'), (1.45, 1.), (1.62, .72, 'o'), (3., .66))); a0, a1 = thr(0.), thr(.05); mix = lambda r, a: r+(A3((-55, 34))-r)*np.clip((1-a)/2, -.1, 1)
        p.update(chain=float(tw(t, (0, 0), (.54, 0), (.78, 1., 'l'))), wrap=float(tw(t, (0, 0), (.78, 0), (1.18, 1., 'o'))), L=mix(B['L'], a1), R=mix(B['R'], a0), rot=B['rot']+tw(t, (0, (10, 0, 0)), (.42, (22, -10, -24)), (.62, (-12, 6, 10), 'i'), (.85, (0, 0, 0), 'o'), (1.45, (0, 0, 0)), (1.65, (-20, 4, 0), 'b'), (3., (-14, 0, 0))), v=B['v']+tw(t, (0, (-1.2, -1.5, 0)), (.42, (-1.0, -2.2, -.4)), (.65, (0, 0, 0), 'o'), (1.45, (.2, .4, 0)), (1.68, (-.7, -2.0, -.7), 'b'), (3., (-.3, -1.2, -.4))),
                 h=tw(t, (0, off('h', 2, 30, 6)), (.72, off('h', 0, 2, 0)), (.78, B['h'], 'l'), (.90, B['h'], 'l'), (1.12, off('h', 3.5, 8, 3.5), 'o'), (1.45, off('h', 1, 2, 0)), (1.70, off('h', -3, -3, -2.5), 'b'), (2.3, off('h', 1.6, 2, 1.5)), (3., off('h', -1, 0, -.8))), jaw=float(tw(t, (0, 40), (.78, 44), (.90, 44), (1.12, 13, 'i'), (3., 10))), hr=float(tw(t, (0, 0), (.9, 0), (1.12, 13, 'o'), (1.7, -12, 'b'), (2.3, 9), (3., -5))), flash=flick(t, .79), imp=int(abs(t-.7917) < .02))
        p['cam'] = B['cam']+tw(t, (0, (.6, -1.5, .3)), (.55, (.3, -1., .2)), (.8, (0, 0, 0), 'o'), (3., (-.2, .4, 0)))+shake(t, (.83, .34), (1.62, .16)); p['roll'] = SH['roll']+float(tw(t, (0, 10), (.55, 8), (.82, 0, 'b'), (3., -3)))
    elif N_ == 9:
        dr = lambda *k: tw(t, *k)
        p.update(chain=1., wrap=1., rot=B['rot']+dr((0, (22, 6, 0)), (.55, (30, 6, -8)), (.80, (-16, -8, 6), 'i'), (1.05, (0, 0, 0), 'o'), (3., (4, 0, 4))), L=B['L']+dr((0, (-30, 0)), (.55, (-46, 0)), (.80, (14, 0), 'i'), (1.05, (0, 0), 'o'), (3., (-6, 0))), R=B['R']+dr((0, (-22, 0)), (.57, (-44, 0)), (.84, (16, 0), 'i'), (1.1, (0, 0), 'o'), (3., (-8, 0))), v=B['v']+dr((0, (1.0, 2.2, .6)), (.55, (1.2, 2.8, .8)), (.82, (-.3, -.9, -.4), 'i'), (1.05, (0, 0, 0), 'o'), (3., (.6, -.4, -1.5))),
                 h=dr((0, off('h', 2, 8, 9)), (.62, off('h', 2, 8, 9.5)), (.95, off('h', -.5, -1, -2.), 'i'), (1.2, B['h'], 'o'), (1.7, off('h', 0, 0, -2)), (3., off('h', 9, 3, -46), 'i')), jaw=float(dr((0, 6), (.75, 5), (1.0, 40, 'o'), (3., 34))), hr=float(dr((0, 14), (.7, 16), (.98, -14, 'i'), (1.3, 0, 'o'), (3., -26, 'i'))), flash=flick(t, .92, 2.3), imp=int(abs(t-.9583) < .02))
        p['at'] = B['at']+dr((0, (0, 0, 3)), (.9, (0, 0, 3)), (1.3, (0, 0, 0)), (1.8, (0, 0, -1)), (3., (0, 0, -27), 'i')); p['cam'] = B['cam']+shake(t, (.96, .25))
    elif N_ == 10:
        T0 = .46; p.update(chain=1., wrap=1., h=tw(t, (0, off('h', 0, 5, 58)), (T0, B['h'], 'i'), (T0+.16, off('h', 0, 0, -6), 'o'), (1.2, off('h', 0, 0, .8)), (3., B['h'])), hr=float(tw(t, (0, -16), (T0, 0), (.8, 7, 'o'), (3., 5))), jaw=float(tw(t, (0, 34), (T0, 22), (T0+.12, 5, 'o'), (3., 8))), eye=float(tw(t, (0, 1.), (1.4, 1.), (2.3, .12), (3., .1))), v=tw(t, (0, off('v', 0, 4, 11)), (T0+.1, off('v', 0, 0, 0), 'o'), (3., off('v', 0, 0, -1.6))), flash=flick(t, T0), imp=int(abs(t-T0) < .021), wave=.5, wspd=2.)
        p['cam'] = B['cam']+shake(t, (T0, .8))+tw(t, (0, (0, 0, 0)), (.7, (0, 0, 0)), (3., (-1.6, 7.0, 1.4))); p['at'] = B['at']+tw(t, (0, (0, 0, 26)), (T0, (0, 0, 2), 'i'), (T0+.25, (0, 0, 0), 'o'), (3., (0, 0, .5)))
    elif N_ == 11:
        p.update(chain=1., cam=tw(t, (0, (2.6, -16.5, -32.4)), (.45, (2.3, -17.2, -32.5)), (1.3, B['cam']+A3((0, 1, 0)), 's'), (2., B['cam'])), at=tw(t, (0, (-1.0, -3.8, -30.4)), (.45, (-1.0, -3.8, -30.3)), (1.3, B['at'])), eye=float(tw(t, (0, 0), (1.42, 0), (1.50, 1.6, 'l'), (1.75, 1.1))), flash=.8*flick(t, 1.46), head=SH['head']+float(tw(t, (0, 5), (1.52, 5), (1.68, -6, 'b'))), wave=.0, wspd=1.)
    p['cam'] = p['cam']+(0 if SH.get('mouth') else hh(t, .3 if SH.get('macro') else 1.)); return p
# ------------------------------------------------------------ parts that can move
ENV = empty('Env')
for o in list(bpy.data.objects):
    if o.name.split('.')[0] in ('Wall', 'River', 'Chunk', 'Hill', 'Town') : o.parent = ENV
CH = [o for o in bpy.data.objects if o.name.startswith('Chunk')]; CR = [(o.location.copy(), o.rotation_euler.copy()) for o in CH]
for o in [o for o in bpy.data.objects if o.name.startswith('Chain')]: bpy.data.objects.remove(o)
def co(o): v = np.empty(len(o.data.vertices)*3, 'f4'); o.data.vertices.foreach_get('co', v); return v.reshape(-1, 3)
def put(o, v): o.data.vertices.foreach_set('co', np.asarray(v, 'f4').ravel()); o.data.update()
J0 = SH['jaw']; JE = empty('JawE', parent=HD)
def cutoff(o, mask):
    """move the masked vertices of o to a new object that hangs on the jaw"""
    v = co(o); n = len(o.data.polygons); f = np.empty(n*4, 'i4'); o.data.loops.foreach_get('vertex_index', f); f = f.reshape(-1, 4); a = mask[f[:, 0]]; idx = np.cumsum(mask)-1; idn = np.cumsum(~mask)-1; mt = o.data.materials[0]; nm = o.name
    for part, m, fx, pa in ((v[mask], a, idx, JE), (v[~mask], ~a, idn, HD)): x = mesh(nm+'J' if pa is JE else nm+'K', part, fx[f[m]], mt, pa); x.pass_index = 2; DRAG.append(x)
    DRAG.remove(o); bpy.data.objects.remove(o)
def find(n): return next(o for o in bpy.data.objects if o.name.split('.')[0] == n)
o = find('Teeth'); nv = 8*12; m_ = np.zeros(len(o.data.vertices), bool); per = 21*nv
for s_ in (0, 1): m_[s_*per+11*nv:s_*per+per] = True
cutoff(o, m_); o = find('Mane'); m_ = np.zeros(len(o.data.vertices), bool); m_[-48*15*7:] = True; cutoff(o, m_)
for n in ('Jaw', 'Tongue'): find(n).parent = JE
MANE, BEARD, WHISK = find('ManeK'), find('ManeJ'), find('Whiskers'); mane0, beard0, whisk0 = co(MANE), co(BEARD), co(WHISK); EYE = M['eye'].node_tree.nodes['Principled BSDF'] if 'Principled BSDF' in M['eye'].node_tree.nodes else next(x for x in M['eye'].node_tree.nodes if x.type == 'BSDF_PRINCIPLED')
# body: every vertex rides on the nearest point of the spine
C0 = np.array(C, 'f8')*1.; T0_, N0_, B0_ = frames(C0); FR0 = np.stack([T0_, N0_, B0_], -1); SK = []
for o in DRAG:
    if o.parent is MO: v = co(o); i_ = nearest(C0, v); loc = np.einsum('nji,nj->ni', FR0[i_], v-C0[i_]); SK.append((o, i_, loc))
print('AT body parts', [(o.name, len(i)) for o, i, _ in SK])
def headm(p):
    f_ = unit(p['f']); r_ = unit(np.cross(f_, up0)); u_ = np.cross(r_, f_); return Matrix.Translation(V(p['h']/DS))@Matrix((V(r_), V(f_), V(u_))).transposed().to_4x4()@Matrix.Rotation(D(p['hr']), 4, 'Y')@Matrix.Scale(.62, 4), f_, u_
def body(t, p):
    _, f_, u_ = headm(p); h_ = p['h']; nk = h_-f_*.30*DS+u_*.10*DS; dh = h_-B['h']; Q = []
    n = len(Bd)
    for i, b in enumerate(Bd): k = (1-(i+1)/(n+1)); a = p['wave']*min(1, (i+1)/2)*DS*.16; ph = t*p['wspd']-i*1.25; Q.append(b+dh*k**1.3+A3((a*(sin(ph)-sin(-i*1.25)*0), 0, a*.7*cos(ph*.9+1))))
    q_ = ([nk+f_*.16*DS-u_*.03*DS, nk]+Q)[::-1]; c = spline([tuple(x/DS)+(0,) for x in q_], len(C0))[:, :3].astype('f8'); T1, N1, B1 = frames(c); FR = np.stack([T1, N1, B1], -1)
    for o, i_, l in SK: put(o, c[i_]+np.einsum('nij,nj->ni', FR[i_], l))
def hair_(t, p):
    k = 1.6 if p['scroll'] else .7
    for o, v0, w in ((MANE, mane0, np.clip((-mane0[:, 1]-.4)/1.6, 0, 1)), (BEARD, beard0, np.clip((-beard0[:, 2]-.45)/.9, 0, 1)), (WHISK, whisk0, np.clip((np.abs(whisk0[:, 0])-.5)/2, 0, 1))):
        v = v0.copy(); s1 = np.sin(t*7.5*k**.5+v0[:, 1]*2.6+v0[:, 0]*1.7); s2 = np.sin(t*6.1*k**.5+v0[:, 1]*2.1-v0[:, 2]*2.3+1); v[:, 0] += w**1.5*.16*k*s1; v[:, 2] += w**1.5*.15*k*s2-(1.1*w**1.5 if o is WHISK and N_ in (10, 11) else 0); put(o, v)
# lights ride with their subject
LT = [(o, o.location.copy()) for o in bpy.data.objects if o.type == 'LIGHT']; LV = [x for x in LT if x[0].name.split('.')[0] in ('Key', 'RimL', 'RimR', 'Low')]; LM = [x for x in LT if x[0].name.split('.')[0] in ('MKey', 'MFill', 'MRim', 'In', 'Throat')]
FLA = sun('Flash', (.35 if B['cam'][1] < B['at'][1] else -.35, -.5 if B['cam'][1] < B['at'][1] else .5, -.8), 0., (.72, .84, 1.), 2); WB = S.world.node_tree.nodes['Background']; W0 = WB.inputs[1].default_value
CG = point('ChainGlow', (0, 0, 0), 0, (.16, .45, 1.), .5) if SH.get('chain') or SH.get('macro') else None
BLK = bpy.data.collections.new('Blockers'); [BLK.objects.link(o) for o in bpy.data.objects if o.type == 'MESH' and o.parent is not ENV]      # canyon walls that rush past must not switch the character lights off
for o, _ in LV+LM: o.light_linking.blocker_collection = BLK
def rigid(t):
    global HW
    p = P(t); cfg.update(T=17.6+t, s=t, pose=dict(L=tuple(p['L']), R=tuple(p['R']), legs=(9, 12), head=p['head'], lean=0, twist=(0, 0, 0))); VV.update(cfg)
    J['Leg_L'].rotation_quaternion = Euler((D(p['legs'][0]), D(8), 0)).to_quaternion(); J['Leg_R'].rotation_quaternion = Euler((D(p['legs'][1]), D(-9), 0)).to_quaternion()
    if SH.get('stand'): VV.rig.location = RIG0; VV.rig.rotation_euler = RV.to_euler()
    else: R3 = Euler([D(a) for a in p['rot']]).to_matrix(); VV.rig.rotation_euler = R3.to_euler(); VV.rig.location = V(p['v'])-R3@V((0, 0, 2.9))
    m, _, _ = headm(p); HD.matrix_basis = m; j = Matrix.Translation(V((0, .05, -.22)))@Matrix.Rotation(D(-(p['jaw']-J0)), 4, 'X')@Matrix.Translation(V((0, -.05, .22))); JE.matrix_basis = j; HW = MO.matrix_world@m
    if SH.get('mouth'): p['cam'], p['at'] = hl((.04, .42, -.25))+shake(t, (1.9, .10)), hl((-.02, 3., -.98))
    cq = (V(p['at'])-V(p['cam'])).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(p['roll'])); c.rotation_mode = 'QUATERNION'
    if c.get('lq'): cq.make_compatible(Quaternion(c['lq']))
    c['lq'] = list(cq); c.location = p['cam']; c.rotation_quaternion = cq; ENV.location = (0, p['scroll']+ENV0, 0)
    for i, (o, (l0, r0)) in enumerate(zip(CH, CR)): o.rotation_euler = (r0.x+t*(1.2+i % 3), r0.y+t*(.8+i % 2), r0.z); o.location = (l0.x, l0.y-p['scroll']*.80, l0.z-(3.*t*t if p['scroll'] else 9*t*t) + (t*4))
    return p
ENV0 = 40. if N_ == 4 else 0.
if N_ in (6, 11): pass
MOV = [VV.rig, HD, JE, c, ENV]+CH+[J[x] for x in F['PIV']]
def rkey(o, f):
    o.keyframe_insert('location', frame=f); o.keyframe_insert('rotation_quaternion' if o.rotation_mode == 'QUATERNION' else 'rotation_euler', frame=f)
# ------------------------------------------------------------ things rebuilt on every frame
def wipe(*names):
    for o in list(bpy.data.objects):
        if o.name.split('.')[0] in names: d = o.data; bpy.data.objects.remove(o); bpy.data.meshes.remove(d)
def chains(t, p):
    wipe('Chain'); q_ = p['chain']
    if q_ is None: return
    glow_ = None
    if SH.get('macro'):
        wl, al = wrist('Arm_R'); p0 = wl+al*.05; sw = p['cswing']; full = [p0-al*.3, p0+al*.5+npa((0, -.15, -.2)), p0+npa((.3+.1*sw, -.7, -1.6)), p0+npa((1.0+.3*sw, -1.7, -2.3)), p0+npa((1.7+.4*sw, -2.6, -2.0-.2*sw)), p0+npa((1.9+.5*sw, -3.4, -2.9)), p0+npa((1.2+.6*sw, -4.2, -4.0))]
        if q_ > .02: s_ = spline([tuple(x)+(0,) for x in full], 200)[:, :3]; s_ = s_[:max(12, int(200*q_))]; s_[:, 2] += (1-q_)*.6*np.linspace(0, 1, len(s_)); chain([tuple(x) for x in s_[::max(1, len(s_)//10)]], .34, r=.21); glow_ = s_[len(s_)//2]
    elif SH.get('stand'):
        wl, al = wrist('Arm_R'); lp = snout(2.3, .62, 1.0); chain(lp, .034*DS); chain([wl-al*.2, wl+npa((.4, -.1, -1.6)), (lp[-1]+wl)/2+npa((1.0, -.3, -1.8)), lp[-1]], .42); glow_ = lp[-1]
    elif q_ > .01:
        wl, al = wrist('Arm_R'); wr, ar = wrist('Arm_L'); tn = 3.2 if SH['chain'] == 'catch' else 2.4; lp = snout(tn); e0, e1 = lp[0], lp[-1]; w_ = p.get('wrap', 1)
        if w_ > .05: chain(snout(max(.35, tn*w_)), .042*DS); e1 = snout(max(.35, tn*w_))[-1]
        sg = 1. if SH['chain'] == 'catch' and t < 1.5 else .15
        for a_, al_, e, k_ in ((wl, al, e0, 1), (wr, ar, e1, -1)):
            a_ = a_-al_*.25; e = a_+(e-a_)*q_; d = e-a_; L = np.linalg.norm(d); wob = (1-min(1, w_))*L*.05+.25*np.exp(-max(0, t-.8)*3); up_ = npa((0, 0, 1)); pts_ = [a_+d*u+npa((k_*1.4*sin(pi*u), 0, -1.4*sg*sin(pi*u)))+wob*A3((sin(u*11-t*40), 0, cos(u*9-t*36)))*sin(pi*min(1, u*1.02)) for u in np.linspace(0, 1, 9)]; chain(pts_, .55)
        glow_ = (e0+e1)/2-unit(vd)*3
    for o in bpy.data.objects:
        if o.name.startswith('Chain') and o.type == 'MESH': o.pass_index = 1
    if CG and glow_ is not None: CG.location = tuple(glow_); CG.data.energy = (60 if SH.get('macro') else 2600)*(1+2.5*p['flash']*(N_ in (8, 9)))
RP = None
def water(t, p):
    """river waves that travel, the trench he cuts, the crown when the dragon lands"""
    global RP
    o = find('River'); v = co(o) if RP is None else RP; RP = v; s0 = p['scroll']; Xo, Yo = v[:, 0], v[:, 1]
    if N_ == 5:
        n = 700; x = np.linspace(-60, 60, n); u = np.linspace(-1, 1, n); y = 15+60*u+260*np.where(u > 0, u**3, .1*u**3); X, Y = np.meshgrid(x, y, indexing='ij'); X, Y = X.ravel(), Y.ravel(); P0 = np.stack([X, (Y-s0)*.6, 0*X+t*.6], -1).astype('f4'); z = -45+fnoise(P0, .13, 3, 4)*1.3+np.abs(fnoise(P0, .45, 7, 3))*.55
        yv = Y-p['v'][1]-1; g_ = np.clip((yv+1)/9, 0, 1)*np.exp(-np.maximum(yv, 0)/60)*float(tw(t, (.3, 0), (.62, 1.), (2.1, 1.), (2.5, .3))); w0 = 1.2+.20*np.maximum(yv, 0); d = np.abs(X-p['v'][0]-2.2); z = z-g_*1.6*np.exp(-(d/(w0*.8))**2)+g_*3.0*np.exp(-((d-w0-1)/(1.0+.04*np.maximum(yv, 0)))**2)*(1+.5*fnoise(P0*np.array([1, 1/.6, 1], 'f4'), .6, 11, 3)); put(o, np.stack([X, Y-s0, z], -1))
        wipe('Drops'); g = np.random.default_rng(6); n = 60000; y0 = g.uniform(0, 95, n); age = np.mod(y0+t*40, 95); keep = g.random(n) < np.exp(-age/30)*float(tw(t, (.3, 0), (.6, 1.), (2.1, 1.), (2.5, .5))); side = g.choice((-1, 1), n); u = g.random(n)**1.7; j1, j2 = g.normal(size=n), g.normal(size=n); w0 = 1.2+.20*age+1; ph = (age-t*40); cl = .55+.45*np.abs(np.sin(ph*.55+side)+.6*np.sin(ph*1.3+1))+.25*np.sin(ph*.21); hh_ = (2.0+.17*age)*np.maximum(cl, .2)
        Pp = np.stack([p['v'][0]+2.2+side*(w0+u*hh_*.62+j1*.26*(1+u*2.4)), age+p['v'][1]+1+j2*.4, -44.2+u*hh_*(1.15-.35*u)+j1*.2], 1)[keep]; r = (g.gamma(1.3, .55, n)*.024*(1+.030*age))[keep]; drops(Pp, r, np.stack([side*.5, .5+0*age, 1.1-u*1.6], 1)[keep], stretch=1.7)
    elif N_ == 10:
        T0 = .46; tau = t-T0; r_ = np.hypot(Xo-B['h'][0], (Yo-B['h'][1])*.7); base = v[:, 2] if False else -45+fnoise(np.stack([Xo, Yo*.6, 0*Xo+t*.7], -1).astype('f4'), .13, 3, 4)*1.3+np.abs(fnoise(np.stack([Xo, Yo*.6, 0*Xo+t*.9], -1).astype('f4'), .45, 7, 3))*.55; z = base
        if tau > 0: R0 = 9+15*tau**.7; a_ = 6.5*min(1, tau/.10)*np.exp(-tau*.9); z = z+a_*np.exp(-((r_-R0)/(3+tau*2))**2)*(1+.7*fnoise(np.stack([Xo, Yo, 0*Xo+t], -1).astype('f4'), .3, 12, 3))-3*np.exp(-tau*2.2)*np.exp(-(r_/8)**2)
        put(o, np.stack([Xo, Yo, z], -1)); wipe('Drops')
        if tau > .01:
            g = np.random.default_rng(6); n = 70000; a = g.random(n)*2*pi; ray_ = .55+.45*np.abs(np.sin(a*5+1)+.7*np.sin(a*11+2)+.5*np.sin(a*23))/1.6; front = 1-.70*np.exp(-((a-1.5*pi)/.75)**2); vz = (8+30*ray_*g.random(n)**.6)*front; vr = 3+g.random(n)**1.4*13; dl = g.exponential(.10, n); tt_ = np.maximum(tau-dl, 0); Z = -44.5+vz*tt_-14*tt_**2; Rr = 9+vr*tt_+g.normal(size=n)*.35; ok = (Z > -45) & (tt_ > 0)
            Pp = np.stack([B['h'][0]+Rr*np.cos(a), B['h'][1]-2+Rr*np.sin(a)*1.15, Z], 1)[ok]; vv_ = np.stack([np.cos(a)*vr, np.sin(a)*vr, vz-28*tt_], 1)[ok]; drops(Pp, (g.gamma(1.0, .55, n)*.050*(1+.5*np.minimum(tt_, 1)))[ok], vv_, stretch=2.1)
            n = 9000; f0 = np.clip((tau-.5)/.6, 0, 1); 
            if f0 > 0: Z = -45+np.mod(g.gamma(1.5, 9, n)-tau*22, 34); drops(np.stack([g.normal(size=n)*20, g.normal(size=n)*22-6, Z], 1)[:int(n*f0*max(0, 1-tau*.2))], g.gamma(1.4, .5, n)[:int(n*f0*max(0, 1-tau*.2))]*.035, np.tile([.05, 0, -1.], (int(n*f0*max(0, 1-tau*.2)), 1)), stretch=4.)
    elif p['scroll'] == 0 and N_ in (11, 9): z = v[:, 2]+.35*np.sin(Xo*.5+t*2.2+np.sin(Yo*.31+t))+.18*np.sin(Yo*.8-t*3); put(o, np.stack([Xo, Yo, z], -1))
# ------------------------------------------------------------ frames
def gpu():
    pr = bpy.context.preferences.addons['cycles'].preferences; pr.compute_device_type = 'OPTIX'; pr.get_devices(); [setattr(d, 'use', d.type == 'OPTIX') for d in pr.devices]; S.cycles.device = 'GPU'; S.cycles.denoiser = 'OPENIMAGEDENOISE'; S.cycles.denoising_use_gpu = True
q3 = q_('ANIM').split(':'); lo, hi, st = int(q3[0]), min(int(q3[1]), round(DUR*FPS)), int(q3[2]); lst = [int(x) for x in q_('LIST', '').split(',') if x] or list(range(lo, hi, st))
bpy.context.preferences.edit.keyframe_new_interpolation_type = 'LINEAR'; vd0 = vd
for f in sorted({g_ for f in lst for g_ in (f-1, f, f+1)}):
    rigid(f/FPS); [rkey(o, f) for o in MOV]
r = S.render; r.use_motion_blur = True; r.motion_blur_shutter = .5; r.fps = FPS; REFQ = [list(x) for x in Matrix.Identity(3)]
rq = ((V(B['at'])-V(B['cam'])).to_track_quat('-Z', 'Y')@Quaternion((0, 0, 1), D(SH['roll']))).to_matrix()
src2 = src_.replace("bpy.ops.render.render(write_still=True)", "None").replace("S.view_settings", "S.view_settings"); exec(src2, globals()); shoot(bounces=4, transparent=True, z=True)
if q_('DEV', 'GPU') == 'GPU': gpu()
r.use_persistent_data = True; KO = {o: o.data.energy for o, _ in LT}
for f in lst:
    out = OUT+'/%03d' % f
    if os.path.exists(out+'.exr') or os.path.exists(out+'.png'): continue
    a = time.time(); t = f/FPS; S.frame_set(f); p = P(t); m, _, _ = headm(p); HW = MO.matrix_world@m; bpy.context.view_layer.update()
    if SH.get('mouth'): p['cam'], p['at'] = hl((.04, .42, -.25)), hl((-.02, 3., -.98))
    VV.flutter(dict(cfg, T=17.6+t, s=t)); body(t, p); hair_(t, p); chains(t, p); water(t, p); EYE.inputs['Emission Strength'].default_value = SH['eye']*p['eye']
    for o, l0 in LV: o.location = l0+V(p['v']-B['v'])
    for o, l0 in LM: o.location = l0+V(p['h']-B['h'])
    FLA.data.energy = 7.*p['flash']; WB.inputs[1].default_value = W0*(1+1.6*p['flash']); c.data.lens = p['lens']
    if c.data.dof.use_dof: c.data.dof.focus_distance = (V(wrist('Arm_R')[0])-V(p['cam'])).length
    bpy.context.view_layer.update(); mw = c.matrix_world.to_3x3(); Hm = rq.transposed()@mw; bb = [o.matrix_world@V(c_) for o in VEIL for c_ in o.bound_box]; u = np.array([w2c(S, c, x) for x in bb])
    json.dump(dict(H=[list(x) for x in Hm], lens=p['lens'], lens0=SH['lens'], flash=p['flash'], imp=p['imp'], f=f, t=t, run=bool(p['scroll']), veil=[round(float(x), 3) for x in (u[:, 0].min(), u[:, 0].max(), 1-u[:, 1].max(), 1-u[:, 1].min())]), open(out+'.json', 'w')); b_ = time.time()
    r.filepath = out+'.tmp.exr'; bpy.ops.render.render(write_still=True); os.replace(out+'.tmp.exr', out+'.exr'); print('FRAME %d build %.1f render %.1f veil %s' % (f, b_-a, time.time()-b_, [round(float(x), 2) for x in (u[:, 0].min(), u[:, 0].max(), 1-u[:, 1].max(), 1-u[:, 1].min())]), flush=True)
