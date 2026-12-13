from PIL import Image
import numpy as np,json
I=Image.open('source.png').convert('RGB')
B=I.copy();B.paste(Image.open('backing.png').convert('RGB'),(201,559))
A=Image.open('weight.png').convert('RGBA');P=A.getchannel('A')
box=P.getbbox();piece=A.crop(box);mask=piece.getchannel('A')
def comp(x,y,use_clear):
 out=(B if use_clear else I).copy();out.paste(piece,(box[0]+x,box[1]+y),mask);return out
rest=comp(0,0,True); test=comp(10,-28,True);ad=comp(10,-28,False)
S=np.asarray(I);O=np.asarray(P)
roi=(180,516,592,772)
M=np.zeros(O.shape,bool);x,y,X,Y=roi;M[y:Y,x:X]=True
new=np.zeros_like(O);x0,y0,x1,y1=box;new[y0-28:y1-28,x0+10:x1+10]=np.asarray(mask)
old=(O>=220)&(new==0)
a=np.asarray(test);raw=np.asarray(B)
data={
 'size':I.size, 'roi':roi,'offset':[10,-28],
 'rest_exact_opaque_pixels':int(np.all(np.asarray(rest)==S,axis=2)[O==255].sum()),
 'rest_total_opaque_pixels':int((O==255).sum()),
 'rest_total_changed':int(np.any(np.asarray(rest)!=S,axis=2).sum()),
 'ring_witness':{'rest_xy':[233,703],'shifted_xy':[243,675],'matches_backing':bool(np.array_equal(a[675,243],raw[675,243])),'alpha':int(new[675,243])},
 'lift_diff_outside_roi':int(np.any(a!=S,axis=2)[~M].sum()),
 'exposed_old_footprint':int(old.sum()),
 'exposed_exact_to_backing':int(np.all(a==raw,axis=2)[old].sum()),
 'wrong_control_old_pixels_retained':int(np.all(np.asarray(ad)==S,axis=2)[old].sum()),
 'rest_lift_repeated_exact':all(comp(0,0,True).tobytes()==rest.tobytes() and comp(10,-28,True).tobytes()==test.tobytes() for _ in range(5))
}
assert data['lift_diff_outside_roi']==0 and data['ring_witness']['matches_backing']
g=Image.new('RGB',(824,512))
for j,o in enumerate((I,rest,test,ad)):g.paste(o.crop(roi),(j%2*412,j//2*256))
g.save('check.jpg')
print(json.dumps(data,indent=2))
