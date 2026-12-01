# STARKEEPER checkers engine: alpha-beta + transposition table.
import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit("MAKEFUN_ENV_URL is not set")
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urllib.request.urlopen(r)as s:return json.load(s)
 except Exception as e:sys.exit(f"{p}: {e}")
D=((1,1),(1,-1),(-1,1),(-1,-1))
def rf(i):
 r=i//4;return r,2*(i%4)+(r&1)
def sq(r,f):
 return r*4+f//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
MIR=[sq(7-rf(i)[0],7-rf(i)[1])for i in range(32)]
MAN=(6,6,6,6,4,6,6,4,5,7,7,6,7,10,10,8,9,13,13,10,12,17,16,13,17,22,21,18,0,0,0,0)
KNG=(0,2,2,0,2,5,5,2,2,6,8,3,0,6,9,3,3,9,6,0,3,8,6,2,2,5,5,2,0,2,2,0)
def gen(b,s):
 own="bB"if s=="b"else"wW";foe="wW"if s=="b"else"bB";fwd=1 if s=="b"else-1;caps=[]
 for i in range(32):
  p=b[i]
  if p not in own:continue
  dirs=D if p.isupper()else((fwd,1),(fwd,-1))
  def jmp(bd,pos,path,cp):
   pr,pf=rf(pos);found=False
   for dr,df in dirs:
    mid=sq(pr+dr,pf+df);land=sq(pr+2*dr,pf+2*df)
    if mid<0 or land<0:continue
    if bd[mid]in foe and bd[land]==".":
     found=True;nb=bd[:];piece=bd[pos];nb[pos]=".";nb[mid]="."
     cr=not piece.isupper()and land//4==(7 if s=="b"else 0)
     nb[land]=piece.upper()if cr else piece
     if cr:caps.append((path+[land],cp+[mid]))
     else:jmp(nb,land,path+[land],cp+[mid])
   if not found and cp:caps.append((path,cp))
  jmp(b,i,[i],[])
 if caps:return caps
 mv=[]
 for i in range(32):
  p=b[i]
  if p not in own:continue
  dirs=D if p.isupper()else((fwd,1),(fwd,-1));r,f=rf(i)
  for dr,df in dirs:
   t=sq(r+dr,f+df)
   if t>=0 and b[t]==".":mv.append(([i,t],[]))
 return mv
def apl(b,m):
 path,cp=m;nb=b[:];piece=nb[path[0]];nb[path[0]]="."
 for c in cp:nb[c]="."
 if not piece.isupper()and path[-1]//4 in(0,7):piece=piece.upper()
 nb[path[-1]]=piece;return nb
def ev(b):
 s=0;mb=mw=0
 for i in range(32):
  p=b[i]
  if p=="b":s+=100+MAN[i];mb+=1
  elif p=="B":s+=178+KNG[i]
  elif p=="w":s-=100+MAN[MIR[i]];mw+=1
  elif p=="W":s-=178+KNG[MIR[i]]
 if mb+mw<=10 and s:s+=(mb-mw)*(10-mb-mw)*3
 return s
def evs(b,s):return ev(b)if s=="b"else-ev(b)
CAP=12000
nd=[0];tt={}
def neg(b,s,d,a,be,ply,ext):
 nd[0]+=1
 if nd[0]>CAP:return evs(b,s)
 mv=gen(b,s)
 if not mv:return-100000+ply
 if d<=0:
  if mv[0][1]and ext<14:d=1;ext+=1
  else:return evs(b,s)
 key=("".join(b),s);ent=tt.get(key);tm=None
 if ent and ent[0]>=d:
  v,fl,tm=ent[1],ent[2],ent[3]
  if fl==0:return v
  if fl==1:a=max(a,v)
  else:be=min(be,v)
  if a>=be:return v
 elif ent:tm=ent[3]
 o="w"if s=="b"else"b"
 def ok(m):
  if m==tm:return(3,0)
  if m[1]:return(2,sum(3 if b[c].isupper()else 1 for c in m[1]))
  if not b[m[0][0]].isupper()and m[0][-1]//4 in(0,7):return(1,5)
  return(0,0)
 mv.sort(key=ok,reverse=True);best=-10**9;bm=None;aa=a
 for m in mv:
  v=-neg(apl(b,m),o,d-1,-be,-aa,ply+1,ext)
  if nd[0]>CAP:return evs(b,s)
  if v>best:best,bm=v,m
  if v>aa:aa=v
  if aa>=be:break
 if len(tt)<80000:tt[key]=(d,best,0 if a<best<be else 1 if best>=be else 2,bm)
 return best
def choose(pos):
 f=pos.split();b=list(f[0]);s=f[1];nc=int(f[2])if len(f)>2 else 0
 mv=gen(b,s)
 if len(mv)==1:return mv[0]
 nd[0]=0;best=mv[0];o="w"if s=="b"else"b"
 for d in range(1,40):
  sc=[];cb=None;cv=-10**9;a=-10**9
  for m in mv:
   v=-neg(apl(b,m),o,d-1,-10**9,-a,1,0)
   sc.append((v,m))
   if v>cv:cv,cb=v,m
   if v>a:a=v
   if nd[0]>CAP:break
  if nd[0]<=CAP and cb:
   if nc>=26 and cv<-60:
    q=[x for x in sc if not x[1][1]];best=max(q,key=lambda x:x[0])[1]if q else cb
   else:best=cb
   mv=[m for _,m in sorted(sc,key=lambda x:-x[0])]
  if nd[0]>CAP:break
 return best
F="abcdefgh"
def mstr(m):
 return"".join(F[rf(i)[1]]+str(rf(i)[0]+1)for i in m[0])
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":mstr(choose(g["position"]))})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
