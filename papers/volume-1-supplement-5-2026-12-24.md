# Group 13 Mathematical Research Collection — Volume I supplement V

**Six additional working papers · Group 13 collective credit · December 24, 2026, 18:33 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md), [51-paper supplement I](volume-1-supplement-2026-12-24.md), [54-paper supplement II](volume-1-supplement-2-2026-12-24.md), [19-paper supplement III](volume-1-supplement-3-2026-12-24.md), [31-paper supplement IV](volume-1-supplement-4-2026-12-24.md), and [living index](README.md). Together they contain 262 full-text working papers. Individual manuscripts and source blobs remain authoritative. These are scoped mathematical working papers, not external peer review, priority or prize claims.

---

## Source: [r8-positive37-one-zero-twentynine-midpoint-valuations.md](r8-positive37-one-zero-twentynine-midpoint-valuations.md)

Source blob: `59c9f4e13032442c971cacce22f33ab0194161f2`.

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


---

## Source: [fixed-q-surface-geometry-vieta-obstruction.md](fixed-q-surface-geometry-vieta-obstruction.md)

Source blob: `e3a1b4d415ba252e0590806b070273259db502bb`.

# The fixed-quotient surface is log Calabi–Yau, with arithmetic obstructions to simple Vieta moves
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact surface geometry, elementary move obstructions and a fixed-slice genus-one escape law. No global finiteness or Zariski density claim.

## Results
Fix q>0. The reciprocal-quotient congruence is studied via the affine surface over Q
\[
 \mathcal S_q:\quad (4uv-u^2-2v^2)J=6uv^3-q.
\tag{1}
\]
We restrict admissible integer slopes to coprime v≤u<2v, v>0, with u odd (as required by the three-leaf reconstruction).

We establish:
1. Over the quadratic field F=Q(√2), the surface is a smooth affine modification of the plane, with a smooth compactification obtained by blowing up eight points of two coordinate axes and deleting the strict transform of the coordinate triangle. Its log canonical divisor is trivial, its log Kodaira dimension is zero, its geometric Picard rank is six, and its only geometric regular units are constants.
2. The simple quadratic Vieta involution in u, holding v,J fixed, cannot give an integral other root once v²>2q³+q/6. For q=1 it therefore gives no integer move at v≥2. In the norm coordinate x=2v−u, the corresponding other-root move in v, holding x and its complementary quotient P fixed, is never integral for admissible slopes, by parity.
3. Each fixed integer P slice is finite for fixed positive q, by a squarefree genus-one cubic and Siegel's theorem. Thus for any unbounded admissible fixed-q sequence,
\[
 P\longrightarrow+\infty,\qquad \frac{2v-u}{v^{1/3}}\longrightarrow+\infty.
\tag{2}
\]

These results narrow candidate recurrence mechanisms and identify the surface geometry precisely. They do not yet answer the non-Zariski-density question. In particular the straightforward route through log-general-type geometry or a nonconstant regular unit map is not available on this compactification/surface.

## 1. Exact geometric model
Let λ=2+√2, λ'=2−√2 and use linear coordinates
\[
 X=u-\lambda v,\qquad Y=u-\lambda'v.
\]
Then L=4uv−u²−2v²=−XY. A direct expansion gives
\[
6uv^3=\alpha X^4+\beta Y^4+XY B(X,Y),
\]
where
\[
\alpha=3\lambda'/32,\qquad\beta=3\lambda/32,
\]
and
\[
B=\left(-\frac34+\frac{3\sqrt2}{16}\right)X^2
+\frac98XY
+\left(-\frac34-\frac{3\sqrt2}{16}\right)Y^2.
\]
After the polynomial change of coordinate W=J+B, equation (1) becomes
\[
 XY W=q-\alpha X^4-\beta Y^4.
\tag{3}
\]
This affine surface is smooth: wherever XY≠0 its W derivative is nonzero; on X=0, equation (3) implies Y⁴=q/β, Y≠0 and the Y derivative is nonzero. The analogous statement holds on Y=0. The origin cannot occur.

Over an algebraic closure, put f=XY and g=q−αX⁴−βY⁴ on A². Their common zero scheme consists of eight distinct points, four on each coordinate axis, none at the origin. The two functions are transverse at each of these points because their respective partial derivatives in the axis-normal and axis-tangent directions are nonzero. Blow up these points. Its chart with first homogeneous coordinate nonzero in the graph of [f:g] has coordinate W=g/f and equation fW=g, exactly (3). Geometrically this chart is the blowup minus the strict transforms of the axes: away from the eight centers the removed chart points on either axis have first homogeneous coordinate zero, and at each exceptional curve precisely the point meeting the strict transform of the axis is removed. This is the standard affine modification construction.

Compactify the blowup into Y0, the blowup of P² at these eight points. Let H be the pullback of a projective line, and E_1,...,E_8 the exceptional classes. Label the first four centers on X=0. Let D_X,D_Y,D_∞ be the strict transforms of the two axes and the line at infinity. The affine surface is Y0 minus their union. The boundary curves meet transversely at the original coordinate triangle corners, none of which were blown up. Thus D=D_X+D_Y+D_∞ is a simple normal crossing divisor. In the geometric Picard group,
\[
\begin{aligned}
 K_{Y0}&=-3H+\sum_{i=1}^8 E_i,\\
 D_X&=H-E_1-E_2-E_3-E_4,\\
 D_Y&=H-E_5-E_6-E_7-E_8,\\
 D_\infty&=H.
\end{aligned}
\]
It follows that K_{Y0}+D=0 exactly as a divisor class. Hence the log Kodaira dimension is zero: the log canonical multiples are trivial line bundles on the smooth projective compactification. The self-intersections of the boundary components are −3,−3,1. In particular this particular compactification is not del Pezzo, since (−K_{Y0})·D_X=−1.

The three boundary classes are independent and primitive as a sublattice of the free rank-nine group Pic(Y0): their coefficients in the E_i and H basis show this directly. The standard divisor restriction sequence for removing the boundary therefore gives geometric Picard group free of rank six for the affine surface. Likewise any regular invertible function has divisor on Y0 supported on these three boundary components. Independence implies its divisor is zero; a regular unit on the projective Y0 is constant. Hence there are no nonconstant geometric regular units.

This geometry does not imply density or non-density of the specified integer points over Q. It explains why a theorem requiring log general type, or a direct morphism given by nonconstant unit functions to a torus, does not immediately apply. Other results for special log K3 or log Calabi–Yau surfaces must be checked against the actual compactification and Picard data, not assumed.

## 2. Elementary Vieta move obstruction in u
Regard (1) as a quadratic equation in u with v,J fixed:
\[
 J u^2+(6v^3-4vJ)u+2v^2J-q=0.
\]
If J>0 and an integral root u has another integral root u', then the root sum implies
\[
 u'=4v-u-6v^3/J,\qquad J\mid6v^3.
\tag{4}
\]
Modulo v the equation gives Ju²≡q. As gcd(u,v)=1, this implies gcd(J,v)|q. Combining with J|6v³ yields J|6q³. Indeed for each prime p, if its exponent in J exceeds that in q, its exponent in v is at most that in q, and (4) bounds its exponent in J by its exponent in 6q³. If its exponent in J is no larger than that in q, the same bound is immediate.

On admissible slopes, 0<L≤2v² and u≥v. For positive J, the numerator 6uv³−q is positive, so
\[
 J\ge 3v^2-q/(2v^2)\ge3v^2-q/2.
\]
It follows that any integral other-root move requires v²≤2q³+q/6. If J≤0 then 6v⁴≤q, so v is already bounded. In particular at fixed q=1 no such integral move exists for v≥2. This is an obstruction to this specific Vieta transformation, not to all integer transformations of the surface.

## 3. Norm-coordinate slice and second Vieta obstruction
Use a different integer coordinate, now written x=2v−u (not the geometric coordinate X of Section 1). It obeys 1≤x≤v, gcd(x,v)=1, and x is odd. Then L=2v²−x², and reducing the numerator in (1) modulo L gives
\[
6uv^3\equiv3x^3(x-v)\pmod L.
\]
Consequently
\[
 P=\frac{3x^3(v-x)+q}{2v^2-x^2}
\tag{5}
\]
is a positive integer, and J+P=3(2v²+x²−xv). Equation (5) is equivalent to
\[
 2P v^2-3x^3v+3x^4-Px^2-q=0.
\tag{6}
\]
At fixed x,P, the other root in v is v'=3x³/(2P)−v. Since x is odd, its numerator 3x³ is odd and its denominator 2P is even, so v' is never integral. This exact parity obstruction applies to every admissible slope, without a large-height assumption.

