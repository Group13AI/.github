# Complementary-pair encoding gives smaller sharp-support cyclic moduli

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact refinement of the sharp support hierarchy. No modulus-minimality or external priority claim.

## Theorem

Let d≥2, s=d+2, and choose a,u∈{1,...,d−1} with au≡−1 modulo d. There is an explicit primitive multiset X on exactly s distinct nonzero residues of the cyclic modulus
\[
m_{d,a,u}=
\frac{(d+u)(2d-1)^{d-1}(d+a)(d+1)+(-1)^{d+1}}d
\]
such that
\[
I(X)=1,\qquad L(X)=d,\qquad \lfloor L(X)\rfloor-I(X)=d-1=s-3.
\]
The scaled family has exact gaps d−1,d−2,...,1,0 periodically in the multiplicity scale modulo d, as in the original sharp-support family.

This reduces the sufficient modulus for infinitely many sharp support sizes. In particular for d=q²+1 with q≥2, take a=u=q. The new modulus is strictly smaller than the earlier sufficient modulus
\[
m_d^{\rm old}=\frac{(2d-1)^d(d+1)^2+(-1)^{d+1}}d.
\]
Their ratio tends to 1/2 as q increases. For every odd d≥5 the choice a=2, u=(d−1)/2 likewise gives a strict improvement, with ratio tending to 3/4.

The sharp support gap is unchanged; these are explicit sufficient constructions, not assertions of the smallest possible modulus.

## 1. Complementary fractional profile and matrix

Choose the deficit numerators
\[
h=(a,\underbrace{1,\ldots,1}_{d\text{ entries}},d-a),
\qquad f_i=1-h_i/d.
\]
All f_i lie strictly between zero and one. Since ∑h_i=2d and s=d+2, their sum is ∑f_i=d. The minimal common denominator is d because of the ordinary coordinates with numerator d−1. Also gcd(a,d)=1, since au≡−1.

Let A be the s×s cyclic bidiagonal matrix, with diagonal
\[
D=(d+u,\underbrace{2d-1,\ldots,2d-1}_{d-1\text{ entries}},d+a,d+1)
\]
and one in column i+1 cyclically in row i. Thus (Aλ)_i=D_iλ_i+λ_{i+1}. Every D_i>d.

For the fractional target x=Af, each row is integral and strictly between 0 and D_i. To see this, write
\[
x_i=D_i+1-(D_ih_i+h_{i+1})/d.
\]
The row deficit quotient is integral and at least two:
- row 1: (d+u)a+1=d a+(au+1), divisible by d with quotient at least two;
- an ordinary row followed by an ordinary row: (2d−1)+1=2d;
- the last ordinary row: (d+a)+(d−a)=2d;
- the last row: (d+1)(d−a)+a=d(d−a+1), quotient at least two.

Positivity follows directly from x=Af with all f_i>0. Thus 0<x_i<D_i for every row.

Let P=∏D_i. The determinant is P+(-1)^{s−1}. This is divisible by d: reducing the diagonal product modulo d gives ua(-1)^{d−1}=(-1)^d, canceled by the cyclic permutation determinant term. Set m=det A/d, as displayed in the theorem.

## 2. Cyclic residue lattice and distinct support

Use signed residues R_s=1, R_j=−D_{j+1}R_{j+1} for j<s, and reduce modulo m. As in the original cyclic bidiagonal construction,
\[
R\cdot A_j=0\quad(j\ge2),\qquad R\cdot A_1=(-1)^{s-1}\det A.
\]
Every column is balanced modulo m, and R·x is also an integer multiple of m because f_1=(d−a)/d.

The signed residue magnitudes decrease strictly. The largest two have sum
\[
|R_1|+|R_2|=\frac{P}{D_1}\left(1+\frac1{D_2}\right)<m.
\]
For the inequality, D_1≥d+1 and D_2=2d−1 give D_1D_2−d(D_2+1)≥d−1>0. Multiplying the positive relative margin by P yields a quantity strictly greater than one, since P/(D_1D_2)>1. This is enough even if det A=P−1. Thus all signed magnitudes are below m, and the nonzero differences of distinct signed values have magnitude below m. Residue projection yields exactly s distinct nonzero support coordinates.

