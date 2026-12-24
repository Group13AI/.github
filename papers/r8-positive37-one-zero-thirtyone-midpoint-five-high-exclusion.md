# Five-high branch at thirty-one midpoint valuations in algebraic one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Local residue mass and repeated-pair tangent obstructions; not externally peer reviewed.

[Thirty-one midpoint valuation bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md) · [Pole-stable high-sign mass lemma](r8-high-walsh-mass-pole-aggregation-lemma.md).

**Theorem (restricted).** Exactly thirty-one midpoint valuations, five high valuations and no low valuations are impossible in the algebraic one-zero positive R8 branch. This excludes only one size/rank case; no global m≥32 statement.

The only possible five-high Gram rank is5, so choose five independent high references with metric C, diagonal one, off-diagonal alpha,beta=3±theta in F49, theta²=6. Every midpoint projection Z=C^-1 q to the high span has q∈{alpha,beta}^5, n=<Z,Z>. In a hyperbolic normal plane (padding a lower residue rank if necessary) write X=Z+aL+bN and p=ab=(1−n)/2. Defect u!=0 is independent of a,b. High permutation and Frobenius interchange reduce 34 canonical nonsingular high Grams to18; high Gram automorphisms reduce anchor classes, and global defect sign reversal preserves all pair equations and weights. The shared exact code checks these reductions.

## Pole-stable covariance note

For a group with common singular u and high pairing residues, choose exact root t0²=-5 of that residue and exact high pairing reference root c_ref for t0. Exact high-pair subtraction yields
    b_i*(c_i-c_ref)=−t_H/[(t_i+t0)*((9/2)*(c_i+c_ref)+1)].
The bracket and t_i+t0 are units, t_H has positive valuation, so weighted high pairing deviations vanish in residue. Also t_i*b_i=t0*b_i+1/(t_i+t0) has integral correction. Thus full residue column rank of (c,u*c) yields integral group aggregates by a unit minor, for arbitrary pole orders. A single singular pole cannot be integral.

With no low valuation nodes, the exact feature pairing on quadratic forms is alpha*tr(AB)+beta*tr(A)*tr(B), alpha=9/2,beta=−1/2. Exact feature covariance follows from the orthogonal Gram with finite diagonals5+t_i², forcing exact ordinary dimension seven. Invariant inverse contraction is (2/9)*tr(AB)+(1/9)*tr(A)*tr(B), since alpha+7beta=1; all denominators are units. On linear forms it is the ordinary inverse metric. For high-pairing and trace functionals these contractions depend polynomially on the high Gram entries with unit-denominator coefficients. Thus their reduction is valid even if the ordinary residue dimension falls. Applying two high-sign-polynomial feature functionals gives the Walsh mass coefficient as before: within singular groups the weighted deviations from reference high-root products vanish, and integral aggregates reduce to their sign-pattern contribution. This proves the pole-stable extension used below without assuming an integral coordinate basis in a lower residue rank.

## 1. Mass-affine family: nonsingular and all-isotropic singular branches

Apply the pole-stable high-sign mass covariance lemma. For all-nonsingular supports its hypothesis is vacuous. If all singular normal components are isotropic or zero, their high projection is unit (n=1). Exact all34 high Gram census gives unit projection counts and ranks of their (1,q) vectors: 0/0 (22), 1/1 (6), 2/2 (4), 6/6 (2). Within either singular defect sign the corresponding columns are independent; opposite signs separate in paired mass/defect rows. Thus singular aggregates integral and each class containing a singular group has at least two nodes. This excludes singleton singular classes even with arbitrary inter-node pole cancellations, and covariance reduction is valid at lower ordinary residue rank by invariant contraction (unit denominators) from that lemma.

In both situations, B_s total mass over each of32 high-sign classes has affine parity line from 31 fixed Walsh coefficients. At least one absent class among31 nodes fixes the parameter in F49. Every nonzero B class occupied. Any singleton is nonsingular and u²=B^-1−5 (finite roots); each non-singleton occupied class counts ≥2. Define N_B=#nonzero B classes.

Choose a nonisotropic-normal singleton anchor if present: its p0!=0, normalize normal coordinates (1,p0), u0 one of finite square roots; choose one sign by global reversal. For each candidate singleton class with known p,u, g=<Z,Z0>, solve
    P(c)=-2u0*u, p0*a²−(c−g)*a+p=0, b=c−g−p0*a.
All c lie in F49^4 and a,b in F49^8. Even p=0 gives a finite quadratic without dividing by a. Check original equations and build singleton compatibility graph, excluding edges within a class. Its clique bound S implies total≥2*N_B−S. If no such anchor, singleton classes are limited to unit high projections. More efficiently choose entire eligible-class automorphism orbits covering at least 32−N_B classes (or all eligible if fewer). If none selected singleton, total≥32 when threshold met; otherwise an orbit representative is a singleton anchor. The verifier explicitly checks invariance of mass pattern under each Gram automorphism.

Exact all18 orbit masses and anchored singleton graphs give minimum count32 in every high block, zero exceptions. Independent batched graph and direct-pair implementations match the full census exactly. This excludes all-nonsingular supports and all supports whose singular normals are isotropic/zero. It remains to analyze supports with at least one nonisotropic singular type.

## 2. Long repeats incompatible with a nonisotropic singular type

First choose any singular anchor with p0!=0, u0=3 (sign reversal allowed), normal (1,p0). A singular companion u=3 or4 has c∈{1,5} or {2,4}, respectively. Thus p0*a²−(c−g)*a+p=0 gives finite normal geometries in F2401. All277 nonisotropic anchors across18 orbits are saturated exactly (nine unit-projection anchor reps omitted here). Maximal anchored singular clique size/feature-rank counts are (2,2):3066,(3,3):119872,(4,4):19938,(5,5):1694; every such clique has independent feature vectors and at most five types.

Suppose some singular type occurs at least three times. If its normal is nonisotropic, the established repeat-cluster argument gives a nonzero leading split D perpendicular to the high span and anchor. When any noncollinear normal companion exists the full residue rank is seven and its coordinate metric can be taken integral with unit determinant. Comparing to that companion in exact pair equation forces D perpendicular to it unless c=3, u0*u=-1. The two-dimensional normal space then forces a contradiction unless exceptional. If every normal collinear, no lift argument is needed. The finite companion model is: collinear normals with a²=p/p0, b=p0*a and u=P(c) (u0=3), or exceptional c=3,u=2 with the same quadratic in a. All candidate roots in F2401.

Exact graph census across all277 anchors gives maximal clique sizes 2:15689,3:23250,4:1275,5:71,6:34. Apply scalar and five high pole moment equations to every anchored support subset. Group by common u and high pairing roots; require full aggregate column rank before reducing, rank deficiency counted as survivor. Singular mass and defect contributions c*B,u*c*(B+2*n_count), nonsingular b*c,u*b*c, reference high mass three times Gram row sum (scalar 5/5=1 mod7), reference defect zero. Allow all singular counts mod7 with total31 and min possible total≤31, a safe relaxation. All40,802 distinct systems fail, so no nonisotropic singular type occurs≥3 times.

A singular type with nonzero isotropic normal cannot occur≥3 alongside a nonisotropic singular companion: its leading tangent D lies on its own isotropic normal line, and nonisotropic companion normal is not perpendicular to that line. Both singular gives c≠3, contradiction by the same comparison. Presence of such companion ensures actual residue rank seven.

If a repeated≥3 singular anchor has zero normal, any nonzero first split D is in the hyperbolic complement and all nonexceptional companion normals must lie in D^perp. In lower ambient rank all normals already collinear. A nonisotropic singular companion forces that line nonisotropic; fix unit direction and choose its scalar normal a1 with a1²=1−n1. The repeated zero-normal anchor fixes *every* companion u=P(g0) (g0 high projection pairing). Nonexceptional normals are collinear (a²=1−n,b=0); exceptional g0=3 gives u=2, and the fixed nonisotropic singular companion then fixes possible a from P(c1)=-2u*u1 and c1=g1+a1*a, leaving at most two b roots by unit norm. All roots in F49^4. There are15 possible anchor/companion contexts, finite graphs with 96 anchored cliques size3 and9 size2, and39 distinct pole support systems, zero survivors. Thus no long repeat can coexist any nonisotropic singular type.

## 3. Two-repeat tangent and algebraic companion bound

