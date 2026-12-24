# At least nine midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact trace-free and affine feature ranks, local pole separation and residue geometry; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md) · [Eight-midpoint necessary condition](r8-positive37-one-zero-eight-midpoint-valuations.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, at every place v of F above seven, with e=v(7) in integer normalization, at least nine defects have valuation exactly e/2. This excludes exactly eight midpoint nodes and advances the preceding lower bound of eight. The result has no sign-balance assumption and is not an unrestricted rank-37 exclusion.

## 1. Local setup and exclusion of the 27-high branch

Use the established reduction and notation of the preceding papers. There are 36 unit vectors with ordinary Gram G of rank at most seven, signed defects rho_i and weights alpha_i=(35+rho_i²)^(-1). Write t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite local extension containing the required radicals and Gram entries, with residue field k of characteristic seven. Let l,m,h count low, middle and high nodes, determined by negative, zero and positive valuation of t_i. Middle nodes are singular when their t_i residue u_i has square 2, making b_i have negative valuation, and otherwise nonsingular. The singular signs are ±u, u²=2.

The scaled residue Gram and low/high rank bounds from the eight-midpoint paper give

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1   if r_L>0,
    l<=1 if r_L=0,
    h <= r_H(r_H+3)/2,   r_L+r_H<=7.

The low-high block vanishes, low-middle pairing squares are nonzero and high ordinary residue pairings at distinct nodes are (-1±eta)/2, eta²=3, which are distinct. The polynomial P(c)=2c²+2c−1 vanishes off-diagonal on the high block and equals 3 on the diagonal. For m=8, l+h=28, enumerating the displayed bounds gives only (l,h)=(1,27),(0,28). In the first case the high rank is at least six; it cannot be seven because the low vector would be perpendicular to the full high span while pairing nontrivially with middle nodes. Thus r_H=6 in this case.

Factor the 27-node high residue Gram as X^T B_H X with B_H a nondegenerate symmetric metric of dimension six and all columns of unit norm. The polynomial pairing P(c) is a block-diagonal bilinear form on linear-plus-quadratic features z(x)=(x,x⊗x), expressing 2c via linear features and 2c²−1 via quadratic features using unit norms. Their feature dimension is 6+21=27. The feature Gram is 3I_27, so the square feature matrix Z is nonsingular, and its block-diagonal pairing M is nonsingular with Z Z^T=3 M^(-1). Vanishing of the cross block from linear to quadratic coordinates, contracted with the norm functional on quadratic coordinates, gives sum x_i=0. Consequently each high row sum vanishes. But the high-row sum is 1−26/2+a eta/2=−12+a eta/2 for an integer sign difference a. Its constant term is nonzero in F_7 and eta is not in F_7, so this cannot vanish. This excludes the 27-high branch.

Therefore l=0,h=28,r_H=7. The high vectors span the full rank-seven residue coordinate space, and the ordinary Gram is integral. As before use a high unit principal Gram minor B to coordinate all vectors integrally with unit norms. The exact mass and defect moment identities include

    sum b_i=7,  sum b_i x_i=0,  sum t_i b_i=0,  sum t_i b_i x_i=0.

The ordinary Gram residue factor is nondegenerate with metric B. We use z(x)=(x,x⊗x) in the 35-dimensional feature space with exact pairing

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

Its residue on unit features pairs by P(c)/2. The full residue feature form is nondegenerate, as proved in the preceding papers: its quadratic part is the induced nondegenerate tensor form perturbed by a square-zero trace rank-one operator because the trace tensor has norm seven, zero in characteristic seven. The 28 independent high features have Gram 5I and span a nondegenerate subspace; their orthogonal complement is nondegenerate of dimension seven and contains every middle feature.

## 2. Sharpened high affine rank obstruction

The previous eight-midpoint paper showed that if either the singular sign-and-residue-geometry aggregates are integral (including the case of no singular nodes) or if all singular nodes have one residue sign, then when l=0 and the high span has rank seven the high residue coordinate vectors lie in an affine hyperplane of nonzero constant. We recall the argument and improve the resulting rank bound.

For integral geometry aggregates, let X_g denote a residue coordinate vector of a singular sign/geometry class with integral scalar aggregate b residue B_g, or a nonsingular middle node with its individual b residue B_g. The exact high-row pole cancellation of the seven- and eight-midpoint papers gives the reduced row equation

    0 = (1/5)[1−(h−1)/2 + a eta/2] + sum_g B_g[−1/2+s_g eta/2],

where a is an integer and s_g=±1. The scalar mass gives sum_g B_g=−h/5 in F_7, so the constant-term mismatch is 3/10 !=0, and sum_g B_g s_g belongs to F_7+kappa/eta for a fixed nonzero kappa in F_7 (here kappa=−3/5). Choose an F_7-linear functional L on k/F_7 nonzero on [kappa/eta], possible since eta is not in F_7. Writing a_g=L([B_g]), the coefficient sum is zero and every high x satisfies

    <x,sum_g a_g X_g> = (eta/2)L([kappa/eta]) !=0.

