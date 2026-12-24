# Full-rank mixed, seven-high and isotropic one-low branches excluded at twenty-nine midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local repeated-type obstruction and finite-field compatibility/coloring censuses; not externally peer reviewed.

[Collection index](README.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md) · [Twenty-nine-midpoint necessary condition](r8-positive37-one-zero-twentynine-midpoint-valuations.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the signed defects of a hypothetical one-zero positive R8 reduction, suppose exactly twenty-nine defects have valuation e/2. The only size/rank possibilities not excluded by the results below are

    (l,h,r_L,r_H)=(6,1,5,1) or (7,0,6,0).

The first is a codimension-one mixed span and the second a low-only rank-six span. This is a necessary local restriction, not a complete twenty-nine-midpoint obstruction. Neither sign balance nor residue-degree parity is assumed. Unrestricted positive rank 37 remains open.

## 1. Local setup and a general repeated-type lifting lemma

Use the established one-zero reduction and preceding papers' notation. There are 36 unit vectors with Gram G of rank at most seven, signed defects rho_i and weights alpha_i=(35+rho_i²)^(-1) summing to one. Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite local extension containing all Gram and required radical entries. Let k be its characteristic-seven residue field. Low, middle and high counts l,m,h correspond to negative, zero and positive valuation of t_i. Scale low nodes by delta_i=1/sqrt(t_i) in the Gram, leaving others unscaled; the resulting matrix is integral and its residue R has rank at most seven. Low pairings have squares 6, low-high pairings vanish, low-middle pairing squares are 6u_i, and high-middle/high-high distinct pairings lie among alpha=(-1+eta)/2,beta=(-1−eta)/2 for eta²=3. Middle residue norm is one and distinct middle pairings obey P(c)=−2u_i u_j where P(c)=2c²+2c−1. Here u_i is the nonzero residue of t_i; singular means u_i²=2, so b_i has negative valuation. The exact mass and defect equations and their Gram rows remain in force.

We first generalize the local repeated-residue obstruction of the preceding twenty-nine-midpoint theorem. Suppose a singular midpoint type (same residue coordinate vector X and same defect residue u) occurs at least three times. Let W denote the span of all chosen low/high reference residue vectors in a nondegenerate coordinate representation of the full residue Gram R (of its actual rank, which may be less than seven). If

    W^perp ∩ X^perp = {0},

such a cluster cannot lift to an exact local solution, provided the actual scaled coordinate representation has an integral metric of unit determinant. The latter holds directly whenever the residue Gram rank is seven, by selecting an invertible principal minor as before. In the applications below requiring this lemma, the residue rank is indeed seven; alternatively when the actual rank equals the residue rank the same construction works in that rank.

To prove the lemma select one reference midpoint in the repeated cluster. If all actual coordinates coincide, all mutual pairings are one and every t_i t_j=−5, forcing t_i=t_0 with t_0²=−5 for at least three indices, impossible for finite weights. Otherwise let k_0>0 be the least coordinate valuation of their nonzero differences. The integral unit metric gives v(G_ij−1)>=2k_0 by the exact unit-norm identity. With t_i=t_0+s_i, the exact midpoint pair relation gives

    t_0(s_i+s_j)+s_i s_j+10(G_ij−1)+(9/2)(G_ij−1)^2=0.

If the least v(s_i) were below 2k_0, reducing all pairs at that order would force a_i+a_j=0 for their leading coefficients (t_0 unit). Three or more indices in odd characteristic force all a_i=0, contradiction. Thus v(t_i−t_j)>=2k_0. For each low row l, subtract the exact low-midpoint Gram equations to get

    (R_li−R_lj)[(9/2)(R_li+R_lj)+delta_l]=−(t_i−t_j).

The bracket reduces to 9c_l, nonzero since low-middle squared pairing is 6u. For each high row h, subtract the exact ordinary divided-kernel equations to obtain

    (G_hi−G_hj)[(9/2)(G_hi+G_hj)+1]=−t_h(t_i−t_j).

Here the bracket reduces to 9c_h+1=±eta, a unit, and v(t_h)>0. Thus every low/high pairing difference has valuation at least 2k_0. Divide an actual minimal coordinate difference by pi^{k_0} and reduce. Its nonzero residue lies in W^perp, and by the norm-difference equation is perpendicular to X. The assumed intersection is zero, contradiction. The argument works at arbitrary ramification and any minimal positive order. Repeated geometry with at least three nodes automatically has common singular defect residue: all their pair products equal 2 from P(1)=3, forcing equality of the u_i. Thus in the stated situations each singular geometry/type has multiplicity at most two, while nonsingular geometries have multiplicity at most one (in the presence of at least three midpoint nodes).

For completeness, a repeated geometry with two occurrences but different signed residues cannot appear together with any third midpoint geometry, since its cross pairing to that third point would force the two residues equal. If the entire midpoint list had just that repeated geometry and size at least three, the pair-product argument already applies. This justifies the multiplicity accounting below even when enumerating geometries before assigning u.

## 2. Candidate sizes

The exact low/high block census from the twenty-seven-midpoint paper gives maxima by rank:

    L=(1, impossible,2,3,5,6,8,10), H=(0,1,2,3,4,6,8,9),

with ranks ordered 0,...,7, and h=9 impossible in presence of a midpoint. Also low and high rank sum is at most seven. A nonzero low vector cannot be perpendicular to a nondegenerate high span of dimension at least six: its perpendicular has dimension at most one and is nondegenerate, while a low coordinate has zero norm and nonzero middle pairings. A high Gram block of rank six or seven necessarily has a nondegenerate coordinate span of that dimension in ambient dimension at most seven (a larger span would be the full nondegenerate seven and rank seven). Using these bounds, for m=29 (l+h=7) the candidate tuples (l,h,r_L,r_H) are exactly

    (0,7,0,6),(0,7,0,7),(1,6,0,5),(2,5,2,5),(3,4,3,4),
    (4,3,4,3),(5,2,4,2),(5,2,5,2),(6,1,5,1),(6,1,6,1),(7,0,6,0).

Here a one-node low block has rank zero but its vector is nonzero in the full representation. Below we exclude all but the two tuples in the theorem.

## 3. Full low/high rank-sum-seven mixed branches

When low and high ranks sum to seven their nondegenerate orthogonal coordinate spans exhaust the entire residue coordinate space. Therefore the repeated-type lemma immediately caps singular types at multiplicity two. We enumerate the compatible midpoint types exactly for the five mixed size cases (2,5,2,5),(3,4,3,4),(4,3,4,3),(5,2,5,2),(6,1,6,1).

The finite parametrization is the same as in the twenty-eight-midpoint mixed-full paper, except we do not assume high size maximal within its rank. Choose theta²=6, eta=2theta, and low basis metric theta A, A a nonsingular F_7 sign matrix, with basis sign switching making its first row positive off-diagonal. High basis metric Q is over F_49=F_7(theta), with diagonal one and off-diagonal alpha=3+theta or beta=3−theta. Enumerate additional low nodes by normalized sign-vector cliques and high nodes by allowed-pairing-vector cliques, as in the block census. A midpoint's low component is y=omega V where V=A^(-1)s for normalized basis signs s and omega²=u, with r=s^T V in F_7. Its high component z=Q^(-1)t has pairings t among alpha,beta and norm n=t^T z in F_49. Require both sets of pairings with the additional low/high nodes. Unit norm is

    u theta r+n=1.

If r=0, n!=1 gives no type; r=0,n=1 would leave u free and must be checked explicitly. Otherwise u=(1−n)/(theta r) and must be nonzero. Both square roots lie in F_2401, represented exactly as the quadratic extension of F_49 by a verified nonsquare. The pair of resulting coordinate types has known residue u. For two such types the ordinary pairing is theta*omega*omega'*s^T V' +t^T z', and compatibility requires P(c)=−2u u'.

The exact census `verify_m29_mixed_full.py` (Appendix below) covers all cases, explicitly finds no r=0,n=1 record, and returns maximum distinct clique sizes bounded by 4,2,3,2,6 respectively (maximal-clique listing). Independently it gives checked proper greedy colorings on every compatibility graph, with at most 10,4,3,3,8 classes respectively. A clique cannot exceed its coloring count. Since each type can occur at most twice by the repeated-type lemma, even the independent coloring bound allows at most 20,8,6,6,16 midpoint nodes, all below twenty-nine. Thus all five branches are impossible. The coloring check is direct: every induced color class is verified to contain no edge, so no reliance on a heuristic's optimality is needed. This also provides an independent upper-bound verification beyond the clique recursion.

## 4. Seven high nodes, rank seven or rank six

First suppose all seven non-midpoint nodes are high and their rank is seven. Enumerate the 1044 unlabeled high basis graphs as in the prior census, retaining 1008 nonsingular matrices. Every midpoint unit coordinate is determined by one of 2^7 allowed high pairing vectors over F_49; its norm is tested by the inverse Gram. The exact verifier `verify_m29_h7_rank7.py` finds at most twelve coordinate choices in any basis (full distribution printed). Even allowing two nodes per choice (the high span is full, so the repeated-type lemma applies), this gives at most 24 midpoints. Excluded.

If the seven high nodes have rank six, choose a unit principal high minor of size six and one high extension. The high span is nondegenerate dimension six. If the full rank were six, the bounds below for finite coordinate multiplicities only improve; in rank seven choose a unit normal H in a finite field extension. Every midpoint projection y to the high span is determined by one of its allowed basis pairing vectors, tested against the extension. Its missing normal component a has a²=1−<y,y>. All projections lie in F_49, all roots a in F_2401, so this exhausts possible residue geometries. For a projection of unit norm only the normal-zero geometry occurs. For other norms the two normal signs are possible. In rank-six ambient space only the unit projections are available, hence the rank-seven candidate list is a safe overestimate. The high rank-six census gives projection counts 0,1,4,6,18 in 134,22,74,44,6 completed high basis configurations respectively.

Define R_ij=−P(c_ij)/2 on two distinct candidate geometries. In any actual midpoint family R_ij=u_i u_j!=0. For an anchor geometry i and any two other distinct geometries j,k, its squared residue U=u_i² is forced by U=R_ij R_ik/R_jk. If fewer than three distinct geometries supplied all 29 nodes, some geometry repeats at least three times, hence is singular and can serve as anchor with U=2. Thus it suffices to enumerate every anchor and every nonzero U obtained by the displayed ratio over candidates, also include U=2. For a vertex j with R_ij!=0 its residue square is R_ij²/U; two non-anchor vertices j,k must obey R_jk U=R_ij R_ik. Construct the corresponding compatibility graph on all possible vertices, with anchor adjacent to them. These conditions use only products, so no choice of square root of U can be missed, even if it lies in a larger field. If assigning a square root creates additional incompatibilities, the graph remains an overestimate and is safe for exclusion.

A nonsingular geometry can occur at most once. A singular geometry with nonzero normal component can occur at most twice, by the repeated-type lemma: the high six-dimensional perpendicular is a nondegenerate line and its pairing with such X is nonzero. A singular geometry with zero normal is conservatively left unbounded. For every enumerated graph, the independently verified proper greedy coloring of its induced finite-weight vertices, weighted by 1 or 2 as above, gives total clique weight at most eight. So any possible 29-node configuration must contain an unbounded type. Re-anchor there with U=2. The exact direct check finds that on every such anchor graph every other neighbor is nonsingular and no pair of neighbors is compatible. There are 56 zero-normal singular anchors (44 with 10 allowed nonsingular neighbors, 12 with 33), and the direct edge check is made for all. Thus the configuration can consist only of repeated copies of one singular zero-normal geometry, with at most one nonsingular companion.

There is no low node, and the seven high weights contribute residue h/5=0 to the scalar mass and zero to scalar defect moment. If no nonsingular companion occurs, the common singular aggregate B has residue zero by mass; the defect sum then gives 29/(2u)!=0, contradiction. If one nonsingular companion of residue w and weight beta=(5+w²)^(-1) occurs, there are 28 identical singular residues u, so the defect pole correction count is zero modulo seven. Scalar mass gives B=−beta; scalar defect gives u B+w beta=0, forcing w=u contrary to nonsingularity. In both cases use the exact identity t_i b_i=t_0 b_i+1/(t_i+t_0) for repeated singular residue u. Thus rank-six seven-high is excluded as well. The standalone script `verify_m29_h7_rank6.py` verifies all stated graph bounds and zero-normal direct neighbor conditions using proper weighted coloring, separately from maximal-clique exploration.

## 5. Five low, two high with low rank four

This rank case is (5,2,4,2). The low and high spans are both nondegenerate of their ranks: if their combined span had dimension seven its Gram would have rank seven, while their perpendicular block Gram has rank six. Thus any midpoint projection onto the low span can be normalized by sqrt(u) to the usual sign-vector geometry in a rank-four residue low basis. The finite exact census of all twelve normalized low rank-four size-five basis/extension records finds **no** allowed normalized midpoint projection at all: every candidate sign vector to the four basis nodes fails the sign pairing with the fifth low node. This exclusion does not require any constraint on projection norm, and remains valid with an additional ambient normal direction. The standalone `verify_m29_l5_rank4.py` checks the count and empty projection lists.

## 6. One low and six high of rank five: hyperbolic normal plane

This branch has low rank zero but its single low vector L is nonzero isotropic (nonzero low-middle pairings). Choose a nondegenerate basis from the high rank-five block. The ambient residue rank must be seven: a nonzero isotropic vector L lies in its perpendicular, which cannot be a nondegenerate space of dimension zero or one. In its nondegenerate two-dimensional perpendicular choose an isotropic N with <L,N>=1, obtainable by shifting any pairing-one vector by a multiple of L. The sixth high node has projection w to the high basis and normal component gamma L, since it pairs zero with L and has unit norm (w has norm one as determined by its high extension Gram). The scalar gamma may be zero or nonzero. Each midpoint is of form X=z+aL+bN, with high projection z determined by its five signs, low-middle pairing b!=0 and u=b²/6. Its norm gives a=(1−n)/(2b), where n=<z,z>.

Repeated singular type multiplicity is at most two by Section 1: the span of low L and high basis has perpendicular exactly the line L, and a midpoint pairs nontrivially with L. Thus the intersection criterion holds, even though this six-dimensional reference span is degenerate.

### Case gamma!=0

The sixth high pairing target c_6 in {alpha,beta} determines d=c_6−<z,w>=gamma b, nonzero. Thus each projection choice and target gives one type for fixed gamma. For types i,j their ordinary pairing is

    c_ij=<z_i,z_j>+(1−n_i)d_j/(2d_i)+(1−n_j)d_i/(2d_j),

independent of gamma. Set Gamma=gamma^4. The defect product relation requires

    Gamma = −2 d_i² d_j² / P(c_ij)

for distinct compatible types (P(c_ij)!=0), since 36=1 in k. A repeated singular type instead requires Gamma=d_i^4/2. Any 29-node configuration has either a pair of distinct types or a repeat, hence one of these finitely many nonzero Gamma candidates in F_49. For a fixed Gamma build the compatibility graph from the exact pair equation; assign a type weight two if d_i^4/Gamma=2 (singular), otherwise one. This uses every possible gamma^4 and bounds all roots of gamma equally. The verifier `verify_m29_l1h6_nonzero_gamma.py` enumerates every rank-five high basis with its one allowed high extension (26 records). Each has 61 nonzero-d types. For every Gamma graph, a directly checked proper coloring weighted by maximum type weight in each color has total at most six. Thus no 29-node configuration exists.

### Case gamma=0

The sixth high node lies in the high five-dimensional span. The number of high projections pairing at alpha/beta to every high node is exactly three for each of the 26 records, independently checked. None has norm one because that would extend the rank-five high block beyond its size-six exact maximum. For each projection z the midpoint coordinates vary in the affine plane z+aL+bN with 2ab=1−n!=0; its scaled feature (linear/quadratic/defect) components are polynomial in a,b of degree at most two (u=b²/6). Restricted to this hyperbola the monomials span at most five (ab is constant), so across at most three projections the feature span is at most 15. Since distinct midpoint features including the defect coordinate have zero off-diagonal pairing with diagonal 5+u_i², 29 nonsingular nodes are impossible. There is at least one singular anchor with u_0²=2, hence u_0=3 or4 in F_7. Its b_0 has square 6u_0, nonzero in F_7, so a square root exists in F_49, and a_0=(1−n_0)/(2b_0). One orientation of b_0 suffices: reflect both normal coordinates a,b, which preserves all high pairings and ordinary middle pairings, flips low pairing signs but preserves their squares, and leaves defect residues fixed. Both u_0 signs and every anchor projection are tested.

For another midpoint with projection z, norm n, and unknown b!=0, its pairing with the anchor is

    c=d+A b+B/b,
    d=<z_0,z>, A=a_0, B=b_0(1−n)/2.

Here u=b²/6, so pair compatibility is P(c)=−2u_0 b²/6. Multiply by b² and write p(b)=A b²+d b+B, obtaining the exact polynomial

    2p(b)^2+2 p(b)b−b²+(u_0/3)b⁴=0.

Its constant 2B² is nonzero, and degree at most four. Across all anchors and three projections only 12 parameter tuples occur. They factor over F_49 into either four linears or two linears and an irreducible quadratic; no higher extension than F_2401 is needed. The verifier `verify_m29_l1h6_zero_gamma.py` exactly factors by exhaustive linear roots and irreducible quadratic checks, verifies reconstruction, enumerates all roots in F_2401 and checks the original pair equation. This covers arbitrary residue extensions. In each of 156 normalized anchors there are twelve compatible candidate types. Their pair graph proper weighted coloring (singular weight two, nonsingular weight one by the repeated-type lemma) has total bound three in every anchor. Thus the gamma-zero case is also impossible.

## 7. Scope and reproduction files

The exact verification is provided in the following standalone Python scripts, with SHA-256 identities and output summaries. Field arithmetic in the finite censuses uses explicit F_7-based tables; graph candidates, Gaussian inverses, clique recursions and independent proper colorings are all exact. The geometric repeat-type lemma is symbolic over the original local field and is not inferred from a finite residue test. The gamma-zero saturation excludes b=0 automatically by its nonzero constant; the gamma-nonzero enumeration includes every possible nonzero gamma^4 whenever there are two distinct types or a repeated singular type (there must be one of these for 29 nodes). No numerical or floating-point tolerance is used.

- `verify_m29_mixed_full.py` SHA-256 `b4dfad979e05d3279398bf7ff3b9b8d6d3e02540cff88cd907a59713eba92f2f`
- `verify_m29_h7_rank7.py` SHA-256 `8d891a2920d7a35e9cf242ae161d97492d58e6634a7965f74e38bcf0d4d8a59c`
- `verify_m29_h7_rank6.py` SHA-256 `a1d1d35f35ed869fdc74d63dfe2ee453c36d9dc45f06a04c6d32c4a035e24c4e`
- `verify_m29_l5_rank4.py` SHA-256 `dc217a91f6534338fafee9aa604d568bfe1d7261e096f7232c23c26522d84615`
- `verify_m29_l1h6_nonzero_gamma.py` SHA-256 `6ca198aca6660c0542f6aa02240765257a91eb449c7f1c2ad5b317a888cb75fa`
- `verify_m29_l1h6_zero_gamma.py` SHA-256 `f7817cd754c1118019b12f77bd8c9b1ea8c3177ab520ff3801832f59b2af8aa3`

### verify_m29_mixed_full.py

```python
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
# GF49 theta^2=6 (and eta=2theta); encode a+7*b.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ALPHA=10;BETA=45

def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
DELTA=next(x for x in range(1,49)if pow49(x,24)==6)
# GF2401 = GF49[zeta]/(zeta²-DELTA), elements tuple.
def e(x):return(x,0)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[DELTA][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);z=em(x,x)
  if z[1]==0 and z[0]not in ROOT:ROOT[z[0]]=x
assert len(ROOT)==49

def inverse(A):
 n=len(A);M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=INV[M[j][j]];M[j]=[MUL[t][x]for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
def dot(s,t):
 x=0
 for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
 return x

def canon(a):
 n=len(a);c=[x.bit_count()for x in a]
 while True:
  v=[(c[i],tuple(sorted(c[j]for j in range(n)if a[i]>>j&1)))for i in range(n)]
  idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x]for x in v]
  if len(set(c0))==len(set(c)):c=c0;break
  c=c0
 groups=[[i for i in range(n)if c[i]==j]for j in sorted(set(c))];best=None
 for blocks in product(*(permutations(g)for g in groups)):
  p=sum(blocks,());z=0
  for i in range(n):
   for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
  if best is None or z<best:best=z
 return tuple(map(len,groups)),best

def graphs(n):
 l=[(0,)]
 for k in range(1,n):
  d={}
  for a in l:
   for s in range(1<<k):
    b=tuple(x|(((s>>i)&1)<<k)for i,x in enumerate(a))+(s,);key=canon(b)
    if key not in d:d[key]=b
  l=list(d.values())
 return l

def low_configs(l,r):
 pairs=[(i,j)for i in range(1,r)for j in range(i+1,r)];signs=[(1,)+s for s in product((1,6),repeat=r-1)]
 out=[]
 for bits in product((1,6),repeat=len(pairs)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for(i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
  B=inverse(A)
  if B is None:continue
  proj=[(s,tuple(dot(row,s)for row in B))for s in signs]
  low=[(s,x)for s,x in proj if dot(s,x)==0]
  for extras in combinations(low,l-r):
   if not all(dot(s,y)in(1,6)for(s,x),(t,y)in combinations(extras,2)):continue
   mids=[(s,x,dot(s,x))for s,x in proj if all(dot(s,y)in(1,6)for _,y in extras)]
   out.append((A,extras,mids))
 return out

def high_configs(h,r):
 signs=list(product((ALPHA,BETA),repeat=r));out=[]
 for g in graphs(r):
  A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(r)]for i in range(r)]
  B=inverse(A)
  if B is None:continue
  proj=[(s,tuple(dot(row,s)for row in B))for s in signs];high=[(s,x)for s,x in proj if dot(s,x)==1]
  for extras in combinations(high,h-r):
   if not all(dot(s,y)in(ALPHA,BETA)for(s,x),(t,y)in combinations(extras,2)):continue
   mids=[(s,x,dot(s,x))for s,x in proj if all(dot(s,y)in(ALPHA,BETA)for _,y in extras)]
   out.append((g,extras,mids))
 return out

def P(c):return ea(ea(em(e(2),em(c,c)),em(e(2),c)),e(6))
def compatible(T,U):
 s,x,r,t,y,n,u,w=T;ss,xx,rr,tt,yy,nn,uu,ww=U
 c=ea(em(e(MUL[7][dot(s,xx)]),em(w,ww)),e(dot(t,yy)))
 return P(c)==e(NEG[MUL[2][MUL[u][uu]]])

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

for l,h,rl,rh in [(2,5,2,5),(3,4,3,4),(4,3,4,3),(5,2,5,2),(6,1,6,1)]:
 L=low_configs(l,rl);H=high_configs(h,rh);stats=Counter();clstats=Counter();examples={};degenerate=Counter();degree=Counter();colors=Counter()
 for A,lo,LP in L:
  for G,hi,HP in H:
   types=[]
   for s,x,r in LP:
    for t,y,n in HP:
     if r==0:
      if n==1:degenerate['free_u']+=1
      continue
     u=MUL[ADD[1][NEG[n]]][INV[MUL[7][r]]]
     if not u:continue
     w=ROOT[u]
     for omega in(w,en(w)):types.append((s,x,r,t,y,n,u,omega))
   stats[len(types)]+=1
   adj=[0]*len(types)
   for i,j in combinations(range(len(types)),2):
    if compatible(types[i],types[j]):adj[i]|=1<<j;adj[j]|=1<<i
   degree[max((x.bit_count()for x in adj),default=0)]+=1
   classes=[]
   for v in sorted(range(len(adj)),key=lambda i:-adj[i].bit_count()):
    for j,c in enumerate(classes):
     if not (adj[v]&c):classes[j]|=1<<v;break
    else:classes.append(1<<v)
   assert all(not any(adj[v]&c for v in range(len(adj)) if c>>v&1) for c in classes)
   colors[len(classes)]+=1
   assert len(classes)<=14
   sg=[MUL[t[6]][t[6]]==2 for t in types]
   for mask in maximal_cliques(adj):
    ss=sum(1 for i in range(len(types))if mask>>i&1 and sg[i]);nn=mask.bit_count()-ss
    clstats[ss,nn]+=1
    if ss and (ss,nn)not in examples:examples[ss,nn]=(A,lo,G,hi,[types[i]for i in range(len(types))if mask>>i&1])
 assert not degenerate
 print((l,h,rl,rh),'basis configs',len(L),len(H),'types',sorted(stats.items()),'degenerate',dict(degenerate),'cliques',sorted(clstats.items()),'coloring bounds',sorted(colors.items()),flush=True)


```

### verify_m29_h7_rank7.py

```python
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
# Encode a+b eta at a+7b, eta²=3.
ADD=[[(x%7+y%7)%7 + 7*((x//7+y//7)%7) for y in range(49)] for x in range(49)]
MUL=[[((x%7)*(y%7)+3*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7) for y in range(49)] for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7) for x in range(49)]
INV=[0]+[next(y for y in range(1,49) if MUL[x][y]==1) for x in range(1,49)]
ALPHA=3+7*4;BETA=3+7*3

# Canonical augmentation up to vertex permutation, not up to sign switching.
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

def graphs_next(l):
    d={};k=len(l[0])
    for a in l:
        for s in range(1<<k):
            b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
            key=canon(b)
            if key not in d:d[key]=b
    return list(d.values())

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=INV[M[j][j]];M[j]=[MUL[t][x] for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):
    x=0
    for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
    return x

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i));b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa)if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))


graphs=[(0,)]
for n in range(1,7):graphs=graphs_next(graphs)
n=7;stats=Counter();maxex=None
signs=list(product((ALPHA,BETA),repeat=n))
for g in graphs:
 A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)]for i in range(n)]
 B=inverse(A)
 if B is None:continue
 cand=[s for s in signs if dot(s,tuple(dot(row,s)for row in B))==1]
 stats[len(cand)]+=1
 if maxex is None or len(cand)>maxex[0]:maxex=(len(cand),g,cand)
assert sum(stats.values())==1008 and max(stats)==12
print('high7 rank7 candidate norm1 projection count distribution',sorted(stats.items()))
print('max',maxex)

```

### verify_m29_h7_rank6.py

```python
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
# Encode a+b eta at a+7b, eta²=3.
ADD=[[(x%7+y%7)%7 + 7*((x//7+y//7)%7) for y in range(49)] for x in range(49)]
MUL=[[((x%7)*(y%7)+3*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7) for y in range(49)] for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7) for x in range(49)]
INV=[0]+[next(y for y in range(1,49) if MUL[x][y]==1) for x in range(1,49)]
ALPHA=3+7*4;BETA=3+7*3

# Canonical augmentation up to vertex permutation, not up to sign switching.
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

def graphs_next(l):
    d={};k=len(l[0])
    for a in l:
        for s in range(1<<k):
            b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
            key=canon(b)
            if key not in d:d[key]=b
    return list(d.values())

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=INV[M[j][j]];M[j]=[MUL[t][x] for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):
    x=0
    for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
    return x

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i));b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa)if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))


# E=F49[zeta]/(zeta²-delta), nonsquare delta. Elements as pairs in F49.
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
print('delta',delta,flush=True)
def ea(x,y):return (ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def e49(x):return(x,0)
def ep(c):return ea(ea(em(e49(2),em(c,c)),em(e49(2),c)),e49(6))
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);y=em(x,x)
  if y[1]==0 and y[0]not in ROOT:ROOT[y[0]]=x
assert len(ROOT)==49
u0=ROOT[2];u0inv=em(u0,e49(INV[2]))
# u0²=2; anchor's opposite sign only global sign flip.
graphs=[(0,)]
for n in range(1,6):graphs=graphs_next(graphs)
n=6;stats=Counter();projstats=Counter();clstats=Counter();examples={};pairprod=Counter();bounds=Counter();zero_checks=Counter()
signs=list(product((ALPHA,BETA),repeat=n))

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

for g in graphs:
 A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)]for i in range(n)]
 B=inverse(A)
 if B is None:continue
 coords=[];cand=[];allcoords=[]
 for s in signs:
  x=tuple(dot(row,s)for row in B);norm=dot(s,x)
  allcoords.append((s,x,norm))
  if norm==1:cand.append(s);coords.append(x)
 for i in range(len(cand)):
  mid=[(s,x,norm)for s,x,norm in allcoords if dot(s,coords[i])in(ALPHA,BETA)]
  projstats[len(mid)]+=1
  types=[]
  for s,x,norm in mid:
   a=ROOT[ADD[1][NEG[norm]]]
   for z in set((a,en(a))):types.append((s,x,z))
  def pair(t,v):return ea(e49(dot(t[0],v[1])),em(t[2],v[2]))
  for a,b in combinations(range(len(types)),2):pairprod[em(e49(3),ep(pair(types[a],types[b])))]+=1
  # All hypotheses with >=3 distinct geometries determined by U=u_anchor².
  # If only two or one geometry and repetitions, anchor must be singular U=2.
  for anchor in range(len(types)):
   ids=[j for j in range(len(types))if j!=anchor and em(e49(3),ep(pair(types[anchor],types[j])))!=(0,0)]
   R={j:em(e49(3),ep(pair(types[anchor],types[j])))for j in ids}
   Us={e49(2)}
   def einv(x):
    a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];return(MUL[a][t],NEG[MUL[b][t]])
   for j,k in combinations(ids,2):
    p=em(e49(3),ep(pair(types[j],types[k])))
    if p!=(0,0):Us.add(em(em(R[j],R[k]),einv(p)))
   for U in Us:
    tv=[anchor]+ids
    u2=[U]+[em(em(R[j],R[j]),einv(U))for j in ids]
    adj=[0]*len(tv)
    for j in range(1,len(tv)):adj[0]|=1<<j;adj[j]|=1
    for i1,j1 in combinations(range(1,len(tv)),2):
     j,k=tv[i1],tv[j1];p=em(e49(3),ep(pair(types[j],types[k])))
     if em(p,U)==em(R[j],R[k]):adj[i1]|=1<<j1;adj[j1]|=1<<i1
    # Independently color the graph induced by all types with finite
    # multiplicity bound; sum max weights per color bounds any clique.
    weights=[(99 if types[j][2]==(0,0)else 2)if u==e49(2)else 1 for j,u in zip(tv,u2)]
    finite=[z for z in range(len(tv))if weights[z]!=99]
    classes=[]
    for z in sorted(finite,key=lambda z:-adj[z].bit_count()):
     for j,c in enumerate(classes):
      if not adj[z]&c:classes[j]|=1<<z;break
     else:classes.append(1<<z)
    assert all(not any(adj[z]&c for z in finite if c>>z&1)for c in classes)
    bound=sum(max(weights[z]for z in finite if c>>z&1)for c in classes)
    bounds[bound]+=1;assert bound<29
    # If anchor is a singular zero-normal coordinate, directly verify all
    # other compatible types are nonsingular and no two coexist.
    if weights[0]==99:
     assert U==e49(2)
     assert all(weights[z]==1 for z in range(1,len(tv)))
     assert not any(adj[a]>>b&1 for a,b in combinations(range(1,len(tv)),2))
     zero_checks[len(tv)-1]+=1
print('high7 rank6 configurations projection counts',sorted(projstats.items()))
print('pair defect product counts:',sorted(pairprod.items()))
print('weighted finite coloring bounds:',sorted(bounds.items()));print('zero-normal singular anchors and nonsing neighbor counts:',sorted(zero_checks.items()))
assert max(bounds)<29 and zero_checks


```

### verify_m29_l5_rank4.py

```python
from itertools import product,combinations,permutations
from collections import Counter,defaultdict
# GF49 theta^2=6 (and eta=2theta); encode a+7*b.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ALPHA=10;BETA=45

def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
DELTA=next(x for x in range(1,49)if pow49(x,24)==6)
# GF2401 = GF49[zeta]/(zeta²-DELTA), elements tuple.
def e(x):return(x,0)
def ea(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def en(x):return(NEG[x[0]],NEG[x[1]])
def em(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[DELTA][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
ROOT={}
for a in range(49):
 for b in range(49):
  x=(a,b);z=em(x,x)
  if z[1]==0 and z[0]not in ROOT:ROOT[z[0]]=x
assert len(ROOT)==49

def inverse(A):
 n=len(A);M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=INV[M[j][j]];M[j]=[MUL[t][x]for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]
def dot(s,t):
 x=0
 for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
 return x

def canon(a):
 n=len(a);c=[x.bit_count()for x in a]
 while True:
  v=[(c[i],tuple(sorted(c[j]for j in range(n)if a[i]>>j&1)))for i in range(n)]
  idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x]for x in v]
  if len(set(c0))==len(set(c)):c=c0;break
  c=c0
 groups=[[i for i in range(n)if c[i]==j]for j in sorted(set(c))];best=None
 for blocks in product(*(permutations(g)for g in groups)):
  p=sum(blocks,());z=0
  for i in range(n):
   for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
  if best is None or z<best:best=z
 return tuple(map(len,groups)),best

def graphs(n):
 l=[(0,)]
 for k in range(1,n):
  d={}
  for a in l:
   for s in range(1<<k):
    b=tuple(x|(((s>>i)&1)<<k)for i,x in enumerate(a))+(s,);key=canon(b)
    if key not in d:d[key]=b
  l=list(d.values())
 return l

def low_configs(l,r):
 pairs=[(i,j)for i in range(1,r)for j in range(i+1,r)];signs=[(1,)+s for s in product((1,6),repeat=r-1)]
 out=[]
 for bits in product((1,6),repeat=len(pairs)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for(i,j),s in zip(pairs,bits):A[i][j]=A[j][i]=s
  B=inverse(A)
  if B is None:continue
  proj=[(s,tuple(dot(row,s)for row in B))for s in signs]
  low=[(s,x)for s,x in proj if dot(s,x)==0]
  for extras in combinations(low,l-r):
   if not all(dot(s,y)in(1,6)for(s,x),(t,y)in combinations(extras,2)):continue
   mids=[(s,x,dot(s,x))for s,x in proj if all(dot(s,y)in(1,6)for _,y in extras)]
   out.append((A,extras,mids))
 return out

def high_configs(h,r):
 signs=list(product((ALPHA,BETA),repeat=r));out=[]
 for g in graphs(r):
  A=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(r)]for i in range(r)]
  B=inverse(A)
  if B is None:continue
  proj=[(s,tuple(dot(row,s)for row in B))for s in signs];high=[(s,x)for s,x in proj if dot(s,x)==1]
  for extras in combinations(high,h-r):
   if not all(dot(s,y)in(ALPHA,BETA)for(s,x),(t,y)in combinations(extras,2)):continue
   mids=[(s,x,dot(s,x))for s,x in proj if all(dot(s,y)in(ALPHA,BETA)for _,y in extras)]
   out.append((g,extras,mids))
 return out

def P(c):return ea(ea(em(e(2),em(c,c)),em(e(2),c)),e(6))
def compatible(T,U):
 s,x,r,t,y,n,u,w=T;ss,xx,rr,tt,yy,nn,uu,ww=U
 c=ea(em(e(MUL[7][dot(s,xx)]),em(w,ww)),e(dot(t,yy)))
 return P(c)==e(NEG[MUL[2][MUL[u][uu]]])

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



L=low_configs(5,4)
assert len(L)==12 and all(not mids for A,lo,mids in L)
print('All 12 rank4 low-size5 basis/extensions have zero normalized midpoint projections.')

```

### verify_m29_l1h6_nonzero_gamma.py

```python
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
# Encode a+b eta at a+7b, eta²=3.
ADD=[[(x%7+y%7)%7 + 7*((x//7+y//7)%7) for y in range(49)] for x in range(49)]
MUL=[[((x%7)*(y%7)+3*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7) for y in range(49)] for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7) for x in range(49)]
INV=[0]+[next(y for y in range(1,49) if MUL[x][y]==1) for x in range(1,49)]
ALPHA=3+7*4;BETA=3+7*3

# Canonical augmentation up to vertex permutation, not up to sign switching.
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

def graphs_next(l):
    d={};k=len(l[0])
    for a in l:
        for s in range(1<<k):
            b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
            key=canon(b)
            if key not in d:d[key]=b
    return list(d.values())

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=INV[M[j][j]];M[j]=[MUL[t][x] for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):
    x=0
    for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
    return x

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i));b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa)if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))


# High rank5 size6, one isotropic low row. Nonzero coefficient gamma of
# high extension along low radical: b=d/gamma, a=(1-n)gamma/(2d).
graphs=[(0,)]
for n in range(1,5):graphs=graphs_next(graphs)
n=5;stats=Counter();bounds=Counter();casecounts=0;deg=Counter();ex={}
signs=list(product((ALPHA,BETA),repeat=n))
for g in graphs:
 Q=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)]for i in range(n)]
 B=inverse(Q)
 if B is None:continue
 proj=[(s,tuple(dot(row,s)for row in B))for s in signs];units=[(s,x)for s,x in proj if dot(s,x)==1]
 for w,z in units:
  types=[]
  for s,y in proj:
   n0=dot(s,y);base=dot(s,z)
   for target in(ALPHA,BETA):
    d=ADD[target][NEG[base]]
    if d:types.append((s,y,n0,d))
  stats[len(types)]+=1;casecounts+=1
  gammas=set();Pmat={}
  for i,(s,y,n0,d)in enumerate(types):
   d2=MUL[d][d];gammas.add(MUL[MUL[d2][d2]][INV[2]])
   for j in range(i):
    ss,yy,nn,dd=types[j]
    c=ADD[ADD[dot(s,yy)][MUL[MUL[ADD[1][NEG[n0]]][dd]][INV[MUL[2][d]]]]][MUL[MUL[ADD[1][NEG[nn]]][d]][INV[MUL[2][dd]]]]
    p=ADD[ADD[MUL[2][MUL[c][c]]][MUL[2][c]]][6]
    if p:
     g0=MUL[NEG[MUL[2][MUL[d2][MUL[dd][dd]]]]][INV[p]]
     Pmat[j,i]=g0;gammas.add(g0)
  for gamma in gammas:
   adj=[0]*len(types)
   for (i,j),g0 in Pmat.items():
    if g0==gamma:adj[i]|=1<<j;adj[j]|=1<<i
   weights=[]
   for s,y,n0,d in types:
    d2=MUL[d][d];weights.append(2 if MUL[MUL[d2][d2]][INV[gamma]]==2 else 1)
   # Independent graph-coloring weighted upper bound.
   classes=[]
   for v in sorted(range(len(adj)),key=lambda i:-adj[i].bit_count()):
    for j,c in enumerate(classes):
     if not adj[v]&c:classes[j]|=1<<v;break
    else:classes.append(1<<v)
   assert all(not any(adj[v]&c for v in range(len(adj))if c>>v&1)for c in classes)
   bound=sum(max(weights[v]for v in range(len(adj))if c>>v&1)for c in classes)
   bounds[bound]+=1
   if bound>=29:
    k,mask=maximum_clique(adj);ex.setdefault((bound,k),(g,w,gamma))
print('high6 basis/extension records',casecounts,'nonzero-gamma types',sorted(stats.items()))
print('weighted coloring bounds',sorted(bounds.items()))
assert casecounts==26 and stats=={61:26} and max(bounds)<=6 and not ex
print('exceptions',ex)

```

### verify_m29_l1h6_zero_gamma.py

```python
from itertools import product,permutations,combinations
from collections import Counter
from functools import lru_cache
# Encode a+b eta at a+7b, eta²=3.
ADD=[[(x%7+y%7)%7 + 7*((x//7+y//7)%7) for y in range(49)] for x in range(49)]
MUL=[[((x%7)*(y%7)+3*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7) for y in range(49)] for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7) for x in range(49)]
INV=[0]+[next(y for y in range(1,49) if MUL[x][y]==1) for x in range(1,49)]
ALPHA=3+7*4;BETA=3+7*3

# Canonical augmentation up to vertex permutation, not up to sign switching.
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

def graphs_next(l):
    d={};k=len(l[0])
    for a in l:
        for s in range(1<<k):
            b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
            key=canon(b)
            if key not in d:d[key]=b
    return list(d.values())

def inverse(A):
    n=len(A);M=[list(row)+[int(i==j) for j in range(n)] for i,row in enumerate(A)]
    for j in range(n):
        i=next((i for i in range(j,n) if M[i][j]),None)
        if i is None:return None
        M[j],M[i]=M[i],M[j]
        t=INV[M[j][j]];M[j]=[MUL[t][x] for x in M[j]]
        for i in range(n):
            if i!=j:
                t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
    return [row[n:] for row in M]

def dot(s,t):
    x=0
    for a,b in zip(s,t):x=ADD[x][MUL[a][b]]
    return x

def maximum_clique(adj):
    @lru_cache(None)
    def rec(mask):
        if not mask:return 0,0
        vs=[i for i in range(len(adj)) if mask>>i&1]
        i=max(vs,key=lambda i:(mask&adj[i]).bit_count())
        a,wa=rec(mask^(1<<i));b,wb=rec(mask&adj[i]);b+=1;wb|=1<<i
        return (a,wa)if a>=b else (b,wb)
    return rec((1<<len(adj))-1)

def independent_clique_check(adj, k, mask):
    witness=[i for i in range(len(adj)) if mask>>i&1]
    assert len(witness)==k
    assert all(adj[i]>>j&1 for i,j in combinations(witness,2))
    assert not any(all(adj[i]>>j&1 for i,j in combinations(group,2))
                   for group in combinations(range(len(adj)),k+1))


# High rank5 size6, one isotropic low row. Nonzero coefficient gamma of
# high extension along low radical: b=d/gamma, a=(1-n)gamma/(2d).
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


ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
delta=next(x for x in range(1,49)if pow49(x,24)==6)
def e(x):return(x,0)
def ea(x,y):return ADD[x[0]][y[0]],ADD[x[1]][y[1]]
def en(x):return NEG[x[0]],NEG[x[1]]
def em(x,y):
 a,b=x;c,d=y
 return ADD[MUL[a][c]][MUL[delta][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]]
def ei(x):
 a,b=x;t=INV[ADD[MUL[a][a]][NEG[MUL[delta][MUL[b][b]]]]];assert t
 return MUL[a][t],NEG[MUL[b][t]]
def ev(f,x):
 y=(0,0)
 for c in reversed(f):y=ea(em(y,x),e(c))
 return y
def ep(c):return ea(ea(em(e(2),em(c,c)),em(e(2),c)),e(6))
@lru_cache(None)
def roots(F):
 fs=factor(F);assert all(len(f)<=3 for f in fs)
 pp=[1]
 for f in fs:pp=pm(pp,f)
 assert pp==ps(F,INV[F[-1]])
 rr=tuple((a,b)for a in range(49)for b in range(49)if ev(F,(a,b))==(0,0))
 assert len(rr)==sum(len(f)-1 for f in set(fs))
 return rr

graphs0=[(0,)]
for n in range(1,5):graphs0=graphs_next(graphs0)
n=5;stats=Counter();bounds=Counter();clstats=Counter();ex={}
signs=list(product((ALPHA,BETA),repeat=n))
for g in graphs0:
 Q=[[1 if i==j else ALPHA if g[i]>>j&1 else BETA for j in range(n)]for i in range(n)]
 B=inverse(Q)
 if B is None:continue
 proj=[(s,tuple(dot(row,s)for row in B))for s in signs];units=[(s,x)for s,x in proj if dot(s,x)==1]
 for w,z in units:
  mid=[(s,x,dot(s,x))for s,x in proj if dot(s,z)in(ALPHA,BETA)]
  assert len(mid)==3 and all(nn!=1 for s,x,nn in mid)
  for s0,x0,n0 in mid:
   for u0 in(3,4):
    b0=ROOT[MUL[6][u0]];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]]
    types=[]
    for s,x,nn in mid:
     d=dot(s,x0);B0=MUL[MUL[b0][ADD[1][NEG[nn]]]][INV[2]];poly=[B0,d,a0]
     F=pa(pa(ps(pm(poly,poly),2),ps([0]+poly,2)),[0,0,6,0,MUL[u0][INV[3]]])
     for b in roots(tuple(F)):
      assert b!=(0,0);a=em(e(MUL[ADD[1][NEG[nn]]][INV[2]]),ei(b));u=em(e(6),em(b,b))
      c=ea(e(d),ea(em(e(a0),b),em(e(b0),a)))
      assert ep(c)==en(em(e(2*u0%7),u))
      types.append((s,x,a,b,u))
    anchor=(s0,x0,e(a0),e(b0),e(u0));assert anchor in types
    stats[len(types)]+=1
    adj=[0]*len(types)
    for i,j in combinations(range(len(types)),2):
     s,x,a,b,u=types[i];ss,xx,aa,bb,uu=types[j]
     c=ea(e(dot(s,xx)),ea(em(a,bb),em(b,aa)))
     if ep(c)==en(em(e(2),em(u,uu))):adj[i]|=1<<j;adj[j]|=1<<i
    weights=[2 if em(t[4],t[4])==e(2)else 1 for t in types]
    classes=[]
    for v in sorted(range(len(adj)),key=lambda i:-adj[i].bit_count()):
     for j,c in enumerate(classes):
      if not adj[v]&c:classes[j]|=1<<v;break
     else:classes.append(1<<v)
    assert all(not any(adj[v]&c for v in range(len(adj))if c>>v&1)for c in classes)
    bound=sum(max(weights[v]for v in range(len(adj))if c>>v&1)for c in classes)
    bounds[bound]+=1
assert stats=={12:156} and bounds=={3:156}
print('zero-gamma anchored midpoint type counts',sorted(stats.items()))
print('weighted coloring bounds',sorted(bounds.items()),'root cache',roots.cache_info())

```

Exact mixed-full output:

```text
(2, 5, 2, 5) basis configs 1 34 types [(104, 2), (120, 4), (124, 6), (128, 22)] degenerate {} cliques [((0, 1), 1728), ((0, 2), 3512), ((0, 4), 176), ((1, 1), 272), ((1, 2), 64), ((2, 0), 208), ((4, 0), 208)] coloring bounds [(2, 9), (3, 6), (4, 7), (5, 10), (10, 2)]
(3, 4, 3, 4) basis configs 2 11 types [(128, 22)] degenerate {} cliques [((0, 1), 1528), ((0, 2), 3904), ((1, 1), 96), ((2, 0), 96)] coloring bounds [(1, 4), (3, 8), (4, 10)]
(4, 3, 4, 3) basis configs 8 4 types [(96, 24), (128, 8)] degenerate {} cliques [((0, 1), 1248), ((0, 2), 2408), ((0, 3), 192)] coloring bounds [(2, 20), (3, 12)]
(5, 2, 5, 2) basis configs 52 2 types [(104, 40), (120, 60), (128, 4)] degenerate {} cliques [((0, 1), 3808), ((0, 2), 17280), ((1, 0), 600), ((1, 1), 2880), ((2, 0), 1920)] coloring bounds [(2, 44), (3, 60)]
(6, 1, 6, 1) basis configs 934 1 types [(104, 2), (112, 840), (116, 30), (124, 30), (128, 32)] degenerate {} cliques [((0, 1), 13688), ((0, 2), 129840), ((1, 1), 60480), ((2, 0), 7416), ((2, 1), 31680), ((3, 1), 1920), ((4, 0), 105600), ((6, 0), 960)] coloring bounds [(2, 42), (3, 180), (4, 300), (5, 2), (6, 50), (7, 278), (8, 82)]
```

Exact high7 rank6 output:

```text
delta 8
high7 rank6 configurations projection counts [(0, 134), (1, 22), (4, 74), (6, 44), (18, 6)]
pair defect product counts: [((0, 0), 110), ((1, 0), 54), ((2, 0), 1832), ((4, 0), 384), ((4, 22), 88), ((4, 23), 88), ((4, 33), 88), ((4, 34), 88), ((5, 0), 240), ((6, 0), 240), ((8, 0), 166), ((11, 0), 296), ((13, 0), 176), ((16, 0), 436), ((17, 0), 44), ((17, 12), 88), ((17, 24), 88), ((17, 32), 88), ((17, 44), 88), ((21, 0), 204), ((26, 0), 44), ((27, 0), 616), ((28, 0), 204), ((33, 0), 44), ((34, 0), 616), ((37, 0), 436), ((38, 0), 44), ((38, 10), 88), ((38, 18), 88), ((38, 38), 88), ((38, 46), 88), ((43, 0), 166), ((46, 0), 296), ((48, 0), 176)]
weighted finite coloring bounds: [(1, 56), (2, 44), (3, 30420), (4, 1544), (5, 476), (7, 8), (8, 776)]
zero-normal singular anchors and nonsing neighbor counts: [(10, 44), (33, 12)]
```

Remaining size/rank cases after these exclusions: `(6,1,5,1)` and `(7,0,6,0)`. The global proved midpoint minimum remains twenty-nine. No unrestricted rank claim is made.