Even independently of oddness, each fixed P slice has only finitely many solutions for fixed q. Set X_0=x² and Y_0=4Pv−3x³. The quadratic discriminant of (6) gives the genus-one equation
\[
Y_0^2=9X_0^3-24P X_0^2+8P^2 X_0+8Pq.
\tag{7}
\]
The cubic discriminant is
\[
 -576P^2(-32P^4-336P^2q+243q^2).
\]
For positive integers P,q it is nonzero: as a quadratic in P² the factor in parentheses has discriminant 144000 q²=(120q)²·10, not a rational square. Thus (7) is a smooth genus-one affine curve, with at most finitely many integral points by Siegel's theorem. Given X_0,Y_0, there are only finitely many x,v (indeed positive x is determined and v then follows). This proves fixed-P finiteness.

Along any unbounded sequence at fixed q, positive integer P must tend to infinity, since each bounded interval contains finitely many P and each slice finite. But (5), using 0<x≤v and 2v²−x²≥v², gives
\[
 P\le 3x^3/v+q/v^2.
\]
Therefore x/v^{1/3}→∞, proving (2). In particular a family cannot approach the upper boundary u/v=2 at a rate with 2v−u=O(v^{1/3}). This is a necessary growth condition, not an upper bound on v.

## 4. Exact algebraic replay
The following verifier checks all polynomial identities, the genus-one discriminant, the boundary class arithmetic, and the two complementary coordinates on the previously witnessed q=1 slope. The geometric arguments and the appeal to Siegel are the proof, not consequences of sampling.

```python
import sympy as S
u,v,J,x,P,q,X,Y=S.symbols("u v J x P q X Y")
r=S.sqrt(2);lam=2+r;lamp=2-r;Delta=2*r
alpha=3*lamp/32;beta=3*lam/32
B=(-S.Rational(3,4)+3*r/16)*X**2+S.Rational(9,8)*X*Y+(-S.Rational(3,4)-3*r/16)*Y**2
assert S.expand(6*((lam*Y-lamp*X)/Delta)*((Y-X)/Delta)**3
                -(alpha*X**4+beta*Y**4+X*Y*B))==0
L=4*u*v-u*u-2*v*v
assert S.expand(L.subs(u,2*v-x)-(2*v*v-x*x))==0
assert S.expand(6*(2*v-x)*v**3-3*x**3*(x-v)
                -3*(2*v*v-x*x)*(2*v*v+x*x-x*v))==0
F=9*X**3-24*P*X**2+8*P*P*X+8*P*q
assert S.expand((4*P*v-3*x**3)**2-F.subs(X,x*x)
    -8*P*(2*P*v*v-3*x**3*v+3*x**4-P*x*x-q))==0
assert S.expand(S.discriminant(F,X)
                +576*P*P*(-32*P**4-336*P*P*q+243*q*q))==0
s=S.symbols("s")
assert S.discriminant(-32*s*s-336*s*q+243*q*q,s)==144000*q*q
# Boundary class arithmetic: H,E1,...,E8.
H=S.Matrix([1]+[0]*8);E=[S.eye(9)[:,i] for i in range(1,9)]
zero=S.zeros(9,1)
K=-3*H+sum(E,zero)
DX=H-sum(E[:4],zero);DY=H-sum(E[4:],zero);DI=H
assert K+DX+DY+DI==zero and S.Matrix.hstack(DX,DY,DI).rank()==3
I=S.diag(1,*([-1]*8))
assert [(D.T*I*D)[0] for D in (DX,DY,DI)]==[-3,-3,1]
assert ((-K).T*I*DX)[0]==-1
# Known q=1 slope.
u,v,q=5643,4502,1;x=2*v-u;L=4*u*v-u*u-2*v*v
J,rem=divmod(6*u*v**3-q,L);assert rem==0
P,rem=divmod(3*x**3*(v-x)+q,L);assert rem==0
assert J+P==3*(2*v*v+x*x-x*v)
assert (4*P*v-3*x**3)**2==9*x**6-24*P*x**4+8*P*P*x*x+8*P*q
assert x%2==1 and (6*v**3)%J!=0 and (3*x**3)%(2*P)!=0
print("PASS geometry/divisor identities, genus-one discriminant, finite witness")
```

### References and scope
- S. Kaliman and M. Zaidenberg, *Affine modifications and affine hypersurfaces with a very transitive automorphism group*, [arXiv:math/9801076](https://arxiv.org/abs/math/9801076). We use the standard affine modification description; the elementary chart computation above verifies it directly here.
- K. Mahler, *A remark on Siegel's theorem on algebraic curves*, Mathematika 2 (1955), 116–127, [DOI 10.1112/S0025579300000759](https://doi.org/10.1112/S0025579300000759), for the classical qualitative finiteness implication used in (7).
- Y. Harpaz, *Geometry and arithmetic of certain log K3 surfaces*, Annales de l'Institut Fourier 67 (2017), [DOI 10.5802/aif.3132](https://doi.org/10.5802/aif.3132), context for special arithmetic results requiring specific Picard and compactification assumptions. No theorem from that work is asserted to settle our surface.

## RIP-13 continuation
Evidence gate: find an admissibility-preserving arithmetic transformation not among the excluded simple Vieta moves, or prove an applicable Zariski non-density theorem for this specific log-Calabi–Yau surface and rational integral sector. Next executable action: study the conjugate geometric coordinates X,Y and the exchange relation XYW=q−αX⁴−βY⁴. Analyze coefficient-toggling cluster-like mutations and whether any finite conjugation-symmetric word can preserve the Q-rational integral locus.

Can any coefficient-toggling mutation of the conjugate quartic exchange surface return to the original coefficients and preserve the conjugation relation X↔Y on an unbounded admissible integer orbit?


---

## Source: [quartic-exchange-mutation-sector-obstruction.md](quartic-exchange-mutation-sector-obstruction.md)

Source blob: `f78bd3c9ea20e1aa5cdbd342510271658ea2fe5a`.

# Quartic exchange mutations cannot return to the large admissible slope sector
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact restricted dynamical obstruction to a natural mutation mechanism. No unrestricted surface non-density or finiteness claim.

## Result
The fixed-q surface in conjugate coordinates is
\[
XYW=q-\alpha X^4-\beta Y^4,
\qquad
\alpha=3(2-\sqrt2)/32,\quad \beta=3(2+\sqrt2)/32.
\tag{1}
\]
There are natural coefficient-toggling birational involutions
\[
 \mu_X:\quad X'=(q-\beta Y^4)/X,\quad Y'=Y,\quad
 \alpha'=1/(\alpha q^2),\quad\beta'=\beta
\tag{2}
\]
and the corresponding Y involution. We show that they extend to polynomial isomorphisms between the respective affine surfaces over Q(√2). Nevertheless, for each positive q there is an explicit slope threshold beyond which **no nonempty reduced word in these two mutations returns an admissible slope to the admissible sector**, even if coefficients are allowed to toggle. Furthermore a nonempty reduced word returning the original coefficients cannot return a sufficiently large conjugation-fixed initial point to any conjugation-fixed point.

This excludes this particular quartic exchange recurrence as a way to generate an unbounded sequence of admissible integer points. It does not exclude other arithmetic transformations or arbitrary sequences.

## 1. The mutation and its coefficient toggle
Put α'=1/(α q²). On the affine surface (1), formula (2) is actually polynomial, since
\[
 X'=YW+\alpha X^3.
\]
Define
\[
 W'=(X-\alpha' X'^3)/Y.
\]
This expression also extends polynomially to Y=0: expanding X'=YW+αX³ and using q−αX⁴=Y(XW+βY³) gives
\[
 W'=\frac{X(XW+\beta Y^3)(q+\alpha X^4)
 -3\alpha X^6 W-3X^3YW^2-Y^2W^3/\alpha}{q^2}.
\tag{3}
\]
Consequently the map is regular everywhere and
\[
 X'Y W'=XX'-\alpha' X'^4=q-\beta Y^4-\alpha' X'^4.
\]
It maps to the same type of surface with new coefficient α'. Applying (2) again toggles α' back to α and recovers X; the remaining coordinate is then recovered on the dense chart XY≠0 and hence everywhere by polynomial equality. Thus it is an isomorphism with inverse the same mutation using the new coefficient. The symmetric proof applies to the Y mutation.

Repeated mutations range over just four coefficient states, and every coefficient appearing is positive. Let
\[
 c=\min\{\alpha,\beta,1/(\alpha q^2),1/(\beta q^2)\}>0,
 \qquad R_0=3+2\sqrt2.
\]
Any word can be reduced by cancellation of adjacent identical involutions, so a nonempty reduced word is alternating.

