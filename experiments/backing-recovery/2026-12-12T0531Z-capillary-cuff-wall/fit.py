from PIL import Image,ImageFilter
import numpy as np,sys
from scipy.ndimage import binary_dilation,gaussian_filter
s=Image.open('reference.png').convert('RGBA')
d=Image.open(sys.argv[1]).convert('RGB').resize(s.size,Image.Resampling.LANCZOS)
m=Image.open(sys.argv[2]).convert('RGBA')
rgba=np.asarray(s)
a=np.asarray(m)[:,:,3]
y,x=np.indices(a.shape)
fixed=(y<78)|(((x-101)/8.)**2+((y-68)/24.)**2<1)
support=gaussian_filter(binary_dilation(a>=16,iterations=8).astype(float),2.5)
alpha=(255*support).round().astype('uint8');alpha[alpha<4]=0;alpha[fixed]=0
source=np.asarray(d).astype('int16')
take=(x>33)&(x<58)&(y>63)&(y<88)&(a==0)
delta=np.rint(np.median(rgba[take,:3].astype('int16')-source[take],axis=0))
target=Image.fromarray(np.clip(source+delta,0,255).astype('uint8')).convert('RGBA')
target.putalpha(Image.fromarray(alpha));target.save('collar-reveal.rgba.png')
one=Image.alpha_composite(s,target)
changed=np.any(rgba!=np.asarray(one),axis=2)
assert not changed[alpha==0].any() and not changed[fixed].any()
print('delta',delta.tolist(),'support',int((alpha>0).sum()),'changed',int(changed.sum()),'guard',int(fixed.sum()),'conflicting original opaque',int(((a>128)&fixed).sum()))
pair=Image.new('RGB',(372,259));pair.paste(s,(0,0));pair.paste(one,(186,0));pair.resize((744,518)).save('comparison.jpg',quality=93)
