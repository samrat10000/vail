"""Mesh helpers for the Mana Black and Sam builds. Everything is plain Blender Python, no add-ons."""
import bpy, bmesh
import numpy as np
from math import pi, sin, cos, tan, atan2, radians, sqrt, exp
from mathutils import Vector, Matrix, Euler

PPM = (963-229)/1.510                     # photo 04: pixels per metre (axle columns 229 and 963)
def ph(px, py):
    """photo 04 pixel -> (y, z) in metres; the photo looks at the bike's right side, front to the right"""
    return ((596-px)/PPM, (747.5-py)/PPM)
def phs(L): return [ph(*p) for p in L]

COL = None; NODES = {}; MATS = {}
def reset():
    global COL
    bpy.ops.wm.read_factory_settings(use_empty=True); COL = bpy.context.scene.collection; NODES.clear(); MATS.clear()

def node(name, loc=(0, 0, 0), parent=None, rot=(0, 0, 0), mode='XYZ'):
    o = bpy.data.objects.new(name, None); COL.objects.link(o); o.empty_display_size = .06; o.rotation_mode = mode
    if parent: o.parent = NODES[parent]
    o.location = loc; o.rotation_euler = rot; NODES[name] = o; bpy.context.view_layer.update(); return o

def place(o, parent):
    P = NODES[parent]; bpy.context.view_layer.update(); mw = o.matrix_world.copy(); o.parent = P; o.matrix_parent_inverse = P.matrix_world.inverted(); o.matrix_world = mw

def mesh(name, V, F, mat, parent='Bike', smooth=True, sharp=35, mats=None, mi=None, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(map(float, v)) for v in V], [], [tuple(int(i) for i in f) for f in F]); me.validate()
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    for m in (mats or [mat]): me.materials.append(m)
    if mi is not None and len(mi) == len(me.polygons): me.polygons.foreach_set('material_index', list(mi))
    if smooth:
        me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
        if sharp: me.set_sharp_from_angle(angle=radians(sharp))
    if uv is not None:
        L = me.uv_layers.new(name='UVMap'); idx = np.empty(len(me.loops), 'i4'); me.loops.foreach_get('vertex_index', idx); u = np.asarray(uv, 'f4')[idx]; L.data.foreach_set('uv', u.ravel())
    me.update(); o = bpy.data.objects.new(name, me); COL.objects.link(o)
    if parent: place(o, parent)
    return o

class Geo:
    """collects many small pieces into one mesh"""
    def __init__(s): s.V, s.F, s.U = [], [], []
    def add(s, V, F, U=None):
        n = len(s.V); s.V += [tuple(v) for v in V]; s.F += [tuple(i+n for i in f) for f in F]; s.U += list(U) if U is not None else [(0, 0)]*len(V); return s
    def make(s, name, mat, parent='Bike', **k): return mesh(name, s.V, s.F, mat, parent, uv=s.U if any(u != (0, 0) for u in s.U) else None, **k)

def grid(R, cu=True, cv=False, caps=False):
    """R: rows of points. cu closes each row, cv closes the rows into a ring"""
    nv, nu = len(R), len(R[0]); V = [tuple(p) for r in R for p in r]; F = []
    for j in range(nv if cv else nv-1):
        j2 = (j+1) % nv
        for i in range(nu if cu else nu-1):
            i2 = (i+1) % nu; F.append((j*nu+i, j*nu+i2, j2*nu+i2, j2*nu+i))
    if caps: F += [tuple(range(nu))[::-1], tuple(range((nv-1)*nu, nv*nu))]
    return V, F

def frames(path, up=None):
    P = [Vector(p) for p in path]; n = len(P); T = [(P[min(i+1, n-1)]-P[max(i-1, 0)]).normalized() for i in range(n)]
    u = Vector(up) if up else (Vector((0, 0, 1)) if abs(T[0].z) < .9 else Vector((1, 0, 0)))
    N = [(u-T[0]*u.dot(T[0])).normalized()]
    for i in range(1, n): N.append((N[-1]-T[i]*N[-1].dot(T[i])).normalized())
    return P, T, N, [t.cross(m) for t, m in zip(T, N)]

def tube(path, r, n=12, caps=True, up=None, prof=None):
    """sweep a circle (or a closed 2D profile scaled by r) along a path"""
    P, T, N, B = frames(path, up); rr = list(r) if hasattr(r, '__len__') else [r]*len(P)
    pr = prof or [(cos(2*pi*j/n), sin(2*pi*j/n)) for j in range(n)]
    R = [[P[i]+(N[i]*a+B[i]*b)*rr[i] for a, b in pr] for i in range(len(P))]
    return grid(R, True, False, caps)

def revolve(prof, n, c=(0, 0, 0), axis=(1, 0, 0), closed=True, caps=False):
    """prof: (radius, along) pairs; rows go along the profile"""
    A = Vector(axis).normalized(); U = A.orthogonal().normalized(); W = A.cross(U); c = Vector(c)
    R = [[c+A*s+(U*cos(2*pi*i/n)+W*sin(2*pi*i/n))*r for i in range(n)] for r, s in prof]
    return grid(R, True, closed, caps)

def slab(poly, x0, x1, taper=None):
    """extrude a side outline (y, z) between x0 and x1"""
    n = len(poly); V = [(x0, y, z) for y, z in poly]+[(x1, y, z) for y, z in poly]; F = [(i, (i+1) % n, n+(i+1) % n, n+i) for i in range(n)]
    F += [tuple(range(n))[::-1], tuple(range(n, 2*n))]; return V, F

def superring(cx, cz, w, hb, ht, n=40, e=3.0, top=0.0, bot=0.0):
    """closed section: half width w, height below hb and above ht, squareness e, narrowing at top/bottom"""
    out = []
    for i in range(n):
        a = 2*pi*i/n; c, s = cos(a), sin(a); x = w*np.sign(c)*abs(c)**(2/e); z = (ht if s > 0 else hb)*np.sign(s)*abs(s)**(2/e)
        x *= 1-(top*max(0, s)**2 if s > 0 else bot*(-s)**2); out.append((cx+x, cz+z))
    return out

def box(c, s, r=None):
    c, s = Vector(c), Vector(s)/2; V = [c+Vector((sx*s.x, sy*s.y, sz*s.z)) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    F = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    if r is not None: V = [r @ (v-c)+c for v in V]
    return V, F

def bevel(o, w, seg=2, ang=30, prof=.5):
    m = o.modifiers.new('Bevel', 'BEVEL'); m.width = w; m.segments = seg; m.limit_method = 'ANGLE'; m.angle_limit = radians(ang); m.profile = prof; m.harden_normals = False; return o

def subsurf(o, lv=1):
    m = o.modifiers.new('Smooth', 'SUBSURF'); m.levels = lv; m.render_levels = lv; return o

def mat(name, col, rough, metal=0., **k):
    """plain principled material; stage 3 replaces these with built node trees"""
    m = bpy.data.materials.new(name); m.use_nodes = True; B = m.node_tree.nodes['Principled BSDF'].inputs
    B['Base Color'].default_value = (*col, 1); B['Roughness'].default_value = rough; B['Metallic'].default_value = metal
    for key, v in k.items(): B[key].default_value = v
    m.diffuse_color = (*col, 1); MATS[name] = m; return m

def axis_pt(A, a, b, t, o=0.):
    return Vector(A)+Vector(a)*t+Vector(b)*o
