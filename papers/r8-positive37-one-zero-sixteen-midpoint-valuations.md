# A finite-field structural leap: at least sixteen midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact Frobenius ranks, low-span arithmetic classification and finite Gram obstructions; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eight-midpoint residue geometry](r8-positive37-one-zero-eight-midpoint-valuations.md) · [Eleven-midpoint necessary condition](r8-positive37-one-zero-eleven-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v of F above seven, with e=v(7) in integer normalization, at least sixteen defects have valuation exactly e/2. The proof advances the previously established bound of eleven by excluding counts eleven through fifteen. More generally, any residue configuration with full rank-seven low block has no high or singular midpoint nodes, all midpoint residues equal to one u with u²=5 in F_7, and the midpoint count is divisible by seven. No sign balance or residue-degree restriction is assumed. This is not an unrestricted positive rank-37 exclusion.

## 1. Local setup and a stronger universal high-count bound

Use the one-zero reduction and notation of the preceding papers. There are 36 unit vectors in seven dimensions, signed nonzero defects rho_i and positive weights alpha_i=(35+rho_i²)^(-1) of total one. Write t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite extension containing the required radicals and Gram entries. Denote its residue field of characteristic seven by k. Low, middle and high counts l,m,h correspond to negative, zero and positive valuation of t_i. Middle residues u_i of t_i are nonzero. Scale low rows and columns of the ordinary Gram by delta_i=1/sqrt(t_i), leaving others unchanged. The scaled Gram is integral; its residue R has rank at most seven. Low block S has diagonal zero and distinct entries with square 6 (hence S∘S=6(J−I)); low-high entries vanish; low-middle pairings have squares 6u_i. The high block C has diagonal one and off-diagonal values (-1±eta)/2 where eta²=3, while middle/high off-diagonal entries satisfy P(c_ij)=−2u_i u_j, P(c)=2c²+2c−1, with high u_i=0.

The established low feature and high feature rank inequalities read

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1  if r_L>0,
    with upper bound 26 if r_L=7, and l<=1 if r_L=0;
    h <= r_H(r_H+3)/2,   r_L+r_H<=7.

We now add a much stronger high bound. Since all entries of C lie in the quadratic field F_7(eta)=F_49 contained in k, its rank over k equals its rank over F_49. The Frobenius automorphism sigma:a↦a^7 fixes F_7 and sends eta to −eta because 3 is nonsquare in F_7. Thus C^sigma has the same rank r_H, and

    C+C^sigma=3I−J.

For h>0 the right-hand rank is h−[h≡3 (mod 7)] (kernel lies in the all-ones direction, with the indicated singularity condition). Consequently

    h−[h≡3 (mod 7)] <= 2r_H <=14.

This excludes h>=16, and h=15 is excluded too since 15 is not 3 modulo seven. In particular h<=14. Further, any two-by-two high principal minor has rank two: its diagonal one and off-diagonal c=(-1±eta)/2 have c!=±1, since eta is not in F_7. Thus h>=2 implies r_H>=2. These facts use only the residue Gram, no affine-hyperplane condition or pole argument.

## 2. Full-rank low block: arithmetic classification of midpoint residues

Suppose the low block has rank seven. In a nondegenerate rank-seven residue coordinate representation, low vectors span the entire space. No high node can occur: it pairs to zero with all low nodes, hence would be zero despite its diagonal one. Thus h=0. We prove a necessary classification of the middle nodes valid for **any** count in this full-low branch.

Fix a square root sqrt(6) in k; it generates F_49 because 6 is nonsquare in F_7. (There are distinct low nodes in the rank-seven block, so this root is indeed present.) Write the low Gram as sqrt(6) A with A having zero diagonal and off-diagonal ±1, all in F_7. Choose seven low coordinate vectors forming a basis; their principal normalized Gram minor A_0 in A is nonsingular. Relative to this residue basis the metric is B=sqrt(6) A_0. For a middle unit vector X_i, extend the residue field if needed to take a square root of its nonzero residue u_i; set V_i=X_i/sqrt(u_i). Its pairings with the seven low basis vectors are ±sqrt(6), because the squared low-middle pairings are 6u_i. Thus its coordinates satisfy

    A_0 V_i=s_i,   s_i in {+1,−1}^7,

