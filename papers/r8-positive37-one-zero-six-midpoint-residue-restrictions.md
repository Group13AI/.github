# Further residue restrictions when exactly six midpoint defects remain in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local algebra and finite-field elimination; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Six-midpoint necessary condition](r8-positive37-one-zero-six-midpoint-valuations.md).

**Theorem (restricted).** At a place above seven of a common real number field containing the signed defects of a hypothetical one-zero positive R8 representation, suppose exactly six defects have valuation e/2, e=v(7). Then there must be zero low and thirty high nodes, at least one repeated singular middle residue coordinate, and both signs of singular reduced weight denominators must occur. The positive and negative singular group sizes, together with the number of nonsingular middle nodes, must be one of (2,2,2), (2,4,0), (3,3,0), up to swapping the two signs. In particular (2,3,1) is excluded. The result is a necessary restriction; it neither excludes all six-midpoint cases nor resolves unrestricted positive rank 37.

## 1. Setup and inherited exact identities

Use the notation of the six-midpoint paper: e=v(7); low, middle and high count l,m,h according as v(rho_i) is below, equal to or above e/2; t_i=rho_i/sqrt(7), b_i=7alpha_i=(5+t_i²)^(-1); u_i is the residue of middle t_i, nonzero, while high residues are zero. Work in a finite local extension containing required radicals, with residue field k of characteristic seven. The previous scaled residue-rank bounds are

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2,
    h <= r_H(r_H+3)/2,    r_L+r_H<=7.

For m=6, hence l+h=30, exact enumeration allows only (l,h)=(1,29),(0,30), with r_H=7. The low vector in the first case pairs to zero with the full rank-seven high span but nontrivially with middle vectors, impossible. Thus l=0,h=30. As before the ordinary Gram is integral, and seven high indices with a unit principal Gram minor give integral coordinates x_i for all vectors in a nonsingular integral metric B. Their norm is one.

The exact feature and moment identities established in the preceding papers hold in these coordinates:

    sum b_i=7,   sum b_i x_i=0,   sum b_i x_i⊗x_i=B^(-1),
    sum t_i b_i=0,   sum t_i b_i x_i=0,   sum t_i b_i x_i⊗x_i=0.

For z(x)=(x,x⊗x), the block-diagonal feature pairing M_0 is K(c)/7=(9c²+2c−1)/2 on unit vectors, so

    M_0(z_i,z_j)=[i=j]/b_i−t_i t_j.

Its residue on unit vectors is P(c)/2 where P(c)=2c²+2c−1. The high features are orthogonal of norm 5 and thus span a nondegenerate 30-dimensional subspace in the feature dimension 35. The pairing is nondegenerate on the full feature space: in residue its quadratic block is the nondegenerate induced tensor form minus (1/2) times the product of trace functionals, a square-zero rank-one perturbation since the trace tensor has norm 7=0. Thus the high orthogonal complement is nondegenerate of dimension five. Each middle feature lies in this complement. Distinct residue pairs obey P(c_ij)=−2u_i u_j; any pair with at least one high node has c=(-1±eta)/2 for eta²=3, not in F_7.

A middle node is singular if u_i²=2, making b_i have negative valuation. For a selected singular residue root u, choose t_0²=−5 with residue u. In each singular sign group (residue epsilon*u), the exact identity

    t_i b_i=epsilon*t_0 b_i + 1/(t_i+epsilon*t_0)

has integral correction with residue 1/(2epsilon*u). The scalar, linear and quadratic aggregates of b_i over either sign group are integral by separating the sum and difference in the exact moment identities. In particular a sign group cannot contain only one singular node. A size-two group has coinciding residue coordinate vectors by integral scalar and vector sums: b_1/b_2 reduces to −1 and b_1(x_1−x_2) is integral. A size-three group must also have coinciding residue coordinate vectors. If all three are distinct, their linear-plus-quadratic features are independent (as shown in the preceding papers), so their integral feature aggregate forces the b_i integral, a contradiction. If exactly two coordinate residues coincide at A and the singleton has residue B, divide the integral scalar, vector and quadratic sums by the singleton pole b_3: (b_1+b_2)/b_3 reduces to −1, (b_1/b_3)(x_1−x_2) is integral with residue A−B, and the quadratic sum reduces to (A−B)⊗(A−B)=0. This also forces A=B.

## 2. A general one-sign obstruction for h>28 and l=0

The following extends the sign-pattern argument of the preceding five-midpoint paper to an arbitrary number of nonsingular middle nodes, provided at least one singular node exists, all singular nodes have the same residue u, and h>28,l=0. Reducing the scalar and linear moment identities and eliminating the singular aggregate through the pole identity gives, for f_i=1 or residue coordinate x_i,

    (1/5) sum_high f_i = (1/4) sum_singular f_i + sum_nonsingular c_i f_i,
    c_i=1/[u(w_i+u)],

