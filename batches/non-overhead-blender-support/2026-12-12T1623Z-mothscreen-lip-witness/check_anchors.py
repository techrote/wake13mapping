from PIL import Image,ImageDraw
import numpy as np,json,math
matte=np.asarray(Image.open('matte.png'))[:,:,3]>127
y,x=np.where(matte);X,Y,R,B=x.min(),y.min(),x.max()+1,y.max()+1
refs=[(1010.75,472.0),(1090.5,472.75)]
def raw(n):return Image.open(n).getchannel('A')
runs=[]
for i,c in enumerate(json.load(open('camera.json'))):
 a=raw(f'{i}-bobbin.png');u,v,w,h=a.point(lambda x:255 if x>127 else 0).getbbox()
 scale=(R-X)/(w-u);H=round((h-v)*scale);shape=a.crop((u,v,w,h)).resize((R-X,H),Image.Resampling.LANCZOS)
 best=(-1,0,0)
 for dx in range(-4,5):
  for dy in range(-6,7):
   mx=Image.new('L',(144,69));mx.paste(shape,(X+dx,Y+dy));p=np.asarray(mx)>127
   score=(p&matte).sum()/(p|matte).sum()
   if score>best[0]:best=(score,dx,dy)
 score,dx,dy=best;anchors=[]
 for n,t in zip(('left','right'),refs):
  yy,xx=np.where(np.asarray(raw(f'{i}-{n}.png'))>127); yr=int(yy.min());xr=float(np.median(xx[yy<=yr+3]))
  p=(970+X+dx+(xr-u)*scale,448+Y+dy+(yr-v)*scale)
  anchors.append(dict(projected_xy=p,observed_xy=t,delta_px=(p[0]-t[0],p[1]-t[1]),error_px=math.dist(t,p)))
 runs.append(dict(camera_xz_m=c,iou=float(score),translate=[dx,dy],height_px=H,anchors=anchors,avg_lip_error_px=sum(s['error_px'] for s in anchors)/2))
r=min(runs,key=lambda a:a['avg_lip_error_px']);out=Image.open('plate.png').crop((947,431,1137,534)).resize((760,412),Image.Resampling.NEAREST)
d=ImageDraw.Draw(out)
for p in r['anchors']:
 for k,col in [('observed_xy','#fa9738'),('projected_xy','#5eeeff')]:
  x,y=[(p[k][0]-947)*4,(p[k][1]-431)*4];d.ellipse((x-4,y-4,x+4,y+4),fill=col)
out.save('lip-witness.png')
open('qc.json','w').write(json.dumps(runs,indent=2,default=float)+'\n')
print([(r['camera_xz_m'],round(r['iou'],3),round(r['avg_lip_error_px'],1)) for r in runs]);print(r)
