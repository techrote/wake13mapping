from PIL import Image,ImageDraw
import numpy as np,json
P=Image.open('src.png').convert('RGB')
X,Y=1320,235
W,H=290,295
C=P.crop((X,Y,X+W,Y+H)); c=np.asarray(C)
# Native crop coordinates: one joined pin/crescent; the two supports interrupt its visible lower edge.
pin=[(125,44),(125,38),(128,33),(133,30),(140,30),(146,33),(151,39),(151,48),(147,55),(146,81),(151,84),(152,92),(148,94),(146,94),(147,153),(152,157),(149,163),(122,164),(124,159),(127,155),(127,94),(123,91),(124,84),(127,82),(128,55)]
body=[(51,109),(58,109),(62,112),(65,122),(71,134),(80,144),(93,152),(106,157),(118,161),(132,165),(152,164),(169,160),(185,154),(199,144),(209,132),(215,119),(222,100),(234,101),(238,111),(241,126),(241,143),(238,159),(231,174),(218,190),(207,199),(194,203),(178,203),(175,209),(160,216),(142,222),(120,224),(105,222),(91,218),(81,213),(79,204),(62,200),(56,192),(50,181),(45,164),(43,148),(44,132),(48,117)]
S=8
m=Image.new('L',(W*S,H*S));d=ImageDraw.Draw(m)
for p in [pin,body]:d.polygon([(x*S,y*S) for x,y in p],fill=255)
# Firm zero at bracket metal faces and projections into the underlying shadow.
for p in [[(59,202),(77,199),(81,210),(95,226),(95,253),(58,253)],[(177,204),(194,203),(208,201),(216,208),(216,252),(175,252)]]:
 d.polygon([(x*S,y*S) for x,y in p],fill=0)
a=np.asarray(m.resize((W,H),Image.Resampling.BOX)).copy()
rgba=np.dstack([c,a]);rgba[a==0]=0
img=Image.fromarray(rgba);img.save('crescent-key-rgba.png')
witness=[(69,209),(185,213),(16,277),(263,117),(113,125)]
assert all(a[y,x]==0 for x,y in witness)
p=Image.new("RGB",(2*W,H))
for i,bg in enumerate([(18,21,28,255),(225,224,221,255)]):
 b=Image.alpha_composite(Image.new('RGBA',(W,H),bg),img)
 p.paste(b.convert('RGB'),(i*W,0))
p.save('mattes.png')
d=dict(source_dims=P.size,origin=[X,Y],dims=[W,H],opaque=int((a==255).sum()),partial=int(((a>0)&(a<255)).sum()),zero=int((a==0).sum()),fixed_zero_alpha_witness_crop_xy=witness,opaque_rgb_exact=bool(np.array_equal(rgba[a==255,:3],c[a==255])))
open('qc.json','w').write(json.dumps(d,indent=2)+'\n');print(d)
