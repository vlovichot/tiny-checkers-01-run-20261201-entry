import json as j,os,sys
from urllib.request import*
from urllib.error import*
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
R=[i//4 for i in range(32)];F=[(i%4)*2+(i//4&1) for i in range(32)]
D=((1,-1),(1,1),(-1,-1),(-1,1))
def N(a,b):return -1 if a<0 or a>7 or b<0 or b>7 else a*4+(b-(a&1))//2
NB=[[] for _ in range(32)];JM=[[] for _ in range(32)]
for i in range(32):
 for d,(dr,df) in enumerate(D):
  a,b=R[i]+dr,F[i]+df;x=N(a,b);NB[i].append(x)
  if x>=0:
   k=N(a+dr,b+df)
   if k>=0:JM[i].append((d,x,k))
SN=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
V=[0,100,300,100,300]
def P(m):
 t=[]
 for i in range(32):
  r,f=R[i],F[i]
  t.append(7*r+6*(2<=f<=5)+8*(r==0)+14*(r==6) if m else 6*(2<=f<=5 and 2<=r<=5)-4*(f in(0,7)))
 return t
A=P(1);B=P(0);PS=[0,A,B,[A[31-i] for i in range(32)],[B[31-i] for i in range(32)]]
KL={};TT={}
ND=0;BG=30000
class AB(Exception):pass
DR=[0,(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def caps(b,t,path,cv,out):
 i=path[-1];p=b[i];ds=DR[p]
 for d,m,l in JM[i]:
  if d not in ds:continue
  q=b[m]
  if not q or (q<3)==(t==0) or b[l]:continue
  b[i]=0;b[m]=0
  k=2 if p==1 and R[l]==7 else 4 if p==3 and R[l]==0 else p
  b[l]=k;path.append(l)
  if k!=p:out.append((tuple(path),cv+V[q]))
  else:
   n=len(out);caps(b,t,path,cv+V[q],out)
   if len(out)==n:out.append((tuple(path),cv+V[q]))
  path.pop();b[i]=p;b[m]=q;b[l]=0
def gen(b,t):
 cs=[];ms=[]
 for i,p in enumerate(b):
  if p and (p<3)==(t==0):
   caps(b,t,[i],0,cs)
   if not cs:
    for d in DR[p]:
     x=NB[i][d]
     if x>=0 and not b[x]:ms.append(((i,x),0))
 if cs:return cs if len(cs)<2 else sorted(cs,key=lambda m:-m[1]),1
 return ms,0
def ev(b,t):
 s=0
 for i,p in enumerate(b):
  if p:
   v=V[p]+PS[p][i];s+=v if p<3 else -v
 return s if t==0 else -s
def do(b,path):
 p=b[path[0]];cap=[]
 for a,z in zip(path,path[1:]):
  b[a]=0;b[z]=p
  if R[a]-R[z] in(2,-2):
   r=(R[a]+R[z])//2;m=r*4+((F[a]+F[z])//2-(r&1))//2;cap.append((m,b[m]));b[m]=0
 if p==1 and R[path[-1]]==7:b[path[-1]]=2
 if p==3 and R[path[-1]]==0:b[path[-1]]=4
 return p,cap
def undo(b,path,p,cap):
 b[path[0]]=p;b[path[-1]]=0
 for m,q in cap:b[m]=q
def sr(b,t,d,a,be):
 global ND
 ND+=1
 if ND>BG:raise AB
 k=bytes(b)+bytes([t])
 e=TT.get(k)
 if e and e[0]>=d and(e[2]==0 or e[2]==1 and e[1]>=be or e[2]==2 and e[1]<=a):return e[1]
 ms,cp=gen(b,t)
 if not ms:return -10000-d
 if d<=0 and not cp:return ev(b,t)+2*len(ms)
 if e and e[3]:
  for i,(p,c) in enumerate(ms):
   if p==e[3]:ms.insert(0,ms.pop(i));break
 kl=KL.get(d)
 if kl:
  for i,(p,c) in enumerate(ms):
   if p==kl:ms.insert(0,ms.pop(i));break
 a0=a;best=-10**9;bm=None
 for j,(path,cv) in enumerate(ms):
  p,cap=do(b,path)
  r=d-1
  if d>2 and j>2 and not cp:r=d-2
  v=-sr(b,1-t,r,-be,-a)
  if r<d-1 and v>a:v=-sr(b,1-t,d-1,-be,-a)
  undo(b,path,p,cap)
  if v>best:best=v;bm=path
  if v>a:a=v
  if a>=be:KL[d]=path;break
 TT[k]=(d,best,1 if a>=be else 0 if best>a0 else 2,bm)
 return best
def C(pos,legal):
 global ND;ND=0
 if len(TT)>200000:TT.clear()
 f=pos.split();b=bytearray(".bBwW".index(c) for c in f[0]);t=f[1]=="w"
 ms,cp=gen(b,t)
 if not ms:return legal[0]
 if len(ms)==1:return "".join(SN[i] for i in ms[0][0])
 best=ms[0][0]
 for d in range(1,13):
  try:
   cur=None;cv=-10**9;a=-10**9
   for path,cv0 in sorted(ms,key=lambda m:(m[0]!=best,-m[1])):
    p,cap=do(b,path);v=-sr(b,1-t,d-1,-10**9,-a);undo(b,path,p,cap)
    if v>cv:cv=v;cur=path
    if v>a:a=v
   best=cur
  except AB:break
 return "".join(SN[i] for i in best)
def post(p,body):
 q=Request(U+p,data=j.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return j.load(r)
 except HTTPError as e:raise RuntimeError(e)
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:g=post("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"])})
  except Exception:g=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
