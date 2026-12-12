from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt,gaussian_filter,binary_dilation
import numpy as np,json
P=Image.open('on.png').convert('RGB');B=Image.open('off.png').convert('RGB');K=Image.open('key.png').convert('RGBA')
x0,y0=1320,235; W,H=K.size;b=np.array(B.crop((x0,y0,x0+W,y0+H))).astype(float)
p=np.array(P.crop((x0,y0,x0+W,y0+H))).astype(float);k=np.array(K)
a=k[:,:,3].astype(float)/255.; orig=k[:,:,:3].astype(float)
def poly(v):
 i=Image.new('L',(W,H));ImageDraw.Draw(i).polygon(v,fill=255);return np.array(i)>0
gate=poly([(133,28),(152,28),(173,53),(178,100),(190,135),(216,95),(245,95),(264,129),(271,174),(267,215),(247,251),(210,275),(168,278),(119,270),(102,245),(87,228),(58,207),(57,156),(95,160),(131,147)])
pro=poly([(59,203),(73,202),(79,205),(80,215),(94,227),(94,237),(84,239),(68,228),(59,219)])|poly([(177,207),(192,206),(196,203),(215,211),(215,243),(204,246),(181,227),(177,220)])
gate&=~pro
Y,X=np.mgrid[:H,:W]; sample=(a==0)&gate&(b.max(2)>20); hold=sample&((X+Y)%7==0); train=sample&~hold
raw=np.clip((p*b).sum(2)/np.maximum((b*b).sum(2),1),.18,1)
atten=np.zeros((H,W))
ix=distance_transform_edt(~train,return_distances=False,return_indices=True)
atten[gate]=(1-raw[tuple(ix)])[gate]
atten=gaussian_filter(atten,1.3)*np.minimum(1,distance_transform_edt(gate)/3);atten[~gate]=0
shadow_mask=np.uint8(np.rint(255*atten));shadow_rgb=np.zeros((H,W,4),dtype=np.uint8);shadow_rgb[:,:,3]=shadow_mask
shadow=Image.fromarray(shadow_rgb);shadow.save('shadow-trial.png')
# Straight-alpha compositing through PIL matches the existing fixed-view audit.
small=Image.fromarray(np.uint8(b)).convert('RGBA')
s=Image.alpha_composite(small,shadow);before=Image.alpha_composite(small,K);after=Image.alpha_composite(s,K);wrong=Image.alpha_composite(before,shadow)
part=(a>0)&(a<1); opaque=a==1
def measure(v):
 A=np.array(v)[:,:,:3].astype(float);d=np.abs(A-p)
 return dict(partial_mae=float(d[part].mean()),opaque_mae=float(d[opaque].mean()),held_outside_key_mae=float(d[hold].mean()),fixed_bracket_changed_cells=int(np.any(A[pro]!=b[pro],axis=1).sum()))
def lower_bound(base):
 L=(1-a[:,:,None])*base; U=L+255*a[:,:,None]
 q=np.maximum(np.maximum(L-p,p-U),0)
 return dict(mean=float(q[part].mean()),unattainable_pixels=int(np.any(q[part]>.5,axis=1).sum()))
d=dict(crop=[x0,y0,W,H],measurements=dict(existing=measure(before),shadow_below=measure(after),shadow_above=measure(wrong)),lower_bound_before=lower_bound(b),lower_bound_after=lower_bound(np.array(s)[:,:,:3]),shadow_changed=int((shadow_mask>0).sum()),held_witnesses=int(hold.sum()),unpainted_bracket_cells=int(pro.sum()),zero_key_alpha_changed=int(np.count_nonzero((a==0)&np.any(p!=b,axis=2))))
assert measure(after)['fixed_bracket_changed_cells']==0
print(d);open('qa.json','w').write(json.dumps(d,indent=2)+'\n')
grid=Image.new('RGB',(W*3,H*2));imgs=[P.crop((x0,y0,x0+W,y0+H)),small,before,s,after,wrong]
for i,Q in enumerate(imgs):grid.paste(Q.convert('RGB'),(i%3*W,i//3*H))
grid.save('shadow-audit.jpg',quality=95)
