"""MIRROR LAKE scene builder. Kitsune on a black frozen lake at night, and his reflection double under the ice.
The ice is a window into a mirrored world (pure mirror optics), so the double below can move on its own.
Used by stills.py; every shot's poses, camera and effects live in shots.py."""
import bpy, bmesh, math, random, numpy as np
from math import radians, sin, cos, pi
from mathutils import Vector, Matrix, Quaternion

import os
from pathlib import Path
# Kitsune's film-quality model. In the repository it sits at showcase/characters/kitsune/; KITSUNE overrides.
KIT = os.environ.get('KITSUNE') or str(Path(__file__).resolve().parents[2]/'characters'/'kitsune'/'Kitsune.blend')
MOON_AZ, MOON_EL = radians(100), radians(21)   # azimuth from +X toward +Y; the moon sits behind him for most cameras
MOON = Vector((cos(MOON_EL)*cos(MOON_AZ), cos(MOON_EL)*sin(MOON_AZ), sin(MOON_EL)))
JOINTS = ('Root', 'Torso', 'Head', 'Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')
SWORD = ('Blade', 'Blade edge'); FLAIL = ('Flail shaft', 'Flail head', 'Flail chain', 'Flail weight')


def col(name):
    c = bpy.data.collections.new(name); bpy.context.scene.collection.children.link(c); return c


