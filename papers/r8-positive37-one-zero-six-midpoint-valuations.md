# At least six midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field, feature-rank and pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Five-midpoint necessary condition](r8-positive37-one-zero-five-midpoint-valuations.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, then at every place v above 7, with e=v(7) in integer normalization, at least six of the defects have valuation exactly e/2. The theorem advances the preceding bound of five midpoint defects, makes no sign-balance assumption, and does not resolve unrestricted positive rank 37.

## 1. Setup, exact feature pairing and moments

We use the notation and established reduction of the five-midpoint paper. Let x_i be the 36 seven-dimensional unit vectors in their reduced design, rho_i their signed defects, alpha_i=(35+rho_i²)^(-1) their weights of total one, t_i=rho_i/sqrt(7) and b_i=7alpha_i=(5+t_i²)^(-1). Extend the local field as needed to contain all Gram entries, roots used in scaling, and a root of −5. Denote its characteristic-seven residue field by k. Nodes are low, middle or high when v(rho_i) is respectively less than, equal to or greater than e/2, with counts l,m,h. Middle nodes have nonzero t_i residue u_i, while high nodes have t_i residue zero.

The preceding residue-rank argument gives a low/high principal residue matrix with ranks r_L,r_H satisfying

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,
    r_L+r_H<=7.

It also establishes zero low-high pairing and nonzero low-middle pairing after the low-node scaling. Suppose m=5, so l+h=31. The inequalities permit only (l,h)=(1,30),(0,31), each with r_H=7, as verified in Section 6. The low vector in the first case would pair to zero against a full rank-seven high span and nontrivially against middle nodes, impossible. Thus l=0,h=31. The entire ordinary Gram is integral at the place; the residue high block has rank seven. As in the previous paper we can choose seven high vectors whose principal Gram minor B has unit determinant and use them as a basis. All vectors x_i have integral coordinates, since the coordinate column is B^(-1)G[I,i], and their inner product is given by the integral nonsingular symmetric metric B. We retain the letter x for actual local coordinates and denote residue vectors by capital letters as needed.

The real spherical feature identity from the reduction, for phi(x)=(1,sqrt(7)x,sqrt(63/2)(xx^T−I/7)) in Euclidean coordinates, is Phi^T Phi=W^(-1)−rho rho^T with W=diag(alpha_i). Since rho^T W rho=1, this gives Phi W rho=0 and Phi W Phi^T=I. In particular the following local identities hold in our chosen coordinates:

    sum b_i=7,  sum b_i x_i=0,  sum b_i x_i⊗x_i=B^(-1),
    sum t_i b_i=0,  sum t_i b_i x_i=0,  sum t_i b_i x_i⊗x_i=0.

The second-moment identities are obtained from the constant-quadratic off-block of the feature covariance and the quadratic coordinates of Phi W rho=0. The original Euclidean second moment is I/7; expressing in the chosen basis and multiplying by 7 gives B^(-1).

For z(x)=(x,x⊗x) use the exact block-diagonal bilinear form M_0 whose linear form is B and whose quadratic form is (9/2) times the induced tensor inner product minus (1/2) times the product of trace functionals relative to B. On unit vectors the pairing equals

    M_0(z_i,z_j)=K(c_ij)/7=[i=j]/b_i−t_i t_j,
    K(c)=(63c²+14c−7)/2.

In the residue field, the corresponding polynomial on unit vectors is P(c)/2 where P(c)=2c²+2c−1. Thus every distinct pair involving a high node has c=(-1±eta)/2, eta²=3; for distinct middle nodes P(c_ij)=−2u_i u_j. The 31 high features are pairwise orthogonal of norm 5, span a nondegenerate subspace, and all middle features lie in its four-dimensional orthogonal complement.

We will also use nonsingularity of the full feature pairing over k. The induced form on symmetric tensors is nondegenerate because B is nondegenerate and characteristic is not two: the symmetric and alternating subspaces of the tensor square are orthogonal complementary subspaces. The quadratic M_0 form reduces to the induced form minus (1/2) times the product of traces (9/2=1 in k). Its trace functional corresponds to tensor g=B^(-1), of squared norm 7=0 in k. The associated rank-one perturbation of the identity is therefore square-zero and its subtraction leaves an invertible operator. The linear part is nondegenerate as well. Consequently the four-dimensional complement of the high features is itself nondegenerate.

