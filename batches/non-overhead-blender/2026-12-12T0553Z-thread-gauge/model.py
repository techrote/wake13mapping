import bpy, math, os
from mathutils import Vector
from math import pi,sin,cos
b=bpy
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
s.unit_settings.system='METRIC'
def collection(name):
 c=b.data.collections.new(name);s.collection.children.link(c);return c
bench=collection('01 · Foot and fixed ceramic')
guide=collection('02 · Bronze guide and bearing')
chain=collection('03 · Fixed eye and links')
mass=collection('04 · Detachable counterweight')
studio=collection('05 · Studio cameras and lights')
def move(o,c):
 for old in list(o.users_collection):old.objects.unlink(o)
 c.objects.link(o);return o
def mat(name,colors,metal,rough,scale,bump):
 m=b.data.materials.new(name);m.use_nodes=True
 nt=m.node_tree; nodes=nt.nodes; l=nt.links; p=nodes.get('Principled BSDF');p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 coord=nodes.new('ShaderNodeTexCoord');co=nodes.new('ShaderNodeTexNoise');co.inputs['Scale'].default_value=scale;co.inputs['Detail'].default_value=4;l.new(coord.outputs['Object'],co.inputs['Vector'])
 ramp=nodes.new('ShaderNodeValToRGB');r=ramp.color_ramp
 r.elements.remove(r.elements[1]);r.elements[0].position=colors[0][0];r.elements[0].color=(*colors[0][1],1)
 for pos,col in colors[1:]:r.elements.new(pos).color=(*col,1)
 l.new(co.outputs['Fac'],ramp.inputs['Fac']);l.new(ramp.outputs['Color'],p.inputs['Base Color'])
 fine=nodes.new('ShaderNodeTexNoise');fine.inputs['Scale'].default_value=scale*6;fine.inputs['Roughness'].default_value=.72;l.new(coord.outputs['Object'],fine.inputs['Vector'])
 normal=nodes.new('ShaderNodeBump');normal.inputs['Strength'].default_value=.28;normal.inputs['Distance'].default_value=bump;l.new(fine.outputs['Fac'],normal.inputs['Height']);l.new(normal.outputs[0],p.inputs['Normal'])
 return m
metal=mat('Mottled oxidized bronze',[(.26,(.037,.024,.012)),(.49,(.19,.082,.03)),(.69,(.42,.225,.095)),(.87,(.56,.35,.15))],.85,.34,8,.019)
edge=mat('Burnished brass edge',[(.29,(.17,.072,.025)),(.62,(.47,.24,.09)),(.85,(.64,.44,.19))],.90,.30,14,.008)
dark=mat('Oil-darkened iron and recess',[(.25,(.019,.016,.013)),(.77,(.08,.053,.034))],.77,.49,13,.006)
cer=mat('Fired ivory, iron inclusions',[(.25,(.13,.068,.036)),(.38,(.38,.251,.153)),(.49,(.64,.51,.338)),(.73,(.8,.71,.539))],.03,.36,18,.012)
ivory=mat('Worn glaze on suspended weight',[(.26,(.125,.074,.046)),(.36,(.27,.176,.116)),(.45,(.61,.52,.407)),(.66,(.8,.742,.61))],.05,.34,24,.010)
def finish(o,name,m,c,bev=0,smooth=False):
 o.name=name;move(o,c);o.data.materials.append(m)
 if smooth:
  for p in o.data.polygons:p.use_smooth=True
 if bev:
  mod=o.modifiers.new('Soft machined arris','BEVEL');mod.width=bev;mod.segments=3
  n=o.modifiers.new('Weighted normals','WEIGHTED_NORMAL');n.keep_sharp=True
 return o
def box(name,pt,d,m,c,bev=.02):
 b.ops.mesh.primitive_cube_add(size=1,location=pt);o=b.context.object;o.dimensions=d;b.ops.object.transform_apply(location=False,rotation=False,scale=True);return finish(o,name,m,c,bev)
def cyl(name,pt,r,d,m,c,axis='Y',verts=64,be=.012):
 b.ops.mesh.primitive_cylinder_add(vertices=verts,radius=r,depth=d,location=pt,rotation=(pi/2,0,0) if axis=='Y' else (0,0,0))
 return finish(b.context.object,name,m,c,be,verts>12)
def mesh(name,vs, fs, m,c,bev=0,smooth=False):
 d=b.data.meshes.new(name);d.from_pydata(vs,[],fs);d.update();o=b.data.objects.new(name,d);s.collection.objects.link(o);return finish(o,name,m,c,bev,smooth)
def slab(name,xy,y,d,m,c,bev):
 n=len(xy);vs=[(x,k,z) for k in (y-d/2,y+d/2) for x,z in xy]
 return mesh(name,vs,[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)],m,c,bev)
