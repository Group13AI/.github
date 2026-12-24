# Sharp support hierarchy for cyclic configuration-LP floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact general construction and matching upper bound. No external priority claim.

## Main theorem

For each integer s≥4, there is an explicit cyclic modulus m and a balanced multiset X with exactly s distinct nonzero support residues such that
\[
I(X)=1,\qquad L(X)=s-2,
\qquad \lfloor L(X)\rfloor-I(X)=s-3.
\]

Together with the complementary fractional-pigeonhole upper bound max(0,s−3) for targets on s distinct nonzero support residues, this proves that **the smallest possible support size for a floor gap of at least g is exactly g+3, for every positive integer g**. Indeed the construction attains gap g exactly on g+3 support residues.

Here I is the maximum integer partition count into primitive zero-sum multisets, and L is the corresponding real atom-configuration LP optimum. The modulus varies with s. There is no claim of unbounded gap at any fixed modulus.

For s=5 this gives an explicit primitive gap-two witness in modulus 667:
- support residues (400,587,16,663,1);
- corresponding counts (4,4,4,3,2);
- I=1, L=3.

Thus five support residues do suffice for gap two, and the general support upper bound is sharp.

## 1. Explicit matrix, modulus and target

Write d=s−2≥2. Set
\[
D_1=\cdots=D_{s-2}=2d-1,\qquad D_{s-1}=D_s=d+1.
\]
Let A be the s×s integer matrix having diagonal entries D_i, entries 1 immediately above the diagonal cyclically (including A_{s,1}=1), and zeros elsewhere. Its row equations have the form
\[
(A\lambda)_i=D_i\lambda_i+\lambda_{i+1},
\]
where subscripts are taken cyclically.

Put P=∏_i D_i. The only nonzero determinant permutation terms are the identity and the full cyclic shift, so
\[
\det A=P+(-1)^{s-1}>0.
\]
Since the first s−2 diagonal entries are −1 modulo d and the final two are 1 modulo d, this determinant is divisible by d. Define
\[
m=\frac{P+(-1)^{s-1}}{d}.
\]

Let r_s=1 and recursively r_j=−D_{j+1}r_{j+1} for j=s−1,...,1 as signed integers, then reduce all r_j modulo m. For every j≥2 we have r·A_j=D_jr_j+r_{j-1}=0, where A_j is column j of A. At j=1,
\[
r\cdot A_1=D_1r_1+r_s=(-1)^{s-1}P+1=(-1)^{s-1}\det A.
\]
Thus every column is balanced modulo m.

The residue values r_j are distinct and nonzero. Their signed magnitudes are strictly decreasing products, and the largest two satisfy
\[
|r_1|+|r_2|
=\frac{2dP}{(2d-1)^2}
<m.
\]
For the last inequality, note (2d−1)^2−2d^2=2d^2−4d+1≥1 for d≥2. Moreover P>(2d−1)^2 because the remaining factors are larger than one. Hence P[1−2d²/(2d−1)²]>1, which proves the inequality even when m=(P−1)/d. In particular each magnitude is below m, and every nonzero difference of distinct signed r_j has magnitude below m as well. Reduction yields exactly s distinct nonzero support residues.

Define the rational vector f by
\[
f_1=\cdots=f_{s-1}=\frac{d-1}{d},\qquad
f_s=\frac1d.
\]
Its coefficient sum is s−2=d. Let x=Af. A direct row calculation gives the positive integer multiplicities
\[
x=(\underbrace{2d-2,\ldots,2d-2}_{d\text{ entries}},\ d,\ 2).
\]
The total length is 2d²−d+2. It is balanced: using the signed dot products above, r·x=f_1(-1)^{s-1}\det A=(-1)^{s-1}(d−1)m.

Let X denote the multiset with counts x on residues r modulo m.

## 2. Exact description of the congruence lattice

Define the full congruence lattice
\[
\Lambda=\{b\in\mathbb Z^s:r\cdot b\equiv0\pmod m\}.
\]
Since r_s=1, the map to Z/mZ is surjective, so Λ has index m in Z^s.

