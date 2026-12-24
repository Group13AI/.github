# At least seventeen midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact low-projection tensor rigidity, pole aggregates, two-dimensional residue geometry and finite-field elimination; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Eleven-midpoint necessary condition](r8-positive37-one-zero-eleven-midpoint-valuations.md) · [Sixteen-midpoint structural leap](r8-positive37-one-zero-sixteen-midpoint-valuations.md).

**Theorem (restricted).** Suppose a common real number field F contains all 36 signed nonzero defects of the one-zero spherical reduction of a positive 37-term representation of the eight-dimensional radial quartic. At every place v above seven, e=v(7) in integer normalization, at least seventeen defects have valuation exactly e/2. This excludes exactly sixteen midpoint defects and advances the previously established bound of sixteen. The result requires neither sign balance nor a residue-degree restriction and does not resolve unrestricted positive rank 37.

## 1. Local setup and size alternatives

Use the established one-zero reduction and preceding local notation. There are 36 unit vectors with ordinary Gram G of rank at most seven, signed defects rho_i, weights alpha_i=(35+rho_i²)^(-1), scaled defects t_i=rho_i/sqrt(7) and b_i=7alpha_i=(5+t_i²)^(-1). Work in a finite local extension containing required radicals and Gram entries, with residue field k of characteristic seven. Let l,m,h count low, middle, high according to negative, zero, positive valuation of t_i. For middle nodes write u_i for their nonzero t_i residue. A midpoint is singular when u_i²=2, making b_i a pole; otherwise it is nonsingular with integral b_i. The exact scalar and ordinary Gram mass and defect identities are

    sum b_i=7,    sum t_i b_i=0,
    G b=0,       G diag(t)b=0.

As before scale the low rows/columns by delta_i=1/sqrt(t_i), leaving other nodes unchanged, and reduce the integral matrix to a residue Gram R of rank at most seven. The low block S has zero diagonal, distinct squared entries 6, and zero low-high entries. Low-middle pairing squares are 6u_i. Distinct middle/high pairings satisfy P(c_ij)=−2u_i u_j with P(c)=2c²+2c−1 and high u_i=0. In particular high pairings are (-1±eta)/2 with eta²=3 and eta not in F_7. Midpoint coordinate vectors have norm one.

The refined low bound, high feature rank bound, and high Frobenius rank bound of the preceding papers are

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2−1 for r_L>0,
    with upper bound 26 for r_L=7, and l<=1 for r_L=0;
    h <= r_H(r_H+3)/2,  h−[h≡3 (mod 7)] <= 2 r_H,
    r_L+r_H<=7,  r_H>=2 if h>=2.

For m=16 and l+h=20, the exact finite table yields only (l,h)=(20,0),(19,1), each with minimum r_L=6. The standalone verifier checks the table. If h=1, r_L=7 is impossible by orthogonality to a high unit vector, so r_L=6. If h=0 and r_L=7, the full-low classification of the sixteen-midpoint paper requires m divisible by seven, contradiction. Thus r_L=6 also when h=0.

For h=0 with ambient residue rank exactly six (low span full), that same arithmetic classification applies without change: choose a basis of the full low coordinate span, Gram sqrt(6) times a matrix over F_7, and normalized midpoint vectors have coordinates over F_7. Their norms give u_i=1/(sqrt(6)r_i), r_i in F_7*, so u_i² is nonsquare, all midpoint weights are integral, Frobenius signs split into orthogonal groups, and the scalar/defect vector equations force one type u_i²=5 and count divisible by seven. The proof in the linked paper uses full low span, not the ambient dimension seven specifically; all residue pairing and moment steps are dimension independent. So this rank-six full-low case is excluded as well.

