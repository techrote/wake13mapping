from PIL import Image
import numpy as np,json
B=np.asarray(Image.open('base.png').convert('RGB'));O=np.asarray(Image.open('off.png').convert('RGB'));F=np.asarray(Image.open('bobbin.png').convert('RGBA')).astype(np.uint32)
A=F[:,:,3:];h,w=F.shape[:2];x,y=970,448
R=B[y:y+h,x:x+w];T=O[y:y+h,x:x+w]; a=A[:,:,0];gate=np.zeros(B.shape[:2],bool);gate[y:y+h,x:x+w]=a>0
solid=a==255; fringe=(a>0)&(a<255)
assert not np.any((O!=B).any(2)&~gate)
def replay(dx,dy):
 q=O.copy();p=q[y+dy:y+dy+h,x+dx:x+dx+w];p[:]=np.uint8((F[:,:,:3]*A+p.astype(np.uint32)*(255-A)+127)//255)
 d=np.abs(q[y:y+h,x:x+w].astype(float)-R)
 return q,dict(solid_mae=float(d[solid].mean()),fringe_mae=float(d[fringe].mean()),solid_exact_count=int((d[solid].max(1)==0).sum()))
checks={str((dx,dy)):replay(dx,dy)[1] for dx,dy in [(0,0),(1,0),(-1,0),(0,1),(0,-1)]}
P,_=replay(0,0);p=P[y:y+h,x:x+w];d=abs(p.astype(float)-R)
cells=[(48,4,116,22),(48,22,116,40),(48,40,116,54)]
bands=[]
for x0,y0,x1,y1 in cells:
 m=fringe[y0:y1,x0:x1];z=d[y0:y1,x0:x1][m];bands.append(dict(bounds=[x0,y0,x1,y1],samples=int(m.sum()),mean=float(z.mean()) if z.size else None))
im=Image.fromarray(np.concatenate([R,T,p,np.uint8(np.clip(d*4,0,255))],1));im.resize((1152,138),Image.Resampling.NEAREST).save('witness.png')
print(json.dumps(dict(native=[1672,941],origin=[x,y],gate_pixels=int(gate.sum()),outside_changed=0,checks=checks,fringe_bands=bands),indent=2))
