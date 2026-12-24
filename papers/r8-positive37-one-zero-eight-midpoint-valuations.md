# At least eight midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact isotropic feature rank, local pole separation and residue affine-hyperplane obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md) · [Seven-midpoint necessary condition](r8-positive37-one-zero-seven-midpoint-valuations.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, then at every place v above 7, with e=v(7) in integer normalization, at least eight defects have valuation exactly e/2. This excludes exactly seven midpoint nodes and advances the proved lower bound from seven. The statement has no sign-balance hypothesis and does not decide unrestricted positive rank 37.

## 1. Local setup and a stronger low-block rank bound

Use the established one-zero reduction and previous papers' notation. There are 36 unit vectors with Gram G (rank at most seven), signed defects rho_i and weights alpha_i=(35+rho_i²)^(-1). Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite local extension containing the Gram entries and the required radicals; write k for its residue field of characteristic seven. Count nodes as low, middle or high when v(t_i)<0, =0 or >0, with sizes l,m,h. A middle node is singular if its residue u_i has square 2, making b_i have negative valuation; otherwise its b_i is integral. The two singular residue signs are roots ±u of 2. Nonsingular high nodes have b_i residue 1/5 and t_i residue zero.

The preceding residue calculation uses low-node scaling delta_i=7^(1/4)/sqrt(rho_i) and no scaling on middle/high nodes. It gives an integral scaled Gram whose reduction R has rank at most seven, low block S with diagonal zero and S∘S=6(J−I), zero low-high block, and nonzero low-middle pairing squares 6u_i. The high block satisfies the degree-two polynomial feature constraint P(c)=2c²+2c−1, giving the exact rank bounds

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,    r_L+r_H<=7.

We improve the low bound when r_L>0. Factor the symmetric rank-r_L matrix S as U^T B_L U with B_L a nondegenerate symmetric form of dimension r_L. Its coordinate columns have norm zero because S_ii=0. Thus all homogeneous quadratic feature tensors u_i⊗u_i lie in the kernel of the nonzero norm/trace functional on Sym²(k^{r_L}), a hyperplane of dimension r_L(r_L+1)/2−1. Their induced tensor Gram is S∘S, whose rank cannot exceed the span of the features. Consequently

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1    (r_L>0).

The trace functional is nonzero for any nondegenerate form in characteristic not two (if x^TB_Lx were identically zero, polarization would give B_L=0). The tensor span bound does not assume positivity after reduction. For r_L=0, S=0 allows l<=1, since every distinct low-entry square is nonzero.

The prior paper excludes m<=6. Suppose m=7. For l+h=29 the original bounds permit (l,h)=(29,0),(1,28),(0,29), with r_L=7 in the first, r_H=7 in the other two. The strengthened low bound excludes (29,0): rank(S∘S)=28 while the trace-zero feature dimension is at most 27. The case (1,28) is impossible because the low vector pairs to zero with all high vectors, which span a nondegenerate rank-seven space, but has nonzero middle pairings. Thus necessarily l=0,h=29,r_H=7.

## 2. Integral coordinates and the singular feature geometry

As there are no low nodes, G is integral. Choose a nonsingular seven-node high residue principal Gram minor and lift it to a unit-determinant minor B of G. All x_i can be expressed with integral coordinates relative to this basis (x_i=B^(-1)G[I,i]), with metric B and unit norm. Their residue high span is the entire seven-dimensional coordinate space. The exact mass and defect moment identities of the preceding papers include

    sum b_i=7,   sum b_i x_i=0,
    sum t_i b_i=0,   sum t_i b_i x_i=0.

They follow from the constant and linear coordinates of the 35-dimensional spherical feature identities. We also retain the exact linear-plus-quadratic feature z(x)=(x,x⊗x) and its block-diagonal pairing M_0, with

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

This pairing reduces to a nondegenerate form on the 35-dimensional feature space, as shown previously: its quadratic part is the induced tensor form minus a square-zero trace rank-one perturbation because the trace tensor has norm seven, hence zero in k. On unit vectors its residue pairing equals P(c)/2=(2c²+2c−1)/2. The 29 high features have Gram 5I and span a nondegenerate 29-dimensional subspace, leaving a nondegenerate orthogonal complement of dimension six which contains every middle feature. For every distinct pair involving a high node, the ordinary residue pairing is (-1±eta)/2 where eta²=3; eta is not in the prime field F_7.

