def fabric(a,name,base):
 tex(a,name)
 nt=a.node_tree;bs=nt.nodes.get('Principled BSDF')
 for key,end in [('Roughness','R'),('Normal','N')]:
  u=tex(a,base+end,key);u.image.colorspace_settings.name='Non-Color'
  if end=='N':
   normal=nt.nodes.new('ShaderNodeNormalMap');nt.links.new(u.outputs[0],normal.inputs[1]);nt.links.new(normal.outputs[0],bs.inputs[key])
 bs.inputs['Specular IOR Level'].default_value=.18