## 2. At least two singular nodes of the same residue sign

A middle node is singular if u_i²=2, equivalently its b_i has negative valuation. First suppose the five middle coordinate residue vectors are all distinct. There is a dependence among their five features in the four-dimensional complement. As shown in the previous paper, any three distinct unit-coordinate features z(X) are independent: a full-support dependence of three yields X diag(a_i)X^T=0 and hence rank X<=1 by the isotropic subspace dimension bound; a rank-one span has at most two unit vectors. Two proportional features have the same coordinates. Thus a minimal dependence among the five features has support q=4 or 5. From the dependence we get sum a_i x_i=0 and sum a_i x_i⊗x_i=0; contracting with the norm gives sum a_i=0. The row space of augmented columns (1,x_i) is totally isotropic for the nonsingular diagonal form diag(a_i) on k^q, of dimension at most floor(q/2)=2. The coordinate vectors in this support therefore lie on an affine line. At least four distinct unit points on it force its degree-two norm polynomial to be identically one. All mutual inner products equal one, so the residue equation P(1)=3=−2u_i u_j yields u_i u_j=2 on every pair of this support. Thus they have a common residue u with u²=2, at least four singular nodes of one sign.

Otherwise two middle coordinate vectors coincide. Comparing their pairings with a different middle coordinate vector forces their u_i equal (the third u is nonzero). If all middle vectors coincide then the pair products 2 again force a common residue. Their mutual inner product is one, hence the repeated pair is singular with the same residue u. In all cases there are at least two singular nodes sharing one residue root u of 2.

## 3. Sign-separated poles and exclusion of the one-sign case

Choose t_0²=−5 with residue u. A singular node has residue epsilon*u for epsilon=+1 or −1. The exact identity

    t_i b_i=epsilon*t_0 b_i+1/(t_i+epsilon*t_0)

has an integral correction term reducing to 1/(2epsilon*u). For nonsingular middle residues w_i, b_i is integral with residue A_i=(5+w_i²)^(-1). For high nodes b_i reduces to 1/5 and t_i b_i to zero.

For f_i successively equal to 1, x_i and x_i⊗x_i, let B_+(f),B_-(f) be the sign-group sums of b_i f_i over the singular nodes. The exact moment identities of Section 1 show their sum is integral. Applying the defect-weighted identities and the displayed pole formula shows their difference times t_0 is integral. Since t_0 and 2 are units, both sums are integral. A singular sign group therefore cannot have just one node (take f_i=1).

Suppose all singular nodes have the same residue u; let their number be s>=2. Apply the scalar and linear moment equations with f_i the corresponding residue coordinate, or 1. Eliminating the aggregate B(f) via the defect equation gives

    (1/5) sum_high f_i = (1/4) sum_singular f_i + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)].

Indeed the singular correction in the defect sum is sum f_i/(2u), and u²=2, 5=−u²; the nonsingular coefficient simplifies from (w_i/u−1)/(5+w_i²). The scalar case shows the total of the right-hand coefficients equals h/5 in F_7.

Taking the inner product of the vector identity with any high vector gives a constant-term mismatch of 3/10=1 in F_7 after inserting the off-diagonal values (-1±eta)/2. More precisely, write s_j=±1 for the signs of its pairings with the nonsingular middle nodes; the identity implies

    sum_nonsingular c_j s_j belongs to F_7 + kappa/eta,
    kappa=3/5 !=0 in F_7.

All contributions from high and singular nodes to the eta coefficient are in F_7. The displayed coset follows by doubling the constant-term mismatch; the eta-independent equality gives the stated shift. Because eta²=3 is nonsquare in F_7, the coset is disjoint from F_7. If there are at most one nonsingular node, each coefficient lies in F_7 by the scalar sum, impossible. If there are two, their coefficients sum to an element of F_7, hence their signs must be opposite on every high row. Their coordinate vectors A,B then satisfy <x,A+B>=−1 for every high x. For each of seven independent linear coordinate functionals q, the polynomial q(x)(<x,A+B>+1) vanishes on all high vectors. The resulting seven independent linear functionals on linear-plus-quadratic features (independent by their linear parts) force high feature rank<=28, contradicting 31.

