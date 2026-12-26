"""faces5.py: small life in the plain faces. A soft nose, warm cheeks, a shaded eye line, and one own mark for each person. Shapes, hair and clothes stay the same. Never used on Veil or Mira."""
import numpy as np
from math import pi
MARK = dict(Kit='freckles', Tess='scar', Bram='lines', Ines='mole', Yuna='tired', Rosa='freckles', Soren='blush', Dash='band', Judge='lines')
BLUSH = dict(Bram=.35, Dash=.4, Judge=.5, Yuna=1.25, Soren=1.3, Rosa=1.1)
def apply(P, people, name):
    f = getattr(P, 'face', None)
    if name not in MARK or f is None: return
    sk = next((o for c in (P.head.children_recursive,) for o in c if o.type == 'MESH' and o.name.split('.')[0] == 'skull'), None)
    if not sk: print('faces5: no skull', name); return
    m = sk.data.materials[0]; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); i = b.inputs['Base Color']; N = t.nodes.new; K = t.links.new
    src = i.links[0].from_socket if i.links else None; base = tuple(i.default_value)
    c = N('ShaderNodeTexCoord'); s = N('ShaderNodeSeparateXYZ'); c.object = P.head; K(c.outputs['Object'], s.inputs[0])
    def mth(op, a, b_=0.):
        n = N('ShaderNodeMath'); n.operation = op
        for k, v in enumerate((a, b_)):
            if isinstance(v, (int, float)): n.inputs[k].default_value = v
            else: K(v, n.inputs[k])
        return n.outputs[0]
    def spot(x0, z0, rx, rz):   # soft round mask on the front of the face
        x = mth('ABSOLUTE', s.outputs[0]); d = mth('ADD', mth('POWER', mth('DIVIDE', mth('SUBTRACT', x, x0), rx), 2), mth('POWER', mth('DIVIDE', mth('SUBTRACT', s.outputs[2], z0), rz), 2)); front = mth('LESS_THAN', s.outputs[1], -.1); return mth('MULTIPLY', mth('POWER', 2.718, mth('MULTIPLY', d, -1.)), front)
    def mix(fac, a, col):
        x = N('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; F = [k for k in x.inputs if k.type == 'VALUE'][0]; A, B = [k for k in x.inputs if k.type == 'RGBA'][:2]; K(fac, F); B.default_value = (*col, 1)
        if hasattr(a, 'node'): K(a, A)
        else: A.default_value = a
        return [k for k in x.outputs if k.type == 'RGBA'][0]
    q = src or base; k = BLUSH.get(name, 1.)
    q = mix(mth('MULTIPLY', spot(.36, .40, .15, .10), .62*k), q, (1.0, .50, .42)); q = mix(mth('MULTIPLY', spot(0, .43, .07, .06), .40*k), q, (1.0, .60, .50)); q = mix(mth('MULTIPLY', spot(.235, .60, .19, .17), .38), q, (.62, .48, .46)); q = mix(mth('MULTIPLY', spot(0, .22, .12, .03), .35), q, (.70, .48, .44)); K(q, i)
    H = P.head
    def patch(n, x, z, w, h, out, mat, dome=0., r=9, c_=13):
        u = np.linspace(-1, 1, c_)[None]; v = np.linspace(-1, 1, r)[:, None]; X = x+w*u*np.sqrt(np.clip(1-.5*v*v, 0, 1)); Z = z+h*v*np.sqrt(np.clip(1-.5*u*u, 0, 1)); e = np.sqrt(np.clip(1-np.maximum(np.abs(u), np.abs(v))**2, 0, 1)); Y = f.y(X, Z)-out-dome*e; return people.link(people.grid(n, np.stack([X, Y, np.broadcast_to(Z, X.shape)], -1), mat), H)
    # nose: a small soft wedge, wider and further out at the tip
    big = 1.25 if name == 'Bram' else .85 if name in ('Tess', 'Ines', 'Yuna', 'Rosa') else 1.
    v = np.linspace(0, 1, 14)[:, None]; u = np.linspace(-1, 1, 15)[None]; Z = .545-.135*v; w = (.022+.036*v**1.6)*big; X = w*u; pro = (.050*v**1.35*np.where(v > .86, np.sqrt(np.clip(1-((v-.86)/.14)**2, 0, 1)), 1))*big; Y = f.y(X, Z+0*X)+.004-pro*np.sqrt(np.clip(1-np.abs(u)**2.2, 0, 1)); people.link(people.grid('nose', np.stack([X, Y, Z+0*X], -1), m), H)
    dark = people.surface('mark'+name, tuple(x*.42 for x in SKIN.get(name, (.4, .22, .14))), .6, 0, 0, 0, None, 0, 0); a = MARK[name]
    if a == 'freckles':
        r = np.random.default_rng(3)
        for k_ in range(22): sd = 1 if k_ % 2 else -1; patch('frk', sd*(.17+.25*r.random()), .445-.085*r.random()+.02*r.random(), *(2*[.0055+.005*r.random()]), .0035, dark, 0, 5, 7)
    if a == 'scar': pale = people.surface('scarT', (.72, .47, .36), .45, 0, 0, 0, None, 0, 0); patch('scar', -.385, .43, .010, .085, .003, pale, .003); patch('scar', -.35, .80, .009, .045, .022, pale, .002)
    if a == 'mole': patch('mole', .20, .335, .011, .011, .004, dark, .004)
    if a in ('lines', 'tired'):
        for sd in (-1, 1): patch('bag', sd*.235, .435, .085, .0045, .0025, dark)
        if a == 'lines': [patch('brl', 0, z, .15, .004, .003, dark) for z in (.90, .945)]
    if a == 'band':
        pl = people.surface('plaster', (.70, .52, .36), .7, 0, 0, 0, None, 0, 0); patch('plaster', 0, .47, .085, .024, .040, pl, .004)
SKIN = dict(Kit=(.58, .35, .23), Tess=(.52, .29, .175), Bram=(.17, .08, .046), Ines=(.36, .185, .11), Yuna=(.66, .44, .33), Rosa=(.40, .215, .125), Soren=(.66, .45, .35), Dash=(.20, .10, .06), Judge=(.5, .3, .19))
