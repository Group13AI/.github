# A seven-adic obstruction to one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact algebraic and local-field obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Balanced magnitude class bound fourteen](r8-positive37-one-zero-balanced-class-limit14.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, there is no realization in which all signed nonzero defects lie in a real number field F admitting a place above 7 with ramification index 1 and odd residue degree. In particular, there is no such realization with all signed defects rational. The result is independent of the number of distinct magnitudes and makes no assumption of sign balance. It excludes this arithmetic branch for all possible one-zero patterns. It is not an exclusion of arbitrary irrational defect magnitudes and not a resolution of unrestricted positive rank 37.

## 1. Weighted centroid identities

The established one-zero reduction supplies 36 unit vectors x_i in seven dimensions, signed nonzero defects rho_i, and weights alpha_i=(35+rho_i^2)^(-1) with sum one. For every distinct pair, their inner products c satisfy

    K(c)=(63c^2+14c−7)/2=−rho_i rho_j.

Define the feature vector in a 35-dimensional real Euclidean space by

    phi(x)=(1, sqrt(7)x, sqrt(63/2)(xx^T−I/7)),

where the final block lies in the 27-dimensional space of trace-zero symmetric 7×7 matrices with Frobenius inner product. Its Gram is K(c) because the last block has inner product (63/2)(c²−1/7). Let Phi have these feature vectors as columns and W=diag(alpha_i). Thus

    Phi^T Phi = W^(-1)−rho rho^T.

Diagonal entries agree since K(1)=35; off-diagonal entries are the given reduction. Put u=W^(1/2)rho. Then u^Tu=sum alpha_i rho_i²=36−35 sum alpha_i=1, and

    (Phi W^(1/2))^T(Phi W^(1/2))=I−uu^T.

The latter is a rank-35 orthogonal projection. The 35×36 matrix Phi W^(1/2) therefore has all 35 singular values equal to one, implying Phi W Phi^T=I. Its constant-linear off-block yields sum alpha_i x_i=0. Its null vector u gives Phi W rho=0, yielding both sum alpha_i rho_i=0 and sum alpha_i rho_i x_i=0. Equivalently, the ordinary 36×36 Gram matrix G=(x_i^T x_j) annihilates both vectors alpha=(alpha_i) and beta=(alpha_i rho_i).

## 2. Arithmetic parity partition and field trace

Let v be the specified discrete valuation of F above 7, normalized by v(7)=1. Its value group on F* is Z because the ramification index is one. Write O for the valuation ring, and k for its residue field of cardinality 7^f with f odd. The element 3 is nonsquare in F_7 and remains nonsquare in k: its quadratic character is (-1)^(1+7+...+7^(f−1))=−1.

For distinct nodes the Gram entry has the form

    G_ij=−1/9 ± sqrt(D_ij)/63,   D_ij=14(35−9rho_i rho_j).

Partition all nodes into A, where v(rho_i) is even, and B, where it is odd. For two distinct nodes in the same part, the valuation h=v(rho_i rho_j) is even. If h<=0, then v(35−9rho_i rho_j)=h (unequal valuations), so v(D_ij)=1+h is odd. A square in F cannot have odd valuation. If h>=2, then v(D_ij)=2 and D_ij/49 has residue 10=3 in k, nonsquare. Thus D_ij is nonsquare in F in either case. The equality D_ij=0 cannot occur in a same-parity pair because it would require v(rho_i rho_j)=v(35/9)=1.

Adjoin all nonzero square roots sqrt(D_ij) to F, giving a finite extension E in which every entry of G lies. The normalized trace map T=Tr_{E/F}/[E:F] is F-linear, fixes F and annihilates each sqrt(D_ij) nonsquare in F, by trace transitivity over the quadratic subextension. Let P=T(G) entrywise. It is a symmetric F-matrix; no positive semidefiniteness of P is needed. Since alpha and beta lie in F^36 and G annihilates them, so does P. In each parity block, diagonal entries remain 1 and distinct off-diagonal entries have trace −1/9. Thus

    P_AA=(10I−J)/9,     P_BB=(10I−J)/9,

with sizes appropriate to each part; the cross block can be arbitrary.

## 3. Each parity has exactly 18 nodes, equal mass and equal squared mass

For C=A or B, let W_C=sum_{i in C} alpha_i and Q_C=sum_{i in C} alpha_i². Write B_C=sum_{i in C} beta_i. The preceding feature identity gives B_A+B_B=0, regardless of individual sign balance. The two block equations P alpha=0, multiplied respectively by alpha_A^T and alpha_B^T, give equal diagonal quadratic forms by symmetry of the cross block. Therefore

    10(Q_A−Q_B)=W_A²−W_B²=W_A−W_B.

