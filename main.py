import json,os,sys,urllib.request as u
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
ST=[[-1]*4 for _ in range(32)];JU=[[-1]*4 for _ in range(32)];NM=[""]*32
for s in range(32):
 r,f=s//4,(s%4)*2+s//4%2;NM[s]=F[f]+str(r+1)
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:ST[s][d]=x*4+y//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:JU[s][d]=x*4+y//2
def D(p,s):return(0,1,2,3) if p in(2,4) else(0,1) if s==0 else(2,3)
def jp(b,s,p,sd,pa,ou):
 for d in D(p,sd):
  m=ST[s][d]
  if m>=0:
   q=b[m]
   if q and(q-1)//2!=sd:
    l=JU[s][d]
    if l>=0 and not b[l]:
     b[m]=0;b[s]=0;b[l]=p;n=pa+(l,)
     if p%2 and((sd==0 and l>27)or(sd==1 and l<4)):ou.append(n)
     else:
      c=len(ou);jp(b,l,p,sd,n,ou)
      if len(ou)==c:ou.append(n)
     b[m]=q;b[s]=p;b[l]=0
def gn(b,sd):
 o=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==sd:jp(b,s,p,sd,(s,),o)
 if o:return o
 for s,p in enumerate(b):
  if p and(p-1)//2==sd:
   for d in D(p,sd):
    l=ST[s][d]
    if l>=0 and not b[l]:o.append((s,l))
 return o
def ev(b,sd):
 s=0
 for i,p in enumerate(b):
  if p:
   r=i//4;f=(i%4)*2+r%2;c=2 if 2<=f<=5 else 0
   if p==1:v=100+3*r+c+(4 if r==0 else 0)+(12 if r==6 else 0)
   elif p==2:v=160+c
   elif p==3:v=-(100+3*(7-r)+c+(4 if r==7 else 0)+(12 if r==1 else 0))
   else:v=-(160+c)
   s+=v
 s+=s*abs(s)//9000
 return s if sd==0 else-s
def ap(b,m,sd):
 s=m[0];p=b[s];b[s]=0;j=[]
 for t in m[1:]:
  if abs(t//4-s//4)==2:
   r=(s//4+t//4)//2;f=((s%4)*2+s//4%2+(t%4)*2+t//4%2)//2;k=r*4+f//2;j.append((k,b[k]));b[k]=0
  s=t
 b[s]=p+1 if p%2 and((sd==0 and s>27)or(sd==1 and s<4)) else p
 return j
def un(b,m,j,p):
 b[m[0]]=p;b[m[-1]]=0
 for k,v in j:b[k]=v
N=[0];TT={};BD=45000;K=[[0,0]for _ in range(64)]
class X(Exception):pass
def qs(b,sd,a,be,q,pl):
 N[0]+=1
 if N[0]>BD:raise X
 if q>=40:return 0
 v=ev(b,sd)
 if v>=be:return be
 if v>a:a=v
 if pl>12:return a
 ms=gn(b,sd)
 if not ms:return-99999+pl
 if abs(ms[0][1]//4-ms[0][0]//4)!=2:return a
 ms.sort(key=lambda m:-len(m))
 for m in ms:
  p=b[m[0]];j=ap(b,m,sd);v=-qs(b,1-sd,-be,-a,0,pl+1);un(b,m,j,p)
  if v>a:a=v
  if a>=be:return be
 return a
def sr(b,sd,d,a,be,q,pl):
 N[0]+=1
 if N[0]>BD:raise X
 if q>=40:return 0
 if d<=0:return qs(b,sd,a,be,q,0)
 k=(bytes(b),sd,d);e=TT.get(k)
 if e:
  v,f,t=e
  if f==0:return v
  if f==1 and v>=be:return v
  if f==2 and v<=a:return v
 else:t=None
 ms=gn(b,sd)
 if not ms:return-99999+pl
 ms.sort(key=lambda m:(m!=t,m not in K[pl],-len(m)))
 a0=a;bv=-10**9;bm=ms[0]
 for m in ms:
  p=b[m[0]];j=ap(b,m,sd);v=-sr(b,1-sd,d-1,-be,-a,0 if j else q+1,pl+1);un(b,m,j,p)
  if v>bv:bv=v;bm=m
  if v>a:a=v
  if a>=be:K[pl][1]=K[pl][0];K[pl][0]=m;break
 if len(TT)>300000:TT.clear()
 TT[k]=(bv,0 if bv>a0 and bv<be else 1 if a>=be else 2,bm)
 return bv
def rt(b,sd,q):
 ms=gn(b,sd)
 if len(ms)==1:return ms[0]
 bm=ms[0];N[0]=0
 for d in(2,4,6,8,10,12,14):
  try:
   a=-10**9;bv=-10**9;ms.sort(key=lambda m:(m!=bm,-len(m)))
   for m in ms:
    p=b[m[0]];j=ap(b,m,sd);v=-sr(b,1-sd,d-1,-10**9,-a,0 if j else q+1,1);un(b,m,j,p)
    if v>bv:bv=v;bm=m
    if v>a:a=v
  except X:break
 return bm
def post(p,bo):
 r=u.Request(U+p,data=json.dumps(bo).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as s:return json.load(s)
 except Exception as e:sys.exit(f"{p}: {e}")
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  f=g["position"].split();bd=[0]*32;mp={".":0,"b":1,"B":2,"w":3,"W":4}
  for i,ch in enumerate(f[0]):bd[i]=mp[ch]
  mv=rt(bd,0 if f[1]=="b" else 1,int(f[2]));ms="".join(NM[s] for s in mv)
  if ms not in g["legal_moves"]:ms=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":ms})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
