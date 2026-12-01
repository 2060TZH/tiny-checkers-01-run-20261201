import json,os,sys,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("MAKEFUN_ENV_URL is not set")
def P(p,b):
 r=u.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(r) as x:return json.load(x)
 except Exception as e:sys.exit(str(e))
A="abcdefgh"
D=((-1,1),(1,1),(-1,-1),(1,-1))
R=[i>>2 for i in range(32)];F=[(i&3)*2+((i>>2)&1) for i in range(32)];CT=[4 if 2<=f<=5 else 0 for f in F]
def n(i):return A[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
def m(i,d):
 r=i>>2;f=(i&3)*2+(r&1);r+=d[1];f+=d[0]
 return -1 if r<0 or r>7 or f<0 or f>7 else r*4+((f-(r&1))>>1)
NB=[[m(i,d) for d in D] for i in range(32)];RD=[0,(0,1),(0,1,2,3),(2,3),(0,1,2,3)]
def j(b,i,p,a,c,o):
 v=0
 for u in RD[p]:
  q=NB[i][u]
  if q<0 or not b[q] or (b[q]>2)==(p>2):continue
  t=NB[q][u]
  if t<0 or b[t]:continue
  w=b[q];k=p%2 and R[t]==(7 if p<3 else 0);b[q]=0;b[i]=0;b[t]=p+1 if k else p;v=1
  if k:o.append((a+(t,),c+(q,),1))
  else:j(b,t,p,a+(t,),c+(q,),o)
  b[q]=w;b[i]=p;b[t]=0
 if not v and c:o.append((a,c,0))
def c(b,s):
 o=[]
 for i,p in enumerate(b):
  if p and (p>2)==s:j(b,i,p,(i,),(),o)
 return o
def g(b,s):
 o=c(b,s)
 if o:return o
 for i,p in enumerate(b):
  if p and (p>2)==s:
   for u in RD[p]:
    t=NB[i][u]
    if t>=0 and not b[t]:o.append(((i,t),(),p%2 and R[t]==(7 if p<3 else 0)))
 return o
def y(b,v):
 a,c,k=v;w=list(b);p=w[a[0]];w[a[0]]=0
 for q in c:w[q]=0
 w[a[-1]]=p+1 if k else p
 return w
def e(b,s):
 t=0
 for i,p in enumerate(b):
  if not p:continue
  r=R[i];c=CT[i]
  if p==1:v=100+6*r+c+(8 if r==0 else 0)
  elif p==3:v=100+6*(7-r)+c+(8 if r==7 else 0)
  else:v=300+c+(2 if 2<=r<=5 else 0)
  t+=v if p<3 else -v
 return t if s==0 else -t
N=[0];B=20000;T={};L={};I=10**9
class S(Exception):pass
def h(v,b):
 a,c,k=v;p=b[a[0]];r=R[a[0]];w=R[a[-1]]
 return -(10*len(c)+(5 if k else 0)+(w-r if p==1 else r-w if p==3 else 0))
def q(b,s,a,z,qq):
 N[0]+=1
 if N[0]>B:raise S
 v=e(b,s)
 if v>=z:return z
 if v>a:a=v
 for w in c(b,s):
  v=-q(y(b,w),1-s,-z,-a,0)
  if v>=z:return z
  if v>a:a=v
 return a
def f(b,s,d,a,z,qq):
 N[0]+=1
 if N[0]>B:raise S
 if qq>39:
  v=e(b,s);return -30 if v>0 else 30 if v<0 else 0
 if d==0:return q(b,s,a,z,qq)
 k=(bytes(b),s,qq) if qq>30 else (bytes(b),s);x=T.get(k)
 if x and x[0]>=d:
  if x[1]==0:return x[2]
  if x[1]==1 and x[2]>a:a=x[2]
  elif x[1]==2 and x[2]<z:z=x[2]
  if a>=z:return x[2]
 o=g(b,s)
 if not o:return -100000-d
 w=-I;l=2;B2=None;M=x[3] if x else None
 for j2,v in enumerate(sorted(o,key=lambda v:-99999 if v==M else -9999 if v==L.get(d) else h(v,b))):
  dd=d-1-(1 if j2>2 and not v[1] and d>2 else 0)
  r=-f(y(b,v),1-s,dd,-z,-a,0 if v[1] else qq+1)
  if dd<d-1 and r>a:r=-f(y(b,v),1-s,d-1,-z,-a,0 if v[1] else qq+1)
  if r>w:w=r;B2=v
  if r>a:a=r;l=0
  if a>=z:
   if not v[1]:L[d]=v
   l=1;break
 T[k]=(d,l,w,B2)
 return w
def K(b,s,qq):
 global B
 o=g(b,s)
 if len(o)==1:return o[0]
 B=40000+(24-sum(1 for p in b if p))*2500
 N[0]=0;T.clear();L.clear();r=o[0]
 try:
  for d in range(1,11):
   a=-I;c=None
   for v in sorted(o,key=lambda v:-99999 if v==r else h(v,b)):
    w=-f(y(b,v),1-s,d-1,-I,-a,0 if v[1] else qq+1)
    if w>a:a=w;c=v
   if c:r=c
 except S:pass
 return r
def C(p,L):
 b=[0]*32
 for i,ch in enumerate(p.split()[0]):b[i]={"b":1,"B":2,"w":3,"W":4}.get(ch,0)
 s=0 if p.split()[1]=="b" else 1
 v=K(b,s,int(p.split()[2]));t="".join(n(i) for i in v[0])
 return t if t in L else L[0]
while True:
 G=P("/game",{})
 if G["status"]=="done":break
 while G["status"]=="your_move":
  G=P("/move",{"game":G["game"],"move":C(G["position"],G["legal_moves"])})
 print(f"game {G['game']}: {G['outcome']} by {G['reason']}",file=sys.stderr)
print(f"done: {G.get('wins')} won, {G.get('draws')} drawn, {G.get('losses')} lost",file=sys.stderr)
