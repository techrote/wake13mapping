from PIL import Image, ImageDraw
import numpy as np,json
from pathlib import Path
P=Image.open('crop.png').convert('RGBA')
outline=[(66,112),(69,95),(79,80),(91,70),(110,63),(126,64),(140,77),(153,80),(166,88),(184,108),(195,124),(193,130),(188,135),(192,144),(204,154),(215,169),(221,178),(221,190),(215,207),(203,219),(185,228),(170,232),(156,228),(146,220),(141,211),(136,202),(144,197),(139,190),(134,181),(126,176),(114,176),(106,170),(91,153),(80,139),(71,126)]
G=Image.new('L',(P.width*4,P.height*4))
ImageDraw.Draw(G).polygon([(x*4,y*4) for x,y in outline],fill=255)
A=np.asarray(G.resize(P.size,Image.Resampling.LANCZOS)).copy();A[A<8]=0
q=P.copy();q.putalpha(Image.fromarray(A));q.save('visible-cylinder.rgba.png')
C=np.asarray(P);Q=np.asarray(q)
assert ((C[:,:,:3]==Q[:,:,:3]).all(2)|(A==0)).all()
toe=[(119,184),(124,192),(130,199),(114,207)]
assert all(A[y,x]==0 for x,y in toe)
def matte(i,col):
 x=Image.new('RGBA',i.size,(*col,255));x.alpha_composite(i);return x.convert('RGB')
proof=Image.new('RGB',(840,320));proof.paste(P.convert('RGB'),(0,0));proof.paste(matte(q,(25,34,47)),(280,0));proof.paste(matte(q,(215,208,191)),(560,0));proof.save('visible-proof.jpg',quality=94)
stats=dict(native_crop_origin=[640,255],native_crop_size=P.size,body_axis_local=[(104,85),(188,201)],bbox=q.getchannel('A').getbbox(),nonzero=int((A>0).sum()),zero=int((A==0).sum()),opaque=int((A==255).sum()),toe_fixed_samples=toe,source_rgb_exact=True,visible_trace=outline)
Path('trace.json').write_text(json.dumps(stats,indent=2)+'\n')
