"""Optional sidebar for the Headphones Girl. Run once per session."""
import bpy
from bpy.props import StringProperty,IntProperty
def actor():return bpy.context.scene.objects.get('Headphones Girl')
choices={'Jaw':['Previous','Soft','Slim','Narrow','Curved D'],'Hair style':['Bun','Ponytail','Loose waves'],'Top':['Black tank','Wine knit'],'Sleeves':['Bare','Ivory','Wine'],'Jeans':['Coal','Indigo'],'Face':['Smile','Open','Laugh','Sad','Tears','Surprise','Brave']}
toggles=['Front curls','Glasses','Headphones','Chain','Bag','Chest star','Cargo pockets']
class GIRL_OT_change(bpy.types.Operator):
 bl_idname='girl.select_piece'
 bl_label='Change piece'
 bl_options={'UNDO'}
 key:StringProperty()
 value:IntProperty()
 def execute(self,context):
  a=actor();a[self.key]=self.value;a.update_tag();context.view_layer.update()
  return {'FINISHED'}
class GIRL_PT_parts(bpy.types.Panel):
 bl_space_type='VIEW_3D'
 bl_region_type='UI'
 bl_label='Headphones Girl'
 bl_category='Wardrobe'
 @classmethod
 def poll(cls,context):return actor() is not None
 def draw(self,context):
  a=actor();ui=self.layout
  for key,labels in choices.items():
   ui.label(text=key)
   row=ui.grid_flow(columns=2,align=True,even_columns=True)
   for i,label in enumerate(labels,int(key not in ('Face','Sleeves'))):
    p=row.operator('girl.select_piece',text=label,depress=a[key]==i);p.key=key;p.value=i
  ui.label(text='Details')
  row=ui.grid_flow(columns=2,align=True,even_columns=True)
  for key in toggles:
   p=row.operator('girl.select_piece',text=key,depress=bool(a[key]));p.key=key;p.value=1-a[key]
for cls in (GIRL_OT_change,GIRL_PT_parts):
 old=getattr(bpy.types,cls.__name__,None)
 if old:bpy.utils.unregister_class(old)
 bpy.utils.register_class(cls)
