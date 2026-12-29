from math import sin,cos,tau,sqrt
from random import uniform as R,seed
import struct,json,pathlib
class V(tuple):
 def __new__(cls,x,y,z):return tuple.__new__(cls,(x,y,z))
 def __add__(a,b):return V(*(x+y for x,y in zip(a,b)))
 def __sub__(a,b):return V(*(x-y for x,y in zip(a,b)))
 def __mul__(a,t):return V(*(x*t for x in a))
 def cross(a,b):return V(a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
 def unit(a):return a*(1/max(.00001,sqrt(sum(x*x for x in a))))
Z=V(0,0,1)
def arm(t):return V(cos(t),sin(t),0)
def vert(p,c):
 P.append((p[0],p[2],-p[1]));C.append(tuple(min(1,max(0,i)) for i in c));return len(P)-1
def tube(a,b,r,s,n=6):
 d=(b-a).unit()
 u=d.cross(V(.7,.3,0)).unit()
 v=d.cross(u)
 start=len(P)
 for i in range(n):
  t=tau*i/n
  side=u*cos(t)+v*sin(t)
  c=V(.126,.074,.042)*R(.42,1.3)
  vert(a+side*r,c*.76);vert(b+side*s,c)
 for i in range(n):
  k=start+i*2;j=start+(i+1)%n*2
  I.extend([k,j,k+1,k+1,j,j+1])
def spray(a,b,w,c):
 d=(b-a).unit()
 side=d.cross(Z).unit()*w
 mid=a+(b-a)*.45
 k=vert(a,c*.46)
 vert(mid+side-Z*w*.32,c*.88);vert(b,c*1.18);vert(mid-side-Z*w*.25,c);vert(mid+Z*w*.45,c*.76)
 I.extend([k,k+1,k+4,k+1,k+2,k+4,k+2,k+3,k+4,k+3,k,k+4])
def pine():
 for i in range(79):
  z=2.2+i*.153
  f=z/14.5
  a=i*2.399+R(-.22,.22)
  v=arm(a)
  l=(1-f)**.73*R(2.8,4.4)+.15
  root=Z*z
  elbow=root+v*(l*.54)+Z*(f-.67)
  tip=elbow+v*(l*.46)+Z*R(.18,.66)
  tube(root,elbow,.075*(1-f)+.02,.035,5)
  tube(elbow,tip,.035,.009,4)
  c=V(.034,.122,.069)*R(.65,1.45)*(.6+f*.55)
  for j in range(9):
   t=(j+1)/10
   p=root+(elbow-root)*(2*t) if t<.5 else elbow+(tip-elbow)*(2*t-1)
   for s in (-1,1):
    q=p+arm(a+s*R(.48,1.23))*((1-t*.65)*l*.38+.21)+Z*R(-.28,.21)
    spray(p,q,.23*(1-t*.5),c*R(.7,1.35))
    spray(p+(q-p)*.45,q+v*.24+Z*R(.04,.3),.13,c*1.12)
  spray(elbow,tip+Z*.19,.28,c)
def crown(p,r,c):
 # Overlapping broken leaf sprays, with a dark interior and lighter ends
 for i in range(44):
  t=i*2.4
  z=R(-.9,1)
  v=arm(t)*sqrt(1-z*z)+Z*z
  a=p+v*(r*R(.08,.36))
  b=p+v*(r*R(.74,1.16))
  hue=c*R(.63,1.27)*(1+z*.32)
  spray(a,b,r*R(.2,.42),hue)
  for j in (-1,1):
   spray(b+(a-b)*.44,b+arm(t+j*.98)*(.34*r)+Z*R(-.16,.19),.16*r,hue*1.12)
def oak(fall):
 for i in range(14):
  t=i*2.4
  z=2.45+i*.46
  v=arm(t)
  a=Z*z
  b=a+v*R(.78,1.48)+Z*R(.65,1.65)
  tube(a,b,.19*(1-i/22),.108,8)
  for j in [-1,1]:
   q=b+arm(t+j*.57)*R(1.05,2.1)+Z*R(.5,1.8)
   tube(b,q,.114,.036)
   c=(V(.53,R(.085,.25),.016) if fall else V(.089,.192,.034))*R(.66,1.33)
   crown(q,R(1.16,1.86),c)
def write(name):
 blob=bytearray(); views=[]; acc=[]
 for data,fmt,kind,ty in [(P,'fff','VEC3',5126),(C,'fff','VEC3',5126),([(i,) for i in I],'I','SCALAR',5125)]:
  b=b''.join(struct.pack('<'+fmt,*p) for p in data)
  views.append(dict(buffer=0,byteOffset=len(blob),byteLength=len(b)))
  acc.append(dict(bufferView=len(acc),componentType=ty,type=kind,count=len(data),min=list(map(min,zip(*data))),max=list(map(max,zip(*data)))))
  blob.extend(b)
 doc=dict(asset={'version':'2.0'},buffers=[dict(byteLength=len(blob))],bufferViews=views,accessors=acc,meshes=[dict(name=name,primitives=[dict(attributes=dict(POSITION=0,COLOR_0=1),indices=2)])],nodes=[dict(mesh=0,name=name)],scenes=[dict(nodes=[0])],scene=0)
 j=json.dumps(doc).encode()
 j+=b' '*(-len(j)%4)
 pathlib.Path(__file__).with_name(name+'.glb').write_bytes(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(blob),len(j),0x4e4f534a)+j+struct.pack('<II',len(blob),0x004e4942)+blob)
 print(name,len(I)//3)
for k,name in enumerate(['WhitePine','RidgeOak','SugarMaple']):
 seed(811+k);P=[];C=[];I=[]
 h=14.5 if not k else 9.4
 for i in range(8):
  tube(Z*(h*i/8-.1),Z*(h*(i+1)/8),.31*(1-i/8)+.023,.31*(1-(i+1)/8)+.023,13)
 for i in range(8):tube(Z*R(.35,.87),arm(i*.785)*R(.68,1.18)-Z*.06,.18,.053)
 if k:oak(k==2)
 else:pine()
 write(name)
