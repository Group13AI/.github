# One-zero positive R8 radial quartics: the 8+28 and 10+26 balanced two-magnitude splits are impossible

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Earlier two-magnitude sign-balance and 2+34, 4+32, 6+30 exclusions](r8-positive37-one-zero-two-magnitude-sign-balance.md)

**Theorem (restricted).** Suppose an eight-dimensional radial quartic has a positive 37-term decomposition with exactly one zero coordinate of the normalized flattening defect. In the induced 36-node spherical design on `S^6`, suppose the remaining normalized defects have exactly two distinct absolute magnitudes. The respective multiplicities cannot be 8 and 28, or 10 and 26. Combining with the cited sign-balance and smaller-split exclusions, only the unordered sizes (12,24), (14,22), (16,20), and (18,18) remain in this subclass. Their existence is not asserted. General positive rank 37, signed rank, border rank, and formulas with more than two magnitudes remain open.

## 1. Reduction and Gram identity

The established one-zero reduction produces 36 unit vectors in seven real dimensions, positive weights \(\alpha_i=(35+\rho_i^2)^{-1}\) with \(\sum_i\alpha_i=1\), and signed nonzero normalized defects \(\rho_i\). For distinct nodes, their inner products \(c\) obey
\[
 (63c^2+14c-7)/2=-\rho_i\rho_j.
\]
The earlier paper shows that in a two-magnitude case, each magnitude class has equal positive and negative counts. For either split under consideration, take the larger class, of size \(2m\), and let \(t>0\) be its common squared defect. The smaller class has size \(36-2m\) and squared defect \(s>0\). Here \(m=14\) or \(m=13\). The mass equation is
\[
 \frac{2m}{35+t}+\frac{36-2m}{35+s}=1.
\]
Solving for \(s\) gives \(s=(35-(2m-1)t)/(t+35-2m)\). Since \(s>0\), necessarily \(0<t<35/(2m-1)\).

A same-sign cell of this class has \(m\) unit vectors in seven dimensions. For distinct vectors, their possible inner products are
\[
 c_+=\frac{-7+\sqrt{D}}{63},\qquad
 c_-=\frac{-7-\sqrt{D}}{63},\qquad D=490-126t.
\]
In the two cases, respectively, \(D>980/3\) and \(D>1568/5\). In both cases \(D<490\) and \(D>1225/4\). These strict bounds imply
\[
 -5/2<\lambda=-1/2-35/\sqrt D<-2.
\]
Let \(A\) be the simple undirected graph adjacency matrix on the \(m\) vectors, with edges corresponding to \(c_+\). Write \(J=\mathbf1\mathbf1^T\). The Gram matrix is
\[
 G=(1-c_-)I+(c_+-c_-)A+c_-J.
\]
It is positive semidefinite and has rank at most seven. Since \(c_+-c_->0\), dividing by that number gives the equivalent Gram matrix
\[
 H=A-\lambda I-qJ,\qquad q=\frac{-c_-}{c_+-c_-}=\frac9{20}-\frac\lambda{10}>0.
\]
In particular \(A-\lambda I=H+qJ\) is positive semidefinite of rank at most eight. Thus \(\lambda\) is a smallest eigenvalue of \(A\) of multiplicity \(r\ge m-8>0\). Any vector \(x\) in its eigenspace satisfies \(0\le x^THx=-q(\mathbf1^Tx)^2\); hence this whole eigenspace is orthogonal to \(\mathbf1\).

Because the adjacency matrix is integral, \(\lambda\) is an algebraic integer. It is nonintegral by the strict interval above, so its algebraic degree is at least two. The multiplicity bound gives degree at most \(\lfloor m/r\rfloor=2\) for both values of \(m\). Write its monic irreducible quadratic as
\[
 f(X)=X^2-uX+v,\qquad u,v\in\mathbb Z,
\]
and let \(\mu\ne\lambda\) be the other root, also an eigenvalue of multiplicity \(r\).

