# KITSUNE: white-haired swordsman in a black leather coat with a fur mantle, fox ears, a knit mask, a cleaver sword and a flail on his back.
import os
exec(compile((Path(opt('--extra')).resolve().parent.parent/'common.py').read_text(encoding='utf8'), 'common.py', 'exec'))
# ---- materials, colours from the reference scan
coat = leather('Coat leather', L('#1B1C1E'), L('#3A3B40'), .44)
belt_ = leather('Belt leather', L('#202020', .8), L('#45423E'), .38, 90, .2)
glove = leather('Glove leather', L('#141416'), L('#34353A'), .36, 110, .25)
trou = twill('Trouser twill', L('#121313'), L('#2C2D30'), .92)
def plaid(name, c, line):
    k = N(name+' print'); B = k.b.inputs; uv = k.n('UVMap').outputs[0]; s_ = k.n('SeparateXYZ'); k.l(uv, s_.inputs[0])
    wx = k.n('TexWave', wave_type='BANDS', bands_direction='X'); wx.inputs['Scale'].default_value = 9; k.l(uv, wx.inputs['Vector']); wy = k.n('TexWave', wave_type='BANDS', bands_direction='Y'); wy.inputs['Scale'].default_value = 9; k.l(uv, wy.inputs['Vector'])
    ln = k.math('MAXIMUM', k.ramp(wx.outputs['Fac'], .93, .99), k.ramp(wy.outputs['Fac'], .93, .99)); col = k.mix(k.ramp(k.noise(2, 5), .3, .7), tuple(x*.7 for x in c), c); col = k.mix(k.math('MULTIPLY', ln, .28), col, line)
    col = k.mix(k.math('MULTIPLY', crease(k, .12, .35, .95), .8), col, (.002, .002, .003)); k.l(col, B['Base Color']); B['Roughness'].default_value = .95; B['Sheen Weight'].default_value = .45; B['Sheen Roughness'].default_value = .4; B['Specular IOR Level'].default_value = .2
    mp = k.n('Mapping'); mp.inputs['Scale'].default_value = (90, 90, 1); k.l(uv, mp.inputs[0]); k.l(k.bump(k.noise(1, 3, mp.outputs[0], .6), .25, .004, k.bump(k.noise(3, 5), .3, .03)), B['Normal']); return k.m
mask = plaid('Scarf plaid', L('#121418'), L('#3A3F48'))
furb = knit('Fur base knit', L('#0B0B0C'), L('#151618'), 60)
fur = furm('Fur', L('#050506'), L('#33373E')); fur.node_tree.nodes['Principled BSDF'].inputs['Sheen Weight'].default_value = .25
furin = furm('Ear fur', L('#2A2B2E'), L('#6A6C70')); earin = velvet('Ear inner velvet print', L('#3E3F44'), (.25, .25, .28), .9)
hairm = hair_print('Hair print w', L('#F4F4F7'), L('#9CA4BC'))
skin = skinm('Skin', L('#EFE6E2'))
gun = glossy('Gunmetal metal', L('#5A5D63'), .30, 1., .0)
silver = glossy('Silver metal', L('#B9BCC2'), .22, 1.)
ironb = steel('Blade black', L('#17181C'), .30)
edge = steel('Edge steel', L('#D2DAE6'), .30)
rune = glow('Rune glow', L('#2E6FE0'), 1.4, L('#163C82'))
eyeg = glow('Eye glow', L('#E0507A'), 1.6, L('#B04068'))
black = tint('Eye black print', (.004, .004, .005), .35)
white = glow('Glint glow', (1, 1, 1), 6.)
earm = velvet('Ear hide velvet print', L('#0E0E10'), (.14, .14, .16), .9)
seam = leather('Seam leather', L('#0C0C0D'), L('#2A2A2E'), .5)
star = glow('Star glow', (1, .97, .92), 10.)

