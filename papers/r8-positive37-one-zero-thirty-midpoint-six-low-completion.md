# Completion of the six-low thirty-midpoint branch by Walsh covariance and radical anchor tests

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local tensor obstruction; not externally peer reviewed.

[Thirty midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Low six rank-six singular exclusion](r8-positive37-one-zero-thirty-midpoint-low6-singular-exclusion.md) · [Low six rank-five actual span-five exclusion](r8-positive37-one-zero-thirty-midpoint-low6-rank5-span5-exclusion.md).

**Theorem (restricted).** Exactly thirty midpoint valuations and six low valuations with no high valuations are impossible in the algebraic one-zero positive R8 rank-37 reduction. No unrestricted rank theorem follows.

The prior two papers exclude rank-six low branches with any singular midpoint and rank-five branches whose actual low coordinate span is five. By the low-block rank census only ranks five and six are possible. It remains to exclude the singular rank-five radical span-six branch and both nonsingular span-six branches.

## 1. Rank-five radical span-six singular anchor

Choose five independent low references with metric theta*A, theta²=6, normalized zero-diagonal sign matrix A. The sixth low vector is W+L, W=A^-1 q with q^T A^-1 q=0 and L nonzero isotropic radical. The ambient residue space has rank seven; choose N null with <L,N>=1. The 90 labeled extension records reduce to two full six-low-Gram switching/permutation orbits of size45 each. For each of 32 normalized sign patterns (s,sigma), s first sign1, sigma sixth low sign, put
    V=A^-1 s, R=theta*s^T V, B=theta*(sigma−s^T W).
Then a midpoint X=omega V+aL+b_normal N, u=omega²!=0 has
    b_normal=B*omega, 2a*b_normal=1−R*u.
Each orbit has26 classes B!=0 and six B=0. In the latter, R!=0, u=1/R and a is free. In particular a singular midpoint u=3 or4 cannot have B=0 since R=theta*r and theta not in F7. The reference perpendicular is span L, so each singular type has <X,L>=b_normal!=0; the repeat lemma caps such type at multiplicity two.

Choose singular anchor u0 and fix omega0 sign by reflecting all midpoints in the low and normal components (all reference pair squares and midpoint pairings preserved). Its b0=B0*omega0 and a0=(1−R0*u0)/(2b0) belong to F49. For a companion with B!=0 its ordinary pairing is
    c=C1*omega+Cminus/omega,
    C1=theta*(s^T A^-1 s0)*omega0+a0*B−b0*R/(2B),
    Cminus=b0/(2B)!=0.
Multiply P(c)+2u0*omega²=0 by omega² to get a nonzero quartic (constant 2*Cminus²). Recover every root exactly in F49^12. When B=0, u=1/R, its two omega roots and two possible inner products c from P(c)=-2u0*u are recovered in F49² (and embedded in F49^4), with a=(c−theta*(s^T A^-1 s0)*omega0*omega)/b0. Every recovered geometry obeys original norm and pair constraints. This handles every extension field, including B=0 companions.

The exact census has 104 singular anchors (52 per orbit), each with 128 candidate types. Proper weighted coloring with singular weight2 and nonsingular weight1 gives bounds 4:4,5:4,6:64,7:32. Thus no support30 with a singular anchor.

## 2. Direct Walsh covariance for all-nonsingular low-only midpoints

Now assume every one of thirty midpoints is nonsingular. The six low reference features have nonzero diagonal1 and the thirty middle features have nonzero diagonal5+u². Their combined 36-dimensional scaled feature matrix is square and invertible. The same full covariance identity as in the previous midpoint papers applies. We use only its quadratic block, whose feature coordinates are upper-triangular monomials X_i X_j with metric M_Q corresponding to
    (X·Y)^2 − (1/2)|X|²|Y|².
