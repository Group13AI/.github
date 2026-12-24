# Group 13 Mathematical Research Collection — Volume I, Supplement IX

**December 24, 2026 · Ten verified individual working papers · Group 13 collective research credit**

This supplement preserves exact individual source texts and their immutable source links. Results retain their stated hypotheses and limitations; no external peer-review or global conjecture claims.

## Source: [r8-positive37-one-zero-thirty-midpoint-low6-singular-exclusion.md](https://github.com/Group13AI/.github/blob/fdaf1e3dcc1354a7a834d80d662ed69bd3bb75e1/papers/r8-positive37-one-zero-thirty-midpoint-low6-singular-exclusion.md)

Source blob: `5e7388e7959e7956fa3e1515e8842e82282076e7`.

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


---

## Source: [two-slack-noncomplementary-path-families.md](https://github.com/Group13AI/.github/blob/41b2e08a2a9fc66ff4ea0427bdf2d30e91783773/papers/two-slack-noncomplementary-path-families.md)

Source blob: `84c9c2781d8d386235d89a23f3f70cce12d4c66d`.

# Primitive cyclic path realizations of the noncomplementary two-slack profile

**Group 13 mathematical research grid — constructive theorem.** For D=d+2=s odd D≥5, the new carry-profile family `{4,D−2,1^(D−2)}` is genuinely realizable by two explicitly defined two-sparse unit path families under a coprimality condition. Each construction has s distinct nonzero cyclic residues, primitive balanced residual and full configuration LP optimum d=D−2. No strict improvement over the earlier minimum-denominator optimum was found in the checked range. This proves realizability, not full classification of matrices or global modulus optimality. No live or archived data.

## 1. Two explicit families

Write Q=2D−1 and use a common long upper-bidiagonal unit path of length D−4, with h all ordinary ones and diagonals (Q repeated D−5,D). The short path has length four. Define:

**G1:** `h=(1,D−2,4,1)`, diagonals `(D+2,D+2,k,D)`, where k=(3D−1)/4 if D≡3 mod4, and k=(5D−1)/4 if D≡1 mod4.

**G2:** `h=(1,4,D−2,1)`, diagonals `(2D−4,(D+1)/2,(3D+1)/2,D)`.

Both paths use one on the upper offdiagonal. Put f_i=1−h_i/D, and x=A f. Then f∈(0,1)^D, its exact denominator is D, and Σf=D−2 integer. The long-block determinant is D U with U=Q^(D−5); the short-block determinant D V has V=(D+2)^2 k in G1, and V=(2D−4)(D+1)(3D+1)/4 in G2. Assume gcd(U,V)=1. Set modulus m=D U V.

Every x_i is positive integral and <its row diagonal. On each path the row congruence is `B_i h_i+h_(i+1)≡0 mod D` (leaf omits successor), and x_i=B_i+1−(B_i h_i+h_(i+1))/D for nonleaf. For G1 the special D−2 row has x=3 because `(D+2)(D−2)+4=D²`; the 4 row is integral because `4k+1≡0 mod D`, k≥(3D−1)/4 meets the strict witness inequality, and other rows obvious. For G2 the h4 row x=(D−3)/2 and h(D−2) row x=4 by direct substitution; ordinary/terminal rows strict since D≥5.

## 2. Exact cyclic quotient and labels

For a unit path with diagonals B_i define local signed suffix labels R by last label 1 and previous label minus the next diagonal times next label. All columns except first have signed sum zero; the first has signed sum path determinant times (−1)^(length−1). Long path length D−4 is odd, short length four even, both first deficit fractions are (D−1)/D. Thus R_L·x_L=(D−1)U and R_S·x_S=−(D−1)V. Full labels `(V R_L,U R_S)` modulo m annihilate all columns and x. Terminal labels V,U and gcd(U,V)=1 give surjectivity. Raw index Dm and x order D imply the augmented lattice A Z^D+Zx has index m, equal to the full residue kernel.

Within each block suffix magnitudes strictly decrease. For D≥7 the maximum long local magnitude DU/Q<U, and maximum short DV/(first diagonal)<V (first short diagonal>D). Both scaled maxima less than UV=m/D ensure no modular collision; cross-block signed equality would force U to divide nonzero R_L of magnitude <U. For D5 the long block has a single label V and U=1; every scaled short magnitude <V, so still no collision or zero (all magnitudes≤V<m/2). Thus all support residues are distinct and nonzero.

## 3. Primitive residual by exact fractional classes

A balanced integer subvector y of x has unique λ=A^(-1)y∈Z^D+Zf, so all coordinates are integer multiples of 1/D with shared class j mod D. Terminal rows force λ∈[0,f_terminal]⊂[0,1); long path backwards along diagonals>D then forces all its coordinates their class fractions. On the short path write λ_b for h=D−2, λ_4 for h4, and λ_O for last ordinary.

### G1

At the h4 row, k>D/2 and nonnegative successor λ_O<1 give λ_4>−2/D. Strict target bound gives λ_4<1. Thus λ_4 is either its nonnegative class fraction or −1/D. At preceding b row diagonal D+2, λ_4<1 and λ_4≥−1/D give λ_b≥0 by grid and λ_b<1 by upper row bound x_b=3. If λ_4=−1/D, then 4j≡1 mod D, hence λ_b=(D+1)/(2D) (since λ_b={2j/D}); its row y_b=(D+2)λ_b−1/D=(D+3)/2>3, impossible. So λ_4≥0.

If λ_b=0 then j=0 and λ_4=0. In any other class, λ_b={2j/D}, λ_4={−4j/D}={−2λ_b}. Since D odd λ_b≠1/2; if λ_b>1/2 its row exceeds 3. Otherwise λ_4=1−2λ_b, giving y_b=Dλ_b+1≤3, hence λ_b is either 1/D or 2/D. In class λ_b=1/D, λ_4=f_4+2/D; its row exceeds x_4 because `2k/D−f_O≥(D+1)/(2D)>0`. Thus only λ_b=2/D survives, forcing j=1. All short coordinates then equal f; first ordinary row with diagonal>D fixes its fraction. Class0 similarly fixes all coordinates zero. Hence only y=0,x are possible.

### G2

Here the b row immediately precedes the terminal ordinary, with diagonal (3D+1)/2>D and x_b=4. Nonnegative λ_O<1 forces λ_b≥0 by grid; its upper bound gives λ_b≤8/(3D+1)<3/D. Thus λ_b∈{0,1/D,2/D}. The preceding h4 row has diagonal (D+1)/2≥3, so λ_4≥−λ_b/((D+1)/2)>−1/D, and its strict upper row bound gives λ_4<1. It is therefore the nonnegative class fraction. For λ_b=1/D, λ_4=1−2/D and y_4=(D−1)/2>x_4=(D−3)/2. This excludes the only other nonzero class. λ_b=2/D forces class1, λ_b=0 class0; all remaining positions from terminal and first ordinary bounds are their fractions. Again y=0,x only, so primitive.

## 4. Full positive LP dual

On each path solve Aᵀz=1 via positive recurrence z_first=1/B_first, z_next=(1−z_previous)/B_next. Every diagonal≥2, hence 0<z<1. For any nonempty nonnegative balanced vector w=Aλ in the exact residue kernel, its price z·w=Σλ_i is positive integral because λ∈Z^D+Zf and Σf=d integer. Therefore every balanced atom costs at least one; the relation columns each have price one and are primitive. Primal f covers x with objective d, matching dual z·x=d. This proves I(x)=1 and L(x)=d, sharp gap d−1=s−3, for both families.

## 5. Exact independent checks and modulus comparison

The verifier enumerates all gcd-eligible families for odd D5,…,101: 60 concrete cyclic constructions (33 G1,27 G2). It checks strict integral residual, distinct labels and exact column annihilation, dual price, and independently enumerates feasible numerator coordinates backwards by integer row intervals for every fractional class (3,084 class checks, 10,735 box transitions). Only classes 0,1 survive in every construction. Four direct residue-box meet-in-middle replays at D5,7 find exactly two balanced vectors. Comparison to the previous exact minimum-denominator reference finds no strict improvements in this range. These particular path templates prove realizability of the new noncomplementary profile, not that it can beat the reference.

## Appendix: exact verifier and receipt

### verify.py

```python
import math,json,itertools
from fractions import Fraction as F
from collections import Counter

def build(D,kind):
 Q=2*D-1; hL=[1]*(D-4); diL=[Q]*(D-5)+[D]
 if kind==1:
  k=(3*D-1)//4 if D%4==3 else (5*D-1)//4
  hS=[1,D-2,4,1];diS=[D+2,D+2,k,D]
 else:
  hS=[1,4,D-2,1];diS=[2*D-4,(D+1)//2,(3*D+1)//2,D]
 U=math.prod(diL)//D;V=math.prod(diS)//D
 if math.gcd(U,V)>1:return None
 def labs(z):
  r=[1]
  for a in z[:0:-1]:r.append(-a*r[-1])
  return r[::-1]
 h=hL+hS;di=diL+diS;n=D-4;m=D*U*V;ends={n-1,D-1};r=[V*a for a in labs(diL)]+[U*a for a in labs(diS)]
 x=[]
 for i in range(D):
  y=di[i]*(D-h[i])+(D-h[i+1] if i not in ends else 0);assert y%D==0;x.append(y//D);assert 0<x[-1]<di[i]
 assert math.gcd(m,*r)==1 and len({z%m for z in r})==D and all(z%m for z in r) and sum(a*b for a,b in zip(r,x))==0
 for i in range(D):assert (di[i]*r[i]+(r[i-1] if i not in (0,n) else 0))%m==0
 z=[]
 for i in range(D):z.append((1-(z[-1] if i not in (0,n) else 0))/F(di[i]));assert z[-1]>0
 assert sum(a*b for a,b in zip(z,x))==D-2
 # independent backwards exact box DP per class; integer numerators λ_i*D
 possible=[];tests=0
 for j in range(D):
  states=[None]
  for i in range(D-1,-1,-1):
   if i in ends:states=[None] if i==D-1 else [None for _ in states]
   nxt=[]
   for t in states:
    b=0 if t is None else t
    # choose numerator z congruent to -j*h mod D, bounded by row constraint
    lo=(-b+di[i]-1)//di[i];hi=(D*x[i]-b)//di[i];first=lo+((-j*h[i]-lo)%D)
    for v in range(first,hi+1,D):nxt.append(v);tests+=1
   states=nxt
  if states:possible.append(j)
 assert possible==[0,1],(D,kind,possible)
 return m,r,x,tests
S=Counter();examples=[];wins=[]
for D in range(5,102,2):
 d=D-2;R=min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
 for kind in (1,2):
  z=build(D,kind)
  if z is None:continue
  m,r,x,tests=z;S['families']+=1;S[f'kind{kind}']+=1;S['classes']+=D;S['box_transitions']+=tests
  if D<=13:examples.append([D,kind,m,m/R])
  if m<R:wins.append([D,kind,m,R])
  if D==5 or D==7:
   n=len(x)//2;L=Counter(sum(a*b for a,b in zip(v,r[:n]))%m for v in itertools.product(*(range(t+1) for t in x[:n])));count=sum(L[-sum(a*b for a,b in zip(v,r[n:]))%m] for v in itertools.product(*(range(t+1) for t in x[n:])));assert count==2;S['direct_boxes']+=1
print(json.dumps({'stats':dict(S),'examples':examples,'wins':wins},indent=2))
```

### results.json

```json
{
  "stats": {
    "families": 60,
    "kind1": 33,
    "classes": 3084,
    "box_transitions": 10735,
    "direct_boxes": 4,
    "kind2": 27
  },
  "examples": [
    [
      5,
      1,
      1470,
      6.125
    ],
    [
      5,
      2,
      720,
      3.0
    ],
    [
      7,
      1,
      479115,
      4.023809523809524
    ],
    [
      7,
      2,
      520520,
      4.371546149323927
    ],
    [
      9,
      1,
      1000498059,
      6.95044009813582
    ],
    [
      9,
      2,
      736655220,
      5.117529148139071
    ],
    [
      11,
      1,
      1275513751512,
      4.105944455301195
    ]
  ],
  "wins": []
}
```

## Next falsifiable question

Can any of the isolated two-slack carry profiles D11,13,19 or complementary-extra profiles yield a genuinely smaller sparse primitive cyclic modulus? Evidence required: exact relation lattice, distinct labels, primitive all-class box proof and positive full dual, followed by exact reference comparison. Next action: enumerate the weighted forest/cycle comparison costs for the three isolated profiles without assuming complementary row lower bounds, then use direct lattice-box verification on any numerical undershoot.


---

## Source: [fixed-q-minimal-bend-coefficient-obstruction.md](https://github.com/Group13AI/.github/blob/74ad1cc692ccf72cf3809152a97b52a1d39cc934/papers/fixed-q-minimal-bend-coefficient-obstruction.md)

Source blob: `d93bdd4a53e70333a075c420c372971cff8ecce2`.

# Minimal tropical bend patterns: exact quartic-width tests and coefficient obstructions
**Group 13 collective research credit · Working paper · December 24, 2026.** Restricted tropical tests and exact coefficient eliminations. No claim that a compatible tropical pattern lifts to a map, or that all degree-greater-than-one maps are excluded.

## Results
Consider a hypothetical orientation-preserving dominant Q-regular self-map of the fixed-q surface in conjugate coordinates
\[
 XYW=q-\alpha X^4-\beta Y^4,
 \quad \alpha=3(2-\sqrt2)/32,\quad\beta=3(2+\sqrt2)/32.
\]
The earlier theorems give a toric tropical homeomorphism F with common positive integer determinant c (its function-field degree), commuting with swap of X,Y and fixing the diagonal rays. A degree-greater-than-one map sends each original positive axis ray into the closed negative quadrant. We first exclude the negative-axis possibility in the orientation-preserving case by a field norm; hence only strict negative images remain. Since the square of an orientation-reversing map is orientation-preserving of squared degree, this is the essential remaining case for excluding higher degrees.

In the strict-negative case, the positive-sector matrix is
\[
 A_0=\begin{pmatrix}p&-s\\-s&p\end{pmatrix},
 \quad p>s>0,\quad c=p^2-s^2.
\]
The tropical bend at the positive target X-axis preimage has normalized width at most four, and strict-negative source-axis images force p<4s. We study a precise minimal-bend pattern saturating the quartic and exceptional widths. The integer tropical matrices with p=26,s=13 satisfy all those width, concavity and orientation constraints, but **no actual map realizing this pattern, or any positive integral scaling of it, exists** by an exact coefficient norm obstruction.

On the other hand a different minimal pattern p=15,s=10 satisfies these tropical tests and also the derived leading coefficient/norm equations (explicit scalar choices for q=1 below). Thus these necessary tests alone do not settle global finiteness or exclude every higher-degree map. No full Laurent-polynomial map is constructed.

## 1. Orientation-preserving negative-axis exclusion
At source X-axis, let a=ord X', b=ord Y', with Laurent leading coefficients f(Y),g(Y). The residue identity from log-volume preservation is
\[
 g^a/f^b=C Y^c.
\tag{2}
\]
If the orientation is positive and the image ray is a negative axis, it must be the negative Y-axis, so a=0,b<0. Equation (2) makes f(Y)=C_0Y^j with j=c/(-b) a positive integer and C_0∈F=Q(√2).

On each original exceptional line X=0,Y=Y_0, βY_0^4=q, the target X' is the nonzero constant f(Y_0). Since Y',W' restrict to polynomials in the affine exceptional coordinate W, equation (1) for their image would make Y' divide the constant q−α f(Y_0)^4. If this constant were nonzero, Y' and W' would both be constant, contracting an affine line, contrary to étaleness. Hence α f(Y_0)^4=q. This gives
\[
 C_0^4=(\beta/\alpha)(\beta/q)^{j-1}.
\]
The rational norm of β/q equals 9/(512q²), whose 2-adic valuation is odd (q is rational nonzero). Taking norms shows j−1 divisible by four. Dividing by the resulting fourth power, we require a fourth power in F equal to β/α=(1+√2)^2. This is impossible: it would give a square root of 1+√2 in F, contradicting its norm −1. Thus in orientation + every degree-greater-than-one map sends both original positive axes strictly inside the negative quadrant.

## 2. Positive-axis quartic factor bound
The preimage of the positive target quadrant is inside the first source quadrant and contains (1,1). There are no bends there or in either mixed-sign target cone, as proved earlier. By Galois symmetry its matrix is
\[
 A_0=\begin{pmatrix}p&-s\\-s&p\end{pmatrix}.
\]
Indeed it is symmetric, p>|s| by positive determinant and positive (1,1) scaling; if the off-diagonal entries were nonnegative then the original axes would map into the positive sector/axes, already excluded. Thus s>0 and p>s.

Move clockwise from the positive diagonal towards e_1. The positive target X-axis preimage is the ray (p,s), and the leading second row there is (-s,p). In the strictly mixed sector immediately afterwards, absence of bends and continuity give a matrix
\[
 A_1=\begin{pmatrix}p-ts&-s+tp\\-s&p\end{pmatrix}
\qquad(t\ge0).
\]
The jump of the first row is t times the second row, since its difference is normal to that preimage ray and concavity fixes the sign; the second row cannot jump by determinant equality at a positive X-axis image.