# ---- head: soft block head, glowing pink eyes, knit mask, fox ears, white hair
superhead('Head', 'Head', skin, .62, .58, .61, .62, 2.6)
for s_ in (-1, 1):
    x = s_*.235; gem('Eye black', 'Head', (x, -.538, .575), (.135, .022, .078), black)
    gem('Eye', 'Head', (x+s_*.005, -.552, .572), (.088, .020, .066), eyeg); gem('Pupil', 'Head', (x+s_*.008, -.565, .570), (.022, .012, .048), black)
    gem('Glint', 'Head', (x-s_*.030, -.570, .603), (.017, .006, .017), white)
    tubes('Lash', 'Head', [[(Vector((x+s_*.15*(t-.45), -.565-.01*sin(pi*t), .628+.035*sin(pi*t)-.03*max(0, t-.85)*s_*0)), .013*(1-.5*abs(2*t-1))+.004) for t in np.linspace(0, 1, 14)]], black, 6)
hl = box_loop(.62, .58, 2.6)
def wrapg(u, v, z0):                                                         # diagonal folds wound round the face
    return .05+.09*v**1.5+.035*max(0, sin(2*pi*(3*u+1.6*v)+z0))**2+.015*sin(2*pi*7*u+3*v)
sheet('Scarf face', 'Head', lambda u, v: (lambda x, y: (x, y, -.02+.45*v+.06*sin(2*pi*u)**2*v))(*hl(u, wrapg(u, 1-v, 0.))), 180, 26, mask, .03, None, (4, 1.5))
sheet('Scarf top fold', 'Head', lambda u, v: (lambda x, y: (x, y, .38+.06*sin(pi*v)+.05*sin(2*pi*u)**2))(*hl(u, .045+.04*sin(pi*v)+.01*sin(2*pi*5*u))), 160, 8, mask, .025, None, (4, .4))
for k, (z0, z1, g0) in enumerate(((-.05, .22, .13), (-.30, -.02, .20))):
    sheet('Scarf wrap', 'Head', lambda u, v, z0=z0, z1=z1, g0=g0, k=k: (lambda x, y: (x, y, z0+(z1-z0)*v+.06*sin(2*pi*u+k)*(1-v)+.03*sin(2*pi*(5*u+v)+k)))(*hl(u, g0+.07*sin(pi*v)+.07*max(0, sin(2*pi*(3*u+1.2*v)+k*2))**2+.025*sin(2*pi*(9*u-2*v)+k))), 220, 20, mask, .03, None, (4, .6))
for s_ in (-1, 1):                                                           # fox ears: black shell, grey fur inside, fur tuft
    base, tip = Vector((s_*.40, .08, 1.12)), Vector((s_*.66, .14, 2.02)); v, f, n, m = [], [], 16, 18; ax = (tip-base).normalized(); sx = Vector((1, 0, 0)); sx = (sx-ax*sx.dot(ax)).normalized(); sy = ax.cross(sx)
    for i in range(m+1):
        t = i/m; c = base.lerp(tip, t)+Vector((0, 0, 0)); w = .23*(1-t)**1.05+.004; d = .10*(1-t)+.004
        v += [c+sx*w*cos(a)+sy*d*sin(a)*(1 if sin(a) > 0 else .55) for a in np.linspace(0, 2*pi, n+1)[:-1]]
    raw('Ear', 'Head', v, [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(m) for j in range(n)], [earm])
    strands('Ear rim fur', 'Head', [fibre(base.lerp(tip, t)+sx*s2*(.23*(1-t)+.004)+sy*.02, sx*s2*.8+ax*.6+sy*.3, q.uniform(.05, .11)*(1-t*.7), .008, 4) for t in np.linspace(0, .9, 60) for s2 in (-1, 1)], fur)
    sheet('Ear inner', 'Head', lambda u, t, base=base, tip=tip, sx=sx, sy=sy: tuple(base.lerp(tip, t*.86)+sx*(.15*(1-t*.86))*(2*u-1)-sy*(.075*(1-t*.86))+sy*.030*(1-(2*u-1)**2)*(1-t)), 10, 16, earin, .0)
    strands('Ear tuft', 'Head', [fibre(base+sx*q.uniform(-.1, .1)-sy*.04+ax*q.uniform(.0, .2), ax*.8+sx*q.uniform(-.4, .4)-sy*.5, q.uniform(.10, .22), .012, 5) for _ in range(40)], furin)
