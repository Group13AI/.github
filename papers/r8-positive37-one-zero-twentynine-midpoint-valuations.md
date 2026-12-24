# Repeated singular midpoint residues cannot lift: at least twenty-nine midpoint-valuation defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact arbitrary-valuation lifting obstruction with two algebraic derivations and a finite-field fixture audit; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Twenty-eight-midpoint necessary condition](r8-positive37-one-zero-twentyeight-midpoint-valuations.md) · [The surviving twenty-eight-midpoint residue branch and negative control](r8-positive37-one-zero-twentyeight-midpoint-low8-anchored-residues.md).

**Theorem (restricted).** Suppose a common real number field F contains the 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v of F above seven, with e=v(7) in integer normalization, at least twenty-nine defects have valuation exactly e/2. This advances the established bound of twenty-eight by excluding the lift of its last surviving residue branch. The obstruction works at arbitrary ramification and is not merely a first-order numerical test. It makes no sign-balance assumption and does not resolve unrestricted positive rank 37.

## 1. The exact remaining branch and integral coordinate model

The one-zero reduction gives 36 real unit vectors with ordinary Gram G of rank at most seven, signed nonzero defects rho_i and weights alpha_i=(35+rho_i²)^(-1). Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) after extending the local field as needed. A midpoint defect has exactly v(t_i)=0, low defects have v(t_i)<0 and high defects have v(t_i)>0. Extend the valuation to the finite field containing the Gram entries, required radicals and square root t_0 of −5 for any chosen singular residue sign; work with its discrete valuation ring O, uniformizer pi and residue field k of characteristic seven. The extended valuation may be renormalized to integer values. All positive-valuation arguments below are independent of its ramification index. A singular midpoint residue has u²=2, and its t_i residue is u, for which t_0 can be chosen with residue u. Its b_i is a pole but the exact denominator 5+t_i² cannot vanish, since b_i is the finite weight of the actual representation.

In the previously established remaining case m=28, there are eight low nodes (low block rank six), no high nodes and total scaled residue rank seven. Earlier papers have excluded all other size cases. They further prove by exact finite residue compatibility census that all 28 midpoint nodes are singular, with at most two coordinate-and-defect residue types of opposite residue signs when distinct. Consequently some repeated singular type occurs at least three times. We prove that no such repetition cluster of at least three can come from an exact local solution under the low-span and normal hypotheses of this remaining branch.

Recall the scaled Gram R: multiply each low row and column of G by delta_l=1/sqrt(t_l), leaving all midpoint rows and columns unchanged. The entries of R are integral by the established local case analysis. Its reduction has rank seven; the low block has rank six, diagonal zero, distinct pairing squares 6, and the span of low residue vectors is nondegenerate of dimension six. For each midpoint i its reduced squared pairing to any low node is 6u_i!=0. Its scaled residue coordinate vector X_i has norm one. We use a bar to denote reduction modulo pi.

There is an integral nonsingular coordinate representation of the entire actual scaled Gram. Choose six low indices with nonsingular residue Gram principal minor B_L, which exists because a symmetric matrix of rank six admits a rank-six principal nonsingular minor (select a basis in the quotient by its radical). Choose any midpoint whose residue has a nonzero component perpendicular to their span; the resulting seven-by-seven residue principal Gram is nonsingular. The next paragraph proves that every singular midpoint has this nonzero normal residue in our branch. Lift these seven actual indices and let B be their principal scaled Gram. It has integral entries and unit determinant. Every scaled-node coordinate column is B^(-1) times its scaled pairings with the selected indices and is integral. Since R has rank exactly seven (its residue rank is seven and its actual rank at most seven), its Schur complement against B vanishes, so this coordinate representation with metric B reproduces all its entries exactly. In particular the midpoint coordinate vectors x_i are integral and of norm one; each scaled low vector p_l is integral, lying in the rank-six low coordinate span modulo reduction. This argument does not require algebraicity of the original Euclidean coordinates; the Gram equations place all entries used here in the chosen finite extension.

