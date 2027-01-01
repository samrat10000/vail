controls['Jaw']=(5,1,5,'1 Previous, 2 Soft, 3 Slim, 4 Narrow, 5 Curved D')
rig['Jaw']=5;rig.id_properties_ui('Jaw').update(min=1,max=5,default=5,description=controls['Jaw'][3])
b.context.view_layer.update()
for n,o in pieces.items():
 if n!='Body' and not n.startswith('Expression'):continue
 basis=o.shape_key_add(name='Basis')
 im=o.matrix_world.inverted()
 for k,(width,dep) in enumerate([(.152,.095),(.278,.178),(.403,.247),(.403,.247)],2):
  shape=o.shape_key_add(name=['Soft','Slim','Narrow','Curved D'][k-2],from_mix=False)
  for v in o.data.vertices:
   p=o.matrix_world@v.co
   if n=='Body' and not any(o.vertex_groups[g.group].name=='head' for g in v.groups):continue
   t=max(0,min(1,(4.57-2*p.z)/.56))
   p.x*=1-width*t**1.32
   if p.y<0:p.y*=1-dep*t**1.45
   if k==5:
    t2=max(0,min(1,(4.21-2*p.z)/.218))
    p.z+=.5*t2*t2*(-.026+.092*(min(1,abs(p.x)/.143))**1.8)
   shape.data[v.index].co=im@p
  dr=shape.driver_add('value').driver
  a=dr.variables.new();a.name='style';a.type='SINGLE_PROP';a.targets[0].id=rig;a.targets[0].data_path='["Jaw"]'
  dr.expression='style == '+str(k)
change(Jaw=5)
