# A residue-rank obstruction excludes every unramified place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact algebraic and local-field obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Previous seven-adic obstruction](r8-positive37-one-zero-seven-adic-obstruction.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, there is no realization in which all signed nonzero defects lie in a real number field F admitting a place v above 7 such that every defect valuation belongs to (-infinity,0] or [v(7),infinity). In particular, there is no realization over any common real number field of the signed defects having an unramified place above 7, with no restriction on the residue degree. At every place above 7 of any hypothetical common number field, at least one signed defect must have valuation strictly between 0 and v(7). This strengthens the previous odd-residue-degree unramified obstruction. Neither sign balance nor any limit on the number of defect magnitude levels is required. It does not resolve the unrestricted positive rank-37 question or defects in fields satisfying the remaining local conditions.

## 1. Reduction and valuation split

The established one-zero reduction supplies 36 unit vectors in seven real dimensions, signed nonzero defects rho_i and positive weights alpha_i=(35+rho_i²)^(-1) whose sum is one. Their ordinary Gram matrix G has rank at most seven, diagonal entries one, and distinct entries

    G_ij = (-7 ± sqrt(D_ij))/63,   D_ij=14(35−9rho_i rho_j).

Let v be the specified discrete valuation of F, normalized so its values on F* are integers and e=v(7)>0. Extend it to a finite field extension L containing all the Gram entries, fourth root of 7, and square roots of the rho_i. The extended valuation agrees on F but can have fractional values; 2, 3, 5 remain units. Reductions below are in the residue field k of this extension, a field of characteristic seven. The field L need not be real.

By hypothesis each defect is in one of two groups: low, v(rho_i)<=0, or high, v(rho_i)>=e. Denote their sizes by n_L and n_H. For low defects alpha_i is integral: if v(rho_i)<0 its denominator has valuation 2v(rho_i), and if v(rho_i)=0 the denominator is a unit. For high defects, the denominator has valuation e and 7alpha_i reduces to 1/5 in k. Reducing 7 times the mass equation sum alpha_i=1 gives n_H/5=0 in k. Thus

    n_H in {0,7,14,21,28,35},    n_L=36−n_H.

## 2. Scale and reduce the Gram matrix

For a low node i set delta_i=7^(1/4)/sqrt(rho_i), with either choice of roots in L; for a high node set delta_i=1. Form the scaled Gram matrix G'=diag(delta) G diag(delta). Its rank over L remains at most seven. We establish that all entries of G' are integral and that its reduction is block diagonal.

