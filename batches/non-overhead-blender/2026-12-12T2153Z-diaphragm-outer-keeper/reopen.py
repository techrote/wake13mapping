import bpy,bmesh,json
from pathlib import Path
obs={}
for tag in ('near','far'):
 o=bpy.data.objects['One-piece cast keeper • '+tag]
 bm=bmesh.new();bm.from_mesh(o.data)
 assert all(e.is_manifold for e in bm.edges) and bm.calc_volume()>0
 obs[tag]={'volume_m3':bm.calc_volume(),'closed':True,'vertices':len(bm.verts)}
 bm.free()
assert not list(bpy.data.libraries)
assert bpy.data.objects['Movable key · +Z then −Y']
Path('reopen.json').write_text(json.dumps(obs,indent=2)+'\n')
