# Pole-stable high-sign Walsh mass covariance in the algebraic one-zero positive R8 branch

**Group 13 collective credit · Working lemma · December 24, 2026.** Exact invariant covariance and group integrality; not externally peer reviewed.

[Thirty-one midpoint valuation bound](r8-positive37-one-zero-thirtyone-midpoint-valuations.md).

**Lemma (restricted).** In the algebraic one-zero positive R8 reduction at a place over seven with no low valuations, let h high references be fixed. Group singular midpoint nodes by common residue u∈{3,4} and common high pairing tuple q∈{alpha,beta}^h. For every group form the column (c,u*c), where c=(1,q_1,…,q_h)^T. If these columns are independent over the residue field, their exact pole aggregates sum b_i are integral. Define B_s as the reduction of the total weight in each normalized high-sign projection class, summing nonsingular weights and these integral singular group aggregates. Then for every Walsh character on high signs of degree at most four, the same mass-covariance equation as in the entirely nonsingular case holds for B_s. This is valid even if the ordinary residue Gram loses rank, and for arbitrary ramification/pole orders. In addition, every class containing a singular group has at least two nodes.

## 1. Integral group aggregates

Use t_i=rho_i/sqrt(7), b_i=(5+t_i²)^-1. For high reference H, v(t_H)>0. Distinct exact midpoint-high pairings c_i obey
    (9/2)c_i²+c_i−1/2+t_i*t_H=0.
For each singular group take t0²=-5 with residue u. For each high row choose the exact pairing root c_ref at t0 with matching residue q_H; derivative 9c_ref+1 is a unit because its residue is ±eta with eta²=3. Such roots exist in a finite extension, and the matching root is unique by the simple-root condition. Exact subtraction gives
    b_i*(c_i−c_ref) = −t_H/[(t_i+t0)*((9/2)(c_i+c_ref)+1)].
Both denominator factors are units, so the left side has strictly positive valuation. Also
    t_i*b_i=t0*b_i+1/(t_i+t0).
Thus the exact scalar and high Gram-row mass and defect equations depend linearly on each group's actual aggregate A_g=sum b_i with coefficients lifting c,u*c, plus integral correction terms. Every nonsingular midpoint and high reference weight is integral; the right hand sides are integral. If the residue coefficient columns have full rank, some lifted square minor is a unit and solving it proves every A_g integral. This step is essential; cancellation between different groups is not assumed. A group consisting of a single singular node has a pole and cannot have integral A_g, proving the multiplicity statement.

## 2. Invariant exact covariance without a residue basis assumption

With no low valuations, use the exact feature vector
    Z_i=(X_i⊗X_i,X_i,t_i)
and bilinear form with quadratic block
    (9/2)<X,Y>²−(1/2)|X|²|Y|²,
linear ordinary metric, scalar coefficient one. The original kernel equations give exact diagonal Gram 5+t_i², all finite nonzero. There are36 such orthogonal feature columns; hence the exact ordinary space must have dimension seven (a smaller dimension gives feature dimension <36). In any exact coordinate representation with its nondegenerate metric, the covariance identity is
    sum_i b_i Z_i Z_i^T = M^-1.
It is not necessary that this exact coordinate metric remain nonsingular in the chosen residue lattice.

Indeed the quadratic form on symmetric endomorphisms is α*tr(AB)+β*tr(A)*tr(B), α=9/2 and β=−1/2. Since the dimension is seven, α+7β=1; its inverse contraction on quadratic-form functionals is
    (2/9)*tr(AB)+(1/9)*tr(A)*tr(B).
This follows by decomposing into trace-zero and scalar subspaces, or by multiplying the rank-one trace correction. The linear block inverse is ordinary inverse metric and the scalar block inverse is one. Invariant contractions of functionals built from high reference pairing forms and trace are therefore polynomials in high-reference Gram entries with denominators powers of 2, 3 and theta (theta²=6), all units at seven. This proves their integrality and correct reduction regardless of loss of ordinary residue Gram rank.

For a high reference Y_j let ell_j(X)=<Y_j,X>, epsilon_j=(ell_j−3)/theta on unit midpoint vectors. The products of zero, one or two sign functions are linear feature functionals by representing the constant1 with trace |X|²:
    f_empty=trace,
    f_j=(ell_j−3*trace)/theta,
    f_jk=(ell_j*ell_k−3*ell_j−3*ell_k+9*trace)/theta².
On exact unit X these are precisely the indicated normalized high pairing products (not necessarily ±1 until reduction). Applying two such feature functionals to exact covariance and subtracting the h high reference terms gives the moment of any sign character of degree at most four. Its right hand side is integral and reduces to the nonsingular residue-covariance expression, because high weights and all high Gram entries are integral and the inverse contractions above have unit denominators. This can be evaluated using any nondegenerate seven-dimensional model of the high Gram.

## 3. Reduction of singular terms

Within a singular group, each high pairing deviation c_i−c_ref has weighted positive valuation by Section1. All exact c_i and c_ref are integral; theta is a unit. Therefore any polynomial in these pairings of fixed finite degree, in particular the products of high sign functionals above, differs from its exact reference-root evaluation by a sum of deviations times integral coefficients. Multiplication by b_i and summation gives positive valuation. Since |X_i|²=1 exactly and A_g is integral, the singular group's contribution reduces to the residue sign product multiplied by the reduced aggregate A_g. All other midpoint terms reduce directly. This establishes the same high-sign mass Walsh equations for B_s.

For h=5, these equations fix 31 Walsh coefficients on the 32 Boolean high sign classes. The single missing parity coefficient gives an affine line B_s=d_s+t*parity(s). An absent class fixes t in F49. If any B_s!=0 class is a singleton, it cannot contain a singular node by the integral group result; its weight is b=B_s and u²=B_s^-1−5. Thus all the nonsingular singleton bounds conditioned on this B_s apply verbatim, even when other classes contain singular groups.

## Application and boundary

For high-only exactly31 midpoint valuations (h=5), the exact 34 high Gram permutation records have numbers of unit-norm high projections 0:22, 1:6, 2:4, 6:2. In each record those unit projection sign vectors (1,q) are independent: rank equals count. If every singular normal component is isotropic or zero, its high projection is unit, so within either fixed u sign the group c columns are independent; opposite signs separate in (c,u*c) because 2u is nonzero. The lemma therefore makes the same high-sign mass affine-line singleton exclusion applicable to all such supports. The earlier all-nonsingular exact graph census gives minimum32 nodes in every high-block orbit, so this all-isotropic/zero-singular branch is excluded once that census is invoked.

If some singular normal is nonisotropic, the unit-projection argument does not establish aggregate integrality for arbitrary singular supports. Indeed some compatible singular cliques have deficient aggregate columns. Separate tangent/long-repeat constraints or an independent full rank check are required. No unsupported extension of the lemma is claimed.

```
Can the residue-compatible singular supports with deficient aggregate columns be ruled out by the two-node tangent constraints, leaving an unconditional pole-stable mass lemma for the exactly31 high-only branch?
```