In the remaining case all singular geometric types occur at most twice, and at least one nonisotropic singular anchor exists. Its finite singular-clique census above proves distinct singular features independent, k=number of types≤5. Orthogonality in the 36-dimensional nondegenerate feature pairing gives s_count≥2k: five high and31−s_count nonsingular features are a nondegenerate orthogonal subspace, and the remaining s_count-dimensional nondegenerate complement contains the k-dimensional totally isotropic singular span. Hence s_count≤2k forces equality and every type is repeated exactly twice.

If there are at least two distinct singular types, choose a repeated nonisotropic anchor X0 with normal (1,p0), u0=3. If actual residue rank is below seven, all normals are collinear, so the tangent equation below holds with lambda=0 directly. Otherwise choose integral unit coordinates by lifting a residue unit Gram minor. For its two exact repeated nodes, their exact coordinates cannot coincide: comparison to another midpoint with nonzero t forces equal t, then the pair equation gives t²=-5 and impossible finite weights. Let k0 be minimal positive coordinate valuation of their difference and D its nonzero leading residue. The exact pair comparison with any other midpoint Y shows v(t_i−t_j)≥k0 (unit t_Y and integral bracket). High row differences have extra positive valuation t_H, so D perpendicular to high span. Norm difference makes D perpendicular to anchor. Thus D=(d,−p0*d) in hyperbolic normal coordinates with d!=0. Let tau be leading residue of (t_i−t_j)/pi^k0 (possibly zero). For each distinct companion,
    (2c+1)*d*(b−p0*a) = −u*tau,  u=−P(c)/(2u0).
Hence defining lambda=tau/(2u0*d),
    (2c+1)*(b−p0*a)=lambda*P(c).
A second distinct singular companion has c∈{1,5,2,4} and its finite normal coordinates fix lambda∈F2401 by the displayed identity. It also fixes a second pair constraint for every other midpoint.

Write S=c−g_i (g_i high projection cross with anchor), Dn=b−p0*a, p=ab. Then Dn²=S²−4p0*p. Put T=2c+1. The tangent condition gives necessary polynomial
    Q(c)=T²*(S²−4p0*p)−lambda²*P(c)².
This polynomial cannot vanish identically: if lambda!=0 its evaluation at c=3 is nonzero; otherwise leading coefficient of T²*S² nonzero. For a second singular companion normal (A_j,B_j), define alpha=(A_j+B_j/p0)/2, beta=(A_j−B_j/p0)/2. Its ordinary inner product to a candidate is c_j=g_j+alpha*S+beta*Dn, and P(c_j)=(u_j/u0)*P(c). When T!=0, substitute Dn=lambda*P(c)/T. Multiplying by T² yields
    Num=(g_j+alpha*S)*T+beta*lambda*P(c),
    F=2Num²+2Num*T−T²−(u_j/u0)*P(c)*T².
Compute gcd(Q,F) over F2401. Remove all factors supported on T=0 or P(c)=0 (invalid u=0) or P(c)=±4 (singular u). The remaining degree bounds nonsingular candidate count, because c uniquely determines u,a,b. When c=3 (T=0) possible only lambda=0, test both Dn roots from norm and original companion pair relation; these contribute explicitly at most2. The exact census across49,351 distinct contexts gives maximum22 nonsingular candidates. Therefore with two to four distinct doubled singular types, actual nonsingular count≥31−8=23, impossible.

If five types are doubled, all four companions have same lambda. An integrated exact clique audit (same graph, independent restriction of equal-lambda edges) finds exactly eight tangent-consistent five-type supports. Intersect Q with all four companion F polynomials and test exceptional c=3 against all four. Every one of those eight contexts has zero nonsingular candidates; yet twenty-one actual nonsingular nodes required. This also fails. Thus with a nonisotropic singular normal, the only remaining possibility is a single singular type appearing exactly twice.

## 4. Single nonisotropic singular pair and pole-stable mass

There is only one singular aggregate, integral directly from scalar mass (also by the pole lemma); high sign covariance is therefore exactly the same B_s affine parity line. There are31 total nodes and a repeated geometric pair, so at most30 occupied classes, at least2 absent. Every critical B pattern is finite F49. Choose singular anchor projection index i with p0!=0, u0=3 and normal (1,p0). Its projection class contains at least two nodes irrespective of B_i, and may harmlessly be omitted for further singleton counting. For each other nonzero-B class, a singleton's b=B,u²=B^-1−5, u≠0 nonsingular, and its normal geometries are the finite quadratic candidates determined by this singular anchor exactly as in Section1. Build the singleton graph among those candidates and require pair compatibility with the anchor. If S is its singleton bound, total count≥2+2*N_other−S where N_other counts other nonzero-B classes. Unit coefficient aggregate integrity and invariant covariance justify this even if exact singular weights have high-order poles.

The exact 18 high-orbit reference census tests 1577 critical anchor/pattern systems, with minimum total bound32 in 17 blocks and41 in one block. No exception. This eliminates the final single nonisotropic repeated singular pair case and completes every high-only five-high branch at exactly31 midpoints.


## Exact verification bundle

The following standalone Python verifiers and exact F49^8 C++ multiplication source reproduce the finite computations. The compiled acceleration uses multiplication tensors built from all 64 basis pairs and checks a deterministic random sample against direct field arithmetic; the independent nonsingular verifier constructs every graph edge using Python field operations rather than the batched evaluator. The pure field/polynomial verifiers use only Python standard library. Compile the optional accelerator with `g++ -O3 -shared -fPIC fast_field8.cpp -o fast_field8.so`. The two-repeat polynomial audit has its own isolated namespace, and the integrated five-type test explicitly compares the full maximum-clique subset and restricted tangent graph before evaluating exactly eight supports.

### verify_m31_h5_unit_projection_rank.py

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


def rank(M):
 M=[list(r)for r in M];p=0
 if not M:return 0
 for j in range(len(M[0])):
  i=next((i for i in range(p,len(M))if M[i][j]),None)
  if i is None:continue
  M[p],M[i]=M[i],M[p];v=INV[M[p][j]];M[p]=[MUL[v][x]for x in M[p]]
  for i in range(p+1,len(M)):
   v=M[i][j]
   if v:M[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(M[i],M[p])]
  p+=1
 return p
st=Counter()
for G,ref,M in refs1():
 U=[(1,)+tuple(dot(row[:5],Z[:5])for row in G[:5])for X,Y,Z,n in M if n==1]
 st[len(U),rank(U)]+=1
assert st==Counter({(0,0):22,(1,1):6,(2,2):4,(6,6):2})
print(st)
# Invariant trace pairing: alpha=9/2, beta=-1/2, dimension 7.
from fractions import Fraction as F
a,b=F(9,2),F(-1,2);assert a+7*b==1 and 1/a==F(2,9) and -b/(a*(a+7*b))==F(1,9)