and are in F_7. In particular r_i=V_i^T A_0 V_i lies in F_7 and is nonzero, since

    1/u_i=<V_i,V_i>=sqrt(6) r_i.

Consequently u_i lies in F_49, has u_i^7=−u_i, and u_i² is nonsquare in F_7. The possible squares are exactly among {3,5,6}; singular residues (u_i²=2) are impossible. All midpoint b weights are therefore integral, with residues beta_i=1/(5+u_i²) in F_7.

The ordinary pairing between two middle nodes is c_ij=sqrt(6)*sqrt(u_i)*sqrt(u_j)*r_ij, where r_ij=V_i^T A_0 V_j lies in F_7. Its square lies in F_7 since u_i u_j is fixed by Frobenius. The residue identity P(c_ij)=−2u_i u_j for distinct nodes gives 2c_ij in F_7 as well. Thus every middle ordinary pairing lies in F_7 (including diagonal one).

We can and do take sqrt(u_i) in F_49: its square u_i has norm u_i^8=−u_i² to F_7, a square in F_7 because both −1 and u_i² are nonsquare. Explicitly u_i^24=(u_i^8)^3=1, showing u_i is a square in the cyclic multiplicative group of F_49. Fix j in F_49 with j²=−1; this is possible since −1 is nonsquare in F_7 but square in its quadratic extension. For each i we have sqrt(u_i)^7=epsilon_i j sqrt(u_i), where epsilon_i=±1, because the square of this ratio is −1. Applying Frobenius to c_ij and using sqrt(6)^7=−sqrt(6) gives

    c_ij = epsilon_i epsilon_j c_ij.

So opposite epsilon signs are orthogonal, c_ij=0. If both epsilon groups occur, the polynomial relation for such pairs immediately gives u_i u_j=1/2=4 on every cross pair. All residues u_i in either epsilon group must then be the same (fix a node in the opposite group). Their squares multiply to 16=2 in F_7.

The exact scalar mass and defect identities reduce to

    sum_middle beta_i=0,   sum_middle u_i beta_i=0,

because every low node has v(t_i)<0 and both b_i and t_i b_i have positive valuations. The corresponding reduced vector equations are

    sum_middle beta_i X_i=0,   sum_middle u_i beta_i X_i=0.

Indeed the exact Gram mass and defect rows sum b_i G_ji=sum t_i b_i G_ji=0. Multiplying by the row scaling delta_j and using the scaled integral Gram, their low-column coefficients are b_i/delta_i and t_i b_i/delta_i, with valuations −3v(t_i)/2 and −v(t_i)/2, both strictly positive. Thus on every low row only the middle contributions survive on reduction. The full low coordinate span makes these vector combinations zero.

If both epsilon groups occur, their two fixed distinct u residues satisfy the two scalar equations separately: each group size is divisible by seven, since its constant beta is nonzero. There are only three possible pairs of squared residue types with product 2: (3,3), (5,6), (6,5). This can be checked directly in F_7. The same-type middle pairing equation has no roots in F_7 for u²=3 (it would demand P(c)=1); hence such a group cannot contain two nodes. For u²=6, distinct within-type pairings are all 3 (P(c)=2 has the single root 3). The vector mass and defect equations separate the two epsilon groups (constant distinct u), and each group must have zero coordinate sum. In a u²=6 group of size n divisible by seven, the row sum is 1+3(n−1)=3n−2≠0, contradiction. Thus both-epsilon configurations are impossible.

If only one epsilon group occurs, fix a possible element u_0 in that group with u_0²=3; this need not be by itself an actual node. The u_i are exactly among u_0,2u_0,4u_0, since ratios within one epsilon group are squares in F_7. To see this, sqrt(u_i)/sqrt(u_j) is fixed by Frobenius for equal epsilon sign, so its square is a square in F_7; conversely multiplying u by a square preserves epsilon. The three types have u²=3,5,6 respectively, with b residues 1,5,2. A type-3 group has at most one node (P(c)=1 has no roots). Types 5 and 6 cannot coexist in this epsilon group: their u product equals 3, again demanding P(c)=1. Let n_3,n_5,n_6 be the counts. The two scalar equations reduce to

    n_3+5n_5+2n_6=0,    n_3+3n_5+n_6=0.