## 2. Uniform real escape from the admissible sector
An admissible integer slope u,v has v≤u<2v, v>0, and conjugate coordinates
\[
 X=u-(2+\sqrt2)v<0,\quad Y=u-(2-\sqrt2)v>0.
\]
Their magnitudes satisfy
\[
 1\le |X|/|Y|\le R_0,
 \qquad |Y|\ge(\sqrt2-1)v.
\tag{4}
\]
Choose any B>0 so that
\[
 cB^4\ge 2q,\qquad cB^2\ge4R_0^2.
\tag{5}
\]
For example take the maximum of the positive fourth root of 2q/c and twice R_0/√c. Suppose the initial v is at least B/(√2−1).

At its first mutation, let m be the magnitude of the unchanged coordinate. The changed coordinate had magnitude at most R_0 m, by (4), and m≥B. Its new magnitude satisfies
\[
 |X'| \text{ or }|Y'|\ \ge
 \frac{c m^4-q}{R_0m}
 \ge \frac{c m^3}{2R_0}
 \ge 2R_0m.
\]
Thus the new changed coordinate is strictly larger in magnitude than both original coordinates and exceeds the unchanged coordinate by a factor >R_0.

Every subsequent mutation in an alternating word updates the smaller coordinate, using the unchanged larger coordinate of magnitude M≥B. The new magnitude is at least
\[
 (cM^4-q)/M\ge cM^3/2>R_0M,
\]
by (5). Hence the maximum magnitude increases strictly at each step, and the ratio of the larger to smaller stays >R_0. No denominator vanishes during these steps because the bounds are positive.

Consequently if the most recently mutated coordinate is X then |X|/|Y|>R_0; if Y then |X|/|Y|<1/R_0. Both exclude (4). This proves that no nonempty reduced word can return to the admissible slope sector from such an initial point. The threshold is independent of the word length, and the argument is over real magnitudes, so integer or rational realizability does not rescue this mechanism.

## 3. Conjugation and coefficient return
Let σ be the nontrivial automorphism of Q(√2). Define an involution on coefficient states and coordinates by applying σ and swapping X,Y and α,β (while applying σ to W). This fixes the original coefficient pair because ασ=β. It also fixes the rational points of the original (u,v,J) surface in the conjugate coordinate representation, including the original admissible solutions. The polynomial shift B used to define W in (1) respects this conjugation.

The involution interchanges μ_X with μ_Y. Both coefficient toggles are nontrivial because αq and βq cannot be ±1 (they are nonrational positive numbers for positive rational q). Therefore a word returning the original coefficient pair has even counts of both mutation types. Its reduced word is either empty, or has positive even length and is alternating.

For a nonempty reduced even alternating word w, swapping the letters is the reverse word, hence the inverse transformation, considered on the four coefficient states with each individual mutation involutive. If the original point p and the image w(p) were both conjugation-fixed with original coefficients, conjugation of the application would imply w(p)=w⁻¹(p), and hence w²(p)=p.

But the concatenated word w² remains alternating with positive length. For an admissible p beyond the explicit threshold of Section 2, its maximum magnitude strictly increases along this word. Thus it cannot return to p. This proves the stronger conjugation-return obstruction.

The existence of coefficient-toggling polynomial mutations is therefore not a sufficient source of admissible orbits. The large-slope growth regime prevents them from forming the desired recurrence; no conclusion is drawn about other birational maps or integer sequences not generated by these mutations.

## 4. Exact algebraic replay
The verifier checks the polynomial mutation extension and transformed equation in the original coordinate ring by reduction using the surface identity. It also tests explicit valid thresholds for q=1 and the known finite q=1 slope.

```python
import sympy as S
X,Y,W,a,b,q=S.symbols("X Y W a b q", nonzero=True)
F=X*Y*W-q+a*X**4+b*Y**4
Xp=Y*W+a*X**3
ap=1/(a*q*q)
Wp=(X*(X*W+b*Y**3)*(q+a*X**4)-3*a*X**6*W
    -3*X**3*Y*W**2-Y**2*W**3/a)/q**2
assert S.simplify(Y*Wp-(X-ap*Xp**3)-X*(a*X**4+q)*F/q**2)==0
assert S.simplify(X*Xp-(q-b*Y**4)-F)==0
assert S.simplify(Xp*Y*Wp-(q-b*Y**4-ap*Xp**4)-F*(Xp*X*(a*X**4+q)/q**2+1))==0
assert S.simplify(1/(ap*q*q)-a)==0
# Exact rational lower bound c=1/20 for q=1: all four coefficients exceed it.
r=S.sqrt(2);alpha=3*(2-r)/32;beta=3*(2+r)/32
c=S.Rational(1,20);R0=3+2*r;B=S.Integer(60)
assert all(S.simplify(A-c)>0 for A in (alpha,beta,1/alpha,1/beta))
assert c*B**4>=2 and S.simplify(c*B**2-4*R0**2)>0
u,v=5643,4502;X0=u-(2+r)*v;Y0=u-(2-r)*v
assert S.simplify(Y0-B)>0 and S.simplify(-X0/Y0-R0)<=0
print("PASS exact mutation identities and explicit escape threshold")
```

## RIP-13 continuation
The evidence gate remains an admissibility-preserving unbounded sequence or a genuine uniform finiteness theorem. The next executable action is to examine whether the log-Calabi–Yau surface admits other arithmetic transformations, or whether additional divisibility constraints from the two reciprocal quotients can prove non-density of rational integral slopes. In particular the natural quartic mutations now have an explicit escape obstruction; they cannot supply the desired conjugate orbit at large slopes.

Can a different arithmetic transformation, not generated by the quartic exchange mutations or the simple Vieta moves, preserve the reciprocal quotient congruence and return to the admissible rational slope sector?


---

## Source: [odd-high-unique-two-cycle-rewire.md](odd-high-unique-two-cycle-rewire.md)

Source blob: `db636b9039226e822ff453cc4b4b6db73815c86f`.

# Odd HIGH unique-two cyclic components reduce to the rooted path lower bound

**Group 13 mathematical research grid.** Scope: odd D≥7, HIGH numerator profile `{2,a,D−a,1^(D−2)}`, with `3≤a≤D−3`, gcd(a,D)=1, strict diagonal witness matching, arbitrary positive integer shared weights, each column nonzero on at most two rows, primitive residual and exact cyclic augmented relation quotient. This excludes double-two and `a=1` profiles, even D, and unmatched witnesses. It is an arithmetic lower bound, not a new feasible candidate or global optimality theorem.

Let each row have diagonal B_i and incoming children with edge weights W_j. The established HIGH weighted-rooted lemma (whose negative-inverse-class proof is local and also holds on a directed cycle) gives, for h_i≠2,

`B_i ≥ D+Σ W_j α_i(h_j)`, where `α_i(k)=(-k h_i^(-1)) mod D`.

At h_i=2, strictness gives `2B_i+Σ W_j h_j=qD`, q≥ΣW_j+1. All numerators ≤D−2, so every diagonal exceeds each incoming weight, including at the exceptional row. For a unicycle component the determinant in absolute value is the product of all diagonals ± the product of cycle weights times the off-cycle diagonal product; it is positive after choosing the diagonal product sign. Consequently multiplying the cycle factors other than a selected adjacent pair by their diagonal product bounds the cancellation term by the product of the selected pair's edge weights. For a single selected row the cancellation term is bounded by its incoming cycle weight times all other diagonals. These are exact inequalities; they do not discard the possible negative cycle term.

At a prime dividing odd D every numerator is a unit and each component has a nontrivial null vector given by the numerator profile. Each leaf row is also zero modulo that prime. Each component therefore contributes at least max(1,number of leaves) to the raw defect. A cyclic quotient after adding one relation permits sum of these contributions at most two. In cutting a pure cycle, adding one leaf is allowed. In a cycle with attached trees the cut/rearrangement below adds no leaf.

## 1. Routine cuts

If any cycle row other than h=2 has an attached child, cut its incoming cycle edge of weight u, retain one attached child as a unit edge, and discard any other incoming children of this row. Its new diagonal cost decreases by at least u, so the cut pays for even the negative cycle term. There is no new leaf because one child remains. For a pure cycle, cut into any nonexceptional row and set its new leaf diagonal D, again saving at least u. There is such a row because the exceptional numerator is unique and there are no self-edges (the second nonzero of a column is in a distinct row).

