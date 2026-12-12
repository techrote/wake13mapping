from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
O=Image.open('crop.png').convert('RGBA')
L=Image.open('visible-cylinder.rgba.png').convert('RGBA')
D=Image.open('donor.png').convert('RGBA')
W,H=O.size
R=D.resize(O.size,Image.Resampling.LANCZOS)
RA=np.asarray(L)[:,:,3]
base=Image.fromarray(((RA>=96)*255).astype('uint8'))
# Only the narrow band around the published visible object may be reconstructed.
support=np.asarray(base.filter(ImageFilter.MaxFilter(11)))>0
G=Image.new('L',O.size)
# Source fixed plate/toe guard; don't accept the donor's slightly widened toe.
toe=[(113,177),(132,176),(145,196),(136,213),(130,232),(110,236),(93,204),(103,193)]
ImageDraw.Draw(G).polygon(toe,fill=255)
protected=np.asarray(G)>0
A=np.asarray(base.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(1))).copy()
A[~support|protected]=0
A[A<4]=0
R.putalpha(Image.fromarray(A));R.save('recess-patch.rgba.png')
fixed=Image.alpha_composite(O,R)
o,f=np.asarray(O)[:,:,:3],np.asarray(fixed)[:,:,:3]
changed=(o!=f).any(2)
assert not (changed & ~support).any()
assert not (changed & protected).any()
assert tuple(O.size)==(280,320)
cold=np.asarray(L)[:,:,3]
on=Image.alpha_composite(fixed,L)
preview=Image.new('RGB',(4*W,H))
for j,im in enumerate((O,D.resize(O.size),fixed,on)):preview.paste(im.convert('RGB'),(j*W,0))
preview.save('comparison.jpg',quality=95)
q=dict(origin=[640,255],size=[280,320],donor_size=list(D.size),support=int((A>0).sum()),changed=int(changed.sum()),toe_exact=int(protected.sum()),changed_outside_support=0,affected_overscan=int((changed&(cold==0)).sum()),bbox=R.getchannel('A').getbbox(),toe_polygon=toe)
print(q);Path('metrics.json').write_text(json.dumps(q,indent=2)+'\n')
