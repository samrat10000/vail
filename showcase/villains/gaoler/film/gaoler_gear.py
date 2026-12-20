# The Gaoler, second half: body, iron, rags, skulls and the mace. Run by gaoler.py with exec.
# ---- body: starved, hard, cut
block('Chest', 'Torso', (0, .01, 0), (1.94, .94, 1.98), skin, .12, 7, True)
def hill(x, z, x0, z0, sx, sz, p=2.): return exp_(-abs((x-x0)/sx)**p-abs((z-z0)/sz)**p)
def front(sg):
    def g(u, v):
        x, z = (u-.5)*1.86, .96-1.80*v; ax = abs(x); d = 0.
        if sg < 0:
            d = .085*hill(ax, z, .42, .44, .36, .22, 3.)+.030*hill(ax, z, .45, .82, .42, .035)-.030*hill(ax, z, .30, .73, .34, .05)-.035*hill(x, z, 0, .34, .045, .44)-.05*hill(x, z, 0, -.28, .30, .32, 3.)
            for k in range(5): d += (.040-.005*k)*exp_(-((z-(.15-.135*k-.30*(ax-.5)-.22*(ax-.5)**2))/(.036+.006*sin(k*2.+sg*x*3)))**2)*min(1, max(0, (ax-.20-.045*k)/.22))*(.65+.35*sin(ax*7+k))*(ax < .88)
            for k in range(3): d += .034*hill(ax, z, .13, -.12-.21*k, .095, .085, 3.)
        else:
            d = -.05*hill(x, z, 0, 0, .05, 1.2)+.075*hill(ax, z, .46, .42, .25, .30, 3.)+.030*hill(ax, z, .15, -.2, .09, .8)
            for k in range(9): d += .030*hill(x, z, 0, .80-.19*k, .05, .055)
            for k in range(4): d += .026*exp_(-((z-(.02-.13*k+.12*(ax-.5)))/.034)**2)*min(1, max(0, (ax-.25)/.15))*(ax < .86)
        e = max(0, ax-.80)/.13; return (x*-sg, sg*(.470+d*max(0, 1-e)-.05*e*e*(e < 1.2)), z)
    return g
for sg in (-1, 1): o = sheet('Muscle', 'Torso', front(sg), 150, 170, skin, 0); del o['dress']
exec(compile(cut_('def box_loop', "for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):\n    wrap('Cuff'"), 'loops', 'exec')); body = box_loop(.975, .485)
def scar(par, P, r=.0065): tubes('Scar', par, [[(Vector(p)+Vector((0, .016, 0)), r*(.35+sin(pi*t))) for t, p in zip(np.linspace(0, 1, len(P)), P)]], cut, 6)
for x0, z0, x1, z1 in ((-.62, .62, -.28, .34), (.18, .20, .60, .06), (-.40, -.02, -.12, -.20)): scar('Torso', [(x0+(x1-x0)*t, -.556+.012*abs(t-.5), z0+(z1-z0)*t+.02*sin(t*9)) for t in np.linspace(0, 1, 14)])
for k in range(5): wrap('Bandage', 'Torso', body, -.36-.10*k, -.49-.10*k, .030+.014*(k % 2), .045, bandage, 1, .022, hem=lambda u, k=k: .05*sin(2*pi*u+k*1.9), n=150, nv=4)
ragged('Bandage end', 'Torso', lambda u, v: (.66+(u-.5)*.34+.12*v, -.565-.04*sin(u*9), -.72-.62*v), bandage, 40, 30, (1, 1), 3)
# iron collar, with chains over the shoulders
sheet('Collar', 'Torso', lambda u, v: ((.46+.05*sin(pi*v))*sin(2*pi*u), .03-(.46+.05*sin(pi*v))*cos(2*pi*u), .99+.20*v), 90, 8, ironm, .07)
L = [spike('Spike', 'Torso', (.52*sin(a), .03-.52*cos(a), 1.10), (sin(a), -cos(a), .25), .20, .042, ironm) for a in np.linspace(0, 2*pi, 12)[:-1]]
for s_ in (-1, 1):
    for r_ in range(2): chain('Chain', 'Torso', [(s_*(.56+.17*r_+.06*sin(pi*t)), -.60+1.20*t, .62-.16*r_+.46*min(1, 6*t, 6*(1-t))+.14*r_*min(1, 6*t, 6*(1-t))) for t in np.linspace(0, 1, 60)], ironm, .22, .066, .023)
    L += [spike('Spike', 'Torso', (s_*(.60+.13*k), .10-.12*k, 1.0), (s_*.35, -.1, 1), .26-.04*k, .055, ironm) for k in range(3)]
