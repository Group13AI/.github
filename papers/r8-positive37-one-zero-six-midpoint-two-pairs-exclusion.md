# Exclusion of two opposite singular pairs and two nonsingular midpoint defects in one-zero positive R8

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local feature relation and affine-plane obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the signed defects of a hypothetical one-zero positive R8 representation, suppose exactly six defects have valuation e/2, e=v(7). The case of two singular midpoint nodes of each opposite residue sign and two nonsingular midpoint nodes is impossible. Combined with the preceding six-midpoint restrictions, only the singular sign-count patterns (2,4) and (3,3), with all six midpoint nodes singular, remain, up to sign exchange. This is a partial local exclusion; the lower bound remains six midpoint defects and unrestricted positive rank 37 remains open.

## 1. Local setup and repeated pole pairs

Use the previous six-midpoint residue-restriction paper's setup and exact feature equations. There are zero low, six middle and thirty high nodes. Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1). Work in the residue field k of an appropriate finite local extension, of characteristic seven. The ordinary Gram is integral and the high residue span has rank seven, permitting integral coordinates with metric B (chosen using a unit seven-by-seven high principal Gram minor). We use capital letters for residue coordinate vectors, all of unit norm. The feature vectors z(x)=(x,x⊗x) have the block-diagonal pairing M_0 satisfying exactly

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

Its reduced value on unit features is P(c)/2, where P(c)=2c²+2c−1. Thus middle pairings satisfy P(c_ij)=−2u_i u_j, where u_i is the residue of t_i, and every distinct pair involving a high node has c=(-1±eta)/2, eta²=3. The thirty high features span a nondegenerate subspace (Gram 5I) of the nondegenerate 35-dimensional feature space. The middle features lie in its five-dimensional orthogonal complement. The exact scalar, linear and quadratic mass and defect-weighted moments are as in the preceding paper.

Label the singular sign groups by residues +u and −u where u²=2. Each has two nodes, whose coordinate residues coincide by integral separate scalar and vector pole sums. Name these repeated vectors A and B, respectively. They are distinct since their feature norm is 5 but cross pairing is 2. Name the nonsingular residue coordinate vectors C,D, with defect residues k_0 u and l_0 u where k_0,l_0!=0,±1. Their b residues are W_k=1/[2(k_0²−1)], W_l=1/[2(l_0²−1)].

The singular scalar aggregates B_A,B_B are integral. Since the high mass residue is 30/5=6, and the opposite-sign pole correction terms cancel in the defect sum (two of each), their scalar residues satisfy

    B_A+B_B=1−W_k−W_l,
    B_A−B_B=−k_0 W_k−l_0 W_l.

For each singular pair define tangent features w_A,w_B using the integral feature difference b_1(z(x_1)−z(x_2)) reduced at the place. This is integral because the pair scalar and vector sums are integral and the quadratic difference factors. Their linear components d_A,d_B are tangent (<A,d_A>=<B,d_B>=0) and quadratic components A⊗d_A+d_A⊗A and B⊗d_B+d_B⊗B. Their pairings with high features vanish since b_1(t_1−t_2) reduces to the reciprocal of the pair's residue ±u, and high t_i have positive valuation. Thus these tangents also lie in the five-dimensional complement.

## 2. Exact dependence in the five-dimensional feature complement

The exact feature pairing gives the tangent norms as −B_A−1/u² and −B_B−1/u². Using the scalar sums and u²=2, they equal

    n_A=6+2/(k_0−1)+2/(l_0−1),
    n_B=6−2/(k_0+1)−2/(l_0+1).

Own-group tangent pairings with z_A,z_B are zero, opposite-group pairings one, and tangent cross pairing 4. This follows from the exact differences of M_0 and the residues b_1/b_2=−1 and b_1(t_1−t_2)=1/(±u). Their pairings with z_C,z_D are −k_0,−l_0 for w_A and k_0,l_0 for w_B. In the order z_A,z_B,w_A,w_B,z_C,z_D the six-feature Gram is therefore

    [[5,2,0,1,-2k_0,-2l_0],
     [2,5,1,0,2k_0,2l_0],
     [0,1,n_A,4,-k_0,-l_0],
     [1,0,4,n_B,k_0,l_0],
     [-2k_0,2k_0,-k_0,k_0,5,-2k_0*l_0],
     [-2l_0,2l_0,-l_0,l_0,-2k_0*l_0,5]].

