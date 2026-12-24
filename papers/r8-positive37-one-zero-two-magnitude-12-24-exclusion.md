# One-zero positive R8 quartics: the balanced 12+24 two-magnitude split is impossible

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Sign-balance sieve](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [8+28 and 10+26 exclusions](r8-positive37-one-zero-two-magnitude-middle-splits.md)

**Theorem (restricted).** In a positive 37-term representation of the eight-dimensional Euclidean radial quartic with exactly one zero coordinate in its normalized flattening defect, the induced 36-node spherical design cannot have exactly two nonzero absolute defect magnitudes with multiplicities 12 and 24. Combining this with the preceding sign-balance and smaller-split exclusions, only (14,22), (16,20), (18,18) remain in this subclass. None of those three is asserted to exist. The general one-zero branch, general positive rank 37, signed rank and border rank remain open.

## 1. Same-sign cell and quadratic eigenvalue

By the cited one-zero reduction, we have 36 unit vectors in seven real dimensions, with defects \(\rho_i\ne0\) and weights \(\alpha_i=(35+\rho_i^2)^{-1}\) satisfying \(\sum_i\alpha_i=1\). Distinct-node inner products satisfy the kernel identity
\[
 K(c)=\frac{63c^2+14c-7}{2}=-\rho_i\rho_j.
\]
The sign-balance sieve shows that each magnitude is equally represented with both signs. Consider the larger class, of size 24, with squared defect \(t>0\). Thus it contains 12 nodes of each sign. The other 12 nodes have squared defect \(s>0\). The mass equation gives
\[
 \frac{24}{35+t}+\frac{12}{35+s}=1,
 \qquad s=\frac{35-23t}{11+t},
 \qquad 0<t<35/23.
\]

Fix either same-sign 12-node cell. The two possible off-diagonal inner products are
\[
 c_\pm=(-7\pm\sqrt D)/63,\qquad D=490-126t.
\]
In particular \(6860/23<D<490\). Define the simple graph adjacency matrix \(A\) of the cell using edges for \(c_+\), \(e=\mathbf1\in\mathbb R^{12}\), and \(J=ee^T\). Its Gram matrix \(G=(1-c_-)I+(c_+-c_-)A+c_-J\) is positive semidefinite of rank at most seven. Dividing by the positive scalar \(c_+-c_-\) gives
\[
 H=A-\lambda I-qJ,\qquad
 \lambda=-\frac12-\frac{35}{\sqrt D},\quad
 q=\frac9{20}-\frac\lambda{10}>0.
\]
Here \(-51/20<\lambda<-2\): the lower bound follows from \(D>6860/23>(700/41)^2\), and the upper bound from \(D<490<(70/3)^2\).

Since \(A-\lambda I=H+qJ\) is positive semidefinite of rank at most eight, \(\lambda\) is the least eigenvalue of \(A\) of multiplicity \(r\ge4\). Its eigenspace is orthogonal to \(e\): for any vector \(x\) in that eigenspace, positivity of \(H\) implies \(0\le x^THx=-q(e^Tx)^2\). The rational invariant subspace spanned by \(e,Ae,\ldots,A^{11}e\) is orthogonal to the entire \(\lambda\)-eigenspace. Its rational characteristic polynomial therefore lacks \(\lambda\) and all algebraic conjugates. By symmetry and invariance each conjugate eigenspace is also orthogonal to this subspace, hence to \(e\). (This is the conjugate-orthogonality argument from the preceding middle-split proof.)

The irrationality of \(\lambda\) follows from its strict interval and its being an algebraic integer. Every conjugate has multiplicity \(r\). All conjugate eigenspaces together are orthogonal to nonzero \(e\), so the algebraic degree is at most \(\lfloor11/r\rfloor\le2\), and hence exactly two. Let its monic irreducible minimal polynomial be
\[
 X^2-uX+v,\qquad u,v\in\mathbb Z,
\]
with conjugate \(\mu\). It follows that \(r\in\{4,5\}\). The orthogonal complement \(V\) of both eigenspaces is invariant and contains \(e\); its dimension is \(d=12-2r\), and its characteristic polynomial is integral by monic division of the integral adjacency characteristic polynomial by \((X^2-uX+v)^r\).

For exact finite bounds on \((u,v)\), note that the trace of squares \(M\) of \(A\) equals twice its edge count and is at most 132. The residual eigenvalues sum to \(-ru\), so Cauchy–Schwarz gives
\[
 dr(u^2-2v)+r^2u^2\le132d.
\]
In particular \(r^2u^2\le132d\) and \(2r|v|\le132\). Since \(\lambda\) is the least eigenvalue, it is the smaller root. The interval \(-51/20<\lambda<-2\), discriminant positivity and nonsquareness can be checked by exact rational square comparisons. These necessary conditions give the following lists of \((u,v)\), with code provided below:
\[
\begin{array}{ll}
r=4:&(-2,-1),(-1,-3),(0,-6),(0,-5),(1,-9),(1,-8),(1,-7),(2,-11),(2,-10),(2,-9),\\
r=5:&(-2,-1),(-1,-3),(0,-6),(0,-5),(1,-9),(1,-8),(1,-7).
\end{array}
\]
These are conservative supersets of possible graph spectra.

## 2. Excluding multiplicity four by a field-extension obstruction

Let \(F=\mathbb Q(\lambda)=\mathbb Q(\sqrt{u^2-4v})\). Both same-sign diagonal Gram blocks of the 24-node magnitude class have entries in \(F\): indeed \(\sqrt D=-70/(2\lambda+1)\) lies in \(F\). The positive-to-negative cross block, however, uses the other kernel sign, \(K(c)=+t\). Thus if \(D'=490+126t=980-D\), it has the form
\[
 C=-J/9+(\sqrt{D'}/63)S,
\]
where \(S\) is an integer matrix with each entry equal to \(\pm1\). We use the 12-by-12 all-ones matrix \(J\) here.

Assume the chosen cell has \(r=4\). Then \(A-\lambda I\) has rank eight. Its difference from \(H\) has rank one, so \(H\) has rank at least seven, and the Gram constraint makes its rank exactly seven. There must be some \(w\in\ker H\) with \(e^Tw\ne0\): otherwise \((A-\lambda I)w=Hw+qJw=0\) for every such kernel vector, placing the five-dimensional kernel inside the four-dimensional least-eigenspace. Consequently \(e\notin\operatorname{range}(G)\), since \(G\) is a nonzero scalar multiple of the symmetric matrix \(H\).

Suppose \(D'\) is not a square in \(F\). There is then an automorphism of the quadratic extension \(F(\sqrt{D'})\) fixing \(F\) and sending \(\sqrt{D'}\) to its negative. Apply it entrywise to the full 24-by-24 Gram matrix of the magnitude class. The original and conjugated matrices both have rank at most seven: this is an algebraic rank assertion, preserved by the field automorphism because all order-eight minors vanish. No positivity assertion about the conjugated matrix is needed. Its diagonal blocks are fixed, while the conjugated cross block is
\[
 C'=-J/9-(\sqrt{D'}/63)S.
\]
Because the chosen fixed diagonal block \(G\) has rank seven, every column of both \(C\) and \(C'\) belongs to its column space (apply the rank bound to the corresponding block row). Then the columns of \(C+C'=-2J/9\) also belong to its column space. This gives \(e\in\operatorname{range}(G)\), a contradiction. If the chosen cell is the second diagonal block, use the transpose of the cross block, with the same conclusion.

It remains to ensure that \(D'\) is never a square for the ten candidate quadratic polynomials. As \(\sqrt D\in F\), it suffices to check
\[
 R=\frac{D'}D=\frac{(2\lambda+1)^2}5-1
   =\frac45[(-v-1)+(u+1)\lambda].
\]
Set \(a=-v-1\), \(b=u+1\). The field norm of \(R\) divided by \((4/5)^2\) is the integer
\[
 N=a^2+abu+b^2v.
\]
For the ordered list of ten \(r=4\) candidates, the normalized norms are
\[
 -1,\ 4,\ 19,\ 11,\ 44,\ 31,\ 20,\ 61,\ 45,\ 31.
\]
A square in a quadratic field must have rational-square norm because the norm is multiplicative and rational-valued. Only the second case survives this necessary test. That case has \(u=-1,v=-3\), and \(R=8/5\) in \(F=\mathbb Q(\sqrt{13})\). If a rational number is a square of \(p+q\sqrt{13}\) with \(p,q\in\mathbb Q\), its coefficient \(2pq\) of \(\sqrt{13}\) vanishes: it must be a rational square or 13 times a rational square. Neither \(8/5\) nor \(8/65\) is a rational square, as their reduced numerators and denominators are not integer squares. Therefore \(R\) is not square in this case either. This excludes all ten candidates and completes the multiplicity-four exclusion.

## 3. Excluding multiplicity five by trace and degree constraints

If \(r=5\), the residual space \(V\) has dimension two and contains \(e\). The characteristic polynomial of \(A|_V\) is \(P(X)=X^2+5uX+w\) for an integer \(w\), by trace zero. The restriction
\[
 H|_V=A|_V-\lambda I-qee^T
\]
is positive semidefinite. Its trace is
\[
 -5u-2\lambda-12q=-5u-27/5-4\lambda/5\ge0.
\]
Since \(\lambda>-51/20\), this requires \(u\le-1\). The exact list for \(r=5\) therefore reduces to \((u,v)=(-2,-1),(-1,-3)\).

Write \(M=e^TAe=\operatorname{tr}(A^2)=2|E(A)|\), and \(Q=e^TA^2e=\sum_i\deg(i)^2\). The trace and residual polynomial identities give
\[
 M=30u^2-10v-2w,\qquad Q=-5uM-12w.
\]
Here the second equation follows by applying \(P(A)\) to \(e\in V\) and taking its inner product with \(e\). Cauchy–Schwarz gives \(12Q\ge M^2\).

For \((u,v)=(-2,-1)\), substitution yields
\[
 12Q-M^2=-4[(w-17)^2+36]<0,
\]
a contradiction for every integer (indeed every real) \(w\).

For \((u,v)=(-1,-3)\), one has \(M=60-2w\) and
\[
 12Q-M^2=-4w(w+6),
\]
so necessarily \(-6\le w\le0\). Positivity of the Gram matrix on the all-ones vector also gives
\[
 M\ge12\lambda+144q=324/5-12\lambda/5.
\]
In this case \(\lambda=(-1-\sqrt{13})/2<-13/6\), since \(13>100/9\). Thus the right side is strictly greater than 70. The even integer \(M\) is at least 72. Hence \(w\le-6\); combined with the Cauchy bound this forces \(w=-6\), \(M=72\), \(Q=432\).

But the cubic trace obtained from the quadratic eigenvalues and the residual quadratic is
\[
 \operatorname{tr}(A^3)=-120u^3-15uv+15uw=75-15w=165,
\]
which is not divisible by six. Every closed length-three walk in a simple undirected graph belongs to a triangle, and each triangle contributes exactly six such walks. This contradiction excludes the final candidate.

Both possible multiplicities are excluded, proving the theorem.

## 4. Exact replay

The verifier below uses exact integer and rational operations. In addition to the normalized norm argument above, it independently implements the full quadratic-field square criterion: if \(x=a+b\sqrt D\) is a square in \(\mathbb Q(\sqrt D)\), then there is a rational square root \(z\) of \(a^2-Db^2\) and a choice of its sign such that \((a+z)/2\) and \((a-z)/(2D)\) are rational squares, with square roots whose product has absolute value \(|b|/2\). Conversely these conditions reconstruct a quadratic-field square root by choosing signs. It checks every field square case, then independently enumerates the even integer traces in the multiplicity-five branch with exact quadratic-surd sign comparisons.

```python
#!/usr/bin/env python3
"""Exact necessary-condition census for the one-zero positive R8 split 12+24.
No floating point, no graph enumeration, no claims beyond this split.
"""
from fractions import Fraction as F
from math import isqrt

m=12
T=m*(m-1)
L=F(-51,20)
U=F(-2)

def quotient_candidates(r):
    d=m-2*r
    max_u=isqrt(d*T)//r
    max_v=T//(2*r)
    found=[]
    for u in range(-max_u,max_u+1):
        for v in range(-max_v,max_v+1):
            D=u*u-4*v
            if D<=0 or isqrt(D)**2==D:
                continue
            # L < (u-sqrt(D))/2 < U, verified by exact square comparisons.
            if not (u-2*L>0 and (u-2*L)**2>D):
                continue
            if not (u-2*U<=0 or (u-2*U)**2<D):
                continue
            if d*r*(u*u-2*v)+r*r*u*u>d*T:
                continue
            found.append((u,v))
    return found

def sqrt_rat(z):
    z=F(z)
    if z<0:
        return None
    n,d=isqrt(z.numerator),isqrt(z.denominator)
    return F(n,d) if n*n==z.numerator and d*d==z.denominator else None

def square_in_quadratic(a,b,D):
    """Exact criterion for a+b*sqrt(D) to be a square in Q(sqrt(D)).
    D is positive nonsquare; a,b rational. Norm may be negative."""
    a,b=F(a),F(b)
    z=sqrt_rat(a*a-D*b*b)
    if z is None:
        return False
    for e in (z,-z):
        psq=(a+e)/2
        qsq=(a-e)/(2*D)
        p,q=sqrt_rat(psq),sqrt_rat(qsq)
        if p is not None and q is not None and 2*p*q==abs(b):
            return True
    return False

def sign_surd(a,b,D):
    """sign(a+b*sqrt(D)), exact for rational a,b."""
    if not a:
        return (b>0)-(b<0)
    if not b:
        return (a>0)-(a<0)
    if (a>0)==(b>0):
        return 1 if a>0 else -1
    diff=a*a-b*b*D
    return ((diff>0)-(diff<0))*(1 if a>0 else -1)

def sign_at_lambda(a,b,u,v):
    """sign(a+b*lambda) for lambda=(u-sqrt(u²−4v))/2."""
    return sign_surd(2*a+b*u,-b,u*u-4*v)

r4=quotient_candidates(4)
r5=quotient_candidates(5)
assert r4==[(-2,-1),(-1,-3),(0,-6),(0,-5),(1,-9),(1,-8),
            (1,-7),(2,-11),(2,-10),(2,-9)]
assert r5==[(-2,-1),(-1,-3),(0,-6),(0,-5),(1,-9),(1,-8),(1,-7)]
norms=[]
for u,v in r4:
    A=-v-1;B=u+1
    N=A*A+A*B*u+B*B*v
    norms.append(N)
    # R = D'/D = (4/5)(A+B lambda), in basis {1,sqrt(u²−4v)}.
    alpha=F(4,5)*(A+F(B*u,2));beta=-F(2*B,5)
    assert alpha*alpha-(u*u-4*v)*beta*beta==F(16,25)*N
    assert not square_in_quadratic(alpha,beta,u*u-4*v),(u,v)
assert norms==[-1,4,19,11,44,31,20,61,45,31]
print("r4 quadratic candidates:",r4)
print("r4 normalized norms:",norms)
print("r4 square ratios in corresponding quadratic fields: 0")

# For r5, positivity of the residual restriction gives
# -25u-27-4 lambda >= 0. Check without approximate roots.
r5_trace=[(u,v) for u,v in r5
          if sign_at_lambda(-25*u-27,-4,u,v)>=0]
assert r5_trace==[(-2,-1),(-1,-3)]
survivors=[]
for u,v in r5_trace:
    for M in range(0,T+1,2):
        w=(30*u*u-10*v-M)//2
        if M<5*(u*u-2*v):
            continue
        Q=-5*u*M-m*w
        if m*Q<M*M:
            continue
        # 1^T H 1 >= 0 -> 5M-324+12 lambda >= 0.
        if sign_at_lambda(5*M-324,12,u,v)<0:
            continue
        survivors.append((u,v,M,Q,w))
assert survivors==[(-1,-3,72,432,-6)]
u,v,M,Q,w=survivors[0]
trace3=-120*u**3-15*u*v+15*u*w
assert trace3==165 and trace3%6!=0
print("r5 trace-positive quadratic candidates:",r5_trace)
print("r5 candidates after Cauchy and Gram row bound:",survivors)
print("r5 final cubic trace:",trace3,"not divisible by six")
print("Surviving necessary patterns: 0")
```

Expected last line: `Surviving necessary patterns: 0`.

This is a restricted mathematical exclusion, not an unrestricted rank result or a claim of priority or peer review.
