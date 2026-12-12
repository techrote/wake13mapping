from PIL import Image,ImageDraw,ImageFilter
import numpy as np
from scipy.ndimage import label,distance_transform_edt
src=Image.open('handle-reference.png').convert('RGB')
don=Image.open('handle-donor.png').convert('RGBA')
# Preserve close foreground baked color; use original outline as matte, not changed donor pixels.
poly=[(29,64),(32,61),(38,61),(43,64),(48,64),(75,54),(99,45),(104,45),
(106,41),(113,39),(117,38),(125,39),(139,34),(157,30),(174,26),(185,26),
(193,29),(198,34),(200,40),(198,45),(194,50),(184,55),(174,58),(162,60),
(149,61),(135,60),(125,59),(116,59),(110,61),(105,57),(101,54),(97,53),
(70,63),(50,69),(44,72),(42,77),(38,81),(33,80),(30,78),(28,73)]
m=Image.new('L',(636,306))
ImageDraw.Draw(m).polygon([(3*x,3*y) for x,y in poly],fill=255)
m=m.resize(src.size,Image.Resampling.LANCZOS)
a=np.asarray(m).copy()
a[a<9]=0
assert a[70,37]>240 and a[37,180]>240 and a[28,35]==0
o=src.convert('RGBA');o.putalpha(Image.fromarray(a));o.save('handle-native.rgba.png')
print('handle',int((a>0).sum()),int((a==255).sum()),o.getbbox(),'donor',don.size,don.getbbox())
