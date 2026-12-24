# Five-low one-high rank-deficient mixed branch excluded at thirty midpoint valuations

**Group 13 collective credit · Working paper · December 24, 2026.** Exact radical-coordinate and Laurent covariance restriction; not externally peer reviewed.

[Thirty midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Sixteen-class covariance method](r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md).

**Theorem (restricted).** The rank-deficient mixed branch (l,h,r_L,r_H)=(5,1,4,1) at exactly thirty midpoint valuations is impossible in the algebraic one-zero positive R8 reduction. No unrestricted rank or global m≥31 claim.

Choose four independent low references of Gram theta*A, theta²=6, A normalized zero-diagonal sign matrix. The fifth low vector's projected component W=A^-1 q has norm zero, q normalized sign tuple with q^T A^-1 q=0. The exact twelve low-extension records have no normalized sign projection s to the four basis nodes satisfying s^T W=±1. This is explicitly verified by the nonzero B assertion below, independently of midpoint norm and high coordinates. Consequently if the low coordinate span were rank four, no midpoint could exist. Otherwise the fifth low vector is W+L with L nonzero isotropic radical. The high unit H is perpendicular to low span. Their reference span has dimension six and perpendicular line span(L), hence actual residue dimension seven with a hyperbolic normal complement L,N after choosing N null and <L,N>=1.

A midpoint projection to low basis has V=A^-1 s, R=theta*s^T V; high pairing z=3±theta gives high vector Z=zH, n=z², C=1−n. Its fifth-low pairing must have sign sigma∈{1,−1} relative to theta*omega, so
    b_normal=B*omega, B=theta*(sigma−s^T W)!=0,
    u=omega²!=0, a_normal=(C−R*u)/(2B*omega).
There are eight normalized low-basis patterns, two fifth-low signs and two high signs, or 32 classes. In every class write
    X=Z+omega*U+omega^-1*V0,
where U=V−R/(2B)*L+B*N, V0=C/(2B)*L. They satisfy <U,U>=<V0,V0>=0, 2<U,V0>=C, and perpendicularity to Z.

## 1. Singular branch

Fix a singular anchor u0=3 or4; global reflection of low and normal midpoint components permits one square-root omega0. Normal coefficients are in F49 and determined by the anchor class. Every companion with low reference cross K=theta*omega0*s^T A^-1 s0 and high cross g=z*z0 has inner product
    c=g+C1*omega+Cminus/omega,
    C1=K+a0*B−b0*R/(2B), Cminus=b0*C/(2B).
Here C=1−z² is nonzero at both high signs and b0!=0, so Cminus!=0. Multiply P(c)+2u0*omega²=0 by omega², obtaining a nonzero polynomial of degree≤4 with constant 2*Cminus². Exact factorization and saturation in F49^12 covers every root over arbitrary residue extensions; all original equations are checked. The twelve labeled low-reference extensions reduce to one full-low switching/permutation orbit. Across64 anchors exact candidate counts are102:40,106:20,110:4. The reference perpendicular line is span L and midpoint b_normal!=0; hence the repeated-type lemma caps all singular multiplicities at two (full residue rank seven). Proper weighted coloring bounds support by10 (60 anchors) or8 (4 anchors), ruling out any singular midpoint.

## 2. Laurent covariance in the nonsingular branch

With all30 midpoint features nonsingular, they together with the six reference features form a nondegenerate orthogonal feature basis. Use the exact covariance identity from the preceding papers: inverse pairing matrix minus reference contributions. For this branch coordinate metric has low four theta*A, high unit H, and hyperbolic block L,N. The fifth low reference is W+L, not a coordinate basis vector, so its actual feature projector is explicitly subtracted. Each midpoint feature entry is a Laurent polynomial in omega of exponents −2…2 because X=Z+omega U+omega^-1 V0 and u=omega². Its weighted outer product uses moment sums B_p=sum b_weight*omega^p, p=−4,…,3, and unweighted class count for exponent4 via b_weight*omega^4=1−5*b_weight. All 666 covariance entries and count equation are constructed exactly. The verifier checks reference orthogonality, inverse feature metric, original affine solution and every homogeneous direction.

