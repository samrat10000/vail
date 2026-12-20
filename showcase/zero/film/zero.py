# The Zero, our own rival: a man with no power at all. Open indigo vest, white dhoti, ochre sash, steel whip sword (urumi) and a punch dagger (katar).
# Runs inside upgrade.py (--extra). Helpers, head and hair blades come from the vampire's file.
from math import exp as exp_
HERE = Path(opt('--extra')).resolve().parent; VP = HERE.parents[1]/'lastbow/film/vampire.py'; src_ = VP.read_text(encoding='utf8'); cut_ = lambda a, b: src_[src_.index(a):src_.index(b)]
exec(compile(cut_('# The vampire', '# ---- head').replace("Path(opt('--extra')).resolve().parent/'tex'", 'VP.parent/"tex"'), 'vampire.py', 'exec'))
def image(k, f, vec=None, data=False):
    n = k.n('TexImage', extension='REPEAT'); p_ = HERE/'tex'/f; n.image = bpy.data.images.load(str(p_ if p_.exists() else TEX/f)); n.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; k.l(vec or k.n('UVMap').outputs[0], n.inputs[0]); return n.outputs[0]
def flesh(name, tex=None):
    """warm skin with pores, colour patches and a little sweat"""
    k = N(name); B = k.b.inputs; n_ = k.noise(2.4, 7, rough=.6); c = image(k, tex) if tex else k.mix(k.ramp(n_, .30, .70), (.27, .112, .056), (.40, .182, .098)); k.l(c, B['Base Color']); k.l(k.math('SUBTRACT', .60, k.math('MULTIPLY', k.ramp(k.noise(3.5, 6), .45, .65), 0 if tex else .22)), B['Roughness']); B['Specular IOR Level'].default_value = .16 if tex else .36
    B['Subsurface Weight'].default_value = .09; B['Subsurface Radius'].default_value = (.12, .04, .02); B['Subsurface Scale'].default_value = .10; k.l(k.bump(k.noise(90, 4, rough=.6), .10, .004), B['Normal']); return k.m
face, skin = flesh('Face print', 'cocky.png'), flesh('Body skin print')
hairm, streak = hair_print('Hair print z', (.060, .038, .028), (.010, .007, .006)), None
def linen(name, c, c2, rough=.85):
    """hand woven cotton: visible threads, dust in the folds"""
    k = N(name); B = k.b.inputs; uv = k.n('UVMap').outputs[0]; d_ = k.noise(1.4, 7, rough=.65); k.l(k.mix(k.ramp(d_, .34, .68), c2, c), B['Base Color']); B['Roughness'].default_value = rough; B['Sheen Weight'].default_value = .25; B['Specular IOR Level'].default_value = .2; k.l(k.bump(k.noise(2.6, 5), .30, .05, k.bump(k.noise(130, 3), .22, .004)), B['Normal']); return k.m
indigo, cream, ochre, wrapm = linen('Indigo print', (.022, .036, .105), (.012, .018, .05)), linen('Dhoti print', (.66, .58, .45), (.42, .34, .24)), linen('Ochre print', (.50, .155, .018), (.28, .075, .012), .7), linen('Wrap print', (.58, .50, .38), (.36, .29, .20))
zari = cloth_print('Border print', (.30, .075, .012), 'trim.png', (.80, .50, .16), 1, 1, .55, .30, raised=.8); hide = tint('Strap leather', (.075, .030, .012), .45); brass, steel = tint('Brass metal', (.66, .40, .13), .30, 1), tint('Steel metal', (.56, .58, .60), .20, 1); bone = tint('Claw bone', (.70, .60, .42), .35)

exec(compile(cut_('def skull', 'for s_ in (-1, 1):                                                             # long pointed ears').replace("'Neck', 'Torso'", "'Neck', 'Torso'"), 'head', 'exec'))
for s_ in (-1, 1):                                                             # human ears with a brass ring
    v, f, n, m = [], [], 14, 10
    for i in range(m+1):
        t = i/m; w = .105*sin(pi*min(1, .10+t*.86))**.6; c = Vector((s_*(.492+.022*sin(pi*t)), .085+.02*t, .33+.25*t)); v += [c+Vector((s_*.030*sin(a), w*cos(a), .02*cos(a))) for a in np.linspace(0, 2*pi, n+1)[:-1]]
    raw('Ear', 'Head', v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m) for j in range(n)], [skin]); tubes('Ear ring', 'Head', [[(Vector((s_*.515, .075+.062*cos(b), .29+.062*sin(b))), .013) for b in np.linspace(0, 2*pi, 25)]], brass, 8)
