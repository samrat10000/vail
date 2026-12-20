# The Gaoler's dungeon. Run by look.py with exec: wet slabs, block wall with a barred arch full of cold light, hanging chains.
import random, bmesh
from math import exp
g_ = random.Random(7); CELL = []
def stone(name, c1, c2, wet):
    m = bpy.data.materials.new(name); m.use_nodes = True; N_ = m.node_tree.nodes; l = m.node_tree.links.new; B = N_['Principled BSDF'].inputs; co = N_.new('ShaderNodeNewGeometry').outputs['Position']
    def noise(s, d=7, r=.65): n = N_.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = s; n.inputs['Detail'].default_value = d; n.inputs['Roughness'].default_value = r; l(co, n.inputs['Vector']); return n.outputs['Fac']
    def ramp(x, a, b, o0=0., o1=1.): n = N_.new('ShaderNodeMapRange'); n.interpolation_type = 'SMOOTHSTEP'; l(x, n.inputs[0]); [setattr(n.inputs[i+1], 'default_value', v) for i, v in enumerate((a, b, o0, o1))]; return n.outputs[0]
    def mix(f, a, b):
        n = N_.new('ShaderNodeMix'); n.data_type = 'RGBA'; l(f, n.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): n.inputs[i].default_value = (*v, 1)
            else: l(v, n.inputs[i])
        return n.outputs[2]
    def bump(h, s, d, prev=None):
        n = N_.new('ShaderNodeBump'); n.inputs['Strength'].default_value = s; n.inputs['Distance'].default_value = d; l(h, n.inputs['Height'])
        if prev: l(prev, n.inputs['Normal'])
        return n.outputs[0]
    big, mid, fine = noise(.45), noise(2.4, 9, .7), noise(14, 8, .72); ao = N_.new('ShaderNodeAmbientOcclusion'); ao.samples = 6; ao.inputs['Distance'].default_value = .35
    l(mix(ramp(ao.outputs['AO'], .25, .85), (.004, .005, .004), mix(ramp(mid, .55, .70), mix(ramp(fine, .35, .65), c1, c2), tuple(v*.35 for v in c1))), B['Base Color'])
    l(ramp(big, .43, .56, .78, .06 if wet else .55), B['Roughness']); l(bump(mid, .7, .10, bump(fine, .5, .025)), B['Normal']); return m
fs, ws = stone('Cell floor', (.020, .021, .023), (.060, .060, .062), True), stone('Cell wall', (.028, .029, .031), (.085, .083, .080), False)
im_ = bpy.data.materials.get('Black iron print')
def put(name, bm, mat, smooth=False):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    o = bpy.data.objects.new(name, me); COL.objects.link(o); CELL.append(o); return o
def blocks(name, L, mat, bev):
    bm = bmesh.new()
    for c, s, r in L:
        v = bmesh.ops.create_cube(bm, size=1)['verts']
        for p in v: p.co = Vector((p.co.x*s[0]*(1+g_.uniform(-.03, .03)), p.co.y*s[1]*(1+g_.uniform(-.03, .03)), p.co.z*s[2]*(1+g_.uniform(-.03, .03))))
        bmesh.ops.rotate(bm, verts=v, cent=(0, 0, 0), matrix=__import__('mathutils').Euler([radians(a) for a in r]).to_matrix()); bmesh.ops.translate(bm, verts=v, vec=c)
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bev, segments=3, profile=.6, affect='EDGES'); return put(name, bm, mat)
L = []; y = -13.
while y < 7.4:                                                             # floor slabs in crooked rows
    d = g_.uniform(1.5, 2.1); x = -11+g_.uniform(-1, 0)
    while x < 11: w_ = g_.uniform(1.4, 2.9); L.append(((x+w_/2, y+d/2, -.25+(g_.uniform(-.045, 0))), (w_-.05, d-.05, .5), (g_.uniform(-.7, .7), g_.uniform(-.7, .7), 0))); x += w_
    y += d
