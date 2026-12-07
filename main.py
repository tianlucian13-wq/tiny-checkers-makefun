# Checkers PVS+LMR+TT
import gc,json,os,urllib.request as U
gc.disable()
M=10**5;C=0x707070;D=C<<5;F=65535;R=range(32);B=[1<<i for i in R];CR=15<<28,15
bc,bl=int.bit_count,int.bit_length;J=tuple([[]for _ in R]for _ in"012");mp,kp=[],[]
for s in R:
 r=s>>2;f=s%4*2+(r&1)
 mp+=(0,0,2,4,7,11,16,0)[r]+3*(1<r<6>f>1)-(f in(0,7))+8*(s in(1,3))+4*(s==2),
 kp+=3*(min(f,7-f)+min(r,7-r))-6,
 for dr in 1,-1:
  for df in-1,1:
   x,y=r+2*dr,f+2*df
   if 0<=x<8>y>=0:l=x*4+(y>>1);t=B[(r+dr)*4+(f+df>>1)],l,B[l];J[2][s]+=t,;J[dr<0][s]+=t,
def mk(a):
 t=[0]
 for v in a:t+=[x+v for x in t]
 return t
X,Q,Y,O,Z,L=map(mk,(mp[:16],mp[16:],mp[:15:-1],mp[15::-1],kp[:16],kp[16:]))
T={}
def ek(v):
 p=[(ord(v[i+1])-49,ord(v[i])-97)for i in range(0,len(v),2)];c=0
 for(r,f),(x,y)in zip(p,p[1:]):c|=(abs(r-x)==2)*B[(r+x>>1)*4+(f+y>>2)]
 a,b=p[0],p[-1];return a[0]*4+(a[1]>>1)|(b[0]*4+(b[1]>>1))<<5|c<<10
def gj(z,q,j,c,h,k,r,o):
 a=0
 for m,l,b in j[q]:
  if h&m and not c&b:
   a=1;n=k|m
   if b&r:v=z|l<<5|n<<10;v in o or o.append(v)
   else:gj(z,l,j,c^m,h^m,n,r,o)
 if not a and k:v=z|q<<5|k<<10;v in o or o.append(v)
def search(b,w,k,sd,q,gp,bud=26000):
 len(T)>2e5 and T.clear()
 k0,k1,ht=[0]*100,[0]*100,([0]*1024,[0]*1024);nd=lm=ab=rm=0
 def S(b,w,k,s,q,g,d,a,t,p):
  nonlocal nd,ab,rm
  nd+=1
  if nd>=lm or q>39:ab|=nd>=lm;return 0
  oc=b|w;E=~oc&2**32-1;h,u,n=(b,w&k,w)if s else(w,b,b&k);x,y=h&C,h&D
  j=(u and((E>>5&x)>>4|(E>>4&x)>>3|(E>>4&y)>>5|(E>>3&y)>>4)&u)|(n and((E<<4&x)<<5|(E<<3&x)<<4|(E<<5&y)<<4|(E<<4&y)<<3)&n)
  if not j:
   qs=((E>>4&u,E>>3&(D|14)&u,E>>5&C&u)if u else(0,0,0))+((E<<4&n,E<<3&(C<<8|112)&n,E<<5&D&n)if n else(0,0,0))
   if not any(qs):return p-M
  if g>399:return 0
  if p>95 or not j and d<1:
   c,e=bc(b),bc(w);K,W=b&k,w&k;m,n=b^K,w^W;z=100*(c-e)+30*(bc(K)-bc(W))
   v=z+X[m&F]+Q[m>>16]-Y[n&F]-O[n>>16]+Z[K&F]+L[K>>16]-Z[W&F]-L[W>>16]+int(z*(24-c-e)/96)
   return-v if s else v
  if d<0:d=0
  u0=q<16 and g<365;tk=(b,w,k,s)if u0 else(b,w,k,s,q,g);e=T.get(tk);tm=e[3]if e else-1
  if e and p and e[0]>=d:
   v=e[2]+p*((e[2]<-9e4)-(e[2]>9e4))
   if(1,v>=t,v<=a)[e[1]]:return v
  o,cr=[],CR[s]
  if j:
   x=j
   while x:e=x&-x;l=bl(e)-1;x^=e;gj(l,l,J[2 if k&e else s],oc^e,h,0,0 if k&e else cr,o)
  else:
   for x,dl in zip(qs,(4,3,5,-4,-3,-5)):
    while x:e=x&-x;l=bl(e)-1;x^=e;o+=l|l+dl<<5,
  a0,bs,bm,ka,kb,no=a,-M-1,o[0],k0[p],k1[p],len(o);sa=no>1 and tm in o
  if sa:o.remove(tm);o.insert(0,tm)
  for i in range(no):
   if i==sa and no-sa>1:o[sa:]=sorted(o[sa:],key=lambda m:bc(m>>10)*4+bc(m>>10&k)if j else 9e9 if B[m>>5&31]&cr and not k&B[m&31]else 8e9 if m==ka else 7e9 if m==kb else ht[s][m],reverse=1)
   m=o[i];f,e,c=B[m&31],B[m>>5&31],m>>10;N,V=(b&~c,w^f|e)if s else(b^f|e,w&~c)
   ic=0 if k&f else e&cr;K=(k&~c^f)|e if k&f else k&~c|ic
   z=0 if c else q+1;r=p>0<d-2 and not(j or ic)and i>2 and m not in(ka,kb)
   v=-S(N,V,K,s^1,z,g+1,d-1-r,-a-1,-a,p+1)if i else-S(N,V,K,s^1,z,g+1,d-1,-t,-a,p+1)
   if i and v>a and(r or v<t)and not ab:v=-S(N,V,K,s^1,z,g+1,d-1,-t,-a,p+1)
   if ab:return 0
   if v>bs:bs,bm=v,m
   if v>a:
    a=v
    if a>=t:
     if not(c or ic):
      if ka!=m:k1[p],k0[p]=ka,m
      ht[s][m]+=d*d+1
     break
  if not p:rm=bm
  if not u0 or bs or q+d<38 and g+d<398:T[tk]=d,(bs>=t)+(bs<=a0)*2,bs+p*((bs>9e4)-(bs<-9e4)),bm
  return bs
 bm=bs=bd=0
 for d in range(1,65):
  lm=1e9 if d<2 else bud;v=S(b,w,k,sd,q,gp,d,-M-1,M+1,0)
  if ab:break
  bm,bs,bd=rm,v,d
  if v>9e4 or v<-9e4 and d>=M+v:break
 return bm,bs,bd,nd
def choose(P,L,G=0):
 if len(L)<2:return L[0]
 s,sd,q=P.split();b=w=k=0
 for i,c in enumerate(s):b|=(c in"bB")<<i;w|=(c in"wW")<<i;k|=(c in"BW")<<i
 bm=search(b,w,k,sd=="w",int(q),G)[0];em={ek(m):m for m in L}
 return em.get(bm)or next((m for x,m in em.items()if x&1023==bm&1023),L[0])
if __name__=="__main__":
 u=os.environ["MAKEFUN_ENV_URL"]
 def pt(p,d):
  with U.urlopen(u+p,json.dumps(d).encode())as r:return json.load(r)
 while(g:=pt("/game",{}))["status"]!="done":
  T.clear()
  while g["status"]=="your_move":g=pt("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"],g["plies"])})
