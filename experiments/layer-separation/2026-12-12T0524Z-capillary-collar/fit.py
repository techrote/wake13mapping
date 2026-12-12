from PIL import Image
from scipy.ndimage import label
import numpy as np,sys
o=Image.open(sys.argv[1]).convert('RGBA');a=np.asarray(o)[:,:,3];yy,xx=np.where(a>=16)
box=(xx.min()-5,yy.min()-5,xx.max()+6,yy.max()+6)
f=o.crop(box).convert('RGBa').resize((115,151),Image.Resampling.LANCZOS).convert('RGBA')
im=Image.new('RGBA',(186,259));im.paste(f,(36,79))
al=np.asarray(im)[:,:,3]
L,n=label(al==0);seen=np.unique(np.r_[L[0],L[-1],L[:,0],L[:,-1]])
holes=[int((L==h).sum()) for h in range(1,n+1) if h not in seen]
print('source',o.size,'box',box,'clear',int((al==0).sum()),'partial',int(((al>0)&(al<255)).sum()),'opaque',int((al==255).sum()),'largest hole',sorted(holes,reverse=True)[:3])
im.save('collar.rgba.png')
s=Image.new('RGB',(558,259));s.paste(Image.open('collar-source.png'),(0,0))
for i,c in enumerate(('#121820','#d3d8df')):
 u=Image.new('RGBA',im.size,c);u.alpha_composite(im);s.paste(u.convert('RGB'),((i+1)*186,0))
s.save('inspection.jpg',quality=94)
