from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt,binary_dilation
import numpy as np,json
P=Image.open('src.png').convert('RGB'); O=np.array(P)
X,Y,W,H=1320,235,290,295
a=O[Y:Y+H,X:X+W]
D=Image.open('back-donor.png').convert('RGB')
d=np.array(D.resize((W,H),Image.Resampling.LANCZOS),dtype='float')
K=Image.open('crescent-key-rgba.png').convert('RGBA'); k=np.array(K)[:,:,3]>0
def poly(p):
 q=Image.new('L',(W,H));ImageDraw.Draw(q).polygon(p,fill=255);return np.array(q)>0
guard=poly([(112,19),(160,19),(175,55),(175,116),(200,110),(212,89),(240,88),(270,139),(277,197),(274,238),(251,263),(219,268),(206,247),(193,238),(160,247),(112,243),(85,236),(54,211),(36,174),(31,130),(43,101),(71,100),(100,141),(112,139)])
fix=poly([(59,203),(73,202),(79,205),(80,215),(94,227),(94,237),(84,239),(68,228),(59,219)])|poly([(177,207),(192,206),(196,203),(215,211),(215,243),(204,246),(181,227),(177,220)])
guard|=poly([(97,221),(112,227),(135,227),(160,223),(176,222),(177,235),(191,249),(192,265),(164,272),(123,273),(100,264),(95,248)])
guard=(guard|binary_dilation(k,iterations=2))&~fix
outer=(distance_transform_edt(~guard)>5)&(distance_transform_edt(~guard)<=16)&~binary_dilation(fix,iterations=13)
bias=np.median(a[outer].astype(float)-d[outer],axis=0)
d=np.clip(d+bias,0,255)
m=np.minimum(distance_transform_edt(guard)/8,1);m[k&~fix]=1
c=np.rint(a*(1-m[:,:,None])+d*m[:,:,None]).astype('uint8')
F=O.copy();F[Y:Y+H,X:X+W]=c
outside=np.any(a!=c,axis=2)&~guard
assert not outside.any() and np.array_equal(a[fix],c[fix])
OFF=Image.fromarray(F);OFF.save('empty-pressure-panel.png')
replay=OFF.copy();replay.paste(K,(X,Y),K)
e=np.abs(np.asarray(replay)[Y:Y+H,X:X+W].astype('int16')-a)
panel=Image.new('RGB',(W*3,H))
for j,i in enumerate((P,OFF,replay)):panel.paste(i.crop((X,Y,X+W,Y+H)),(W*j,0))
panel.save('on-off-replay.jpg',quality=95)
al=np.array(K)[:,:,3]
q=dict(source_size=P.size,donor_native_size=D.size,origin=[X,Y],dims=[W,H],gate=int(guard.sum()),changed=int(np.any(a!=c,axis=2).sum()),outside_gate=int(outside.sum()),fixed_bracket_guard_pixels=int(fix.sum()),fit_rgb_offset=bias.tolist(),donor_fit_support=int(outer.sum()),opaque_replay_peak=int(e[al==255].max()),partial_replay_mae=float(e[(al>0)&(al<255)].mean()),visible_source_shadow_kept_separate=False)
open('back-qc.json','w').write(json.dumps(q,indent=2)+'\n');print(q)
