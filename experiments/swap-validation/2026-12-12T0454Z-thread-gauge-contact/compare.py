from PIL import Image, ImageDraw
import numpy as np, sys
p,w,b=(Image.open(f) for f in sys.argv[1:4])
p=p.crop((1405,155,1620,575)).convert('RGBA')
assert p.size==w.size==b.size==(215,420)
fixed=Image.new('L',(860,1680))
poly=[(126,46),(132,48),(135,54),(136,61),(134,68),(132,76),(133,84),(137,91),(135,95),(128,98),(123,97),(118,93),(116,87),(116,61),(119,51)]
ImageDraw.Draw(fixed).polygon([(x*4,y*4) for x,y in poly],fill=255)
fixed=fixed.resize(p.size,Image.Resampling.LANCZOS)
pas=np.array(fixed);pas[pas<8]=0
fixed=Image.fromarray(pas)
matte=p.copy();matte.putalpha(fixed)
matte.save('contact.rgba.png')
off=Image.alpha_composite(p,b);raw=Image.alpha_composite(off,w)
on=Image.alpha_composite(raw,matte)
A=np.array(p); U=np.array(on)
B,W,M=[np.array(i)[:,:,3] for i in (b,w,matte)]
assert not (U[(B|W|M)==0]!=A[(B|W|M)==0]).any()
print('mask active',np.sum(M>0),'core',np.sum(M==255),'overlap',( (M>=128)&(W>=128)).sum(),'hole',W[94,133],W[100,134],'unchanged chain core',np.sum((M==255)&np.all(A==U,axis=2)))
s=Image.new('RGB',(860,420))
for i,im in enumerate((p,off,raw,on)):s.paste(im,(i*215,0))
s.save('comparison.jpg',quality=92)
s.crop((0,38,860,114)).resize((1720,152)).save('contact-detail.jpg',quality=93)
