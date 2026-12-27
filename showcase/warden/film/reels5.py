"""reels5.py: the two vertical reels cut from Episode 1 (tasks/warden/REELS-PLAN.md). Each part is (shot, first second, last second) inside the shot's own clock."""
TALL = {'1J': 1., '1K': .95, '7A': 1., '7B': 1.2, '7F': 1.1, '9D': .84, '9H': 1.15, '9I': 1.12, '9J': 1.2, '9K': .95, '9N': 1.1, '9L': 1.2, '11C': 1.2, '11E': .95, '11G': 1.4, '11H': 1.35, '11I': 1.15, '11M': 1.25}   # lens factor for the tall picture. Smaller shows more. The default is .86
REELS = {   # None is black
 'teaser': [('1J', .3, 2.9), ('1K', 1., 2.), ('1K', 2.9, 3.7), ('1L', 3., 4.5), ('1P', 1.5, 2.6), ('1P', 3.1, 4.7), ('1R', .2, 1.4), ('7A', 5., 7.), ('7B', .5, 2.7), ('7F', 9., 11.4),
  ('9I', 2.1, 2.5), ('9K', 1.8, 2.25), ('9N', .7, 1.1), ('11C', 1.5, 2.), ('11E', 3.3, 3.75), ('11I', 2.3, 2.75), ('11M', 3., 3.4), (None, 0, 1.), ('11L', .2, 1.6), (None, 0, 2.6)],
 'change': [('9D', 3.4, 5.4), ('9C', 3.6, 5.6), ('9H', .7, 2.2), ('9I', 1.7, 2.8), ('9J', 1.2, 2.2), ('9K', 2.2, 6.4), ('9L', 1.3, 3.7), ('11B', 3.4, 4.4), ('11E', .2, 1.), ('11E', 1.9, 3.7), ('11G', 1.2, 3.2), ('11H', 2.2, 4.), ('11I', 1.4, 2.6), ('11K', .3, 1.5), ('11T', 1.4, 2.3), ('11L', .1, 1.7), ('11M', 1.8, 3.2), (None, 0, 2.)]}
def segs(name):
    """the seconds of each shot that this reel (or 'both') needs"""
    d = {}
    for r in (REELS if name == 'both' else (name,)):
        for p in REELS[r]:
            if p[0]: d.setdefault(p[0], []).append((p[1], p[2]))
    return d