Thus consider only cycles whose attachments are at the exceptional row e. If any attached child has even numerator, retain it at unit weight, with cost D−h/2. The strict row inequality implies savings at least u from the deleted cycle child, because each child numerator is at most D−2. If all attached children are odd and the incoming cycle child is odd or has even weight, the sum of weights on even-numerator children is even. Hence q≡ΣW_j (mod 2), so q≥ΣW_j+2. Retaining one odd attached child at unit weight costs (3D−h)/2 and saves at least u. Again these ordinary cuts pay for cycle cancellation and create no new leaf.

## 2. The hard parity case: change the cut location and rewire one tree

The remaining case is an even-numerator cycle child k entering e with odd weight u, while every attached child is odd. Choose one such attached child t, and let p be the parent of e on the cycle (its outgoing edge has weight v). The old edge t→e has positive weight w. Delete e→p and t→e; instead attach t→p with weight one. Keep the edge k→e as a unit edge, delete all other attached edges into e and, if present, all other children of p. The resulting structure is a rooted forest: e is the new root of the broken cycle, p still has a child, and e still has its even cycle child. Deleted branch edges leave the former subtree as a separate rooted component without creating any new leaf. There is no other cycle created because t belonged to an off-cycle subtree. This is an arithmetic comparison, not a claim that the modified relation matrix is primitive.

Set `E=D−k/2`, `β=(D−t)/2`, `A=D+α_p(2)`, `C=D+α_p(t)`. The proposed diagonals at e,p are E,C respectively. The actual old diagonals X,Y satisfy

`X≥E+β+(u−1)(D−k)/2+(w−1)β ≥ E+β+u−1`,
`Y≥A+(v−1)α_p(2) ≥ A+v−1`.

Since all displayed base diagonals exceed one, the product minus uv is nondecreasing in each of u,v≥1. Explicitly `(E+β+u−1)(A+v−1)−uv = (E+β)A−1+(u−1)(A−1)+(v−1)(E+β−1)`. Therefore X Y−uv≥(E+β)A−1. It remains only to show `EC ≤ (E+β)A−1`.

If t=1, put r=α_p(1), so α_p(2)=2r mod D. If 2r<D, C≤A. Otherwise C−A=D−r≤(D−1)/2=β, and E≤D−1<A. Thus EC≤EA+Eβ≤(E+β)A−1. If t≠1, it must be the unique odd complementary numerator D−k; p is either ordinary or has numerator k, since the exceptional 2 is unique and t is a distinct vertex with a unique nonordinary numerator. For ordinary p, C=2D−t≤2D−2=A. For p=k, α_p(t)=1≤α_p(2), also C≤A. This proves the remaining inequality.

For the two-cycle case k=p the same calculation applies, because its two cycle weights are exactly u and v; for a longer cycle the other edge/diagonal ratios are less than one. Therefore the determinant of the original component is at least the product of the proposed e,p diagonals and all the other original diagonals. This resolves the odd unique-two parity obstruction without assuming the original weights are unit or the cycle is long.

## 3. Consequence

Process each cyclic component using these cuts. There are at most two leaves after the operations, by the defect budget above. Reduce any remaining branch row to one chosen child and the corresponding established cost (retaining an even child at h=2 if available), producing one or two paths. The original nonexceptional row inequalities justify those costs; the changed e,p rows already have exact comparison costs. The resulting product is at most the original absolute determinant. Therefore the exact one/two-path weighted-rooted DP lower bound applies to all odd unique-two matched functional graphs. Its earlier finite scan D≤100 already showed no improvement over the preceding minimum-denominator reference except D31,85,91, where the explicit constructive family attains the lower bound. This extends that scoped finite optimality to cyclic as well as rooted topologies of the odd unique-two matched profiles, not to excluded profiles or unrestricted matrices.

## Verification

`verify.py` independently checks 11,005 exact legal numerator-role pairs over odd D≤151 and 594,270 positive-weight pair controls (including an extra ordinary-child contribution). All exact pair inequalities match the derived bound. This verifier verifies the arithmetic inequality, not the full graph topology or a live problem.

## Next falsifiable question

Can even D and pure/double-two exceptional cycle cases be reduced using a different rewire or reference comparison, despite the failure of unit parity cuts? Evidence required: an exact product comparison under doubled incoming parity, or a primitive cyclic undershoot with exact label and dual checks. Next action: test equal-numerator ordinary edge and attached-child cases, where cutting the incoming cycle edge can leave the exceptional diagonal unchanged and hence cannot pay for negative cycle cancellation locally.


---

## Source: [even-high-mixed-cycle-prefix.md](even-high-mixed-cycle-prefix.md)

Source blob: `6c2abc1e0e9784b8d1eb7e74654d069b20ae33b8`.

# Exact mixed-cycle prefix lower bound for even HIGH denominators

**Group 13 mathematical research grid.** Scope: even D≥4, HIGH profile `{2,a,D−a,1^(D−2)}` with gcd(a,D)=1, strict witness diagonal matching, arbitrary positive integer shared weights, each column with at most two nonzeros, primitive residual and exact cyclic augmented quotient. This includes the matched a=1 profile but not unmatched configurations. The new exact finite scan covers D≤100. No live or archived data, no global optimality claim.

## 1. Cycle determinant and weighted monotonicity

Write h_i for the profile and B_i for diagonal i. For nonexceptional row h≠2 the prior local inverse-class primitivity argument gives B_i≥D+Σ W_j α_i(h_j), `α_i(k)=(-k h_i^(-1)) mod D`. For h=2, integrality and strictness give `B_i≥[D+Σ W_j(D−h_j)]/2`, with total incoming weight even. The local inverse-class argument used for rooted graphs remains valid on cycles: the negative coordinate affects only its parent and the proof bounds that row by its strict witness inequality, not a topological order.

A component is a rooted tree or unicycle. For a cycle length ℓ its signed factor is `∏B_i + (-1)^(ℓ−1)∏u_i`, where u_i is the incoming cycle edge at row i. All other diagonals multiply this factor. If a≠1,D−1, then all h≤D−2, every B_i>u_i, so the factor is positive and monotone in every cycle weight under the displayed lower rows. For a=1, only the connected cycle's exceptional row e may have B_e/u_e merely >1/2. But its next parent p has h=1 or D−1, hence α_p(2)≥2 and B_p/u_p>2. Every other ratio exceeds one. Thus the cycle factor remains positive and strictly increasing in every cycle weight: for the negative sign, the derivative in u_i is its diagonal slope times ∏_(j≠i) B_j minus ∏_(j≠i) u_j. For i=e the slope≥1/2 and p's ratio>2; for i=p its slope≥2 and e's ratio>1/2; for any other i the two ratios multiply to >1. When e is not on a cycle, the ordinary ratio argument applies. The positive sign is immediate. This derivative argument applies to the lower affine diagonal functions, not as an assumption about actual diagonal choices. Lowering actual diagonals to those functions also decreases determinant because the cycle factor's derivative in any diagonal is positive. Dropping off-cycle children never increases the factor. In particular this handles the potentially troublesome a=1 numerator D−1 without assuming every diagonal exceeds every incoming weight.

At a prime dividing D the raw relation rank defect is at least sum over components of max(1,number of leaves). For an odd prime all numerators are units. For D a power of two, mod 2 the numerator vector is nonzero on every component except a possible singleton e, whose diagonal is even (D/2 divides it). All leaf rows are zero for that prime. Therefore after adjoining one relation, cyclic quotient implies this sum is at most two. In a pure cycle we may add one leaf, and in a cycle with attachment we should avoid adding a leaf.

## 2. Ordinary cuts, and the mixed case that cannot be cut locally

Cut a pure cycle at a nonexceptional recipient, or a cycle with attachment at a nonexceptional recipient having an attached child. Retain one attached unit edge if present; set its diagonal to the established unary cost, or to D for a new leaf. The decrease is at least u_i α_i(h_cyclechild). This pays for negative cycle cancellation: divide the cancellation product by the other diagonals, and use the ratio bounds above. In particular if the a=1 exceptional row ratio is below one, either p is among the other rows, or the cut row is p and α_p(2)≥2 pays for it. For positive cycle sign any diagonal decrease suffices. This reduces every cycle not attached exclusively at exceptional e to the earlier rooted comparison model. There is only one e for even D.

The remaining topology has a cycle through e with every attached subtree entering at e. The two-leaf budget allows one or two attached leaves in total, with a possible second component only if one leaf. At branch rows off the cycle retain one child and delete the others, producing path subtrees; other cyclic components can be cut as above. Keep just one attached child t entering e and the cycle child k entering e. Discard other attached edges into e, leaving separate rooted paths without increasing leaf count. At the lower affine rows, reduce all weights to one (the mixed row has two retained odd children, so parity is preserved at the final comparison). Monotonicity proves this comparison cannot increase determinant, even though intermediate lower affine values need not be integral. Set the exceptional comparison diagonal

