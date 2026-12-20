"""STILL RAIN, shot frames. Z up, the street runs along Y, shop signs read from +Y. The hunter fires, time stops, Veil walks through the hanging rain.
Pose: arm and leg = (pitch forward, spread, swing in), el and kn = flex."""
def P(x, y, yaw, L=(8, 6, 0), R=(8, 6, 0), el=(14, 14), LL=(0, 4, 0), LR=(0, 4, 0), kn=(0, 0), torso=(0, 0, 0), head=(0, 0, 0), lean=0, roll=0, up=None, wind=.3):
    return dict(pos=(x, y), yaw=yaw, L=L, R=R, el=el, LL=LL, LR=LR, kn=kn, torso=torso, head=head, lean=lean, roll=roll, up=up, wind=wind)
AIM = dict(L=(20, 14, 0), R=(91, 0, 4), el=(40, 2), LL=(26, 10, 0), LR=(-22, 10, 0), kn=(22, 8), torso=(4, 0, 26), head=(0, 0, -24), wind=1.2)
WALK = dict(L=(-20, 8, 0), R=(24, 8, 0), el=(18, 30), LL=(30, 3, 0), LR=(-26, 3, 0), kn=(10, 24), torso=(4, 0, 6), head=(4, 0, -4), wind=.35)
CALM = dict(L=(6, 8, 0), R=(6, 8, 0), el=(12, 12), LL=(3, 5, 0), LR=(-3, 5, 0), head=(4, 0, 0))
S = {
 1: dict(name='one-inch-of-silver', cam=((2.3, -6.6, 4.5), (-.15, -.4, 4.35), 43, 4), fstop=1.6, focus=5.6, v=P(0, 0, 0, **CALM), e=None, bolt=((.05, -1.2, 4.6), (0, 1, 0), 1.25)),
 2: dict(name='time-stops', cam=((.4, 15.5, 1.5), (.2, -4, 4.9), 50, -3), v=P(1.5, 2.5, 4, **CALM), e=P(-1.9, -8.5, 160, **AIM), bolt=((1.2, 1.3, 4.6), (.22, 1, 0), 1.2), n=1.1),
 3: dict(name='he-touches-the-rain', cam=((5.6, -5.4, 4.9), (.85, -.9, 4.15), 40, -5), fstop=1.3, focus=5.2, v=P(0, .4, 0, L=(78, 2, 4), R=(6, 8, 0), el=(14, 14), head=(8, 0, 14)), e=None, part=((1.5, -1.8, 4.2), 1.15), n=1.5),
 4: dict(name='the-tunnel-he-leaves', cam=((.9, 9.4, 4.3), (-.1, -3., 2.9), 52, 3), v=P(0, -1.6, 0, **WALK), e=P(-.6, -14, 180, **AIM), tunnel=(0, -1.6), n=4.2),
 5: dict(name='face-to-face', cam=((7.0, -8.6, 4.2), (.1, -12.6, 3.9), 50, -3), v=P(1.1, -10.6, 6, **dict(CALM, head=(2, 0, 4))), e=P(-.2, -14.8, 180, **AIM)),
 6: dict(name='his-eyes-move', cam=((1.0, -10.7, 4.80), (-.1, -14.3, 4.72), 27, 5), fstop=1.6, focus=3.45, v=P(3.6, -9.8, 10, **CALM), e=P(-.1, -14.6, 180, **dict(AIM, R=(60, 10, 0), head=(2, 0, -8)))),
 7: dict(name='fight-inside-the-rain', cam=((10.0, 1.2, 1.7), (0, -1.75, 4.2), 64, 6), v=P(.1, .55, 0, L=(30, 10, 20), R=(94, 0, 8), el=(112, 4), LL=(58, 10, 0), LR=(-46, 10, 0), kn=(64, 14), torso=(10, 0, 40), head=(-4, 0, -10), wind=1.2), e=P(-.1, -4.1, 180, L=(98, 2, 34), R=(-10, 34, 0), el=(84, 50), LL=(40, 12, 0), LR=(-30, 12, 0), kn=(40, 24), torso=(-8, 0, 0), head=(-4, 0, -44), wind=-1.2), burst=((0, -2.05, 4.1), 3.0), n=3.4),
 8: dict(name='the-rain-obeys', cam=((2.6, -11.2, 1.5), (-.9, -.2, 5.9), 58, -4), v=P(0, 0, 0, L=(20, 22, 0), R=(158, 8, 0), el=(30, 12), LL=(14, 10, 0), LR=(-12, 10, 0), kn=(12, 6), torso=(-6, 0, 10), head=(-14, 0, 6), wind=.9), e=None, swirl=((-1.5, -.7, 7.6), 5.6), n=2.6, core=1.6),
 9: dict(name='he-turns-the-bolt', cam=((6.4, 2.6, 5.2), (.5, -4.2, 4.1), 50, -4), fstop=1.8, focus=6.2, v=P(0, 0, 0, L=(84, 2, 4), R=(6, 8, 0), el=(4, 14), head=(4, 0, 4), torso=(0, 0, 0)), e=P(-1.6, -11.5, 180, **AIM), bolt=((1.35, -4.4, 4.35), (-.28, -1, 0), 1.25)),
 10: dict(name='time-returns', cam=((6.6, -1.6, 2.0), (-.4, -7.7, 5.2), 62, 5), v=P(.6, -2.0, 0, **dict(CALM, L=(14, 10, 0), wind=1.1)), e=P(-.3, -7.2, 180, L=(60, 50, 0), R=(50, 56, 0), el=(30, 36), LL=(36, 8, 0), LR=(6, 10, 0), kn=(30, 40), torso=(-16, 0, 0), head=(-14, 0, 30), up=.25, wind=-1.3), fall=1, n=1.5, crowns=90, hat=((-.5, -8.7, 7.5), (28, 22, 10)), bolt=((-.4, -10.6, 7.7), (0, -1, .22), 1.3)),
}
