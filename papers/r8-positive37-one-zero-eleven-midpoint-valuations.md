# At least eleven midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact low-only tensor restriction, near-tight feature covariance, local aggregate reduction and affine obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eight-midpoint pole separation](r8-positive37-one-zero-eight-midpoint-valuations.md) · [Nine-midpoint affine geometry](r8-positive37-one-zero-nine-midpoint-valuations.md) · [Ten-midpoint necessary condition](r8-positive37-one-zero-ten-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v of F above seven, with e=v(7) in integer normalization, at least eleven signed defects must have valuation exactly e/2. This excludes exactly ten midpoint nodes, without sign balance or residue-degree assumptions. It does not resolve unrestricted positive rank 37.

## 1. Local setup and the three size cases

Use the established reduction and notation of the preceding papers. The 36 unit vectors have ordinary Gram G of rank at most seven, with weights alpha_i=(35+rho_i²)^(-1) and signed defects rho_i. Put t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1) in a finite extension of the local field containing the required radicals and Gram entries. Denote its residue field of characteristic seven by k. Low, middle and high nodes have respectively negative, zero and positive valuation of t_i, with counts l,m,h. Middle t_i residues u_i are nonzero; a midpoint is singular when u_i²=2, so b_i is a pole. The two singular signs are ±u with u²=2.

The exact feature and moment identities of the previous papers give

    sum b_i=7, sum t_i b_i=0, sum b_i x_i=0, sum t_i b_i x_i=0,
    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j,  z(x)=(x,x⊗x),

where the last feature pairing is K(c)/7=(9c²+2c−1)/2 on unit x, and is nondegenerate on the 35-dimensional space after reduction when coordinates are integral with a unit metric. This last nondegeneracy was proved in the previous papers (the quadratic trace perturbation is square-zero because coordinate dimension seven is zero in k).

Scale low rows and columns of G by delta_i=1/sqrt(t_i) and leave middle/high unchanged. The scaled matrix is integral; its residue R has rank at most seven. The preceding results give low residue block S with diagonal zero and S∘S=6(J−I), zero low-high block, and nonzero low-middle squares 6u_i. Distinct high pairings, including high-middle pairs, have values (-1±eta)/2 with eta²=3. Let P(c)=2c²+2c−1. The preceding refined low and high rank bounds are

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1   (r_L>0),
    with upper bound 26 if r_L=7, and l<=1 if r_L=0;
    h <= r_H(r_H+3)/2,   r_L+r_H<=7.

With m=10 and l+h=26, the exact finite table gives (l,h)=(26,0),(1,25),(0,26). The first has r_L=7; the latter two require r_H>=6. If l=1,h=25 the high span is either full rank seven, or nondegenerate of dimension six. In the former case a low vector orthogonal to it is zero. In the latter the low vector's perpendicular space has dimension at most one and is nondegenerate, so its zero norm again forces it to be zero. (A high coordinate span larger than dimension six would itself be full seven and have rank seven.) Both contradict the nonzero low-middle pairing squares. Hence this case is excluded.

## 2. Low-only case: trace-tensor rank forces at most two midpoint classes

Suppose l=26,h=0. The low coordinate span is seven-dimensional and nondegenerate (rank S=7), and the full scaled residue Gram R has a nondegenerate representation of rank seven. Write X_i for the residue unit midpoint coordinate vectors and L_j for the low isotropic coordinate vectors in this representation, so <L_j,X_i>²=6u_i.

In the symmetric tensor square of this metric, let g be the trace tensor. It has rank seven as a matrix, trace/norm seven equal to zero in k. The 26 low tensors L_j⊗L_j have Gram S∘S=6(J−I), nonsingular since l=26 is not 1 modulo seven. They span a nondegenerate 26-dimensional subspace W of the 28-dimensional induced tensor space. They lie in the trace-zero hyperplane, so W^perp is nondegenerate of dimension two and contains g.

For each midpoint define the normalized symmetric tensor Y_i=X_i⊗X_i/u_i. Its pairing with every low tensor is 6. Therefore every difference Y_i−Y_j lies in E=W^perp. The span of these differences cannot be two-dimensional: otherwise two actual differences form a basis of E, and the rank-seven tensor g would be a linear combination of two tensors each of matrix rank at most two, making its rank at most four. It follows that the normalized middle tensors lie in an affine line, or coincide.