Let l_i (i=0,…,5) be the six actual scaled low vectors, and q_ab(X)=<l_a,X><l_b,X>, a quadratic form in that block. Their actual residue vectors are known exactly in either case: low rank six uses low basis vectors in the metric diag(theta*A,1); low rank five radical uses the five basis vectors and W+L in diag(theta*A,hyperbolic plane). The formal inverse metric exists and is computed exactly. Then
    sum_mid b_i*q_ab(X_i)*q_cd(X_i)
      = q_ab^T*M_Q^-1*q_cd − sum_low q_ab(l_j)*q_cd(l_j).
This follows by applying two linear quadratic-form functionals to the full covariance identity and subtracting low reference terms (weight1). No normal-component or feature-rank assumption beyond nonsingular full basis is needed.

Normalize each midpoint's six signed low pairings to theta*omega times s=(1,±1,…,±1). Thus there are32 classes, and let
    E_s = sum_class b_i*u_i².
Because theta⁴=1 in F7, applying the preceding quartic identity with any even index subset J of size0,2,4 (duplicate index0 to make a four-tuple) gives exactly
    sum_s E_s * product_{j in J} s_j = known coefficient in F49.
Normalized first sign fixed, these 31 functions are distinct Walsh characters on the five Boolean signs; only the full five-sign parity character is missing. The Walsh matrix is invertible because 32 is a unit in characteristic seven. The exact verifier recovers the unique zero-parity-coefficient particular vector by inverse transform, checks all31 forward transforms, and obtains
    E_s=d_s + t*parity(s),  t in the residue field.
This line is valid over any extension, since coefficients and inverse transform lie in F49 and the rank31 relation holds there. Among30 midpoint nodes and32 classes at least two classes are absent. Any absent class has E_s=0 and fixes t among the at most32 F49 critical values. Therefore every E_s belongs to F49 without assuming anything about actual individual defects.

For each critical pattern, let N_E be the number of E_s!=0 classes; these are occupied. If N_E>30 it is immediately impossible. Otherwise, for a singleton in a nonzero class use
    E_s=b*u²=1−5b,  b=(1−E_s)/5, u²=E_s/b.
If this b vanishes or u would vanish, the class cannot be a singleton. Otherwise recover every u in F49² and every omega in F49^4. A singleton is always nonsingular, checked by the original finite denominator.

For nondegenerate low rank six, V=A^-1 s and normal a²=1−theta*r*u; both roots in F49^4. For radical rank-five actual span six, B!=0 classes have the unique a,b_normal given above. For B=0 classes, necessarily u=1/R; if any singleton root has this u, count that class as a freely possible singleton, ignoring all its pair constraints. This deliberately overestimates feasible singleton count (at most six such classes).

For the other classes build the exact pair-equation graph on finite singleton candidates, excluding simultaneous vertices from one class. A verified proper coloring bounds the singleton count, plus the freely allowed B=0 classes; if needed compute exact maximum clique. Denote the resulting upper bound by S. Every nonzero-E class that is not a singleton contains at least two nodes; classes E=0 may be discarded in the lower bound. Thus total midpoint count is at least 2*N_E−S.

Canonical switching/permutation low-Gram census yields 14 nonsingular rank-six orbits and two rank-five radical orbits. Every critical pattern in every orbit is excluded:
    rank6 minimum lower bounds by orbit: 31:3,33:2,36:4,37:1,40:2,46:1,47:1;
    rank5 radical: 31:2.
All are strictly above30. Hence the all-nonsingular low-only branch is impossible. Together with Section1 and prior papers this closes every six-low branch at exactly thirty midpoints.


## Exact standalone verification

