# At least five midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field, feature-rank and pole obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Four-midpoint necessary condition](r8-positive37-one-zero-four-midpoint-valuations.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose all 36 signed nonzero defects lie in a common real number field F. At every place v of F above 7, normalized by integer values and e=v(7), at least five defects must have valuation exactly e/2. No sign-balance assumption is needed. This advances the prior bound of four midpoint defects. It does not resolve the unrestricted positive rank-37 question.

## 1. Local setup and preceding rank constraints

The established one-zero reduction supplies 36 unit vectors, signed nonzero defects rho_i and weights alpha_i=(35+rho_i²)^(-1) of total one. Their Gram G has rank at most seven, diagonal one, distinct entries (-7 ± sqrt(14(35−9rho_i rho_j)))/63. In addition to the mass equation, we use

    sum alpha_i rho_i=0,  sum alpha_i x_i=0,  sum alpha_i rho_i x_i=0.

These follow from the 35-dimensional real feature map phi(x)=(1,sqrt(7)x,sqrt(63/2)(xx^T−I/7)). Its feature matrix Phi satisfies Phi^T Phi=W^(-1)−rho rho^T, where W=diag(alpha_i). The fact that rho^T W rho=1 gives Phi W rho=0 and makes (Phi W^(1/2))^T(Phi W^(1/2)) a rank-35 orthogonal projection. Therefore Phi W Phi^T=I, whose constant-linear off-block yields the unweighted-by-defect vector identity; the constant and linear coordinates of Phi W rho=0 yield the two defect identities.

Extend v to a finite field containing the Gram entries, chosen fourth root of 7, square roots of the defects and a square root of −5. Write k for the residue field of characteristic seven. As in the preceding four-midpoint paper, classify nodes into low (v(rho_i)<e/2), middle (e/2) and high (>e/2), with sizes l,m,h. Put t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1), and u_i=residue(t_i) for middle nodes, so u_i!=0; high nodes have residue zero. Scale low Gram rows and columns by 7^(1/4)/sqrt(rho_i), leaving other rows and columns unchanged, and reduce the resulting integral matrix to R. The earlier local calculations give rank R<=7, low residue block S with S∘S=6(J−I), zero low-high block, and nonzero low-middle squared entries 6u_i. The middle/high residue block C has diagonal one and distinct entries satisfying

    P(C_ij)=−2u_i u_j,  P(c)=2c²+2c−1.

Here set u_i=0 for high nodes. In particular any distinct pair involving a high node has c=(-1±eta)/2 with eta²=3, and the high feature Gram P(C_high) is 3I. The same low/high rank constraints apply:

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,    r_L+r_H<=7.

The preceding paper excluded m<=3. Now suppose m=4. Enumerating l+h=32 under the rank constraints gives exactly (l,h)=(1,31) or (0,32), in both cases r_H=7. The low vector in the first case is orthogonal to a full rank-seven high span yet has nonzero middle pairings, impossible in a nondegenerate bilinear representation of R. Thus l=0,h=32, and the unscaled ordinary Gram is integral with residue C=R of rank seven.

Choose seven high indices whose residue Gram principal minor is nonsingular. Such a principal minor exists because in a nondegenerate rank-seven representation of the high block, seven coordinate columns forming a basis have nonsingular Gram. The corresponding lifted principal minor B of G is integral with unit determinant. Express each actual vector x_i in this basis using coordinates B^(-1)G[I,i]; they are integral, with pairing B and norm one. We use the same letter x_i for these local coordinates and write their reductions explicitly when needed. In particular all vector moment identities above hold in these coordinates. They imply

    sum b_i=7,  sum t_i b_i=0,
    sum b_i x_i=0,  sum t_i b_i x_i=0.

## 2. Feature complement and repeated residue geometry

Use feature vectors z(x)=(x,x⊗x), of dimension 7+28=35, with the quadratic block represented as a symmetric tensor. Their bilinear form M_0 is block diagonal by degree and pairs unit vectors by

    M_0(z(x_i),z(x_j)) = (9 c_ij²+2 c_ij−1)/2 = K(c_ij)/7.

