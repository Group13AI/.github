# At least thirty-one midpoint valuations in the algebraic one-zero positive R8 branch

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local necessary condition from residue geometry, Walsh covariance and finite compatibility; not externally peer reviewed.

[Collection index](README.md) · [Thirty midpoint valuation bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Six-high branch exclusion](r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md) · [Three-low three-high branch](r8-positive37-one-zero-thirty-midpoint-three-low-three-high-exclusion.md) · [Four-low two-high branch](r8-positive37-one-zero-thirty-midpoint-four-low-two-high-exclusion.md) · [Two-four and five-one full reference rank](r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md) · [Five-one rank four low span](r8-positive37-one-zero-thirty-midpoint-five-low-one-high-rank4-exclusion.md) · [Six-low completion](r8-positive37-one-zero-thirty-midpoint-six-low-completion.md).

**Theorem (restricted).** Suppose the signed defects of a one-zero positive R8 rank-37 formula belong to a common real number field. At any place above seven, at least thirty-one of the 36 nonzero signed defects have valuation e/2, where e=v(7). This is a local necessary condition for this algebraic branch, not a proof of unrestricted rank or nonalgebraic or zero-free cases.

## 1. Exactly thirty case partition

The prior theorem gives m≥30. If m=30 then l+h=6. The exact earlier low and high block rank maxima (with ranks 0,…,7) are L=(1,impossible,2,3,5,6,8,10), H=(0,1,2,3,4,6,8,9). The rank sum cannot exceed seven, and a nonzero isotropic low vector cannot be perpendicular to a nondegenerate high span of rank≥6 in residue dimension≤7. Enumeration of sizes/ranks with those constraints gives exactly:
    (l,h,r_L,r_H):
    (0,6,0,5),(0,6,0,6),(1,5,0,5),
    (2,4,2,4),(3,3,3,3),(4,2,4,2),
    (5,1,4,1),(5,1,5,1),(6,0,5,0),(6,0,6,0).
The cited prior scoped papers exclude all but (1,5,0,5). In particular six-low completion includes both rank5 actual span5/radical span6 and rank6, singular and nonsingular. Five-low one-high rank4 covers both actual low coordinate span4 and radical span5. Full reference-rank mixed branches use both singular-anchor and nonsingular covariance tests. We now exclude the outstanding one-low five-high case.

## 2. Reference geometry of one low and five high

Normalize t_i=rho_i/sqrt(7), b_i=(5+t_i²)^-1; midpoint u_i is the nonzero residue of t_i in characteristic seven. The five high vectors have nondegenerate Gram C over F49, diagonal one, off-diagonal alpha,beta=3±theta (theta²=6). These are the roots of P(c)=2c²+2c−1. The sole low reference L is nonzero isotropic (nonzero low-midpoint pairings) perpendicular to high span. Hence total residue dimension seven and a hyperbolic complement to the high span with basis L,N, null vectors <L,N>=1. For any midpoint its high pairings q∈{alpha,beta}^5 determine projection Z=C^-1 q, n=q^T Z. There are32 high projection classes. Set u=omega²!=0 and write
    X=Z+aL+b_normal N, b_normal=theta*omega,
    a=(1−n)/(2*b_normal).
These are exhaustive over a finite extension, with b_normal nonzero. The full low/high reference span has perpendicular line span(L), and <X,L>=b_normal!=0. Therefore every singular type has multiplicity at most two by the earlier repeated-type lifting lemma, valid at arbitrary ramification via an integral unit metric (full residue rank seven).

## 3. Singular anchor finite saturation

A singular midpoint u²=2 has u=3 or4. Fix an anchor high projection Z0, n0, and omega0 sign by reflecting all midpoint normal components; set b0=theta*omega0, a0=(1−n0)/(2b0). For any other high projection Z, g=<Z,Z0>, n=<Z,Z>, the ordinary pair inner product has the rational form
    c=g+C1*omega+Cminus/omega,
    C1=a0*theta, Cminus=b0*(1−n)/(2*theta).
