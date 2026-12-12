from PIL import Image
from scipy.ndimage import distance_transform_edt
import numpy as np,json
H,W=295,290;x,y=1320,235
P=Image.open('plate.png').convert('RGB').crop((x,y,x+W,y+H))
B=Image.open('backing.png').convert('RGBA').crop((x,y,x+W,y+H))
K=Image.open('key.png').convert('RGBA')
S=Image.open('shadow.png').convert('RGBA')
R=Image.alpha_composite(B,S)
p=np.asarray(P).astype(float)
r=np.asarray(R)[:,:,:3].astype(float)
k=np.asarray(K).copy()
a=k[:,:,3]/255
partial=(a>0)&(a<1);solid=a==1
n=distance_transform_edt(~solid,return_distances=False,return_indices=True)
nearest=k[tuple(n)][:,:,:3].astype(float)
orig=k[:,:,:3].astype(float)
def run(b,bound):
 pix=np.asarray(b)[:,:,:3].astype(float)
 if bound:
  low=np.maximum(0,nearest-bound);high=np.minimum(255,nearest+bound)
 else:
  low=0;high=255
 F=np.clip((p-pix*(1-a[...,None]))/np.maximum(a[...,None],1e-6),low,high)
 out=k.copy();out[partial,:3]=np.rint(F[partial]).astype('uint8');return Image.fromarray(out)
def metrics(m,b):
 q=np.asarray(Image.alpha_composite(b,m))[:,:,:3].astype(float)
 d=np.abs(q-p)
 return dict(partial_mae=float(d[partial].mean()),partial_p95=float(np.percentile(d[partial],95)),exact_opaque=bool((d[solid]==0).all()))
trials={str(i):metrics(run(R,i),R) for i in [36,56,76,96,0]}
chosen=run(R,76);o=np.asarray(chosen);change=np.any(o!=k,axis=2)
assert np.array_equal(o[:,:,3],k[:,:,3]) and not (change & ~partial).any()
chosen.save('key-shadow-aware.png')
delta=np.abs(o[:,:,:3].astype(float)-orig)
ver=dict(origin=[x,y],extent=[W,H],partial_cells=int(partial.sum()),changed_cells=int(change.sum()),baseline=metrics(K,R),before_shadow=metrics(K,B),trial=trials,wrong_order_after_refit=metrics(chosen,B),matte_change_max_code=int(delta.max()),preserved_opaque=int(solid.sum()),preserved_zero_alpha=int((a==0).sum()))
open('qc.json','w').write(json.dumps(ver,indent=2)+'\n');print(ver)
grid=Image.new('RGB',(W*3,H*2))
for row,c in enumerate([(18,23,35,255),(238,228,213,255)]):
 for i,v in enumerate([K,chosen,Image.alpha_composite(R,chosen)]):
  bg=Image.new('RGBA',(W,H),c);bg.alpha_composite(v);grid.paste(bg.convert('RGB'),(W*i,row*H))
grid.save('witness.png')
from PIL import ImageDraw
m=Image.new('L',(W,H));dr=ImageDraw.Draw(m)
for corners in [[(59,203),(73,202),(79,205),(80,215),(94,227),(94,237),(84,239),(68,228),(59,219)],[(177,207),(192,206),(196,203),(215,211),(215,243),(204,246),(181,227),(177,220)]]:
 dr.polygon(corners,fill=255)
g=np.asarray(m)>0
C=np.asarray(Image.alpha_composite(R,chosen))
ver['fixed_bracket_guard_cells']=int(g.sum())
ver['changed_bracket_guard_cells']=int(np.any(C[g]!=np.asarray(B)[g],axis=1).sum())
assert ver['fixed_bracket_guard_cells']==2022 and ver['changed_bracket_guard_cells']==0
open('qc.json','w').write(json.dumps(ver,indent=2)+'\n')