exec(compile(cut_('HC, HR', 'for i in range(30): a'), 'hair', 'exec'))
for i in range(40): a = D(64+232*i/39)+jit(.06); blade(a, 46, q.uniform(108, 128), q.uniform(.095, .13), .0, q.uniform(.02, .10), jit(.08), jit(.25), jit(.08))
for i in range(24): a = D(50+260*i/23)+jit(.07); blade(a, 24, q.uniform(86, 108), q.uniform(.095, .13), .05, q.uniform(.16, .30), jit(.14), jit(.35), jit(.16))
for i in range(22): a = D(38+284*i/21)+jit(.09); blade(a, 6, q.uniform(56, 92), q.uniform(.090, .13), .10, q.uniform(.24, .44), jit(.24), jit(.4), jit(.30))
for a, th1, w, bd, fl, cu in ((-58, 104, .090, -.10, .08, -.06), (-40, 86, .085, -.20, .10, -.10), (-24, 76, .080, -.24, .10, -.12), (-9, 70, .075, -.22, .12, -.10), (3, 88, .052, .05, .06, .05), (12, 70, .080, .20, .12, .10), (27, 80, .085, .26, .10, .12), (42, 92, .090, .20, .08, .10), (58, 106, .090, .10, .08, .06)): blade(D(a), 8, th1, w, .07, fl, cu, (.2 if a > 4 else -.2), bd)
V_, U_, F_ = [], [], []
for v, u, f in LOCK[0]: n0 = len(V_); V_ += v; U_ += u; F_ += [tuple(i+n0 for i in g) for g in f]
raw('Hair', 'Head', V_, F_, [hairm], True, U_); v, f, u, na, nt = [], [], [], 72, 26
for j in range(nt+1):
    for i in range(na): a = 2*pi*i/na; fr = max(0, cos(a)); p, _ = onhead(a, (104-54*fr**.45)*j/nt, -.045); v.append(p); u.append((i/na*12, .36))
raw('Scalp', 'Head', v, [(j*na+i, (j+1)*na+i, (j+1)*na+(i+1) % na, j*na+(i+1) % na) for j in range(nt) for i in range(na)], [hairm], True, u)
for L_, sd in ((1.15, -.10), (1.0, .12), (.85, .02)):                           # tied tail of hair at the neck
    sheet('Tail hair', 'Head', lambda u, v, L_=L_, sd=sd: ((u-.5)*.26*(1-v**2.2)*(1+.3*sin(pi*v))+sd*(.3+v)+.05*sin(v*7+sd*9), .66+.16*sin(pi*min(1, v*1.1))+.05*cos((u-.5)*3)+.5*abs(sd)*v, .40-L_*v), 12, 24, hairm, .05)
tubes('Tail cord', 'Head', [[(Vector((.15*cos(b), .70+.085*sin(b), .34-.03*k)), .022) for b in np.linspace(0, 2*pi, 25)] for k in range(3)], ochre, 8)
def band_(u, v): a = 2*pi*u+pi; n = 2.6; r = (abs(sin(a))**n+abs(cos(a))**n)**(-1/n); return (sin(a)*r*.585, .02-cos(a)*r*.615, .80+.06*cos(a)*-1+.105*v+.012*sin(9*a+3*v))
sheet('Head band', 'Head', band_, 120, 6, ochre, .03)
for o in [o for o in J['Head'].children if o.type == 'MESH']: o.data.transform(Matrix.Translation((0, 0, .17)))

# ---- body: bare chest under an open vest
block('Chest', 'Torso', (0, .01, 0), (1.94, .94, 1.98), skin, .12, 7, True)
def hill(x, z, x0, z0, sx, sz, p=2.): return exp_(-abs((x-x0)/sx)**p-abs((z-z0)/sz)**p)
def front(u, v):
    x, z = (u-.5)*1.86, .96-1.80*v; ax = abs(x); d = .115*hill(ax, z, .43, .40, .36, .27, 3.2)+.018*hill(ax, z, .40, .18, .30, .06)-.030*hill(x, z, 0, .35, .045, .42)+.026*hill(ax, z, .42, .80, .40, .035)-.022*hill(ax, z, .30, .72, .34, .04)
    for k in range(3): d += (.082-.008*k)*hill(ax, z, .175, -.03-.265*k, .135, .115, 3.)
    d += .022*hill(ax, z, .52, -.30, .13, .40, 2.5)-.045*hill(x, z, 0, -.42, .032, .50); e = max(0, ax-.80)/.13; return (x, -.470-d*max(0, 1-e)+.05*e*e*(e < 1.2), z)
