f='night/goth5.py'; s=open(f,encoding='utf8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:80]); s=s.replace(a,b)
r("a = 1.5*pi+.52*(1 if ri == 0 else .72)+(2*pi-1.04*(1 if ri == 0 else .72))*(i+.5*(ri % 2))/(n-1)","o_ = (1.12, 1.02, .82, .66)[ri]; a = 1.5*pi+o_+(2*pi-2*o_)*(i+.5*(ri % 2))/(n-1)")
r("(54, .60,","(54, .74,"); r("(60, .74,","(60, .82,")
r("cloth('laceb', (.010, .008, .009), weave=90)","hide_('laceb', (.014, .010, .012))")
r("# ---- choker with","sculpt('CoatLow', lambda p: box(p, (0, 0, -1.5), (1.04, .54, 1.2), .15)+folds(p, .03, 19, 1.7, .9), (-1.2, -.7, -2.8), (1.2, .7, -.2), .016, 'coat', C_)\n# ---- choker with")
r("(0, 0, 1.02), 130","(0, 0, 1.10), 134")
open(f,'w',encoding='utf8').write(s)