There can also be three nonsingular nodes, when s=2. Their coefficients c_1,c_2,c_3 have sum c_* in F_7. The signs on a high row cannot all agree. Let j be its unique minority index and epsilon its sign. The weighted sign sum is epsilon*(2c_j−c_*), so the coset above requires

    c_j belongs to F_7 + epsilon*kappa/(2eta).

For fixed j the two sign choices give disjoint cosets. If all three indices could occur, the sum c_* would lie in F_7 plus (epsilon_1+epsilon_2+epsilon_3)kappa/(2eta), impossible because the sum of three signs is ±1 or ±3, nonzero in F_7. Thus at most two sign patterns can occur. They cannot be complementary, since complementing preserves the minority index and switches its uniquely determined sign. Two non-complement patterns in three binary coordinates share at least one fixed sign. Consequently at least one nonsingular middle vector A pairs with every high x at a fixed nonzero value lambda=(-1±eta)/2 (neither is zero). The seven polynomial relations q(x)(<x,A>−lambda)=0 again force high feature rank<=28, contradiction. This excludes all one-sign cases, including the four-distinct affine-line support in Section 2 unless an opposite sign group exists; a singleton opposite pole is already impossible.

## 4. Two opposite singular groups of sizes two and three

If opposite singular groups exist, both contain at least two nodes. With five middle nodes there are only two possibilities: sizes two and three, all singular; or sizes two and two with one nonsingular node. Consider the first, naming the size-two group's residue u and the size-three group's residue −u.

Within a two-node group the scalar and vector aggregates are integral. Both coefficients b_1,b_2 have negative valuation and b_1+b_2 is integral, so b_1/b_2 reduces to −1. Since b_1(x_1−x_2) is integral (subtract (b_1+b_2)x_2 from their vector sum), their residue coordinates coincide, say A. In a three-node group the scalar, linear and quadratic aggregates are integral. If all three residue features were distinct, they would be independent as in Section 2, giving an integral matrix of features with a unit three-column minor; solving its aggregate equation would force each b_i integral, contradiction. If exactly two residue coordinate vectors occur, let x_1,x_2 have common residue X and x_3 distinct residue Y. Divide the integral scalar, linear and quadratic aggregates by b_3, of negative valuation. Their reductions vanish. The scalar gives (b_1+b_2)/b_3 reducing to −1; the linear gives (b_1/b_3)(x_1−x_2) integral with residue X−Y. The quadratic then reduces to

    −X⊗X + X⊗(X−Y)+(X−Y)⊗X + Y⊗Y = (X−Y)⊗(X−Y)=0,

forcing X=Y. Thus all three coincide, say at B. Here A!=B because their opposite-sign feature pairing is 2, not the norm 5.

The scalar mass and defect equations give the residues of the two scalar aggregates B_2=0 and B_3=5. Indeed high mass h/5=31/5=2 in k, so B_2+B_3=5; the correction terms give u(B_2−B_3)+(2−3)/(2u)=0, or B_2−B_3=2. The defect-weighted sum of b_i over the size-three group has residue S_3=−u B_3−3/(2u)=3u.

As in the preceding five-midpoint proof define the tangent feature w as the residue of b_1(z(x_1)−z(x_2)) in the size-two group. Its linear component d is tangent to A, its quadratic component A⊗d+d⊗A, and b_1(t_1−t_2) reduces to 1/u. It is integral, and orthogonal to the high span, by the exact feature Gram. Let Z_3 be the residue of the integral size-three group aggregate sum b_i z(x_i), also orthogonal to the high span since its pairing with a high feature is −t_high times the integral defect-weighted scalar sum for the group.

