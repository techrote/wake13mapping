from PIL import Image
from scipy.ndimage import label
import numpy as np,json,sys
src=Image.open('reference.png').convert('RGB')
d=Image.open(sys.argv[1]);assert d.mode=='RGBA' and src.size==(182,95)
a=np.asarray(d).copy();a[a[:,:,3]<24]=0
clip=Image.fromarray(a);box=clip.getbbox()
# Eyed from the source outer left/right rim, top arc and bottom bevel.
fit=(32,30,153,69)
ring=clip.crop(box).resize((fit[2]-fit[0],fit[3]-fit[1]),Image.Resampling.LANCZOS)
out=Image.new('RGBA',src.size);out.paste(ring,fit[:2]);out.save('gasket.rgba.png')
A=np.asarray(out.getchannel('A'));lab,n=label(A==0)
hh=lab[46,92];assert hh>0 and hh!=lab[0,0]
proof=Image.new('RGB',(src.width*3,src.height));proof.paste(src,(0,0))
for idx,col in enumerate(((9,14,22,255),(235,230,224,255)),1):
 m=Image.new('RGBA',src.size,col);m.alpha_composite(out);proof.paste(m.convert('RGB'),(idx*src.width,0))
proof.resize((1092,190),Image.Resampling.NEAREST).save('proof.jpg',quality=92)
q=dict(donor_size=d.size,donor_trim=box,reference_size=src.size,origin=[464,617],fit=fit,center_open_alpha=int(A[46,92]),center_hole_pixels=int((lab==hh).sum()),clear=int((A==0).sum()),partial=int(((A>0)&(A<255)).sum()),opaque=int((A==255).sum()))
open('qa.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
