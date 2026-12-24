# Singular midpoint residues excluded in the six-low rank-six, thirty-midpoint branch of one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact conditional local obstruction; no unrestricted rank claim.

[Collection index](README.md) · [Thirty-midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md).

**Theorem (restricted).** If exactly thirty defects are midpoint valuations and six are low valuations with no high valuations, and the low residue Gram has rank six, then every midpoint residue is nonsingular (u²!=2). This does not exclude the all-nonsingular branch.

Choose six independent low reference vectors, Gram theta*A with theta²=6, A normalized first row +1 and off-diagonal ±1. There are 2^10 normalized sign matrices. Permuting references and reorienting them to normalize the first row preserves the set of geometric midpoint constraints. The exact switching/permutation orbit census gives 16 orbits of sizes 1 (twice),12,15 (four),20,45 (twice),60 (twice),180 (four), totaling 1024; fourteen orbits have nonsingular A. Every midpoint normalized sign projection s=(1,±1,...,±1) gives V=A^-1 s, r=s^T V. Its coordinates are X=omega V+aH, u=omega²!=0, a²=1−theta*r*u. If u²=2 then u=3 or4; a² is nonzero since theta is not in F7 and r,u are in F7. Thus residue rank is seven and every singular geometry admits multiplicity at most two by the earlier repeated-type lemma with W low span; its perpendicular normal is not perpendicular to X. If residue rank were six, singular midpoint would instead be impossible already by norm.

Assume there is a singular midpoint anchor. Choose u0=3 or4 and fix square-root signs of omega0,a0 by global reflections. For each other allowed projection set K=theta*omega0*s^T A^-1 s0, c=K*omega+a0*a, W(c)=−P(c)/(2u0), N(c)=c²+(K²+a0²*theta*r)W(c)−a0². Then N(c)=2K*c*omega. When K=0 solve N(c)=0; otherwise solve N(c)^2−4K²*c²*W(c)=0. All 686 parameter tuples are checked; nonzero polynomials of degree≤4 result. Factor and solve exactly in F49^12; degree3 factors split in F49^3, degree2/4 in F49^4. For denominator-zero cases u lies in F49² and square roots exist in F49^4. Reject spurious squared roots by original norm/pair equations. The parameter saturation yields counts of 4,3,2,1 candidate types 466,160,52,8 respectively.

All 896 anchors (14 nonsingular orbits × 32 projections ×2 singular signs) have exact compatible type graphs, with singular weight2 and nonsingular weight1. Proper independent-set coloring produces weighted bounds 4:108,5:212,6:230,7:150,8:72,9:18,10:42,12:24,13:22,14:18. Every support thus has actual multiplicity ≤14, contradicting thirty. This is a conditional exclusion, not an assertion that a singular anchor must exist; the all-nonsingular saturation remains a separate question.

## Standalone exact verifier

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
from itertools import permutations
n=6;ps=list(combinations(range(1,n),2))
def mat(bits):
 A=[[0]*n for _ in range(n)]
 for i in range(1,n):A[0][i]=A[i][0]=1
 for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
 return A
def orbit(bits):
 A=mat(bits);out=set()
 for p in permutations(range(n)):
  d=[1]+[A[p[0]][p[j]] for j in range(1,n)]
  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in ps))
 return out
remaining=set(product((1,6),repeat=len(ps)));reps=[]
while remaining:
 b=min(remaining);orbs=orbit(b);assert b in orbs and orbs<=remaining;remaining-=orbs;reps.append((b,len(orbs)))
print('orbits',len(reps),'sizes',Counter(k for b,k in reps),'sum',sum(k for b,k in reps))


params=Counter();lowrecs=[]
for bits,orbit_size in reps:
 A=mat(bits);B=inverse(A)
 if B is None:continue
 M=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);M.append((s,x,dot(s,x)))
 lowrecs.append((A,M))
 for s0,x0,r0 in M:
  for s,x,r in M:
   for u0 in (3,4):params[r0,r,dot(s,x0),u0]+=1
print('nonsingular orbits',len(lowrecs),'parameter count',len(params),flush=True)
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')