The eigenspace of \(\mu\) is likewise orthogonal to \(\mathbf1\). To see this without an assumption about a preferred eigenbasis, use the rational invariant subspace spanned by \(\mathbf1,A\mathbf1,\dots,A^{m-1}\mathbf1\). Its vectors are all orthogonal to the \(\lambda\)-eigenspace. The characteristic polynomial of the restriction, calculated in a rational basis, therefore has no root \(\lambda\); by irreducibility of \(f\), it has no root \(\mu\). Symmetry and invariance imply that the whole \(\mu\)-eigenspace is orthogonal to this subspace, in particular to \(\mathbf1\).

Consequently \(2r<m\). The orthogonal complement \(V\) of both eigenspaces is invariant, contains \(\mathbf1\), and has dimension \(d=m-2r\). Its characteristic polynomial \(P(X)=\chi_A(X)/f(X)^r\) is monic integral (division by a monic integer polynomial). Its eigenvalues do not include \(\lambda\). Put
\[
 M=\mathbf1^TA\mathbf1=\operatorname{tr}(A^2)=2|E(A)|,\qquad
 Q=\mathbf1^TA^2\mathbf1=\sum_i(\deg i)^2.
\]
In particular \(M\) is even.

When \(m-r=8\), the rank of \(A-\lambda I\) is eight. The Gram rank constraint forces the subtraction of \(qJ\) to drop rank by exactly one. Applying the determinant lemma on the orthogonal complement of the \(\lambda\)-eigenspace, where \(A-\lambda I\) is invertible, yields the necessary rank-drop identity
\[
 q\,\mathbf1^T(A|_V-\lambda I)^{-1}\mathbf1=1.
\]
There is no invertibility issue in this expression because \(V\) contains no \(\lambda\)-eigenvectors and \(\mathbf1\in V\).

## 2. Excluding 8+28

Here \(m=14\), so \(r=6\) (the lower bound is six and \(2r<14\)). The residual subspace has dimension two; since the full trace is zero, its characteristic polynomial is
\[
 P(X)=X^2+6uX+w,
\]
where \(w\) is an integer. Cayley–Hamilton on \(V\) gives
\[
 (A|_V-\lambda I)^{-1}
 =-\bigl(A|_V+(\lambda+6u)I\bigr)/P(\lambda).
\]
Inserting this into the rank-drop identity produces
\[
 P(\lambda)+q(M+14\lambda+84u)=0.
\]
Using \(\lambda^2=u\lambda-v\) and \(q=(9-2\lambda)/20\), the coefficient of \(\lambda\) in this equality is \((63-M-28u)/10\). Because \(\lambda\) is irrational and both coefficient and constant term are rational, its coefficient must vanish. Hence \(M=63-28u\), which is odd. This contradicts that \(M\) is twice the number of edges. Thus the 8+28 split is impossible.

## 3. Excluding 10+26

Here \(m=13\) and \(r\in\{5,6\}\). We first give the exact finite bounds for the quadratic coefficients. The trace of squares of all eigenvalues is \(M\le13\cdot12=156\). Since the remaining \(d=13-2r\) eigenvalues have sum \(-ru\), Cauchy–Schwarz implies
\[
 d r(u^2-2v)+r^2u^2\le156d.
\]
Also \(r^2u^2\le156d\), and \(2r|v|\le156\) from \(2|\lambda\mu|\le\lambda^2+\mu^2\). These furnish integer finite search ranges. Since \(\lambda\) is the smaller root, its exact interval is checked by strict integer square comparisons:
\[
 D_f=u^2-4v>0,\ D_f\text{ nonsquare},\quad
 u+5>0,\ (u+5)^2>D_f,\quad
 u+4\le0\ \text{or}\ (u+4)^2<D_f.
\]
These conditions are conservative and exhaust every possible minimal polynomial. The exact lists of \((u,v)\) are:

- \(r=5\): \((-2,-1),(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7),(2,-10),(2,-9)\).
- \(r=6\): \((-1,-3),(0,-6),(0,-5),(1,-8),(1,-7)\).

### Multiplicity six

