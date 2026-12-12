import bpy as b,bmesh,math,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
b.ops.wm.read_factory_settings(use_empty=True)
s=b.context.scene
def mat(name,base,rough,metal,var):
 m=b.data.materials.new(name);m.diffuse_color=(*base,1);m.use_nodes=True;n=m.node_tree.nodes;l=m.node_tree.links;p=n.get('Principled BSDF');p.inputs['Metallic'].default_value=metal;p.inputs['Roughness'].default_value=rough
 tex=n.new('ShaderNodeTexNoise');tex.inputs['Scale'].default_value=38;tex.inputs['Detail'].default_value=3
 ramp=n.new('ShaderNodeValToRGB');ramp.color_ramp.elements[0].color=tuple(c*(1-var) for c in base)+(1,);ramp.color_ramp.elements[1].color=tuple(min(1,c*(1+var)) for c in base)+(1,); l.new(tex.outputs['Fac'],ramp.inputs[0]);l.new(ramp.outputs['Color'],p.inputs['Base Color'])
 bump=n.new('ShaderNodeBump');bump.inputs['Strength'].default_value=.1;bump.inputs['Distance'].default_value=.00045;l.new(tex.outputs['Fac'],bump.inputs['Height']);l.new(bump.outputs[0],p.inputs['Normal'])
 return m
iv=mat('Glazed honey-ivory porcelain',(.78,.53,.29),.24,.08,.15);br=mat('Burnished aged bronze',(.33,.145,.049),.33,.72,.42);da=mat('Darkened spindle pins',(.095,.059,.029),.43,.67,.35)
def mesh(n,vs,fs,ma):
 m=b.data.meshes.new(n);m.from_pydata(vs,[],fs);m.update();o=b.data.objects.new(n,m);s.collection.objects.link(o);m.materials.append(ma)
 bm=bmesh.new();bm.from_mesh(m);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(e.is_manifold for e in bm.edges);bm.to_mesh(m);bm.free();return o
profile=[(-.051,.034),(-.051,.040),(-.048,.044),(-.043,.045),(-.038,.042),(-.033,.035),(-.027,.032),(.027,.032),(.033,.035),(.038,.042),(.043,.045),(.048,.044),(.051,.040),(.051,.034)]
z0=.078; N=96
v=[(x,r*math.cos(i*math.tau/N),z0+r*math.sin(i*math.tau/N)) for x,r in profile for i in range(N)]
f=[tuple(reversed(range(N))),tuple((len(profile)-1)*N+i for i in range(N))]+[(j*N+i,j*N+(i+1)%N,(j+1)*N+(i+1)%N,(j+1)*N+i) for j in range(len(profile)-1) for i in range(N)]
o=mesh('Independent ceramic bobbin',v,f,iv); b.context.view_layer.objects.active=o
for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
# A recessed socket, not an invented open through-hole.
b.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=(0,-.035,z0+.005));c=b.context.object;c.scale=(.022,.018,.011)
b.context.view_layer.objects.active=o;mod=o.modifiers.new('Blind front oval socket','BOOLEAN');mod.operation='DIFFERENCE';mod.solver='EXACT';mod.object=c;b.ops.object.modifier_apply(modifier=mod.name);b.data.objects.remove(c,do_unlink=True)
o.data.materials.append(da)
for f in o.data.polygons:
 if abs(f.center.x)<.022 and -.026<f.center.y<-.015 and abs(f.center.z-z0-.005)<.012:
  f.material_index=1
# Set the movable mesh origin at the spindle axis, not at the worktop.
for v in o.data.vertices:v.co.z-=z0
o.location.z=z0
for name,p in [('Pickup axis',(0,0,z0)),('Left saddle seat',(-.052,0,.039)),('Right saddle seat',(.052,0,.039))]:
 e=b.data.objects.new(name,None);s.collection.objects.link(e);e.location=p;e.empty_display_size=.009
