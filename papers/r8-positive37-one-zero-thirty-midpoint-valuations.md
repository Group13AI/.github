# At least thirty midpoint valuations in the one-zero positive R8 algebraic branch

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local necessary condition, symbolic lifting and arithmetic census; not externally peer reviewed.

[Collection index](README.md) · [Prior midpoint theorem](r8-positive37-one-zero-twentynine-midpoint-valuations.md) · [Twenty-nine midpoint residual branches](r8-positive37-one-zero-twentynine-midpoint-residue-branch-restrictions.md).

**Theorem (restricted).** Suppose the signed defects of a one-zero positive R8 rank-37 formula belong to a common real number field. At every place over seven at least thirty of its 36 nonzero defects have valuation e/2, where e=v(7). No claim is made about the zero-free branch, nonalgebraic signed defects, or unrestricted rank.

The preceding paper proved that at least 29 defects have that valuation, and restricted the case exactly29 to (l,h,r_L,r_H)=(6,1,5,1) or (7,0,6,0). We exclude these two remaining cases below. Normalized t_i=rho_i/sqrt(7) and b_i=7*alpha_i=(5+t_i²)^-1. The midpoint residue u_i is the nonzero residue of t_i. All local algebra may be performed in a finite extension containing needed radicals, with integer-normalized discrete valuation; the proof never assumes a particular ramification index or residue degree.

## Seven-low rank-six branch

Use the notation of the preceding twenty-nine-midpoint branch-restrictions paper. Consider (l,m,h)=(7,29,0), low residue rank six. A six-dimensional full residue space is impossible by the full-low classification: all midpoint residues would be nonsingular, hence the 36 orthogonal scaled features would have nonzero norms in a feature space of dimension at most 21+6+1=28. Thus full residue rank is seven, and the exact local coordinates have integral unit metric by lifting a unit principal Gram minor.

Choose six independent low vectors. Their Gram is theta*A with theta^2=6 and A symmetric zero diagonal with off-diagonals ±1. Changing low-vector signs normalizes the first row to all +1. Low rank six means A invertible. The extra seventh low vector is uniquely represented by a normalized sign projection A^-1 s, s=(1,±1,...,±1); its norm is theta*s^T A^-1 s, hence s^T A^-1 s=0. The allowed midpoint sign patterns have s^T A^-1 q=±1 for the seventh low sign vector q. Orient the orthogonal complement by a unit vector H, possible after a finite extension. Every midpoint vector has the form X = omega V + a H, where V=A^-1 s in the reference basis, u=omega²!=0, and a²+theta*r*u=1 for r=s^T V. The exhaustive normalized binary sign census gives 3492 low-extension records, either 12 admissible midpoint sign patterns (3450 records) or 5 (42 records). This includes the isotropic projections r=0.

The midpoint quadratic features span dimension at most 12+6+1=19: the low-low block is in the span of the at most 12 V⊗V, the cross block in the six-dimensional low span, and normal-normal has dimension one. Linear features have dimension at most seven, defect feature dimension one; total at most27. Every distinct pair of midpoint features is orthogonal, while each midpoint diagonal is 5+u². Therefore among 29 midpoint nodes at least two are singular (u²=2, i.e. u=3 or4). For any singular type, a²=1−theta*r*u is nonzero, since r,u∈F7 and theta∉F7. Its vector is not perpendicular to H. The preceding repeat-lifting lemma applies with W the low span and W^perp=span(H), so each singular type occurs at most twice. Nonsingular types cannot repeat.

Select one singular anchor X0, sign pattern s0, with r0=s0^T A^-1 s0 and u0=3 or4. Signs of omega0 and a0 can be fixed independently by reflecting the entire low and normal components of every midpoint: these reflections preserve norm, mutual pairings, and the squares of all low pairings. Put K=theta*omega0*s^T A^-1 s0 and a0²=1−theta*r0*u0. If X is any other midpoint, write c=K*omega+a0*a and P(c)=2c²+2c−1. Then
    u=W(c)=−P(c)/(2u0),
    N(c)=c²+(K²+a0²*theta*r)W(c)−a0²=2K*c*omega.
