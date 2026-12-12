from PIL import Image
from scipy.ndimage import binary_dilation
import numpy as np,json
p=np.array(Image.open('/tmp/mothscreen1414.png').convert('RGB')); d=np.array(Image.open('donor.png').convert('RGB')); f=np.array(Image.open('/tmp/moth1424/bobbin.png').convert('RGBA'))
assert p.shape==d.shape==(941,1672,3)
x,y=970,448;h,w=f.shape[:2]
t=p[y:y+h,x:x+w];A=f[:,:,3];gate=A>0
rim=binary_dilation(gate,iterations=3)&~gate
def donor(dx,dy):
 return d[y+dy:y+dy+h,x+dx:x+dx+w]
areas=[(6,46,34,60),(115,33,143,64)]
def metrics(dx,dy):
 z=np.abs(t.astype(float)-donor(dx,dy))
 es=[float(np.mean(z[ya:yb,xa:xb])) for xa,ya,xb,yb in areas];return dict(dx=dx,dy=dy,rim=float(z[rim].mean()),witnesses=es)
rank=sorted([metrics(a,b) for a in range(-4,5) for b in range(-4,5)],key=lambda p:(np.mean(p['witnesses']),p['rim'],abs(p['dx'])+abs(p['dy'])))
best=rank[0]; q=donor(best['dx'],best['dy'])
# Fit residual colour on the fixed one-pixel perimeter, then smoothly extend inward.
from scipy.ndimage import distance_transform_edt, convolve
border=binary_dilation(gate)&~gate
res=t.astype(float)-q
idx=distance_transform_edt(~border,return_distances=False,return_indices=True)
field=res[idx[0],idx[1]]
k=np.zeros((3,3,1));k[0,1,0]=k[2,1,0]=k[1,0,0]=k[1,2,0]=.25
for _ in range(320): field[gate]=convolve(field,k,mode='nearest')[gate]
qfit=np.uint8(np.clip(np.rint(q+field),0,255))
o=p.copy();o[y:y+h,x:x+w][gate]=qfit[gate];g=np.zeros(p.shape[:2],bool);g[y:y+h,x:x+w]=gate
assert not (o[~g]!=p[~g]).any()
replay=np.uint8(np.rint(f[:,:,:3].astype(float)*(A[:,:,None]/255)+o[y:y+h,x:x+w]*(1-A[:,:,None]/255)))
Image.fromarray(o).save('empty-saddle.png',optimize=True)
r=np.concatenate([t,o[y:y+h,x:x+w],replay],axis=1)
Image.fromarray(r).resize((864,138),Image.Resampling.NEAREST).save('patch-proof.png')
dif=np.abs(replay.astype(float)-t)
data=dict(size=[1672,941],origin=[x,y],exact_gate_only=True,changed=int(np.any(o!=p,2).sum()),best=best,unshifted=metrics(0,0),partial_replay_mae=float(np.mean(dif[(A>0)&(A<255)])),opaque_replay_exact=bool(np.array_equal(replay[A==255],t[A==255])),witness_boxes_local=areas,diffusion_iterations=320,donor_boundary_rim_mae=best["rim"])
print(json.dumps(data,indent=2))