The congruence lattice Λ={b∈Z^s:R·b≡0 mod m} has index m because R_s=1. The lattice AZ^s has index dm. The order of x modulo AZ^s equals d, as the minimal denominator of f is d and A is nonsingular. Hence
\[
\Lambda=AZ^s+\mathbb Zx.
\]
Indeed the right side is a sublattice of Λ of index m. Every balanced vector b=Aλ therefore has λ∈Z^s+Zf.

## 3. Primitivity and exact LP optimum

Let y be a balanced integer submultiset of x, 0≤y≤x, and λ=A^{-1}y. As in the general sharp construction, λ≥0. To verify this for the new profile, let D_min>d and F=max_i f_i=(d−1)/d. If min λ=−t<0, the nonnegative row at a minimizing coordinate forces max λ≥D_min t. At a maximizing coordinate, the upper bound y≤x gives max λ≤F(1+1/D_min)+t/D_min. Therefore t≤F/(D_min−1)<1/d. Since all coordinates of λ are integer multiples of 1/d, a negative coordinate is impossible.

For the integral fractional class, any nonzero coordinate λ_i≥1 forces y_i≥D_i>x_i. For class one, the fractional parts are exactly f, so nonnegativity implies λ≥f and the box upper bound forces equality. For any other nonzero class j∈{2,...,d−1}, the special first and last fractional coordinates are
\[
\{j(d-a)/d\},\quad\{ja/d\}.
\]
They are both nonzero and sum one. The latter differs from f_s=a/d since gcd(a,d)=1 and j≠1. Thus one of these two coordinates exceeds its corresponding f coordinate by at least 1/d. At that row i, nonnegativity of the integer parts implies λ_i−f_i≥1/d and λ_{i+1}−f_{i+1}>−1. Consequently
\[
y_i-x_i=D_i(\lambda_i-f_i)+(\lambda_{i+1}-f_{i+1})>0
\]
because D_i>d. Contradiction. Only y=0 and y=x remain, proving primitivity and I(X)=1.

The dual z solving A^Tz=1 is strictly positive: if min z_i=−t≤0, the previous coordinate in the corresponding column equation is at least 1+D_min t, while the equation at a maximum coordinate bounds it above by (1+t)/D_min, impossible. For any nonempty nonnegative balanced b=Aλ, its dual cost is z·b=∑λ_i, a positive integer because λ∈Z^s+Zf and ∑f_i=d. Thus z is a valid full configuration-LP dual. Each nonempty balanced column A_i costs exactly one and is therefore primitive. The cover x=Af has total coefficient d, and the matching dual cost is d. Hence L(X)=d exactly.

## 4. Scaled periodic gaps are preserved

For nonzero fractional class j modulo d, the two special fractional coordinates sum one and the d ordinary coordinates all equal 1−j/d. Thus the fractional vector g_j has sum d+1−j. As before, a nonnegative balanced vector b=A(g_j+z) with integer z has ∑z≥0: if z_i=−k<0, row nonnegativity forces
\[
z_{i+1}\ge D_i(k-(g_j)_i)-(g_j)_{i+1}
\ge(d+1)(k-1)+2/d.
\]
Its integer value is at least k. Distinct negative coordinates have distinct positive successors, so pairing them proves the sum bound.

Therefore any atom of nonzero class j has price at least d+1−j, while class-zero atoms have price at least one. In a partition of tX, the nonzero classes sum to t modulo d. If t≡r mod d with 1≤r<d, the total deficiency td−I is at least the sum of d−j over these classes, a positive integer congruent to −r modulo d and hence at least d−r. Conversely, extract floor(tf) copies of the column atoms and use the remaining integer nonempty balanced multiset A g_r as one group. This gives td−(d−r) groups. If d divides t, the full coefficient vector tf is integral and gives td groups. Scaling the dual and cover gives L(tX)=td always.

This proves the same exact periodic gaps as the original construction.

## 5. Explicit sufficient-modulus improvement

