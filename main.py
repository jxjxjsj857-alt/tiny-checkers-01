import json,os,sys
from urllib.request import Request,urlopen
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
F="abcdefgh"
B=26000
M=100000
NB=[];JP=[];NM=[]
for i in range(32):
 r,f=i//4,(i%4)*2+i//4%2
 NM.append(F[f]+str(r+1))
 a=[];b=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+dr,f+df
  a.append(x*4+(y-x%2)//2 if 0<=x<8 and 0<=y<8 else -1)
  x,y=r+2*dr,f+2*df
  b.append((a[-1],x*4+(y-x%2)//2) if 0<=x<8 and 0<=y<8 else(-1,-1))
 NB.append(tuple(a));JP.append(tuple(b))
P=tuple(i//4*6+3-abs((i%4)*2+i//4%2-3.5)for i in range(32))
K=tuple((3-abs((i%4)*2+i//4%2-3.5))*3 for i in range(32))
TT={};KI=[[None,None]for _ in range(128)];HI={};N=[0]
class A(Exception):pass
def C(b,s,i,p,t,o):
 q=b[i];f=0
 for d in(range(4)if abs(q)==2 else(0,1)if s==1 else(2,3)):
  m,l=JP[i][d]
  if l>=0 and not b[l] and b[m]*s<0:
   f=1;w=b[m];b[i]=0;b[m]=0;b[l]=q
   if abs(q)==1 and(s==1 and l>=28 or s==-1 and l<4):o.append((p+(l,),t+((m,w),)))
   else:C(b,s,l,p+(l,),t+((m,w),),o)
   b[i]=q;b[m]=w;b[l]=0
 if not f and len(p)>1:o.append((p,t))
def G(b,s,c=0):
 o=[]
 for i,q in enumerate(b):
  if q*s>0:C(b,s,i,(i,),(),o)
 if o or c:return o
 for i,q in enumerate(b):
  if q*s>0:
   for d in(range(4)if abs(q)==2 else(0,1)if s==1 else(2,3)):
    j=NB[i][d]
    if j>=0 and not b[j]:o.append(((i,j),()))
 return o
def H(b,s):
 for i,q in enumerate(b):
  if q*s>0:
   for d in(range(4)if abs(q)==2 else(0,1)if s==1 else(2,3)):
    j=NB[i][d]
    if j>=0 and not b[j]:return 1
 return 0
def Y(b,w):
 p=w[0];q=b[p[0]];b[p[0]]=0
 for m,_ in w[1]:b[m]=0
 l=p[-1]
 if abs(q)==1 and(q==1 and l>=28 or q==-1 and l<4):q*=2
 b[l]=q
def E(b,s):
 t=0
 for i,q in enumerate(b):
  if q==1:t+=100+P[i]
  elif q==2:t+=200+K[i]
  elif q==-1:t-=100+P[31-i]
  elif q==-2:t-=200+K[31-i]
 return t*s
def O(v,t,p):
 def k(w):
  x,y=w
  if y:
   r=1000
   for _,z in y:r+=abs(z)*100
   return r
  r=HI.get((x[0],x[-1]),0)
  if w==KI[p][0]or w==KI[p][1]:r+=500
  if x[-1]>=28 or x[-1]<4:r+=30
  return r
 v=sorted(v,key=k,reverse=True)
 if t in v:v.remove(t);v.insert(0,t)
 return v
def S(b,s,a,e,p,nc):
 N[0]+=1
 if N[0]>B:raise A
 if nc>=40:return 0
 v=E(b,s)
 if v>=e:return e
 if v>a:a=v
 m=G(b,s,1)
 if not m:return -M+p if not H(b,s) else a
 for w in O(m,None,p):
  c=b[:];Y(c,w);x=-S(c,-s,-e,-a,p+1,0 if w[1] else nc+1)
  if x>=e:return e
  if x>a:a=x
 return a
def R(b,s,d,a,e,p,nc):
 N[0]+=1
 if N[0]>B:raise A
 if nc>=40:return 0
 if d==0:return S(b,s,a,e,p,nc)
 k=(tuple(b),s);n=TT.get(k);t=None
 if n and n[0]>=d:
  t=n[3]
  if n[1]==0:return n[2]
  if n[1]==1 and n[2]>=e:return n[2]
  if n[1]==2 and n[2]<=a:return n[2]
 v=G(b,s)
 if not v:return -M+p
 b0=-M;w0=None;o=a
 for j,w in enumerate(O(v,t,p)):
  c=b[:];Y(c,w)
  z=0 if w[1] else nc+1
  if j==0:x=-R(c,-s,d-1,-e,-a,p+1,z)
  else:
   x=-R(c,-s,d-1,-a-1,-a,p+1,z)
   if a<x<e:x=-R(c,-s,d-1,-e,-a,p+1,z)
  if x>b0:b0=x;w0=w
  if b0>a:a=b0
  if a>=e:
   if not w[1]:
    if w!=KI[p][0]:KI[p][1]=KI[p][0];KI[p][0]=w
    u=(w[0][0],w[0][-1]);HI[u]=HI.get(u,0)+d*d
   break
 TT[k]=(d,2 if b0<=o else 1 if b0>=e else 0,b0,w0)
 return b0
def T(b,s,L,nc):
 v=G(b,s)
 if len(v)==1:return"".join(NM[q]for q in v[0][0])
 d={"".join(NM[q]for q in w[0]):w for w in v}
 c=[d[x]for x in L if x in d]or v
 r=c[0];N[0]=0
 e=TT.get((tuple(b),s))
 try:
  for h in range(1,13):
   a=-M;z=None;y=-M
   for w in O(c,e[3]if e else None,0):
    n=b[:];Y(n,w);x=-R(n,-s,h-1,-M,-a,1,0 if w[1] else nc+1)
    if x>y:y=x;z=w
    if x>a:a=x
   r=z
   if y>=M-50:break
 except A:pass
 return"".join(NM[q]for q in r[0])
def Pp(p,y):
 q=Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q)as r:return json.load(r)
 except Exception as e:sys.exit(str(e))
def D(x):
 b=[0]*32
 for i,ch in enumerate(x.split()[0]):b[i]={"b":1,"B":2,"w":-1,"W":-2}.get(ch,0)
 return b
while 1:
 g=Pp("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  b=D(g["position"]);s=1 if g["position"].split()[1]=="b" else -1
  g=Pp("/move",{"game":g["game"],"move":T(b,s,g["legal_moves"],int(g["position"].split()[2]))})
