"""reels5.py: the two vertical reels cut from Episode 1 (tasks/warden/REELS-PLAN.md). Each part is (shot, first second, last second) inside the shot's own clock."""
TALL = {'1J': 1., '1K': .95, '7A': 1., '7B': 1.2, '7F': 1.1, '9D': .84, '9H': 1.15, '9I': 1.12, '9J': 1.2, '9K': .95, '9N': 1.1, '9L': 1.2, '11C': 1.2, '11E': .95, '11G': 1.4, '11H': 1.35, '11I': 1.15, '11M': 1.25}   # lens factor for the tall picture. Smaller shows more. The default is .86
BT = 60/105.
REELS = {   # None is black
 # every teaser cut is on a beat of Echoes (105 beats a minute, BT seconds each); the drop of the song is beat 32
 'teaser': [('1L', .35, .35+3*BT), ('1J', .214, .214+5*BT), ('1K', 1., 1.+2*BT), ('1K', 2.9, 2.9+2*BT), ('1L', 3., 3.+2*BT), ('1P', 1.5, 1.5+2*BT), ('1P', 3.1, 3.1+2*BT), ('1R', .2, .2+2*BT), ('7A', 5., 5.+4*BT), ('7B', .5, .5+4*BT), ('7F', 11.4-4*BT, 11.4),
  ('9I', 2.1, 2.1+BT), ('9K', 1.8, 1.8+BT), ('9N', .7, .7+BT), ('11C', 1.5, 1.5+BT), ('11E', 3.74-BT, 3.74), ('11I', 2.74-BT, 2.74), ('11M', 3.39-2*BT, 3.39), (None, 0, 2*BT), ('11L', .1, .1+3*BT), (None, 0, 2.6)],
 # frames the beat version needs on top of the first full render (work/reels/full), rendered into work/reels/full2
 'open': [('1L', .35, 2.08)],
 'extra': [('1J', 0, .3), ('1J', 4.4, 4.62), ('1K', 2., 2.2), ('1K', 3.7, 4.1), ('1L', 4.1, 4.2), ('1P', 2.6, 2.7), ('7A', 7., 7.34), ('7B', 2.7, 2.85), ('9N', 1.1, 1.32), ('11C', 2., 2.12), ('11L', 1.7, 1.86)],
 # the landing in 9K (second 5.15 of the shot) is beat 20, on the drop of the song; the title is beat 48
 'change': [('9H', 0, 4*BT), ('9C', 3.45, 3.45+4*BT), ('9H', 4*BT, 6*BT), ('9I', 1.7, 1.7+2*BT), ('9J', 1.2, 1.2+2*BT), ('9K', 5.15-6*BT, 5.15+2*BT), ('9L', 1.35, 1.35+4*BT), ('11B', 3.4, 3.4+2*BT), ('11E', .3, .3+BT), ('11E', 2., 2.+3*BT), ('11G', 1.35, 1.35+3*BT), ('11H', 2.2, 2.2+3*BT), ('11I', 1.5, 1.5+2*BT), ('11K', .3, .3+2*BT), ('11T', 1.4, 1.4+2*BT), ('11L', .1, .1+2*BT), ('11M', 2.2, 2.2+2*BT), (None, 0, 2.6)],
 'extra2': [('9H', 3.38, 3.46), ('9C', 3.45, 3.6), ('9C', 5.7, 5.76), ('9I', 2.8, 2.88), ('9J', 2.2, 2.38), ('9K', 1.7, 1.8), ('11B', 4.4, 4.56), ('11T', 2.3, 2.56)]}
def segs(name):
    """the seconds of each shot that this reel (or 'both') needs"""
    d = {}
    for r in (('teaser', 'change') if name == 'both' else (name,)):
        for p in REELS[r]:
            if p[0]: d.setdefault(p[0], []).append((p[1], p[2]))
    return d
import os
if os.environ.get('SEG') == 'open': TALL['1L'] = 1.65   # the teaser opens on the runner, closer than later in the same shot