Every integer column of A is in Λ, as is x. The lattice AZ^s has index det A=dm. The order of x modulo AZ^s is exactly d, since A is invertible over the rationals and x=Af, and t f is integral precisely when d divides t. In particular the augmented lattice AZ^s+Zx has index (dm)/d=m. It is contained in Λ and has the same finite index, so
\[
\Lambda=AZ^s+\mathbb Zx.
\]

Consequently, for any balanced integer vector y on our support, its unique rational coordinate vector λ=A^{-1}y satisfies
\[
\lambda\in\mathbb Z^s+\mathbb Z f.
\]
Thus every coordinate is an integer multiple of 1/d. Modulo the integer coordinate lattice there are exactly d possible fractional classes, indexed by t=0,...,d−1.

This lattice identity is obtained from the explicit congruence map, not from a heuristic assumption that the selected columns generate all relations.

## 3. Primitivity of X

Suppose y is a balanced integer submultiset of X:
\[
0\le y_i\le x_i\quad(1\le i\le s),
\]
and write λ=A^{-1}y. We first prove λ≥0 coordinatewise.

Let D_min=min_i D_i>d, and F=(d−1)/d, the largest coordinate of f. If min_i λ_i=−t<0, then at an index i minimizing λ, the row inequality y_i=D_iλ_i+λ_{i+1}≥0 gives λ_{i+1}≥D_min t. Thus the maximum coordinate of λ is at least D_min t.

At an index j maximizing λ, we have
\[
D_j\lambda_j+\lambda_{j+1}=y_j\le x_j
=D_j f_j+f_{j+1}\le F(D_j+1).
\]
Since λ_{j+1}≥−t,
\[
\max_i\lambda_i\le F(1+1/D_{min})+t/D_{min}.
\]
Combining the lower and upper bounds gives
\[
t\le\frac{F}{D_{min}-1}<\frac1d.
\]
But every coordinate of λ is an integer multiple of 1/d, so no negative coordinate can have magnitude strictly below 1/d. Contradiction. Hence λ≥0.

We now examine its d fractional classes.

- **Class t=0.** Here λ is a nonnegative integer vector. If nonzero, some λ_i≥1 and y_i≥D_i>x_i, because x_i=D_if_i+f_{i+1} and D_i>d≥2. Thus this class permits only λ=0 and y=0.
- **Class t=1.** Here λ has fractional parts f. Since it is nonnegative, λ≥f coordinatewise. If any integer part is positive, then by the corresponding positive diagonal entry of A we obtain y_i>x_i. Thus λ=f and y=x.
- **Classes 2≤t≤d−1.** The fractional parts are 1−t/d on coordinates i<s and t/d on the final coordinate. Nonnegativity implies λ is at least this fractional vector coordinatewise. The last row therefore satisfies
  \[
  y_s\ge D_s(t/d)+(1-t/d)=1+(D_s-1)t/d
  >1+(D_s-1)/d =x_s,
  \]
  contradiction. For d=2 there are no classes in this range.

Only y=0 and y=x are possible. Hence X is primitive and I(X)=1.

## 4. Exact LP value by a positive integer-valued dual

Choose the rational vector z uniquely solving
\[
A^Tz=\mathbf1.
\]
Its coordinates are strictly positive. If min_j z_j=−t≤0, the equation at that index gives z_{j−1}=1+D_jt≥1+D_min t, so the maximum coordinate is at least 1+D_min t. At a maximizing index, the equation D_i z_i+z_{i−1}=1 and z_{i−1}≥−t imply max z≤(1+t)/D_min. Combining would force
\[
D_{min}+D_{min}^2t\le1+t,
\]
impossible since D_min>1 and t≥0. Thus every z_i>0.

For any nonempty balanced integer multiset b supported on the chosen residues, write b=Aλ. By the exact lattice identity, λ∈Z^s+Zf, so the coordinate sum of λ is an integer because ∑f_i=d is integer. Then
\[
z\cdot b=z^T A\lambda=\mathbf1^T\lambda
\]
is a positive integer: positivity follows from b nonnegative, nonzero and z strictly positive. Hence z·b≥1. In particular z is feasible for the full primitive-atom configuration LP.