def wire(name,pts,r,m,c,closed=False):
 d=b.data.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=1;d.bevel_depth=r;d.bevel_resolution=3
 q=d.splines.new('POLY');q.points.add(len(pts)-1)
 for v,p in zip(q.points,pts):v.co=(*p,1)
 q.use_cyclic_u=closed;o=b.data.objects.new(name,d);c.objects.link(o);d.materials.append(m);return o
def bake_outline(cps,res=7):
 coords=[]
 for i in range(len(cps)):
  p0=Vector(cps[i-1]);p1=Vector(cps[i]);p2=Vector(cps[(i+1)%len(cps)]);p3=Vector(cps[(i+2)%len(cps)])
  for j in range(res):
   t=j/res
   coords.append(tuple(.5*(2*p1+(p2-p0)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t)))
 return coords
def inset(poly,pivot,f):
 return [(pivot[0]+f*(x-pivot[0]),pivot[1]+f*(z-pivot[1])) for x,z in poly]
foot=box('Bench foot, stepped casting',(.04,0,.094),(2.40,.82,.188),metal,bench,.064)
box('Lower base flash',(.04,0,.049),(2.48,.89,.09),edge,bench,.027)
box('Ceramic saddle',(.13,.01,.198),(1.62,.54,.14),dark,bench,.027)
for x in (-.98,1.06):
 for y in (-.29,.29):
  cyl('Washer', (x,y,.207),.094,.035,dark,bench,'Z',32,.007)
  cyl('Domed hex foot fastener',(x,y,.245),.066,.067,edge,bench,'Z',6,.008)
poly=bake_outline([(-.58,.24),(-.46,.58),(-.46,1.03),(-.58,1.4),(-.56,1.73),(-.4,2.10),(-.14,2.45),(.21,2.69),(.56,2.82),(.86,2.84),(.78,2.69),(.53,2.49),(.40,2.20),(.31,1.89),(.32,1.59),(.40,1.28),(.50,.93),(.67,.61),(.82,.36),(.77,.25)])
slab('Crescent ceramic spine',poly,0,.35,cer,bench,.038)
# Curved guide was built as swept arc, with a inset dark track and separate bronze lips.
def arc(r0,r1,y,thick,m,name):
 pts=[(-.79+1.88*(1-cos(t*pi/2)),1.24+1.75*sin(t*pi/2)) for t in (k/72 for k in range(73))]
 outside=[];inside=[]
 for i,(x,z) in enumerate(pts):
  pa=Vector(pts[max(i-1,0)]);pb=Vector(pts[min(i+1,72)]);v=(pb-pa).normalized();nx,nz=-v.y,v.x
  outside.append((x+nx*r0,z+nz*r0));inside.append((x+nx*r1,z+nz*r1))
 return slab(name,outside+inside[::-1],y,thick,m,guide,.013)
arc(.105,-.105,-.229,.145,metal,'Guide bow · cast bronze')
arc(.066,-.065,-.312,.022,dark,'Inlaid recessed track')
arc(.103,.077,-.325,.029,edge,'Outer running strip')
arc(-.081,-.105,-.323,.027,edge,'Inner running strip')
slab('Bearing tie arm',bake_outline([(-.76,1.15),(-.51,1.12),(.045,1.27),(.071,1.45),(-.28,1.43),(-.79,1.31)]),-.22,.19,metal,guide,.025)
for t in ([.10,.20,.31,.44,.57,.70,.82,.93]):
 x=-.79+1.88*(1-cos(t*pi/2));z=1.24+1.75*sin(t*pi/2)
 cyl('Track rail rivet',(x,-.337,z),.016,.025,edge,guide,'Y',16,.004)
for ya in (-.22,.22):
 cyl('Axle bush',(.025,ya,1.26),.308,.115,metal,guide);cyl('Recessed bush ring',(.025,ya+(-.069 if ya<0 else .069),1.26),.239,.064,dark,guide)
y=-.376
cyl('Drive disc',(.025,y,1.26),.206,.09,edge,guide);cyl('Six-flat spindle',(.025,-.44,1.26),.118,.105,metal,guide,'Y',6,.017)
for j in range(6):
 a=j*pi/3
 cyl('Bearing rivet',(.025+.263*cos(a),-.287,1.26+.263*sin(a)),.025,.047,edge,guide,'Y',20,.006)
def link(name,x,y,z,rx,rz,tube,rot,m=metal):
 pts=[]
 for j in range(96):
  q=j*pi*2/96;w=rx*cos(q);pts.append((x+w*cos(rot),y+w*sin(rot),z+rz*sin(q)))
 return wire(name,pts,tube,m,chain,True)
eye=(1.10,-.206,2.965)
link('Guide end eye, through bore',*eye,.124,.121,.043,0,edge)
for j in range(4):
 link('Independent chain link %d'%j,1.10,-.214,2.82-j*.129,.054,.086,.021,(-.19 if j%2==0 else 1.37))
