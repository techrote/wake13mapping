from PIL import Image,ImageDraw,ImageFilter
import numpy as np, json
P=Image.open('plate.png').convert('RGBA')
xy=(344,514); a=P.crop((344,514,634,667)); b=Image.open('reveal.png'); k=Image.open('key.png')
assert (a.size,b.size,k.size)==((290,153),)*3 and b.mode==k.mode=='RGBA'
off=Image.alpha_composite(a,b)
naive=Image.alpha_composite(off,k)
# Use only verified front faces of the fixed cradle, avoiding old key pixels.
mask=Image.new('L',a.size);d=ImageDraw.Draw(mask)
d.polygon([(110,98),(124,95),(130,95),(133,125),(129,148),(107,151),(107,114)],fill=255)
d.polygon([(241,78),(248,76),(254,77),(258,107),(257,123),(245,127),(241,124)],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(.55))
front=off.copy();front.putalpha(mask)
fitted=Image.alpha_composite(naive,front)
m=lambda i:np.asarray(i)
diff=lambda i,j:np.any(m(i)!=m(j),axis=2)
assert not (diff(naive,fitted)&(m(mask)==0)).any()
assert not (diff(off,fitted)&(m(mask)==255)).any()
full=P.copy();full.paste(fitted,xy); outside=np.ones((941,1672),bool);outside[514:667,344:634]=False
assert not (diff(P,full)&outside).any()
vals=dict(origin=xy,native_crop=a.size,key_zero_alpha=int((m(k)[:,:,3]==0).sum()),front_core_pixels=int((m(mask)==255).sum()),naive_changes_within_front_core=int((diff(off,naive)&(m(mask)==255)).sum()),matte_adjustments=int(diff(naive,fitted).sum()),whole_plate_outside_changes=0)
print(vals);open('result.json','w').write(json.dumps(vals,indent=2)+'\n')
p=Image.new('RGB',(1160,612))
for i,z in enumerate((a,off,naive,fitted)):p.paste(z.convert('RGB').resize((580,306),Image.Resampling.NEAREST),(i%2*580,i//2*306))
p.save('swap-proof.jpg',quality=94)
front.save('front-witness.rgba.png')
