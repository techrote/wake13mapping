from PIL import Image
import numpy as np, subprocess, json
files={'plate':'cc2a95f72a7398473469664983440572b9d3f93a','gasket':'a45ff6fcf326e8131e68ea94c18360b41df0ad5e','backing':'66392fd5795374811774ca3ea343135c9d065b46'}
for f,h in files.items(): assert subprocess.check_output(['git','hash-object',f+'.png'],text=True).strip()==h
plate=Image.open('plate.png').convert('RGBA'); box=(464,617,646,712); crop=plate.crop(box)
b=Image.open('backing.png'); g=Image.open('gasket.png')
assert plate.size==(1672,941) and b.mode==g.mode=='RGBA' and b.size==g.size==crop.size
off=Image.alpha_composite(crop,b); on=Image.alpha_composite(off,g); ip=np.array([crop,off,on])
ab,ag=np.asarray(b)[:,:,3],np.asarray(g)[:,:,3]
mask=(ab>0)|(ag>0); clear=ag==0
changes=np.any(ip!=ip[0],axis=3)
assert not changes[:,~mask].any()
assert np.array_equal(ip[1,clear],ip[2,clear])
from collections import deque
q=deque([(48,92)]); seen={(48,92)}
assert clear[48,92]
while q:
 y,x=q.popleft()
 for yy,xx in ((y+1,x),(y-1,x),(y,x+1),(y,x-1)):
  if 0<=yy<95 and 0<=xx<182 and clear[yy,xx] and (yy,xx) not in seen:
   seen.add((yy,xx)); q.append((yy,xx))
assert len(seen)==1518
sheet=Image.new('RGB',(182*9,95*3))
for i,im in enumerate((crop,off,on)): sheet.paste(im.convert('RGB').resize((546,285),Image.Resampling.NEAREST),(546*i,0))
sheet.save('compare.png')
out=Image.new('RGB',(546,285))
for i,im in enumerate((crop,off,on)):
 f=plate.copy(); f.paste(im,box[:2]); 
 if i:
  p=np.array(f); o=np.array(plate); assert np.any(p!=o,axis=2).sum()==changes[i].sum()
print(json.dumps({'size':[182,95],'union':int(mask.sum()),'outside':int((~mask).sum()),'changed':changes.sum(axis=(1,2)).tolist(),'hole':len(seen),'hole_same':True,'sources':files}))