where w_i is the nonsingular t_i residue. As before the scalar case gives the sum of coefficients on the right equal to h/5 in F_7. Taking the linear identity's inner product with each high vector, all eta terms from high and singular nodes have coefficients in F_7, and the constant-term mismatch is 3/10. Thus if s_j=±1 denotes each pairing sign with a nonsingular middle node, then

    sum_j c_j in F_7,   sum_j c_j s_j belongs to F_7+kappa/eta,
    kappa=3/5 !=0 in F_7.

Since eta is not in F_7, the class of kappa/eta in k/F_7 is nonzero. Choose an F_7-linear functional L on this quotient which is nonzero on that class (extend a nonzero vector to a basis). Put a_j=L([c_j]) in F_7. Then sum_j a_j=0 and for every high vector the sum of a_j s_j equals the same nonzero scalar A=L([kappa/eta]). Hence every high x satisfies

    <x,sum_j a_j X_j> = eta*A/2 !=0,

where X_j are the nonsingular residue coordinate vectors. This affine hyperplane produces seven independent linear equations on the linear-plus-quadratic features of x: for each independent linear coordinate functional q, multiply the hyperplane equation by q(x). Their linear parts are independent because the constant is nonzero. This forces high feature rank<=28, contradiction. The argument also covers no nonsingular nodes (then the nonzero coset condition is already impossible). Thus any surviving case with singular nodes, l=0 and h>28 must have both singular residue signs.

## 3. Exclusion of six distinct middle coordinate residues

Suppose the six middle coordinate residue vectors are all distinct and their features lie in the five-dimensional complement. A minimal dependence of their features has support size q=4,5 or 6 (three distinct unit-coordinate features are independent, as in the preceding papers). For such a dependence, quadratic contraction also gives zero sum of coefficients, so the augmented columns (1,x_i) have totally isotropic row space for the nonsingular diagonal coefficient form. Its rank is at most floor(q/2). If q<=5, the corresponding middle coordinate vectors lie on an affine line. At least four distinct unit points there make the degree-two norm polynomial on the line identically one, implying all their mutual inner products are one. Hence P(1)=3=−2u_i u_j makes those points all singular with the same residue sign. By Section 2 opposite singular nodes must occur, at least two. With m=6 the opposite group would have size two and its coordinate residues coincide by Section 1, contradicting distinctness (a support of five leaves no room even for two opposite poles).

For q=6 the six distinct coordinate vectors lie in an affine plane, or line. The line case was just excluded; take a plane. Some high vector gives nonconstant pairing on this affine plane restricted to the six points: if every high vector paired equally with them, their differences would be orthogonal to the full rank-seven high span and therefore zero. For the chosen high vector, the two distinct permissible inner products define two parallel lines in the affine plane, splitting the six points into sizes (1,5), (2,4), or (3,3). Every line containing at least three distinct unit points is a line of constant unit norm, so all of its associated residues are singular of the same sign. Section 2 requires both signs. For (1,5) the opposite group could have at most one node, impossible. For (2,4) the opposite sign would require the two-node group, which must coincide geometrically. For (3,3) the opposite three-node groups likewise must each coincide. Both contradict distinctness. Thus at least two middle coordinate vectors coincide in any surviving six-midpoint case.

As in the preceding papers, comparing their pairings with any different middle coordinate vector forces their associated u residues equal, and mutual inner product one then forces u²=2. If all middle coordinate vectors coincide, every pair of u_i has product 2 and they all equal a singular root. Consequently at least one same-residue singular pair exists. Section 2 excludes a single singular sign and Section 1 prohibits singleton sign groups. Up to sign exchange the possible sign-group counts and nonsingular count are (2,2,2), (2,3,1), (2,4,0), and (3,3,0).

## 4. Exclusion of the two-plus-three singular groups with one nonsingular node

Suppose there are two singular poles of residue u, three of residue −u, and a nonsingular singleton whose residue is k_0 u, with k_0!=0,±1. Name their respective residue coordinate vectors A,B,C; each sign group's coordinate residues coincide by Section 1, and A!=B because their M_0 feature pairing is 2 rather than the norm 5. The singleton b residue is W_0=1/[2(k_0²−1)]. The high mass residue is h/5=30/5=6. Solving mass and defect equations for the two scalar aggregate residues gives

    B_2=(3−(1+k_0)W_0)/2,
    B_3=(−1−(1−k_0)W_0)/2,
    S_3=u Q_0,   Q_0=−B_3−3/4,