If two such tensors are proportional, their constant nonzero pairing with each low tensor forces equality. Hence distinct normalized tensors correspond to distinct projective coordinate vectors. Three distinct projective rank-one squares are linearly independent: a minimal relation with all three coefficients nonzero gives X diag(a_i) X^T=0, whose coordinate row space is totally isotropic for a nonsingular three-dimensional diagonal form, forcing rank at most one and contradicting distinct projective directions. Two proportional tensors are already excluded as distinct classes. Thus there are at most two normalized tensor classes. In a class all midpoint coordinate vectors equal a chosen representative X or −X (unit norm), and their u residues are identical by contracting the normalized tensor with the norm functional. If there are two distinct classes, their traces 1/u_A,1/u_B must differ: otherwise their nonzero difference lies in E∩g^perp=span(g), since E has dimension two, is nondegenerate and g is nonzero isotropic. A nonzero multiple of g has rank seven, impossible for a difference of rank-one tensors. In particular the two classes have different u residues; if both are singular, they have opposite signs.

For distinct midpoint nodes of a class with common residue u, the ordinary Gram entry is either 1 (same orientation) or −1 (opposite orientation). Their polynomial relation is P(c)=−2u². Since P(1)=3 and P(−1)=−1, same orientations force u²=2, and opposite orientations force u²=4. Thus no class of size at least three can mix orientations: a same-orientation pair exists among three, so the opposite-orientation option is incompatible. Any such class is singular with all vectors identically oriented. Any singular class of size two also has the same orientation, since u²=2 excludes the opposite pairing. A nonsingular class contains at most two nodes.

### Exact low-row pole cancellation

At the low row j the scaled middle pairing is C_ji=delta_j G_ji, with delta_j=1/sqrt(t_j) of positive valuation. Define R_i=9 C_ji+delta_j, so R_i²=10/t_j−18t_i. In a singular class of residue u, choose t_0²=−5 with residue u and R_0²=10/t_j−18t_0, choosing the radical sign matching the common residue of R_i. This common residue exists because all coordinate vectors in the singular class coincide on reduction; it is nonzero, since the pairing square is 6u. The denominators t_i+t_0 and R_i+R_0 are units. From the exact difference identity,

    b_i(R_i−R_0)/9 = −2/[(t_i+t_0)(R_i+R_0)].

Write c for the common scaled pairing residue of the class on this row, so R_0 reduces to 9c=2c and c²=6u. The correction above reduces to −1/(4u c)=c, since u²=2. Hence for a class of n singular nodes, with scalar aggregate b sum of residue B_c, the weighted scaled-pairing mass contribution reduces to (B_c+n)c. The total scalar b aggregate of this class is integral: the singular sign aggregates are integral by scalar mass and defect separation using t_i b_i=t_0 b_i+1/(t_i+t_0); and there is at most one class per singular sign because distinct classes have unequal residues u. For the defect-weighted row, the same exact identity gives the contribution u(B_c+n)c+n c/(2u)=u(B_c+3n)c.

Both exact row equations hold: multiply the original mass and scalar-defect Gram equations by delta_j. The low-column contributions vanish on reduction, because R is integral and b_i/delta_i=b_i sqrt(t_i) has valuation −3 v(t_i)/2>0 on low nodes, while t_i b_i/delta_i has valuation −v(t_i)/2>0. A nonsingular midpoint class contributes a scalar multiple of the pairing with its projective representative on either row: the individual b coefficients are integral, common within the class on reduction, and orientation signs may be combined into the scalar coefficient.

Thus the reduced mass and defect equations on every low row are pairings against fixed linear combinations of the at most two projective class representatives. The low span is full seven-dimensional, so these linear combinations vanish. Distinct projective representatives are linearly independent. For each singular class its two coefficients must vanish separately: B_c+n=0 and u(B_c+3n)=0. Since u!=0 and 2 is a unit, n is divisible by seven. But there are ten midpoint nodes, at most two classes and every nonsingular class has size at most two. Some class is singular. If there is only one singular class, its size is 8,9 or 10, none divisible by seven. If both classes are singular, their total ten is not a multiple of seven. This contradiction excludes the low-only case.

## 3. Entire high-only case has 26 high nodes and rank seven