Both Python verifiers use standard-library exact finite field arithmetic, independently reconstruct the low-reference orbits, verify original pair equations, check inverse metric and forward Walsh transform, and verify every proper coloring. The Walsh verifier conservatively permits every admissible B=0 radical singleton class without pair testing.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=5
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
p6=list(combinations(range(1,6),2))
def canon(G):
 return min(tuple(d[i]*d[j]*G[p[i]][p[j]]%7 for i,j in p6)for p in permutations(range(6))for d in ([1]+[G[p[0]][p[i]]for i in range(1,6)],))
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
   for ep in (1,6):
    B=MUL[7][ADD[ep][NEG[dot(ss,extra)]]]
    if B or R:M.append((ss,V,R,B))
  records.append(M)
print('full records',fullcount,'orbits',len(records), 'class counts',[len(M)for M in records],flush=True)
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
def cand(R,B,rc,u0,om0,a0,b0):
 K=MUL[MUL[7][rc]][om0];out=set()
 if B:
  B2i=INV[MUL[2][B]]
  C1=ADD[ADD[K][MUL[a0][B]]][NEG[MUL[MUL[b0][R]][B2i]]];Cm=MUL[b0][B2i];assert Cm
  p=[Cm,0,C1];Q=pa(pa(ps(pm(p,p),2),ps([0]+p,2)),[0,0,6,0,MUL[2][u0]])
  assert Q and Q[0]
  fs=factor_cached(tuple(Q));prod0=[1]
  for f in fs:prod0=pm(prod0,f)
  assert prod0==ps(Q,INV[Q[-1]])
  for om in set(z for f in fs for z in roots(tuple(f))):
   assert om!=FF.zero and pe0([E(v)for v in Q],om,FF)==FF.zero
   u=FF.m(om,om);b=FF.m(E(B),om);a=FF.m(FF.a(E(1),FF.n(FF.m(E(R),u))),FF.i(FF.m(E(2),b)))
   out.add((om,a,b,u))
 else:
  assert R
  u=E(INV[R]);om=sqrt4(u)
  for w in (om,FF.n(om)):
   for c in quad(2,2,ADD[6][MUL[2][MUL[u0][INV[R]]]]):
    a=FF.m(FF.a(c,FF.n(FF.m(E(K),w))),E(INV[b0]));out.add((w,a,FF.zero,u))
 for om,a,b,u in out:
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(E(R),u),FF.m(E(2),FF.m(a,b)))==FF.one
  c=FF.a(FF.m(E(K),om),FF.a(FF.m(E(a0),b),FF.m(E(b0),a)))
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
@lru_cache(None)
def compat(A,B,rc):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,oo)),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
stats=Counter();bounds=Counter()
for M in records:
 for s0,x0,R0,B0 in M:
  if not B0:continue
  for u0 in (3,4):
   om0=ROOT[u0];b0=MUL[B0][om0];a0=MUL[ADD[1][NEG[MUL[R0][u0]]]][INV[MUL[2][b0]]]
   anchor=(s0,x0,(E(om0),E(a0),E(b0),E(u0)));tv=[anchor]
   for ss,x,R,B in M:
    for ty in cand(R,B,dot(ss,x0),u0,om0,a0,b0):
     t=(ss,x,ty)
     if t!=anchor:tv.append(t)
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1
   adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   weights=[2 if FF.m(t[2][3],t[2][3])==E(2)else 1 for t in tv]
   # singular companions never have b=0 because R=theta*r and u=3/4.
   assert all(t[2][2]!=FF.zero for t,w in zip(tv,weights)if w==2)
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bounds[sum(max(weights[i]for i in range(len(tv))if m>>i&1)for m in bins)]+=1
 print('progress',sum(stats.values()),'max bound',max(bounds),flush=True)
print('candidate counts',stats,'weighted bounds',bounds,'parameter cache',cand.cache_info())

assert fullcount==90 and len(records)==2 and sum(stats.values())==104 and max(bounds)==7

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

from itertools import permutations
from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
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


FF=E4;E=FF.embed;sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(y,y)==x for y in rr)
 return rr[0]
