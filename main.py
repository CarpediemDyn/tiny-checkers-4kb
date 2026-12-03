import json,os,urllib.request as u
K=250;B=12000;N=[0];Y={}
F="abcdefgh"
P=[s//8*6+int("02466420"[s%8])for s in range(64)]
W=[P[(7-s//8)*8+s%8]for s in range(64)]
NS=[];JM=[]
for s in range(64):
 r,f=s//8,s%8;a=[];b=[]
 for dr,df in((1,1),(1,-1),(-1,1),(-1,-1)):
  x,y=r+dr,f+df;c,d=r+2*dr,f+2*df
  if 0<=x<8 and 0<=y<8:a.append((x*8+y,dr))
  if 0<=c<8 and 0<=d<8:b.append((x*8+y,c*8+d,dr))
 NS.append(a);JM.append(b)
def bits(b):
 while b:
  l=b&-b;yield l.bit_length()-1;b^=l
def gen(bm,bk,wm,wk,sd):
 if sd==0:mn,kg,em,ek=bm,bk,wm,wk
 else:mn,kg,em,ek=wm,wk,bm,bk
 en=em|ek;oc=bm|bk|wm|wk;fw=1 if sd==0 else -1;lr=255<<56 if sd==0 else 255;out=[]
 def dfs(s,pa,cm,ck,om,ok,em_,ek_,oc_,king):
  got=0
  for ov,la,dr in JM[s]:
   if(not king and dr!=fw)or not(em_|ek_)>>ov&1 or oc_>>la&1:continue
   got=1;ob=1<<ov;nm,nk=em_&~ob,ek_&~ob
   if king:a,b=om,ok^(1<<s)^(1<<la)
   else:a,b=om^(1<<s)^(1<<la),ok
   no=oc_^(1<<s)^(1<<la)^ob
   if not king and(1<<la)&lr:out.append((pa+(la,),cm|(ob&em),ck|(ob&ek),True,False));continue
   dfs(la,pa+(la,),cm|(ob&em),ck|(ob&ek),a,b,nm,nk,no,king)
  if not got and len(pa)>1:out.append((pa,cm,ck,False,king))
 for s in bits(mn):dfs(s,(s,),0,0,mn,kg,em,ek,oc,False)
 for s in bits(kg):dfs(s,(s,),0,0,mn,kg,em,ek,oc,True)
 if out:return out
 for pc,kg_ in((mn,0),(kg,1)):
  for s in bits(pc):
   for to,dr in NS[s]:
    if(kg_ or dr==fw)and not oc>>to&1:out.append(((s,to),0,0,not kg_ and bool((1<<to)&lr),bool(kg_)))
 return out
def ap(bm,bk,wm,wk,sd,mv):
 pa,cm,ck,cr,wk_=mv;fr,to=pa[0],pa[-1];x,y=1<<fr,1<<to
 if sd==0:
  if wk_:bk^=x^y
  elif cr:bm^=x;bk|=y
  else:bm^=x^y
  return bm,bk,wm&~cm,wk&~ck
 if wk_:wk^=x^y
 elif cr:wm^=x;wk|=y
 else:wm^=x^y
 return bm&~cm,bk&~ck,wm,wk
def ev(bm,bk,wm,wk):
 s=0
 for q in bits(bm):s+=100+P[q]
 for q in bits(bk):s+=K
 for q in bits(wm):s-=100+W[q]
 for q in bits(wk):s-=K
 return s
def ms(m):return ''.join(F[s%8]+str(s//8+1)for s in m[0])
def parse(p):
 f=p.split();t=f[0];z=[0,0,0,0]
 for i,ch in enumerate(t):
  if ch!='.':z['bBwW'.index(ch)]|=1<<(i//4)*8+2*(i%4)+(i//4)%2
 return *z,0 if f[1]=='b' else 1,int(f[2])
def cv(m):return -(m[1]|m[2]).bit_count()
class X(Exception):pass
def sr(bm,bk,wm,wk,sd,d,a,b,nc,rp,pl):
 N[0]+=1
 if N[0]>B:raise X
 if nc>=40 or rp+pl>=400:return 0
 mv=gen(bm,bk,wm,wk,sd)
 if not mv:return -10**5+pl
 e=None
 if d<=0:
  v=ev(bm,bk,wm,wk);v=v if sd==0 else -v
  if v>=b:return b
  if v>a:a=v
  mv=[m for m in mv if m[1]|m[2]]
  if not mv:return a
 else:
  key=(bm,bk,wm,wk,sd);e=Y.get(key)
  if e and e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=b)or(e[2]==2 and e[1]<=a)):return e[1]
 mv.sort(key=cv)
 if e and e[3] in mv:mv.remove(e[3]);mv.insert(0,e[3])
 ao=a;bs=-10**9;bv=mv[0]
 for m in mv:
  z=ap(bm,bk,wm,wk,sd,m);v=-sr(z[0],z[1],z[2],z[3],1-sd,d-1 if d>0 else 0,-b,-a,0 if m[1]|m[2] else nc+1,rp,pl+1)
  if v>bs:bs=v;bv=m
  if bs>a:a=bs
  if a>=b:
   if d>0:Y[key]=(d,bs,1,bv)
   return bs
 if d>0:Y[key]=(d,bs,0 if bs>ao else 2,bv)
 return bs if d>0 else a
def root(bm,bk,wm,wk,sd,nc,rp,mv):
 if len(mv)==1:return ms(mv[0])
 mv.sort(key=cv)
 best=mv[0];N[0]=0
 if len(Y)>99999:Y.clear()
 for d in range(1,13):
  try:
   bb=-10**9;cur=best
   for m in mv:
    z=ap(bm,bk,wm,wk,sd,m);v=-sr(z[0],z[1],z[2],z[3],1-sd,d-1,-10**9,10**9,0 if m[1]|m[2] else nc+1,rp,1)
    if v>bb:bb=v;cur=m
   best=cur
  except X:break
 return ms(best)
U=os.environ.get("MAKEFUN_ENV_URL")or exit()
def post(p,b):
 r=u.Request(U+p,data=json.dumps(b).encode(),headers={"Content-Type":"application/json"})
 try:
  with u.urlopen(r,timeout=9)as x:return json.load(x)
 except Exception:return{"_err":1}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  bm,bk,wm,wk,sd,nc=parse(g["position"]);lg=set(g["legal_moves"])
  mv=[m for m in gen(bm,bk,wm,wk,sd)if ms(m)in lg]
  ch=g["legal_moves"][0] if not mv else root(bm,bk,wm,wk,sd,nc,g.get("plies",0),mv)
  h=post("/move",{"game":g["game"],"move":ch})
  if"_err"in h:
   h=post("/move",{"game":g["game"],"move":g["legal_moves"][0]})
   if"_err"in h:h=post("/resign",{"game":g["game"]})
  g=h