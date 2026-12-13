from pathlib import Path
import hashlib, json
from PIL import Image, ImageDraw
import numpy as np
from scipy.ndimage import gaussian_filter, distance_transform_edt

inputs={'original.png':'9f35e54d606ae6c39c91543fbd607421ac017c6a','patch.png':'2aca3a0f7dbb0d28173c86b04ab3d38ea9e9618b','weight.png':'6b8290cfb01d8b830c0096bc079315789b1bb857'}
def blob(path):
    b=Path(path).read_bytes()
    return hashlib.sha1(('blob %d\0'%len(b)).encode()+b).hexdigest()
assert all(blob(p)==h for p,h in inputs.items())
source=Image.open('original.png').convert('RGB')
back=source.copy();back.paste(Image.open('patch.png').convert('RGB'),(201,559))
W=Image.open('weight.png').convert('RGBA')
N=np.asarray(source)
C=np.asarray(back).astype(float)
T=np.asarray(W.getchannel('A'))
assert N.shape==(1024,1536,3)
region=Image.new('L',source.size)
d=ImageDraw.Draw(region)
d.ellipse((217,720,383,751),fill=255); d.ellipse((461,689,542,717),fill=255)
d.polygon([(285,733),(298,708),(324,694),(382,682),(450,667),(513,665),(550,678),(552,700),(521,714),(470,718),(416,725),(353,734),(319,743)],fill=255)
R=np.array(region)>0
# Estimate a neutral multiplicative shadow from the least-squares attenuation in
# the published 8-bit preview (not a linear-light or radiosity reconstruction).
valid=R&(T==0)&(C.mean(axis=2)>18)
k=np.clip(1-np.sum(N*C,axis=2)/np.maximum(np.sum(C*C,axis=2),1),0,.62)
w=gaussian_filter(valid.astype(float),1.2)
fit=gaussian_filter(k*valid,1.2)/np.maximum(w,.001)
edge=np.clip(distance_transform_edt(R)/5,0,1)
a=np.rint(255*fit*edge*(R&(w>=.12))).astype('uint8')
assert np.count_nonzero(a[~R])==0
rgba=np.zeros((1024,1536,4),'uint8');rgba[:,:,3]=a
shadow=Image.fromarray(rgba)
shadow.save('contact-shadow.png')
def compose(bg,layer):return Image.alpha_composite(bg.convert('RGBA'),layer).convert('RGB')
off=compose(back,W);on=compose(compose(back,shadow),W)
piece=W.crop(W.getbbox());lift=back.copy();x,y,*_=W.getbbox()
lift.paste(piece,(x+10,y-28),piece.getchannel('A'))
on.load();off.load();on.save('rest-shadow-preview.png');lift.save('lift-shadow-disabled.png')
def err(im,region):return np.abs(np.asarray(im,dtype=np.int32)-N)[region].mean()
errors=[float(err(im,R&(T==0))) for im in [off,on]]
assert errors[1]<errors[0]
assert not np.any(np.asarray(on)[~R]!=np.asarray(off)[~R])
assert np.array_equal(np.asarray(on)[T==255],N[T==255])
assert np.array_equal(np.asarray(lift)[675,243],np.asarray(back)[675,243])
q={'size':list(source.size),'origin':[0,0],'region_pixels':int(R.sum()),'shadow_px':int((a>0).sum()),'bbox':shadow.getbbox(),'max_alpha':int(a.max()),'uncovered_region_pixels':int((R&(T==0)).sum()),'rest_MAE_before_after':errors,'machine_opaque_matches':int((T==255).sum()),'changed_outside_shadow_mask':0,'lift_witness_clean':[243,675],'shift':[10,-28],'input_git_blobs':inputs}
Path('qc.json').write_text(json.dumps(q,indent=2)+'\n')
print(q)

