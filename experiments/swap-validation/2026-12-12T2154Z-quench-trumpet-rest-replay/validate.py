from pathlib import Path
from PIL import Image
import numpy as np, hashlib, json, subprocess
source=[
 ('plate.png','08c468f6810060843f2b1c4bc23ba0dc27dbabfe','batches/cinematic-environments/2026-12-12T2114Z-quench-glass-listening-bay/quench-glass-listening-bay.png','d586420819598fa13fb957a080217c130a730262'),
 ('trumpet.png','fecafe0cd48391d2461b8978c260ec49d415989d','experiments/layer-separation/2026-12-12T2124Z-quench-ear-trumpet/ear-trumpet.png','8f437b30a73bfea59487f0f6161a5e4e8199bf6c')]
def sha(path):
 b=Path(path).read_bytes();return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
for n,rev,p,pin in source:
 if not Path(n).is_file():subprocess.run(['curl','-fLsS','--retry','2','-o',n,f'https://raw.githubusercontent.com/techrote/wake13mapping/{rev}/{p}'],check=True)
 assert sha(n)==pin
raw=Image.open('plate.png').convert('RGB')
asset=Image.open('trumpet.png')
assert raw.size==(1672,941) and asset.mode=='RGBA' and asset.size==(354,179)
p=np.asarray(raw)
x,y=(434,486); w,h=asset.size; a=np.asarray(asset)[:,:,3]
active=(a>0)
old=np.zeros(p.shape[:2],dtype=np.uint8);old[y:y+h,x:x+w]=a
fixed=np.zeros_like(old,dtype=bool);fixed[302:704,831:1167]=True
def pose(x,y):
 im=raw.convert('RGBA');im.alpha_composite(asset,(x,y)); im=im.convert('RGB')
 d=np.any(np.asarray(im)!=p,axis=2)
 m=np.zeros_like(old); m[y:y+h,x:x+w]=a
 assert not np.any(d[m==0])
 return im,{'position':[x,y],'changed':int(d.sum()),'outside_alpha_changed':int(d[m==0].sum()),
 'old_opaque_pixels_not_under_new_alpha':int(((old==255)&(m==0)).sum()),
 'fixed_right_hardware_changes':int((d&fixed).sum()),'outside_union_changes':int(d[(m==0)&(old==0)].sum())}
again,at=pose(x,y)
lift,up=pose(x,y-24)
assert not at['changed'] and not up['fixed_right_hardware_changes']
box=(360,420,1090,745)
pairs=Image.new('RGB',(730,650))
pairs.paste(again.crop(box),(0,0));pairs.paste(lift.crop(box),(0,325));pairs.save('proof.jpg',quality=95,subsampling=0)
a2=asset.copy()
small=Image.new('RGB',(708,179))
for i,k in enumerate(((25,28,35),(229,225,211))):
 m=Image.new('RGBA',a2.size,(*k,255));m.alpha_composite(a2);small.paste(m.convert('RGB'),(i*354,0))
small.save('mattes.jpg',quality=94,subsampling=0)
r={'source':source,'original_origin':[434,486],'asset_size':list(asset.size),'crop':list(box),'on_axis_rest':at,'diagnostic_lift_24_px':up,'fixed_guard_xyxy':[831,302,1167,704],
 'alpha_zero':int((a==0).sum()),'alpha_opaque':int((a==255).sum()),'alpha_fractional':int(((a>0)&(a<255)).sum()),
 'photo_has_baked_trumpet':True,'empty_backing_available':False,
 'shadow':'Source only. No independent cast/contact shadow asset or removal.',
 'preview_blobs':{n:sha(n) for n in ['mattes.jpg','proof.jpg']}}
Path('qa.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r))