HC, HR = Vector((0, .02, .66)), Vector((.84, .80, .80))
for i in range(40): a = D(60+240*i/39)+jit(.04); blade(a, 46, q.uniform(118, 134), q.uniform(.15, .19), .0, q.uniform(.10, .18), jit(.10), jit(.25), jit(.06))          # back and sides down to the jaw
for i in range(34): a = D(46+268*i/33)+jit(.05); blade(a, 24, q.uniform(104, 122), q.uniform(.15, .20), .06, q.uniform(.18, .30), jit(.14), jit(.35), jit(.12))
for i in range(28): a = D(36+288*i/27)+jit(.07); blade(a, 6, q.uniform(76, 104), q.uniform(.14, .19), .12, q.uniform(.28, .42), jit(.22), jit(.4), jit(.26))
for i in range(14): a = D(q.uniform(0, 360)); blade(a, 2, q.uniform(44, 70), q.uniform(.12, .16), .17, q.uniform(.30, .44), jit(.2), jit(.4), jit(.3))                # soft crown tufts
for a in list(np.linspace(30, 74, 7))+list(np.linspace(-74, -30, 7)): blade(D(a+jit(3)), 12, q.uniform(118, 132), q.uniform(.15, .19), .04, q.uniform(.06, .14), jit(.08), jit(.25), (a/74)*.22)   # side locks over the cheeks
for a in np.linspace(-60, 60, 17):                                          # fringe to below the eyes, parted where the eyes look through
    ey = min(abs(abs(a)-22)/14, 1); blade(D(a+jit(3)), 10, (90+20*ey)+jit(3), (.10+.07*ey), .05, q.uniform(.05, .10), jit(.08), jit(.25), (a/60)*.20+jit(.05))
for a in np.linspace(-46, 46, 9): ey = min(abs(abs(a)-22)/14, 1); blade(D(a+jit(4)), 6, (86+22*ey)+jit(4), .10, .09, .14, jit(.1), jit(.3), (a/46)*.26)
for i in range(70):                                                         # a few finer locks that break the outline
    a = q.uniform(-180, 180); blade(D(a), q.uniform(10, 50), q.uniform(84, 124) if abs(a) > 30 else q.uniform(84, 98), q.uniform(.035, .06), q.uniform(.06, .14), q.uniform(.12, .34), jit(.2), jit(.4), jit(.2), thick=.016)
lock_mesh('Hair', 'Head', hairm)
v, f, u, na, nt = [], [], [], 72, 26
for j in range(nt+1):
    for i in range(na): a = 2*pi*i/na; fr = max(0, cos(a)); p, _ = onhead(a, (104-50*fr**.45)*j/nt, -.05); v.append(p); u.append((i/na*12, .36))
raw('Scalp', 'Head', v, [(j*na+i, (j+1)*na+i, (j+1)*na+(i+1) % na, j*na+(i+1) % na) for j in range(nt) for i in range(na)], [hairm], True, u)
for o in [o for o in J['Head'].children if o.type == 'MESH']: o.data.transform(Matrix.Translation((0, 0, .12)))

