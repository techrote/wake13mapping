from PIL import Image
import numpy as np,json
from scipy.ndimage import binary_dilation
base=np.array(Image.open('base.png').convert('RGB')); old=np.array(Image.open('off.png').convert('RGB'));f=np.asarray(Image.open('bobbin-upper-refit.png').convert('RGBA'))
x,y=970,448;h,w=f.shape[:2];P=base[y:y+h,x:x+w];B=old[y:y+h,x:x+w]
A=f[:,:,3];a=A.astype(float)[:,:,None]/255;g=A>0
yy,xx=np.mgrid[:h,:w];notnear=~binary_dilation(g,iterations=5)
# Use only visible unaffected wall. A per-row line preserves horizontal luminance bands.
smooth=B.astype(float).copy()
for j in range(31):
 l=np.flatnonzero(notnear[j]&(xx[j]>=25)&(xx[j]<=45));r=np.flatnonzero(notnear[j]&(xx[j]>=117)&(xx[j]<=135))
 if not len(l) or not len(r):continue
 clf=np.median(P[j,l],axis=0);cr=np.median(P[j,r],axis=0);u=(np.arange(w)-float(np.median(l)))/(float(np.median(r))-float(np.median(l)))
 smooth[j]=clf+(cr-clf)*u[:,None]
from scipy.ndimage import distance_transform_edt
dist=distance_transform_edt(~g)
gate=(dist<=3)&(yy<25);weight=np.clip((25-yy)/9,0,1)*np.clip((3.25-dist)/2.5,0,1)*.70
C=B.copy();C[gate]=np.uint8(np.clip(np.rint((B*(1-weight[:,:,None])+smooth*weight[:,:,None]))[gate],0,255))
o=old.copy();o[y:y+h,x:x+w]=C
s1=np.rint(f[:,:,:3]*a+B*(1-a));s2=np.rint(f[:,:,:3]*a+C*(1-a))
u=(A>0)&(A<255)&(yy>=4)&(yy<22)&(xx>=48)&(xx<116)
fr=(A>0)&(A<255)
err=lambda model,mask:float(abs(model[mask]-P[mask]).mean())
nonwindow=np.zeros(base.shape[:2],bool);nonwindow[y:y+h,x:x+w]=gate
assert not (o[~nonwindow]!=old[~nonwindow]).any()
im=Image.fromarray(o);im.save('off-upper-wall.png',optimize=True)
proof=Image.fromarray(np.concatenate([P,B,C,np.uint8(s2)],1));proof.resize((1152,138),Image.Resampling.NEAREST).save('witness.png')
print(json.dumps(dict(local_crop=[x,y,w,h],only_upper_mask=True,added_three_px_fringe_support=True,changes_to_original_base_outside_previous_support=int(np.count_nonzero((o!=old).any(2)[y:y+h,x:x+w]&~g)),change_count=int(((o!=old).any(2)).sum()),outside_changes=0,upper_replay_mae=[err(s1,u),err(s2,u)],fractional_replay_mae=[err(s1,fr),err(s2,fr)],solid_replay_exact=bool((s2[A==255]==P[A==255]).all())),indent=2))
