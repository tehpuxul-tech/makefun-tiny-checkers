import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
def T(q,d,k):
 r=q>>2;f=(q&3)*2+(r&1);a,b=((1,-1),(1,1),(-1,-1),(-1,1))[d];r+=a*k;f+=b*k
 return r*4+(f>>1) if 0<=r<8 and 0<=f<8 else -1
S=[T(q,d,1) for q in range(32) for d in range(4)]
J=[T(q,d,2) for q in range(32) for d in range(4)]
def ds(k,s):return (0,1,2,3) if k else (0,1) if s==0 else (2,3)
MT=(-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1)
KT=(-6,0,3,-3,0,6,3,-3,0,6,9,3,6,12,9,3)
KV=200;MA=100000;LM=14000
TT={};Z=[0,0];KL=[0]*256
def jp(f,q,oc,th,t,k,s,ms):
 a=0
 for d in ds(k,s):
  l=J[q*4+d]
  if l<0 or oc>>l&1:continue
  m=S[q*4+d]
  if not th>>m&1:continue
  a=1;nt=t|(1<<m)
  if not k and (l>>2)==7-7*s:ms.append((f,l,nt,1))
  else:jp(f,l,oc&~(1<<m),th&~(1<<m),nt,k,s,ms)
 if not a and t:ms.append((f,q,t,0))
def gen(B,W,K,s):
 us=B if s==0 else W;th=W if s==0 else B;oc=B|W;ms=[];qs=[];m=us
 while m:
  b=m&-m;m-=b;q=b.bit_length()-1;k=K>>q&1
  jp(q,q,oc^b,th,0,k,s,ms)
  for d in ds(k,s):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:qs.append((q,t,0,1 if not k and (t>>2)==7-7*s else 0))
 return ms if ms else qs
def ev(B,W,K,s):
 mt=100*(B.bit_count()-W.bit_count())+(KV-100)*((B&K).bit_count()-(W&K).bit_count())
 pc=(B|W).bit_count();sc=mt;m=B|W
 while m:
  b=m&-m;m-=b;q=b.bit_length()-1
  z=q if B>>q&1 else 31-q
  v=KT[min(z,31-z)] if K>>q&1 else MT[z]
  sc+=v if B>>q&1 else -v
 t=mt*(24-pc)//96
 return sc+t if s==0 else -sc-t
def mk(B,W,K,s,f,t,c,cr):
 v=(1<<f)|(1<<t)
 if s==0:B^=v;W&=~c
 else:W^=v;B&=~c
 K&=~c
 if K>>f&1:K^=v
 elif cr:K|=1<<t
 return B,W,K,1-s
def sr(B,W,K,s,qu,pl,dp,al,be,py):
 Z[0]+=1
 if Z[0]>LM:Z[1]=1;return 0
 if qu>=40:return 0
 ms=gen(B,W,K,s)
 if not ms:return -MA+py
 if pl>=400:return 0
 if dp<=0 and not ms[0][2]:return ev(B,W,K,s)
 key=B|(W<<32)|(K<<64)|(s<<96)|(qu<<97)|(pl<<103)
 e=TT.get(key)
 if e and e[0]>=dp:
  sc=e[2]-(py if e[2]>MA-1000 else -py if e[2]<-MA+1000 else 0)
  if e[1]==0:return sc
  if e[1]==1 and sc>=be:return sc
  if e[1]==2 and sc<=al:return sc
 tm=e[3] if e else -1
 def ok(m):
  c=m[2];pk=m[0]|m[1]<<5
  if pk==tm:return -6000000
  if c:return -5000000-c.bit_count()*10-(c&K).bit_count()
  if m[3]:return -4000000
  if pk==KL[py*2]:return -3000000
  return 0
 ms.sort(key=ok)
 a0=al;bs=-MA-1;bm=ms[0]
 for m in ms:
  B2,W2,K2,s2=mk(B,W,K,s,m[0],m[1],m[2],m[3])
  sc=-sr(B2,W2,K2,s2,0 if m[2] else qu+1,pl+1,dp-1,-be,-al,py+1)
  if Z[1]:return 0
  if sc>bs:bs=sc;bm=m
  if sc>al:al=sc
  if al>=be:
   if not m[2] and not m[3]:KL[py*2]=m[0]|m[1]<<5
   break
 ss=bs+(py if bs>MA-1000 else -py if bs<-MA+1000 else 0)
 TT[key]=(dp,0 if a0<bs<be else 1 if bs>=be else 2,ss,bm[0]|bm[1]<<5)
 return bs
def choose(g):
 p,sd,qu=g["position"].split(" ");B=W=K=0
 for i,ch in enumerate(p):
  if ch in 'bB':B|=1<<i
  elif ch in 'wW':W|=1<<i
  if ch.isupper():K|=1<<i
 s=0 if sd=='b' else 1;qu=int(qu);pl=g["plies"];lg=g["legal_moves"]
 if len(lg)==1:return lg[0]
 rm=[]
 ix=lambda x:(int(x[1])-1)*4+((ord(x[0])-97)>>1)
 for mv in lg:
  pa=[mv[i:i+2] for i in range(0,len(mv),2)]
  f=ix(pa[0]);t=ix(pa[-1]);c=0
  for a,b in zip(pa,pa[1:]):
   d=(0 if b[1]>a[1] else 2)+(1 if b[0]>a[0] else 0)
   c|=1<<S[ix(a)*4+d]
  cr=1 if not K>>f&1 and (t>>2)==7-7*s else 0
  rm.append([f,t,c,mv,cr,0])
 Z[0]=0;Z[1]=0;best=rm[0]
 for d in range(1,41):
  al=-MA-1
  for r in rm:
   B2,W2,K2,s2=mk(B,W,K,s,r[0],r[1],r[2],r[4])
   sc=-sr(B2,W2,K2,s2,0 if r[2] else qu+1,pl+1,d-1,-MA-1,-al,1)
   if Z[1]:break
   r[5]=sc
   if sc>al:al=sc
  if Z[1]:break
  rm.sort(key=lambda x:-x[5])
  best=rm[0]
 return best[3]
def post(p,b):
 try:
  q=u.Request(U+p,data=json.dumps(b).encode())
  with u.urlopen(q) as r:return json.load(r)
 except Exception:return {}
while True:
 g=post("/game",{})
 if not g or g.get("status")=="done":break
 while g.get("status")=="your_move":
  try:mv=choose(g)
  except Exception:mv=g["legal_moves"][0]
  h=post("/move",{"game":g["game"],"move":mv})
  if h.get("status") not in ("your_move","over"):
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
  g=h