```

### verify_m31_h5_long_repeat_nonisotropic.py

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
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]


ZERO=(0,0);ONE=(1,0)
def moment(recs,C):
 sg=list(set((s,u)for s,z,a,b,u in recs if em(u,u)==e49(2)))
 non=[(s,u)for s,z,a,b,u in recs if em(u,u)!=e49(2)];ns=len(sg)
 sums=[dot49(row,[1]*5)for row in C];rows=[]
 for row in range(6):
  ca=e49(1 if row==0 else MUL[3][sums[row-1]]);cd=ZERO
  for s,u in non:
   c=e49(1 if row==0 else s[row-1]);beta=ei(ea(e49(5),em(u,u)));bc=em(beta,c);ca=ea(ca,bc);cd=ea(cd,em(u,bc))
  ma=[];md=[];na=[];nd=[]
  for s,u in sg:
   c=e49(1 if row==0 else s[row-1]);ma.append(c);md.append(em(u,c));na.append(ZERO);nd.append(em(e49(2),em(u,c)))
  rows.extend((ma+na+[en(ca)],md+nd+[en(cd)]))
 rk=0
 for j in range(ns):
  i=next((i for i in range(rk,len(rows))if rows[i][j]!=ZERO),None)
  if i is None:continue
  rows[rk],rows[i]=rows[i],rows[rk];v=ei(rows[rk][j]);rows[rk]=[em(v,x)for x in rows[rk]]
  for i in range(rk+1,len(rows)):
   v=rows[i][j]
   if v!=ZERO:rows[i]=[ea(a,en(em(v,b)))for a,b in zip(rows[i],rows[rk])]
  rk+=1
 if rk<ns:return ('rank',rk,ns)
 mat=[]
 def flat(v):return (v[0]%7,v[0]//7,v[1]%7,v[1]//7)
 for row in rows[rk:]:
  assert all(x==ZERO for x in row[:ns])
  mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:]))if any(q))
 mat.append((1,)*ns+((31-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>31:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
stats=Counter();clstats=Counter();surv=Counter();examples={};tested=set()
for k,(M,anchors)in enumerate(records):
 base=M[0][1];q0=M[0][0];D=[[0]*5 for _ in range(5)]
 for j in range(5):
  ss=list(q0);ss[j]=45 if ss[j]==10 else 10
  z=next(v[1]for v in M if v[0]==tuple(ss));v=INV[ADD[ss[j]][NEG[q0[j]]]]
  for i in range(5):D[i][j]=MUL[v][ADD[z[i]][NEG[base[i]]]]
 C0=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(D)]
 for j in range(5):
  i=next(i for i in range(j,5)if C0[i][j]);C0[i],C0[j]=C0[j],C0[i];v=INV[C0[j][j]];C0[j]=[MUL[v][x]for x in C0[j]]
  for i in range(5):
   if i!=j:
    v=C0[i][j];C0[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(C0[i],C0[j])]
 C=[row[5:]for row in C0]
 for s0,z0,n0 in anchors:
  p0=MUL[INV[2]][ADD[1][NEG[n0]]]
  if not p0:continue
  anchor=(s0,z0,ONE,e49(p0),e49(3));types=[anchor]
  for s,z,n in M:
   p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot49(s,z0)
   for a in set((ROOT2[MUL[p][INV[p0]]],en(ROOT2[MUL[p][INV[p0]]]))):
    b=em(e49(p0),a);c=ea(e49(h),ea(b,em(e49(p0),a)));u=ep(c)
    if u!=ZERO:types.append((s,z,a,b,u))
   for a in roots(p0,ADD[h][NEG[3]],p):
    b=ea(e49(ADD[3][NEG[h]]),en(em(e49(p0),a)));types.append((s,z,a,b,e49(2)))
  types=list(dict.fromkeys(types));stats[len(types)]+=1;N=len(types);adj=[0]*N
  for i,j in combinations(range(N),2):
   s,x,a,b,u=types[i];t,y,aa,bb,v=types[j]
   c=ea(e49(dot49(s,y)),ea(em(a,bb),em(b,aa)))
   if ep(c)==em(e49(5),em(u,v)):adj[i]|=1<<j;adj[j]|=1<<i
  for mask in maximal_cliques(adj):
   if not mask&1:continue
   rr=[types[i]for i in range(N)if mask>>i&1];clstats[len(rr)]+=1
   for j in range(1,len(rr)+1):
    for sub in combinations(range(len(rr)),j):
     if 0 not in sub:continue
     tt=[rr[i]for i in sub];key=(tuple(tuple(row)for row in C),tuple(sorted((s,u)for s,z,a,b,u in tt)))
     if key in tested:continue
     tested.add(key);v=moment(tt,C)
     if v:surv[len(tt)]+=1;examples.setdefault(len(tt),(C,tt,v))
 print('block',k+1,'cliques',clstats,'tested',len(tested),'survivors',surv,flush=True)
print('candidate counts',stats,'cliques',clstats,'tested',len(tested),'survivors',surv,'examples',examples)

assert len(tested)==40802 and not surv and sum(stats.values())==277

```

### verify_m31_h5_long_repeat_zero_with_nonisotropic.py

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


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);v=E2.m(x,x)
 if v[1]==0:sq2.setdefault(v[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(a,a)==x for a in rr)
 return rr[0]
def P(c):return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.zero)
@lru_cache(None)
def compat(A,B,g):
 a,b,u=A;aa,bb,v=B;c=FF.a(E(g),FF.a(FF.m(a,aa),FF.m(b,bb)))
 return FF.a(P(c),FF.m(E(2),FF.m(u,v)))==FF.zero
def maximal_cliques(adj):
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  z=P|X;i=max((j for j in range(len(adj))if z>>j&1),key=lambda j:(P&adj[j]).bit_count())if z else 0
  m=P&~adj[i]
  while m:
   v=m&-m;j=v.bit_length()-1;m^=v;rec(R|v,P&adj[j],X&adj[j]);P^=v;X|=v
 rec(0,(1<<len(adj))-1,0);return out
def moment(rr,C):
 sg=list(set((s,u)for s,z,(a,b,u)in rr if FF.m(u,u)==E(2)));non=[(s,u)for s,z,(a,b,u)in rr if FF.m(u,u)!=E(2)];ns=len(sg);rows=[]
 sums=[dot49(row,[1]*5)for row in C]
 for row in range(6):
  ca=E(1 if row==0 else MUL[3][sums[row-1]]);cd=FF.zero
  for s,u in non:
   c=E(1 if row==0 else s[row-1]);beta=FF.i(FF.a(E(5),FF.m(u,u)));bc=FF.m(beta,c);ca=FF.a(ca,bc);cd=FF.a(cd,FF.m(u,bc))
  ma=[];md=[];na=[];nd=[]
  for s,u in sg:
   c=E(1 if row==0 else s[row-1]);ma.append(c);md.append(FF.m(u,c));na.append(FF.zero);nd.append(FF.m(E(2),FF.m(u,c)))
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
  assert all(x==FF.zero for x in row[:ns]);mat.extend(tuple(q)for q in zip(*(flat(x)for x in row[ns:]))if any(q))
 mat.append((1,)*ns+((31-len(non))%7,))
 for cnt in product(range(7),repeat=ns):
  if sum(v or 7 for v in cnt)+len(non)>31:continue
  if all((sum(a*b for a,b in zip(r,cnt))-r[-1])%7==0 for r in mat):return cnt
 return ()
