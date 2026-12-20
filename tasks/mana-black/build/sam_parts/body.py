# ---- Sam's body: boxy open jacket over a white shirt, ribbed hem and cuffs, zip; block head with mask, eyes and brows; loose trousers; skate shoes
def loft_loops(cx, cy, zs, sec):
    """rows of closed loops: sec(z) -> list of (x, y) offsets"""
    return grid([[Vector((cx+x, cy+y, z)) for x, y in sec(z)] for z in zs], True, False, True)
def box_sec(w, d, e=6, n=48):
    return [(w*np.sign(cos(a))*abs(cos(a))**(2/e), d*np.sign(sin(a))*abs(sin(a))**(2/e)) for a in [2*pi*i/n for i in range(n)]]
# open jacket: a boxy shell round the back and sides, two fronts that stop short of the middle
def jacket_path(gap, w, d, n=150):
    """plan path from the right front edge, round the back, to the left front edge (front is -Y, the gap is open)"""
    sx = lambda a: w*np.sign(cos(a))*abs(cos(a))**(2/8); sy = lambda a: d*np.sign(sin(a))*abs(sin(a))**(2/8)
    lo, hi = -pi/2, 0.
    for _ in range(40):
        m = (lo+hi)/2; lo, hi = (m, hi) if sx(m) < gap else (lo, m)
    return [(sx(a), sy(a)) for a in np.linspace(lo, pi-lo, n)]
JP = jacket_path(.30, 1.045, .545)
zs = np.linspace(2.16, 3.975, 46)
R2 = []
for z in zs:
    fl = .012*max(0, (2.6-z)/.45)                                                       # a little fuller towards the hem
    R2.append([Vector((x*(1+fl), y*(1+fl)+(-.006*sin(z*17)*(abs(x) < .45)*(y < 0)), z)) for x, y in JP])
V, F = grid(R2, False, False); o = mesh('Jacket', V, F, S_['jacket'], 'Torso', sharp=40); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .045; m.offset = -1
V, F = flat([(x*1.01, y*1.01) for x, y in box_sec(1.05, .55, 8, 64)], [circle2((0, -.02), .40, 40)], 3.965, 4.005, lambda u, v, w: Vector((u, v, w))); o = mesh('Jacket yoke', V, F, S_['jacket'], 'Torso', sharp=40); bevel(o, .02, 2)
for s in (-1, 1):                                                                        # lapels: the front edges turn back a little
    V, F = slab([(-.548, 2.16), (-.548, 3.97), (-.51, 3.97), (-.51, 2.16)], s*.30, s*.42); V = [(x, y, z) for x, y, z in V]; o = mesh('Jacket facing', V, F, S_['jacket'], 'Torso', sharp=35); bevel(o, .012, 2)
# ribbed hem and its rib lines
R2 = []
for z in np.linspace(2.0, 2.18, 10):
    R2.append([Vector((x*1.02, y*1.03, z)) for x, y in JP])
V, F = grid(R2, False, False); o = mesh('Jacket hem', V, F, S_['rib'], 'Torso', sharp=40); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .07; m.offset = -.2
g = Geo()
for i in range(0, len(JP), 2):
    x, y = JP[i]; c = Vector((x*1.035, y*1.045, 2.09)); V, F = tube([c-Vector((0, 0, .085)), c+Vector((0, 0, .085))], .012, 6); g.add(V, F)
g.make('Hem ribs', S_['rib'], 'Torso', sharp=0)
# zip along both front edges: tape and teeth
g, gz = Geo(), Geo()
for s in (-1, 1):
    V, F = box(Vector((s*.305, -.552, 3.07)), (.02, .008, 1.82)); g.add(V, F)
    for z in np.arange(2.05, 3.95, .028): V, F = box(Vector((s*.293, -.556, z+.007*s)), (.022, .012, .013)); gz.add(V, F)
