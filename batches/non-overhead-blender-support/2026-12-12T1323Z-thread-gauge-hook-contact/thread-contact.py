import bpy,json,os
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view
s=bpy.context.scene
objs=bpy.data.objects
frames=[1,14,28,40,54,76,95,112]
def mesh(o,d):
 e=o.evaluated_get(d); m=e.to_mesh();a=[e.matrix_world@v.co for v in m.vertices];p=[tuple(f.vertices) for f in m.polygons];e.to_mesh_clear();return a,p
def box(a): return [[min(v[i] for v in a) for i in range(3)],[max(v[i] for v in a) for i in range(3)]]
res={}
for f in frames:
 s.frame_set(f);d=bpy.context.evaluated_depsgraph_get()
 av,ap=mesh(objs['Independent chain link 3'],d);bv,bp=mesh(objs['Porcelain weight open hanger'],d)
 ov=BVHTree.FromPolygons(av,ap).overlap(BVHTree.FromPolygons(bv,bp))
 ar,br=box(av),box(bv)
 gap=[max(0,br[0][i]-ar[1][i],ar[0][i]-br[1][i]) for i in range(3)]
 res[f]=dict(link_bbox=ar,hook_bbox=br,surface_overlap_pairs=len(ov),bbox_axis_gaps=gap)
open('/tmp/mesh1328/thread.json','w').write(json.dumps(res,indent=2)+'\n')