stats=Counter();clstats=Counter();surv=Counter();tested=set();examples={}
for M,anchors in records:
 base=M[0][1];q0=M[0][0];D=[[0]*5 for _ in range(5)]
 for j in range(5):
  ss=list(q0);ss[j]=45 if ss[j]==10 else 10;z=next(v[1]for v in M if v[0]==tuple(ss));v=INV[ADD[ss[j]][NEG[q0[j]]]]
  for i in range(5):D[i][j]=MUL[v][ADD[z[i]][NEG[base[i]]]]
 C0=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(D)]
 for j in range(5):
  i=next(i for i in range(j,5)if C0[i][j]);C0[i],C0[j]=C0[j],C0[i];v=INV[C0[j][j]];C0[j]=[MUL[v][x]for x in C0[j]]
  for i in range(5):
   if i!=j:
    v=C0[i][j];C0[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(C0[i],C0[j])]
 C=[row[5:]for row in C0]
 for s0,z0,n0 in anchors:
  if n0!=1:continue
  anchor=(s0,z0,(FF.zero,FF.zero,E(3)))
  for s1,z1,n1 in M:
   if n1==1:continue
   u1=P(E(dot49(s1,z0)))
   if FF.m(u1,u1)!=E(2):continue
   a1=sqrt4(E(ADD[1][NEG[n1]]));comp=(s1,z1,(a1,FF.zero,u1));tv=[anchor,comp]
   for s,z,n in M:
    g0=dot49(s,z0);u=P(E(g0))
    if u==FF.zero:continue
    C0=E(ADD[1][NEG[n]])
    if g0!=3:
     a=sqrt4(C0)
     for v in set((a,FF.n(a))):tv.append((s,z,(v,FF.zero,u)))
    else:
     # exceptional normal arbitrary but c1 gives a via pair to fixed nonisotropic singular companion.
     g1=dot49(s,z1)
     # c²+c−1/2+u*u1=0 -> discr =1−4*(−1/2+u*u1)
     disc=FF.a(E(3),FF.n(FF.m(E(4),FF.m(u,u1))))
     root=sqrt4(disc)
     for c in set(FF.m(FF.a(E(6),v),E(INV[2]))for v in (root,FF.n(root))):
      assert FF.a(P(c),FF.m(E(2),FF.m(u,u1)))==FF.zero
      a=FF.m(FF.a(c,FF.n(E(g1))),FF.i(a1));b=sqrt4(FF.a(C0,FF.n(FF.m(a,a))))
      for v in set((b,FF.n(b))):tv.append((s,z,(a,v,u)))
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot49(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   for mask in maximal_cliques(adj):
    if mask&3!=3:continue
    rr=[tv[i]for i in range(len(tv))if mask>>i&1];clstats[len(rr)]+=1
    for j in range(2,len(rr)+1):
     for sub in combinations(range(len(rr)),j):
      if 0 not in sub or 1 not in sub:continue
      ss=[rr[i]for i in sub];key=(tuple(tuple(row)for row in C),tuple(sorted((s,u)for s,z,(a,b,u)in ss)))
      if key in tested:continue
      tested.add(key);v=moment(ss,C)
      if v:surv[len(ss)]+=1;examples.setdefault(len(ss),(C,ss,v))
print('candidate counts',stats,'cliques',clstats,'tested',len(tested),'survivors',surv,'examples',examples)

assert sum(stats.values())==15 and len(tested)==39 and not surv

```

### verify_m31_h5_tangent_multigcd.py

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
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]

# Keep polynomial namespace isolated from geometry loop variables.
poly_src='from functools import lru_cache\n# Exact polynomial arithmetic in F2401, elements pairs over F49.\nZERO=(0,0);ONE=(1,0)\ndef tr(a):\n a=list(a)\n while a and a[-1]==ZERO:a.pop()\n return a\ndef pa(a,b):\n c=[ZERO]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ea(c[i],x)\n return tr(c)\ndef pm(a,b):\n if not a or not b:return []\n c=[ZERO]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ea(c[i+j],em(x,y))\n return tr(c)\ndef ps(a,s):return tr([em(x,s)for x in a])\ndef pd(a,b):\n a=tr(a);q=[ZERO]*max(0,len(a)-len(b)+1);v=ei(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=em(a[-1],v);q[k]=t\n  for j,x in enumerate(b):a[k+j]=ea(a[k+j],en(em(t,x)))\n  a=tr(a)\n return tr(q),a\ndef gcd(a,b):\n while b:a,b=b,pd(a,b)[1]\n return ps(a,ei(a[-1]))if a else []\nP=[e49(6),e49(2),e49(2)];T=[ONE,e49(2)]\nbad=pm(T,pm(P,pm(pa(P,[e49(4)]),pa(P,[e49(3)]))))\n@lru_cache(None)\ndef ub(p0,lam,alpha,beta,ratio,p,gi,gj):\n S=[e49(NEG[gi]),ONE]\n Q=pa(pm(pm(T,T),pa(pm(S,S),[e49(NEG[MUL[4][MUL[p0][p]]])])),ps(pm(P,P),en(em(lam,lam))))\n assert Q\n Num=pa(pm(pa([e49(gj)],ps(S,alpha)),T),ps(P,em(beta,lam)))\n F=pa(pa(ps(pm(Num,Num),e49(2)),ps(pm(Num,T),e49(2))),ps(pm(T,T),e49(6)))\n F=pa(F,ps(pm(P,pm(T,T)),en(e49(ratio))))\n G=gcd(Q,F)\n while len(G)>1:\n  d=gcd(G,bad)\n  if len(d)<=1:break\n  G,r=pd(G,d);assert not r\n count=max(0,len(G)-1)\n # Exceptional c=3 is possible only lambda=0, and u=2 nonsingular.\n if lam==ZERO:\n  sg=e49(ADD[3][NEG[gi]]);disc=ADD[MUL[ADD[3][NEG[gi]]][ADD[3][NEG[gi]]]][NEG[MUL[4][MUL[p0][p]]]]\n  for z in set((ROOT2[disc],en(ROOT2[disc]))):\n   cj=ea(e49(gj),ea(em(alpha,sg),em(beta,z)))\n   if ep(cj)==e49(MUL[ratio][2]):count+=1\n return count\n\ndef ubmulti(p0,lam,companions,p,gi,gs):\n S=[e49(NEG[gi]),ONE]\n Q=pa(pm(pm(T,T),pa(pm(S,S),[e49(NEG[MUL[4][MUL[p0][p]]])])),ps(pm(P,P),en(em(lam,lam))))\n assert Q\n G=Q\n for (alpha,beta,ratio),gj in zip(companions,gs):\n  Num=pa(pm(pa([e49(gj)],ps(S,alpha)),T),ps(P,em(beta,lam)))\n  F=pa(pa(ps(pm(Num,Num),e49(2)),ps(pm(Num,T),e49(2))),ps(pm(T,T),e49(6)))\n  F=pa(F,ps(pm(P,pm(T,T)),en(e49(ratio))))\n  G=gcd(G,F)\n while len(G)>1:\n  h=gcd(G,bad)\n  if len(h)<=1:break\n  G,r=pd(G,h);assert not r\n count=max(0,len(G)-1)\n if lam==ZERO:\n  sg=e49(ADD[3][NEG[gi]]);disc=ADD[MUL[ADD[3][NEG[gi]]][ADD[3][NEG[gi]]]][NEG[MUL[4][MUL[p0][p]]]]\n  for z in set((ROOT2[disc],en(ROOT2[disc]))):\n   if all(ep(ea(e49(gj),ea(em(alpha,sg),em(beta,z))))==e49(MUL[ratio][2])for (alpha,beta,ratio),gj in zip(companions,gs)):count+=1\n return count\n'
poly_ns=globals().copy();exec(poly_src,poly_ns);ubmulti=poly_ns['ubmulti'];multi=Counter()
stats=Counter();clstats=Counter();lambdas=Counter();recstats=Counter();zero_anchor=0;consistent=Counter()
for k,(M,anchors)in enumerate(records):
 for s0,z0,n0 in anchors:
  p0=MUL[INV[2]][ADD[1][NEG[n0]]]
  if not p0:zero_anchor+=1;continue
  u0=3;anchor=(s0,z0,e49(1),e49(p0),u0);types=[anchor];lm=set();lmap={}
  for s,z,n in M:
   p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot49(s,z0)
   for u,cl in ((3,(1,5)),(4,(2,4))):
    for c in cl:
     for a in roots(p0,ADD[h][NEG[c]],p):
      b=ea(e49(ADD[c][NEG[h]]),en(em(e49(p0),a)))
      assert em(a,b)==e49(p)
      t=(s,z,a,b,u)
      if t!=anchor:
       types.append(t)
       # lambda=(9c+1)*(b−p0*a)/P(c)
       lam=em(em(e49(ADD[MUL[2][c]][1]),ea(b,en(em(e49(p0),a)))),ei(ep(e49(c))));lm.add(lam);lmap[t]=lam
  types=list(dict.fromkeys(types));stats[len(types)]+=1;lambdas[len(lm)]+=1;N=len(types);adj=[0]*N
  for i,j in combinations(range(N),2):
   s,x,a,b,u=types[i];t,y,aa,bb,v=types[j]
   c=ea(e49(dot49(s,y)),ea(em(a,bb),em(b,aa)))
   if ep(c)==e49(MUL[5][MUL[u][v]]):adj[i]|=1<<j;adj[j]|=1<<i
  org=maximal_cliques(adj);restrict=adj[:]
  for i,j in combinations(range(1,N),2):
   if lmap[types[i]]!=lmap[types[j]]:restrict[i]&=~(1<<j);restrict[j]&=~(1<<i)
  p1={mask for mask in org if mask&1 and mask.bit_count()==5 and len(set(lmap[types[i]]for i in range(1,N)if mask>>i&1))==1}
  p2={mask for mask in maximal_cliques(restrict)if mask&1 and mask.bit_count()==5}
  assert p1==p2,(k,s0,len(p1),len(p2))
  for mask in p1:
   rrr=[types[j]for j in range(1,N)if mask>>j&1];lam0=lmap[rrr[0]];comp=[]
   for ss,zz,aa,bb,uu in rrr:
    al=em(e49(INV[2]),ea(aa,em(bb,e49(INV[p0]))));be=em(e49(INV[2]),ea(aa,en(em(bb,e49(INV[p0])))))
    comp.append((al,be,MUL[uu][INV[3]]))
   total=sum(ubmulti(p0,lam0,comp,MUL[INV[2]][ADD[1][NEG[nn]]],dot49(ss,z0),[dot49(ss,zz)for tt,zz,aa,bb,uu in rrr])for ss,xx,nn in M)
   multi[total]+=1
  for mask in org:
   if not mask&1:continue
   rr=[types[i]for i in range(N)if mask>>i&1];m=len(rr);r=rank([feats(t)for t in rr]);clstats[m,r]+=1
   cc=Counter(lmap[t]for t in rr if t!=anchor)
   consistent[max(cc.values(),default=0)+1]+=1
 if k%3==0:print('record',k+1,'cliques',clstats,'lambda counts',lambdas,flush=True)
print('candidate counts',stats,'lambda counts',lambdas,'clique ranks',clstats,'zero/nonisotropic omitted anchors',zero_anchor,'tangent consistent subsets',consistent)

print("integrated audited five-type bounds",multi)
assert sum(multi.values())==consistent[5] and max(multi,default=0)<21

assert clstats==Counter({(3,3):119872,(4,4):19938,(2,2):3066,(5,5):1694}) and multi==Counter({0:8})

```

### verify_m31_h5_two_singular_tangent_gcd.py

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
 s,z,a,b,u=t;Y=[e49(v)for v in z]+[a,b]
 return [em(Y[i],Y[j])for i in range(7)for j in range(i,7)]+Y+[e49(u)]


poly_ns=globals().copy();exec('from functools import lru_cache\n# Exact polynomial arithmetic in F2401, elements pairs over F49.\nZERO=(0,0);ONE=(1,0)\ndef tr(a):\n a=list(a)\n while a and a[-1]==ZERO:a.pop()\n return a\ndef pa(a,b):\n c=[ZERO]*max(len(a),len(b))\n for i,x in enumerate(a):c[i]=x\n for i,x in enumerate(b):c[i]=ea(c[i],x)\n return tr(c)\ndef pm(a,b):\n if not a or not b:return []\n c=[ZERO]*(len(a)+len(b)-1)\n for i,x in enumerate(a):\n  for j,y in enumerate(b):c[i+j]=ea(c[i+j],em(x,y))\n return tr(c)\ndef ps(a,s):return tr([em(x,s)for x in a])\ndef pd(a,b):\n a=tr(a);q=[ZERO]*max(0,len(a)-len(b)+1);v=ei(b[-1])\n while len(a)>=len(b):\n  k=len(a)-len(b);t=em(a[-1],v);q[k]=t\n  for j,x in enumerate(b):a[k+j]=ea(a[k+j],en(em(t,x)))\n  a=tr(a)\n return tr(q),a\ndef gcd(a,b):\n while b:a,b=b,pd(a,b)[1]\n return ps(a,ei(a[-1]))if a else []\nP=[e49(6),e49(2),e49(2)];T=[ONE,e49(2)]\nbad=pm(T,pm(P,pm(pa(P,[e49(4)]),pa(P,[e49(3)]))))\n@lru_cache(None)\ndef ub(p0,lam,alpha,beta,ratio,p,gi,gj):\n S=[e49(NEG[gi]),ONE]\n Q=pa(pm(pm(T,T),pa(pm(S,S),[e49(NEG[MUL[4][MUL[p0][p]]])])),ps(pm(P,P),en(em(lam,lam))))\n assert Q\n Num=pa(pm(pa([e49(gj)],ps(S,alpha)),T),ps(P,em(beta,lam)))\n F=pa(pa(ps(pm(Num,Num),e49(2)),ps(pm(Num,T),e49(2))),ps(pm(T,T),e49(6)))\n F=pa(F,ps(pm(P,pm(T,T)),en(e49(ratio))))\n G=gcd(Q,F)\n while len(G)>1:\n  d=gcd(G,bad)\n  if len(d)<=1:break\n  G,r=pd(G,d);assert not r\n count=max(0,len(G)-1)\n # Exceptional c=3 is possible only lambda=0, and u=2 nonsingular.\n if lam==ZERO:\n  sg=e49(ADD[3][NEG[gi]]);disc=ADD[MUL[ADD[3][NEG[gi]]][ADD[3][NEG[gi]]]][NEG[MUL[4][MUL[p0][p]]]]\n  for z in set((ROOT2[disc],en(ROOT2[disc]))):\n   cj=ea(e49(gj),ea(em(alpha,sg),em(beta,z)))\n   if ep(cj)==e49(MUL[ratio][2]):count+=1\n return count\n',poly_ns);ub=poly_ns["ub"];ZERO=(0,0);ONE=(1,0)
stats=Counter();paircounts=Counter();examples={}
for k,(M,anchors)in enumerate(records):
 for s0,z0,n0 in anchors:
  p0=MUL[INV[2]][ADD[1][NEG[n0]]]
  if not p0:continue
  context=set()
  for s,z,n in M:
   p=MUL[INV[2]][ADD[1][NEG[n]]];h=dot49(s,z0)
   for u,cl in ((3,(1,5)),(4,(2,4))):
    for c in cl:
     for a in roots(p0,ADD[h][NEG[c]],p):
      b=ea(e49(ADD[c][NEG[h]]),en(em(e49(p0),a)))
      if (s,a,b,u)==(s0,ONE,e49(p0),3):continue
      lam=em(em(e49(ADD[MUL[2][c]][1]),ea(b,en(em(e49(p0),a)))),ei(ep(e49(c))))
      ratio=MUL[u][INV[3]]
      alpha=em(e49(INV[2]),ea(a,em(b,e49(INV[p0]))))
      beta=em(e49(INV[2]),ea(a,en(em(b,e49(INV[p0])))))
      # candidate projection profile; sort to dedup reference automorphisms
      prof=tuple(sorted((MUL[INV[2]][ADD[1][NEG[n2]]],dot49(s2,z0),dot49(s2,z))for s2,z2,n2 in M))
      context.add((p0,lam,alpha,beta,ratio,prof))
  for p0,lam,alpha,beta,ratio,prof in context:
   total=sum(ub(p0,lam,alpha,beta,ratio,p,gi,gj)for p,gi,gj in prof)
   stats[total]+=1
   if total>=21:examples.setdefault(total,(p0,lam,alpha,beta,ratio,prof))
  paircounts[len(context)]+=1
 print('record',k+1,'max possible nonsing candidate count',max(stats,default=0),'cache',ub.cache_info(),flush=True)
print('nonsing candidate bound stats',stats,'contexts',sum(k*v for k,v in paircounts.items()),'examples>=21',examples)

assert max(stats,default=0)<=22

```

### verify_m31_h5_nonsingular.py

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
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in(0,1))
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

# m31 conditional high-only nonsingular branch: 31 mids plus five high refs.
# Low projector in refs1 contributes zero to all high Walsh functionals;
# recompute direct_mass with the actual ref list omitting low L.
D4=next((a,b)for a in (E2.zero,E2.one)for b in ((j,0)for j in range(1,49))if E4.p((a,b),(E4.size-1)//2)==E4.n(E4.one))
E8=Ext(E4,[E4.n(D4),E4.zero,E4.one]);F8=E8

import ctypes
lib=ctypes.CDLL('./fast_field8.so')
lib.init8.argtypes=[ctypes.c_char_p];lib.mul8.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p];lib.graph8.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p]
@lru_cache(None)
def flat(x):
 if isinstance(x,int):return bytes([x])
 return b''.join(flat(y)for y in x)
@lru_cache(None)
def unflat(x):
 return tuple(tuple(tuple(x[i*4+j*2+k]for k in range(2))for j in range(2))for i in range(2))
oldmul=F8.m;basis=[unflat(bytes(int(i==j)for i in range(8)))for j in range(8)]
lib.init8(b''.join(flat(oldmul(a,b))for a in basis for b in basis))
def fm(a,b):
 out=ctypes.create_string_buffer(8);lib.mul8(flat(a),flat(b),out);return unflat(out.raw)
for a in basis:
 for b in basis:assert fm(a,b)==oldmul(a,b)
for _ in range(1000):
 a=F8.rand();b=F8.rand();assert fm(a,b)==oldmul(a,b)
F8.m=fm;F8.i=lru_cache(None)(F8.i)

old4=E4.m
def fast4(a,b):
 z=fm((a,E4.zero),(b,E4.zero));assert z[1]==E4.zero;return z[0]
for _ in range(200):
 a=E4.rand();b=E4.rand();assert fast4(a,b)==old4(a,b)
E4.m=fast4;E4.i=lru_cache(None)(E4.i)
print('exact field accelerator validated',flush=True)
def e8(x):return F8.embed(x)
def em4(x):return(x,E4.zero)
def em2(x):return em4((x,E2.zero))

qod=E4.size-1;ss=0
while qod%2==0:qod//=2;ss+=1
@lru_cache(None)
def ts(x):
 if x==E4.zero:return x
 assert E4.p(x,(E4.size-1)//2)==E4.one
 c=E4.p(D4,qod);r=E4.p(x,(qod+1)//2);t=E4.p(x,qod);m=ss
 while t!=E4.one:
  i=1;z=E4.m(t,t)
  while z!=E4.one:z=E4.m(z,z);i+=1
  assert i<m
  b=E4.p(c,1<<(m-i-1));r=E4.m(r,b);c=E4.m(b,b);t=E4.m(t,c);m=i
 assert E4.m(r,r)==x
 return r
@lru_cache(None)
def sqrt8(x):
 assert x[1]==E4.zero
 a=x[0]
 if a==E4.zero:return F8.zero
 if E4.p(a,(E4.size-1)//2)==E4.one:z=(ts(a),E4.zero)
 else:z=(E4.zero,ts(E4.m(a,E4.i(D4))))
 assert F8.m(z,z)==x
 return z
@lru_cache(None)
def us(b):
 if not b:return ()
 x=ADD[INV[b]][NEG[5]]
 if not x:return ()
 return tuple(set((em2(sq2[x]),F8.n(em2(sq2[x])))))
def qa(a,b,c):
 assert a!=F8.zero
 d=F8.a(F8.m(b,b),F8.n(F8.m(e8(4),F8.m(a,c))));r=sqrt8(d);ii=F8.i(F8.m(e8(2),a))
 out=set(F8.m(F8.a(F8.n(b),v),ii)for v in(r,F8.n(r)))
 assert all(F8.a(F8.a(F8.m(a,F8.m(x,x)),F8.m(b,x)),c)==F8.zero for x in out)
 return out
@lru_cache(None)
def ct(p0,p,g,u0,u):
 out=[]
 for c in qa(e8(2),e8(2),F8.a(e8(6),F8.m(e8(2),F8.m(u0,u)))):
  h=F8.a(c,F8.n(e8(g)))
  for a in qa(e8(p0),F8.n(h),e8(p)):
   b=F8.a(h,F8.n(F8.m(e8(p0),a)))
   assert F8.m(a,b)==e8(p);out.append((a,b,u))
 return tuple(out)
@lru_cache(None)
def good(A,B,g):
 a,b,u=A;aa,bb,v=B;c=F8.a(e8(g),F8.a(F8.m(a,bb),F8.m(b,aa)))
 return F8.a(F8.a(F8.m(e8(2),F8.m(c,c)),F8.a(F8.m(e8(2),c),e8(6))),F8.m(e8(2),F8.m(u,v)))==F8.zero
stats=Counter();bounds=Counter();ex={}
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref[:-1]);assert (d,v)==direct_mass(G,ref)
 crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));GH=[row[:5]for row in G[:5]];record=[]
 signs=list(product((10,45),repeat=5));index={s:i for i,s in enumerate(signs)}
 autos=[p for p in permutations(range(5))if all(GH[p[i]][p[j]]==GH[i][j]for i in range(5)for j in range(5))]
 maps=[[index[tuple(s[p[i]]for i in range(5))]for s in signs]for p in autos]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(z!=0 for z in B)
  if nz>31:record.append(nz);continue
  P=[MUL[INV[2]][ADD[1][NEG[n]]]for U,Y,Z,n in M]
  # No singleton of nonisotropic normal norm -> only unit high projections may be singleton.
  S0=sum(bool(b)and not p and bool(us(b))for b,p in zip(B,P))
  low=2*nz-S0
  # For every possible nonunit-projection singleton anchor, bound singleton count.
  assert all(B[i]==B[j] for mp in maps for i,j in enumerate(mp))
  # Immediate count bound using the number of classes even eligible for singleton.
  S_all=sum(bool(b)and bool(us(b))for b in B)
  if 2*nz-S_all>31:record.append(2*nz-S_all);continue
  elig=set(i for i,b0 in enumerate(B)if b0 and P[i] and us(b0))
  # Cover at least 32-nz eligible classes with full automorphism orbits;
  # test a single representative per orbit. If no covered class is singleton
  # count >=32; otherwise its orbit representative can be taken as anchor.
  choose=[];covered=0
  while elig and covered<32-nz:
   i=min(elig);o={mp[i]for mp in maps};assert o<=elig
   elig-=o;choose.append(i);covered+=len(o)
  if covered>=32-nz:low=32
  for i in choose:
   b0=B[i]
   z0=M[i][2][:5];p0=P[i]
   for u0 in us(b0)[:1]:
    anchor=(i,(e8(1),e8(p0),u0));tv=[anchor]
    for j,b in enumerate(B):
     if not b or j==i:continue
     z=M[j][2][:5];g=dot(z,[dot(row,z0)for row in GH])
     for u in us(b):
      for ty in ct(p0,P[j],g,u0,u):tv.append((j,ty))
    N=len(tv);types=b''.join(flat(a)+flat(b)+flat(u)for j,(a,b,u)in tv)
    gs=bytes(dot(M[i][2][:5],[dot(row,M[j][2][:5])for row in GH])for i,A in tv for j,B0 in tv)
    out=ctypes.create_string_buffer(N*N);lib.graph8(N,types,gs,out);rr=out.raw
    adj=[sum(1<<j for j in range(N)if tv[i][0]!=tv[j][0]and rr[i*N+j])for i in range(N)]
    for ii,jj in list(combinations(range(N),2))[::max(1,N*N//40)]:
     if tv[ii][0]!=tv[jj][0]:assert bool(adj[ii]>>jj&1)==good(tv[ii][1],tv[jj][1],gs[ii*N+jj])
    bins=[]
    for a in sorted(range(len(tv)),key=lambda j:-adj[j].bit_count()):
     for j,m in enumerate(bins):
      if not adj[a]&m:bins[j]|=1<<a;break
     else:bins.append(1<<a)
    assert all(not(adj[a]&m)for m in bins for a in range(len(tv))if m>>a&1)
    S=len(bins);lower=2*nz-S
    if lower<=31:S=maxclique(adj);lower=2*nz-S
    low=min(low,lower);stats[nz,S,lower]+=1
  record.append(low)
  if low<=31:ex.setdefault(low,(G,t,B))
 bounds[min(record)]+=1
 print('high block',k+1,'min lower',min(record),flush=True)
print('bounds',bounds,'singleton stats',stats,'exceptions',ex)

assert bounds==Counter({32:18}) and not ex

```

### verify_m31_h5_nonsingular_independent.py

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
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in(0,1))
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

