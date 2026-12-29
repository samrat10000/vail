"""White trousers with the moon-blade print. paint.py white_L|white_R   Uses the ink and ageing of fashion/print.py."""
from pathlib import Path
_s = (Path(__file__).resolve().parents[1]/'fashion/print.py').read_text(encoding='utf8'); _i, _j = _s.index('if not dark:\n    moon'), _s.index('for _ in range(500)')
_draw = '''
def blade(cx, top, bot, w, s=1):
    """moon blade: ring, crescent guard, long blade"""
    P = lambda L: d.polygon([((cx+s*x)*K, y*K) for x, y in L], fill=0); h = bot-top; g = top+h*.27
    d.ellipse([(cx-w*.20)*K, top*K, (cx+w*.20)*K, (top+w*.44)*K], fill=0); d.ellipse([(cx-w*.10)*K, (top+w*.11)*K, (cx+w*.10)*K, (top+w*.33)*K], fill=255)
    P([(-w*.07, top+w*.40), (w*.07, top+w*.40), (w*.09, g+8), (-w*.09, g+8)])
    R = w*.62; O = [(R*cos(t), g-R*.30+R*.62*sin(t)) for t in np.linspace(-.42, pi+.42, 60)]; I = [(R*.93*cos(t), g-R*.44+R*.40*sin(t)) for t in np.linspace(pi+.42, -.42, 60)]; P(O+I)
    P([(-w*.13, g+R*.20), (w*.13, g+R*.20), (w*.20, g+h*.20), (w*.12, g+h*.42), (w*.15, g+h*.52), (0, bot), (-w*.15, g+h*.52), (-w*.12, g+h*.42), (-w*.20, g+h*.20)]); d.line([(cx*K, (g+h*.12)*K), (cx*K, (bot-h*.10)*K)], fill=255, width=int(3*K))
def linkline(x, y0, y1, r=9):
    y = y0; i = 0
    while y < y1: a = r*(.62 if i % 2 == 0 else .22); d.ellipse([(x-a)*K, y*K, (x+a)*K, (y+r*2.5)*K], outline=0, width=int(2.4*K)); y += r*1.9; i += 1
for n_, cx in enumerate(FACES):
    if name.startswith('moon'):                                              # forearm: drawn long, because the bent elbow stretches this side threefold
        if n_ == 1: c_ = 700; seal(d, cx, c_, 205, 1.4); d.ellipse([(cx-150)*K, (c_-150)*K, (cx+150)*K, (c_+150)*K], fill=0); d.ellipse([(cx-122)*K, (c_-140)*K, (cx+146)*K, (c_+140)*K], fill=255); d.ellipse([(cx-114)*K, (c_-132)*K, (cx+136)*K, (c_+132)*K], fill=0); phases(d, cx, 420, 17, 52); bolt(d, (cx-215, 1000), (cx-190, 640), 9, 2); bolt(d, (cx+205, 60), (cx+160, 400), 9, 2)
        continue
    s = 1 if name[-1] == 'L' else -1
    if n_ == 3 or n_ == 1: seal(d, cx, 560, 205, .9); blade(cx, 330, 975, 250, s); phases(d, cx, 262, 17, 52); seal(d, cx-s*105, 120, 74, 1.2); d.ellipse([(cx-s*105-44)*K, 76*K, (cx-s*105+44)*K, 164*K], fill=0); d.ellipse([(cx-s*105-26)*K, 70*K, (cx-s*105+58)*K, 154*K], fill=255)
    else: linkline(cx-60, 0, 1024, 15); linkline(cx+60, 0, 1024, 15); bolt(d, (cx-150, 1024), (cx+130, 420), 12, 3); blade(cx, 520, 900, 120, s)
    bolt(d, (cx-s*230, 1024), (cx-s*180, 690), 8, 2); bolt(d, (cx+s*232, 1024), (cx+s*190, 760), 7, 2)
'''
exec(compile((_s[:_i]+_draw+_s[_j:]).replace("T = (1024 if dark else 384)*K", "T = 1024*K"), 'whitepaint', 'exec'))