o = sheet('Muscle', 'Torso', front, 150, 170, skin, 0); del o['dress']
exec(compile(cut_('def box_loop', "for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):\n    wrap('Cuff'"), 'loops', 'exec'))
body = box_loop(.99, .50)
wrap('Vest', 'Torso', body, .985, -.72, .030, .050, indigo, 2, .03, n=200, nv=40, u0=-.419, u1=.419, hem=lambda u: .02*sin(u*50))
for s_ in (-1, 1): wrap('Vest border', 'Torso', body, .985, -.72, .062, .078, zari, 1, .014, n=14, nv=50, u0=s_*.419-.0, u1=s_*.385)
for o in [o for o in bpy.data.objects if o.name.startswith('Vest border')]:
    for d in o.data.uv_layers[0].data: a_, b_ = d.uv; d.uv = (b_*1.0, a_)
wrap('Vest hem', 'Torso', body, -.60, -.725, .052, .060, zari, 5, .014, n=200, nv=4, u0=-.419, u1=.419)
for s_ in (-1, 1): sheet('Shoulder cloth', 'Torso', lambda u, v, s_=s_: (s_*(.52+.47*u), -.56+1.10*v, 1.005+.035*sin(pi*v)+.02*sin(pi*u)), 10, 20, indigo, .03)
tubes('Cord', 'Torso', [[(Vector((.40*sin(a), (-.60 if cos(a) > 0 else .0)+(.0 if cos(a) > 0 else .1)-.0, 1.0-.42*max(0, cos(a))**.8)), .014) for a in np.linspace(-pi/2, pi/2, 50)]], hide, 8)                                                            # claw on a cord
for s_ in (-1, 1): tubes('Claw', 'Torso', [[(Vector((s_*(.03+.10*sin(pi*t)*.8), -.615-.02*sin(pi*t), .56-.24*t)), .038*(1-t**1.5)**.8+.002) for t in np.linspace(0, 1, 16)]], bone, 10)
gem('Claw cap', 'Torso', (0, -.60, .575), (.075, .04, .04), brass)
for k in range(4): wrap('Sash', 'Torso', body, -.66-.085*k, -.76-.085*k, .050+.02*(k % 2), .075-.015*(k % 2), ochre, 1, .035, hem=lambda u, k=k: .035*sin(2*pi*u*2+k*1.7), n=160, nv=6)
block('Sash knot', 'Torso', (-.50, -.66, -.84), (.26, .20, .24), ochre, .09, 6, rot=(0, 14, 8))
for k, (x0, l, w) in enumerate(((-.62, 1.25, .22), (-.42, 1.0, .19))): sheet('Sash coat tail', 'Torso', lambda u, v, x0=x0, l=l, w=w: (x0+(u-.5)*w*(1+.5*v)+.05*sin(v*6+x0*9), -.72-.07*sin(pi*v)+.035*cos(u*9), -.90-l*v), 14, 40, ochre, .022)
sheet('Dhoti fall', 'Torso', lambda u, v: ((u-.5)*.62*(1+.25*v), -.60-.05*abs(sin(u*pi*7))-.05*v, -.95-.95*v-.10*sin(pi*u)), 90, 20, cream, .02)
def muscle(s_):
    def f(u, v):
        z = .04-1.98*v; t = 2*pi*u+pi/2; n = 5; r = (abs(cos(t))**n+abs(sin(t))**n)**(-1/n); fr = max(0, -sin(t)); bk = max(0, sin(t)); out = max(0, s_*cos(t)); g = lambda z0, sz: exp_(-((z-z0)/sz)**2)
        w = .425+.030*g(-.22, .20)+.018*g(-.62, .20)-.020*g(-.98, .09)+.022*g(-1.22, .17)-.030*g(-1.62, .12)+.02*g(-1.85, .10); e = .075*g(-.24, .19)*out**2+.095*g(-.62, .15)*fr**2+.080*g(-.62, .20)*bk**2-.040*g(-.43, .045)*(out+fr*.6)+.035*g(-1.20, .16)*fr
        return (r*cos(t)*(w+e), r*sin(t)*(w+.01+e), z)
    return f