# ---- torso: coat, placket, chest strap and buckle, side strap, belt, chain hem, fur mantle
block('Chest', 'Torso', (0, 0, 0), (1.98, 1.0, 2.0), coat, .09, 6, True)
body = box_loop(.99, .50)
sheet('Placket', 'Torso', lambda u, v: ((u-.5)*.16+.04, -.512-.012*sin(pi*u), .95-1.9*v), 6, 40, coat, .02)
stitches('Placket stitch', 'Torso', [(-.035, -.528, .93), (-.035, -.528, -.93)], seam); stitches('Placket stitch', 'Torso', [(.115, -.528, .93), (.115, -.528, -.93)], seam)
sheet('Chest strap', 'Torso', lambda u, v: (-.62+1.24*u, -.515-.008*sin(pi*v), .68-.13*v), 30, 4, belt_, .025)
buckle('Chest buckle', 'Torso', (.06, -.545, .615), .21, .19, gun, .02); sheet('Strap end', 'Torso', lambda u, v: (.10+.20*u, -.535, .66-.10*v), 6, 3, belt_, .02)
gem('Diamond pin', 'Torso', (-.24, -.53, .28), (.045, .02, .06), silver); tubes('Pin bar', 'Torso', [[(Vector((-.24, -.53, .20)), .01), (Vector((-.24, -.53, .14)), .004)]], silver)
sheet('Side strap', 'Torso', lambda u, v: (.56+.16*v+.08*u, -.512, .30-.78*v+.03*u), 4, 20, belt_, .022); buckle('Side buckle', 'Torso', (.74, -.54, -.10), .13, .12, gun, .014)
for z in (-.06, -.16): tubes('Coat seam', 'Torso', [[(Vector(body(t, .012)[:2]+(z,)), .007) for t in np.linspace(0, 1, 120)]], seam, 5)
band = lambda u, v: (lambda x, y: (x, y, -.66+.07*x/.99+(v-.5)*.15))(*body(u, .02+.012*sin(pi*v)))
sheet('Belt', 'Torso', band, 140, 4, belt_, .03); buckle('Belt buckle', 'Torso', (-.12, -.55, -.665-.008), .24, .21, gun, .022)
sheet('Belt tail', 'Torso', lambda u, v: (-.32+.10*u, -.545-.012*v, -.70-.26*v), 4, 10, belt_, .022); gem('Belt rivet', 'Torso', (.42, -.535, -.63), (.02, .012, .02), silver)
wrap('Coat hem', 'Torso', body, -.93, -1.02, .012, .03, coat, 2, .03)
chain('Hem chain', 'Torso', [(-.9, -.56, -.90), (-.45, -.60, -.98), (0, -.61, -1.01), (.45, -.60, -.98), (.9, -.56, -.90)], silver, .11, .032, .009)
for x in (-.55, -.15, .3, .62): gem('Charm', 'Torso', (x, -.612, -1.07), (.03, .012, .045), silver)
def furpatch(par, roots, out_fn, L0, L1, r0=.026, segs=6, droop=.10, edge=None, per=9):
    """clumps of fine fibres that lie down the surface and lift a little at the tips, like a real pelt"""
    P = []
    for p in roots:
        n_ = out_fn(p); dn = Vector((0, 0, -1)); d = (dn-n_*dn.dot(n_)); d = (d.normalized() if d.length > .2 else Vector((p.x, p.y, -.4)).normalized())
        d = (d+n_*.22+Vector((q.uniform(-.25, .25), q.uniform(-.25, .25), q.uniform(-.1, .1)))).normalized(); l = q.uniform(L0, L1)*(edge(p) if edge else 1)
        tipp = p+d*l+n_*.04*l; t1 = d.orthogonal().normalized(); t2 = d.cross(t1)
        for i in range(per):
            a = q.uniform(0, 2*pi); rr = q.uniform(0, .04); r_ = p+(t1*cos(a)+t2*sin(a))*rr; tp = tipp+(t1*cos(a)+t2*sin(a))*rr*q.uniform(.0, .25)+d*q.uniform(-.06, .02)*l
            mid = (r_+tp)/2+n_*q.uniform(.015, .04)
            P.append([(r_*(1-t)**2+mid*2*t*(1-t)+tp*t*t, r0*.30*(1-t)**1.2+.0007) for t in np.linspace(0, 1, segs+1)])
    return strands('Fur', par, P, fur, 3)