These features belong to a nondegenerate five-dimensional complement. Its principal minor omitting z_C is nonzero: after clearing the two tangent-row denominators (k_0−1)(l_0−1) and (k_0+1)(l_0+1), this minor is 2 k_0²(l_0²−1)², a nonzero quantity for all allowed specializations. Thus the other five features form a basis of the complement. The exact dependence expressing z_C against them can be written

    a z_A + b z_B + gamma(w_A−w_B) + z_C + f z_D=0,
    a=−(k_0+1)(3k_0 l_0−2k_0−2l_0+1)/(2 k_0(l_0−1)),
    b=(k_0−1)(3k_0 l_0+2k_0+2l_0+1)/(2 k_0(l_0+1)),
    gamma=−3(k_0²−1)/(2 k_0),
    f=l_0(k_0²−1)/(k_0(l_0²−1)).

These formulas are verified below symbolically over F_7(k_0,l_0) by polynomial clearing, not by specializing to numerical residues. All denominators are nonzero by hypothesis, and f,gamma!=0. The verified dependence follows from the pairing equations and the other five features' nondegenerate span. Contract its quadratic coordinates with the norm functional: the norm of every residue coordinate vector is one, while the tangent trace is zero. Therefore a+b+1+f=0, also verified polynomially.

## 3. Four distinct unit vectors lie in one affine plane

Let V=A−B, T=C−B and U=D−B. The linear part of the feature dependence gives

    a V + gamma(d_A−d_B) + T+f U=0.

Using a+b+1+f=0, expand its quadratic part about B and cancel the common linear terms via this identity. The result is

    a V⊗V+gamma(V⊗d_A+d_A⊗V)+T⊗T+f U⊗U=0.

Passing to the quotient of the seven-dimensional residue coordinate space by the nonzero vector V gives T_bar⊗T_bar+f U_bar⊗U_bar=0. Since f!=0, T_bar and U_bar are proportional (if independent, the left has rank two). Hence A,B,C,D lie in an affine space of dimension at most two.

They are four distinct points. A and B are distinct as above. If C or D coincided with either A or B, their inner product one would imply their product of u residues equals 2, forcing k_0 or l_0 to be ±1, impossible. If C=D, comparison of their pairings with A gives k_0=l_0, while mutual inner product one gives k_0*l_0=1, the same contradiction. Furthermore no three of these four unit vectors are collinear: if three distinct unit vectors lie on an affine line, the norm polynomial on that line equals one identically and all their mutual inner products equal one. The corresponding three pair products u_i u_j would all equal 2, forcing every one of their u residues to have square 2. Every triple contains at least one nonsingular node, which contradicts this consequence. Thus the four distinct points lie in exactly one affine plane, with no three collinear.

## 4. Parallel pairings, parallelograms and high-span contradiction

For every high residue coordinate vector x, its four inner products with A,B,C,D are among the two nonzero values (-1±eta)/2. If they are not all equal, the affine functional <x,·> is nonconstant on the middle affine plane, and the two value levels are parallel affine lines. Since no three middle points are collinear, these levels split the four nodes into two pairs. Hence this sign pattern must correspond to a partition of the four points into two pairs whose joining lines are parallel.

At most one such pair partition is possible for our four points. Indeed if two distinct partitions have parallel joining lines, use affine coordinates on the plane starting from three noncollinear points. The two parallelism equations force the fourth point to complete a parallelogram (for example, if AB is parallel CD and AC parallel BD, set A=0,B=e_1,C=e_2, obtaining D=e_1+e_2; the other pairings give a relabeling). In any parallelogram of unit vectors under the residue metric, write opposite pairs as O±p and O±q. Unit norms imply <O,p>=<O,q>=0 and p²=q². Consequently each pair of opposite edges has equal inner product and the two diagonal inner products are equal. For each of the three partitions into two unordered pairs, the two associated inner products are therefore equal. Applying the residue equation P(c_ij)=−2u_i u_j yields equality of their defect products. In particular AB versus CD gives k_0 l_0=−1, and AC versus BD gives k_0=−l_0. Together these imply k_0²=1, impossible for a nonsingular node. Thus there cannot be two parallel pair partitions.

