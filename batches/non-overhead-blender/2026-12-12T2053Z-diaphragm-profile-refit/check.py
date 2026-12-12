import bpy as b, bmesh
from pathlib import Path
import json
s=b.context.scene
assert not len(b.data.libraries)
assert all(im.source != "FILE" or im.packed_file for im in b.data.images)
h=b.data.objects['Movable key · +Z then −Y']
assert len(h.children) == 5
assert abs(h.location.z-.113)<1e-6 and abs(h.location.y+.025)<1e-6
assert s.camera.name.startswith('A •')
out={}
for name in ['One-piece cast keeper • far','One-piece cast keeper • near','Closed crescent casting']:
 o=b.data.objects[name];bm=bmesh.new();bm.from_mesh(o.data)
 assert all(e.is_manifold for e in bm.edges) and bm.calc_volume(signed=True)>0
 out[name]={'faces':len(bm.faces),'volume_m3':bm.calc_volume(signed=True)};bm.free()
Path('reopen.json').write_text(json.dumps({'blender':b.app.version_string,'objects':len(s.objects),'linked_libraries':len(b.data.libraries),'parts':out,'key_children':len(h.children)},indent=2)+'\n')
