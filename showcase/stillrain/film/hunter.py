# The hunter, our own rival for STILL RAIN. Runs inside upgrade.py (--extra). Helpers, head and hair blades come from the vampire's file.
from math import exp as exp_
HERE = Path(opt('--extra')).resolve().parent; VP = HERE.parents[1]/'lastbow/film/vampire.py'; src_ = VP.read_text(encoding='utf8'); cut_ = lambda a, b: src_[src_.index(a):src_.index(b)]
exec(compile(cut_('# The vampire', '# ---- head').replace("Path(opt('--extra')).resolve().parent/'tex'", 'VP.parent/"tex"'), 'vampire.py', 'exec'))
def image(k, f, vec=None, data=False):
    n = k.n('TexImage', extension='REPEAT'); p_ = HERE/'tex'/f; n.image = bpy.data.images.load(str(p_ if p_.exists() else TEX/f)); n.image.colorspace_settings.name = 'Non-Color' if data else 'sRGB'; k.l(vec or k.n('UVMap').outputs[0], n.inputs[0]); return n.outputs[0]
exec(compile(cut_('def face_print', 'def hair_print').replace('face.png', 'hunter_face.png').replace('face_glow.png', 'hunter_glow.png'), 'f', 'exec')); face = face_print()
def leather(name, c, c2, rough=.5, scale=1.):
    """worn hide: dark in the folds, rubbed pale where it creases, fine grain"""
    k = N(name); B = k.b.inputs; big, mid, g = k.noise(1.1*scale, 7, rough=.62), k.noise(5*scale, 8, rough=.7), k.noise(46, 5, rough=.6); rub = k.ramp(mid, .56, .74); k.l(k.mix(rub, k.mix(k.ramp(big, .3, .7), tuple(v*.55 for v in c), c), c2), B['Base Color']); k.l(k.math('ADD', rough-.10, k.math('MULTIPLY', k.ramp(big, .3, .7), .25)), B['Roughness']); B['Specular IOR Level'].default_value = .5; B['Coat Weight'].default_value = .10; B['Coat Roughness'].default_value = .3
    k.l(k.bump(big, .30, .05, k.bump(mid, .35, .014, k.bump(g, .30, .004))), B['Normal']); return k.m
