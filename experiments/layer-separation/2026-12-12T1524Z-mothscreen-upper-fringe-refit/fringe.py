from PIL import Image
import numpy as np,json
P=np.array(Image.open('base.png').convert('RGB'))[448:517,970:1114].astype(float)
B=np.array(Image.open('off.png').convert('RGB'))[448:517,970:1114].astype(float)
o=Image.open('bobbin.png').convert('RGBA');F=np.array(o); A=F[:,:,3];a=A/255.;alpha=a[:,:,None]
y,x=np.mgrid[:69,:144];zone=(A>0)&(A<255)&(y>=4)&(y<22)&(x>=48)&(x<116)
def replay(c):return np.rint(c*alpha+B*(1-alpha))
before=abs(replay(F[:,:,:3])-P)
pred=(P-B*(1-alpha))/np.maximum(alpha,1/255)
out=F.copy();delta=np.clip(pred-F[:,:,:3],-40,40)
out[:,:,:3][zone]=np.uint8(np.rint(np.clip(F[:,:,:3]+delta,0,255))[zone])
after=abs(replay(out[:,:,:3])-P)
changed=(out!=F).any(2);assert np.array_equal(out[:,:,3],A) and not np.any(changed&~zone)
n=Image.fromarray(out);n.save('bobbin-upper-refit.png')
for bg,name in [('#252834','dark'),('#e0d7cc','light')]:
 vs=[]
 for c in [o,n]:
  k=Image.new('RGBA',o.size,bg);k.alpha_composite(c);vs.append(np.asarray(k.convert('RGB')))
 Image.fromarray(np.concatenate(vs,1)).resize((864,207),Image.Resampling.NEAREST).save(name+'.jpg',quality=94)
print(json.dumps(dict(origin=[970,448],crop=[144,69],changed=int(changed.sum()),upper_fringe_samples=int(zone.sum()),maximum_rgb_adjustment=40,upper_mae=[float(before[zone].mean()),float(after[zone].mean())],whole_fringe_mae=[float(before[(A>0)&(A<255)].mean()),float(after[(A>0)&(A<255)].mean())],outside_gate_differences=0,alpha_exact=True),indent=2))
