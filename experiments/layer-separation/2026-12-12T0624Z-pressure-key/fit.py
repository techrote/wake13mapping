from PIL import Image
import numpy as np
src=Image.open('key-source.png').convert('RGB')
donor=Image.open('key-donor.png').convert('RGBA')
fit=donor.resize(src.size,Image.Resampling.LANCZOS)
fit.save('pressure-key.rgba.png')
A=np.asarray(fit)[:,:,3]
pts=np.array([[134,162],[213,151],[474,140]],float)*np.array([290/580,153/306])
expected=np.array([[68,86],[107,78],[235,69]])
print('anchor residuals',np.linalg.norm(pts-expected,axis=1))
print('alpha clear partial opaque',int((A==0).sum()),int(((A>0)&(A<255)).sum()),int((A==255).sum()), 'bbox alpha>=245',Image.fromarray(np.uint8(A>=245)).getbbox())
sheet=Image.new('RGB',(870,153));sheet.paste(src,(0,0))
for j,col in enumerate(('#252a37','#c2b6af')):
 b=Image.new('RGBA',fit.size,col);b.alpha_composite(fit);sheet.paste(b.convert('RGB'),((j+1)*290,0))
sheet.resize((1305,230)).save('comparison.jpg',quality=93)
