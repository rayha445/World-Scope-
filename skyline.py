import bpy, math, random, os

OUTPUT_DIR = os.path.dirname(os.path.abspath(__file__))
os.makedirs(OUTPUT_DIR, exist_ok=True)
from mathutils import Vector

# World Scope: procedural 3D recreation of the supplied city skyline.
# Run with: blender -b --python skyline.py
random.seed(12)
bpy.ops.object.select_all(action='SELECT'); bpy.ops.object.delete(use_global=False)
for d in bpy.data.materials: bpy.data.materials.remove(d)

def mat(name, color, metallic=0.0, rough=0.45, emission=0.0):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get('Principled BSDF'); p.inputs['Base Color'].default_value=(*color,1)
    p.inputs['Metallic'].default_value=metallic; p.inputs['Roughness'].default_value=rough
    if emission:
        p.inputs['Emission Color'].default_value=(*color,1); p.inputs['Emission Strength'].default_value=emission
    return m
sand=mat('Warm limestone',(.55,.40,.24)); gold=mat('Champagne metal',(.72,.54,.29),.72,.25)
glass=mat('Blue grey reflective glass',(.075,.16,.20),.55,.2)
dark=mat('Deep shadow glass',(.025,.055,.07),.45,.25)
concrete=mat('City concrete',(.38,.36,.31)); pale=mat('Sunlit facade',(.68,.57,.39))
window=mat('Window reflections',(.08,.20,.24),.65,.18)
steel=mat('Crane steel',(.20,.23,.22),.75,.3)
ground=mat('Ground',(.23,.24,.22))
sky=mat('Sky blue',(.31,.54,.70),0,.8,0)

def cube(name, loc, scale, material, bevel=0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc); o=bpy.context.object; o.name=name
    o.dimensions=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material: o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new('Soft architectural edges','BEVEL'); mod.width=bevel; mod.segments=2
        o.modifiers.new('Weighted corner normals','WEIGHTED_NORMAL')
    return o

def cyl(name, loc, radius, depth, material, vertices=16, radius2=None):
    if radius2 is None: bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    else: bpy.ops.mesh.primitive_cone_add(vertices=vertices, radius1=radius, radius2=radius2, depth=depth, location=loc)
    o=bpy.context.object; o.name=name
    if material:o.data.materials.append(material)
    return o

def beam(name,a,b,r,material,vertices=8):
    mid=(Vector(a)+Vector(b))/2; vec=Vector(b)-Vector(a)
    o=cyl(name,mid,r,vec.length,material,vertices); o.rotation_mode='QUATERNION'; o.rotation_quaternion=vec.to_track_quat('Z','Y')
    return o

# Ground plane and atmospheric backdrop
cube('City ground',(0,0,-.7),(180,180,1),ground)
cube('Sky backdrop',(0,55,42),(180,1,100),sky)

# Signature twin towers in the middle distance
def tower(cx, cy, height=38):
    base=0
    cube('Tower podium',(cx,cy,2.2),(9,8,4.4),sand,.18)
    cube('Tower lower shaft',(cx,cy,13),(6.6,6.2,18),glass,.12)
    # limestone corner piers and dense vertical window bays
    for side in [-1,1]:
        for xoff in [-3.25,3.25]:
            cube('Vertical stone pier',(cx+xoff,cy,13),(.28,6.35,18),gold,.04)
    for z in [5+i*1.05 for i in range(16)]:
        cube('Horizontal spandrel',(cx,cy-3.13,z),(6.45,.16,.16),gold)
        for x in [-2.45,-1.45,-.45,.55,1.55,2.45]:
            cube('Facade window',(cx+x,cy-3.23,z+.48),(.62,.06,.67),window)
    # setback shoulders and upper crown
    cube('Upper shoulder',(cx,cy,25.3),(7.3,6.8,5.2),sand,.12)
    cube('Crown glazed drum',(cx,cy,29.5),(5.9,5.6,5.2),dark,.12)
    for z in [27.5,28.5,29.5,30.5,31.5]:
        cube('Crown gold belt',(cx,cy-2.86,z),(5.8,.12,.12),gold)
    # layered gothic/Art-Deco pointed crown arches using curved bevelled splines
    for layer in range(5):
        z0=31.5+layer*1.05; span=2.8-layer*.43
        for side in [-1,1]:
            curve=bpy.data.curves.new('Crown rib','CURVE'); curve.dimensions='3D'; curve.bevel_depth=.105; curve.bevel_resolution=3
            s=curve.splines.new('POLY'); pts=[]
            for i in range(25):
                t=i/24
                x=cx+side*span*t
                z=z0+2.0*math.sin(t*math.pi/2)
                y=cy-2.95
                pts.append((x,y,z,1))
            s.points.add(len(pts)-1)
            for p,co in zip(s.points,pts):p.co=co
            ob=bpy.data.objects.new('Sculpted crown rib',curve); bpy.context.collection.objects.link(ob); ob.data.materials.append(gold)
    # needle spire
    cyl('Spire base',(cx,cy,35.1),.52,1.4,gold,12)
    cyl('Tall tapered spire',(cx,cy,39.4),.22,7.6,gold,12,0.015)
    beam('Spire finial',(cx,cy,43.2),(cx,cy,44.5),.035,gold,8)
    # vertical facade edges
    for x in [-2.9,2.9]:
        cube('Crown edge',(cx+x,cy-2.88,29.3),(.18,.15,6.5),gold)

