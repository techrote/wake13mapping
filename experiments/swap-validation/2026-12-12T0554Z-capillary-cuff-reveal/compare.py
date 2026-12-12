from PIL import Image,ImageDraw
import numpy as np
o=(384,230)
I,A,B=[Image.open(n+'.png').convert('RGBA') for n in ('plate','cuff','reveal')]
a,b=[np.asarray(x)[:,:,3] for x in (A,B)]
x,y=o; w,h=A.size
assert B.size==A.size==(186,259)
def overlay(i,p):
 c=i.copy(); c.alpha_composite(p,o); return c
O=overlay(I,B); N=overlay(O,A)
U=np.zeros((I.height,I.width),bool);U[y:y+h,x:x+w]=(a>0)|(b>0)
for n,img in [('off',O),('on',N)]:
 d=np.any(np.asarray(img)!=np.asarray(I),axis=2); print(n,int(d.sum()),int((d&~U).sum()))
 assert not (d&~U).any()
old=I.crop((x,y,x+w,y+h));off=O.crop((x,y,x+w,y+h));new=N.crop((x,y,x+w,y+h))
n=np.any(np.asarray(off)!=np.asarray(new),axis=2)
print('on outside cuff',int((n&(a==0)).sum()),'hard cuff outside reveal',int(((a>=192)&(b==0)).sum()),'clear reveal not covered',int(((a==0)&(b>0)).sum()))
assert not (n&(a==0)).any()
for i in (a,b): print('alpha 0/partial/255',int((i==0).sum()),int(((i>0)&(i<255)).sum()),int((i==255).sum()))
sheet=Image.new('RGB',(1116,826),'#1c1921')
for j,(g,m) in enumerate(zip((I,O,N),(old,off,new))):
 t=g.convert('RGB');t.thumbnail((372,280));sheet.paste(t,(j*372,0))
 sheet.paste(m.convert('RGB').resize((372,518),Image.Resampling.NEAREST),(j*372,215))
 matte=Image.new('RGBA',A.size,'#9693a2');matte.alpha_composite(A)
 if j==2:sheet.paste(matte.convert('RGB').resize((62,86)),(2*372+303,733))
 draw=ImageDraw.Draw(sheet);draw.text((j*372+12,744),('ORIGINAL','OFF / REVEAL','ON / REGISTERED CUFF')[j],fill='white')
sheet.save('comparison.jpg',quality=93)