For K=0 the exact necessary polynomial is N(c)=0. Otherwise it is N(c)^2−4K²*c²*W(c)=0. These have positive degree in each enumerated case; there is no identically-zero polynomial. After finding their roots, if K*c!=0 set omega=N(c)/(2K*c); otherwise take both square roots of W(c). Set a=(c−K*omega)/a0. Filter by u!=0, omega²=u, a²+theta*r*u=1 and the original pair identity. This is exhaustive over an algebraic closure, not a chosen finite residue subfield.

All 350 parameter quadruples (r0,r,s^T A^-1 s0,u0) are tested. Exact monic factorization over F49 yields factors of degree at most four. Roots are recovered and checked in F49^12: degree-three factors split in F49^3 and degree-two/four in F49^4, with the fields embedded in their compositum. The special square-root cases K*c=0 use u in F49² and hence roots in F49^4. The explicit anchor normal square root also exists in this subfield. For each anchor, retain every candidate type pairing correctly with it and add the anchor itself. The full compatibility graph tests P(c)=-2*u*u' for all distinct types. Every compatible actual support is a clique containing the anchor. A weight two for singular types and one otherwise bounds total multiplicity. A proper coloring with weighted sum below29 is sufficient to exclude a record.

Exact normalized signature reduction retains the entire ordered metric matrix (s_i^T A^-1 s_j) for every permissible normalized sign projection. Two identical signatures produce identical candidate graphs since the diagonal entries are r_i and all pair equations depend only on these entries and the common anchor parameters. There are 470 distinct signatures. The verified greedy coloring partitions each candidate graph into independent sets and takes the maximum weight in each set. The bound distribution is 3:80, 4:1820, 5:5108, 6:1040, 8:3120. Thus every clique has total multiplicity at most eight, excluding 29 midpoints. The independent exact maximal-clique census on these graph signatures gives anchored clique size pairs (singular,nonsingular) (1,1):300544, (1,2):11960, (2,0):10920, (2,1):82096, (3,0):6240, (4,0):8320, agreeing with the bound.

## Six-low, one-high rank-five plus rank-one branch

Reference low Gram theta*A, theta²=6, with A an invertible symmetric five by five zero-diagonal sign matrix normalized in the first row. The sixth low vector is a normalized sign pattern q with q^T A^-1 q=0; permitted midpoint sign s must satisfy s^T A^-1 q=±1. Direct enumeration of all 2^6 normalized A gives 90 low-extension records, each with exactly six admissible midpoint projections, all with r=s^T A^-1 s !=0 (including a separate check of the omitted isotropic projections). The high unit H is perpendicular to the low span. Full residue dimension is six or seven; pad the six-dimensional case by an orthogonal unit normal N. Every midpoint has form
    X=omega V+(3+eps*theta)H+a N,
    u=omega²!=0, a²+theta*r*u=eps*theta, eps∈{1,-1}.
The count of low projections bounds their quadratic block by six. The low-high and low-normal cross blocks have dimension at most five each; the remaining quadratic H,N block has dimension at most three. Linear and defect features give at most eight extra dimensions; midpoint feature span <=27. Thus at least two of 29 midpoints have u=3 or4 (singular).

Choose a singular anchor with omega0 a fixed square root of u0=3 or4 and a0 a fixed square root of theta*(eps0-r0*u0). Reflections of all low and normal midpoint components justify these choices independently, including a0=0. Put K=theta*omega0*s^T A^-1 s0, g=(3+eps0*theta)(3+eps*theta), p=c-g, where c is the midpoint inner product. If a0=0 the pair equation directly gives the polynomial P(g+K*omega)+2*u0*omega²=0. If a0!=0 put W(c)=-P(c)/(2*u0),
    N(c)=p²+(K²+a0²*theta*r)W(c)-a0²*eps*theta.
