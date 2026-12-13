import bpy as b,json
from mathutils import Matrix
x=json.load(open('fit.json'));s=b.context.scene
d=b.data.cameras.new('Calibrated screen witness');d.lens=x['focal_mm'];d.sensor_width=x['sensor_width_mm'];d.sensor_fit='HORIZONTAL'
o=b.data.objects.new('03 Limeglass provisional photo fit',d);s.collection.objects.link(o)
m=Matrix(x['orientation']).to_4x4();m.translation=x['location'];o.matrix_world=m
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
s.camera=o;s.render.resolution_x,s.render.resolution_y=x['size']
b.context.view_layer.update()
for p,t in zip(x['landmarks'],x['predicted']):
 uv=world_to_camera_view(s,o,Vector(p));q=(uv.x*1536,(1-uv.y)*1024)
 assert (Vector(q)-Vector(t)).length<.01,(q,t)
s.cycles.samples=20;s.cycles.use_denoising=False
b.ops.wm.save_as_mainfile(filepath='/tmp/lime0053/limeglass-photo-fit.blend',compress=True)
s.render.filepath='/tmp/lime0053/fitted.png';b.ops.render.render(write_still=True)