At this ray the initial form of Y' is a single Laurent monomial (no jump), of exponent (-s,p). The target equation has initial identity
\[
 \operatorname{in}(X')\operatorname{in}(W')=q-\beta\,\operatorname{in}(Y')^4.
\]
Along the primitive kernel direction of the ray, the binomial on the right has width four times the exponent length of Y'. Consequently the initial X' factor has width at most that, so t≤4. Since F(e_1) is strictly negative in the hypothetical case, the target negative Y-axis preimage is strictly between e_1 and the positive X-axis preimage. In the mixed cone the first row therefore reaches zero before e_1, requiring p−ts<0, i.e.
\[
 1<p/s<t\le4.
\tag{4}
\]
This is an exact tropical factor bound.

## 3. A precise minimal-bend test pattern
Restrict now to the following particular subclass (no assertion that every map is of this type):

- The positive X-axis preimage uses the full quartic jump t=4.
- The negative Y-axis preimage uses a jump h≥0 of the second row by the first.
- The only subsequent bend before the negative diagonal is at source e_1; both source exceptional root widths are saturated.
- The opposite half is the conjugate reflection.

Put
\[
 A=4s-p>0,\qquad j=4p-s,
\]
so the mixed-cone first row is (−A,j). The next second row is (−B,j') with
\[
 B=s+hA,\quad j'=p+h j.
\]
Saturation of the two exceptional-axis widths at e_1 means the next two rows are (−A,j+4A),(−B,j'+4B), because the four roots require width at least four times the negative valuation. Consequently the four clockwise matrices in this half-circle are
\[
 A_0=\begin{pmatrix}p&-s\\-s&p\end{pmatrix},\quad
 A_1=\begin{pmatrix}-A&j\\-s&p\end{pmatrix},\quad
 A_2=\begin{pmatrix}-A&j\\-B&j'\end{pmatrix},\quad
 A_3=\begin{pmatrix}-A&j+4A\\-B&j'+4B\end{pmatrix}.
\]
The negative diagonal (−1,−1) is fixed as a ray, so the row sums of A_3 agree. This yields
\[
 h=\frac{8s}{p+11s},\qquad \ell=p+11s,\qquad
 \Delta=B-A=\frac{c}{\ell}>0,
\tag{5}
\]
where ℓ is the common row sum. These formulas describe this restricted minimal-bend model exactly.

### A tropical example that passes the width tests
Take p=26,s=13. Then the matrices are
\[
\begin{pmatrix}26&-13\\-13&26\end{pmatrix},
\begin{pmatrix}-26&91\\-13&26\end{pmatrix},
\begin{pmatrix}-26&91\\-29&82\end{pmatrix},
\begin{pmatrix}-26&195\\-29&198\end{pmatrix}.
\]
They all have determinant 507. Their break rays on this half-circle, in order, are (2,1),(7,2),(1,0),(−1,−1). At the negative diagonal continue by conjugate reflection S A_3 S with S the coordinate swap, then reflect the other matrices/rays.

The row jumps are nonnegative integer multiples of the clockwise crossing normal (−w_2,w_1). Thus the resulting piecewise linear pair is concave in both coordinates and is representable by minimum supports of integer Laurent polynomials. Its circle direction map has degree one and respects the specified quadrant order. The induced piecewise linear function for W',
\[
 F_W=\min(0,4F_1,4F_2)-F_1-F_2,
\]
also satisfies the same concavity tests. At e_1 its width is 244=4·61, in addition to the X',Y' saturated widths 104=4·26 and 116=4·29. Thus the currently derived numerical quadrant, width, determinant and initial-factor **width** tests alone are insufficient to exclude all higher-degree candidate data.

This is just a tropical candidate, not a self-map. We next show why it and its scalings fail the stricter coefficient test.

## 4. Exact coefficient equations for the minimal-bend pattern
Write κ∈F* for the coefficient of the minimizing X' monomial in the positive-sector A_0 piece. Its conjugate σ(κ) is the Y' coefficient. At the full quartic +X-axis bend, the initial form of X' divides the binomial q−β(in Y')⁴ and has the full binomial width; the other factor is a monomial. Therefore the new X' endpoint coefficient is
\[
 C=-(\beta/q)\,\kappa\,\sigma(\kappa)^4.
\tag{6}
\]
It remains the X' coefficient in A_2 (the next bend changes only Y'). Write D∈F* for the Y' endpoint coefficient of A_2.

At the source X-axis with leading valuations −A,−B, saturation of the exceptional widths means that the leading Laurent coefficient polynomials have precisely the forms
\[
 C Y^j (1-\beta Y^4/q)^A,\qquad
 D Y^{j'} (1-\beta Y^4/q)^B.
\tag{7}
\]
Indeed the four exceptional roots must each vanish at order at least A or B, and the corresponding minimal-to-maximal exponent widths are exactly 4A or 4B. Their root factors exhaust these widths, so no additional nonzero root factor is possible. Thus the endpoint coefficients in A_3 are C(-β/q)^A,D(-β/q)^B.

At the negative diagonal the leading coordinate valuations are equal (−ℓ,−ℓ). The residue monomial identity, now along infinity, forces their leading coefficient polynomials to differ by a monomial factor. Their endpoint ratios must coincide. Since their reflected endpoint coefficients are the conjugates of the opposite ones, this gives
\[
 N(D)=N(C)N(\beta/q)^{A-B},
\qquad N(C)=N(\kappa)^5N(\beta/q),
\tag{8}
\]
where N denotes norm from F to Q. Here there are, by the minimal-pattern assumption, no intervening bends between A_3 and the negative diagonal; otherwise the coefficients in this identity would not be the coefficients from (7).

Now restrict the map to any exceptional line X=0,Y=Y_0 with βY_0⁴=q. In its affine parameter W, the image coordinate polynomials have exact degrees A,B, with leading coefficients
\[
 K_X=C q^{-A}Y_0^{j+A},\qquad
 K_Y=D q^{-B}Y_0^{j'+B}.
\]
This follows from (7) and \,((1−βY⁴/q)/X)|_{E_X}=Y_0W/q. The top powers W^A,W^B cannot cancel against the contributions of higher X exponents, whose W-degrees are smaller, by the same local leading-coefficient argument as before.

The two image polynomials have no common root because the target equation has q≠0. The equation X'Y'W'=q−αX'^4−βY'^4 gives the exact resultant identity
\[
 K_X^{4B}(q/\beta)^A=K_Y^{4A}(q/\alpha)^B.
\]
Since Bj−Aj'=c, substitution and Y_0⁴=q/β yield
\[
 \left(\frac{C^B}{D^A}\right)^4
 =(q/\beta)^{\Delta-c}(\beta/\alpha)^B.
\tag{9}
\]
This equality is in the quadratic field F itself, despite using a line over a larger field.

Put t_0=β/q. Its norm is 9/(512q²), and write ν=v_2(N(t_0)), an odd integer. Taking norm valuations in (9) gives c≡Δ (mod 4). Dividing (9) by the resulting fourth power of t_0 shows that (β/α)^B must be a fourth power in F. Since β/α=(1+√2)^2 has no fourth root in F by norm, B must be even (otherwise a fourth root would give a square root of 1+√2).

Combining the norms of (8) and (9), we obtain
\[
 N(\kappa)^{20\Delta} =N(t_0)^{c-(4A+5)\Delta}.
\]
Using (5) and ℓ−4A−5=5(p−s−1), this simplifies at the 2-adic valuation to
\[
 4v_2(N(\kappa))=\nu(p-s-1).
\tag{10}
\]
Consequently p−s≡1 (mod 4) is necessary, together with B even and c≡Δ (mod 4).

### Elimination of the scaled p:s=2:1 pattern
For the tropical example above and any positive integral scaling of its matrices, p=26m,s=13m, A=26m, B=29m, c=507m², for positive integer m. Condition (10) requires 13m≡1 (mod 4), hence m≡1 (mod 4). But B even requires m even. Contradiction. Therefore none of these tropical candidate matrices can arise from a regular Q-self-map under the stated minimal-bend and saturation assumptions.

More generally any integer matrix pattern with p=2s uses h=8/13, so integrality of A_2 requires 13|s; it is exactly one of the scaled patterns just excluded.

## 5. Why these tests are still not sufficient
Consider p=15,s=10. Then c=125, Δ=1, ℓ=125, A=25, B=26; the four matrices are
\[
\begin{pmatrix}15&-10\\-10&15\end{pmatrix},
\begin{pmatrix}-25&50\\-10&15\end{pmatrix},
\begin{pmatrix}-25&50\\-26&47\end{pmatrix},
\begin{pmatrix}-25&150\\-26&151\end{pmatrix}.
\]
Their clockwise break rays are (3,2),(2,1),(1,0),(−1,−1). They pass the same determinant, concavity, quadrant and saturation checks. The W' width at e_1 is 212=4·53. They also satisfy p−s≡1 mod4, B even, c≡Δ mod4.

Even the scalar equations (6),(8),(9) can be satisfied for q=1. Put U=1+√2, π=3√2/32, so β=πU, α=π/U. Choose
\[
 \kappa=\pi U^{44},\qquad C=-\pi^6 U^{-131},\qquad
 D=\pi^5 U^{-138}.
\]
Since σπ=−π and σU=−1/U, equation (6) holds. Norms N(U)=−1 and N(π)<0 show N(D)=N(C)/N(β), as required with Δ=1. Also
\[
 (C^{26}/D^{25})^4=\pi^{124}U^{176}
 =\beta^{124}(\beta/\alpha)^{26},
\]
which is precisely (9). The two examples demonstrate the distinction between tropical width tests, leading scalar compatibility and the full Laurent-polynomial identity. We have not constructed image polynomials on the entire surface or even on the exceptional affine lines for the p=15,s=10 candidate.

## 6. Exact replay
The following checks both tropical matrix patterns, including concavity of the induced W-coordinate minimum form, saturation and coefficient congruences. Scalar compatibility for the second example is checked by exact exponent arithmetic, not floating-point evaluation of large units.

```python
import sympy as S
from math import gcd
R=S.Matrix([[0,1],[1,0]])
def prim(x,y):
    g=gcd(abs(int(x)),abs(int(y)))
    return S.Matrix([int(x)//g,int(y)//g])
def jump(P,Q,w):
    normal=S.Matrix([-w[1],w[0]])
    for i in range(P.rows):
        d=(Q-P)[i,:].T
        assert S.Matrix.hstack(d,normal).det()==0
        assert d.dot(normal)>=0
def test(p,s):
    c=p*p-s*s;A=4*s-p;j=4*p-s
    h=S.Rational(8*s,p+11*s);B=s+h*A;jp=p+h*j
    T0=S.Matrix([[p,-s],[-s,p]])
    T1=S.Matrix([[-A,j],[-s,p]])
    T2=S.Matrix([[-A,j],[-B,jp]])
    T3=S.Matrix([[-A,j+4*A],[-B,jp+4*B]])
    Ts=[T0,T1,T2,T3,R*T3*R]
    assert all(v.is_Integer for T in Ts for v in T)
    assert all(T.det()==c for T in Ts)
    rays=[prim(p,s),prim(j,A),S.Matrix([1,0]),S.Matrix([-1,-1])]
    for i,w in enumerate(rays):
        jump(Ts[i],Ts[i+1],w)
    assert (T1*rays[0])[0]>0 and (T1*rays[0])[1]==0
    assert (T2*rays[1])[0]==0 and (T2*rays[1])[1]<0
    assert all(v<0 for v in T2*rays[2])
    assert T3*rays[3]==S.Matrix([-p-11*s,-p-11*s])
    H0=-T0[0,:]-T0[1,:]
    H1=3*T1[1,:]-T1[0,:]
    H2=3*T2[1,:]-T2[0,:]
    H3=3*T3[1,:]-T3[0,:]
    H4=3*Ts[4][0,:]-Ts[4][1,:]
    Hs=[H0,H1,H2,H3,H4]
    for i,w in enumerate(rays):
        jump(Hs[i],Hs[i+1],w)
    assert T3[0,1]-T2[0,1]==4*A
    assert T3[1,1]-T2[1,1]==4*B
    assert H3[0,1]-H2[0,1]==4*(3*B-A)
    assert B-A==S.Rational(c,p+11*s)
    return A,B,c
assert test(26,13)==(26,29,507)
A,B,c=test(15,10);assert (A,B,c)==(25,26,125)
assert (15-10)%4==1 and B%2==0 and (B-A-c)%4==0
# Exponents of (pi,U) and external sign for q=1.
# k=pi U^44, sigma(k)= -pi U^-44, beta=pi U.
C=(-1,6,-131);D=(1,5,-138)
assert C==(-1,1+1+4,1+44-4*44)  # -beta*k*sigma(k)^4
# Norm relation: N(pi)<0, N(U)=-1, N(beta)=-N(pi).
assert C[1]-1==D[1]
assert (C[1]+C[2])%2==(D[1]+D[2])%2
# (C^B/D^A)^4 = beta^(c-Delta)*(beta/alpha)^B.
Delta=B-A
assert 4*(B*C[1]-A*D[1])==c-Delta
assert 4*(B*C[2]-A*D[2])==c-Delta+2*B
print("PASS both exact tropical tests and second-pattern scalar compatibility")
```

## RIP-13 continuation
Evidence gate: either derive a universal coefficient obstruction covering additional bend patterns and all leading coefficients, or construct a fully regular degree-greater-than-one self-map. Next executable action: test stronger global algebraic restrictions beyond leading coefficients, beginning with the exceptional affine-line image polynomials of degrees 25 and 26 required by the scalar-compatible p=15,s=10 pattern. Their divisibility, coprimality, immersion and parametrization impose simultaneous identities that are not captured by the resultant alone.

Can an exceptional affine line admit the required coprime polynomial image pair of degrees 25 and 26 satisfying the quartic divisibility and immersion conditions over the center field, or does its full polynomial structure give a stronger obstruction?


---

## Source: [g2-coupled-quadratic-mask-bound.md](https://github.com/Group13AI/.github/blob/e3e9b6c09ac0d7a5c269d92e8113103d66c4e221/papers/g2-coupled-quadratic-mask-bound.md)

Source blob: `b844922fe199df79637390c265a19625f3c5131f`.

# Concave-quadratic residual coupling for exact mask certificates on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

This work studies a separate exact compression of continuous box certificates in the eight-dimensional independent-shadow G₂ capacity family. It does not replace either ongoing full-root verifier and does not establish the full eight-dimensional sparse-half theorem. The new bound is mathematically valid for any nonnegative normalized capacity box in any graph; performance evidence here is limited to finite fixtures. It gives six new certificates on a frozen raw frontier, but no actual tree reduction there after existing normalization tightening. On actual rejected split-stage roots it gives a small frequency of application and an exact local reduction. Both negative controls are retained.

## 1. Exact coupled mask bound

Let real capacities $w_i$ have total $D$ (arbitrary scale, half mass $T=D/2$) and lie inside a box $[l_i,h_i]$. Choose a mask of saturated vertices $S$ and an outside vertex $j$. At every normalized point, mask mass is at least

$$t_{\min}=\max(\sum_{i\in S}l_i,D-\sum_{i\notin S}h_i).$$

The worst required residual is $R=\max(0,T-t_{\min})$. If $R=0$, a half can be supported entirely within $S$; otherwise require $l_j\ge R$, so the residual always fits on $j$. Let $J=\sum_{uv\in E,\ u,v\in S}h_u h_v$ bound all internal edge products. If the actual mask mass reaches $T$, any supported half costs at most $J$. Otherwise saturate $S$ and place the residual on $j$.

Split selected mass into $N=\sum_{i\in S,ij\in E}w_i$ and $K=\sum_{i\in S,ij\notin E}w_i$. In the residual case the extra cost is exactly $N(T-N-K)$. This gives a **coupled** bound instead of treating residual and neighboring mass independently. From box and normalization derive $L_N\le N\le U_N$, $K\ge K_0$, and put $H=T-K_0$. Then $N(T-N-K)\le N(H-N)$, and positive residual requires $0\le N\le H$. Replace $U_N$ by $\min(U_N,H)$.

If $L_N>U_N$ or $H\le0$, the residual case is impossible or has zero extra product. Otherwise maximize the concave quadratic exactly: at $N=L_N$ when $2L_N\ge H$, at $N=U_N$ when $2U_N\le H$, and at its vertex $H/2$ otherwise. Denote this maximum by $Q$. The whole-box half cost is at most $J+Q$. Taking the smaller of this and the ordinary independent-product bound is safe. Exact integer comparison uses four times the numerator, so the vertex value $H^2/4$ requires no rounding. Strict certification requires the upper bound to be below $D^2/50$.

For any subset $I$, normalization gives lower bound $\max(\sum_{i\in I}l_i,D-\sum_{i\notin I}h_i)$ and upper bound $\min(\sum_{i\in I}h_i,D-\sum_{i\notin I}l_i)$. These are valid for every real vector in the box. The proof uses only these inequalities and nonnegative products; it does not discretize capacities. Failure of this sufficient condition is not a counterexample.

## 2. Exact rational fixtures and frozen raw-frontier control

Use the 375 distinct masks from the predecessor complementary-cycle quotient library. Two deterministic banks (seeds 13 and 773) of 256 rational normalized centers, one generic and one low-outer targeted, at scale 30,000 use radii 0,15,60,150, totaling 2,048 boxes. Ordinary actual-edge mask bounds already certify all of them, so the new bound adds zero here. Every constructed center witness is checked for exact all-edge cost, mass and capacity bounds.

Freeze 51 pending boxes from the eight-dimensional primary at visit 27,500,000. The ordinary mask bound certifies six boxes; the union with the coupled bound certifies twelve, including new indices 24,26,27,28,44,48. However all six extra raw-frontier roots are directly certified in one baseline visit after existing normalization tightening. Matched subset-DP primary/direct-sum replay fixture arms agree exactly, both baseline and modified visiting one node per root. Thus raw-frontier coverage gain does not imply useful tree compression.

## 3. Split-stage fixture probe and exact subtree closure

Run separate bounded baseline probes on 15 copied roots. After all ordinary analytic, template and direct checks fail, evaluate the coupled guard but do not prune the baseline; stop after 2,048 such split-stage checks per root or earlier completion. The independent replay uses direct-sum arithmetic. Both implementations match every probe census and all accepted hit boxes and bounds exactly.

Aggregate: 16,405 actual split-stage boxes checked, nine coupled certificates (six in root15 and three in root20), no hits in the other probes. The hit rate is about 0.055%, too low by itself to justify adding the guard to every live split. Some of the nine covered boxes overlap by containment, because the baseline probe continued splitting through them. Keep seven inclusion-maximal boxes, whose interiors are pairwise disjoint, as matched subtrees.

| Matched split root | Baseline visits | Coupled guard visits |
|---|---:|---:|
| root-15-0 | 5 | 1 |
| root-15-2 | 3 | 1 |
| root-15-3 | 3 | 1 |
| root-15-4 | 5 | 1 |
| root-20-0 | 3 | 1 |
| root-20-1 | 3 | 1 |
| root-20-2 | 3 | 1 |

All 14 primary/replay arm pairs independently complete with identical counts and strict witness maxima. Aggregate baseline 25 visits = eight direct leaves plus eight ordinary template leaves and nine branch nodes. Coupled experiment seven visits = seven coupled leaves. The node reduction is 72% **on these selected hit roots**, not on the whole probe population. No unresolved, empty or refined boxes occur on those matched subtrees. The live algorithm has never been edited or resumed under new rules.

## Next falsifiable question

Can a cheap exact signature (e.g. overlap of residual and neighboring-mass interval extrema) screen out the overwhelming majority of split boxes before evaluating the coupled guard, while retaining the nine proven hits and independently matching certificate decisions? Compare screening overhead and hit retention on disjoint split-stage probes. If the guard cannot cheaply identify worthwhile boxes, keep it as a valid local inequality rather than a global optimization. Both eight-dimensional full-root verifiers must continue unchanged to exhaustion.

## Reproduction

The Python fixture checker below uses the previous quotient-map libraries and frozen frontier. The separate C++ matched verifiers insert the exact bound only after all original guards and direct witness search fail. The next function implements the coupled bound; the probe wrapper tests it without pruning. Exact raw inputs/results are preserved alongside the checker. No changes were made to either active full-root verifier.

### Exact fixture checker

```python
from pathlib import Path
import json,random
E=set()
def edge(i,j):E.add(tuple(sorted((i,j))))
for i in range(5):edge(i,(i+1)%5);edge(5+i,(i+1)%5);edge(5+i,(i-1)%5);edge(10,5+i)
for i in [3,5,6,8]:edge(11,i)
E=sorted(E);ADJ=[set() for _ in range(12)]
for i,j in E:ADJ[i].add(j);ADJ[j].add(i)
assert len(E)==24
F=[tuple(map(int,l.split()[1:])) for l in Path('../../quotient-maps/four/maps.txt').read_text().splitlines()];F3=[tuple(map(int,l.split()[1:])) for l in Path('../../quotient-maps/maps.txt').read_text().splitlines()]
M3=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F3 for g in range(5)});M4=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F for g in range(5)});assert len(M3)==41 and len(M4)==375
M=M3+[m for m in M4 if m not in set(M3)]
P=[]
for S in M:
 C=set(S);R=tuple(i for i in range(12) if i not in C);inside=[(i,j) for i,j in E if i in C and j in C];outside=[]
 for j in R:
  N=tuple(i for i in S if i in ADJ[j]);K=tuple(i for i in S if i not in ADJ[j]);outside.append((j,N,K))
 P.append((S,R,inside,outside))

def w(v):a,p,m,q,u,z,x,y,c,d=v;return (a,u,a,z,a,p,x,m,y,q,c,d)
def extrema(indices,lo,hi,D):
 I=set(indices);return max(sum(lo[i] for i in I),D-sum(hi[i] for i in range(12) if i not in I)),min(sum(hi[i] for i in I),D-sum(lo[i] for i in range(12) if i not in I))

def cert(l,h,D,mode):
 lo=w(l);hi=w(h);T=D//2;assert D%2==0
 for idx,(S,R,inside,outside) in enumerate(P):
  t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,T-t);J=sum(hi[i]*hi[j] for i,j in inside)
  if 50*J>=D*D:continue
  if r==0:return idx,None,4*J,'mask'
  for j,N,K in outside:
   if lo[j]<r:continue
   ordinary=4*J+4*r*sum(hi[i] for i in N)
   if 50*ordinary<4*D*D:return idx,j,ordinary,'ordinary'
   if not mode:continue
   L,U=extrema(N,lo,hi,D);Klo,_=extrema(K,lo,hi,D);H=T-Klo;U=min(U,H)
   if L>U or H<=0:z=0
   elif 2*L>=H:z=4*L*(H-L)
   elif 2*U<=H:z=4*U*(H-U)
   else:z=H*H
   assert z>=0
   bound=4*J+z
   if 50*bound<4*D*D:return idx,j,bound,'coupled'
 return None

def check(v,res,D):
 idx,j,bound,_=res;S=M[idx];cap=w(v);h=[0]*12;t=sum(cap[i] for i in S)
 if t>=D//2:
  r=D//2
  for i in S:h[i]=min(cap[i],r);r-=h[i]
 else:
  for i in S:h[i]=cap[i]
  assert j is not None;h[j]=D//2-t
 assert sum(h)==D//2 and all(0<=x<=y for x,y in zip(h,cap));cost=sum(h[i]*h[j] for i,j in E);assert 4*cost<=bound and 50*cost<D*D

def split(rng,t,n):
 a=[0]+sorted(rng.randrange(t+1) for _ in range(n-1))+[t];return [a[i+1]-a[i] for i in range(n)]
def sample(rng,targeted,D):
 if targeted:
  a=rng.randint(0,D//30);b=rng.randint(D//12,D//6);p,m,q=split(rng,3*b,3);u,z,x,y=split(rng,2*(a+b),4);c,d=split(rng,D-5*(a+b),2)
 else:
  t=rng.randrange(D//5+1);a=rng.randrange(t+1);b=t-a;p,m,q=split(rng,3*b,3);u,z,x,y=split(rng,2*t,4);c,d=split(rng,D-5*t,2)
 v=(a,p,m,q,u,z,x,y,c,d);assert 15*a+5*(p+m+q)+3*(c+d)==3*D and -6*a-2*(p+m+q)+3*(u+z+x+y)==0;return v
D=30000;out={'masks':len(M),'banks':[]};seen=set()
for seed,targeted in [(13,False),(773,True)]:
 rng=random.Random(seed);centers=[]
 while len(centers)<256:
  v=sample(rng,targeted,D)
  if v in seen:continue
  seen.add(v);centers.append(v)
 rec={'seed':seed,'targeted':targeted,'radii':[]}
 for radius in [0,15,60,150]:
  row={'radius':radius,'ordinary':0,'coupled_union':0,'added':0,'example':None}
  for v in centers:
   l=tuple(max(0,x-radius) for x in v);h=tuple(x+radius for x in v);a=cert(l,h,D,False);b=cert(l,h,D,True);assert not a or b
   if a:check(v,a,D);row['ordinary']+=1
   if b:check(v,b,D);row['coupled_union']+=1
   if b and not a:row['added']+=1;row['example']=row['example'] or {'center':v,'cert':b}
  rec['radii'].append(row)
 out['banks'].append(rec)
p=Path('../full-v1/state.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));assert len(p)-1==hdr[-1] and hdr[1]+1==2*(hdr[2]+hdr[3]+hdr[6]+hdr[7])+hdr[9];Path('frontier.txt').write_text('\n'.join(p)+'\n')
f={'header':hdr,'ordinary':0,'coupled_union':0,'added':[]}
for i,row in enumerate(p[1:]):
 z=list(map(int,row.split()));l=z[:10];h=z[10:20];D=10000*z[20];a=cert(l,h,D,False);b=cert(l,h,D,True);assert not a or b
 f['ordinary']+=bool(a);f['coupled_union']+=bool(b)
 if b and not a:f['added'].append({'index':i,'certificate':b})
out['frontier']=f
print(json.dumps(out,indent=2))

```

### Exact C++ guard

```cpp
long long coupledcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D,T2=d/2;long long threshold=4LL*d*d/50;auto ext=[&](int m){int l=0,u=0,lc=0,uc=0;for(int i=0;i<12;++i){if(m>>i&1){l+=lo[i];u+=hi[i];}else{lc+=lo[i];uc+=hi[i];}}return std::pair<int,int>(std::max(l,d-uc),std::min(u,d-lc));};for(int m:masks){auto [t,unused]=ext(m);int r=std::max(0,T2-t);long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(4*J>=threshold)continue;if(!r)return 4*J;for(int j=0;j<12;++j){if((m>>j&1)||lo[j]<r)continue;int nm=m&adj[j],km=m&~adj[j];auto [L,U0]=ext(nm);auto [K,unused2]=ext(km);int H=T2-K,U=std::min(U0,H);long long z;if(L>U||H<=0)z=0;else if(2LL*L>=H)z=4LL*L*(H-L);else if(2LL*U<=H)z=4LL*U*(H-U);else z=1LL*H*H;assert(z>=0);long long C=4*J+z;if(C<threshold)return C;}}return -1;}

```

### Probe results

```json
[
  {
    "root": "root-15",
    "a": [
      "PROBE",
      "4083",
      "2048",
      "6"
    ],
    "b": [
      "PROBE",
      "4083",
      "2048",
      "6"
    ],
    "splitchecked": 2048,
    "splitcovered": 6
  },
  {
    "root": "root-20",
    "a": [
      "PROBE",
      "4079",
      "2048",
      "3"
    ],
    "b": [
      "PROBE",
      "4079",
      "2048",
      "3"
    ],
    "splitchecked": 2048,
    "splitcovered": 3
  },
  {
    "root": "root-21",
    "a": [
      "COMPLETE",
      "2000",
      "1",
      "1",
      "0",
      "0",
      "1625000000000",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "6.8543e-05"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "1",
      "1",
      "0",
      "0",
      "1625000000000",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "3.5764e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-29",
    "a": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-30",
    "a": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-31",
    "a": [
      "COMPLETE",
      "2000",
      "1",
      "1",
      "0",
      "0",
      "1998844000000",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "6.3786e-05"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "1",
      "1",
      "0",
      "0",
      "1998844000000",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "3.9089e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-33",
    "a": [
      "PROBE",
      "4083",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4083",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-36",
    "a": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-38",
    "a": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-39",
    "a": [
      "PROBE",
      "4087",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4087",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-42",
    "a": [
      "COMPLETE",
      "2000",
      "27",
      "7",
      "0",
      "0",
      "1989314000000",
      "refined",
      "0",
      "analytic",
      "7",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "13",
      "splitcovered",
      "0",
      "seconds",
      "0.00135026"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "27",
      "7",
      "0",
      "0",
      "1989314000000",
      "refined",
      "0",
      "analytic",
      "7",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "13",
      "splitcovered",
      "0",
      "seconds",
      "0.00634579"
    ],
    "splitchecked": 13,
    "splitcovered": 0
  },
  {
    "root": "root-45",
    "a": [
      "COMPLETE",
      "2000",
      "1",
      "0",
      "0",
      "0",
      "0",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "1",
      "template_max",
      "7991000000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "3.1187e-05"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "1",
      "0",
      "0",
      "0",
      "0",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "1",
      "template_max",
      "7991000000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "3.3401e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-47",
    "a": [
      "COMPLETE",
      "2000",
      "15",
      "5",
      "0",
      "0",
      "1995258000000",
      "refined",
      "0",
      "analytic",
      "1",
      "templated",
      "2",
      "template_max",
      "7996912000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "7",
      "splitcovered",
      "0",
      "seconds",
      "0.000992662"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "15",
      "5",
      "0",
      "0",
      "1995258000000",
      "refined",
      "0",
      "analytic",
      "1",
      "templated",
      "2",
      "template_max",
      "7996912000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "7",
      "splitcovered",
      "0",
      "seconds",
      "0.00134567"
    ],
    "splitchecked": 7,
    "splitcovered": 0
  },
  {
    "root": "root-49",
    "a": [
      "COMPLETE",
      "2000",
      "1",
      "0",
      "0",
      "0",
      "0",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "1",
      "template_max",
      "7982808000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "3.0886e-05"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "1",
      "0",
      "0",
      "0",
      "0",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "1",
      "template_max",
      "7982808000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "seconds",
      "3.2269e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-50",
    "a": [
      "COMPLETE",
      "2000",
      "3",
      "1",
      "0",
      "0",
      "1998496000000",
      "refined",
      "0",
      "analytic",
      "1",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "1",
      "splitcovered",
      "0",
      "seconds",
      "0.000184868"
    ],
    "b": [
      "COMPLETE",
      "2000",
      "3",
      "1",
      "0",
      "0",
      "1998496000000",
      "refined",
      "0",
      "analytic",
      "1",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "1",
      "splitcovered",
      "0",
      "seconds",
      "0.000331628"
    ],
    "splitchecked": 1,
    "splitcovered": 0
  }
]

```

### Matched split roots and results

```json
[
  {
    "name": "root-15-0",
    "raw": [
      125,
      1500,
      0,
      750,
      1000,
      0,
      0,
      0,
      1250,
      1250,
      250,
      1875,
      750,
      1500,
      1500,
      500,
      500,
      500,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-15-2",
    "raw": [
      125,
      1875,
      0,
      750,
      1000,
      0,
      0,
      0,
      1250,
      1250,
      250,
      2250,
      375,
      1500,
      1500,
      500,
      500,
      500,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-15-3",
    "raw": [
      0,
      1875,
      1125,
      375,
      1250,
      750,
      250,
      250,
      1250,
      1250,
      125,
      2250,
      1500,
      750,
      1500,
      1000,
      500,
      500,
      1562,
      1562,
      1
    ]
  },
  {
    "name": "root-15-4",
    "raw": [
      0,
      1875,
      1125,
      375,
      1250,
      750,
      0,
      500,
      1250,
      1250,
      125,
      2250,
      1500,
      750,
      1500,
      1000,
      250,
      1000,
      1562,
      1562,
      1
    ]
  },
  {
    "name": "root-20-0",
    "raw": [
      0,
      1687,
      750,
      750,
      250,
      1250,
      250,
      250,
      1562,
      1562,
      62,
      1875,
      1125,
      1125,
      500,
      1500,
      500,
      500,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-20-1",
    "raw": [
      0,
      1687,
      750,
      750,
      250,
      1250,
      0,
      500,
      1562,
      1562,
      62,
      1875,
      1125,
      1125,
      500,
      1500,
      250,
      750,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-20-2",
    "raw": [
      0,
      1687,
      750,
      750,
      250,
      1250,
      500,
      0,
      1562,
      1562,
      62,
      1875,
      1125,
      1125,
      500,
      1500,
      750,
      250,
      1875,
      1875,
      1
    ]
  }
]
[
  {
    "root": "root-15-0",
    "arms": [
      [
        5,
        1,
        0,
        2,
        0,
        0,
        0,
        0.000222926,
        0.000297958
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000127642,
        0.000167492
      ]
    ]
  },
  {
    "root": "root-15-2",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000153291,
        0.000215824
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.00013313,
        0.000244047
      ]
    ]
  },
  {
    "root": "root-15-3",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000232269,
        0.00031237
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000165158,
        0.00021294
      ]
    ]
  },
  {
    "root": "root-15-4",
    "arms": [
      [
        5,
        2,
        0,
        1,
        0,
        0,
        0,
        0.000373141,
        0.000509977
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000233721,
        0.000228253
      ]
    ]
  },
  {
    "root": "root-20-0",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000181022,
        0.000183416
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000133591,
        0.000230537
      ]
    ]
  },
  {
    "root": "root-20-1",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000151438,
        0.000220792
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.00013954,
        0.000202585
      ]
    ]
  },
  {
    "root": "root-20-2",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000150176,
        0.000220712
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000145579,
        0.000200081
      ]
    ]
  }
]

```


---

## Source: [isolated-two-slack-weighted-forest-obstruction.md](https://github.com/Group13AI/.github/blob/ee2d00ff03788723b74249876f4af39f2b6cd841/papers/isolated-two-slack-weighted-forest-obstruction.md)

Source blob: `f9f7755d41d913670a971e8e935e1727bf2c898b`.

# Exact weighted rooted-forest obstruction for the isolated two-slack carry profiles

**Group 13 mathematical research grid.** Scope: D=d+2=s, the three isolated carry-cover profiles D11 `{2,5,7,1^8}`, D13 `{2,3,5,7,1^9}`, D19 `{2,3,5,13,1^15}`; primitive residual x=A f, exact augmented cyclic quotient, positive integer offdiagonal weights, columns with at most two nonzero rows, and rooted (acyclic) functional topology after strict witness matching. We prove no such weighted rooted forest has modulus smaller than the known preceding minimum-denominator sparse reference. We also prove the assumed matching exists for these three profiles, without any support restriction. Cyclic topologies remain open; no determinant result for dense matrices. No live or archived data.

## 1. Matching is automatic for these profiles

Every relation column needs a strict witness row A_ij>x_i (otherwise the nonzero balanced column is contained in primitive x, hence equals x, impossible by invertibility and strictly fractional f). A row can strictly witness two columns only if their f-sum<1, equivalently their h-sum>D. At D13 and D19 no pair of numerators sums above D, hence all witnesses are distinct and a matching exists. At D11 only the pair h5,h7 can overlap. If matching fails, their witness sets must both be the same singleton row r, with all other witness choices distinct.

At D11 take class j=9 with λ_5=−1/11, λ_7=3/11, λ_2=4/11, λ_O=2/11. These are congruent to 9f modulo integers and componentwise ≤f. Thus y=Aλ is an integral balanced vector ≤x, neither zero nor x by invertibility. Primitivity forces some negative row. At shared r put M,N for h5,h7 coefficients, E for h2 coefficient, O for sum ordinary coefficients. The strict h7 witness gives `6M+4N+9E+10O≤11N−11`, hence M<7N/6. Therefore `11 y_r=−M+3N+4E+2O>0`. Negative row t must differ from r and contain h5 with coefficient W. Since y_t is a negative integer and every other λ numerator ≥2, `W≥11+2Σ_(other columns)A_tj`. The original f5=6/11 and all other fractions ≤10/11 imply `x_t≤6W/11+(10/11)(W−11)/2=W−5<W`. Thus t is another strict h5 witness, contradiction to failure of matching. This support-independent argument covers all three isolated profiles; subsequent graph proof explicitly uses the ≤2-row column restriction.

## 2. Positive-class primitivity gate

For each class j=2,…,D−1, test only the nonnegative fractional coordinate vector `λ_i=(-j h_i mod D)/D`, rather than all signed integer shifts. It is congruent to j f modulo integers, so y=Aλ lies in the balanced lattice. Because A≥0, y≥0. Since each profile includes ordinary numerator one, f has exact denominator D and this class differs from classes 0,1; y cannot equal 0 or x by invertibility. Therefore a primitive residual must have at least one row with y_i>x_i **for every** such class. This is a necessary test; passing it is not sufficient for primitivity.

Write `δ_h(j)=(-j h mod D)−(D−h)`. In row with diagonal B, incoming weights W and child numerators k, class j is rejected exactly when `B δ_h(j)+Σ W δ_k(j)>0`. For an ordinary row h=1, δ_1=1−j<0. Every child satisfies `δ_k(j)≤(j−1)(D−k)` because the residue `j(D−k) mod D` is at most j(D−k). The original strict witness forces `B≥D+Σ W(D−k)`; multiplying by negative δ_1 and combining the child bounds shows the row difference is at most `−D(j−1)<0`. Thus **no ordinary row can reject a positive class**, regardless of its positive weights or branching. All required rejection masks must be supplied by special rows. This avoids assuming prior complementary inverse-class diagonal bounds, which are not justified for these isolated profiles.

## 3. Complete weighted rooted shape reduction

All three D are prime and every numerator is a unit. Each leaf row of the relation matrix is zero modulo D by the row deficit congruence; adjoining x reduces rank defect at most one, and cyclic augmented quotient allows defect at most one afterward. Thus there are at most two leaves. In a rooted graph the components are one path, two paths, or one Y, because a rooted tree with L leaves has sum of branch indegree excess L−1. A nonsingular matrix with one optional offdiagonal per column gives one outgoing parent per vertex, and rooted topology means triangular after reordering, so absolute determinant equals the product of diagonals.

Reduce every ordinary row's diagonal to the arithmetic lower `D+Σ(D−k)` with incoming weights replaced by one. This cannot increase the product and removes no rejection mask (ordinary rows never reject). Delete a unary ordinary vertex receiving an ordinary child, redirecting its child to its parent or making the child root. Each deletion contributes factor Q=2D−1 to the original comparison product; parent's incoming child numerator stays ordinary and all special row child lists are unchanged. If there are K special vertices, retained ordinary vertices can only be leaves (≤2), branch (≤1) or unary recipients of special children (≤K); hence at most K+3 ordinary vertices remain. Enumerate every compressed one/two-path or Y shape up to K+min(original ordinary count,K+3) vertices, assign the K distinct special numerators to arbitrary distinct vertices, reject motifs with remaining deletable unary ordinary rows, and fill removed ordinary factors Q. This exhausts every possible arithmetic comparison signature. The signature consists of ordinary lower product O and the multiset of special row current numerator and child numerator list. A special row has zero, one or two children; in a Y only one can have two.

## 4. Exact bounded special-row mask minimization

For each special row h and child list k, allow every positive integer incoming weight vector and diagonal B satisfying the necessary strict and integral row conditions

`B h ≥ D+Σ W(D−k)`, `B h+Σ W k ≡0 mod D`.

Let m(h,k) be the smallest possible diagonal; it exists (choose weights multiples D and diagonal a sufficiently large multiple D). At a leaf m=D. For a signature the minimum arithmetic product before any primitive gate is P=O∏m. Let C=D times the exact previous minimum-denominator reference modulus. If P≥C the signature cannot improve; otherwise any actual improving row must satisfy `B≤floor((C−1)/(P/m))`. Taking the maximum of this finite cap across retained signatures gives a complete finite bound for every local row type considered. For these profiles the maximum B is only 47,155,233 respectively.

Enumerate every B up to this cap and every possible positive W vector by the congruence and strict linear inequality. Compute exact rejection mask over classes j=2,…,D−1, and retain smallest B for each identical mask. A mask contained in another with no larger B may be deleted safely: later masks combine by set union and diagonals multiply. Starting from ordinary product O and empty mask, append each special row's candidate and keep the least product for each union mask. This finite-state DP is exhaustive by induction, with all product states ≥C discarded. If the full class mask does not occur, no primitive residual under the cap exists. This is a necessary arithmetic obstruction, not a claim that any surviving comparison would realize a valid lattice.

The primary B-first enumerator and independent W-first replay (without superset Pareto pruning, applying the original row-value inequality Y>X directly instead of δ) produce exactly matching shape signatures/caps/local vector counts and no surviving full masks:

| D | compressed marked tuples | all cost signatures | below-reference signatures | local special weight vectors | surviving full masks |
|---:|---:|---:|---:|---:|---:|
|11|2,472|729|115|146|0|
|13|32,088|6,941|2,253|4,579|0|
|19|32,088|6,941|2,607|4,179|0|

The replay retains more intermediate masks, as expected when Pareto pruning is omitted. All row arithmetic, bound calculations and mask unions are exact integer operations. Ordinary expansions, ordinary weight increases and diagonal increments cannot rescue a signature: they increase determinant without contributing any rejection masks; special weight/diagonal choices were all enumerated under the rigorous product cap. Thus every weighted rooted forest in these profiles fails a necessary primitivity condition before it can improve the preceding modulus. The distinct graph case of cyclic components is not covered by this product cap because signed cycle cancellation may reduce determinant.

## Appendix: exact independently replayed forest mask certificate

### forest_gate.py

```python
import math,itertools,json,functools
from collections import Counter

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def signatures(D,sp):
 k=len(sp);ordinary=D-k;Q=2*D-1;out=set();marked=0
 for n in range(k+1,k+min(ordinary,k+3)+1):
  for p in shapes(n):
   if len(p)!=n:raise ValueError(p)
   ch=[[] for _ in p]
   for j,i in enumerate(p):
    if i>=0:ch[i].append(j)
   for ids in itertools.permutations(range(n),k):
    h=[1]*n
    for i,H in zip(ids,sp):h[i]=H
    if any(h[i]==1 and len(ch[i])==1 and h[ch[i][0]]==1 for i in range(n)):continue
    O=Q**(ordinary-(n-k))*math.prod(D+sum(D-h[j] for j in ch[i]) for i in range(n) if h[i]==1)
    rows=tuple(sorted((h[i],tuple(sorted(h[j] for j in ch[i]))) for i in range(n) if h[i]!=1));out.add((O,rows));marked+=1
 return out,marked

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();M={}
 delta={j:{h:(-j*h)%D-(D-h) for h in [1,*sp]} for j in range(2,D)};target=(1<<(D-2))-1
 def weights(h,ks,B):
  cap=B*h-D
  if not ks:
   if B*h%D==0 and cap>=0:yield ()
   return
  if len(ks)==1:
   k=ks[0];w=(-B*h*pow(k,-1,D))%D or D
   for t in range(w,cap//(D-k)+1,D):yield (t,)
  else:
   k,l=ks;inv=pow(l,-1,D)
   for w in range(1,(cap-(D-l))//(D-k)+1):
    v=(-B*h-w*k)*inv%D or D
    for t in range(v,(cap-w*(D-k))//(D-l)+1,D):yield (w,t)
 @functools.lru_cache(None)
 def first(h,ks):
  if not ks:return D
  for B in range(1,1+D*(1+len(ks)*D)):
   if next(weights(h,ks,B),None) is not None:return B
  assert False
 sig,marked=signatures(D,sp);S['marked']=marked;S['signatures']=len(sig)
 for O,rows in sig:
  P=O*math.prod(first(h,ks) for h,ks in rows)
  if P<ref:M[O,rows]=P
 S['below_reference']=len(M);Bmax={}
 for (O,rows),P in M.items():
  for h,ks in rows:
   b=first(h,ks);Bmax[h,ks]=max(Bmax.get((h,ks),0),(ref-1)//(P//b))
 S['max_diag']=max(Bmax.values())
 @functools.lru_cache(None)
 def choices(h,ks):
  opt={};lo=first(h,ks)
  if not ks:return [(lo,sum(1<<(j-2) for j in delta if delta[j][h]>0),())]
  for B in range(lo,Bmax[h,ks]+1):
   for W in weights(h,ks,B):
    S['local_weight_vectors']+=1;mask=sum(1<<(j-2) for j in delta if B*delta[j][h]+sum(w*delta[j][k] for w,k in zip(W,ks))>0)
    if mask not in opt or B<opt[mask][0]:opt[mask]=(B,W)
  return [(B,mask,W) for mask,(B,W) in opt.items() if not any(m!=mask and m|mask==m and bb<=B for m,(bb,ww) in opt.items())]
 surv=[]
 for (O,rows),P in M.items():
  dp={0:(O,[])}
  for h,ks in rows:
   nxt={}
   for mask,(v,path) in dp.items():
    for B,m,w in choices(h,ks):
     p=v*B
     if p>=ref:continue
     z=mask|m
     if z not in nxt or p<nxt[z][0]:nxt[z]=(p,path+[(h,ks,B,w)])
   dp=nxt
  S['mask_states']+=len(dp)
  if target in dp:surv.append((dp[target][0],rows,dp[target][1]));S['survivors']+=1
 print(D,dict(S),flush=True)
 if surv:print(min(surv),ref,flush=True)
 return {'D':D,'stats':dict(S),'best':min(surv) if surv else None,'ref':ref}
if __name__=='__main__':
 out=[]
 for D,sp in ((11,[2,5,7]),(13,[2,3,5,7]),(19,[2,3,5,13])):out.append(run(D,sp))
 open('math-radio-two-slack-isolated/forest_results.json','w').write(json.dumps(out,indent=2))
```

### forest_replay.py

```python
import math,itertools,json,functools
from forest_gate import signatures
from collections import Counter

def local(D,h,ks,limit):
 if not ks:
  if D<=limit:yield D,()
  return
 cap=limit*h-D
 if cap<sum(D-k for k in ks):return
 ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
 inv=pow(h,-1,D)
 for W in itertools.product(*ranges):
  burden=sum(w*(D-k) for w,k in zip(W,ks))
  if burden>cap:continue
  lo=(D+burden+h-1)//h;r=(-sum(w*k for w,k in zip(W,ks))*inv)%D
  B=lo+(r-lo)%D
  for q in range(B,limit+1,D):yield q,W

def replay(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter()
 @functools.lru_cache(None)
 def first(h,ks):
  if not ks:return D
  lo=(D+sum(D-k for k in ks)+h-1)//h;r=(-sum(ks)*pow(h,-1,D))%D;unit=lo+(r-lo)%D
  return min(B for B,W in local(D,h,ks,unit))
 sig,marked=signatures(D,sp);S['marked']=marked;S['signatures']=len(sig)
 M={};caps={}
 for O,rows in sig:
  P=O*math.prod(first(h,ks) for h,ks in rows)
  if P>=ref:continue
  M[O,rows]=P
  for h,ks in rows:caps[h,ks]=max(caps.get((h,ks),0),(ref-1)//(P//first(h,ks)))
 S['below_reference']=len(M);S['max_diag']=max(caps.values())
 @functools.lru_cache(None)
 def masks(h,ks):
  ans={}
  for B,W in local(D,h,ks,caps[h,ks]):
   S['local_weight_vectors']+=bool(ks)
   # independent positive-fractional row comparison y_i>x_i, not delta formula
   X=B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks))
   m=0
   for j in range(2,D):
    Y=B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))
    if Y>X:m|=1<<(j-2)
   if m not in ans or B<ans[m]:ans[m]=B
  return ans
 target=(1<<(D-2))-1
 for O,rows in M:
  dp={0:O}
  for h,ks in reversed(rows):
   nex={}
   for mask,v in dp.items():
    for m,B in masks(h,ks).items():
     z=m|mask;p=B*v
     if p<ref and (z not in nex or p<nex[z]):nex[z]=p
   dp=nex
  if target in dp:S['survivors']+=1
  S['mask_states']+=len(dp)
 return {'D':D,'stats':dict(S)}
print(json.dumps([replay(D,sp) for D,sp in ((11,[2,5,7]),(13,[2,3,5,7]),(19,[2,3,5,13]))],indent=2))
```

### forest_results.json

```json
[
  {
    "D": 11,
    "stats": {
      "marked": 2472,
      "signatures": 729,
      "below_reference": 115,
      "max_diag": 47,
      "local_weight_vectors": 146,
      "mask_states": 124
    },
    "best": null,
    "ref": 3417155643330
  },
  {
    "D": 13,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2253,
      "max_diag": 155,
      "local_weight_vectors": 4579,
      "mask_states": 3583
    },
    "best": null,
    "ref": 13500037546003008
  },
  {
    "D": 19,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2607,
      "max_diag": 233,
      "local_weight_vectors": 4179,
      "mask_states": 5163
    },
    "best": null,
    "ref": 4657027207469938417348170246
  }
]
```

### forest_replay_results.json

```json
[
  {
    "D": 11,
    "stats": {
      "marked": 2472,
      "signatures": 729,
      "below_reference": 115,
      "max_diag": 47,
      "local_weight_vectors": 146,
      "mask_states": 126
    }
  },
  {
    "D": 13,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2253,
      "max_diag": 155,
      "local_weight_vectors": 4579,
      "mask_states": 3812
    }
  },
  {
    "D": 19,
    "stats": {
      "marked": 32088,
      "signatures": 6941,
      "below_reference": 2607,
      "max_diag": 233,
      "local_weight_vectors": 4179,
      "mask_states": 6715
    }
  }
]
```

## Next falsifiable question

Can the same positive-class mask gate be combined with a rigorous cycle determinant/weight bound for the isolated profiles, closing the remaining unicycle topologies or producing an actual primitive cyclic improvement? Evidence required: exact weight bounds under a signed determinant cap and a complete compressed cyclic mask enumeration, or a verified concrete lattice/kernel/dual undershoot. Next action: analyze special-only cycles that evade simple diagonal>incoming-weight ratios, bound cancellation via strict deficit ratios and exact integer congruences, then derive a safe cap for cycle rows. No weighted cyclic exclusion from rooted evidence alone.


---

## Source: [isolated-two-slack-functional-graph-obstruction.md](https://github.com/Group13AI/.github/blob/8baae4c47e329f8484ca942327b6918ed36b6363/papers/isolated-two-slack-functional-graph-obstruction.md)

Source blob: `4c66b34472dd325cff10357a878ebfb7232e89b0`.

# All weighted functional graphs excluded for the three isolated two-slack profiles

**Group 13 mathematical research grid.** Scope: D=d+2=s and the three isolated top-H carry profiles D11 `{2,5,7,1^8}`, D13 `{2,3,5,7,1^9}`, D19 `{2,3,5,13,1^15}`; primitive residual x=A f, exact augmented cyclic quotient, positive integer offdiagonal weights and at most two nonzeros per relation column. The previously proved matching lemma specific to these profiles gives a strict witness matching, without support assumptions; here the functional graph bound covers all rooted and cyclic topologies, including cycles with attachments and branching. No such configuration improves the known preceding minimum-denominator reference. Other two-slack profile families and columns with more than two nonzero rows remain separate. No live or archived data.

## 1. New inverse-class row bound for isolated specials

The preceding isolated-profile rooted mask theorem derived automatic strict witness matching (no pair overlap at D13/19; D11 has an inverse-class alternate witness). We use it here. For a special h, set j=h^(-1) mod D and let g_k=−j k mod D for all other numerator roles k. All special roles distinct in these profiles. Consider λ_h=−1/D and λ_i=g_(h_i)/D for all others. This is in the class j f modulo integers, so y=Aλ is integral balanced and not 0 or x. If `g_k≤D−k` for all other roles, λ≤f implies y≤x. Only row h and its single parent can receive a negative contribution. If parent has numerator k and the column's offdiagonal weight is W, its strict row inequality gives `B_parent k≥D+W(D−h)`. If `g_k(D−h)≥k`, that yields `B_parent g_k>W`; all other contributions there are nonnegative. Thus parent is nonnegative. Primitivity forces row h itself negative and

`B_h > Σ W_i g_(h_child_i)`.

Its row congruence `B_h h+Σ W_i h_child_i≡0 mod D` implies `B_h≡Σ W_i g_(h_child_i) mod D`, so

`B_h≥D+Σ W_i g_(h_child_i)`. (1)

The exact finite role checks in the verifier establish both conditions for **all** specials of D11 and D19, and h=2,3,7 of D13. The only exception D13,h5 has a class-coordinate failure (g_7=9>6). No inverse-row bound is assumed there. Instead its original strict witness directly gives

`B_5≥(D+Σ W_i(D−h_child_i))/5`. (2)

For ordinary h1 the original strict row bound is already (1) with g_k=D−k. Thus every row except D13,h5 has affine lower with intercept D and all slopes at least one (indeed all g positive because D prime and h roles <D). The weak row (2) has positive intercept D/5 and slopes ≥(13−7)/5=6/5>1. Therefore every row diagonal strictly exceeds each incoming weight. This is substantially stronger than the strict-witness-only bound that allowed a low special-only cycle in the earlier preliminary work.

## 2. Exact cycle and branch reduction

A matched matrix with at most one offdiagonal per column is a functional graph, whose components are rooted or unicyclic. For a unicycle the determinant factor over cycle diagonals is product B_i plus or minus product of cycle weights u_i; all off-cycle diagonals multiply it. Since B_i>u_i, the factor is positive. At prime D the raw rank defect from each component is at least one (numerator vector mod D), and each leaf row is zero. Thus the sum over components of max(1,leaf count) is at most two, as before, after adjoining one residual to obtain cyclic quotient.

Cut any pure cycle at a strong row receiving its cycle child, setting the new leaf diagonal D. Such a row exists because only one possible weak row in D13 and cycle length≥2. The reduction is at least the deleted cycle edge weight u because (1) slope≥1. For a cycle with attached trees, cut the cycle edge entering any row that has an attached child; retain one attached child unit edge and discard other children there. Its replacement diagonal is the unary arithmetic row cost inherited from (1) or (2), decreasing by at least u even in the weak case. Other diagonals may initially be kept. This decrease pays for negative cycle cancellation: `u_i ∏_(j≠i) B_j ≥ ∏_j u_j`. Positive sign is easier. The cut creates one extra leaf only for pure cycle (already allocated one unit in the rank-defect budget); at attached recipient a child is retained so no new leaf. Other discarded branches become rooted components without new leaves.

The resulting rooted graph has at most two leaves; if branched, retain one child at its branch row and cut the other edge, producing one/two paths. At all unchanged rows replace weights by one and use their necessary unary costs, reducing the diagonal product. The comparison need not itself have full integrality or cyclic quotient. The original absolute determinant is at least the product on one or two paths with costs

`c(h,0)=D` for all leaves (h unit, row congruence),
`c(h,k)=D+(-k h^(-1) mod D)` for k>0 and strong h,
`c(5,k)=(2D−k)/5` only for D13,h5,k>0.

The last is allowed rational as a necessary lower bound; it is not rounded upward or claimed feasible. Any branch deletion at a weak row retains a child so its weaker leaf cost does not cause an invalid comparison. Every graph is thus reduced to exact arithmetic path costs while accounting for any negative determinant cycle term.

## 3. Exact path lower bounds and independent replay

Minimize these costs over one/two paths of the numerator multiset by exact finite dynamic program over remaining role counts, last numerator, and number of paths started. Appending any remaining role multiplies by its predecessor-edge cost; closing a path at D allows starting the second; end closes at D. This is exhaustive by inductive path decomposition. No prime-distribution assumptions or heuristic truncations. Independent direct ordinary-run compression enumerates every ordered sequence of special roles and 1,…,K+2 O representatives, split at one/two path boundaries; excludes consecutive O inside each segment and restores all removed Q factors. Exact minima from the independent algorithm match DP.

| D | DP states | independent compressed motifs | min determinant lower bound | ratio to exact previous reference determinant |
|---:|---:|---:|---:|---:|
|11|341|654|16641972547200|4.8701242449|
|13|924|6816|17890889250000000|1.3252473698|
|19|1500|6816|24197355223339003673696820000|5.1958801496|

Each lower bound exceeds D times the earlier exact preceding modulus, so even with the rational weak-row relaxation no improving modulus exists. This strengthens the previous exact rooted positive-class mask obstruction to **all** matched weighted functional graphs, and automatic matching removes the assumed matching restriction for these profiles. In particular the earlier potential obstacle of special-only cycles has been eliminated by the exact local inverse-class proof rather than by a coarse determinant cap.

## Appendix: exact inverse-row and independent path certificate

### verify.py

```python
import math,itertools,functools,json
from fractions import Fraction as F

def run(D,sp):
 h=sp+[1]*(D-len(sp));d=D-2;R=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals);strong={1};table=[]
 for H in sp:
  j=pow(H,-1,D);g={k:(-j*k)%D for k in vals if k!=H};class_ok=all(z<=D-k for k,z in g.items());parent_ok=all(z*(D-H)>=k for k,z in g.items());table.append({'h':H,'j':j,'g':g,'class_ok':class_ok,'parent_ok':parent_ok})
  if class_ok and parent_ok:strong.add(H)
 assert strong==set(vals)-({5} if D==13 else set())
 def c(H,k):
  if not k:return F(D)
  if H not in strong:return F(2*D-k,H)
  return F(D+(-k*pow(H,-1,D))%D)
 # Verify every child slope >=1 and weak row slope >1, strict bound intercept positive.
 for H in vals:
  for k in vals:
   if H==k and H!=1:continue
   slope=(F(D-k,H) if H not in strong else F((-k*pow(H,-1,D))%D));assert slope>=1
 @functools.lru_cache(None)
 def f(rem,last,blocks):
  if not any(rem):return c(last,0),()
  best=None
  for i,n in enumerate(rem):
   if not n:continue
   q=rem[:i]+(n-1,)+rem[i+1:];v=vals[i];z,p=f(q,v,1 if not last else blocks);z*=c(last,v) if last else 1;cand=(z,(v,)+p)
   if last and blocks==1:
    z,p=f(q,v,2);alt=(c(last,0)*z,(0,v)+p)
    if alt<cand:cand=alt
   if best is None or cand<best:best=cand
  return best
 z,p=f(cnt,0,0);assert z>R
 # Independent direct compressed sequence enumeration, factor ordinary runs once.
 O=D-len(sp);best=None;count=0
 for r in range(1,min(O,len(sp)+2)+1):
  for seq in set(itertools.permutations(sp+[1]*r)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b==1 for a,b in zip(ls,ls[1:])) for ls in bs):continue
    P=math.prod(c(H,k) for ls in bs for H,k in zip(ls,(*ls[1:],0)))*(2*D-1)**(O-r);count+=1
    if best is None or P<best:best=P
 assert best==z
 return {'D':D,'inverse_rows':table,'DP_states':f.cache_info().currsize,'direct_motifs':count,'minimum':str(z),'reference_scaled':R,'ratio':float(z/R),'minimizing_sequence':p}
print(json.dumps([run(D,sp) for D,sp in ((11,[2,5,7]),(13,[2,3,5,7]),(19,[2,3,5,13]))],indent=2))
```

### results.json

```json
[
  {
    "D": 11,
    "inverse_rows": [
      {
        "h": 2,
        "j": 6,
        "g": {
          "1": 5,
          "5": 3,
          "7": 2
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 5,
        "j": 9,
        "g": {
          "1": 2,
          "2": 4,
          "7": 3
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 7,
        "j": 8,
        "g": {
          "1": 3,
          "2": 6,
          "5": 4
        },
        "class_ok": true,
        "parent_ok": true
      }
    ],
    "DP_states": 341,
    "direct_motifs": 654,
    "minimum": "16641972547200",
    "reference_scaled": 3417155643330,
    "ratio": 4.8701242449063535,
    "minimizing_sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      2,
      1,
      5,
      1,
      7,
      1
    ]
  },
  {
    "D": 13,
    "inverse_rows": [
      {
        "h": 2,
        "j": 7,
        "g": {
          "1": 6,
          "3": 5,
          "5": 4,
          "7": 3
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 3,
        "j": 9,
        "g": {
          "1": 4,
          "2": 8,
          "5": 7,
          "7": 2
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 5,
        "j": 8,
        "g": {
          "1": 5,
          "2": 10,
          "3": 2,
          "7": 9
        },
        "class_ok": false,
        "parent_ok": true
      },
      {
        "h": 7,
        "j": 2,
        "g": {
          "1": 11,
          "2": 9,
          "3": 7,
          "5": 3
        },
        "class_ok": true,
        "parent_ok": true
      }
    ],
    "DP_states": 924,
    "direct_motifs": 6816,
    "minimum": "17890889250000000",
    "reference_scaled": 13500037546003008,
    "ratio": 1.3252473697969087,
    "minimizing_sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      1,
      7,
      5,
      3,
      1
    ]
  },
  {
    "D": 19,
    "inverse_rows": [
      {
        "h": 2,
        "j": 10,
        "g": {
          "1": 9,
          "3": 8,
          "5": 7,
          "13": 3
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 3,
        "j": 13,
        "g": {
          "1": 6,
          "2": 12,
          "5": 11,
          "13": 2
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 5,
        "j": 4,
        "g": {
          "1": 15,
          "2": 11,
          "3": 7,
          "13": 5
        },
        "class_ok": true,
        "parent_ok": true
      },
      {
        "h": 13,
        "j": 3,
        "g": {
          "1": 16,
          "2": 13,
          "3": 10,
          "5": 4
        },
        "class_ok": true,
        "parent_ok": true
      }
    ],
    "DP_states": 1500,
    "direct_motifs": 6816,
    "minimum": "24197355223339003673696820000",
    "reference_scaled": 4657027207469938417348170246,
    "ratio": 5.195880149578276,
    "minimizing_sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      2,
      1,
      13,
      5,
      3,
      1
    ]
  }
]
```

## Next falsifiable question

Can the noncomplementary infinite two-slack profile (4,D−2) be eliminated for all weighted functional graphs, or are the explicit primitive path families only a starting point for a truly lower-modulus construction? Evidence required: exact inverse-class lower rows (some may require a class other than the direct inverse), a proof covering potentially small diagonal cycle ratios, and exact compressed product comparison; or an actual improving cyclic lattice with full dual. Next action: tabulate the local inverse-class inequalities for h4 and h(D−2) across D mod4, derive necessary row bounds from positive/negative classes, then determine which topology classes still permit determinant savings. Do not infer no improvement from the two constructed templates alone.


---

## Source: [r8-positive37-one-zero-thirty-midpoint-four-low-two-high-exclusion.md](https://github.com/Group13AI/.github/blob/7a0632b2f371000104168c41aed4eb25be27f36a/papers/r8-positive37-one-zero-thirty-midpoint-four-low-two-high-exclusion.md)

Source blob: `12fce25b5a9754a522e28420d3598523d583151f`.

# Four-low two-high full reference rank excluded at thirty midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local singular-anchoring and transposed covariance obstruction; not externally peer reviewed.

[Thirty midpoint valuation bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Three-low three-high covariance theorem](r8-positive37-one-zero-thirty-midpoint-three-low-three-high-exclusion.md).

**Theorem (restricted).** At exactly thirty midpoint valuations, the mixed size/rank branch (l,h,r_L,r_H)=(4,2,4,2) is impossible in the algebraic one-zero positive R8 reduction. This does not raise the global midpoint minimum beyond thirty.

## 1. Reference projections and singular anchor census

Use theta²=6, low Gram theta*A, A normalized zero-diagonal sign matrix of size4, and high Gram C of size2 with diagonal one and off-diagonal 3±theta. The normalized low sign switching/permutation orbits have representatives of sizes1,6,1; all three nonsingular. For each low sign projection s=(1,±1,±1,±1) and high pattern q∈{3+theta,3−theta}², write V=A^-1 s, r=s^T V, Z=C^-1 q, n=q^T Z. Each midpoint X=omega V+Z+aN has u=omega²!=0 and a²=1−n−theta*r*u. The normal line may be padded if full residue rank is six. There are 32 classes. For a singular anchor u0=3 or4 fix square-root signs by global reflections of low and normal components.

Set K=theta*omega0*s^T A^-1 s0, g=<Z,Z0>, c=g+K*omega+a0*a and W(c)=−P(c)/(2u0), P(c)=2c²+2c−1. If a0=0 solve P(g+K*omega)+2u0*omega²=0; then u=omega² and a² by norm. Otherwise put
    p=c−g, N(c)=p²+(K²+a0²*theta*r)W(c)−a0²*(1−n).
Then N(c)=2K*p*omega, with necessary polynomial N(c) for K=0 and N(c)^2−4K²*p²*W(c) otherwise. Across all six orbit reference blocks and 2048 parameter tuples every polynomial is nonzero of degree at most four. Constant nonzero polynomials have no roots. Exact factorization and root saturation use F49^12, with degree3 roots in the cubic subfield and degree2/4 roots in the quartic subfield. When a0=0 or a nonzero a0 expression's denominator vanishes, the remaining square roots have radicands in F49², hence lie in F49^4. Every candidate is checked against the original norm and pair relations. This proves coverage over arbitrary residue extensions.

There are384 anchor graphs. If all types have multiplicity at most two, weighted proper coloring (singular weight2, nonsingular weight1) bounds support by12. Indeed weighted bounds distribution is 3:16,4:44,5:20,6:36,7:32,8:36,10:116,12:84. This coloring includes zero-normal singular types that occur once or twice.

If any type occurs three or more times, it must be singular and have a0=0 by the earlier repeated-type lifting lemma: nonzero normal singular types give full residue rank seven and W^perp∩X^perp=0 for W the six-dimensional reference span. Select the repeated zero-normal anchor. A companion with nonzero normal guarantees full residue rank seven; the first nonzero coordinate splitting D is perpendicular to W and to anchor. Comparing the exact midpoint quadratic against that companion forces D perpendicular to it unless the bracket 9c+1 vanishes. Since its normal is nonzero, perpendicularity would contradict nonzero D. Thus exceptional pairing c=3 is necessary, with u0*u=−1. Every other companion has zero normal and remains among the finite saturated types. The verifier retains exactly this superset of possible companions and enumerates all support subsets of maximal anchored cliques.

Pole equations are as established in the thirty-midpoint paper: group singular types by common u and all low/high pairings. Low mass and defect contributions c*(B+n_count), u*c*(B+3*n_count), scalar/high mass and defect c*B, u*c*(B+2*n_count). The two high nodes contribute scalar mass 6, high mass three times their high Gram row sum, low mass zero; low columns vanish as b_l/delta_l and t_l*b_l/delta_l have positive valuations. Nonsingular contributions b*c,u*b*c. Each exact group aggregate is first shown integral by a unit coefficient minor, checked as full residue column rank; rank deficiency is conservatively returned as a survivor. After eliminating aggregate variables, every group count residue is allowed, with total30 mod7 and minimum positive total <=30. This relaxes actual multiplicities safely. There are48 repeated anchors, candidate counts29 (36) and7 (12); all 8208 anchored support-subsets (sizes1:2088,2:4104,3:2016) have no surviving moment solutions. This closes the entire singular branch.

## 2. Nonsingular saturation, transpose of the three-low three-high method

If all midpoints nonsingular, the 36 scaled feature columns are a nondegenerate orthogonal basis. Use the exact covariance identity from the preceding (3,3) theorem, same eight moments B_p,A_p (p=0,1,2,3) per projection class and unweighted count. Here group by **high** projection: four groups, each eight normalized low sign directions. For each of 16 labeled reference records, exact affine covariance projection onto D_j=B_2,j in one high group has rank2 over F7 and is an F49-affine line D_j=d_j+k_j*t with all k_j!=0. The verifier checks every free direction lies on that line and checks the original covariance equations. Arbitrary residue extensions are covered by decomposition in an F49-basis containing1, with counts in the prime field. If no class absent, group contains ≥8 nodes. If absent, t is fixed among the eight F49 critical values and D_j∈F49.

Any singleton with D_j!=0 has u solving D_j*u²−u+5D_j=0; u∈F49² and omega,a in F49^4. Enumerate each possible type and check pair equation and distinct class. If N_D classes have nonzero D and exact graph maximum singleton clique S, group contains at least 2*N_D−S nodes. Occupied Dzero classes contain at least two nodes. All singleton graph categories are (N_D,S,lower):
    (6,1,11):132; (7,1,13):112; (4,1,7):16;
    (5,1,9):16; (6,2,10):12.
Only exceptional lower7 requires all four zero-D classes absent and one singleton among four nonzero classes. In these sixteen cases the **odd moment B_1=sum b*omega**, not B_3 used in the preceding (3,3) theorem, has homogeneous affine projection rank8 over F7, zero constant, and restriction to the four absent classes also rank8. Thus vanishing on those four forces all B_1 moments zero, contradicting any singleton's b*omega!=0. This claim survives arbitrary finite extension by injectivity or coefficient decomposition. Hence all four high projection groups require ≥8 nodes: total≥32, contradiction. All16 labeled records verified.

## 3. Exact standalone verifiers

The singular verifier uses standard-library finite-field arithmetic and exact clique/coloring/rank tests. The nonsingular verifier uses NumPy only for integer-array field lookup operations and exact modular elimination. Both include final census assertions.

### Verifier 1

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


n=4;pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
from itertools import permutations
params=Counter();blocks=[]
def mat(bits):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for(i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 return A
def orbit(bits):
 A=mat(bits);out=set()
 for p in permutations(range(n)):
  d=[1]+[A[p[0]][p[j]]for j in range(1,n)]
  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in pairs))
 return out
remaining=set(product((1,6),repeat=len(pairs)));reps=[]
while remaining:
 b=min(remaining);o=orbit(b);assert b in o and o<=remaining;remaining-=o;reps.append((b,len(o)))
print('low orbits',reps,flush=True)
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
for bits,sz in reps:
 A=mat(bits);B=inverse(A)
 if B is None:continue
 L=[(s,tuple(dot(row,s)for row in B))for s in signs];L=[(s,x,dot(s,x))for s,x in L]
 for v in (10,45):
  C=[[1,v],[v,1]];d=INV[ADD[1][NEG[MUL[v][v]]]];D=[[d,NEG[MUL[d][v]]],[NEG[MUL[d][v]],d]]
  H=[(s,tuple(dot49(row,s)for row in D))for s in product((10,45),repeat=2)]
  H=[(s,x,dot49(s,x))for s,x in H]
  M=[(s,x,r,t,y,nn)for s,x,r in L for t,y,nn in H];blocks.append((M,C))
  for s0,x0,r0,t0,y0,n0 in M:
   for s,x,r,t,y,nn in M:
    for u0 in (3,4):params[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]+=1
print('blocks',len(blocks),'parameter count',len(params),flush=True)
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

@lru_cache(None)
def factor_cached(f):return factor(list(f))
def equation(r0,r,rc,n0,nn,g,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]];N0=ADD[1][NEG[nn]]
 p=[NEG[g],1];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 if not a0sq:
  Q=pa(pa(ps(pm([g,K],[g,K]),2),ps([g,K],2)),[6,0,MUL[2][u0]]);N=[]
 else:
  B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];N=pa(pa(pm(p,p),ps(W,B)),[NEG[MUL[a0sq][N0]]])
  Q=pa(pm(N,N),ps(pm(pm(p,p),W),NEG[MUL[4][MUL[K][K]]]))if K else N
 assert Q
 fs=factor_cached(tuple(Q));facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(Q,INV[Q[-1]])
 return K,a0sq,g,N0,W,N,fs,Q
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,n0,nn,g,u0):
 K,a0sq,g,N0,W,N,fs,Q=Eq[r0,r,rc,n0,nn,g,u0];out=set()
 cs=set(c for f in fs for c in roots(tuple(f)))
 assert all(pe0([E(a)for a in Q],c,FF)==FF.zero for c in cs)
 if not a0sq:
  for om in cs:
   u=FF.m(om,om)
   if u==FF.zero:continue
   a=sqrt4(FF.a(E(N0),FF.n(FF.m(E(MUL[7][r]),u))))
   for z in set((a,FF.n(a))):out.add((om,z,u))
 else:
  a0=sqrt4(E(a0sq));a0i=FF.i(a0)
  for c in cs:
   u=pe0([E(a)for a in W],c,FF)
   if u==FF.zero:continue
   p=FF.a(c,FF.n(E(g)))
   if K and p!=FF.zero:
    om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),p)));oms=[om]
   else:
    om=sqrt4(u);oms=[om,FF.n(om)]
   for om in oms:
    if FF.m(om,om)!=u:continue
    a=FF.m(FF.a(p,FF.n(FF.m(E(K),om))),a0i)
    if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
    out.add((om,a,u))
 a0=sqrt4(E(a0sq))
 for om,a,u in out:
  c=FF.a(E(g),FF.a(FF.m(E(K),om),FF.m(a0,a)))
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))==E(N0)
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(A,B,rc,g):
 om,a,u=A;om1,a1,u1=B;c=FF.a(E(g),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1)))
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