arm_, leg_ = box_loop(.44, .45, 6), box_loop(.47, .48, 6)
for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):
    o = sheet('Arm muscle', a, muscle(s_), 90, 110, skin, 0); del o['dress']; block('Arm top', a, (0, 0, -.02), (.88, .90, .16), skin, .07, 6, True); block('Hand', a, (0, 0, -1.80), (.86, .88, .40), skin, .10, 7, True)
    for k in range(9): wrap('Wrist wrap', a, arm_, -1.02-.066*k, -1.11-.066*k, .030+.010*(k % 2), .038, wrapm, 1, .018, hem=lambda u, k=k: .030*sin(2*pi*u+k*2.1), n=90, nv=3)
    for k in range(3): block('Knuckle wrap', a, (0, -.005, -1.69-.0*k), (.92+.01*k, .94, .10), wrapm, .03, 3, rot=(4*k-4, 3-3*k, 0))
    if s_ < 0: wrap('Armlet', a, arm_, -.40, -.50, .052, .052, brass, 1, .035, n=90, nv=4); tubes('Armlet coil', a, [[(Vector((*arm_(t, .075), -.36-.05*t*3+.0)), .016) for t in np.linspace(0, 2.95, 180)]], brass, 8)
    else: tubes('Arm cord', a, [[(Vector((*arm_(t, .060), -.42-.03*t)), .014) for t in np.linspace(0, 3, 160)]], ochre, 6)
for s_, l in ((-1, 'Leg_L'), (1, 'Leg_R')):
    def bag(u, v): t = 2*pi*u+pi/2; n = 4; r = (abs(cos(t))**n+abs(sin(t))**n)**(-1/n); pl = .022*sin(u*2*pi*17+2*sin(v*5)); w = .470+.060*sin(pi*min(1, v*1.02))**.8-.04*max(0, v-.86)/.14+pl*(.4+.6*v)*(1 if v < .95 else .4); return (r*cos(t)*w, r*sin(t)*(w+.01), .03-1.26*v-.05*sin(2*pi*u)*v)
    sheet('Dhoti leg', l, bag, 220, 40, cream, .02); wrap('Dhoti border', l, leg_, -1.15, -1.25, .030, .012, zari, 4, .012, n=120, nv=4); block('Shin', l, (0, .0, -1.48), (.84, .86, .86), skin, .12, 7, True)
    for k in range(6): wrap('Shin wrap', l, box_loop(.425, .435, 6), -1.22-.075*k, -1.32-.075*k, .028+.010*(k % 2), .034, wrapm, 1, .018, hem=lambda u, k=k: .030*sin(2*pi*u+k*2.4), n=90, nv=3)
    block('Foot', l, (0, -.035, -1.84), (.88, .98, .22), skin, .09, 7, True); block('Sole', l, (0, -.04, -1.965), (.94, 1.06, .07), hide, .028)
    for k in range(5): block('Toe', l, (-.33+.165*k, -.53+.012*abs(k-2)**1.6, -1.875), (.145, .16, .13), skin, .055, 5, True)
    for z_, y_ in ((-1.74, -.16), (-1.74, .18)): wrap('Sandal strap', l, box_loop(.44, .49, 6), z_, z_-.09, .012, .016, hide, 1, .022, hem=lambda u, y_=y_: .05*sin(2*pi*u+(0 if y_ < 0 else pi)))
# ---- the one blade that power cannot stop: katar on the left fist
A_ = 'Arm_R'
for x in (-.30, .30): block('Katar bar', A_, (x, -.0, -1.86), (.055, .16, .70), steel, .02, 4)
block('Katar yoke', A_, (0, 0, -2.17), (.80, .26, .10), brass, .035, 4); gem('Katar stud', A_, (0, -.13, -2.17), (.06, .03, .035), brass)
def katar(z0, z1, w, th):
    v, f, n = [], [], 26
    for i in range(n+1): t = i/n; h = w*(1-t**2.4)*(1-.10*sin(pi*t))+.002; r_ = th*(1-.75*t)+.002; z = z0+(z1-z0)*t; v += [(-h, 0, z), (-h*.30, -r_, z), (0, -r_*.55, z), (h*.30, -r_, z), (h, 0, z), (h*.30, r_, z), (0, r_*.55, z), (-h*.30, r_, z)]
    return v, [(i*8+j, i*8+(j+1) % 8, (i+1)*8+(j+1) % 8, (i+1)*8+j) for i in range(n) for j in range(8)]
v, f = katar(-2.20, -3.75, .27, .050); raw('Katar blade', A_, v, f, [steel], False)
# ---- hilt of the whip sword in the right fist. The ribbons themselves are built per shot
A_ = 'Arm_L'; tubes('Grip', A_, [[(Vector((0, 0, -1.98-.30*t)), .085+.012*sin(t*26)) for t in np.linspace(0, 1, 40)]], hide, 18)
tubes('Guard', A_, [[(Vector((.27*cos(b), .27*sin(b), -2.30)), .035) for b in np.linspace(0, 2*pi, 41)]], brass, 10); block('Guard plate', A_, (0, 0, -2.30), (.40, .40, .06), brass, .028, 4); block('Socket', A_, (0, 0, -2.40), (.30, .14, .18), brass, .04, 4)
print('REPORT zero: hair blades', len(LOCK[0])); bpy.context.view_layer.update()
