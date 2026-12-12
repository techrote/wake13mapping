from PIL import Image
import numpy as np,json
s=Image.open('weight-crop.png').convert('RGB')
d=Image.open('donor.png').convert('RGBA')
a=np.asarray(d).copy();a[a[:,:,3]<9]=0
im=Image.fromarray(a); bb=im.getbbox(); d=im.crop(bb).resize((125,337),Image.Resampling.LANCZOS)
v=np.asarray(d).copy();v[v[:,:,3]<8]=0
out=Image.new('RGBA',(215,420));out.paste(Image.fromarray(v),(66,67));out.save('weight.rgba.png')
sheet=Image.new('RGB',(645,420));sheet.paste(s)
for n,c in [(1,(232,228,220,255)),(2,(11,16,24,255))]:
 sheet.paste(Image.alpha_composite(Image.new('RGBA',out.size,c),out).convert('RGB'),(215*n,0))
sheet.save('preview.jpg',quality=90,optimize=True)
al=np.asarray(out)[:,:,3]
print(json.dumps(dict(zero=int((al==0).sum()),partial=int(((al>0)&(al<255)).sum()),solid=int((al==255).sum()),max=int(al.max()),bbox=out.getbbox(),throat=[int(al[y,x]) for x,y in [(121,104),(113,115),(111,120)]])))