blocks('Cell slabs', L, fs, .035)
AX_, RR, ZC, YW = 1.0, 3.5, 6.0, 7.6; inside = lambda x, z, e=0: abs(x-AX_) < RR+e and (z < ZC or (x-AX_)**2+(z-ZC)**2 < (RR+e)**2)
L = []; z = 0.
while z < 15:
    h = g_.uniform(.8, 1.1); x = -13+g_.uniform(-1, 0)
    while x < 12:
        w_ = g_.uniform(1.2, 2.3); a, b = x, x+w_; zc = z+h/2
        if any(inside(a+(b-a)*t, zc, .42) for t in (0, .25, .5, .75, 1)):  # cut the block at the arch
            c_ = [t for t in [a+(b-a)*i/40 for i in range(41)] if not inside(t, zc, .42)]
            if len(c_) < 5: x += w_; continue
            lo = [t for t in c_ if t < AX_] or [t for t in c_ if t > AX_]; a, b = min(lo), max(lo)
        L.append((((a+b)/2, YW+.6+g_.uniform(-.09, .05), zc), (b-a-.04, 1.2, h-.04), (0, 0, 0))); x += w_
    z += h
for s_ in (-1, 1):
    for i in range(7): L.append(((AX_+s_*(RR+.28), YW+.42, .43+.86*i), (.72 if i % 2 else .9, 1.5, .83), (0, 0, 0)))
for i in range(13): t = pi*(i+.5)/13; L.append(((AX_+(RR+.32)*cos(t), YW+.42, ZC+(RR+.32)*sin(t)), (.90, 1.5, 1.0), (0, -(t*180/pi), 0)))
for s_ in (-1, 1):
    for i in range(16):                                                    # side walls
        for j in range(12): L.append(((s_*10.2+g_.uniform(-.08, .08), -12+1.6*j+(i % 2)*.8, .48+.96*i), (1.2, 1.56, .92), (0, 0, 0)))
blocks('Cell blocks', L, ws, .06)
def rods(name, P, r, n=14):
    bm = bmesh.new()
    for pts in P:
        R_ = []
        for i, p in enumerate(pts): d = (Vector(pts[min(len(pts)-1, i+1)])-Vector(pts[max(0, i-1)])).normalized(); a = d.cross(Vector((0, 1, .01))).normalized(); b = d.cross(a); R_.append([bm.verts.new(Vector(p)+(a*cos(2*pi*k/n)+b*sin(2*pi*k/n))*r) for k in range(n)])
        for u, w_ in zip(R_, R_[1:]): [bm.faces.new((u[k], u[(k+1) % n], w_[(k+1) % n], w_[k])) for k in range(n)]
    return put(name, bm, im_, True)
P = []                                                                     # bars, torn outward where he walked through
for i in range(9):
    x = AX_-RR+.35+(2*RR-.7)*i/8; top = ZC+max(0, RR**2-(x-AX_)**2)**.5; k = exp(-((i-4)/1.5)**2); sd = -1 if i < 4 else 1
    P.append([(x+sd*1.15*k*exp(-((z-3.0)/1.9)**2), YW+.5-.75*k*exp(-((z-2.8)/1.7)**2), z) for z in [top*j/28 for j in range(29)]])
