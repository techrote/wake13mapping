from PIL import Image,ImageDraw
from pathlib import Path
import numpy as np,json
src=Image.open('source.png').convert('RGB')
assert src.size==(1672,941)
xy=(700,638); size=(365,212)
w=src.crop((*xy,xy[0]+size[0],xy[1]+size[1]))
# Vertices recorded against the 3x native visual witness. Cast shadow below omitted.
pts=[(116,124),(121,105),(132,91),(150,80),(180,73),(220,68),(286,61),
(364,56),(451,51),(555,49),(654,45),(753,41),(860,34),(943,32),(991,36),(1013,44),
(1027,59),(1034,76),(1037,104),(1038,147),(1037,215),(1038,287),(1040,364),
(1042,435),(1040,517),(1035,558),(1028,582),(1013,599),(988,607),(949,609),
(929,604),(867,595),(788,582),(706,568),(634,554),(558,537),(493,523),(428,507),
(367,491),(307,473),(254,455),(208,440),(174,425),(149,413),(134,399),(123,387),
(117,366),(114,337),(113,293),(113,234),(114,170)]
s=8; mask=Image.new('L',(size[0]*s,size[1]*s))
ImageDraw.Draw(mask).polygon([(round(x*s/3),round(y*s/3)) for x,y in pts],fill=255)
mask=mask.resize(size,Image.Resampling.BOX)
raw=np.asarray(w).copy()
m=np.asarray(mask); raw[m==0]=0
out=Image.fromarray(np.dstack([raw,m]),'RGBA');out.save('near-keeper.png',optimize=True)
under=Image.new('RGB',(size[0]*3,size[1]))
under.paste(w,(0,0))
for i,color in enumerate(['#ebdece','#233744'],1):
 bg=Image.new('RGB',size,color);bg.paste(out,mask=mask);under.paste(bg,(size[0]*i,0))
under.save('edge-witness.jpg',quality=95)
on=(m==255); fringe=(m!=0)&(~on); delta=np.abs(raw.astype('int16')-np.asarray(w).astype('int16'))
capture={'source_size':src.size,'origin':xy,'size':size,'opaque_count':int(np.sum(on)),'partial':int(np.sum(fringe)),'exact_zero':int(np.sum(m==0)),'opaque_Rgb_mismatch':int(np.any(delta[on],axis=1).sum()),'mask_coord_hint':'3x display pixels, see mask.py', 'target_kind':'fixed keeper, not moving crescent', 'clean_backing':False}
Path('qc.json').write_text(json.dumps(capture,indent=2)+'\n');print(capture)