At most one of n_5,n_6 is nonzero; their difference gives n_3=0 and the remaining count divisible by seven (using n_3<=1). Type 6 alone is excluded by its constant pairing 3 and zero vector sum, as above. Thus only a single common u residue of square 5 remains, with m divisible by seven. Its distinct middle pairings are exactly among 2 and 4 (P(c)=4). This proves the full-low arithmetic classification.

## 3. Consequent exclusion of midpoint counts eleven, twelve and thirteen

Using the prior minimum eleven, enumerate the low/high inequalities of Section 1, including the universal high Frobenius bound. For m=11,12,13, the only permitted sizes are respectively (l,h)=(25,0),(24,0),(23,0), each requiring rank-seven low block. This is exact bounded integer enumeration, replayed below. By Section 2 their midpoint count would have to be divisible by seven, impossible. This excludes all three counts. It also replaces more involved high-span arguments by the single Frobenius rank bound.

## 4. Count fourteen: full-scaled feature covariance and a graph contradiction

For m=14, the same inequalities (also requiring r_H>=2 for h>=2) permit only l=22,h=0,r_L=7. The preceding classification makes all fourteen middle nodes nonsingular, of one common u residue with u²=5, and gives their ordinary residue Gram C diagonal one and off-diagonal entries 2 or 4. We derive a tighter covariance from the full scaled reduction.

In the nondegenerate rank-seven residue coordinate representation let X_i denote scaled residue vectors, with norm delta_i² (zero for low, one for middle). Write lambda_i for the residue of delta_i (zero or one), and xi_i for the residue of rho_i delta_i²/sqrt(7) (one for low, u for middle). The exact K-kernel equation, multiplied row/column by delta_i² delta_j² and divided by 7, gives a full polynomial pairing on the 36-dimensional features

    (X_i⊗X_i, lambda_i X_i, xi_i).

Specifically its form is block diagonal, quadratic induced metric coefficient 9/2 minus one-half trace-product, linear coefficient one, scalar coefficient one; on residue its quadratic coefficient is one. Its off-diagonal pairings vanish by K(c_ij)=−rho_i rho_j. Its diagonal entries are 5lambda_i^4+xi_i², which are one at low nodes and 3 at middle nodes (because u²=5). Thus its Gram is a nonsingular diagonal matrix on exactly 36 features. The square feature matrix Z is invertible, as is the block-diagonal pairing M; writing D for the diagonal Gram gives Z D^(-1) Z^T=M^(-1). From the linear block and its cross with the scalar coordinate,

    sum_middle X_i⊗X_i=3B^(-1),   sum_middle X_i=0,

where B is the residue metric. The second follows since u!=0 and all middle diagonal weights equal 3. Therefore the middle Gram C satisfies C²=3C and C E=0 for its all-ones vector E.

Define the ordinary 14-vertex simple graph adjacency A by the middle off-diagonal entry 2 (absence corresponds to 4), with diagonal zero. Then in F_7,

    C=4I+5A+4J.

A row of C has sum zero, so a vertex degree is congruent to 2 modulo seven, hence is 2 or 9 as a nonnegative integer at most 13. Thus A J=J A=2J in F_7 and J²=14J=0. Expanding C²=3C yields

    A²=6I−A+3J.

For adjacent vertices their common-neighbor count is congruent to 2 modulo seven. No degree-two vertex can occur, since on any of its adjacent edges the common-neighbor count is at most one. Therefore every vertex has degree nine. On an adjacent pair the common-neighbor count is then at most eight, so the congruence forces exactly two. But in the twelve other vertices each adjacent vertex has eight neighbors, and their intersection contains at least 8+8−12=4. This contradiction excludes m=14.

