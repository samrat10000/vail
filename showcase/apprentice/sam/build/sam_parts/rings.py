# ---- dragon rings: on each hand a black-gold dragon wraps the fist. Its body circles the hand, forelegs and hind legs grip it with
# three hooked claws each, and its head rests on the knuckles looking straight ahead, so every punch leads with its face.
# The head is sculpted as lofted sections, not tubes: a long wedge skull, heavy brow ridges over sunken glowing eyes, cheek ridges,
# a flat-topped snout with nostrils, a lower jaw hinged a little open over a glowing throat, fangs, two swept horns with growth rings,
# smaller horns under them, cheek spikes and long barbels. Material 'Dragon glow' is animated by the film when the power wakes.
# Built after sam_fit.py has given Sam his final proportions (hand: half width RW, half depth RD, from RZ0 to RZ1 around x = RX).
def ring_hand(xc, w, d, a, z, out):
    e = 5; c, s_ = cos(a), sin(a); return Vector((xc+(w+out)*np.sign(c)*abs(c)**(2/e), (d+out)*np.sign(s_)*abs(s_)**(2/e), z))
def _ip(t, xs, ys): return float(np.interp(t, xs, ys))
def _g(x, c, w): return exp(-((x-c)/w)**2)
def dragon_head(gb, gs, ge, h, D, sd, U, HL):
    W_ = lambda a, b, c: h+(D*a+sd*b+U*c)*HL
    NS, NP = 44, 40; rows = []
    for t in np.linspace(0, 1, NS):                                                             # upper skull and snout
        w = _ip(t, [0, .15, .32, .50, .75, .92, 1], [.24, .29, .30, .20, .15, .14, .03]); top = _ip(t, [0, .18, .30, .42, .60, .86, .95, 1], [.22, .26, .25, .16, .12, .115, .10, .03])
        bot = _ip(t, [0, .25, .38, 1], [.20, .07, .02, .02]); row = []
        for th in np.linspace(0, 2*pi, NP, endpoint=False):
            c_, s_ = cos(th), sin(th); r = 1.
            r += .22*_g(t, .31, .09)*_g(abs(c_), .62, .22)*(s_ > 0)                         # brow ridges
            r += .14*_g(t, .92, .05)*_g(abs(c_), .45, .2)*(s_ > 0)                          # nostrils
            r += .10*_g(t, .25, .10)*_g(s_, 0, .3)                                           # cheek ridge
            r += .08*_g(t, .10, .12)*_g(c_, 0, .25)*(s_ > 0)                                 # crest
            b = w*np.sign(c_)*abs(c_)**.9*r; c = (top*np.sign(s_)*abs(s_)**.8 if s_ > 0 else bot*s_)*r
            row.append(W_(t, b, c))
        rows.append(row)
    V, F = grid(rows, True, False, True); gb.add(V, F)
    op = radians(16); rows = []                                                                 # lower jaw, hinged at the back, open a little
    for t in np.linspace(.20, .94, 30):
        w = _ip(t, [.2, .5, .94], [.23, .16, .09]); hh = _ip(t, [.2, .5, .94], [.12, .07, .035]); row = []
        for th in np.linspace(0, 2*pi, 28, endpoint=False):
            c_, s_ = cos(th), sin(th); b = w*np.sign(c_)*abs(c_)**.8; c = -.02+(.012*s_ if s_ > 0 else hh*s_)
            a = t-.20; row.append(W_(.20+a*cos(op)-(c+.02)*sin(op)*0, b, -.02+(c+.02)*cos(op)-a*sin(op)))
        rows.append(row)
    V, F = grid(rows, True, False, True); gb.add(V, F)
    V, F = tube([W_(.30, 0, -.06), W_(.62, 0, -.09), W_(.80, 0, -.11)], [.05*HL, .04*HL, .02*HL], 12); ge.add(V, F)            # the throat glows between the jaws
    for k in (-1, 1):
        for a, L_ in ((.48, .045), (.58, .05), (.68, .055), (.78, .085), (.88, .05)):        # upper fangs and lower teeth
            w = _ip(a, [0, .15, .32, .50, .75, .92, 1], [.24, .29, .30, .20, .15, .14, .03])*.82
            V, F = tube([W_(a, k*w, -.005), W_(a+.01, k*w*.95, -.005-L_)], [.018*HL, .0008], 6); gs.add(V, F)
            jl = a-.20; zj = -.02-jl*sin(op)
            if a < .9: V, F = tube([W_(.20+jl, k*w*.85, zj), W_(.20+jl+.01, k*w*.8, zj+L_*.7)], [.014*HL, .0008], 6); gs.add(V, F)
        e = W_(.35, k*.30, .13); V, F = tube([e-D*.06*HL, e, e+D*.06*HL], [.025*HL, .07*HL, .025*HL], 12); ge.add(V, F)        # almond eyes under the brow
        P = [W_(.06, k*.13, .21), W_(-.25, k*.19, .34), W_(-.62, k*.25, .40), W_(-.98, k*.26, .30)]                          # main horns
        P = smooth_path(P, 6); n = len(P); rr = [(.075-.071*(i/(n-1))**1.1)*HL for i in range(n)]
        V, F = tube(P, rr, 12); gs.add(V, F)
        for i in range(1, n-4, 2):
            T = (P[i+1]-P[i-1]).normalized(); torus(gs, P[i], T, rr[i]*.95, rr[i]*.18, 12, 4)
        P = smooth_path([W_(.12, k*.25, .08), W_(-.12, k*.36, .10), W_(-.40, k*.40, .02)], 5); n = len(P)
        V, F = tube(P, [(.04-.037*i/(n-1))*HL for i in range(n)], 8); gs.add(V, F)                                            # lower horns
        for j, (cz, L_) in enumerate(((.02, .36), (-.08, .30), (-.16, .24))):                                                 # cheek spikes
            V, F = tube([W_(.12-.03*j, k*.27, cz), W_(.12-.03*j-L_, k*(.33+.05*j), cz-.05)], [.028*HL, .0008], 6); gs.add(V, F)
        P = smooth_path([W_(.95, k*.07, .03), W_(.88, k*.18, -.05), W_(.72, k*.26, -.12), W_(.55, k*.30, -.20)], 5); n = len(P)
        V, F = tube(P, [(.012-.011*i/(n-1))*HL for i in range(n)], 6); gs.add(V, F)                                           # barbels
    for i in range(6):                                                                                                        # mane spikes down the neck
        a = -.04-.10*i; V, F = tube([W_(a, 0, .16-.02*i), W_(a-.12, 0, .30-.03*i)], [.03*HL, .0008], 6); gs.add(V, F)
