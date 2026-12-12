import bpy as b
from mathutils import Vector
from pathlib import Path
s=b.context.scene
for o in s.objects:
 if o.type=='MESH' and o.name!='Independent ceramic bobbin':o.hide_render=True
c=s.camera;o=b.data.objects['Independent ceramic bobbin']
s.render.resolution_x=512;s.render.resolution_y=320;s.render.threads_mode='FIXED';s.render.threads=5;s.cycles.samples=18;s.render.film_transparent=True
for j,z in enumerate([.10,.16,.22,.28]):
 c.location=(.011,-.47,z);c.rotation_euler=(o.location-c.location).to_track_quat('-Z','Y').to_euler();s.render.filepath=str(Path(f'pitch-{j}.png').absolute());b.ops.render.render(write_still=True)
