"""Blender 4 studio illustration from actual CAD meshes. Cosmetic lettering only."""
import bpy as b
from mathutils import Vector, Matrix
from math import pi
import sys
from pathlib import Path

folder = Path(sys.argv[sys.argv.index("--")+1])
out = folder
b.ops.wm.read_factory_settings(use_empty=True)
sc = b.context.scene
sc.render.engine = 'CYCLES'
sc.cycles.samples = 12
sc.cycles.max_bounces = 3
sc.cycles.use_denoising = False
sc.render.resolution_x, sc.render.resolution_y = 1300, 820
sc.render.resolution_percentage = 100
sc.world = b.data.worlds.new("Sky")
sc.world.color = (.5,.53,.58)


def mat(name, color, metal=0, rough=.35):
    m = b.data.materials.new(name)
    m.use_nodes = True
    inputs = m.node_tree.nodes.get('Principled BSDF').inputs
    inputs["Base Color"].default_value = (*color,1)
    inputs["Metallic"].default_value = metal
    inputs["Roughness"].default_value = rough
    return m


alloy = mat("Pewter",(.42,.45,.46),.75)
black = mat("Graphite",(.036,.049,.057),.55)
rubber = mat("Grip",(.014,.019,.021),0,.57)
orange = mat("Vermilion",(.89,.112,.025),.24)
glass = mat("Optics",(.034,.12,.14),.7,.12)
white = mat("Enamel",(.92,.9,.82))
for f in sorted(folder.glob('*.stl')):
    b.ops.wm.stl_import(filepath=str(f))
    o = b.context.object
    name = f.stem
    material = black
    if name in ("chassis","sight","back","trim","trim2"):
        material = alloy
    elif name in ("focus","grip","gate") or name.startswith("foot"):
        material = rubber
    elif name in ("index","compensation","rocker"):
        material = orange
    elif name in ("glass"):
        material = glass
    o.data.materials.append(material)


def label(text, pos, size, material, rear=False):
    b.ops.object.text_add(location=pos, rotation=(0,pi if rear else 0,0))
    obj = b.context.object
    obj.data.body = text
    obj.data.size = size
    obj.data.align_x = 'CENTER'
    obj.data.align_y = 'CENTER'
    obj.data.space_character = 1.14
    obj.data.materials.append(material)


label("OPENPAN", (62,14,29.03), 5, black)
label("CLASSIC    /    135", (62,8,29.03), 2.4, black)
label("65   ×   24", (0,0,-8.03), 4, white, True)
label("5 0    /    6 . 3", (0,32,124.02), 3, white)
label("S T U D Y", (0,-32,124.02), 2.5, white)
# Shallow flutes indicate the focus control on the illustrative barrel.
for i in range(120):
    from math import sin, cos
    t = i*2*pi/120
    b.ops.mesh.primitive_cube_add(size=1, location=(45.65*cos(t),45.65*sin(t),91.5),rotation=(0,0,t))
    obj = b.context.object
    obj.dimensions = (.69,1.1,18)
    obj.data.materials.append(black)
b.ops.mesh.primitive_plane_add(size=2000, location=(0,-48.05,0), rotation=(pi/2,0,0))
b.context.object.data.materials.append(mat("Ground",(.54,.56,.55),0,.8))
for pos, size, power in [((-90,200,130),155,610000),((160,80,-80),130,420000),((70,40,220),120,185000)]:
    b.ops.object.light_add(type='AREA',location=pos)
    lamp = b.context.object
    lamp.data.energy = power
    lamp.data.shape = 'DISK'
    lamp.data.size = size
    lamp.rotation_euler = (-Vector(pos)).to_track_quat('-Z','Y').to_euler()
b.ops.object.camera_add()
cam = sc.camera = b.context.object
cam.data.lens = 62
cam.data.clip_end = 2000
for key,pos in [('front',(252,173,490)), ('rear',(-175,170,-390))]:
    cam.location = pos
    z = (Vector(pos)-Vector((0,19,29))).normalized()
    x = Vector((0,1,0)).cross(z).normalized()
    cam.rotation_euler = Matrix((x,z.cross(x),z)).transposed().to_euler()
    sc.render.filepath = str(out/(key+'.png'))
    b.ops.render.render(write_still=True)