def mat(name, base, rough=.5, metal=0., trans=0., ior=1.45, emit=None, es=0., coat=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF'].inputs
    p['Base Color'].default_value = (*base, 1); p['Roughness'].default_value = rough; p['Metallic'].default_value = metal
    p['Transmission Weight'].default_value = trans; p['IOR'].default_value = ior; p['Coat Weight'].default_value = coat
    if emit: p['Emission Color'].default_value = (*emit, 1); p['Emission Strength'].default_value = es
    return m


def obj(name, me, c, m=None):
    if m: me.materials.append(m)
    o = bpy.data.objects.new(name, me); c.objects.link(o); return o


def camonly(o):
    o.visible_diffuse = o.visible_glossy = o.visible_shadow = o.visible_transmission = o.visible_volume_scatter = False


# ---------------------------------------------------------------- world
def world():
    """night sky, mirrored below the horizon (z -> |z|) so the ice window shows the sky's reflection. Stars and moon are in the shader."""
    w = bpy.data.worlds.new('Night'); bpy.context.scene.world = w; w.use_nodes = True; nt = w.node_tree; N, L = nt.nodes, nt.links; N.clear()
    out = N.new('ShaderNodeOutputWorld'); bg = N.new('ShaderNodeBackground'); L.new(bg.outputs[0], out.inputs[0])
    tc = N.new('ShaderNodeTexCoord'); sep = N.new('ShaderNodeSeparateXYZ'); L.new(tc.outputs['Generated'], sep.inputs[0])
    ab = N.new('ShaderNodeMath'); ab.operation = 'ABSOLUTE'; L.new(sep.outputs[2], ab.inputs[0])
    cmb = N.new('ShaderNodeCombineXYZ'); L.new(sep.outputs[0], cmb.inputs[0]); L.new(sep.outputs[1], cmb.inputs[1]); L.new(ab.outputs[0], cmb.inputs[2])
    # gradient: pale cold glow at the horizon to deep navy at the top
    ramp = N.new('ShaderNodeValToRGB'); L.new(ab.outputs[0], ramp.inputs[0]); e = ramp.color_ramp.elements
    e[0].position, e[0].color = 0., (.030, .042, .068, 1); e[1].position, e[1].color = .55, (.0035, .0050, .0105, 1)
    mid = e.new(.10); mid.color = (.012, .018, .034, 1)
    # stars: sharp voronoi points, sparse
    vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'F1'; vo.inputs['Scale'].default_value = 260; L.new(cmb.outputs[0], vo.inputs['Vector'])
    st = N.new('ShaderNodeMapRange'); st.inputs[1].default_value = .045; st.inputs[2].default_value = 0.; L.new(vo.outputs['Distance'], st.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 40; L.new(cmb.outputs[0], nz.inputs['Vector'])
    gate = N.new('ShaderNodeMapRange'); gate.inputs[1].default_value = .58; gate.inputs[2].default_value = .72; L.new(nz.outputs['Fac'], gate.inputs[0])
    hz = N.new('ShaderNodeMapRange'); hz.inputs[1].default_value = .04; hz.inputs[2].default_value = .25; L.new(ab.outputs[0], hz.inputs[0])
    s1 = N.new('ShaderNodeMath'); s1.operation = 'MULTIPLY'; L.new(st.outputs[0], s1.inputs[0]); L.new(gate.outputs[0], s1.inputs[1])
    s2 = N.new('ShaderNodeMath'); s2.operation = 'MULTIPLY'; L.new(s1.outputs[0], s2.inputs[0]); L.new(hz.outputs[0], s2.inputs[1])
    s3 = N.new('ShaderNodeMath'); s3.operation = 'POWER'; s3.inputs[1].default_value = 3.; L.new(s2.outputs[0], s3.inputs[0])
    sm = N.new('ShaderNodeMath'); sm.operation = 'MULTIPLY'; sm.inputs[1].default_value = .9; L.new(s3.outputs[0], sm.inputs[0])
    # moon disc and its halo
    dp = N.new('ShaderNodeVectorMath'); dp.operation = 'DOT_PRODUCT'; dp.inputs[1].default_value = MOON; L.new(cmb.outputs[0], dp.inputs[0])
    disc = N.new('ShaderNodeMapRange'); disc.inputs[1].default_value = .99985; disc.inputs[2].default_value = .99993; L.new(dp.outputs['Value'], disc.inputs[0])
    halo = N.new('ShaderNodeMapRange'); halo.inputs[1].default_value = .985; halo.inputs[2].default_value = 1.; L.new(dp.outputs['Value'], halo.inputs[0])
    hp = N.new('ShaderNodeMath'); hp.operation = 'POWER'; hp.inputs[1].default_value = 5.; L.new(halo.outputs[0], hp.inputs[0])
    # moon surface: soft maria
    mn = N.new('ShaderNodeTexNoise'); mn.inputs['Scale'].default_value = 900; mn.inputs['Detail'].default_value = 4; L.new(cmb.outputs[0], mn.inputs['Vector'])
    mm = N.new('ShaderNodeMapRange'); mm.inputs[3].default_value = 9.; mm.inputs[4].default_value = 15.; L.new(mn.outputs['Fac'], mm.inputs[0])
    md = N.new('ShaderNodeMath'); md.operation = 'MULTIPLY'; L.new(disc.outputs[0], md.inputs[0]); L.new(mm.outputs[0], md.inputs[1])
    hm = N.new('ShaderNodeMath'); hm.operation = 'MULTIPLY'; hm.inputs[1].default_value = .10; L.new(hp.outputs[0], hm.inputs[0])
    a1 = N.new('ShaderNodeMath'); a1.operation = 'ADD'; L.new(sm.outputs[0], a1.inputs[0]); L.new(md.outputs[0], a1.inputs[1])
    a2 = N.new('ShaderNodeMath'); a2.operation = 'ADD'; L.new(a1.outputs[0], a2.inputs[0]); L.new(hm.outputs[0], a2.inputs[1])
    mc = N.new('ShaderNodeMix'); mc.data_type = 'RGBA'; mc.blend_type = 'ADD'; mc.inputs['Factor'].default_value = 1.
    L.new(ramp.outputs[0], mc.inputs[6]); cc = N.new('ShaderNodeCombineColor'); L.new(a2.outputs[0], cc.inputs[0]); L.new(a2.outputs[0], cc.inputs[1]); L.new(a2.outputs[0], cc.inputs[2])
    tint = N.new('ShaderNodeMix'); tint.data_type = 'RGBA'; tint.blend_type = 'MULTIPLY'; tint.inputs['Factor'].default_value = 1.; L.new(cc.outputs[0], tint.inputs[6]); tint.inputs[7].default_value = (.86, .92, 1., 1)
    L.new(tint.outputs[2], mc.inputs[7]); L.new(mc.outputs[2], bg.inputs['Color']); bg.inputs['Strength'].default_value = 1.


# ---------------------------------------------------------------- land: far mountains (and their camera-only mirror copy)
def mountains(c, cm, seed=3):
    rnd = random.Random(seed); m = mat('Mountain rock', (.016, .018, .022), .85)
    nt = m.node_tree; N, L = nt.nodes, nt.links; p = N['Principled BSDF']
    # snow on the upper slopes that face up
    g = N.new('ShaderNodeNewGeometry'); sz = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'], sz.inputs[0])
    pz = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], pz.inputs[0])
    nz = N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = .012; nz.inputs['Detail'].default_value = 8; L.new(g.outputs['Position'], nz.inputs['Vector'])
    h = N.new('ShaderNodeMath'); h.operation = 'MULTIPLY_ADD'; h.inputs[1].default_value = 180.; L.new(nz.outputs['Fac'], h.inputs[0]); L.new(pz.outputs[2], h.inputs[2])
    hr = N.new('ShaderNodeMapRange'); hr.inputs[1].default_value = 300.; hr.inputs[2].default_value = 420.; L.new(h.outputs[0], hr.inputs[0])
    sl = N.new('ShaderNodeMapRange'); sl.inputs[1].default_value = .45; sl.inputs[2].default_value = .75; L.new(sz.outputs[2], sl.inputs[0])
    mu = N.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; L.new(hr.outputs[0], mu.inputs[0]); L.new(sl.outputs[0], mu.inputs[1])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; L.new(mu.outputs[0], mx.inputs[0]); mx.inputs[6].default_value = (.016, .018, .022, 1); mx.inputs[7].default_value = (.42, .46, .52, 1); L.new(mx.outputs[2], p.inputs['Base Color'])
    far = m.copy(); far.node_tree.nodes['Mix'].inputs[6].default_value = (.040, .050, .070, 1); far.node_tree.nodes['Mix'].inputs[7].default_value = (.30, .36, .45, 1)
    for ring, (r0, hmax) in enumerate(((2600, 900), (4200, 1500))):
        bm = bmesh.new(); seg, rows = 420, 26; verts = []
        ph = [rnd.uniform(0, 2*pi) for _ in range(6)]
        for j in range(rows):
            row = []
            for i in range(seg):
                a = 2*pi*i/seg; ridge = sum(abs(sin(a*f+ph[k]))**1.3/(k+1) for k, f in enumerate((3, 7, 13, 23, 41, 77)))
                u = j/(rows-1); prof = math.exp(-((u-.45)/.22)**2)
                z = hmax*prof*(.30+.70*ridge/1.6)*(.45+.55*abs(sin(a*1.3+ph[0]))*(.6+.4*sin(a*4.1+ph[3]))) - 40
                r = r0 + 900*u + 120*sin(a*5+ph[1])
                row.append(bm.verts.new((r*cos(a), r*sin(a), z)))
            verts.append(row)
        for j in range(rows-1):
            for i in range(seg): bm.faces.new((verts[j][i], verts[j][(i+1) % seg], verts[j+1][(i+1) % seg], verts[j+1][i]))
        me = bpy.data.meshes.new('Range'); bm.to_mesh(me); bm.free(); me.shade_smooth()
        o = obj('Range%d' % ring, me, c, m if ring == 0 else far)
        mo = obj('Range%d mirror' % ring, me, cm); mo.scale.z = -1; camonly(mo)


