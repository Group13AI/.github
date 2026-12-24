# The last twenty-seven-midpoint mixed residue case is impossible in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite-field mixed compatibility census and scalar/low-row pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Seventeen-midpoint pole equations](r8-positive37-one-zero-seventeen-midpoint-valuations.md) · [Twenty-seven-midpoint block census](r8-positive37-one-zero-twentyseven-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place above seven, with e=v(7) in integer normalization, at least twenty-eight defects have valuation exactly e/2. The previous exact residue-block census proved the lower bound twenty-seven and, at equality, the sole remaining size/rank case of eight low nodes (rank six), one high node (rank one) and twenty-seven midpoint nodes. Here we exclude that mixed case. No sign-balance hypothesis is used. This does not resolve unrestricted positive rank 37.

## 1. Remaining mixed residue case and its finite parametrization

Use the reduction and prior notation. There are 36 unit nodes, signed defects rho_i, weights alpha_i=(35+rho_i²)^(-1), t_i=rho_i/sqrt(7) and b_i=7alpha_i=(5+t_i²)^(-1). Low, middle and high refer to negative, zero and positive valuations of t_i. The exact identities sum b_i=7, sum t_i b_i=0 and ordinary Gram row equations G b=G diag(t)b=0 hold. Scale low rows/columns of G by delta_i=1/sqrt(t_i), leaving the others unchanged, obtaining an integral scaled matrix whose residue R has rank at most seven over k of characteristic seven. Low block S has diagonal zero and distinct pairing squares 6; low and high are perpendicular; low-middle pairing squares are 6u_i, where u_i!=0 is a midpoint t_i residue. High-middle pairings are (-1±eta)/2, eta²=3, while distinct middle pairings obey P(c)=−2u_i u_j, P(c)=2c²+2c−1. A midpoint is singular if u_i²=2 (its weight b_i has negative valuation), and nonsingular otherwise.

By the preceding census, equality m=27 forces eight low nodes of rank six and one high unit node H. Their orthogonal direct sum spans the entire rank-seven residue coordinate space. Denote their low span by L, a nondegenerate dimension-six space. Fix theta²=6 and choose eta=2theta (a root of 3 in characteristic seven). Every low Gram entry is theta times a value in F_7, and the distinct off-diagonal entries are ±theta. Choose six low basis nodes. Their Gram equals theta A for a nonsingular symmetric matrix A over F_7 with zero diagonal and off-diagonal ±1. Switch the low basis vector signs so the first row off-diagonal entries of A are +1; these switches only replace representatives of unoriented low directions, leaving all square-pairing conditions on middle nodes unchanged. There are 2^10=1024 such matrices; the preceding low block census found 934 invertible. For each, the remaining two low nodes are represented by their normalized basis pairing vectors p,q in {±1}^6 with first coordinate +1. In our basis their coordinates are A^(-1)p and A^(-1)q. They must have zero norm relative to A and pair at ±1, exactly a two-clique in the low extension graph already analyzed. The new finite census enumerates every such unordered two-clique for all normalized bases (including repetitions of isomorphic full low blocks). This covers all possible size-eight rank-six low blocks.

For a midpoint residue coordinate vector X, write X=y+cH with y in L and c the high pairing. Since c=(-1+epsilon eta)/2=3+epsilon theta for epsilon=±1, its low component has norm 1−c²=epsilon theta. Write y=sqrt(u)V. Its normalized low projection V must pair with each of the eight low vectors at ±theta, because their squared pairings with X are 6u. Normalize the square root sign so the first basis sign is +1, and let s in {±1}^6 be its normalized basis pairings after removing the theta factor. Then V=A^(-1)s over F_7. Let r=s^T A^(-1)s=V^T A V. The two additional low pairings require s^T A^(-1)p and s^T A^(-1)q each equal ±1. Its low norm condition is

    u theta r = epsilon theta,

so r!=0 and u=epsilon/r in F_7*. For each allowed V and each epsilon=±1, there are precisely two square roots of this nonzero u, in F_49=F_7(theta). Consequently all possible midpoint residue types are the finite list

    (V,epsilon,u,omega),   u=epsilon/r, omega²=u,
    X=omega V+(3+epsilon theta)H.

All entries lie in F_49, even when the given residue field is a larger extension. The enumeration cannot miss a geometry defined only over a larger field: its normalized projection coordinates were forced into F_7, its u into F_7 and its square roots into F_49. Different types are distinct (the high component fixes epsilon and the normalized low pairing pattern fixes V up to the normalization; omega fixes the orientation). The term "type" includes its signed defect residue.

For two types i,j, compute ordinary pairing in F_49 by

    c_ij=theta*omega_i*omega_j*(s_i^T A^(-1)s_j)+(3+epsilon_i theta)(3+epsilon_j theta).

They can coexist at distinct middle nodes only if P(c_ij)=−2u_i u_j. Connect two distinct types by an edge exactly when this equality holds. Repetition of one type is only possible if P(1)=3=−2u_i², i.e. u_i²=2, so only a singular type may repeat. Thus distinct midpoint types in a proposed full configuration form a clique, and repetitions can occur only at singular vertices. This finite graph is a necessary condition, not by itself a local or real realization.

