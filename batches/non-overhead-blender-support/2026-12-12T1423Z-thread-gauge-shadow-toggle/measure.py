from PIL import Image
import numpy as np,json
r=json.load(open('camera.json'));x,y,X,Y=r['hanger_box']
a,b=[np.asarray(Image.open(n+'.png').convert('RGBA')) for n in ['without','with']]
d=a[:,:,:3].astype(int)-b[:,:,:3]; a_valid=(a[:,:,3]==255)&(b[:,:,3]==255)
dc=d[y:Y,x:X];valid=a_valid[y:Y,x:X]
m=dc[valid]; mm=np.max(np.abs(m),axis=1)
r.update(opaque_pixels=int(valid.sum()),changed_opaque=int((mm>0).sum()),gt2_opaque=int((mm>2).sum()),gt8_opaque=int((mm>8).sum()),mean_delta=float(abs(m).mean()) if len(m) else 0,alpha_changes=int(np.count_nonzero(a[:,:,3]!=b[:,:,3])))
roi=(x-14,y-12,X+10,Y+10); pane=Image.new('RGB',((roi[2]-roi[0])*3,roi[3]-roi[1]),'#262334')
for i,n in enumerate(['without','with']):
 c=Image.open(n+'.png').convert('RGBA').crop(roi);pane.paste(c,(i*c.width,0),c)
q=d[roi[1]:roi[3],roi[0]:roi[2],:]; hot=np.uint8(np.clip(abs(q)*12,0,255));pane.paste(Image.fromarray(hot),(2*c.width,0));pane.resize((pane.width*2,pane.height*2)).save('contact-preview.jpg',quality=95)
print(json.dumps(r,indent=2))
