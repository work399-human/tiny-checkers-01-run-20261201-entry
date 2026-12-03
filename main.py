import http.client,json,os,urllib.parse
U=os.environ.get("MAKEFUN_ENV_URL") or exit(1)
P=urllib.parse.urlparse(U)
def post(a,b):
 h=http.client.HTTPConnection(P.hostname,P.port or 80,timeout=60)
 h.request("POST",a,json.dumps(b),{"Content-Type":"application/json"})
 r=h.getresponse();d=r.read()
 if r.status>399:raise Exception(a)
 return json.loads(d)
F="abcdefgh"
Q=tuple(i//4*8+i%4*2+(i//4)%2 for i in range(32))
def nm(s):return F[s&7]+str(s//8+1)
def ps(p):
 t=p.split()[0];a=[0,0,0,0]
 for i,c in enumerate(t):
  if c!='.':a['bBwW'.index(c)]|=1<<Q[i]
 return tuple(a)
DARK=0xAA55AA55AA55AA55;NH=0x2A552A552A552A55;NA=0xAA54AA54AA54AA54
DD=(((1,1),(-1,1)),((1,-1),(-1,-1)),((1,1),(-1,1),(1,-1),(-1,-1)))
def A(t,u,s,l,m,k):
 t=list(t);o=u*2;v=2-o
 t[o]=t[o]&~(1<<s)|(1<<l)
 if m:t[v]&=~(1<<m);t[v+1]&=~(1<<m)
 w=(not k) and (l>>3)==(7 if u==0 else 0)
 if w:t[o]&=~(1<<l);t[o+1]|=1<<l
 return tuple(t),w
def C(t,u):
 b,c,d,e=t;M=b if u==0 else d;K=c if u==0 else e;E=(d|e) if u==0 else (b|c);T=~(b|c|d|e)&DARK
 if u==0:
  if ((M&NH)<<9&E)<<9&T or ((M&NA)<<7&E)<<7&T:return 1
 else:
  if ((M&NH)>>7&E)>>7&T or ((M&NA)>>9&E)>>9&T:return 1
 return ((K&NH)<<9&E)<<9&T or ((K&NA)<<7&E)<<7&T or ((K&NH)>>7&E)>>7&T or ((K&NA)>>9&E)>>9&T
def J(s,t,u,k,p,o):
 f=s&7;r=s>>3;E=t[2-2*u]|t[3-2*u];O=t[0]|t[1]|t[2]|t[3];z=False
 for g,h in DD[2 if k else u]:
  x=f+g;y=r+h;X=f+2*g;Y=r+2*h
  if 0<=X<8 and 0<=Y<8:
   m=y*8+x;l=Y*8+X
   if (E>>m)&1 and not (O>>l)&1:
    z=True;v,w=A(t,u,s,l,m,k)
    if w:o.append((p+(l,),v,len(p),1))
    else:J(l,v,u,k,p+(l,),o)
 if not z and len(p)>1:o.append((p,t,len(p)-1,0))
def G(t,u):
 o=[];L=[];q=t[2*u]|t[2*u+1];cp=C(t,u)
 while q:
  a=q&-q;s=a.bit_length()-1;q^=a;L.append(s)
  if cp:J(s,t,u,t[1+2*u]>>s&1,(s,),o)
 if o:return o
 O=t[0]|t[1]|t[2]|t[3]
 for s in L:
  k=t[1+2*u]>>s&1;f=s&7;r=s>>3
  for g,h in DD[2 if k else u]:
   x=f+g;y=r+h
   if 0<=x<8 and 0<=y<8:
    l=y*8+x
    if not (O>>l)&1:
     v,w=A(t,u,s,l,0,k);o.append(((s,l),v,0,w))
 return o
R=(0,4,9,15,22,30,40,55)
def Z(q):
 s=0
 while q:
  a=q&-q;x=a.bit_length()-1;q^=a;s+=7-((abs(2*(x&7)-7)+abs(2*(x>>3)-7))//2)
 return s
def V(t,u):
 b,c,d,e=t;m=100*(b.bit_count()-d.bit_count())+300*(c.bit_count()-e.bit_count());s=m+Z(c)-Z(e)
 q=b
 while q:
  a=q&-q;x=a.bit_length()-1;q^=a;s+=R[x>>3]
 q=d
 while q:
  a=q&-q;x=a.bit_length()-1;q^=a;s-=R[7-(x>>3)]
 s+=((m>0)-(m<0))*(24-(b|c|d|e).bit_count())*3
 return s if u==0 else -s
TT={};N=0;B=6000;Dp=1;TOT=0
class X(Exception):pass
def S(t,u,d,a,b,q):
 global N;N+=1
 if N>B:raise X
 k=t+(u,);e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1:
   if e[1]>=b:return e[1]
   a=max(a,e[1])
  elif e[2]==2:
   if e[1]<=a:return e[1]
   b=min(b,e[1])
 ms=G(t,u)
 if not ms:return Dp-d-10000
 if d<=0:
  if q<=0 or not ms[0][2]:return V(t,u)+len(ms)*2
 v=-10**9;o=a;w=b;bm=None;tm=e and e[3]
 ms.sort(key=lambda m:(m[0]!=tm,-m[2],-m[3]))
 for j,(p,c,n,cr) in enumerate(ms):
  s=-S(c,1-u,d-1,-b,-a,q-1) if j==0 else -S(c,1-u,d-1,-a-1,-a,q-1)
  if j and a<s<b:s=-S(c,1-u,d-1,-b,-a,q-1)
  if s>v:v=s;bm=p
  if v>a:a=v
  if a>=b:break
 if abs(v)<9000:TT[k]=(d,v,0 if o<v<w else 1 if v>=w else 2,bm)
 return v
def Rt(t,u,y):
 global N,B,Dp,TOT
 ms=G(t,u)
 if len(ms)==1:return ms[0]
 B=25000 if y<80 else 10000 if y<160 else 5000
 if TOT>4000000:B=5000 if TOT<6000000 else 2000
 bs=ms[0];N=0
 for Dp in range(1,13):
  try:
   a=-10**9;v=-10**9;bm=None
   for j,(p,c,n,cr) in enumerate(ms):
    s=-S(c,1-u,Dp-1,-10**9,-a,12) if j==0 else -S(c,1-u,Dp-1,-a-1,-a,12)
    if j and a<s:s=-S(c,1-u,Dp-1,-10**9,-a,12)
    if s>v:v=s;bm=(p,c,n,cr)
    if s>a:a=s
   bs=bm;ms.remove(bm);ms.insert(0,bm)
  except X:break
 TOT+=N
 return bs
def choose(g):
 t=ps(g["position"]);u=0 if g["position"].split()[1]=="b" else 1
 return "".join(nm(s) for s in Rt(t,u,g.get("plies",0))[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  m=choose(g)
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":m})
print(g.get('wins'),g.get('draws'),g.get('losses'))
