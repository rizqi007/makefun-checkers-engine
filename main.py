import os,json,urllib.request
R=[i//4 for i in range(32)]
F=[(i%4)*2+(0 if i//4%2==0 else 1) for i in range(32)]
NB=[]
for i in range(32):
 n=[]
 for dr,df in ((1,-1),(1,1),(-1,-1),(-1,1)):
  r,f=R[i]+dr,F[i]+df
  n.append(r*4+(f-(0 if r%2==0 else 1))//2 if 0<=r<8 and 0<=f<8 else -1)
 NB.append(tuple(n))
SQ=[chr(97+F[i])+str(R[i]+1) for i in range(32)]
PM=[6*R[i]+(6 if F[i] in(3,4) else 3 if F[i] in(2,5) else 0)+(10 if R[i]==0 else 0) for i in range(32)]
PK=[8 if F[i] in(3,4) else 4 if F[i] in(2,5) else 0 for i in range(32)]
def md(a,z):
 r=(R[a]+R[z])//2;f=(F[a]+F[z])//2;return r*4+(f-(0 if r%2==0 else 1))//2
DS={1:(0,1),-1:(2,3),2:(0,1,2,3),-2:(0,1,2,3)}
def cap(b,c,s,p,o):
 q=b[c];f=0
 for d in DS[q]:
  j=NB[c][d]
  if j>=0 and b[j]*s<0:
   k=NB[j][d]
   if k>=0 and not b[k]:
    f=1;v=b[j];b[c]=0;b[j]=0;b[k]=q
    if abs(q)==1 and (k>27 if s>0 else k<4):o.append(p+(k,))
    else:cap(b,k,s,p+(k,),o)
    b[c]=q;b[j]=v;b[k]=0
 if not f and len(p)>1:o.append(p)
def gen(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d in DS[p]:
    j=NB[i][d]
    if j<0:continue
    if b[j]==0:q.append((i,j))
    elif b[j]*s<0:
     k=NB[j][d]
     if k>=0 and b[k]==0:cap(b,i,s,(i,),c)
 return (c,1) if c else (q,0)
def ap(b,m,s):
 c=b[:];p=c[m[0]];c[m[0]]=0
 for a,z in zip(m,m[1:]):
  if abs(z-a)>5:c[md(a,z)]=0
 e=m[-1];c[e]=2*s if abs(p)==1 and (e>27 if s>0 else e<4) else p
 return c
def ev(b):
 t=0
 for i,p in enumerate(b):
  if p==1:t+=100+PM[i]
  elif p==2:t+=300+PK[i]
  elif p==-1:t-=100+PM[31-i]
  elif p==-2:t-=300+PK[31-i]
 return t
class X(Exception):pass
N=[0];TT={};LIM=[8000];H={}
def srt(b,m,s):
 return sorted(m,key=lambda x:H.get(x,0)+sum((200 if abs(b[md(a,z)])==2 else 100) if abs(z-a)>5 else 4*(R[z]-R[a])*s for a,z in zip(x,x[1:])),reverse=True)
def qs(b,s,a,be):
 N[0]+=1
 if N[0]>=LIM[0]:raise X
 m,c=gen(b,s)
 if not m:return -10000
 if not c:return s*ev(b)+2*len(m)
 for x in srt(b,m,s):
  v=-qs(ap(b,x,s),-s,-be,-a)
  if v>=be:return be
  if v>a:a=v
 return a
def neg(b,s,d,a,be):
 N[0]+=1
 if N[0]>=LIM[0]:raise X
 m,c=gen(b,s)
 if not m:return -10000-d
 if d<=0:
  if not c:return s*ev(b)+2*len(m)
  for x in srt(b,m,s):
   v=-qs(ap(b,x,s),-s,-be,-a)
   if v>=be:return be
   if v>a:a=v
  return a
 k=(tuple(b),s);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:a=max(a,e[1])
  else:be=min(be,e[1])
  if a>=be:return e[1]
 o=srt(b,m,s)
 if e and e[3] in o:o.remove(e[3]);o=[e[3]]+o
 a0=a;bs=-99999;bm=o[0]
 for x in o:
  v=-neg(ap(b,x,s),-s,d-1,-be,-a)
  if v>bs:bs=v;bm=x
  if v>a:a=v
  if a>=be:H[x]=H.get(x,0)+d*d;break
 TT[k]=(d,bs,2 if bs<=a0 else 1 if bs>=be else 0,bm)
 return bs
def root(b,s):
 m,c=gen(b,s)
 if len(m)==1:return m[0]
 o=srt(b,m,s)
 pc=sum(1 for p in b if p)
 LIM[0]=12000 if pc>16 else 18000 if pc>10 else 24000
 N[0]=0;TT.clear();best=o[0]
 for d in range(1,13):
  try:
   a=-99999;bb=o[0]
   for x in o:
    v=-neg(ap(b,x,s),-s,d-1,-99999,-a)
    if v>a:a=v;bb=x
   best=bb;o.remove(bb);o.insert(0,bb)
  except X:break
 return best
def choose(g):
 p=g['position'].split();b=[0]*32
 for i,ch in enumerate(p[0]):b[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 s=1 if p[1]=='b' else -1
 L=g.get('legal_moves') or []
 if len(L)==1:return L[0]
 t=''.join(SQ[i] for i in root(b,s))
 return t if t in L else (L[0] if L else t)
def call(u,p,d):
 q=urllib.request.Request(u+p,data=json.dumps(d).encode())
 with urllib.request.urlopen(q) as r:return json.load(r)
if __name__=='__main__':
 U=os.environ.get('MAKEFUN_ENV_URL','')
 while True:
  g=call(U,'/game',{})
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   m=choose(g)
   try:g=call(U,'/move',{'game':g['game'],'move':m})
   except Exception:
    try:g=call(U,'/move',{'game':g['game'],'move':g['legal_moves'][0]})
    except Exception:g={'status':'over'}