Group by the two high projections, each with sixteen normalized low sign patterns (four Boolean signs; the fifth-low sign is included). Exact affine projection onto D=B_2 yields the same parity times five-dimensional affine-linear code on the four-cube as for full rank (5,1):
    parity(x)*D(x)=d(x)+t0+t1*x1+t2*x2+t3*x3+t4*x4.
All free directions lie in this code, and the rank over F7 is10. The odd moment B_3 has zero affine constant and homogeneous projection equal to the one-dimensional F49 parity line (rank2 over F7, no zero coordinate). The argument valid over any residue extension follows by decomposing extension-valued moment solutions into F49 components with count residues in the prime field. Therefore any absent class forces B_3=0 throughout the group; no singleton (B_3=b_weight*omega³!=0) can occur. If there is no absence the group has≥16 nodes; otherwise a group of ≤15 nodes could occupy at most7 classes, so at least9 D values would be zero.

Nine zero equations on the Boolean four-cube necessarily contain five independent affine rows, since a nonzero affine-linear form vanishes at most8 vertices. Therefore all possible ≥9-zero D patterns occur among the 3008 independent five-row fits, and every such fit is computed and checked in F49. Across all12 labeled reference records and both groups there is **no** ≥9-zero D pattern. Thus every group needs≥16 nodes and total≥32, contradiction. Unlike the full-rank sixteen-class paper, no doubleton gcd test is needed here.

Both possible actual low coordinate spans and both singular/nonsingular cases are excluded, proving the scoped theorem.

## Exact standalone verification

The singular verifier uses standard-library field arithmetic; the Laurent covariance verifier uses exact NumPy integer arrays and modular field tables only.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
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



params=Counter();records=[];seen=set();fullcount=0
from itertools import permutations
p5=list(combinations(range(1,5),2))
def canon(G):
 return min(tuple(d[i]*d[j]*G[p[i]][p[j]]%7 for i,j in p5)for p in permutations(range(5))for d in ([1]+[G[p[0]][p[i]]for i in range(1,5)],))
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 Ai=inverse(A)
 if Ai is None:continue
 for q in signs:
  extra=tuple(dot(row,q)for row in Ai)
  if dot(q,extra):continue
  fullcount+=1;key=canon([row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]])
  if key in seen:continue
  seen.add(key);M=[]
  for ss in signs:
   V=tuple(dot(row,ss)for row in Ai);R=MUL[7][dot(ss,V)]
   for ep in(1,6):
    B=MUL[7][ADD[ep][NEG[dot(ss,extra)]]];assert B
    for z in(10,45):M.append((ss,V,R,B,z))
  records.append(M)
print('full records',fullcount,'orbits',len(records),'class counts',[len(M)for M in records],flush=True)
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
 @lru_cache(None)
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


@lru_cache(None)
def factor_cached(f):return factor(list(f))
@lru_cache(None)
def quad(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]];r=sqrt4(E(d))
 out=set(FF.m(FF.a(E(NEG[b]),z),E(INV[MUL[2][a]]))for z in (r,FF.n(r)))
 assert all(pe0([E(c),E(b),E(a)],v,FF)==FF.zero for v in out)
 return out