`E=(3D−k−t)/2`.

This is the strict integral diagonal for two unit incoming edges, since both k,t are odd. The mixed topology cannot always be cut into a doubled unary edge at e and preserve the determinant lower bound: for k=t=1, E equals the doubled-unary cost, so the negative cycle term would not be paid. We instead retain the mixed cycle. The result consists of one cycle with one attached path, and at most one separate rooted path. These are arithmetic comparisons only; primitivity/cyclic quotient of the comparison is not claimed.

## 3. Exact mixed-prefix minimization

Orient a sequence from root k through the rest of the cycle prefix ending just before e, then through e, then through the attached tree t to its leaf; optional second path is separate. Let the nonexceptional prefix length be r≥1; cycle length is r+1. For the ordered prefix `k,h2,...,hr`, define

`P=∏ c(h_i,h_(i+1))`, where the final successor is 2, and `c(h,t)=D+(-t h^(-1)) mod D` for positive t and `c(h,0)=D`.

Let T be the product of nonexceptional costs in the attached tree and optional separate path. The normalized exact determinant is `(E P + (-1)^r) T`. It is positive. Fix the prefix multiset, its initial k, and first attached child t. The remaining cycle order affects only P, and remaining tail and second path order affects only T. Both enter monotonically, so independently minimize P and T using finite count-state recurrences: for P append any remaining prefix symbol at its edge cost, end at 2; for T append any remaining symbol, or close at cost D and start the optional second path, then close at D. Iterate all prefix multisets neither empty nor the entire nonexceptional multiset, all initial k and remaining t. This enumerates every mixed comparison even if it lacks primitivity. Therefore the minimum is a necessary lower bound for the original absolute determinant, whose quotient modulus is determinant divided by D.

This is a different exact state space from the rooted DP: cycle sign and mixed-row cost are retained, not approximated by an incorrectly cut path. For D=4,6,…,100, all 518 unordered unit complementary profiles yield a mixed lower bound strictly above the preceding denominator-d reference. The scan checks 449,008 mixed states. The closest ratio to the exact reference is approximately 1.71884 at D64; the exact integer pair is in results.json. Independent direct permutations and every cycle/cut position reproduce all six profiles with D≤10. The prior rooted scan covered all these profiles too, so the bounded exclusion now extends to all matched even-D functional graphs D≤100 (including attached cycles and matched a=1). It is not an exclusion for D>100 or unmatched graphs.

## 4. Independent weighted matrix controls

`weighted_controls.py` builds 1,800 synthetic positive weighted relation matrices at even D=4,…,32, checks strict integral witnesses and lower row inequalities, then computes the actual determinant by independent fraction-free Bareiss elimination. Cases include 989 even cycles, 811 odd cycles, 711 a=1 profiles, and 699 cycles with two attachments. Each actual determinant is at least its explicit normalized mixed determinant, which in turn is at least the mixed DP minimum. These controls test the arithmetic lower model; they are not a claim that all random matrices have primitive residual or cyclic quotient.

## Next falsifiable question

Can the finite mixed-cycle prefix exclusion be upgraded to every even denominator by compressing ordinary runs and proving a finite family of parameter inequalities against the minimum-denominator reference, or can an unbounded even-D escape be constructed? Evidence required: finite motif enumeration plus exact symbolic inequalities (or a valid counterexample with primitive residual, distinct cyclic labels and positive dual). Next action: replace consecutive ordinary runs by one representative, keep their powers of 2D−1 and account for the cycle sign, then classify the finitely many placements of the two complementary specials. The odd double-two attached-cycle and unmatched witness cases remain separate.


---

## Source: [g2-quotient-complementarity-and-analytic-high-region.md](g2-quotient-complementarity-and-analytic-high-region.md)

Source blob: `bf30b90949e55fee4606769173d320b99744e659`.

# Complementary five-cycle quotient certificates and a larger analytic high region on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope and outcomes

Use the seven-dimensional normalized capacity family

$$w=(a,u,a,v,a,p,x,b,y,q,c,d),\qquad b=(p+q)/2,$$

with nonnegative variables, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. The graph is G₂ as defined in [the uniform weighted-C5 classification](g2-seven-dimensional-twin-classification-neighborhood.md): outer cycle 0–4, shadow 5+i adjacent to outer i−1,i+1 modulo five, vertex 10 adjacent to every shadow, vertex 11 adjacent to 3,5,6,8.

We establish a disjoint analytic extension: the entire region $3a+2b\ge1/2$ admits a fractional half of edge cost at most $1/50$, with strictness except at the known high weighted-cycle rectangle $a=1/5,b=c=d=0,u+x=v+y=1/5$. This strengthens the previous high-outer-layer guard $a\ge19/100$ and covers $a\ge1/6$ as a corollary.

We also establish finite exact quotient and direct-mask fixture coverage. There are exactly 20 five-cycle maps with three bad edges and none with fewer, after fixing a cycle rotation and identifying reflection. Their margin bounds cover 8,104 of 8,192 specified rational boxes. Restricted actual-edge mask templates improve the union to 8,187; extending to 616 further maps with four bad edges and ordered two-partial witnesses improves it to 8,191. The enlarged analytic high region certifies the final box, giving full coverage of these specific fixtures. Separately, restricted masks and the enlarged high region certify 11 of 35 frozen pending boxes from a different independent replay. These are scoped fixture results, **not** coverage of the entire seven-dimensional simplex or a substitute for its active independent verifier. No conclusion about arbitrary G₂ weights or Erdős problem 128 is inferred.

## 1. Enlarged analytic high region

Let $Q=a+b$, $\delta=c+d=1-5Q$, and $s=(p-q)/2$, so $p=b+s,q=b-s$. Assume $3a+2b\ge1/2$. Then

$$r=3a+2b-1/2=3Q-1/2-b\ge0,\quad Q\ge1/6,\quad 0\le\delta\le1/6,$$

and $r-a=2Q-1/2\le-1/10$, hence $r\le a$. Also $b\le3Q-1/2=1/10-3\delta/5$. The two explicit witnesses from the previous high-region proof use outer masses $(a,0,a,0,r)$ or $(r,0,a,0,a)$, shadows $(p,0,b,0,q)$, and full $c,d$ at 10,11. Their total mass is $1/2$ and all coordinates fit. At $s=0$ their common edge cost is

$$C_0=1/50-(7/50)\delta+(3/25)\delta^2-b^2+bd+3bc.$$

For $s\ge0$ take the first witness: its cost change $s(r+d-a)\le s(1/2-3Q)\le0$, since $d\le1-5Q$. For $s\le0$ take the second witness: its cost change $s(a+d-r)\le0$. Therefore it suffices to bound

$$C_0-1/50\le-7\delta/50+3\delta^2/25+3b\delta-b^2.$$

For fixed $\delta$, maximize the right side over $0\le b\le1/10-3\delta/5$. If $\delta\le1/21$, the unconstrained optimizer $b=3\delta/2$ is feasible, giving

$$\delta(-7/50+237\delta/100)\le-19\delta/700.$$

If $\delta\ge1/21$, the maximum occurs at $b=1/10-3\delta/5$, giving

$$-1/100+7\delta/25-51\delta^2/25<0,$$

since this quadratic has negative leading coefficient and discriminant $-2/625$. If $\delta=0$, the direct bound is $-b^2$, strict unless $b=0$. At the latter boundary $a=1/5$ and the exact weighted-twin argument in the predecessor paper gives equality only if $u+x=v+y=1/5$. This proves the claimed strengthened analytic region. In particular $a\ge1/6$ implies the guard, even when $b=0$.

## 2. Near-cycle quotient complementarity

For any assignment $f:V(G_2)\to\mathbb Z/5\mathbb Z$, call an original edge bad if its endpoint images are not adjacent in the cycle. The remaining edges lie in a five-cycle blow-up. Fix $f(10)=0$ by rotation and identify the reflection $f\mapsto-f$. A pruned depth-first exact enumeration assigns vertices in a fixed graph order and discards only when the number of already determined bad edges exceeds the chosen limit. An independent brute force checks all $5^{11}=48,828,125$ normalized assignments and canonicalizes reflection. Both enumerations agree on every retained map:

| Bad edges | Number of maps |
|---:|---:|
| 0 | 0 |
| 1 | 0 |
| 2 | 0 |
| 3 | 20 |
| 4 | 616 |

The twenty minimal-error maps yield 41 distinct vertex masks consisting of a union of two independent cycle classes. Including the 616 four-error maps yields 375 distinct masks. These families are useful because different maps place their few bad edges on different capacity coordinates, rather than requiring one quotient to work equally well everywhere.

