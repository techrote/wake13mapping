import numpy as np, json
from scipy.spatial.transform import Rotation
from scipy.optimize import least_squares
from math import atan2,asin
world=np.array([[-.077,-.027,.085],[.077,-.027,.085],[-.169,-.008,.079],[-.126,0,.001],[.126,0,.001]])
target=np.array([[347,649],[466,640],[250,652],[283,738],[505,705]])
# Alternate crop sensor. Preserve focal length; fit camera pose to a small inferred fixture.
f=1536*71/36
def project(x):
 r=Rotation.from_rotvec(x[:3]).as_matrix();p=(world-x[3:])@r
 return np.c_[768+f*p[:,0]/-p[:,2],512-f*p[:,1]/-p[:,2]]
def initial():
 c=np.array([-.42,-.59,.30]);t=np.array([-.019,0,.073])
 z=c-t;z/=np.linalg.norm(z); x=np.cross([0,0,1],z);x/=np.linalg.norm(x); y=np.cross(z,x)
 return np.r_[Rotation.from_matrix(np.c_[x,y,z]).as_rotvec(),c]
ini=initial();X=least_squares(lambda p:(project(p)-target).reshape(-1),ini,max_nfev=500).x
uv=project(X);r=np.linalg.norm(uv-target,axis=1);assert np.linalg.det(Rotation.from_rotvec(X[:3]).as_matrix())>.99
out=dict(location=X[3:].tolist(),orientation=Rotation.from_rotvec(X[:3]).as_matrix().tolist(),size=[1536,1024],focal_mm=71,sensor_width_mm=36,landmarks=world.tolist(),targets=target.tolist(),predicted=uv.tolist(),residual_px=r.tolist(),rms_px=float(np.sqrt(np.mean(r*r))))
open('fit.json','w').write(json.dumps(out,indent=2)+'\n');print(out['location'],out['rms_px'],r)
