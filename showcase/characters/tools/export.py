"""python3 export.py -- HERO.blend OUT.glb : film materials stay in the .blend; the GLB carries geometry, joints and base colours"""
import bpy, sys
A = sys.argv[sys.argv.index('--')+1:]
bpy.ops.wm.open_mainfile(filepath=A[0])
bpy.ops.export_scene.gltf(filepath=A[1], export_format='GLB', export_apply=True, export_yup=True, export_texcoords=True, export_normals=True, export_materials='EXPORT', export_image_format='AUTO')
print('EXPORTED', A[1])
