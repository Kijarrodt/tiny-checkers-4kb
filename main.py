import json,os
from urllib.request import urlopen,Request
U=os.environ['MAKEFUN_ENV_URL']
def P(a,d):
 try:
  r=urlopen(Request(U+a,json.dumps(d).encode(),{'Content-Type':'application/json'}));return json.load(r)
 except Exception:return {'status':'err'}
MD=[-1]*128;LD=[-1]*128;CF=(0,1,2,4,4,2,1,0);PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2
 PM[q]=100+5*r+CF[f]+(6 if r==0 else 0)
 PK[q]=292+4*(min(r,7-r)+min(f,7-f))
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:MD[q*4+d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:LD[q*4+d]=x*4+(y>>1)
PT=([0]*32,PM,PK,[-PM[31-q] for q in range(32)],[-PK[31-q] for q in range(32)])
def E(B):
 s=0
 for q,v in enumerate(B):
  if v:s+=PT[v][q]
 return s
def G(B,s,c=0):
 M=[]
 def J(q,v,p,t):
  f=0
  for d in range(4):
   if v&1 and (v==1)!=(d<2):continue
   m=MD[q*4+d];l=LD[q*4+d]
   if m>=0 and B[m] and (B[m]-1)//2!=s and l>=0 and B[l]==0:
    f=1;x=B[m];B[m]=0;B[q]=0;B[l]=v
    if v==1 and l>=28 or v==3 and l<4:M.append((t,l,p+((m,x),)))
    else:J(l,v,p+((m,x),),t)
    B[m]=x;B[q]=v;B[l]=0
  if not f and p:M.append((t,q,p))
 for q in range(32):
  v=B[q]
  if v and (v-1)//2==s:J(q,v,(),q)
 if M or c:return M
 for q in range(32):
  v=B[q]
  if v and (v-1)//2==s:
   for d in range(4):
    if v&1 and (v==1)!=(d<2):continue
    m=MD[q*4+d]
    if m>=0 and B[m]==0:M.append((q,m,()))
 return M
V=[0]
def A(B,m):
 f,t,p=m;v=B[f];B[f]=0
 w=v+1 if v==1 and t>=28 or v==3 and t<4 else v
 V[0]+=PT[w][t]-PT[v][f]
 for c,x in p:B[c]=0;V[0]-=PT[x][c]
 B[t]=w
 return v
def Z(B,m,v):
 f,t,p=m;w=B[t]
 V[0]-=PT[w][t]-PT[v][f]
 B[f]=v;B[t]=0
 for c,x in p:B[c]=x;V[0]+=PT[x][c]
N=[0];D=[0];T={};H=[0]*1024;UD=[0]
class X(Exception):pass
def Q(B,s,a,b,p):
 v=V[0] if s==0 else -V[0]
 if v>=b:return v
 if v>a:a=v
 for m in G(B,s,1):
  N[0]+=1
  if N[0]>D[0]:raise X
  x=A(B,m);v=-Q(B,1-s,-b,-a,p+1);Z(B,m,x)
  if v>=b:return v
  if v>a:a=v
 return a
def S(B,s,d,a,b,p):
 if d<=0:return Q(B,s,a,b,p)
 N[0]+=1
 if N[0]>D[0]:raise X
 K=(bytes(B),s,d);e=T.get(K)
 if e and e[0]>=d:
  z,f=e[1],e[2]
  if f==0:return z
  if f==1 and z>=b:return z
  if f==2 and z<=a:return z
 M=G(B,s)
 if not M:return -99990+p
 o=a;bm=e[3] if e else 0
 def k(m):
  v=99*len(m[2])+H[m[0]*32+m[1]]
  if B[m[0]]==1 and m[1]>=28 or B[m[0]]==3 and m[1]<4:v+=50
  if bm and m[0]==bm[0] and m[1]==bm[1]:v+=9999
  return v
 M.sort(key=k,reverse=True)
 y=-99999;bv=0
 for m in M:
  x=A(B,m);v=-S(B,1-s,d-1,-b,-a,p+1);Z(B,m,x)
  if v>y:y=v;bv=m
  if v>a:a=v
  if a>=b:
   H[m[0]*32+m[1]]+=d*d;break
 T[K]=(d,y,0 if y<=o else 1 if y>=b else 2,bv)
 return y
def R(B,s,lg):
 ms=[]
 for w in lg:
  q=[(int(w[i+1])-1)*4+((ord(w[i])-97)>>1) for i in range(0,len(w),2)]
  cp=[]
  for i in range(len(q)-1):
   a,b=q[i],q[i+1]
   if abs(a//4-b//4)==2:
    ar=a//4;af=(a%4)*2+ar%2;br=b//4;bf=(b%4)*2+br%2;mr=(ar+br)//2;mf=(af+bf)//2;mi=mr*4+(mf>>1);cp.append((mi,B[mi]))
  ms.append(((q[0],q[-1],tuple(cp)),w))
 if len(ms)==1:return ms[0][1],0,0
 if len(T)>99999:T.clear()
 N[0]=0;V[0]=E(B);n=32-B.count(0)
 b=7000 if n>10 else 10000 if n>6 else 20000
 D[0]=int(b*max(.5,1-UD[0]/2200000))
 bt=ms[0];bs=-99999;cd=0
 for d in range(1,40):
  try:
   ms.sort(key=lambda m:9999 if m is bt else 0,reverse=True)
   a=-99999
   for m in ms:
    x=A(B,m[0]);v=-S(B,1-s,d-1,-99999,-a,1);Z(B,m[0],x)
    if v>a:a=v;bt=m;bs=v
  except X:break
  cd=d
  if bs>99900:break
 UD[0]+=N[0]
 return bt[1],bs,cd
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 while g.get('status')=='your_move':
  po=g['position'];B=['.bBwW'.index(c) for c in po.split()[0]];s=0 if po.split()[1]=='b' else 1
  mv,sc,cd=R(B,s,g['legal_moves'])
  if cd>=4 and -99900<sc<=-800 and int(po.split()[2])<30:g=P('/resign',{'game':g['game']})
  else:
   r=P('/move',{'game':g['game'],'move':mv})
   if r.get('status')=='err':
    g=P('/game',{})
    if g.get('status')=='your_move':P('/move',{'game':g['game'],'move':g['legal_moves'][0]})
    break
   g=r