The analogous equations for beta give 10(sum_A beta_i²−sum_B beta_i²)=B_A²−B_B²=0, since the two sums are negatives of one another. Thus sum_A beta_i²=sum_B beta_i². But beta_i²=alpha_i² rho_i²=alpha_i−35alpha_i², so

    W_A−W_B=35(Q_A−Q_B).

Hence Q_A=Q_B and W_A=W_B=1/2. Since every weight is strictly below 1/35 in the actual real embedding, each parity part contains at least 18 nodes. There are exactly 36 nodes, so each contains exactly 18. In particular an empty part is impossible. This argument alone constrains all one-zero realizations over the specified fields; it does not require a bound on the largest magnitude class.

## 4. Local residues contradict equality of squared masses

All congruences below are in O modulo powers of 7O; every displayed denominator other than an explicit factor of 7 is a unit. Separate each parity part according to v(rho)>0, =0, <0. If v(rho)>0, write u=rho/7 in O and observe

    7 alpha=(5+7u²)^(-1) ≡ 1/5 − 7u²/25    (mod 49),
    49 alpha²=(5+7u²)^(-2) ≡ 1/25 − 14u²/125    (mod 49).

If v(rho)=0, alpha is a unit. If v(rho)<0, then v(alpha)=−2v(rho)>=2. Thus for each part, reducing 7W_C=7/2 modulo 7 shows that the number of positive-valuation nodes is a multiple of 7. It is at most 18, hence zero, seven or fourteen.

**Odd parity B.** There are no valuation-zero nodes. If the positive count were zero, all weights in B would have valuation at least two, contradicting W_B=1/2. Thus the count is 7j with j=1 or 2. Define U=sum_{i in B,v(rho_i)>0} (rho_i/7)^2 in O; only valuation-one nodes can contribute modulo 7. All remaining nodes have negative valuation and their contributions to 7W_B and 49Q_B vanish modulo 49. Summing the first expansion gives

    7/2 ≡ 7j/5 − 7U/25 (mod 49).

Dividing by 7 and reducing modulo 7 yields U≡25(j/5−1/2)=5j−25/2. Thus U≡3 or 1 when j=1 or 2, respectively. Summing the second expansion then gives

    49Q_B ≡ 7j/25 − 14U/125 (mod 49).

The right side is divisible by 7, so 7Q_B is integral, and

    7Q_B ≡ j/25 − 2U/125 ≡ 1 or 6 (mod 7),

respectively for j=1 or 2.

**Even parity A.** Its positive count is 7j' with j'=0,1 or 2. Every positive valuation is at least two, so u is divisible by 7 and the u² terms in the expansions vanish modulo 49. All remaining weights are integral and contribute zero to 49Q_A modulo 49. Thus

    49Q_A ≡ 7j'/25 (mod 49),   7Q_A ≡ j'/25 ≡ 0,2 or 4 (mod 7).

The residue sets {1,6} and {0,2,4} are disjoint, contradicting 7Q_A=7Q_B. This completes the obstruction.

## 5. Scope and reproduction

The proof uses local valuation and weighted moment identities, not a search over rational denominators, numerical eigenvalue tests or a limitation on the number of levels. The rational field itself satisfies the place assumption. More generally the result excludes any common real number field for the signed defects with an unramified odd-residue-degree place above 7; it makes no claim about fields failing that local condition, or nonalgebraic defects. In particular any hypothetical one-zero solution must have some nonrational signed defect, and any common real number field for the defects must have no such place above 7.

The following exact arithmetic check reproduces the final residue table and possible positive-valuation counts; the preceding proof handles all extension residue fields, without numerical computation.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

positive_counts=[n for n in range(19) if n%7==0]
assert positive_counts==[0,7,14]
squares={i*i%7 for i in range(7)}
assert squares=={0,1,2,4} and 10%7 not in squares
U=[mod7(25*(F(j,5)-F(1,2))) for j in (1,2)]
odd=[mod7(F(j,25)-F(2,125)*u) for j,u in zip((1,2),U)]
even=[mod7(F(n,7*25)) for n in positive_counts]
assert U==[3,1] and odd==[1,6] and even==[0,2,4]
assert set(odd).isdisjoint(even)
print('Positive counts:',positive_counts)
print('Odd-parity U residues:',U)
print('Squared-mass residues: odd',odd,'even',even)
print('Contradiction verified.')

```

Exact output:

```text
Positive counts: [0, 7, 14]
Odd-parity U residues: [3, 1]
Squared-mass residues: odd [1, 6] even [0, 2, 4]
Contradiction verified.
```