Let L be the linear map sending any residue vector x to the four pairings (<x,A>,<x,B>,<x,C>,<x,D>). Its image rank equals the linear span dimension of the four vectors because the residue metric is nondegenerate. Their affine span is a plane, so the rank is either two or three. As the high vectors span the full seven-dimensional coordinate space, their images must span the image of L.

If the rank is three, there is at most one permitted nonconstant partition sign vector p in {±1}^4, up to overall sign. All constant-pattern images are multiples of the all-ones vector E, and all nonconstant ones equal −E/2±eta*p/2. They span a space of dimension at most two. This contradicts rank three.

If the rank is two, the middle affine plane equals its linear span and contains zero. Then E is not in the image of L: an affine combination of A,B,C,D equal to zero has coefficients of sum one; paired with a hypothetical preimage of E it would give 0=1. Thus constant-pattern images, all nonzero multiples of E, cannot occur. If a nonconstant pair partition exists, its two opposite sign images cannot both occur, because their sum is −E. There is at most one such partition, so the high images span dimension at most one, contradicting rank two. If no partition exists the contradiction is immediate. This completes the local exclusion.

## 5. Exact reproduction and scope

The proof rests on an exact rational-polynomial relation and affine geometry over the residue field, not on a finite enumeration of real directions or a numerical rank conjecture. The verifier below checks the relation, principal minor and norm constants symbolically using polynomial clearing over F_7. Factors in the allowed denominators are invertible over every residue extension in question. The result excludes (2,2,2) among the exactly-six-midpoint configurations, leaving (2,4,0) and (3,3,0) as singular-sign/non-singular count triples from the previous restrictions; neither remaining case is decided here.

```python
from fractions import Fraction as F
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

k,l=S.symbols('k l');ak=6+2/(k-1)+2/(l-1);bl=6-2/(k+1)-2/(l+1)
M=S.Matrix([[5,2,0,1,-2*k,-2*l],[2,5,1,0,2*k,2*l],
            [0,1,ak,4,-k,-l],[1,0,4,bl,k,l],
            [-2*k,2*k,-k,k,5,-2*k*l],[-2*l,2*l,-l,l,-2*k*l,5]])
D=S.diag(1,1,(k-1)*(l-1),(k+1)*(l+1),1,1)
Q=(D*M).applyfunc(S.cancel)
def zero7(x):
    n,d=S.fraction(S.cancel(x))
    assert any(mod7(F(c)) for c in S.Poly(d,k,l).coeffs())
    return all(mod7(F(c))==0 for c in S.Poly(n,k,l).coeffs())
assert zero7(Q.minor_submatrix(4,4).det(method='domain-ge')-2*k*k*(l*l-1)**2)
a=-(k+1)*(3*k*l-2*k-2*l+1)/(2*k*(l-1))
b=(k-1)*(3*k*l+2*k+2*l+1)/(2*k*(l+1))
g=-3*(k*k-1)/(2*k);f=l*(k*k-1)/(k*(l*l-1))
assert all(zero7(x) for x in Q*S.Matrix([a,b,g,-g,1,f]))
assert zero7(a+b+1+f)
assert {i*i%7 for i in range(7)}=={0,1,2,4}
print('Cleared principal minor:',2*k*k*(l*l-1)**2)
print('Symbolic null relation and trace sum passed over GF(7)(k,l).')
print('Two opposite singular pairs plus two nonsingular midpoints excluded.')

```

Exact output:

```text
Cleared principal minor: 2*k**2*(l**2 - 1)**2
Symbolic null relation and trace sum passed over GF(7)(k,l).
Two opposite singular pairs plus two nonsingular midpoints excluded.
```