We may now work in a nondegenerate rank-seven bilinear representation of R, in which the low coordinate span L has dimension six and is nondegenerate. Indeed its Gram rank six and span dimension cannot be seven: a full seven-dimensional span in a nondegenerate seven-dimensional space would have rank seven. Its one-dimensional perpendicular has a unit basis vector H after a finite field extension (if a high node exists, take that node as H). Every midpoint residue coordinate vector X_i decomposes as y_i+c_i H with y_i in L.

## 2. Rigidity of normalized low-projection tensors

The low isotropic coordinate tensors lie in the trace-zero hyperplane of Sym²(L), of dimension 20 (the induced tensor space has dimension 21). This hyperplane is nondegenerate because the trace tensor g_L has squared norm six, nonzero in k. The low tensors' Gram is 6(J−I), nonsingular for both l=20 and l=19 since neither is 1 modulo seven. They span a nondegenerate space W of dimension l. Define normalized midpoint low tensors

    Y_i=y_i⊗y_i/u_i.

Their pairings with every low tensor are 6. They are nonzero because all low-middle squared pairings are 6u_i!=0. Thus all differences Y_i−Y_j lie in W^perp, which contains the rank-six trace tensor g_L.

If l=20, this perpendicular is the trace tensor line, so every difference vanishes: a nonzero difference has matrix rank at most two, not six. Hence all Y_i coincide, and all y_i have a common normalized projective direction.

If l=19, W^perp has dimension two. The span of the differences cannot have dimension two, since it would contain g_L as a combination of two rank-at-most-two differences, contradicting rank six. Thus all Y_i lie on an affine line or coincide. Distinct Y_i correspond to distinct projective y directions, because proportional Y_i must equal one another by their nonzero fixed low-tensor pairing. Any three distinct projective rank-one squares are independent: a full-support dependence gives a coordinate matrix X with X diag(a_i) X^T=0 for three nonzero coefficients, forcing rank at most one by total isotropy in a nonsingular three-dimensional bilinear space. Hence at most two projective classes occur, with independent direction vectors if both occur.

In either case, for each class choose a representative V with y_i=±sqrt(u_i)V. The low Gram is sqrt(6) times a matrix over F_7; in a chosen six-low-vector basis the normalized V coordinates are in F_7, because their pairings with low vectors are ±sqrt(6). Its norm is sqrt(6) r with r in F_7 (possibly zero if there is no high node).

## 3. Exact low-row pole separation and the local correction

This subsection records the low-row identities used in both branches. Multiply each exact Gram mass/defect equation on a low row j by delta_j, so the matrix on that row is the scaled Gram with low-column coefficients b_i/delta_i and t_i b_i/delta_i. These coefficients have positive valuation on low columns: respectively −3v(t_i)/2 and −v(t_i)/2. Thus their contributions vanish in residue. For any singular residue sign u, choose a root t_0²=−5 with residue u (allowing finite field extensions). The exact identity

    t_i b_i=t_0 b_i+1/(t_i+t_0)

holds for nodes of that residue sign; its correction is integral. With ±t_0 for the two signs, the scalar equations make each singular-sign scalar aggregate integral (nonsingular, high and low scalar contributions are integral). The two scaled low-row equations likewise make each singular-sign weighted pairing sum integral: their sum is integral by mass and their difference times the unit t_0 by defect, since the scaled entries and the corrections are integral.

For a chosen singular sign and one low pairing sign, let R_i=9 delta_j G_ji+delta_j and choose R_0²=10/t_j−18t_0 with matching residue root. The identity R_i²=10/t_j−18t_i follows from the Gram formula. Both R_i,R_0 are units, with equal nonzero residues, so

    b_i(R_i−R_0)/9=−2/[(t_i+t_0)(R_i+R_0)].

It is integral. If c is the common reduced scaled pairing, then R_0 reduces to 9c=2c and c²=6u, while u²=2. Thus the correction reduces to −1/(4u c)=c. For nodes with a common residue coordinate low projection (so all pairings on each low row coincide), if a group's scalar pole aggregate is integral with residue B_s and count n_s, its mass and defect pairing contributions reduce to

    (B_s+n_s)c,    u(B_s+3n_s)c.

