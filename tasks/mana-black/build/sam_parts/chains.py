# ---- metal: the waist chain hanging in a loop with a cross pendant, a thin side chain, and a bead necklace
def chain(g, path, pitch=.075, wid=.05, r=.011, twist=0.):
    """real closed links: each a stadium ring, every second one turned 90 degrees"""
    P = resample(smooth_path([Vector(p) for p in path], 8), pitch); 
    for i in range(len(P)-1):
        a, b = P[i], P[i+1]; c = (a+b)/2; t = (b-a).normalized(); up = Vector((0, -1, 0)) if abs(t.y) < .9 else Vector((1, 0, 0))
        n1 = (up-t*up.dot(t)).normalized(); n2 = t.cross(n1); side = n1 if i % 2 == 0 else n2
        side = side*cos(twist)+t.cross(side)*sin(twist)
        L = (b-a).length*.66+r*2; ring = []
        for k in range(20):
            u = 2*pi*k/20; ring.append(c+t*(L/2-wid/2)*np.sign(cos(u))*min(1, abs(cos(u))*3)+t*wid/2*cos(u)+side*wid/2*sin(u))
        V, F = tube(ring+[ring[0]], r, 6, False); g.add(V, F)
g = Geo()
# waist chain: from the front belt loop on the left, down to about the knee, back up to the right of the fly (photo 08)
chain(g, [(-.62, -.535, 1.96), (-.60, -.56, 1.72), (-.42, -.58, 1.38), (-.18, -.58, 1.30), (.05, -.575, 1.45), (.12, -.565, 1.70), (.14, -.545, 1.96)], .085, .055, .012)
chain(g, [(-.98, -.30, 1.96), (-1.01, -.25, 1.6), (-1.01, -.10, 1.30), (-1.0, .20, 1.45), (-.99, .35, 1.92)], .065, .04, .008)
g.make('Waist chains', S_['chain'], 'Root', sharp=0)
gp = Geo()                                                                                # cross pendant on a fine chain from the low point
chain(gp, [(-.18, -.585, 1.31), (-.17, -.59, 1.15), (-.165, -.59, 1.02)], .04, .025, .005)
for c, s in ((Vector((-.165, -.592, .92)), (.032, .02, .20)), (Vector((-.165, -.592, .955)), (.12, .02, .032))):
    V, F = box(c, s); gp.add(V, F)
V, F = revolve([(.001, 0), (.022, 0), (.022, .016), (.001, .016)], 16, (-.165, -.600, 1.03), (0, 1, 0), False, True); gp.add(V, F)
gp.make('Cross pendant', S_['chain'], 'Root', sharp=40)
# belt loop clips holding the chain
gc = Geo()
for c in ((-.62, -.535, 1.94), (.14, -.545, 1.94)):
    V, F = revolve([(.032, -.008), (.032, .008), (.022, .008), (.022, -.008)], 18, c, (1, 0, 0), True, False); gc.add(V, F)
# small charms on the waist chain: a ring, a tag and a small bar, each on its own jump ring
for (x, y, z), kind in (((-.50, -.585, 1.48), 'ring'), ((.08, -.585, 1.52), 'tag'), ((-.32, -.590, 1.335), 'bar')):
    V, F = revolve([(.016, -.003), (.016, .003), (.011, .003), (.011, -.003)], 14, (x, y+.002, z), (0, 1, 0), True, False); gc.add(V, F)
    if kind == 'ring': V, F = revolve([(.038, -.006), (.038, .006), (.026, .006), (.026, -.006)], 24, (x, y, z-.05), (0, 1, 0), True, False)
    elif kind == 'tag': V, F = box(Vector((x, y, z-.065)), (.05, .008, .09))
    else: V, F = box(Vector((x, y, z-.06)), (.016, .016, .10))
    gc.add(V, F)
gc.make('Chain clips', S_['chain'], 'Root', sharp=40)
# bead necklace: a V of small dark beads from behind the mask down over the shirt
gb = Geo()
for s in (-1, 1):
    P = resample(smooth_path([Vector((s*.27, -.47, 3.98)), Vector((s*.22, -.53, 3.70)), Vector((s*.10, -.535, 3.30)), Vector((0, -.535, 3.12))], 8), .046)
    for p in P:
        V, F = revolve([(.001, -.019), (.016, -.012), (.020, 0), (.016, .012), (.001, .019)], 10, p, (0, 0, 1), False, True); gb.add(V, F)
gb.make('Bead necklace', S_['bead'], 'Torso', sharp=0)
