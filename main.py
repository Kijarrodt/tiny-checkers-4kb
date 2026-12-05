import json,os
from urllib.request import urlopen,Request
U=os.environ['MAKEFUN_ENV_URL']
def P(a,d):
 try:
  r=urlopen(Request(U+a,json.dumps(d).encode()));return json.load(r)
 except Exception:return{'status':'err'}
MD=[(r+a)*4+((f+b)>>1) if 0<=r+a<8 and 0<=f+b<8 else -1 for r in range(8) for s in range(4) for f in (2*s+r%2,) for d in range(4) for a,b in (((1,-1),(1,1),(-1,-1),(-1,1))[d],)]
LD=[MD[m*4+d] if m>=0 else -1 for q in range(32) for d in range(4) for m in [MD[q*4+d]]]
PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q//4;f=(q%4)*2+r%2;PM[q]=100+5*r+(0,1,2,4,4,2,1,0)[f]+(6 if r==0 else 0);PK[q]=200+4*(min(r,7-r)+min(f,7-f))
PT=([0]*32,PM,PK,[-x for x in PM[::-1]],[-x for x in PK[::-1]])
ZT=[(i+1)*0x9E3779B97F4A7C15&((1<<64)-1) for i in range(160)]
SK=0x9E3779B97F4A7C15
DG=((0,1),range(4),(2,3),range(4))
V=[0];H=[0];C=[0];N=[0];D=[0];T={};HI=[0]*1024;UD=[0]
class X(Exception):pass
def G(B,s,c=0):
 M=[];W=[]
 def J(q,v,p,t,pa,cv):
  f=0
  for d in DG[v-1]:
   m=MD[q*4+d];l=LD[q*4+d]
   if m>=0 and B[m] and (B[m]-1)//2!=s and l>=0 and B[l]==0:
    f=1;x=B[m];B[m]=0;B[q]=0;B[l]=v
    if v==1 and l>=28 or v==3 and l<4:M.append((t,l,p+((m,x),),pa+(l,),cv+100+100*(x%2==0)))
    else:J(l,v,p+((m,x),),t,pa+(l,),cv+100+100*(x%2==0))
    B[m]=x;B[q]=v;B[l]=0
  if not f and p:M.append((t,q,p,pa,cv))
 for q,v in enumerate(B):
  if v and (v-1)//2==s:
   J(q,v,(),q,(),0)
   for d in DG[v-1]:
    m=MD[q*4+d]
    if m>=0 and B[m]==0:W.append((q,m,(),(m,),0))
 if M or c:return M
 return W
def A(B,m):
 f,t,p,_,_=m;v=B[f];B[f]=0;H[0]^=ZT[v*32+f]
 w=v+1 if v==1 and t>=28 or v==3 and t<4 else v
 V[0]+=PT[w][t]-PT[v][f];H[0]^=ZT[w*32+t]
 for c,x in p:B[c]=0;V[0]-=PT[x][c];H[0]^=ZT[x*32+c];C[0]-=1
 B[t]=w;H[0]^=SK;return v
def Z(B,m,v):
 f,t,p,_,_=m;w=B[t];V[0]-=PT[w][t]-PT[v][f];H[0]^=ZT[w*32+t];H[0]^=ZT[v*32+f]
 B[f]=v;B[t]=0
 for c,x in p:B[c]=x;V[0]+=PT[x][c];H[0]^=ZT[x*32+c];C[0]+=1
 H[0]^=SK
def E(s):
 e=V[0] if s==0 else -V[0]
 return e+e*(24-C[0])//48
def Q(B,s,a,b,p):
 e=E(s)
 if e>=b:return e
 if e>a:a=e
 M=G(B,s,1)
 for m in M:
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
 K=H[0];e=T.get(K)
 if e and e[0]>=d:
  z,f=e[1],e[2]
  if f==0:return z
  if f==1 and z>=b:return z
  if f==2 and z<=a:return z
 M=G(B,s)
 if not M:return -99990+p
 o=a;bm=e[3] if e else 0
 def k(m):
  v=m[4]*10+HI[m[0]*32+m[1]]
  if B[m[0]]==1 and m[1]>=28 or B[m[0]]==3 and m[1]<4:v+=50
  if bm and m[0]==bm[0] and m[1]==bm[1]:v+=9999
  return v
 M.sort(key=k,reverse=True)
 y=-99999;bv=0;f1=1
 for j,m in enumerate(M):
  x=A(B,m)
  if f1:v=-S(B,1-s,d-1,-b,-a,p+1)
  else:
   z=d-2 if d>2 and j>2 and not m[2] else d-1
   v=-S(B,1-s,z,-a-1,-a,p+1)
   if v>a:v=-S(B,1-s,d-1,-b,-a,p+1)
  Z(B,m,x);f1=0
  if v>y:y=v;bv=m
  if v>a:a=v
  if a>=b:HI[m[0]*32+m[1]]+=d*d;break
 T[K]=(d,y,0 if o<y<b else 1 if y>=b else 2,bv)
 return y
def R(B,s,lg):
 ms=G(B,s)
 if len(ms)<2:return lg[0],0,0
 if len(T)>99999:T.clear()
 N[0]=0;V[0]=0;H[0]=0;C[0]=0
 for q,v in enumerate(B):
  if v:V[0]+=PT[v][q];H[0]^=ZT[v*32+q];C[0]+=1
 if s:H[0]^=SK
 n=C[0];b=6000 if n>10 else 9000 if n>6 else 12000
 D[0]=int(b*max(.25,1-UD[0]/20e5))
 bt=ms[0];bs=-99999;cd=0
 for d in range(1,40):
  try:
   ms.sort(key=lambda m:9999 if m is bt else 0,reverse=True)
   a=-99999
   for m in ms:
    x=A(B,m);v=-S(B,1-s,d-1,-99999,-a,1);Z(B,m,x)
    if v>a:a=v;bt=m;bs=v
  except X:break
  cd=d
  if bs>99900:break
 UD[0]+=N[0]
 return ''.join(chr(97+(q%4)*2+q//4%2)+str(q//4+1) for q in (bt[0],)+bt[3]),bs,cd
while 1:
 g=P('/game',{})
 if g.get('status')=='done':break
 if g.get('status')!='your_move':continue
 pp=g['position'].split();B=list(map('.bBwW'.index,pp[0]));s=pp[1]!='b';n=g['game']
 mv,sc,cd=R(B,s,g['legal_moves'])
 if cd>=4 and -99900<sc<=-800 and int(pp[2])<30:P('/resign',{'game':n})
 else:
  r=P('/move',{'game':n,'move':mv})
  if r.get('status')=='err':P('/move',{'game':n,'move':g['legal_moves'][0]})