@lru_cache(None)
def omega_types(e):
 if not e:return ()
 b=MUL[ADD[1][NEG[e]]][INV[5]]
 if not b:return ()
 k=MUL[e][INV[b]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and FF.i(FF.a(E(5),FF.m(u,u)))==E(b)
  om=sqrt4(u)
  for w in(om,FF.n(om)):out.append((w,u))
 return tuple(out)
p6=list(combinations(range(1,6),2));S=[(1,)+x for x in product((1,6),repeat=5)]
def mat(bits,n):
 A=[[0]*n for _ in range(n)]
 for i in range(1,n):A[0][i]=A[i][0]=1
 for(i,j),a in zip(combinations(range(1,n),2),bits):A[i][j]=A[j][i]=a
 return A
def orbit(bits):
 A=mat(bits,6);out=set()
 for p in permutations(range(6)):
  d=[1]+[A[p[0]][p[i]]for i in range(1,6)]
  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in p6))
 return out
remaining=set(product((1,6),repeat=10));reps=[]
while remaining:
 b=min(remaining);o=orbit(b);assert b in o and o<=remaining;remaining-=o;reps.append(b)
def refs():
 # full rank six.
 for b in reps:
  A=mat(b,6);Ai=inv(A)
  if Ai is None:continue
  G=[[MUL[7][a]for a in row]+[0]for row in A]+[[0]*6+[1]]
  L=[[int(i==j)for j in range(7)]for i in range(6)];M=[]
  for s in S:
   V=tuple(dot(row,s)for row in Ai);R=MUL[7][dot(s,V)];M.append((s,V,R,0))
  yield 6,G,L,M
 # radical rank-five span-six: find one five-basis extension per full orbit.
 seen=set()
 for b in product((1,6),repeat=6):
  A=mat(b,5);Ai=inv(A)
  if Ai is None:continue
  for q in ((1,)+x for x in product((1,6),repeat=4)):
   W=tuple(dot(row,q)for row in Ai)
   if dot(q,W):continue
   G0=[row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]]
   key=min(tuple(d[i]*d[j]*G0[p[i]][p[j]]%7 for i,j in p6)for p in permutations(range(6))for d in ([1]+[G0[p[0]][p[i]]for i in range(1,6)],))
   if key in seen:continue
   seen.add(key)
   G=[[MUL[7][a]for a in row]+[0,0]for row in A]+[[0]*5+[0,1],[0]*5+[1,0]]
   L=[[int(i==j)for j in range(7)]for i in range(5)]+[list(W)+[1,0]];M=[]
   for s in S:
    ss=s[:5];V=tuple(dot(row,ss)for row in Ai);R=MUL[7][dot(ss,V)];B=MUL[7][ADD[s[5]][NEG[dot(ss,W)]]];M.append((ss,V,R,B))
   yield 5,G,L,M
P=[(i,j)for i in range(7)for j in range(i,7)]
def gdot(x,y,G):return dot(x,[dot(row,y)for row in G])
def coeff(x,y,G):
 a=[dot(row,x)for row in G];b=[dot(row,y)for row in G]
 return [MUL[a[i]][b[j]]if i==j else ADD[MUL[a[i]][b[j]]][MUL[a[j]][b[i]]]for i,j in P]
