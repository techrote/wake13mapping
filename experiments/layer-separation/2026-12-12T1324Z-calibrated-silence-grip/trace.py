from PIL import Image,ImageDraw
from pathlib import Path
import hashlib,json,sys
src=Image.open(sys.argv[1]).convert("RGB")
out=Path(sys.argv[2])
origin=(380,550); size=(210,100)
# Hand-traced at 3× native display scale, excluding both foreground saddle supports.
points=[(25,144),(28,113),(39,88),(56,65),(73,54),(96,48),(113,51),(130,59),(146,72),(156,88),(165,89),(177,84),(196,80),(220,78),(250,78),(275,77),(305,74),(335,73),(375,76),(421,76),(464,73),(495,72),(505,63),(519,57),(536,59),(553,69),(566,68),(579,63),(592,65),(607,74),(613,85),(616,100),(614,121),(596,123),(588,136),(566,143),(553,152),(538,158),(520,155),(508,146),(483,148),(457,153),(425,158),(397,164),(368,170),(341,180),(312,186),(282,192),(276,175),(243,176),(222,180),(220,187),(209,188),(199,185),(192,197),(178,205),(167,205),(160,220),(149,240),(135,254),(120,263),(102,267),(85,266),(66,259),(49,246),(36,228),(29,205),(25,180)]
mask=Image.new("L",(size[0]*12,size[1]*12)); ImageDraw.Draw(mask).polygon([(x*4,y*4) for x,y in points],fill=255)
mask=mask.resize(size,Image.Resampling.BOX)
crop=src.crop((*origin,origin[0]+size[0],origin[1]+size[1]))
rgba=crop.convert("RGBA");rgba.putalpha(mask); rgba.save(out/"grip-rgba.png")
for name,c in [('light',236),('dark',23)]:
 bg=Image.new("RGBA",size,(c,c,c,255));Image.alpha_composite(bg,rgba).convert("RGB").resize((630,300),Image.Resampling.NEAREST).save(out/(name+".png"))
h=mask.histogram(); print(json.dumps(dict(origin=origin,dimensions=size,bbox=mask.getbbox(),transparent=h[0],partial=sum(h[1:255]),opaque=h[255],source_rgb_exact=rgba.convert("RGB").tobytes()==crop.tobytes())))
