# Three-low three-high full reference rank excluded at thirty midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local tensor obstruction with a covariance/singleton argument; not externally peer reviewed.

[Collection index](README.md) · [At least thirty midpoint valuations](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Six-high exclusion](r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md).

**Theorem (restricted).** In the algebraic one-zero positive R8 rank-37 branch, exactly thirty midpoint defects, three low defects and three high defects are impossible. This excludes only that local size/rank branch and does not raise the overall midpoint lower bound beyond thirty.

## 1. Reference geometry

Use the earlier scaled Gram reduction. Three low vectors have nondegenerate rank three: their scaled Gram theta*A with theta²=6 has zero diagonal and off-diagonal ±theta. Normalize signs so first row positive, leaving two possible sign matrices A. Three high vectors have nondegenerate rank three with diagonal one and off-diagonal alpha,beta=3±theta; both are roots of P(c)=2c²+2c−1. Every normalized three-by-three high Gram is invertible (all eight labeled values checked). The spans are perpendicular and exhaust a nondegenerate six-space W. The remaining residue normal line can be padded if necessary; choose unit N in a finite extension.

Normalize the low sign projection s=(1,±1,±1). For each of its four possibilities set V=A^-1 s and r=s^T V. For each high pairing tuple q∈{alpha,beta}³ set Z=C^-1 q and n=q^T Z, where C is the high Gram. Every midpoint vector has coordinates
    X=omega V+Z+aN,
    u=omega²!=0, a²=1−n−theta*r*u.
There are 32 projection classes (V,Z). The 16 labeled reference choices are two low Grams times eight high Grams; for graph enumeration high permutations reduce the latter to four classes (number of alpha edges).

## 2. Singular branch

If any midpoint is singular u²=2, select it as anchor with u0=3 or4, fixed omega0²=u0 and a0²=1−n0−theta*r0*u0. The exact parameter census verifies a0²!=0 for every such projection and both singular residues. Thus actual residue rank is seven, and the earlier repeat-lifting lemma with W of rank six ensures every singular type has multiplicity at most two. Nonsingular types have multiplicity at most one. Both square-root signs of anchor low and normal may be independently fixed by global reflections of those midpoint components, preserving reference pairing squares and all midpoint pairings.

For each candidate projection, write g=<Z,Z0>, K=theta*omega0*s^T A^-1 s0, c=g+K*omega+a0*a, p=c−g,
    W(c)=−P(c)/(2u0),
    N(c)=p²+(K²+a0²*theta*r)W(c)−a0²*(1−n).
Then N(c)=2K*p*omega and
    N(c)^2−4K²*p²*W(c)=0.
Every one of 2432 parameter tuples from the eight high-permutation-reduced reference blocks has K!=0 and a0²!=0, and the leading quartic coefficient is nonzero. Factor exactly over F49, split every factor of degree1–4 in F49^12 (degree3 in the cubic subfield and degree2/4 in the quartic subfield), and verify every recovered root. For K*p!=0 solve omega=N/(2K*p); otherwise W(c) lies in F49 and both square roots are recovered in F49^4. Set a=(p−K*omega)/a0 and check the original norm and pair equation. Thus the candidate is exhaustive over arbitrary residue extensions, not only a prescribed small field.

For all 512 anchors the compatible type graph is colored with weight2 on singular and weight1 on nonsingular vertices. The exact independent-set coloring bounds are 3:48,4:52,5:24,6:100,7:60,8:124,9:100,10:4, far below30. Hence any singular midpoint is impossible.

## 3. Nonsingular saturation and exact covariance

All 30 midpoint feature vectors are now nonsingular. The six reference features have low diagonal1 and high diagonal5. The full 36-dimensional scaled feature space consists of
    z=(upper-triangular monomials X_i X_j, lambda*X, xi)
with quadratic pairing (X·Y)^2−(1/2)|X|²|Y|², linear coefficient one, and scalar coefficient one. Low references have lambda=0,xi=1; high references lambda=1,xi=0; midpoints lambda=1,xi=u. The exact scaled Gram is diagonal with midpoint diagonal5+u², all nonzero. Thus the feature matrix Z_features is square invertible and
    sum_mid b*z*z^T = M^-1 − sum_low z_l*z_l^T − 3*sum_high z_h*z_h^T,