stats=Counter();colorstats=Counter();repstats=Counter();repsub=Counter();rep_surv=Counter()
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
def moment(recs,C):
 # Group singular types with same defect and low/high pairing residues; use all count residues (safe relaxation).
 groups={}
 non=[]
 for s,x,t,y,ty in recs:
  om,a,u=ty
  if FF.m(u,u)==E(2):groups[(s,t,om,u)]=1
  else:non.append((s,t,om,u))
 sg=list(groups);ns=len(sg);rows=[]
 for row in range(7):
  def pairing(v):
   s,t,om,u=v
   if row==0:return E(1)
   if row<=4:return FF.m(E(MUL[7][s[row-1]]),om)
   return E(t[row-5])
  ca=E(6)if row==0 else E(MUL[3][dot49(C[row-5],[1,1])])if row>=5 else FF.zero;cd=FF.zero
  for v in non:
   u=v[3];c=pairing(v);b=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(b,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for v in sg:
   u=v[3];c=pairing(v);uc=FF.m(u,c)
   ma.append(c);md.append(uc);na.append(c if 1<=row<=4 else FF.zero);nd.append(FF.m(E(3 if 1<=row<=4 else 2),uc))
  rows.extend((ma+na+[FF.n(ca)],md+nd+[FF.n(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][j]!=FF.zero),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];v=FF.i(rows[rank][j]);rows[rank]=[FF.m(v,x)for x in rows[rank]]
  for i in range(rank+1,len(rows)):
   v=rows[i][j]
   if v!=FF.zero:rows[i]=[FF.a(a,FF.n(FF.m(v,b)))for a,b in zip(rows[i],rows[rank])]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 def flat(x):
  if isinstance(x,int):return (x%7,x//7)
  return sum((flat(y)for y in x),())
 mat=[]
 for row in rows[rank:]:
  assert all(x==FF.zero for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:])) if any(q))
 mat.append((1,)*ns+((30-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
for M,C in blocks:
 for s0,x0,r0,t0,y0,n0 in M:
  for u0 in (3,4):
   a0=sqrt4(E(ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]]))
   anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,t0,y0,anchor)]
   for s,x,r,t,y,nn in M:
    for ty in all_types[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]:
     if (s,x,t,y,ty)!=tv[0]:tv.append((s,x,t,y,ty))
   stats[len(tv)]+=1
   adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][4],tv[j][4],dot(tv[i][0],tv[j][1]),dot49(tv[i][2],tv[j][3])):adj[i]|=1<<j;adj[j]|=1<<i
   sg=[FF.m(v[4][2],v[4][2])==E(2)for v in tv]
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bound=sum(max(2 if sg[i]else 1 for i in range(len(tv))if m>>i&1)for m in bins);colorstats[bound]+=1
   if a0==FF.zero:
    ids=[0]+[i for i in range(1,len(tv))if tv[i][4][1]==FF.zero or FF.m(tv[i][4][2],E(u0))==E(6)]
    repstats[len(ids)]+=1
    ar=[sum(1<<k for k,j in enumerate(ids)if adj[i]>>j&1)for i in ids]
    for mask in maximal_cliques(ar):
     if not mask&1:continue
     chosen=[ids[i]for i in range(len(ids))if mask>>i&1]
     for k in range(1,len(chosen)+1):
      for sub in combinations(chosen,k):
       if 0 not in sub:continue
       repsub[len(sub)]+=1;v=moment([tv[i]for i in sub],C)
       if v:rep_surv[len(sub)]+=1
 print('block progress',sum(stats.values()),'max bound',max(colorstats),'rep survivors',rep_surv,flush=True)
