import bpy as b, json
from pathlib import Path
s=b.context.scene
bob=b.data.objects['Independent ceramic bobbin']
cam=b.data.objects['A • plate-facing']
cam.location=(.011,-.47,.10);cam.rotation_euler=(bob.location-cam.location).to_track_quat("-Z","Y").to_euler()
# Keep the donor orientation and focal length, matching the artist's orthographic fit family.
s.camera=cam
s.render.engine='CYCLES';s.cycles.samples=64;s.cycles.seed=41;s.cycles.use_denoising=False
s.cycles.use_adaptive_sampling=False;s.cycles.max_bounces=1;s.cycles.diffuse_bounces=0
s.render.resolution_x=512;s.render.resolution_y=320;s.render.resolution_percentage=100
s.render.film_transparent=True;s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16';s.render.image_settings.color_mode='RGBA';s.view_settings.view_transform='Raw'
mat=b.data.materials.new('Neutral direct-light measurement')
mat.use_nodes=True
nt=mat.node_tree
out=next(x for x in nt.nodes if x.type=='OUTPUT_MATERIAL')
matte=nt.nodes.new('ShaderNodeBsdfDiffuse');matte.inputs['Color'].default_value=(.29,.29,.29,1)
nt.links.new(matte.outputs[0],out.inputs[0]);s.view_layers[0].material_override=mat
lamps=[x for x in s.objects if x.type=='LIGHT']
def shot(n):
 s.render.filepath=str(Path(n+'.png').absolute());b.ops.render.render(write_still=True)
for o in lamps:o.hide_render=True
fixed=[x for x in s.objects if x.type=='MESH' and x!=bob]
visibility=[x.hide_render for x in fixed]
for x in fixed:x.hide_render=True
bob.hide_render=False
shot('isolated')
for x,h in zip(fixed,visibility):x.hide_render=h
bob.visible_camera=False;bob.visible_diffuse=False;bob.visible_glossy=False;bob.visible_transmission=False;bob.visible_volume_scatter=False;bob.visible_shadow=True
for i,o in enumerate(lamps):
 o.hide_render=False
 bob.hide_render=False;shot(f'{i}-on')
 bob.hide_render=True;shot(f'{i}-off')
 o.hide_render=True
Path('inputs.json').write_text(json.dumps({'camera':{'name':cam.name,'location':list(cam.location),'rotation':list(cam.rotation_euler),'lens':cam.data.lens,'ortho_scale':cam.data.ortho_scale,'type':cam.data.type},'lights':[{'name':o.name,'location':list(o.location),'energy':o.data.energy} for o in lamps]},indent=2)+'\n')