# m31 conditional high-only nonsingular branch: 31 mids plus five high refs.
# Low projector in refs1 contributes zero to all high Walsh functionals;
# recompute direct_mass with the actual ref list omitting low L.
D4=next((a,b)for a in (E2.zero,E2.one)for b in ((j,0)for j in range(1,49))if E4.p((a,b),(E4.size-1)//2)==E4.n(E4.one))
E8=Ext(E4,[E4.n(D4),E4.zero,E4.one]);F8=E8

import ctypes
lib=ctypes.CDLL('./fast_field8.so')
lib.init8.argtypes=[ctypes.c_char_p];lib.mul8.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p];lib.graph8.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p]
@lru_cache(None)
def flat(x):
 if isinstance(x,int):return bytes([x])
 return b''.join(flat(y)for y in x)
@lru_cache(None)
def unflat(x):
 return tuple(tuple(tuple(x[i*4+j*2+k]for k in range(2))for j in range(2))for i in range(2))
oldmul=F8.m;basis=[unflat(bytes(int(i==j)for i in range(8)))for j in range(8)]
lib.init8(b''.join(flat(oldmul(a,b))for a in basis for b in basis))
def fm(a,b):
 out=ctypes.create_string_buffer(8);lib.mul8(flat(a),flat(b),out);return unflat(out.raw)