# ---------------------------------------------------------------- ice
def ice_material():
    """black ice: mostly a tinted window (shows the mirrored world below), with frost patches, scratches and embedded white fracture lines."""
    m = bpy.data.materials.new('Black ice'); m.use_nodes = True; nt = m.node_tree; N, L = nt.nodes, nt.links; N.clear()
    out = N.new('ShaderNodeOutputMaterial'); tc = N.new('ShaderNodeTexCoord')
    tr = N.new('ShaderNodeBsdfTransparent'); tr.inputs[0].default_value = (.70, .76, .82, 1)
    fr = N.new('ShaderNodeBsdfPrincipled'); fr.inputs['Base Color'].default_value = (.30, .36, .44, 1); fr.inputs['Roughness'].default_value = .55; fr.inputs['Coat Weight'].default_value = 0.; fr.inputs['Roughness'].default_value = .72
    # frost patches: large soft noise
    n1 = N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value = .09; n1.inputs['Detail'].default_value = 9; n1.inputs['Roughness'].default_value = .62; L.new(tc.outputs['Object'], n1.inputs['Vector'])
    f1 = N.new('ShaderNodeMapRange'); f1.inputs[1].default_value = .62; f1.inputs[2].default_value = .86; f1.inputs[4].default_value = .30; L.new(n1.outputs['Fac'], f1.inputs[0])
    # streaked scratches from skating wind
    mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.6, 9., 1.); mp.inputs['Rotation'].default_value = (0, 0, radians(28)); L.new(tc.outputs['Object'], mp.inputs[0])
    n2 = N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 3.; n2.inputs['Detail'].default_value = 12; L.new(mp.outputs[0], n2.inputs['Vector'])
    f2 = N.new('ShaderNodeMapRange'); f2.inputs[1].default_value = .64; f2.inputs[2].default_value = .72; f2.inputs[4].default_value = .05; L.new(n2.outputs['Fac'], f2.inputs[0])
    # fracture lines frozen inside the ice
    vo = N.new('ShaderNodeTexVoronoi'); vo.feature = 'DISTANCE_TO_EDGE'; vo.inputs['Scale'].default_value = .45; vo.inputs['Randomness'].default_value = .9; L.new(tc.outputs['Object'], vo.inputs['Vector'])
    f3 = N.new('ShaderNodeMapRange'); f3.inputs[1].default_value = .0035; f3.inputs[2].default_value = 0.; f3.inputs[4].default_value = 0.; L.new(vo.outputs['Distance'], f3.inputs[0])
    a = N.new('ShaderNodeMath'); a.operation = 'MAXIMUM'; L.new(f1.outputs[0], a.inputs[0]); L.new(f2.outputs[0], a.inputs[1])
    b = N.new('ShaderNodeMath'); b.operation = 'MAXIMUM'; L.new(a.outputs[0], b.inputs[0]); L.new(f3.outputs[0], b.inputs[1])
    base = N.new('ShaderNodeMath'); base.operation = 'ADD'; base.inputs[1].default_value = .03; base.use_clamp = True; L.new(b.outputs[0], base.inputs[0])
    mx = N.new('ShaderNodeMixShader'); L.new(base.outputs[0], mx.inputs[0]); L.new(tr.outputs[0], mx.inputs[1]); L.new(fr.outputs[0], mx.inputs[2])
    bump = N.new('ShaderNodeBump'); bump.inputs['Strength'].default_value = .25; L.new(n2.outputs['Fac'], bump.inputs['Height']); L.new(bump.outputs[0], fr.inputs['Normal'])
    L.new(mx.outputs[0], out.inputs[0]); return m