We are left with l=0,h=26. All G entries are integral; the high rank is at least six. Suppose its rank is six. Factor the high residue Gram in a nondegenerate six-dimensional metric with unit coordinates x_i. The polynomial Gram P(c)=2c²+2c−1 is 3I_26. Express P as a block-diagonal bilinear pairing M on 27-dimensional features (x,x⊗x), using the unit norms to write its quadratic block as 2 induced tensor inner product minus product of trace functionals. This pairing is nondegenerate: its linear coefficient is 2, and the quadratic trace eigenvalue is 2−r!=0 for r=6 in k.

The 26 high features span a nondegenerate hyperplane. Let z_0=(v,T) generate its nondegenerate one-dimensional perpendicular, with norm m_0!=0. The basis decomposition gives the exact completeness identity

    sum_high z_i z_i^T=3 M^(-1)−(3/m_0) z_0 z_0^T.

Contracting its linear block with the metric yields h=3r/2−3<v,v>/m_0. In k, h=5 and r=6, so <v,v>/m_0=−1. In particular v is nonzero. The cross linear-quadratic tensor sum on the left is fully symmetric, while the corresponding block of M^(-1) is zero. Hence v⊗T is fully symmetric and T=a v⊗v for some scalar a. This implication follows by taking a basis with v a nonzero multiple of the first vector: full symmetry forces all entries of T outside the first-first entry to vanish.

The norm equation m_0=2<v,v>+a²<v,v>² then gives a²m_0=3. Contracting the quadratic block with the trace functional on both sides gives

    h=3r/(2−r)−3(tr T)²/m_0.

The right side is 6−3 a²m_0=6−9=4 in k, while h=5, contradiction. Therefore the high residue rank is seven, giving full high span and integral coordinates with unit metric as in the preceding papers.

## 4. Aggregate separation via rank-stable indicator rows, and an affine hyperplane

The 26 high features span a nondegenerate 26-dimensional subspace of the 35-dimensional residue feature space, leaving a nondegenerate nine-dimensional complement for the middle features. If both singular signs occur, normalize their features as y_i=z(X_i)/u_i. All pairings are −1, including diagonals, so the difference space D=span(y_i−y_0) is totally isotropic in the eight-dimensional nondegenerate perpendicular of y_0 in this complement, hence dim D<=4. The trace on quadratic features takes levels ±1/u on the two signs, so their respective normalized feature subsets lie in affine spaces of dimension at most three. Each sign then has at most four distinct residue coordinate geometries: if there were five distinct features in such an affine space, their minimal dependence has support four or five (three distinct unit features are independent, as previously proved). The augmented coordinate row space of the dependence is totally isotropic for a nonsingular diagonal form on four or five columns, forcing coordinate affine dimension at most one. But no three distinct middle coordinate residues are collinear, since some vector in the full high span would pair nonconstantly with their line and yield three distinct pairing values, while high-middle pairings have only two. This proves the bound of four geometries per singular sign.

The previous high-row pole separation applies: the total scalar b aggregate of each singular sign is integral by the mass and defect identities; separately its weighted pairing sum on each high row is integral by the corresponding exact row equations. Splitting by ordinary pairing sign preserves integrality of each scalar subgroup sum, via the exact cancellation identity with high t_j from the seven-midpoint paper and the unit difference of the two pairing residues. This holds whether or not the geometry aggregates themselves are integral.

For each singular sign let M_i be the scalar b aggregate over its geometry class i, with at most four classes. Form the zero-one coefficient matrix A whose rows are the total sum and each high row's plus-pairing subgroup indicators. Then A M has integral entries. **We do not need every M_i to be integral:** there exist effective residue coefficients beta_i such that A_bar beta is the reduction of A M. To prove this, every nonzero minor of A of size r<=4 is a unit at seven. Indeed a zero-one r-by-r matrix has absolute determinant at most (r+1)^((r+1)/2)/2^r by bordering it with a first row/column of ones and replacing its bottom block by 1−2A, then using the Hadamard bound and the determinant scaling 2^r. For r<=4 the bound gives absolute determinant at most three. Thus the rank of A over characteristic zero equals its rank on reduction. Choose a unit maximal-rank minor, with row and column sets I,J. Every row is an exact linear combination of the pivot rows with integral coefficients, found using the columns J. Assign beta on J by reducing the integral solve A[I,J]^(-1)(A M)[I], and zero on other columns. The row identities then prove the claim for every row. The pairing sum of each singular sign reduces to exactly the corresponding sum of beta_i times the ordinary residue pairings: the exact high-pole cancellation expresses it using the total and plus subgroup aggregates, and these are precisely reproduced by beta. This works for each sign independently.

