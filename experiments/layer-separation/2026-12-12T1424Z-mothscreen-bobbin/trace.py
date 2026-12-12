from PIL import Image,ImageDraw
import numpy as np,json
p=Image.open('/tmp/mothscreen1414.png').convert('RGB'); box=(970,448,1114,517); i=p.crop(box)
outline=[(49,25),(50,17),(52,11),(56,6),(59,5),(63,6),(68,11),(69,12),(93,12),(98,7),(102,5),(105,6),(108,9),(112,16),(114,23),(113,28),(110,30),(108,37),(106,44),(102,49),(98,52),(95,51),(91,48),(87,47),(69,46),(65,48),(63,51),(59,51),(55,48),(51,43),(49,37),(48,31)]
a=Image.new('L',(i.width*8,i.height*8)); ImageDraw.Draw(a).polygon([(x*8,y*8) for x,y in outline],fill=255);a=a.resize(i.size,Image.Resampling.BOX)
rgb=np.asarray(i);A=np.asarray(a); f=i.convert('RGBA');f.putalpha(a);f.save('bobbin.png')
for bg,n in [('#211f2c','dark'),('#e6daca','light')]:
 base=Image.new('RGBA',i.size,bg);base.alpha_composite(f);base.resize((576,276),Image.Resampling.NEAREST).convert('RGB').save(n+'.jpg',quality=95)
print(json.dumps(dict(origin=list(box[:2]),size=list(i.size),opaque=int((A==255).sum()),partial=int(((A>0)&(A<255)).sum()),zero=int((A==0).sum()),opaque_rgb_exact=bool(np.array_equal(np.asarray(f)[:,:,:3],rgb)),partial_inferred=True,aperture_kept_opaque=True),indent=2))