where M is the feature pairing matrix in the above monomial coordinates, b=(5+u²)^-1. This is the complete exact covariance identity; all entries can be computed from the reference metric G=diag(theta*A,C,1). Padding a lower ambient rank does not create a solution because 36 nonzero orthogonal features already force full rank.

For each of the 32 projection classes write n_count for its integer multiplicity and introduce aggregates
    B_p=sum_class b*omega^p, A_p=sum_class b*omega^p*a, p=0,1,2,3.
Every weighted product of two feature entries expands into these eight moments and the count, using a²=1−n−theta*r*omega² and b*omega⁴=1−5b. The verifier constructs all 666 upper-triangular covariance equations directly as polynomial coefficient matrices over F49, including the full feature pairing inverse and reference subtractions. Counts are prime-field elements in residue and sum to30 mod7. Gaussian elimination after splitting F49 coefficients into two F7 components gives an affine solution space; it is a necessary linear relaxation, not a claim of actual moment realizability.

## 4. Singleton bound from per-low-direction defect moments

Fix one of the four normalized low projections V. Its eight high classes have weighted defect totals D_j=B_2,j. In all 16 labeled reference records the exact covariance affine solution space projects to a one-dimensional F49-affine line
    D_j=d_j+k_j*t, j=1,...,8,
with every k_j!=0. The verifier checks that every free F7 direction is an F49 multiple of one nonzero direction, and explicitly verifies the affine particular solution and homogeneous directions. This conclusion also applies over an arbitrary finite residue extension: decompose an extension-valued solution in an F49-basis containing 1; the component of 1 gives an affine F49 solution with the same prime-field counts and every other component gives a homogeneous F49 solution with zero counts. Thus the projected D vector lies on the same line with t in the extension field.

If no class in this low direction is absent, it supplies at least8 nodes. If any class is absent, its D_j is zero and forces t to one of the at most8 critical values −d_j/k_j in F49. Hence every D in that row belongs to F49. Any nonzero D class is occupied. If that class has exactly one node (singleton), then
    D=u/(5+u²), equivalently D*u²−u+5D=0.
Its u lies in F49²; square roots omega,a lie in F49^4, and all are recovered exactly, filtering by original equation and nonsingularity. For each critical t enumerate every possible singleton type in the row, with no two simultaneously selected from the same high class. The exact pair-equation graph gives maximum clique S, an upper bound on the number of singleton classes. If N_D high classes have D!=0, at least N_D−S of them must supply two or more nodes. Therefore the row count is at least 2*N_D−S. Any occupied zero-D class must also contain at least two nodes, since a singleton has D!=0.

Exact singleton graph census over all16 labeled reference records and their four low rows yields categories (N_D,S,lower):
    (6,1,11):84; (7,2,12):72; (6,2,10):60;
    (7,1,13):40; (4,1,7):16; (5,1,9):16.
Every row therefore contains at least8 nodes except the exceptional configuration (4,1,7). In that exception, to have <8 nodes all four zero-D classes must be absent (an occupied zero-D class adds at least2), and at least one singleton must occur among the four nonzero-D classes (otherwise at least8).

## 5. Odd-moment rank eliminates the exceptional seven-node row

For each of the 16 exceptional row patterns, also project the covariance affine solution onto its eight odd moments M3_j=B_3,j=sum b*omega³. The exact verifier finds zero affine constant and homogeneous image rank eight over F7. The restriction of this image to the four zero-D classes likewise has rank eight over F7. Thus the restriction is injective on the full image. Over any residue extension it remains injective, by the same decomposition argument or a nonzero rank minor.

If that row actually has fewer than eight nodes, all four zero-D classes must be absent, making their M3 moments zero. Injectivity forces every M3 in the row to be zero. Yet at least one nonzero-D class must be a singleton, and its moment is b*omega³!=0, contradiction. Hence every low projection row has at least8 nodes, for a total at least32, contradicting exactly30.

