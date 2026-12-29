"""Black versions for the couple poster, to work/night/couple/NAME.blend. WHAT=girl|car|veil. The scene file getaway.py appends them."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); WHAT_ = os.environ['WHAT']; W_ = WHAT_; BKDIR = OUT_ = R_.parent/'work/night/couple'; OUT_.mkdir(parents=True, exist_ok=True)
rd = lambda f_: (R_/f_).read_text(encoding='utf8')
if W_ == 'veil':
    t_ = rd('drop1.py')
    for a_, b_ in (("wash('pink', (.80, .075, .285), (.96, .40, .58), (.30, .008, .075))", "wash('pink', (.022, .021, .025), (.17, .165, .18), (.003, .003, .004))"), ("wash('pinkin', (.50, .025, .14), (.75, .15, .34), (.14, .003, .03))", "wash('pinkin', (.012, .011, .013), (.08, .08, .09), (.002, .002, .003))"), ("pbr('raw', (.95, .52, .66)", "pbr('raw', (.62, .60, .60)"), ("pbr('seam', (.22, .006, .06)", "pbr('seam', (.70, .68, .68)"), ("cloth('rib', (.72, .055, .235), (.42, .015, .10)", "cloth('rib', (.020, .019, .023), (.006, .006, .007)"), ("pbr('lining', (.62, .05, .19)", "pbr('lining', (.012, .011, .013)"), ("wash('suede', (.80, .075, .285), (.95, .34, .52), (.30, .008, .07), .5)", "wash('suede', (.03, .03, .033), (.2, .2, .2), (.004, .004, .004), .5)")): assert t_.count(a_) == 1, a_; t_ = t_.replace(a_, b_)
    lean_ = rd('getaway_lean.py').replace("LEAN = 15", "LEAN = 2").replace("rq(15, 7, 26)", "rq(8, -9, 14)").replace("D(5), 0); T.", "D(-3), 0); T.")

    BK_ = [t_[:t_.index('# ---- pose')], t_[t_.index('# ---- fleece fuzz'):t_.index('# ---- set:')], lean_]; exec(compile(BK_[0], 'drop1', 'exec')); exec(compile(BK_[2], 'lean', 'exec')); exec(compile(BK_[1], 'fuzz', 'exec')); ROOT = 'veil'
else:
    for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_car.py', 'getaway_girl2.py'):
        if f_ == 'getaway_girl2.py': s_ = rd('threeam.py'); exec(s_[s_.index('def knit('):s_.index("\nskinmat(")])
        x_ = rd(f_); x_ = x_.replace("for s in (-1,):\n        n = 90", "for s in (-1, 1):\n        n = 90"); exec(compile(x_, f_, 'exec'))
    silver()
    if W_ == 'station': g = np.random.default_rng(4); exec(compile(rd('getaway_station.py'), 'station', 'exec')); station(9., 13.6)
    elif W_ == 'car': car_mats(); car(None, step=.033)
    else: car_mats(); girl2_mats(os.environ.get('HAIR', 'black')); G = empty('GirlRoot'); girl2_stand(G, sit=True)
bpy.context.view_layer.update(); W_, OUT_ = WHAT_, BKDIR
for o in list(bpy.data.objects):
    if o.hide_render and o.type == 'MESH' and not o.children: bpy.data.objects.remove(o)
P_ = {}
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.startswith(('Thread', 'Tassel2', 'Outsole', 'ShoeS')): c = npa([o.matrix_world@V(q_) for q_ in o.bound_box]); print('AT', o.name, c.min(0).round(2), c.max(0).round(2))
bpy.ops.wm.save_as_mainfile(filepath=str(OUT_/(W_+'.blend')), compress=False); print('AT saved', W_, len(bpy.data.objects))