where S_3 is the size-three group's defect-weighted b aggregate residue. The difference of the first two equations reflects the correction terms (2−3)/(2u) in the defect equation.

As before let w be the two-node group's tangent feature, the residue of b_1(z(x_1)−z(x_2)). Its linear part d satisfies <A,d>=0 and its quadratic part is A⊗d+d⊗A. It lies in the high complement, and b_1(t_1−t_2) reduces to 1/u. Define Z_3 as the residue of the integral size-three feature aggregate sum b_i z(x_i). Its high pairings vanish because the high t_i vanish in residue and its defect-weighted scalar aggregate is integral.

The exact M_0 pairing gives norms 5 for z_A,z_B,z_C; their off-diagonal pairings are 2,−2k_0,2k_0 for AB, AC, BC respectively. Tangent pairings with z_A,z_B,z_C are 0,1,−k_0 and its norm is N=−B_2−1/2. The aggregate Z_3 pairs with z_A,z_B,w,z_C in values −2Q_0,1+2Q_0,−Q_0,−2k_0 Q_0, and has norm B_3−2Q_0². For example the norm identity is the residue of sum b_i minus the square of the defect-weighted sum; all other pairings follow directly from the same feature formula. Thus the pairing matrix in order z_A,z_B,w,Z_3,z_C is

    [[5,2,0,-2Q_0,-2k_0],
     [2,5,1,1+2Q_0,2k_0],
     [0,1,N,-Q_0,-k_0],
     [-2Q_0,1+2Q_0,-Q_0,B_3−2Q_0²,-2k_0 Q_0],
     [-2k_0,2k_0,-k_0,-2k_0 Q_0,5]].

Its determinant is zero in F_7(k_0), whereas the leading four-by-four determinant is k_0²/(k_0²−1)!=0. It follows that the five features in the nondegenerate dimension-five complement are dependent, with the first four independent. Solving against them gives the exact relation

    z_C=a z_A+b z_B+b w−b Z_3,
    a=(2k_0²−2k_0+3)/(3k_0),   b=(k_0²−1)/(3k_0)!=0.

These rational identities are verified symbolically below after checking nonzero denominators in every allowed specialization.

Let V=A−B, T=C−B. From the constant/trace functional in this relation, B_3=(a+b−1)/b. Subtracting the base and first-order terms of the size-three aggregate at B, its curvature residue E satisfies

    b E=a V⊗V+b(V⊗d+d⊗V)−T⊗T.

This curvature has the additional property E B=0, where contraction is with the residue metric. To see this, choose a reference x_3 from the size-three group and relabel the other two so both b_1,b_2 have smallest valuation, which must coincide for the scalar pole sum to be integral. Set y_i=x_i−x_3 and p_*=b_1 y_1+b_2 y_2, integral by the vector aggregate. With lambda=b_1/b_2 a unit, the exact curvature matrix is

    sum b_i y_i⊗y_i=(b_1+b_1²/b_2)y_1⊗y_1
                   −lambda(y_1⊗p_*+p_*⊗y_1)+(1/b_2)p_*⊗p_*.

The last two terms reduce to zero, so only the integral rank-one term can contribute. Its contraction with x_3 reduces to zero: write mu>0 for the minimum coordinate valuation of nonzero y_1 (if zero, the assertion is immediate). Its coefficient c_* has v(c_*)+2mu>=0 by integrality. The unit norms give <x_3,y_1>=−<y_1,y_1>/2, of valuation at least 2mu. Thus v(c_* y_1<x_3,y_1>)>=mu>0. This proves E B=0. All the aggregate manipulations use exact equations in a finite local extension and no approximation beyond reduction.

Now use c=<A,B>, p=<A,C>, q=<B,C>. Opposite singular residues give P(c)=4, so c in {2,4}; in particular c!=1. Let s_0=c−1, r=q−1. The tangent M_0 pairing on w=(d,A⊗d+d⊗A) and a unit feature z(Y) reduces to (1+2<A,Y>)<d,Y>, since <A,d>=0. Therefore

    d0=<d,B>=1/(1+2c),   dC=<d,C>=−k_0/(1+2p),   dn=<d,d>=N/3.

The denominator 1+2p is nonzero because the pairing is −k_0!=0. Contracting bE with B gives the vector equation

    lambda_0 V + mu_0 d − r T=0,
    lambda_0=a s_0+b d0,   mu_0=b s_0.

