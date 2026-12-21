"""THE APPRENTICE, shot frames. Z up. Both stand near the cliff edge (y = -9) and look along -Y over the valley at the target peak.
Veil (the master) stands at -X, Sam (the apprentice) at +X. Arm and leg = (pitch forward, spread outwards, swing inwards) in degrees.
el, kn = (left, right) flex. toe: ankle angle for a hanging foot (negative points the toes down). up: height above the ground."""
def P(x, y, yaw, L, R, el=(0, 0), LL=(0, 4, 0), LR=(0, 4, 0), kn=(0, 0), torso=(0, 0, 0), head=(0, 0, 0), lean=0, roll=0, up=None, wind=.5, toe=None):
    return dict(pos=(x, y), yaw=yaw, L=L, R=R, el=el, LL=LL, LR=LR, kn=kn, torso=torso, head=head, lean=lean, roll=roll, up=up, wind=wind, toe=toe)
V = P
STAND = dict(L=(4, 8, 0), R=(4, 8, 0), el=(10, 10), LL=(2, 6, 0), LR=(-2, 6, 0), kn=(4, 4), torso=(0, 0, 0), head=(0, 0, 0))
CALM = dict(L=(-10, 10, 0), R=(-12, 10, 0), el=(24, 26), LL=(4, 8, 0), LR=(-4, 8, 0), kn=(6, 4), torso=(-2, 0, 0), head=(4, 0, 0), wind=.3)   # hands behind the back, master's calm
FLOAT = dict(L=(2, 4, 0), R=(2, 4, 0), el=(4, 4), LL=(4, 1, 0), LR=(-3, 1, 0), kn=(3, 6), torso=(0, 0, 0), head=(0, 0, 0), up=1.6, toe=-32, wind=.4)   # ref 01: legs straight and together, feet tipped down, arms hanging, head level
FIST_UP = dict(L=(10, 10, 0), R=(96, 0, 30), el=(16, 118), LL=(16, 8, 0), LR=(-12, 8, 0), kn=(14, 8), torso=(4, 0, 6), head=(-14, 0, 14))
PUNCH_R = dict(L=(30, 12, 20), R=(98, 0, 4), el=(110, 2), LL=(52, 8, 0), LR=(-40, 8, 0), kn=(60, 12), torso=(6, 0, 30), head=(-2, 0, -20), wind=1.2)
PUNCH_L = dict(L=(98, 0, 4), R=(30, 12, 20), el=(2, 110), LL=(-40, 8, 0), LR=(52, 8, 0), kn=(12, 60), torso=(6, 0, -30), head=(-2, 0, 20), wind=1.6)
ARM_OUT = dict(L=(70, 34, 0), R=(4, 10, 0), el=(8, 12), LL=(2, 6, 0), LR=(-2, 6, 0), kn=(4, 4), head=(10, 0, 0))                # left arm out: the band slides off
STAGGER = dict(L=(60, 50, 0), R=(70, 40, 0), el=(40, 50), LL=(40, 12, 0), LR=(-24, 14, 0), kn=(56, 30), torso=(-14, 0, -10), head=(-20, 0, -14), lean=-12, wind=-1.2)
BOW = dict(L=(14, 4, 0), R=(14, 4, 0), el=(10, 10), LL=(4, 6, 0), LR=(-4, 6, 0), kn=(10, 10), torso=(40, 0, 0), head=(18, 0, 0), wind=.3)
LOOK_UP = dict(L=(8, 8, 0), R=(10, 8, 0), el=(20, 22), LL=(4, 6, 0), LR=(-4, 6, 0), kn=(8, 8), torso=(-8, 0, 0), head=(-30, 0, 6), wind=.5)
OFFER = dict(L=(60, 6, 10), R=(6, 14, 0), el=(18, 14), LL=(6, 4, 0), LR=(-16, 6, 0), kn=(10, 30), torso=(14, 0, 0), head=(26, 0, 0), up=3.0, toe=-30, wind=.8)
VX, SX, VY, SY = -2.4, 2.6, -5.0, -6.2                           # both near the cliff edge (y = -9)
# cam = (position, target, fov, roll). A target may name a point on a body: v_head, e_head, v_handL, v_handR, e_handL, e_handR, band.
# A position ('rel', dx, dy, dz) is taken from the target.
S = {
 1: dict(name='above-the-edge', cam=((9.2, -11.0, 3.0), 'fit', 30, 0), fit=(['e'], .45, (0, 0, .4)), fstop=2.8, st={}, glow=.4,          # ref 01: face on, the low sun behind him
         v=V(VX, VY+1.5, 0, **CALM), e=V(1.6, -16.0, 122, **dict(FLOAT, up=1.4))),
 2: dict(name='the-dragon-wakes', cam=((4.6, -10.0, 1.9), 'fit', 30, -4), fit=(['e_handL', 'e_head'], .12), fstop=1.2, st={}, glow=3.,
         v=V(VX, VY, 0, **CALM), e=V(SX, SY, 10, **FIST_UP)),
 3: dict(name='sam-punches', cam=((14, SY-1.3, 4.6), (SX-.3, SY-1.6, 4.4), 42, 0), fstop=4, st={}, glow=4., air=((SX+.5, SY-2.6, 4.5), (0, -1, 0), 1.),
         v=V(VX, VY, 0, **CALM), e=V(SX, SY, 0, **PUNCH_R)),
 4: dict(name='the-dent', cam=((SX+1.4, SY+5.5, 6.6), 'dent', 11, 0), fstop=11, focus=6600, st=dict(dent=1.), glow=1.5, debris='dent',
         v=V(VX, VY, 0, **CALM), e=V(SX, SY, 0, **PUNCH_R)),
 5: dict(name='the-band-falls', cam=((-6.5, -9.5, 1.6), 'fit', 40, 2), fit=(['v_head', 'band', 'v_handL'], .15), fstop=1.6, st={}, band=('v_handL', -1.4, (30, 10, 0)),
         v=V(VX, VY, 0, **ARM_OUT), e=V(SX, SY, 0, **STAND)),
 6: dict(name='the-ground-breaks', cam=((10, VY-15, 6.2), 'fit', 50, 2), fit=(['v', 'e'], .12), fstop=5, st=dict(crater=1.), debris='crater', band=((VX+.4, VY-.6, -.3), None, (12, 70, 0)),
         v=V(VX, VY, 0, **dict(STAND, L=(8, 14, 0), head=(14, 0, 0))), e=V(SX+.8, SY+.6, -20, **STAGGER)),
 7: dict(name='one-punch', cam=((-10, -7.5, 4.2), 'fit', 40, -4), fit=(['v', 'v_handL'], .15), fstop=4, st=dict(crater=1.), air=('v_handL', (0, -1, 0), 1.0),
         v=V(VX, VY, 0, **PUNCH_L), e=V(SX+.8, SY+.6, -20, **STAGGER)),
 8: dict(name='the-mountain-opens', cam=((-1.5, 9, 7.5), (0, -9000, 1250), 26, 0), fstop=8, focus=40, st=dict(crater=1., hole=1., dent=1.), debris='hole',
         v=V(VX, VY, 0, **PUNCH_L), e=V(SX+.8, SY+.6, -20, **dict(STAND, head=(-6, 0, 0)))),
 9: dict(name='the-hand', cam=((2.2, 11, 3.0), 'fit', 40, 0), fit=(['v', 'e'], .28), fstop=3.5, st=dict(crater=1., hole=1., dent=1.),
         v=V(-1.8, -6.4, 90, **dict(OFFER, up=1.7)), e=V(2.4, -6.2, -90, **BOW)),
 10: dict(name='awe', cam=((-3.6, -11.5, 9.0), 'fit', 46, 0), fit=(['e_head', 'v_handL', 'e_handL', 'e_handR'], .2), fstop=1.4, st=dict(crater=1., hole=1., dent=1.), glow=1.,
          v=V(-1.8, -6.4, 90, **dict(OFFER, up=1.7)), e=V(2.4, -6.2, -90, **LOOK_UP)),
 11: dict(name='the-loop', cam=((9.2, -11.0, 3.0), 'fit', 30, 0), fit=(['e'], .45, (0, 0, .4)), fstop=2.8, st=dict(crater=1., hole=1., dent=1.), glow=.4,
          v=V(VX, VY+1.5, 0, **CALM), e=V(1.6, -16.0, 122, **dict(FLOAT, up=1.4))),
 12: dict(name='dent-test', cam=((SX+1.4, SY+5.5, 6.6), 'dent', 2.5, 0), fstop=11, focus=6600, st=dict(dent=1.), glow=1.5, v=V(VX, VY, 0, **CALM), e=V(SX, SY, 0, **PUNCH_R)),
}