def ice(c, hole=None, scar=None, seed=5):
    """the lake. Outer annulus is plain; the inner 24-unit patch is fine and can carry a jagged hole with a thick edge.
    hole: (cx, cy, r). scar: refrozen hole, white."""
    m = ice_material(); edge = mat('Ice break', (.62, .72, .82), .35, trans=.55, ior=1.31)
    bm = bmesh.new(); R0, R1, seg = 24., 9000., 160
    ring = lambda r: [bm.verts.new((r*cos(2*pi*i/seg), r*sin(2*pi*i/seg), 0)) for i in range(seg)]
    a, b = ring(R0), ring(R1)
    for i in range(seg): bm.faces.new((a[i], a[(i+1) % seg], b[(i+1) % seg], b[i]))
    me = bpy.data.meshes.new('Lake'); bm.to_mesh(me); bm.free(); lake = obj('Lake', me, c, m)
    # inner patch, polar, with optional hole
    rnd = random.Random(seed); bm = bmesh.new(); sg, rows = 96, 40; cx, cy, hr = hole if hole else (0, 0, 0)
    jag = [hr*(1+.28*rnd.uniform(-1, 1)) for _ in range(sg)]
    rows_v = []
    for j in range(rows+1):
        row = []
        for i in range(sg):
            t = 2*pi*i/sg; u = j/rows
            if hole:
                inner = jag[i]; r = inner + (R0 - inner)*(u**1.6)
                p = Vector((cx + r*cos(t), cy + r*sin(t), 0))
                # pull the outer ring back onto the R0 circle around the origin
                if j == rows: p = Vector((R0*cos(t), R0*sin(t), 0))
            else:
                r = R0*max(u, .001)**1.4; p = Vector((r*cos(t), r*sin(t), 0))
            row.append(bm.verts.new(p))
        rows_v.append(row)
    for j in range(rows):
        for i in range(sg): bm.faces.new((rows_v[j][i], rows_v[j][(i+1) % sg], rows_v[j+1][(i+1) % sg], rows_v[j+1][i]))
    if not hole: bm.faces.new(rows_v[0])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.0005)
    me = bpy.data.meshes.new('Ice patch'); bm.to_mesh(me); bm.free(); me.materials.append(m); me.materials.append(edge)
    p = bpy.data.objects.new('Ice patch', me); c.objects.link(p)
    if hole:
        s = p.modifiers.new('thick', 'SOLIDIFY'); s.thickness = .55; s.offset = -1; s.material_offset_rim = 1; s.use_rim = True
    return lake, p


def water(c, cx, cy, r, z=-.32, rough=.04):
    m = mat('Lake water', (.004, .006, .009), rough, coat=0.)
    nt = m.node_tree; N, L = nt.nodes, nt.links; p = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord')
    w = N.new('ShaderNodeTexWave'); w.wave_type = 'RINGS'; w.inputs['Scale'].default_value = .5; w.inputs['Distortion'].default_value = 6; w.inputs['Detail'].default_value = 6
    mp = N.new('ShaderNodeMapping'); mp.inputs['Location'].default_value = (-cx, -cy, 0); L.new(tc.outputs['Object'], mp.inputs[0]); L.new(mp.outputs[0], w.inputs['Vector'])
    bu = N.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = .35; L.new(w.outputs['Fac'], bu.inputs['Height']); L.new(bu.outputs[0], p.inputs['Normal'])
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=r*1.5, fill_type='NGON', location=(cx, cy, z)); o = bpy.context.active_object; o.name = 'Hole water'
    for cc in o.users_collection: cc.objects.unlink(o)
    c.objects.link(o); o.data.materials.append(m); return o


