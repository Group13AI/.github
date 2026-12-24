# At least ten midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact low-rank residue refinement and tight affine-quadric feature obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eight-midpoint necessary condition](r8-positive37-one-zero-eight-midpoint-valuations.md) · [Nine-midpoint necessary condition](r8-positive37-one-zero-nine-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v of F above seven, with e=v(7) in integer normalization, at least ten defects have valuation exactly e/2. This excludes exactly nine midpoint nodes, advancing the preceding bound of nine. It makes no sign-balance assumption and is not an unrestricted rank-37 exclusion.

## 1. Local setup and refined low/high size cases

Use the established reduction and preceding papers' notation. The weights and scaled defects are alpha_i=(35+rho_i²)^(-1), t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1), in a finite local extension containing the required radicals and Gram entries. The ordinary Gram G of the unit vectors has rank at most seven. Count nodes as low, middle and high when the valuation of t_i is negative, zero or positive, with sizes l,m,h. The residue field k has characteristic seven. Middle residues u_i are nonzero; those with u_i²=2 are singular, with pole weights b_i, and all other middle weights are integral.

The preceding low-node scaling and residue rank inequalities give a low residue block S with diagonal zero and S∘S=6(J−I), zero low-high block and nonzero low-middle pairing squares. For S of rank r_L>0, the rank of S∘S is at most r_L(r_L+1)/2−1, by representing S with null coordinate vectors in a nondegenerate rank-r_L metric and placing their symmetric quadratic tensors in the trace-zero hyperplane. The high residue block satisfies h<=r_H(r_H+3)/2 from the full-rank entrywise polynomial P(c)=2c²+2c−1. Also r_L+r_H<=7.

We further strengthen the low inequality at r_L=7. In this case the induced bilinear form on the symmetric tensor square is nondegenerate (the symmetric and alternating tensors are orthogonal complements in characteristic not two). The trace tensor g, representing the norm functional in the induced metric, has norm seven, zero in k. It is nonzero, so the trace-zero hyperplane g^perp has radical exactly span(g): its orthogonal complement is span(g), and g itself lies in the hyperplane. The pairing on trace-zero tensors therefore has rank 27−1=26, not merely dimension 27. Thus rank(S∘S)<=26 if r_L=7.

Suppose m=9, so l+h=27. The earlier strengthened low bound allows exactly (l,h)=(27,0),(1,26),(0,27), with minimal high rank six in the latter two and low rank seven in the first. These finite integer cases are replayed below. The new radical refinement excludes (27,0): rank S∘S=27 (because 27 is not 1 modulo seven), while its upper bound is 26.

If (l,h)=(1,26), the high rank is at least six. In a nondegenerate representation of the full residue Gram, of rank at most seven, rank-seven high span would immediately contradict the low-middle pairings, since the low vector pairs to zero to all high vectors. If the high block rank is six, its coordinate span must have dimension exactly six: dimension seven in a nondegenerate seven-dimensional space would give rank seven. Thus the high span is nondegenerate of dimension six. Its perpendicular has dimension at most one and is nondegenerate. A vector of norm zero there is necessarily zero, including the low vector (by its scaled diagonal). This again contradicts the nonzero low-middle pairings. Hence l=0,h=27.

The high block cannot have rank six either. If it did, unit coordinate vectors in a nondegenerate six-dimensional form have linear-plus-quadratic feature dimension 6+21=27, and the polynomial Gram P(c) is 3I_27. Its feature pairing is block diagonal by linear/quadratic degree (the constant term is expressed by the product of unit norms). A square feature matrix Z with Z^T M Z=3I is invertible, and Z Z^T=3 M^(-1). The vanishing linear-quadratic cross block, contracted with the norm functional, gives sum of the high vectors equal to zero. Yet all off-diagonal high pairings are (-1±eta)/2 with eta²=3, so each row sum has constant term 1−26/2=−12!=0 in F_7 and remaining term an integer multiple of eta. Since eta is not in F_7 this is impossible. Consequently the high rank is seven, and its coordinate span is the full seven-dimensional residue coordinate space.

## 2. The high vectors must lie in a nonzero affine hyperplane