The coefficients of the quadratic form are integral in the chosen coordinates (2 is a unit); the expression −1 means the product of their norm functionals. More explicitly the quadratic block pairs tensor products by (9/2) times the induced tensor inner product minus (1/2) times the product of the traces relative to B. Consequently the exact feature Gram is

    M_0(z_i,z_j)= [i=j]/b_i − t_i t_j.

On reduction its unit-vector pairing is P(c)/2. The 32 high residue features are orthogonal to one another and have norm 3/2=5, nonzero, so span a nondegenerate 32-dimensional subspace. Each middle residue feature belongs to its three-dimensional orthogonal complement. No separate assumption on the nonsingularity of the full feature form is required for this complement dimension: the 32 corresponding pairing functionals are independent.

We first exclude four distinct middle coordinate vectors in k. As in the preceding paper, any three distinct unit coordinate vectors have linearly independent z-features: a full-support dependence among three would give X diag(a_i) X^T=0 for their coordinate matrix X, with nonzero coefficients a_i, so its row space is totally isotropic in a nonsingular three-dimensional form and has dimension at most one. That admits at most two proportional unit vectors. Two proportional features necessarily have the same coordinate vector since their linear and quadratic scaling factors must agree. Thus if four distinct middle coordinate vectors had dependent features in the three-dimensional complement, their dependence would have all four coefficients nonzero. It would give

    sum a_i x_i=0,  sum a_i x_i⊗x_i=0,  sum a_i=0,

where the last equality follows by contracting the quadratic dependence with the norm functional. For Y with augmented columns (1,x_i), these identities imply Y diag(a_i) Y^T=0. Its row space is totally isotropic in a nonsingular four-dimensional form, hence rank Y<=2. Thus the four coordinate vectors lie on an affine line. Since four distinct points on that line have norm one, the degree-at-most-two norm polynomial along it is identically one. Its direction has zero squared norm and is orthogonal to one base point, so every pair of these coordinate vectors has inner product one.

Whenever distinct middle nodes have the same residue coordinate vector (or otherwise have inner product one), the residue feature equation P(1)=3=−2u_i u_j gives u_i u_j=2. In the four-distinct affine-line case, this holds for every pair, hence all u_i are identical with square 2. All four are then singular middle weights of the same residue sign. We exclude this below. In all other cases at least two coordinate vectors coincide. Comparing their pairings with any different middle coordinate vector forces their associated u_i equal, because that third u is nonzero. If all four coincide then every pair of u_i has product 2 and the same equality follows. Thus there is a repeated pair of middle coordinate vectors whose associated u_i are equal to some u with u²=2. These nodes have poles in their b_i, as 5+u²=0 in k.

## 3. Pole sums and the one-sign case

Call a middle node singular if its residue u_i²=2; its b_i has negative valuation. Choose t_0²=−5 with residue u. Every singular node has residue epsilon*u for epsilon=+1 or −1, and the exact identity

    t_i b_i=epsilon*t_0 b_i + 1/(t_i+epsilon*t_0)

holds by factoring the denominator. The correction term is integral and has residue 1/(2epsilon*u). Non-singular middle nodes have integral b_i with residue A_i=1/(5+w_i²), where w_i is their nonzero residue t_i, and high nodes have b_i residue 1/5 and t_i b_i residue zero.

Apply the four equations in Section 1 to f_i=1 and to f_i=x_i. The singular sign-group sums B_+(f),B_-(f) of b_i f_i have integral sum by the mass or vector-centroid equation; their difference times t_0 is integral by the defect equation and the displayed correction identity. As 2 and t_0 are units, both sign-group sums are integral. In particular a sign group cannot have just one singular node (use f=1). Thus, given the repeated singular pair from Section 2, either all singular nodes have residue u, or there are exactly two singular nodes of each residue sign. The all-singular equal-residue case identified in the four-distinct affine-line argument belongs to the first alternative, even if their coordinate vectors are distinct.

