import json as J,os,urllib.request as u
N=[0,0,0];Y={};E={};H={};Q={};M=0xf7fbfdfef;D=0x80c060301;L=0x3198cc663;C=52005888;G=1671168;P=0x361b0d86c;F=0x633198cc6;c=int.bit_count;V=[int(f'{i:012b}'[::-1],2)for i in range(4096)];R=[x//9*2+2j*(x%9%5)+(x%9>4)*(1+1j)for x in range(36)]
Z=lambda x:V[x&4095]<<24|V[x>>12&4095]<<12|V[x>>24]if x else 0
A=lambda v,p:v+p*(v>9e4)-p*(v<-9e4)
def K(m,k,o,z,p,j):
 r=[];a=r.append
 if j:
  def df(s,x,u,e,n):
   g=0
   for d in(4,5)+(-4,-5)*i:
    if(q:=s+d+d)>-1 and u&(v:=1<<s+d)and e&(w:=1<<q):
     g=1;y=x|v;t=n+1+2*(v&z>0)
     if i<1 and w>>32:a((t+2,b|w|y<<36,m^b,k|w,o&~y,z&~y))
     else:df(q,y,u^v,(e|1<<s)^w,t)
   g or n and a((n,b|(e:=1<<s)|x<<36,m^(f:=b^e)*(1-i),k^f*i,o&~x,z&~x))
  for i,t in(0,j&m),(1,j&k):
   while t:b=t&-t;t^=b;df(b.bit_length()-1,0,o|z,p,0)
  return r
 for h in 4,5:
  t=m<<h&p
  while t:b=t&-t;t^=b;u=b>>32;a((u>0,(f:=b>>h)^b,m^f^(u<1)*b,k|b*(u>0),o,z))
  if k:
   for t,s in(k<<h&p,1),(k>>h&p,0):
    while t:b=t&-t;t^=b;q=(b>>h if s else b<<h)^b;a((0,q,m,k^q,o,z))
 return r[::-1]
def I(m,k,o,z,r,s,t,w):
 if(X:=(m,k,o,z))in E:return E[X]
 a,b,e,g=map(c,(m,o,k,z));q=m|o;f=m|k;y=o|z
 v=100*a-142*b+(e-g)*225+6*(c(q&0xf0783c1e0)+2*c(q&0xf7803de00)+4*c(q>>18))+2*(c(m&P)-c(o&P))+4*(c(m&F)-c(o&F))+4*(c(f&r)+c(f&s)+c(k&t)+c(k&w)-c(y&t)-c(y&w)-c(z&r)-c(z&s))-3*(abs(2*c(m&L)-a)-abs(2*c(o&L)-b))
 if b:v+=10*c(m&15)+6*c(m&14)+16*(m&10>9)+12*(m&70>69)
 if a:q=o>>32;v-=10*c(q)+6*c(q&7)+16*(q&5>4)+12*(o>>29&49>48)
 if k|z:v+=16*(c(k&C)-c(z&C))+8*(c(k&G)-c(z&G))-14*(c(k&D)-c(z&D))
 if a+b+e+g<11 and abs(q:=100*(a-b)+225*(e-g))>79:
  x,y,u,h=(k,y,z,1)if q>0 else(z,f,k,-1)
  if x and y:v-=h*(int(sum(abs(R[i]-R[j])for i in range(36)if x>>i&1 for j in range(36)if y>>j&1)*8/c(x)/c(y))-(u and 14*c(u&D)-12*c(u&4429185288)))
 E[X]=v;return v
def S(m,k,o,z,d,a,b,n,l):
 N[0]+=1
 if N[0]>18000:raise OSError
 if n>39 or l>=N[2]:return 0
 u=o|z;f=m|k;p=M^(f|u);r,s,t,w=p>>4,p>>5,p<<4,p<<5
 j=(r&u)>>4&f|(s&u)>>5&f|(t&u)<<4&k|(w&u)<<5&k
 if not j:
  if not((r|s)&f|(t|w)&k):return l-10**5
  if d<1:v=I(m,k,o,z,r,s,t,w)+6;return v*(40-n)//20 if n>20 else v
 X=m,k,o,z;e=Y.get(X)
 if l and e and e[0]>=d and n<22:
  v=A(e[1],-l)
  if(e[2]<1 or v>=b)and(e[2]>-1 or v<=a):return v
 if not j and l>0<d<4 and b==a+1 and abs(b)<9e4 and(v:=I(m,k,o,z,r,s,t,w)+6)-220*d>=b:return v
 g=K(m,k,o,z,p,j);y=e and e[3];t=Q.get(l,0)
 len(g)>1 and g.sort(key=lambda x:-(9**9*((q:=x[1])==y)or x[0]*9**7 or 9**6*(q==t)or H.get(q,0)))
 B=a;P=-9**9;U=g[0][1];C=(j<1)*(n+1),l+1;W=d and d-(len(g)>1 or not 0<l<24)
 for i,(h,q,u,f,r,s)in enumerate(g):
  D=Z(r),Z(s),Z(u),Z(f)
  if i and d:
   x=(l>0<d-2 and j|h<1 and i>1 and q!=t)*(1+(d>4<i))
   v=-S(*D,W-x,-a-1,-a,*C)
   if v>a and x:v=-S(*D,W,-a-1,-a,*C)
  if i*d<1 or a<v<b:v=-S(*D,W,-b,-a,*C)
  if v>P:P=v;U=q
  if P>a:
   a=P
   if l<1:N[1]=q
  if a>=b:
   if d and j<1:Q[l]=U;H[U]=H.get(U,0)+d*d
   break
 if not e or d>=e[0]or l<1:Y[X]=d,A(P,l),(a>=b)-(P<=B),U if P>B else y or U
 return P
def T(W):
 g=W["legal_moves"]
 if len(g)<2:return g[0]
 f,t,q=W["position"].split();m,k,o,z=[sum(1<<i+(i+4>>3)for i,x in enumerate(f)if x==h)for h in'bBwW']
 w=t=='w';n=int(q);N[:]=0,0,400-W.get("plies",0);p=0
 if w:m,k,o,z=Z(o),Z(z),Z(m),Z(k)
 for d in Y,E,H,Q:(d in(H,Q)or len(d)>2e5)and d.clear()
 for d in range(1,40):
  try:
   h=40 if d>3 and abs(p)<8e4 else 9**9;a,b=p-h,p+h
   while 1:
    v=S(m,k,o,z,d,a,b,n,0)
    if v<=a:a=-9**9
    elif v>=b:b=9**9
    else:p=v;break
   if p*p>8e9:break
  except OSError:break
 for s in g:
  q=[35*w+(1-2*w)*((i:=ord(b)*8+ord(a)-489>>1)+(i+4>>3))for a,b in zip(s[::2],s[1::2])]
  if(1<<q[0]|1<<q[-1]|(abs(q[1]-q[0])>6)*sum(1<<(x+y>>1)for x,y in zip(q,q[1:]))<<36)==N[1]:return s
 return g[0]
U=os.getenv("MAKEFUN_ENV_URL")or exit()
def O(p,**b):
 try:return J.load(u.urlopen(u.Request(U+p,J.dumps(b).encode(),{"Content-Type":"application/json"}),timeout=9))
 except:return{}
s="status"
while(g:=O("/game")).get(s)!="done":
 while g.get(s)=="your_move":
  i=g["game"];f=lambda s:O("/move",game=i,move=s);g=f(T(g))or f(g["legal_moves"][0])or O("/resign",game=i)