def torso_out(p): return Vector((p.x*.6, p.y*1.2, .9)).normalized() if p.z > .99 else Vector((p.x if abs(p.x) > .97 else 0, p.y if abs(p.y) > .48 else 0, .25)).normalized()
R = []
for _ in range(2600):                                                        # mantle over the shoulders: top, outer sides, a V on the chest, the upper back
    side = q.random()
    if side < .38: x, y, z = q.uniform(-1, 1), q.uniform(-.5, .5), 1.0
    elif side < .55: x = q.choice((-1, 1))*q.uniform(.40, 1.0); z = q.uniform(.95-.62*((abs(x)-.40)/.60), 1.0); y = -.50
    elif side < .85: x, z, y = q.uniform(-1, 1), q.uniform(.15, 1.0), .50
    else: x, y, z = q.choice((-1, 1))*.99, q.uniform(-.5, .5), q.uniform(.25, 1.0)
    if z > .99 and abs(x) < .40 and y < .25: continue
    R.append(Vector((x, y, z)))
furpatch('Torso', R, torso_out, .14, .26, .028, 6, .0, lambda p: (1.8 if q.random() < .3 else 1.25) if (p.y > .49 and p.z < .3) or (p.y < -.49 and p.z < .55) else 1.)
for s_, a in ((-1, 'Arm_L'), (1, 'Arm_R')):
    block('Sleeve', a, (0, 0, -.78), (.96, .98, 1.72), coat, .09, 6, True); block('Hand', a, (0, 0, -1.76), (.90, .92, .34), glove, .11, 7)
    wrap('Cuff', a, arm_, -1.64, -1.52, .012, .028, coat, 2, .03)
    for z in (-1.02, -1.10): tubes('Sleeve seam', a, [[(Vector(arm_(t, .012)[:2]+(z,)), .007) for t in np.linspace(0, 1, 80)]], seam, 5)
    stitches('Sleeve stitch', a, [(s_*.49, -.30, .0), (s_*.49, -.30, -1.5)], seam)
    block('Fur cap', a, (0, 0, .06), (1.0, 1.02, .10), furb, .04, 4); wrap('Fur base', a, arm_, .08, -.70, .02, .03, furb, 2, .02, hem=lambda u: -.12*abs(sin(7*pi*u)), n=120, nv=10)
    R = []
    for _ in range(1500):
        if q.random() < .34: R.append(Vector((q.uniform(-.48, .48), q.uniform(-.49, .49), .11)))
        else: u = q.random(); x, y = arm_(u, .03); R.append(Vector((x, y, q.uniform(-.70, .08))))
    furpatch(a, R, lambda p: Vector((p.x*1.2, p.y*1.2, 1.6 if p.z > .1 else .0)).normalized(), .14, .26, .028, 6, .0, lambda p: (2.0 if q.random() < .35 else 1.3) if p.z < -.45 else 1.)
    R = [Vector((*arm_(q.random(), .02), -1.62)) for _ in range(160)]; furpatch(a, R, lambda p: Vector((p.x, p.y, 0)).normalized(), .05, .11, .014, 4, .0)       # torn fringe at the cuff
for s_, l in ((-1, 'Leg_L'), (1, 'Leg_R')):
    block('Trouser', l, (0, 0, -.86), (.95, .96, 1.70), trou, .08, 6, True); block('Boot', l, (0, -.01, -1.84), (.99, 1.01, .32), glove, .10, 7)
    block('Sole', l, (0, -.02, -1.975), (.96, 1.0, .05), black, .02); wrap('Trouser hem', l, leg_, -1.68, -1.56, .012, .05, trou, 2, .03)
    tubes('Side seam', l, [[(Vector((s_*.498, 0, z)), .006) for z in np.linspace(-.05, -1.6, 30)]], seam, 5)
    tubes('Pocket', l, [[(Vector((s_*(.10+.30*t), -.492, -.08-.30*sin(pi*t/2))), .006) for t in np.linspace(0, 1, 20)]], seam, 5)
    for z, w in ((-.95, .22), (-1.02, .30), (-1.40, .18)): tubes('Fold', l, [[(Vector((x, -.49-.012*(1-abs(x/w))**2, z+.03*sin(6*x))), .010*(1-abs(x/w))+.002) for x in np.linspace(-w, w, 16)]], trou, 6)

