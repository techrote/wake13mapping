from PIL import Image,ImageDraw
import numpy as np
import json
from pathlib import Path
orig=Image.open('plate.png').convert('RGBA').crop((1190,398,1480,648))
weight=Image.open('weight.png').convert('RGBA')
patch=Image.open('patch.png').convert('RGBA')
empty=Image.alpha_composite(orig,patch)
naive=Image.alpha_composite(empty,weight)
mask=Image.new('L',orig.size)
a=np.asarray(orig)
# Traced on unscaled source by the ceramic-to-brass transition in the central pan;
# explicit conservative inward offset so the matte contains no old weight color.
anchors=[(0,182),(45,185),(65,185),(86,187),(110,188),(140,188),(170,188),(190,187),(225,187),(280,183),(289,183)]
ys=np.ceil(np.interp(np.arange(290),*[np.array(anchors)[:,i] for i in (0,1)])).astype(int)
for x,y in enumerate(ys):ImageDraw.Draw(mask).line((x,int(y),x,249),fill=255)
m=np.asarray(mask)>0
seated=Image.composite(orig,naive,mask)
assert np.array_equal(np.asarray(seated)[m],a[m])
def arr(im):return np.asarray(im.convert('RGB'))
A,B,C,D=[arr(x) for x in (orig,empty,naive,seated)]
al=np.asarray(weight)[:,:,3];pa=np.asarray(patch)[:,:,3]
hole=np.zeros(al.shape,bool);hole[60:94,94:158]=True;hole&=(al==0)&(pa==0)
stats=dict(origin=[1190,398],dimensions=list(orig.size),trace_anchors=anchors,
alpha_zero=int((al==0).sum()),alpha_partial=int(((al>0)&(al<255)).sum()),
fore_pixels=int(m.sum()),empty_changed_under_matte=int((np.any(A!=B,axis=2)&m).sum()),fore_damaged_naive=int((np.any(A!=C,axis=2)&m).sum()),fore_damaged_seated=int((np.any(A!=D,axis=2)&m).sum()),
fore_rows_188_249_exact=int((np.all(A==D,axis=2)[188:]).sum()),confident_zero_handle_samples=int(hole.sum()),handle_changed=int((np.any(A!=D,axis=2)&hole).sum()),
empty_changes_outside_reveal=int((np.any(A!=B,axis=2)&(pa==0)).sum()),ordering_changed_pixels=int(np.any(C!=D,axis=2).sum()))
assert stats['fore_damaged_seated']==0 and stats['handle_changed']==0 and stats['empty_changes_outside_reveal']==0
Path('metrics.json').write_text(json.dumps(stats,indent=2)+'\n')
mask.save('foreground-mask.png');seated.save('reseated.png')
proof=Image.new('RGB',(290*5,276),'#101920');draw=ImageDraw.Draw(proof)
diff=(np.any(C!=D,axis=2)*255).astype('uint8')
heat=D.copy();heat[diff>0]=[255,96,59]
for i,(name,im) in enumerate(zip(['Original','Empty pan','Naive re-seat','Foreground re-seat','Pixels restored'],[orig,empty,naive,seated,Image.fromarray(heat)])):
 proof.paste(im.convert('RGB'),(290*i,26));draw.text((290*i+9,7),name,fill='white')
proof.save('proof.jpg',quality=95)
print(json.dumps(stats,indent=2))