def ring_dragon(nm, s, xc, w, d, z0, z1):
    gb, gs, ge = Geo(), Geo(), Geo(); N_ = 200; turns = 1.25; up = Vector((0, 0, 1))
    A = [-pi/2-s*2*pi*turns*(1-i/N_) for i in range(N_+1)]
    Z = [z0+.060+.085*(i/N_)**1.2 for i in range(N_+1)]
    R = [.009+.040*(i/N_)**.6 for i in range(N_+1)]
    P, NO = [], []
    for i in range(N_+1):
        p = ring_hand(xc, w, d, A[i], Z[i]+.022*sin(i*.16), R[i]*.75+.003+.006*(1+sin(i*.13))); P.append(p)                 # the body rises and falls as it coils
        NO.append((Vector((p.x-xc, p.y, 0))).normalized())
    rows = []
    for i in range(N_+1):                                                                       # body: flattened, a keel along the back
        T = (P[min(N_, i+1)]-P[max(0, i-1)]).normalized(); n_ = (NO[i]-T*NO[i].dot(T)).normalized(); u_ = T.cross(n_).normalized(); row = []
        for ph in np.linspace(0, 2*pi, 22, endpoint=False):
            k_ = 1+.35*_g(ph if ph < pi else ph-2*pi, 0, .28); row.append(P[i]+(n_*cos(ph)*k_+u_*sin(ph)*.78)*R[i])
        rows.append(row)
    V, F = grid(rows, True, False, True); gb.add(V, F)
    for i in range(10, N_-8, 4):                                                                # back plates, leaning to the tail
        T = (P[i+1]-P[i-1]).normalized(); n_ = (NO[i]-T*NO[i].dot(T)).normalized()
        V, F = tube([P[i]+n_*R[i]*1.2, P[i]+n_*(R[i]*2.3+.006)-T*R[i]*.9], [R[i]*.32, .0006], 5); gs.add(V, F)
    for f in (.34, .86):                                                                        # hind and fore legs, claws hooked onto the hand
        i = int(f*N_); T = (P[i+1]-P[i-1]).normalized(); u_ = T.cross(NO[i]).normalized()
        for k in (-1, 1):
            sh = P[i]+u_*k*R[i]*.7; foot = ring_hand(xc, w, d, A[i]+s*.10, Z[i]+k*R[i]*2.0, .004)
            el = (sh+foot)/2+NO[i]*R[i]*1.1-T*R[i]*.5
            LP = smooth_path([sh, el, foot], 4); V, F = tube(LP, [R[i]*(.55-.30*j/(len(LP)-1)) for j in range(len(LP))], 10); gb.add(V, F)
            for c in (-1, 0, 1):
                dr = (T*s*1.0+u_*k*.35*c+u_*k*.25).normalized()
                CP = smooth_path([foot, foot+dr*R[i]*.9+NO[i]*R[i]*.25, foot+dr*R[i]*1.6-NO[i]*R[i]*.15], 4); V, F = tube(CP, [R[i]*.17*(1-j/(len(CP)-1))+.0004 for j in range(len(CP))], 6); gs.add(V, F)
    T = (P[-1]-P[-3]).normalized(); D = (T+up*.18).normalized(); sd = D.cross(up).normalized(); U = sd.cross(D).normalized()      # the head runs on along the fist: seen in profile from the front
    if sd.y > 0: sd = -sd
    dragon_head(gb, gs, ge, P[-1]-D*.010+sd*.004, D, sd, U, .23)
    gb.make('Dragon ring', S_['dragon'], nm, sharp=0); gs.make('Dragon spikes', S_['dragonedge'], nm, sharp=40); ge.make('Dragon eyes', S_['dragonglow'], nm, sharp=0)