The exact feature pairing M_0 gives norms 5 for z_A,z_B and cross pairing 2. The tangent norm is −B_2−1/u²=3, with own-pairing zero and opposite-pairing one, by the exact difference calculation from the five-midpoint proof. The aggregate Z_3 has norm B_3−S_3²=1, pairings −u S_3=1 with z_A, 1+u S_3=0 with z_B, and −S_3/u=4 with w. Thus its four-feature pairing matrix in order z_A,z_B,w,Z_3 is

    [[5,2,0,1], [2,5,1,0], [0,1,3,4], [1,0,4,1]]  (mod 7).

The first three have determinant 2, while the full determinant is zero. Since the complement is nondegenerate of dimension four, the four features are dependent. Solving against the first three gives

    Z_3 = 4 z_A + z_B + w.

We need one more consequence of the three-node aggregate, a curvature rank bound. Choose nodes 1,2 with smallest valuations of b_i in that three-node group; these valuations coincide because a uniquely most singular coefficient could not cancel in the integral scalar sum. Use x_3 as reference, y_i=x_i−x_3, and p=b_1 y_1+b_2 y_2. It is integral by the aggregate vector equation; the y_i have strictly positive coordinate valuations. Let lambda=b_1/b_2 be a unit. Then y_2=−lambda y_1+p/b_2. The aggregate curvature matrix E=sum b_i(x_i−x_3)⊗(x_i−x_3) is integral because the scalar, vector and quadratic aggregates are. Expanding gives

    E=(b_1+b_1²/b_2)y_1⊗y_1 − lambda(y_1⊗p+p⊗y_1)+(1/b_2)p⊗p.

The last two terms have zero residue, so the first term is an integral matrix of rank at most one and the residue of E has rank at most one.

On the other hand the relation Z_3=4z_A+z_B+w determines both the linear aggregate Y_3=4A+B+d and the quadratic aggregate 4A⊗A+B⊗B+A⊗d+d⊗A. The scalar aggregate is B_3=5. Subtracting the constant and first-order terms at B gives the curvature residue

    E_bar=4V⊗V+V⊗d+d⊗V,    V=A−B!=0.

If V,d were independent, this matrix would have rank two: in their span the coefficient matrix [[4,1],[1,0]] is nonsingular. Thus d is proportional to V. Tangency <A,d>=0 and <A,V>=1−<A,B>!=0 (otherwise their unit feature pairing would be 5, not 2) force d=0. Then w=0, contradicting its opposite pairing 1. This excludes the two-plus-three singular case.

## 5. Two opposite singular pairs and one nonsingular midpoint

Name the repeated residue coordinate vectors A,B for the groups of sign +u and −u. Their coincidences follow from the two-node pole argument in Section 4, and A!=B by their distinct feature pairing. Write the singleton's coordinate vector as C and its residue as w=k_0 u with k_0!=0,±1 (these conditions express a nonzero nonsingular midpoint). Set W_0=1/[2(k_0²−1)], the singleton b residue. Scalar mass and defect equations give pair aggregate residues

    B_A=(5−(1+k_0)W_0)/2,
    B_B=(5−(1−k_0)W_0)/2.

Define tangent features w_A,w_B with linear components d_A,d_B, exactly as for w in Section 4. They are orthogonal to the high span; they have quadratic components A⊗d_A+d_A⊗A and B⊗d_B+d_B⊗B, and satisfy tangency. Their norms are −B_A−1/u²=4+2/(k_0−1) and −B_B−1/u²=4−2/(k_0+1), respectively. The exact feature Gram gives the other pairings just as in the previous midpoint proof: own pairing zero, opposite pairing one, tangent cross pairing 4. In the order z_A,z_B,w_A,w_B their matrix is

    [[5,2,0,1], [2,5,1,0],
     [0,1,4+2/(k_0−1),4], [1,0,4,4−2/(k_0+1)]].

Its determinant is k_0²/(k_0²−1) in characteristic seven, nonzero. Thus these four vectors form a basis of the complement. The singleton z_C has pairings (−2k_0,2k_0,−k_0,k_0) with them, from the exact cross formula. Solving the resulting linear system gives

    z_C=a z_A+b z_B+gamma(w_A−w_B),
    a=k_0−3+3/k_0, b=−k_0−3−3/k_0, gamma=−2k_0+2/k_0.