Suppose there is just one singular residue sign u. Let s be the number of singular nodes, so 2<=s<=4. In the following equations f denotes the residues of either 1 or x_i. Reducing the defect equation gives

    u B(f)+ sum_singular f_i/(2u) + sum_nonsingular w_i A_i f_i=0,

where B(f) is the residue of the integral singular aggregate. Substitution into the mass/centroid equation, using u²=2 and 5=−u², gives the identity

    (1/5) sum_high f_i = (1/4) sum_singular f_i
                         + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)].

All denominators here are nonzero. For f=1, the sum of the coefficients on the right is h/5, an element of the prime field F_7. For f=x_i, take the inner product with any high coordinate vector x_j. Every distinct pair involving a high vector has inner product (-1±eta)/2 with eta²=3. If all right-hand coefficients are in F_7, the resulting equality is impossible: its constant-term mismatch between left and right is

    (1/5)(1−(h−1)/2)+(h/5)/2 = 3/10 = 1 in F_7,

where every remaining term is a prime-field multiple of eta. The elements 1 and eta are linearly independent over F_7 because 3 is nonsquare in F_7. This excludes s>=3, since there is at most one non-singular coefficient and the scalar identity forces it into F_7. In particular it excludes the all-singular affine-line case.

If s=2 there are two non-singular nodes with residue coordinate vectors A,B. Their coefficients sum to an element of F_7. For any high node, if its signs in the two pairings with A and B agree, their combined eta coefficient also lies in F_7, producing the same constant-term contradiction. Therefore every high node must have opposite signs in these two pairings. It follows that every high vector x satisfies the affine equation

    <x,A+B>=−1.

For each of the seven independent linear coordinate functionals q on k^7, the polynomial q(x)(<x,A+B>+1) then vanishes at every high node. These are seven independent linear functionals on the 35-dimensional space of linear-plus-quadratic features, because their linear parts q are independent. Consequently the high feature span has dimension at most 28, contradicting its 32 independent features. The one-sign case is fully excluded.

## 4. Opposite singular signs and tangent feature limits

It remains to consider two singular nodes near +t_0 and two near −t_0. From Section 3 the scalar and vector aggregates B_± are integral. In each sign group separately write its two indices as 1,2 for the following local argument. Because b_1,b_2 both have negative valuation and b_1+b_2 is integral, they have the same negative valuation and b_1/b_2 reduces to −1. The integral vector sum gives

    b_1(x_1−x_2)=B_vector−(b_1+b_2)x_2,

an integral vector. Thus x_1−x_2 has strictly positive coordinate valuations; the two residue coordinate vectors coincide. Let A be the resulting vector for the positive sign group and B' for the negative sign group. They are distinct: their cross residue feature pairing is −u(−u)=2 in M_0, while a unit feature has norm 5.

The high scalar mass has residue h/5=32/5=5. Thus the scalar sum of the two sign aggregates is −5=2. Their defect equation gives equal residues of these sums, because the two correction terms in each group cancel across the opposite signs. Each B_±(1) therefore has residue 1.

For a single sign group whose residue of t_i is v_0=±u, define its tangent feature as the residue

    w = reduction of b_1(z(x_1)−z(x_2)).

This is well-defined and integral: the linear difference was shown integral after multiplication, and the quadratic difference factors as a sum of products of it with integral coordinate vectors. If d is the linear component and X the repeated residue coordinate vector, then

    w=(d, X⊗d+d⊗X),    <X,d>=0.

The tangency follows by multiplying the difference of the two unit norms by b_1 and reducing, giving 2<X,d>=0. Also

    b_1(t_1−t_2) = (1−b_1/b_2)/(t_1+t_2)

has residue 1/v_0. Its pairings with all high features vanish on reduction, from the exact feature Gram and the positive valuation of high t_i. Hence both tangent features w_+,w_- lie in the same three-dimensional complement as the middle features.