**Nonzero normal residue.** Write the residue low span as L and its nondegenerate one-dimensional perpendicular as a line. The low Gram has off-diagonal values ±theta, theta²=6 nonsquare in F_7. With six low basis vectors their Gram is theta A for a nonsingular matrix A over F_7. For a singular midpoint with u²=2, its low projection y has normalized coordinates V=y/sqrt(u), after a finite extension to provide the root. Pairings of V with the low basis are ±theta, so V=A^(-1)s lies in F_7^6 for a sign vector s. Its projected norm is u theta r with r=V^T A V in F_7. Because u²=2 has both roots in F_7, and theta not in F_7, this projected norm cannot equal one (if r=0 it is zero, and otherwise it is a nonzero prime-field multiple of theta). The full midpoint norm is one, so its normal projection has nonzero squared norm and is nonzero. This also proves the asserted existence of the seven-index unit minor and holds for every singular residue type in the m=28 branch.

## 2. Two exact identities governing local differences

For distinct midpoint indices i,j, divide the original kernel equation K(c)=(63c²+14c−7)/2=−rho_i rho_j by seven. Their ordinary pairing equals R_ij=G_ij, so

    (9/2) G_ij²+G_ij−1/2+t_i t_j=0.

For a repeated singular type let t_i=t_0+s_i, t_j=t_0+s_j, where t_0²=−5 and all s_i have positive valuation; write d_ij=G_ij−1. Expanding exactly gives

    t_0(s_i+s_j)+s_i s_j+10 d_ij+(9/2)d_ij²=0.       (1)

Since the actual midpoint vectors have unit norm in the integral metric B,

    d_ij=−<x_i−x_j,x_i−x_j>/2.                     (2)

For a low index l and a midpoint i, scale the kernel equation by delta_l²/7, using t_l delta_l²=1 and R_li=delta_l G_li. This yields

    (9/2)R_li²+delta_l R_li−delta_l²/2+t_i=0.

Subtract the two equations for midpoint indices i,j in the same coordinate residue type:

    (R_li−R_lj)[(9/2)(R_li+R_lj)+delta_l]=−(t_i−t_j).   (3)

The bracket is a unit in O: both scaled pairings have the same residue c_li, whose square 6u is nonzero, and delta_l has positive valuation, so the bracket reduces to 9c_li!=0 in characteristic seven. Thus for every low row, the difference of low-midpoint pairings has valuation at least that of t_i−t_j (and equals it when the latter is nonzero; zero differences are allowed with valuation infinity). All identities are exact over the local field; constants 2, 5, 9 and 10 are units at residue characteristic seven.

## 3. First derivation: no nontrivial minimal-valuation tangent split

Assume a repeated singular type has n>=3 indices. If all its actual coordinates x_i coincide, then G_ij=1 for every distinct pair, so equation (1) in its unexpanded form gives t_i t_j=−5 for every pair. Since there are at least three and all t_i are nonzero, they must all be the same root of −5, precisely t_0 by the shared residue. This would make b_i denominator zero, impossible. Therefore some coordinate differences are nonzero.

Choose one reference index and let k_0>0 be the minimum finite valuation among all components of the actual coordinate differences x_i−x_ref. The positivity follows from the common residue type. Every cluster coordinate difference is divisible by pi^{k_0}; some quotient has nonzero residue by minimality. Identity (2) gives v(d_ij)>=2k_0 for every pair, since the metric is integral.

We claim v(s_i)>=2k_0 for all i. If not, let a be their least valuation, with 0<a<2k_0. Divide equation (1) for each distinct pair by pi^a and reduce. The terms s_i s_j, d_ij and d_ij² all have valuation greater than a. Thus the leading coefficients A_i=overline(s_i/pi^a) satisfy u(A_i+A_j)=0 for all distinct i,j, with u=overline(t_0) nonzero. For at least three indices in characteristic not two, these equations force all A_i=0 (three pair sums give 2A_i=0, and the others follow), contradicting minimality. This proves the claim.

Hence v(t_i−t_j)>=2k_0, and (3) gives v(R_li−R_lj)>=2k_0 for every low l. Take an actual coordinate difference x_i−x_ref with nonzero residue D after division by pi^{k_0}. Its pairings with every low residue vector are zero, so D lies in the perpendicular of the nondegenerate six-dimensional low span. Also the norm difference of the two exact unit vectors gives

    <x_i+x_ref,x_i−x_ref>=0,

so after division and reduction, 2<X_0,D>=0, with X_0 their common residue. But X_0 has nonzero component along the nondegenerate one-dimensional low perpendicular, by Section 1. No nonzero vector in that line is perpendicular to X_0. Therefore D=0, contradicting its choice. No repeated singular cluster of at least three can lift.

