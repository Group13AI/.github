# At least seven midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field pole cancellation and residue geometry; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint necessary condition](r8-positive37-one-zero-six-midpoint-valuations.md) · [Six-midpoint residue restrictions](r8-positive37-one-zero-six-midpoint-residue-restrictions.md) · [Two opposite pairs plus two nonsingular midpoints exclusion](r8-positive37-one-zero-six-midpoint-two-pairs-exclusion.md).

**Theorem (restricted).** If a common real number field F contains all 36 signed nonzero defects in the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic, then at every place v above 7, with e=v(7) in integer normalization, at least seven defects have valuation exactly e/2. This advances the proved lower bound from six, by excluding the remaining two all-singular six-midpoint cases. It makes no sign-balance assumption and does not resolve unrestricted positive rank 37.

## 1. Setup and previously proved reductions

Use the preceding papers' one-zero reduction and local notation. The 36 defects rho_i are nonzero; the ordinary Gram G of unit vectors in dimension seven has rank at most seven, diagonal one and distinct entries

    G_ij = (-7 ± sqrt(14(35−9rho_i rho_j)))/63.

Set t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1), where alpha_i=(35+rho_i²)^(-1). Work in a finite extension of the local field containing all required radicals, with residue field k of characteristic seven. Node types low, middle, high correspond to negative, zero, positive valuation of t_i. A middle node of residue u_i is singular when u_i²=2, so b_i has negative valuation. The scalar, vector and quadratic mass and defect identities established in the earlier papers include

    sum b_i=7,   sum t_i b_i=0,
    sum b_i x_i=0,   sum t_i b_i x_i=0,
    sum b_i x_i⊗x_i=B^(-1),   sum t_i b_i x_i⊗x_i=0,

in integral coordinates with unit metric B when the high residue span has rank seven and there are no low nodes.

The prior six-midpoint theorem excludes fewer than six midpoint nodes. For exactly six midpoint nodes, the two subsequent linked papers prove that there must be zero low and thirty high nodes, high rank seven, and that the only remaining middle count patterns are (2,4) or (3,3) opposite-sign singular nodes, with all six middle nodes singular. In particular all six t_i residues are either u or −u, where u²=2, and each sign occurs at least twice. We exclude precisely these last two cases.

As in the preceding reductions, choose seven high nodes with a unit principal Gram minor B and express all vectors in that basis. Their coordinate entries are integral, and their residue high span is the full seven-dimensional coordinate space. Let z(x)=(x,x⊗x) be the 35-dimensional linear-plus-quadratic feature. Its block-diagonal pairing M_0 has exact Gram

    M_0(z(x_i),z(x_j))=[i=j]/b_i−t_i t_j.

Its residue pairing is nondegenerate (the quadratic trace perturbation is square-zero in ambient coordinate dimension seven, as proved in the six-midpoint paper). The 30 high residue features are pairwise orthogonal of norm 5, leaving a nondegenerate orthogonal complement of dimension five which contains every middle feature. For any distinct pair involving a high node the ordinary residue inner product is one of (-1±eta)/2, eta²=3. Since 3 is nonsquare in F_7, eta does not belong to its prime field.

Choose t_0²=−5 with residue u. All middle nodes partition into the two singular groups of residue epsilon*u, epsilon=±1. The exact identity

    t_i b_i=epsilon*t_0 b_i+1/(t_i+epsilon*t_0)

has integral correction of residue 1/(2epsilon*u). Applying the scalar, linear and quadratic mass and defect moment identities shows that each singular sign group's separate aggregates of b_i, b_i x_i and b_i x_i⊗x_i are integral: their sum is integral and their difference times the unit t_0 is integral, hence both are integral. In particular solving the two scalar residue equations shows that the two sign-group scalar aggregate residues B_+,B_- lie in the prime field F_7. Explicitly, if the group sizes are n_+,n_-, then

    B_++B_-=−30/5,
    B_+−B_-=−(n_+−n_-)/(2u²)=−(n_+−n_-)/4.

These equations have prime-field right sides and 2 is invertible.

## 2. Exact cancellation of the pairing correction for high rows

Fix a high node j, so v(t_j)>0. For any singular residue sign epsilon*u and any ordinary pairing sign with this high node, choose in a finite field extension a root R_0 of

    R_0²=10−18 t_j epsilon*t_0,

