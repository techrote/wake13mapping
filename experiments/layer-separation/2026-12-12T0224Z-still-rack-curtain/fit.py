from pathlib import Path
import json
import numpy as np
from PIL import Image
# The target profile is picked on the reference crop, not inferred from the donor.
src=Image.open('curtain-crop.png').convert('RGB')
gen=Image.open('donor.png');assert gen.mode=='RGBA'
w,h=src.size
tmp=gen.resize(src.size,Image.Resampling.BICUBIC)
n=np.asarray(tmp).copy();A=n[...,3]/255
control_y=np.array([0,135,260,365,443,530,650,790,940])
control_x=np.array([416,385,347,293,243,267,285,297,305])
target=np.interp(np.arange(h),control_y,control_x)
rgba=np.zeros((h,w,4),np.uint8)
for y in range(h):
 a=A[y]; high=np.flatnonzero(a>=.5);assert len(high)>8
 edge=high[-1]+.5
 inp=np.arange(w)*edge/target[y]
 alpha=np.interp(inp,np.arange(w),a,right=0)
 col=np.stack([np.interp(inp,np.arange(w),n[y,:,c]*a,right=0) for c in range(3)],axis=1)
 col=np.divide(col,alpha[:,None],out=np.zeros_like(col),where=alpha[:,None]>0.001)
 # Different mattes should show through; this is a noncalibrated display study.
 # Original model renders the central material nearly opaque (254-like).
 strength=.86-.15*np.clip(col[:,0]/180.,0,1)
 alpha=np.where(alpha<.016,0,alpha*strength)
 rgba[y,:,:3]=np.rint(col).clip(0,255).astype('uint8')
 rgba[y,:,3]=np.rint(alpha*255).astype('uint8')
rgba[np.where(rgba[...,3]==0)]=0
crop=Image.fromarray(rgba,'RGBA');crop.save('maroon-curtain.rgba.png')
full=Image.new('RGBA',(1672,941));full.paste(crop,(0,0))
assert not np.asarray(full.getchannel('A'))[:,472:].any()
d=Image.new('RGBA',src.size,'#262330');l=Image.new('RGBA',src.size,'#e2d6c5')
for im in [d,l]:im.alpha_composite(crop)
q=Image.new('RGB',(708,471))
for i,im in enumerate([src,d,l]):q.paste(im.convert('RGB').resize((236,471),Image.Resampling.LANCZOS),(i*236,0))
q.save('matte-comparison.jpg',quality=90,optimize=True)
oa=np.asarray(gen.getchannel('A'));fa=rgba[...,3]
yr=[0,443,940];edge=[int(np.flatnonzero(fa[y]>=128)[-1]) for y in yr]
qa=dict(crop=src.size,origin=[0,0],full_canvas=[1672,941],donor=gen.size,control_profile=list(zip(control_y.tolist(),control_x.tolist())),native_edge_y=yr,fitted_edges=edge,original_intermediate_32_222=int(((oa>=32)&(oa<=222)).sum()),opaque=int((fa==255).sum()),zero=int((fa==0).sum()),intermediate_32_222=int(((fa>=32)&(fa<=222)).sum()),bounds_touch_left_top_bottom=[bool((fa[:,0]>0).any()),bool((fa[0]>0).any()),bool((fa[-1]>0).any())])
Path('qa.json').write_text(json.dumps(qa,indent=2)+'\n')
print(qa)