# ---------------------------------------------------------------- breakage
def cracks(c, cx, cy, n=14, rmax=9., rings=2, seed=1, width=.045, z=.006, mname='Crack'):
    """white fracture lines lying in the ice surface: jagged radial spokes with branches, plus broken ring arcs."""
    rnd = random.Random(seed); m = bpy.data.materials.get(mname) or mat(mname, (.20, .24, .29), .8, trans=.5, ior=1.31)
    bm = bmesh.new()
    def strip(pts, w0):
        k = len(pts)-1
        for i, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
            w = w0*(1-.75*i/max(k, 1))
            d = Vector((x1-x0, y1-y0, 0)); L = d.length or 1; nrm = Vector((-d.y/L, d.x/L, 0))*w/2
            q = [Vector((x0, y0, z))-nrm, Vector((x0, y0, z))+nrm, Vector((x1, y1, z))+nrm, Vector((x1, y1, z))-nrm]
            bm.faces.new([bm.verts.new(v) for v in q])
    for k in range(n):
        a = 2*pi*k/n + rnd.uniform(-.2, .2); r = 0.; pts = [(cx, cy)]; L = rmax*rnd.uniform(.5, 1.)
        while r < L:
            r += rnd.uniform(.4, 1.); a += rnd.uniform(-.18, .18); pts.append((cx+r*cos(a), cy+r*sin(a)))
            if rnd.random() < .16:
                b, rr, bp = a + rnd.choice((-1, 1))*rnd.uniform(.4, .9), r, [pts[-1]]
                for _ in range(rnd.randint(2, 4)): rr += rnd.uniform(.3, .8); b += rnd.uniform(-.2, .2); bp.append((cx+rr*cos(b), cy+rr*sin(b)))
                strip(bp, width*.55)
        strip(pts, width*rnd.uniform(.7, 1.3))
    for j in range(rings):
        rr = rmax*(.35+.3*j)
        a0 = rnd.uniform(0, 2*pi)
        for s in range(5):
            if rnd.random() < .35: continue
            pts = [(cx+rr*(1+rnd.uniform(-.06, .06))*cos(a0+s*2*pi/5+t*.9), cy+rr*(1+rnd.uniform(-.06, .06))*sin(a0+s*2*pi/5+t*.9)) for t in np.linspace(0, 1, 7)]
            strip(pts, width*.6)
    me = bpy.data.meshes.new('Cracks'); bm.to_mesh(me); bm.free(); return obj('Cracks', me, c, m)


def ice_ring(c, center, r=(3.5, 7.), n=46, size=(.5, 1.6), seed=40, height=(.3, 4.5)):
    """the shock wave: plates of the lake torn up in a ring round the hit, tilted outward, higher and smaller further in time"""
    rnd = random.Random(seed); m = shard_mat(); cx, cy = center[:2]
    for i in range(n):
        a = 2*pi*i/n + rnd.uniform(-.08, .08); rr = rnd.uniform(*r); s = rnd.uniform(*size)
        bm = bmesh.new(); pts = [bm.verts.new((rnd.uniform(-1, 1)*s, rnd.uniform(-.25, .25)*s, rnd.uniform(-1, 1)*s*1.3)) for _ in range(10)]
        bmesh.ops.convex_hull(bm, input=pts); me = bpy.data.meshes.new('Plate'); bm.to_mesh(me); bm.free(); o = obj('Plate', me, c, m)
        u = (rr - r[0])/(r[1]-r[0]); z = height[0] + (height[1]-height[0])*(1-abs(u-.35))*rnd.uniform(.4, 1.)
        o.location = (cx + rr*cos(a), cy + rr*sin(a), z)
        o.rotation_euler = (rnd.uniform(-.4, .4), radians(rnd.uniform(25, 65)), a)


def shard_mat():
    m = bpy.data.materials.get('Shard ice')
    if m: return m
    return mat('Shard ice', (.80, .90, 1.), .12, trans=.85, ior=1.31)


def shards(c, center, n=30, spread=(4, 4, 3), size=(.2, 1.1), seed=2, flat=.35, up=0.):
    """broken ice plates flying or lying: random convex chunks, flattened"""
    rnd = random.Random(seed); m = shard_mat(); out = []
    for i in range(n):
        bm = bmesh.new(); s = rnd.uniform(*size)
        pts = [bm.verts.new((rnd.uniform(-1, 1)*s, rnd.uniform(-1, 1)*s, rnd.uniform(-1, 1)*s*flat)) for _ in range(9)]
        bmesh.ops.convex_hull(bm, input=pts); me = bpy.data.meshes.new('Shard'); bm.to_mesh(me); bm.free()
        o = obj('Shard', me, c, m)
        o.location = Vector(center) + Vector((rnd.gauss(0, spread[0]), rnd.gauss(0, spread[1]), abs(rnd.gauss(0, spread[2]))+up))
        o.rotation_euler = (rnd.uniform(0, 6.3), rnd.uniform(0, 6.3), rnd.uniform(0, 6.3)); out.append(o)
    return out


def drops(c, center, n=120, spread=(3, 3, 3), size=(.012, .045), stretch=7., vel=(0, 0, 1), seed=4, up=0.):
    rnd = random.Random(seed); m = bpy.data.materials.get('Water drop') or mat('Water drop', (.85, .92, 1.), .03, trans=1., ior=1.33)
    bm0 = bmesh.new(); bmesh.ops.create_uvsphere(bm0, u_segments=10, v_segments=6, radius=1.); me = bpy.data.meshes.new('Drop'); bm0.to_mesh(me); bm0.free(); me.materials.append(m); me.shade_smooth()
    v = Vector(vel).normalized(); q = Vector((0, 0, 1)).rotation_difference(v)
    for i in range(n):
        o = bpy.data.objects.new('Drop', me); c.objects.link(o); s = rnd.uniform(*size)
        o.location = Vector(center) + Vector((rnd.gauss(0, spread[0]), rnd.gauss(0, spread[1]), abs(rnd.gauss(0, spread[2]))+up))
        o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; o.scale = (s, s, s*rnd.uniform(1, stretch))


