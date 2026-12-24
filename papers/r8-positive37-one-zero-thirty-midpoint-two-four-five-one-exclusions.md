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
