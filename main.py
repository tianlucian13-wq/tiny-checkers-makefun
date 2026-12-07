import json,os,urllib.request as ur
F=65535;U=2**32-1;A=235802126;D=A<<3;R=15<<28,15;B=[1<<i for i in range(32)];L=int.bit_length;C=int.bit_count;M=10**5;T={}
def mk(a):
 t=[0]
 for v in a:t+=[x+v for x in t]
 return t
m,k,J=[],[],[[],[],[]]
for i in range(32):
 r=i>>2;f=(i&3)<<1|r&1;m+=[(0,0,2,4,7,11,16,0)[r]+(1<r<6 and 1<f<6)*3-(f in(0,7))+(r<1)*((f in(2,6))*8+(f==4)*4)];k+=[3*(min(f,7-f)+min(r,7-r))-6]
 a,b=[[(B[(r+d)<<2|(f+c)>>1],l:=x<<2|y>>1,B[l])for c in(-1,1)if 0<=(x:=r+2*d)<8 and 0<=(y:=f+2*c)<8]for d in(1,-1)]
 J[0]+=a,;J[1]+=b,;J[2]+=a+b,
P,Q,S,W,G,H=map(mk,(m[:16],m[16:],m[:15:-1],m[15::-1],k[:16],k[16:]))
def pp(s):
 a,d,q=s.split();b=w=k=0
 for i,c in enumerate(a):b|=(c in"bB")<<i;w|=(c in"wW")<<i;k|=(c in"BW")<<i
 return b,w,k,d>"b",int(q)
def pk(s):
 p=[ord(s[i+1])-49<<2|ord(s[i])-97>>1 for i in range(0,len(s),2)];c=0
 for a,b in zip(p,p[1:]):
  if abs((y:=b>>2)-(x:=a>>2))==2:c|=B[(x+y)>>1<<2|((a&3)<<1|x&1)+((b&3)<<1|y&1)>>2]
 return p[0]|p[-1]<<5|c<<10
def dj(s,q,t,o,p,c,r,a):
 h=0
 for m,l,b in t[q]:
  if p&m and not o&b:
   h=1;n=c|m
   if b&r:
    if(v:=s|l<<5|n<<10)not in a:a+=[v]
   else:dj(s,l,t,o^m,p^m,n,r,a)
 if not h and c and(v:=s|q<<5|c<<10)not in a:a+=[v]
def ev(b,w,k,s):
 a,d=C(b),C(w);x,y=b&k,w&k;m,n=b^x,w^y;z=100*(a-d)+30*(C(x)-C(y))
 return(1,-1)[s]*(z+P[m&F]+Q[m>>16]-S[n&F]-W[n>>16]+G[x&F]+H[x>>16]-G[y&F]-H[y>>16]+int(z*(24-a-d)/96))
def sr(b,w,k,s,q,g,bg=26000):
 ka,kb=[0]*99,[0]*99;hi={},{};N=I=X=Y=0
 def go(b,w,k,s,q,g,d,a,Z,p):
  nonlocal N,X,Y
  N+=1
  if 0<I<=N:X=1;return 0
  if q>39:return 0
  if p>94:return ev(b,w,k,s)
  O=a;z=0;K=(b,w,k,s)if q<16>g-349 else(b,w,k,s,q,g)
  if d and(e:=T.get(K)):
   t,f,v,z=e
   if p and t>=d:
    if abs(v)>9e4:v+=p if v<0 else-p
    if f==1:a=max(a,v)
    elif f>1:Z=min(Z,v)
    if f<1 or a>=Z:return v
  o=b|w;E=~o&U;e,u,n=(b,w&k,w)if s else(w,b,b&k);x,y=e&A,e&D
  j=(u and((E>>5&y)>>4|(E>>4&y)>>3|(E>>4&x)>>5|(E>>3&x)>>4)&u)|(n and((E<<5&x)<<4|(E<<4&x)<<3|(E<<4&y)<<5|(E<<3&y)<<4)&n)
  if d<1 and not j:
   if not(((E>>4|E>>3&A|E>>5&D)&u)|((E<<4|E<<3&D|E<<5&A)&n)):return p-M
   return 0 if g>399 else ev(b,w,k,s)
  r,l=R[s],[]
  if j:
   t=j
   while t:f=t&-t;c=L(f)-1;t^=f;dj(c,c,J[2]if k&f else J[s],o^f,e,0,0 if k&f else r,l)
  else:
   for t,c in((E>>4&u,4),(E>>3&A&u,3),(E>>5&D&u,5),(E<<4&n,-4),(E<<3&D&n,-3),(E<<5&A&n,-5)):
    while t:f=t&-t;v=L(f)-1;t^=f;l+=[v|(v+c)<<5]
   if not l:return p-M
  if g>399:return 0
  if not p and len(l)<2:Y=l[0];X=2;return 0
  x,y,h=ka[p],kb[p],hi[s]
  if len(l)>1:l.sort(key=lambda m:-9e8 if m==z else-6e8-C(m>>10)if j else-5e8 if~k&B[m&31]and B[m>>5&31]&r else-4e8 if m==x else-3e8 if m==y else-h.get(m,0))
  V=-M-1;u=l[0];n=d and d-1
  for i,m in enumerate(l):
   f,t,c=B[m&31],B[m>>5&31],m>>10;o,E=(b&~c,w^f|t)if s else(b^f|t,w&~c);e=k&~c;w_=0 if k&f else t&r;e=e^f|t if k&f else e|w_;t=0 if c else q+1
   if i:
    c=d>2 and p and i>2 and not(j or w_)and m!=x and m!=y
    v=-go(o,E,e,s^1,t,g+1,n-c,-a-1,-a,p+1)
    if v>a and(c or v<Z)and not X:v=-go(o,E,e,s^1,t,g+1,n,-Z,-a,p+1)
   else:v=-go(o,E,e,s^1,t,g+1,n,-Z,-a,p+1)
   if X:return 0
   if v>V:
    V=v;u=m
    if not p:Y=m
    if v>a:
     a=v
     if a>=Z:
      if not j:
       if m!=x:kb[p]=x;ka[p]=m
       h[m]=h.get(m,0)+d*d+1
      break
  if d:
   if len(T)>2e5:T.clear()
   T[K]=(d,2 if V<=O else 1 if V>=Z else 0,V+(p if V>9e4 else-p if V<-9e4 else 0),u)
  return V
 u=v=c=0
 for d in range(1,65):
  I=(d>1)*bg;X=0;r=go(b,w,k,s,q,g,d,-M-1,M+1,0)
  if X==1:break
  u=Y;v=r;c=d*(not X)
  if X or abs(r)>9e4:break
 return u,v,c,N
def ch(p,l,g=0):
 if len(l)<2:return l[0]
 v=sr(*pp(p),g)[0]
 return next((m for m in l if pk(m)==v),next((m for m in l if pk(m)&1023==v&1023),l[0]))
if __name__=="__main__":
 u=os.environ["MAKEFUN_ENV_URL"]
 K=lambda p,b:json.load(ur.urlopen(ur.Request(u+p,json.dumps(b).encode(),{"content-type":"application/json"})))
 while(g:=K("/game",{}))["status"]!="done":
  T.clear()
  while g["status"]=="your_move":g=K("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"],g["plies"])})
