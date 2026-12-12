import bpy, json
from mathutils import Vector
from mathutils.bvhtree import BVHTree
s=bpy.context.scene
ctl=bpy.data.objects['WEIGHT_CTRL · detached slide']
names=('A_fixed_pivot','B_fixed_eye','C_last_link','D_floor')
assert not bpy.data.libraries and not any(im.source=='FILE' and not im.packed_file for im in bpy.data.images)
def sample(z,x):
 g=bpy.context.evaluated_depsgraph_get()
 for o in s.objects:
  if o.type not in {'MESH','CURVE'}: continue
  ev=o.evaluated_get(g); me=ev.to_mesh()
  tree=BVHTree.FromPolygons([ev.matrix_world @ v.co for v in me.vertices],[list(f.vertices) for f in me.polygons])
  ev.to_mesh_clear()
  if tree.ray_cast(Vector((x,-3,z)),Vector((0,1,0)),6)[0] is not None:return True
 return False
s.frame_set(1); baseline=[bpy.data.objects[n].matrix_world.translation.copy() for n in names]
assert not sample(2.962,1.142) and not sample(2.113,1.09)
assert sample(2.965,1.224) and sample(2.12,.92)
m=0
for f in range(1,113):
 s.frame_set(f)
 m=max(m,max((bpy.data.objects[n].matrix_world.translation-co).length for n,co in zip(names,baseline)))
assert m==0
s.frame_set(54)
assert ctl.location.length>.52
assert len(ctl.children)==5
print(json.dumps(dict(objects=len(s.objects),meshes=sum(o.type=='MESH' for o in s.objects),curves=sum(o.type=='CURVE' for o in s.objects),world_anchor_max_drift=m,frames=112,detached=list(ctl.location),bores_clear=2,blocked_controls=2,external_images=0)))
