from PIL import Image
import numpy as np,json
t=Image.open('matte0.png').getchannel('A')
ta=np.asarray(t)>127
yy,xx=np.nonzero(ta); L,T,R,B=int(xx.min()),int(yy.min()),int(xx.max()+1),int(yy.max()+1)
best=[]
for i,z in enumerate([1.0,.85,.73,.62]):
 p=Image.open(f'profile-{i}.png').getchannel('A')
 box=p.point(lambda c:255 if c>127 else 0).getbbox()
 tile=p.crop(box); W=R-L; H=round(tile.height*W/tile.width);tile=tile.resize((W,H),Image.Resampling.LANCZOS)
 tests=[]
 for u in range(-4,5):
  for v in range(-6,7):
   q=Image.new('L',t.size);q.paste(tile,(L+u,T+v));pa=np.asarray(q)>127
   IoU=float((pa&ta).sum()/(pa|ta).sum());tests.append((IoU,u,v,q))
 IoU,u,v,q=max(tests,key=lambda z:z[0]);best.append(dict(scale_above_spindle=z,iou=IoU,fit_scale_width_px=W,predicted_height_px=H,source_height_px=B-T,offset_px=[u,v]))
 qa=np.asarray(q)>127;em=np.zeros((t.height,t.width,3),np.uint8)+28; em[ta&qa]=(225,225,219);em[ta&~qa]=(247,92,39);em[qa&~ta]=(40,161,220);Image.fromarray(em).resize((576,276),Image.Resampling.NEAREST).save(f'overlay-{i}.png')
print(json.dumps(dict(target_image_crop_origin=[970,448],asset_opaque_extent=[L,T,R,B],trials=best,selected=max(range(len(best)),key=lambda i:best[i]['iou']),strict_calibration=False),indent=2))
