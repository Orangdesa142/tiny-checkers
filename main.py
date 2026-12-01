import json,os,sys,urllib.request as q
U=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(1)
F="abcdefgh"
N=[F[2*(i%4)+(i//4)%2]+str(i//4+1)for i in range(32)]
def I(f,r):
 if 0<=f<8 and 1<=r<=8 and(f+r)%2:return(r-1)*4+(f-(r%2==0))//2
 return-1
D=[]
for i in range(32):
 r,c=i//4,i%4;f=2*c+r%2;D.append([(I(f+d,r+1+e),I(f+2*d,r+1+2*e))for d,e in((-1,1),(1,1),(-1,-1),(1,-1))])
V={1:100,2:250,-1:-100,-2:-250}
def J(b,i,p,s,t):
 r=[]
 for k,(d,l)in enumerate(D[i]):
  if p==s and k not in((0,1)if s>0 else(2,3)):continue
  if d<0 or l<0 or b[d]*s>=0 or b[l]:continue
  v=b[d];b[d]=0;b[i]=0;w=p==s and(l>=28 if s>0 else l<4);n=2*s if w else p;b[l]=n
  if w:r.append((t+(l,),(d,)))
  else:
   z=J(b,l,n,s,t+(l,))
   if z:
    for a,c in z:r.append((a,(d,)+c))
   else:r.append((t+(l,),(d,)))
  b[l]=0;b[i]=p;b[d]=v
 return r
def G(b,s):
 c=[]
 for i,p in enumerate(b):
  if p*s>0:c+=J(b,i,p,s,(i,))
 if c:return c
 m=[]
 for i,p in enumerate(b):
  if p*s>0:
   for d,l in D[i]:
    if d>=0 and not b[d]and(p==2*s or(s>0 and d>i)or(s<0 and d<i)):m.append(((i,d),()))
 return m
def E(b,s):
 t=0;M=0;n=0
 for i,p in enumerate(b):
  if not p:continue
  n+=1;r=i//4;a=r if p>0 else 7-r;g=3-abs(2*(i%4)+r%2-3.5)/2
  if abs(p)==1:
   v=100+5*a+g
   if(p>0 and r==0)or(p<0 and r==7):v+=4
  else:v=250+2*g
  M+=v if p>0 else-v;t+=v if p>0 else-v
 return(t+M*(24-n)//10)*s
T={}
C=[0];B=12000
class A(Exception):pass
def S(b,s,d,a,e,y):
 C[0]+=1
 if C[0]>B:raise A
 k=(tuple(b),s);z=T.get(k)
 if z and z[0]>=d:
  if z[2]==0:return z[1]
  if z[2]==1 and z[1]>=e:return z[1]
  if z[2]==2 and z[1]<=a:return z[1]
 m=G(b,s)
 if not m:return-100000+y
 p=[x for x in m if x[1]]
 if d<=0 and not p:return E(b,s)
 if d<=0:m=p
 w=z[3]if z else None
 m.sort(key=lambda x:(0 if x==w else 1,-abs(sum(V[b[u]]for u in x[1])),-((x[0][-1]>=28 and s>0)or(x[0][-1]<4 and s<0))))
 h=-10**9;H=None;a0=a
 for t,c in m:
  o=b[t[0]];v=[b[i]for i in c];b[t[0]]=0
  for i in c:b[i]=0
  n=2*s if o==s and((t[-1]>=28 and s>0)or(t[-1]<4 and s<0))else o;b[t[-1]]=n
  try:v2=-S(b,-s,d-1,-e,-a,y+1)
  finally:
   b[t[-1]]=0;b[t[0]]=o
   for j,i in enumerate(c):b[i]=v[j]
  if v2>h:h=v2;H=(t,c)
  if h>a:a=h
  if a>=e:break
 T[k]=(d,h,0 if h>a0 and h<e else(1 if h>=e else 2),H)
 return h
def M(b,s):
 m=G(b,s)
 if len(m)==1:return m[0]
 r=m[0];C[0]=0
 for d in(2,4,6,8,10,12):
  try:
   u=None;w=-10**9;a=-10**9
   for x in m:
    o=b[x[0][0]];v=[b[y]for y in x[1]];b[x[0][0]]=0
    for y in x[1]:b[y]=0
    n=2*s if o==s and((x[0][-1]>=28 and s>0)or(x[0][-1]<4 and s<0))else o;b[x[0][-1]]=n
    try:v2=-S(b,-s,d-1,-10**9,-a,1)
    finally:
     b[x[0][-1]]=0;b[x[0][0]]=o
     for j,y in enumerate(x[1]):b[y]=v[j]
    if v2>w:w=v2;u=x
    if v2>a:a=v2
   r=u
  except A:break
 return r
def P(p,o):
 r=q.Request(U+p,data=json.dumps(o).encode(),headers={"content-type":"application/json"})
 with q.urlopen(r)as x:return json.load(x)
def O():
 while 1:
  g=P("/game",{})
  if g.get("status")=="done":break
  while g.get("status")=="your_move":
   z=g["position"].split();K={".":0,"b":1,"B":2,"w":-1,"W":-2};b=[K[c]for c in z[0]];s=1 if z[1]=="b" else-1
   v="".join(N[x]for x in M(b,s)[0])
   if v not in g.get("legal_moves",[v]):v=g["legal_moves"][0]
   g=P("/move",{"game":g["game"],"move":v})
if __name__=="__main__":O()