Here r!=0: if it were zero then mu_0!=0 would force d proportional to V, so tangency to A and <A,V>=1−c!=0 would force d=0, contradicting <d,B>=d0!=0. Dotting the vector equation with B,A,d,T, respectively, gives the four scalar equations

    lambda_0 s_0 + mu_0 d0 − r² = 0,
    −lambda_0 s_0 − r(p−c) = 0,
    −lambda_0 d0 + mu_0 dn − r(dC−d0) = 0,
    lambda_0(p−c−r)+mu_0(dC−d0)+2r² = 0.

The singleton pairings also require

    2p²+2p−1+4k_0=0,    2q²+2q−1−4k_0=0.

We verify exact inconsistency of these equations over every extension field of F_7, for each of c=2,4, by adjoining a saturation variable t with

    t*k_0*(k_0²−1)*(1+2p)*(q−1)=1.

All factors are nonzero as proved above. Clear denominators in the six displayed scalar equations (their remaining constant denominators are units) and compute the polynomial ideal's Gröbner basis over F_7 in variables (t,p,q,k_0), lexicographic order. In both cases this basis is [1], hence there is no common zero over any extension field. The standalone exact verifier below performs the symbolic calculation. This excludes the two-plus-three groups with a nonsingular singleton.

## 5. Exact reproduction and scope

The symbolic proof and exact polynomial calculation establish the stated necessary restrictions on six-midpoint local configurations, not the existence or nonexistence of the remaining three triples. The arithmetic reductions work over arbitrary residue extensions of F_7. In particular no sampling over only the prime field is used in the inconsistency certificate, and no numerical inference about rank 37 is made.

```python
import sympy as S
from fractions import Fraction as F

def mod7(x):
    x=F(x);return x.numerator*pow(x.denominator,-1,7)%7
cases=[]
for h in range(31):
    l=30-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    if rl+rh<=7:cases.append((l,h,rl,rh))
assert cases==[(1,29,0,7),(0,30,0,7)]
assert mod7(F(3,5))!=0 and {i*i%7 for i in range(7)}=={0,1,2,4}
assert [c for c in range(7) if (2*c*c+2*c-1-4)%7==0]==[2,4]
k,p,q,t=S.symbols('k p q t')
W=1/(2*(k*k-1));B2=(3-(1+k)*W)/2;B3=(-1-(1-k)*W)/2
Q=-B3-S.Rational(3,4);N=-B2-S.Rational(1,2)
M=S.Matrix([[5,2,0,-2*Q,-2*k],[2,5,1,1+2*Q,2*k],
            [0,1,N,-Q,-k],[-2*Q,1+2*Q,-Q,B3-2*Q*Q,-2*k*Q],
            [-2*k,2*k,-k,-2*k*Q,5]])
def zero7(x):
    n,d=S.fraction(S.cancel(x))
    assert any(mod7(F(x)) for x in S.Poly(d,k).all_coeffs())
    return all(mod7(F(x))==0 for x in S.Poly(n,k).all_coeffs())
assert zero7(M.det(method='domain-ge'))
assert zero7(M[:4,:4].det(method='domain-ge')-k*k/(k*k-1))
a=(2*k*k-2*k+3)/(3*k);b=(k*k-1)/(3*k)
assert all(zero7(x) for x in M[:4,:4]*S.Matrix([a,b,b,-b])-M[:4,4])
print('Six-midpoint low/high size cases:',cases)
print('Aggregate determinant and coefficient solve: exact GF(7)(k) identities passed.')
for c in (2,4):
    ss=c-1;r=q-1;d0=S.Rational(1,1+2*c);dc=-k/(1+2*p);dn=N/3
    lam=a*ss+b*d0;mu=b*ss
    eqs=[2*p*p+2*p-1+4*k,2*q*q+2*q-1-4*k,
         lam*ss+mu*d0-r*r,-lam*ss-r*(p-c),
         -lam*d0+mu*dn-r*(dc-d0),lam*(p-c-r)+mu*(dc-d0)+2*r*r,
         t*k*(k*k-1)*(1+2*p)*r-1]
    polys=[S.fraction(S.cancel(x))[0] for x in eqs]
    G=S.groebner(polys,t,p,q,k,modulus=7)
    assert list(G)==[1]
    print('c=',c,'saturated Groebner basis:',list(G))
print('Remaining singular-sign/non-singular size triples: (2,2,2), (2,4,0), (3,3,0).')

```

Exact output:

```text
Six-midpoint low/high size cases: [(1, 29, 0, 7), (0, 30, 0, 7)]
Aggregate determinant and coefficient solve: exact GF(7)(k) identities passed.
c= 2 saturated Groebner basis: [1]
c= 4 saturated Groebner basis: [1]
Remaining singular-sign/non-singular size triples: (2,2,2), (2,4,0), (3,3,0).
```