The exact feature Gram gives all needed residue pairings in this complement. The two repeated features z_A=z(A), z_B=z(B') have norms 5, cross pairing 2. For a tangent feature of either sign, its squared norm is the residue of

    (b_1/b_2)(b_1+b_2) − [b_1(t_1−t_2)]²,

which equals −1−1/u²=2 in k. Its own-group pairing, calculated against z(x_2), is the residue of −b_1(t_1−t_2)t_2−b_1/b_2, which equals zero. Its opposite-group pairing is −(1/v_0)(−v_0)=1. The two tangent cross pairings use four distinct original nodes, so their value is −(1/u)(−1/u)=1/u²=4. Summarized in the order z_A,z_B,w_+,w_-, the symmetric pairing table is

    [[5,2,0,1], [2,5,1,0], [0,1,2,4], [1,0,4,2]]   (mod 7).

The first three have Gram determinant 37=2 in k, thus are a basis of the three-dimensional complement. Solving for w_- using its pairings with them gives

    w_- = 5z_A + 2z_B + w_+ = 2(z_B−z_A)+w_+.

Let d_+,d_- be the linear components of the two tangent features and V=B'−A!=0. The linear part of this equation gives d_-=d_++2V. Its homogeneous quadratic part gives

    B'⊗d_-+d_-⊗B' − A⊗d_+−d_+⊗A = 2(B'⊗B'−A⊗A).

Substituting d_- and simplifying yields

    V⊗(d_++V)+(d_++V)⊗V=0.

Over a field of characteristic not two, for V!=0 this forces d_++V=0: applying a linear functional nonzero on V to one factor first makes the other vector proportional to V, and the remaining factor of 2 forces its coefficient to vanish. Therefore d_+=A−B'. Tangency <A,d_+>=0 implies <A,B'>=1. But two unit vectors with inner product one have M_0 feature pairing 5, contradicting the opposite-residue pairing 2. This excludes the last case and completes the theorem.

## 5. Scope and reproduction

The proof uses local residue ranks, exact pole identities and first-order differences, without numerical approximations or a computational search over real coordinates. It rules out exactly four midpoint defects in addition to the previous exclusion of fewer than four. Every place above seven of a common number field for hypothetical one-zero defects must thus have even ramification index and at least five half-valuation defects. More midpoint defects, nonalgebraic defects, the zero-free branch and unrestricted rank 37 remain outside this result.

The independent finite arithmetic verifier below confirms the size table, all residue constants and the tangent pairing solution over F_7. The argument works unchanged over any extension residue field of characteristic seven.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

m=4;cases=[]
for h in range(37-m):
    l=36-m-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,31,0,7),(0,32,0,7)]
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert mod7(F(3,10))==1
assert mod7(F(-32,5))==2
assert mod7(F(-1)-F(1,2))==2
# Pairings in M_0: feature norms 5, opposite signs 2,
# tangent norms 2, own-group pairing 0, opposite-group 1, cross tangent 4.
T=[[5,2,0,1],[2,5,1,0],[0,1,2,4],[1,0,4,2]]
Q=[row[:3] for row in T[:3]]
det=(Q[0][0]*(Q[1][1]*Q[2][2]-Q[1][2]*Q[2][1])
    -Q[0][1]*(Q[1][0]*Q[2][2]-Q[1][2]*Q[2][0])
    +Q[0][2]*(Q[1][0]*Q[2][1]-Q[1][1]*Q[2][0]))
assert det%7==2
sol=[]
for a in range(7):
 for b in range(7):
  for c in range(7):
   if all(sum(x*y for x,y in zip(row,(a,b,c)))%7==T[i][3] for i,row in enumerate(Q)):
    sol.append((a,b,c))
assert sol==[(5,2,1)]
assert 5%7==(-2)%7 and 5!=2
print('Four-midpoint low/high size cases:',cases)
print('High row constant mismatch:',mod7(F(3,10)))
print('Tangent Gram basis determinant:',det%7)
print('Tangent relation coefficients:',sol[0])
print('Four midpoint defects excluded.')

```

Exact output:

```text
Four-midpoint low/high size cases: [(1, 31, 0, 7), (0, 32, 0, 7)]
High row constant mismatch: 1
Tangent Gram basis determinant: 2
Tangent relation coefficients: (5, 2, 1)
Four midpoint defects excluded.
```