def scale_skin(m):
    """overlapping scales on the dragon's metal: Voronoi cells as raised plates, dark in the gaps"""
    nt = m.node_tree
    if 'Scales' in nt.nodes: return
    B = [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'][0]; tc = nt.nodes.new('ShaderNodeTexCoord')
    vo = nt.nodes.new('ShaderNodeTexVoronoi'); vo.name = 'Scales'; vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = 260; nt.links.new(tc.outputs['Object'], vo.inputs['Vector'])
    bp = nt.nodes.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .9; bp.inputs['Distance'].default_value = .0015; nt.links.new(vo.outputs['Distance'], bp.inputs['Height'])
    prev = B.inputs['Normal'].links[0].from_socket if B.inputs['Normal'].links else None
    if prev: nt.links.new(prev, bp.inputs['Normal'])
    nt.links.new(bp.outputs[0], B.inputs['Normal'])
    mr = nt.nodes.new('ShaderNodeMapRange'); mr.inputs[1].default_value = 0; mr.inputs[2].default_value = .08; nt.links.new(vo.outputs['Distance'], mr.inputs[0])
    prevc = B.inputs['Base Color'].links[0].from_socket if B.inputs['Base Color'].links else None
    mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[6].default_value = (.02, .012, .005, 1)
    if prevc: nt.links.new(prevc, mx.inputs[7])
    else: mx.inputs[7].default_value = B.inputs['Base Color'].default_value
    nt.links.new(mr.outputs[0], mx.inputs[0]); nt.links.new(mx.outputs[2], B.inputs['Base Color'])
if 'RW' in globals():
    scale_skin(S_['dragon'])
    gB = [n for n in S_['dragonglow'].node_tree.nodes if n.type == 'BSDF_PRINCIPLED'][0]                        # hot orange, not white: the film raises it when the power wakes
    gB.inputs['Emission Strength'].default_value = 1.6; gB.inputs['Emission Color'].default_value = (1., .22, .03, 1)
    for nm, s in (('Arm_L', -1), ('Arm_R', 1)): ring_dragon(nm, s, s*RX, RW, RD, RZ0, RZ1)
