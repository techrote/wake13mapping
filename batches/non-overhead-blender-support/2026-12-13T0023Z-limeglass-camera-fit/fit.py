from PIL import Image,ImageDraw
import math, json
src=Image.open('/tmp/lime0024.png').convert('RGB')
hero=Image.open('/tmp/lime-hero.png').convert('RGBA')
A=[complex(347,649),complex(466,640)];B=[complex(309,237),complex(551,207)]
M=(A[1]-A[0])/(B[1]-B[0]); C=A[0]-M*B[0]
checks={'bail pivot':(complex(250,652),complex(111,278)),
 'left foot':(complex(283,738),complex(201,446)), 'right foot':(complex(505,705),complex(598,339))}
rows={}
for k,(a,b) in checks.items():
 q=M*b+C
 rows[k]={'source':[a.real,a.imag],'hero':[b.real,b.imag],'predicted':[round(q.real,2),round(q.imag,2)],'residual_px':round(abs(q-a),2)}
o=dict(scale=abs(M),angle_deg=math.degrees(math.atan2(M.imag,M.real)),source_fit=[[x.real,x.imag] for x in A],hero_fit=[[x.real,x.imag] for x in B],witness=rows)
print(json.dumps(o,indent=2))
d=ImageDraw.Draw(src)
for p in A:d.ellipse((p.real-4,p.imag-4,p.real+4,p.imag+4),outline='#8dffff',width=2)
for a,b in checks.values():
 q=M*b+C
 d.line((a.real,a.imag,q.real,q.imag),fill='#ffdb48',width=2)
 d.ellipse((a.real-3,a.imag-3,a.real+3,a.imag+3),outline='white',width=2)
 d.ellipse((q.real-3,q.imag-3,q.real+3,q.imag+3),outline='#ffdb48',width=2)
src.crop((210,557,559,775)).resize((698,436)).save('source-fit.png')
