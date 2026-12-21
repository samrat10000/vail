import bpy
# shirt print: ROCKSTAR over a smaller second line, black on the white shirt, mostly hidden by the jacket like in the photo
def text_geo(body, size, ext=.0006, spacing=1.0):
    cu = bpy.data.curves.new('txt', 'FONT'); cu.font = bpy.data.fonts.load('C:/Windows/Fonts/georgiab.ttf', check_existing=True); cu.body = body; cu.size = size; cu.extrude = ext; cu.align_x = 'CENTER'; cu.align_y = 'CENTER'; cu.space_character = spacing
    ob = bpy.data.objects.new('txt', cu); bpy.context.scene.collection.objects.link(ob); bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); V = [tuple(v.co) for v in me.vertices]; F = [tuple(p.vertices) for p in me.polygons]
    bpy.data.objects.remove(ob); bpy.data.curves.remove(cu); bpy.data.meshes.remove(me); return V, F
g = Geo()
for body, size, zc, sp in (('ROCKSTAR', .30, 3.30, 1.0), ('WORLDWIDE', .15, 3.10, 1.1)):   # photo 08: big black KST in the V, WORLDWIDE under it
    V, F = text_geo(body, size, .0015, sp); g.add([(tx, -.4955-.0015-tz, zc+ty) for tx, ty, tz in V], F)
g.make('Shirt print', S_['printb'], 'Torso', sharp=30)
