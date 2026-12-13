from PIL import Image,ImageDraw
import json
im=Image.open('source.png').convert('RGB')
# Source-space outline. Transparent ring opening omits the room/floor,
# retaining only the portion visibly backed by the bronze weight.
outer=[(221,678),(229,667),(235,660),(235,650),(238,641),(247,638),(244,624),(244,611),(248,600),(254,591),(266,581),(283,577),(305,577),(316,578),(329,585),(340,596),(347,614),(355,620),(375,622),(401,617),(442,616),(449,615),(455,596),(461,584),(472,574),(489,570),(507,570),(521,575),(529,584),(537,599),(543,615),(549,628),(554,633),(549,645),(550,655),(545,678),(537,692),(526,701),(515,705),(498,704),(484,699),(473,688),(463,672),(455,669),(425,672),(380,674),(369,677),(360,678),(357,694),(350,714),(342,729),(330,738),(311,742),(285,742),(270,742),(262,738),(254,744),(241,742),(230,736),(223,726),(219,714),(218,704),(219,690)]
hole=[(232,672),(226,688),(225,704),(228,714),(235,725),(242,728),(251,731),(256,726),(262,719),(257,716),(247,713),(241,703),(237,692),(233,680)]
K=4;m=Image.new('L',(im.width*K,im.height*K));d=ImageDraw.Draw(m)
for pp,c in [(outer,255),(hole,0)]:d.polygon([(a*K,b*K) for a,b in pp],fill=c)
m=m.resize(im.size,Image.Resampling.LANCZOS)
out=Image.new('RGBA',im.size); out.paste(im,mask=m.point(lambda x:255 if x else 0));out.putalpha(m);out.save('layer.png')
h=m.histogram()
for color,name in [('#161b22','dark'),('#dfe0df','light')]:
 c=Image.new('RGBA',im.size,color);c.alpha_composite(out);c.crop((190,545,573,770)).convert('RGB').save(name+'.jpg')
data=dict(size=im.size,origin=[0,0],alpha_bbox=m.getbbox(),transparent=h[0],opaque=h[255],partial=sum(h[1:255]),ring_open=m.getpixel((233,703)),solid=m.getpixel((290,650)))
assert data['ring_open']==0 and data['solid']==255
open('qc.json','w').write(json.dumps(data,indent=2)+'\n')