g.make('Zip tape', S_['jacket'], 'Torso', sharp=40); gz.make('Zip teeth', S_['zip'], 'Torso', sharp=40)
# white shirt under it, the hem shows below the jacket
V, F = loft_loops(0, 0, np.linspace(1.93, 3.96, 20), lambda z: [(x*(1+.025*max(0, (2.1-z)/.17)), y*(1+.03*max(0, (2.1-z)/.17))) for x, y in box_sec(.985, .505, 7)])
o = mesh('Shirt', V, F, S_['shirt'], 'Torso', sharp=40)
# head: a soft block, skin; eyes and brows sit on the face strip between the fringe and the mask
V, F = loft_loops(0, 0, np.linspace(4.02, 5.08, 28), lambda z: box_sec(.545*(1-.10*max(0, (z-4.95)/.13)**2), .535*(1-.10*max(0, (z-4.95)/.13)**2), 9, 72))
o = mesh('Head', V, F, S_['skin'], 'Head', sharp=0); bevel(o, .05, 2, 30)
# eyes printed on the face like the avatar's: almond whites, a big dark-brown iris tucked under a heavy upper lash line, a catchlight
g, gw, gb, gl = Geo(), Geo(), Geo(), Geo()
YF = -.536
def on_face(poly, dy): V, F = flat(poly, [], 0, .002, lambda u, v, w: Vector((u, YF-dy-w, v))); return V, F
for s in (-1, 1):
    xi, xo, zc = s*.075, s*.335, 4.615
    def ztop(x): u = (x-xi)/(xo-xi); return zc+.085*sin(pi*min(1, max(0, u))**.85)+.012*(1-u)
    def zbot(x): u = (x-xi)/(xo-xi); return zc-.055*sin(pi*min(1, max(0, u))**1.1)+.006
    xs = np.linspace(xi, xo, 24); alm = [(x, ztop(x)) for x in xs]+[(x, zbot(x)) for x in xs[::-1]]
    gw.add(*on_face(alm, .000))
    ic = (s*.175, 4.612); iris = []
    for a in np.linspace(0, 2*pi, 40, endpoint=False):
        x, z = ic[0]+.098*cos(a), ic[1]+.100*sin(a); z = min(z, ztop(x)-.004); z = max(z, zbot(x)+.004) if abs(x-ic[0]) < .095 else z; iris.append((x, z))
    g.add(*on_face(iris, .001))
    pu = [(ic[0]+.052*cos(a), ic[1]-.006+.056*sin(a)) for a in np.linspace(0, 2*pi, 24, endpoint=False)]; gl.add(*on_face(pu, .002))
    lid = [(x, ztop(x)+.004) for x in xs]+[(xo+s*.040, zc+.050)]+[(x, ztop(x)-.010-.020*((x-xi)/(xo-xi))) for x in xs[::-1]]
    gl.add(*on_face(lid, .003))                                                               # upper lash line, thickening to a small wing at the outer corner
    gw.add(*on_face([(ic[0]-s*.030+.016*cos(a), ic[1]+.035+.016*sin(a)) for a in np.linspace(0, 2*pi, 14, endpoint=False)], .004))
    V, F = tube([Vector((s*.10, YF-.003, 4.79)), Vector((s*.21, YF-.006, 4.805)), Vector((s*.30, YF-.003, 4.785))], .016, 8, prof=[(1, .45), (-1, .45), (-1, -.45), (1, -.45)]); gb.add(V, F)
g.make('Irises', S_['eye'], 'Head', sharp=40); gw.make('Eye whites', S_['eyew'], 'Head', sharp=40); gl.make('Lash lines', S_['lid'], 'Head', sharp=40); gb.make('Brows', S_['brow'], 'Head', sharp=0)
# mask: high neck tube that covers nose and mouth, loose folds, a seam down the front
R2 = []
for z in np.linspace(3.90, 4.52, 34):
    t = (z-3.9)/.62; row = []
    for x, y in box_sec(.625-.035*t, .612-.03*t, 7, 96):
        a = atan2(y, x); fold = .013*sin(z*31+1.7*a+1.3*sin(a*3))*(1-.5*t)+.006*sin(z*57-a*5)+.010*sin(a*4+z*9)
        top = .03*max(0, t-.85)/.15; row.append(Vector((x*(1+fold-top), y*(1+fold-top), z)))
    R2.append(row)
