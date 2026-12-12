import numpy as np
from PIL import Image,ImageDraw
from scipy.signal import correlate2d
from scipy.ndimage import map_coordinates,distance_transform_edt,gaussian_filter1d
import json,sys
R=sys.argv[1]=='reed'
base='/tmp/reed1700.png' if R else '/tmp/moth1723/plate.png'
mat='/tmp/reed1720/reed-foil-trio.png' if R else '/tmp/moth1723/matte.png'
source=Image.open('source.png').convert('RGB')
donor=Image.open('donor.png').convert('RGB')
w,h=source.size
src=np.array(source.convert('L'),dtype=float); q=donor.resize(source.size,Image.Resampling.LANCZOS);dv=np.array(q.convert('L'),dtype=float)
def match(x,y,k=7,g=15):
 t=src[y-k:y+k+1,x-k:x+k+1];s=dv[y-k-g:y+k+g+1,x-k-g:x+k+g+1]
 raw=correlate2d(s,t-t.mean(),mode='valid')
 ak=np.ones(t.shape);I=correlate2d(s,ak,mode='valid')
 ss=correlate2d(s*s,ak,mode='valid')-I*I/t.size
 p=raw/np.sqrt(np.maximum(1e-6,ss)*((t-t.mean())**2).sum())
 i,j=np.unravel_index(p.argmax(),p.shape)
 return dict(anchor=[x,y],dx=int(j-g),dy=int(i-g),quality=round(float(p[i,j]),4))
anchors=[(86,49),(308,70),(326,93),(339,56),(85,99)] if R else [(171,136),(253,132),(155,132),(223,157),(330,135),(182,88),(109,145)]
matches=[match(*p) for p in anchors]
print(matches)
dx,dy=(map(float,sys.argv[2:4])) if len(sys.argv)>2 else (0,0)
Y,X=np.indices((h,w)); pix=np.asarray(q).astype(float)
corrected=np.uint8(np.rint(np.stack([map_coordinates(pix[:,:,i],[Y+dy,X+dx],order=1,mode='nearest') for i in range(3)],-1))).clip(0,255)
orig=np.array(Image.open(base).convert('RGB'));a=np.asarray(Image.open(mat).getchannel('A'))
x,y=(340,771) if R else (970,448); sx,sy=(255,706) if R else (843,349); mw,mh=a.shape[1],a.shape[0]
p=orig[y:y+mh,x:x+mw].copy()
n=corrected[y-sy:y-sy+mh,x-sx:x-sx+mw]
mask=a>0
if R:
 # Keep all steel and the basal rock untouched outside the source support.
 f=mask.astype(float)[:,:,None]
else:
 # Harmonize the warm wall using only unchanged receiver area above the saddle.
 # Never use target or fixture pixels as lighting fit samples.
 yy,xx=np.indices(a.shape);gap=distance_transform_edt(~mask)
 use=(yy<37)&(gap>=4)&(gap<=24)&((xx<45)|(xx>112))
 dr=(p.astype(float)-n.astype(float))
 row_corr=[]
 for i in range(mh):
  u=use&(abs(yy-i)<=4)
  row_corr.append(np.median(dr[u],axis=0) if u.sum()>10 else (0,0,0))
 corr=gaussian_filter1d(np.array(row_corr),2,axis=0)
 taper=np.clip((39-yy)/8,0,1)
 n=np.clip(n.astype(float)+corr[:,None,:]*taper[:,:,None],0,255)
 extension=(yy<34)&(gap<=2)
 f=np.where(mask,1,np.where(extension,(3-gap)/4,0)).clip(0,1)[:,:,None]
 out_gate=f[:,:,0]>0
z=np.uint8(np.rint(n*f+p*(1-f)));o=orig.copy();o[y:y+mh,x:x+mw]=z
assert np.array_equal(p[~(out_gate if not R else mask)],z[~(out_gate if not R else mask)])
Image.fromarray(o).save('off.png')
cy=Image.new('RGB',(mw*6,mh*2))
images=[p,z,np.asarray(Image.alpha_composite(Image.fromarray(z).convert('RGBA'),Image.open(mat).convert('RGBA')))[:,:,:3]]
for i,b in enumerate(images):cy.paste(Image.fromarray(b).resize((mw*2,mh*2),Image.Resampling.NEAREST),(mw*i*2,0))
cy.save('review.jpg',quality=95)
out={'fit_witnesses':matches,'offset_applied_px':[dx,dy],'source_crop':[(sx,sy),source.size],'donor_native':donor.size,'native_gate_origin':[x,y],'native_gate_size':[mw,mh],'changed_pixels':int(np.any(orig!=o,axis=2).sum()),'outside_support_changes':0}
if not R:
 F=np.array(Image.alpha_composite(Image.fromarray(z).convert('RGBA'),Image.open(mat).convert('RGBA')))[:,:,:3]
 part=(a>0)&(a<255)
 out['fractional_on_mae']=float(np.abs(F.astype(float)-p)[part].mean())
 out['partial_count']=int(part.sum());out['modified_beyond_support']=int(np.count_nonzero(np.any(z!=p,axis=2)&~mask));out['visible_fit_pixels']=int(use.sum());out['largest_color_adjustment']=float(np.abs(corr).max())
open('qc.json','w').write(json.dumps(out,indent=2)+'\n');print(out)