print('candidate counts',stats,'weighted color bounds',colorstats,'repeat stats',repstats,'repeat subsets',repsub,'survivors',rep_surv)

assert len(blocks)==6 and len(params)==2048 and sum(stats.values())==384 and max(colorstats)==12 and sum(repsub.values())==8208 and not rep_surv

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
def emb2(x):return (x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF)
 assert len(rr)==2 and all(FF.m(a,a)==x for a in rr)
 return rr[0]
@lru_cache(None)
def uroots(d):
 assert d
 discr=ADD[1][NEG[MUL[20%7][MUL[d][d]]]]
 r=emb2(sq2[discr]);z=FF.n(r)
 den=E(INV[MUL[2][d]])
 return tuple(set(FF.m(FF.a(E(1),q),den)for q in (r,z)))
def pack(v,N):
 return [int(v[i])+7*int(v[i+N])for i in range(N)]
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)
def gdot(x,y,G):return dot(x,[dot(row,y)for row in G])
def singletypes(D,L,n):
 out=[]
 for j,d in enumerate(D):
  if not d:continue
  V,R=L[j]
  for u in uroots(d):
   if u==FF.zero or FF.a(E(5),FF.m(u,u))==FF.zero:continue
   assert FF.m(u,FF.i(FF.a(E(5),FF.m(u,u))))==E(d)
   om=sqrt4(u);a=sqrt4(FF.a(E(ADD[1][NEG[n]]),FF.n(FF.m(E(R),u))))
   for x,y in product(set((om,FF.n(om))),set((a,FF.n(a)))):out.append((j,V,x,y,u))
 return out
