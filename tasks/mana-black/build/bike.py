"""Royal Enfield Himalayan 450, Mana Black. Built in metres, faces -Y, ground at z 0, rider's left is +X.
blender -b --factory-startup --python tasks/mana-black/build/bike.py -- tasks/mana-black/models/Mana-Black.blend
Stage 1: blockout. Every large part in its place and size, traced from photo 04, plain materials."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import *
import kit
OUT = sys.argv[sys.argv.index('--')+1] if '--' in sys.argv else 'Mana-Black.blend'
reset()

# ---------------------------------------------------------------- materials (plain for the blockout, each with its own roughness)
M = dict(
    paint=mat('Paint matte black', (.018, .018, .019), .58, coat_weight := 0) if False else mat('Paint matte black', (.018, .018, .019), .58),
    camo=mat('Camo grey', (.20, .205, .21), .55),
    satin=mat('Plastic satin black', (.022, .022, .023), .42),
    grain=mat('Plastic grained black', (.016, .016, .017), .78),
    seat=mat('Seat cover', (.012, .012, .013), .86),
    tread=mat('Rubber tread', (.016, .016, .016), .92),
    wall=mat('Rubber sidewall', (.020, .020, .021), .55),
    steel=mat('Powder coat steel', (.014, .014, .015), .36),
    alu=mat('Cast aluminium black', (.028, .028, .029), .45, .45),
    brushed=mat('Brushed steel silencer', (.55, .55, .56), .30, 1.),
    header=mat('Heated header', (.48, .36, .22), .32, 1.),
    bolt=mat('Machined bolt', (.72, .72, .73), .20, 1.),
    screen=mat('Clear screen', (.85, .87, .88), .04, 0., **{'Transmission Weight': .92, 'IOR': 1.49}),
    lens=mat('Lens', (.95, .95, .95), .02, 0., **{'Transmission Weight': 1., 'IOR': 1.5}),
    orange=mat('Orange reflector', (.85, .32, .04), .25),
    spoke=mat('Spoke steel', (.80, .80, .81), .16, 1.),
    rim=mat('Rim black anodised', (.020, .020, .021), .32, .6),
    disc=mat('Disc steel', (.58, .58, .59), .30, 1.),
    chain=mat('Chain steel', (.10, .095, .09), .42, 1.),
    slider=mat('Fork slider', (.62, .62, .63), .12, 1.),
    chrome=mat('Reflector chrome', (.9, .9, .9), .05, 1.),
)

# ---------------------------------------------------------------- nodes
RAKE = radians(26); OFF = .035
AF, AR = Vector((0, -.755, .3435)), Vector((0, .755, .324))           # axles; tyres sit 4 mm into the ground under their weight
A_ = Vector((0, sin(RAKE), cos(RAKE))); B_ = Vector((0, cos(RAKE), -sin(RAKE)))
def S(t, x=0., o=OFF): return AF+A_*t+B_*o+Vector((x, 0, 0))               # steering axis (o=OFF) or fork leg axis (o=0)
def L(t, x=0.): return S(t, x, 0.)
PIV = Vector((0, .245, .495))
node('Bike')
st = node('Steer', S(.69), 'Bike', (-RAKE, 0, 0), 'ZXY')
fl = node('Fork_Lower', (0, 0, 0), 'Steer'); fl.matrix_world = Matrix.Translation(AF) @ st.matrix_world.to_3x3().to_4x4(); bpy.context.view_layer.update()
wf = node('Wheel_F', (0, 0, 0), 'Fork_Lower'); wf.matrix_world = Matrix.Translation(AF); bpy.context.view_layer.update()
node('Swingarm', PIV, 'Bike'); wr = node('Wheel_R', (0, 0, 0), 'Swingarm'); wr.matrix_world = Matrix.Translation(AR)
node('Stand', (.125, .075, .30), 'Bike')
node('Seat_Point', (0, .218, .860), 'Bike')
GRIP = Vector((.355, -.248, 1.158))
node('Grip_L', (0, 0, 0), 'Steer'); NODES['Grip_L'].matrix_world = Matrix.Translation(GRIP)
node('Grip_R', (0, 0, 0), 'Steer'); NODES['Grip_R'].matrix_world = Matrix.Translation(GRIP*Vector((-1, 1, 1)))
node('Peg_L', (.175, .272, .440), 'Bike'); node('Peg_R', (-.175, .272, .440), 'Bike'); bpy.context.view_layer.update()

def X(v, x): return Vector((x, v[0], v[1]))
def P3(px, py, x=0.): y, z = ph(px, py); return Vector((x, y, z))

# ---------------------------------------------------------------- wheels
def tyre(name, A, R, rb, hw, bw, nseg, depth, nb, parent):
    """dual-sport tyre: sidewalls with a rim line, a squarish crown and staggered tread blocks as real geometry"""
    h = R-rb; rc = rb+.50*h; prof = []
    for t in np.linspace(0, 1, 10, endpoint=False): prof.append((rb+(rc-rb)*t, -(bw+(hw-bw)*sin(pi/2*t)**.8), 'wall'))
    for th in np.linspace(0, pi, 61): c, s = cos(th), sin(th); prof.append((rc+(R-depth-rc)*abs(s)**.62, -hw*np.sign(c)*abs(c)**.70, 'crown'))
    for t in np.linspace(1, 0, 10, endpoint=False)[1:]: prof.append((rb+(rc-rb)*t, (bw+(hw-bw)*sin(pi/2*t)**.8), 'wall'))
    prof.append((rb, bw, 'wall')); prof += [(rb-.002, bw*.5, 'in'), (rb-.002, -bw*.5, 'in')]
    pr = np.array([(p[0], p[1]) for p in prof]); n = len(pr); nrm = np.zeros_like(pr)
    for i in range(n): d = pr[(i+1) % n]-pr[i-1]; nrm[i] = (d[1], -d[0]); nrm[i] /= np.linalg.norm(nrm[i])+1e-9
    if nrm[n//2][0] < 0: nrm = -nrm
    lat = np.array([p[1]/hw for p in pr]); crown = np.array([p[2] == 'crown' for p in prof])
    V = []; rows = []
    for k in range(nseg):
        a = 2*pi*k/nseg; f = (a/(2*pi)*nb) % 1; row = []
        for i in range(n):
            r, s = pr[i]; d = 0.
            if crown[i]:
                u = lat[i]; au = abs(u)
                if au < .30: on = ((f+.18*au+.0) % 1) < .40
                elif au < 1.08: g = (f+(.5 if u > 0 else 0)+.10*(au-.3)) % 1; on = g < .58 and not (.26 < g < .31 and au < .6)
                else: on = False
                d = depth if on else 0.
            rr, ss = r+nrm[i][0]*d, s+nrm[i][1]*d; row.append((A.x+ss, A.y+rr*sin(a), A.z+rr*cos(a)))
        rows.append(row)
    Vv, F = grid([[rows[k][i] for k in range(nseg)] for i in range(n)], True, True)
    Vv = [(x, y, max(z, 0.)) for x, y, z in Vv]                    # the weight flattens the contact patch
    o = mesh(name, Vv, F, M['tread'], parent, sharp=28); return o

tyre('Tyre_F', AF, .3475, .2667, .0378, .029, 1500, .0075, 46, 'Wheel_F')
tyre('Tyre_R', AR, .3280, .2159, .0618, .039, 1500, .0085, 40, 'Wheel_R')

def rim(name, A, rb, hw, parent):
    p = [(rb-.003, -hw), (rb+.012, -hw), (rb+.013, -hw+.004), (rb+.002, -hw+.007), (rb-.005, -.012), (rb-.008, 0), (rb-.005, .012), (rb+.002, hw-.007), (rb+.013, hw-.004), (rb+.012, hw), (rb-.003, hw), (rb-.016, hw-.004), (rb-.024, hw-.012), (rb-.026, 0), (rb-.024, -hw+.012), (rb-.016, -hw+.004)]
    V, F = revolve(p, 180, A, (1, 0, 0)); return mesh(name, V, F, M['rim'], parent, sharp=40)
rim('Rim_F', AF, .2667, .031, 'Wheel_F'); rim('Rim_R', AR, .2159, .043, 'Wheel_R')

def hub(name, A, w, rf, parent):
    p = [(.012, -w-.012), (.03, -w-.012), (.03, -w), (rf, -w+.004), (rf, -w+.010), (.042, -w+.016), (.038, 0), (.042, w-.016), (rf, w-.010), (rf, w-.004), (.03, w), (.03, w+.012), (.012, w+.012)]
    V, F = revolve(p, 48, A, (1, 0, 0), closed=False, caps=False); return mesh(name, V, F, M['alu'], parent)
hub('Hub_F', AF, .052, .056, 'Wheel_F'); hub('Hub_R', AR, .062, .066, 'Wheel_R')

def spokes(name, A, rb, hw, w, rf, n, parent):
    """tubeless spokes: from the hub flanges to bosses on the outer rim flanges, crossed three times"""
    g = Geo(); rr = rb-.020
    for k in range(n):
        side = 1 if k % 2 else -1; a_r = 2*pi*k/n; lead = 1 if (k//2) % 2 else -1; a_h = a_r-lead*radians(60)
        p0 = A+Vector((side*(w-.007), rf*.92*sin(a_h), rf*.92*cos(a_h))); p1 = A+Vector((side*(hw-.006), rr*sin(a_r), rr*cos(a_r)))
        V, F = tube([p0, p1], .0021, 6, True); g.add(V, F)
    return g.make(name, M['spoke'], parent, sharp=0)
spokes('Spokes_F', AF, .2667, .031, .052, .056, 36, 'Wheel_F'); spokes('Spokes_R', AR, .2159, .043, .062, .066, 36, 'Wheel_R')

def disc(name, A, x, ro, ri, parent, carrier_r):
    V, F = revolve([(ri, x-.0025), (ro, x-.0025), (ro, x+.0025), (ri, x+.0025)], 120, A, (1, 0, 0)); mesh(name, V, F, M['disc'], parent, sharp=60)
    V, F = revolve([(.036, x-.004), (carrier_r, x-.004), (carrier_r, x+.004), (.036, x+.004)], 60, A, (1, 0, 0)); return mesh(name+' carrier', V, F, M['alu'], parent, sharp=60)
disc('Disc_F', AF, .062, .160, .118, 'Wheel_F', .122); disc('Disc_R', AR, -.074, .135, .095, 'Wheel_R', .099)
V, F = revolve([(.0105, -.12), (.0105, .12)], 16, AF, (1, 0, 0), False, True); mesh('Axle_F', V, F, M['bolt'], 'Fork_Lower')
V, F = revolve([(.0105, -.145), (.0105, .145)], 16, AR, (1, 0, 0), False, True); mesh('Axle_R', V, F, M['bolt'], 'Swingarm')

# ---------------------------------------------------------------- fork, clamps, bar, controls
g = Geo(); g2 = Geo()
for x in (-.105, .105):
    V, F = tube([L(.06, x), L(.62, x)], .0215, 24); g.add(V, F)                          # inner tube, rides in the outer one
    V, F = tube([L(.36, x), L(.40, x), L(.84, x)], [.031, .029, .029], 28); g2.add(V, F)    # outer tube
mesh('Fork inner tubes', g.V, g.F, M['slider'], 'Fork_Lower'); mesh('Fork outer tubes', g2.V, g2.F, M['steel'], 'Steer')
for x in (-.105, .105):
    V, F = tube([L(-.035, x), L(0, x), L(.03, x), L(.085, x)], [.022, .030, .029, .024], 20); mesh('Fork foot', V, F, M['alu'], 'Fork_Lower')
    s = 1 if x > 0 else -1; ring = []                                                   # guard: a curved shell in front of and outside the inner tube
    for t in np.linspace(.06, .37, 14):
        c = L(t, x); row = []
        for a in np.linspace(-1.9, .35, 12): row.append(c+Vector((s*sin(-a)*.036, -cos(a)*.036*0+(-.036*cos(a))*A_.z, 0))+B_*0)
        ring.append(row)
    R2 = []
    for t in np.linspace(.07, .37, 16):
        c = L(t, x); row = []
        for a in np.linspace(-.25*pi, .95*pi, 14):                                     # a=0 points forward, a>0 swings outward
            d = (-B_)*cos(a)+Vector((s, 0, 0))*sin(a); w = 1.0+.15*(t-.07)/.3; row.append(c+d*.037*w)
        R2.append(row)
    V, F = grid(R2, False, False); o = mesh('Fork guard', V, F, M['grain'], 'Fork_Lower'); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .003
    for t in (.10, .33): V, F = tube([L(t, x), L(t, x)-B_*.036+Vector((s*.012, 0, 0))], .007, 8); mesh('Guard bolt', V, F, M['bolt'], 'Fork_Lower')
    V, F = box(L(.25, x)-B_*.041+Vector((s*.012, 0, 0)), (.010, .014, .040)); o = mesh('Fork reflector', V, F, M['orange'], 'Fork_Lower')
    o.rotation_euler = (0, 0, 0)
# fork reflector boxes need the fork tilt
for o in [o for o in bpy.data.objects if o.name.startswith('Fork reflector')]:
    me = o.data; c = sum((v.co for v in me.vertices), Vector())/len(me.vertices); R = Matrix.Rotation(-RAKE, 4, 'X')
    for v in me.vertices: v.co = R @ (v.co-c)+c
for nm, t in (('Bottom clamp', .60), ('Top clamp', .78)):
    sec = [(x, y) for x, y in superring(0, 0, .15, .034, .034, 32, 3.5)]
    R2 = [[S(t+dt)+Vector((x, 0, 0))+B_*(z-OFF*.5) for x, z in sec] for dt in (-.014, .014)]
    V, F = grid(R2, True, False, True); mesh(nm, V, F, M['alu'], 'Steer')
V, F = tube([S(.55), S(.84)], .021, 20); mesh('Steering stem', V, F, M['steel'], 'Steer')
for x in (-.035, .035):
    V, F = tube([S(.79, x), S(.86, x)], .015, 16); mesh('Bar riser', V, F, M['alu'], 'Steer')
BC = S(.86)+Vector((0, 0, .008))
bar = [Vector((-.41, -.228, 1.163)), Vector((-.29, -.27, 1.155)), Vector((-.22, -.30, 1.135)), Vector((-.12, -.335, 1.10)), Vector((0, BC.y, BC.z))]
bar = bar+[Vector((-p.x, p.y, p.z)) for p in reversed(bar[:-1])]
import mathutils.geometry as mg
pts = [p for p in mathutils.geometry.interpolate_bezier(bar[0], bar[0], bar[1], bar[1], 2)] if False else None
def smooth_path(P, n=8):
    out = []
    for i in range(len(P)-1):
        p0, p1 = P[max(i-1, 0)], P[i]; p2, p3 = P[i+1], P[min(i+2, len(P)-1)]
        for t in np.linspace(0, 1, n, endpoint=False):
            t2, t3 = t*t, t*t*t; out.append(.5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t2+(-p0+3*p1-3*p2+p3)*t3))
    return out+[P[-1]]
V, F = tube(smooth_path(bar, 10), .0112, 18); mesh('Handlebar', V, F, M['steel'], 'Steer')
for s in (-1, 1):
    d = (Vector((s*.41, -.228, 1.163))-Vector((s*.29, -.27, 1.155))).normalized()
    p0 = Vector((s*.29, -.27, 1.155)); V, F = tube([p0+d*.005, p0+d*.125], .0165, 20); mesh('Grip', V, F, M['tread'], 'Steer')
    V, F = tube([p0+d*.125, p0+d*.145], .0155, 16); mesh('Bar end', V, F, M['alu'], 'Steer')
    V, F = box(Vector((s*.255, -.29, 1.155)), (.05, .05, .045)); o = mesh('Switch block', V, F, M['satin'], 'Steer'); bevel(o, .008, 2)
    lev = [Vector((s*.235, -.31, 1.15)), Vector((s*.27, -.345, 1.15)), Vector((s*.34, -.34, 1.145)), Vector((s*.40, -.325, 1.14))]
    V, F = tube(smooth_path(lev, 6), .0065, 8); mesh('Lever', V, F, M['alu'], 'Steer')
    hg = phs([(745, 172), (760, 164), (790, 161), (806, 168), (812, 184), (806, 202), (790, 211), (768, 212), (752, 205), (745, 190)])
    V, F = slab(hg, s*.285, s*.425); o = mesh('Hand guard', V, F, M['grain'], 'Steer'); bevel(o, .012, 3)
    V, F = tube([Vector((s*.405, -.24, 1.162)), Vector((s*.415, -.28, 1.17)), Vector((s*.40, -.31, 1.178))], .007, 8); mesh('Hand guard arm', V, F, M['alu'], 'Steer')
    V, F = tube([Vector((s*.26, -.30, 1.17)), Vector((s*.28, -.27, 1.26)), Vector((s*.315, -.235, 1.36))], .0055, 8); mesh('Mirror stalk', V, F, M['steel'], 'Steer')
    c = Vector((s*.322, -.226, 1.385)); V, F = revolve([(.001, -.012), (.042, -.012), (.046, -.004), (.044, .006), (.001, .008)], 40, c, (0, 1, 0), False, True)
    mesh('Mirror head', V, F, M['satin'], 'Steer')
    V, F = revolve([(.001, .0081), (.039, .0081), (.039, .0092), (.001, .0092)], 40, c, (0, 1, 0), False, True); mesh('Mirror glass', V, F, M['chrome'], 'Steer')
V, F = box(Vector((-.215, -.295, 1.192)), (.04, .03, .03)); o = mesh('Brake reservoir', V, F, M['satin'], 'Steer'); bevel(o, .006, 2)
V, F = tube([Vector((-.215, -.296, 1.182)), Vector((-.215, -.300, 1.133))], .009, 10); mesh('Reservoir stem', V, F, M['alu'], 'Steer')
# dash: round, on the steering, faces the rider
dc = Vector((0, -.512, 1.158)); dn = Vector((0, .55, .83)).normalized()
V, F = revolve([(.001, -.022), (.05, -.022), (.058, -.012), (.058, .010), (.054, .016), (.001, .016)], 48, dc, dn, False, True); mesh('Dash', V, F, M['satin'], 'Steer')
V, F = tube([dc-dn*.02, S(.80)+Vector((0, 0, .01))], .010, 10); mesh('Dash bracket', V, F, M['steel'], 'Steer')

# ---------------------------------------------------------------- frame
g = Geo()
HT = [S(.565), S(.815)]
V, F = tube(HT, .029, 24); mesh('Head tube', V, F, M['steel'])
for s in (-1, 1):
    spar = [S(.70)+Vector((s*.02, .02, 0)), Vector((s*.11, -.27, .86)), Vector((s*.125, -.05, .727)), Vector((s*.13, .15, .70)), Vector((s*.13, .24, .62)), Vector((s*.13, .25, .42)), Vector((s*.12, .20, .31))]
    V, F = tube(smooth_path(spar, 8), .017, 14); g.add(V, F)
    fm = [S(.62)+Vector((s*.02, .01, 0)), Vector((s*.075, -.30, .80)), Vector((s*.085, -.265, .735))]
    V, F = tube(smooth_path(fm, 6), .013, 12); g.add(V, F)
    V, F = slab([(-.29, .755), (-.25, .76), (-.245, .70), (-.285, .70)], s*.07, s*.10); g.add(V, F)
    sub = [Vector((s*.125, -.05, .727)), Vector((s*.11, .25, .78)), Vector((s*.10, .60, .82)), Vector((s*.075, .90, .855))]
    V, F = tube(smooth_path(sub, 8), .0125, 12); g.add(V, F)
    low = [Vector((s*.13, .24, .60)), Vector((s*.115, .45, .70)), Vector((s*.10, .64, .815))]
    V, F = tube(smooth_path(low, 6), .0115, 12); g.add(V, F)
    pp = phs([(455, 455), (510, 460), (520, 500), (500, 540), (460, 545), (440, 505)])
    V, F = slab(pp, s*.124, s*.140); g.add(V, F)
for a, b in (((-.13, .22, .66), (.13, .22, .66)), ((-.10, .60, .82), (.10, .60, .82)), ((-.085, .30, .70), (.085, .30, .70))):
    V, F = tube([Vector(a), Vector(b)], .012, 12); g.add(V, F)
V, F = tube([Vector((-.15, PIV.y, PIV.z)), Vector((.15, PIV.y, PIV.z))], .011, 12); g.add(V, F)
g.make('Frame', M['steel'], sharp=50)

# ---------------------------------------------------------------- swingarm, shock, chain
g = Geo()
for s in (-1, 1):
    R2 = []
    for t in np.linspace(0, 1, 18):
        c = PIV.lerp(AR, t)+Vector((s*.12, 0, 0)); h = .036-.012*t; w = .022; R2.append([c+Vector((x, 0, z)) for x, z in superring(0, 0, w, h, h, 20, 6)])
    V, F = grid(R2, True, False, True); g.add(V, F)
    V, F = box(AR+Vector((s*.12, .015, 0)), (.03, .07, .05)); g.add(V, F)
c1 = PIV.lerp(AR, .30); V, F = tube([c1+Vector((-.12, 0, 0)), c1+Vector((.12, 0, 0))], .018, 14); g.add(V, F)
c2 = PIV.lerp(AR, .05); V, F = tube([c2+Vector((-.12, 0, 0)), c2+Vector((.12, 0, 0))], .024, 16); g.add(V, F)
o = g.make('Swingarm arms', M['steel'], 'Swingarm', sharp=50)
V, F = tube([c1+Vector((0, 0, .01)), Vector((0, .345, .465))], .02, 12); mesh('Shock link', V, F, M['alu'], 'Swingarm')
V, F = tube([Vector((0, .30, .70)), Vector((0, .345, .47))], .022, 16); mesh('Shock body', V, F, M['alu'])
Sh = [Vector((0, .30, .70)).lerp(Vector((0, .345, .47)), t) for t in np.linspace(.15, .78, 60)]
V, F = tube([p+Vector((.036*cos(i*.95), .036*sin(i*.95)*.0, 0))*0+p for i, p in enumerate(Sh)], .0, 3) if False else (None, None)
sp = []
for i in range(200):
    t = i/199; p = Vector((0, .30, .70)).lerp(Vector((0, .345, .47)), .18+.55*t); a = t*2*pi*9; sp.append(p+Vector((.040*cos(a), .040*sin(a), 0)))
V, F = tube(sp, .0065, 8); mesh('Shock spring', V, F, M['satin'])
for t in (.17, .74):
    p = Vector((0, .30, .70)).lerp(Vector((0, .345, .47)), t); d = (Vector((0, .345, .47))-Vector((0, .30, .70))).normalized(); V, F = tube([p-d*.006, p+d*.006], .049, 24); mesh('Spring seat', V, F, M['alu'])
# chain on the rider's left (+X): front sprocket on the engine, rear sprocket on the hub, the swingarm arm sits inside the loop
FS = Vector((.104, .168, .452)); RS = AR+Vector((.104, 0, 0)); rfs, rrs = .036, .102
V, F = revolve([(.012, -.004), (rfs, -.004), (rfs, .004), (.012, .004)], 32, FS, (1, 0, 0)); mesh('Front sprocket', V, F, M['chain'])
V, F = revolve([(.06, -.0035), (rrs, -.0035), (rrs, .0035), (.06, .0035)], 90, RS, (1, 0, 0)); mesh('Rear sprocket', V, F, M['chain'], 'Wheel_R')
V, F = revolve([(.04, .055), (.07, .066), (.07, .072), (.04, .08)], 40, AR, (1, 0, 0), False, False); mesh('Sprocket carrier', V, F, M['alu'], 'Wheel_R')
d = RS-FS; dist = d.length; dh = d.normalized(); ang = asin((rrs-rfs)/dist) if False else __import__('math').asin((rrs-rfs)/dist)
def tangent_loop():
    import math
    e = dh; nrm = Vector((0, -e.z, e.y))                                                # in-plane normal (points up-ish)
    th = math.atan2(e.z, e.y); out = []
    a_top = th+pi/2+ang; a_bot = th-pi/2-ang
    for a in np.linspace(a_top, a_bot+2*pi, 60)[::-1]: pass
    pts = []
    for a in np.linspace(a_bot, a_top, 24): pts.append(RS+Vector((0, cos(a)*rrs, sin(a)*rrs)))
    for a in np.linspace(a_top, a_bot+2*pi, 14)[1:]: pass
    top0 = RS+Vector((0, cos(a_top)*rrs, sin(a_top)*rrs)); top1 = FS+Vector((0, cos(a_top)*rfs, sin(a_top)*rfs))
    for t in np.linspace(0, 1, 30)[1:-1]: pts.append(top0.lerp(top1, t))
    for a in np.linspace(a_top, a_bot+2*pi, 16): pts.append(FS+Vector((0, cos(a)*rfs, sin(a)*rfs)))
    b0 = FS+Vector((0, cos(a_bot)*rfs, sin(a_bot)*rfs)); b1 = RS+Vector((0, cos(a_bot)*rrs, sin(a_bot)*rrs))
    for t in np.linspace(0, 1, 30)[1:-1]: pts.append(b0.lerp(b1, t))
    return pts
cp = tangent_loop(); R2 = [[p+Vector((x, 0, 0))+Vector((0, 0, 0)) for p in cp] for x in (-.0045, .0045)]
V, F = [], []
loop = cp; nl = len(loop); g = Geo()
for x0 in (-.0045,):
    rows = []
    for i, p in enumerate(loop):
        q = loop[(i+1) % nl]-loop[i-1]; q.normalize(); nn = Vector((0, -q.z, q.y))
        rows.append([p+Vector((-.0045, 0, 0))+nn*.004, p+Vector((.0045, 0, 0))+nn*.004, p+Vector((.0045, 0, 0))-nn*.004, p+Vector((-.0045, 0, 0))-nn*.004])
    Vv, Ff = grid(rows, True, True); g.add(Vv, Ff)
g.make('Chain', M['chain'], sharp=40)
gd = [FS.lerp(RS, t)+Vector((0, 0, .055)) for t in np.linspace(.22, .78, 2)]
V, F = slab([(p.y, p.z) for p in [FS.lerp(RS, .25), FS.lerp(RS, .75)]]+[(FS.lerp(RS, .75).y, FS.lerp(RS, .75).z+.05), (FS.lerp(RS, .25).y, FS.lerp(RS, .25).z+.05)], .095, .130)
o = mesh('Chain guard', [(x, y, z+.012) for x, y, z in V], F, M['grain'], 'Swingarm'); bevel(o, .006, 2)

# ---------------------------------------------------------------- engine
g = Geo()
case = phs([(455, 500), (490, 478), (540, 462), (600, 452), (650, 455), (700, 470), (722, 505), (722, 560), (712, 600), (690, 625), (620, 632), (540, 628), (490, 612), (462, 585), (452, 545)])
V, F = slab(case, -.155, .155); o = mesh('Crankcase', V, F, M['alu']); bevel(o, .02, 3)
cyl = phs([(603, 456), (700, 470), (724, 400), (716, 386), (622, 384), (600, 410)])
V, F = slab(cyl, -.10, .10); o = mesh('Cylinder', V, F, M['alu']); bevel(o, .012, 2)
for nm, c, r, x0, x1 in (('Clutch cover', (583, 523), .099, -.155, -.198), ('Pump cover', (643, 533), .060, -.155, -.188), ('Stator cover', (585, 520), .098, .155, .19), ('Sprocket cover', (500, 505), .055, .155, .17)):
    y, z = ph(*c); V, F = revolve([(.001, x0), (r, x0), (r, x1+(.006 if x1 < 0 else -.006)), (r-.008, x1), (.001, x1)], 56, (0, y, z), (1, 0, 0), False, True); o = mesh(nm, V, F, M['alu'], sharp=50)
rad = superring(0, 0, .17, .11, .11, 32, 5); yc, zc = ph(757, 425)
V, F = grid([[Vector((x, yc+dy, zc+z)) for x, z in rad] for dy in (-.028, .028)], True, False, True); o = mesh('Radiator', V, F, M['steel']); bevel(o, .006, 2)
for s in (-1, 1):
    V, F = slab(phs([(744, 380), (770, 382), (774, 468), (758, 478), (746, 468)]), s*.165, s*.178); o = mesh('Radiator shroud', V, F, M['satin']); bevel(o, .004, 2)
V, F = box(Vector((0, .13, .70)), (.22, .22, .14)); o = mesh('Air box', V, F, M['satin']); bevel(o, .02, 3)
V, F = tube([Vector((0, -.02, .70)), Vector((0, .06, .70))], .03, 16); mesh('Throttle body', V, F, M['alu'])

# ---------------------------------------------------------------- exhaust (rider's right, -X)
hp = [(722, 468, -.02), (738, 492, -.03), (735, 530, -.045), (720, 580, -.05), (700, 604, -.052), (660, 614, -.054), (560, 616, -.058), (500, 610, -.075), (452, 597, -.115), (418, 584, -.15)]
hpath = smooth_path([P3(px, py, x) for px, py, x in hp], 8)
V, F = tube(hpath, .0195, 18); mesh('Exhaust header', V, F, M['header'])
sil = phs([(251, 483), (303, 489), (355, 517), (402, 553), (418, 562), (412, 590), (405, 597), (355, 581), (305, 564), (259, 543), (249, 528)])
V, F = slab(sil, -.115, -.218); o = mesh('Silencer', V, F, M['brushed']); bevel(o, .022, 4, 25)
V, F = slab(phs([(480, 606), (560, 614), (680, 612), (700, 598), (722, 545), (730, 505), (738, 507), (732, 550), (712, 604), (690, 624), (560, 626), (482, 618)]), -.085, -.020); o = mesh('Exhaust shield', V, F, M['brushed']); bevel(o, .006, 2)
V, F = tube([P3(255, 500, -.16), P3(232, 470, -.13)], .008, 8); mesh('Silencer hanger', V, F, M['steel'])
V, F = tube([P3(232, 470, -.13), Vector((-.09, .62, .79))], .008, 8); mesh('Silencer hanger arm', V, F, M['steel'])

# ---------------------------------------------------------------- tank (the hardest shape: high in the middle, cut in for the knees)
top = [(540, 346), (560, 330), (575, 313), (590, 292), (610, 272), (630, 256), (650, 245), (670, 238), (690, 236), (710, 237), (728, 241), (745, 250), (760, 262), (768, 272)]
bot = [(540, 372), (560, 377), (600, 381), (650, 381), (700, 379), (740, 376), (760, 372), (768, 362)]
wid = [(540, .12), (560, .15), (600, .19), (650, .225), (700, .232), (740, .22), (760, .18), (768, .12)]
it = lambda L_, x: float(np.interp(x, [a for a, b in L_], [b for a, b in L_]))
R2 = []
for px in np.linspace(540, 768, 40):
    tz = it(top, px); bz = it(bot, px); y, zt = ph(px, tz); _, zb = ph(px, bz); cz = zb+.42*(zt-zb); knee = max(0, 1-(px-540)/110)
    R2.append([Vector((x, y, z)) for x, z in superring(0, cz, it(wid, px), cz-zb, zt-cz, 48, 3.2, .42, .10+.35*knee)])
V, F = grid(R2, True, False, True); o = mesh('Tank', V, F, M['paint'])
for s in (-1, 1):                                                                       # front lobes, outside the fork's sweep
    R2 = []
    for px in np.linspace(700, 806, 18):
        y, _ = ph(px, 0); zt = ph(px, it([(700, 262), (740, 268), (780, 282), (800, 300), (806, 318)], px))[1]; zb = ph(px, it([(700, 382), (760, 375), (790, 365), (806, 345)], px))[1]
        w = .072*(1-((px-700)/112)**4)**.5+.004; cx = s*(.19-.025*(px-700)/106); cz = (zt+zb)/2
        R2.append([Vector((x, y, z)) for x, z in superring(cx, cz, w, cz-zb, zt-cz, 32, 2.6)])
    V, F = grid(R2, True, False, True); mesh('Tank shroud', V, F, M['paint'])
V, F = revolve([(.001, 0), (.032, 0), (.034, .006), (.03, .012), (.001, .013)], 32, Vector((0, ph(718, 0)[0], ph(0, 238)[1]-.006)), (0, -.1, 1), False, True); mesh('Filler cap', V, F, M['alu'])
for s in (-1, 1):                                                                       # tank rails around the front lobes
    rp = [(712, 384, .19), (708, 330, .225), (716, 276, .235), (760, 268, .255), (840, 282, .262), (896, 298, .245), (902, 312, .24), (885, 324, .24), (820, 330, .255), (760, 352, .26), (730, 384, .235), (712, 384, .19)]
    V, F = tube(smooth_path([P3(px, py, s*x) for px, py, x in rp], 6), .0125, 12); mesh('Tank rail', V, F, M['steel'])
    V, F = tube([P3(840, 282, s*.262), S(.70, s*.04)], .011, 10); mesh('Tank rail brace', V, F, M['steel'])
    V, F = tube([P3(712, 384, s*.19), P3(712, 440, s*.16), Vector((s*.11, -.27, .55))], .011, 10); mesh('Tank rail foot', V, F, M['steel'])

# ---------------------------------------------------------------- seat, tail, side panels
stp = [(255, 302), (300, 304), (350, 306), (400, 313), (440, 320), (470, 327), (495, 331), (520, 328), (545, 321), (565, 312), (580, 302), (590, 293)]
sbp = [(255, 318), (300, 322), (350, 330), (400, 340), (450, 350), (500, 358), (540, 360), (570, 345), (590, 318)]
swp = [(255, .085), (300, .10), (400, .13), (480, .155), (540, .14), (575, .10), (590, .05)]
R2 = []
for px in np.linspace(255, 590, 46):
    y, zt = ph(px, it(stp, px)); _, zb = ph(px, it(sbp, px)); cz = zb+.55*(zt-zb)
    R2.append([Vector((x, y, z)) for x, z in superring(0, cz, it(swp, px), cz-zb, zt-cz, 40, 4.2, .25, .05)])
V, F = grid(R2, True, False, True); mesh('Seat', V, F, M['seat'])
ttp = [(132, 300), (200, 300), (260, 304), (300, 310)]; tbp = [(132, 312), (160, 326), (200, 334), (260, 340), (300, 346)]; twp = [(132, .035), (160, .07), (220, .09), (300, .105)]
R2 = []
for px in np.linspace(132, 300, 22):
    y, zt = ph(px, it(ttp, px)); _, zb = ph(px, it(tbp, px)); cz = (zt+zb)/2
    R2.append([Vector((x, y, z)) for x, z in superring(0, cz, it(twp, px), cz-zb, zt-cz, 32, 5)])
V, F = grid(R2, True, False, True); mesh('Tail', V, F, M['satin'])
pan = phs([(168, 312), (300, 316), (400, 330), (450, 342), (470, 352), (470, 400), (440, 440), (410, 446), (380, 432), (340, 421), (300, 409), (260, 394), (240, 386), (220, 366), (200, 344), (186, 330)])
ins = phs([(212, 342), (300, 356), (338, 372), (346, 404), (300, 402), (256, 392), (236, 378)])
for s in (-1, 1):
    V, F = slab(pan, s*.085, s*.135); o = mesh('Side panel', V, F, M['satin']); bevel(o, .010, 3)
    V, F = slab(ins, s*.133, s*.139); o = mesh('Side panel inset', V, F, M['camo']); bevel(o, .002, 1)
    V, F = slab(phs([(462, 392), (520, 386), (562, 386), (576, 398), (560, 416), (480, 422)]), s*.10, s*.145); o = mesh('Under seat panel', V, F, M['paint']); bevel(o, .008, 2)
V, F = slab(phs([(136, 306), (126, 312), (126, 334), (110, 352), (92, 378), (76, 402), (68, 412), (74, 416), (88, 402), (104, 378), (120, 354), (140, 312)]), -.012, .012); o = mesh('Plate holder', V, F, M['satin']); bevel(o, .003, 1)
pc = P3(80, 380); V, F = box(pc, (.17, .006, .13))
V = [(Matrix.Rotation(radians(-28), 3, 'X') @ (Vector(v)-pc))+pc for v in V]; o = mesh('Number plate', V, F, M['satin']); bevel(o, .002, 1)
for s in (-1, 1):
    V, F = tube([P3(124, 336, 0), P3(112, 326, s*.10)], .006, 8); mesh('Indicator stalk', V, F, M['grain'])
    V, F = tube([P3(118, 324, s*.10), P3(100, 324, s*.105)], [.012, .016], 14); mesh('Indicator', V, F, M['lens'])
V, F = tube([P3(222, 330, -.10), P3(222, 296, -.07), P3(222, 294, .07), P3(222, 330, .10)], .006, 8, prof=[(1.6, .5), (-1.6, .5), (-1.6, -.5), (1.6, -.5)]); mesh('Seat strap', V, F, M['grain'])
# rear hugger on the swingarm
R2 = []
for a in np.linspace(radians(10), radians(64), 24):
    d = Vector((0, -sin(a), cos(a))); c = AR+d*(.372+.012*(a-radians(10))); R2.append([c+Vector((x, 0, 0)) for x in np.linspace(-.085, .085, 9)])
V, F = grid(R2, False, False); o = mesh('Rear hugger', V, F, M['satin'], 'Swingarm'); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .004
V, F = tube([AR+Vector((.085, -sin(radians(64))*.383, cos(radians(64))*.383)), PIV.lerp(AR, .55)+Vector((.12, 0, .02))], .007, 8); mesh('Hugger stay', V, F, M['steel'], 'Swingarm')

# ---------------------------------------------------------------- front: headlight, screen, beak, hugger
hc = Vector((0, -.618, .996)); hn = Vector((0, -1, -.05)).normalized()
V, F = revolve([(.001, -.06), (.06, -.06), (.082, -.03), (.088, .0), (.088, .03), (.001, .03)], 56, hc, hn, False, True); mesh('Headlight shell', V, F, M['satin'])
V, F = revolve([(.088, .028), (.092, .036), (.082, .038), (.075, .032)], 56, hc, hn, True); mesh('Headlight ring', V, F, M['alu'])
V, F = revolve([(.001, .032), (.075, .030), (.072, .036), (.001, .040)], 56, hc, hn, False, True); mesh('Headlight lens', V, F, M['lens'])
V, F = tube([hc+Vector((0, .06, 0)), S(.72)-B_*.01], .016, 12); mesh('Headlight bracket', V, F, M['steel'])
cl = [(924, 302), (925, 262), (921, 232), (912, 200), (899, 170), (885, 146), (871, 128)]
cl = smooth_path([Vector((0, *ph(*p))) for p in cl], 4); R2 = []
for i, c in enumerate(cl):
    v = i/(len(cl)-1); hw = .15-.07*v**2.2-.06*max(0, v-.85)/.15; row = []
    for u in np.linspace(-1, 1, 25): row.append(c+Vector((u*hw, .065*u*u*(1-.8*v), 0)))
    R2.append(row)
V, F = grid(R2, False, False); o = mesh('Screen', V, F, M['screen']); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .004
for s in (-1, 1):
    V, F = tube([Vector((s*.10, -.61, 1.08)), Vector((s*.07, -.56, 1.04)), S(.76, s*.03)], .007, 8); mesh('Screen bracket', V, F, M['steel'])
btop = [(885, 322), (930, 320), (960, 326), (1000, 339), (1040, 350), (1047, 355)]; bbot = [(885, 350), (930, 346), (960, 350), (990, 358), (1040, 362), (1047, 357)]; bw = [(885, .07), (930, .09), (980, .085), (1047, .045)]
R2 = []
for px in np.linspace(885, 1047, 30):
    y, zt = ph(px, it(btop, px)); _, zb = ph(px, it(bbot, px)); w = it(bw, px); row = []
    for a in np.linspace(-pi/2, pi/2, 15): row.append(Vector((w*sin(a), y, zb+(zt-zb)*cos(a)**.35)))
    R2.append(row)
V, F = grid(R2, False, False); o = mesh('Beak', V, F, M['satin']); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .004
V, F = tube([Vector((0, ph(890, 0)[0], ph(0, 330)[1])), Vector((0, -.60, .93))], .018, 10); mesh('Beak mount', V, F, M['steel'])
R2 = []
for a in np.linspace(radians(-18), radians(104), 40):
    d = Vector((0, sin(a), cos(a))); c = AF+d*(.380 if a < radians(60) else .380-.025*(a-radians(60)))
    R2.append([c+Vector((x, 0, 0)) for x in np.linspace(-.062, .062, 9)])
V, F = grid(R2, False, False); o = mesh('Front hugger', V, F, M['satin'], 'Fork_Lower'); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .004
for s in (-1, 1):
    V, F = tube([AF+Vector((s*.058, .38*sin(radians(20)), .38*cos(radians(20)))), L(.3965, s*.09)], .006, 8); mesh('Hugger bracket', V, F, M['steel'], 'Fork_Lower')
cal = AF+Vector((.088, .118, -.065)); V, F = box(cal, (.045, .08, .06)); o = mesh('Front caliper', V, F, M['alu'], 'Fork_Lower'); bevel(o, .01, 2)
V, F = tube([cal+Vector((0, -.02, .03)), L(.10, .105)+Vector((0, .02, 0))], .009, 8); mesh('Caliper mount', V, F, M['alu'], 'Fork_Lower')
cr = AR+Vector((-.092, .03, -.115)); V, F = box(cr, (.04, .07, .05)); o = mesh('Rear caliper', V, F, M['alu'], 'Swingarm'); bevel(o, .01, 2)
V, F = tube([cr+Vector((-.01, 0, .02)), AR+Vector((-.12, 0, -.01))], .009, 8); mesh('Rear caliper bracket', V, F, M['alu'], 'Swingarm')

# ---------------------------------------------------------------- pegs, levers, stand
for s in (-1, 1):
    pc = NODES['Peg_L' if s > 0 else 'Peg_R'].location
    V, F = tube([pc+Vector((-s*.065, 0, 0)), pc+Vector((s*.055, 0, 0))], .017, 12, prof=[(1, .6), (-1, .6), (-1, -.6), (1, -.6)]); o = mesh('Foot peg', V, F, M['tread'])
    V, F = slab([(pc.y-.05, pc.z+.02), (pc.y+.02, pc.z+.03), (PIV.y+.02, PIV.z), (PIV.y-.04, PIV.z-.03)], s*.10, s*.125); o = mesh('Peg hanger', V, F, M['alu']); bevel(o, .006, 2)
V, F = tube(smooth_path([Vector((-.135, .25, .44)), Vector((-.145, .15, .40)), Vector((-.16, .06, .395))], 5), .008, 8); mesh('Brake pedal', V, F, M['alu'])
V, F = tube(smooth_path([Vector((.135, .15, .47)), Vector((.15, .08, .44)), Vector((.165, .05, .43))], 5), .007, 8); mesh('Gear lever', V, F, M['alu'])
sp = NODES['Stand'].location
V, F = tube([sp, sp+Vector((.012, .30, .07))], [.014, .011], 12); mesh('Side stand leg', V, F, M['steel'], 'Stand')
V, F = box(sp+Vector((.014, .31, .066)), (.03, .06, .012)); mesh('Side stand foot', V, F, M['steel'], 'Stand')
V, F = tube([sp+Vector((-.005, 0, .02)), Vector((.11, .02, .29))], .012, 10); mesh('Side stand bracket', V, F, M['steel'])

bpy.context.view_layer.update()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(OUT), compress=True)
print('saved', OUT, len([o for o in bpy.data.objects if o.type == 'MESH']), 'meshes')