This follows first by summing the displayed correction and then using t_i b_i=t_0 b_i+1/(t_i+t_0), with 1/(2u²)=1/4=2 in k. The weighted pairing of any subgroup of the given singular residue sign sharing a pairing sign is therefore its scalar aggregate times a unit coefficient with that pairing residue, plus an integral correction, even before integrality of the subgroup aggregate is known. On a low row distinguishing two geometries of one residue sign, the separate sign-weighted pairing sum is integral and the total sign scalar aggregate is integral. The two subgroup coefficients have distinct residues, hence unit difference; solving the two scalar combinations makes each subgroup aggregate integral. This reasoning works even when both singular residue signs split simultaneously, since their weighted pairing sums were separated using the defect equation. All identities are exact in the local field; no restriction to prime-field residue points is used.

## 4. Mixed branch l=19,h=1 is impossible

Here H is the high residue vector. Each midpoint high pairing is c_i=(-1+s_i eta)/2, s_i=±1. In a fixed projective low class choose V as in Section 2. The unit norm gives

    u_i <V,V>=1−c_i²=s_i eta/2.

Thus <V,V>!=0 and u_i=s_i u_0 for a fixed u_0=eta/(2<V,V>) in F_7*: indeed <V,V>=sqrt(6)r with r in F_7*, while eta/sqrt(6) belongs to F_7 because both roots are anti-fixed by Frobenius (or their quotient has square 3/6=4).

Within the same high sign, low projections can differ only by orientation ±. Opposite orientations would give their ordinary mutual pairing 2c_i²−1=1−s_i eta, whose P-value has a nonzero eta coefficient (P(1−s_i eta)=2+s_i eta), impossible since u_i u_j is in F_7. Hence a given high sign in a class uses one coordinate residue vector; if repeated, P(1)=−2u_0² forces u_0²=2. If both high signs occur in one class, the two low projections have ratio a with a²=−1. Their ordinary pairing is c_+c_-+a eta/2=−1/2+a eta/2, which equals 2 or 4 because (a eta)²=4. Thus P(c)=4 forces u_0²=2 as well. Consequently a nonsingular projective class can only be a singleton, while every nontrivial class is entirely singular.

For a singular class fix the plus high-sign low projection y_+ and let low projections in its minus high-sign group equal y_-=a y_+, a²=−1. If one sign group is empty use the corresponding formal vector (and zero count/aggregate). The class residue signs are u_0 and −u_0. Its two sign subgroup scalar aggregates are integral separately: within either singular residue sign there are at most two projective low classes, each giving just one low residue projection at that sign. If two occur they are distinct and a full low-span row distinguishes them, permitting the separation argument of Section 3. If only one occurs the sign total is already integral. Denote the subgroup scalar residues by B_+,B_- and counts by n_+,n_-.

On low rows the high pairing is zero; low columns vanish. Each class contributes a coefficient in its own low projective direction to the mass and defect equations, and these directions (at most two) are independent. A nonsingular singleton would give nonzero mass coefficient, so such a class is impossible. Thus all 16 midpoint nodes are singular. For each class the two zero coefficients, by Section 3, are

    B_++n_+ + a(B_-+n_-)=0,
    B_++3n_+−a(B_-+3n_-)=0.

Solving gives B_+=−2n_++a n_-, B_-=a^(-1)n_+−2n_-, and hence

    B_++B_-=−2(n_++n_-)+a(n_-−n_+).

Here a^(-1)=−a and a lies in the one-dimensional anti-fixed subspace of F_49 over F_7 because a²=−1. The scalar mass equation in residue has high contribution 1/5, low contributions zero, and the above singular aggregates. Taking its prime-field component gives 1/5−2m=0 in F_7. With m=16 this is 3−32 !=0 modulo seven. Contradiction. Thus l=19,h=1 is excluded.

## 5. Low-only branch l=20,h=0: two-dimensional midpoint geometry