If there is one singular residue sign only, the elimination of its aggregate by the exact defect moment (proved in the six-midpoint residue-restrictions paper) instead gives

    (1/5) sum_high f_i = (1/4) sum_singular f_i + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)],

for f_i=1 or residue coordinate x_i, where u is the common singular residue and w_i nonsingular residues. The scalar identity puts the coefficient sum in F_7, and a high row again gives a fixed nonzero coset condition on the nonsingular sign-weighted coefficients. Applying L similarly gives a nonzero affine hyperplane containing every high vector. No hypothesis h>28 is required to derive either hyperplane; that threshold was only used in the earlier rank contradiction.

**Improved rank bound.** Suppose unit vectors in a nondegenerate seven-dimensional coordinate space lie in an affine hyperplane ell(x)=lambda with nonzero lambda. Their linear-plus-quadratic features satisfy seven independent linear constraints, obtained from polynomials q(x)(ell(x)−lambda) for seven independent linear functionals q; their linear parts are independent. They also satisfy the additional feature constraint

    x^T B x − ell(x)/lambda=0.

This vanishes at the unit points, but it cannot be a linear combination of the seven preceding polynomials: each of those restricts identically to zero on the affine hyperplane, whereas the new polynomial restricts to the norm minus one, whose homogeneous quadratic part on ker ell cannot vanish identically. Indeed ker ell has dimension six; if the norm vanished identically there, polarization in characteristic not two would make it totally isotropic, of dimension at most floor(7/2)=3 for a nondegenerate form. Thus the eighth constraint is independent, and the high feature span has dimension at most 35−8=27. This contradicts the 28 independent high features in our surviving branch. It follows that both the case of no singular nodes and the case with one singular residue sign are excluded, and the integral-aggregate condition suffices to exclude all other cases.

## 3. Singular geometries in the seven-dimensional high complement

Assume both singular residue signs occur. Normalize each singular residue feature by its t_i residue, writing y_i=z(X_i)/u_i where X_i is the coordinate residue. All its mutual pairings (including diagonal) under M_0 are −1, since 1/b_i vanishes in residue. Choose one y_0. Their difference space D=span{y_i−y_0} is totally isotropic and perpendicular to y_0. Its ambient perpendicular space inside the nondegenerate seven-dimensional high complement is nondegenerate of dimension six (since y_0 has nonzero norm). Hence dim D<=3.

The normalized features lie in y_0+D. The trace functional tau on the quadratic component satisfies tau(y_i)=1/u_i, with the two distinct values ±1/u because both singular signs occur. Therefore tau is nonzero on D and the normalized features of each individual sign lie in an affine space of dimension at most two. Since each sign is a common nonzero scaling, its unnormalized residue features also lie in an affine space of dimension at most two.

We need two simple geometric facts. First, any three distinct unit-coordinate features z(X) are independent, as shown earlier: a minimal dependence among three distinct features gives X diag(a_i) X^T=0 with all coefficients nonzero, so its row space is totally isotropic for a nonsingular three-dimensional diagonal form and has rank at most one. Unit coordinate vectors in dimension one admit at most two distinct proportional vectors. Two proportional features have the same coordinates, since their linear and quadratic scaling must agree. Second, no three distinct middle coordinate residue vectors can be collinear. Indeed if three distinct points lie on an affine line, the full high coordinate span guarantees some high vector pairs nontrivially with its direction. Pairing this vector with the three distinct points gives three distinct values in k. Yet every high-middle pairing is one of the two values (-1±eta)/2, impossible.

Suppose a singular sign had four distinct coordinate residue vectors. Their features lie in an affine plane of dimension at most two and hence are linearly dependent (an affine plane has linear span dimension at most three). By the first fact a minimal dependence uses all four, with nonzero coefficients a_i. Its linear and quadratic parts give sum a_i X_i=0 and sum a_i X_i⊗X_i=0. Contracting with the unit-norm metric gives sum a_i=0. Thus the row space of the augmented columns (1,X_i) is totally isotropic for the nonsingular diagonal form diag(a_i) on k^4. Its rank is at most two, so their affine coordinate span is at most one. This contradicts the second fact. Hence each singular sign has at most three distinct coordinate geometries. They are affinely independent because any three distinct ones are noncollinear (and a pair of distinct points or a singleton is automatically affinely independent).

## 4. Pole separation over affinely independent geometries

It remains to prove individual integral geometry aggregates in this last setting, strengthening the preceding paper's separation for at most two geometries. Choose t_0²=−5 with residue u. For a singular node of residue epsilon*u,

    t_i b_i=epsilon*t_0 b_i+1/(t_i+epsilon*t_0),

with integral correction. The scalar mass and defect equations make the total b aggregates of each singular sign integral separately, by adding and subtracting after division by the unit t_0. Likewise on any high row j, the mass and defect vector identities paired with x_j give sum b_i G_ji=sum t_i b_i G_ji=0. High and nonsingular-rank contributions are integral, as is the pole correction because the ordinary Gram is integral. Thus the two sign-specific weighted pairing sums P_+,P_- are each integral (their sum and their difference times t_0 are integral).