Then N(c)=2K*p*omega; the necessary polynomial is N(c) when K=0, and N(c)^2-4K²*p²*W(c) otherwise. Each of the 176 parameter tuples gives a nonzero polynomial, of degree at most four. Exhaustive exact factorization, with suitable F49^4 or F49^6 (chosen per anchor degree set), recovers every root. In a0=0 cases the remaining required normal square roots occur in F49²; special denominator-zero omega square roots when a0!=0 also occur there. Original norm and midpoint equations are checked exactly to discard any spurious roots introduced by squaring. All 2160 possible anchors and their compatible candidate graphs are enumerated. The maximal clique patterns, in order (# zero-normal singular, # nonzero-normal singular, # nonsingular), are
    (3,1,0):40320; (2,2,0):25920; (0,1,1):24840;
    (0,2,1):5760; (2,0,1):5760; (0,4,0):5040;
    (1,0,1):4320; (4,0,0):2880; (0,1,2):360.
A nonsingular type has multiplicity at most one. A normal-nonzero singular type has multiplicity at most two by the repeated-type lemma: its normal being nonzero guarantees actual residue rank seven, and W=span(low,H) has W^perp=span(N), which is not perpendicular to that X. The patterns lacking zero-normal singular types therefore cannot supply 29 nodes.

### Full pole moment test, including arbitrary cancellations

For each support subset of a maximal anchored clique with a zero-normal singular type, group singular types by identical u, all five low pairings, and high pairing. The corresponding exact reference roots are also identical within each group: choose t0²=-5 of residue u; for low row j let r_j(t0) be the unique scaled pairing root of matching residue (the derivative is a unit); for high row H let h(t0) similarly solve the exact pairing equation. Group counts n are positive integers and B is the residue, once integral, of the actual scalar aggregate sum b_i in the group.

For each singular node, the exact identity t_i b_i=t0 b_i+1/(t_i+t0) applies for arbitrary order of the pole. For low row j, with c the scaled pairing residue and c²=6u, the exact difference formula from the seventeen-midpoint proof gives b_i(c_i-r_j(t0)) integral with residue c. For high H, subtracting the exact quadratic pairing equations at t_i and t0 gives
    (c_i-h(t0))*[(9/2)*(c_i+h(t0))+1]=-t_H*(t_i-t0).
The bracket reduces to 9c+1=±eta, a unit. Multiplication by b_i therefore gives an integral difference of positive valuation (the extra t_H factor). The same holds after multiplication by t_i. For each group, the scalar and five low and one high mass/defect rows are thus linear in its actual pole aggregate, with integral correction terms and coefficients having residues as below. For scalar and high mass the correction is zero; scalar/high defect correction is n*c/(2u)=2u*n*c in characteristic seven. Low mass correction is n*c and low defect correction is 3u*n*c. The aggregate coefficient column is (c,u*c) in each pair of rows (c=1 for scalar). All other midpoint and reference-node contributions are integral. Low columns vanish in the scalar and row identities: for a scaled Gram column R_l, the coefficient is b_l/delta_l (or t_l*b_l/delta_l in the defect row), with delta_l=1/sqrt(t_l), both of strictly positive valuation since v(t_l)<0. In the scalar identities b_l and t_l*b_l likewise have positive valuation. The high coefficient reduces to b_H=1/5=3 and its defect coefficient vanishes. Its contribution is 3 in the scalar mass and high self-pairing mass but zero in low mass rows.

Before reducing the aggregate equations one must prove each grouped aggregate integral; cancellation between groups need not be excluded by assumption. The exact census tests the rank of the singular aggregate columns over the residue field after grouping. In all cases relevant to a support supplying 29 nodes the matrix has full column rank, so some square minor is a unit. The exact coefficients lift those columns, and the actual aggregate vector is therefore integral by solving that minor with integral right-hand side. This justifies reducing every aggregate separately. In verifier code any rank-deficient support is conservatively returned as a survivor (it is not assumed impossible).

For nonsingular nodes set beta=(5+u²)^-1. Their contribution to a mass/defect row is beta*c and u*beta*c. For singular groups the reduced mass/defect pair is
    scalar or high: c*B, u*c*(B+2*n);
    low: c*(B+n), u*c*(B+3*n).
Together with the reference terms above and the exact count sum, these are necessary conditions. The verifier eliminates the aggregate variables by exact Gaussian elimination, and expands the remaining equations over F7. It tests all count residues: group counts are at most twice their number of normal-nonzero singular types, except when they contain a zero-normal type where all seven count residues are allowed. The minimum positive count for residue zero is seven. The test deliberately relaxes some count constraints (such as requiring each constituent type to occur) and thus cannot lose a feasible exact representation. The total count equation is sum n_j + #nonsing=29 mod7, with minimum possible count <=29.

The uncanonicalized pass tested 85340 distinct aggregate systems and found zero survivors; the independent low-row permutation/sign canonicalization reduced to 3101 systems and also found zero survivors. Both reproduce all 2160 anchors and the clique census above. Hence the (6,1,5,1) branch is excluded over every finite extension and arbitrary pole order.

## Exact reproduction

Both Python verifiers are standalone (standard library only). The finite-field tower identities are checked by nonsquare/irreducibility tests, monic factor multiplication, distinct root count, and evaluation of each recovered root. Coloring verifies each independent set directly. The pole-system pass treats rank deficiency as a survivor, not an exclusion. All arithmetic is exact.

### Low-seven verifier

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
params=Counter()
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
  mid.append((s,x,r))
 for i in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):params[r0,r,dot(s,x0),u0]+=1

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
  mid.append((s,x,r))
 for j in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[j])in(1,6)]
  sig=tuple(dot(s,y)for s,x,r in M for t,y,q in M)
  if sig in seen:continue
  seen.add(sig)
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
     if key not in examples:examples[key]=(A,cand[j], [tv[z]for z in range(len(tv))if mask>>z&1])