ctrl=b.data.objects.new('WEIGHT_CTRL · detached slide',None);mass.objects.link(ctrl);ctrl.empty_display_size=.12
cx=1.11; cy=-.10
profile=[(.207,.69),(.251,.725),(.266,.79),(.245,.95),(.198,1.115),(.156,1.26),(.129,1.37),(.1,1.40)]
N=64
vs=[(cx+r*cos(j*2*pi/N),cy+r*.84*sin(j*2*pi/N),z) for r,z in profile for j in range(N)]
fs=[tuple(reversed(range(N)))]
for i in range(len(profile)-1):
 for j in range(N):fs.append((i*N+j,i*N+(j+1)%N,(i+1)*N+(j+1)%N,(i+1)*N+j))
fs.append(tuple(range((len(profile)-1)*N,len(profile)*N)))
body=mesh('Fine porcelain plummet',vs,fs,ivory,mass,.016,True);body.parent=ctrl
for z,r,d,ma in [(1.407,.122,.076,metal),(1.426,.127,.016,edge),(1.484,.081,.07,edge)]:
 obj=cyl('Independent counterweight collar',(cx,cy,z),r,d,ma,mass,'Z');obj.parent=ctrl
pts=[(cx-.18*cos(j*pi/60),cy,2.14+.163*sin(j*pi/60)) for j in range(44)]
pts=[(cx-.20,cy,2.12)]+pts+[(cx+.151,cy,2.195),(cx+.134,cy,2.113),(cx+.063,cy,2.01),(cx+.015,cy,1.91),(cx,cy,1.48)]
cu=b.data.curves.new('Bent hanger construction','CURVE');cu.dimensions='3D';cu.resolution_u=8;cu.bevel_resolution=4;cu.bevel_depth=.046
sp=cu.splines.new('BEZIER');sp.bezier_points.add(len(pts)-1)
for v,p in zip(sp.bezier_points,pts):v.co=p;v.handle_left_type=v.handle_right_type='AUTO'
hook=b.data.objects.new('Porcelain weight open hanger',cu);mass.objects.link(hook);cu.materials.append(ivory);hook.parent=ctrl
# Markers are not visible in renders.
for name,pt in [('A_fixed_pivot',(.025,-.44,1.26)),('B_fixed_eye',eye),('C_last_link',(1.10,-.214,2.433)),('D_floor',(0,0,0))]:
 e=b.data.objects.new(name,None);chain.objects.link(e);e.location=pt;e.empty_display_size=.09
for f,x,y,z in [(1,0,0,0),(28,0,0,-.08),(54,.52,.04,-.13),(76,.52,.04,-.13),(112,0,0,0)]:
 ctrl.location=(x,y,z);ctrl.keyframe_insert(data_path='location',frame=f)
s.frame_start=1;s.frame_end=112;s.frame_set(1)
def aim(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(name,pt,target,lens):
 b.ops.object.camera_add(location=pt);o=b.context.object;move(o,studio);o.name=name;o.data.lens=lens;aim(o,target);return o
front=cam('A · Source-facing perspective',(3.6,-10.6,4.38),(.21,0,1.51),107)
rear=cam('B · Independent rear three-quarter',(-5.9,8.5,4.59),(.18,0,1.53),99)
def area(name,xyz,w,color,size,t):
 b.ops.object.light_add(type='AREA',location=xyz);o=b.context.object;move(o,studio);o.name=name;o.data.energy=w;o.data.color=color;o.data.shape='DISK';o.data.size=size;aim(o,t)
area('Key — amber bench lamp',(-2.5,-4.2,5.4),480,(1,.75,.46),3,(0,0,1.6))
area('Fill — cold corridor', (3,-2,3.4),280,(.65,.72,1),3.2,(0,0,1.7))
area('Rim — brushed brass grazing',(.8,2,4),555,(1,.53,.3),2.2,(0,0,1.5))
area('Rear inspection fill',(-2,3,2.9),220,(.85,.90,1),3,(0,0,1.5))
s.world=b.data.worlds.new('Studio reflection fill');s.world.use_nodes=True;s.world.node_tree.nodes['Background'].inputs[1].default_value=.21
s.render.engine='CYCLES';s.cycles.samples=64;s.cycles.use_denoising=False
s.render.resolution_x=760;s.render.resolution_y=800;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA'
s.camera=front
# Orient working viewport to the main camera when opened.
for screen in b.data.screens:
 for area in screen.areas:
  if area.type=='VIEW_3D':
   area.spaces.active.region_3d.view_perspective='CAMERA'
b.context.preferences.filepaths.save_version=0
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('thread-gauge.blend'),compress=True)
for name,cam,f in [('source-facing',front,1),('rear-detached',rear,54)]:
 s.camera=cam;s.frame_set(f);s.render.filepath=os.path.abspath(name+'.png');b.ops.render.render(write_still=True)
