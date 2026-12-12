import bpy as b, bmesh, hashlib, json
from pathlib import Path
from mathutils import Vector
from mathutils.bvhtree import BVHTree
raw=Path('source.blend').read_bytes()
assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()=='ff338fad01dfcf4045b933deb4df160f926b8298'
s=b.context.scene
h=b.data.objects['Movable key · +Z then −Y']
cast=b.data.objects['Closed crescent casting']
plate=b.data.objects['Fixed patinated mounting plate']
old=[b.data.objects[f'{label} {v}'] for v in (-1,1) for label in ('Independent fixed ledge','Raised outward retaining nose')]
def target(o, p):o.rotation_euler=(Vector(p)-o.location).to_track_quat('-Z','Y').to_euler()
D=b.data.cameras.new('Near keeper profile'); C=b.data.objects.new(D.name,D);s.collection.objects.link(C)
C.location=(1.16,-.72,.41);target(C,(.045,-.027,.162));D.lens=56
front=s.camera
s.render.resolution_x=720;s.render.resolution_y=540;s.render.resolution_percentage=100
s.cycles.samples=28;s.cycles.use_denoising=False;s.render.film_transparent=True;s.render.image_settings.color_mode='RGBA';s.render.threads_mode='FIXED';s.render.threads=5
def shot(n,c):
 s.camera=c;s.render.filepath=str(Path(n+'.png').resolve());b.ops.render.render(write_still=True)
# Full contact slot remains open at the back. One closed solid per side, minus the old visible split.
poly=[(-.076,.045),(-.002,.045),(-.002,.073),(-.0535,.073),(-.0535,.1115),(-.0745,.1115),(-.0745,.073),(-.076,.073)]
def build_keeper(center, n, mat):
 k=len(poly)
 pts=[(center+dx,y,z) for dx in (-.0165,.0165) for y,z in poly]
 faces=[tuple(range(k-1,-1,-1)),tuple(range(k,k*2))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]
 me=b.data.meshes.new(n);me.from_pydata(pts,[],faces);me.update()
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));assert all(e.is_manifold for e in bm.edges);bm.to_mesh(me);bm.free()
 ob=b.data.objects.new(n,me);s.collection.objects.link(ob);me.materials.append(mat)
 bevel=ob.modifiers.new('Rounded cast shoe edges','BEVEL');bevel.width=.0026;bevel.segments=4
 ob.modifiers.new('Weighted crests','WEIGHTED_NORMAL')
 return ob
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
before=report(old)
shot('prior-profile',C)
delta={} 
# Front forging face only. Original front side is at edge records 0/1 of each quad ring.
inv=cast.matrix_world.inverted()
for i,v in enumerate(cast.data.vertices):
 if i%4 not in (0,1):continue
 q=cast.matrix_world@v.co
 mm=6.5+1.5*(1-abs(q.x-.123)/.143)
 q.y-=mm/1000
 v.co=inv@q
 delta[i]=mm
cast.data.update()
new=[build_keeper(x,n,old[0].data.materials[0]) for x,n in ((.013,'One-piece cast keeper • far'),(.233,'One-piece cast keeper • near'))]
for o in old:b.data.objects.remove(o,do_unlink=True)
after=report(new)
assert not after['seated_overlap'] and after['pull_80mm_1mm_step_failed_indices'] and not after['lift46_then_pull80_1mm_step_failed_indices'],after
s.camera=front
b.ops.wm.save_as_mainfile(filepath=str(Path('diaphragm-profile-refit.blend').resolve()),compress=True)
shot('profile-refit',C); shot('seated-refit',front)
h.location.z+=.046;h.location.y-=.080
shot('raised-refit',C)
out={'before':before,'after':after,'front_depth_added_mm':[min(delta.values()),max(delta.values())],'retaining_shoe_nominal_width_mm':33,'retaining_shoe_count':2,'keeper_interval_sample_metres':.001,'hidden_dimensions':'authored hypothesis','near_camera_world_m':list(C.location),'near_camera_focal_length_mm':D.lens}
Path('qc.json').write_text(json.dumps(out,indent=2)+'\n')