**Low-low block.** The diagonal entry is delta_i², of valuation e/2−v(rho_i)>0, so its reduction is zero. For distinct low nodes write h=v(rho_i rho_j)<=0. The radicand has valuation e+h, because 35 has valuation e and 9rho_i rho_j has valuation h<e. The square-root term dominates the constant −7 in the numerator, so v(G_ij)=(h−e)/2. Scaling gives v(G'_ij)=0. More precisely, the square of the scaled entry is (7/(rho_i rho_j))G_ij². The ratio G_ij²/(D_ij/63²) is congruent to one modulo the maximal ideal, as the constant term in the numerator has strictly larger valuation than the radical. Consequently its reduction is the reduction of

    7 D_ij/(63² rho_i rho_j) = (7*490)/(63² rho_i rho_j) − 7*126/63².

The first term has valuation e−h>0, and the second equals −2/9, which reduces to 6 in characteristic seven. Thus the low reduction S has zero diagonal and S_ij²=6 for all distinct i,j. Equivalently

    S ∘ S = 6(J−I),

where the circle denotes entrywise multiplication.

**High-high block.** The diagonal remains one. For distinct high nodes, v(rho_i rho_j)>=2e, so D_ij/49 = 10−(18/7)rho_i rho_j reduces to 10=3. In particular the radicand has valuation 2e, G_ij is integral, and its reduction in k is

    C_ij=(-1 ± eta)/2,     eta²=3.

Here (if there are distinct high nodes) eta is one fixed root in k; the two roots differ by sign. Write C for this high reduction, with diagonal entries one.

**Low-high block.** For low i and high j put h=v(rho_i)+v(rho_j). If h<e, the same dominance calculation gives v(G_ij)=(h−e)/2, and

    v(delta_i G_ij)=v(rho_j)/2−e/4 >= e/4>0.

If h>=e, the radicand has valuation at least 2e (including a possible zero radicand), so G_ij is integral, while v(delta_i)=e/4−v(rho_i)/2>0. In either case the scaled cross entry reduces to zero; symmetry gives the other block as well.

Therefore the reduction of G' is diag(S,C). Since matrix rank cannot increase on reduction of an integral matrix over a valuation ring (all minors above the original rank vanish), the ranks r_L=rank_k S and r_H=rank_k C satisfy

    r_L+r_H <= 7.

This argument does not rely on residue degree parity or require positivity after reduction.

## 3. Two rank inequalities and exact count table

For a matrix of rank r over a field, its entrywise square has rank at most r(r+1)/2: factor it as A B with r intermediate columns/rows and expand each squared entry in the r(r+1)/2 index pairs. The rank of J−I at size n_L is n_L−1 here, because n_L>=1 and n_L ≡1 (mod 7); its kernel is exactly the span of the all-ones vector. The low block therefore yields

    n_L−1 <= r_L(r_L+1)/2.

For the high block, every off-diagonal c satisfies (2c+1)^2=3, equivalently 2c²+2c−1=0. On the diagonal c=1 this polynomial equals 3. Hence the entrywise polynomial matrix is

    2(C∘C)+2C−J = 3I.

A symmetric rank-r_H matrix C can be factored as U^T B U with U of size r_H×n_H and B a nonsingular symmetric matrix. One obtains this by quotienting the coordinate space by the radical of the associated bilinear form and choosing a basis of the resulting nondegenerate space. Write u_i for the columns of U. Since C_ii=1, u_i^T B u_i=1. The polynomial 2c²+2c−1 can thus be represented as a bilinear pairing in the feature vectors

    (u_i, V_2(u_i)),

where V_2 lists all r_H(r_H+1)/2 homogeneous quadratic monomials. In fact 2c pairs the linear features, while 2c²−(u_i^T B u_i)(u_j^T B u_j) pairs only quadratic features. The pairing is block diagonal by degree. Therefore, since 3I has full rank in characteristic seven,

    n_H <= r_H+r_H(r_H+1)/2 = r_H(r_H+3)/2.

The following table gives the minimal integer ranks allowed by both inequalities:

| n_H | n_L | min r_L | min r_H | sum |
|---:|---:|---:|---:|---:|
| 0 | 36 | 8 | 0 | 8 |
| 7 | 29 | 7 | 3 | 10 |
| 14 | 22 | 6 | 4 | 10 |
| 21 | 15 | 5 | 6 | 11 |
| 28 | 8 | 4 | 7 | 11 |
| 35 | 1 | 0 | 7 | 7 |

Only n_H=35 and n_L=1 can respect r_L+r_H<=7, with r_H=7. We eliminate this last case without enumerating possible high graphs.

## 4. Tight high-block rank contradicts its row sums

In the remaining case the feature dimension is 7+28=35, exactly the number of high nodes. Let Z be the square matrix whose 35 columns are (u_i,V_2(u_i)). From the preceding homogeneous representation,

    Z^T M Z = 3 I_35,

where M is block diagonal between linear and quadratic coordinates. Because the right side is nonsingular, both Z and M are nonsingular. Multiplication by inverses gives Z Z^T = 3 M^(-1), whose linear-quadratic off-diagonal block is zero. The contraction of the quadratic feature V_2(u_i) with the linear functional representing u_i^T B u_i equals one for every node. Contracting the vanishing cross-block by this functional proves sum_i u_i=0. Consequently C times the all-ones vector is zero.

However every row of C has diagonal 1 and 34 off-diagonal entries of the two values (-1±eta)/2. Its sum must equal

    1−34/2 + a eta/2 = −16+a eta/2,

where a is the integer difference between the counts of the two signs. If this sum were zero in k, then a eta=32=4 in characteristic seven. In particular the residue of a in the prime field F_7 would be nonzero, forcing eta to belong to F_7. But eta²=3, and 3 is nonsquare in F_7. This is a contradiction, valid for any residue field extension in which eta exists. The last size case is impossible, completing the theorem.

## 5. Scope and reproduction

The proof is independent of the number of levels and sign balance, and uses only the one-zero reduced spherical Gram relations and mass equation. At any unramified place v(7)=1, valuations of nonzero F-elements are integers, so the low/high hypothesis is automatic. In a ramified field, the obstruction also applies at any place where all signed defects avoid the intervening positive valuations. A hypothetical solution with algebraic signed defects must therefore have every place above 7 ramified in the common field and at least one signed defect of intermediate valuation at each such place. This is a necessary arithmetic restriction, not a proof that a remaining field supports a solution.

Below is an exact arithmetic verifier for the finite rank table, the low squared-entry residue, high polynomial identity and final prime-field square obstruction. The local matrix proof above is symbolic and does not depend on a computational search.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

assert mod7(F(-7*126,63**2))==6
# Pair arithmetic in F_7[eta]/(eta^2-3), an exact field.
def add(x,y):return tuple((a+b)%7 for a,b in zip(x,y))
def scale(a,x):return tuple(a*b%7 for b in x)
def mul(x,y):
    a,b=x;c,d=y
    return ((a*c+3*b*d)%7,(a*d+b*c)%7)
eta=(0,1);one=(1,0)
assert {i*i%7 for i in range(7)}=={0,1,2,4}
for sign in (-1,1):
    c=scale(pow(2,-1,7),add((-1,0),scale(sign,eta)))
    assert add(add(scale(2,mul(c,c)),scale(2,c)),(-1,0))==(0,0)
assert add(add(scale(2,mul(one,one)),scale(2,one)),(-1,0))==(3,0)
rows=[]
for h in range(0,37,7):
    l=36-h
    rl=next(r for r in range(37) if r*(r+1)//2>=l-1)
    rh=next(r for r in range(37) if r*(r+3)//2>=h)
    rows.append((h,l,rl,rh,rl+rh))
assert rows==[(0,36,8,0,8),(7,29,7,3,10),(14,22,6,4,10),
              (21,15,5,6,11),(28,8,4,7,11),(35,1,0,7,7)]
assert [row for row in rows if row[-1]<=7]==[(35,1,0,7,7)]
# Every possible high row sign difference is an integer, hence in F_7.
assert all(add((-16,0),scale(a*pow(2,-1,7),eta))!=(0,0)
           for a in range(-34,35,2))
for row in rows:print(row)
print('Tight high row sums cannot vanish; all size cases excluded.')

```

Exact output:

```text
(0, 36, 8, 0, 8)
(7, 29, 7, 3, 10)
(14, 22, 6, 4, 10)
(21, 15, 5, 6, 11)
(28, 8, 4, 7, 11)
(35, 1, 0, 7, 7)
Tight high row sums cannot vanish; all size cases excluded.
```
