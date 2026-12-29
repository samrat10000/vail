"""Shot table shared by the Blender pass (scene.py) and the sky pass (sky.py).

World: Z up, 1 unit = 1 Roblox stud-ish block unit. Veil's feet sit at the cliff tip (0,0,0).
The camera always stands on the +Y side and looks towards -Y, where the moon is.
Screen right is therefore -X. yaw 0 = Veil faces the moon (rear view), 180 = faces camera.
Veil's anatomical left arm is local +X and always carries the red thread.
"""
from math import radians, sin, cos

def cam(pos, pitch, fov, yaw=0, roll=0):
    """pitch up +, yaw right +, degrees. fov is vertical."""
    return dict(pos=pos, pitch=pitch, yaw=yaw, roll=roll, fov=fov)

# arms: (pitch forward, spread outwards) in degrees for anatomical L and R
REST = dict(L=(0, 3), R=(0, 3), legs=(0, 0), head=0, lean=0)

SHOTS = {
 1: dict(name='the-peak', cam=cam((-3.2, 151, 1.2), 2.1, 20), yaw=0, z=0, wind=.80, core=0,
         moon=(5.5, 0.05, 5.2), pose=REST),
 2: dict(name='the-thread', cam=cam((-1.92, 6.0, 1.98), 2.6, 20, yaw=0, roll=-13), yaw=180, z=0, macro=1, wind=.45, core=0,
         moon=(8.0, 4.4, 2.3), moonblur=1, pose=dict(REST, L=(5, 7)), focus=5.42, fstop=.35),
 3: dict(name='head-down', cam=cam((0, 12.2, 2.5), 6.0, 28), yaw=180, z=0, wind=.75, core=.12,
         moon=(60, 60, 5), pose=dict(REST, head=11), focus=11.4, fstop=.8),
 4: dict(name='the-sky-answers', cam=cam((0, 10.4, .55), 25, 60), yaw=0, z=0, wind=.95, core=0,
         moon=(45, 0, 8.6), pose=dict(REST, L=(0, 14), R=(0, 14), legs=(9, 9)), vortex=1, beam=.12),
 5: dict(name='aura-fall', cam=cam((0, 90, 5.5), -1.2, 30), yaw=0, z=0, wind=1.15, core=.5,
         moon=(7.8, 0, 4.7), pose=dict(REST, L=(0, 9), R=(0, 9)), beam=1.0, ring=1),
 6: dict(name='ignition', cam=cam((0, 9.6, 3.1), 5.5, 30, roll=5), yaw=180, z=.0, wind=1.15, core=1.5,
         moon=(60, 60, 5), pose=dict(REST, L=(0, 8), R=(0, 8), head=-7), aura=1, seams=1, lift=.75, rocks='near'),
 7: dict(name='ascension', cam=cam((0, 19.5, 1.5), 8.6, 45), yaw=180, z=3.7, wind=1.05, core=1.2,
         moon=(27.5, 0, 9.8), pose=dict(L=(8, 30), R=(8, 30), legs=(7, 7), head=-10, lean=-4), aura=1, rocks='orbit', lift=.25),
 8: dict(name='the-rising-sea', cam=cam((2.0, 19, 60), -44, 56, roll=-12), yaw=0, z=42, wind=1.1, core=.8,
         moon=(60, 0, 5), pose=dict(L=(10, 74), R=(10, 74), legs=(8, 8), head=12, lean=14), storm=1),
 9: dict(name='the-lunar-crown', cam=cam((0, 52, 6.4), 11, 48), yaw=0, z=14.2, wind=.95, core=.8,
         moon=(21, 0, 5.6), pose=dict(L=(16, 122), R=(-12, 9), legs=(2, 7), head=-14, lean=-3, twist=(0, 0, 9)), crown=1),
 10: dict(name='the-pull', cam=cam((.10, 12.6, 14.6), 12.5, 38, roll=4), yaw=146, z=14.2, wind=1.15, core=1.6,
         moon=(25.5, 7.5, 4.6), pose=dict(L=(-44, 12), R=(14, 12), legs=(5, 8), head=9, lean=5, twist=(0, 0, -13)), focus=12.0, fstop=.9, pull=1),
 11: dict(name='silence', cam=cam((0, 27, 2.2), 1.2, 36), yaw=180, z=.9, wind=.7, core=.22,
         moon=(60, 60, 5), pose=dict(REST, L=(0, 5), R=(0, 5), head=10), black=1, frost=.5),
 12: dict(name='the-loop', cam=cam((-3.2, 151, 1.2), 2.1, 20), yaw=0, z=0, wind=.80, core=0,
         moon=(5.5, 0.05, 5.2), pose=REST, frost=1),
}