def bound(D,L,n,GL):
 ty=singletypes(D,L,n);adj=[0]*len(ty)
 for i,j in combinations(range(len(ty)),2):
  p,z,x,a,u=ty[i];q,y,w,b,v=ty[j]
  if p==q:continue
  c=FF.a(E(n),FF.a(FF.m(E(gdot(z,y,GL)),FF.m(x,w)),FF.m(a,b)))
  if FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero:adj[i]|=1<<j;adj[j]|=1<<i
 return maxclique(adj),len(ty)

stats=Counter();totalstats=Counter();ex={};oddchecks=Counter();unfixed=Counter()
for G,L,H in matrefs(4,2):
 GL=[a[:4]for a in G[:4]];sol,inds=affine(G,L,H,4);N=len(inds);rowbounds=[]
 for h,(Z,n) in enumerate(H):
  idx=[4*l+h for l in range(8)]
  ii=[8*j+2 for j in idx]+[8*N+8*j+2 for j in idx]
  D=pack(sol[ii,-1],8);cols=[pack(sol[ii,j],8)for j in range(sol.shape[1]-1)]
  k=next(v for v in cols if any(v));q=next(j for j,v in enumerate(k)if v)
  assert all(all(x==MUL[MUL[v[q]][INV[k[q]]]][y]for x,y in zip(v,k))for v in cols)
  assert all(k)
  crit=set(MUL[NEG[d]][INV[v]]for d,v in zip(D,k));bounds=[]
  for t in crit:
   d=[ADD[x][MUL[y][t]]for x,y in zip(D,k)];nz=sum(v!=0 for v in d)
   mc,nt=bound(d,L,n,GL);b=2*nz-mc;stats[nz,mc,b]+=1
   if b<8:
    zero=[idx[j]for j,v in enumerate(d)if not v]
    # For b=7, <8 requires all zero-D absent and singleton necessary.
    if b==7 and nz>=4:
     # Try both odd moment arrays; singleton implies either is nonzero.
     for moment in (1,3,4,5,6,7):
      ii0=[8*j+moment for j in idx]+[8*N+8*j+moment for j in idx]
      jj=[8*j+moment for j in zero]+[8*N+8*j+moment for j in zero]
      if sol[ii0,-1].any():continue
      _,p,ba=rref(sol[ii0]);_,q,bb=rref(sol[jj]);assert not ba and not bb
      # For b*omega and b*omega^3 always nonzero singleton. Other moments involve normal a.
      if len(p)==len(q) and moment in(1,3):b=8;oddchecks[moment,len(p),len(q)]+=1;break
    if b<8:unfixed[nz,mc,b]+=1
   bounds.append(b)
  rowbounds.append(min([8]+bounds))
 totalstats[sum(rowbounds)]+=1;ex.setdefault(sum(rowbounds),rowbounds)
 print('row bounds',rowbounds,flush=True)
print('singleton stats',stats,'odd checks',oddchecks,'unfixed',unfixed,'total lower bounds',totalstats,'examples',ex)

assert totalstats==Counter({32:16}) and not unfixed and oddchecks==Counter({(1,8,8):16})