for x, l in ((-.10, 1.05), (.16, .66)): chain('Chain', 'Torso', [(x+.02*sin(t*6), -.62-.05*sin(pi*t), 1.0-l*t) for t in np.linspace(0, 1, 30)], ironm, .22, .066, .023)
chain('Chain', 'Torso', [(x, -.60-.06*(1-(x/.72)**2), .92-.46*(1-(x/.72)**2)) for x in np.linspace(-.72, .72, 40)], ironm, .19, .056, .019)
# ---- arms
def muscle(s_):
    def f(u, v):
        z = .04-1.98*v; t = 2*pi*u+pi/2; n = 5; r = (abs(cos(t))**n+abs(sin(t))**n)**(-1/n); fr = max(0, -sin(t)); bk = max(0, sin(t)); out = max(0, s_*cos(t)); g = lambda z0, sz: exp_(-((z-z0)/sz)**2); w = .410+.035*g(-.20, .20)+.015*g(-.62, .20)-.035*g(-.98, .10)+.020*g(-1.20, .15)-.045*g(-1.60, .14)+.03*g(-1.85, .10)
        e = .085*g(-.22, .17)*out**2+.090*g(-.62, .15)*fr**2+.080*g(-.62, .19)*bk**2-.050*g(-.42, .040)*(out+fr*.6)+.040*g(-1.18, .14)*fr+.012*sin(u*2*pi*9)*g(-1.25, .25); return (r*cos(t)*(w+e), r*sin(t)*(w+.01+e), z)
    return f
arm_ = box_loop(.43, .44, 6)
def shackle(par, f, z0, z1, g, mat, k, l, r):
    """thick iron ring with two raised rims and a row of spikes"""
    wrap('Shackle', par, f, z0, z1, g, g, mat, 1, .075, n=110, nv=4); wrap('Shackle rim', par, f, z0+.01, z0-.05, g+.03, g+.03, mat, 1, .045, n=110, nv=2); wrap('Shackle rim', par, f, z1+.05, z1-.01, g+.03, g+.03, mat, 1, .045, n=110, nv=2); out = []
    for i in range(k): x, y = f((i+.5)/k, g+.03); out.append(spike('Spike', par, (x, y, (z0+z1)/2), (x, y, 0), l, r, mat))
    return out
for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):
    o = sheet('Arm muscle', a, muscle(s_), 90, 110, skin, 0); del o['dress']; block('Arm top', a, (0, 0, -.02), (.86, .88, .16), skin, .07, 6, True); block('Hand', a, (0, 0, -1.80), (.84, .86, .40), skin, .10, 7, True); wrap('Arm rag', a, arm_, -.30, -.52, .050, .035, bandage, 1, .02, hem=lambda u: .05*sin(2*pi*u*2)); L += shackle(a, arm_, -.50, -.74, .060, ironm, 10, .20, .050); L += shackle(a, arm_, -1.34, -1.60, .075, ironm, 10, .17, .046)
    for k in range(4): x = -.285+.19*k; tubes('Nail', a, [[(Vector((x, -.440-.06*sin(pi*min(1, t*1.1))**.8+.02*t, -1.86-.36*t)), .050*(1-t**1.6)**.8+.0015) for t in np.linspace(0, 1, 14)]], dark_, 9)
    scar(a, [(-.22+.40*t, -.555+.02*abs(t-.5), -.16-.10*t+.015*sin(t*11)) for t in np.linspace(0, 1, 12)]); scar(a, [(s_*.485, -.2+.34*t, -1.02-.10*t) for t in np.linspace(0, 1, 12)]); tubes('Ring', a, [[(Vector((s_*(.60+.075*cos(b)), 0, -1.50+.075*sin(b))), .024) for b in np.linspace(0, 2*pi, 25)]], ironm, 8)
chain('Chain loose', 'Arm_R', [(.66+.03*sin(t*5), .04*sin(t*7), -1.56-1.25*t) for t in np.linspace(0, 1, 40)], ironm, .26, .078, .027)
# ---- belt of skulls, rags
for k in range(2): wrap('Belt', 'Torso', body, -.82-.13*k, -.96-.13*k, .085, .095, shoe, 1, .06, n=150, nv=4, hem=lambda u, k=k: .02*sin(2*pi*u*3+k))
for i in range(22):
    x, y = body((i+.5)/22, .115); fb = abs(y) > .55; block('Belt plate', 'Torso', (x, y, -.955), (.17 if fb else .06, .06 if fb else .17, .16), ironm, .025, 3)
    if i % 2: L.append(spike('Spike', 'Torso', (x*1.02, y*1.04, -.955), (0, y, 0) if fb else (x, 0, 0), .10, .030, ironm))