## 2. Exact mixed compatibility census

The standalone verifier below enumerates every normalized basis matrix and every allowed low two-extension. It computes all midpoint types by the norm equation above, their exact F_49 pairings and their compatibility graph. Field arithmetic encodes a+b theta by a+7b, and multiplication uses theta²=6. We obtain:

- 1080 normalized low basis/two-extension records (some isomorphic low blocks may appear more than once, which does not affect exhaustiveness).
- Every record has exactly eight normalized candidate projections with nonzero r, and exactly 32 midpoint types (eight times two high signs times two orientations).
- Each of the 1080 compatibility graphs is triangle-free, every vertex has a neighbor, and no edge joins a singular to a nonsingular type.
- Each graph contains exactly 8 nonsingular edges and 24 singular edges. Thus across the census, the maximal clique counts are 8640 with (0 singular,2 nonsingular) and 25920 with (2 singular,0 nonsingular). Every singular edge joins two types with the same normalized low projection, opposite high signs and opposite u values.

The triangle and edge checks directly prove the clique restriction; an independent Bron–Kerbosch maximal-clique traversal agrees in all 1080 records. Every singular edge's common projection and opposite signs are checked explicitly. Thus no additional graph search assumption is needed. The census also prints a representative singular edge; it is only a feasible pair of residue geometry/defect types, not a completed one-zero residue configuration or a real design.

Because we need 27 midpoint nodes, a nonsingular maximal clique (at most two nodes, since they cannot repeat) cannot suffice. Every possible midpoint list must consist of one or both types on a singular edge. By the census their normalized low projection is common, with opposite high signs and u residues ±u for u²=2. Label the types plus/minus by their high signs, and let their counts be n_+,n_- with n_++n_-=27 (one may be zero). Write y_+,y_- for their low components. The common normalized projection and opposite u imply

    y_-=a y_+,   a²=−1,

where a is one of the two roots of −1 in F_49 (non-prime-field, with Frobenius a↦−a). The two projected coordinates are nonzero, because their low pairing squares are nonzero. We now show these residue counts violate necessary weighted local identities, independent of how pole orders are arranged.

## 3. Pole aggregates and the exact low-row contradiction

