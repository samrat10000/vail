"""GETAWAY test 2: the girlfriend alone, standing, clean studio"""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_car.py', 'getaway_girl.py'):
    if f_ == 'getaway_girl.py': s_ = (R_/'threeam.py').read_text(encoding='utf8'); exec(s_[s_.index('def knit('):s_.index("\nskinmat(")])
    exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
silver(); car_mats(); girl_mats(); G = empty('Root', (0, 0, .22), (0, 0, 14))
girl(G, step=.02, hip=(0, 0, 2.74), chest=(-3, 0, 4), head=(3, 3, -14), hands=((-1.16, -.66, 2.72), (1.62, -.16, 2.52)), poles=((-1.4, .5, 0), (1, .8, 0)), feet=((-.52, -.10, .5), (.74, -.42, .5)), knees=((-.15, -1, 0), (.3, -1, 0)), hand=('palm', 'palm'), hand_dir=(((.75, -.25, -.6), (0, 1, 0)), None), toes=((-.12, -1, 0), (.30, -1, 0)))
k = pbr('wall', (.10, .095, .12), .9, 0, .1); pr = [(-30, 0)]+[(6-2.5+2.5*sin(a), 2.5-2.5*cos(a)) for a in np.linspace(0, pi/2, 20)]+[(6, 40)]; mesh('Cyc', [(x, y, z) for y, z in pr for x in (-40, 40)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], 'wall')
world((.6, .55, .7), .22); studio(.9, (1., .94, .96), (.7, .66, .95)); lamp('Key', (-6, -9, 9), (0, 0, 3.4), 2.4, 1500, (1, .97, .97)); lamp('Fill', (7, -9, 3), (0, 0, 2.8), 5, 420, (.9, .85, 1)); lamp('RimL', (-5, 4, 7), (0, 0, 3.8), 2, 1100, (1, .35, .6)); lamp('RimR', (5, 4, 7), (0, 0, 3.8), 2, 1100, (1, .45, .7)); lamp('Wall', (0, -1, 11), (0, 6, 5), 6, 400, (1, .3, .55))
if os.environ.get('VIEW') == 'face': camera((-1.0, -11, 5.4), (0, 0, 5.0), 110, fstop=11)
else: camera((.2, -17, 2.4), (.05, 0, 3.45), 67, fstop=11, focus=(0, -.7, 4))
shoot()