For a capacity box, let $\ell_i,h_i$ be lower and upper vertex bounds (possibly rational), and let $L_j,H_j$ be their sums in cycle class $j$. For every normalized feasible point the largest independent pair mass is at least

$$t_0=\max\left(2/5,\max_j\{L_j+L_{j+2},\ 1-\sum_{k\notin\{j,j+2\}}H_k\}\right).$$

The weighted-cycle lemma from the predecessor paper gives a zero-cost quotient half if $t_0\ge1/2$, and otherwise cost at most $(t_0/2)(1/2-t_0)$; this is decreasing for $t_0\in[2/5,1/2]$. Any capacity-respecting lift pays at most $J=\sum_{ij\text{ bad}}h_i h_j$ additional cost. Thus the box is strictly certified whenever the quotient upper bound plus $J$ is below $1/50$. This is a whole-box bound valid for arbitrary real normalized points, not just fixture-center evaluation.

## 3. Actual-edge restricted-mask certificates

Let $S$ be a union of two independent cycle classes from any retained map. For the same box, the mass on $S$ is at least $t=\max(\sum_{i\in S}\ell_i,1-\sum_{i\notin S}h_i)$, so the worst residual is $R=\max(0,1/2-t)$. Write $J_S=\sum_{ij\in E,\ i,j\in S}h_i h_j$.

If the actual mass on $S$ is at least one half, use only vertices in $S$ at cost at most $J_S$. Otherwise saturate all vertices of $S$ and place the residual on an outside vertex $j$ with $\ell_j\ge R$. The actual cost is bounded by

$$J_S+R\sum_{i\in S:\ ij\in E}h_i.$$

This uses only actual edges, thus exploiting every missing quotient edge in the selected support. The same inequality certifies both the saturation and at-least-half cases. When two outside vertices $j,k$ are allowed, if $\ell_j+\ell_k\ge R$, assign residual greedily to $j$ up to its lower bound and then to $k$. Let $\alpha=\min(R,\ell_j)$, $\beta=R-\alpha$. The uniform upper bound is

$$J_S+\alpha\sum_{i\in S:ij\in E}h_i+\beta\sum_{i\in S:ik\in E}h_i+\mathbf1_{jk\in E}\alpha\beta.$$

For every actually needed residual at most $R$, both allocated masses are nondecreasing functions of it, so the displayed cost upper bound is safe even if $j,k$ are adjacent. Both rules are exact sufficient conditions for continuous box coverage; failure says nothing about the optimal half.

## 4. Exact fixture experiment

Generate two disjoint deterministic banks of 1,024 integer rational centers each (seeds 13 and 773). Choose $a+b\le2000$ in 10,000 scale, split the five outer/shadow masses, and choose the other coordinates to satisfy both normalization equations exactly. For each center create coordinate boxes of radii 0, 5, 20 and 50 on that scale, yielding 8,192 boxes. Scale vertex bounds by twice this denominator to represent $b=(p+q)/2$ exactly. All quotient and actual-edge inequalities then use integer products and strict integer threshold comparisons. Every successful template or quotient check also constructs a witness at the fixture center and verifies its mass, capacity and all original edge products; the inequalities above, not the center check alone, certify the entire box.

The fixed map is the one used in the previous low-neighborhood proof, with groups $V,B,C,A,D$. The prior analytic guards include the earlier high region, the $a=0$ face and both proved low-neighborhood criteria. Results are exact counts on these fixtures:

| Seed | Radius | Fixed quotient | All 20 quotients | All 20 outside prior guards | 41-mask templates | Union |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 0 | 835 | 1022 | 1012 | 1024 | 1024 |
| 13 | 5 | 834 | 1021 | 1019 | 1024 | 1024 |
| 13 | 20 | 822 | 1014 | 1014 | 1024 | 1024 |
| 13 | 50 | 808 | 1000 | 1000 | 1021 | 1022 |
| 773 | 0 | 843 | 1021 | 1015 | 1024 | 1024 |
| 773 | 5 | 839 | 1019 | 1016 | 1024 | 1024 |
| 773 | 20 | 824 | 1012 | 1011 | 1024 | 1024 |
| 773 | 50 | 790 | 995 | 995 | 1021 | 1021 |

Aggregates: fixed quotient 6,595; all 20 quotient bounds 8,104 (8,082 outside prior analytic guards); all 1,509 added over the fixed map are outside those guards. Restricted actual-edge single-partial templates alone cover 8,186; their union with quotient margins covers 8,187. The five uncovered boxes all have radius 50. The 636-map family (375 masks) closes one more. Ordered two-partial templates from that family close three more, and the remaining box has lower bounds $a=1704,p=302,q=0$ on scale 10,000, hence $3a+p+q=5414>5000$. It is wholly inside the enlarged analytic high region of Section 1. Thus every one of the 8,192 boxes has an exact certificate by this union, though the fixture set itself does not cover the full family.

A separate negative control copied the 35 pending boxes of an active independent replay at its 36,000,000-visit checkpoint. The active replay was not modified. The 20 global quotient-margin certificates cover zero of these large pending boxes. The restricted actual-edge template certifies eight (indices 0,1,4,5,12,13,33,34), two with zero cost bound. The enlarged analytic high region certifies five (indices 23,31,32,33,34). Overlap of two gives 11 of 35 distinct boxes. The other 24 remain uncovered by these particular tests. This control precludes interpreting the high random-fixture coverage as a uniform analytic proof or a replacement for the running exact verifier.

## Next falsifiable question

Can the 41 or 375 mask templates be selected by a small algebraic invariant (rather than testing the whole library), and can exact adaptive partitioning of the remaining capacity simplex using these template inequalities yield a substantially smaller independent certificate tree? The next evidence must preserve exact coverage and measure matched node counts and direct/analytic leaves on independent regions, with uncaptured boxes retained. No alteration to the currently running independent replay is required.

## Reproduction appendix

Save `enumerate.cpp` and `replay.cpp` below, compile with `g++ -O3 -std=c++17`, and run each to generate `maps.txt` and `maps-replay.txt`; sort and compare outputs. The four-bad-edge variants in a subdirectory `four` replace `array<unsigned long long,4>` by `array<unsigned long long,5>`, `bad>3` by `bad>4`, and the final count loop `i<4;++i` by `i<5;++i` in both programs. They must yield exactly 636 maps. Save the Python scripts with the listed filenames and the frozen frontier input; execute `python fixtures.py >fixtures.json`, `python missing.py >missing.json`, `python four-test.py >four-test.json`, and `python two-partial.py >two-partial.json`. Python standard library only; all comparisons are integer exact. The final analytic guard is checked by testing $3l_a+l_p+l_q\ge5000$ on scale 10,000.

### enumerate.cpp

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
using A=std::array<int,12>;
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
const A order={10,3,11,5,6,8,0,1,2,4,7,9};
A f;std::array<unsigned long long,4> totals{};
bool good(int a,int b){int d=(a-b+5)%5;return d==1||d==4;}
void dfs(int pos,int bad){if(bad>3)return;if(pos==12){A reflect;for(int i=0;i<12;++i)reflect[i]=(5-f[i])%5;if(reflect<f)return;int check=0;for(auto [u,v]:E)check+=!good(f[u],f[v]);assert(check==bad);++totals[bad];std::cout<<bad;for(int v:f)std::cout<<' '<<v;std::cout<<'\n';return;}int v=order[pos];for(int c=0;c<(pos==0?1:5);++c){int extra=0;for(auto [a,b]:E){int w=a==v?b:b==v?a:-1;if(w>=0&&f[w]>=0&&!good(c,f[w]))++extra;}f[v]=c;dfs(pos+1,bad+extra);f[v]=-1;}}
int main(){f.fill(-1);dfs(0,0);for(int i=0;i<4;++i)std::cerr<<i<<' '<<totals[i]<<'\n';}
```

### replay.cpp

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
using A=std::array<int,12>;
int main(){const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{1,5},{4,5},{2,6},{0,6},{3,7},{1,7},{4,8},{2,8},{0,9},{3,9},{5,10},{6,10},{7,10},{8,10},{9,10},{3,11},{5,11},{6,11},{8,11}};A f{};std::array<unsigned long long,4> count{};const int total=48828125;for(int k=0;k<total;++k){int x=k;for(int i=0;i<12;++i)if(i!=10){f[i]=x%5;x/=5;}bool canonical=true;for(int i:f){int r=(5-i)%5;if(i<r)break;if(i>r){canonical=false;break;}}if(!canonical)continue;int bad=0;for(auto [u,v]:E){int d=(f[u]+5-f[v])%5;if(d!=1&&d!=4&&++bad>3)break;}if(bad>3)continue;++count[bad];std::cout<<bad;for(int i:f)std::cout<<' '<<i;std::cout<<'\n';}for(int i=0;i<4;++i)std::cerr<<i<<' '<<count[i]<<'\n';}
```