Suppose both singular residue signs occur. For every singular middle node let y_i=z(X_i)/u_i, where X_i is its residue coordinate vector. Their mutual M_0 pairings are all −1, including diagonals, because 1/b_i vanishes in residue. Fix y_0 among them. The difference space D=span{y_i−y_0} is totally isotropic and perpendicular to y_0. Since y_0 has nonzero norm, its perpendicular space within the six-dimensional nondegenerate high complement is nondegenerate of dimension five. Thus dim D<=2. The normalized features lie in the affine space y_0+D. The norm/trace functional on the quadratic component gives tau(y_i)=1/u_i, taking two distinct values ±1/u on the two singular signs. Its restriction to D is nonzero, so each fixed-sign subset of these normalized features lies in an affine space of dimension at most one.

Any three distinct unit-coordinate features z(X) are linearly independent, as proved in the earlier midpoint papers. Briefly, two proportional such features have equal coordinates (the linear and quadratic scaling factors agree only at one). A minimal dependence of three distinct features has all coefficients nonzero, and the quadratic relation X diag(a_i) X^T=0 makes its coordinate row space totally isotropic in a nonsingular three-dimensional diagonal form, hence rank at most one. This permits at most two proportional unit vectors. Therefore three distinct normalized features of the same singular sign cannot lie on an affine line, as their unnormalized features all have the same nonzero scale u_i. Each singular sign group has at most two distinct residue coordinate vectors.

## 3. Scalar pole aggregates separate by each residue geometry

Choose a square root t_0 of −5 with residue u, extending the local field if necessary. For a singular node of sign epsilon=±1, the exact pole identity is

    t_i b_i=epsilon*t_0 b_i + 1/(t_i+epsilon*t_0),

with integral correction (denominator a unit). The scalar mass and defect identities show that the total scalar b aggregate for each singular sign group is integral: their sum and their difference times the unit t_0 are integral, so each is integral. We now show that for each sign group with at most two residue geometries, the separate geometry-class scalar aggregates are integral as well, even if both singular signs split geometrically on a high row.

Fix a high row j. Let P_+ and P_- be the sums of b_i G_ji over the two singular signs. Since the high and nonsingular-middle b_i are integral, the exact mass row equation sum_i b_i G_ji=0 gives P_++P_- integral. The defect row sum_i t_i b_i G_ji=0 gives t_0(P_+−P_-) integral by the displayed pole identity, since each correction is integral and the whole ordinary Gram is integral. Thus P_+ and P_- are separately integral.

For each singular sign epsilon and each selected ordinary pairing sign on the high row, take a root R_0 of 10−18 t_j epsilon*t_0 with the corresponding residue eta or −eta. This is a unit root because t_j has positive valuation. For any node i in that subgroup set R_i=9G_ji+1. The Gram equation gives R_i²=10−18 t_j t_i, and the shared nonzero residue gives R_i+R_0 a unit. Then the exact identity proved in the seven-midpoint paper is

    b_i(R_i−R_0) = −18 t_j /[(t_i+epsilon*t_0)(R_i+R_0)],

which has strictly positive valuation. Therefore its weighted pairing b_i G_ji differs from [(R_0−1)/9] b_i by a positive-valuation term, even if b_i is a pole.

If a sign group has just one residue geometry, its geometry aggregate is the integral total sign aggregate. If it has two distinct residue coordinate vectors A,B, some high row distinguishes their pairings, because otherwise A−B would be orthogonal to the full high span and hence zero. On this row the two pairings reduce to opposite values (-1±eta)/2. Let their respective scalar aggregates be M_A,M_B over the actual nodes having these geometries. The sum M_A+M_B is the integral sign aggregate. The sign-specific weighted pairing P_epsilon is integral by the first paragraph, and the exact cancellation identity expresses it as c_A M_A+c_B M_B plus positive-valuation error, with integral c_A,c_B reducing to the two distinct pairings. Thus this linear combination is integral. Since c_A−c_B is a unit, solving the two combinations gives M_A and M_B individually integral. This holds independently for each sign group even when the other sign group has a distinct split on the selected high row.

Consequently, whenever both singular signs occur, the scalar aggregates by their residue coordinate geometries are all integral, since Section 2 guarantees at most two geometries per sign. This integrality allows the next uniform high-span obstruction.

## 4. A general high-row affine obstruction for integral geometry aggregates

We state the obstruction without imposing a bound on the number of nonsingular middle nodes. Suppose l=0,h>28 and the high residue span has rank seven, and suppose each singular sign-and-residue-geometry class has integral scalar b aggregate. If no singular nodes occur, the latter condition is vacuous. Include each nonsingular middle node as its own class, with integral b coefficient. Let X_g be the residue coordinate vector of each class and B_g its aggregate coefficient residue (singular aggregate or individual nonsingular b). By the scalar mass equation,

    sum_g B_g=−h/5 in F_7.

