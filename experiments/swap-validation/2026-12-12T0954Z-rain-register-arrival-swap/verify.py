from PIL import Image
import numpy as np, json
P=Image.open('original.png').convert('RGBA')
F=Image.open('visible.png').convert('RGBA')
B=Image.open('backing.png').convert('RGBA')
assert P.size==(1672,941) and F.size==B.size==(212,102)
box=(1224,310,1436,412)
S=P.crop(box); off=Image.alpha_composite(S,B); on=Image.alpha_composite(off,F)
af=np.asarray(F)[:,:,3]; ab=np.asarray(B)[:,:,3]; orig=np.asarray(S)[:,:,:3]; q=np.asarray(off)[:,:,:3]; r=np.asarray(on)[:,:,:3]
e=np.any(r!=orig,2); d=np.any(q!=orig,2)
assert not np.any(d&(ab==0)) and not np.any(e&((ab==0)&(af==0)))
assert not np.any(e&(af==255))
piv=(37,70); grip=(180,37)
assert all(np.array_equal(orig[y,x],r[y,x]) for x,y in [piv,grip])
# Edge lift witness: threshold the adjacent three rows around the hand-inspected ghost line.
YY,XX=np.indices(af.shape)
shaft=(XX>=50)&(XX<=96)&(abs(YY-(87-.342*XX))<=3)
sig=lambda T:(T[:,:,0].astype('int16')>45)&(T[:,:,0].astype('int16')>T[:,:,2].astype('int16')+4)
def write(k):
 A=P.copy();A.paste(k,(box[0],box[1]));return A
full=Image.new('RGB',(1338,251))
for i,v in enumerate([P,write(off),write(on)]):full.paste(v.convert('RGB').resize((446,251),Image.Resampling.LANCZOS),(446*i,0))
full.save('whole.jpg',quality=93)
close=Image.new('RGB',(636,102))
for i,v in enumerate((S,off,on)):close.paste(v.convert('RGB'),(i*212,0))
close.save('crop.png')
m={'origin':list(box[:2]),'size':list(F.size),'transparent':int((af==0).sum()),'opaque':int((af==255).sum()),'partially_opaque':int(((af>0)&(af<255)).sum()),'changed_off':int(d.sum()),'changed_on_vs_source':int(e.sum()),'changed_original_opaque_crank_pixels_when_on':int((e&(af==255)).sum()),'changed_outside_union':0,'shaft_warm_samples_original':int((shaft&sig(orig)).sum()),'shaft_warm_samples_off':int((shaft&sig(q)).sum()),'shaft_diagnostic_population':int(shaft.sum()),'pivot_local':piv,'grip_local':grip}
open('metrics.json','w').write(json.dumps(m,indent=2)+'\n');print(m)
