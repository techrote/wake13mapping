from PIL import Image,ImageDraw,ImageFilter
import numpy as np,json
S=Image.open('root.png').convert('RGB')
D=Image.open('donor.png').convert('RGB').resize(S.size,Image.Resampling.LANCZOS)
# Explicit silhouette guards: hook opening and pan lip stay exactly source.
M=Image.new('L',S.size);w=ImageDraw.Draw(M)
w.polygon([(75,98),(76,64),(83,49),(98,42),(159,42),(173,48),(180,59),(179,102),(159,102),(161,68),(156,61),(99,60),(91,68),(92,102)],fill=255)
w.polygon([(79,98),(96,93),(159,94),(174,99),(186,107),(191,183),(190,186),(65,185),(66,111)],fill=255)
M=M.filter(ImageFilter.GaussianBlur(1.1))
a=np.array(M);a[188:,:]=0;a[65:90,104:151]=0
M=Image.fromarray(a)
P=D.convert('RGBA');P.putalpha(M);P.save('pan-reveal.rgba.png')
R=Image.alpha_composite(S.convert('RGBA'),P).convert('RGB')
s=np.array(S);r=np.array(R);df=np.any(s!=r,axis=2)
assert not (df&(a==0)).any() and not df[188:,:].any()
out=Image.new('RGB',(870,250));out.paste(S,(0,0));out.paste(D,(290,0));out.paste(R,(580,0));out.save('proof.jpg',quality=94)
stats=dict(change=int(df.sum()),support=int((a>0).sum()),protected_front_rows=[188,250],unchanged_front=int((~df[188:]).sum()),preserved_hole_pixels=int((~df[65:90,104:151]).sum()))
print(stats)
open('metrics.json','w').write(json.dumps(stats,indent=2)+'\n')