# Channel art. 21 = 16:9 banner: everything that matters sits in the middle 423 of 1440 rows. 22 = square profile picture.
SHOTS[21] = dict(name='banner', cam=cam((-4.12, 20, 7.0), 4, 36), ev=.90, yaw=174, z=4.0, wind=1.15, core=1.5, res=(2560, 1440), T=17.6,
         moon=(6.6, -11.6, 7.2), pose=dict(L=(16, 42), R=(16, 38), legs=(7, 7), head=-6, lean=-3), aura=.6, seams=1, rocks='orbit', crown=1, chains=1, grow=1, crack=1., shards=1,
         title=(('THENIXSAM', 1655, 22, 745, 1.12, 1.55), ('STUDIO', 1655, 136, 330, 1.5, 1.1)), titley=.4)
SHOTS[22] = dict(name='profile', cam=cam((0, 15, 7.6), 3.0, 19), ev=.90, yaw=170, z=4.0, wind=1.0, core=1.5, res=(1440, 1440), T=17.6,
         moon=(5.7, 0, 6.0), pose=dict(REST, L=(0, 12), R=(0, 12), head=-4), aura=.45, seams=1, crown=1, crack=1., shards=1,
         title=(('THENIXSAM', 720, 462, 940, 1.10, 1.40), ('STUDIO', 720, 594, 380, 1.4, 1.1)), titley=3.)

SHOTS[23] = dict(name='pfp', cam=cam((0, 15, 6.7), 4.6, 21.5), ev=1.05, yaw=170, z=4.0, wind=1.1, core=1.3, res=(1440, 1440), T=17.6, void=1,
         moon=(24, 28, 5), pose=dict(L=(58, 16), R=(6, 15), head=-3, legs=(3, 3), lean=0, twist=(0, 0, 7)), aura=.26, seams=.8, chains=1, grow=1e-3, rocks='near', rise=0,
         ends=(((-.5, -.6, 7), (.35, .2, -8), (.35, .2, -8)), ((.5, .3, -8),)*3))

def basis(c):
    """right, up, forward vectors of the camera in world space."""
    p, y, r = radians(c['pitch']), radians(c['yaw']), radians(c['roll'])
    f = (-sin(y)*cos(p), -cos(y)*cos(p), sin(p))
    rt = (-cos(y), sin(y), 0.)
    up = (rt[1]*f[2]-rt[2]*f[1], rt[2]*f[0]-rt[0]*f[2], rt[0]*f[1]-rt[1]*f[0])
    R = tuple(cos(r)*a+sin(r)*b for a, b in zip(rt, up))
    U = tuple(cos(r)*b-sin(r)*a for a, b in zip(rt, up))
    return R, U, f

# Pinterest stills, 2:3. Moves come from dist/actions.js, powers and their colours from the Studio menu in dist/veil-fx.js.
# pin = (deep colour, hot colour, aura power, aura reach). sky = tint on the sky and moon. tint = heart light, seams and seals.
P23 = (1440, 2160)
def pin(name, move, t, deep, hot, cam_, yaw=180, z=0, **k):
    return dict(dict(name=name, act=(move, t), act_lift=1, pose=REST, cam=cam_, ev=1.1, yaw=yaw, z=z, wind=1.15, core=1.2, res=P23, T=17.6, moon=(14, 0, 9), seams=1., rise=0,
                     pin=(deep, hot, 1.0, 2.4), tint=tuple(.25*a+.75*b for a, b in zip(hot, deep))), **k)