Each column A_j is balanced, nonnegative and has price exactly one. It is primitive, since a decomposition into two or more nonempty balanced multisets would have price at least two. The vector f is nonnegative and x=Af, so it is a legitimate configuration LP solution over these primitive columns, of value ∑f_i=d. The matching dual cost is z·x=d. Consequently L(X)=d=s−2 exactly.

Together with I(X)=1, the additive floor gap is s−3.

## 5. Sharpness and support-five example

The complementary fractional-pigeonhole theorem proves that on any target with s distinct nonzero support residues the floor gap is at most max(0,s−3). This uses a rational optimum with at most s positive columns; its fractional remainder and complement, together with a modular fractional-part counting argument, eliminate the formerly possible extremal gap s−2. The construction here attains s−3 for every s≥4. Hence the claimed minimum-support hierarchy follows.

For s=5,d=3:
\[
A=\begin{pmatrix}
5&1&0&0&0\\
0&5&1&0&0\\
0&0&5&1&0\\
0&0&0&4&1\\
1&0&0&0&4
\end{pmatrix},\quad
\det A=2001,\quad m=667.
\]
The signed residues (400,−80,16,−4,1) reduce to (400,587,16,663,1). The target counts are (4,4,4,3,2). Its exact rational cover has coefficients (2/3,2/3,2/3,2/3,1/3), total three. The theorem certifies integer optimum one, exact LP optimum three, and support size five. This settles the previously open sharpness question for gap two as part of the general hierarchy.

## Supplementary independent replay

The following standalone Python verifier uses only exact integers and fractions. It checks the explicit matrix, modulus, residue congruences, cover and positive dual for sizes s=4 through 12; for the three smallest sizes it independently enumerates every bounded integer submultiset of the target and verifies that only the empty and full multisets are balanced. The general proof above handles all sizes without enumeration.

```python
from math import prod
from itertools import product
from fractions import Fraction as F
def solve(A,b):
    n=len(A);M=[list(map(F,row))+[F(t)] for row,t in zip(A,b)]
    for j in range(n):
        i=next(i for i in range(j,n) if M[i][j])
        M[i],M[j]=M[j],M[i]
        v=M[j][j];M[j]=[u/v for u in M[j]]
        for i in range(n):
            if i==j:continue
            v=M[i][j];M[i]=[a-v*b for a,b in zip(M[i],M[j])]
    return [row[-1] for row in M]
for s in range(4,13):
    d=s-2;D=[2*d-1]*(s-2)+[d+1,d+1]
    A=[[D[i]*(i==j)+int(j==(i+1)%s) for j in range(s)] for i in range(s)]
    det=prod(D)+(-1)**(s-1)
    assert det%d==0
    m=det//d
    r=[0]*s;r[-1]=1
    for j in range(s-2,-1,-1):r[j]=-D[j+1]*r[j+1]
    r=[a%m for a in r]
    assert len(set(r))==s and 0 not in r and r[-1]==1
    assert all(sum(r[i]*A[i][j] for i in range(s))%m==0 for j in range(s))
    f=[F(d-1,d)]*(s-1)+[F(1,d)]
    x=[sum(a*b for a,b in zip(row,f)) for row in A]
    assert all(a.denominator==1 for a in x)
    x=tuple(map(int,x))
    assert x==(2*d-2,)*d+(d,2)
    assert sum(a*b for a,b in zip(r,x))%m==0
    assert sum(f)==d
    z=solve(list(zip(*A)),[1]*s)
    assert min(z)>0
    assert all(sum(z[i]*A[i][j] for i in range(s))==1 for j in range(s))
    assert sum(a*b for a,b in zip(z,x))==d
    if s<=6:
        zero=[b for b in product(*(range(a+1) for a in x))
              if sum(a*c for a,c in zip(r,b))%m==0]
        assert set(zero)=={(0,)*s,x}
    if s==5:
        assert m==667 and r==[400,587,16,663,1] and x==(4,4,4,3,2)
    print(s,m,sum(x),d,d-1)
print("sharp support hierarchy witnesses verified")
```
