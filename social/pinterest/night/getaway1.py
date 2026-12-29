"""GETAWAY test 1: the car alone, on wet ground under a pink neon"""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1])
for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_car.py'): exec(compile((R_/f_).read_text(encoding='utf8'), f_, 'exec'))
silver(); car_mats(); C = car(None, step=float(os.environ.get('STEP', .042))); C.rotation_euler = (0, 0, D(22))
k = pbr('road', (.020, .020, .023), .6, 0, .5); B = k.b.inputs; a, f = k.noise(.16, 7, rough=.6), k.noise(16, 8, rough=.8); wet = k.ramp(a, .44, .54); k.l(k.mix(wet, k.mix(f, (.016, .016, .018), (.055, .053, .055)), (.006, .006, .008)), B['Base Color']); k.l(k.math('SUBTRACT', .62, k.math('MULTIPLY', wet, .57)), B['Roughness']); k.l(k.bump(k.math('MULTIPLY', f, k.math('SUBTRACT', 1, wet)), .45, .03), B['Normal'])
mesh('Road', [(-80, -60, 0), (80, -60, 0), (80, 80, 0), (-80, 80, 0)], [(0, 1, 2, 3)], 'road'); pbr('wallb', (.03, .028, .036), .8); mesh('Wall', [(-80, 16, 0), (80, 16, 0), (80, 16, 60), (-80, 16, 60)], [(0, 1, 2, 3)], 'wallb')
emit('neonp', (1., .06, .34), 30.); emit('neonw', (.75, .85, 1.), 14.); tubes('Neon', [([(-14, 15.5, 12.5), (14, 15.5, 12.5)], .16)], 'neonp', None, 10)
world((.10, .08, .16), .5); lamp('Pink', (3, 9, 15), (0, 0, 2), 14, 2600, (1, .10, .40), size_y=1.2); lamp('Top', (-4, -4, 15), (0, 0, 2), 12, 1500, (.80, .88, 1.), size_y=2.4); lamp('Key', (-22, -18, 9), (-3, 0, 2), 5, 2600, (.90, .94, 1.)); lamp('Edge', (16, 4, 7), (0, 0, 2.5), 3, 2600, (1, .25, .5)); lamp('Strip', (-6, -26, 7), (0, 0, 2), 18, 3600, (.9, .93, 1), size_y=1)
camera((-13, -32, 3.6), (-.3, 0, 2.7), 36, fstop=11, focus=(-3, -4, 2)); shoot()
