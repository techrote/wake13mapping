from PIL import Image,ImageChops
from scipy.ndimage import binary_dilation,label
import numpy as np, json
A=Image.open('on.png')
backs=[Image.open(f'off{k}.png') for k in (0,1)]
mattes=[Image.open(f'matte{k}.png') for k in (0,1)]
x,y=970,448; w,h=mattes[0].size
src=np.array(A); s=src[y:y+h,x:x+w].astype('int16')
a=np.array(mattes[0])[:,:,3]
assert np.array_equal(a,np.array(mattes[1])[:,:,3])
partial=(a>0)&(a<255)
upper=(np.arange(h)[:,None]<25)&partial
hole=a==0
# Unchanged bronze saddle registration witnesses are measured as 5×5 windows.
witness=[(953,475),(1118,473),(1010,527)]
def hits(im,m,n):
 d=np.max(np.abs(im.astype('int16')-src.astype('int16')),axis=2)
 return [int(d[i-2:i+3,j-2:j+3].max()) for j,i in witness]
report=dict(partial=int(partial.sum()),upper_partial=int(upper.sum()),opaque=int((a==255).sum()),alpha_zero=int(hole.sum()),witness_xy=witness,models=[])
panel=Image.new('RGB',(2*190,3*103))
panel.paste(A.crop((x-23,y-17,x+w+23,y+h+17)),(0,0))
for b,B in enumerate(backs):
 for m,M in enumerate(mattes):
  L=B.copy(); L.paste(M,(x,y),M)
  rg=np.array(L)[y:y+h,x:x+w].astype('int16'); d=np.abs(rg-s)
  changes=np.max(np.abs(np.array(B)[y:y+h,x:x+w].astype('int16')-s),axis=2)
  side=hole&binary_dilation(a>0,iterations=3)
  hmax={}
  for dx,dy in [(0,0),(-1,0),(1,0),(0,-1),(0,1)]:
   Z=B.copy();Z.paste(M,(x+dx,y+dy),M)
   z=np.abs(np.array(Z)[y:y+h,x:x+w].astype('int16')-s)
   hmax[str([dx,dy])]=float(z[partial].mean())
  ans=dict(back=b,matte=m,upper_mae=float(d[upper].mean()),partial_mae=float(d[partial].mean()),opaque_peak=int(d[a==255].max()),outside_support_back_changes=int(np.count_nonzero(changes[hole])),near_support_off_mask_cells=int(np.count_nonzero(changes[side])),off_mask_near_support_delta_max=int(changes[side].max()),witness_rgb_delta_max=hits(np.array(L),m,b),shift_stress=hmax)
  report['models'].append(ans)
  if m==0:panel.paste(B.crop((x-23,y-17,x+w+23,y+h+17)),(190,b*103))
  if m==1:panel.paste(L.crop((x-23,y-17,x+w+23,y+h+17)),(0,(b+1)*103))
panel.resize((760,618),Image.Resampling.NEAREST).save('compare.png')
open('audit.json','w').write(json.dumps(report,indent=2)+'\n')
print(json.dumps(report))