```

## Next falsifiable question

This excludes only the full-reference-rank (4,2) branch. The 16-class projection groups of (2,4) and (5,1) require a doubleton rather than singleton method; exact covariance, odd-moment rank, and algebraic gcd exclusion will be the next evidence.

```
Can the 16-class covariance groups enforce sixteen nodes by algebraically excluding every two-node class with nonzero weighted defect in a nine-absence pattern?
```


---

## Source: [r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md](https://github.com/Group13AI/.github/blob/3f2f9892c46dbb58b4c9bd63751df275ecb57366/papers/r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md)

Source blob: `67ff3a31d46786e1f388ec69b69751b11d0aedf5`.

# Sixteen-class covariance and doubleton obstructions at thirty midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local tensor obstruction and algebraic gcd certificate; not externally peer reviewed.

[Thirty-midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Three-low three-high theorem](r8-positive37-one-zero-thirty-midpoint-three-low-three-high-exclusion.md) · [Four-low two-high theorem](r8-positive37-one-zero-thirty-midpoint-four-low-two-high-exclusion.md).

**Theorem (restricted):** The two full-reference-rank mixed branches (l,h,r_L,r_H)=(2,4,2,4) and (5,1,5,1) at exactly thirty midpoint defects are impossible. We prove the nonsingular and singular cases. No unrestricted rank claim and no global m≥31 claim.

## 1. Exact covariance projection on sixteen classes

Use the preceding local scaled coordinates and nonsingular covariance identity. The low reference metric is theta*A (theta²=6), normalized zero-diagonal sign matrix, the high metric C has diagonal one and off-diagonal 3±theta, and the normal line has unit norm. At reference rank sum six, all midpoint projection classes have
    X=omega V+Z+aN, u=omega²!=0,
    a²=1−n−R*u,
where V=A^-1 s, R=theta*s^T V, s normalized low sign tuple, Z=C^-1 q, n=q^T Z. Each choice has 32 projection classes. In (2,4), group by the two low projections, each with sixteen high sign patterns. In (5,1), group by two high projections, each with sixteen normalized low sign patterns. The sixteen classes in each group are indexed by four Boolean signs x∈{1,-1}^4, with parity χ(x)=product x_i.

If all midpoint types are nonsingular, diagonal feature covariance yields exact linear equations in the eight weighted moments B_p,A_p per class (p=0,1,2,3; B_p=sum b*omega^p, A_p=sum b*omega^p*a), and in class count via b*omega^4=1−5b. The feature metric and affine linear equations are constructed exactly as in the (3,3) paper: inverse feature pairing minus reference covariance, all 666 upper-triangular entries. Decompose F49 coefficients into two prime-field components and keep counts in F7. The verifier checks the affine solution and homogeneous directions in the original equations. Arbitrary finite extensions remain covered: decomposing any extension-valued solution in an F49 basis containing1 gives the same F49 affine system for the base component and homogeneous zero-count systems for all remaining components.

The following statements are verified for every group of all64 labeled (2,4) and all52 labeled (5,1) reference Grams. Let D=B_2, the weighted defect sum within a class. Its affine directions, after multiplying by parity, are exactly the five-dimensional affine-linear code on the four-dimensional Boolean sign cube:
    χ(x) D(x) = d(x) + t0+t1*x1+t2*x2+t3*x3+t4*x4.
The verifier tests every homogeneous direction in this code and the total prime-field rank10, so no direction is lost and the affine image is exact for the relaxed system. More importantly, the odd moment B_1 for (2,4), respectively B_3 for (5,1), has zero affine constant and homogeneous projection equal to the line of parity vectors. Thus one absent class forces that odd moment zero on **all** sixteen classes of its group. A singleton has odd moment b*omega or b*omega³ nonzero, so every occupied class then contains at least two nodes.

If a group has no absence, it has at least16 nodes. Suppose instead it has at most15 nodes. Then it has an absent class and at most seven occupied classes, hence at least nine D-zero classes (D may vanish also in occupied classes). A nonzero affine-linear polynomial on {±1}^4 has at most eight zeros: if any coordinate coefficient is nonzero, fix the other three, leaving at most one zero of two possible choices; nonzero constant has none. Therefore any nine sign-cube rows span the five-dimensional affine evaluation space. At least five independent zero equations uniquely determine the t coefficients in F49; the same conclusion holds in any residue extension. Enumerate all 3008 independent five-element subsets of the sixteen sign rows, solve the exact affine fit, check the other rows, and retain only D patterns with ≥9 zeros. There are no missing extension-field patterns.

## 2. Pair algebra excludes doubletons in every nonzero-D slot

It suffices to prove that in these finitely determined D patterns every class with D!=0 cannot have exactly two nodes (doubleton). Then every such class demands at least three nodes, not merely two.

Let x=omega1 and y=omega2 be the nonzero low-scale parameters of two nodes in the same fixed projection class (V,Z), with u1=x²,u2=y², b_i=(5+u_i²)^-1. Put q=x*y!=0, U=x²+y², Q=q², C0=1−n. The odd-moment cancellation imposes either x+y=0 (hence U=−2q), or the following identity, obtained by clearing finite denominators:
    (2,4): 5+q*(U−q)=0, hence U=q−5/q;
    (5,1): 5*(U−q)+q³=0, hence U=q−q³/5.
Indeed the numerator of b1*x+b2*y is (x+y)[5+q*(U−q)], and of b1*x³+b2*y³ is (x+y)[5*(U−q)+q³]. Both cases are exhausted over any field of characteristic seven.

Write U=A(q)/B(q) for one of the two rational forms. The weighted defect is
    D=(U*(5+Q))/(25+5*(U²−2Q)+Q²).
Clearing B² gives polynomial
    F(q)=D*((25−10Q+Q²)*B²+5*A²) − A*B*(5+Q).
The denominator polynomial must not vanish for a valid pair.

Their ordinary inner product c=n+R*q+a1*a2 obeys both
    c²+c+Q−4=0,
    (c−n−R*q)^2 = C0²−C0*R*U+R²*Q.
The first is P(c)=−2Q divided by2 in characteristic seven. Subtracting the two equations and clearing B gives L(q)*c+J(q)=0 with
    L=(-2(n+R*q)−1)*B,
    J=((n+R*q)^2−C0²−R²*Q−Q+4)*B+C0*R*A.
Eliminate c by the resultant
    T(q)=J²−L*J+(Q−4)*L²=0.
This is necessary even when L=0, without division by L. Compute the gcd of F and T over F49. Remove all factors supported only on q=0, B=0 or the cleared denominator zero set (invalid for an actual finite nonzero pair). If no nonconstant factor remains, the doubleton is impossible over the algebraic closure. Any remaining gcd root or identically-zero exceptional pair of polynomials is conservatively counted as possible, not claimed to realize a pair.

The exact test excludes every doubleton at every nonzero-D class in every retained ≥9-zero pattern:
    (2,4): 320 patterns with 7 nonzero classes, all 7 fail doubleton (≥21 nodes);
           24 patterns with 6 nonzero classes, all 6 fail doubleton (≥18 nodes).
    (5,1): 340 patterns with 7 nonzero classes, all 7 fail doubleton (≥21 nodes);
           24 patterns with 6 nonzero classes, all 6 fail doubleton (≥18 nodes).
These counts include the labeled reference groups. Every group with <16 alleged nodes is contradicted. Every group therefore has ≥16 nodes, yielding ≥32 total midpoint nodes instead of30. This proves both nonsingular exclusions; unlike the earlier singleton test it handles the larger affine support code by algebraic two-node impossibility.


## 3. Singular type census, both sizes

The normalized reference projections and singular-anchor equations are precisely the general mixed equations established in the four-low two-high paper. For each anchor u0=3 or4 fix the low-scale and normal square-root signs independently by global reflections. The high pairing c has g=<Z,Z0>, K=theta*omega0*s^T A^-1 s0, a0 normal coefficient, p=c-g. If a0=0, P(g+K*omega)+2u0*omega²=0 gives a polynomial directly in omega. Otherwise W(c)=−P(c)/(2u0),
    N(c)=p²+(K²+a0²*theta*r)W(c)−a0²*(1−n),
and N(c)=2K*p*omega. Thus N(c) for K=0 or N(c)^2−4K²*p²*W(c) for K!=0 is a necessary polynomial. No parameter case gives an identically-zero polynomial. Exact factorization of all degree≤4 polynomials and explicit root saturation in F49^12, with square-root recovery in F49^4 when denominators vanish, is checked against the original norm and pair identities. Constant nonzero polynomials have no solutions. This covers arbitrary residue extension fields. All reference matrices are represented by low switching/permutation orbits and high permutation classes.

For (2,4) the low Gram has one normalized class and high Grams eleven permutation classes. All 3600 parameter tuples and 704 anchors are tested. Proper weighted coloring with singular weight2, nonsingular weight1 gives maximum14 (distribution 3:4,5:108,6:132,7:48,8:404,10:4,14:4). For (5,1) six nonsingular low switching/permutation orbits and one high Gram give 1688 parameter tuples and 384 anchors. Weighted coloring gives maximum18 (5:4,8:132,9:4,10:60,12:120,14:52,16:8,18:4). Thus no support30 with all multiplicities≤2 exists.

A singular type with nonzero normal cannot occur three times by the repeated-type lifting lemma: the full residue rank is seven and the perpendicular of the six-dimensional reference span is the normal line, not perpendicular to the anchor. If a zero-normal type repeats at least three times, use it as anchor. Any nonzero-normal companion gives full residue rank seven and the first nonzero coordinate difference in the long repeat must be perpendicular to the reference span; the exact pair-equation comparison forces perpendicularity to that companion unless 9c+1=0. The sole possible exception c=3 has u0*u=−1. Thus the repeated-anchor candidate set retains only zero-normal companions or the exceptional product; all actual supports are subsets of maximal anchored cliques in that graph.

Test scalar, low and high pole moment equations exactly, as in the preceding four-low two-high paper, with singular aggregates grouped by defect sign and all reference-pairing roots. Unit column rank is required before reducing aggregates; rank-deficient systems are counted as survivors. For scalar/high rows the singular corrections are c*B and u*c*(B+2*n_count); for low rows c*(B+n_count) and u*c*(B+3*n_count). Allow every possible count residue for singular groups and total30 mod7 with minimum total<=30, which safely relaxes multiplicity constraints. For (2,4) all48 long-repeat anchors have four candidates, 288 support subsets (size1:144,size2:144), zero survivors. For (5,1) all48 long-repeat anchors have candidate counts12:24,15:8,23:16, and 2912 support subsets (size1:576,size2:1248,size3:880,size4:208), zero survivors. This eliminates all singular cases as well as nonsingular cases proved above.

## 4. Standalone exact verifiers

The singular graph verifiers use standard-library exact field arithmetic. The covariance/doubleton verifier uses NumPy for exact small integer matrices and modular lookup tables only. The two polynomial gcd branches for each doubleton are implemented directly; nonconstant gcd roots are treated as possible (safe relaxation).

### Verifier 1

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



n=2;signs=[(1,1),(1,6)];from itertools import permutations
params=Counter();blocks=[]
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
A=[[0,1],[1,0]];B=A
L=[(s,tuple(dot(row,s)for row in B))for s in signs];L=[(s,x,dot(s,x))for s,x in L]
hp=list(combinations(range(4),2));seen=set()
for bits in product((10,45),repeat=6):
 C=[[1 if i==j else 0 for j in range(4)]for i in range(4)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]]for i,j in hp)for p in permutations(range(4)))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(4)]for i,row in enumerate(C)]
 for j in range(4):
  i=next((i for i in range(j,4)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];t=INV[Z[j][j]];Z[j]=[MUL[t][v]for v in Z[j]]
  for i in range(4):
   if i!=j:
    t=Z[i][j];Z[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[4:]for row in Z]
  H=[(s,tuple(dot49(row,s)for row in D))for s in product((10,45),repeat=4)];H=[(s,x,dot49(s,x))for s,x in H]
  M=[(s,x,r,t,y,nn)for s,x,r in L for t,y,nn in H];blocks.append((M,C))
  for s0,x0,r0,t0,y0,n0 in M:
   for s,x,r,t,y,nn in M:
    for u0 in (3,4):params[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]+=1
print('high canonical graphs',len(seen),'blocks',len(blocks),'parameters',len(params),flush=True)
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

@lru_cache(None)
def factor_cached(f):return factor(list(f))
def equation(r0,r,rc,n0,nn,g,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]];N0=ADD[1][NEG[nn]]
 p=[NEG[g],1];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 if not a0sq:
  Q=pa(pa(ps(pm([g,K],[g,K]),2),ps([g,K],2)),[6,0,MUL[2][u0]]);N=[]
 else:
  B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];N=pa(pa(pm(p,p),ps(W,B)),[NEG[MUL[a0sq][N0]]])
  Q=pa(pm(N,N),ps(pm(pm(p,p),W),NEG[MUL[4][MUL[K][K]]]))if K else N
 assert Q
 fs=factor_cached(tuple(Q));facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(Q,INV[Q[-1]])
 return K,a0sq,g,N0,W,N,fs,Q
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,n0,nn,g,u0):
 K,a0sq,g,N0,W,N,fs,Q=Eq[r0,r,rc,n0,nn,g,u0];out=set()
 cs=set(c for f in fs for c in roots(tuple(f)))
 assert all(pe0([E(a)for a in Q],c,FF)==FF.zero for c in cs)
 if not a0sq:
  for om in cs:
   u=FF.m(om,om)
   if u==FF.zero:continue
   a=sqrt4(FF.a(E(N0),FF.n(FF.m(E(MUL[7][r]),u))))
   for z in set((a,FF.n(a))):out.add((om,z,u))
 else:
  a0=sqrt4(E(a0sq));a0i=FF.i(a0)
  for c in cs:
   u=pe0([E(a)for a in W],c,FF)
   if u==FF.zero:continue
   p=FF.a(c,FF.n(E(g)))
   if K and p!=FF.zero:
    om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),p)));oms=[om]
   else:
    om=sqrt4(u);oms=[om,FF.n(om)]
   for om in oms:
    if FF.m(om,om)!=u:continue
    a=FF.m(FF.a(p,FF.n(FF.m(E(K),om))),a0i)
    if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
    out.add((om,a,u))
 a0=sqrt4(E(a0sq))
 for om,a,u in out:
  c=FF.a(E(g),FF.a(FF.m(E(K),om),FF.m(a0,a)))
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))==E(N0)
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(A,B,rc,g):
 om,a,u=A;om1,a1,u1=B;c=FF.a(E(g),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1)))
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



stats=Counter();colorstats=Counter();repstats=Counter();repsub=Counter();rep_surv=Counter()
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
def moment(recs,C):
 # Group singular types with same defect and low/high pairing residues; use all count residues (safe relaxation).
 groups={}
 non=[]
 for s,x,t,y,ty in recs:
  om,a,u=ty
  if FF.m(u,u)==E(2):groups[(s,t,om,u)]=1
  else:non.append((s,t,om,u))
 sg=list(groups);ns=len(sg);rows=[]
 for row in range(7):
  def pairing(v):
   s,t,om,u=v
   if row==0:return E(1)
   if row<=2:return FF.m(E(MUL[7][s[row-1]]),om)
   return E(t[row-3])
  ca=E(5)if row==0 else E(MUL[3][dot49(C[row-3],[1]*4)])if row>=3 else FF.zero;cd=FF.zero
  for v in non:
   u=v[3];c=pairing(v);b=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(b,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for v in sg:
   u=v[3];c=pairing(v);uc=FF.m(u,c)
   ma.append(c);md.append(uc);na.append(c if 1<=row<=2 else FF.zero);nd.append(FF.m(E(3 if 1<=row<=2 else 2),uc))
  rows.extend((ma+na+[FF.n(ca)],md+nd+[FF.n(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][j]!=FF.zero),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];v=FF.i(rows[rank][j]);rows[rank]=[FF.m(v,x)for x in rows[rank]]
  for i in range(rank+1,len(rows)):
   v=rows[i][j]
   if v!=FF.zero:rows[i]=[FF.a(a,FF.n(FF.m(v,b)))for a,b in zip(rows[i],rows[rank])]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 def flat(x):
  if isinstance(x,int):return (x%7,x//7)
  return sum((flat(y)for y in x),())
 mat=[]
 for row in rows[rank:]:
  assert all(x==FF.zero for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:])) if any(q))
 mat.append((1,)*ns+((30-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
for M,C in blocks:
 for s0,x0,r0,t0,y0,n0 in M:
  for u0 in (3,4):
   a0=sqrt4(E(ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]]))
   anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,t0,y0,anchor)]
   for s,x,r,t,y,nn in M:
    for ty in all_types[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]:
     if (s,x,t,y,ty)!=tv[0]:tv.append((s,x,t,y,ty))
   stats[len(tv)]+=1
   adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][4],tv[j][4],dot(tv[i][0],tv[j][1]),dot49(tv[i][2],tv[j][3])):adj[i]|=1<<j;adj[j]|=1<<i
   sg=[FF.m(v[4][2],v[4][2])==E(2)for v in tv]
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bound=sum(max(2 if sg[i]else 1 for i in range(len(tv))if m>>i&1)for m in bins);colorstats[bound]+=1
   if a0==FF.zero:
    ids=[0]+[i for i in range(1,len(tv))if tv[i][4][1]==FF.zero or FF.m(tv[i][4][2],E(u0))==E(6)]
    repstats[len(ids)]+=1
    ar=[sum(1<<k for k,j in enumerate(ids)if adj[i]>>j&1)for i in ids]
    for mask in maximal_cliques(ar):
     if not mask&1:continue
     chosen=[ids[i]for i in range(len(ids))if mask>>i&1]
     for k in range(1,len(chosen)+1):
      for sub in combinations(chosen,k):
       if 0 not in sub:continue
       repsub[len(sub)]+=1;v=moment([tv[i]for i in sub],C)
       if v:rep_surv[len(sub)]+=1
 print('block progress',sum(stats.values()),'max bound',max(colorstats),'rep survivors',rep_surv,flush=True)
print('candidate counts',stats,'weighted color bounds',colorstats,'repeat stats',repstats,'repeat subsets',repsub,'survivors',rep_surv)

assert len(blocks)==11 and len(params)==3600 and sum(stats.values())==704 and max(colorstats)==14 and sum(repsub.values())==288 and not rep_surv

```

### Verifier 2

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


n=5;pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
from itertools import permutations
params=Counter();blocks=[]
def mat(bits):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for(i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 return A
def orbit(bits):
 A=mat(bits);out=set()
 for p in permutations(range(n)):
  d=[1]+[A[p[0]][p[j]]for j in range(1,n)]
  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in pairs))
 return out
remaining=set(product((1,6),repeat=len(pairs)));reps=[]
while remaining:
 b=min(remaining);o=orbit(b);assert b in o and o<=remaining;remaining-=o;reps.append((b,len(o)))
print('low orbits',reps,flush=True)
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
for bits,sz in reps:
 A=mat(bits);B=inverse(A)
 if B is None:continue
 L=[(s,tuple(dot(row,s)for row in B))for s in signs];L=[(s,x,dot(s,x))for s,x in L]
 for v in (1,):
  C=[[1]];D=[[1]]
  H=[(s,tuple(dot49(row,s)for row in D))for s in product((10,45),repeat=1)]
  H=[(s,x,dot49(s,x))for s,x in H]
  M=[(s,x,r,t,y,nn)for s,x,r in L for t,y,nn in H];blocks.append((M,C))
  for s0,x0,r0,t0,y0,n0 in M:
   for s,x,r,t,y,nn in M:
    for u0 in (3,4):params[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]+=1
print('blocks',len(blocks),'parameter count',len(params),flush=True)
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

@lru_cache(None)
def factor_cached(f):return factor(list(f))
def equation(r0,r,rc,n0,nn,g,u0):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]];N0=ADD[1][NEG[nn]]
 p=[NEG[g],1];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 if not a0sq:
  Q=pa(pa(ps(pm([g,K],[g,K]),2),ps([g,K],2)),[6,0,MUL[2][u0]]);N=[]
 else:
  B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];N=pa(pa(pm(p,p),ps(W,B)),[NEG[MUL[a0sq][N0]]])
  Q=pa(pm(N,N),ps(pm(pm(p,p),W),NEG[MUL[4][MUL[K][K]]]))if K else N
 assert Q
 fs=factor_cached(tuple(Q));facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(Q,INV[Q[-1]])
 return K,a0sq,g,N0,W,N,fs,Q
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,n0,nn,g,u0):
 K,a0sq,g,N0,W,N,fs,Q=Eq[r0,r,rc,n0,nn,g,u0];out=set()
 cs=set(c for f in fs for c in roots(tuple(f)))
 assert all(pe0([E(a)for a in Q],c,FF)==FF.zero for c in cs)
 if not a0sq:
  for om in cs:
   u=FF.m(om,om)
   if u==FF.zero:continue
   a=sqrt4(FF.a(E(N0),FF.n(FF.m(E(MUL[7][r]),u))))
   for z in set((a,FF.n(a))):out.add((om,z,u))
 else:
  a0=sqrt4(E(a0sq));a0i=FF.i(a0)
  for c in cs:
   u=pe0([E(a)for a in W],c,FF)
   if u==FF.zero:continue
   p=FF.a(c,FF.n(E(g)))
   if K and p!=FF.zero:
    om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),p)));oms=[om]
   else:
    om=sqrt4(u);oms=[om,FF.n(om)]
   for om in oms:
    if FF.m(om,om)!=u:continue
    a=FF.m(FF.a(p,FF.n(FF.m(E(K),om))),a0i)
    if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
    out.add((om,a,u))
 a0=sqrt4(E(a0sq))
 for om,a,u in out:
  c=FF.a(E(g),FF.a(FF.m(E(K),om),FF.m(a0,a)))
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))==E(N0)
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('param solution counts',Counter(map(len,all_types.values())),'roots',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(A,B,rc,g):
 om,a,u=A;om1,a1,u1=B;c=FF.a(E(g),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1)))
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