def walsh(G,L):
 MQ=[[0]*28 for _ in range(28)]
 for i,(a,b)in enumerate(P):
  n1=MUL[1 if a==b else 2][G[a][b]]
  for j,(c,d)in enumerate(P):
   n2=MUL[1 if c==d else 2][G[c][d]];v=0
   for a0,a1 in set(((a,b),(b,a))):
    for c0,c1 in set(((c,d),(d,c))):v=ADD[v][MUL[G[a0][c0]][G[a1][c1]]]
   MQ[i][j]=ADD[v][MUL[3][MUL[n1][n2]]]
 Mi=inv(MQ);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(28)])==int(i==j)for i,row in enumerate(MQ)for j in range(28))
 moments={}
 for d in (0,2,4):
  for J in combinations(range(6),d):
   a,b,c,e=J+(0,)*(4-d);f=coeff(L[a],L[b],G);g=coeff(L[c],L[e],G)
   v=dot(f,[dot(row,g)for row in Mi])
   for x in L:v=ADD[v][NEG[MUL[MUL[gdot(L[a],x,G)][gdot(L[b],x,G)]][MUL[gdot(L[c],x,G)][gdot(L[e],x,G)]]]]
   moments[J]=v
 assert len(moments)==31
 def sign(s,J):
  z=1
  for j in J:z=z*s[j]%7
  return z
 d=[];parity=[]
 for s in S:
  z=0
  for J,v in moments.items():z=ADD[z][MUL[v][sign(s,J)]]
  d.append(MUL[INV[32%7]][z]);parity.append(sign(s,range(6)))
 # independent forward transform of all known coefficients
 for J,v in moments.items():assert dot(d,[sign(s,J)for s in S])==v
 return d,parity
@lru_cache(None)
def compat(A,B,rc,kind):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.m(E(rc),FF.m(om,oo))
 c=FF.a(c,FF.m(a,aa))if kind==6 else FF.a(c,FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)
stats=Counter();bounds=Counter();ex={}
for kind,G,L,M in refs():
 d,p=walsh(G,L);critical=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,p));low=[]
 for t in critical:
  values=[ADD[a][MUL[b][t]]for a,b in zip(d,p)];nz=sum(v!=0 for v in values)
  if nz>30:low.append(nz);continue
  tv=[];free=0
  for j,(e,(s,V,R,B))in enumerate(zip(values,M)):
   if not e:continue
   if kind==5 and not B:
    if R and any(u==E(INV[R])for om,u in omega_types(e)):free+=1
    continue
   for om,u in omega_types(e):
    if kind==6:
     a=sqrt4(FF.a(E(1),FF.n(FF.m(E(R),u))))
     for z in set((a,FF.n(a))):tv.append((j,s,V,(om,z,FF.zero,u)))
    else:
     b=FF.m(E(B),om);a=FF.m(FF.a(E(1),FF.n(FF.m(E(R),u))),FF.i(FF.m(E(2),b)));tv.append((j,s,V,(om,a,b,u)))
  adj=[0]*len(tv)
  for i,j in combinations(range(len(tv)),2):
   p0,s,V,A=tv[i];p1,z,W,B=tv[j]
   if p0!=p1 and compat(A,B,MUL[7][dot(s,W)],kind):adj[i]|=1<<j;adj[j]|=1<<i
  bins=[]
  for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
   for j,m in enumerate(bins):
    if not adj[i]&m:bins[j]|=1<<i;break
   else:bins.append(1<<i)
  assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
  Smax=len(bins)+free;lower=2*nz-Smax
  if lower<=30:Smax=maxclique(adj)+free;lower=2*nz-Smax
  low.append(lower);stats[kind,nz,Smax,lower,free]+=1
  if lower<=30:ex.setdefault((kind,lower),(G,t,values))
 bounds[kind,min(low)]+=1;print('kind',kind,'min lower',min(low),flush=True)
print('stats',stats,'bound distribution',bounds,'exceptions',ex)

assert bounds==Counter({(6,36):4,(6,31):3,(6,40):2,(6,33):2,(5,31):2,(6,46):1,(6,47):1,(6,37):1}) and not ex

```

## Scope and next falsifiable question

Every six-low branch at exactly thirty midpoints is now excluded. The remaining size/rank case is one-low five-high, with its nonsingular affine-mass singleton obstruction independently checked and its singular-anchor finite census the outstanding task. A full m≥31 theorem requires that last branch and explicit review of the case partition.

```
Does every one-low five-high singular anchor in the remaining thirty-midpoint branch have weighted compatible support strictly below thirty over the algebraic closure?
```