Here a+b=1 and gamma!=0. Section 6 verifies the determinant and coefficient identity symbolically in F_7(k_0), with denominators nonzero in every allowed specialization.

Write V=A−B, D=d_A−d_B and T=C−B. The linear part gives T=aV+gamma D. The quadratic part, after subtracting the common constant B⊗B and cancelling B⊗T+T⊗B using the linear equation, gives

    T⊗T=a V⊗V+gamma(V⊗d_A+d_A⊗V).

The left side has rank at most one, and gamma!=0. If V,d_A were independent, the right side would have rank two, since its coefficient matrix [[a,gamma],[gamma,0]] has nonzero determinant. Thus d_A is proportional to V; tangency to A and <A,V>!=0 force d_A=0. Its tangent feature would be zero, contradicting its opposite pairing with z_B of one. This excludes the last case and proves the theorem.

## 6. Exact reproduction and scope

The proof uses only local-field identities, exact residue ranks and finite-dimensional tensor algebra, not a numerical search. It excludes five midpoint valuations, in addition to the earlier exclusions of zero through four. Hypothetical algebraic one-zero defects must therefore exhibit at least six exact half-valuations at every place above seven. It does not decide larger midpoint counts, nonalgebraic defects, the zero-free branch or unrestricted positive rank 37.

The verifier below reproduces the integer size constraint, residue constants, aggregate pairing relations and symbolic rational determinant and solve. For the last symbolic calculation it clears denominators rowwise and checks the resulting polynomial identities in F_7[k_0]; no sampling of k_0 is used.

```python
from fractions import Fraction as F
from itertools import permutations
import sympy as s

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

m=5;cases=[]
for h in range(37-m):
    l=36-m-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,30,0,7),(0,31,0,7)]
assert mod7(F(31,5))==2 and mod7(F(3,10))==1
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert all(sum(t)%7!=0 for t in __import__('itertools').product((-1,1), repeat=3))
# Pole groups of sizes 2 and 3: aggregate sum 5, difference 2.
assert mod7(F(5+2,2))==0 and mod7(F(5-2,2))==5
assert mod7(-F(1,2))==3
assert mod7(-5-F(3,4))==3  # S_3/u
M=s.Matrix([[5,2,0,1],[2,5,1,0],[0,1,3,4],[1,0,4,1]])
Q=M[:3,:3]
assert M.det()%7==0 and Q.det()%7==2
assert all(int(x)%7==0 for x in Q*s.Matrix([4,1,1])-M[:3,3])
# Remaining opposite pairs. Clear row denominators before the determinant.
k=s.symbols('k')
P=s.Matrix([[5,2,0,1],[2,5,1,0],
            [0,k-1,4*(k-1)+2,4*(k-1)],
            [k+1,0,4*(k+1),4*(k+1)-2]])
def zero7(p):return s.Poly(s.expand(p),k,modulus=7).is_zero
assert zero7(P.det()-k*k)
num=s.Matrix([k*k-3*k+3,-k*k-3*k-3,-2*k*k+2,2*k*k-2])
rhs=k*s.Matrix([-2*k,2*k,-k*(k-1),k*(k+1)])
assert all(zero7(x) for x in P*num-rhs)
assert zero7(num[0]+num[1]-k) and zero7(num[2]+num[3])
print('Five-midpoint low/high size cases:',cases)
print('High row constant mismatch:',mod7(F(3,10)))
print('Two-plus-three aggregate basis determinant:',Q.det()%7)
print('Two-plus-three aggregate relation: (4,1,1)')
print('Opposite-pair cleared determinant: k^2; symbolic solve passed.')
print('Five midpoint defects excluded.')

```

Exact output:

```text
Five-midpoint low/high size cases: [(1, 30, 0, 7), (0, 31, 0, 7)]
High row constant mismatch: 1
Two-plus-three aggregate basis determinant: 2
Two-plus-three aggregate relation: (4,1,1)
Opposite-pair cleared determinant: k^2; symbolic solve passed.
Five midpoint defects excluded.
```