This is stronger than excluding an assigned first-order splitting: the choice of k_0 as the first nonzero valuation catches a split occurring arbitrarily late at any ramification index. No formal truncation or assumption of simple poles is made. A derivative calculation at only one valuation order would not have established this conclusion.

## 4. Independent derivation: the midpoint is locally determined by its defect

We give a second derivation avoiding the choice of a minimal coordinate-difference order. It uses the same exact equations but establishes a valuation-Lipschitz relation between each midpoint's coordinates and its defect within the repeated residue type.

Use the integral six-dimensional low subspace L generated by the chosen low basis vectors with unit Gram minor B_L. Orthogonally project every actual midpoint coordinate onto this subspace using B_L^(-1), giving integral low projection y_i. The orthogonal complement of L in the full rank-seven coordinate space is one-dimensional; choose a basis vector H by taking the orthogonal projection of any repeated reference midpoint to that line. It is integral and its norm is a unit because its residue is the nonzero normal of Section 1. Each midpoint writes x_i=y_i+c_i H with c_i integral. Repeated residue coordinates imply all c_i have the same nonzero residue (in fact they reduce to one for this H), and hence c_i+c_j is a unit for every pair.

Identity (3) and the inverse integral low Gram show

    v(y_i−y_j) >= v(t_i−t_j),

where vector valuation is the minimum component valuation. Indeed the basis pairing differences all satisfy this inequality, and B_L^(-1) is integral. The exact norm difference now gives

    <H,H>(c_i−c_j)(c_i+c_j)=−<y_i−y_j,y_i+y_j>.

The factor <H,H>(c_i+c_j) is a unit, so all coordinate differences satisfy

    v(x_i−x_j) >= v(t_i−t_j).

The same identity shows if t_i=t_j exactly then their repeated-branch coordinates coincide. This argument controls even the higher-order normal coordinate; no assertion about a formal lift being linear is required.

Now let a>0 be the minimum valuation of s_i=t_i−t_0 over the cluster. It is finite because each b_i denominator is nonzero in the actual representation. For every distinct pair, v(t_i−t_j)>=a, so the coordinate inequality and identity (2) give v(d_ij)>=2a. Divide (1) by pi^a and reduce. Again u(A_i+A_j)=0 for every distinct pair, where A_i=overline(s_i/pi^a); some A_i!=0 by the definition of a. The complete pair equations on n>=3 in odd characteristic force all A_i=0, contradiction. This establishes the same lifting obstruction directly from the defect valuation, independently of the previous minimal coordinate-difference argument.

## 5. Application and negative-control fixture audit

The preceding residue census for the only m=28 case shows that its 28 midpoint nodes are singular and consist of at most two coordinate-and-defect residue types. Even without the additional proved multiplicity-divisibility-seven condition, at least one such cluster has at least three nodes. Its low span and nonzero normal satisfy Section 1. The two exact local derivations above exclude it. Therefore exactly 28 midpoint defects are impossible, and the preceding minimum of 28 rises to 29.