## 5. Count fifteen: tight low tensor span with one high node

At m=15 the exact low/high bounds of Section 1 allow l=21,h=0,r_L=7 or l=20,h=1,r_L=6,r_H=1. The first is excluded by Section 2 since 15 is not divisible by seven. The low vectors lie in the perpendicular space of the high unit vector H. This perpendicular is a nondegenerate rank-six space, and low vectors span it (the full residue rank is at most seven and low block rank is six). The 20 isotropic low coordinate tensors have Gram S∘S=6(J−I) of rank20 (20 is not 1 modulo seven). In the relative six-dimensional metric, the trace-zero symmetric tensor subspace has dimension 20 and is nondegenerate (trace tensor norm six is nonzero). Thus the low tensors span this entire subspace; its perpendicular in the symmetric square is the one-dimensional trace tensor span, generated by a rank-six tensor g_L.

For any midpoint residue coordinate vector X_i write X_i=y_i+c_i H, with y_i in the low span, c_i=(-1+s_i eta)/2 (s_i=±1) its high pairing. The normalized low tensor Y_i=y_i⊗y_i/u_i has pairing 6 with each low tensor. Hence differences Y_i−Y_j lie in the trace tensor span. Every such difference has matrix rank at most two, while any nonzero multiple of g_L has rank six. Therefore all Y_i coincide. They are nonzero by the nonzero low-middle pairings. Fix a square root for one u and write their common tensor as V⊗V, so y_i=±sqrt(u_i)V for all i. The norm identity now gives

    u_i <V,V>=1−c_i²=s_i eta/2.

In particular V has nonzero norm and u_i=s_i u_0 for a fixed u_0!=0. Moreover u_0 is in F_7. To see this, select six low basis vectors whose normalized Gram is over F_7 up to the factor sqrt(6), as in Section 2. The vector V pairs with them in ±sqrt(6), so its basis coordinates belong to F_7 and <V,V>=sqrt(6) r for a nonzero r in F_7. Both eta and sqrt(6) are anti-fixed by Frobenius, so their ratio is fixed. The displayed equation gives u_0 in F_7.

Within one high pairing sign, two midpoint nodes have the same u and the same c_i. If their signs of y_i=±sqrt(u_i)V were opposite, their mutual ordinary pairing would be

    c_i²−(1−c_i²)=2c_i²−1=1−s_i eta.

But P(1−s_i eta)=2+s_i eta has nonzero eta coefficient, whereas the distinct-middle equation demands −2u_i u_j in F_7. This is impossible. Thus every high-sign group has a common oriented coordinate residue vector. Among fifteen midpoint nodes, one of at most two such groups repeats; its mutual ordinary pairing is one, so −2u_0²=P(1)=3 gives u_0²=2. Hence all middle nodes are singular and the singular residue signs correspond to the two high pairing signs (one group can be empty).

Both singular sign scalar aggregates are integral by the exact scalar mass and defect pole-separation equations; the low b,t b have positive valuations (as in Section 2), and the high weight residue is q=1/5. In residue their sum is −q, and their difference is in F_7 by the pole correction formula t_i b_i=±t_0 b_i+1/(t_i±t_0) with t_0²=−5. Explicitly divide the defect equation by the nonzero t_0 residue u_0, obtaining a correction determined by the sign counts divided by 2u_0²=4; high t b vanish. Thus both sign aggregate residues B_+,B_- lie in F_7. The previous exact high-row pole cancellation applies to the single high row: within each sign subgroup the common high pairing sign ensures the weighted pairing reduces to its aggregate times c_+ or c_- (use R_i=9G_ji+1 and its common radical residue). The low-column contributions in that row vanish because the scaled Gram is integral and b_i/delta_i have positive valuation. Consequently the high row mass equation reduces to

    0=q+B_+ c_+ + B_- c_-.

Its constant part is q−(B_++B_-)/2=3q/2=3/10=1 in F_7, and its other terms are prime-field multiples of eta. This is impossible. The count fifteen is excluded.

## 6. Scope and exact reproduction