for a in basis:
 for b in basis:assert fm(a,b)==oldmul(a,b)
for _ in range(1000):
 a=F8.rand();b=F8.rand();assert fm(a,b)==oldmul(a,b)
F8.m=fm;F8.i=lru_cache(None)(F8.i)

old4=E4.m
def fast4(a,b):
 z=fm((a,E4.zero),(b,E4.zero));assert z[1]==E4.zero;return z[0]
for _ in range(200):
 a=E4.rand();b=E4.rand();assert fast4(a,b)==old4(a,b)
E4.m=fast4;E4.i=lru_cache(None)(E4.i)
print('exact field accelerator validated',flush=True)
def e8(x):return F8.embed(x)
def em4(x):return(x,E4.zero)
def em2(x):return em4((x,E2.zero))

qod=E4.size-1;ss=0
while qod%2==0:qod//=2;ss+=1
@lru_cache(None)
def ts(x):
 if x==E4.zero:return x
 assert E4.p(x,(E4.size-1)//2)==E4.one
 c=E4.p(D4,qod);r=E4.p(x,(qod+1)//2);t=E4.p(x,qod);m=ss
 while t!=E4.one:
  i=1;z=E4.m(t,t)
  while z!=E4.one:z=E4.m(z,z);i+=1
  assert i<m
  b=E4.p(c,1<<(m-i-1));r=E4.m(r,b);c=E4.m(b,b);t=E4.m(t,c);m=i
 assert E4.m(r,r)==x
 return r
@lru_cache(None)
def sqrt8(x):
 assert x[1]==E4.zero
 a=x[0]
 if a==E4.zero:return F8.zero
 if E4.p(a,(E4.size-1)//2)==E4.one:z=(ts(a),E4.zero)
 else:z=(E4.zero,ts(E4.m(a,E4.i(D4))))
 assert F8.m(z,z)==x
 return z
@lru_cache(None)
def us(b):
 if not b:return ()
 x=ADD[INV[b]][NEG[5]]
 if not x:return ()
 return tuple(set((em2(sq2[x]),F8.n(em2(sq2[x])))))
def qa(a,b,c):
 assert a!=F8.zero
 d=F8.a(F8.m(b,b),F8.n(F8.m(e8(4),F8.m(a,c))));r=sqrt8(d);ii=F8.i(F8.m(e8(2),a))
 out=set(F8.m(F8.a(F8.n(b),v),ii)for v in(r,F8.n(r)))
 assert all(F8.a(F8.a(F8.m(a,F8.m(x,x)),F8.m(b,x)),c)==F8.zero for x in out)
 return out
@lru_cache(None)
def ct(p0,p,g,u0,u):
 out=[]
 for c in qa(e8(2),e8(2),F8.a(e8(6),F8.m(e8(2),F8.m(u0,u)))):
  h=F8.a(c,F8.n(e8(g)))
  for a in qa(e8(p0),F8.n(h),e8(p)):
   b=F8.a(h,F8.n(F8.m(e8(p0),a)))
   assert F8.m(a,b)==e8(p);out.append((a,b,u))
 return tuple(out)
@lru_cache(None)
def good(A,B,g):
 a,b,u=A;aa,bb,v=B;c=F8.a(e8(g),F8.a(F8.m(a,bb),F8.m(b,aa)))
 return F8.a(F8.a(F8.m(e8(2),F8.m(c,c)),F8.a(F8.m(e8(2),c),e8(6))),F8.m(e8(2),F8.m(u,v)))==F8.zero
stats=Counter();bounds=Counter();ex={}
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref[:-1]);assert (d,v)==direct_mass(G,ref)
 crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));GH=[row[:5]for row in G[:5]];record=[]
 signs=list(product((10,45),repeat=5));index={s:i for i,s in enumerate(signs)}
 autos=[p for p in permutations(range(5))if all(GH[p[i]][p[j]]==GH[i][j]for i in range(5)for j in range(5))]
 maps=[[index[tuple(s[p[i]]for i in range(5))]for s in signs]for p in autos]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(z!=0 for z in B)
  if nz>31:record.append(nz);continue
  P=[MUL[INV[2]][ADD[1][NEG[n]]]for U,Y,Z,n in M]
  # No singleton of nonisotropic normal norm -> only unit high projections may be singleton.
  S0=sum(bool(b)and not p and bool(us(b))for b,p in zip(B,P))
  low=2*nz-S0
  # For every possible nonunit-projection singleton anchor, bound singleton count.
  assert all(B[i]==B[j] for mp in maps for i,j in enumerate(mp))
  # Immediate count bound using the number of classes even eligible for singleton.
  S_all=sum(bool(b)and bool(us(b))for b in B)
  if 2*nz-S_all>31:record.append(2*nz-S_all);continue
  elig=set(i for i,b0 in enumerate(B)if b0 and P[i] and us(b0))
  # Cover at least 32-nz eligible classes with full automorphism orbits;
  # test a single representative per orbit. If no covered class is singleton
  # count >=32; otherwise its orbit representative can be taken as anchor.
  choose=[];covered=0
  while elig and covered<32-nz:
   i=min(elig);o={mp[i]for mp in maps};assert o<=elig
   elig-=o;choose.append(i);covered+=len(o)
  if covered>=32-nz:low=32
  for i in choose:
   b0=B[i]
   z0=M[i][2][:5];p0=P[i]
   for u0 in us(b0)[:1]:
    anchor=(i,(e8(1),e8(p0),u0));tv=[anchor]
    for j,b in enumerate(B):
     if not b or j==i:continue
     z=M[j][2][:5];g=dot(z,[dot(row,z0)for row in GH])
     for u in us(b):
      for ty in ct(p0,P[j],g,u0,u):tv.append((j,ty))
    adj=[0]*len(tv)
    for a,b in combinations(range(len(tv)),2):
     i0,A=tv[a];j0,B0=tv[b]
     if i0==j0:continue
     z=M[i0][2][:5];w=M[j0][2][:5];g=dot(z,[dot(row,w)for row in GH])
     if good(A,B0,g):adj[a]|=1<<b;adj[b]|=1<<a
    bins=[]
    for a in sorted(range(len(tv)),key=lambda j:-adj[j].bit_count()):
     for j,m in enumerate(bins):
      if not adj[a]&m:bins[j]|=1<<a;break
     else:bins.append(1<<a)
    assert all(not(adj[a]&m)for m in bins for a in range(len(tv))if m>>a&1)
    S=len(bins);lower=2*nz-S
    if lower<=31:S=maxclique(adj);lower=2*nz-S
    low=min(low,lower);stats[nz,S,lower]+=1
  record.append(low)
  if low<=31:ex.setdefault(low,(G,t,B))
 bounds[min(record)]+=1
 print('high block',k+1,'min lower',min(record),flush=True)