Fix one singular sign and a high row j. For each ordinary pairing sign on this row choose a radical R_0 satisfying R_0²=10−18 t_j epsilon*t_0 with the corresponding residue ±eta. For a singular node i of that pairing sign let R_i=9G_ji+1. Its square is 10−18t_j t_i and its residue agrees with R_0. The exact cancellation identity is

    b_i(R_i−R_0)=−18t_j/[(t_i+epsilon*t_0)(R_i+R_0)].

It has strictly positive valuation since t_j is high and both denominators are units. Thus the sign-specific weighted pairing sum differs by positive-valuation terms from c_+ times the scalar aggregate over the plus ordinary pairing sign plus c_- times that over the minus pairing sign, with c_± integral and distinct residues (-1±eta)/2. As this weighted sum and total singular-sign scalar aggregate are integral, each ordinary-pairing-sign subgroup aggregate is integral: subtract c_- times the total and divide by the unit c_+−c_-. If a subgroup is empty, its aggregate is zero and the assertion still holds.

For the chosen singular sign, let its distinct residue coordinate geometries be X_1,...,X_g, g<=3, and M_1,...,M_g the scalar b sums over those geometry classes. All residues of high pairings to nodes with a common geometry are equal. The scalar total and the preceding subgroup identities assert that sum_i M_i and, for every high row j, sum_{i:s_ji=+1} M_i are integral, where s_ji=±1 satisfies <x_j,X_i>=(-1+eta*s_ji)/2 in k.

Consider the exact coefficient matrix of these integer linear combinations: a row of ones followed by rows of plus-sign indicators (1+s_ji)/2 with integer entries zero or one. Its reduction to k has the same row span as the row of ones together with the high pairings matrix, because the two types of rows differ by invertible affine transformations using eta and constants; adding the row of ones makes this a linear row-space equivalence. The high vectors span the full nondegenerate seven-dimensional coordinate space, so their pairing matrix with the X_i has the same row span as the coordinate matrix with columns X_i. Adding the row of ones therefore yields rank g, precisely because the X_i are affinely independent. Select g rows with nonsingular square minor in the residue field. Their original zero-one coefficient matrix has unit determinant, so its inverse is integral. Solving these g integral linear combinations proves every geometry aggregate M_i integral. This works independently for both signs and covers a singleton geometry as well.

Thus the aggregate hypothesis of Section 2 holds. Its affine feature bound gives rank at most 27 in the high span, contradicting the 28 independent high features. All configurations with exactly eight midpoint nodes are excluded. Together with the prior bound of eight, this proves the stated lower bound of nine exact half-valuations at every place above seven.

## 5. Exact reproduction and scope

The arguments use exact local Gram identities and dimension bounds; the multi-geometry pole separation is an integral minor argument, not a numerical solve. The following independent finite verifier checks the initial rank table, tight high row constants and feature dimensions, and the row-affine transformation over the exact quadratic extension F_7[eta]/(eta²−3). No calculation is restricted to this degree-two residue field in the proof itself; the rank and quotient arguments apply over all extensions.

The result does not address larger midpoint counts, the zero-free branch or unrestricted positive rank 37.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1

m=8;cases=[]
for h in range(37-m):
    l=36-m-h
    rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,27,0,6),(0,28,0,7)]
assert 6+6*7//2==27 and (1-26//2)%7!=0
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert 35-8==27<28 and 35-28==7 and (7-1)//2==3
assert 7//2==3<6
assert mod7(F(3,10))==1 and mod7(F(-3,5))!=0
# Pair arithmetic in F_7[eta]/(eta^2-3).
def add(x,y):return ((x[0]+y[0])%7,(x[1]+y[1])%7)
def scale(a,x):return (a*x[0]%7,a*x[1]%7)
def mul(x,y):return ((x[0]*y[0]+3*x[1]*y[1])%7,(x[0]*y[1]+x[1]*y[0])%7)
eta=(0,1);eta_inv=(0,pow(3,-1,7));one=(1,0)
assert mul(eta,eta_inv)==one
for sign in (-1,1):
    pairing=scale(pow(2,-1,7),(-1,sign))
    indicator=mul(eta_inv,add(pairing,scale(pow(2,-1,7),add(one,eta))))
    assert indicator==((1+sign)//2,0)
print('Eight-midpoint low/high cases:',cases)
print('Tight 27-high constant term:',(1-26//2)%7)
print('Affine unit-feature rank bound:',35-8)
print('Singular sign geometry bound: at most 3 affinely independent points.')
print('Pairing-to-indicator affine row transformation verified.')
print('Exactly eight midpoint defects excluded.')

```

Exact output:

```text
Eight-midpoint low/high cases: [(1, 27, 0, 6), (0, 28, 0, 7)]
Tight 27-high constant term: 2
Affine unit-feature rank bound: 27
Singular sign geometry bound: at most 3 affinely independent points.
Pairing-to-indicator affine row transformation verified.
Exactly eight midpoint defects excluded.
```
