from PIL import Image,ImageDraw
import numpy as np,json
src=Image.open('source.png').convert('RGBA');bg=src.copy();bg.paste(Image.open('backing.png').convert('RGBA'),(201,559))
weight=Image.open('weight.png').convert('RGBA');shadow=Image.open('shadow.png').convert('RGBA')
s=np.asarray(src);b=np.asarray(bg);a=np.asarray(weight)[:,:,3];m=np.asarray(shadow)[:,:,3]
box=(199,535,590,767);x0,y0,x1,y1=box
outside=np.ones(a.shape,dtype=bool);outside[y0:y1,x0:x1]=False
tgt=(243,675)
def move(im,dx,dy):
 o=Image.new('RGBA',im.size);o.paste(im,(dx,dy));return o
def over(a,b,c):
 o=a.copy()
 for f in [b,c]:
  if f is not None:o.alpha_composite(f)
 return o
lift=move(weight,10,-28);wrong_shadow=move(shadow,10,-28)
l=np.asarray(lift)[:,:,3];dense=(a>=220)&(l==0)
moved=(np.asarray(wrong_shadow)[:,:,3]>0)&(l==0)
native=(m>0)&(l==0)
states=[('REST: shadow at its anchor',over(bg,shadow,weight)),('LIFT: contact shadow off',over(bg,None,lift)),('WRONG: shadow follows weight',over(bg,wrong_shadow,lift)),('WRONG: shadow left on table',over(bg,shadow,lift))]
q={'status':'PASS for separated shadow switch; HOLD for polished pickup', 'size':src.size,'roi':box,'offset':[10,-28], 'hole_xy':list(tgt),'records':{}}
g=Image.new('RGB',((x1-x0)*2,(y1-y0+26)*2),'#313238');gdraw=ImageDraw.Draw(g)
for k,(n,im) in enumerate(states):
 c=np.asarray(im);dx=(k%2)*(x1-x0);dy=(k//2)*(y1-y0+26)
 g.paste(im.crop(box).convert('RGB'),(dx,dy));gdraw.text((dx+10,dy+y1-y0+6),n,fill='white')
 q['records'][n]={'outside_changed_vs_source':int(np.any(c!=s,axis=2)[outside].sum()),'old_footprint_exact_background':int(np.all(c==b,axis=2)[dense].sum()),'old_footprint_samples':int(dense.sum()),'native_shadow_footprint_residual':int(np.any(c!=b,axis=2)[native].sum()),'moved_shadow_footprint_residual':int(np.any(c!=b,axis=2)[moved].sum()),'hole_matches_background':bool(np.all(c[tgt[1],tgt[0]]==b[tgt[1],tgt[0]]))}
assert q['records'][states[1][0]]['old_footprint_exact_background']==8319
assert q['records'][states[1][0]]['hole_matches_background']
assert q['records'][states[2][0]]['moved_shadow_footprint_residual']>0
assert q['records'][states[3][0]]['native_shadow_footprint_residual']>0
g.save('witness.jpg',quality=91);print(json.dumps(q,indent=2))