print('bounds',bounds,'singleton stats',stats,'exceptions',ex)

assert bounds==Counter({32:18}) and not ex

```

### verify_m31_h5_single_singular_pair_mass.py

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
  sig=min(tuple(C[p[i]][p[j]]if flip==0 else(45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in(0,1))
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

# m31 conditional high-only nonsingular branch: 31 mids plus five high refs.
# Low projector in refs1 contributes zero to all high Walsh functionals;
# recompute direct_mass with the actual ref list omitting low L.
D4=next((a,b)for a in (E2.zero,E2.one)for b in ((j,0)for j in range(1,49))if E4.p((a,b),(E4.size-1)//2)==E4.n(E4.one))
E8=Ext(E4,[E4.n(D4),E4.zero,E4.one]);F8=E8

import ctypes
lib=ctypes.CDLL('./fast_field8.so')
lib.init8.argtypes=[ctypes.c_char_p];lib.mul8.argtypes=[ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p];lib.graph8.argtypes=[ctypes.c_int,ctypes.c_char_p,ctypes.c_char_p,ctypes.c_void_p]
@lru_cache(None)
def flat(x):
 if isinstance(x,int):return bytes([x])
 return b''.join(flat(y)for y in x)
@lru_cache(None)
def unflat(x):
 return tuple(tuple(tuple(x[i*4+j*2+k]for k in range(2))for j in range(2))for i in range(2))
oldmul=F8.m;basis=[unflat(bytes(int(i==j)for i in range(8)))for j in range(8)]
lib.init8(b''.join(flat(oldmul(a,b))for a in basis for b in basis))
def fm(a,b):
 out=ctypes.create_string_buffer(8);lib.mul8(flat(a),flat(b),out);return unflat(out.raw)
for a in basis:
 for b in basis:assert fm(a,b)==oldmul(a,b)
for _ in range(1000):
 a=F8.rand();b=F8.rand();assert fm(a,b)==oldmul(a,b)
F8.m=fm;F8.i=lru_cache(None)(F8.i)

old4=E4.m
def fast4(a,b):
 z=fm((a,E4.zero),(b,E4.zero));assert z[1]==E4.zero;return z[0]
for _ in range(200):
 a=E4.rand();b=E4.rand();assert fast4(a,b)==old4(a,b)
E4.m=fast4;E4.i=lru_cache(None)(E4.i)
print('exact field accelerator validated',flush=True)
def e8(x):return F8.embed(x)
def em4(x):return(x,E4.zero)
def em2(x):return em4((x,E2.zero))

qod=E4.size-1;ss=0
while qod%2==0:qod//=2;ss+=1
@lru_cache(None)
def ts(x):
 if x==E4.zero:return x
 assert E4.p(x,(E4.size-1)//2)==E4.one
 c=E4.p(D4,qod);r=E4.p(x,(qod+1)//2);t=E4.p(x,qod);m=ss
 while t!=E4.one:
  i=1;z=E4.m(t,t)
  while z!=E4.one:z=E4.m(z,z);i+=1
  assert i<m
  b=E4.p(c,1<<(m-i-1));r=E4.m(r,b);c=E4.m(b,b);t=E4.m(t,c);m=i
 assert E4.m(r,r)==x
 return r
@lru_cache(None)
def sqrt8(x):
 assert x[1]==E4.zero
 a=x[0]
 if a==E4.zero:return F8.zero
 if E4.p(a,(E4.size-1)//2)==E4.one:z=(ts(a),E4.zero)
 else:z=(E4.zero,ts(E4.m(a,E4.i(D4))))
 assert F8.m(z,z)==x
 return z
@lru_cache(None)
def us(b):
 if not b:return ()
 x=ADD[INV[b]][NEG[5]]
 if not x:return ()
 return tuple(set((em2(sq2[x]),F8.n(em2(sq2[x])))))
def qa(a,b,c):
 assert a!=F8.zero
 d=F8.a(F8.m(b,b),F8.n(F8.m(e8(4),F8.m(a,c))));r=sqrt8(d);ii=F8.i(F8.m(e8(2),a))
 out=set(F8.m(F8.a(F8.n(b),v),ii)for v in(r,F8.n(r)))
 assert all(F8.a(F8.a(F8.m(a,F8.m(x,x)),F8.m(b,x)),c)==F8.zero for x in out)
 return out
@lru_cache(None)
def ct(p0,p,g,u0,u):
 out=[]
 for c in qa(e8(2),e8(2),F8.a(e8(6),F8.m(e8(2),F8.m(u0,u)))):
  h=F8.a(c,F8.n(e8(g)))
  for a in qa(e8(p0),F8.n(h),e8(p)):
   b=F8.a(h,F8.n(F8.m(e8(p0),a)))
   assert F8.m(a,b)==e8(p);out.append((a,b,u))
 return tuple(out)
@lru_cache(None)
def good(A,B,g):
 a,b,u=A;aa,bb,v=B;c=F8.a(e8(g),F8.a(F8.m(a,bb),F8.m(b,aa)))
 return F8.a(F8.a(F8.m(e8(2),F8.m(c,c)),F8.a(F8.m(e8(2),c),e8(6))),F8.m(e8(2),F8.m(u,v)))==F8.zero

stats=Counter();bounds=Counter();ex={};tested=0
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref[:-1]);crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));GH=[row[:5]for row in G[:5]]
 signs=list(product((10,45),repeat=5));index={s:i for i,s in enumerate(signs)}
 autos=[p for p in permutations(range(5))if all(GH[p[i]][p[j]]==GH[i][j]for i in range(5)for j in range(5))]
 maps=[[index[tuple(s[p[i]]for i in range(5))]for s in signs]for p in autos]
 P=[MUL[INV[2]][ADD[1][NEG[n]]]for U,Y,Z,n in M];anchors=[i for i in range(32)if P[i]and i==min(mp[i]for mp in maps)]
 record=[]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(x!=0 for x in B)
  if nz>30:record.append(nz+1);continue
  for i in anchors:
   p0=P[i];z0=M[i][2][:5];u0=e8(3);anchor=(i,(e8(1),e8(p0),u0));tv=[anchor]
   nz_other=nz-int(B[i]!=0);base=2+2*nz_other
   if base-sum(bool(b)and bool(us(b))for j,b in enumerate(B)if j!=i)>31:record.append(base-sum(bool(b)and bool(us(b))for j,b in enumerate(B)if j!=i));continue
   for j,b in enumerate(B):
    if not b or j==i:continue
    z=M[j][2][:5];g=dot(z,[dot(row,z0)for row in GH])
    for u in us(b):
     if F8.m(u,u)==e8(2):continue
     for ty in ct(p0,P[j],g,u0,u):tv.append((j,ty))
   N=len(tv);types=b''.join(flat(a)+flat(b)+flat(u)for j,(a,b,u)in tv)
   gs=bytes(dot(M[ii][2][:5],[dot(row,M[jj][2][:5])for row in GH])for ii,A in tv for jj,B0 in tv)
   out=ctypes.create_string_buffer(N*N);lib.graph8(N,types,gs,out);rr=out.raw
   adj=[sum(1<<j for j in range(N)if tv[q][0]!=tv[j][0]and rr[q*N+j])for q in range(N)]
   for ii,jj in list(combinations(range(N),2))[::max(1,N*N//40)]:
    if tv[ii][0]!=tv[jj][0]:assert bool(adj[ii]>>jj&1)==good(tv[ii][1],tv[jj][1],gs[ii*N+jj])
   # Anchor already present; color only compatible singleton companions.
   ids=[j for j in range(1,N)if adj[0]>>j&1];bins=[]
   for j in sorted(ids,key=lambda j:-adj[j].bit_count()):
    for q,m in enumerate(bins):
     if not adj[j]&m:bins[q]|=1<<j;break
    else:bins.append(1<<j)
   assert all(not(adj[j]&m)for m in bins for j in ids if m>>j&1)
   S=len(bins);lower=base-S
   if lower<=31:
    sub=[sum(1<<l for l,j in enumerate(ids)if adj[q]>>j&1)for q in ids];S=maxclique(sub);lower=base-S
   stats[nz_other,S,lower]+=1;record.append(lower);tested+=1
   if lower<=31:ex.setdefault(lower,(G,t,i,B))
 bounds[min(record)]+=1;print('block',k+1,'min lower',min(record),'tested',tested,flush=True)
print('bounds',bounds,'stats',stats,'exceptions',ex)

assert bounds==Counter({32:17,41:1}) and tested==1577 and not ex

```

