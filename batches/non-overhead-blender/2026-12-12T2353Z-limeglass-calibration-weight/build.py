import bpy as b, math,bmesh
from mathutils import Vector
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True);pi=math.pi
def mat(name,lo,hi,metal,rough,dim):
 m=b.data.materials.new(name);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n['Principled BSDF'];p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=dim;t.inputs['Detail'].default_value=3
 q=n.new('ShaderNodeValToRGB');q.color_ramp.elements[0].color=(*lo,1);q.color_ramp.elements[1].color=(*hi,1);l.new(t.outputs['Fac'],q.inputs[0]);l.new(q.outputs[0],p.inputs['Base Color'])
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.14;bump.inputs['Distance'].default_value=.0007;l.new(t.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs[0],p.inputs['Normal'])
 return m
bronze=mat('Oil-dark bronze • rubbed high spots',(.105,.043,.016),(.40,.23,.10),.78,.32,27)
trim=mat('Polished bronze • collars and ring',(.15,.064,.021),(.53,.29,.11),.86,.245,62)
ivory=mat('Bone ceramic grip',(.34,.23,.118),(.87,.69,.44),.09,.37,48)
groove=mat('Fine grip seam',(.24,.12,.049),(.48,.27,.12),.06,.56,54)
def use(o,name,m):
 o.name=name;o.data.materials.append(m)
 if o.type=='MESH':
  for p in o.data.polygons:p.use_smooth=True
 return o
def lathe(name,profile,material):
 n=96;vs=[];faces=[]
 for x,r in profile:
  for i in range(n):
   a=2*pi*i/n;vs.append((x,r*math.cos(a),.085+r*math.sin(a)))
 for j in range(len(profile)-1):
  for i in range(n):h=(i+1)%n;faces.append((j*n+i,j*n+h,(j+1)*n+h,(j+1)*n+i))
 faces.extend([tuple(reversed(range(n))),tuple(range(n*(len(profile)-1),n*len(profile)))])
 m=b.data.meshes.new(name);m.from_pydata(vs,[],faces);m.update();o=b.data.objects.new(name,m);b.context.collection.objects.link(o);return use(o,name,material)
def cylinder(name,x,r,l,m):return lathe(name,[(x-l/2,r*.85),(x-l/2+.003,r),(x+l/2-.003,r),(x+l/2,r*.85)],m)
for s in [-1,1]:
 prof=[(.087,.026),(.090,.052),(.096,.074),(.105,.082),(.136,.084),(.146,.079),(.154,.059),(.158,.026)]
 lathe(('Ring side' if s<0 else 'Counter side')+' • cast weight',sorted((x*s,r) for x,r in prof),bronze)
 cylinder('Axle ferrule',s*.081,.032,.022,trim)
cylinder('Central ivory wrapped shaft',0,.026,.151,ivory)
cylinder('Nose pin',-.164,.016,.023,trim)
def path(name,points,r,m):
 d=b.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=r;d.bevel_resolution=2
 s=d.splines.new('POLY');s.points.add(len(points)-1)
 for v,co in zip(s.points,points):v.co=(*co,1)
 o=b.data.objects.new(name,d);b.context.collection.objects.link(o);return use(o,name,m)
for j in range(12):
 for hand in [-1,1]:
  points=[]
  for i in range(48):
   x=-.071+.142*i/47;a=j*pi/6+hand*2*pi*1.45*i/47;points.append((x,.0261*math.cos(a),.085+.0261*math.sin(a)))
  path('Crosshatch thread',points,.00065,groove)
b.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=16,location=(-.184,-.008,.054),major_radius=.033,minor_radius=.0052,rotation=(.10,math.radians(69),.1))
ring=use(b.context.object,'Free bronze ring bail',trim)
m=bmesh.new();m.from_mesh(ring.data);assert all(e.is_manifold for e in m.edges);m.free()
b.ops.object.empty_add(type='PLAIN_AXES',location=(-.169,0,.079));pivot=b.context.object;pivot.name='Ring pivot • authored' 
world=ring.matrix_world.copy();ring.parent=pivot;ring.matrix_world=world
path('Forged keeper link', [(-.171,-.007,.088),(-.193,-.012,.090),(-.204,-.010,.082),(-.200,-.008,.074),(-.181,-.005,.076)],.0044,trim)
b.ops.object.empty_add(type='PLAIN_AXES',location=(0,0,.001));b.context.object.name='Slate contact datum'
s=b.context.scene;s.unit_settings.system='METRIC';s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.resolution_x=760;s.render.resolution_y=500;s.render.resolution_percentage=100
s.world=b.data.worlds.new('Muted studio');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[0].default_value=(.19,.19,.20,1);s.world.node_tree.nodes['Background'].inputs[1].default_value=.28
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def light(name,loc,col,power,size):
 b.ops.object.light_add(type='AREA',location=loc);o=b.context.object;o.name=name;o.data.color=col;o.data.energy=power;o.data.shape='DISK';o.data.size=size;aim(o,(0,0,.08))
light('Warm overhead',(.05,-.30,.50),(1,.66,.36),19,.26);light('Limeglass bounce',(-.29,.14,.22),(.68,1,.58),11,.23);light('Blue metal edge',(.32,.23,.28),(.61,.78,1),13,.32)
def cam(name,loc,t,lens):
 b.ops.object.camera_add(location=loc);o=b.context.object;o.name=name;o.data.lens=lens;aim(o,t);return o
hero=cam('01 Approximate source perspective',(-.42,-.59,.30),(-.019,0,.073),71)
check=cam('02 Ring bore and grip',(-.72,-.18,.20),(-.024,0,.078),67)
s.camera=hero;b.ops.wm.save_as_mainfile(filepath=str(Path('limeglass-weight.blend').resolve()),compress=True)
for name,c in [('hero',hero),('bore',check)]:
 s.camera=c;s.render.filepath=str(Path(name+'.png').resolve());b.ops.render.render(write_still=True)
print('QC',len(s.objects),len([o for o in s.objects if o.type=='MESH']))