ribbon('Scarf tail', 'Torso', [(.30, -.42, 1.12), (.62, -.30, 1.28), (.95, .05, 1.34), (1.15, .45, 1.22), (1.30, .75, .95)], .34, mask, .03, 10, 40, .04, .9, None, lambda u, v: 1-.3*v)
strands('Scarf fringe', 'Torso', [fibre(Vector((1.30+(i/9-.5)*.10, .75+(i/9-.5)*.25, .94)), Vector((.3, .4, -1)), q.uniform(.05, .10), .010, 3) for i in range(10)], mask)
# ---- cleaver on the back, blade down to the left; flail on the back, head up over the right shoulder
M = frame(Vector((.45, .86, .15)), Vector((-2.75, .78, -2.35)), Vector((.10, 1, .06)))
body_o = [(0, .30), (3.15, .38), (3.45, .08), (3.52, -.42), (.25, -.36), (0, -.26)]
edge_o = [(3.45, .08), (3.70, .14), (3.95, -.70), (.25, -.66), (-.04, -.46), (0, -.26), (.25, -.36), (3.52, -.42)]
extrude('Blade', 'Torso', body_o, .075, ironb, M, .025); extrude('Blade edge', 'Torso', edge_o, .052, edge, M, .022)
tubes('Edge line', 'Torso', [[(M @ Vector((x, -.37, s2*.034)), .006) for x in np.linspace(.25, 3.50, 30)] for s2 in (-1, 1)], gun, 5)
extrude('Spine', 'Torso', [(0, .26), (3.15, .34), (3.15, .41), (0, .34)], .095, ironb, M, .02)
extrude('Guard', 'Torso', [(-.10, -.48), (.04, -.50), (.06, .42), (-.10, .45)], .16, ironb, M, .03)
lathe('Grip', 'Torso', [(-.10, .075), (-.25, .062), (-.9, .060), (-1.0, .075), (-1.06, .09), (-1.16, .06), (-1.22, .0)], M, glove, 20)
tubes('Grip wrap', 'Torso', [[(M @ Vector((-.15-.75*t, .066*cos(40*t), .066*sin(40*t))), .012) for t in np.linspace(0, 1, 160)]], belt_, 5)
def glyph(x0, y0, s, flip, seed):
    g = random.Random(seed); P = []                                           # brush strokes of our own spirit script: a long sweep, two hooks, a dot
    for k in range(4):
        a0 = g.uniform(-.6, .6); ln = s*g.uniform(.22, .42); c0 = Vector((x0+s*g.uniform(-.18, .18), y0+s*g.uniform(-.16, .16), 0)); cv = g.uniform(-2.2, 2.2)
        P.append([(c0+Vector((cos(a0+cv*t)*ln*t, sin(a0+cv*t)*ln*t, 0)), s*(.022+.028*sin(pi*min(1, t*1.3)))+.002) for t in np.linspace(0, 1, 18)])
    P.append([(Vector((x0+s*.20, y0-s*.20, 0))+Vector((s*.02*cos(a), s*.02*sin(a), 0)), s*.025) for a in np.linspace(0, 2*pi, 8)])
    return [[(M @ (p+Vector((0, 0, flip*.040))), r) for p, r in path] for path in P]
for fl in (-1, 1): tubes('Rune', 'Torso', glyph(1.15, -.04, 1.0, fl, 3)+glyph(2.35, -.08, .85, fl, 9), rune, 6)
F0, F1 = Vector((-.55, 1.08, -.85)), Vector((2.15, 1.08, 3.30)); MF = frame(F0, F1, Vector((0, 1, 0))); ln = (F1-F0).length
lathe('Flail shaft', 'Torso', [(0, .0), (.02, .18), (.20, .18), (.26, .14)]+[(x, .15-.012*sin(x*9)) for x in np.linspace(.30, ln-1.25, 30)]+[(ln-1.20, .20), (ln-1.02, .24), (ln-.84, .17), (ln-.78, .13)], MF, ironb, 28)
for x in np.linspace(.7, ln-1.5, 6): lathe('Ring', 'Torso', [(x-.10, .152), (x-.06, .19), (x+.06, .19), (x+.10, .152)], MF, ironb, 28); tubes('Ring rim', 'Torso', [[(MF @ Vector((x+d_, .19*cos(t), .19*sin(t))), .008) for t in np.linspace(0, 2*pi, 33)] for d_ in (-.06, .06)], gun, 5)
spikes([spike('Crown spike', 'Torso', MF @ Vector((ln-.95, .20*cos(a), .20*sin(a))), (MF.to_3x3() @ Vector((.45, cos(a), sin(a)))), .48, .065, ironb) for a in np.linspace(0, 2*pi, 9)[:-1]])
v, f = [], []                                                                # long diamond head with a faceted point
for i, (x, r) in enumerate(((0, .14), (.40, .44), (1.30, .0))):
    for j in range(4): a = pi/4+pi/2*j; v.append(MF @ Vector((ln-.78+x, r*cos(a), r*sin(a))))