def crown(c, cx, cy, r, h, seed=6, z=-.2, thick=.06):
    """a ring wall of water thrown up out of the hole, torn at the top into fingers"""
    rnd = random.Random(seed); m = bpy.data.materials.get('Water sheet') or mat('Water sheet', (.82, .9, 1.), .06, trans=1., ior=1.33)
    bm = bmesh.new(); seg, rows = 96, 10; ph = [rnd.uniform(0, 6.3) for _ in range(4)]; V = []
    for j in range(rows+1):
        u = j/rows; row = []
        for i in range(seg):
            a = 2*pi*i/seg; top = h*(.55+.45*abs(sin(a*7+ph[0]))*abs(sin(a*3+ph[1])))
            rr = r*(1+.35*u**1.5) + .15*sin(a*11+ph[2]); row.append(bm.verts.new((cx+rr*cos(a), cy+rr*sin(a), z+top*u)))
        V.append(row)
    for j in range(rows):
        for i in range(seg): bm.faces.new((V[j][i], V[j][(i+1) % seg], V[j+1][(i+1) % seg], V[j+1][i]))
    me = bpy.data.meshes.new('Crown'); bm.to_mesh(me); bm.free(); me.shade_smooth(); o = obj('Crown', me, c, m)
    s = o.modifiers.new('t', 'SOLIDIFY'); s.thickness = thick; return o


def sparks(c, at, n=26, length=(.3, 1.4), seed=8, toward=None, strength=10.):
    rnd = random.Random(seed); m = mat('Spark', (1, .7, .35), .5, emit=(1., .62, .28), es=strength)
    for i in range(n):
        d = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(.3, 1))).normalized()
        if toward is not None: d = (d + Vector(toward)*1.2).normalized()
        L = rnd.uniform(*length); start = Vector(at) + d*rnd.uniform(.1, 1.)
        bpy.ops.mesh.primitive_cylinder_add(vertices=5, radius=.012, depth=L, location=start + d*L/2); o = bpy.context.active_object
        for cc in o.users_collection: cc.objects.unlink(o)
        c.objects.link(o); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(d); o.data.materials.append(m); camonly(o); o.visible_glossy = True


# ---------------------------------------------------------------- the two Kitsunes
def load_kitsune():
    with bpy.data.libraries.load(KIT, link=False) as (src, dst): dst.objects = list(src.objects)
    K = col('Kitsune')
    for o in dst.objects:
        if o.type in ('CAMERA', 'LIGHT') or o.name.startswith('Prop skull'): continue
        K.objects.link(o)
    return {o.name: o for o in K.objects}


def double_of(K, name='Mirror'):
    """a linked copy of every piece (shared meshes, own colder materials): the reflection. Same joints, so it poses the same way."""
    C = col(name); M = {}
    for n, o in K.items():
        d = o.copy(); M[n] = d; C.objects.link(d)
    for n, o in K.items():
        if o.parent: M[n].parent = M[o.parent.name]; M[n].matrix_parent_inverse = o.matrix_parent_inverse.copy()
    cold = {}
    for d in M.values():
        if d.type != 'MESH': continue
        for i, s in enumerate(d.material_slots):
            mt = s.material
            if not mt: continue
            if mt.name not in cold: cold[mt.name] = colder(mt)
            s.link = 'OBJECT'; d.material_slots[i].material = cold[mt.name]
    return M, C