L12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed
# f3 irreducible over E4 since base degree3 and 4 are coprime.
def emb4(x):return (x,E4.zero,E4.zero)
def emb3(x):return tuple(E4.embed(a)for a in x)
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)
 F0=K3 if d==3 else E4
 poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))
 assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)
 return tuple((emb3(x)if d==3 else emb4(x))for x in rr)
# square root in E4 for K=0 or c=0 roots: quantities lie in F49²
@lru_cache(None)
def sqrt4(x):
 assert x[1:]==(E4.zero,E4.zero)
 v=x[0]
 if v==E4.zero:return FF.zero
 rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2
 return emb4(rr[0])

def equation(r0,r,rc,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[1][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq
 B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 N=pa([NEG[a0sq],0,1],ps(W,B));F=pa(pm(N,N),ps([0,0]+W,NEG[MUL[4][MUL[K][K]]]))if K else N
 assert F
 fs=factor(F);facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(F,INV[F[-1]])
 return K,a0sq,W,N,fs,F
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,u0):
 K,a0sq,W,N,fs,F=Eq[r0,r,rc,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 assert all(pe0([E(a)for a in F],c,FF)==FF.zero for c in cs)
 for c in cs:
  u=pe0([E(a)for a in W],c,FF)
  if u==FF.zero:continue
  if K and c!=FF.zero:
   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),c)));oms=[om]
  else:
   om=sqrt4(u);oms=[om,FF.n(om)]
  for om in oms:
   if FF.m(om,om)!=u:continue
   a=FF.m(FF.a(c,FF.n(FF.m(E(K),om))),a0i)
   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=FF.one:continue
   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
   out.add((om,a,u))
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(A,B,rc):
 om,a,u=A;om1,a1,u1=B;c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,u1)))==FF.zero
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0);return out

stats=Counter();clstats=Counter();zeropat=Counter();examples={};structures=Counter();seen=set();colorstats=Counter()
for A,M in lowrecs:
 for s0,x0,r0 in M:
  for u0 in(3,4):
   a0=sqrt4(E(ADD[1][NEG[MUL[MUL[7][r0]][u0]]]));anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,anchor)]
   for s,x,r in M:
    for ty in all_types[r0,r,dot(s,x0),u0]:
     if (s,x,ty)!=tv[0]:tv.append((s,x,ty))
   stats[len(tv)]+=1
   adj=[0]*len(tv)
   for a,b in combinations(range(len(tv)),2):
    if compat(tv[a][2],tv[b][2],dot(tv[a][0],tv[b][1])):adj[a]|=1<<b;adj[b]|=1<<a
   sg=[FF.m(ty[2],ty[2])==E(2)for s,x,ty in tv]
   for i in range(1,len(tv)):
    if sg[i]:structures[tv[i][0]==s0,tv[i][2][2]==FF.n(anchor[2]),tv[i][2][2]==anchor[2]]+=1
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:(-adj[i].bit_count(),i)):
    for j,mask in enumerate(bins):
     if not (adj[i]&mask):bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&mask)for mask in bins for i in range(len(tv))if mask>>i&1)
   colorstats[sum(max(2 if sg[i]else 1 for i in range(len(tv))if mask>>i&1) for mask in bins)]+=1
   for mask in maximal_cliques(adj):
    if not mask&1:continue
    ss=sum(1 for i in range(len(tv))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss
    key=(ss,nn);clstats[key]+=1
    if key not in examples:examples[key]=(A, [tv[z]for z in range(len(tv))if mask>>z&1])
print('orbits',len(lowrecs),'weighted color bounds',sorted(colorstats.items()))
print('candidate counts',sorted(stats.items()))
print('anchored cliques',sorted(clstats.items()))
print('singular structure',structures)
print('cache',compat.cache_info())



assert len(reps)==16 and len(lowrecs)==14 and len(params)==686 and sum(stats.values())==896 and max(colorstats)==14

```

## Next falsifiable question

The full low-only rank-six branch remains unresolved at m=30. The all-nonsingular covariance method used in the three-low/three-high case suggests checking whether support-dependent nonlinear moment constraints can similarly force more than thirty nodes. Evidence must include arbitrary-extension validity and exact finite coverage.

```
Can the all-nonsingular feature covariance at six low rank-six references force an impossible distribution of the thirty normalized low projection classes?
```
