import json,os,sys,urllib.request as U
W=[(-1,-1),(-1,1)];B=[(1,-1),(1,1)];A=W+B
def jmp(b,sq,sd,p,pth,out):
 r,c=divmod(sq,8);ex=0
 for dr,dc in(A if abs(p)==2 else(W if sd==1 else B)):
  r1,c1=r+dr,c+dc;r2,c2=r+2*dr,c+2*dc
  if 0<=r2<8 and 0<=c2<8:
   m=b[r1*8+c1]
   if m and(m>0)!=(sd>0)and b[r2*8+c2]==0:
    ex=1;nb=b[:];nb[sq]=0;nb[r1*8+c1]=0
    if abs(p)==1 and r2 in(0,7):
     nb[r2*8+c2]=2*sd;out.append(tuple(pth+[r2*8+c2]))
    else:
     nb[r2*8+c2]=p;jmp(nb,r2*8+c2,sd,p,pth+[r2*8+c2],out)
 if not ex and len(pth)>1:out.append(tuple(pth))
def gm(b,sd):
 caps=[]
 for sq in range(64):
  p=b[sq]
  if p and(p>0)==(sd>0):jmp(b,sq,sd,p,[sq],caps)
 if caps:return caps
 ms=[]
 for sq in range(64):
  p=b[sq]
  if not p or(p>0)!=(sd>0):continue
  r,c=divmod(sq,8)
  for dr,dc in(A if abs(p)==2 else(W if sd==1 else B)):
   r1,c1=r+dr,c+dc
   if 0<=r1<8 and 0<=c1<8 and b[r1*8+c1]==0:ms.append((sq,r1*8+c1))
 return ms
def am(b,mv):
 nb=b[:];p=nb[mv[0]];nb[mv[0]]=0
 for i in range(len(mv)-1):
  a,z=mv[i],mv[i+1]
  if abs(z-a)>9:nb[(a+z)//2]=0
 e=mv[-1]
 if abs(p)==1 and e//8 in(0,7):p=2 if p>0 else-2
 nb[e]=p;return nb
MP=bytes([0,0,0,0,0,0,0,0,5,5,5,5,5,5,5,5,4,6,8,8,8,8,6,4,3,5,7,10,10,7,5,3,2,4,6,8,8,6,4,2,1,3,4,5,5,4,3,1,0,1,2,3,3,2,1,0,0,0,0,0,0,0,0,0])
KP=bytes([0,0,0,0,0,0,0,0,0,2,2,2,2,2,2,0,0,2,4,4,4,4,2,0,0,2,4,6,6,4,2,0,0,2,4,6,6,4,2,0,0,2,4,4,4,4,2,0,0,2,2,2,2,2,2,0,0,0,0,0,0,0,0,0])
def ev(b):
 s=0
 for sq in range(64):
  p=b[sq]
  if not p:continue
  r,c=divmod(sq,8);m=(7-r)*8+c
  if p==1:s+=100+MP[sq]+(7-r)*2+(3 if r==7 else 0)
  elif p==2:s+=300+KP[sq]
  elif p==-1:s-=100+MP[m]+r*2+(3 if r==0 else 0)
  else:s-=300+KP[m]
 return s
INF=10**9;N=0;LIM=25000
class TO(Exception):pass
def om(b,ms,tm=None):
 def sc(mv):
  s=100000 if mv==tm else 0
  for i in range(len(mv)-1):
   a,z=mv[i],mv[i+1]
   if abs(z-a)>9:s+=1000+abs(b[(a+z)//2])*100
  return s
 return sorted(ms,key=sc,reverse=True)
def qs(b,sd,al,be):
 global N;N+=1
 if N>LIM:raise TO
 st=ev(b)*sd
 if st>=be:return be
 if st>al:al=st
 for mv in om(b,[m for m in gm(b,sd)if abs(m[1]-m[0])>9]):
  sc=-qs(am(b,mv),-sd,-be,-al)
  if sc>=be:return be
  if sc>al:al=sc
 return al
TT={}
def sr(b,sd,d,al,be,ply):
 global N;N+=1
 if N>LIM:raise TO
 if d<=0:return qs(b,sd,al,be)
 k=(tuple(b),sd);e=TT.get(k);tm=None
 if e:
  ed,es,ef,em=e;tm=em
  if ed>=d:
   if ef==0:return es
   if ef==1 and es>al:al=es
   elif ef==2 and es<be:be=es
   if al>=be:return es
 ms=gm(b,sd)
 if not ms:return -INF+ply
 best=-INF;bm=None;fl=2
 for mv in om(b,ms,tm):
  sc=-sr(am(b,mv),-sd,d-1,-be,-al,ply+1)
  if sc>best:best,bm=sc,mv
  if sc>al:al,fl=sc,0
  if al>=be:fl=1;break
 TT[k]=(d,best,fl,bm);return best
def bm(b,sd,legal=None):
 global N,LIM;N=0;TT.clear()
 LIM=min(25000+(24-sum(1 for x in b if x))*4000,90000)
 ms=gm(b,sd)
 if legal:ms=[m for m in ms if m in legal]or ms
 if not ms:return None
 if len(ms)==1:return ms[0]
 best=ms[0];d=1
 while d<=30:
  try:
   al=-INF;cb=best
   for mv in om(b,ms,best):
    sc=-sr(am(b,mv),-sd,d-1,-INF,-al,1)
    if sc>al:al,cb=sc,mv
   best=cb;d+=1
  except TO:break
 return best
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("no env")
def post(p,bd):
 r=U.Request(E+p,data=json.dumps(bd).encode(),headers={"content-type":"application/json"})
 with U.urlopen(r)as x:return json.load(x)
def conv(pos):
 f=pos.split();b=[0]*64
 for i,ch in enumerate(f[0]):
  rk=i//4;fl=(i%4)*2+rk%2
  b[rk*8+fl]={'.':0,'w':1,'W':2,'b':-1,'B':-2}[ch]
 return b,(1 if f[1]=='w'else-1)
def alg(mv):return''.join('abcdefgh'[s%8]+str(s//8+1)for s in mv)
def tup(s):return tuple((int(s[i+1])-1)*8+'abcdefgh'.index(s[i])for i in range(0,len(s),2))
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b,sd=conv(g['position'])
  legal={tup(s):s for s in g['legal_moves']}
  mv=bm(b,sd,set(legal))
  g=post('/move',{'game':g['game'],'move':legal.get(mv,g['legal_moves'][0])})