hide, hide2, strap = leather('Coat leather print', (.040, .023, .014), (.115, .066, .036)), leather('Dark leather print', (.018, .013, .010), (.06, .04, .026), .42), leather('Strap leather print', (.055, .026, .011), (.15, .075, .032), .4, 2)
felt, bone = velvet('Hat felt print', (.016, .013, .012), (.12, .10, .08), .9), velvet('Scarf print', (.42, .36, .28), (.6, .55, .45), .9); lining = velvet('Lining print', (.10, .040, .010), (.4, .2, .08), .7); brass, steel = tint('Brass metal', (.56, .36, .13), .34, 1), tint('Steel metal', (.50, .52, .55), .26, 1); trous = velvet('Trouser print b', (.030, .028, .027), (.10, .09, .08), .9); skin = tint('Neck skin b', (.62, .44, .34), .5)
hairm, streak = hair_print('Hair print b', (.055, .040, .032), (.012, .009, .008)), None
exec(compile(cut_('def skull', 'for s_ in (-1, 1):                                                             # long pointed ears'), 'head', 'exec'))
exec(compile(cut_('HC, HR', 'for i in range(30): a'), 'hair', 'exec'))
for i in range(26): a = D(70+220*i/25)+jit(.05); blade(a, 55, q.uniform(128, 158), q.uniform(.10, .13), .0, q.uniform(.0, .05), jit(.06), jit(.22), jit(.05))                   # long at the back
for i in range(20): a = D(58+244*i/19)+jit(.06); blade(a, 50, q.uniform(108, 136), q.uniform(.09, .12), .02, q.uniform(.04, .12), jit(.08), jit(.3), jit(.10))
for a, th1, w, bd, fl, cu in ((-50, 112, .085, -.10, .05, -.05), (-36, 96, .070, -.16, .06, -.06), (-20, 78, .060, -.18, .06, -.07), (24, 82, .065, .18, .06, .07), (40, 98, .075, .16, .06, .06), (55, 114, .085, .08, .05, .05)): blade(D(a), 46, th1, w, .03, fl, cu, (.16 if a > 4 else -.16), bd)
V_, U_, F_ = [], [], []
for v, u, f in LOCK[0]: n0 = len(V_); V_ += v; U_ += u; F_ += [tuple(i+n0 for i in g) for g in f]
raw('Hair', 'Head', V_, F_, [hairm], True, U_)
# ---- hat: flat wide brim that dips front and back, pinched crown
def brim(u, v): a = 2*pi*u+pi; R = .60+(1.42+.05*cos(2*a))*v*.62+.0; x, y = sin(a), -cos(a); return (x*R*1.03, .02+y*R*1.06, .935-.10*v*v*abs(cos(a))**1.5+.20*v*v*abs(sin(a))**2+.012*sin(5*a)*v*v)
sheet('Brim', 'Head', brim, 160, 18, felt, .045, felt); tubes('Brim edge', 'Head', [[(Vector(brim(u, 1)), .028) for u in np.linspace(0, 1, 161)]], hide2, 8)
def crown(u, v):
    a = 2*pi*u+pi; n = 2.6; r = (abs(sin(a))**n+abs(cos(a))**n)**(-1/n); t = min(1, v/.74); w = (.665-.085*t) if v <= .74 else .58*(1-((v-.74)/.26)**1.6); z = .92+.60*t+(0 if v <= .74 else .05*sin(pi*min(1, (v-.74)/.26*.5+.0))); dent = .16*max(0, (v-.60)/.40)**1.5*exp_(-(sin(a)*w/.20)**2)
    return (sin(a)*r*w*.97, .02-cos(a)*r*w*1.06, z-dent)
sheet('Crown', 'Head', crown, 120, 40, felt, .03, felt); sheet('Hat band', 'Head', lambda u, v: (lambda p: (p[0]*1.035, .02+(p[1]-.02)*1.035, p[2]))(crown(u, .06+.20*v)), 120, 4, strap, .02)
tubes('Hat bolt', 'Head', [[(Vector((-.40+.9*t-.2, -.64-.10*sin(pi*t)+.14*t, .99+.16*t)), .020 if t < .86 else .042*(1-(t-.86)/.14)+.001) for t in np.linspace(0, 1, 24)]], steel, 10)
for k in range(3): gem('Hat stud', 'Head', (.36+.10*k, -.655+.035*k, 1.06), (.030, .022, .030), brass)
# ---- scarf pulled up over nose and jaw
def mask_(u, v): a = 2*pi*u+pi; w = .50+.10*v+.018*sin(v*17+2*sin(a*2)); front = max(0, cos(a)); return (sin(a)*w*1.02, .03-cos(a)*(w+.10*front+.07*front**6*(1-abs(v-.22)*1.6)), .44-.02*front+.02*sin(2*a)-.55*v)
sheet('Scarf', 'Head', mask_, 130, 34, bone, .035)
for o in [o for o in J['Head'].children if o.type == 'MESH']: o.data.transform(Matrix.Translation((0, 0, .17)))
sheet('Scarf roll', 'Torso', lambda u, v: ((.56+.15*cos(2*pi*v)+.02*sin(u*40+v*9))*-sin(2*pi*u), .02+(.56+.15*cos(2*pi*v)+.02*sin(u*40))*cos(2*pi*u), 1.06+.13*sin(2*pi*v)+.03*sin(u*13)+.05*cos(2*pi*u)), 130, 18, bone, 0)
# ---- body and limbs
block('Chest', 'Torso', (0, 0, 0), (1.98, 1.0, 2.), hide, .10, 6, True)
exec(compile(cut_('def box_loop', "for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):\n    wrap('Cuff'"), 'loops', 'exec'))
for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):
    block('Sleeve', a, (0, 0, -.66), (.96, .98, 1.46), hide, .10, 6, True); block('Glove', a, (0, 0, -1.62), (.90, .92, .62), hide2, .12, 7); wrap('Cuff', a, arm_, -1.42, -.98, .020, .085, hide2, 2, hem=lambda u: .05*abs(sin(2*pi*u))); wrap('Cuff trim', a, arm_, -1.06, -1.00, .080, .092, strap, 2)
    for k in range(2): wrap('Arm strap', a, arm_, -1.20-.14*k, -1.13-.14*k, .062-.02*k, .070-.02*k, strap, 1, .025); gem('Buckle', a, (s_*.20, -.585+.02*k, -1.165-.14*k), (.055, .020, .045), brass)
    block('Knuckle', a, (0, -.470, -1.64), (.74, .05, .12), steel, .022, 4)
    for k in range(4): gem('Knuckle stud', a, (-.27+.18*k, -.497, -1.64), (.040, .045, .040), steel)
    u0, u1 = (-.115, .615) if s_ < 0 else (.385, 1.115); cap = lambda u: -.05*abs(cos(5*pi*u))
    for k in range(2): wrap('Mantle', a, arm_, .10, -.42-.26*k, .050-.03*k, .12-.035*k, lining, 1, .03, hem=cap, u0=u0, u1=u1, n=90, nv=12, lining=hide if k else hide2)
    block('Shoulder lid', a, (s_*.02, 0, .085), (.99, 1.01, .05), hide2, .024, 4)