@lru_cache(None)
def cand(R,B,z,rc,z0,u0,om0,a0,b0):
 K=MUL[MUL[7][rc]][om0];g=MUL[z][z0];n=MUL[z][z];C=ADD[1][NEG[n]];out=set()
 B2i=INV[MUL[2][B]]
 C1=ADD[ADD[K][MUL[a0][B]]][NEG[MUL[MUL[b0][R]][B2i]]];Cm=MUL[MUL[b0][C]][B2i];assert Cm
 p=[Cm,g,C1];Q=pa(pa(ps(pm(p,p),2),ps([0]+p,2)),[0,0,6,0,MUL[2][u0]])
 assert Q and Q[0]
 fs=factor_cached(tuple(Q));prod0=[1]
 for f in fs:prod0=pm(prod0,f)
 assert prod0==ps(Q,INV[Q[-1]])
 for om in set(z for f in fs for z in roots(tuple(f))):
  assert om!=FF.zero and pe0([E(v)for v in Q],om,FF)==FF.zero
  u=FF.m(om,om);b=FF.m(E(B),om);a=FF.m(FF.a(E(C),FF.n(FF.m(E(R),u))),FF.i(FF.m(E(2),b)))
  out.add((om,a,b,u))
 for om,a,b,u in out:
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(E(R),u),FF.m(E(2),FF.m(a,b)))==E(C)
  c=FF.a(E(g),FF.a(FF.m(E(K),om),FF.a(FF.m(E(a0),b),FF.m(E(b0),a))))
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
@lru_cache(None)
def compat(A,B,rc,g):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,oo)),FF.a(FF.m(a,bb),FF.m(b,aa))))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
stats=Counter();bounds=Counter()
for M in records:
 for s0,x0,R0,B0,z0 in M:
  C=ADD[1][NEG[MUL[z0][z0]]]
  for u0 in (3,4):
   om0=ROOT[u0];b0=MUL[B0][om0];a0=MUL[ADD[C][NEG[MUL[R0][u0]]]][INV[MUL[2][b0]]]
   anchor=(s0,x0,z0,(E(om0),E(a0),E(b0),E(u0)));tv=[anchor]
   for ss,x,R,B,z in M:
    for ty in cand(R,B,z,dot(ss,x0),z0,u0,om0,a0,b0):
     t=(ss,x,z,ty)
     if t!=anchor:tv.append(t)
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][3],tv[j][3],dot(tv[i][0],tv[j][1]),MUL[tv[i][2]][tv[j][2]]):adj[i]|=1<<j;adj[j]|=1<<i
   weights=[2 if FF.m(t[3][3],t[3][3])==E(2)else 1 for t in tv]
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bounds[sum(max(weights[i]for i in range(len(tv))if m>>i&1)for m in bins)]+=1
 print('progress',sum(stats.values()),'max bound',max(bounds),flush=True)
print('candidate counts',stats,'weighted bounds',bounds,'parameter cache',cand.cache_info())

assert fullcount==12 and len(records)==1 and sum(stats.values())==64 and max(bounds)==10