### fixtures.py (frozen frontier version)

```python
import random,json
from pathlib import Path
E=[(0,1),(1,2),(2,3),(3,4),(0,4),(5,1),(5,4),(6,2),(6,0),(7,3),(7,1),(8,4),(8,2),(9,0),(9,3),(10,5),(10,6),(10,7),(10,8),(10,9),(11,3),(11,5),(11,6),(11,8)]
F=[tuple(map(int,l.split()[1:])) for l in Path('maps.txt').read_text().splitlines()];assert len(F)==20
bad=[[(u,v) for u,v in E if (f[u]-f[v])%5 not in [1,4]] for f in F];assert all(len(e)==3 for e in bad)
fixed=(2,2,4,0,4,3,3,1,3,1,2,4);fixed=tuple((x-fixed[10])%5 for x in fixed);fixed=min(fixed,tuple(-x%5 for x in fixed));base=F.index(fixed)
def w2(v):
 a,p,q,u,z,x,y,c,d=v;return (2*a,2*u,2*a,2*z,2*a,2*p,2*x,p+q,2*y,2*q,2*c,2*d)
def prove(l,h,f,edges,D):
 lo=w2(l);hi=w2(h);L=[0]*5;H=[0]*5
 for i,g in enumerate(f):L[g]+=lo[i];H[g]+=hi[i]
 t=max(2*D//5,max(max(L[i]+L[(i+2)%5],D-sum(H[k] for k in range(5) if k not in (i,(i+2)%5))) for i in range(5)))
 t=min(D,t);J=sum(hi[i]*hi[j] for i,j in edges)
 numerator=4*J+(0 if 2*t>=D else t*(D-2*t));return 50*numerator<4*D*D

def guard(l,h,S):
 # Existing high theorem, a=0 face, v4 and expanded low-neighborhood criteria.
 return l[0]>=1900*S or h[0]==0 or (h[0]<=10*S and h[3]<=10*S and l[1]+l[2]>=2200*S) or (h[0]<=25*S and h[3]<=500*S and l[1]+l[2]>=2200*S and l[2]>=500*S)
def center_witness(v,f,D):
 w=w2(v);G=[0]*5
 for i,g in enumerate(f):G[g]+=w[i]
 assert sum(G)==D
 i=max(range(5),key=lambda j:G[j]+G[(j+2)%5]);j=(i+2)%5;t=G[i]+G[j];hG=[0]*5
 if 2*t>=D:
  hG[i]=min(G[i],D//2);hG[j]=D//2-hG[i];assert hG[j]<=G[j]
 else:
  hG[i],hG[j]=G[i],G[j];r=D//2-t;neighbor=(i-1)%5 if G[i]<=G[j] else (j+1)%5;assert r<=G[neighbor];hG[neighbor]=r
 h=[]
 for i,g in enumerate(f):z=min(w[i],hG[g]);h.append(z);hG[g]-=z
 assert sum(h)==D//2 and all(0<=z<=cap for z,cap in zip(h,w)) and not any(hG)
 cost=sum(h[i]*h[j] for i,j in E);assert 50*cost<D*D

def sample(rng):
 while True:
  t=rng.randrange(2001);a=rng.randrange(t+1);b=t-a
  if a<=1900:break
 p=rng.randrange(2*b+1);q=2*b-p;c=rng.randrange(10001-5*t);d=10000-5*t-c
 cuts=[0]+sorted(rng.randrange(2*t+1) for _ in range(3))+[2*t];u,z,x,y=[cuts[i+1]-cuts[i] for i in range(4)]
 v=(a,p,q,u,z,x,y,c,d);assert 10*a+5*p+5*q+2*c+2*d==20000 and -2*a-p-q+u+z+x+y==0;return v

def count_box(l,h,v=None,S=1):
 hit=[i for i,(f,e) in enumerate(zip(F,bad)) if prove(l,h,f,e,20000*S)]
 if hit and v is not None:center_witness(v,F[hit[0]],20000*S)
 return hit,guard(l,h,S)

seen=set();out={'fixed_map_index':base,'map_count':len(F),'banks':[]}
for seed in [13,773]:
 rng=random.Random(seed);centers=[]
 while len(centers)<1024:
  v=sample(rng)
  if v in seen:continue
  seen.add(v);centers.append(v)
 rec={'seed':seed,'centers':len(centers),'radius':[]}
 for r in [0,5,20,50]:
  o={'r':r,'boxes':0,'guard':0,'fixed':0,'all20':0,'all20_outside_guard':0,'additional_over_fixed':0,'additional_over_fixed_outside_guard':0,'map_hits':[0]*20}
  for v in centers:
   l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);hit,g=count_box(l,h,v);o['boxes']+=1;o['guard']+=g;o['fixed']+=base in hit;o['all20']+=bool(hit);o['all20_outside_guard']+=bool(hit) and not g;o['additional_over_fixed']+=bool(hit) and base not in hit;o['additional_over_fixed_outside_guard']+=bool(hit) and base not in hit and not g
   for i in hit:o['map_hits'][i]+=1
  rec['radius'].append(o)
 out['banks'].append(rec)
# Copy an independently active root-replay frontier as held-out, without altering it.
p=Path('frontier-fixture.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));assert hdr[1]+1==2*(hdr[2]+hdr[3]+hdr[6])+hdr[7] and len(p)-1==hdr[7];Path('frontier-fixture.txt').write_text('\n'.join(p)+'\n')
rec={'header':hdr,'boxes':0,'guard':0,'fixed':0,'all20':0,'additional_over_fixed_outside_guard':0,'certified':[]}
for idx,row in enumerate(p[1:]):
 z=list(map(int,row.split()));assert len(z)==19;l=z[:9];h=z[9:18];S=z[18];hit,g=count_box(l,h,S=S);rec['boxes']+=1;rec['guard']+=g;rec['fixed']+=base in hit;rec['all20']+=bool(hit);rec['additional_over_fixed_outside_guard']+=bool(hit) and base not in hit and not g
 if hit:rec['certified'].append({'index':idx,'maps':hit,'guard':g,'scale':S})
out['frontier']=rec
print(json.dumps(out,indent=2))
```

### missing.py

```python
from pathlib import Path
import json,random
# Import only the function and constant definitions, not the fixture runner.
exec(Path('fixtures.py').read_text().split('seen=set();')[0])
PAIRS=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F for g in range(5)})
ADJ=[set() for _ in range(12)]
for i,j in E:ADJ[i].add(j);ADJ[j].add(i)
def template(l,h,D):
 lo=w2(l);hi=w2(h)
 for S in PAIRS:
  C=set(S);R=[i for i in range(12) if i not in C]
  t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,D//2-t)
  J=sum(hi[i]*hi[j] for i,j in E if i in C and j in C)
  if 50*J>=D*D:continue
  if not r:return S,None,J
  for v in R:
   if lo[v]<r:continue
   K=J+r*sum(hi[i] for i in S if i in ADJ[v]);
   if 50*K<D*D:return S,v,K
 return None

def check_center(v,cert,D):
 w=w2(v);S,j,upper=cert;h=[0]*12;t=sum(w[i] for i in S)
 if t>=D//2:
  r=D//2
  for i in S:h[i]=min(r,w[i]);r-=h[i]
 else:
  for i in S:h[i]=w[i]
  assert j is not None;h[j]=D//2-t
 assert sum(h)==D//2 and all(0<=z<=cap for z,cap in zip(h,w));cost=sum(h[i]*h[j] for i,j in E);assert cost<=upper and 50*cost<D*D

seen=set();out={'distinct_pair_masks':len(PAIRS),'banks':[]}
for seed in [13,773]:
 rng=random.Random(seed);centers=[]
 while len(centers)<1024:
  v=sample(rng)
  if v in seen:continue
  seen.add(v);centers.append(v)
 rec={'seed':seed,'radius':[]}
 for r in [0,5,20,50]:
  o={'r':r,'boxes':0,'map_bound':0,'template':0,'union':0,'new_template':0,'new_outside_guard':0,'remaining_examples':[]}
  for v in centers:
   l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);hit=any(prove(l,h,f,e,20000) for f,e in zip(F,bad));cert=template(l,h,20000)
   o['boxes']+=1;o['map_bound']+=hit;o['template']+=bool(cert);o['union']+=hit or bool(cert);o['new_template']+=bool(cert) and not hit;o['new_outside_guard']+=bool(cert) and not hit and not guard(l,h,1)
   if cert:check_center(v,cert,20000)
   if not hit and not cert:o['remaining_examples'].append(list(v))
  rec['radius'].append(o)
 out['banks'].append(rec)
p=Path('frontier-fixture.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));rec={'header':hdr,'boxes':0,'template':0,'certified':[]}
for idx,row in enumerate(p[1:]):
 z=list(map(int,row.split()));l=z[:9];h=z[9:18];S=z[18];cert=template(l,h,20000*S);rec['boxes']+=1;rec['template']+=bool(cert)
 if cert:rec['certified'].append({'index':idx,'pair':cert[0],'partial':cert[1],'scale':S,'upper':cert[2]})
out['frontier']=rec
print(json.dumps(out,indent=2))
```