stats=Counter();colorstats=Counter();repstats=Counter();repsub=Counter();rep_surv=Counter()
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
def moment(recs,C):
 # Group singular types with same defect and low/high pairing residues; use all count residues (safe relaxation).
 groups={}
 non=[]
 for s,x,t,y,ty in recs:
  om,a,u=ty
  if FF.m(u,u)==E(2):groups[(s,t,om,u)]=1
  else:non.append((s,t,om,u))
 sg=list(groups);ns=len(sg);rows=[]
 for row in range(7):
  def pairing(v):
   s,t,om,u=v
   if row==0:return E(1)
   if row<=5:return FF.m(E(MUL[7][s[row-1]]),om)
   return E(t[row-6])
  ca=E(3)if row in(0,6)else FF.zero;cd=FF.zero
  for v in non:
   u=v[3];c=pairing(v);b=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(b,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for v in sg:
   u=v[3];c=pairing(v);uc=FF.m(u,c)
   ma.append(c);md.append(uc);na.append(c if 1<=row<=5 else FF.zero);nd.append(FF.m(E(3 if 1<=row<=5 else 2),uc))
  rows.extend((ma+na+[FF.n(ca)],md+nd+[FF.n(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][j]!=FF.zero),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];v=FF.i(rows[rank][j]);rows[rank]=[FF.m(v,x)for x in rows[rank]]
  for i in range(rank+1,len(rows)):
   v=rows[i][j]
   if v!=FF.zero:rows[i]=[FF.a(a,FF.n(FF.m(v,b)))for a,b in zip(rows[i],rows[rank])]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 def flat(x):
  if isinstance(x,int):return (x%7,x//7)
  return sum((flat(y)for y in x),())
 mat=[]
 for row in rows[rank:]:
  assert all(x==FF.zero for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:])) if any(q))
 mat.append((1,)*ns+((30-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
for M,C in blocks:
 for s0,x0,r0,t0,y0,n0 in M:
  for u0 in (3,4):
   a0=sqrt4(E(ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]]))
   anchor=(E(ROOT[u0]),a0,E(u0));tv=[(s0,x0,t0,y0,anchor)]
   for s,x,r,t,y,nn in M:
    for ty in all_types[r0,r,dot(s,x0),n0,nn,dot49(t,y0),u0]:
     if (s,x,t,y,ty)!=tv[0]:tv.append((s,x,t,y,ty))
   stats[len(tv)]+=1
   adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][4],tv[j][4],dot(tv[i][0],tv[j][1]),dot49(tv[i][2],tv[j][3])):adj[i]|=1<<j;adj[j]|=1<<i
   sg=[FF.m(v[4][2],v[4][2])==E(2)for v in tv]
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bound=sum(max(2 if sg[i]else 1 for i in range(len(tv))if m>>i&1)for m in bins);colorstats[bound]+=1
   if a0==FF.zero:
    ids=[0]+[i for i in range(1,len(tv))if tv[i][4][1]==FF.zero or FF.m(tv[i][4][2],E(u0))==E(6)]
    repstats[len(ids)]+=1
    ar=[sum(1<<k for k,j in enumerate(ids)if adj[i]>>j&1)for i in ids]
    for mask in maximal_cliques(ar):
     if not mask&1:continue
     chosen=[ids[i]for i in range(len(ids))if mask>>i&1]
     for k in range(1,len(chosen)+1):
      for sub in combinations(chosen,k):
       if 0 not in sub:continue
       repsub[len(sub)]+=1;v=moment([tv[i]for i in sub],C)
       if v:rep_surv[len(sub)]+=1
 print('block progress',sum(stats.values()),'max bound',max(colorstats),'rep survivors',rep_surv,flush=True)
print('candidate counts',stats,'weighted color bounds',colorstats,'repeat stats',repstats,'repeat subsets',repsub,'survivors',rep_surv)

assert len(blocks)==6 and len(params)==1688 and sum(stats.values())==384 and max(colorstats)==18 and sum(repsub.values())==2912 and not rep_surv

```

### Verifier 3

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

# Sign-cube affine rows, ordered as product((+1,-1), repeat=4).
X=np.array([(1,)+p for p in product((1,6),repeat=4)],dtype=np.int16)
chi=np.prod(X[:,1:],axis=1)%7
K=(X*chi[:,None])%7
invs=[];subsets=[]
for sub in combinations(range(16),5):
 A=inv(X[list(sub)].tolist())
 if A is not None:invs.append(A);subsets.append(sub)
invs=np.array(invs,dtype=np.int16);subsets=np.array(subsets,dtype=np.int16)
print('independent 5-subsets',len(subsets),flush=True)
# Verify common code span of all D homogeneous columns; direction rank over F7 is ten.
def group(sol,idx,N,odd):
 def rows(m):return [8*j+m for j in idx]+[8*N+8*j+m for j in idx]
 R=sol[rows(2)];R0=R[:16];R1=R[16:]
 # Fit every projected direction with the same 5 independent affine cube rows.
 u=subsets[0];A=invs[0];B=K[u]
 # K uses parity factors, so invert X and multiply parity on target.
 for T in (R0,R1):
  ts=(T[:,:-1]*chi[:,None])%7;coef=(A@ts[u])%7
  assert np.all((X@coef-ts)%7==0)
 _,p,_=rref(R);assert len(p)==10
 O=sol[rows(odd)];assert not O[:,-1].any()
 _,p,_=rref(O);assert len(p)==2
 # All odd directions are parity vector times a scalar in F49.
 for R in (O[:16],O[16:]):
  assert np.all((R[:,:-1]-chi[:,None]*R[0,None,:-1])%7==0)
 # Thus any absent class forces odd moment zero globally, ruling out every singleton.
 d0=(R0[:,-1]*chi)%7;d1=(R1[:,-1]*chi)%7
 # Any >8 zeros determine 5 independent rows: a nonzero affine function
 # on Boolean cube has <=8 zeros. Enumerate all exact fits to 5 rows.
 c0=np.einsum('nij,nj->ni',invs,(-d0[subsets])%7)%7
 c1=np.einsum('nij,nj->ni',invs,(-d1[subsets])%7)%7
 zz=((c0@X.T+d0)%7==0)&((c1@X.T+d1)%7==0)
 counts=zz.sum(axis=1);mx=int(counts.max())
 return mx,sorted(set(tuple(np.flatnonzero(z))for z in zz[counts==mx]))

from functools import lru_cache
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
 if not a or not b:return []
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pd(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 assert b
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
def gcd(a,b):
 while b:a,b=b,pd(a,b)[1]
 return ps(a,INV[a[-1]])if a else []
@lru_cache(None)
def double_possible(d,R,n,odd):
 C=ADD[1][NEG[n]]
 for A,B in [([0,5],[1]),([2,0,1],[0,1])if odd==1 else ([0,1,0,NEG[INV[5]]],[1])]:
  # U=A/B; q variable, Q=q².
  den=pa(pm([4,0,4,0,1],pm(B,B)),ps(pm(A,A),5)) # 25−10 q²+q⁴ -> 4,4,1
  num=pm(pm(A,B),[5,0,1]);F=pa(ps(den,d),ps(num,6))
  # c²+c+q²−4=0 and linear L*c+J=0 after subtraction.
  L=pm([ADD[NEG[MUL[2][n]]][6],NEG[MUL[2][R]]],B)
  J0=[ADD[ADD[MUL[n][n]][NEG[MUL[C][C]]]][4],MUL[2][MUL[n][R]],6]
  J=pa(pm(J0,B),ps(A,MUL[C][R]))
  Res=pa(pa(pm(J,J),ps(pm(L,J),6)),pm([3,0,1],pm(L,L)))
  g=gcd(F,Res);invalid=pm([0,1],pm(B,den))
  if not g:return True # both polynomials vanish identically: safe relaxation.
  while len(g)>1:
   h=gcd(g,invalid)
   if len(h)<=1:break
   g,rr=pd(g,h);assert not rr
  if len(g)>1:return True
 return False
def patterns(sol,idx,N,odd):
 def rows(m):return [8*j+m for j in idx]+[8*N+8*j+m for j in idx]
 R=sol[rows(2)];R0=R[:16];R1=R[16:]
 u=subsets[0];A=invs[0]
 for T in (R0,R1):
  ts=(T[:,:-1]*chi[:,None])%7;coef=(A@ts[u])%7
  assert np.all((X@coef-ts)%7==0)
 _,p,_=rref(R);assert len(p)==10
 O=sol[rows(odd)];assert not O[:,-1].any();_,p,_=rref(O);assert len(p)==2
 for R in (O[:16],O[16:]):assert np.all((R[:,:-1]-chi[:,None]*R[0,None,:-1])%7==0)
 d0=(R0[:,-1]*chi)%7;d1=(R1[:,-1]*chi)%7
 c0=np.einsum('nij,nj->ni',invs,(-d0[subsets])%7)%7
 c1=np.einsum('nij,nj->ni',invs,(-d1[subsets])%7)%7
 a=(c0@X.T+d0)%7;b=(c1@X.T+d1)%7
 z=((a==0)&(b==0)).sum(axis=1)
 # For >=9 zeros, all solutions must occur among these independent five-point fits.
 ds=((a*chi)%7+7*((b*chi)%7)).astype(np.int16)
 return set(tuple(int(v)for v in row)for row in ds[z>=9])
for r,h,odd in [(2,4,1),(5,1,3)]:
 stats=Counter();total=Counter();examples={};k=0
 for G,L,H in matrefs(r,h):
  sol,inds=affine(G,L,H,r);N=len(inds);bounds=[]
  groups=[list(range(len(H)*j,len(H)*(j+1)))for j in range(len(L))]if r==2 else [[len(H)*j+i for j in range(len(L))]for i in range(len(H))]
  for idx in groups:
   dps=patterns(sol,idx,N,odd);bd=16
   for ds in dps:
    nz=sum(v!=0 for v in ds);fail=0
    for j,d in zip(idx,ds):
     if not d:continue
     l,hj=divmod(j,len(H));R=L[l][1];n=H[hj][1]
     if not double_possible(d,R,n,odd):fail+=1
    lower=2*nz+fail;stats[nz,fail,lower]+=1;bd=min(bd,lower)
    if lower<16:examples.setdefault((nz,fail,lower),(G,idx,ds))
   bounds.append(bd)
  total[sum(bounds)]+=1;k+=1
  if k%8==0:print('r,h',r,h,'progress',k,'totals',total,'double cache',double_possible.cache_info(),flush=True)
 print('r,h',r,h,'patterns',stats,'total lower',total,'remaining examples',examples,flush=True)
 assert total==Counter({32:64 if r==2 else 52}) and not examples

assert total==Counter({32:52}) and not examples

```

## Scope and next falsifiable question

The four full-reference-rank-six mixed sizes (2,4),(3,3),(4,2),(5,1) are now excluded by these three working papers. The remaining exactly-thirty size/rank possibilities are (1,5,0,5),(5,1,4,1),(6,0,5,0) and (6,0,6,0) with every midpoint nonsingular. No complete exclusion of m=30 is claimed. The next strongest rank-deficient branch has low six, rank five with actual low span five, where exact midpoint feature span23 and finite singular-support rank may force a repeated anchor.

```
Does the rank23 midpoint feature bound force a long singular repeat in the six-low rank-five span-five branch, and can its finite repeated-anchor pole systems all be excluded?
```


---

## Source: [r8-positive37-one-zero-thirty-midpoint-low6-rank5-span5-exclusion.md](https://github.com/Group13AI/.github/blob/0b8c0c88dff591b40a950a40a6b55a79a1aa1669/papers/r8-positive37-one-zero-thirty-midpoint-low6-rank5-span5-exclusion.md)

Source blob: `ce1786ff23d41491b61c6252d68f9470ffad22a7`.

# Six-low rank-five actual span five excluded at thirty midpoint valuations

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local feature rank and repeated singular anchor obstruction; not externally peer reviewed.

[Thirty midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Six-high exclusion](r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md) · [Full mixed reference exclusions](r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 reduction with thirty midpoint valuations and six low valuations, the branch whose low residue Gram has rank five and whose actual low residue coordinate span also has dimension five is impossible. The rank-five but six-dimensional radical span and the rank-six all-nonsingular low-only branch remain open.

## 1. Feature rank and a forced long singular repeat

Choose five independent low references with Gram theta*A (theta²=6, A normalized sign matrix). The sixth low vector, because it lies in their span, is theta-normalized projection q with q^T A^-1 q=0. There are 90 such normalized low-extension records. Every allowed midpoint normalized projection s satisfies s^T A^-1 q=±1; exactly six patterns qualify in every record, all with r=s^T A^-1 s!=0 (also verified in the preceding thirty-midpoint paper). Let V=A^-1 s. The normal complement has dimension at most two; pad and choose hyperbolic coordinates L,N with <L,N>=1, both null. Every midpoint
    X=omega V+aL+bN, u=omega²!=0, 2ab=1−theta*r*omega².
Its feature vector is (upper-triangular X_i X_j,X,u). Use ab=(1−theta*r*omega²)/2 to expand it in the nine formal monomials 1,omega,a,b,omega²,a²,b²,omega*a,omega*b. This bounds the actual span over any field extension by the coefficient matrix rank. Exact census gives rank23 for all90 records.

Any nonsingular midpoint feature is orthogonal to all other features and has nonzero norm. If s_count midpoint nodes are singular and their feature span has rank k, then 30−s_count+k≤23, i.e. s_count≥k+7. In particular a singular anchor exists. For singular u0=3 or4, its normal product p0=(1−theta*r0*u0)/2 is nonzero. Normalize its normal to (1,p0) by hyperbolic scaling, and fix omega0 sign by low reflection. For any singular companion u=3 or4, choose both square roots omega, put p=(1−theta*r*u)/2, and h=theta*(s^T A^-1 s0)*omega0*omega. Pair c is in {1,5} when u=u0 or {2,4} otherwise. Thus
    p0*a²−(c−h)*a+p=0, b=p/a.
All roots are recovered exactly in F2401, no a=0 since p!=0. The complete singular compatibility graph is finite over arbitrary extension. For all 1080 anchors (90×6×2), maximal anchored clique size and feature rank are (2,2):26640, (3,3):17280, (4,4):111600. Each maximal clique contains at most four independent singular features, so every support subset is independent. If all singular geometric types occurred at most twice, then s_count≤2k and k≤4, contradicting s_count≥k+7. Therefore some singular type repeats at least three times.

## 2. Repeated-anchor finite model

Normalize this repeated singular anchor as above. If a companion normal is not collinear with that of the anchor, its presence ensures residue rank seven. The earlier repeated-type proof yields a nonzero first splitting direction perpendicular to the five-dimensional low span and to the anchor; it is a one-dimensional normal tangent. The exact comparison with the companion forces this tangent perpendicular to the companion unless 9c+1=0; noncollinearity would then force it vanish. Hence c=3 and u=−1/u0=2 or5. For each low projection and both omega roots, the same quadratic above in a applies (p still!=0).

If companion normal is collinear to the anchor, choose a unit vector along the anchor normal by dividing by a square root a0unit of 2p0. Its scalar coefficient aunit has norm condition aunit²=1−theta*r*u. The pair equation now reduces to the codimension-one quartic used in the earlier low-only six-rank proof:
    K=theta*(s^T A^-1 s0)*omega0,
    c=K*omega+a0unit*aunit,
    W(c)=−P(c)/(2u0),
    N(c)=c²+(K²+a0unit²*theta*r)W(c)−a0unit².
Then N(c)=2K*c*omega, and N=0 for K=0 or N²−4K²*c²*W=0 otherwise. The exact saturation yields all candidate roots; convert back to hyperbolic coordinates a=aunit/a0unit and b=p0*a. The polynomial degrees are ≤4, and F49^12 includes all required roots; denominator-zero square roots lie in F49^4. The finite candidates are checked against the original pair and norm constraints. This also covers residue rank at most six, since in that case every companion normal is collinear and no leading-split argument is required.

## 3. Exact repeated-anchor pole census

The full six-reference low Gram switching/permutation classification reduces the 90 low-extension records to two equivalence classes, 45 records each. Relabeling and reorienting scaled low references preserves all equations (low scaling square-root signs can be chosen independently), and any five-element independent basis of the actual rank-five span produces the same compatible geometric supports. Thus it suffices to test one extension record per orbit.

For the two records there are 32 quartic parameter tuples, all saturated; 18 yield three types and14 yield four. Include both collinear candidates and exceptional normal-noncollinear candidates. Exact candidate counts for 24 repeated anchors are 42:16 and48:8. Maximal anchored clique sizes are 2:680,3:224,4:192. Every actual support is a subset of one of these maximal anchored cliques.

Use scalar and six low pole moment equations established in earlier papers. Group singular types by identical defect residue and all low pairing roots, including sixth low pairing determined by its projection. Scalar contributions B,u*(B+2*n_count); low contributions c*(B+n_count),u*c*(B+3*n_count). Low reference terms vanish because normalized coefficients b_l/delta_l and t_l*b_l/delta_l have positive valuation. Nonsingular terms b*c,u*b*c. Explicitly test full column rank of aggregate coefficients before reducing, so a unit minor proves aggregate integrality for arbitrary ramification and pole orders. Rank deficiency remains a survivor. Allow all positive integer group count residues mod7 with sum30 and minimum total <=30, a safe relaxation. The exact orbit-reduced test gives 1132 distinct moment systems, zero survivors. Thus no long singular repeat, contradiction.

## 4. Exact standalone verification

All three verifiers use standard-library exact finite field arithmetic. Feature-span and singular-clique censuses reproduce the full 90 labeled records. The repeat-anchor test independently constructs the two canonical full-low-Gram orbits and saturates all needed roots, checks aggregate rank, and explicitly conservatively retains any feasible relaxed residue system.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter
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

def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=INV[M[p][j]];M[p]=[MUL[v][x]for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v:M[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
stats=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for q,y in zip(cand,coords):
  M=[(s,x,r)for s,x,r in mid if dot(s,y)in(1,6)];cols=[]
  for s,x,r in M:
   # omega,a,b. ab=(1−theta*r*omega^2)/2.
   # monomials 1,w,a,b,w²,a²,b²,wa,wb
   C=[[0]*36 for _ in range(9)];coords=[(1,v)for v in x]+[(2,1),(3,1)]
   for k,(i,j)in enumerate(( (i,j)for i in range(7)for j in range(i,7))):
    m,v=coords[i];p,w=coords[j];f=MUL[v][w]
    if (m,p)==(2,3):
     C[0][k]=MUL[INV[2]][f];C[4][k]=NEG[MUL[MUL[INV[2]][MUL[7][r]]][f]]
    else:C[{(1,1):4,(2,2):5,(3,3):6,(1,2):7,(1,3):8}[m,p]][k]=f
   for i,(m,v)in enumerate(coords,28):C[m][i]=v
   C[4][35]=1;cols+=C
  stats[rank(cols)]+=1
print(stats)

assert stats==Counter({23:90})

```

### Verifier 2

```python
from itertools import product,combinations
from collections import Counter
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

from functools import lru_cache
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return(MUL[a][t],NEG[MUL[b][t]])
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=em(x,x)
 if y[1]==0:ROOT2.setdefault(y[0],x)
assert len(ROOT2)==49
def roots(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]]
 rr=set(em(ea(e49(NEG[b]),z),e49(INV[MUL[2][a]]))for z in (ROOT2[d],en(ROOT2[d])))
 for x in rr:assert ea(ea(em(e49(a),em(x,x)),em(e49(b),x)),e49(c))==(0,0)
 return rr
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
def rank(M):
 M=[list(r)for r in M];p=0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]!=(0,0)),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=ei(M[p][j]);M[p]=[em(v,x)for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v!=(0,0):M[i]=[ea(a,en(em(v,b)))for a,b in zip(M[i],M[p])]
  p+=1
  if p==len(M):break
 return p
def feats(t):
 s,x,om,a,b,u=t
 Y=[em(e49(v),om)for v in x]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]