If Cminus!=0, multiply P(c)+2u0*omega²=0 by omega² to obtain a nonzero quartic with constant 2*Cminus². If Cminus=0, solve P(g+C1*omega)+2u0*omega²=0 directly (degree≤2). Each parameter case is checked for a nonzero polynomial. Every factor of degree≤4 over F49 splits in F49^12, by the cubic and quartic subfield construction; all distinct roots are recovered by exact finite arithmetic and original norm/pair equations are rechecked. Reject omega=0. This covers all possible midpoint types over arbitrary extension fields.

The canonical high Gram graph census consists of 34 permutation classes (all nonsingular at rank5). A Gal(F49/F7) Frobenius conjugates theta to -theta and hence interchanges alpha and beta, so the high Gram graph may be complemented without affecting possible weighted compatible support. Explicitly apply Frobenius to every residue coordinate and then reflect both normal components if needed to retain the choice b_normal=theta*omega; norm and pair products are unchanged in the conjugated field and singular sign fixed. The resulting 18 permutation/conjugation classes suffice. Within each fixed Gram, automorphisms permute the high pairing patterns; choose one representative from each anchor orbit. Their numbers across the 18 classes are 6,12,18,12,16,12,20,24,12,18,10,18,24,20,20,24,12,8, totaling286. Two singular signs give572 anchors. Alternatively one sign suffices: take i²=-1 in F49 and send u→-u, omega→i*omega, b_normal→i*b_normal, a→a/i for every midpoint; all norms, ordinary pairings and defect products unchanged, and the anchor sign is swapped. If necessary simultaneously reverse normal signs to preserve a chosen anchor omega root. Thus a one-sign 286-anchor census is exhaustive as well. All singular types have cap2, all nonsingular cap1. Proper independent-set coloring of compatible types bounds actual multiplicity. The exact one-sign census of 286 anchor representatives gives verified weighted coloring bounds 3:12, 4:31, 5:65, 6:123, 7:21, 8:31, 10:3. Maximum10 is far below30. All 286 graphs have been independently checked by a finite-field multiplication accelerator validated on all 144 basis pairs and 1000 deterministic random inputs, and a batched graph evaluator whose first graph edges and deterministic samples from all other graphs were checked against the separate field arithmetic. The direct verifier below implements the same finite arithmetic in standard-library Python. A separate full-parameter polynomial census over all34 high permutation classes and both singular signs found 8026 distinct tuples: degree4:7268, degree3:552, degree2:174, degree1:32, with no identically-zero polynomial. This excludes the entire singular branch.

## 4. Nonsingular branch via direct high-Walsh mass moments

If all midpoint features are nonsingular, the 36 scaled feature vectors (quadratic monomials, linear coordinates, defect scalar) form a nondegenerate orthogonal basis. The full feature pairing M has quadratic block (X·Y)^2−(1/2)|X|²|Y|², linear ordinary pairing, scalar coefficient one. The covariance identity gives inverse M minus reference projectors (one low weight1, five high weight3), equaling sum_mid b_i*z_i*z_i^T.

For each high basis vector Y_j define epsilon_j=(<Y_j,X>−3)/theta on unit midpoint vectors; epsilon_j=±1. The product of any at most two such signs is a linear functional of the feature vector: use the norm-squared quadratic form for constant1, linear coordinate functional for each high pairing, and quadratic coordinate functional for their product. Explicitly epsilon_j=(ell_j−3*trace)/theta; epsilon_i epsilon_j=(ell_i ell_j−3ell_i−3ell_j+9*trace)/theta². All expressions agree on midpoint unit vectors; reference feature projectors are evaluated using their actual scaled feature coordinates, not by assuming those references unit midpoints. Thus for any sign subset J of size≤4, split it into two subsets each of size≤2 and apply the corresponding two feature functionals to the full covariance identity. This gives exactly the Walsh coefficient
    sum_s B_s * product_{j∈J} s_j,    B_s=sum_class b_i.
There are31 such characters on five Boolean signs, all but full parity. The direct inverse Walsh transform (32 invertible in F7) fixes the F49 particular vector d and yields B_s=d_s+t*parity(s), over every residue extension. The exact verifier checks all forward transforms. An independent Laurent covariance affine method agreed with exactly the same finite census.

