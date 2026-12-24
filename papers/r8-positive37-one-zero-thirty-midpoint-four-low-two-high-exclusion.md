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
