import bpy
import math

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

bpy.ops.mesh.primitive_uv_sphere_add(
    segments=64, ring_count=32, location=(0, 0, 1)
)
character = bpy.context.object
character.name = "AIRAL_Character"
character.scale = (1, 1, 1.5)

mat = bpy.data.materials.new("Character_Material")
mat.diffuse_color = (0.1, 0.35, 0.9, 1)
character.data.materials.append(mat)

bpy.ops.object.camera_add(location=(4, -7, 3))
camera = bpy.context.object
camera.rotation_euler = (math.radians(70), 0, math.radians(30))
bpy.context.scene.camera = camera

bpy.ops.object.light_add(type='AREA', location=(2, -4, 5))
bpy.context.object.data.energy = 1000

scene = bpy.context.scene
scene.render.engine = 'BLENDER_EEVEE_NEXT'
scene.render.resolution_x = 1080
scene.render.resolution_y = 1920
scene.render.resolution_percentage = 50
scene.render.filepath = "/tmp/airal_test.png"

bpy.ops.render.render(write_still=True)
print("AIRAL 3D TEST COMPLETE")
