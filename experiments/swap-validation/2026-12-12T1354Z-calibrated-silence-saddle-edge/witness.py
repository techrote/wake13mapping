from PIL import Image,ImageDraw
import numpy as np,json
S=Image.open('source.png').convert('RGBA'); B=Image.open('bare-grip-cradle.png').convert('RGBA'); F=Image.open('grip.png'); M=np.asarray(Image.open('edit-mask.png').convert('L'))
def compose(dx,dy):
 O=B.copy();O.alpha_composite(F,(380+dx,550+dy));return O
R=compose(0,0);X=compose(1,0);Y=compose(0,-1)
aa=np.asarray(S)[:,:,:3].astype('int16')
def dist(im):return np.abs(aa-np.asarray(im)[:,:,:3].astype('int16'))
orig=np.asarray(F)[:,:,3]
y,x=np.indices(M.shape); f=np.zeros(M.shape,dtype='uint8');f[550:650,380:590]=orig
regions={'knob':(x>=382)&(x<439)&(y>=553)&(y<642),'near_saddle':(x>=437)&(x<480)&(y>=582)&(y<624),'far_saddle':(x>=546)&(x<592)&(y>=570)&(y<620)}
scores={}
for n,gate in regions.items():
 e=dist(R);valid=gate&(M>0);edge=valid&(f<255);scores[n]=dict(mask_pixels=int(valid.sum()),edge_pixels=int(edge.sum()),edge_mae=float(e[edge].mean()),edge_gt12=int((e[edge].max(axis=-1)>12).sum()))
result=dict(native=S.size,source_mask_exact=bool(np.all(dist(R)[M==0]==0)),opaque_exact=bool(np.all(dist(R)[f==255]==0)),exact_pose_mae=float(dist(R)[M>0].mean()),right1_mae=float(dist(X)[M>0].mean()),up1_mae=float(dist(Y)[M>0].mean()),regions=scores)
open('judgement.json','w').write(json.dumps(result,indent=2)+'\n');print(result)
p=Image.new('RGB',(650,254))
for i,im in enumerate((S,B,R,X)):
 a=im.crop((373,549,598,648)).convert('RGB').resize((325,127));p.paste(a,(325*(i%2),127*(i//2)))
p.save('aligned-versus-shift.png')