Since l=0, the original Gram is integral. Choose seven high indices with unit principal Gram minor B and express all vectors in this integral basis; all have norm one for metric B. The exact moment identities established in the preceding papers include the mass, centroid, scalar defect and defect-centroid sums

    sum b_i=7,   sum b_i x_i=0,   sum t_i b_i=0,   sum t_i b_i x_i=0.

With z(x)=(x,x⊗x), the feature pairing M_0 has exact Gram M_0(z_i,z_j)=[i=j]/b_i−t_i t_j. In residue it is nondegenerate as proved earlier: its quadratic form is the induced tensor form minus a square-zero trace rank-one perturbation (the trace tensor has norm seven). The 27 high features have Gram 5I and span a nondegenerate 27-dimensional subspace in dimension 35, leaving a nondegenerate complement of dimension eight containing all middle features.

We first check that the affine obstruction from the previous papers still applies even though the earlier rank contradiction is no longer available at h=27. If both singular residue signs occur, normalize each singular residue feature y_i=z(X_i)/u_i. All mutual pairings are −1, including diagonals. Thus their difference span is totally isotropic inside the perpendicular of nonzero-norm y_0 in the high complement, a nondegenerate space of dimension seven. Its dimension is at most three. The trace functional takes the two distinct levels ±1/u on these normalized features, so each sign's features lie in an affine space of dimension at most two. As in the nine-midpoint paper, four distinct same-sign residue coordinate vectors would then have a feature dependence of minimal support four: three distinct unit features are independent, and the augmented row space of a full-support four-term dependence has rank at most two because it is totally isotropic in a nonsingular four-dimensional diagonal form. The four coordinate vectors would be collinear. But no three distinct middle coordinate vectors are collinear here, because some high vector pairs nontrivially with their line direction (the high span is full), yet it takes only two possible pairing values on middle vectors. Consequently each singular sign has at most three distinct coordinate geometries, and those are affinely independent.

The preceding pole-separation proof applies verbatim. In particular each singular sign has integral total scalar pole aggregate by the scalar mass and defect equations; and on every high row it has an integral separate weighted pairing sum by the corresponding vector equations and the exact pole identity t_i b_i=epsilon*t_0 b_i+1/(t_i+epsilon*t_0), t_0²=−5. The exact high-pairing cancellation

    b_i(R_i−R_0)=−18t_j/[(t_i+epsilon*t_0)(R_i+R_0)]

for a high row j and common pairing sign has strictly positive valuation, with R_i=9G_ji+1 and R_0²=10−18t_j epsilon*t_0 chosen with the common residue. Thus the scalar pole aggregates over either ordinary pairing sign on a high row are integral. The coefficient matrix of the total sum and high plus-pairing subsets, restricted to the affinely independent residue geometries of each singular sign, has full column rank on reduction: its row span equals that of the high pairings together with a constant row, and the high span is full. An integral unit minor therefore makes every separate sign/geometry scalar aggregate integral.

The generalized affine obstruction of the two preceding papers now supplies an affine hyperplane of nonzero constant containing every high vector. For completeness, if geometry aggregates are integral, let X_g denote their residue coordinates and B_g their scalar residues (also include nonsingular nodes with individual weights). The scalar sum gives sum B_g=−h/5 in F_7. Every high row of the mass equation reduces to

    0 = (1/5)[1−(h−1)/2+a eta/2]+sum_g B_g[−1/2+s_g eta/2],

where a is an integer and s_g=±1. It implies sum_g B_g s_g belongs to the same nonzero coset F_7+kappa/eta for fixed kappa!=0 in F_7 (the constant mismatch is 3/10). Apply an F_7-linear functional on k/F_7 nonzero on this coset's class, defining a_g from the B_g classes. Their sum is zero and every high x satisfies <x,sum_g a_g X_g>=lambda for a common lambda!=0. This also covers no singular nodes. If there is only one singular sign, the earlier exact defect-elimination formula (six-midpoint residue-restrictions paper) yields the same type of coset with nonsingular coefficients c_i=1/[u(w_i+u)]; it likewise produces a nonzero affine hyperplane. Thus in all cases the high coordinate vectors satisfy

    <x,Y>=lambda !=0