Choose t_0²=−5 with residue u (the plus high-sign type's residue). For every singular node of sign epsilon, the exact identity

    t_i b_i=epsilon t_0 b_i + 1/(t_i+epsilon t_0)

has integral correction (unit denominator). Low nodes have b_i and t_i b_i of positive valuation since their t_i have negative valuation; the high node has b residue 1/5 and t residue zero. From the exact scalar mass and defect identities, the two singular sign scalar aggregates are integral separately: the sum is integral by mass, and the difference times the unit t_0 is integral by the defect equation. Denote their residues B_+,B_-. With 27 midpoint nodes all covered by one or both of these two signs, these are precisely the type aggregates (if one type is absent its aggregate is zero).

Fix any low row j. As in the preceding seventeen-midpoint proof, scale its row equation by delta_j, so all low-column contributions to the residue vanish: the scaled Gram is integral, and the coefficients b_i/delta_i and t_i b_i/delta_i on low nodes have positive valuation. The high column also vanishes because the low-high residue pairing is zero and its coefficient b is integral. Only the middle poles enter the reduced equations. For each type with residue sign v=±u, let R_i=9delta_j G_ji+delta_j and choose R_0²=10/t_j−18epsilon t_0 with the common pairing residue of that type on this low row. Both radicals are units and agree in residue. The exact identity

    b_i(R_i−R_0)/9=−2/[(t_i+epsilon t_0)(R_i+R_0)]

has residue c, where c is the common scaled pairing of this type: R_0 residue is 9c, c²=6v and v²=2, so its residue is −1/(4v c)=c. Therefore the reduced mass contribution of a type of count n and aggregate B is (B+n)c; its reduced defect-weighted contribution is v(B+3n)c, by the exact pole identity (1/(2v²)=1/4=2 in F_7). This cancellation is exact through the local valuation identities; no pole-order bound is assumed.

The low span is nondegenerate of dimension six and y_+!=0, or use the corresponding formal y_+ if that type is absent. As y_-=a y_+, the reduced low-row equations then give

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+−a(B_-+3n_-)=0.

Solving these linear equations yields

    B_+=−2n_+ +a n_-,
    B_-=a^(-1)n_+−2n_-,
    B_++B_-=−2(n_++n_-)+a(n_-−n_+).

The formulas apply equally when one count is zero (its aggregate is then zero; use the formal other type from the singular edge). The scalar mass equation in residue says 1/5+B_++B_-=0, since the sole high node contributes 1/5 and low b residues vanish. Its component in F_7 is necessarily

    1/5−2*27 = 3−54 = 5 !=0 in F_7,

whereas the remaining term is a times an element of F_7, and a²=−1 is nonsquare in F_7. Hence these two components cannot cancel. This is a contradiction for every possible count distribution between the two types. The last twenty-seven-midpoint case is excluded, proving the stated minimum of twenty-eight.

## 4. Exact reproduction and scope

Run the following standalone verifier with Python 3. It performs the entire switched-basis low census for the two low extension nodes and the mixed midpoint compatibility census, then checks the graph results both by direct independent forbidden-triangle/edge-status tests and by maximal clique traversal. No root sampling outside the finite parametrization is needed; the norm and pairings prove every allowable extension-field configuration lies in the enumerated F_49 list. The final scalar residue contradiction is exact and independent of pole orders or signs of singular aggregate residues. The proof is conditional on the one-zero reduction; larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 remain outside its scope.

```python
from itertools import product,combinations
from collections import Counter,defaultdict
from functools import lru_cache
n=6;p=7
pairs=[(i,j) for i in range(1,n) for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
# a+b theta, theta²=6
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
def fv(x):return (x%7,x//7)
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
def P(c):return ADD[ADD[MUL[2][MUL[c][c]]][MUL[2][c]]][6]
def pair_ok(A,B):
 # (s,x,u,c,sqrtu)
 a,x,u,c,t=A;b,y,v,d,w=B
 inner=ADD[MUL[MUL[7][MUL[t][w]]][dot(a,y)]][MUL[c][d]]
 return P(inner)==(-2*u*v)%7

def cliques(adj):
 # all maximal cliques Bron Kerbosch
 out=[]
 def rec(R,P,X):
  if not P and not X:out.append(R);return
  union=P|X;u=max((i for i in range(len(adj))if union>>i&1),key=lambda i:(P&adj[i]).bit_count()) if union else 0
  mask=P&~adj[u]
  while mask:
   vi=mask&-mask;i=vi.bit_length()-1;mask^=vi
   rec(R|vi,P&adj[i],X&adj[i]);P^=vi;X|=vi
 rec(0,(1<<len(adj))-1,0)
 return out
stats=Counter();summary=Counter();forms=Counter();max_types=0;examples={}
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
 for i,j in combinations(range(len(cand)),2):
  if dot(cand[i],coords[j])not in(1,6):continue
  stats['low bases/extensions']+=1
  M=[(s,x,r)for s,x,r in mid if dot(s,coords[i])in(1,6)and dot(s,coords[j])in(1,6)]
  forms[len(M)]+=1
  types=[]
  for s,x,r in M:
   for eps in(1,6):
    u=eps*pow(r,-1,7)%7;c=3+7*eps;root=ROOT[u]
    for t in(root,NEG[root]):types.append((s,x,u,c,t))
  adj=[0]*len(types)
  for ii,jj in combinations(range(len(types)),2):
   if pair_ok(types[ii],types[jj]):adj[ii]|=1<<jj;adj[jj]|=1<<ii
  singular=[t[2]*t[2]%7==2 for t in types]
  # Independent direct check: no triangles; each pair edge has homogeneous
  # singular status. This proves every clique of size >=2 is exactly an edge.
  assert len(M)==8 and len(types)==32
  edges=Counter()
  for ii,jj in combinations(range(len(types)),2):
   if adj[ii]>>jj&1:
    assert not (adj[ii]&adj[jj])  # otherwise a triangle
    assert singular[ii]==singular[jj]
    edges[singular[ii]]+=1
    if singular[ii]:
     stats['singular pair same projection']+=int(types[ii][0]==types[jj][0])
     if types[ii][0]==types[jj][0]:
      assert types[ii][3]!=types[jj][3] and (types[ii][2]+types[jj][2])%7==0
      # Distinct high signs, opposite u, hence low projection ratio squares to -1.
      assert MUL[types[ii][4]][types[ii][4]]==types[ii][2]
      assert MUL[types[jj][4]][types[jj][4]]==types[jj][2]
  assert all(mask for mask in adj)
  assert edges=={False:8,True:24}
  for mask in cliques(adj):
   a=sum(singular[i] for i in range(len(types)) if mask>>i&1);b=mask.bit_count()-a
   summary[a,b]+=1
   assert (a,b) in {(0,2),(2,0)}
  max_types=max(max_types,len(types))
assert stats['low bases/extensions']==1080 and forms=={8:1080} and max_types==32
assert summary=={(0,2):8640,(2,0):25920}
print(stats,'projection counts',forms,'max types',max_types)
print('Maximal clique (singular,nonsingular) distribution:',sorted(summary.items()))
print('Every compatibility graph is triangle-free with no mixed singular/nonsingular edge.')

# Final prime-field scalar contradiction from the exact pole equations.
assert (pow(5,-1,7)-2*27)%7==5

```

Exact output:

```text
Counter({'singular pair same projection': 25920, 'low bases/extensions': 1080}) projection counts Counter({8: 1080}) max types 32
Maximal clique (singular,nonsingular) distribution: [((0, 2), 8640), ((2, 0), 25920)]
Every compatibility graph is triangle-free with no mixed singular/nonsingular edge.
```
