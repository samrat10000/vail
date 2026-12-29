import sys; from pathlib import Path; exec(compile((Path(sys.argv[-1])/'kit.py').read_text(encoding='utf8'), 'kit.py', 'exec'))
pbr('a', (1,1,1)); o = sculpt('s', lambda p: ell(p, (0,0,0), (1,1,1)), (-1.2,)*3, (1.2,)*3, .1, 'a'); p = o.data.polygons[50]; print('OUTWARD', p.normal.dot(p.center) > 0)
o = tube('t', [(0,0,z) for z in np.linspace(0,1,5)], .3, 'a'); p = o.data.polygons[10]; print('TUBE OUT', p.normal.x*p.center.x+p.normal.y*p.center.y > 0)
