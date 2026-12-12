"""Compose a fixed native-pixel donor aperture; never replace the parent globally."""
from PIL import Image, ImageDraw
import numpy as np
from scipy.ndimage import distance_transform_edt
from pathlib import Path
import json
d=Path(__file__).resolve().parent
ox,oy=345,365
cx,cy=434-ox,486-oy
p=Image.open(d/'parent.png').convert('RGB')
donor=Image.open(d/'registered-donor.png').convert('RGB')
plate=p.crop((ox,oy,ox+512,oy+384))
assert donor.size==plate.size==(512,384)
mask=Image.new('L',plate.size)
part=Image.open(d/'prop.png').getchannel('A')
mask.paste(part,(cx,cy))
active=np.asarray(mask)>0
shadow=Image.new('L',plate.size)
ImageDraw.Draw(shadow).polygon([(82,276),(127,263),(209,259),(253,256),(306,255),(361,268),(421,267),(440,269),(434,291),(421,300),(359,307),(287,298),(235,292),(172,293),(131,300),(95,301),(81,291)],fill=255)
shadow=np.asarray(shadow)>0
support_distance=distance_transform_edt(~(active|shadow))
weight=np.clip((12-support_distance)/8,0,1)
mask8=np.uint8(np.round(weight*255))
m=Image.fromarray(mask8)
changed=Image.composite(donor,plate,m)
out=p.copy()
out.paste(changed,(ox,oy))
guard=np.zeros((p.height,p.width),bool);guard[oy:oy+384,ox:ox+512]=mask8!=0
delta=np.any(np.asarray(out)!=np.asarray(p),axis=-1)
assert not np.any(delta&~guard)
assert np.all(mask8[active]==255)
out.save(d/'empty-bench.png')
m.save(d/'donor-mask.png')
pr=Image.new('RGB',(1024,384));pr.paste(plate);pr.paste(changed,(512,0));pr.save(d/'proof.jpg',quality=91)
qa={'canvas':list(p.size),'crop_origin':[ox,oy],'crop_size':[512,384], 'prop_alpha_origin':[434,486],
'changed_pixels':int(delta.sum()),'outside_mask_changed':int((delta&~guard).sum()),'mask_nonzero':int(guard.sum()),
'old_prop_support':int(active.sum()),'old_prop_full_replacement':int((active&(mask8==255)).sum()),
'guard_fixture_x831_1167_y302_704_changed':int(delta[302:704,831:1167].sum()),
'shadow':'Approximate selected footprint removed in this donor trial; detached contact-shadow asset not authored'}
assert qa['guard_fixture_x831_1167_y302_704_changed']==0
(d/'qa.json').write_text(json.dumps(qa,indent=2)+'\n')