skull_('Skull buckle', 'Torso', (0, -.74, -.86), .235, (8, 0, 0)); skull_('Skull side', 'Torso', (-.62, -.80, -1.46), .25, (14, 6, -16)); skull_('Skull side', 'Torso', (-.86, -.66, -1.86), .20, (20, -14, -50)); skull_('Skull side', 'Torso', (.80, .62, -1.40), .22, (10, 4, 150), False)
for x, y, z0, z1 in ((-.62, -.74, -1.04, -1.24), (-.85, -.62, -1.04, -1.68), (.80, .59, -1.04, -1.20)): chain('Chain', 'Torso', [(x, y, z0), (x, y, z1)], ironm, .16, .05, .018)
for a_, b_, d_ in (((-.20, -.66), (.78, -.62), .42), ((.10, -.68), (.86, -.60), .24)): chain('Chain', 'Torso', [(a_[0]+(b_[0]-a_[0])*t, a_[1]+(b_[1]-a_[1])*t-.05*sin(pi*t), -1.0-d_*4*t*(1-t)) for t in np.linspace(0, 1, 40)], ironm, .17, .052, .018)
sk = box_loop(1.0, .53, 5)
def panel(u0, u1, l, g, ph):
    def f(u, v): x, y = sk(u0+(u1-u0)*u, g+.11*v+.030*sin(u*(u1-u0)*95+ph)*(.25+v)); return (x, y, -.92-l*v)
    return f
for nm, u0, u1, l, g, m_, sd in (('Skirt back', -.17, .17, 2.05, .03, wool, 5), ('Skirt left', .15, .33, 1.95, .035, wool, 6), ('Skirt right', .67, .85, 1.80, .035, hide, 8), ('Skirt front', .31, .45, 1.95, .05, wool, 9), ('Skirt front', .53, .69, 1.90, .05, wool, 14), ('Skirt over', .40, .56, 1.60, .09, hide, 10), ('Skirt over', .12, .27, 1.10, .075, hide, 11), ('Skirt over', -.10, .06, 1.45, .075, hide, 12)): ragged(nm, 'Torso', panel(u0, u1, l, g, sd), m_, 150, 40, (2, 2), sd, .50)
fr_ = []
for nm, u0, u1, l, g, sd in (('wool', -.17, .17, 2.05, .05, 5), ('wool', .15, .33, 1.95, .05, 6), ('hide', .67, .85, 1.80, .05, 8), ('wool', .31, .45, 1.95, .07, 9), ('hide', .40, .56, 1.60, .11, 10), ('wool', .53, .69, 1.90, .07, 14)):   # loose threads past the torn hem
    f_ = panel(u0, u1, l, g, sd)
    for i in range(46): u, v0, ln = q.random(), q.uniform(.45, .80), q.uniform(.12, .34); w1, w2 = jit(.03), jit(.05); fr_.append([(Vector(f_(min(1, max(0, u+w1*t)), v0+ln*t))+Vector((w2*t*t, w1*t, 0)), .0065*(1-.6*t)) for t in np.linspace(0, 1, 8)])
tubes('Rag thread', 'Torso', fr_, wool, 5)
leg_ = box_loop(.44, .45, 6)
for s_, l in ((-1, 'Leg_L'), (1, 'Leg_R')):
    def legrag(u, v): x, y = leg_(u, .045+.03*v+.018*sin(u*80)); return (x, y, -.30-1.05*v)
    block('Trouser', l, (0, 0, -.50), (.93, .94, 1.02), shirt, .09, 6, True); ragged('Trouser leg', l, legrag, shirt, 170, 30, (2, 1), 20+s_, .62); block('Shin', l, (0, 0, -1.46), (.82, .84, .90), skin, .12, 7, True)
    L += shackle(l, box_loop(.42, .43, 6), -1.40, -1.62, .060, ironm, 9, .14, .042); block('Foot', l, (0, -.06, -1.84), (.86, 1.02, .24), skin if s_ > 0 else shoe, .10, 7, True); block('Sole', l, (0, -.07, -1.965), (.95, 1.12, .07), shoe, .028)
    if s_ > 0:
        for k in range(5): block('Toe', l, (-.33+.165*k, -.58+.012*abs(k-2)**1.6, -1.875), (.145, .17, .14), skin, .06, 5, True); gem('Toe nail', l, (-.33+.165*k, -.655+.012*abs(k-2)**1.6, -1.85), (.045, .02, .032), dark_)
        for z_ in (-1.72, -1.78): wrap('Foot rag', l, box_loop(.43, .47, 6), z_, z_-.08, .02, .03, bandage, 1, .02, hem=lambda u, z_=z_: .07*sin(2*pi*u+z_*40))
    else:
        block('Toe cap', l, (0, -.50, -1.87), (.88, .24, .18), ironm, .07, 6)
        for z_ in (-1.74, -1.80): wrap('Shoe strap', l, box_loop(.44, .50, 6), z_, z_-.06, .014, .016, hide, 1, .022)
    tubes('Ring', l, [[(Vector((s_*(.56+.07*cos(b)), 0, -1.52+.07*sin(b))), .022) for b in np.linspace(0, 2*pi, 25)]], ironm, 8)
