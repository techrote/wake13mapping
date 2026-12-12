import bpy as b, bmesh, hashlib, json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
raw=Path('source.blend').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='6c86cbe6a393d7168acb7ad917725c5715b80424'
s=b.context.scene
h=b.data.objects['Movable key · +Z then −Y']
plate=b.data.objects['Fixed patinated mounting plate']
shoes=[b.data.objects['One-piece cast keeper • far'],b.data.objects['One-piece cast keeper • near']]
C=b.data.objects['Near keeper profile']
front=s.camera
s.cycles.samples=24;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6;s.render.film_transparent=True
def shot(n,c):
 s.camera=c;s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
def geom(o):
 d=o.evaluated_get(b.context.evaluated_depsgraph_get());m=d.to_mesh();m.calc_loop_triangles()
 v=[d.matrix_world@v.co for v in m.vertices];faces=[tuple(t.vertices) for t in m.loop_triangles];d.to_mesh_clear();return v,faces
def tree(v,faces,delta=(0,0,0)):
 return BVHTree.FromPolygons([vv+Vector(delta) for vv in v],faces,all_triangles=True)
def report(fixed):
 b.context.view_layer.update()
 fv=[(o.name,tree(*geom(o))) for o in fixed+[plate]]
 mv=[(o.name,geom(o)) for o in h.children if o.type=='MESH']
 def probe(ds):
  fails=[]
  for i,d in enumerate(ds):
   for n,g in mv:
    t=tree(*g,delta=d)
    for q,f in fv:
     if t.overlap(f):fails.append((i,n,q))
  return sorted(set(q[0] for q in fails))
 return {
  'seated_overlap':probe([(0,0,0)]),
  'pull_80mm_1mm_step_failed_indices':probe([(0,-j*.001,0) for j in range(81)]),
  'lift46_then_pull80_1mm_step_failed_indices':probe([(0,0,j*.001) for j in range(47)]+[(0,-j*.001,.046) for j in range(1,81)])
 }

before=report(shoes)
shot('prior-profile',C)
changes=[]
for o,sign in zip(shoes,(-1,1)):
 inv=o.matrix_world.inverted(); original=[o.matrix_world@v.co for v in o.data.vertices]; vals=[q.x for q in original]
 edge=min(vals) if sign<0 else max(vals)
 delta=0
 for v,q in zip(o.data.vertices,original):
  if abs(q.x-edge)>0.00001:continue
  q.x+=sign*.005
  if q.z>.10:q.z+=.004
  v.co=inv@q
  delta+=1
 o.data.update()
 changes.append({'mesh':o.name,'outer_face_vertices':delta,'width_mm_before':round((max(vals)-min(vals))*1000,3),'width_mm_after':round((max(vals)-min(vals))*1000+5,3),'outboard_crown_added_mm':4,'inner_facing_vertices_unchanged':len(original)-delta})
 bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges) and bm.calc_volume()>0;bm.free()
after=report(shoes)
assert after==before and not after['seated_overlap'] and not after['lift46_then_pull80_1mm_step_failed_indices'] and len(after['pull_80mm_1mm_step_failed_indices'])==66,(before,after)
s.camera=front
b.ops.wm.save_as_mainfile(filepath=str(Path('diaphragm-outer-keeper.blend').resolve()),compress=True)
shot('outer-profile',C)
shot('outer-front',front)
h.location.z+=.046;h.location.y-=.080
shot('outer-raised',C)
Path('qc.json').write_text(json.dumps({'before':before,'after':after,'changes':changes,'move':'1 mm discrete evaluated mesh vs fixed shoes/plate only','source_blob':'6c86cbe6a393d7168acb7ad917725c5715b80424'},indent=2)+'\n')