By Section 2 all midpoint low tensors coincide, so all midpoint coordinate vectors lie in a plane E=span(V,H) with V!=0 in the low span and H perpendicular of norm one. First consider <V,V>=0. Then the metric on E is rank one: midpoint vectors have H component ±1 by unit norm, and every mutual pairing is +1 within a sign or −1 across signs. A dominant H-coordinate sign has at least eight of the sixteen nodes. Its pair products u_i u_j are all 2 (P(1)=3), hence all these u_i equal a singular root u. The opposite-sign nodes, if any, have common residue u'=4/u since P(−1)=−1, giving (u')²=1. At most one can occur because two within the opposite H-sign would require squared residue 2. Let n=16−r be the dominant singular count and r<=1 the opposite nonsingular count. Nonsingular b residue is 1/(5+1)=6. The singular scalar aggregate B_s is integral; mass gives B_s=−6r=r in k. Reducing the scalar defect equation and dividing by u gives

    B_s + n/4 + (u'/u)6r = r+2(16−r)+5r =32+4r=0,

impossible for r=0,1. Thus the plane E is nondegenerate, dimension two.

Within this nondegenerate plane, each midpoint feature (X,X⊗X,u) has dimension 2+3+1=6 and pairings given by the full scaled residue kernel: linear metric, quadratic induced form minus one-half trace-product, and scalar u_i u_j. Its off-diagonal entries vanish and the diagonal is 5+u_i². The quadratic part's radical is exactly the trace tensor because its rank-two trace eigenvalue 1−2/2 is zero, while the trace-free part is nondegenerate. Thus the full quotient has dimension five and is nondegenerate. Nonsingular midpoint features span a nondegenerate subspace of dimension equal to their number. There must be singular nodes because 16 exceeds five; each singular feature has nonzero image in the quotient (its nonzero linear coordinate cannot belong to the purely quadratic radical). It is isotropic and perpendicular to all nonsingular features. A nondegenerate perpendicular containing a nonzero isotropic vector has dimension at least two. Hence there are at most three nonsingular midpoint nodes, and at least thirteen singular ones.

For same-residue singular nodes, P(c)=3 gives c=1 or 5. In a nondegenerate plane, distinct unit vectors cannot have inner product 1: their difference would be isotropic and perpendicular to a unit vector, in a nondegenerate dimension-one space. Thus distinct same-sign residue vectors have pairing 5. Three such distinct vectors would have Gram with diagonal one and off-diagonal 5, whose determinant is nonzero in F_7; impossible in a plane. There are at most two geometries per singular sign. If one sign has two distinct coordinate vectors A,B, with pairing 5, no point of the opposite singular sign is possible. Indeed opposite pairings with both A,B would be among 2 and 4 (P(c)=4); the unit norm inferred from the inverse two-by-two Gram [[1,5],[5,1]] is respectively 6,6,6,3 for the four possibilities (2,2),(2,4),(4,2),(4,4), never one. This finite check is replayed below.

## 6. Two distinct singular geometries exclude all nonsingular midpoints

Consider any two linearly independent singular residue vectors A,B. If their residues are opposite signs, their pairing c is 2 or 4. If the same sign and they are distinct, c=5. In either case they are independent (c!=±1). Write the low projection of B as a times the low projection of A. The common normalized low tensor gives a²=−1 for opposite singular signs, and a=±1 for the same sign. Suppose a nonsingular midpoint X=x A+y B existed in the plane. Its normalized low tensor gives the ratio of its defect residue w to the singular residue u at A as

    r=w/u=(x+a y)^2,    r!=0,±1.

Its norm requires x²+2cxy+y²=1, and its pairings with A,B are p=x+c y and q=c x+y. Since u²=2, the exact residue relations give

    P(p)=3r,   P(q)=−3r in the opposite-sign case,
    P(p)=P(q)=3r in the same-sign case.

We show these equations are inconsistent over every extension of F_7 by exact polynomial ideal calculation. In the opposite-sign case set c=2 or 4 and adjoin a²+1=0; in the same-sign case set c=5 and a=±1. In each case impose the norm equation and the two P equations, and adjoin a saturation variable T satisfying T*r*(r²−1)=1. The lexicographic Gröbner basis over F_7 is [1] for each of the four cases, as independently verified by the standalone script. Thus every allowable specialization, including a in a non-prime-field extension, is impossible. There are no nonsingular nodes if there are two distinct singular geometries.

If both singular signs occur, each sign must consist of coinciding geometry by Section 5; the two geometries are independent and hence no nonsingular midpoint survives. All sixteen nodes are then singular. Their separate scalar sign aggregates B_+,B_- are integral. Their low projections are related by a with a²=−1. Applying the low mass and defect residue equations from Section 3 in their common low direction gives, as in Section 4,

    B_++B_-=−2(n_++n_-)+a(n_-−n_+).

But scalar mass requires B_++B_-=0, and the prime-field component is −2*16 !=0, contradiction. If only one singular sign occurs and it has two distinct geometries, there are again no nonsingular midpoints. Scalar mass gives its aggregate B=0 and scalar defect gives B+16/4=0, impossible. The remaining case is one singular sign and a single singular coordinate geometry A.

## 7. One singular geometry with up to three nonsingular nodes

Let u be the common singular residue, and n_s the number of singular nodes, all with identical geometry A. For a nonsingular midpoint write z for the ratio of its low projection to the low projection of A. Then z!=0, its residue is w=u z², and nonsingularity gives z^4!=1. Its b residue is

    b=1/[2(z^4−1)]

since u²=2 and 5=−2. Let B denote the integral scalar singular aggregate residue. The scalar mass and defect equations give

    B+sum b=0,   B+n_s/4+sum z² b=0.

On low rows the common nonzero pairing with A scales the nonsingular pairings by z. The low pole correction of Section 3 yields the two further equations

    B+n_s+sum z b=0,   B+3 n_s+sum z³ b=0.

Subtracting these four equations and using b=1/[2(z^4−1)] leads to the rational necessary conditions

    sum 1/(z²+1) = sum z/(z²+1) = −4 n_s,
    sum 1/[(z+1)(z²+1)] = −2 n_s.

For example scalar defect minus scalar mass gives sum (z²−1)b=−n_s/4, and low defect minus scalar defect and low mass minus scalar mass both give sums −n_s. Their difference reduces, after cancelling allowed denominators, to sum (z−1)/(z²+1)=0. The last displayed condition is the low mass minus scalar mass. All denominators are nonzero by nonsingularity.

The nonsingular count is 0,1,2 or3 by Section 5. If zero, the scalar defect equation already gives 16/4=0, contradiction. If one, equality of the first two sums forces z=1, excluded. If two, n_s=14 is zero in k, so the first two sums vanish; the two nonzero coefficients 1/(z_i²+1) must be negatives and the z-weighted sum then forces z_1=z_2, contradicting their cancelling coefficients. If three, n_s=13 and the three sums in order are 4,4,2. We clear their denominators and adjoin one saturation variable T with T*product_i z_i(z_i^4−1)=1. The exact lexicographic Gröbner basis of this ideal over F_7 is [1] as replayed below. Thus no solution exists over any residue extension. All cases are excluded, completing the theorem.

## 8. Exact reproduction and scope

The following standalone verifier checks the integer size cases, residue arithmetic, pole coefficients, two-dimensional unit-norm table, and all five saturated polynomial inconsistencies with exact Gröbner reduction over F_7. The polynomial certificates [1] imply inconsistency over **all extension fields**, not merely prime-field samples; in particular the opposite-sign geometries explicitly include the variable a with a²=−1. The proof of the geometric and local coefficient reductions is symbolic. No floating-point approximation or unrestricted rank claim is made. Larger midpoint counts remain open in this work.

```python
from fractions import Fraction as F
from itertools import product
import sympy as S

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7

def low_bound(r):return 0 if r==0 else r*(r+1)//2-1-int(r==7)

cases=[]
for h in range(21):
    l=20-h
    rl=next(r for r in range(37) if low_bound(r)>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h and 2*r>=h-int(h%7==3) and (h<2 or r>=2))
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(20,0,6,0),(19,1,6,1)]
assert mod7(F(-1,4*6*2))==1
assert mod7(F(1,5)-2*16)!=0 and (-2*16)%7!=0
assert all((32+4*r)%7!=0 for r in (0,1))
assert 2+2+1==5 and 5-2==3
# Pairing norm for a possible opposite-sign unit vector against two
# same-sign distinct unit vectors of mutual pairing 5.
vals=[mod7(F(p*p-10*p*q+q*q,1-25)) for p,q in product((2,4),repeat=2)]
assert vals==[6,6,6,3]
assert ((1-5)**2*(1+2*5))%7!=0
# Non-prime-field coefficients and opposite high-sign low correction.
z=S.symbols('z');P=lambda x:2*x*x+2*x-1
for sgn in (-1,1):
    expr=P(1-sgn*z)-(2+sgn*z)
    assert S.rem(S.Poly(expr,z,modulus=7),S.Poly(z*z-3,z,modulus=7)).is_zero
assert [P(c)%7 for c in (2,4)]==[4,4]
print('Sixteen-midpoint size cases:',cases)
print('Opposite singular norm table:',vals)
x,y,a,T=S.symbols('x y a T')
for c in (2,4):
    p=x+c*y;q=c*x+y;r=(x+a*y)**2
    eqs=[a*a+1,x*x+2*c*x*y+y*y-1,P(p)-3*r,P(q)+3*r,T*r*(r*r-1)-1]
    G=S.groebner(eqs,T,x,y,a,modulus=7)
    assert list(G)==[1]
    print('Opposite singular basis pairing',c,'saturated Groebner basis:',list(G))
for av in (-1,1):
    c=5;p=x+c*y;q=c*x+y;r=(x+av*y)**2
    eqs=[x*x+2*c*x*y+y*y-1,P(p)-3*r,P(q)-3*r,T*r*(r*r-1)-1]
    G=S.groebner(eqs,T,x,y,modulus=7)
    assert list(G)==[1]
    print('Same-sign singular basis ratio',av,'saturated Groebner basis:',list(G))
assert mod7(-4*13)==4 and mod7(-2*13)==2
w=S.symbols('w');zs=[x,y,w]
# Only denominators z+1 and z²+1 occur in this simplified system.
# Saturate the stronger actual nonsingularity conditions z(z⁴−1) != 0.
eqs=[sum(1/(v*v+1) for v in zs)-4,
     sum(v/(v*v+1) for v in zs)-4,
     sum(1/((v+1)*(v*v+1)) for v in zs)-2,
     T*S.prod(v*(v**4-1) for v in zs)-1]
polys=[S.fraction(S.cancel(f))[0] for f in eqs]
G=S.groebner(polys,T,x,y,w,modulus=7)
assert list(G)==[1]
print('Three nonsingular projections, saturated Groebner basis:',list(G))
print('Exactly sixteen midpoint defects excluded.')

```

Exact output:

```text
Sixteen-midpoint size cases: [(20, 0, 6, 0), (19, 1, 6, 1)]
Opposite singular norm table: [6, 6, 6, 3]
Opposite singular basis pairing 2 saturated Groebner basis: [1]
Opposite singular basis pairing 4 saturated Groebner basis: [1]
Same-sign singular basis ratio -1 saturated Groebner basis: [1]
Same-sign singular basis ratio 1 saturated Groebner basis: [1]
Three nonsingular projections, saturated Groebner basis: [1]
Exactly sixteen midpoint defects excluded.
```