# ---- the mace, in the right hand (anatomical right = Arm_L): the shaft runs back through the fist and the head lies on the ground
A_ = 'Arm_L'; h0, hd = Vector((0, 0, -1.86)), Vector((-.10, .93, -.305)).normalized(); X1 = hd.orthogonal().normalized(); X2 = hd.cross(X1); pt = lambda t, r=0, a=0: h0+hd*t+X1*r*cos(a)+X2*r*sin(a); out_ = lambda b: X1*cos(b)+X2*sin(b)
def turned(name, prof, mat, n=28): v = [pt(t, r*(1+.05*sin(i*5+t*9)), 2*pi*i/n) for t, r in prof for i in range(n)]; o = raw(name, A_, v, [(j*n+i, j*n+(i+1) % n, (j+1)*n+(i+1) % n, (j+1)*n+i) for j in range(len(prof)-1) for i in range(n)], [mat]); o.data.set_sharp_from_angle(angle=radians(32)); return o
turned('Weapon shaft', [(-1.25, .01), (-1.25, .10), (-.6, .105), (0, .11), (.8, .115), (1.6, .13), (2.5, .15)], ironb); turned('Weapon grip', [(-.62+.05*k, .128+.018*(k % 2)) for k in range(26)], hide, 24)
for t in (.85, 1.45, 2.0): turned('Weapon ring', [(t, .12), (t, .20), (t+.14, .20), (t+.14, .12)], ironb); L += [spike('Weapon spike', A_, pt(t+.07, .18, b), out_(b), .16, .045, ironb) for b in np.linspace(0, 2*pi, 6)[:-1]]
turned('Weapon pommel', [(-1.62, .01), (-1.60, .14), (-1.50, .23), (-1.36, .25), (-1.26, .18), (-1.22, .10)], ironb); L += [spike('Weapon spike', A_, pt(-1.43, .22, b), out_(b), .20, .055, ironb) for b in np.linspace(0, 2*pi, 7)[:-1]]; tubes('Weapon eye', A_, [[(pt(-1.43)+Vector((.30*cos(b), 0, -.10+.30*sin(b))), .045) for b in np.linspace(0, 2*pi, 33)]], ironb, 10)
turned('Weapon head', [(2.35, .15), (2.35, .42), (2.50, .50), (2.62, .50), (2.64, .62), (2.92, .66), (2.94, .54), (3.10, .54), (3.12, .70), (3.46, .74), (3.48, .58), (3.64, .58), (3.66, .66), (3.92, .62), (3.94, .48), (4.08, .40), (4.16, .20), (4.18, .01)], ironb, 40)
for t, r, n_, l, w in ((2.78, .62, 9, .36, .115), (3.29, .70, 10, .42, .130), (3.79, .62, 9, .36, .115)): L += [spike('Weapon spike', A_, pt(t, r, b+t), out_(b+t)+hd*q.uniform(-.15, .15), l*q.uniform(.85, 1.1), w, ironb, 12) for b in np.linspace(0, 2*pi, n_+1)[:-1]]
L.append(spike('Weapon spike', A_, pt(4.12), hd, .42, .14, ironb, 12)); skull_('Prop skull', 'Torso', (0, 0, 0), .40)
for b in np.linspace(0, 2*pi, 13)[:-1]:
    for t, r in ((2.56, .50), (3.02, .54), (3.56, .58)): v = pt(t, r, b); L.append(('Weapon bolt', A_, [[(v, .055), (v+out_(b)*.04, .050), (v+out_(b)*.06, .002)]], ironb, 6))
spikes(L); e0 = pt(-1.43)+Vector((0, 0, -.40)); zf = -3.84                        # two long chains fall from the pommel and lie on the floor
for s_, w_, tail in ((-1, .0, 2.0), (1, .34, 1.5)):
    P_ = [Vector((e0.x+s_*(.16+.02*sin(t*8)), e0.y+w_*.6+.03*sin(t*5), e0.z+(zf-e0.z)*t)) for t in np.linspace(0, .97, 22)]; P_ += [Vector((e0.x+s_*(.18+.5*t+.14*sin(t*7)), e0.y+w_*.6-.05+tail*t*(.75 if s_ > 0 else -.25)+.20*sin(t*6), zf+.02)) for t in np.linspace(.03, 1, 24)]
    chain('Weapon chain', A_, P_, ironm, .34, .098, .034)