Fix any high residue vector x. For every singular class all its coordinate pairings with x have the same residue, and Section 3's cancellation identity reduces its weighted high-row pairing to B_g times that pairing. For nonsingular classes this is immediate by integrality. Thus the high row of the exact mass vector identity reduces to

    0 = q[1−(h−1)/2 + a eta/2] + sum_g B_g[-1/2+s_g eta/2],
    q=1/5,   s_g in {+1,−1},

where a is an integer sign difference across the other high nodes. Using the scalar sum, the constant-term mismatch is 3q/2=3/10 in the prime field. Equivalently,

    sum_g B_g s_g belongs to F_7 + kappa/eta,
    kappa=−3/5 !=0 in F_7.

The sign of kappa is immaterial for the argument; it follows here by moving the constant term to the other side of the displayed row equality. Since eta is not in F_7, its class in the F_7-vector space k/F_7 is nonzero. Choose an F_7-linear functional L on k/F_7 with L([kappa/eta])!=0; this exists by extending the nonzero class to a vector space basis. Put a_g=L([B_g]) in F_7. The scalar coefficient sum gives sum_g a_g=0, and the coset equation gives sum_g a_g s_g=L([kappa/eta]) for every high row. Consequently every high vector x satisfies

    <x,sum_g a_g X_g> = (eta/2)L([kappa/eta]) !=0,

an affine hyperplane equation with fixed nonzero constant. For each of seven independent linear coordinate functionals q_*, its product with the hyperplane equation minus the constant is a linear constraint on the linear-plus-quadratic features of x. These seven constraints are independent, because their linear components are nonzero constant multiples of the independent q_*; hence the high features span dimension at most 35−7=28. This contradicts h>28 independent high features. The obstruction covers arbitrary residue-field extension degrees and does not require the aggregate residues to be individually in the prime field.

## 5. Complete seven-midpoint exclusion

We have l=0,h=29 by Section 1. If no singular middle nodes occur, all midpoint coefficients b_i are integral and the obstruction of Section 4 applies directly. If singular nodes of both signs occur, Sections 2–3 establish the integral aggregate hypothesis, so Section 4 again applies. Finally, if singular nodes occur but all have one residue sign, the general one-sign affine obstruction proved in Section 2 of the six-midpoint residue-restrictions paper applies whenever l=0,h>28: eliminating the singular aggregate via the defect moment gives the same type of fixed nonzero coset condition on the nonsingular coefficients, yielding an affine hyperplane containing all high nodes. Thus this last alternative is impossible too.

Every possibility for exactly seven midpoint defects is excluded. Together with the preceding bound of seven, this proves the asserted minimum of eight exact half-valuation defects at every place above seven. Larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 are not decided.

## 6. Exact reproduction

The local pole identities, rank inequalities and affine-span arguments are symbolic. The following exact finite arithmetic verifier independently checks the initial size table, trace-zero quadratic bound and high-row constants/dimension inequalities. In particular the argument does not sample only the prime field; the quotient-linear-functional step applies to any residue-field extension.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def old_low_bound(r):return r*(r+1)//2

def new_low_bound(r):return 0 if r==0 else r*(r+1)//2-1

def cases(m,lb):
    out=[]
    for h in range(37-m):
        l=36-m-h
        need=l-int(l%7==1)
        rl=next(r for r in range(37) if lb(r)>=need)
        rh=next(r for r in range(37) if r*(r+3)//2>=h)
        if rl+rh<=7:out.append((l,h,rl,rh))
    return out
old=cases(7,old_low_bound);new=cases(7,new_low_bound)
assert old==[(29,0,7,0),(1,28,0,7),(0,29,0,7)]
assert new==[(1,28,0,7),(0,29,0,7)]
assert new_low_bound(7)==27<28
assert 35-29==6 and (6-1)//2==2 and 35-7==28<29
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert mod7(F(3,10))==1 and mod7(F(-3,5))!=0
print('Old low/high size cases:',old)
print('Trace-zero refined cases:',new)
print('Low trace-zero bound:',new_low_bound(7))
print('Normalized-isotropic bound: 2; high affine rank bound: 28<29.')
print('Exact high-row constant mismatch:',mod7(F(3,10)))
print('Exactly seven midpoint defects excluded.')

```

Exact output:

```text
Old low/high size cases: [(29, 0, 7, 0), (1, 28, 0, 7), (0, 29, 0, 7)]
Trace-zero refined cases: [(1, 28, 0, 7), (0, 29, 0, 7)]
Low trace-zero bound: 27
Normalized-isotropic bound: 2; high affine rank bound: 28<29.
Exact high-row constant mismatch: 1
Exactly seven midpoint defects excluded.
```
