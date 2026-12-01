import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
F="abcdefgh"
# N[s][d]=(adjacent,landing) for the 4 diagonals; d 0,1 point down-rank
N=[]
for s in range(32):
 r=s//4;f=(s%4)*2+(r&1);t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=l=-1;r2=r+dr;f2=f+df
  if 0<=r2<8 and 0<=f2<8 and(r2+f2)%2==0:a=r2*4+(f2>>1)
  r3=r+2*dr;f3=f+2*df
  if 0<=r3<8 and 0<=f3<8 and(r3+f3)%2==0:l=r3*4+(f3>>1)
  t.append((a,l))
 N.append(t)
def nm(s):return F[(s%4)*2+(s//4&1)]+str(s//4+1)
def ms(m):return "".join(nm(x) for x in m[0])
def parse(p):
 b=[(0,1,2,-1,-2)[".bBwW".index(c)] for c in p.split()[0]]
 return b,1 if p.split()[1]=="b" else-1
def jc(b,s,sd,path,took,out):
 p=b[s];ds=range(4) if abs(p)==2 else((0,1) if sd>0 else(2,3));go=0
 for d in ds:
  a,l=N[s][d]
  if a>=0 and l>=0 and b[a]*sd<0 and b[l]==0:
   q=b[a];b[a]=0;b[s]=0;b[l]=p
   if abs(p)==1 and(l//4==7 if sd>0 else l//4==0):out.append((tuple(path+[l]),tuple(took+[a])))
   else:jc(b,l,sd,path+[l],took+[a],out)
   b[a]=q;b[s]=p;b[l]=0;go=1
 if not go and took:out.append((tuple(path),tuple(took)))
def G(b,sd):
 out=[]
 for s in range(32):
  if b[s]*sd>0:jc(b,s,sd,[s],[],out)
 if out:return out
 for s in range(32):
  p=b[s]
  if p*sd<=0:continue
  for d in(range(4) if abs(p)==2 else((0,1) if sd>0 else(2,3))):
   a=N[s][d][0]
   if a>=0 and b[a]==0:out.append(((s,a),()))
 return out
def ev(b,sd):
 t=0
 for i,p in enumerate(b):
  if p:
   v=100 if abs(p)==1 else 300
   if abs(p)==1:
    v+=(i//4)*5 if p>0 else(7-i//4)*5
    if i%4 in(1,2):v+=3
    if i//4==0 if p>0 else i//4==7:v+=4
   elif i in(13,14,17,18):v+=8
   t+=v if p>0 else-v
 return t*sd
TT={}
KL=[[0,0] for _ in range(128)]
Nn=[0];Bd=[16000]
class X(Exception):pass
def S(b,sd,d,a,be,pl):
 Nn[0]+=1
 if Nn[0]>Bd[0]:raise X
 a0=a;b0=be;k=(tuple(b),sd,d);e=TT.get(k);tm=None
 if e and e[0]>=d:
  tm=e[2]
  if e[3]==0:return e[1]
  if e[3]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 mv=G(b,sd)
 if not mv:return-10000+pl
 if d<=0:
  v=ev(b,sd)
  if not mv[0][1]:return v
  a=max(a,v)
  if a>=be:return v
 else:v=-99999
 if len(mv)>1:
  kl=KL[pl] if pl<128 else(0,0)
  mv.sort(key=lambda m:(m!=tm,m not in kl,-len(m[1])))
 bm=mv[0];n=0
 for m in mv:
  nb=b[:];p=nb[m[0][0]];nb[m[0][0]]=0
  for c in m[1]:nb[c]=0
  z=m[0][-1]
  if abs(p)==1 and(z//4==7 or z//4==0):p*=2
  nb[z]=p
  if n:
   w=-S(nb,-sd,d-1,-a-1,-a,pl+1)
   if a<w<be:w=-S(nb,-sd,d-1,-be,-a,pl+1)
  else:w=-S(nb,-sd,d-1,-be,-a,pl+1)
  n=1
  if w>v:v=w;bm=m
  if v>a:
   a=v
   if not m[1] and pl<128:
    kl=KL[pl]
    if m!=kl[0]:kl[1]=kl[0];kl[0]=m
  if a>=be:break
 TT[k]=(d,v,bm,0 if a0<v<b0 else 1 if v>=b0 else 2)
 return v
def choose(pos,legal):
 b,sd=parse(pos);mv=G(b,sd)
 if len(mv)==1:return ms(mv[0])
 pc=sum(1 for p in b if p)
 Bd[0]=16000 if pc>14 else 22000
 if len(TT)>400000:TT.clear()
 best=mv[0];Nn[0]=0
 try:
  for d in range(1,15):
   bv=-99999;bm=mv[0]
   for m in mv:
    nb=b[:];p=nb[m[0][0]];nb[m[0][0]]=0
    for c in m[1]:nb[c]=0
    z=m[0][-1]
    if abs(p)==1 and(z//4==7 or z//4==0):p*=2
    nb[z]=p
    v=-S(nb,-sd,d-1,-99999,99999,1)
    if v>bv:bv=v;bm=m
   best=bm;mv.remove(bm);mv.insert(0,bm)
 except X:pass
 r=ms(best)
 return r if r in legal else legal[0]
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p}: {e}")
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