V, F = grid(R2, True, False, False); o = mesh('Mask', V, F, S_['mask'], 'Head', sharp=0); m = o.modifiers.new('Solid', 'SOLIDIFY'); m.thickness = .03
V, F = tube([Vector((0, -.628, 3.92)), Vector((0, -.622, 4.25)), Vector((0, -.600, 4.50))], .009, 8); mesh('Mask seam', V, F, S_['zip'], 'Head', sharp=0)
# arms: one skin each, many loops so joints.py can bend the elbow; ribbed cuffs; block hands
for nm, s in (('Arm_L', -1), ('Arm_R', 1)):
    xc = s*1.52
    def sleeve(z):
        top = max(0, (z-3.86)/.14); w = .505*(1-.10*top**2); d = .505*(1-.10*top**2); fold = .010*sin(z*23+s)*(z < 3.3)
        return [(x*(1+fold), y*(1+fold)) for x, y in box_sec(w, d, 7, 56)]
    V, F = loft_loops(xc, 0, np.linspace(2.36, 4.0, 60), sleeve); o = mesh('Sleeve', V, F, S_['jacket'], nm, sharp=40)
    R2 = []
    for z in np.linspace(2.16, 2.40, 16):
        R2.append([Vector((xc+x*(1+.025*np.sign(sin(atan2(y, x)*28))), y*(1+.025*np.sign(sin(atan2(y, x)*28))), z)) for x, y in box_sec(.47, .475, 6, 112)])
    V, F = grid(R2, True, False, True); mesh('Cuff', V, F, S_['rib'], nm, sharp=60)
    V, F = loft_loops(xc, 0, np.linspace(1.93, 2.18, 8), lambda z: box_sec(.42, .44, 5, 40)); o = mesh('Hand', V, F, S_['skin'], nm, sharp=0); bevel(o, .03, 2, 30)
# legs: loose heavy trousers, folds stacked at the knee and the ankle; skate shoes with two pale stripes at the ankle
for nm, s in (('Leg_L', -1), ('Leg_R', 1)):
    xc = s*.505
    def leg(z):
        knee = exp(-((z-1.05)/.16)**2); ank = exp(-((z-.52)/.16)**2); w = .49+.03*(1-z/2)
        out = []
        for x, y in box_sec(w, .50+.02*(1-z/2), 6, 64):
            a = atan2(y, x); f = (.016*sin(a*7+.6*sin(z*2.3+s))+.009*sin(a*13+z*1.7)+.014*knee*sin(z*30+3*a)+.018*ank*sin(z*36+2*a+s))
            out.append((x*(1+f), y*(1+f)))
        return out
    V, F = loft_loops(xc, 0, np.linspace(.30, 2.0, 80), leg); o = mesh('Trouser leg', V, F, S_['trousers'], nm, sharp=40)
    V, F = loft_loops(xc, -.07, np.linspace(.09, .36, 10), lambda z: box_sec(.455, .52, 6, 48)); o = mesh('Shoe upper', V, F, S_['canvas'], nm, sharp=40); bevel(o, .02, 2)
    V, F = loft_loops(xc, -.075, np.linspace(0.0, .10, 5), lambda z: box_sec(.475, .545, 6, 48)); o = mesh('Shoe sole', V, F, S_['sole'], nm, sharp=40); bevel(o, .015, 2)
    V, F = box(Vector((xc, -.55, .17)), (.86, .12, .14)); o = mesh('Toe cap', V, F, S_['sole'], nm, sharp=40); bevel(o, .04, 3)
    g = Geo()
    for zc in (.24, .30):
        V, F = loft_loops(xc, -.07, [zc-.018, zc+.018], lambda z: box_sec(.462, .527, 6, 48)); g.add(V, F)
    g.make('Shoe stripes', S_['stripe'], nm, sharp=40)
    V, F = loft_loops(xc, -.07, [.355, .385], lambda z: box_sec(.43, .49, 6, 48)); mesh('Shoe collar', V, F, S_['rib'], nm, sharp=40)