for one vector Y over k. Unlike in the preceding paper, the bound of 27 on affine unit-feature rank is now tight, so a separate obstruction is necessary.

## 3. Nonisotropic normal: translate to a tight six-dimensional feature system

The coordinate space is a nondegenerate seven-dimensional bilinear space over k. Suppose first s=<Y,Y>!=0. Put x_0=(lambda/s)Y, q=<x_0,x_0>=lambda²/s!=0. Every high vector is x=x_0+y with y in the nondegenerate six-dimensional space Y^perp and common norm t=<y,y>=1−q. For two high nodes write c'=<y_i,y_j>. Their original pairing is q+c'. Expanding the entrywise polynomial gives

    P(q+c')=2(c')²+(4q+2)c'+beta,
    beta=2q²+2q−1.

### Case t!=0

Use the 27-dimensional features (y,y⊗y), and represent the constant beta by (beta/t²) times the product of the two quadratic trace functionals, since both norms equal t. The resulting pairing M is block diagonal by degree, with quadratic part

    M_Q(T,S)=2<T,S> + (beta/t²) tr(T) tr(S).

Here <T,S> is the induced tensor form on the symmetric square of the six-dimensional metric. The Gram of the 27 high features is 3I, so their square feature matrix Z and M are nonsingular and Z Z^T=3 M^(-1). Let g denote the trace tensor, of squared norm six, and tau the trace functional. Under the induced form the quadratic operator is 2I+(beta/t²)g tau. Its eigenvalue on g is 2+6beta/t², nonzero by nonsingularity of M_Q. Thus contracting the quadratic block identity with tau on both sides gives

    27 t² = 3 * 6/(2+6beta/t²).

In characteristic seven 27=6, so after cancellation and rearrangement this forces

    2t²+6beta=3.

Substituting t=1−q and beta=2q²+2q−1, the left side reduces to 3+q modulo seven (the quadratic coefficient is 14). The equation forces q=0, contradiction to lambda!=0 and s!=0. This argument uses only exact moments of an invertible feature matrix; no real positivity is invoked after reduction.

### Case t=0

