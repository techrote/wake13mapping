from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt
import numpy as np
S=Image.open('crop.png').convert('RGBA')
D=Image.open('empty-donor.png').convert('RGB').resize(S.size,Image.Resampling.LANCZOS)
L=Image.new('L',S.size); q=ImageDraw.Draw(L)
q.polygon([(37,78),(42,60),(54,51),(74,49),(91,56),(100,63),(117,62),(142,55),(187,56),(205,51),(225,53),(242,58),(245,68),(241,79),(222,86),(200,84),(174,91),(148,96),(127,98),(109,95),(96,107),(87,121),(71,129),(57,126),(45,113),(40,96)],fill=255)
g=Image.new('L',S.size); w=ImageDraw.Draw(g)
w.polygon([(107,96),(123,91),(130,95),(138,149),(101,149)],fill=255)
w.polygon([(236,78),(254,75),(264,149),(236,149)],fill=255)
M=(np.asarray(L)>0)&(np.asarray(g)==0)
alpha=(np.minimum(1,distance_transform_edt(M)/3)*255).round().astype('uint8')
patch=D.convert('RGBA');patch.putalpha(Image.fromarray(alpha));patch.save('cradle-reveal.rgba.png')
R=S.copy();R.alpha_composite(patch)
A=np.array(S);B=np.array(R);d=np.any(A!=B,axis=2)
assert not (d&~M).any()
print('support, changed, guarded, outside',int(M.sum()),int(d.sum()),int((np.asarray(g)>0).sum()),int((d&~M).sum()))
T=Image.new('RGB',(580,153));T.paste(S.convert('RGB'),(0,0));T.paste(R.convert('RGB'),(290,0));T.resize((1160,306)).save('comparison.jpg',quality=93)
