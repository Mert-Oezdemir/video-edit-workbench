"""Original 2D billboard / 3D character demo. Run inside Blender."""
import argparse
import math
import sys
from pathlib import Path
import bpy
from mathutils import Vector

p = argparse.ArgumentParser(description=__doc__)
p.add_argument("--style", choices=["stickman", "full3d"], required=True)
p.add_argument("--output", required=True, help="New folder for PNG frames")
p.add_argument("--seconds", type=int, choices=range(1,31), default=6)
p.add_argument("--final", action="store_true")
a = p.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else [])
out = Path(a.output).resolve()
out.mkdir(parents=True, exist_ok=False)
bpy.ops.wm.read_factory_settings(use_empty=True)
s = bpy.context.scene
try:
    s.render.engine = "BLENDER_EEVEE_NEXT"
except (TypeError, ValueError):
    s.render.engine = "BLENDER_EEVEE"
s.render.resolution_x = 1080 if a.final else 360
s.render.resolution_y = 1920 if a.final else 640
s.render.resolution_percentage = 100
s.render.fps = 30
s.frame_start, s.frame_end = 1, a.seconds*30
s.render.image_settings.file_format = "PNG"
s.render.filepath = str(out / "frame_")

def mat(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    return m

white = mat("Ivory", (.88,.92,.95))
blue = mat("Midnight", (.04,.10,.19))
teal = mat("Teal", (.08,.40,.40))
gold = mat("Amber", (.95,.44,.10))
dark = mat("Ink", (.015,.02,.04))

def cube(name, loc, size, material):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc)
    o = bpy.context.object
    o.name = name
    o.dimensions = size
    o.data.materials.append(material)
    return o

def ball(name, loc, radius, material):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=radius, location=loc)
    o = bpy.context.object
    o.name = name
    o.data.materials.append(material)
    for f in o.data.polygons:
        f.use_smooth = True
    return o

def rod(name, v1, v2, r, material):
    v1,v2 = Vector(v1),Vector(v2)
    d = v2-v1
    bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=r, depth=d.length, location=(v1+v2)/2)
    o=bpy.context.object
    o.name=name
    o.rotation_mode="QUATERNION"
    o.rotation_quaternion=d.to_track_quat("Z","Y")
    o.data.materials.append(material)
    return o

def aim(o, point):
    o.rotation_euler=(Vector(point)-o.location).to_track_quat("-Z","Y").to_euler()

# Original geometry, real lighting and perspective.
cube("Ground", (0,0,-.15), (18,18,.3), blue)
for i in range(7):
    h=1.2+(i*7%5)*.5
    cube("City block", (-5+i*1.7,3,h/2), (1.1,1.4,h), teal)
    cube("Window", (-5+i*1.7,2.27,h*.7), (.48,.04,.3), gold)
cube("Object pedestal", (1.5,0,.45), (1,1,.9), teal)
orb=ball("Focus object",(1.5,0,1.35),.35,gold)

bpy.ops.object.camera_add(location=(4,-9,3.9))
cam=bpy.context.object
s.camera=cam
cam.data.lens=40
for f, loc in [(1,(4,-9,3.9)),(s.frame_end,(2,-8.5,3.3))]:
    cam.location=loc
    aim(cam,(0,0,1.2))
    cam.keyframe_insert(data_path="location",frame=f)
    cam.keyframe_insert(data_path="rotation_euler",frame=f)

def area(loc, power, size, color):
    bpy.ops.object.light_add(type="AREA",location=loc)
    o=bpy.context.object
    o.data.energy=power
    o.data.shape="DISK"
    o.data.size=size
    o.data.color=color
    aim(o,(0,0,1))
area((2,-4,6),1100,5,(1,.81,.64))
area((-4,1,4),850,4,(.55,.75,1))
s.world=bpy.data.worlds.new("World")
s.world.color=(.14,.14,.14)

root=bpy.data.objects.new("Character root",None)
s.collection.objects.link(root)
if a.style=="stickman":
    # Coplanar polygons in local XY, kept camera-facing in the 3D scene.
    def polygon(name, points, material, z=0):
        mesh=bpy.data.meshes.new(name)
        mesh.from_pydata([(x,y,z) for x,y in points],[],[tuple(range(len(points)))])
        mesh.update()
        o=bpy.data.objects.new(name,mesh)
        s.collection.objects.link(o)
        o.parent=root
        o.data.materials.append(material)
    def disc(name,x,y,r,material,z=0):
        polygon(name,[(x+r*math.cos(i*math.tau/32),y+r*math.sin(i*math.tau/32)) for i in range(32)],material,z)
    def line(name,p1,p2,width):
        x,y=p1; u,v=p2
        d=math.hypot(u-x,v-y)
        nx,ny=-(v-y)/d*width/2,(u-x)/d*width/2
        polygon(name,[(x+nx,y+ny),(x-nx,y-ny),(u-nx,v-ny),(u+nx,v+ny)],white)
    disc("Head",0,.75,.24,white)
    disc("Eye L",-.075,.79,.027,dark,.005)
    disc("Eye R",.075,.79,.027,dark,.005)
    line("Body",(0,.51),(0,-.12),.10)
    line("Left arm",(0,.35),(-.38,.02),.08)
    line("Right arm",(0,.35),(.43,.25),.08)
    line("Left leg",(0,-.12),(-.22,-.65),.09)
    line("Right leg",(0,-.12),(.22,-.65),.09)
    con=root.constraints.new("COPY_ROTATION")
    con.target=cam
    base=.9
else:
    parts=[ball("Head",(0,0,1.65),.29,white),
           ball("Body",(0,0,1.05),.32,teal)]
    for n,v1,v2 in [
        ("Left arm",(-.23,0,1.18),(-.52,0,.93)),
        ("Right arm",(.23,0,1.18),(.55,0,1.4)),
        ("Left leg",(-.14,0,.85),(-.24,0,.18)),
        ("Right leg",(.14,0,.85),(.24,0,.18))]:
        parts.append(rod(n,v1,v2,.085,white))
    for x in (-.095,.095):
        parts.append(ball("Eye",(x,-.26,1.69),.04,dark))
    for o in parts:
        o.parent=root
    base=0

for f in range(1,s.frame_end+1, max(1,s.frame_end//12)):
    t=(f-1)/30
    root.location=(-1.25+.42*math.sin(t*1.8),0,base+.07*math.sin(t*6))
    root.keyframe_insert(data_path="location",frame=f)
    orb.location.z=1.35+.17*math.sin(t*2)
    orb.keyframe_insert(data_path="location",frame=f)
s.frame_set(1)
bpy.ops.wm.save_as_mainfile(filepath=str(out/"scene.blend"))
bpy.ops.render.render(animation=True)
