"""Bake one GETAWAY asset to work/night/getaway/NAME.blend. WHAT=girl|car|veil. The scene file getaway.py appends them."""
import sys, os; from pathlib import Path; R_ = Path(sys.argv[-1]); WHAT_ = os.environ['WHAT']; W_ = WHAT_; BKDIR = OUT_ = R_.parent/'work/night/getaway'; OUT_.mkdir(parents=True, exist_ok=True)
rd = lambda f_: (R_/f_).read_text(encoding='utf8')
if W_ == 'veil':
    t_ = rd('drop1.py'); BK_ = [t_[:t_.index('# ---- pose')], t_[t_.index('# ---- fleece fuzz'):t_.index('# ---- set:')], rd('getaway_lean.py')]; exec(compile(BK_[0], 'drop1', 'exec')); exec(compile(BK_[2], 'lean', 'exec')); exec(compile(BK_[1], 'fuzz', 'exec')); ROOT = 'veil'
else:
    for f_ in ('kit.py', 'folk.py', 'gothkit.py', 'getaway_car.py', 'getaway_girl2.py'):
        if f_ == 'getaway_girl2.py': s_ = rd('threeam.py'); exec(s_[s_.index('def knit('):s_.index("\nskinmat(")])
        x_ = rd(f_); x_ = x_.replace("for s in (-1,):\n        n = 90", "for s in (-1, 1):\n        n = 90"); exec(compile(x_, f_, 'exec'))
    silver()
    if W_ == 'station': g = np.random.default_rng(4); exec(compile(rd('getaway_station.py'), 'station', 'exec')); station(9., 13.6)
    elif W_ == 'car': car_mats(); car(None, step=.033)
    else: car_mats(); girl2_mats(os.environ.get('HAIR', 'pink')); G = empty('GirlRoot'); girl2_stand(G, sit=True)
bpy.context.view_layer.update(); W_, OUT_ = WHAT_, BKDIR
for o in list(bpy.data.objects):
    if o.hide_render and o.type == 'MESH' and not o.children: bpy.data.objects.remove(o)
P_ = {}
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name.startswith(('Thread', 'Tassel2', 'Outsole', 'ShoeS')): c = npa([o.matrix_world@V(q_) for q_ in o.bound_box]); print('AT', o.name, c.min(0).round(2), c.max(0).round(2))
bpy.ops.wm.save_as_mainfile(filepath=str(OUT_/(W_+'.blend')), compress=False); print('AT saved', W_, len(bpy.data.objects))