```

### Verifier 2

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

import numpy as np
AA=np.array(ADD,dtype=np.uint8);MM=np.array(MUL,dtype=np.uint8);NN=np.array(NEG,dtype=np.uint8)
pairs7=[(i,j)for i in range(7)for j in range(i,7)]
pairs36=[(i,j)for i in range(36)for j in range(i,36)]
def matrefs(r,h):
 p=list(combinations(range(1,r),2))
 for lb in product((1,6),repeat=len(p)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),v in zip(p,lb):A[i][j]=A[j][i]=v
  B=inv(A)
  if B is None:continue
  L=[]
  for s in ((1,)+x for x in product((1,6),repeat=r-1)):
   x=tuple(dot(row,s)for row in B);L.append((x,MUL[7][dot(s,x)]))
  for hb in product((10,45),repeat=h*(h-1)//2):
   C=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
   for (i,j),v in zip(combinations(range(h),2),hb):C[i][j]=C[j][i]=v
   D=inv(C)
   if D is None:continue
   H=[]
   for s in product((10,45),repeat=h):
    y=tuple(dot(row,s)for row in D);H.append((y,dot(s,y)))
   G=[[0]*7 for _ in range(7)]
   for i in range(r):
    for j in range(r):G[i][j]=MUL[7][A[i][j]]
   for i in range(h):
    for j in range(h):G[r+i][r+j]=C[i][j]
   G[6][6]=1
   yield G,L,H
def inverse_metric(G,r):
 M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(pairs7):
  n1=MUL[1 if i==j else 2][G[i][j]]
  for w,(k,l)in enumerate(pairs7):
   n2=MUL[1 if k==l else 2][G[k][l]]
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):
     a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[n1][n2]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1
 Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 # subtract six reference feature projectors
 for i in range(6):
  z=[0]*36;z[pairs7.index((i,i))]=1
  if i<r:z[35]=1;w=1
  else:z[28+i]=1;w=3
  assert dot(z,[dot(row,z)for row in M])==(1 if i<r else 5)
  for a,b in pairs36:Mi[a][b]=ADD[Mi[a][b]][NEG[MUL[w][MUL[z[a]][z[b]]]]]
 return [Mi[i][j]for i,j in pairs36]
def classcols(V,R,Z,n):
 # sparse feature polys with monomials (omega exponent, normal exponent).
 C=ADD[1][NEG[n]];co=[{(1,0):v}for v in V]+[{(0,0):z}for z in Z]+[{(0,1):1}]
 def mulpoly(p,q):
  out={}
  for (a,b),x in p.items():
   for (c,d),y in q.items():
    k=(a+c,b+d);out[k]=ADD[out.get(k,0)][MUL[x][y]]
  return {k:v for k,v in out.items()if v}
 f=[mulpoly(co[i],co[j])for i,j in pairs7]+co+[{(2,0):1}]
 U=np.zeros((len(pairs36),9),dtype=np.uint8)
 def insert(row,a,b,v):
  if not v:return
  if b>=2:
   insert(row,a,b-2,MUL[v][C]);insert(row,a+2,b-2,NEG[MUL[v][R]])
  elif a==4:
   assert b==0;U[row,8]=ADD[U[row,8]][v];U[row,0]=ADD[U[row,0]][NEG[MUL[5][v]]]
  else:
   assert a<=3 and b<=1;idx=a+4*b;U[row,idx]=ADD[U[row,idx]][v]
 for row,(i,j)in enumerate(pairs36):
  for (a,b),v in mulpoly(f[i],f[j]).items():insert(row,a,b,v)
 return U
def eliminate(G,L,H,r):
 blocks=[classcols(V,R,Z,n)for V,R in L for Z,n in H];N=len(blocks)
 M=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(inverse_metric(G,r),dtype=np.uint8)[:,None]],axis=1)
 rank=0
 for j in range(8*N):
  nz=np.flatnonzero(M[rank:,j])
  if not len(nz):continue
  i=rank+int(nz[0]);M[[i,rank]]=M[[rank,i]];M[rank]=MM[INV[int(M[rank,j])],M[rank]]
  ids=np.flatnonzero(M[rank+1:,j])+rank+1
  M[ids]=AA[M[ids],NN[MM[M[ids,j,None],M[rank,None,:]]]]
  rank+=1
 T=M[rank:,8*N:];assert not M[rank:,:8*N].any()
 # F7 count constraints, append total mod 7.
 T=np.concatenate([T%7,T//7,np.array([[1]*N+[30%7]],dtype=np.uint8)],axis=0)
 T=T.astype(np.int16);r2=0;piv=[]
 for j in range(N):
  nz=np.flatnonzero(T[r2:,j])
  if not len(nz):continue
  i=r2+int(nz[0]);T[[i,r2]]=T[[r2,i]];T[r2]=T[r2]*pow(int(T[r2,j]),-1,7)%7
  ids=np.flatnonzero(T[:,j]);ids=ids[ids!=r2];T[ids]=(T[ids]-T[ids,j,None]*T[r2,None,:])%7
  piv.append(j);r2+=1
 bad=bool(T[r2:,-1].any())
 free=[j for j in range(N)if j not in piv]
 return rank,r2,bad,T[:r2],piv,free

def rref(T):
 T=T.copy().astype(np.int16);rank=0;piv=[]
 for j in range(T.shape[1]-1):
  nz=np.flatnonzero(T[rank:,j])
  if not len(nz):continue
  i=rank+int(nz[0]);T[[i,rank]]=T[[rank,i]];T[rank]=T[rank]*pow(int(T[rank,j]),-1,7)%7
  ids=np.flatnonzero(T[:,j]);ids=ids[ids!=rank];T[ids]=(T[ids]-T[ids,j,None]*T[rank,None,:])%7
  piv.append(j);rank+=1
 return T[:rank],piv,bool(T[rank:,-1].any())
def affine(G,L,H,r):
 blocks=[classcols(V,R,Z,n)for V,R in L for Z,n in H];N=len(blocks)
 M=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(inverse_metric(G,r),dtype=np.uint8)[:,None]],axis=1)
 P=M[:,:8*N];Q=M[:,8*N:]
 T=np.concatenate([np.concatenate([P%7,6*(P//7)%7,Q%7],axis=1),np.concatenate([P//7,P%7,Q//7],axis=1)],axis=0)
 T=np.vstack([T,np.array([0]*(16*N)+[1]*N+[30%7])])
 R,piv,bad=rref(T);assert not bad
 free=[i for i in range(T.shape[1]-1)if i not in piv]
 sol=np.zeros((T.shape[1]-1,len(free)+1),dtype=np.int16)
 for j,i in enumerate(free):sol[i,j]=1
 for k,i in enumerate(piv):
  sol[i,:-1]=-R[k,free]%7;sol[i,-1]=R[k,-1]
 # exact check all directions and particular
 assert np.all((T[:,:-1]@sol[:,:-1])%7==0)and np.all((T[:,:-1]@sol[:,-1])%7==T[:,-1])
 inds=[list(range(8*i,8*i+8))+list(range(8*N+8*i,8*N+8*i+8))+[16*N+i]for i in range(N)]
 return sol,inds

# Laurent midpoint feature X=Z+omega U+omega^-1 V.
def refs():
 r=4;ps=list(combinations(range(1,r),2));seen=set()
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for(i,j),v in zip(ps,bits):A[i][j]=A[j][i]=v
  Ai=inv(A)
  if Ai is None:continue
  for q in ((1,)+p for p in product((1,6),repeat=r-1)):
   W=tuple(dot(row,q)for row in Ai)
   if dot(q,W):continue
   G=[[0]*7 for _ in range(7)]
   for i in range(r):
    for j in range(r):G[i][j]=MUL[7][A[i][j]]
   G[4][4]=1;G[5][6]=G[6][5]=1
   ref=[]
   for i in range(r):
    x=[0]*7;x[i]=1;ref.append((x,0,1,1))
   ref.append((list(W)+[0,1,0],0,1,1));ref.append(([0]*4+[1,0,0],1,0,3))
   M=[]
   for s in ((1,)+p for p in product((1,6),repeat=r-1)):
    V=tuple(dot(row,s)for row in Ai);R=MUL[7][dot(s,V)]
    for sig in(1,6):
     B=MUL[7][ADD[sig][NEG[dot(s,W)]]];assert B
     for z in (10,45):
      n=MUL[z][z];C=ADD[1][NEG[n]];t=INV[MUL[2][B]]
      U=list(V)+[0,NEG[MUL[R][t]],B];Y=[0]*5+[MUL[C][t],0];Z=[0]*4+[z,0,0]
      assert dot(U,[dot(row,U)for row in G])==0 and dot(Y,[dot(row,Y)for row in G])==0
      assert MUL[2][dot(U,[dot(row,Y)for row in G])]==C
      M.append((U,Y,Z,n))
   yield G,ref,M
def metric_rhs(G,refs):
 M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(pairs7):
  n1=MUL[1 if i==j else 2][G[i][j]]
  for w,(k,l)in enumerate(pairs7):
   n2=MUL[1 if k==l else 2][G[k][l]];a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[n1][n2]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in refs:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append(z)
  assert dot(z,[dot(row,z)for row in M])==INV[w]
  for a,b in pairs36:Mi[a][b]=ADD[Mi[a][b]][NEG[MUL[w][MUL[z[a]][z[b]]]]]
 assert all(dot(x,[dot(row,y)for row in M])==0 for x,y in combinations(zz,2))
 return [Mi[i][j]for i,j in pairs36]
def cols(U,Y,Z):
 co=[{1:x,-1:y,0:z}for x,y,z in zip(U,Y,Z)]
 def mulpoly(p,q):
  out={}
  for a,x in p.items():
   for b,y in q.items():out[a+b]=ADD[out.get(a+b,0)][MUL[x][y]]
  return {k:v for k,v in out.items()if v}
 f=[mulpoly(co[i],co[j])for i,j in pairs7]+co+[{2:1}]
 mat=np.zeros((len(pairs36),9),dtype=np.uint8)
 for row,(i,j)in enumerate(pairs36):
  for a,v in mulpoly(f[i],f[j]).items():
   if a==4:mat[row,8]=ADD[mat[row,8]][v];mat[row,4]=ADD[mat[row,4]][NEG[MUL[5][v]]]
   else:assert -4<=a<=3;mat[row,a+4]=v
 return mat
def aff(G,ref,M):
 blocks=[cols(U,Y,Z)for U,Y,Z,n in M];N=len(blocks)
 Q=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(metric_rhs(G,ref),dtype=np.uint8)[:,None]],axis=1)
 P=Q[:,:8*N];Q=Q[:,8*N:]
 T=np.concatenate([np.concatenate([P%7,6*(P//7)%7,Q%7],axis=1),np.concatenate([P//7,P%7,Q//7],axis=1)],axis=0)
 T=np.vstack([T,np.array([0]*(16*N)+[1]*N+[30%7])])
 R,piv,bad=rref(T);assert not bad
 free=[i for i in range(T.shape[1]-1)if i not in piv];sol=np.zeros((T.shape[1]-1,len(free)+1),dtype=np.int16)
 for j,i in enumerate(free):sol[i,j]=1
 for k,i in enumerate(piv):sol[i,:-1]=-R[k,free]%7;sol[i,-1]=R[k,-1]
 assert np.all((T[:,:-1]@sol[:,:-1])%7==0)and np.all((T[:,:-1]@sol[:,-1])%7==T[:,-1])
 return sol

X=np.array([(1,)+p for p in product((1,6),repeat=4)],dtype=np.int16);chi=np.prod(X[:,1:],axis=1)%7
invs=[];subsets=[]
for sub in combinations(range(16),5):
 A=inv(X[list(sub)].tolist())
 if A is not None:invs.append(A);subsets.append(sub)
invs=np.array(invs,dtype=np.int16);subsets=np.array(subsets,dtype=np.int16);assert len(subsets)==3008

def patterns(sol,idx,N):
 def rows(m):return [8*j+m for j in idx]+[8*N+8*j+m for j in idx]
 R=sol[rows(6)];R0=R[:16];R1=R[16:];u=subsets[0];A=invs[0]
 for T in (R0,R1):
  ts=(T[:,:-1]*chi[:,None])%7;coef=(A@ts[u])%7;assert np.all((X@coef-ts)%7==0)
 _,p,_=rref(R);assert len(p)==10
 O=sol[rows(7)];assert not O[:,-1].any();_,p,_=rref(O);assert len(p)==2
 for T in (O[:16],O[16:]):assert np.all((T[:,:-1]-chi[:,None]*T[0,None,:-1])%7==0)
 d0=(R0[:,-1]*chi)%7;d1=(R1[:,-1]*chi)%7
 c0=np.einsum('nij,nj->ni',invs,(-d0[subsets])%7)%7;c1=np.einsum('nij,nj->ni',invs,(-d1[subsets])%7)%7
 a=(c0@X.T+d0)%7;b=(c1@X.T+d1)%7;z=((a==0)&(b==0)).sum(axis=1);D=(a*chi)%7+7*((b*chi)%7)
 return set(tuple(int(v)for v in row)for row in D[z>=9])


records=0
for G,ref,M in refs():
 records+=1;sol=aff(G,ref,M);N=len(M)
 for h in range(2):
  assert not patterns(sol,list(range(h,N,2)),N)
assert records==12
print('records',records,'all 24 groups no D patterns with nine zeros; >=32 nodes')

```

## Next falsifiable question

Only three m=30 size/rank tuples remain: (1,5,0,5), (6,0,5,0), (6,0,6,0), with previously excluded subbranches retained. The low-only nonsingular problem now suggests direct Walsh covariance on all six low pairing forms to fix 31 of32 weighted-defect-squared moments and use absent-class singleton saturation.

```
Can the direct Walsh covariance affine line of weighted defect-square moments exclude all thirty-node nonsingular supports at six low references, for both nondegenerate and radical low spans?
```