whose residue is the desired eta or −eta. This choice is possible: the expression is a unit of residue 3 and its two roots have opposite nonzero residues. For each singular node i in that sign subgroup, put R_i=9G_ji+1. From the Gram equation,

    R_i²=10−18 t_j t_i.

If R_i has the selected residue R_0, then R_i+R_0 is a unit (their equal nonzero residues sum to twice that residue). Likewise t_i+epsilon*t_0 is a unit. Consequently the following identity is exact:

    b_i(R_i−R_0)
      =−18 t_j b_i(t_i−epsilon*t_0)/(R_i+R_0)
      =−18 t_j/[(t_i+epsilon*t_0)(R_i+R_0)].

The right side has strictly positive valuation. It follows that

    b_i G_ji = ((R_0−1)/9)b_i + a term of strictly positive valuation.

This applies termwise even when b_i has negative valuation. For any subset of a given singular residue sign sharing the same high pairing sign, its weighted pairing sum differs from c_0 times its scalar pole aggregate by a sum of positive-valuation terms, where c_0=(R_0−1)/9 is integral and reduces to (-1±eta)/2. In particular if its scalar aggregate is integral, its reduced weighted pairing is the product of that aggregate residue with the common reduced pairing. This is an exact local cancellation, not a linearization or assumption about pole orders.

### High-row mass contradiction when all relevant coefficients are prime-field

The exact vector identity sum b_i x_i=0 gives sum_i b_i G_ji=0 on every high row. High coefficients reduce to q=1/5, and their diagonal ordinary pairing is one, with all other pairings of the stated two values. Suppose the singular nodes on the row can be grouped into integral scalar aggregates whose residues are in F_7, each sharing one pairing sign (or can be merged into such aggregates when several have the same pairing). By Section 2 the reduced row equation has the form

    0 = q [1−(h−1)/2 + a eta/2] + sum_g B_g[-1/2+s_g eta/2],

where h=30, a is an integer sign difference, s_g=±1, and B_g are prime-field aggregate residues. The scalar mass equation gives sum_g B_g=−q h. The coefficient of 1 in the displayed row is therefore

    q(1−(h−1)/2)+q h/2=3q/2=3/10=1 in F_7.

All remaining terms are in F_7 times eta. Since 1 and eta are linearly independent over F_7, this is impossible.

## 3. Three singular nodes of each residue sign

Each size-three sign group consists of three coinciding residue coordinate vectors, as shown in the linked six-midpoint residue-restrictions paper. For clarity, the separate scalar, linear and quadratic pole aggregates are integral. Three distinct unit features are linearly independent (if a minimal three-term dependence existed, its coordinate row space would be totally isotropic for a nonsingular diagonal form on a three-dimensional space, hence rank at most one, allowing at most two proportional unit coordinate vectors). Therefore three distinct residues would force the individual pole coefficients integral. If exactly two coordinate residues coincide at A and the third is B, divide the integral scalar, vector and quadratic group sums by the singleton pole b_3; their reductions vanish. As in the earlier proof, (b_1+b_2)/b_3 reduces to −1, the scaled coordinate difference reduces to A−B, and the quadratic identity yields (A−B)⊗(A−B)=0, forcing A=B. Thus all three coincide.

Each sign group therefore shares a single pairing sign with any high row. Its scalar aggregate is integral with prime-field residue by Section 1 (here both residues are 4). The high-row contradiction of Section 2 applies immediately, excluding the (3,3) pattern.

## 4. The sign-group geometry in the two-plus-four case

The size-two sign group has coinciding coordinate residues by its integral scalar and vector sums: its two pole coefficients have equal negative valuation, and the vector equation makes b_1(x_1−x_2) integral, forcing the difference's residue zero. We show the size-four sign group has at most two distinct coordinate residues.

Normalize the six singular residue features by their signed t_i residues, writing y_i=z(X_i)/u_i in the nondegenerate five-dimensional high complement. Their pairings are all −1, including the diagonal: indeed 1/b_i vanishes in residue and M_0(z_i,z_j)=−u_i u_j. Fix any one y_0. Its norm is nonzero. The difference space D=span{y_i−y_0} is totally isotropic and perpendicular to y_0, because all normalized pairings are equal. Within the high complement, y_0^perp is a nondegenerate four-dimensional space. Thus dim D<=2 by the dimension bound for a totally isotropic subspace. All y_i lie in y_0+D.

