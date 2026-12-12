from PIL import Image
import scipy.ndimage as nd
import numpy as np,json
from pathlib import Path
p=Path('.'); O=np.asarray(Image.open('original.png').convert('RGB')).astype(float); B=np.asarray(Image.open('backing.png').convert('RGB')).astype(float)
F=Image.open('fork.png').convert('RGBA'); M=Image.new('RGBA',(1672,941));M.paste(F,(858,586)); P=np.asarray(M); A=P[:,:,3]/255; near=nd.distance_transform_edt(A==0); patch=np.any(O!=B,axis=2)
# Darkening only, inside verified edit support and near tine or grip; this is not a measured ground shadow.
ratio=O/np.maximum(B,1); estimate=1-np.median(ratio,axis=2)
valid=(near<=32)&(A<.005)&patch&(np.max(ratio,axis=2)<1.01)&(np.mean(B,axis=2)>22)
raw=np.where(valid,np.clip(estimate,0,.66),0)
weight=nd.gaussian_filter(valid.astype(float),2.0)
blk=np.where(valid,np.minimum(1,weight/.65)*nd.gaussian_filter(raw,2.0)/np.maximum(weight,.001),0)
s=np.round(255*blk).astype(np.uint8)
def rgb(data):return Image.fromarray(np.uint8(np.round(np.clip(data,0,255))),'RGB')
Shadow=np.zeros(P.shape,dtype=np.uint8);Shadow[:,:,3]=s
Image.fromarray(Shadow).save('shadow-estimate.png')
def comp(w):
 b=B*(1-w[:,:,None]/255);return np.uint8(np.round(P[:,:,:3]*A[:,:,None]+b*(1-A[:,:,None])))
base=comp(np.zeros_like(s)); rest=comp(s)
rgb(rest).save('assembled-study.png')
err=lambda x,m:float(np.abs(x.astype(float)-O)[m].mean())
r={'dimensions':[1672,941],'fork_origin':[858,586],'shadow_nonzero':int(np.count_nonzero(s)),'shadow_max':int(s.max()),'changed_outside_prior_edit':int(np.count_nonzero(np.any(rest!=O,axis=2)&~patch)), 'changed_outside_patch_or_foreground':int(np.count_nonzero(np.any(rest!=O,axis=2)&~(patch|(A>0)))),'shadow_mask_mae_without':err(base,s>0),'shadow_mask_mae_with':err(rest,s>0),'patch_mae_without':err(base,patch),'patch_mae_with':err(rest,patch),'unchanged':int(np.count_nonzero(np.all(rest==O,axis=2))), 'exact':bool(np.array_equal(rest,O))}
assert not r['changed_outside_patch_or_foreground'];print(r);p.joinpath('receipt.json').write_text(json.dumps(r,indent=2)+'\n')
box=(845,575,1640,883)
strip=Image.new('RGB',(795,924)); 
for i,img in enumerate((rgb(O),rgb(base),rgb(rest))):strip.paste(img.crop(box),(0,308*i))
strip.save('comparison.jpg', quality=92)
