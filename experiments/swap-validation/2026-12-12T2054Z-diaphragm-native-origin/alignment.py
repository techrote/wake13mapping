from PIL import Image,ImageDraw
import numpy as np,json,hashlib
from pathlib import Path
pins={'plate.png':'5ba5a4eb1beb088e071d72903a7995c05f3307ac','empty.png':'d03197919e4549849a9c65b80011607069a65545','key.png':'0f5eac26ab45d77d76c969901a9a4174b538d2d4','shadow.png':'15ad294efad360e9b784b8ffe74069b345f4191d'}
for name,sha in pins.items():
 raw=Path(name).read_bytes()
 assert hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()==sha
plate,back=[Image.open(n).convert('RGB') for n in ('plate.png','empty.png')]
key,sha=[Image.open(n).convert('RGBA') for n in ('key.png','shadow.png')]
x,y=1320,235;w,h=key.size; crop=(x,y,x+w,y+h)
p=np.asarray(plate.crop(crop)).astype(np.int16);b=back.crop(crop).convert('RGBA')
barr=np.asarray(b)[:,:,:3];a=np.asarray(key)[:,:,3];sh=np.asarray(sha)[:,:,3]
protected=Image.new('1',key.size)
d=ImageDraw.Draw(protected)
d.polygon([(59,203),(73,202),(79,205),(80,215),(94,227),(94,237),(84,239),(68,228),(59,219)],fill=1)
d.polygon([(177,207),(192,206),(196,203),(215,211),(215,243),(204,246),(181,227),(177,220)],fill=1)
m=np.asarray(protected)
outside=np.ones((941,1672),bool);outside[y:y+h,x:x+w]=False
outside_changes=int(np.any(np.asarray(plate)!=np.asarray(back),axis=2)[outside].sum())
assert outside_changes==0
partial=(a>0)&(a<255)
fixed=Image.alpha_composite(b,sha)
assert not np.any(sh[m])
def trial(dx,dy,wrong=False):
 moved=Image.new('RGBA',key.size);moved.paste(key,(dx,dy))
 a2=np.asarray(moved)[:,:,3]
 v=Image.alpha_composite(Image.alpha_composite(b,moved),sha) if wrong else Image.alpha_composite(fixed,moved)
 z=np.asarray(v)[:,:,:3];err=np.abs(z.astype(np.int16)-p)
 return v,dict(dx=dx,dy=dy,guard_changed=int(np.any(z!=barr,axis=2)[m].sum()),
 edge_mae=float(err[partial].mean()),opaque_mae=float(err[a==255].mean()),
 lost_original_coverage=int(np.sum((a>=128)&(a2<128))),outside_both_layers_changed=int(np.any(z!=barr,axis=2)[(a2==0)&(sh==0)].sum()))
results=[trial(dx,dy)[1] for dy in range(-3,4) for dx in range(-3,4)]
assert all(x['outside_both_layers_changed']==0 for x in results)
on,baseline=trial(0,0); wrong,wrong_metrics=trial(0,0,True); adverse=max(results,key=lambda q:q['guard_changed'])
assert baseline['guard_changed']==0 and adverse['guard_changed']>0
off=b
board=Image.new('RGB',(w*3,h*2))
panels=[plate.crop(crop),off,on,wrong,trial(adverse['dx'],adverse['dy'])[0],trial(1,0)[0]]
for i,q in enumerate(panels): board.paste(q.convert('RGB'),(i%3*w,i//3*h))
board.save('registration.jpg',quality=96)
result={'input_git_blobs':pins,'crop_xywh':[x,y,w,h],'crop_outside_source_backing_mismatch':outside_changes,
 'guard_cells':int(m.sum()),'fixed_original_partial_cells':int(partial.sum()),'off_alpha_holes':int(np.sum(np.asarray(off)[:,:,3]!=255)),
 'baseline':baseline,'wrong_stack':wrong_metrics,'most_guard_changes':adverse,
 'passes_without_guard_changes':sum(x['guard_changed']==0 for x in results),'probes':results}
Path('qc.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='probes'},indent=2))
