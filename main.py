import json,os,urllib.request as R
U=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
Q=lambda r,f:0<=r<8 and 0<=f<8 and r*4+(f-r%2)//2
N=[];J={}
for s in range(32):
 r=s//4;f=(s%4)*2+r%2;e=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=Q(r+dr,f+df);l=Q(r+2*dr,f+2*df)
  if a is not False:
   e.append((a,l,dr))
   if l is not False:J[s*32+l]=a
 N.append(tuple(e))
P=[0]*32;K=[0]*32
for s in range(32):
 r=s//4;f=(s%4)*2+r%2
 P[s]=100+6*r+(f in(3,4))*2+(f in(2,5))+(r==0)*8
 K[s]=160+max(0,6-(abs(2*f-7)+abs(2*r-7))//2)
Z=[(i*2654435761)&4294967295 for i in range(160)]
B=[0]*32;SD=0;SC=0;H=0;NOD=0;LIM=20000;TT={};W=[None]*64;Y=[[0]*32 for _ in range(32)];S=[]
def V(p,s):return P[s] if p==1 else K[s] if p==2 else -P[31-s] if p==3 else -K[s]
def nm(s):r=s//4;return "abcdefgh"[(s%4)*2+r%2]+str(r+1)
def cf(q,pa,out):
 p=B[q]
 for a,l,dr in N[q]:
  if l is not False and B[a] and (B[a]-1)//2!=SD and B[l]==0 and (p%2==0 or (dr==1)==(SD==0)):
   B[q]=0;t=B[a];B[a]=0;B[l]=p;n=pa+(l,)
   if (l>27 if SD==0 else l<4):out.append(n)
   else:
    k=len(out);cf(l,n,out)
    if len(out)==k:out.append(n)
   B[l]=0;B[a]=t;B[q]=p
def gen():
 c=[]
 for q in range(32):
  p=B[q]
  if p and (p-1)//2==SD:cf(q,(q,),c)
 if c:return c
 m=[]
 for q in range(32):
  p=B[q]
  if p and (p-1)//2==SD:
   for a,l,dr in N[q]:
    if B[a]==0 and (p%2==0 or (dr==1)==(SD==0)):m.append((q,a))
 return m
def mk(p):
 global SC,H,SD
 a=p[0];o=B[a];d=-V(o,a);h=Z[o*32+a];B[a]=0;c=[];q=a
 for t in p[1:]:
  if abs(t//4-q//4)==2:
   m=J[q*32+t];v=B[m];c.append((m,v));B[m]=0;d-=V(v,m);h^=Z[v*32+m]
  q=t
 e=p[-1];n=2 if o==1 and e>=28 else 4 if o==3 and e<4 else o
 B[e]=n;d+=V(n,e);h^=Z[n*32+e]
 SC+=d;H^=h;H^=Z[1];SD^=1
 S.append((a,e,o,c,d,h))
 return len(c)
def un():
 global SC,H,SD
 a,e,o,c,d,h=S.pop()
 B[e]=0;B[a]=o
 for m,v in c:B[m]=v
 SC-=d;H^=h;H^=Z[1];SD^=1
def cv(m):
 if len(m)>2 or abs(m[1]//4-m[0]//4)==2:
  v=B[J[m[0]*32+m[1]]]
  return 100 if v&1 else 160
 return 0
def qs(al,be,pl,qc):
 global NOD
 NOD+=1
 if NOD>LIM:raise ValueError
 if qc>=40:return 0
 st=SC if SD==0 else -SC
 if st>=be:return be
 if st>al:al=st
 if pl>24:return al
 for m in gen():
  if len(m)<3 and abs(m[1]//4-m[0]//4)!=2:continue
  mk(m);v=-qs(-be,-al,pl+1,0);un()
  if v>=be:return be
  if v>al:al=v
 return al
def sr(al,be,d,pl,qc):
 global NOD
 NOD+=1
 if NOD>LIM:raise ValueError
 if qc>=40:return 0
 if d<=0:return qs(al,be,pl,qc)
 bo=be;e=TT.get(H);bm=None
 if e and e[0]>=d:
  bm=e[3]
  if e[1]==0:return e[2]
  if e[1]==1:al=max(al,e[2])
  elif e[1]==2:be=min(be,e[2])
  if al>=be:return e[2]
 ms=gen()
 if not ms:return -99999+pl
 a0=al
 ms.sort(key=lambda m:(m!=bm,-cv(m),m!=W[pl],-Y[m[0]][m[-1]]))
 bs=-999999;bb=None
 for m in ms:
  c=mk(m);v=-sr(-be,-al,d-1,pl+1,0 if c else qc+1);un()
  if v>bs:bs=v;bb=m
  if v>al:al=v
  if al>=be:
   if not c:W[pl]=m;Y[m[0]][m[-1]]+=d*d
   break
 TT[H]=(d,2 if bs<=a0 else 1 if bs>=bo else 0,bs,bb)
 return bs
def ch(pos,legal):
 global SC,H,SD,NOD,LIM
 w,sd,qc=pos.split();SD=sd=="w";qc=int(qc)
 C=".bBwW".find
 SC=0;H=0
 for i,s in enumerate(w):
  B[i]=C(s)
  if B[i]:SC+=V(B[i],i);H^=Z[B[i]*32+i]
 if SD:H^=Z[1]
 ms=gen()
 if not ms:return legal[0]
 if len(ms)==1:return "".join(nm(s) for s in ms[0])
 if len(TT)>150000:TT.clear()
 n=sum(1 for x in B if x)
 LIM=20000
 D=14 if n<=8 else 11 if n<=12 else 9
 NOD=0;best=ms[0]
 for d in range(1,D+1):
  try:
   bs=-999999;bb=best
   for m in ms:
    c=mk(m);v=-sr(-999999,999999,d-1,1,0 if c else qc+1);un()
    if v>bs:bs=v;bb=m
   best=bb;ms.sort(key=lambda m:m!=best)
  except ValueError:break
 r="".join(nm(s) for s in best)
 return r if r in legal else legal[0]
def post(p,b):
 q=R.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with R.urlopen(q) as r:return json.load(r)
 except Exception as e:exit(p+" "+str(e))
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  try:mv=ch(g["position"],g["legal_moves"])
  except Exception:mv=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mv})