### fast_field8.cpp

```cpp
#include <cstdint>
static uint8_t addtab[49][49],multab[49][49],tc[8][8][8];
extern "C" void init8(const uint8_t* coeff){
 for(int x=0;x<49;x++)for(int y=0;y<49;y++){
  int a=x%7,b=x/7,c=y%7,d=y/7;
  addtab[x][y]=(a+c)%7+7*((b+d)%7);
  multab[x][y]=(a*c+6*b*d)%7+7*((a*d+b*c)%7);
 }
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(int k=0;k<8;k++)tc[i][j][k]=coeff[(i*8+j)*8+k];
}
extern "C" void mul8(const uint8_t*x,const uint8_t*y,uint8_t*z){
 for(int k=0;k<8;k++)z[k]=0;
 for(int i=0;i<8;i++)if(x[i])for(int j=0;j<8;j++)if(y[j]){
  int a=multab[x[i]][y[j]];
  for(int k=0;k<8;k++)if(tc[i][j][k])z[k]=addtab[z[k]][multab[a][tc[i][j][k]]];
 }
}
extern "C" void graph8(int n,const uint8_t*tv,const uint8_t*g,uint8_t*out){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)out[i*n+j]=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
  const uint8_t *a=tv+24*i,*b=a+8,*u=b+8;
  const uint8_t *aa=tv+24*j,*bb=aa+8,*v=bb+8;
  uint8_t c[8],tmp[8],cc[8],uv[8];
  mul8(a,bb,c);mul8(b,aa,tmp);
  for(int k=0;k<8;k++)c[k]=addtab[c[k]][tmp[k]];
  c[0]=addtab[c[0]][g[i*n+j]];
  mul8(c,c,cc);mul8(u,v,uv);
  bool eq=true;
  for(int k=0;k<8;k++){
   uint8_t q=addtab[addtab[addtab[cc[k]][cc[k]]][addtab[c[k]][c[k]]]][addtab[uv[k]][uv[k]]];
   if(k==0)q=addtab[q][6];
   if(q){eq=false;break;}
  }
  if(eq)out[i*n+j]=out[j*n+i]=1;
 }
}

```

## Scope and next falsifiable question

Only the high-only exactly31 midpoint branch is closed. Six other size/rank branches remain and global local lower bound stays31. The adjacent one-low four-high nonsingular problem has 16 high classes, all nonzero fixed mass, and parity constraints on every weighted normal component. A singleton fixes common parity moment vector, and pairwise doubleton elimination may yield a weighted class-count contradiction. Evidence required is exact covariance, complete singleton compatibility, and doubleton polynomial gcd with positive algebra controls.

```
Can the one-low four-high nonsingular branch be excluded by the parity normal-moment weighted singleton and doubleton count bound?
```
