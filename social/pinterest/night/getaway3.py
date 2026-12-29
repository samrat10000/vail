"""GETAWAY test 3: girlfriend version 2. HAIR=black|pink|silver VIEW=full|face"""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_car.py', 'getaway_girl2.py'):
    if f_ == 'getaway_girl2.py': s_ = (R_/'threeam.py').read_text(encoding='utf8'); exec(s_[s_.index('def knit('):s_.index("\nskinmat(")])
    exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
silver(); car_mats(); girl2_mats(os.environ.get('HAIR', 'black')); G = empty('Root', (0, 0, 0), (0, 0, 6)); girl2_stand(G)
pbr('wall', (.026, .024, .031), .9, 0, .1); pr = [(-30, 0)]+[(6-2.5+2.5*sin(a), 2.5-2.5*cos(a)) for a in np.linspace(0, pi/2, 20)]+[(6, 40)]; mesh('Cyc', [(x, y, z) for y, z in pr for x in (-40, 40)], [(2*i, 2*i+1, 2*i+3, 2*i+2) for i in range(len(pr)-1)], 'wall')
world((.75, .68, .80), .20); studio(.7, (1., .94, .96), (.7, .66, .95)); lamp('Key', (-5, -10, 9.5), (0, 0, 5), 4.5, 1250, (1, .97, .96)); lamp('Face', (-.8, -7, 7.2), (0, 0, 6.2), 1.6, 130, (1, .95, .94)); lamp('Fill', (7, -9, 5), (0, 0, 4), 6, 420, (1, .90, .96)); lamp('RimL', (-5, 4, 8), (0, 0, 5), 2, 1700, (1, .30, .58)); lamp('RimR', (5, 4, 8), (0, 0, 5), 2, 1500, (1, .42, .68)); lamp('Wall', (0, -1, 11), (0, 6, 5), 6, 240, (.70, .60, 1))
if os.environ.get('VIEW') == 'face': camera((-.6, -12, 6.5), (.05, 0, 6.10), 150, fstop=11, focus=(0, -.7, 6.4))
else: camera((.0, -19, 3.6), (.08, 0, 3.75), 78, fstop=11, focus=(0, -.6, 5))
shoot()
