from PIL import Image
import numpy as np,json,subprocess
from scipy.ndimage import map_coordinates
p=np.asarray(Image.open('plate.png').convert('RGB'))[448:517,970:1114]
f=np.asarray(Image.open('off.png').convert('RGB'))[448:517,970:1114]
mat=np.asarray(Image.open('matte.png').convert('RGBA'))
H,W=mat.shape[:2]
X,Y=np.where(mat[:,:,3].T>=128); xmin,ymin,xmax,ymax=min(X),min(Y),max(X)+1,max(Y)+1
def read(p):
 return np.frombuffer(subprocess.check_output(['convert',p+'.png','-alpha','on','-depth','16','-endian','MSB','rgba:-']),dtype='>u2').reshape(320,512,4)
mask=read('isolated')[:,:,3];y,x=np.where(mask>=32768)
u,v,w,h=min(x),min(y),max(x)+1,max(y)+1
s=(xmax-xmin)/(w-u)
yy,xx=np.indices((H,W));
def apply(im,M): return map_coordinates(im.astype(float),[(yy-M[1,2])/s,(xx-M[0,2])/s],order=1,mode="constant",cval=0)
best=(-1,0,0)
for dx in range(-4,5):
 for dy in range(-6,7):
  M=np.array([[s,0,xmin+dx-s*u],[0,s,ymin+dy-s*v]],dtype=float)
  m=apply(mask,M)>=32768; d=mat[:,:,3]>=128
  score=(m&d).sum()/(m|d).sum()
  if score>best[0]:best=(score,dx,dy)
_,dx,dy=best;M=np.array([[s,0,xmin+dx-s*u],[0,s,ymin+dy-s*v]],float)
def warp(im):return apply(im,M)
def bbox(m):
 y,x=np.where(m);return None if not len(y) else [int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)]
rc=[]
board=Image.new('RGB',(W*4,H*3))
def view(img):return Image.fromarray(img.astype(np.uint8))
for i,n in enumerate(('amber','cool','fill')):
 on=read(f'{i}-on');off=read(f'{i}-off')
 assert np.array_equal(on[:,:,3],off[:,:,3])
 keep=(off[:,:,3]>=64700);L=np.mean(off[:,:,:3].astype(float),axis=-1);R=np.mean(on[:,:,:3].astype(float),axis=-1)
 att=np.where(keep&(L>1200),np.clip((L-R)/np.maximum(L,1),0,1),0)
 # Record rather than extrapolating outside projected model recipients.
 a=warp(att)
 k=warp(keep.astype('float32'))>.999
 a=np.where(k,a,0)
 Y,X=np.indices(k.shape);zero=mat[:,:,3]==0
 # Held-out visible saddle, not the old bobbin ghost footprint.
 visible=k&zero&(Y>=28)
 q=visible&(a>.10)
 af=np.where(visible,a,0)
 with_shadow=f*(1-af[:,:,None])
 baseline=np.abs(p.astype(float)-f)
 delta=np.abs(p-with_shadow)
 rgba=np.zeros((H,W,4),dtype='uint8');rgba[:,:,3]=np.rint(af*255).astype('uint8')
 Image.fromarray(rgba).save(n+'-witness.png')
 board.paste(view(p),(0,i*H));board.paste(view(f),(W,i*H))
 board.paste(view(np.stack([np.rint(af*255)]*3,-1)),(2*W,i*H))
 board.paste(view(with_shadow),(3*W,i*H))
 rc.append({'light':n,'valid_visible_saddle':int(visible.sum()),'shadow_count_at_0.10':int(q.sum()),'shadow_bounds':bbox(q),'mean_alpha_on_shadow':float(af[q].mean()) if q.any() else None,'old_backing_mae_on_shadow':float(baseline[q].mean()) if q.any() else None,'trial_mae_on_shadow':float(delta[q].mean()) if q.any() else None,'mae_visible_before':float(baseline[visible].mean()) if visible.any() else None,'mae_visible_after':float(delta[visible].mean()) if visible.any() else None,'off_positive_rgb_unavailable':False,'alpha_unchanged_between_cycles_renders':True})
board.resize((W*12,H*9),Image.Resampling.NEAREST).save('compare.jpg',quality=94)
z={'scores':rc,'registration_iou_and_offset':best,'source_transform':M.tolist(),'source_camera_px':[512,320],'output_origin':[970,448],'output_size':[W,H]}
open('qc.json','w').write(json.dumps(z,indent=2,default=float)+'\n');print(json.dumps(z))
