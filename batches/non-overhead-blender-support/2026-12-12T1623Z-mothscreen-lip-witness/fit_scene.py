import bpy as b,json
from pathlib import Path
s=b.context.scene; c=s.camera; O=b.data.objects
M=[o for o in s.objects if o.type=='MESH']; o=O['Independent ceramic bobbin']
s.render.resolution_x=512;s.render.resolution_y=320;s.render.threads_mode='FIXED';s.render.threads=5;s.cycles.samples=12;s.cycles.use_denoising=False;s.render.film_transparent=True
cams=[(.011,.10),(.011,.16),(.011,.22),(-.025,.10),(.033,.10)]
for i,(x,z) in enumerate(cams):
 c.location=(x,-.47,z);c.rotation_euler=(o.location-c.location).to_track_quat('-Z','Y').to_euler()
 for k,n in [('bobbin',o.name),('left','Saddle lip -1'),('right','Saddle lip 1')]:
  for m in M:m.hide_render=m.name!=n
  s.render.filepath=str(Path(f'{i}-{k}.png').absolute());b.ops.render.render(write_still=True)
Path('camera.json').write_text(json.dumps(cams))