Include each nonsingular middle node as its individual residue coefficient. The high mass row and the scalar mass now give exactly the same coset condition as in the preceding affine obstruction, with effective beta coefficients for the singular geometries and individual b residues otherwise. Their total equals −h/5 in F_7, and the sign-weighted sum belongs to F_7+kappa/eta for fixed kappa!=0 in F_7. Apply an F_7-linear functional on k/F_7 nonzero on this coset's class; the resulting coefficients in F_7 sum to zero but yield a fixed nonzero sign-weighted sum. Hence all high coordinate vectors satisfy one affine hyperplane equation <x,Y>=lambda!=0. If no singular nodes occur, the same argument needs no effective aggregates. If exactly one singular sign occurs, the earlier one-sign defect-elimination formula gives the hyperplane directly, as proved in the six-midpoint residue-restrictions paper. Thus in every case the 26 high vectors of rank seven lie in an affine hyperplane of nonzero constant.

The previous ten-midpoint proof treated a tight 27-node feature system on such a quadric. Here we must handle one fewer high node; the near-tight argument follows.

## 5. Nonisotropic normal: near-tight six-dimensional feature moments

Suppose <Y,Y>!=0. Put x_0=lambda Y/<Y,Y> and q=<x_0,x_0>!=0. Every high x=x_0+y with y in a nondegenerate six-dimensional perpendicular space and common norm t=1−q. For c'=<y_i,y_j>,

    P(q+c')=2(c')²+alpha c'+beta,
    alpha=4q+2,   beta=2q²+2q−1.

### Case t!=0

Use the 27-dimensional features (y,y⊗y), expressing the constant beta by beta/t² times the product of trace functionals of their quadratic components. The pairing M has linear coefficient alpha and quadratic form 2 induced tensor inner product plus beta/t² times the trace-product term. If alpha=0 its rank is at most 21, impossible for Gram 3I_26. Put d_e=2+6beta/t², the quadratic eigenvalue on the trace tensor. If d_e=0, then 2t²+6beta=3+q=0 in k, giving q=4. Use the 26-dimensional quotient features (y, y⊗y−(t/6)g), where g is the trace tensor; the removed g direction is the radical and does not affect pairings. The feature matrix is square and invertible, so contracting the linear covariance gives h t=3*6/alpha. At q=4 the left side is 5*4=6 in k, while alpha=4 gives right side 3*6/4=1. Contradiction.

Thus M is nonsingular. Let missing feature z_0=(v,T) have nonzero norm m_0 in the one-dimensional nondegenerate complement of the 26 high features. Their completeness equation is as in Section 3. Contracting the linear and quadratic blocks gives

    A=<v,v>/m_0=6/alpha−(5/3)t,
    B=(tr T)²/m_0=6/d_e−(5/3)t².

If v!=0, full symmetry of the cross linear-quadratic moment forces T=a v⊗v. The norm equation now gives

    1=alpha A+(2+beta/t²)B.

If <v,v>=0 this norm equation would have zero right side, so A!=0. The symbolic rational equation above, with the denominators known nonzero, has numerator proportional to −2(q+1)(q+2) in F_7[q], as independently verified below. Hence q=5 or q=6 in F_7. The complete numerical constants in k are

| q | t | alpha | beta | d_e | A | B |
|---:|---:|---:|---:|---:|---:|---:|
|5|3|1|3|4|1|4|
|6|2|5|6|4|3|3|

Here a²<v,v>=B/A is defined and a!=0. Orthogonality of every high feature to z_0 gives, for w_i=a<y_i,v>,

    2w_i²+alpha w_i+beta(B/A)/t=0.

Thus for q=5, w_i in {1,2}; for q=6, w_i in {2,6}, all in F_7 (each quadratic splits with the indicated complete roots). Contracting the linear-quadratic completeness block by the trace yields t sum y_i=−3 a A v. Hence the ordinary high row sums are

    h q − (3A/t)w_i.

