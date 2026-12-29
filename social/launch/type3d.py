"""real 3D lettering, rendered in Blender on the processor. -- STYLE OUT.png"""
import bpy, sys, math, os
st, out = sys.argv[-2:]; bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene; C = S.collection; F = 'C:/Windows/Fonts/'
LOOK = dict(fire=dict(lo=(1., .16, .0), hi=(1., .80, .05), side=(.62, .0, .20), rim=(1., .95, .70), e=.55, key=(1, .95, .85), l=(1., .1, .5), r=(.1, .5, 1.)), ice=dict(lo=(.0, .28, 1.), hi=(.42, .92, 1.), side=(.02, .02, .50), rim=(1., 1., 1.), e=.28, key=(1, 1, 1), l=(1., .25, .05), r=(1., .1, .7)))[st]
def mat(n, z0, z1, face):
    m = bpy.data.materials.new(n); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links; b = N['Principled BSDF']; b.inputs['Roughness'].default_value = .16; b.inputs['Coat Weight'].default_value = 1.; b.inputs['Coat Roughness'].default_value = .04
    if face == 'face':
        g = N.new('ShaderNodeNewGeometry'); s = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], s.inputs[0]); r = N.new('ShaderNodeMapRange'); r.inputs[1].default_value, r.inputs[2].default_value = z0, z1; L.new(s.outputs[2], r.inputs[0]); c = N.new('ShaderNodeValToRGB'); c.color_ramp.elements[0].color = (*LOOK['lo'], 1); c.color_ramp.elements[1].color = (*LOOK['hi'], 1); c.color_ramp.elements[0].position = .08; c.color_ramp.elements[1].position = .80; L.new(r.outputs[0], c.inputs[0]); L.new(c.outputs[0], b.inputs['Base Color']); L.new(c.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = LOOK['e']
    elif face == 'rim': b.inputs['Base Color'].default_value = (*LOOK['rim'], 1); b.inputs['Emission Color'].default_value = (*LOOK['rim'], 1); b.inputs['Emission Strength'].default_value = .55
    else: b.inputs['Base Color'].default_value = (*LOOK['side'], 1); b.inputs['Emission Color'].default_value = (*LOOK['side'], 1); b.inputs['Emission Strength'].default_value = .30; b.inputs['Coat Weight'].default_value = 0.; b.inputs['Roughness'].default_value = .6; b.inputs['Specular IOR Level'].default_value = .1
    return m
def word(t, w, h, z, ex, font='Barlow-Black.otf', bev=.030):
    f = bpy.data.fonts.load(F+font)
    for layer in ('body', 'back'):                                               # letter, then a darker thicker shell behind it
        cu = bpy.data.curves.new(t, 'FONT'); cu.body = t; cu.font = f; cu.align_x = 'CENTER'; cu.space_character = .98; cu.extrude = .02; cu.resolution_u = 24; o = bpy.data.objects.new(t, cu); C.objects.link(o); bpy.context.view_layer.update(); x0 = min(v[0] for v in o.bound_box); x1 = max(v[0] for v in o.bound_box); y0 = min(v[1] for v in o.bound_box); y1 = max(v[1] for v in o.bound_box); sx, sy = w/(x1-x0), h/(y1-y0)
        cu.extrude = ex/2 if layer == 'body' else ex*.9; cu.bevel_depth = bev/sx if layer == 'body' else .0; cu.bevel_resolution = 6; cu.offset = -bev/sx*.6 if layer == 'body' else .055/sx
        if layer == 'body': [cu.materials.append(m) for m in (mat('f', z, z+h, 'face'), mat('r', z, z+h, 'rim'))]
        else: cu.materials.append(mat('s', 0, 1, 'side'))
        me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); q = bpy.data.objects.new(t+layer, me); C.objects.link(q); bpy.data.objects.remove(o); q.rotation_euler = (math.pi/2, 0, 0); q.scale = (sx, sy, 1); q.location = (-(x0+x1)/2*sx, 0 if layer == 'body' else ex*1.0+.05, z-y0*sy)
        if layer == 'body':
            for p in me.polygons: p.material_index = 0 if abs(p.normal.z) > .97 else 1
word('HUNTED BY A', 8.2, 1.05, 3.42, .5, 'Barlow-Black.otf', .026); word('DRAGON', 9.7, 3.05, 0., .9, 'Barlow-Black.otf', .055)
def area(p, at, size, e, c):
    from mathutils import Vector as V
    d = bpy.data.lights.new('a', 'AREA'); d.energy = e; d.size = size; d.color = c; o = bpy.data.objects.new('a', d); C.objects.link(o); o.location = p; o.rotation_euler = (V(at)-V(p)).to_track_quat('-Z', 'Y').to_euler()
area((0, -5, 8), (0, 0, 1.5), 7, 900, LOOK['key']); area((-8, -3, -1), (0, 0, 1), 4, 700, LOOK['l']); area((8, -3, 0), (0, 0, 1), 4, 700, LOOK['r'])
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[0].default_value = (.10, .11, .16, 1)
cam = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', cam); C.objects.link(o); S.camera = o; from mathutils import Vector as V; o.location = (0, -20, -2.6); o.rotation_euler = (V((0, 0, 2.05))-o.location).to_track_quat('-Z', 'Y').to_euler(); cam.lens = 70; cam.sensor_width = 36; cam.sensor_fit = 'HORIZONTAL'
r = S.render; r.engine = 'CYCLES'; S.cycles.device = 'CPU'; S.cycles.samples = 48; S.cycles.use_denoising = True; r.film_transparent = True; r.resolution_x, r.resolution_y = 1080, 760; r.threads_mode = 'FIXED'; r.threads = 5; S.view_settings.view_transform = 'Standard'; r.image_settings.color_mode = 'RGBA'; r.filepath = os.path.abspath(out); bpy.ops.render.render(write_still=True)
