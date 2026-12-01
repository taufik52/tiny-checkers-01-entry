import os,urllib.request,json
U=os.environ.get('MAKEFUN_ENV_URL','http://127.0.0.1:18081')
def C(p,b):
 q=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=60) as r:return json.load(r)
NB=[];PB=[];PW=[];PK=[]
for i in range(32):
 r=i//4;f=i%4*2+(r&1);L=[];c=4 if 2<=f<=5 else-2
 PB.append(5*r+c+(8 if r==0 else 0))
 PW.append(5*(7-r)+c+(8 if r==7 else 0))
 PK.append((12-abs(2*f-7)-abs(2*r-7))//2)
 for a in(-1,1):
  for d in(-1,1):
   x=f+a;y=r+d
   if 0<=x<8 and 0<=y<8:
    t=y*4+(x-(y&1))//2;X=f+2*a;Y=r+2*d;j=-1
    if 0<=X<8 and 0<=Y<8:j=Y*4+(X-(Y&1))//2
    L.append((d,t,j))
 NB.append(L)
NM=[chr(97+i%4*2+(i//4&1))+str(i//4+1)for i in range(32)]
M={'.':0,'b':1,'B':2,'w':-1,'W':-2}
BUD=22000
KV=150
TT={}
N=0
BM=None
BS=-99999
class X(Exception):pass
def J(b,s,v,p,c,o):
 f=0
 for d,t,j in NB[s]:
  if j>=0 and b[t]*v<0 and not b[j] and(abs(v)==2 or d==v):
   f=1
   q=b[t]
   b[t]=0;b[s]=0;b[j]=v
   p.append(j);c.append((t,q))
   if abs(v)==1 and((v>0 and j>=28)or(v<0 and j<4)):o.append((tuple(p),tuple(c)))
   else:J(b,j,v,p,c,o)
   p.pop();c.pop();b[j]=0;b[s]=v;b[t]=q
 if len(p)>1 and not f:o.append((tuple(p),tuple(c)))
def G(b,sd):
 c=[]
 for s in range(32):
  v=b[s]
  if v*sd>0:
   J(b,s,v,[s],[],c)
 if c:return c
 m=[]
 for s in range(32):
  v=b[s]
  if v*sd>0:
   for d,t,j in NB[s]:
    if not b[t] and(abs(v)==2 or d==sd):m.append(((s,t),()))
 return m
def A(b,m):
 p,c=m
 s=p[0];e=p[-1]
 w=b[s];v=w
 b[s]=0
 for q,_ in c:b[q]=0
 if v==1 and e>=28:v=2
 if v==-1 and e<4:v=-2
 b[e]=v
 return(s,w,c)
def V(b,m,u):
 p,c=m
 s,w,_=u;e=p[-1]
 b[e]=0
 b[s]=w
 for q,v in c:b[q]=v
def E(b):
 s=0;n=0
 for i,v in enumerate(b):
  if v==0:continue
  n+=1
  if v==1:s+=PB[i]+100
  elif v==2:s+=PK[i]+KV
  elif v==-1:s-=PW[i]+100
  else:s-=PK[i]+KV
 return s*(32+max(0,24-n))//32
def K(b,m,t):
 p,c=m;z=0
 for _,q in c:
  z+=2+(abs(q)==2)
 if t==m:z+=9
 v=b[p[0]]
 if v==1 and p[-1]>=28 or v==-1 and p[-1]<4:z+=1
 return-z
def S(b,sd,d,al,be,nc,pl):
 global N,BM,BS
 N+=1
 if N>BUD:raise X
 if nc>=40:return 0
 k=(tuple(b),sd,nc);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 ms=G(b,sd)
 if not ms:return-10000+pl
 if d<=0 and not ms[0][1]:
  z=E(b)*sd
  return z+(-nc//4 if z>0 else nc//4)
 ms.sort(key=lambda m:K(b,m,e[3] if e else None))
 a0=al;bv=-99999;bm=None
 cs=-99999;cb=None
 for m in ms:
  u=A(b,m)
  v=-S(b,-sd,d-1,-be,-al,0 if m[1] else nc+1,pl+1)
  V(b,m,u)
  if v>bv:bv=v;bm=m
  if v>al:al=v
  if pl==0:
   if v>cs:cs=v;cb=m
   if cs>=BS:BM,BS=cb,cs
  if al>=be:break
 if pl==0 and cb is not None:BM,BS=cb,cs
 if d>0 and len(TT)<250000:
  TT[k]=(d,bv,2 if bv<=a0 else 1 if bv>=be else 0,bm)
 return bv
def R(b,sd,nc):
 global N,BM,BS
 ms=G(b,sd)
 if len(ms)==1:
  return ms[0]
 N=0
 if len(TT)>150000:TT.clear()
 BM=ms[0]
 BS=-99999
 d=1
 while N<BUD:
  try:S(b,sd,d,-99999,99999,nc,0)
  except X:break
  d+=1
 return BM
def main():
 while 1:
  g=C('/game',{})
  if g.get('status')=='done':break
  n=g['game']
  while g.get('status')=='your_move':
   p,s,ns=g['position'].split()
   b=[M[c] for c in p]
   sd=1 if s=='b' else-1
   try:
    m=R(b,sd,int(ns))
    mv=''.join(NM[i] for i in m[0])
   except Exception:mv=g['legal_moves'][0]
   g=C('/move',{'game':n,'move':mv})
if __name__=='__main__':main()