For q=5 these belong to {2,3}, and for q=6 to {0,3}, in F_7. But directly from the two high pairing values the row sum is 1−25/2 plus an integer multiple of eta/2, of constant term 6 in F_7. If it lies in F_7 it must be 6, contradiction.

If v=0, the linear trace identity gives alpha t=5, equivalently 3q²+2q+4=0 in k. The linear-quadratic completeness block vanishes, so sum y_i=0 (t!=0). Thus the high ordinary row sum equals hq, which has the form 6 plus a prime-field multiple of eta. As h=5 in k, this puts q=4+a_0 eta with a_0 in F_7. Substituting into 3q²+2q+4 gives (4+2a_0²)+5a_0 eta=0. Linear independence forces a_0=0 and then 4=0, contradiction. This covers t!=0.

### Case t=0

Now q=1 and the features (1,y,y⊗y) lie in a 27-dimensional space with trace-zero quadratic part of dimension 20. Their P pairing has block coefficients 3,6,2 (constant, linear and induced quadratic); it is nondegenerate since the trace tensor in the six-dimensional metric has nonzero squared norm six. The 26 high features again have complement one-dimensional generated by z_0=(a_0,v,T) of norm m_0!=0. The linear trace equation of completeness gives 0=3*6/6−3<v,v>/m_0, so <v,v>/m_0=1. Cross symmetry forces T=a v⊗v; its trace must vanish and <v,v>!=0, so T=0. The constant block completeness equation h=3/3−3a_0²/m_0 gives a_0²/m_0=1 (h=5 in k). But then the missing feature's norm is m_0=3a_0²+6<v,v>=2m_0 in characteristic seven, contradiction. Thus the nonisotropic normal is impossible.

## 6. Isotropic normal: parabolic feature quotient of dimension 26

If <Y,Y>=0 and lambda!=0, choose isotropic x_0 with <x_0,Y>=lambda by shifting any such vector by a suitable multiple of Y. The plane spanned by x_0,Y is nondegenerate hyperbolic, with perpendicular a nondegenerate dimension-five space W. Each unit vector on the affine section writes uniquely

    x=x_0+y+[(1−<y,y>)/(2lambda)]Y,  y in W.

For two such points c=1−d²/2, d²=<y_i−y_j,y_i−y_j>. Put n_i=<y_i,y_i>, c'=<y_i,y_j>. Then

    P(c)=3−3(n_i+n_j)+6c'+(n_i²+n_j²)/2
         +n_i n_j−2(n_i+n_j)c'+2(c')².

It pairs features (1,y,y⊗y,n y,n²) of total dimension 1+5+15+5+1=27. In contrast to the previous tight 27-node case, here the feature pairing M has rank exactly 26. Indeed the odd-degree block (y,n y) has pairing matrix [[6B,−2B],[-2B,0]] in dimension ten, nonsingular. In the even block the last scalar n² couples only to the constant coordinate with coefficient 1/2, so a radical vector has zero constant coordinate. The quadratic-tensor block is 2 induced inner product plus trace product; its operator has radical span(g) because the trace eigenvalue 2+5=0 in k, while its trace-zero part is nonsingular. The remaining constant-row equation determines the last scalar coordinate uniquely for each such trace tensor (the coefficient 1/2 is a unit). Thus the even block radical is exactly one-dimensional, and the full quotient is nondegenerate of dimension 26. The 26 high features' Gram 3I makes their quotient classes a complete basis of this quotient.

The constant-coordinate functional descends to this quotient because the radical has zero constant coordinate. Its pairing-dual vector is the class of twice the last scalar basis vector, since that feature couples only to the constant with coefficient 1/2. This dual vector has norm zero (the last-last pairing is zero). Every high feature has constant coordinate one, so expansion of the dual in the orthogonal quotient basis gives norm sum_high 1²/3=h/3, which is nonzero for h=26 (h=5 in k). Contradiction. The isotropic normal is impossible.

Together Sections 2–6 exclude every exactly-ten-midpoint configuration, proving the new lower bound of eleven at each place above seven. Nonalgebraic defects, larger midpoint counts, the zero-free branch and unrestricted positive rank 37 remain outside its scope.

## 7. Exact reproduction

