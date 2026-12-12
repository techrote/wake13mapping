from PIL import Image
import numpy as np, json
from pathlib import Path
d=Path(__file__).resolve().parent
w,h=1672,941
p=Image.open(d/'parent.png').convert('RGBA')
b=Image.open(d/'empty-bench.png').convert('RGBA')
t=Image.open(d/'prop.png').convert('RGBA')
m=Image.open(d/'donor-mask.png').convert('L')
assert p.size==b.size==(w,h) and t.size==(354,179) and m.size==(512,384)
def rgb(v):return np.asarray(v)[:,:,:3]
def identical(a,b):return np.all(rgb(a)==rgb(b),axis=2)
def at(bg,x,y):
 z=bg.copy();z.alpha_composite(t,(x,y))
 S=np.zeros((h,w),bool);S[y:y+179,x:x+354]=np.asarray(t)[:,:,3]>0
 O=np.zeros_like(S);O[y:y+179,x:x+354]=np.asarray(t)[:,:,3]==255
 return z,S,O
ref,old,opaque=at(p,434,486)
negative,ns,_=at(p,434,462)
rest,rs,ro=at(b,434,486)
lift,ls,lo=at(b,434,462)
mask=np.zeros((h,w),bool);mask[365:749,345:857]=np.asarray(m)>0
assert np.all(identical(ref,p))
assert not np.any(~identical(b,p)&~mask)
assert np.all(identical(rest,p)[opaque])
assert not np.any(~identical(lift,b)&~ls)
guard=(slice(302,704),slice(831,1167))
assert np.all(identical(lift,p)[guard])
newly_exposed=opaque&~ls
q=dict(canvas=[w,h],prop_size=list(t.size),rest_origin=[434,486],lift_origin=[434,462],
 old_opaque_exposed_at_lift=int(newly_exposed.sum()),
 original_opaque_unchanged_under_exposed_empty_base=int(np.count_nonzero(newly_exposed&identical(b,p))),
 original_opaque_unchanged_under_exposed_negative_control=int(np.count_nonzero(newly_exposed&identical(negative,p))),
 unchanged_background_outside_mask_and_new_prop=True,
 fractional_alpha=int(np.count_nonzero((np.asarray(t)[:,:,3]>0)&(np.asarray(t)[:,:,3]<255))),
 clear_alpha=int(np.count_nonzero(np.asarray(t)[:,:,3]==0)),
 exact_rest_opaque_pixels=int(np.count_nonzero(opaque&identical(rest,p))),
 rest_total_changed_from_original=int(np.count_nonzero(~identical(rest,p))),
 shadow='No independent shadow. Rest rebuild is not source-exact as a full scene.')
(d/'replay.json').write_text(json.dumps(q,indent=2)+'\n')
crop=(382,427,840,702)
a=Image.new('RGB',(916,550))
for i,v in enumerate((ref,rest,negative,lift)):
 a.paste(v.crop(crop).convert('RGB'),((i%2)*458,(i//2)*275))
a.save(d/'replay-proof.jpg',quality=93)
print(q)