The residual space is one-dimensional and contains \(\mathbf1\); hence the graph is regular with integer degree \(c=-6u\), by trace zero. The trace-square equality requires
\[
 6(u^2-2v)+c^2=13c,\qquad 0\le c\le12.
\]
The listed possibilities leave only \((u,v,c)=(-1,-3,6)\).

For this candidate the row-sum eigenvalue of \(H\) is
\[
 c-\lambda-13q=\frac3{20}+\frac3{10}\lambda<0,
\]
contradicting positive semidefiniteness.

### Multiplicity five

The residual characteristic polynomial is now
\[
 P(X)=X^3+5uX^2+wX+k,\qquad w,k\in\mathbb Z.
\]
The trace-square and nonnegative residual trace-square conditions give
\[
 M=30u^2-10v-2w,\qquad M\ge5(u^2-2v).
\]
On \(V\), Cayley–Hamilton and polynomial division give
\[
 (A|_V-\lambda I)^{-1}
 =-\frac{A|_V^2+(\lambda+5u)A|_V+(\lambda^2+5u\lambda+w)I}{P(\lambda)}.
\]
The rank-drop identity therefore requires
\[
 P(\lambda)+q[Q+(\lambda+5u)M+13(\lambda^2+5u\lambda+w)]=0.
\]
Set \(B=M+78u\) and \(C=Q+5uM+13(w-v)\). Reduction in the quadratic field gives two integer equations:
\[
 20(6u^2-v+w)+(9-2u)B-2C=0,\qquad
 20(k-6uv)+9C+2Bv=0.
\]
Every graph also satisfies \(Q\equiv M\pmod2\), \(13Q\ge M^2\) by Cauchy–Schwarz and \(Q\le12M\) from the degree bound.

For each of the eight above minimal polynomials, enumerate every even \(M\in[0,156]\) satisfying the nonnegative residual-square condition. The trace equation fixes \(w\); the first integer equation fixes \(C\) and hence \(Q\); the second fixes \(k\). Nonintegral values and failed degree conditions are rejected. Exact calculation leaves only
\[
 (u,v,M,Q,w,k)=(-2,-1,116,1116,7,-19),\quad
 (-1,-3,78,468,-9,18).
\]
The accompanying exact code obtains this list twice, once by solving the displayed equations and once independently by enumerating \(Q\) and reducing the rank-drop polynomial in the quadratic quotient ring.

In the first remaining candidate, Newton identities give the cubic trace
\[
 \operatorname{tr}(A^3)=-120u^3-15uv+15uw-3k=777.
\]
This violates divisibility by six: every length-three closed walk in a simple undirected graph is an oriented triangle with a specified starting vertex, giving six walks per triangle.

In the second candidate, \(13Q=M^2\) forces equality in Cauchy–Schwarz, so every degree equals \(M/13=6\). The same negative Gram row eigenvalue obtained in the multiplicity-six case contradicts positive semidefiniteness. This completes the proof.

## 4. Exact replay

The following Python verifier performs integer-only arithmetic. It checks the finite list in the multiplicity-five and multiplicity-six branches with two independent calculations of the rank-drop condition. The fourteen-node exclusion is algebraic and requires no enumeration.

