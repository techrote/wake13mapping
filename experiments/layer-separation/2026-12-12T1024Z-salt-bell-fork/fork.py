from PIL import Image, ImageDraw
import numpy as np,json
i=Image.open('source.png').convert('RGB');a=np.array(i)
x0,y0,x1,y1=858,586,1630,868
shape=[(60,248),(61,229),(71,216),(89,204),(112,194),(139,189),(178,187),(215,185),(257,180),(292,172),(319,164),(336,152),(342,135),(351,126),(378,115),(423,105),(482,91),(543,77),(607,63),(673,53),(721,43),(738,47),(741,54),(740,68),(734,74),(698,83),(637,98),(572,114),(509,128),(452,142),(404,155),(384,158),(380,152),(378,144),(381,152),(392,161),(410,168),(437,167),(460,164),(500,153),(551,137),(602,124),(660,111),(711,97),(755,86),(791,76),(806,80),(811,86),(810,103),(805,110),(768,120),(706,137),(646,153),(587,169),(525,186),(466,204),(436,213),(411,216),(371,216),(344,215),(310,220),(276,231),(248,244),(227,256),(208,273),(189,294),(172,302),(147,307),(120,307),(96,300),(76,286),(65,270)]
def xy(p):return (p[0]+810-x0,p[1]+555-y0)
m=Image.new('L',((x1-x0)*4,(y1-y0)*4));ImageDraw.Draw(m).polygon([(4*x,4*y) for x,y in map(xy,shape)],fill=255)
m=m.resize((x1-x0,y1-y0),Image.Resampling.BOX); matte=np.array(m);rgb=a[y0:y1,x0:x1]; output=np.dstack((np.where(matte[...,None]>0,rgb,0),matte));assert np.array_equal(output[matte>0,:3],rgb[matte>0])
layer=Image.fromarray(output);layer.save('fork.png')
for name,c in [('dark','#192534'),('light','#e3ded1')]:
 im=Image.new('RGBA',layer.size,c);im.alpha_composite(layer);im.convert('RGB').save(name+'.png')
w=(1250-x0,712-y0);assert matte[w[1],w[0]]==0
print(json.dumps(dict(origin=[x0,y0],size=layer.size,opaque=int((matte==255).sum()),partial=int(((matte>0)&(matte<255)).sum()),transparent=int((matte==0).sum()),open_prong_witness_scene=[1250,712],grip_spot_scene=[940,802]),indent=2))