def box(n,p,dim,ma,r):
 b.ops.mesh.primitive_cube_add(size=1,location=p);q=b.context.object;q.name=n;q.dimensions=dim;b.ops.object.transform_apply(location=False,rotation=False,scale=True);q.data.materials.append(ma);be=q.modifiers.new('Rounded edges','BEVEL');be.width=r;be.segments=3;q.modifiers.new('Panel normals','WEIGHTED_NORMAL');return q
box('Separate bronze saddle foot',(0,0,.013),(.174,.089,.026),br,.007)
def plate(sign):
 pr=[(.037,.027),(.046,.031),(.051,.041),(.052,.062),(.056,.079),(.064,.086),(.072,.083),(.081,.068),(.088,.034),(.093,.024)]
 pr=[(x*sign,z) for x,z in pr];N=len(pr)
 vs=[(x,y,z) for y in [-.028,.028] for x,z in pr]
 fs=[tuple(reversed(range(N))),tuple(range(N,2*N))]+[(j,(j+1)%N,(j+1)%N+N,j+N) for j in range(N)]
 q=mesh('Saddle lip '+str(sign),vs,fs,br);be=q.modifiers.new('Cast edge rounding','BEVEL');be.width=.004;be.segments=3;q.modifiers.new('Panel normals','WEIGHTED_NORMAL');return q
arms=[plate(-1),plate(1)]
for x in [-.075,.075]:
 for y in [-.032,.032]:
  b.ops.mesh.primitive_cylinder_add(vertices=24,radius=.004,depth=.003,location=(x,y,.025)); f=b.context.object;f.name='Removable saddle pin';f.data.materials.append(da)
def camera(name,p,t,lens):
 d=b.data.cameras.new(name);o=b.data.objects.new(name,d);s.collection.objects.link(o);o.location=p;o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler();d.lens=lens;return o
a=camera('A • plate-facing',(.015,-.48,.26),(0,0,.06),74); rev=camera('B • separate construction',(.26,.42,.27),(0,0,.087),49)
for name,loc,color,w,size in [('Amber worklamp',(.12,-.19,.31),(1,.65,.36),5,.18),('Cool porthole',(-.14,.13,.23),(.60,.76,1),2.6,.15),('Gallery fill',(-.14,-.16,.13),(1,.88,.7),.7,.13)]:
 q=b.data.lights.new(name,'AREA');q.color=color;q.energy=w;q.shape='DISK';q.size=size;l=b.data.objects.new(name,q);s.collection.objects.link(l);l.location=loc;l.rotation_euler=(Vector((0,0,.05))-l.location).to_track_quat('-Z','Y').to_euler()
def tree(e):
 e=e.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();q=BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[tuple(p.vertices) for p in m.polygons]);e.to_mesh_clear();return q
def check(dz):
 o.location.z=z0+dz;b.context.view_layer.update();T=tree(o);return {q.name:len(T.overlap(tree(q))) for q in [*arms,b.data.objects['Separate bronze saddle foot']]}
touch=[check(k*.0005) for k in range(11)]; k=next(k for k,row in enumerate(touch) if not any(row.values())); seated_z=z0+k*.0005; checks=[check(k*.0005+i*.005) for i in range(13)];o.location.z=seated_z; b.data.objects['Pickup axis'].location.z=seated_z
bm=bmesh.new();bm.from_mesh(o.data);closed=all(e.is_manifold for e in bm.edges);bm.free()
s.render.engine='CYCLES';s.cycles.samples=32;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.resolution_x=650;s.render.resolution_y=410;s.render.resolution_percentage=100;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.camera=a
b.ops.wm.save_as_mainfile(filepath=str(Path('mothscreen-bobbin.blend').absolute()),compress=True)
for name,cam,z in [('seated',a,seated_z),('lifted-reverse',rev,seated_z+.052)]:
 o.location.z=z;s.camera=cam;s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
Path('qc.json').write_text(json.dumps(dict(bobbin_closed=closed,geom_width_m=.102,pickup_axis=[0,0,seated_z],vertical_seating_adjustment_m=seated_z-z0,failed_initial_interference=touch[0],sampled_lift_m=.06,pin_count=4,lift_overlaps=checks,objects=len(s.objects),external_libraries=len(b.data.libraries)),indent=2)+'\n')
