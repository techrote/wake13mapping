import bpy as b,math,json,bmesh
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
def mat(name,c,d,metal,rough,scale):
 a=b.data.materials.new(name);a.diffuse_color=(*c,1);a.use_nodes=True
 N=a.node_tree.nodes;L=a.node_tree.links;B=N.get('Principled BSDF')
 B.inputs['Metallic'].default_value=metal; B.inputs['Roughness'].default_value=rough
 tc=N.new('ShaderNodeTexCoord');no=N.new('ShaderNodeTexNoise');no.inputs['Scale'].default_value=scale;no.inputs['Detail'].default_value=3.2
 L.new(tc.outputs['Object'],no.inputs[0]);r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.27;r.color_ramp.elements[0].color=(*c,1);r.color_ramp.elements[1].position=.76;r.color_ramp.elements[1].color=(*d,1)
 L.new(no.outputs['Fac'],r.inputs[0]);L.new(r.outputs[0],B.inputs['Base Color'])
 micro=N.new('ShaderNodeTexNoise');micro.inputs['Scale'].default_value=320
 grain=N.new('ShaderNodeVectorMath');grain.operation='MULTIPLY';grain.inputs[1].default_value=(.32,1.8,3.4)
 L.new(tc.outputs['Object'],grain.inputs[0]);L.new(grain.outputs['Vector'],micro.inputs[0]);bn=N.new('ShaderNodeBump');bn.inputs['Strength'].default_value=.25;bn.inputs['Distance'].default_value=.00125
 L.new(micro.outputs['Fac'],bn.inputs['Height']);L.new(bn.outputs[0],B.inputs['Normal'])
 return a
gold=mat('Hand-worn bronze • bronze to brass',(.115,.040,.008),(.45,.23,.058),.82,.36,22)
plate=mat('Burnished ochre enamel over cast metal',(.105,.024,.006),(.32,.118,.025),.59,.41,26)
steel=mat('Gunmetal with abraded oxidized peaks',(.042,.032,.023),(.145,.105,.069),.72,.36,48)
copper=mat('Dark copper gauge shroud',(.09,.039,.019),(.38,.16,.06),.75,.35,31)
ivory=mat('Dirty mineral dial without numerals',(.37,.26,.145),(.73,.60,.39),.16,.55,39)
def finish(o,n,m,bevel=0,parent=None):
 o.name=n;o.data.materials.append(m)
 if parent:
  M=o.matrix_world.copy();o.parent=parent;o.matrix_world=M
 if bevel:
  md=o.modifiers.new('Cast-edge relief','BEVEL');md.width=bevel;md.segments=3;md.affect='EDGES'
  o.modifiers.new('Weighted cast normals','WEIGHTED_NORMAL')
 return o
def box(n,c,sz,m,bev=.002,parent=None):
 b.ops.mesh.primitive_cube_add(size=1,location=c);o=b.context.object;o.dimensions=sz;b.ops.object.transform_apply(location=False,rotation=False,scale=True)
 return finish(o,n,m,bev,parent)
def cy(n,c,r,d,m,ry=False,parent=None,vi=48):
 b.ops.mesh.primitive_cylinder_add(vertices=vi,radius=r,depth=d,location=c,rotation=(math.pi/2 if ry else 0,0,0))
 return finish(b.context.object,n,m,.0016,parent)
body=box('Fixed patinated mounting plate',(0,.019,.159),(.70,.040,.438),plate,.026)
for x in [-.305,.305]:
 for z in [-.023,.341]:
  cy('M8 plated panel pin',(x,-.006,z),.010,.010,steel,True,vi=12)
cy('Pressure gauge housing',(-.191,-.035,.167),.095,.058,copper,True,vi=80)
cy('Ungraded ceramic dial',(-.191,-.065,.167),.080,.005,ivory,True,vi=80)
# An unlabelled scale; pointer center sits below the glass style bevel, not a decal.
for j in range(23):
 a=math.radians(j*12+30)
 x=-.191+.069*math.cos(a);z=.167+.069*math.sin(a)
 o=box('Gauge physical tick',(x,-.069,z),(.013 if j%5==0 else .008,.002,.0016),steel,.0004)
 o.rotation_euler.y=-a
o=box('Pressure needle',(-.176,-.074,.192),(.0025,.004,.066),steel,.0008)
o.rotation_euler.y=.54
cy('Needle axle',(-.191,-.077,.167),.008,.005,copper,True)
sp=[]
cx=.123
for d in [-1,1]:
 x=cx+d*.110
 sp.append(box('Independent fixed ledge '+str(d),(x,-.039,.059),(.033,.074,.028),steel,.003))
 sp.append(box('Raised outward retaining nose '+str(d),(x,-.064,.084),(.033,.021,.055),steel,.003))
