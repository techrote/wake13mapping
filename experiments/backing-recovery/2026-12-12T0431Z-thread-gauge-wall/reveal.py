from PIL import Image
import numpy as np,json
from scipy.ndimage import binary_dilation,gaussian_filter
src=np.asarray(Image.open('crop.png').convert('RGB'),float)
don=np.asarray(Image.open('donor.png').convert('RGB').resize((215,420),Image.Resampling.LANCZOS),float)
w=np.asarray(Image.open('weight.png').convert('RGBA'))[:,:,3]
y,x=np.indices(w.shape)
# Preserve the vertical fixed link and chain above, without protecting the whole hook.
protect=(((x-123)/8.5)**2+((y-69)/31.0)**2<=1)|((y<53)&(x>102)&(x<150))
r=gaussian_filter(binary_dilation(w>=14,iterations=8).astype(float),2.0)
a=np.rint(r*255).astype('uint8');a[protect]=0;a[a<5]=0
anchor=(x>=30)&(x<=64)&(y>=125)&(y<=330)
delta=np.median((src-don)[anchor],axis=0);new=np.clip(np.rint(don+delta),0,255).astype('uint8')
layer=Image.fromarray(np.dstack((new,a)))
layer.save('wall-reveal.rgba.png')
orig=Image.fromarray(src.astype('uint8')).convert('RGBA')
off=Image.alpha_composite(orig,layer)
modified=(np.asarray(off)[:,:,:3]!=src).any(axis=2)
assert not modified[a==0].any() and not modified[protect].any()
sheet=Image.new('RGB',(430,420));sheet.paste(orig.convert('RGB'));sheet.paste(off.convert('RGB'),(215,0));sheet.save('off-proof.jpg',quality=91,optimize=True)
print(json.dumps(dict(changed=int(modified.sum()),support=int((a>0).sum()),protected=int(protect.sum()),delta=delta.tolist(),covered_bright=int(((w>128)&protect).sum()))))
