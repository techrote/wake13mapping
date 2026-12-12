from PIL import Image
import numpy as np
from scipy.ndimage import distance_transform_edt
import json
a=np.asarray(Image.open('arrival.png').convert('RGB'));c=np.asarray(Image.open('donor.png').convert('RGB'))
f=np.asarray(Image.open('fork.png'));h,w=a.shape[:2];m=np.zeros((h,w),bool);m[586:868,858:1630]=f[...,3]>0
# The lower/right edge of the tool casts a distinct but local soft shadow.
support=m.copy()
for dy in range(1,25):
 for dx in (0,3,6,9):
  support[dy:,dx:] |= m[:-dy, :w-dx]
for dy in (12,20,30,40):
 for dx in (8,16,24):
  support[dy:,:1002] |= m[:-dy,dx:1002+dx]
d=distance_transform_edt(~support);v=np.clip((12-d)/12,0,1)
new=np.round(a*(1-v[...,None])+c*v[...,None]).astype('uint8')
changed=(new!=a).any(2)
assert not changed[v==0].any()
result={'dimensions':[w,h],'origin':[0,0],'fork_shadow_support_pixels':int(support.sum()),'actual_changes':int(changed.sum()),'changes_outside':int(changed[v==0].sum()),'mean_patch_boundary_change_rgb_0_to_255':float(np.abs(new.astype('int16')-a)[(d>=10)&(d<12)].mean())}
Image.fromarray(new).save('salt-bell-empty-slab.png')
Image.fromarray(np.uint8(v*255)).save('bounded-mask.png')
m1=Image.fromarray(np.concatenate((a[580:898,840:1661],new[580:898,840:1661]),axis=0));m1.thumbnail((980,650));m1.save('before-after.png')
print(json.dumps(result,indent=2))
