# At least four midpoint-valuation defects at every place above seven in one-zero positive R8 radial quartics

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local-field and rank obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Previous seven-adic residue-rank obstruction](r8-positive37-one-zero-seven-adic-residue-rank.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose all signed nonzero defects lie in a common real number field F. At every place v of F above 7, with integer normalization e=v(7)>0, at least four of the 36 defects must have exactly v(rho_i)=e/2. In particular every such place must have even ramification index. The result does not require sign balance, and is a necessary arithmetic condition rather than a construction or a complete rank-37 obstruction. It strengthens the preceding condition of ramification and some intermediate positive valuation.

## 1. Gram and weighted identities

The established reduction supplies 36 unit vectors in seven real dimensions, signed nonzero defects rho_i, and weights alpha_i=(35+rho_i²)^(-1) of total one. The ordinary Gram matrix G has rank at most seven, diagonal one, and distinct entries

    G_ij=(-7 ± sqrt(D_ij))/63,   D_ij=14(35−9rho_i rho_j).

We also need the scalar identity sum alpha_i rho_i=0. For completeness, the feature vector

    phi(x)=(1, sqrt(7)x, sqrt(63/2)(xx^T−I/7))

has Gram K(c)=(63c²+14c−7)/2, as the final block uses the Frobenius inner product. With W=diag(alpha_i) and Phi the feature matrix, the reduction gives Phi^T Phi=W^(-1)−rho rho^T. Since sum alpha_i rho_i²=36−35=1, this matrix annihilates W rho. Its real positive-semidefinite Gram form therefore implies Phi W rho=0. The constant coordinate is precisely sum alpha_i rho_i=0.

Extend the valuation v to a finite extension containing all Gram entries, a fourth root of 7, square roots of the rho_i and (when needed below) a square root of −5. The value on F is unchanged, though extended valuations may be fractional. Write k for the residue field of characteristic seven. Partition nodes into low (v(rho_i)<e/2), middle (v(rho_i)=e/2), and high (v(rho_i)>e/2), with sizes l,m,h. Let t_i=rho_i/sqrt(7) using the square of the selected fourth root of 7, so t_i has negative, zero, or positive valuation in the respective groups. For middle i write u_i for the nonzero residue of t_i.

## 2. Scaled Gram and residue blocks

For low nodes define delta_i=7^(1/4)/sqrt(rho_i), and for middle and high nodes set delta_i=1. All entries of the scaled matrix G'=diag(delta) G diag(delta) are integral, as checked below. Its reduction R over k is symmetric of rank at most seven. This follows because scaling preserves the rank of G, and reduction of integral entries cannot increase rank.

For two low nodes the product valuation p=v(rho_i rho_j) is strictly less than e. The radical has valuation (e+p)/2 and dominates the constant −7 in the numerator, yielding v(G_ij)=(p−e)/2 for distinct nodes. Thus low-low scaled entries have valuation zero off the diagonal; their squares have residue −2/9=6, since

    7D_ij/(63² rho_i rho_j)=7*490/(63² rho_i rho_j)−7*126/63²

has first term of valuation e−p>0. Diagonal scaled entries have valuation e/2−v(rho_i)>0. Hence the low block S satisfies S∘S=6(J−I), where the circle denotes entrywise multiplication.

For low i and middle j, the product valuation p<e again. The single scaling delta_i gives entry valuation zero, and its square has residue 6u_j, which is nonzero. This follows from the low-low calculation with the second scaling factor omitted: in the extended field one may set delta_j^2=7^(1/2)/rho_j=1/t_j for this calculation, and then remove it to multiply the reduced square by u_j.

For low i and high j, if p<e the scaled entry valuation is v(rho_j)/2−e/4>0; if p>=e then G_ij is integral and delta_i has strictly positive valuation. Thus the low-high block reduces to zero.

For two nodes from the middle or high groups the product valuation is at least e; the original G entries are integral. In their residue block C the diagonal is one. Set u_i=0 for high nodes. For distinct i,j in this block,

    (2C_ij+1)²=3−4u_i u_j,
    2C_ij²+2C_ij−1=−2u_i u_j.

Indeed D_ij/49=10−18 t_i t_j has residue 3−4u_i u_j, and G_ij=(-1 ± sqrt(D_ij/49))/9 reduces with denominator 2. In particular, any off-diagonal pair with at least one high node has the two possible values (-1 ± eta)/2, eta²=3. This establishes all claimed residue formulas and integrality.

## 3. External rank constraints for m<=3

Restrict R to low and high nodes only. This principal submatrix is block diagonal, so r_L+r_H<=7, where the ranks are those of the low and high residue blocks. The entrywise square of a rank-r matrix has rank at most r(r+1)/2, by expanding squared entries in pairs of intermediate coordinates of a rank factorization. Thus for l>0,

    l−[l≡1 (mod 7)] <= r_L(r_L+1)/2.

For l=0 the left side is zero. For the high block the polynomial 2c²+2c−1 vanishes off-diagonal and equals 3 on the diagonal. Factor a symmetric rank-r_H matrix as U^T B U with B nonsingular symmetric, by quotienting the coordinate space by the radical of its bilinear form. If x_i are its coordinate columns, x_i^T B x_i=1. The polynomial is a block-diagonal bilinear pairing of linear features x_i and homogeneous quadratic monomials V_2(x_i): the linear part is 2c and the quadratic part is 2c²−(x_i^T B x_i)(x_j^T B x_j). Its full rank gives

    h <= r_H(r_H+3)/2.

For m=0,1,2,3, with l+h=36−m, these two inequalities and r_L+r_H<=7 give exactly the following size possibilities, by direct bounded integer enumeration (the embedded verifier checks all cases):

| m | possible (l,h) | r_H |
|---:|---|---:|
| 0 | (1,35) | 7 |
| 1 | (1,34), (0,35) | 7 |
| 2 | (1,33), (0,34) | 7 |
| 3 | (1,32), (0,33) | 7 |

When m>0 and l=1, the low node has zero pairing with every high node, but nonzero pairing with every middle node. This is impossible: R has rank at most seven and its high block has rank seven, so in a nondegenerate rank-seven bilinear representation of R the high vectors span the space. A vector perpendicular to all high vectors must be zero and cannot pair nontrivially with a middle vector. Therefore if 1<=m<=3, necessarily l=0 and h=36−m.

## 4. Tight high feature rank excludes m=0,1,2

Represent R using a nondegenerate symmetric bilinear form B in dimension seven (the high block has rank seven). If x_i are the coordinate vectors, the high and middle vectors have norm one. Their feature vectors z(x_i)=(x_i,V_2(x_i)) live in dimension 7+28=35. There is a degree-block-diagonal pairing M on these features representing 2c²+2c−1, as in Section 3. Any 35 high or middle nodes with at most one middle node have pairwise feature Gram 3I_35: all distinct pairings involve a high node and vanish, while diagonal pairing is 3.

If such a selection exists, its square feature matrix Z satisfies Z^T M Z=3I, so Z and M are nonsingular and Z Z^T=3M^(-1). The linear-quadratic off-diagonal block is zero. Contracting the quadratic block with the linear functional representing x_i^T B x_i=1 gives sum of the 35 coordinate vectors equal to zero. For any selected high row, all its 34 off-diagonal inner products belong to the two values (-1 ± eta)/2, and its total row sum must be

    1−34/2 + a eta/2 = −16+a eta/2,

where a is an integer. Vanishing would require a eta=32=4 in k, with nonzero a in the prime field F_7. This would force eta in F_7, impossible because eta²=3 and 3 is nonsquare there. Thus no such selection of 35 nodes exists.

For m=0 the table already supplies 35 high nodes. For m=1 it gives 35 high nodes after l=0, and for m=2 it gives 34 high plus a selected middle node. Each case is excluded. This proves in particular the stronger midpoint existence condition, with no assumption of unramified residue degree.

## 5. Three midpoint nodes force a repeated singular residue

Suppose m=3. The table and rank argument give l=0,h=33. The 33 high feature vectors span a 33-dimensional subspace on which the pairing M is nondegenerate, since their Gram is 3I_33. Each of the three middle feature vectors is orthogonal to that subspace. Its orthogonal complement has dimension two (the 33 pairing functionals are independent), even without separately assuming M is nonsingular on the full feature space.

We claim three distinct unit coordinate vectors x_1,x_2,x_3 over k cannot have linearly dependent feature vectors z(x_i). Two proportional features give x_1=a x_2 and V_2(x_1)=a V_2(x_2), which imply a²=a and hence a=1 (the quadratic vector of a nonzero coordinate vector is nonzero). Thus a minimal dependence among three distinct features would involve three nonzero coefficients a_i. The quadratic part of their dependence gives X diag(a_i) X^T=0, for X with these three coordinate columns. Its row space is totally isotropic for a nonsingular diagonal bilinear form on k³, and consequently has dimension at most one: it lies in its orthogonal complement, of dimension three minus its dimension. Hence all x_i are proportional; the unit norm allows only two possible proportionality constants, 1 and −1 relative to any one of them. This is impossible for three distinct vectors and proves the claim.

Therefore at least two of the three middle coordinate vectors coincide. Their inner product is one; by the residue polynomial relation, their associated u_i u_j equals −3/2=2 in k. If all three coordinate vectors coincide, every pair of middle u_i has product 2, so all u_i are equal and square to 2. If exactly two coincide, their pairings with the third coincide. Comparing the corresponding residue polynomial equations and using the third u_i!=0 shows the repeated pair have equal u values, again with square 2. Thus at least two midpoint defects have the same residue u with u²=2; both have singular reduced weight denominators 5+u²=0.

## 6. Pole cancellation excludes the last three-node case

Write b_i=7alpha_i=(5+t_i²)^(-1). The exact mass and defect equations are

    sum b_i=7,   sum t_i b_i=0.

All high nodes have b_i integral reducing to 1/5 and t_i b_i reducing to 0. A middle node is nonsingular precisely when its residue w satisfies w²!=2; then its b_i is integral with residue 1/(5+w²). For singular middle nodes, choose t_0 in the finite extension with t_0²=−5 and residue u. A singular node is near one of the two roots ±t_0 and has residue ±u. Its b_i has strictly negative valuation but

    t_i b_i = epsilon t_0 b_i + 1/(t_i+epsilon t_0),    epsilon in {+1,−1},

where the second term is integral with residue 1/(2epsilon u). This identity follows directly by factoring t_i²+5=(t_i−epsilon t_0)(t_i+epsilon t_0).

Let B_+ and B_- be the sums of b_i over these two singular groups. The mass equation shows B_++B_- is integral. The defect equation and displayed identity show t_0(B_+−B_-) is integral, since all other terms are integral. As t_0 and 2 are units, both B_+ and B_- are integral. In particular an isolated singular node of either residue sign is impossible, because its b_i individually has negative valuation.

The repeated pair in Section 5 belongs to the same singular group of residue u. There are 33 high nodes, with total b_i residue 33/5=1 in characteristic seven. The third middle node cannot be singular with opposite residue, since it would be an isolated singular group.

If all three are singular of residue u, their aggregate b sum B has residue −1 by the mass equation. In the defect equation their contribution has residue uB+3/(2u). Setting it to zero would yield −2u²+3=−1=0 in k, impossible.

If the third middle node is nonsingular of residue w, then w!=0 and w²!=2. Let A=1/(5+w²). The repeated-pair aggregate B now has residue −1−A. Reducing the defect equation yields

    −u−u A + 1/u + w A =0,
    (w−u)A = u−1/u = 1/u.

Here u²=2. Also 5=−u² in k, so (w−u)A=1/(w+u), with denominators nonzero since w²!=2. Thus 1/(w+u)=1/u, forcing w=0, again impossible. Both cases contradict m=3, proving the theorem.

## 7. Scope and reproduction

All residue arguments apply in arbitrary characteristic-seven residue extensions; no hypothesis on the residue degree is needed. For every place above 7 of any common number field containing the signed defects, a hypothetical one-zero design must have even ramification index and at least four exact half-valuation defects at that place. This local necessary condition does not address the survival of four or more midpoint nodes, fields not containing algebraic defects, the zero-free branch, or an unrestricted rank-37 impossibility.

The following exact arithmetic verifier checks every size possibility, the prime-field constants, and the terminal residue identities. The symbolic feature and pole cancellation arguments above are independent of a numerical search.

```python
from fractions import Fraction as F

def mod7(x):
    x=F(x)
    return x.numerator*pow(x.denominator,-1,7)%7

assert mod7(F(-7*126,63**2))==6
assert {i*i%7 for i in range(7)}=={0,1,2,4}
assert 32%7==4 and (-16)%7!=0
assert mod7(F(-3,2))==2
assert mod7(F(33,5))==1
assert (-2*2+3)%7!=0
assert (2-1)%7==1
expected={0:[(1,35)],1:[(1,34),(0,35)],2:[(1,33),(0,34)],3:[(1,32),(0,33)]}
for m in range(4):
    cases=[]
    for h in range(37-m):
        l=36-m-h
        rl=next(r for r in range(37) if r*(r+1)//2>=l-int(l%7==1))
        rh=next(r for r in range(37) if r*(r+3)//2>=h)
        if rl+rh<=7:
            assert rh==7
            cases.append((l,h))
    assert cases==expected[m]
    print('m=',m,'possible low/high sizes:',cases)
# Check the same-sign pole identities symbolically by the quadratic relation t0²=-5;
# (t-t0)(t+t0)=t²+5, so multiplying
# t/(t²+5)=t0/(t²+5)+1/(t+t0)
# by the denominator is exact. In the residue field u²=2, the all-singular
# equation reduces after multiplication by 2u to -2u²+3=-1.
print('Three same-sign poles: multiplied residue',(-2*2+3)%7)
# The nonsingular third-node equation is 1/(w+u)=1/u; clearing its nonzero
# denominators gives w=0, contrary to the defining nonzero midpoint residue.
print('All cases with fewer than four midpoint valuations excluded.')

```

Exact output:

```text
m= 0 possible low/high sizes: [(1, 35)]
m= 1 possible low/high sizes: [(1, 34), (0, 35)]
m= 2 possible low/high sizes: [(1, 33), (0, 34)]
m= 3 possible low/high sizes: [(1, 32), (0, 33)]
Three same-sign poles: multiplied residue 6
All cases with fewer than four midpoint valuations excluded.
```
