import json,os,sys,urllib.request,urllib.error
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit(1)
F="abcdefgh"
BUD=16000
INF=10**9
TT={}
N=[0]
class TO(Exception):pass
NB=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);d=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  a=r+dr;c=f+df
  if 0<=a<8 and 0<=c<8:
   e=r+2*dr;g=f+2*df
   d.append((a*4+c//2,e*4+g//2 if 0<=e<8 and 0<=g<8 else -1))
  else:d.append((-1,-1))
 NB.append(d)
def nm(i):return F[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
def parse(p):
 s=p.split();b=[0]*32
 for i,ch in enumerate(s[0]):b[i]=(1,2,-1,-2,0)["bBwW.".index(ch)]
 return b,1 if s[1]=="b" else -1,int(s[2])
def D(k,s):return range(4) if k else range(2) if s>0 else range(2,4)
def jumps(b,s,i,p,pa,ca,out):
 k=p*p==4
 for d in D(k,s):
  t,l=NB[i][d]
  if l<0 or b[l] or b[t]*s>=0:continue
  v=b[t];b[t]=0;b[l]=p;b[i]=0
  cr=(p==1 and l>27) or (p==-1 and l<4)
  if cr:out.append((tuple(pa+[l]),tuple(ca+[(t,v)]),True,sc(ca+[(t,v)],True)))
  else:
   n=len(out);jumps(b,s,l,p,pa+[l],ca+[(t,v)],out)
   if len(out)==n:out.append((tuple(pa+[l]),tuple(ca+[(t,v)]),False,sc(ca+[(t,v)],False)))
  b[t]=v;b[l]=0;b[i]=p
def gen(b,s):
 cp=[];qu=[]
 for i,p in enumerate(b):
  if p*s<=0:continue
  jumps(b,s,i,p,[i],[],cp)
  k=p*p==4
  for d in D(k,s):
   t,l=NB[i][d]
   if t>=0 and not b[t]:
    cr=(p==1 and t>27) or (p==-1 and t<4)
    qu.append(((i,t),(),cr,30 if cr else 0))
 return cp or qu
def domv(b,m):
 n=b[:];p=n[m[0][0]]
 for c,v in m[1]:n[c]=0
 n[m[0][0]]=0;e=m[0][-1]
 n[e]=(2 if p>0 else -2) if m[2] else p
 return n
def ps(r,f):
 return (0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f==0 or f==7)+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0)
TM=[];TW=[];TK=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1)
 TM.append(ps(r,f));TW.append(ps(7-r,7-f))
 c=min(f,7-f)+min(r,7-r);TK.append(3*c-6)
def sc(ca,cr):
 return sum(130 if v*v==4 else 100 for _,v in ca)+(30 if cr else 0)
def ev(b,s):
 m=p=n=0
 for i,v in enumerate(b):
  if not v:continue
  n+=1;q=100 if v*v==1 else 130;u=TM[i] if v==1 else TW[i] if v==-1 else TK[i]
  if v>0:m+=q;p+=u
  else:m-=q;p-=u
 return (m+p+m*(24-n)//96)*s
def order(ms,e):
 ms.sort(key=lambda m:-m[3])
 if e and e[3] in ms:ms.remove(e[3]);ms.insert(0,e[3])
 return ms
def srch(b,s,d,a,be,pl,nc):
 N[0]+=1
 if N[0]>BUD:raise TO
 if nc>=40:return 0
 k=(tuple(b),s,nc if nc>=30 else -1);e=TT.get(k)
 if e and e[0]>=d:
  v=e[1]
  if e[2]==0:return v
  if e[2]==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 ms=gen(b,s)
 if not ms:return -10000+pl
 if d<=0 and not ms[0][1]:return ev(b,s)
 ms=order(ms,e);bs=-INF;bm=ms[0];ao=a
 for m in ms:
  v=-srch(domv(b,m),-s,d-1,-be,-a,pl+1,0 if m[1] else nc+1)
  if v>bs:bs=v;bm=m
  if v>a:a=v
  if a>=be:break
 if len(TT)>250000:TT.clear()
 if d>0:TT[k]=(d,bs,0 if ao<bs<be else 1 if bs>=be else 2,bm)
 return bs
def choose(b,s,nc):
 ms=gen(b,s)
 if len(ms)==1:return "".join(map(nm,ms[0][0]))
 N[0]=0;best=ms[0]
 for d in range(1,13):
  a=-INF;bm=ms[0]
  try:
   for m in order(list(ms),TT.get((tuple(b),s,nc if nc>=30 else -1))):
    v=-srch(domv(b,m),-s,d-1,-INF,-a,1,0 if m[1] else nc+1)
    if v>a:a=v;bm=m
  except TO:break
  best=bm
 return "".join(map(nm,best[0]))
def post(p,body):
 r=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r) as x:return json.load(x),None
 except urllib.error.HTTPError as e:return None,e.code
if __name__=="__main__":
 while True:
  g,_=post("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   try:
    b,s,nc=parse(g["position"]);mv=choose(b,s,nc)
   except Exception:
    mv=g["legal_moves"][0]
   g2,err=post("/move",{"game":g["game"],"move":mv})
   if err:
    g2,err=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
    if err:g2,_=post("/resign",{"game":g["game"]})
   g=g2
  print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
 print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
