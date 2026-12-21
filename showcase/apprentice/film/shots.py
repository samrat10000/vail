"""THE LAST BOW, shot frames. Z up. The hall runs along Y, the moon window is at the far -Y end. Veil stands at -X and looks along +X.
Arm and leg = (pitch forward, spread outwards, swing inwards) in degrees. el, kn = (left, right) flex."""
def P(x, y, yaw, L, R, el=(0, 0), LL=(0, 4, 0), LR=(0, 4, 0), kn=(0, 0), torso=(0, 0, 0), head=(0, 0, 0), lean=0, roll=0, up=None, wind=.5):
    return dict(pos=(x, y), yaw=yaw, L=L, R=R, el=el, LL=LL, LR=LR, kn=kn, torso=torso, head=head, lean=lean, roll=roll, up=up, wind=wind)
V = P
BOW = dict(L=(12, 3, 0), R=(12, 3, 0), el=(8, 8), torso=(34, 0, 0), head=(16, 0, 0), wind=.12)
GUARD = dict(L=(62, 4, 18), R=(40, 6, 22), el=(82, 108), LL=(42, 8, 0), LR=(-30, 10, 0), kn=(44, 22), torso=(8, 0, -24), head=(0, 0, 22))
PUNCH = dict(L=(30, 10, 20), R=(104, 0, 12), el=(112, 2), LL=(58, 10, 0), LR=(-46, 10, 0), kn=(64, 14), torso=(8, 0, 40), head=(-4, 0, -34))
STILL = dict(L=(16, 14, 0), R=(14, 16, 0), el=(24, 28), LL=(8, 8, 0), LR=(-10, 8, 0), kn=(10, 8), torso=(-5, 0, 0), head=(-4, 0, 0))
S = {
 1: dict(name='two-masters', cam=((0, 27, 3.2), (0, 0, 5.4), 42, 0), v=V(-3.4, 0, 90, **BOW), e=V(3.4, 0, -90, **BOW), lit=1, moon=1., ev=1.),
 2: dict(name='the-stance', cam=((2.4, 5.0, 4.6), (-2.4, .1, 3.8), 50, -4), fstop=1.2, lit=1, moon=.8, ev=1.,
         v=V(-2.6, 0, 80, L=(34, 6, 30), R=(30, 6, 34), el=(76, 84), LL=(20, 8, 0), LR=(-14, 8, 0), kn=(20, 10), torso=(4, 0, -10), head=(16, 0, 4), wind=.2), e=V(5.2, -3.2, -80, **GUARD)),
 3: dict(name='first-strike', cam=((-4.4, 12, 3.4), (-.25, 0, 3.6), 48, 5), lit=1, moon=1., ev=1.05,
         v=V(-2.1, 0, 90, L=(74, 30, 24), R=(40, 4, 26), el=(66, 112), LL=(40, 10, 0), LR=(-34, 12, 0), kn=(46, 20), torso=(-6, 10, -30), head=(-4, 0, 38), wind=.8),
         e=V(2.35, -.1, -90, L=(34, 8, 20), R=(80, 2, 20), el=(112, 4), LL=(58, 8, 0), LR=(-46, 8, 0), kn=(62, 12), torso=(14, 0, 40), head=(-4, 0, -84), wind=1.1)),
 4: dict(name='iron-block', cam=((3.6, 12, 2.2), (0, 0, 3.8), 48, -5), lit=1, moon=.9, ev=.95, sparks=(-.08, .35, 3.95),
         v=V(-1.85, 0, 90, L=(74, 2, 30), R=(40, 8, 20), el=(66, 112), LL=(48, 10, 0), LR=(-38, 12, 0), kn=(56, 24), torso=(2, 0, -34), head=(-4, 0, 48), wind=.7),
         e=V(1.95, -.1, -90, L=(40, 8, 24), R=(72, 0, 6), el=(108, 20), LL=(52, 10, 0), LR=(-42, 10, 0), kn=(58, 14), torso=(10, 0, 34), head=(-6, 0, -92), wind=.9)),
 5: dict(name='body-shot', cam=((2.4, 12.5, 1.5), (.2, 0, 3.4), 48, 6), lit=.6, moon=1., ev=1.05, gust=1,
         v=V(-1.75, -.1, 90, L=(72, 2, 14), R=(40, 8, 24), el=(8, 116), LL=(-44, 10, 0), LR=(62, 12, 0), kn=(18, 72), torso=(12, 0, -40), head=(-8, 0, 56), wind=1.2),
         e=V(2.05, 0, -104, L=(84, 50, 0), R=(-8, 44, 0), el=(34, 40), LL=(40, 8, 0), LR=(16, 10, 0), kn=(30, 44), torso=(26, 0, -8), head=(-24, 0, -34), up=.42, wind=-.9)),
 6: dict(name='the-sweep', cam=((2.8, 15.5, 1.2), (1.15, 0, 3.2), 54, -5), lit=.6, moon=1., ev=1.1,
         v=V(-1.75, .2, 96, L=(-34, 30, 0), R=(24, 10, 24), el=(26, 112), LL=(84, 4, 0), LR=(92, 14, 0), kn=(4, 130), torso=(14, -10, 24), head=(-10, 0, 40), wind=1.2),
         e=V(1.2, -.2, -90, L=(120, 60, 0), R=(-50, 22, 0), el=(30, 30), LL=(58, 10, 0), LR=(34, 12, 0), kn=(14, 26), torso=(-10, 0, -14), head=(10, 0, -46), lean=-40, up=2.15, wind=-1.2)),
 7: dict(name='spinning-kick', cam=((1.0, 14.5, 1.3), (.3, 0, 4.0), 52, 5), lit=.35, moon=1.1, ev=1.1,
         v=V(-.3, .2, 96, L=(34, 66, 0), R=(-30, 40, 0), el=(66, 50), LL=(-6, 4, 0), LR=(118, 12, 0), kn=(14, 4), torso=(-34, 12, 34), head=(30, 0, 24), lean=-10, up=.7, wind=1.4),
         e=V(2.1, -.1, -90, L=(118, 8, 22), R=(-6, 48, 0), el=(88, 44), LL=(36, 10, 0), LR=(-24, 12, 0), kn=(34, 20), torso=(-14, 0, -18), head=(-6, 0, -44), wind=-1.)),
 8: dict(name='in-the-dark', cam=((0, 13, 4.2), (0, 0, 4.0), 43, 0), lit=0, moon=.22, ev=1.6, core=1.5,
         v=V(-1.75, 0, 118, L=(58, 22, 0), R=(34, 8, 18), el=(58, 106), LL=(48, 10, 0), LR=(-36, 10, 0), kn=(54, 22), torso=(10, 0, -20), head=(0, 0, 20), wind=.6),
         e=V(1.75, 0, -118, L=(34, 8, 18), R=(58, 22, 0), el=(106, 58), LL=(-36, 10, 0), LR=(48, 10, 0), kn=(22, 54), torso=(10, 0, 20), head=(0, 0, -20), wind=.6)),
 9: dict(name='one-inch', cam=((5.6, 1.5, 4.5), (-.1, -1.25, 4.4), 55, 5), inch=.10, lit=0, moon=.55, ev=1.35, core=1.2, air=(0, -1.6, 4.55),
         v=V(.55, 1.75, 0, **PUNCH), e=V(0, -2.35, 180, **STILL, wind=-2.)),
 10: dict(name='the-wall-breaks', cam=((3.6, 11, 2.0), (.2, -8, 6.0), 56, -4), lift=5, inch=.10, lit=0, moon=2., ev=1.25, core=.8, broken=1,
          v=V(.55, 1.75, 0, **PUNCH), e=V(0, -2.35, 180, **STILL, wind=-2.4)),
 11: dict(name='the-last-bow', cam=((0, 27, 3.2), (0, 0, 5.4), 42, 0), v=V(-3.4, 0, 90, **BOW), e=V(3.4, 0, -90, **BOW), lit=.12, moon=1.7, ev=1.05, broken=2),
}
