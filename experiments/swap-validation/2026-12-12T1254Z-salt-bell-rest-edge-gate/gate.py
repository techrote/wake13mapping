import json,numpy as np
from PIL import Image
s=Image.open('original.png').convert('RGB');c=Image.open('assembled-study.png').convert('RGB');ai=Image.open('fork.png').convert('RGBA');shadow=np.asarray(Image.open('shadow-estimate.png'))[:,:,3]
a=np.zeros((941,1672),dtype=np.uint8);a[586:868,858:1630]=np.asarray(ai)[:,:,3]
e=np.abs(np.asarray(s).astype(int)-np.asarray(c).astype(int)).max(axis=2)
masks={'opaque_fork':a==255,'feathered_fork':(a>0)&(a<255),'shadow_only':(a==0)&(shadow>0),'open_prong_7px':np.zeros(a.shape,dtype=bool)}
masks['open_prong_7px'][709:716,1247:1254]=True
r={n:{'pixels':int(m.sum()),'differing':int((m&(e>0)).sum()),'max_channel_error':int(e[m].max(initial=0)),'diff_gt_8':int((m&(e>8)).sum())} for n,m in masks.items()}
r['alpha_at_open_prong']=int(a[712,1250]);r['alpha_at_grip']=int(a[802,940]);r['shadow_foreground_intersection']=int(((a>0)&(shadow>0)).sum())
assert not r['opaque_fork']['differing'] and not r['shadow_foreground_intersection']
open('gate.json','w').write(json.dumps(r,indent=2)+'\n');print(r)
v=Image.fromarray(np.uint8(np.clip(e*5,0,255)))
v.crop((858,586,1630,868)).save('difference.png')
