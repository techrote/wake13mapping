import bpy as b,bmesh,json
from mathutils.bvhtree import BVHTree
from pathlib import Path
s=b.context.scene;O=b.data.objects
arms=[O['Saddle lip -1'],O['Saddle lip 1']]
ceramic=O['Independent ceramic bobbin']; base=ceramic.matrix_world.copy()
camera=s.camera;orig=camera.matrix_world.copy()
fixed={o.name:o.matrix_world.copy() for o in s.objects}
scene_mesh=[o for o in s.objects if o.type=='MESH'];vis={o.name:o.hide_render for o in scene_mesh}
pairs=[-.0063,.0027];records=[]
for o,dx in zip(arms,pairs):
 V=[v.co.copy() for v in o.data.vertices];mx=max(v.z for v in V)
 for i,v in enumerate(o.data.vertices):
  t=max(0,min(1,(v.co.z-.045)/(mx-.045)))
  v.co.x+=dx*t*t*(3-2*t)
 o.data.update()
 assert all(v.co==p for v,p in zip(o.data.vertices,V) if p.z<=.045)
 bm=bmesh.new();bm.from_mesh(o.data);assert all(e.is_manifold for e in bm.edges);bm.free()
 records.append(dict(name=o.name,widen_m=dx,max_local_height_m=mx))
b.context.view_layer.update()
assert all(O[k].matrix_world==v for k,v in fixed.items())
def T(e):
 e=e.evaluated_get(b.context.evaluated_depsgraph_get());m=e.to_mesh();q=BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[tuple(p.vertices) for p in m.polygons]);e.to_mesh_clear();return q
targets=[(o.name,T(o)) for o in scene_mesh if o!=ceramic]
sweep=[]
for i in range(13):
 ceramic.location.z=base.translation.z+i*.005;b.context.view_layer.update();A=T(ceramic)
 sweep.append(sorted(n for n,B in targets if A.overlap(B)))
ceramic.matrix_world=base;b.context.view_layer.update()
s.render.resolution_x=650;s.render.resolution_y=410;s.render.film_transparent=True;s.cycles.samples=16;s.cycles.use_denoising=False
s.render.threads_mode='FIXED';s.render.threads=5
assert not any(sweep)
b.ops.wm.save_as_mainfile(filepath=str(Path('mothscreen-lip-width.blend').absolute()),compress=True)
def shot(name):
 s.render.filepath=str(Path(name+'.png').absolute());b.ops.render.render(write_still=True)
shot('seated')
s.camera=O['B • separate construction'];ceramic.location.z=base.translation.z+.052;shot('lifted')
ceramic.matrix_world=base;s.camera=camera;camera.location=(.011,-.47,.10);camera.rotation_euler=(ceramic.location-camera.location).to_track_quat('-Z','Y').to_euler()
s.render.resolution_x=512;s.render.resolution_y=320;s.cycles.samples=12
for key,name in [('bobbin',ceramic.name),('left',arms[0].name),('right',arms[1].name)]:
 for m in scene_mesh:m.hide_render=m.name!=name
 shot('0-'+key)
Path('camera.json').write_text(json.dumps([[.011,.1]]))
Path('geometry.json').write_text(json.dumps(dict(unchanged_transforms=len(fixed),only_lips_changed=True,cutoff_local_z_m=.045,samples=13,step_m=.005,intersections=sweep,lips=records),indent=2)+'\n')
