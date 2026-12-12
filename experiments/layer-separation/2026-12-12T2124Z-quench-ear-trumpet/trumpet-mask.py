from PIL import Image,ImageDraw
import numpy as np,json
p=Image.open('quench-glass-listening-bay.png').convert('RGB')
assert p.size==(1672,941)
origin=(434,486); WH=(354,179)
# Picks made in native bench crop whose origin is (104,297).
pts=[(339,329),(340,320),(345,310),(350,302),(360,296),(370,296),(379,300),(386,308),
 (403,309),(416,306),(430,299),(447,286),(466,276),(489,268),(510,260),(526,251),(545,238),
 (555,226),(567,216),(576,204),(588,196),(600,194),(613,196),(625,201),(638,210),
 (648,222),(657,238),(663,254),(669,272),(672,290),(672,306),(669,321),(663,334),
 (653,345),(640,352),(628,355),(615,353),(600,349),(584,342),(568,335),(552,329),
 (533,322),(515,318),(498,316),(481,315),(461,317),(442,321),(426,330),(411,339),
 (394,343),(385,342),(380,351),(372,357),(363,360),(356,357),(348,350),(343,341)]
coords=[(x+104,y+297) for x,y in pts]; w,h=WH
S=8; mask=Image.new('L',(w*S,h*S)); ImageDraw.Draw(mask).polygon([((x-origin[0])*S,(y-origin[1])*S) for x,y in coords],fill=255)
mask=mask.resize(WH,Image.Resampling.BOX)
r=p.crop((origin[0],origin[1],origin[0]+w,origin[1]+h)); a=np.asarray(mask); rgb=np.asarray(r).copy();rgb[a==0]=0
z=Image.fromarray(np.dstack((rgb,a)),'RGBA'); z.save('ear-trumpet.png')
q=Image.new('RGB',(w*3,h)); q.paste(r,(0,0)); 
for i,c in enumerate(((20,27,31),(230,220,201)),1):
 q.paste(Image.alpha_composite(Image.new('RGBA',WH,(*c,255)),z).convert('RGB'),(i*w,0))
q.save('edge-mattes.jpg',quality=96)
assert np.array_equal(rgb[a==255],np.asarray(r)[a==255])
v={'origin':origin,'size':WH,'opaque_exact':int((a==255).sum()),'exact_zero':int((a==0).sum()),'partial':int(((a>0)&(a<255)).sum()),'source_vertices':coords,'fixed_surface_shadow_excluded':True,'contact_witness_pixels':[[467,655],[729,650]]}
open('qc-trumpet.json','w').write(json.dumps(v,indent=2)+'\n')
print({k:x for k,x in v.items() if k!='source_vertices'})