Now q=1. Use features (1,y,T_y), where T_y=y⊗y lies in the trace-zero symmetric-square space of dimension 20, since every y has zero norm. Together with six linear coordinates and the constant this gives dimension 27. The polynomial is P(1+c')=3+6c'+2(c')², yielding a block-diagonal feature pairing with linear block 6 times the nondegenerate six-dimensional metric. Again the square feature matrix is invertible from Gram 3I and Z Z^T=3 M^(-1). The linear block identity, contracted with the metric, gives sum_i <y_i,y_i>=3*6/6=3 in k. But every y_i has norm zero. This is impossible. The nonisotropic normal case is excluded.

## 4. Isotropic normal: a tight parabolic-distance feature system

Now suppose <Y,Y>=0. Since lambda!=0, Y is nonzero. Choose x_0 with <x_0,Y>=lambda and make it isotropic by shifting it by −<x_0,x_0>Y/(2lambda), preserving that pairing. The plane span(x_0,Y) is nondegenerate hyperbolic because its Gram is [[0,lambda],[lambda,0]]. Its perpendicular W has dimension five and is nondegenerate. Every vector x satisfying the affine equation and unit norm is uniquely of the form

    x=x_0+y+[(1−<y,y>)/(2lambda)]Y,     y in W.

Its pairing with another such vector is

    c=1−d²/2,   d²=<y_i−y_j,y_i−y_j>.

Therefore P(c)=3−3d²+(d²)²/2. Write n_i=<y_i,y_i>, c'=<y_i,y_j>. Expanding in d²=n_i+n_j−2c' yields

    P(c)=3−3(n_i+n_j)+6c'
         +(n_i²+n_j²)/2+n_i n_j−2(n_i+n_j)c'+2(c')².

This is an exact bilinear pairing of the feature list

    (1, y, y⊗y, <y,y> y, <y,y>²),

of dimension 1+5+15+5+1=27. The constant term, norm-linear terms, quadratic pairings and norm-weighted linear cross terms are all represented by the listed coordinates. In particular the last scalar feature n_i² couples *only* to the constant feature with coefficient 1/2; the other terms contain no such quartic scalar.

For the 27 high vectors the polynomial Gram is 3I, so this square feature matrix Z and its symmetric pairing matrix M are nonsingular. As before Z Z^T=3 M^(-1). Index the constant feature by 0 and last quartic scalar by a. The a-th row of M has its sole nonzero entry M_{a0}=1/2. Thus the (a,0) entry of M M^(-1)=I gives (1/2)(M^(-1))_{00}=0, since a!=0. Hence the constant-constant entry of Z Z^T would be zero. Every feature vector has constant coordinate one, so that entry equals 27=6 in k, contradiction. This excludes the isotropic normal case and completes the exactly-nine-midpoint exclusion.

## 5. Exact reproduction and scope

The local size table, trace-radical refinement and the two tight affine feature contradictions are exact algebra over fields of characteristic seven. They do not assume residue degree or positivity. The verifier below independently checks the finite count table, all polynomial constants, the trace contraction simplification to q=0, the parabolic distance expansion and feature dimensions. The arguments apply over arbitrary residue-field extensions.

Together with the preceding theorem the new bound is at least ten exact half-valuation defects at every place above seven. Larger midpoint counts, nonalgebraic defects, the zero-free branch and unrestricted positive rank 37 remain outside this result.

```python
from fractions import Fraction as F
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def old_low(r):return 0 if r==0 else r*(r+1)//2-1

def refined_low(r):return old_low(r)-int(r==7)

def cases(lb):
    out=[]
    for h in range(28):
        l=27-h
        rl=next(r for r in range(37) if lb(r)>=l-int(l%7==1))
        rh=next(r for r in range(37) if r*(r+3)//2>=h)
        if rl+rh<=7:out.append((l,h,rl,rh))
    return out
assert cases(old_low)==[(27,0,7,0),(1,26,0,6),(0,27,0,6)]
assert cases(refined_low)==[(1,26,0,6),(0,27,0,6)]
assert refined_low(7)==26 and 27%7==6
assert 6+6*7//2==27 and (1-26//2)%7==2
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert 35-27==8 and (8-1)//2==3
q,c,ni,nj=S.symbols('q c ni nj')
P=lambda x:2*x*x+2*x-1
beta=2*q*q+2*q-1
assert S.expand(P(q+c)-(2*c*c+(4*q+2)*c+beta))==0
trace_equation=2*(1-q)**2+6*beta-3
assert S.Poly(S.expand(trace_equation-q),q,modulus=7).is_zero
assert 1+6+(6*7//2-1)==27
assert mod7(F(3*6,6))==3!=0
parabolic=3-3*(ni+nj)+6*c+(ni*ni+nj*nj)/2+ni*nj-2*(ni+nj)*c+2*c*c
assert S.expand(P(1-(ni+nj-2*c)/2)-parabolic)==0
assert 1+5+5*6//2+5+1==27
# Last feature n_i^2 couples only to the constant with coeff 1/2.
assert S.Poly(parabolic,ni).coeff_monomial(ni**2)==S.Rational(1,2)
assert mod7(F(1,2))!=0 and 27%7!=0
print('Nine-midpoint size cases:',cases(old_low))
print('Low trace-radical refined cases:',cases(refined_low))
print('Nonisotropic normal: quadratic trace equation reduces to q=0.')
print('Zero translated norm: trace contradiction 3 != 0.')
print('Isotropic normal: 27 parabolic features, quartic scalar couples only to constant.')
print('Exactly nine midpoint defects excluded.')

```

Exact output:

```text
Nine-midpoint size cases: [(27, 0, 7, 0), (1, 26, 0, 6), (0, 27, 0, 6)]
Low trace-radical refined cases: [(1, 26, 0, 6), (0, 27, 0, 6)]
Nonisotropic normal: quadratic trace equation reduces to q=0.
Zero translated norm: trace contradiction 3 != 0.
Isotropic normal: 27 parabolic features, quartic scalar couples only to constant.
Exactly nine midpoint defects excluded.
```