At least two of32 classes are absent among30 nodes. Any absent class has B_s=0, so t equals one of at most32 F49 critical values. Hence all B_s in F49. Let N_B be number of nonzero B classes, each necessarily occupied. If N_B>30 it is already impossible. Otherwise a singleton at class B!=0 has b=B, u²=B^-1−5, so u lies in F49² and omega in F49^4; reject u=0. Its normal geometry is uniquely determined from omega and its high projection. Recover every singleton candidate, build exact pair-compatibility graph allowing only one from each class, and upper bound its singleton count S by a proper coloring or, if needed, exact maximum clique. Zero-B classes cannot be singletons and can safely be omitted from the lower bound. Every occupied nonzero-B class not singleton requires at least two nodes, so total ≥2*N_B−S.

All34 canonical high Grams were tested (without symmetry reduction). Exact minimum lower bounds by block: 31 (30 blocks),38 (one),53 (one),54 (two). Zero exceptions. Critical patterns with N_B=31 directly impossible; all other bounds obtained by verified graph coloring or exact clique if required. Thus every nonsingular support has more than thirty nodes.


## 5. Conclusion and exact reproduction

Both the nonsingular and singular one-low five-high branches are excluded, completing every exactly-thirty size/rank case of Section1. Therefore at least31 of 36 nonzero signed defects have valuation e/2 at every place above seven in the algebraic one-zero branch.

The following complete standard-library Python verifiers implement the final singular orbit reduction and independent high-Walsh nonsingular mass covariance. The accelerated exact replay uses the same root saturation and graph equations with F49^12 arithmetic represented by its verified 12-dimensional F49 multiplication tensor; its optional C++ graph code is included after the direct verifiers. The accelerated Python script is distributed alongside this paper; compile the appended C++ as a shared library with `g++ -O3 -shared -fPIC fast_field12.cpp -o fast_field12_batch.so` in the verifier directory and run `python verify_m31_l1h5_singular_accelerated.py`.

### Direct verifier 1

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




from itertools import permutations
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
records=[];seen=set();hp=list(combinations(range(5),2))
for bits in product((10,45),repeat=10):
 C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]] if flip==0 else (45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in (0,1))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(C)]
 for j in range(5):
  i=next((i for i in range(j,5)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];v=INV[Z[j][j]];Z[j]=[MUL[v][x]for x in Z[j]]
  for i in range(5):
   if i!=j:
    v=Z[i][j];Z[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[5:]for row in Z];M=[]
  for s in product((10,45),repeat=5):
   z=tuple(dot49(row,s)for row in D);M.append((s,z,dot49(s,z)))
  autos=[p for p in permutations(range(5))if all(C[p[i]][p[j]]==C[i][j]for i,j in hp)]
  anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(5))for p in autos)]
  records.append((M,anchors))
