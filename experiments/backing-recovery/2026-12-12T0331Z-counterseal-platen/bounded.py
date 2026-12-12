from PIL import Image,ImageDraw,ImageFilter
import json,sys,numpy as np
q=Image.open('reference.png').convert('RGBA')
d=Image.open(sys.argv[1]).convert('RGB')
assert q.size==(182,95)
alpha=Image.new('L',q.size)
pen=ImageDraw.Draw(alpha)
pen.ellipse((27,26,157,74),fill=255)
pen.ellipse((53,43,130,54),fill=0)
alpha=alpha.filter(ImageFilter.GaussianBlur(1.25))
a=np.asarray(alpha).copy();a[a<3]=0
a[:22]=0;a[79:]=0;a[:,:21]=0;a[:,162:]=0
b=d.resize(q.size,Image.Resampling.LANCZOS).convert('RGBA');b.putalpha(Image.fromarray(a));b.save('platen-reveal.rgba.png')
out=Image.alpha_composite(q,b);change=np.any(np.asarray(q)!=np.asarray(out),2)
assert not np.any(change&(a==0)) and not np.any(change[:22]) and not np.any(change[79:])
o=Image.new('RGB',(182*3,95))
for i,p in enumerate((q,d.resize(q.size),out)):o.paste(p.convert('RGB'),(182*i,0))
o.resize((1092,190),Image.Resampling.NEAREST).save('proof.jpg',quality=91)
original=Image.open('parent.png').convert('RGBA');original.alpha_composite(b,(464,617));original.thumbnail((850,480));original.convert('RGB').save('full-preview.jpg',quality=92)
metrics=dict(donor=d.size,origin=[464,617],crop=q.size,support=int((a>0).sum()),changed=int(change.sum()),outside_support=0,preserved_center=int((a[44:54,62:119]==0).sum()))
open('qa.json','w').write(json.dumps(metrics,indent=2)+'\n');print(metrics)