Let tau denote the linear functional which contracts the quadratic feature component with the unit-norm metric. Then tau(y_i)=1/u_i, and the two distinct values ±1/u occur. The restriction of tau to D is nonzero. Each fixed-sign intersection of the affine space y_0+D with a tau level has dimension at most one. Three distinct y_i in any such sign group would therefore be linearly dependent. Upon their common scaling by u_i this would give three dependent distinct unit features z(X_i), impossible by the preceding independence fact. Each sign group has at most two distinct residue coordinate vectors.

If the size-four group's residue coordinate vectors all coincide, both groups share a single pairing sign on every high row; their scalar aggregate residues are prime-field, and Section 2 already contradicts the row mass.

Otherwise denote its two distinct residue coordinate vectors A and B. Some high vector must pair differently with A and B, because the high vectors span all seven coordinate dimensions. For this row the two possibilities (-1±eta)/2 are therefore distinct, corresponding to the two geometry classes within the size-four sign group. Let M_A,M_B denote their scalar pole aggregates (over the actual nodes with corresponding coordinate residues). The sum M_A+M_B is integral by sign-group integrality. The size-two group shares one pairing sign and has integral aggregate. All high coefficients are integral. Section 2's exact correction identity, applied separately to the two distinct geometry classes, shows that c_A M_A+c_B M_B is integral, where c_A,c_B are integral units with distinct residues. Their difference is a unit because its residue is ±eta!=0. Together the two integral linear combinations imply each of M_A and M_B is integral: subtract c_B(M_A+M_B), then divide by c_A−c_B. Neither class can contain just one node of negative-valuation coefficient; hence the classes each have two nodes.

Let mu,nu be the residues of M_A,M_B. They are independent of which high row is used, since the geometry classes are fixed and these are now established integral aggregates. Their sum is the scalar residue of the size-four sign group and belongs to F_7. For any high row on which the pairings with A and B coincide, the two geometry-class aggregates can be merged into a single prime-field coefficient with common pairing sign. The size-two sign aggregate also has prime-field residue, so Section 2 again gives the impossible constant-term mismatch. Therefore for every high vector x its pairings with A and B have opposite signs. This gives the affine equation

    <x,A+B>=−1

for all thirty high residue vectors. For each of seven independent linear coordinate functionals q, the polynomial q(x)(<x,A+B>+1) vanishes at them. These are seven independent linear constraints on their linear-plus-quadratic feature vectors, because the linear parts q are independent. This forces their feature span to have dimension at most 35−7=28, contradicting the thirty mutually orthogonal nonzero high features. Thus (2,4) is also impossible.

Together with the previously proved exclusions, this rules out all exactly-six-midpoint configurations and raises the lower bound to seven at every place above seven. No condition of sign balance was used.

## 5. Scope and exact reproduction

The important high-row identity above uses only local valuations and the existing Gram formula; it avoids any truncation of a pole expansion. The prime-field residue obstruction is valid in arbitrary residue extensions. The following exact arithmetic check records the scalar residues for the two cases, the nonzero row mismatch and the dimension counts. The cancellation and affine-geometry arguments themselves are symbolic.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert mod7(F(3,10))==1
q=F(1,5);h=30
rows=[]
for plus,minus in ((3,3),(2,4)):
    total=-h*q
    diff=-F(plus-minus,4)
    bp,bm=(total+diff)/2,(total-diff)/2
    assert mod7(q*h+bp+bm)==0
    rows.append((plus,minus,mod7(bp),mod7(bm)))
assert rows==[(3,3,4,4),(2,4,6,2)]
assert 35-30==5 and (5-1)//2==2 and 35-7==28<30
# In the high-row equation all common-sign group residues lie in F_7.
# Eliminate their sum using the scalar mass identity.
assert mod7(q*(1-F(h-1,2))+q*h/2)==1
for row in rows:print('Singular counts and aggregate residues:',row)
print('High-row mismatch: 1 in F_7; eta is not in F_7.')
print('Normalized singular difference dimension at most 2; affine high span at most 28.')
print('Both remaining six-midpoint cases excluded.')

```

Exact output:

```text
Singular counts and aggregate residues: (3, 3, 4, 4)
Singular counts and aggregate residues: (2, 4, 6, 2)
High-row mismatch: 1 in F_7; eta is not in F_7.
Normalized singular difference dimension at most 2; affine high span at most 28.
Both remaining six-midpoint cases excluded.
```
