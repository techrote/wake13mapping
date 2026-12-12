from PIL import Image, ImageFilter
from scipy.ndimage import distance_transform_edt
import hashlib,json
import numpy as np
from pathlib import Path
s=Image.open('source.png').convert('RGB')
q=Image.open('matte.png').convert('RGBA')
assert s.size==(1672,941) and q.size==(212,102)
x,y=1224,310
crop=s.crop((x,y,x+212,y+102))
whole=Image.open('donor.png').convert('RGB')
aligned=whole.resize((268,152),Image.Resampling.LANCZOS)
donor=aligned.crop((25,25,237,127))
source=np.asarray(crop)
a=np.asarray(q)[:,:,3]
support=a>0
d=distance_transform_edt(~support)
t=np.uint8(np.clip((4-d)*85,0,255));t[support]=255
# Keep the original tooth tips left of the matte's pin; allow no leftward overscan near fixed gear.
t[:,:30]=np.where(support[:,:30],t[:,:30],0)
patch=donor.convert('RGBA')
patch.putalpha(Image.fromarray(t))
patch.save('crank-backing.rgba.png')
o=s.convert('RGBA');o.alpha_composite(patch,(x,y));o=o.convert('RGB')
arr=np.asarray(o);old=np.asarray(s)
diff=np.any(arr!=old,2)
permit=np.zeros(diff.shape,bool);permit[y:y+102,x:x+212]=t>0
fixed=(slice(y+49,y+92),slice(1204,1249))
assert not np.any(diff&~permit)
assert np.array_equal(arr[fixed],old[fixed])
o.crop((1199,285,1467,437)).save('proof.png')
m={'origin':[x,y],'source_dimensions':list(s.size),'source_crop':[212,102],'donor_dimensions':list(whole.size),'changed_pixels':int(diff.sum()),'outside_support_changed':int((diff & ~permit).sum()),'overscan_pixels':int(((t>0)&~support).sum()),'fixed_gear_witness_pixels':int(old[fixed].shape[0]*old[fixed].shape[1]),'provenance_sha256':{f:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in ['source.png','matte.png','donor.png','crank-backing.rgba.png']}}
Path('metrics.json').write_text(json.dumps(m,indent=2)+'\n')
print(m)