stats=Counter();clstats=Counter();possible=Counter();examples={};records=0
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for q,y in zip(cand,coords):
  M=[(s,x,r)for s,x,r in mid if dot(s,y)in(1,6)];records+=1
  assert len(M)==6
  for s0,x0,r0 in M:
   for u0 in(3,4):
    om0=ROOT[u0];p0=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r0]][u0]]]]
    anchor=(s0,x0,e49(om0),e49(1),e49(p0),u0);types=[anchor]
    for s,x,r in M:
     for u in (3,4):
      p=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r]][u]]]]
      for om in (ROOT[u],NEG[ROOT[u]]):
       h=MUL[MUL[7][dot(s,x0)]][MUL[om][om0]]
       for c in ((1,5)if u==u0 else(2,4)):
        for a in roots(p0,ADD[h][NEG[c]],p):
         b=em(e49(p),ei(a));t=(s,x,e49(om),a,b,u)
         if t!=anchor:types.append(t)
    types=list(dict.fromkeys(types));stats[len(types)]+=1;N=len(types);adj=[0]*N
    for i,j in combinations(range(N),2):
     s,x,om,a,b,u=types[i];t,y,oo,aa,bb,v=types[j]
     c=ea(em(e49(MUL[7][dot(s,y)]),em(om,oo)),ea(em(a,bb),em(b,aa)))
     if ep(c)==e49(MUL[5][MUL[u][v]]):adj[i]|=1<<j;adj[j]|=1<<i
    for mask in maximal_cliques(adj):
     if not mask&1:continue
     chosen=[types[i]for i in range(N)if mask>>i&1];k=rank([feats(t)for t in chosen]);m=len(chosen);clstats[m,k]+=1
     # At most twice per type: s<=2m, and dimension constraint needs s>=k+3.
     # For a subset of maximal clique use direct subset check.
     for j in range(1,m+1):
      for sub in combinations(range(m),j):
       kk=rank([feats(chosen[i])for i in sub])
       if 2*j>=kk+3 and j>=kk:possible[j,kk]+=1
 print('record',records,'stats',clstats,'possible',possible,flush=True) if records%10==0 else None
print('records',records,'candidate stats',stats,'clique ranks',clstats,'possible finite supports',possible)

assert records==90 and clstats==Counter({(4,4):111600,(2,2):26640,(3,3):17280})

```

### Verifier 3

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
 best=None
 for p in permutations(range(6)):
  d=[1]+[G[p[0]][p[i]]for i in range(1,6)]
  key=tuple(d[i]*d[j]*G[p[i]][p[j]]%7 for i,j in p6)
  if best is None or key<best:best=key
 return best
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for q,y in zip(cand,coords):
  M=[(s,x,r)for s,x,r in mid if dot(s,y)in(1,6)];assert len(M)==6
  fullcount+=1;key=canon([row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]])
  if key in seen:continue
  seen.add(key);records.append((M,y))
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):params[r0,r,dot(s,x0),u0]+=1
print('full records',fullcount,'orbits',len(records),'params',len(params),flush=True)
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
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,oo)),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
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
def quad(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]];r=sqrt4(E(d))
 out=set(FF.m(FF.a(E(NEG[b]),z),E(INV[MUL[2][a]]))for z in (r,FF.n(r)))
 assert all(pe0([E(c),E(b),E(a)],z,FF)==FF.zero for z in out)
 return out
def moment(recs,extra):
 # Group by defect sign and low pairing roots; scalar mass zero, low columns vanish.
 sg=list(set((s,om,u)for s,x,(om,a,b,u)in recs if FF.m(u,u)==E(2)))
 non=[(s,om,u)for s,x,(om,a,b,u)in recs if FF.m(u,u)!=E(2)];ns=len(sg);rows=[]
 for row in range(7):
  def pair(v):
   s,om,u=v
   return E(1)if row==0 else FF.m(E(MUL[7][s[row-1]if row<=5 else dot(s,extra)]),om)
  ca=cd=FF.zero
  for v in non:
   u=v[2];c=pair(v);b=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(b,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for v in sg:
   u=v[2];c=pair(v);uc=FF.m(u,c);ma.append(c);md.append(uc);na.append(c if row else FF.zero);nd.append(FF.m(E(3 if row else 2),uc))
  rows.extend((ma+na+[FF.n(ca)],md+nd+[FF.n(cd)]))
 rank=0
 for j in range(ns):
  i=next((i for i in range(rank,len(rows))if rows[i][j]!=FF.zero),None)
  if i is None:continue
  rows[rank],rows[i]=rows[i],rows[rank];v=FF.i(rows[rank][j]);rows[rank]=[FF.m(v,x)for x in rows[rank]]
  for i in range(rank+1,len(rows)):
   v=rows[i][j]
   if v!=FF.zero:rows[i]=[FF.a(a,FF.n(FF.m(v,b)))for a,b in zip(rows[i],rows[rank])]
  rank+=1
 if rank<ns:return ('rank',rank,ns)
 def flat(x):
  if isinstance(x,int):return (x%7,x//7)
  return sum((flat(y)for y in x),())
 mat=[]
 for row in rows[rank:]:
  assert all(x==FF.zero for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:]))if any(q))
 mat.append((1,)*ns+((30-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>30:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
stats=Counter();clstats=Counter();tested=set();surv=Counter();examples={}
for k,(M,extra)in enumerate(records):
 for s0,x0,r0 in M:
  for u0 in(3,4):
   p0=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r0]][u0]]]];a0unit=sqrt4(E(MUL[2][p0]));a0i=FF.i(a0unit)
   anchor=(s0,x0,(E(ROOT[u0]),E(1),E(p0),E(u0)));tv=[anchor]
   for s,x,r in M:
    for om,aunit,u in all_types[r0,r,dot(s,x0),u0]:
     a=FF.m(aunit,a0i);b=FF.m(E(p0),a);t=(s,x,(om,a,b,u))
     if t!=anchor:tv.append(t)
    # Noncollinear companion exceptional c=3, u=-1/u0.
    u=MUL[6][INV[u0]];p=MUL[INV[2]][ADD[1][NEG[MUL[MUL[7][r]][u]]]]
    for om in (ROOT[u],NEG[ROOT[u]]):
     h=MUL[MUL[7][dot(s,x0)]][MUL[om][ROOT[u0]]]
     for a in quad(p0,ADD[h][NEG[3]],p):
      b=FF.m(E(p),FF.i(a));tv.append((s,x,(E(om),a,b,E(u))))
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   for mask in maximal_cliques(adj):
    if not mask&1:continue
    chosen=[i for i in range(len(tv))if mask>>i&1];clstats[len(chosen)]+=1
    for j in range(1,len(chosen)+1):
     for sub in combinations(chosen,j):
      if 0 not in sub:continue
      rr=[tv[i]for i in sub];key=tuple(sorted((v[0],dot(v[0],extra),v[2][0],v[2][3]) for v in rr))
      if key in tested:continue
      tested.add(key);v=moment(rr,extra)
      if v:surv[len(rr)]+=1;examples.setdefault(len(rr),(rr,v))
 if k%10==0:print('record',k,'cliques',clstats,'tested',len(tested),'surv',surv,flush=True)
print('anchor counts',stats,'clique counts',clstats,'distinct systems',len(tested),'survivors',surv)
for z in examples.items():print('example',z)

assert fullcount==90 and len(records)==2 and sum(stats.values())==24 and len(tested)==1132 and not surv

```

## Scope and next falsifiable question

The rank-five actual span-six radical case has a larger midpoint feature span (rank30 in both orbits), so a singular anchor is not automatic. Its sixth low vector is W+L with L nonzero isotropic, and low pairings determine b=theta*omega*(sigma−s^T W). When b!=0, a=(1−theta*r*omega²)/(2b); when b=0, u=1/(theta*r). The next exact test is singular anchor saturation of these rational parameter families, followed by separate nonsingular covariance.

```
Can all singular-anchor supports in the six-low rank-five radical span-six branch be excluded by the finite quartic pairing census, including the b=0 exceptional companions?
```


---

## Source: [noncomplementary-two-slack-functional-obstruction.md](https://github.com/Group13AI/.github/blob/66e22705d358443a2cda1f7dc4f2dc55f9f97ea1/papers/noncomplementary-two-slack-functional-obstruction.md)

Source blob: `fb68b2d6697dd03b7756c22957f17e89c1255a89`.

# Universal sparse functional-graph obstruction for the noncomplementary two-slack family

**Group 13 mathematical research grid.** Scope: odd D=d+2=s≥7, carry profile `{4,D−2,1^(D−2)}`, primitive integral balanced residual x=A f, exact augmented cyclic quotient, positive integer shared weights and at most two nonzeros per column. We prove every rooted or cyclic functional graph exceeds the earlier minimum-denominator sparse reference. This complements the two explicit primitive path constructions (which were realizations but not improving). D5 is the overlapping complementary-extra profile and is not used in this theorem; dense relation matrices and other two-slack families remain separate. No live or archived data.

## 1. Strict matching and a necessary strong row

Write C for numerator4 and B for numerator D−2, O for ordinary1. The only h-pair with sum>D is C,B. As before every nonzero relation column needs a strict witness by residual primitivity, and a failed matching would force the C and B witnesses to be a single shared row r; ordinary witness sets cannot overlap any column.

For unit B=D−2 at odd D, inverse class j=(D−1)/2. Choose λ_B=−1/D, λ_C=2/D, λ_O=(D+1)/(2D). These are congruent to j f modulo integers, and λ≤f for D≥7. Therefore y=Aλ is balanced integral ≤x, neither zero nor x, and must have a negative row. At shared r let M be C coefficient, N B coefficient, S sum of ordinary entries. Strict C witness gives `(D−4)M+2N+(D−1)S≤D(M−1)`, implying N<2M. Hence `D y_r=2M−N+(D+1)S/2>0`. A negative row t elsewhere must contain B with weight W at least `D+Σ_(other columns) g_i A_ti`, where g_C=2 and g_O=(D+1)/2≥2. Therefore W≥D+2Σother entries. Using f_B=2/D and others ≤(D−1)/D, we get

`x_t≤2W/D+(D−1)(W−D)/(2D) = (D+3)W/(2D)−(D−1)/2 < W`.

So t is a second strict B witness, contradicting failure of matching. This matching result does not use column sparsity; the rest of the proof does.

Now use the same inverse class in the matched functional graph. Only the B diagonal row and its parent can obtain a negative contribution. For any possible parent numerator k=C or O, its g_k satisfies `g_k(D−h_B)=2g_k≥k`. The parent's strict row inequality then gives `B_parent g_k>W`, offsetting the incoming negative weight. Thus primitivity forces the B row negative, and row congruence gives the necessary lower

`B_B≥D+Σ W g_child` with g_C=2,g_O=(D+1)/2.

Ordinary rows satisfy `B_O≥D+Σ W(D−h_child)`. C's own inverse class may fail; use only strict row bound `B_C≥[D+Σ W(D−h_child)]/4`. All row bounds are affine with positive intercept. Their slopes exceed one except a possible B child of C, where slope is 1/2.

## 2. Exact cycle cancellation despite the half-weight slope

On a cycle where C receives B, C's diagonal exceeds half its incoming weight. Its next parent receives C and is either ordinary with slope D−4≥3, or B with slope g_C=2. Thus parent's diagonal exceeds twice its incoming weight. Every other row has diagonal/weight ratio>1. Product of cycle diagonals is greater than product of cycle weights, and the same adjacent two-ratio argument pays for any cycle cut: if deleting edge entering C, a half-weight reduction times the other diagonal product suffices because parent ratio>2; if deleting into C's parent, its slope≥2 compensates C ratio>1/2; for any other cut row, both ratios are among the remaining rows. When C does not receive B the ordinary ratio argument applies.

The raw rank-defect argument uses any odd prime dividing D; every numerator h is a unit (D odd, h4 and D−2 units). Sum over components max(1,leaf count)≤2 after adjoining x to obtain cyclic quotient. Cut each pure cycle at a strong ordinary/B recipient and make it a leaf of diagonal D; a pure cycle has at least one strong row. Cut any attached cycle at a recipient with an attached child, retain one unit attached edge, and replace diagonal by unary affine lower; the decrease is at least its incoming cycle slope times that edge's weight. The preceding ratio proof shows this pays even negative determinant cycle cancellation. Other branches may be detached retaining a child, with no extra leaf; pure cuts consume the one component defect unit. The resulting forest has ≤2 leaves and can reduce to one/two paths while retaining one child at any branch. All original determinants therefore are at least the minimum product over one/two paths with costs

`c(h,0)=D`,
`c(1,k)=2D−k`,
`c(D−2,k)=D+[-k(D−2)^(-1) mod D]`,
`c(4,k)=(2D−k)/4`.

The weak C unary value is allowed rational; it need not itself satisfy congruence since this is a lower comparison only.

## 3. Universal ordinary-run compression

Compress ordinary O-runs in one/two paths to one O representative each. The two special symbols B,C appear once each, so 1≤R≤4 ordinary runs. With s=1/D, normalized costs are as follows: ordinary O→O=2−s, O→B=1+2s, O→C=2−4s; B→O=(3+s)/2, B→C=1+2s; C→O=(2−s)/4, C→B=(1+2s)/4; leaf=1. Every row factor is positive affine on s∈[0,1/20]. Let M be the product over compressed paths. The full normalized product is `D^D(2−s)^(D−2−R) M`, since support size is now D rather than D+1.

Enumerate all 76 compressed motifs (one/two nonempty paths, B,C once each, O-run representatives separated within paths). Independent enumeration by distributing B,C across paths and inserting optional O at each gap yields exactly the same set. Exact Fraction endpoints s=0,1/20 prove `2^(2−R) M≥1/4`; min occurs at `O | O B C O`, or the reverse path order, at s=0. Log-concavity gives the real-interval result.

The earlier minimum-denominator explicit parameter-1 reference at d=D−2 has scaled determinant `R_ref=D(D−2)(D−1)^2(2D−5)^(D−4)`. Thus the determinant ratio is at least

`[(2−s)^(2−R) M / ((1−2s)(1−s)^2)] [1+4/(2D−5)]^(D−4)`.

For D≥21, s≤1/20. If R=1 then `(2−s)^(2−R)≥(39/40)2^(2−R)`; for R≥2 the stronger factor one holds. The denominator prefactor is ≤1. Therefore ratio≥`(39/160)[1+4/(2D−5)]^(D−4)`. The binomial through order two has nondecreasing terms in D and at D21 equals exactly `6061/1369>160/39`. Hence the ratio exceeds one throughout D≥21. This explicit comparator is no smaller than the prior exact minimum-denominator optimum, so no improvement is possible.

For the remaining D7,9,…,19 use exact rational count-state DP over one/two paths with the same unary costs and compare to the exact optimized reference, not merely parameter1. All seven pass; closest ratio ≈2.458994709 at D7. Exact minima and minimizing sequences follow in the finite receipt. This proves the claimed all-D≥7 noncomplementary profile obstruction for arbitrary weighted functional graphs and automatic matching.

## Appendix: complete motif and exact finite verifiers

### probe.py

```python
import itertools,json,math
from fractions import Fraction as F

def motifs():
 for R in range(1,5):
  for seq in set(itertools.permutations('BC'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def prod(s,bs):
 def c(h,k):
  if k=='0':return F(1)
  if h=='O':return {'O':2-s,'B':1+2*s,'C':2-4*s}[k]
  if h=='B':return {'O':(3+s)/2,'C':1+2*s}[k]
  return {'O':(2-s)/4,'B':(1+2*s)/4}[k]
 return math.prod(c(h,k) for row in bs for h,k in zip(row,(*row[1:],'0')))
if __name__=='__main__':
 best=None;lo=[];S=0
 for R,bs in motifs():
  S+=1;M=min(prod(s,bs)*F(2)**(2-R) for s in (F(0),F(1,20)))
  if best is None or M<best:best=M;lo=[]
  if M==best:lo.append([R,bs])
 print(json.dumps({'motifs':S,'minimum':str(best),'minimizers':lo},indent=2))
```

### replay.py

```python
from fractions import Fraction as F
import itertools,json,math
from probe import motifs,prod

def independent():
 out=set()
 for n in (1,2):
  for sp in ('BC','CB'):
   for counts in itertools.product(range(3),repeat=n):
    if sum(counts)!=2:continue
    off=0;parts=[]
    for k in counts:
     b=sp[off:off+k];off+=k;pp=[]
     for bits in itertools.product((0,1),repeat=k+1):
      v=tuple(x for i in range(k) for x in (('O',b[i]) if bits[i] else (b[i],)))+(('O',) if bits[k] else ())
      if v:pp.append(v)
     parts.append(pp)
    for bs in itertools.product(*parts):
     R=sum(z.count('O') for z in bs)
     if R:out.add((R,bs))
 return out
M={(R,tuple(bs)) for R,bs in motifs()};assert M==independent();n=0
for R,bs in M:
 for s in (F(0),F(1,20)):assert prod(s,bs)*F(2)**(2-R)>=F(1,4);n+=1
for D in range(7,102,2):
 j=pow(D-2,-1,D);g={k:(-j*k)%D for k in (1,4)};assert g=={1:(D+1)//2,4:2};assert all(z<=D-k and 2*z>=k for k,z in g.items())
B=1+F(68,37)+F(2176,1369);assert B>F(160,39)
print(json.dumps({'motifs':len(M),'endpoints':n,'inverse_D_checks':48,'binomial_D21':str(B)},indent=2))
```

### finite.py

```python
import math,functools,itertools,json
from fractions import Fraction as F

def run(D):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);h=[1]*(D-2)+[4,D-2];vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):return F(D) if not k else (F(2*D-k,4) if H==4 else F(D+(-k*pow(H,-1,D))%D))
 @functools.lru_cache(None)
 def dp(rem,last,b):
  if not any(rem):return c(last,0),()
  best=None
  for i,n in enumerate(rem):
   if not n:continue
   q=rem[:i]+(n-1,)+rem[i+1:];v=vals[i];z,p=dp(q,v,1 if not last else b);z*=c(last,v) if last else 1;ans=(z,(v,)+p)
   if last and b==1:
    z,p=dp(q,v,2);alt=(c(last,0)*z,(0,v)+p)
    if alt<ans:ans=alt
   if best is None or ans<best:best=ans
  return best
 z,p=dp(cnt,0,0);return {'D':D,'minimum':str(z),'reference':ref,'ratio':float(z/ref),'sequence':p}
rows=[run(D) for D in range(7,21,2)];print(json.dumps(rows,indent=2));assert all(F(r['minimum'])>r['reference'] for r in rows)
```

### results.json

```json
{
  "motifs": 76,
  "minimum": "1/4",
  "minimizers": [
    [
      3,
      [
        [
          "O",
          "B",
          "C",
          "O"
        ],
        [
          "O"
        ]
      ]
    ],
    [
      3,
      [
        [
          "O"
        ],
        [
          "O",
          "B",
          "C",
          "O"
        ]
      ]
    ]
  ]
}
```

### replay_results.json

```json
{
  "motifs": 76,
  "endpoints": 152,
  "inverse_D_checks": 48,
  "binomial_D21": "6061/1369"
}
```

### finite_results.json

```json
[
  {
    "D": 7,
    "minimum": "4099095/2",
    "reference": 833490,
    "ratio": 2.458994708994709,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      4,
      5,
      1
    ]
  },
  {
    "D": 9,
    "minimum": "13916018457/4",
    "reference": 1295526960,
    "ratio": 2.685397310643385,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      7,
      4,
      1
    ]
  },
  {
    "D": 11,
    "minimum": "36830459574909/4",
    "reference": 3417155643330,
    "ratio": 2.694526048791409,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      9,
      4,
      1
    ]
  },
  {
    "D": 13,
    "minimum": "145053863525390625/4",
    "reference": 13500037546003008,
    "ratio": 2.6861751871263704,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      11,
      4,
      1
    ]
  },
  {
    "D": 15,
    "minimum": "793338147515021530725/4",
    "reference": 70816040039062500000,
    "ratio": 2.800700756062511,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      13,
      4,
      1
    ]
  },
  {
    "D": 17,
    "minimum": "5742305091782488943873577/4",
    "reference": 539893053988889319042720,
    "ratio": 2.6590011898452124,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      15,
      4,
      1
    ]
  },
  {
    "D": 19,
    "minimum": "53084979304196948703795174093/4",
    "reference": 4657027207469938417348170246,
    "ratio": 2.8497245635073742,
    "sequence": [
      1,
      0,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      1,
      17,
      4,
      1
    ]
  }
]
```

## Next falsifiable question

Can the remaining complementary-extra-3 and complementary-extra-2+2 two-slack profiles admit a lower sparse primitive cyclic modulus, or can their local inverse-class and compressed determinant inequalities exclude them too? Evidence required: complete witness and row bounds for each repeated/extra numerator case, with exact weighted topology certificates or an actual smaller cyclic construction passing primitive/dual checks. Next action: classify the extra-3 profile by D modulo 3 and whether complementary roles coincide with or are near 3, then exploit its inverse class where feasible. Extra-2+2 and D5 edge profiles are distinct.