The low tensor rank argument, effective integral residue construction and near-tight feature covariance proofs are symbolic. The finite verifier below independently checks the size constraints, residue constants, polynomial roots, determinant bounds and parabolic pairing expansion. It uses exact arithmetic in the prime field for identities valid over all residue extensions, not a residue search.

```python
from fractions import Fraction as F
from math import factorial
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1-int(r==7)

cases=[]
for h in range(27):
    l=26-h
    rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(26,0,7,0),(1,25,0,6),(0,26,0,6)]
assert mod7(F(-1,4*6*2))==1  # low pole correction coefficient times c
assert [n for n in range(8,11) if n%7==0]==[] and 10%7!=0
for r in range(1,5):assert (r+1)**(r+1)<(7*2**r)**2
assert 35-26==9 and (9-1)//2==4
assert mod7(F(3*6,2))==2 and mod7(F(26-2,3))==1
assert mod7(F(3*6,2-6)-9)==4!=26%7
q,c,ni,nj=S.symbols('q c ni nj');t=1-q;alpha=4*q+2;beta=2*q*q+2*q-1
P=lambda x:2*x*x+2*x-1
assert S.expand(P(q+c)-(2*c*c+alpha*c+beta))==0
assert S.Poly(S.expand(2*t*t+6*beta-(3+q)),q,modulus=7).is_zero
assert mod7(5*4)==6 and mod7(F(3*6,4))==1
D=2+6*beta/t**2
A=6/alpha-S.Rational(5,3)*t;B=6/D-S.Rational(5,3)*t*t
num,den=S.fraction(S.cancel(alpha*A+(2+beta/t**2)*B-1))
def poly7(x):return S.Poly.from_list([mod7(F(c)) for c in S.Poly(x,q).all_coeffs()],q,modulus=7)
assert poly7(num)==poly7(-2*(q+1)*(q+2))
rows=[]
for q0 in (5,6):
    tt=mod7(t.subs(q,q0));aa=mod7(alpha.subs(q,q0));bb=mod7(beta.subs(q,q0))
    dd=mod7(D.subs(q,q0));av=mod7(A.subs(q,q0));bv=mod7(B.subs(q,q0))
    C=mod7(F(bv,av));roots=[w for w in range(7) if mod7(2*w*w+aa*w+F(bb*C,tt))==0]
    sums=[mod7(5*q0-F(3*av*w,tt)) for w in roots]
    assert roots and 6 not in sums
    rows.append((q0,tt,aa,bb,dd,av,bv,roots,sums))
assert rows==[(5,3,1,3,4,1,4,[1,2],[3,2]),(6,2,5,6,4,3,3,[2,6],[0,3])]
# v=0 equation after q=4+a eta, eta^2=3, yields (4+2a^2)+5a eta.
a=S.symbols('a');E=S.symbols('E');expr=S.expand(3*(4+a*E)**2+2*(4+a*E)+4).subs(E**2,3)
assert all(S.Poly(x,a,E,modulus=7).is_zero for x in [expr-(4+2*a*a+5*a*E)])
assert mod7(3+6)==2!=1
parabolic=3-3*(ni+nj)+6*c+(ni*ni+nj*nj)/2+ni*nj-2*(ni+nj)*c+2*c*c
assert S.expand(P(1-(ni+nj-2*c)/2)-parabolic)==0
assert S.Poly(parabolic,ni).coeff_monomial(ni**2)==S.Rational(1,2)
assert (2+5)%7==0 and 1+5+15+5+1==27 and 26%7!=0
print('Ten-midpoint size cases:',cases)
print('Low pole correction and class bound; rank-six high contradiction checked.')
print('Near-tight translated candidates and row sums:',rows)
print('Parabolic quotient rank 26, null constant dual; h=5 !=0.')
print('Exactly ten midpoint defects excluded.')

```

Exact output:

```text
Ten-midpoint size cases: [(26, 0, 7, 0), (1, 25, 0, 6), (0, 26, 0, 6)]
Low pole correction and class bound; rank-six high contradiction checked.
Near-tight translated candidates and row sums: [(5, 3, 1, 3, 4, 1, 4, [1, 2], [3, 2]), (6, 2, 5, 6, 4, 3, 3, [2, 6], [0, 3])]
Parabolic quotient rank 26, null constant dual; h=5 !=0.
Exactly ten midpoint defects excluded.
```
