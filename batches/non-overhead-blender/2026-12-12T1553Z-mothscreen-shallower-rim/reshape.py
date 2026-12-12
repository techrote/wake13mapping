import bpy as b,bmesh,json,os
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=b.context.scene; M=b.data.objects; o=M['Independent ceramic bobbin']; seat=o.matrix_world.copy()
objs=[q for q in s.objects if q.type=='MESH' and q!=o]
coords=[v.co.copy() for v in o.data.vertices]
def form(f):
 for v,p in zip(o.data.vertices,coords):
  v.co=(p.x,p.y,p.z*(f if p.z>0 else 1.0))
 o.data.update();b.context.view_layer.update()
def render(name,res,cam):
 s.camera=cam;s.render.resolution_x,s.render.resolution_y=res;s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
s.cycles.samples=10;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=5
camera=s.camera; matrix=camera.matrix_world.copy()
mode=os.getenv('MOTH_SELECTED','')
if not mode:
 for q in objs:q.hide_render=True
 camera.location=(.011,-.47,.10); camera.rotation_euler=(o.location-camera.location).to_track_quat('-Z','Y').to_euler()
 for i,v in enumerate([1.0,.85,.73,.62]):
  form(v);render('profile-'+str(i),(512,320),camera)
else:
 f=float(mode);form(f)
 def tree(raw):
  e=raw.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();t=BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[tuple(p.vertices) for p in m.polygons]);e.to_mesh_clear();return t
 fixed=[(q.name,tree(q)) for q in objs]
 sweep=[]
 for k in range(13):
  o.location.z=seat.translation.z+k*.005;b.context.view_layer.update();t=tree(o)
  sweep.append({n:len(t.overlap(q)) for n,q in fixed if t.overlap(q)})
 o.matrix_world=seat;b.context.view_layer.update()
 bm=bmesh.new();bm.from_mesh(o.data);closed=all(e.is_manifold for e in bm.edges);bm.free()
 assert closed and not any(sweep)
 assert all(v.co.x==p.x and v.co.y==p.y and (v.co.z==p.z if p.z<=0 else True) for v,p in zip(o.data.vertices,coords))
 s.render.resolution_x=650;s.render.resolution_y=410;s.cycles.samples=16
 b.ops.wm.save_as_mainfile(filepath=str(Path('mothscreen-shallower-rim.blend').absolute()),compress=True)
 render('rim-seated',(650,410),camera);o.location.z=seat.translation.z+.052
 render('rim-lifted',(650,410),M['B • separate construction'])
 Path('rim-qc.json').write_text(json.dumps(dict(scale_above_spindle=f,unchanged_pivot_m=list(seat.translation),exact_axial_and_depth_coordinates=True,exact_lower_half=True,closed=closed,sweep=sweep,sweep_step_m=.005,fixed_objects=len(fixed),object_count=len(s.objects),external_libraries=len(b.data.libraries)),indent=2)+'\n')