def colder(m):
    """the reflection's version of a material: a touch darker and bluer; pink eyes turn ice white-blue, blue runes turn blood red"""
    c = m.copy(); c.name = m.name + ' (mirror)'; nt = c.node_tree
    for p in [n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED']:
        if 'Eye glow' in m.name:
            p.inputs['Base Color'].default_value = (.45, .62, .78, 1); p.inputs['Emission Color'].default_value = (.55, .86, 1., 1); p.inputs['Emission Strength'].default_value = 9.; continue
        if 'Rune glow' in m.name:
            p.inputs['Base Color'].default_value = (.25, .01, .01, 1); p.inputs['Emission Color'].default_value = (.9, .05, .03, 1); p.inputs['Emission Strength'].default_value = 1.8; continue
        bc = p.inputs['Base Color']; t = (.46, .54, .76)
        if bc.is_linked:
            lk = bc.links[0]; fr = lk.from_socket; nt.links.remove(lk)
            mx = nt.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs['Factor'].default_value = 1.
            nt.links.new(fr, mx.inputs[6]); mx.inputs[7].default_value = (*t, 1); nt.links.new(mx.outputs[2], bc)
        else:
            v = bc.default_value; bc.default_value = (v[0]*t[0], v[1]*t[1], v[2]*t[2], 1)
    return c


def grip(R, piece_names, hand, arm, grip_pt, axis, width_axis, d=Vector((0, -1, 0)), up=Vector((0, 0, 1)), extra=Vector()):
    """move a carried weapon into the hand: the grip point goes to the fist and the weapon axis points along d (in rest pose)"""
    a = Vector(axis).normalized(); w = Vector(width_axis); w = (w - a*w.dot(a)).normalized(); s = a.cross(w)
    dd = Vector(d).normalized(); e = Vector(up); e = (e - dd*e.dot(dd)).normalized(); f = dd.cross(e)
    Rm = Matrix((dd, e, f)).transposed() @ Matrix((a, w, s))
    H = hand + extra
    T = Matrix.Translation(H) @ Rm.to_4x4() @ Matrix.Translation(-Vector(grip_pt))
    for n in piece_names:
        o = R[n]; mw = T @ o.matrix_world.copy(); o.parent = R[arm]; o.matrix_parent_inverse = R[arm].matrix_world.inverted(); o.matrix_world = mw


def handle(c, R, arm, hand, d=Vector((0, -1, 0)), L=1.3, mname='Binding'):
    """a wrapped grip through the fist, for the cleaver"""
    m = bpy.data.materials.get(mname); bpy.ops.mesh.primitive_cylinder_add(vertices=12, radius=.11, depth=L, location=hand); o = bpy.context.active_object
    for cc in o.users_collection: cc.objects.unlink(o)
    c.objects.link(o); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(Vector(d)); o.location = hand + Vector(d).normalized()*(-.05)
    if m: o.data.materials.append(m)
    bpy.context.view_layer.update(); mw = o.matrix_world.copy(); o.parent = R[arm]; o.matrix_parent_inverse = R[arm].matrix_world.inverted(); o.matrix_world = mw; R['Grip ' + arm] = o; return o


def arm_weapons(c, R, sword=None, flail=None, sdir=(0, -1, 0)):
    """rest pose must be on. sword/flail: arm name or None. Fist centres measured from the model: (+-1.52, 0, 2.70)."""
    bpy.context.view_layer.update()
    if sword:
        hx = 1.52 if sword == 'Arm_R' else -1.52; hand = Vector((hx, -.05, 2.62))
        # blade: wide upper end (0.51, .86, 3.69) is the heel, long axis runs down to the point at (-2.31, .79, 1.59)
        grip(R, SWORD, hand, sword, Vector((.62, .86, 3.78)), Vector((-.803, -.019, -.596)), Vector((.596, 0, -.803)), d=Vector(sdir), up=Vector((0, 0, 1)) if abs(sdir[2]) < .9 else Vector((0, -1, 0)), extra=Vector(sdir).normalized()*.42)
        handle(c, R, sword, hand + Vector(sdir).normalized()*.15, d=Vector(sdir), L=1.2)
    if flail:
        hx = 1.52 if flail == 'Arm_R' else -1.52; hand = Vector((hx, -.05, 2.62))
        grip(R, FLAIL, hand, flail, Vector((-.55, 1.08, 3.20)), Vector((.545, 0, .838)), Vector((0, 1, 0)), d=Vector((0, -.6, -.8)), up=Vector((0, 0, 1)), extra=Vector((0, .2, .27)))


def pose(R, p, mirror=False):
    """p: pos (x, y), yaw, z, and joint eulers in degrees: T H AL AR LL LR. mirror: stand upside down under the ice (the reflection)."""
    rt = R['Root']; rt.rotation_mode = 'XYZ'; rt.rotation_euler = (radians(p.get('pitch', 0)), radians(p.get('bank', 0)), radians(p.get('yaw', 0)))
    for k, n in (('T', 'Torso'), ('H', 'Head'), ('AL', 'Arm_L'), ('AR', 'Arm_R'), ('LL', 'Leg_L'), ('LR', 'Leg_R')):
        j = R[n]; j.rotation_mode = 'XYZ'; j.rotation_euler = [radians(x) for x in p.get(k, (0, 0, 0))]
    x, y = p.get('pos', (0, 0)); rt.location = (x, y, 0); rt.scale = (1, 1, 1)
    bpy.context.view_layer.update()
    z = p.get('z')
    if z is None:   # stand: lowest boot vertex on the ice
        lo = 1e9
        for o in R.values():
            if o.type == 'MESH' and o.parent and o.parent.name.startswith('Leg'):
                v = np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co', v); v = v.reshape(-1, 3)
                mw = np.array(o.matrix_world); w = v @ mw[:3, :3].T + mw[:3, 3]; lo = min(lo, w[:, 2].min())
        z = -lo
    z += p.get('lift', 0.)
    rt.location = (x, y, -z if mirror else z)
    if mirror: rt.scale = (1, 1, -1)
    bpy.context.view_layer.update()


# ---------------------------------------------------------------- light
def lamp(c, name, kind, loc, to, col_, e, size=1., recv=None):
    d = bpy.data.lights.new(name, kind); d.energy = e; d.color = col_
    if kind == 'AREA': d.size = size
    if kind == 'SUN': d.angle = radians(.6)
    o = bpy.data.objects.new(name, d); c.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    o.visible_camera = False; o.visible_transmission = False
    if recv is not None: o.light_linking.receiver_collection = recv
    return o


# ---------------------------------------------------------------- bending elbows and knees (after THE LAST BOW's joints.py, sized for Kitsune)
ZONE = dict(Arm=(-.95, -1.45), Leg=(-1.05, -1.50))


def arc(y, z, hi, lo, a):
    """bend the (y, z) plane by angle a between heights hi and lo; below lo everything moves as one rigid piece"""
    if abs(a) < 1e-4: return y, z
    w = hi-lo; t = np.clip((hi-z)/w, 0, 1); th = a*t; R = w/a
    cy, cz = R*(1-np.cos(th)), hi-R*np.sin(th); rest = np.where(z > hi, z-hi, np.where(z < lo, z-lo, 0.))
    return np.where(z > hi, y, cy+y*np.cos(th)+rest*np.sin(th)), np.where(z > hi, z, cz+y*np.sin(th)+rest*np.cos(th))


class Limb:
    """one limb stays one skin: it curves through a soft zone, the cloth bunches inside and stretches outside.
    Weapons held in the fist ride on .low, which follows the forearm or shin."""
    def __init__(s, node, kind, skip=()):
        s.node, s.kind, s.L = node, kind, []; hi, lo = ZONE[kind]; bpy.context.view_layer.update(); inv = node.matrix_world.inverted()
        for o in node.children_recursive:
            if o.type != 'MESH' or o in skip or o.name.startswith(('Blade', 'Flail', 'Grip')): continue
            M_ = inv @ o.matrix_world
            if o.data.users > 1: o.data = o.data.copy()
            me = o.data; bm = bmesh.new(); bm.from_mesh(me); Mi = M_.inverted(); nz = (M_.to_3x3().transposed() @ Vector((0, 0, 1))).normalized()
            for z in np.linspace(hi+.08, lo-.08, 16 if len(me.vertices) > 20000 else 26):
                bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=Mi @ Vector((0, 0, z)), plane_no=nz, dist=1e-5)
            bm.to_mesh(me); bm.free()
            v = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', v); R = np.array(M_.to_3x3()); t = np.array(M_.translation)
            s.L.append((o, v.reshape(-1, 3)@R.T+t, np.linalg.inv(R), t))
        s.low = bpy.data.objects.new('Low '+node.name, None); node.users_collection[0].objects.link(s.low); s.low.parent = node; s.a = 0.

    def shape(s, p, a):
        hi, lo = ZONE[s.kind]; x, y, z = p.T; g = radians(a)*(-1 if s.kind == 'Arm' else 1); b = abs(a)/90
        z0 = z.copy(); m = np.clip((hi-z0)/(hi-lo), 0, 1); m = 4*m*(1-m); inner = np.clip(y*np.sign(g)*2+.1, 0, 1.2)
        fold = b*m*(.05*np.sin((z0-hi)*48+2.2*x)*inner+.04*(1-.5*inner)); r = np.maximum(np.hypot(x, y), .05); x = x+fold*x/r; y = y+fold*y/r*(1-.4*inner)
        y, z = arc(y, z0, hi, lo, g); return np.stack([x, y, z], -1)

    def bend(s, a):
        if abs(a - s.a) < 1e-3: return
        s.a = a
        for o, p, Ri, t in s.L: o.data.vertices.foreach_set('co', ((s.shape(p, a)-t)@Ri.T).ravel()); o.data.update()
        lo = ZONE[s.kind][1] - .4; q = s.shape(np.array([[0, 0, lo], [0, -1, lo], [0, 0, lo-1]]), a)
        rot = Matrix.Identity(3); rot.col[1] = -Vector(q[1]-q[0]).normalized(); rot.col[2] = Vector(q[0]-q[2]).normalized()
        T = Matrix.Translation(Vector(q[0])) @ rot.to_4x4() @ Matrix.Translation(Vector((0, 0, -lo)))
        s.low.matrix_basis = T


def rig(R):
    """limbs for one character; weapons and grips move to the forearm"""
    bpy.context.view_layer.update(); W = [o for n, o in R.items() if n.startswith(('Blade', 'Flail', 'Grip')) and o.type == 'MESH']
    J = {n: Limb(R[n], 'Arm' if n.startswith('Arm') else 'Leg', W) for n in ('Arm_L', 'Arm_R', 'Leg_L', 'Leg_R')}
    bpy.context.view_layer.update()
    for o in W:
        if o.parent and o.parent.name in J:
            mw = o.matrix_world.copy(); low = J[o.parent.name].low; o.parent = low; o.matrix_parent_inverse = low.matrix_world.inverted(); o.matrix_world = mw
    return J


def bend(J, p):
    el = p.get('el', (8, 8)); kn = p.get('kn', (0, 0))
    J['Arm_L'].bend(el[0]); J['Arm_R'].bend(el[1]); J['Leg_L'].bend(kn[0]); J['Leg_R'].bend(kn[1])
