from PIL import Image
import numpy as np,json
from pathlib import Path
src=Image.open('plate.png').convert('RGBA').crop((1190,398,1480,648))
weight=Image.open('weight.png').convert('RGBA')
patch=Image.open('patch.png').convert('RGBA')
lip=Image.open('foreground-mask.png').convert('L')
off0=Image.alpha_composite(src,patch)
off=Image.composite(src,off0,lip)
on=Image.composite(src,Image.alpha_composite(off,weight),lip)
A,B,C,D=[np.asarray(i)[:,:,:3].astype(int) for i in (src,off0,off,on)]
m=np.asarray(lip)>0; mw=np.asarray(weight)[:,:,3]>0; mp=np.asarray(patch)[:,:,3]>0
change=(B!=C).any(2)
assert change.sum()==42 and not (change&~m).any()
assert np.array_equal(C[m],A[m]) and np.array_equal(D[m],A[m])
assert ((C==A).all(2)|mp).all() and ((D==A).all(2)|(mw|mp)).all()
check=np.zeros(m.shape,bool);check[60:94,94:158]=True;check&=~(mw|mp)
assert np.array_equal(D[check],A[check])
# Check that the restored lip sample isn't adding any strong blue body pixels.
sample=C[change]
blu=(sample[:,2]-sample[:,0]>=25)&(sample[:,2]-sample[:,1]>=10)
print(blu.sum(),np.where(change)[0].min(),np.where(change)[0].max())
badblue=np.zeros(m.shape,bool);badblue[change]=blu
out=dict(foreground_pixels=int(m.sum()),early_off_foreground_pixels_recovered=int(change.sum()),fixed_exact_off_and_on=True,blue_pigment_diagnostic=int(blu.sum()),clear_handle_samples=int(check.sum()),native_crop_origin=[1190,398],native_crop_size=[290,250],all_changes_bounded=True)
Path('paired.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
proof=Image.new('RGB',(1160,250))
for j,k in enumerate((src,off0,off,on)):proof.paste(k.convert('RGB'),(j*290,0))
proof.save('comparison.jpg',quality=95)
off.save('empty-lip-restored.png')
on.save('seated-lip-restored.png')