f = [(i*4+j, i*4+(j+1) % 4, (i+1)*4+(j+1) % 4, (i+1)*4+j) for i in range(2) for j in range(4)]; raw('Flail head', 'Torso', v, f, [ironb], False)
for j in range(4):
    a = pi/4+pi/2*j; tubes('Head rim', 'Torso', [[(MF @ Vector((ln-.78+x, r*cos(a), r*sin(a))), .016) for x, r in ((0, .14), (.40, .44), (1.30, .0))]], silver, 6)
for k_ in range(2): tubes('Star', 'Torso', [[(MF @ Vector((ln-.38+(.16*t-.08)*(k_ == 0), -.30, (.16*t-.08)*(k_ == 1))), .020*(1-abs(2*t-1))+.003) for t in np.linspace(0, 1, 9)]], star, 6)
hang = MF @ Vector((ln-.40, .0, -.42)); L_ = []; p = hang.copy()
for k in range(6):                                                           # diamond links falling straight down
    c = p+Vector((0, 0, -.22)); rot = k % 2; dx = Vector((.12, 0, 0)) if rot == 0 else Vector((0, .12, 0))
    L_.append([(c+Vector((0, 0, .22)), .032), (c+dx, .032), (c+Vector((0, 0, -.22)), .032), (c-dx, .032), (c+Vector((0, 0, .22)), .032)]); p = c+Vector((0, 0, -.16))
tubes('Flail chain', 'Torso', L_, ironb, 8)
lathe('Flail weight', 'Torso', [(0, .0), (.09, .13), (.24, .20), (.62, .09), (.92, .0)], frame(p, p+Vector((0, 0, -1)), Vector((1, 0, 0))), ironb, 4)
# ---- tall proportions measured from the reference: torso and arms 2.48 units, legs 2.6 (block body is 2 and 2)
KT, KL, KH = 1.24, 1.30, 1.10
SMALL = ('buckle', 'Buckle', 'pin', 'Pin', 'rivet', 'Charm', 'gem', 'Star', 'Flail', 'Ring', 'Crown', 'Head rim', 'Blade', 'Spine', 'Guard', 'Grip', 'Rune', 'Strap end')
def stretch(par, k):
    for o in [o for o in J[par].children if o.type == 'MESH']:
        if any(t in o.name for t in SMALL):
            P = np.array([v.co for v in o.data.vertices]); cz = (P[:, 2].min()+P[:, 2].max())/2; o.data.transform(Matrix.Translation((0, 0, cz*(k-1))))
        else: o.data.transform(Matrix.Scale(k, 4, (0, 0, 1)))
        o.location.z *= k
stretch('Torso', KT)
for a in ('Arm_L', 'Arm_R'): stretch(a, KT)
for l in ('Leg_L', 'Leg_R'): stretch(l, KL)
for o in [o for o in J['Head'].children if o.type == 'MESH']: o.data.transform(Matrix.Scale(KH, 4))
for l in ('Leg_L', 'Leg_R'): J[l].location.z = 2*KL
J['Torso'].location.z = 2*KL+KT; J['Head'].location.z = KT
for a in ('Arm_L', 'Arm_R'): J[a].location.z = .92*KT
print('REPORT kitsune: hair blades done')
bpy.context.view_layer.update()