b.ops.object.empty_add(type='PLAIN_AXES',location=(cx,-.025,.113));h=b.context.object;h.name='Movable key · +Z then −Y'
N=64;V=[];F=[]
# Variable-thickness forged yoke with genuine front, back, perimeter and capped tips.
for j in range(N+1):
 t=math.pi*j/N;sn=math.sin(t);cs=math.cos(t)
 wx=.143*cs; wz=.155-.090*sn+.032*cs*cs
 ix=.130*cs;iz=.160-.042*sn+.039*cs*cs
 y0=-.034-.015*(sn**.75);y1=-.012+.005*sn
 V.extend([(cx+wx,y0,wz),(cx+ix,y0+.002,iz),(cx+ix,y1,iz),(cx+wx,y1,wz)])
for j in range(N):
 for k in range(4): F.append((4*j+k,4*j+(k+1)%4,4*(j+1)+(k+1)%4,4*(j+1)+k))
F.extend([(3,2,1,0),tuple(4*N+i for i in range(4))])
mesh=b.data.meshes.new('Two profiles plus cap and longitudinal forge taper');mesh.from_pydata(V,[],F);mesh.update()
o=b.data.objects.new('Closed crescent casting',mesh);s.collection.objects.link(o)
bm=bmesh.new();bm.from_mesh(mesh);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(q.is_manifold for q in bm.edges);bm.to_mesh(mesh);bm.free()
moving=[finish(o,o.name,gold,.0024,h)]
moving.append(cy('Key stem',(cx,-.030,.199),.009,.169,gold,parent=h))
moving.append(cy('Stem brazed collar',(cx,-.030,.228),.014,.012,gold,parent=h))
moving.append(cy('Stem foot boss',(cx,-.030,.122),.022,.014,copper,parent=h))
b.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=16,radius=.0175,location=(cx,-.030,.292))
moving.append(finish(b.context.object,'Rounded grasp knob',gold,0,h))
for q in moving:
 for p in q.data.polygons:p.use_smooth=True
h['Seat datum metres']=(cx,-.025,.113)
def BV(o,d=(0,0,0)):
 e=o.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();m.calc_loop_triangles();v=[e.matrix_world@q.co+Vector(d) for q in m.vertices];t=[tuple(q.vertices) for q in m.loop_triangles];e.to_mesh_clear();return BVHTree.FromPolygons(v,t,all_triangles=True)
ft=[(q.name,BV(q)) for q in sp+[body]]
def path(offsets):
 z=[]
 for i,d in enumerate(offsets):
  p=[(q.name,name) for q in moving for O in [BV(q,d)] for name,Q in ft if O.overlap(Q)]
  if p:z.append([i,p])
 return z
b.context.view_layer.update()
seat=path([(0,0,0)]);bad=path([(0,-.002*i,0) for i in range(41)])
lift=path([(0,0,.002*i) for i in range(24)]+[(0,-.002*i,.046) for i in range(41)])
print('GEOM',seat,len(bad),len(lift),flush=True)
inv={}
for o in moving+sp:
 bm=bmesh.new();bm.from_mesh(o.data);inv[o.name]=dict(closed=all(e.is_manifold for e in bm.edges),polys=len(bm.faces));bm.free()
assert all(d['closed'] for d in inv.values())
assert not seat and bad and not lift
out=dict(units='art metres',fixed_axis='+Z up, -Y out',neutral_contacts=seat,direct_41_samples_failures=bad,lift_65_step_46mm_then_80mm_failures=lift,invented_depth=True,meshes=inv)
Path('qc.json').write_text(json.dumps(out,indent=2)+'\n')
def target(obj,p):obj.rotation_euler=(Vector(p)-obj.location).to_track_quat('-Z','Y').to_euler()
def cam(n,p,pivot,lens):
 O=b.data.cameras.new(n);o=b.data.objects.new(n,O);s.collection.objects.link(o);o.location=p;O.lens=lens;target(o,pivot);return o
front=cam('A • cinematic rail witness',(.47,-1.24,.44),(0,-.005,.167),59)
side=cam('B • lever depth and removal',(.94,-.88,.43),(.025,-.043,.164),52)
def lamp(n,p,col,en,sz):
 D=b.data.lights.new(n,'AREA');o=b.data.objects.new(n,D);s.collection.objects.link(o);o.location=p;D.color=col;D.energy=en;D.shape='DISK';D.size=sz;target(o,(0,0,.14))
lamp('Amber overhead grille',(.15,-.38,.66),(1.,.67,.37),17,.33)
lamp('Cold hatch bounce',(-.5,-.28,.32),(.49,.68,1),7,.40)
lamp('Soft return',(.44,-.51,.07),(1.,.79,.57),5,.52)
world=b.data.worlds.new('Weak warm ambient');s.world=world;world.use_nodes=True;world.node_tree.nodes['Background'].inputs['Strength'].default_value=.10
s.render.engine='CYCLES';s.cycles.samples=42;s.cycles.use_denoising=False
s.render.resolution_x=840;s.render.resolution_y=620;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.camera=front
s.view_settings.view_transform='AgX'
b.ops.wm.save_as_mainfile(filepath=str(Path('diaphragm-lift-key.blend').absolute()),compress=True)
def shot(n):s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
shot('seated')
s.camera=side;h.location.z+=.046;h.location.y-=.080;shot('lifted')