The earlier rank-seven residue negative control with eight low and 28 repeated singular midpoints remains a valid residue example; it passes the scaled kernel Gram and leading pole conditions recorded in that paper. What fails is its lift to an exact one-zero solution. The finite arithmetic audit below uses the very same metric, low basis and singular anchor of that negative control (over F_2401). The first leading pair-sum equations in the repeated cluster have full coefficient rank 28 in residue (u times the complete graph's unsigned incidence rows). The six low constraints multiplied by their unit low-midpoint bracket factors, together with the norm tangent, have rank seven for coordinate differences. The block triangular first-difference system for 28 residue-equal singular nodes therefore has full rank 28+27*7=217 on its 217 defect-leading and coordinate-difference variables, after choosing one reference. In particular there is no nonzero first-order split of this witness. This is an independent exact replay of the two rank ingredients in a concrete fixture, not the proof of exhaustiveness. Sections 1–4 establish the obstruction for every surviving residue type and every possible first nonzero valuation order, including later splits invisible to a first-order Jacobian.

## 6. Scope and reproduction

The following standalone script replays the residue negative-control coordinates and exact rank checks in F_2401. Its data are solely the already displayed finite residue fixture; it does not try to lift a specific choice of higher digits or claim that all lifts are represented by these finite coordinates. The arbitrary-valuation identities above supply the universal no-lift argument for repeated clusters. The result does not decide configurations with twenty-nine or more midpoint valuations, nonalgebraic defects, the zero-free branch, or unrestricted positive rank 37.

```python
# Explicit F2401 residue witness and its first nontrivial difference constraints.
# Same finite field as the residue-only negative control: theta²=6, zeta²=2+theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
def pow49(x,n):
 y=1
 while n:
  if n&1:y=MUL[y][x]
  x=MUL[x][x];n//=2
 return y
assert pow49(9,24)==6
D=9;Z=(0,0);O=(1,0)
def e(x):return(x%7,0)
def add(x,y):return(ADD[x[0]][y[0]],ADD[x[1]][y[1]])
def neg(x):return(NEG[x[0]],NEG[x[1]])
def mul(x,y):
 a,b=x;c,d=y
 return(ADD[MUL[a][c]][MUL[D][MUL[b][d]]],ADD[MUL[a][d]][MUL[b][c]])
def inv(x):
 a,b=x;t=ADD[MUL[a][a]][NEG[MUL[D][MUL[b][b]]]]
 assert t!=0
 v=pow49(t,47);return(MUL[a][v],NEG[MUL[b][v]])
def rank(A):
 A=[row[:]for row in A];r=0
 for j in range(len(A[0])):
  i=next((i for i in range(r,len(A))if A[i][j]!=Z),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r];v=inv(A[r][j]);A[r]=[mul(v,x)for x in A[r]]
  for i in range(r+1,len(A)):
   v=A[i][j]
   if v!=Z:A[i]=[add(x,neg(mul(v,y)))for x,y in zip(A[i],A[r])]
  r+=1
 return r
A=[[0,1,1,1,1,1],[1,0,1,1,1,1],[1,1,0,1,1,6],[1,1,1,0,6,1],[1,1,1,6,0,6],[1,1,6,1,6,0]]
B=[[(7*A[i][j],0)for j in range(6)]+[Z]for i in range(6)]+[[Z]*6+[O]]
low=[[e(int(i==j))for j in range(6)]+[Z]for i in range(6)]
low += [[e(x)for x in v]+[Z]for v in [(4,6,4,6,6,0),(1,3,1,3,0,1)]]
u=3;V=(5,5,3,3,2,2);omega=(14,0);a=(0,5)
X=[mul(omega,e(v))for v in V]+[a]
def inner_row(x):
 out=[]
 for j in range(7):
  z=Z
  for i in range(7):z=add(z,mul(x[i],B[i][j]))
  out.append(z)
 return out
def inner(x,y):
 z=Z
 for a,b in zip(inner_row(x),y):z=add(z,mul(a,b))
 return z
assert inner(X,X)==O and a!=Z
assert all(mul(inner(L,X),inner(L,X))==e(6*u)for L in low)
# Pair coefficient equations a_i+a_j=0 for the cluster (first nonzero order below 2k).
n=28
pair=[]
for i in range(n):
 for j in range(i):
  row=[Z]*n;row[i]=row[j]=e(u);pair.append(row)
assert rank(pair)==n
# For each coordinate difference D_i relative to anchor, low-mid bracket is
# 9*c_l, a unit; norm tangent gives 2*<X,D_i>=0. This seven-row system
# has rank7 in the negative-control field.
rows=[]
for L in low[:6]:
 c=inner(L,X);br=mul(e(9),c);assert br!=Z
 rows.append([mul(br,z)for z in inner_row(L)])
rows.append([mul(e(2),z)for z in inner_row(X)])
assert rank(rows)==7
# The full difference system is block triangular after eliminating a_i:
# rank = pair rank + (n-1) copies of the tangent rank.
assert n+(n-1)*7==217
print('Explicit repeated singular cluster size:',n)
print('Leading pair-sum coefficient rank:',rank(pair))
print('Low-plus-normal tangent constraint rank:',rank(rows))
print('Difference-system total rank: 217 of 217.')
print('The residue fixture has no nonzero first-order split; symbolic minimal-valuation argument excludes any exact lift.')

```

Exact output:

```text
Explicit repeated singular cluster size: 28
Leading pair-sum coefficient rank: 28
Low-plus-normal tangent constraint rank: 7
Difference-system total rank: 217 of 217.
The residue fixture has no nonzero first-order split; symbolic minimal-valuation argument excludes any exact lift.
```