print('graphs',len(seen),'nonsing high blocks',len(records),flush=True)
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
def cand(n,n0,g,u0):
 B=7;om0=ROOT[u0];b0=MUL[B][om0];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]];C=ADD[1][NEG[n]];out=set()
 C1=MUL[a0][B];Cm=MUL[MUL[b0][C]][INV[MUL[2][B]]]
 if Cm:
  p=[Cm,g,C1];Q=pa(pa(ps(pm(p,p),2),ps([0]+p,2)),[0,0,6,0,MUL[2][u0]])
 else:
  p=[g,C1];Q=pa(pa(ps(pm(p,p),2),ps(p,2)),[6,0,MUL[2][u0]])
 assert Q
 fs=factor_cached(tuple(Q));prod0=[1]
 for f in fs:prod0=pm(prod0,f)
 assert prod0==ps(Q,INV[Q[-1]])
 for om in set(z for f in fs for z in roots(tuple(f))):
  assert pe0([E(v)for v in Q],om,FF)==FF.zero
  if om==FF.zero:continue
  u=FF.m(om,om);b=FF.m(E(B),om);a=FF.m(E(C),FF.i(FF.m(E(2),b)))
  out.add((om,a,b,u))
 for om,a,b,u in out:
  c=FF.a(E(g),FF.a(FF.m(E(a0),b),FF.m(E(b0),a)))
  assert FF.m(om,om)==u and FF.m(E(2),FF.m(a,b))==E(C)
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
@lru_cache(None)
def compat(A,B,g):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
stats=Counter();bounds=Counter()
for M,anchors in records:
 for s0,z0,n0 in anchors:
  for u0 in (3,):
   om0=ROOT[u0];b0=MUL[7][om0];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]]
   anchor=(s0,z0,(E(om0),E(a0),E(b0),E(u0)));tv=[anchor]
   for ss,z,n in M:
    for ty in cand(n,n0,dot49(ss,z0),u0):
     t=(ss,z,ty)
     if t!=anchor:tv.append(t)
   stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot49(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   weights=[2 if FF.m(t[2][3],t[2][3])==E(2)else 1 for t in tv];bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bounds[sum(max(weights[i]for i in range(len(tv))if m>>i&1)for m in bins)]+=1
 print('progress',sum(stats.values()),'max bound',max(bounds),flush=True)
print('candidate counts',stats,'weighted bounds',bounds,'parameter cache',cand.cache_info())

assert len(records)==18 and sum(len(a)for M,a in records)==286
assert sum(stats.values())==286 and bounds==Counter({6:123,5:65,4:31,8:31,7:21,3:12,10:3})

```

### Direct verifier 2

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

pairs7=[(i,j)for i in range(7)for j in range(i,7)]
from itertools import permutations
def refs1():
 seen=set();hp=list(combinations(range(5),2))
 for bits in product((10,45),repeat=10):
  C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]for i,j in hp)for p in permutations(range(5)))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0,0]for row in C]+[[0]*5+[0,1],[0]*5+[1,0]]
  ref=[]
  for i in range(5):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*5+[1,0],0,1,1));M=[]
  for s in product((10,45),repeat=5):
   Z=[dot(row,s)for row in D]+[0,0];n=dot(s,Z[:5]);C0=ADD[1][NEG[n]]
   U=[0]*6+[7];Y=[0]*5+[MUL[INV[MUL[2][7]]][C0],0]
   M.append((U,Y,Z,n))
  yield G,ref,M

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


FF=E4;E=FF.embed
sq2={}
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
def omegas(b):
 assert b
 k=ADD[INV[b]][NEG[5]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and u!=FF.zero
  om=sqrt4(u)
  for w in (om,FF.n(om)):out.append((w,u))
 return tuple(out)
@lru_cache(None)
def pair_ok(A,B,g):
 a,b,u=A;aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)

def direct_mass(G,ref):
 M=[[0]*36 for _ in range(36)];tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in pairs7]
 for t,(i,j)in enumerate(pairs7):
  for w,(k,l)in enumerate(pairs7):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in ref:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append((z,w))
 def f(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;a=G[i];b=G[j];q=[]
  for k,l in pairs7:
   v=MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]
   q.append(v)
  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(q,tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 moments={}
 for d in range(5):
  for J in combinations(range(5),d):
   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])
   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
   moments[J]=v
 assert len(moments)==31
 signs=list(product((1,6),repeat=5))
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 d=[MUL[INV[32%7]][dot(list(moments.values()),[ch(s,J)for J in moments])]for s in signs]
 v=[ch(s,range(5))for s in signs]
 for J,m in moments.items():assert dot(d,[ch(s,J)for s in signs])==m
 return d,v
stats=Counter();bounds=Counter();examples={}
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref)
 crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));record=[]
 GH=[row[:5]for row in G[:5]]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(x!=0 for x in B);types=[]
  # Need at least two absent classes among 32 for 30 nodes.
  if nz>30:record.append(nz);stats[nz,0,nz]+=1;continue
  for j,b in enumerate(B):
   if not b:continue
   U,Y,Z,n=M[j];C=ADD[1][NEG[n]]
   for om,u in omegas(b):
    bb=FF.m(E(7),om);aa=FF.m(E(C),FF.i(FF.m(E(2),bb)))
    types.append((j,Z[:5],(aa,bb,u)))
  adj=[0]*len(types)
  for i,j in combinations(range(len(types)),2):
   p,z,A=types[i];q,w,B=types[j]
   if p==q:continue
   g=dot(z,[dot(row,w)for row in GH])
   if pair_ok(A,B,g):adj[i]|=1<<j;adj[j]|=1<<i
  bins=[]
  for i in sorted(range(len(adj)),key=lambda i:-adj[i].bit_count()):
   for j,m in enumerate(bins):
    if not adj[i]&m:bins[j]|=1<<i;break
   else:bins.append(1<<i)
  assert all(not(adj[i]&m)for m in bins for i in range(len(adj))if m>>i&1)
  S=len(bins);lower=2*nz-S
  if lower<=30:S=maxclique(adj);lower=2*nz-S
  stats[nz,S,lower]+=1;record.append(lower)
  if lower<=30:examples.setdefault(lower,(G,t,B,nz,S))
 bounds[min(record)]+=1
 print('record',k+1,'min lower',min(record),flush=True)
print('stats',stats,'record bounds',bounds,'exceptions',examples)

assert bounds==Counter({31:30,54:2,53:1,38:1}) and not examples

```

### Optional exact C++ multiplication and graph evaluator

```cpp
#include <cstdint>
static uint8_t addtab[49][49],multab[49][49],tc[12][12][12];
extern "C" void init12(const uint8_t* coeff){
 for(int x=0;x<49;x++)for(int y=0;y<49;y++){
  int a=x%7,b=x/7,c=y%7,d=y/7;
  addtab[x][y]=(a+c)%7+7*((b+d)%7);
  multab[x][y]=(a*c+6*b*d)%7+7*((a*d+b*c)%7);
 }
 for(int i=0;i<12;i++)for(int j=0;j<12;j++)for(int k=0;k<12;k++)tc[i][j][k]=coeff[(i*12+j)*12+k];
}
extern "C" void mul12(const uint8_t*x,const uint8_t*y,uint8_t*z){
 for(int k=0;k<12;k++)z[k]=0;
 for(int i=0;i<12;i++)if(x[i])for(int j=0;j<12;j++)if(y[j]){
  int a=multab[x[i]][y[j]];
  for(int k=0;k<12;k++)if(tc[i][j][k])z[k]=addtab[z[k]][multab[a][tc[i][j][k]]];
 }
}
extern "C" void graph12(int n,const uint8_t*tv,const uint8_t*g,uint8_t*out){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)out[i*n+j]=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
  const uint8_t *a=tv+36*i,*b=a+12,*u=b+12;
  const uint8_t *aa=tv+36*j,*bb=aa+12,*v=bb+12;
  uint8_t c[12],tmp[12],cc[12],uv[12];
  mul12(a,bb,c);mul12(b,aa,tmp);
  for(int k=0;k<12;k++)c[k]=addtab[c[k]][tmp[k]];
  c[0]=addtab[c[0]][g[i*n+j]];
  mul12(c,c,cc);mul12(u,v,uv);
  bool eq=true;
  for(int k=0;k<12;k++){
   uint8_t q=addtab[addtab[addtab[cc[k]][cc[k]]][addtab[c[k]][c[k]]]][addtab[uv[k]][uv[k]]];
   if(k==0)q=addtab[q][6];
   if(q){eq=false;break;}
  }
  if(eq)out[i*n+j]=out[j*n+i]=1;
 }
}

```

## Scope and next falsifiable question

The theorem is confined to the algebraic one-zero positive branch at a place over seven. Exactly31 midpoint valuations leave five low/high reference nodes, generally increasing normal-space freedom. Next test the high-only rank-five nonsingular case via the same high-Walsh B0 affine line: an absent high class fixes B0; if a nonisotropic-normal singleton exists, fixing its norm-normal anchor reduces every other singleton normal to a quadratic. Evidence required is a complete finite singleton graph or explicit feasible residue support, not extrapolation.

```
Can the exactly31 high-only nonsingular branch be excluded by high-Walsh mass moments and a single nonisotropic-normal singleton anchor?
```
