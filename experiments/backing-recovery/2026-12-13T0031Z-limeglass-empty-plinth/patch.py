from PIL import Image,ImageFilter,ImageDraw
import numpy as np,json
source=Image.open('/tmp/lime0024/source.png').convert('RGB')
obj=Image.open('/tmp/lime0024/layer.png').getchannel('A')
d=Image.open('/tmp/lime-back-final.png').convert('RGB').resize((540,360),Image.Resampling.LANCZOS)
cut=obj.point(lambda k:255 if k>=8 else 0).filter(ImageFilter.MaxFilter(17))
draw=ImageDraw.Draw(cut)
# Contact shadow footprint, not a new swappable shadow layer.
draw.ellipse((217,720,383,751),fill=255); draw.ellipse((461,689,542,717),fill=255)
draw.polygon([(285,733),(298,708),(324,694),(382,682),(450,667),(513,665),(550,678),(552,700),(521,714),(470,718),(416,725),(353,734),(319,743)],fill=255)
m=cut.filter(ImageFilter.GaussianBlur(1.1))
bb=(201,559,573,761); c=(110,487,650,847)
b=source.copy();b.paste(d,c[:2],m.crop(c));b.crop(bb).save('backing-patch.png')
sa=np.asarray(source);ba=np.asarray(b);delta=np.any(sa!=ba,axis=2)
f=delta.copy();f[bb[1]:bb[3],bb[0]:bb[2]]=False
assert not f.any() and not delta[np.asarray(m)==0].any()
v=Image.new('RGB',(840,256))
for j,t in enumerate((source,b)):v.paste(t.crop((190,528,610,784)),(420*j,0))
v.save('pair.jpg')
q=dict(source=list(source.size),patch_bbox=bb,changed_pixels=int(delta.sum()),outside=0,ring_open_xy=[233,703])
print(json.dumps(q,indent=2))