This proves the nonsingular branch as well as the singular branch. The obstruction uses more than the dimension count: the unrestricted linear covariance system alone leaves all count residues free except their sum, and the singleton/odd-moment refinement is essential.


## 6. Standalone exact verification

Verifier 1 is standard-library Python. Verifier 2 uses NumPy exclusively for exact integer arrays and field lookup tables, not floating point. Both include final census assertions. The nonsingular verifier independently replays the full field/covariance arithmetic, affine directions, singleton clique maxima and odd-moment rank tests.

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

n=3;pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
from itertools import permutations
params=Counter();blocks=[]
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 B=inverse(A)
 if B is None:continue
 L=[(s,tuple(dot(row,s)for row in B))for s in signs]
 L=[(s,x,dot(s,x))for s,x in L]
 for k in range(4):
  hb=(10,)*k+(45,)*(3-k)
  C=[[1 if i==j else 0 for j in range(n)]for i in range(n)]
  for (i,j),v in zip(combinations(range(n),2),hb):C[i][j]=C[j][i]=v
  # exact inverse over F49
  Z=[row[:]+[int(i==j)for j in range(n)]for i,row in enumerate(C)]
  for j in range(n):
   i=next((i for i in range(j,n)if Z[i][j]),None)
   if i is None:break
   Z[i],Z[j]=Z[j],Z[i];t=INV[Z[j][j]];Z[j]=[MUL[t][v]for v in Z[j]]
   for i in range(n):
    if i!=j:
     t=Z[i][j];Z[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(Z[i],Z[j])]
  else:
   D=[row[n:]for row in Z]
   def dot49(x,y):
    z=0
    for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
    return z
   H=[(s,tuple(dot49(row,s)for row in D))for s in product((10,45),repeat=n)]
   H=[(s,x,dot49(s,x))for s,x in H]
   M=[(s,x,r,t,y,nn)for s,x,r in L for t,y,nn in H];blocks.append(M)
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
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=ADD[ADD[1][NEG[n0]]][NEG[MUL[MUL[7][r0]][u0]]];assert a0sq and K
 p=[NEG[g],1];N0=ADD[1][NEG[nn]]
 B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 N=pa(pa(pm(p,p),ps(W,B)),[NEG[MUL[a0sq][N0]]])
 Q=pa(pm(N,N),ps(pm(pm(p,p),W),NEG[MUL[4][MUL[K][K]]]))
 assert len(Q)==5
 fs=factor_cached(tuple(Q));facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(Q,INV[Q[-1]])
 return K,a0sq,g,N0,W,N,fs,Q
Eq={p:equation(*p)for p in params}
@lru_cache(None)
def types(r0,r,rc,n0,nn,g,u0):
 K,a0sq,g,N0,W,N,fs,Q=Eq[r0,r,rc,n0,nn,g,u0];a0=sqrt4(E(a0sq));a0i=FF.i(a0)
 cs=set(c for f in fs for c in roots(tuple(f)));out=set()
 assert all(pe0([E(a)for a in Q],c,FF)==FF.zero for c in cs)
 for c in cs:
  u=pe0([E(a)for a in W],c,FF)
  if u==FF.zero:continue
  p=FF.a(c,FF.n(E(g)))
  if p!=FF.zero:
   om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),p)));oms=[om]
  else:
   om=sqrt4(u);oms=[om,FF.n(om)]
  for om in oms:
   if FF.m(om,om)!=u:continue
   a=FF.m(FF.a(p,FF.n(FF.m(E(K),om))),a0i)
   if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
   assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
   out.add((om,a,u))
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


stats=Counter();colorstats=Counter();clstats=Counter()
for M in blocks:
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
 print('block progress',sum(stats.values()),'max bound',max(colorstats),flush=True)
print('candidate counts',stats,'weighted color bounds',colorstats)

