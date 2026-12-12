import bpy as b,json
from pathlib import Path
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view
s=b.context.scene; M=b.data.objects;s.frame_set(1)
s.camera=next(o for o in s.objects if o.type=='CAMERA')
link=M['Independent chain link 3']; weight=M['Porcelain weight open hanger']
s.render.film_transparent=True;s.render.resolution_percentage=75;s.cycles.samples=48;s.cycles.use_denoising=False;s.render.threads_mode='FIXED';s.render.threads=6
w=int(s.render.resolution_x*.75);h=int(s.render.resolution_y*.75)
q=[world_to_camera_view(s,s.camera,weight.matrix_world@Vector(v)) for v in weight.bound_box]
box=[max(0,int(min(x.x for x in q)*w)),max(0,int((1-max(x.y for x in q))*h)),min(w,int(max(x.x for x in q)*w)+1),min(h,int((1-min(x.y for x in q))*h)+1)]
for sh in [False,True]:
 link.visible_shadow=sh
 s.render.filepath=str(Path(('with' if sh else 'without')+'.png').resolve());b.ops.render.render(write_still=True)
Path('camera.json').write_text(json.dumps(dict(camera=s.camera.name,size=[w,h],hanger_box=box,frame=1,changing_only_shadow_visibility=link.name)))