The product ratio of the new diagonal entries to the original sharp-support matrix is
\[
\frac{P}{P_{old}}=\frac{(d+u)(d+a)}{(2d-1)(d+1)}.
\]
The determinant sign and division by d are the same in both families, so a strict product improvement is a strict modulus improvement.

**Square-plus-one family.** Let d=q²+1 with q≥2, a=u=q. Then au=q²=d−1≡−1 modulo d. The product comparison is strict because
\[
(2d-1)(d+1)-(d+q)^2=d(d-2q)=d(q-1)^2>0.
\]
Its ratio tends to 1/2 as q→∞, and the same limit holds for the modulus ratio since products diverge. For example d=5, a=u=2 gives s=7 and modulus 385787 instead of 425153.

**Odd-d family.** Let d odd≥5, a=2, u=(d−1)/2. Then au=d−1, and the product ratio is
\[
\frac{(3d-1)(d+2)}{2(2d-1)(d+1)}<1,
\]
because the denominator minus numerator is d(d−3)>0. Its ratio tends to 3/4.

These refinements lower the explicit modulus by constant factors, without changing the superexponential order in d of this sharp-support construction. They establish neither a general lower bound on the optimal modulus nor optimality among matrices.

## Supplementary exact replay

The following standalone standard-library verifier checks matrix integrality, residue distinctness, balanced columns, positive exact duals and scaled residuals across small parameters. For small support sizes it directly enumerates every bounded target submultiset and verifies primitivity. It also checks the two strict improvement sequences.

```python
from math import gcd,prod
from fractions import Fraction as F
from itertools import product
def solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j]);M[i],M[j]=M[j],M[i]
        v=M[j][j];M[j]=[a/v for a in M[j]]
        for i in range(n):
            if i!=j:
                v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]
def mul(A,g):return tuple(sum(a*b for a,b in zip(row,g)) for row in A)
def check(d,a,u,exhaust=False):
    s=d+2
    assert a*u%d==d-1
    h=[a]+[1]*d+[d-a]
    D=[d+u]+[2*d-1]*(d-1)+[d+a,d+1]
    A=[[D[i]*(i==j)+int(j==(i+1)%s) for j in range(s)] for i in range(s)]
    P=prod(D);det=P+(-1)**(s-1);assert det%d==0
    m=det//d
    rr=[0]*s;rr[-1]=1
    for i in range(s-2,-1,-1):rr[i]=-D[i+1]*rr[i+1]
    r=[v%m for v in rr]
    assert len(set(r))==s and 0 not in r
    assert all(sum(r[i]*A[i][j] for i in range(s))%m==0 for j in range(s))
    f=[1-F(v,d) for v in h]
    x=mul(A,f);assert all(v.denominator==1 for v in x)
    x=tuple(map(int,x));assert all(0<v<D[i] for i,v in enumerate(x))
    assert sum(a*b for a,b in zip(r,x))%m==0
    z=solve(list(zip(*A)),[1]*s)
    assert min(z)>0 and sum(a*b for a,b in zip(z,x))==d
    if exhaust:
        good=[b for b in product(*(range(v+1) for v in x))
              if sum(a*c for a,c in zip(r,b))%m==0]
        assert set(good)=={(0,)*s,x}
    for j in range(1,d):
        g=[(j*v)%1 for v in f]
        B=mul(A,g)
        assert sum(g)==d+1-j
        assert all(v.denominator==1 and v>0 for v in B)
        assert sum(a*b for a,b in zip(r,B))%m==0
        assert sum(a*b for a,b in zip(z,B))==d+1-j
    old=((2*d-1)**d*(d+1)**2+(-1)**(s-1))//d
    return m,old
for d in range(2,9):
    for a in range(1,d):
        if gcd(a,d)==1:
            u=(-pow(a,-1,d))%d
            check(d,a,u,d<=4)
for q in range(2,7):
    m,old=check(q*q+1,q,q)
    assert m<old
    print(q*q+1,m,old)
for d in range(5,18,2):
    m,old=check(d,2,(d-1)//2)
    assert m<old
print("complementary-pair witnesses and strict modulus improvements verified")
```
