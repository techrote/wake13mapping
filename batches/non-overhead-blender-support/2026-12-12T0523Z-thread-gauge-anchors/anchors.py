from PIL import Image,ImageDraw
import numpy as np,sys,json
marks=['pivot','hanging eye','last chain link','left reel','right reel','lamp cap']
orig=[(1252,459),(1536,101),(1535,232),(720,436),(951,488),(820,175)]
near=[(1010,544),(1403,68),(1413,240),(300,463),(622,552),(450,155)]
a=np.array(orig,float);b=np.array(near,float)
X=a-a.mean(0);Y=b-b.mean(0)
u,s,v=np.linalg.svd(X.T@Y);R=u@v
scale=s.sum()/np.sum(X*X)
fit=X@R*scale+b.mean(0)
errors=np.linalg.norm(fit-b,axis=1)
print(json.dumps({'marks':[[n,*ai,*bi,round(float(di),1)] for n,ai,bi,di in zip(marks,orig,near,errors)],'rms':float(np.sqrt(np.mean(errors*errors))),'scale':float(scale)}))
o=Image.new('RGB',(1672,471))
colors=['#2bffd7','#ff60cf','#ffee71','#76d4ff','#ff964d','#b6fa75']
for i,(f,pts) in enumerate(zip(sys.argv[1:],(orig,near))):
  im=Image.open(f).convert('RGB').resize((836,471),Image.Resampling.LANCZOS)
  d=ImageDraw.Draw(im)
  for j,(x,y) in enumerate(pts):
    x/=2;y/=2;c=colors[j];d.line((x-10,y,x+10,y),fill=c,width=2);d.line((x,y-10,x,y+10),fill=c,width=2);d.text((x+9,y+3),str(j+1),fill=c,stroke_width=1,stroke_fill='black')
  o.paste(im,(i*836,0))
o.save('anchor-proof.jpg',quality=93,optimize=True)
