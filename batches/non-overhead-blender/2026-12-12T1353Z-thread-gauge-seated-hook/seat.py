import bpy as b,json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene; M=b.data.objects;s.frame_set(1)
def pts(o):
 d=b.context.evaluated_depsgraph_get();e=o.evaluated_get(d);m=e.to_mesh()
 v=[e.matrix_world@x.co for x in m.vertices];p=[tuple(x.vertices) for x in m.polygons];e.to_mesh_clear();return v,p
lv,lp=pts(M['Independent chain link 3']);hv,hp=pts(M['Porcelain weight open hanger']);L=BVHTree.FromPolygons(lv,lp)
def test(d):
 h=[v+d for v in hv];H=BVHTree.FromPolygons(h,hp)
 minimum=min(min(L.find_nearest(v)[3] for v in h),min(H.find_nearest(v)[3] for v in lv))
 return dict(offset=list(d),sampled_min_vertex_surface=minimum,face_pairs=len(L.overlap(H)))
base=test(Vector())
results=[test(Vector((x*.005,y*.005,z*.005))) for x in range(-3,4) for y in range(-4,5) for z in range(-5,9)]
clear=[r for r in results if not r['face_pairs']]
# Choose smallest translation in a close, but still visibly distinct tolerance band.
use=[r for r in clear if .0003<=r['sampled_min_vertex_surface']<=.002]
best=min(use,key=lambda r:sum(c*c for c in r['offset'])) if use else min(clear,key=lambda r:r['sampled_min_vertex_surface'])
off=Vector(best['offset'])
root=M['WEIGHT_CTRL · detached slide']; watched={o.name:o.matrix_world.copy() for o in s.objects if o!=root and o not in root.children_recursive}
root.delta_location+=off;b.context.view_layer.update()
fixed=max((abs(o.matrix_world[i][j]-watched[o.name][i][j]) for o in s.objects if o.name in watched for i in range(4) for j in range(4)),default=0)
def corrected():
 a,p=pts(M['Independent chain link 3']);c,q=pts(M['Porcelain weight open hanger'])
 A=BVHTree.FromPolygons(a,p);B=BVHTree.FromPolygons(c,q)
 return dict(min_sample=min(min(A.find_nearest(v)[3] for v in c),min(B.find_nearest(v)[3] for v in a)),overlap=len(A.overlap(B)))
frames={}
for f in range(1,113):
 s.frame_set(f);frames[f]=corrected()
s.frame_set(1)
rejected=sum(x['overlap']>0 for x in frames.values())
out=dict(baseline=base,chosen=best,test_count=len(results),frames_with_overlap=rejected,fixed_matrix_delta=fixed,frames=frames)
Path('seat.json').write_text(json.dumps(out,indent=2)+'\n');print(base,best,rejected,fixed)
if rejected or best['sampled_min_vertex_surface']>=base['sampled_min_vertex_surface'] or fixed!=0: raise RuntimeError('not admitted')
b.ops.wm.save_as_mainfile(filepath=str(Path('thread-gauge-seated.blend').resolve()))
cams=[o for o in s.objects if o.type=='CAMERA']
s.render.film_transparent=True;s.render.resolution_percentage=50;s.cycles.samples=16
for i,cam in enumerate(cams[:2]):
 s.frame_set(1 if i==0 else 54);s.camera=cam;s.render.filepath=str(Path(f'seat-{i}.png').resolve());b.ops.render.render(write_still=True)
