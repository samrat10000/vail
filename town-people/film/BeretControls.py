"""Optional sidebar for the Beret Girl. Run once per session."""
import bpy
from bpy.props import StringProperty,IntProperty
def actor():return bpy.context.scene.objects.get('Beret Girl')
choices={'Jaw':['Previous','Soft','Slim','Narrow','Curved D'],'Top':['Black','Wine'],'Trousers':['Ivory','Charcoal'],'Hair length':['Long','Bob'],'Face':['Portrait','Open','Laugh','Sad','Tears','Surprise','Brave']}
toggles=['Beret','Glasses','Pendant','Waist chain','Pleats','Embroidery','Pins']
class BERET_OT_change(bpy.types.Operator):
 bl_idname='beret.select_piece'
 bl_label='Change piece'
 bl_options={'UNDO'}
 key:StringProperty()
 value:IntProperty()
 def execute(self,context):
  a=actor();a[self.key]=self.value;a.update_tag();context.view_layer.update()
  return {'FINISHED'}
class BERET_PT_parts(bpy.types.Panel):
 bl_space_type='VIEW_3D'
 bl_region_type='UI'
 bl_label='Beret Girl'
 bl_category='Beret'
 @classmethod
 def poll(cls,context):return actor() is not None
 def draw(self,context):
  a=actor();ui=self.layout
  for key,labels in choices.items():
   ui.label(text=key)
   row=ui.grid_flow(columns=2,align=True,even_columns=True)
   for i,label in enumerate(labels,int(key not in ('Face','Sleeves'))):
    p=row.operator('beret.select_piece',text=label,depress=a[key]==i);p.key=key;p.value=i
  ui.label(text='Details')
  row=ui.grid_flow(columns=2,align=True,even_columns=True)
  for key in toggles:
   p=row.operator('beret.select_piece',text=key,depress=bool(a[key]));p.key=key;p.value=1-a[key]
for cls in (BERET_OT_change,BERET_PT_parts):
 old=getattr(bpy.types,cls.__name__,None)
 if old:bpy.utils.unregister_class(old)
 bpy.utils.register_class(cls)