assert len(blocks)==8 and len(params)==2432 and sum(stats.values())==512 and max(colorstats)==10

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
def singletypes(D,H,R):
 out=[]
 for j,d in enumerate(D):
  if not d:continue
  z,n=H[j]
  for u in uroots(d):
   if u==FF.zero or FF.a(E(5),FF.m(u,u))==FF.zero:continue
   assert FF.m(u,FF.i(FF.a(E(5),FF.m(u,u))))==E(d)
   om=sqrt4(u);a=sqrt4(FF.a(E(ADD[1][NEG[n]]),FF.n(FF.m(E(R),u))))
   for x,y in product(set((om,FF.n(om))),set((a,FF.n(a)))):out.append((j,z,x,y,u))
 return out
def bound(D,H,R,GH):
 ty=singletypes(D,H,R);adj=[0]*len(ty)
 for i,j in combinations(range(len(ty)),2):
  p,z,x,a,u=ty[i];q,y,w,b,v=ty[j]
  if p==q:continue
  c=FF.a(E(gdot(z,y,GH)),FF.a(FF.m(E(R),FF.m(x,w)),FF.m(a,b)))
  if FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero:adj[i]|=1<<j;adj[j]|=1<<i
 return maxclique(adj),len(ty)
stats=Counter();totalstats=Counter();ex={};oddchecks=Counter()
for G,L,H in matrefs(3,3):
 GH=[a[3:6]for a in G[3:6]];sol,inds=affine(G,L,H,3);N=len(inds);rowbounds=[]
 for l,(V,R) in enumerate(L):
  ii=[8*j+2 for j in range(8*l,8*l+8)]+[8*N+8*j+2 for j in range(8*l,8*l+8)]
  D=pack(sol[ii,-1],8);cols=[pack(sol[ii,j],8)for j in range(sol.shape[1]-1)]
  k=next(v for v in cols if any(v));q=next(j for j,v in enumerate(k)if v)
  assert all(all(x==MUL[MUL[v[q]][INV[k[q]]]][y]for x,y in zip(v,k))for v in cols)
  assert all(k)
  crit=set(MUL[NEG[d]][INV[v]]for d,v in zip(D,k))
  bounds=[]
  for t in crit:
   d=[ADD[x][MUL[y][t]]for x,y in zip(D,k)];nz=sum(v!=0 for v in d)
   mc,nt=bound(d,H,R,GH);b=2*nz-mc;stats[nz,mc,b]+=1
   if b<8:
    # To have <8 nodes, all zero-D classes must be absent (occupied zero-D requires >=2).
    # With nz=4 and at most one singleton, exactly one singleton is necessary.
    assert (nz,mc,b)==(4,1,7)
    idx=list(range(8*l,8*l+8));zero=[idx[j]for j,v in enumerate(d)if not v]
    ii=[8*j+3 for j in idx]+[8*N+8*j+3 for j in idx]
    jj=[8*j+3 for j in zero]+[8*N+8*j+3 for j in zero]
    assert not sol[ii,-1].any()
    _,p,ba=rref(sol[ii]);_,q,bb=rref(sol[jj]);assert not ba and not bb
    oddchecks[len(p),len(q)]+=1
    assert len(p)==len(q)
    # M3 must vanish on all classes as soon as it vanishes on absent classes;
    # a singleton has M3=b*omega^3 !=0. No singleton is possible.
    b=8
   bounds.append(b)
  rowbounds.append(min([8]+bounds))
 totalstats[sum(rowbounds)]+=1;ex.setdefault(sum(rowbounds),rowbounds)
 print('row bounds',rowbounds,flush=True)
print('singleton stats',stats,'odd rank checks',oddchecks,'total lower bounds',totalstats,'examples',ex)
assert totalstats==Counter({32:16})

```

## Scope and next falsifiable question

Only the three-low three-high branch at exactly thirty midpoints is closed here. The next strongest adjacent test transposes projection groups: for four low and two high references, group the eight low directions by each of four high projections and examine whether the same weighted defect affine-line/singleton/odd-moment mechanism enforces ≥8 nodes per group. The evidence required is the exact covariance projection rank, complete finite singleton graph, and any exceptional rank proof, then a separate proof for singular types.

```
Does the projection-transposed covariance and singleton argument force at least eight nonsingular nodes per high projection class in the four-low two-high branch?
```