```python
#!/usr/bin/env python3
"""Exact census for the 13-node cell in the one-zero, two-level R8 branch.
Uses integer arithmetic only. It filters necessary conditions, not graph existence.
The 14-node obstruction is algebraic (see accompanying paper).
"""
from math import isqrt

n=13
T=n*(n-1)

def quadratic_pairs(r):
    """Necessary monic quadratic X²-uX+v for the smallest eigenvalue."""
    d=n-2*r
    found=[]
    # Cauchy gives r²u² <= d*T, and 2r|v| <= T.
    U=isqrt(d*T)//r
    V=T//(2*r)
    for u in range(-U,U+1):
        for v in range(-V,V+1):
            D=u*u-4*v
            if D<=0 or isqrt(D)**2==D:
                continue
            # lambda=(u-sqrt(D))/2 strictly between -5/2 and -2.
            if not (u+5>0 and (u+5)**2>D):
                continue
            if not (u+4<=0 or (u+4)**2<D):
                continue
            # The remaining d eigenvalues sum to -ru.
            if d*r*(u*u-2*v)+r*r*u*u>d*T:
                continue
            found.append((u,v))
    return found

def rank5_direct():
    out=[]
    for u,v in quadratic_pairs(5):
        for M in range(0,T+1,2):
            # Residual sum of squares nonnegative.
            if M<5*(u*u-2*v):
                continue
            w=(30*u*u-10*v-M)//2
            B=M+78*u
            C2=20*(6*u*u-v+w)+(9-2*u)*B
            if C2%2:
                continue
            C=C2//2
            Q=C-5*u*M-13*(w-v)
            # Q=sum(degrees²), 0<=each degree<=12; Q ≡ M mod 2.
            if Q%2!=M%2 or n*Q<M*M or Q>12*M:
                continue
            K=120*u*v-9*C-2*B*v
            if K%20:
                continue
            k=K//20
            out.append((u,v,M,Q,w,k))
    return out

def rank5_independent():
    """Enumerate degrees and reduce the residual rank-drop polynomial
    in Z[X]/(X²-uX+v), without solving the published coefficient equations."""
    out=[]
    for u,v in quadratic_pairs(5):
        def mul(a,b):
            # coefficient pairs (constant, linear)
            return (a[0]*b[0]-v*a[1]*b[1],
                    a[0]*b[1]+a[1]*b[0]+u*a[1]*b[1])
        x=(0,1)
        x2=mul(x,x);x3=mul(x2,x)
        for M in range(5*(u*u-2*v),T+1):
            if M%2:
                continue
            # trace A²=M -> residual coefficient uniquely fixed.
            w=(30*u*u-10*v-M)//2
            p0=x3[0]+5*u*x2[0]+w*x[0]
            p1=x3[1]+5*u*x2[1]+w*x[1]
            # Q bounded by Cauchy and maximum degree.
            for Q in range((M*M+n-1)//n,12*M+1):
                if Q%2!=M%2:
                    continue
                h0=Q+5*u*M+13*(x2[0]+5*u*x[0]+w)
                h1=M+13*(x2[1]+5*u*x[1])
                g0,g1=mul((9,-2),(h0,h1))
                if 20*p1+g1:
                    continue
                K=-20*p0-g0
                if K%20==0:
                    out.append((u,v,M,Q,w,K//20))
    return out

q5=quadratic_pairs(5)
q6=quadratic_pairs(6)
assert q5==[(-2,-1),(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7),(2,-10),(2,-9)]
assert q6==[(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7)]
r5=rank5_direct()
assert r5==rank5_independent()==[(-2,-1,116,1116,7,-19),(-1,-3,78,468,-9,18)]
r6=[]
for u,v in q6:
    c=-6*u
    if 0<=c<=12 and 6*(u*u-2*v)+c*c==n*c:
        r6.append((u,v,c))
assert r6==[(-1,-3,6)]
print('r=5 candidate minimal polynomial coefficients:',q5)
print('r=6 candidate minimal polynomial coefficients:',q6)
print('r=5 after trace and degree conditions:',r5)
print('r=6 regular candidates:',r6)

# Final rejection logic.
u,v,M,Q,w,k=r5[0]
trace3=-120*u**3-15*u*v+15*u*w-3*k
assert trace3==777 and trace3%6!=0
u,v,M,Q,w,k=r5[1]
assert n*Q==M*M and M//n==6
# For this candidate and the r=6 regular candidate, scaled G·1=(6-lambda-13q)1,
# with q=(9-2lambda)/20. Hence row eigenvalue (3+6lambda)/20<0 because lambda<-2.
assert 3+6*(-2)<0
print('first r=5 candidate fails trace3: 777 is not divisible by six')
print('second r=5 and sole r=6 candidates force degree six; scaled Gram row eigenvalue <0')
print('surviving necessary patterns: 0')
```

Expected final output: `surviving necessary patterns: 0`.

These arguments establish only the two specified new balanced split exclusions in the one-zero, two-magnitude branch. The four smaller-balanced classes listed in the theorem are not settled, and no broad rank, exponent, or priority claim is made.