for s_, l in ((-1, 'Leg_L'), (1, 'Leg_R')):
    block('Trouser', l, (0, 0, -.56), (.95, .96, 1.14), trous, .08, 6, True); block('Boot', l, (0, 0, -1.45), (.95, .96, .96), hide2, .12, 8, True); block('Toe', l, (0, -.045, -1.825), (.96, 1.02, .20), hide2, .085, 8); block('Sole', l, (0, -.205, -1.965), (.97, .73, .07), strap, .025); block('Heel', l, (0, .335, -1.945), (.92, .27, .11), strap, .022); wrap('Boot top', l, leg_, -1.16, -1.00, .006, .030, strap, 2)
    for k in range(3): wrap('Boot strap', l, box_loop(.475, .48, 6), -1.30-.19*k, -1.22-.19*k, .016, .016, strap, 1, .025); gem('Boot buckle', l, (s_*.16, -.505, -1.26-.19*k), (.060, .022, .050), brass)
# ---- front: waistcoat, bandolier with silver bolts, belt
sheet('Vest', 'Torso', lambda u, v: ((u-.5)*.86, -.515-.028*cos(pi*(u-.5)), .85-1.80*v), 40, 60, hide2, .03)
for k in range(5): gem('Vest button', 'Torso', (.0, -.555, .42-.24*k), (.036, .026, .036), brass)
for s_ in (-1, 1): sheet('Lapel', 'Torso', lambda u, v, s_=s_: (s_*(.30+.10*v+u*.36*(1-v)**.5), -.548-.045*sin(pi*u)*(1-.5*v), .98-1.25*v+.02*u), 18, 50, hide if s_ < 0 else lining, .035, lining if s_ < 0 else hide)
bd = lambda t: Vector((-.94+1.88*t, -.60-.03*sin(pi*t), .86-1.62*t)); dr_ = (bd(1)-bd(0)).normalized(); up_ = Vector((dr_.z, 0, -dr_.x))*-1
sheet('Bandolier', 'Torso', lambda u, v: tuple(bd(v)+up_*(u-.5)*.24), 8, 50, strap, .035)
for k in range(9):
    c = bd(.13+.092*k)+Vector((0, -.045, 0)); tubes('Bolt', 'Torso', [[(c+up_*(-.17+.40*t), (.030 if t < .74 else .058*(1-(t-.74)/.26)+.0015)) for t in (0, .02, .3, .6, .735, .745, .8, .86, .92, .97, 1)]], steel, 12); tubes('Bolt loop', 'Torso', [[(c+up_*(-.02)+dr_*.052*cos(b)+Vector((0, -.046*sin(b), 0)), .016) for b in np.linspace(-.3, pi+.3, 14)]], hide2, 8)
