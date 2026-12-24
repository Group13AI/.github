# A balanced magnitude class has at most fourteen nodes in the one-zero positive R8 radial quartic when every level contains both signs

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite graph and algebraic obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Balanced class upper bound sixteen](r8-positive37-one-zero-balanced-class-limit.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose every nonzero absolute defect magnitude occurs with both signs. Every sign-balanced magnitude class has at most fourteen nodes. In particular, if exactly three magnitudes occur and each class is sign-balanced, their unordered half-class sizes must be one of (4,7,7), (5,6,7), (6,6,6). This is a necessary condition, not an existence claim. It does not resolve unrestricted positive rank 37, monochromatic magnitude classes, zero-free defects, signed rank or border rank.

## 1. Gram reduction for a sixteen-node balanced class

The linked previous bound excludes classes of at least eighteen nodes. Suppose a balanced class has eight nodes of each sign, with squared defect t>0. The established one-zero reduction gives 36 unit vectors in seven dimensions with weights (35+rho_i^2)^(-1) of total one. Distinct inner products satisfy (63c^2+14c−7)/2=−rho_i rho_j. Since all other twenty weights are strictly below 1/35,

    1 < 16/(35+t)+20/35, hence 0<t<35/15.

For either same-sign cell, write D=490−126t. The scaled 8×8 Gram is

    H=A−lambda I−q ee^T >=0, lambda=−1/2−35/sqrt(D), q=9/20−lambda/10>0,

where A is a simple undirected graph adjacency matrix, e is the all-ones vector and rank H<=7. Here −3<lambda<−2. With J=ee^T, B=I−J/10 is positive definite; B^(-1)=I+J/2. Thus H=(A−9J/20)−lambda B. The matrix M=4 B^(-1)(A−9J/20)=4A+2JA−9J is integral, real-similar to a symmetric matrix through the positive definite square root of B. Its smallest eigenvalue is z=4lambda and lies in (−12,−8). Its algebraic multiplicity equals the nullity of H.

## 2. Cross-sign square necessity

The preceding balanced-class upper-bound paper proves, including for eight nodes of either sign, the necessary field condition R=(4/5)(lambda^2+lambda−1) square in F=Q(lambda). For completeness, the cross block is C=−J/9+sqrt(D') S/63 with D'=490+126t and S an integral sign matrix. Since D'/D=R and sqrt(D) in F, if R is nonsquare in F, conjugation in the quadratic extension changes the sign of the radical. Positive semidefiniteness of the full Gram gives range inclusions for C; conjugating the corresponding algebraic rank identities gives the same inclusions for its conjugate. Adding and subtracting show that e and S's columns are in the positive cell Gram range, and e and S's rows in the negative cell Gram range. Then each Gram kernel equals the corresponding least adjacency eigenspace, of multiplicities r_+,r_->=1. The eigenvalue lambda is an irrational algebraic integer by its strict interval (−3,−2), of degree d>=2. As e and S are rational, orthogonality to each least eigenspace forces orthogonality to all d conjugate eigenspaces. Hence rank C<=8−d max(r_+,r_-), whereas the Sylvester inequality applied to two coordinate matrices in seven dimensions gives rank C>=16−r_+−r_-−7. The difference is at least 1, contradiction.

Let f be the monic irreducible integer minimal polynomial of z, of degree d. Since R=(z^2+4z−16)/20, the square condition requires that the integer 5^d Norm_{F/Q}(z^2+4z−16) be a nonnegative square. This follows by taking rational norms of 5(z^2+4z−16)=(10 sqrt(R))^2. Reduce f modulo X^2+4X−16 to a+bX. The resultant norm is exactly a^2−4ab−16b^2, using the quadratic's trace −4 and product −16; the order of the resultant is immaterial because the other degree is two. This is a necessary integer test only, not a sufficient field-square test.

## 3. Conjugated mass excludes the non-adjacency survivors

If f does not divide the characteristic polynomial of 4A, then lambda is not an adjacency eigenvalue. The Gram kernel necessarily contains a vector w with nonzero sum: any nonzero kernel vector orthogonal to e would instead satisfy (A−lambda I)w=0. Choose such w in F^8 by linear algebra over F. For any node outside this sign cell, its Gram column is −e/9+sqrt(490−126 sqrt(t) rho_j) S_j/63. Orthogonality to w gives the radical exactly as 7(w^T e)/(w^T S_j) in F; the denominator is nonzero. Because every magnitude class has both signs, for each other squared magnitude s_j both radicals sqrt(490±126 sqrt(t s_j)) lie in F, implying s_j in F and, under each real field embedding sigma,

    0 <= t^sigma s_j^sigma <= (35/9)^2.

If −35<t^sigma<−35/81, every other s_j^sigma lies in (−35,0], and the conjugated total mass is at least 36/35>1. If t^sigma>35/15, all other s_j^sigma>=0 and the mass is at most 16/(35+t^sigma)+20/35<1. Both contradict the equality preserved under embeddings. Since t=(35−350/(2lambda+1)^2)/9, the first forbidden interval follows from −8<z^sigma<−4 or 0<z^sigma<4, and the second from z^sigma>8. Exact Sturm sequences detect these strict intervals for all real conjugates.

## 4. Exhaustive graph census and final rank obstruction

The finite verifier generates all unlabeled graphs through eight vertices by extending each representative by every possible subset of neighbors for the new vertex. For canonicalization it refines vertex colors starting from degree, iterating the sorted neighbor-color multiset; then takes the lexicographically least complete adjacency encoding over all within-cell permutations. Isomorphic graphs have identical ordered refinement data, and equal encodings supply an explicit isomorphism, so deduplication preserves exactly one representative of each isomorphism class. Counts at sizes 1 through 8 are 1,2,4,11,34,156,1044,12346.

For each graph the verifier computes the monic characteristic polynomial of M by exact Newton identities using integer power traces, then factors over Q. Integer matrix multiplication uses signed 64-bit entries safely: each row absolute sum of M is at most 72 and every power through eight has row absolute sum at most 72^8, so even the absolute sum of eight diagonal entries is less than 2^63. All subsequent arithmetic uses arbitrary-precision integers and rational fractions. The exact Sturm tests retain any irreducible factor with all roots real and smallest root in (−12,−8), and reject graphs having any root at or below −12. They deliberately need not verify that the retained factor contains the smallest root of the full polynomial; this can only overretain.

Of the graph/factor pairs, 579 survive the norm and interval conditions, 484 are rejected by the conjugated mass test applied only when f is not a factor of the characteristic polynomial of 4A. The remaining 95 records comprise 14 irreducible polynomials, all of degree two or four. For every remaining record the multiplicity of f is exactly one in *both* characteristic polynomials of M and 4A. Thus the same-sign cell has rank exactly seven, and its kernel is the lambda adjacency eigenspace: on an adjacency eigenvector v, PSD forces 0<=v^THv=−q(e^Tv)^2, hence e^Tv=0. The one-dimensional adjacency eigenspace lies in, and equals, the one-dimensional Gram kernel.

This holds for both signs, so e is orthogonal to each kernel and the sign matrix S has columns and rows orthogonal to the corresponding kernels from the cross-Gram range inclusion. Because S and e are rational and lambda has degree d>=2, their columns and rows are orthogonal to every conjugate adjacency eigenspace. Hence rank C<=8−d<=6, irrespective of whether the original square condition actually holds. But each coordinate matrix has rank seven in seven dimensions, so Sylvester gives rank C>=7+7−7=7. Contradiction. No computation of field squares or existence of graphs realizing the original geometry is necessary after the norm filter.

Therefore a balanced sixteen-node class is impossible. Together with the previous bound the maximum is fourteen. Three balanced half-class sizes sum to eighteen and are at most seven; their unordered possibilities are exactly (4,7,7), (5,6,7), (6,6,6).

## 5. Reproduction

Save the following standalone script as `verify_balanced16.py` and run `python3 verify_balanced16.py` with NumPy and SymPy installed. All root decisions, graph generation, integer traces, factors and norm filters are exact. The graph/factor pairs counted are necessary-condition records, not geometric designs.

```python
# Exact eight-node census. Requires Python 3, NumPy and SymPy.
from fractions import Fraction as F
from math import isqrt
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def rem(a,b):
 a=trim(a);b=trim(b)
 while len(a)>=len(b):
  q=F(a[-1],b[-1]);k=len(a)-len(b)
  for j,x in enumerate(b):a[k+j]-=q*x
  a=trim(a)
 return a
def evalp(a,x):
 y=0
 for c in reversed(a):y=y*x+c
 return y
def sign(x):return (x>0)-(x<0)
def variations(seq):
 s=[x for x in seq if x]
 return sum(a!=b for a,b in zip(s,s[1:]))
def sturmseq(a):
 p=trim(a);q=[i*c for i,c in enumerate(p)][1:];out=[p,q]
 while True:
  t=[-x for x in rem(out[-2],out[-1])]
  if not t:break
  out.append(t)
 return out
def sturm_inf(seq,direction):
 return variations(sign(p[-1])*(direction**(len(p)-1)) for p in seq)
def sturm_at(seq,x):
 return variations(sign(evalp(p,x)) for p in seq)
from itertools import permutations,product
from collections import defaultdict

def canon(a):
 n=len(a);c=[x.bit_count() for x in a]
 while True:
  v=[(c[i],tuple(sorted(c[j] for j in range(n) if a[i]>>j&1))) for i in range(n)]
  idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x] for x in v]
  if len(set(c0))==len(set(c)):c=c0;break
  c=c0
 groups=[[i for i in range(n) if c[i]==j] for j in sorted(set(c))]
 best=None
 for blocks in product(*(permutations(g) for g in groups)):
  p=sum(blocks,());z=0
  for i in range(n):
   for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
  if best is None or z<best:best=z
 return (tuple(map(len,groups)),best)

def generate(n):
 l=[(0,)]
 for k in range(1,n):
  d={}
  for a in l:
   for s in range(1<<k):
    b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
    key=canon(b)
    if key not in d:d[key]=b
  l=list(d.values());print(k+1,len(l),flush=True)
 return l
import numpy as np, sympy as sp
from collections import Counter,defaultdict
from functools import lru_cache
x=sp.Symbol('x')
# Exact char poly via Newton with 64-bit powers; all row sums abs <=72,
# so abs(trace M^k) <=8*72^8 <2^63 for k<=8.
def cp(M):
 n=len(M); P=np.eye(n,dtype='int64');tr=[0];f=[1]
 for k in range(1,n+1):
  P=P@M;tr.append(int(np.trace(P)))
  v=-sum(f[j]*tr[k-j] for j in range(k));assert v%k==0;f.append(v//k)
 return tuple(f)

def normq(f):
 a,b=0,0
 for c in f:a,b=16*b+c,a-4*b
 return a*a-4*a*b-16*b*b

@lru_cache(None)
def test(f):
 seq=sturmseq(list(reversed(f)));left=sturm_inf(seq,-1);right=sturm_inf(seq,1)
 if left-right!=len(f)-1:return None
 # require smallest root in (-12,-8), with rational -12 or -8 impossible
 if sturm_at(seq,-12)!=left or sturm_at(seq,-8)==left or evalp(list(reversed(f)),-12)==0 or evalp(list(reversed(f)),-8)==0:return None
 N=5**(len(f)-1)*normq(f)
 if N<0 or isqrt(N)**2!=N:return None
 # Q>=0 for all conjugates can check radical endpoints rational coarse (or exact via resultant later).
 return seq

@lru_cache(None)
def factor(p):return [(tuple(map(int,g.all_coeffs())),r) for g,r in sp.Poly.from_list(p,x).factor_list()[1]]

surv=defaultdict(Counter);c=Counter()
graphs=generate(8);assert len(graphs)==12346
for a in graphs:
 A=np.array([[a[i]>>j&1 for j in range(8)] for i in range(8)],dtype='int64');M=4*A+2*A.sum(axis=0)-9
 p=cp(M);c['graphs']+=1
 # first check least root overall via cheap exact inertia or Sturm; factor skip if largest possible interval not relevant
 # numerical prefilter not needed, candidate factor exact roots; verify no other factor with lower roots by Sturm.
 fac=factor(p)
 for f,r in fac:
  seq=test(f)
  if seq is None:continue
  # Ensure no roots <= -12 anywhere; if candidate f contains least root uncertain compare via exact isolation later.
  if any(sturm_at(sturmseq(list(reversed(g))),-12)!=sturm_inf(sturmseq(list(reversed(g))),-1) or evalp(list(reversed(g)),-12)==0 for g,h in fac):continue
  c['norm pass']+=1
  # conservatively retain all candidates in interval; mass test only when eigenvalue not shared with 4A
  acp=cp(4*A); ar=dict(factor(acp)).get(f,0);common=bool(ar)
  bad=(sturm_at(seq,-8)>sturm_at(seq,-4) or sturm_at(seq,0)>sturm_at(seq,4) or sturm_at(seq,8)>sturm_inf(seq,1))
  if not common and bad:c['mass reject']+=1;continue
  surv[f][(common,r,ar)]+=1
print(c,'surv polynomials',len(surv))
for f,h in sorted(surv.items()):
 print(f,h)
 assert len(f)>2 and set(h)=={(True,1,1)}
assert c==Counter({"graphs":12346,"norm pass":579,"mass reject":484})
assert len(surv)==14 and sum(sum(h.values()) for h in surv.values())==95
print("All 95 surviving records have simple shared irrational eigenvalues; cross-rank contradiction. No possible balanced 16-node class.")

```

Expected output:

```text
2 2
3 4
4 11
5 34
6 156
7 1044
8 12346
Counter({'graphs': 12346, 'norm pass': 579, 'mass reject': 484}) surv polynomials 14
(1, 4, -64) Counter({(True, 1, 1): 7})
(1, 4, -64, 0, 256) Counter({(True, 1, 1): 2})
(1, 4, -48) Counter({(True, 1, 1): 21})
(1, 4, -48, -64, 256) Counter({(True, 1, 1): 1})
(1, 8, -80, -384, 1024) Counter({(True, 1, 1): 1})
(1, 8, -64, -320, 256) Counter({(True, 1, 1): 1})
(1, 8, -64, -320, 1280) Counter({(True, 1, 1): 1})
(1, 8, -48, -320, 256) Counter({(True, 1, 1): 6})
(1, 8, -48, -192, 512) Counter({(True, 1, 1): 3})
(1, 8, -32) Counter({(True, 1, 1): 37})
(1, 8, -32, -192, 256) Counter({(True, 1, 1): 3})
(1, 12, -16, -448, -768) Counter({(True, 1, 1): 3})
(1, 12, -16, -192, 256) Counter({(True, 1, 1): 3})
(1, 12, 0, -256, -256) Counter({(True, 1, 1): 6})
All 95 surviving records have simple shared irrational eigenvalues; cross-rank contradiction. No possible balanced 16-node class.

```