rods('Cell bars', P, .105); rods('Cell cross bars', [[(AX_-RR+2*RR*t/10, YW+.5, z) for t in range(11)] for z in (6.6, 8.1)], .085)
def hang(x, y, z0, z1, l=.46, w=.135, r=.045):
    bm = bmesh.new(); n = int((z1-z0)/(l-2.4*r)); m_ = 8
    for i in range(n):
        c = Vector((x+.05*sin(i*.35+x), y, z0+l/2+i*(l-2.4*r))); s1, nn = (Vector((1, 0, 0)), Vector((0, 1, 0))) if i % 2 else (Vector((0, 1, 0)), Vector((1, 0, 0))); h = l/2-w; R_ = []
        for j in range(24): t = 2*pi*(j+.5)/24; e = s1*cos(t)+Vector((0, 0, sin(t))); q0 = c+e*w+Vector((0, 0, h if sin(t) > 0 else -h)); R_.append([bm.verts.new(q0+(e*cos(2*pi*k/m_)+nn*sin(2*pi*k/m_))*r) for k in range(m_)])
        for j in range(24): u, v_ = R_[j], R_[(j+1) % 24]; [bm.faces.new((u[k], u[(k+1) % m_], v_[(k+1) % m_], v_[k])) for k in range(m_)]
    put('Cell chain', bm, im_, True)
for x, y, z0 in ((-4.2, 5.8, 4.6), (-3.3, 3.4, 7.2), (5.3, 5.6, 4.2), (4.4, 2.6, 7.0), (-5.6, 4.4, 6.0), (6.4, 4.0, 5.6)): hang(x, y, z0, 15)
gm = bpy.data.materials.new('Cell sky'); gm.use_nodes = True; e_ = gm.node_tree.nodes.new('ShaderNodeEmission'); e_.inputs[0].default_value = (.035, .075, .17, 1); e_.inputs[1].default_value = .5; gm.node_tree.links.new(e_.outputs[0], gm.node_tree.nodes['Material Output'].inputs[0]); bm = bmesh.new(); bm.faces.new([bm.verts.new(p) for p in ((-12, 18, -2), (16, 18, -2), (16, 18, 18), (-12, 18, 18))]); put('Cell sky', bm, gm)
bm = bmesh.new(); bmesh.ops.create_circle(bm, cap_ends=True, segments=64, radius=3.1); [setattr(v, 'co', Vector((v.co.x+3.7, 17.6, v.co.y+10.6))) for v in bm.verts]; mm = gm.copy(); n_ = [n for n in mm.node_tree.nodes if n.type == 'EMISSION'][0].inputs; n_[0].default_value = (.62, .76, 1, 1); n_[1].default_value = 1.7; tn = mm.node_tree.nodes.new('ShaderNodeTexNoise'); tn.inputs['Scale'].default_value = .55; tn.inputs['Detail'].default_value = 9; cr_ = mm.node_tree.nodes.new('ShaderNodeValToRGB'); cr_.color_ramp.elements[0].position = .36; cr_.color_ramp.elements[1].position = .62; cr_.color_ramp.elements[0].color = (.20, .27, .40, 1); cr_.color_ramp.elements[1].color = (.80, .90, 1, 1); gp = mm.node_tree.nodes.new('ShaderNodeNewGeometry'); mm.node_tree.links.new(gp.outputs['Position'], tn.inputs['Vector']); mm.node_tree.links.new(tn.outputs['Fac'], cr_.inputs[0]); mm.node_tree.links.new(cr_.outputs[0], n_[0]); put('Cell moon', bm, mm)
def cell_lights(light):
    light((AX_+1.5, 16, 9.5), (-.5, 0, 2.0), (.50, .70, 1), 6500, 1.6)            # moon through the arch: rim, long bar shadows on the wet floor
    light((-5.5, -6.5, 9), (-.2, 0, 3.6), (.86, .92, 1), 2100, 1.5)          # cold key from a hole above
    light((7.5, -1.5, 3.2), (0, 0, 3.0), (1, .40, .12), 1500, .8)           # torch off screen
    light((-3.2, 6.6, 7.6), (-.3, 0, 4.0), (.50, .70, 1), 1500, 1.0); light((4.6, 6.6, 7.2), (.3, 0, 4.0), (.50, .70, 1), 1300, 1.0)     # moon rim on both shoulders
    light((-8, 3.5, 3), (-3, 2.5, 1), (1, .42, .14), 380, .8)               # second torch, on the mace and skulls