SHOTS[31] = pin('rage-aura', 'Rage ignition', 1.20, (.05, .24, 1.), (.62, .84, 1.), cam((-.2, 15.6, .8), 12, 41, roll=-3), yaw=172, moon=(20, 0, 8.6), rocks='near', act_lift=.6)
SHOTS[32] = pin('void-eclipse', 'Gravity well', 1.30, (.30, .06, 1.), (.80, .62, 1.), cam((0, 19, 3.0), 9, 42), yaw=180, z=2.6, moon=(60, 60, 5), power=('eclipse',), grow=1, act_lift=0, rocks='orbit', sky=(.80, .62, 1.25))
SHOTS[33] = pin('crystal-orbit', 'Zero gravity', 1.15, (.03, .48, .95), (.60, .95, 1.), cam((0, 18, 3.4), 7, 42), yaw=186, z=3.0, moon=(13, 0, 10), power=('crystals',), grow=1, act_lift=0, gem=.46, bolts=7, pin=((.03, .48, .95), (.60, .95, 1.), .6, 1.8))
SHOTS[34] = pin('chain-seals', 'Solar lance', .29, (1., .42, .04), (1., .86, .52), cam((.6, 14.8, 5.6), 3, 40, roll=4), yaw=168, z=3.4, moon=(9, 0, 10), act_lift=0, chains=1, grow=1, crown=.4, crack=1., sky=(1.25, .95, .62),
         pin=((1., .42, .04), (1., .86, .52), .55, 1.6), ends=(((-3.0, 9.0, 2.2), (-5, -8, 14), (-7, -12, -8)), ((1.6, 9.0, -2.6), (6, -8, 13), (8, -12, -6))))
SHOTS[35] = pin('storm-surge', 'Starfall', .29, (.16, .42, 1.), (.85, .95, 1.), cam((0, 17, 1.6), 9, 40), yaw=194, moon=(19, 0, 8), rocks='near', storms=1, pin=((.16, .42, 1.), (.85, .95, 1.), .7, 1.8))
SHOTS[36] = pin('ascension', 'Meteor smash', .80, (1., .16, .02), (1., .74, .42), cam((0, 20, 2.4), 9.5, 40), yaw=176, z=2.4, moon=(60, 60, 5), act_lift=.35, gem=.42, power=('eclipse', 'crystals'), grow=1, rocks='orbit', sky=(2.2, .55, .16))
SHOTS[37] = pin('starfall', 'Starfall', 1.20, (.05, .24, 1.), (.62, .84, 1.), cam((.3, 15, 3.0), 2, 43, roll=-4), yaw=160, moon=(11, 0, 11), rocks='near', storms=1)
FIG = dict(name='statue-hero', cam=cam((-3.6, 31, 5.8), -4.3, 29, yaw=-6.4), ev=1.15, yaw=216, z=0, wind=.8, core=.6, res=P23, T=17.6, void=1, stand=1, moon=(24, 28, 5), act=('Rising uppercut', .61), act_lift=0, pose=REST, seams=.35, tint=(.20, .44, 1), power=(), rise=0)
from math import atan2, degrees, hypot
def look(pos, to, fov, roll=0):
    d = [b-a for a, b in zip(pos, to)]; return dict(cam=cam(pos, degrees(atan2(d[2], hypot(d[0], d[1]))), fov, yaw=degrees(atan2(-d[0], -d[1])), roll=roll), focus=hypot(*d)-.6)
SHOTS[38] = FIG
SHOTS[39] = dict(FIG, name='statue-bust', cam=cam((-2.2, 12.5, 5.4), -1.0, 24, yaw=-9.5), focus=11.6, fstop=.35)
SHOTS[40] = dict(FIG, name='statue-wrist', **look((-4.2, 9.5, 5.6), (-1.35, 1.2, 5.55), 20), fstop=.9)
SHOTS[41] = dict(FIG, name='statue-plate', cam=cam((-1.8, 13.5, -.2), -5.5, 21, yaw=-8), focus=10.6, fstop=.35)
SHOTS[42] = dict(FIG, name='statue-base', **look((-3.5, 13, 3.2), (.2, .2, .3), 27), fstop=1.2)