print('signatures',len(seen),'weighted color bounds',sorted(colorstats.items()))
print('candidate counts',sorted(stats.items()))
print('anchored cliques',sorted(clstats.items()))
print('singular structure',structures)
print('cache',compat.cache_info())


assert len(params)==350 and len(seen)==470
assert sorted(colorstats.items())==[(3,80),(4,1820),(5,5108),(6,1040),(8,3120)]
assert max(colorstats)<29

check=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 B=inverse(A)
 if B is None:continue
 M=[(s,tuple(dot(row,s)for row in B))for s in signs]
 for q,y in M:
  if not dot(q,y):check[sum(dot(s,y)in(1,6)for s,x in M)]+=1
assert check==Counter({12:3450,5:42})
print('independent low extension check:',check)

```

### Low-six high-one verifier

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
params=Counter()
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
 for i in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  for s0,x0,r0 in M:
   for s,x,r in M:
    for u0 in(3,4):
     for eps0 in(1,6):
      for eps in(1,6):params[r0,r,dot(s,x0),u0,eps0,eps]+=1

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
@lru_cache(None)
def roots(f,degree):
 FF=E6 if degree==6 else E4
 poly=[FF.embed(a)for a in f];rr=tuple(split(poly,FF))
 assert len(rr)==len(f)-1 and len(set(rr))==len(rr)and all(pe0(poly,x,FF)==FF.zero for x in rr)
 return rr
# E2 square roots, natural embeddings in E4 and E6.
sq2={}
for a in range(49):
 for b in range(49):sq2[E2.m((a,b),(a,b))]=(a,b)
def emb2(x,degree):
 return (x,E2.zero) if degree==4 else (K3.embed(x[0]),K3.embed(x[1]))
def to2(x,degree):
 if degree==4:
  assert x[1]==E2.zero;return x[0]
 assert x[0][1:]==(0,0)and x[1][1:]==(0,0);return x[0][0],x[1][0]
# Degree choice by anchor parameters, checked exactly from factorization.
def equation(r0,r,rc,u0,eps0,eps):
 K=MUL[MUL[7][rc]][ROOT[u0]];a0sq=MUL[7][ADD[eps0][NEG[MUL[r0][u0]]]]
 g0=MUL[3+7*eps0][3+7*eps];N0=MUL[7][eps];W=ps([6,2,2],NEG[INV[MUL[2][u0]]])
 if not a0sq:
  pp=[g0,K];F=pa(pa(ps(pm(pp,pp),2),ps(pp,2)),[6,0,MUL[2][u0]]);N=[]
 else:
  B=ADD[MUL[K][K]][MUL[a0sq][MUL[7][r]]];p0=[NEG[g0],1];N=pa(pa(pm(p0,p0),ps(W,B)),[NEG[MUL[a0sq][N0]]]);F=pa(pm(N,N),ps(pm(pm(p0,p0),W),NEG[MUL[4][MUL[K][K]]]))if K else N
 fs=factor(F);facprod=[1]
 for f in fs:facprod=pm(facprod,f)
 assert facprod==ps(F,INV[F[-1]])
 return K,a0sq,g0,N0,W,N,fs,F
Eq={p:equation(*p)for p in params};degrees=defaultdict(set)
for p,eq in Eq.items():r0,r,rc,u0,eps0,eps=p;degrees[r0,u0,eps0].update(len(f)-1 for f in eq[6])
choices={k:(6 if 3 in d else 4)for k,d in degrees.items()};assert all(all(choices[k]%v==0 for v in d)for k,d in degrees.items())
@lru_cache(None)
def types(r0,r,rc,u0,eps0,eps):
 ff=choices[r0,u0,eps0];FF=E6 if ff==6 else E4;E=FF.embed;K,a0sq,g0,N0,W,N,fs,F=Eq[r0,r,rc,u0,eps0,eps]
 out=set();rs=set(x for f in fs for x in roots(tuple(f),ff));assert all(pe0([E(a)for a in F],x,FF)==FF.zero for x in rs)
 if not a0sq:
  # roots in omega, actual normal roots of N0-theta*r*omega² in E2.
  for om in rs:
   u=FF.m(om,om)
   if u==FF.zero:continue
   aa=FF.a(E(N0),FF.n(FF.m(E(MUL[7][r]),u)))
   a=emb2(sq2[to2(aa,ff)],ff)
   for z in set((a,FF.n(a))):out.add((om,z,u))
 else:
  a0=emb2(sq2[a0sq,0],ff);a0i=FF.i(a0)
  for c in rs:
   u=pe0([E(a)for a in W],c,FF)
   if u==FF.zero:continue
   pp=FF.a(c,FF.n(E(g0)))
   if K and pp!=FF.zero:
    om=FF.m(pe0([E(a)for a in N],c,FF),FF.i(FF.m(E(MUL[2][K]),pp)));oms=[om]
   else:
    om=emb2(sq2[to2(u,ff)],ff);oms=[om,FF.n(om)]
   for om in oms:
    if FF.m(om,om)!=u:continue
    a=FF.m(FF.a(pp,FF.n(FF.m(E(K),om))),a0i)
    if FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))!=E(N0):continue
    out.add((om,a,u))
 # Independently check all original norm and pairing equations.
 om0=E(ROOT[u0]);a0=emb2(sq2[a0sq,0],ff);hh=E(g0)
 for om,a,u in out:
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(a,a),FF.m(E(MUL[7][r]),u))==E(N0)
  c=FF.a(hh,FF.a(FF.m(E(K),om),FF.m(a0,a)))
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
all_types={p:types(*p)for p in params}
print('parameter solution count distribution',Counter(map(len,all_types.values())),'root cache',roots.cache_info(),flush=True)
@lru_cache(None)
def compat(ff,A,B,rc,eps,eps1):
 FF=E6 if ff==6 else E4;E=FF.embed;om,a,u=A;om1,a1,u1=B
 c=FF.a(E(MUL[3+7*eps][3+7*eps1]),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,om1)),FF.m(a,a1)))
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
from itertools import combinations
@lru_cache(None)
def residual_constraints(ff, recs):
    FF=E6 if ff==6 else E4;E=FF.embed
    def base(x):
        while isinstance(x,tuple):
            x=x[0]
        return x
    sing=[v for v in recs if v[3]!=1];non=[v for v in recs if v[3]==1]
    # Aggregate columns with same exact pairing residues and same singular sign.
    # These are the same exact low/high reference roots, hence integral correction formulas agree.
    groups={}
    for ss,ep,ty,w in sing:
        o,a,u=ty;oo,uu=base(o),base(u)
        assert E(oo)==o and E(uu)==u
        k=(ss,ep,oo,uu)
        groups[k]=groups.get(k,0)+w
    sg=list(groups);ns=len(sg);caps=list(groups.values())
    rows=[]
    for row in range(7):
        ma=[];md=[];na=[];nd=[];ca=E(3) if row in(0,6)else FF.zero;cd=FF.zero
        for ss,eps,ty,_ in non:
            om,a,u=ty
            cc=E(1)if row==0 else E(3+7*eps)if row==6 else FF.m(E(MUL[7][ss[row-1]]),om)
            beta=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(beta,cc)
            ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
        for ss,eps,om,u in sg:
            c=1 if row==0 else 3+7*eps if row==6 else MUL[MUL[7][ss[row-1]]][om]
            uc=MUL[u][c]
            ma.append(c);md.append(uc);na.append(c if 1<=row<=5 else 0);nd.append(MUL[3 if 1<=row<=5 else 2][uc])
        rows.append([ma+na,FF.n(ca)]);rows.append([md+nd,FF.n(cd)])
    rank=0
    for j in range(ns):
        i=next((i for i in range(rank,len(rows))if rows[i][0][j]),None)
        if i is None:continue
        rows[rank],rows[i]=rows[i],rows[rank]
        rr,bb=rows[rank];v=INV[rr[j]];rows[rank]=[[MUL[v][a]for a in rr],FF.m(E(v),bb)]
        rr,bb=rows[rank]
        for i in range(rank+1,len(rows)):
            w=rows[i][0][j]
            if w:
                ar,ab=rows[i];rows[i]=[[ADD[a][NEG[MUL[w][b]]]for a,b in zip(ar,rr)],FF.a(ab,FF.n(FF.m(E(w),bb)))]
        rank+=1
    if rank!=ns:return ("RANK_DEFICIENT",rank,ns)
    def flat(x):
        if isinstance(x,int):return (x%7,x//7)
        return sum((flat(y)for y in x),())
    mat=[]
    for row,rhs in rows[rank:]:
        assert not any(row[:ns]);ts=zip(*(flat(E(x))for x in row[ns:]),flat(rhs))
        mat.extend(tuple(q)for q in ts if any(q))
    mat.append((1,)*ns+((29-len(non))%7,));sol=[]
    # test group residues, allowing all residues if count ≥7 (safe relaxation).
    for cnt in product(*(range(7)if c>=7 else range(1,c+1)for c in caps)):
        if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):
            mn=sum(v if v else 7 for v in cnt)+len(non)
            if mn<=29 and any(c>=7 for c in caps):sol.append(cnt)
    return tuple(sol)

stats=Counter();clstats=Counter();zeropat=Counter();ex={};surv=Counter();survex={};tested=set()
# regenerate low-size6 records (rank5 + one extra) and midpoint projections.
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for(i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
 B=inverse(A)
 if B is None:continue
 cand=[];coords=[];mid=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);r=dot(s,x)
  if r==0:cand.append(s);coords.append(x)
  else:mid.append((s,x,r))
 for i in range(len(cand)):
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)]
  for s0,x0,r0 in M:
   for u0 in(3,4):
    for eps0 in(1,6):
     ff=choices[r0,u0,eps0];FF=E6 if ff==6 else E4;E=FF.embed
     a0sq=MUL[7][ADD[eps0][NEG[MUL[r0][u0]]]];anchor=(E(ROOT[u0]),emb2(sq2[a0sq,0],ff),E(u0));tv=[(s0,x0,eps0,anchor)]
     for s,x,r in M:
      for eps in(1,6):
       for ty in all_types[r0,r,dot(s,x0),u0,eps0,eps]:
        if (s,x,eps,ty)!=tv[0]:tv.append((s,x,eps,ty))
     adj=[0]*len(tv)
     for a,b in combinations(range(len(tv)),2):
      if compat(ff,tv[a][3],tv[b][3],dot(tv[a][0],tv[b][1]),tv[a][2],tv[b][2]):adj[a]|=1<<b;adj[b]|=1<<a
     weights=[(99 if ty[1]==FF.zero else 2)if FF.m(ty[2],ty[2])==E(2)else 1 for s,x,eps,ty in tv]
     stats[len(tv)]+=1
     for mask in maximal_cliques(adj):
      if not mask&1:continue
      chosen=[z for z in range(len(tv))if mask>>z&1];pat=tuple(sum(weights[z]==w for z in chosen)for w in(99,2,1));clstats[pat]+=1
      if pat[0]:
       zeropat[pat]+=1
       if pat not in ex:ex[pat]=(None,r0,u0,eps0,[(tv[z],weights[z])for z in chosen])
       for size in range(1,len(chosen)+1):
        for sub in combinations(chosen,size):
         if not any(weights[z]==99 for z in sub):continue
         recs=sorted((tv[z][0],tv[z][2],tv[z][3],weights[z])for z in sub)
         recs.sort(key=lambda v:(v[1],v[2],v[3],v[0]))
         # Low row permutations and simultaneous row signs do not change moment solvability.
         sr=sorted(tuple(v[0][i]*recs[0][0][i]%7 for v in recs) for i in range(5))
         recs=tuple((tuple(row[j]for row in sr),v[1],v[2],v[3])for j,v in enumerate(recs));key=(ff,recs)
         if key in tested:continue
         tested.add(key);sol=residual_constraints(ff,recs)
         if sol:
          ptn=tuple(sum(r[3]==w for r in recs)for w in(99,2,1));surv[ptn]+=1;survex.setdefault(ptn,(A,cand[i],key,sol))
print('anchor type counts',stats)
print('clique patterns (zero sing,normal sing,nonsing)',clstats)
print('zero-normal patterns',zeropat)
print('distinct aggregate systems tested',len(tested),'surv',surv)
for k,v in survex.items():print('surv example',k,v)

assert len(params)==176 and sum(stats.values())==2160
assert len(tested)==3101 and not surv

check=Counter()
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 B=inverse(A)
 if B is None:continue
 M=[(s,tuple(dot(row,s)for row in B))for s in signs]
 for q,y in M:
  if dot(q,y):continue
  p=[dot(s,x)for s,x in M if dot(s,y)in(1,6)]
  check[(p.count(0),len(p))]+=1
assert check==Counter({(0,6):90})
print('independent low projection check:',check)

```

## Scope and next falsifiable question

The theorem establishes only the stated local condition. Exactly thirty midpoint defects now remain open. A necessary next test is the complete low/high residue block census at l+h=6 and whether every codimension-one mixed branch admits a repeated singular anchor with sufficiently small weighted compatible support. Evidence must be an exact classification, with arbitrary-extension completeness and rigorous repeated-type caps or integrality obstructions. The next executable action is to enumerate the legal size/rank tuples and test their anchor-polynomial degrees.

```
Can every codimension-one mixed residue branch at exactly thirty midpoint valuations be excluded by a weighted singular-anchor compatibility census and pole moment constraints?
```