body = box_loop(.99, .50); wrap('Belt', 'Torso', body, -.76, -.94, .018, .018, strap, 1, .035); block('Buckle', 'Torso', (0, -.56, -.85), (.30, .05, .23), brass, .02, 4); block('Buckle in', 'Torso', (0, -.585, -.85), (.19, .03, .12), hide2, .012, 3)
for x in (-.66, .66): block('Pouch', 'Torso', (x, -.60, -.93), (.34, .20, .34), hide, .05, 5); block('Pouch flap', 'Torso', (x, -.615, -.83), (.37, .22, .16), strap, .05, 5); gem('Pouch stud', 'Torso', (x, -.725, -.87), (.03, .02, .03), brass)
def coll(u, v): a = radians(-128+256*u); f = v**1.2; return ((.80+.22*f)*sin(a), (.74+.20*f)*cos(a)*(1 if cos(a) > 0 else .85), .95+(.34+.10*cos(a))*v)
sheet('Collar', 'Torso', coll, 110, 14, lining, .05, hide)
# ---- crossbow on the right wrist (anatomical right = Arm_L), points down the arm
A_ = 'Arm_L'; block('Rail', A_, (0, -.66, -1.36), (.16, .13, 1.15), strap, .03, 4); block('Rail top', A_, (0, -.735, -1.36), (.07, .04, 1.12), steel, .012, 3); block('Mount', A_, (0, -.58, -1.18), (.46, .14, .30), steel, .03, 4)
limb = [Vector((s*.68*t, -.70, -1.80+.30*t**1.8)) for s, t in [(-1, x) for x in np.linspace(1, 0, 14)]+[(1, x) for x in np.linspace(0, 1, 14)[1:]]]; tubes('Bow', A_, [[(p, .050-.026*abs(p.x)/.68) for p in limb]], steel, 10); tubes('String', A_, [[(limb[0], .008), (Vector((0, -.745, -1.12)), .008), (limb[-1], .008)]], bone, 6)
for s in (-1, 1): gem('Bow tip', A_, (s*.68, -.70, -1.50), (.04, .05, .04), brass)
tubes('Loaded bolt', A_, [[(Vector((0, -.775, -1.12-.95*t)), .022 if t < .84 else .052*(1-(t-.84)/.16)+.001) for t in (0, .3, .6, .83, .845, .9, .95, 1)]], steel, 10)
# ---- long coat
def skirt(s_): return lambda u, v: (s_*(.50+.56*min(1, u*1.35)+.20*v*(.4+u)+.05*sin(u*15)*v), (-.63+1.21*max(0, u*1.35-.35))*(1+.20*v)-.06*v*(1-u), -.92-(1.62+.05*sin(u*9))*v)
for s_ in (-1, 1): sheet('Coat tail', 'Torso', skirt(s_), 44, 34, lining if s_ > 0 else hide, .035, hide if s_ > 0 else lining)
def cape(u, v): s = 2*u-1; fold = sin(s*9+.8*sin(s*3)); return (s*(1.04+.62*v**.8)+.03*fold*v, .56+.42*v**.8*(1-.3*s*s)+.10*fold*v**.8, .30-(2.85+.10*sin(s*7)+.06*sin(s*23))*v)
sheet('Cape coat', 'Torso', cape, 120, 80, hide, .035, lining); print('REPORT hunter: hair blades', len(LOCK[0])); bpy.context.view_layer.update()