The exact high Frobenius bound holds for all residue configurations of the one-zero reduction, not just these midpoint counts. The full-rank low classification also holds independently of the number of middle nodes. Together with the previously proved minimum eleven, the finite size-table exclusions and the fourteen/fifteen arguments prove the lower bound of sixteen at each place above seven. Larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 remain undecided.

The separate verifier below checks the finite size tables with the strengthened bounds, prime-field residue polynomial table, arithmetic conditions of the full-low classification, matrix expansion for the fourteen-node graph, and fifteen-node constants. The Frobenius, tensor-rank, covariance and graph arguments in the proof are symbolic/exact and work over arbitrary residue extensions.

```python
from fractions import Fraction as F
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1-int(r==7)

def cases(m):
    out=[]
    for h in range(37-m):
        l=36-m-h
        rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
        rh=next(r for r in range(37) if r*(r+3)//2>=h and 2*r>=h-int(h%7==3) and (h<2 or r>=2))
        if rl+rh<=7:out.append((l,h,rl,rh))
    return out
rows={m:cases(m) for m in range(11,16)}
assert rows=={11:[(25,0,7,0)],12:[(24,0,7,0)],13:[(23,0,7,0)],14:[(22,0,7,0)],15:[(21,0,7,0),(20,1,6,1)]}
Sq={x*x%7 for x in range(7)}
assert Sq=={0,1,2,4}
assert 3 not in Sq and 6 not in Sq and (-1)%7 not in Sq
P=lambda c:(2*c*c+2*c-1)%7
roots={s:[c for c in range(7) if P(c)==(-2*s)%7] for s in [3,5,6]}
assert roots=={3:[],5:[2,4],6:[3]}
assert {(a,b) for a in (3,5,6) for b in (3,5,6) if a*b%7==2}=={(3,3),(5,6),(6,5)}
assert [mod7(F(1,5+s)) for s in (3,5,6)]==[1,5,2]
assert [(3*a*a)%7 for a in (1,2,4)]==[3,5,6]
assert (-3*2)%7==1 and P(0)==6
assert all(m%7 for m in (11,12,13,15))
# h=14, C=4I+5A+4J, AJ=JA=2J, J²=0; exact coefficient expansion.
# tuple coefficients of I,A,A²,J
C2=(16%7,40%7,25%7,(32+40*2)%7)
threeC=(12%7,15%7,0,12%7)
diff=tuple((a-b)%7 for a,b in zip(C2,threeC))
assert diff==(4,4,4,2)
assert [k for k in range(14) if (1+2*k+4*(13-k))%7==0]==[2,9]
assert [n for n in range(9) if n%7==2]==[2] and 8+8-12==4
# eta formal quadratic, eta²=3; P(1-s eta) = 2+s eta for signs s=±1.
z=S.symbols('z')
for sgn in (-1,1):
    expr=2*(1-sgn*z)**2+2*(1-sgn*z)-1-(2+sgn*z)
    rem=S.rem(S.Poly(expr,z,modulus=7),S.Poly(z*z-3,z,modulus=7))
    assert rem.is_zero
assert mod7(F(3,10))==1
print('Midpoint count size cases:',rows)
print('Full-low same-type residue roots:',roots)
print('Fourteen-node adjacency common-neighbor contradiction: expected 2, lower bound 4.')
print('Fifteen-node same-high-sign opposite-orientation polynomial impossible.')
print('Exactly eleven through fifteen midpoint counts excluded.')

```

Exact output:

```text
Midpoint count size cases: {11: [(25, 0, 7, 0)], 12: [(24, 0, 7, 0)], 13: [(23, 0, 7, 0)], 14: [(22, 0, 7, 0)], 15: [(21, 0, 7, 0), (20, 1, 6, 1)]}
Full-low same-type residue roots: {3: [], 5: [2, 4], 6: [3]}
Fourteen-node adjacency common-neighbor contradiction: expected 2, lower bound 4.
Fifteen-node same-high-sign opposite-orientation polynomial impossible.
Exactly eleven through fifteen midpoint counts excluded.
```