tower(-8,12)
tower(8,12)

# Tall modern glass tower under construction on the left
cube('Construction tower',( -23,13,18),(8.5,7,36),glass,.08)
for z in range(2,36,3):
    cube('Construction floor band',(-23,9.42,z),(8.3,.12,.18),gold)
for x in [-26.9,-24.3,-21.7,-19.1]:
    cube('Construction mullion',(x,9.35,18),(.16,.16,35),steel)
# exposed unfinished upper floors
for z in [34,36,38]:
    cube('Open construction slab',(-23,13,z),(9,7.4,.38),concrete)
for x in [-27,-23,-19]:
    cube('Exposed column',(x,13,36.5),(.25,.25,5),steel)

# Tower crane mast, jib, counter-jib, cable and lattice diagonals
crx=-29; cry=13
for z in range(1,42,2):
    beam('Crane mast diagonal',(crx-.9,cry,z),(crx+.9,cry,z+2),.075,steel)
    beam('Crane mast diagonal',(crx+.9,cry,z),(crx-.9,cry,z+2),.075,steel)
beam('Crane mast left',(crx-.9,cry,1),(crx-.9,cry,42),.09,gold)
beam('Crane mast right',(crx+.9,cry,1),(crx+.9,cry,42),.09,gold)
beam('Crane jib',(crx,cry,42),(crx+17,cry,42),.13,gold)
beam('Crane counter jib',(crx,cry,42),(crx-7,cry,42),.13,gold)
for x in range(-7,18,3):
    beam('Jib truss',(crx+x,cry,42),(crx+x+1.5,cry,43.4),.045,steel)
beam('Crane cable',(crx+13,cry,42),(crx+13,cry,25),.025,steel)
beam('Crane hook',(crx+13,cry,25),(crx+13,cry,24),.12,gold)

# Surrounding city blocks: dense low-rise foreground and varied towers
def midrise(x,y,w,d,h,material):
    cube('City block',(x,y,h/2),(w,d,h),material,.08)
    # rooftop parapet
    cube('Rooftop parapet',(x,y,h+.18),(w+.15,d+.15,.35),pale,.04)
    # front-facing window grid
    cols=max(2,int(w/1.25)); rows=max(2,int(h/1.5))
    for i in range(cols):
        for j in range(rows):
            xx=x-w/2+(i+.5)*w/cols
            zz=1+j*h/rows
            cube('Small city window',(xx,y-d/2-.035,zz),(w/cols*.48,.05,.48),window)

# tall buildings to right, including stepped green-glass crown
midrise(25,14,10,8,27,concrete)
midrise(31,15,8,7,33,pale)
midrise(37,17,7,7,24,glass)
cube('Right tower rooftop glass',(31,15,34.2),(5,5,2),glass)
beam('Angular roof fin',(28,11,34),(34,11,38),.18,gold)
beam('Angular roof fin',(34,11,38),(37,11,35),.18,gold)
midrise(42,18,7,7,31,concrete)
midrise(-35,8,10,8,14,dark)
midrise(-14,1,8,7,17,concrete)
midrise(4,0,8,7,13,pale)
midrise(18,0,9,8,16,concrete)

# foreground residential blocks, deliberately dense like the reference
for row,y in enumerate([-7,-14,-21,-28]):
    for col,x in enumerate(range(-40,43,10)):
        h=random.uniform(5.5,10.5); w=random.uniform(7.2,9.0); d=6.0
        midrise(x+random.uniform(-1,1),y,w,d,h, random.choice([pale,sand,concrete]))

# distant low skyline
for i in range(24):
    x=random.uniform(-48,48); y=random.uniform(25,38); h=random.uniform(3,9)
    cube('Distant skyline',(x,y,h/2),(random.uniform(2,5),3,h),concrete)

# Lighting and camera
world=bpy.context.scene.world or bpy.data.worlds.new('World')
bpy.context.scene.world=world; world.color=(.31,.45,.58)
world.use_nodes=True; world.node_tree.nodes['Background'].inputs[0].default_value=(.31,.48,.62,1)
world.node_tree.nodes['Background'].inputs[1].default_value=.8
bpy.ops.object.light_add(type='SUN', location=(-30,-35,60)); sun=bpy.context.object
sun.data.energy=3.0; sun.rotation_euler=(math.radians(25),math.radians(-25),math.radians(-25))
bpy.ops.object.camera_add(location=(0,-92,30))
cam=bpy.context.object; target=Vector((0,7,21)); cam.rotation_euler=(target-Vector(cam.location)).to_track_quat('-Z','Y').to_euler()
cam.data.lens=58; bpy.context.scene.camera=cam

scene=bpy.context.scene
scene.render.engine='BLENDER_EEVEE'
scene.eevee.taa_render_samples=64
scene.render.resolution_x=1200; scene.render.resolution_y=1600; scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.filepath=os.path.join(OUTPUT_DIR, 'world_scope_city.png')
scene.view_settings.view_transform='AgX'
scene.camera.data.dof.use_dof=False
# Save editable scene and render a preview
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUTPUT_DIR, 'world_scope_city.blend'))
bpy.ops.render.render(write_still=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUTPUT_DIR, 'world_scope_city.glb'), export_format='GLB')
print('Created world_scope_city.blend, world_scope_city.png and world_scope_city.glb')
