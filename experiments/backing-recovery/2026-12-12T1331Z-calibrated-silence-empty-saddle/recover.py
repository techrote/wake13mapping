from PIL import Image,ImageFilter
import numpy as np
import json
S=Image.open('scene.png').convert('RGB'); grip=Image.open('grip.png').convert('RGBA')
D=Image.open('donor.png').convert('RGB').resize((384,256),Image.Resampling.LANCZOS)
alpha=Image.new('L',S.size);alpha.paste(grip.getchannel('A'),(380,550))
core=alpha.point(lambda x:255 if x else 0)
apron=core.filter(ImageFilter.MaxFilter(7))
feather=np.array(apron.filter(ImageFilter.GaussianBlur(1.2)))
feather[np.array(apron)==0]=0
feather[np.array(core)>0]=255
M=Image.fromarray(feather); donor=Image.new('RGB',S.size);donor.paste(D,(290,465))
O=Image.composite(donor,S,M);O.save('bare-grip-cradle.png');M.save('edit-mask.png')
a,b=np.asarray(S),np.asarray(O);delta=np.any(a!=b,axis=2);assert np.count_nonzero(delta[feather==0])==0
replay=O.convert("RGBA");replay.alpha_composite(grip,(380,550))
region=(290,465,674,721); pair=Image.new('RGB',(1152,256))
for pos, im in enumerate([S,O,replay]):pair.paste(im.crop(region),(384*pos,0))
pair.save('contact-review.png')
r=np.array(replay.convert('RGB'));err=np.abs(r.astype('int16')-a.astype('int16'));out=dict(source_size=S.size,donor_size=Image.open('donor.png').size,changed_pixels=int(delta.sum()),outside_changes=int(delta[feather==0].sum()),replay_opaque_exact=bool(np.all(err[np.array(alpha)==255]==0)),replay_patch_MAE=float(err[feather>0].mean()))
open('qc.json','w').write(json.dumps(out,indent=2)+'\n');print(out)