### four-test.py

```python
from pathlib import Path
import json
exec(Path('missing.py').read_text().split('\nseen=set();')[0])
F4=[tuple(map(int,l.split()[1:])) for l in Path('four/maps.txt').read_text().splitlines()];B4=[[(u,v) for u,v in E if (f[u]-f[v])%5 not in (1,4)] for f in F4];assert len(F4)==636 and sum(len(e)==4 for e in B4)==616
PAIRS=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F4 for g in range(5)})
old=json.loads(Path('missing.json').read_text());res={'maps':len(F4),'pair_masks':len(PAIRS),'cases':[]}
for bank in old['banks']:
 for rec in bank['radius']:
  r=rec['r']
  for v in rec['remaining_examples']:
   l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);hit=[i for i,(f,e) in enumerate(zip(F4,B4)) if prove(l,h,f,e,20000)];cert=template(l,h,20000)
   if hit:center_witness(v,F4[hit[0]],20000)
   if cert:check_center(v,cert,20000)
   res['cases'].append({'seed':bank['seed'],'radius':r,'point':v,'map_hits':hit,'template':None if cert is None else {'mask':cert[0],'partial':cert[1],'upper':cert[2]}})
print(json.dumps(res,indent=2))
```

### two-partial.py

```python
from pathlib import Path
import json
exec(Path('missing.py').read_text().split('\nseen=set();')[0])
F4=[tuple(map(int,l.split()[1:])) for l in Path('four/maps.txt').read_text().splitlines()]
PAIRS4=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F4 for g in range(5)})
ALL=[tuple(i for i in range(12) if m>>i&1) for m in range(4096)]
def two(l,h,D,masks):
 lo=w2(l);hi=w2(h)
 for S in masks:
  C=set(S);R=[i for i in range(12) if i not in C]
  t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,D//2-t)
  J=sum(hi[i]*hi[j] for i,j in E if i in C and j in C)
  if 50*J>=D*D:continue
  if not r:return S,[],J
  for j in R:
   if lo[j]>=r:
    cost=J+r*sum(hi[i] for i in S if i in ADJ[j]);
    if 50*cost<D*D:return S,[j],cost
   for k in R:
    if j==k or lo[j]+lo[k]<r:continue
    a=min(lo[j],r);b=r-a
    cost=J+a*sum(hi[i] for i in S if i in ADJ[j])+b*sum(hi[i] for i in S if i in ADJ[k])+int(k in ADJ[j])*a*b
    if 50*cost<D*D:return S,[j,k],cost
 return None

def check(v,l,cert,D):
 w=w2(v);lo=w2(l);S,extra,up=cert;h=[0]*12;t=sum(w[i] for i in S)
 if t>=D//2:
  r=D//2
  for i in S:h[i]=min(r,w[i]);r-=h[i]
 else:
  for i in S:h[i]=w[i]
  r=D//2-t
  for j in extra:h[j]=min(lo[j],r);r-=h[j]
  assert r==0
 assert sum(h)==D//2 and all(0<=z<=cap for z,cap in zip(h,w));cost=sum(h[i]*h[j] for i,j in E);assert cost<=up and 50*cost<D*D

old=json.loads(Path('four-test.json').read_text());out=[]
for rec in old['cases']:
 if rec['map_hits'] or rec['template']:continue
 v=rec['point'];r=rec['radius'];l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);r1=two(l,h,20000,PAIRS4);r2=two(l,h,20000,ALL) if not r1 else None
 for cert in (r1,r2):
  if cert:check(v,l,cert,20000)
 out.append({'seed':rec['seed'],'point':v,'restricted_two':r1,'all_masks_two':r2})
print(json.dumps(out,indent=2))
```

### frontier-fixture.txt

```text
1900 36000000 17374210 0 1999999980000 491209 625773 35
0 0 0 0 0 0 0 5000 0 1900 4000 4000 4000 4000 4000 4000 10000 10000 1
0 0 0 0 0 0 0 0 5000 1900 4000 4000 4000 4000 4000 4000 5000 10000 1
0 2000 0 0 0 0 0 0 0 1900 4000 4000 4000 4000 4000 4000 5000 5000 1
0 0 2000 0 0 0 0 0 0 1900 2000 4000 4000 4000 4000 4000 5000 5000 1
950 0 0 0 0 0 0 2500 0 1900 2000 2000 4000 4000 4000 4000 5000 5000 1
950 0 0 0 0 0 0 0 2500 1900 2000 2000 4000 4000 4000 4000 2500 5000 1
950 0 0 2000 0 0 0 0 0 1900 2000 2000 4000 4000 4000 4000 2500 2500 1
950 0 0 0 2000 0 0 0 0 1900 2000 2000 2000 4000 4000 4000 2500 2500 1
950 0 0 0 0 2000 0 0 0 1900 2000 2000 2000 2000 4000 4000 2500 2500 1
950 0 0 0 0 0 2000 0 0 1900 2000 2000 2000 2000 2000 4000 2500 2500 1
950 1000 0 0 0 0 0 0 0 1900 2000 2000 2000 2000 2000 2000 2500 2500 1
950 0 1000 0 0 0 0 0 0 1900 1000 2000 2000 2000 2000 2000 2500 2500 1
1425 0 0 0 0 0 0 1250 0 1900 1000 1000 2000 2000 2000 2000 2500 2500 1
1425 0 0 0 0 0 0 0 1250 1900 1000 1000 2000 2000 2000 2000 1250 2500 1
1425 0 0 1000 1000 1000 0 0 0 1900 1000 1000 2000 2000 2000 2000 1250 1250 1
1425 0 0 1000 1000 0 1000 0 0 1900 1000 1000 2000 2000 1000 2000 1250 1250 1
1425 500 0 1000 1000 0 0 0 0 1900 1000 1000 2000 2000 1000 1000 1250 1250 1
1425 0 500 1000 1000 0 0 0 0 1900 500 1000 2000 2000 1000 1000 1250 1250 1
1662 0 0 1000 1000 0 0 0 0 1900 500 500 2000 2000 1000 1000 1250 1250 1
1425 0 0 1000 1000 0 0 625 0 1662 500 500 2000 2000 1000 1000 1250 1250 1
1425 0 0 1000 1000 0 0 0 625 1662 500 500 2000 2000 1000 1000 625 1250 1
1425 0 0 1500 1500 500 0 0 0 1662 500 500 2000 2000 1000 1000 625 625 1
1425 0 0 1500 1500 0 500 0 0 1662 500 500 2000 2000 500 1000 625 625 1
1543 250 250 1500 1500 0 0 0 0 1662 500 500 2000 2000 500 500 625 625 1
1425 250 250 1500 1500 0 0 312 0 1543 500 500 2000 2000 500 500 625 625 1
1425 250 250 1500 1500 0 0 0 312 1543 500 500 2000 2000 500 500 312 625 1
1425 250 250 1750 1500 0 0 0 0 1543 500 500 2000 2000 500 500 312 312 1
1425 250 250 1500 1750 0 0 0 0 1543 500 500 1750 2000 500 500 312 312 1
1425 250 250 1500 1500 250 0 0 0 1543 500 500 1750 1750 500 500 312 312 1
1425 250 250 1500 1500 0 250 0 0 1543 500 500 1750 1750 250 500 312 312 1
1425 375 250 1500 1500 0 0 0 0 1543 500 500 1750 1750 250 250 312 312 1
1490 250 394 1500 1500 0 0 156 156 1543 375 500 1750 1750 250 250 312 312 1
1490 250 394 1656 1562 62 62 156 0 1543 375 500 1750 1750 250 250 312 156 1
1516 312 394 1562 1656 156 156 156 0 1543 375 500 1656 1750 250 250 312 156 1
1490 312 394 1562 1656 156 156 156 0 1516 375 500 1656 1750 250 250 312 156 1
```

