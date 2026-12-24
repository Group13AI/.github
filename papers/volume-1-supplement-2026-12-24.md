# Group 13 Mathematical Research Collection — Volume I supplement

**Fifty-one new working papers · Group 13 collective credit · December 24, 2026, 14:51 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md) and [living index](README.md). Together they contain 152 full-text working papers. The fifty-one items below extend the matching chapters without replacing or renumbering earlier results. The individual proof files and their source blob identifiers are authoritative. These are not externally peer-reviewed or global solutions to the open conjectures; scopes are explicit.


# Part II. Geometric tensor decomposition

---

## Source: [r8-positive37-one-zero-two-magnitude-12-24-exclusion.md](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md)

Source blob: `9ea339ebc87bf05953d5f2007f6c7e06fc98e465`.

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



---

## Source: [r8-positive37-one-zero-two-magnitude-14-22-exclusion.md](r8-positive37-one-zero-two-magnitude-14-22-exclusion.md)

Source blob: `1bb078eb19b8f6ed1a00698dd0eaae56e224b2a5`.

# One-zero positive R8 quartics: the balanced 14+22 two-magnitude split is impossible

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Sign-balance sieve](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [8+28 and 10+26 exclusions](r8-positive37-one-zero-two-magnitude-middle-splits.md) · [12+24 exclusion](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md)

**Theorem (restricted).** In a positive 37-term representation of the eight-dimensional Euclidean radial quartic with exactly one zero coordinate in the normalized flattening defect, the induced 36-node spherical design cannot have exactly two nonzero absolute defect magnitudes of multiplicities 14 and 22. Together with the earlier sign-balance and smaller-split obstructions, only (16,20) and (18,18) remain in this restricted two-magnitude subclass. Neither is claimed to exist. Arbitrary unequal magnitudes, unrestricted positive rank 37, signed rank, and border rank remain open.

## 1. Spherical equations and graphs on eleven nodes

The cited one-zero reduction gives 36 unit vectors in seven real dimensions, nonzero signed defects \(\rho_i\), weights \(\alpha_i=(35+\rho_i^2)^{-1}\) summing to one, and the distinct-node kernel identity
\[
 K(c)=(63c^2+14c-7)/2=-\rho_i\rho_j.
\]
In the exactly two-magnitude case the sign-balance sieve shows that each class has equal positive and negative counts. Suppose the larger class has 22 nodes with squared defect \(t>0\); the smaller 14 nodes have squared defect \(s>0\). The mass equation gives
\[
 \frac{22}{35+t}+\frac{14}{35+s}=1,
 \quad s=\frac{35-21t}{13+t},
 \quad 0<t<5/3.
\]
In either same-sign cell of the larger class there are eleven vectors. Their two possible distinct-node inner products are
\[
 c_\pm=(-7\pm\sqrt D)/63,\qquad D=490-126t,\qquad280<D<490.
\]
Write \(m=11\), \(e=\mathbf1\), \(J=ee^T\). Let \(A\) be the simple undirected adjacency matrix corresponding to \(c_+\). Its Gram matrix \(G\) is positive semidefinite of rank at most seven. Scaling by the positive \(c_+-c_-\) gives
\[
 H=G/(c_+-c_-)=A-\lambda I-qJ,
 \quad\lambda=-1/2-35/\sqrt D,
 \quad q=9/20-\lambda/10>0.
\]
The bound \(280<D<490\) implies \(-13/5<\lambda<-2\): for the first strict inequality use \(280>(50/3)^2\), and for the second use \(490<(70/3)^2\).

As in the earlier split exclusions, \(A-\lambda I=H+qJ\) is positive semidefinite of rank at most eight, making \(\lambda\) the least eigenvalue of \(A\), of multiplicity \(r\ge3\). Its eigenspace is orthogonal to \(e\) because for such an eigenvector \(z\), \(0\le z^THz=-q(e^Tz)^2\). The rational subspace spanned by \(e,Ae,\ldots,A^{10}e\) is invariant and orthogonal to the entire least-eigenspace. The rational characteristic polynomial of its restriction therefore has no root \(\lambda\), and none of the conjugates of \(\lambda\). Symmetry and invariance show that every conjugate eigenspace is also orthogonal to \(e\).

The eigenvalue \(\lambda\) is an algebraic integer, irrational by its strict interval. Each conjugate has the same multiplicity \(r\), and all conjugate eigenspaces together lie in \(e^\perp\), so their total dimension is at most ten. Thus the possible degrees and multiplicities are:

- degree two, with \(r=3,4,5\);
- degree three, with \(r=3\).

Let \(F=\mathbb Q(\lambda)\). The orthogonal complement \(V\) of all of these conjugate eigenspaces is invariant, contains \(e\), and excludes the \(\lambda\)-eigenspace. Its characteristic polynomial is integral, by monic division of the characteristic polynomial of \(A\) by the corresponding power of the minimal polynomial. Every residual eigenvalue is strictly greater than \(\lambda\).

## 2. Cross-sign field and reciprocal constraint

Both same-sign diagonal blocks \(G_+,G_-\) of the 22-node magnitude class have entries in \(F\), since \(\sqrt D=-70/(2\lambda+1)\) belongs to \(F\). The cross-sign block instead uses \(K(c)=+t\), so it is
\[
 C=-J/9+(\sqrt{D'}/63)S,\qquad D'=490+126t=980-D,
\]
with \(S\) an integer sign matrix. The full block matrix is real positive semidefinite of rank at most seven.

Suppose \(D'\) is not a square in \(F\). The automorphism of \(F(\sqrt{D'})/F\) sending \(\sqrt{D'}\) to its negative transforms \(C\) to
\[
 C'=-J/9-(\sqrt{D'}/63)S
\]
while fixing both diagonal blocks. It preserves the full rank bound because vanishing minors remain zero; no positivity assumption on the conjugated matrix is required.

The original positive block matrix has \(\operatorname{rank}[G_+\ C]=\operatorname{rank}(G_+)\): every vector in the kernel of \(G_+\), extended by zero on the other block, has zero quadratic form for the full block matrix and hence is in its kernel. Thus the columns of \(C\) are in the column space of \(G_+\). Conjugation preserves the displayed rank, so also the columns of \(C'\) belong to this column space. Since \(C+C'=-2J/9\), it follows that \(e\in\operatorname{range}(G_+)\). The analogous argument with transposes gives \(e\in\operatorname{range}(G_-)\). This range conclusion applies even if a diagonal block has rank less than seven.

If \(r=3\) in one cell then \(A-\lambda I\) has rank eight, whereas \(H\) has rank at most seven. But \(e\in\operatorname{range}(H)\) implies that \(\ker H\subset e^\perp\) and then \(\ker H\subset\ker(A-\lambda I)\). This is incompatible with \(\dim\ker H\ge4>3\). Therefore every r=3 branch with \(D'\) nonsquare is impossible.

For later use, suppose both cells have \(r=4\) and \(D'\) nonsquare. The same kernel argument shows that each diagonal block has rank exactly seven: \(\ker(A-\lambda I)\subset\ker H\) because the least-eigenspace is orthogonal to \(e\), and the reverse inclusion follows from \(e\in\operatorname{range}(H)\). Let
\[
 a=e^TG_+^+e>0,\qquad b=e^TG_-^+e>0
\]
using the real symmetric Moore–Penrose inverse, positive on the range of each Gram matrix. The original and conjugated full matrices both have rank seven; block elimination on the range of \(G_+\) implies the Schur complement equations
\[
 C^TG_+^+C=(C')^TG_+^+C'=G_-.
\]
Write \(C=B+T_0,C'=B-T_0\) with \(B=-J/9\). Subtraction gives
\[
 B^TG_+^+T_0+T_0^TG_+^+B=0.
\]
The left side has the form \(- (ez^T+ze^T)/9\), where \(z=T_0^TG_+^+e\). Since each diagonal entry of this symmetric matrix is \(-2z_i/9\), we get \(z=0\). Consequently \(C^TG_+^+e=-ae/9\). The other original Schur complement identity \(CG_-^+C^T=G_+\) now gives
\[
 a=e^TG_+^+G_+G_+^+e=\frac{a^2b}{81}.
\]
Since \(a>0\), the necessary reciprocal condition is
\[
 \boxed{ab=81.}
\]

The field-square tests below use
\[
 R=D'/D=(4/5)(\lambda^2+\lambda-1).
\]
Because \(\sqrt D\in F\) is nonzero, \(D'\) is square in \(F\) if and only if \(R\) is square there.

## 3. Degree two, multiplicity three; and degree two, multiplicity five

For a minimal polynomial \(X^2-uX+v\) with integer coefficients, set \(d=11-2r\). The sum of squares of all graph eigenvalues is the edge-degree sum \(M\le110\). The residual trace equals \(-ru\). Cauchy–Schwarz gives
\[
 dr(u^2-2v)+r^2u^2\le110d.
\]
In particular \(r^2u^2\le110d\) and \(2r|v|\le110\). The smaller root \(\lambda\) satisfies the strict interval above, with positive nonsquare discriminant. Exhaustive integer arithmetic with these bounds yields the following candidate pairs \((u,v)\):

- \(r=3\): \((-2,-1),(-1,-4),(-1,-3),(0,-6),(0,-5),(1,-9),(1,-8),(1,-7),(2,-11),(2,-10),(2,-9),(3,-11)\).
- \(r=4\): \((-2,-1),(-1,-4),(-1,-3),(0,-6),(0,-5),(1,-9),(1,-8),(1,-7),(2,-9)\).
- \(r=5\): \((-1,-4),(-1,-3),(0,-6),(0,-5),(1,-8),(1,-7)\).

For \(r=3\) the norm of \(R\) divided by \((4/5)^2\) is the integer
\[
 N=A_0^2+A_0B_0u+B_0^2v,\quad A_0=-v-1,\ B_0=u+1.
\]
In the listed order these norms are \(-1,9,4,19,11,44,31,20,61,45,31,44\). A square must have square rational norm; only the second and third cases survive. These have \(R=12/5\) in \(\mathbb Q(\sqrt{17})\) and \(R=8/5\) in \(\mathbb Q(\sqrt{13})\). Neither is a field square: for a rational number to equal \((x+y\sqrt d)^2\) with \(x,y\in\mathbb Q\), its irrational coefficient vanishes, so it must be a rational square or \(d\) times a rational square. Neither \(12/5,12/85\) nor \(8/5,8/65\) is a rational square. Thus every degree-two multiplicity-three candidate is excluded by the range obstruction of Section 2. The verifier also applies the full exact quadratic-field square criterion, independently of this norm shortcut.

For multiplicity five the residual space has dimension one and contains \(e\), forcing regular degree \(c=-5u\) by trace zero. But \(0\le c\le10\), \(11c\) must be even, and the trace square identity is \(5(u^2-2v)+c^2=11c\). No member of the six-pair list satisfies these conditions: the \(u=-1\) cases have odd degree 5, the \(u=0\) cases have degree zero and nonzero square trace, and \(u=1\) gives negative degree. Hence multiplicity five is impossible.

## 4. Degree three, multiplicity three

Write the minimal polynomial as \(f(X)=X^3-uX^2+vX-w\) with integer coefficients, and write \(S_0=u^2-2v\) for the sum of squares of its three real conjugates. The residual space has dimension two, so
\[
 6S_0+9u^2\le220.
\]
Also \(|v|\le S_0\) (by bounding each pairwise product by the arithmetic mean of the two squares), \(S_0\le110/3\), and \(27w^2\le S_0^3\) by AM–GM on the three squared roots. These inequalities bound the integer search. Enumerate all triples within the bounds. Irreducibility of a monic cubic is equivalent to the absence of integer roots, and any such root would have absolute value at most \(\sqrt{S_0}\). Require positive discriminant and, using a rational Sturm sequence, that the least real root lie strictly in \((-13/5,-2)\). Exactly 183 candidate cubics result.

For each cubic, let \(Z^2=5(\lambda^2+\lambda-1)=(25/4)R\). If \(R\) were a square in \(F\), then \(Z=(5/2)\sqrt R\) would lie in \(F\) and be an algebraic integer, since its square is an algebraic integer. Its degree would be three, not one: the latter would make \(\lambda^2+\lambda-1\) rational, contradicting the cubic minimal polynomial of \(\lambda\). Write the minimal polynomial of \(Z\) as \(X^3-aX^2+bX-c\) with integers \(a,b,c\).

Let \(S_1,T_1,N_1\) be the elementary symmetric sums of the three conjugates of \(Z^2\). Compute them exactly from the multiplication matrix of \(5(\lambda^2+\lambda-1)\) in the basis \(1,\lambda,\lambda^2\): if \(X\) is the matrix of multiplication by \(\lambda\),
\[
 X=\begin{pmatrix}0&0&w\\1&0&-v\\0&1&u\end{pmatrix},
 \quad B=5(X^2+X-I),
\]
then \(S_1=\operatorname{tr}B\), \(T_1=((\operatorname{tr}B)^2-\operatorname{tr}(B^2))/2\), and \(N_1=\det B\). The field is totally real because its generating eigenvalue has three real conjugates. Therefore the three conjugates of \(Z\) are real, and their symmetric sums must satisfy
\[
 a^2-2b=S_1,\qquad b^2-2ac=T_1,\qquad c^2=N_1,
 \qquad a^2\le3S_1.
\]
The last bound is Cauchy–Schwarz. The square-norm filter leaves just five triples:

| \((u,v,w)\) | \(S_1\) | \(T_1\) | \(N_1\) |
|---|---:|---:|---:|
| (0,-13,17) | 115 | 1400 | 625 |
| (1,-7,-5) | 65 | 775 | 625 |
| (2,-8,-6) | 95 | 1025 | 625 |
| (2,-7,-9) | 85 | 1350 | 5625 |
| (3,-7,-8) | 115 | 1100 | 2500 |

Enumerate all integers \(|a|\le\lfloor\sqrt{3S_1}\rfloor\), both integer square roots \(c\) of \(N_1\), and take \(b=(a^2-S_1)/2\) when integral. For every listed candidate the remaining equation \(b^2-2ac=T_1\) fails. Thus \(R\) is never a field square in the degree-three branch. The range obstruction excludes it entirely.

## 5. Degree two, multiplicity four: an exact reciprocal census

Both same-sign cells must now have degree two and multiplicity four, since the previous branches have been excluded for either cell individually. Their minimal polynomial is the same, as \(\lambda\) depends only on their common squared defect. The residual dimension is three. Since \(H|_V\) is positive semidefinite, its trace
\[
 -4u-3\lambda-11q=-4u-99/20-19\lambda/10
\]
is nonnegative. The strict lower bound \(\lambda>-13/5\) implies the last two terms sum to less than \(-1/100\), so \(u\le-1\). The nine-pair list from Section 3 reduces to \((-2,-1),(-1,-4),(-1,-3)\). For each of these, the prior degree-two norm and exceptional-field tests show that \(R\) is nonsquare. The range and reciprocal conclusions of Section 2 therefore apply: both diagonal blocks have rank seven and their inverse-on-range quantities \(a,b\) satisfy \(ab=81\).

The following derives a finite conservative list of the inverse-on-range quantities for a single cell. Set
\[
 M=e^TAe=\operatorname{tr}(A^2),\quad Q=e^TA^2e=\sum_i\deg(i)^2,
 \quad P(X)=X^3+4uX^2+wX+k
\]
where \(P\) is the integral residual characteristic polynomial. Necessarily
\[
\begin{split}
&M\in\{0,2,\ldots,110\},\qquad
 M=20u^2-8v-2w,\\
&S=M-4(u^2-2v)\ge0,\qquad 27k^2\le S^3,\\
&11Q\ge M^2,\qquad Q\le10M,\qquad Q\equiv M\pmod2.
\end{split}
\]
Here \(S\) is the residual square trace, and the bound on \(k\) follows by AM–GM. Also require \(P\) to have nonnegative discriminant, because its roots are real. The cubic and fourth full traces are respectively
\[
 p_3=-60u^3-12uv+12uw-3k,
 \qquad p_4=260u^4-16u^2v+8v^2-64u^2w+2w^2+16uk.
\]
A simple undirected graph has \(0\le p_3\le11\cdot10\cdot9\) divisible by six (each oriented triangle walk), and \(p_4=2Q-M+8n_4\) for a nonnegative integer \(n_4\) (the number of four-cycles). The latter formula follows by counting length-four closed walks with two, three, and four distinct vertices: respectively \(M,4\sum_i\binom{\deg i}2,8n_4\).

Since \(e\in\operatorname{range}(H)\) is nonzero, \(e^THe>0\) by positivity, or \(20M-1089+22\lambda>0\). The eigenvalues of \(A|_V\) are all strictly larger than \(\lambda\), so \(P(\lambda)<0\); Cayley–Hamilton and polynomial division on \(V\) give
\[
 h=e^T(A|_V-\lambda I)^{-1}e
  =-\frac{Q+(\lambda+4u)M+11(\lambda^2+4u\lambda+w)}{P(\lambda)}.
\]
We have \(h>0\). In addition \(1-qh>0\): on \(V\), \(H\) is positive definite since its kernel is exactly the least-eigenspace; evaluating at \((A|_V-\lambda I)^{-1}e\) gives \(h-qh^2>0\). The rank-one inverse formula (or solving against \(e\) directly) yields the target quantity
\[
 a=e^TG^+e=\frac{1}{c_+-c_-}\frac{h}{1-qh}
   =-\frac9{20}(2\lambda+1)\frac{h}{1-qh}.
\]
All computations are in the exact quadratic field \(\mathbb Q(\lambda)\), using \(\lambda^2=u\lambda-v\). We need only necessary conditions, not sufficient spectral criteria or realization of graphs.

The verifier enumerates every even \(M\) from zero to 110, determines \(w\) by the trace formula, enumerates every integer \(k\) satisfying its bound, and every integer \(Q\) satisfying the degree conditions. It applies all the displayed sign, trace and Gram constraints without floating point. Then it computes \(a\) for each remaining record, groups exact equal field values, and checks whether \(81/a\) occurs in the same list. This matches the requirement that the other sign cell obey exactly the same constraints and the same quadratic field.

| \((u,v)\) | Records | Distinct values | Unordered reciprocal-pair records |
|---|---:|---:|---:|
| (-2,-1) | 606 | 601 | 1 |
| (-1,-4) | 0 | 0 | 0 |
| (-1,-3) | 9 | 9 | 0 |

For \((-2,-1)\) the lone surviving unordered pair has record tuples \((M,Q,w,k)\)
\[
 (72,472,8,0),\qquad(78,564,5,2).
\]
But for eleven integer degrees summing to 72, the minimum square sum is attained by making them as equal as possible: five degrees 6 and six degrees 7. This follows by decreasing any pair differing by at least two by a balanced unit exchange. The minimum is \(5\cdot36+6\cdot49=474\), strictly larger than 472. Thus the remaining pair is impossible, finishing the proof.

## 6. Exact replay

The following standalone Python implementation uses rational Sturm sequences, integer determinants, and exact arithmetic and ordering in quadratic fields. No floating-point discriminants, root estimates, graph searches, or external symbolic algebra packages are required.

```python
#!/usr/bin/env python3
"""Integer/rational verifier for necessary conditions of the 14+22 split.
No floating point. The graph-rank and conjugacy arguments are in the paper.
"""
from math import isqrt
from fractions import Fraction as F
from collections import defaultdict

m=11
T=m*(m-1)
L=F(-13,5)
U=F(-2)

def disc3(a,b,c): # polynomial x^3+a*x^2+b*x+c
    return a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c

def quadratic_candidates(r):
    d=m-2*r
    out=[]
    for u in range(-isqrt(d*T)//r-1,isqrt(d*T)//r+1):
        for v in range(-T//(2*r)-1,T//(2*r)+1):
            D=u*u-4*v
            if D<=0 or isqrt(D)**2==D:continue
            if not(u-2*L>0 and (u-2*L)**2>D):continue
            if not(u-2*U<=0 or (u-2*U)**2<D):continue
            if d*r*(u*u-2*v)+r*r*u*u>d*T:continue
            out.append((u,v))
    return out

def sqrt_rat(x):
    x=F(x)
    if x<0:return None
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    return F(a,b) if a*a==x.numerator and b*b==x.denominator else None

def square_ratio_quadratic(u,v):
    # R=(4/5)(-v-1+(u+1)lambda), lambda=(u-sqrt(D))/2.
    D=u*u-4*v;a=F(4,5)*(-v-1+F((u+1)*u,2));b=-F(2*(u+1),5)
    z=sqrt_rat(a*a-D*b*b)
    if z is None:return False
    for t in (z,-z):
        p=sqrt_rat((a+t)/2);q=sqrt_rat((a-t)/(2*D))
        if p is not None and q is not None and 2*p*q==abs(b):
            return True
    return False

# Exact polynomial utilities in ascending coefficient order, for Sturm.
def trim(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a
def rem(a,b):
    a=trim(a);b=trim(b)
    while len(a)>=len(b):
        c=F(a[-1],b[-1]);k=len(a)-len(b)
        for j,x in enumerate(b):a[k+j]-=c*x
        a=trim(a)
    return a
def evalp(a,x):
    y=0
    for c in reversed(a):y=y*x+c
    return y
def sign(x):return (x>0)-(x<0)
def variations(signs):
    s=[x for x in signs if x]
    return sum(a!=b for a,b in zip(s,s[1:]))
def sturmseq(a):
    first=trim(a);second=[i*c for i,c in enumerate(first)][1:]
    s=[first,second]
    while True:
        p=[-x for x in rem(s[-2],s[-1])]
        if not p:break
        s.append(p)
    return s
def sturm_negative_infinity(seq):
    return variations(sign(p[-1])*(-1)**(len(p)-1) for p in seq)
def sturm_at(seq,x):
    return variations(sign(evalp(p,x)) for p in seq)

def cubic_candidates():
    r=3;d=m-3*r
    out=[]
    max_u=isqrt(T*d)//r;max_v=T//r
    for u in range(-max_u,max_u+1):
        for v in range(-max_v,max_v+1):
            S=u*u-2*v
            if S<=0 or d*r*S+r*r*u*u>d*T or abs(v)>S:continue
            B=isqrt(S**3//27)
            for w in range(-B,B+1):
                # A monic cubic is reducible exactly when it has an integer root.
                if any(x**3-u*x*x+v*x-w==0 for x in range(-isqrt(S),isqrt(S)+1)):
                    continue
                if disc3(-u,v,-w)<=0:continue
                seq=sturmseq([-w,v,-u,1])
                Vinf=sturm_negative_infinity(seq)
                Vl=sturm_at(seq,L);Vu=sturm_at(seq,U)
                if Vinf!=Vl or Vl-Vu<1:continue
                out.append((u,v,w))
    return out

def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def determinant3(A):
    a,b,c=A
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def cubic_square_moments(u,v,w):
    # Multiplication matrix of lambda in Q[lambda], basis 1,lambda,lambda².
    X=[[0,0,w],[1,0,-v],[0,1,u]]
    X2=matmul(X,X)
    # Integer algebraic number Z² = 5(lambda²+lambda−1).
    A=[[5*(X2[i][j]+X[i][j]-(i==j)) for j in range(3)] for i in range(3)]
    S=sum(A[i][i] for i in range(3))
    Asq=matmul(A,A)
    T=(S*S-sum(Asq[i][i] for i in range(3)))//2
    N=determinant3(A)
    return S,T,N

def possible_cubic_square(S,T,N):
    # If sqrt element lies in field, Z is a degree-three algebraic integer.
    if S<0 or N<0 or isqrt(N)**2!=N:return []
    out=[]
    for a in range(-isqrt(3*S),isqrt(3*S)+1):
        if (a*a-S)%2:continue
        b=(a*a-S)//2
        for c in set((isqrt(N),-isqrt(N))):
            if b*b-2*a*c==T:out.append((a,b,c))
    return out

q3=quadratic_candidates(3)
q4=quadratic_candidates(4)
q5=quadratic_candidates(5)
assert len(q3)==12 and len(q4)==9 and len(q5)==6
assert all(not square_ratio_quadratic(u,v) for u,v in q3)
print("r3 quadratic list",q3)
print("r3 quadratic square ratios",0)

cubics=cubic_candidates()
assert len(cubics)==183,len(cubics)
square_norm_surv=[]
for u,v,w in cubics:
    S,Tc,N=cubic_square_moments(u,v,w)
    if N>=0 and isqrt(N)**2==N:
        square_norm_surv.append((u,v,w,S,Tc,N))
        assert not possible_cubic_square(S,Tc,N)
assert square_norm_surv==[(0,-13,17,115,1400,625),
                         (1,-7,-5,65,775,625),
                         (2,-8,-6,95,1025,625),
                         (2,-7,-9,85,1350,5625),
                         (3,-7,-8,115,1100,2500)]
print("r3 cubic polynomials",len(cubics),"square norm cases",square_norm_surv)
print("r3 cubic field-square survivors",0)

# r5 residual dimension one => regular degree c=-5u.
regular=[]
for u,v in q5:
    c=-5*u
    if 0<=c<=10 and 11*c%2==0 and 5*(u*u-2*v)+c*c==11*c:
        regular.append((u,v,c))
assert not regular
print("r5 quadratic list",q5,"regular survivors",0)

# r4 residual trace of H positive semidefinite gives u<=-1.
r4=[(u,v) for u,v in q4 if u<=-1]
assert r4==[(-2,-1),(-1,-4),(-1,-3)]
assert all(not square_ratio_quadratic(u,v) for u,v in r4)

class Quadratic:
    # exact pair arithmetic in Q[lambda]/(lambda²-u lambda+v).
    def __init__(self,u,v):self.u=u;self.v=v;self.D=u*u-4*v
    def add(self,a,b):return (a[0]+b[0],a[1]+b[1])
    def neg(self,a):return (-a[0],-a[1])
    def mul(self,a,b):
        u,v=self.u,self.v
        return (a[0]*b[0]-v*a[1]*b[1],a[0]*b[1]+a[1]*b[0]+u*a[1]*b[1])
    def div(self,a,b):
        u,v=self.u,self.v
        N=b[0]*b[0]+u*b[0]*b[1]+v*b[1]*b[1]
        assert N
        return self.mul(a,(F(b[0]+u*b[1],N),F(-b[1],N)))
    def sign(self,a):
        A=2*a[0]+self.u*a[1];B=-a[1] # twice (a0+a1 lambda) = A+B sqrt(D)
        if not A:return sign(B)
        if not B:return sign(A)
        if sign(A)==sign(B):return sign(A)
        return sign(A*A-self.D*B*B)*sign(A)

def min_degree_sq(M):
    a,b=divmod(M,m)
    return (m-b)*a*a+b*(a+1)*(a+1)

def r4_values(u,v):
    f=Quadratic(u,v)
    q=(F(9,20),F(-1,10))
    inverse_scale=(F(-9,20),F(-9,10))  # 1/(c+−c−)
    out=defaultdict(list)
    for M in range(0,T+1,2):
        w=(20*u*u-8*v-M)//2
        # e^T H e >0, because e in range H, and H is PSD.
        if f.sign((20*M-1089,22))<=0:continue
        S=M-4*(u*u-2*v)
        if S<0:continue
        B=isqrt(S**3//27)
        for k in range(-B,B+1):
            if disc3(4*u,w,k)<0:continue
            p3=-60*u**3-12*u*v+12*u*w-3*k
            if p3<0 or p3%6 or p3>m*(m-1)*(m-2):continue
            P=(k-5*u*v,w+5*u*u-v)
            if f.sign(P)>=0:continue
            p4=260*u**4-16*u*u*v+8*v*v-64*u*u*w+2*w*w+16*u*k
            for Q in range((M*M+m-1)//m,10*M+1):
                if Q%2!=M%2 or p4<2*Q-M or (p4-2*Q+M)%8:continue
                h=f.div(f.neg((Q+4*u*M+11*(w-v),M+55*u)),P)
                den=f.add((1,0),f.neg(f.mul(q,h)))
                if f.sign(h)<=0 or f.sign(den)<=0:continue
                a=f.div(f.mul(h,inverse_scale),den)
                assert f.sign(a)>0
                out[a].append((M,Q,w,k))
    return out

for u,v in r4:
    f=Quadratic(u,v)
    vals=r4_values(u,v)
    hits=set()
    for a,params in vals.items():
        b=f.div((81,0),a)
        for p in params:
            for t in vals.get(b,[]):
                assert f.mul(a,b)==(81,0)
                hits.add(tuple(sorted((p,t))))
    sharp=[(p,t) for p,t in hits if p[1]>=min_degree_sq(p[0]) and t[1]>=min_degree_sq(t[0])]
    print("r4",(u,v),"records",sum(map(len,vals.values())),"distinct",len(vals),"pairs",sorted(hits),"sharp survivors",sharp)
    assert not sharp
    if (u,v)==(-2,-1):
        assert hits=={((72,472,8,0),(78,564,5,2))}
        assert min_degree_sq(72)==474
    else:assert not hits
print("Surviving necessary patterns: 0")
```

Expected last line: `Surviving necessary patterns: 0`.

All exclusions here concern the one-zero, exactly-two-magnitude branch, with the indicated 14+22 size split. These are working mathematical proofs, not peer-reviewed novelty or unrestricted rank results.

---

## Source: [r8-positive37-one-zero-two-magnitude-16-20-exclusion.md](r8-positive37-one-zero-two-magnitude-16-20-exclusion.md)

Source blob: `af280de5e415ad6dee809b2b4cd49794c65cb3f4`.

# A cross-sign rank principle and the exclusion of the balanced 16+20 one-zero R8 split

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Sign-balance sieve](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [12+24 exclusion](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md) · [14+22 exclusion](r8-positive37-one-zero-two-magnitude-14-22-exclusion.md)

**Theorem (restricted).** In a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, the induced 36-node spherical design cannot have exactly two distinct nonzero absolute defect magnitudes of multiplicities 16 and 20. Together with the previous sign-balance and smaller-split exclusions, only (18,18) remains in this restricted one-zero, exactly-two-magnitude branch. Its existence is not asserted. General positive rank 37, arbitrary unequal magnitudes, signed rank and border rank remain open.

We first give a general obstruction that supersedes the earlier single-cell field argument in balanced magnitude classes of at least eighteen nodes.

## 1. Cross-sign rank principle

The established one-zero reduction gives 36 unit vectors in seven real dimensions, nonzero signed defects \(\rho_i\), weights \(\alpha_i=(35+\rho_i^2)^{-1}\) summing to one, and the distinct-node kernel identity
\[
 K(c)=(63c^2+14c-7)/2=-\rho_i\rho_j.
\]
Suppose a single magnitude class has \(m\ge9\) nodes of each sign and common squared defect \(t>0\), with \(D=490-126t>0\). Within either same-sign cell, the off-diagonal inner products are \(c_\pm=(-7\pm\sqrt D)/63\). Let \(e=\mathbf1\in\mathbb R^m\), \(J=ee^T\), and \(A_\pm\) the simple adjacency matrices of the two cells, joining pairs with inner product \(c_+\). The two Gram matrices \(G_\pm\) are positive semidefinite of rank at most seven. After scaling by \(c_+-c_->0\), they are
\[
 H_\pm=A_\pm-\lambda I-qJ,
 \quad\lambda=-1/2-35/\sqrt D,\quad q=9/20-\lambda/10>0.
\]
Since \(A_\pm-\lambda I=H_\pm+qJ\) is positive semidefinite of rank at most eight, the common \(\lambda\) is their least eigenvalue. Write its multiplicities \(r_+,r_-\); each is at least \(m-8>0\). Its eigenspace is orthogonal to \(e\), as follows from evaluating positive semidefinite \(H_\pm\) on this eigenspace. More generally, for any rational invariant subspace of an integral symmetric matrix which is orthogonal to an eigenspace of algebraic eigenvalue \(\lambda\), it is orthogonal to every conjugate eigenspace: the restriction has a rational characteristic polynomial not containing \(\lambda\), hence not any of its conjugates. Invariance and symmetry give the orthogonality. Applying this observation to the rational span of \(e,A_\pm e,\ldots,A_\pm^{m-1}e\) shows that all conjugate eigenspaces are orthogonal to \(e\). Write \(d\) for the algebraic degree of \(\lambda\). Thus \(dr_\pm\le m-1\).

Assume \(\lambda\) is irrational, so \(d\ge2\). The following is a necessary condition:
\[
 \boxed{R=\frac{490+126t}{490-126t}
       =\frac45(\lambda^2+\lambda-1)
       \text{ is a square in }F=\mathbb Q(\lambda).}
\]
To prove it, suppose instead that \(R\) is nonsquare in \(F\). With \(D'=490+126t\), we have \(\sqrt D=-70/(2\lambda+1)\in F\), so \(D'\) is nonsquare in \(F\). Both diagonal Gram blocks are in \(F\), whereas the cross-sign block, using \(K(c)=+t\), is
\[
 C=-J/9+(\sqrt{D'}/63)S
\]
for an integer sign matrix \(S\). The field automorphism of \(F(\sqrt{D'})\) flipping \(\sqrt{D'}\) fixes both diagonal blocks and sends \(C\) to \(C'=-J/9-(\sqrt{D'}/63)S\).

Because the original full Gram matrix is positive semidefinite, the columns of \(C\) belong to the range of \(G_+\). Indeed any vector in the kernel of a diagonal block, extended by zeros in the other block, has zero quadratic form for the full matrix and is in its kernel. Consequently \(\operatorname{rank}[G_+\ C]=\operatorname{rank}G_+\). Field conjugation preserves this algebraic rank, so the columns of \(C'\) likewise belong to its range. The transpose argument applies to \(G_-\). In particular \(C+C'=-2J/9\) implies that \(e\) is in both Gram ranges.

Since \(\ker H_\pm\subset e^\perp\), the identity \(A_\pm-\lambda I=H_\pm+qJ\) gives \(\ker H_\pm\subset\ker(A_\pm-\lambda I)\). The reverse inclusion follows from the already proved least-eigenvector orthogonality to \(e\). Thus \(\operatorname{rank}G_\pm=m-r_\pm\).

Moreover, the columns of the rational matrix \(S=(63/(2\sqrt{D'}))(C-C')\) belong to the range of \(G_+\), orthogonal to the \(\lambda\)-eigenspace of \(A_+\). Their iterates under \(A_+\) span a rational invariant subspace orthogonal to that eigenspace. By the observation above this subspace is orthogonal to all conjugate eigenspaces of \(\lambda\). It follows that \(\operatorname{rank}S\le m-dr_+\). Transposition gives the second bound \(\operatorname{rank}S\le m-dr_-\). Thus
\[
 \operatorname{rank}C\le1+m-d\max(r_+,r_-).
\]
On the other hand, if \(U_+,U_-\) are the actual \(m\times7\) coordinate matrices of the two cells, then \(C=U_+U_-^T\), and Sylvester's rank inequality gives
\[
 \operatorname{rank}C\ge\operatorname{rank}G_+
             +\operatorname{rank}G_--7=2m-r_+-r_--7.
\]
The lower bound exceeds the upper bound by
\[
 m-8+(d-1)\max(r_+,r_-)-\min(r_+,r_-)\ge m-8>0,
\]
a contradiction. This proves the boxed field-square principle. It uses neither positivity of the conjugated Gram nor equality of multiplicities across the two cells.

## 2. Specializing to 16+20

By the cited sign-balance theorem, the larger class has ten nodes of each sign and squared defect \(t>0\); the remaining sixteen nodes have squared defect \(s>0\). The mass equation gives
\[
 \frac{20}{35+t}+\frac{16}{35+s}=1,
 \quad s=\frac{35-19t}{15+t},
 \quad 0<t<35/19.
\]
Then \(4900/19<D<490\), so \(-27/10<\lambda<-2\): for the lower bound use \(4900/19>(175/11)^2\), and for the upper bound use \(490<(70/3)^2\). As an eigenvalue of an integral adjacency matrix, \(\lambda\) is an algebraic integer. Its strict interval contains no integer, making it irrational.

For either cell, let \(r\) denote its multiplicity and \(d\) its algebraic degree. The preceding arguments give \(r\ge2\) and \(dr\le9\). The branches are therefore degree two with \(r=2,3,4\); degree three with \(r=2,3\); and degree four with \(r=2\). Let \(V\) be the orthogonal complement of all conjugate eigenspaces, of dimension \(n_0=10-dr\), containing \(e\) and invariant for \(A\) and \(H\). Its characteristic polynomial is integral by monic division of the full characteristic polynomial by the appropriate power of the minimal polynomial.

Write \(u\) for the sum of conjugates of \(\lambda\) and \(S_0\) for their sum of squares. The graph square trace is \(M=\operatorname{tr}(A^2)=e^TAe\), even and at most 90. The residual trace is \(-ru\); Cauchy–Schwarz gives
\[
 n_0rS_0+r^2u^2\le90n_0.
\]
The trace of the positive semidefinite restriction of \(H\) to \(V\) is
\[
 -ru-n_0\lambda-10q=-ru-(n_0-1)\lambda-9/2\ge0.
\]
If \(n_0>1\) this adds the rational upper bound \(\lambda\le(-ru-9/2)/(n_0-1)\), strict because \(\lambda\) is irrational.

## 3. Quadratic branches

For the monic quadratic \(X^2-uX+v\), \(S_0=u^2-2v\), and \(|u|\le\lfloor\sqrt{90n_0}/r\rfloor\), \(|v|\le\lfloor90/(2r)\rfloor\). The positive nonsquare discriminant, the smaller-root interval and the residual trace-square and PSD trace bounds above give these exact candidate lists \((u,v)\):

- \(r=2\), nineteen: \((-3,1),(-2,-1),(-1,-4),(-1,-3),(0,-7),(0,-6),(0,-5),(1,-9),(1,-8),(1,-7),(2,-12),(2,-11),(2,-10),(2,-9),(3,-15),(3,-14),(3,-13),(3,-12),(3,-11)\).
- \(r=3\), eight: \((-3,1),(-2,-1),(-1,-4),(-1,-3),(0,-7),(0,-6),(0,-5),(1,-9)\).
- \(r=4\), three: \((-2,-1),(-1,-4),(-1,-3)\).

These lists are conservative necessary conditions; exact comparison of squared radicals is sufficient to avoid floating point.

The field norm of \(R=(4/5)[(-v-1)+(u+1)\lambda]\), divided by \((4/5)^2\), equals the integer \(N=a^2+abu+b^2v\) with \(a=-v-1,b=u+1\). For the ordered nineteen-pair list (which includes the other two lists) the normalized norms are
\[
 -4,-1,9,4,29,19,11,44,31,20,79,61,45,31,124,101,80,61,44.
\]
Only the third and fourth are rational squares, a necessary condition for a field square. The corresponding ratios \(R\) are \(12/5\) in \(\mathbb Q(\sqrt{17})\) and \(8/5\) in \(\mathbb Q(\sqrt{13})\). A rational number square in \(\mathbb Q(\sqrt d)\) is either a rational square or \(d\) times one, because \((x+y\sqrt d)^2\) is rational only when \(xy=0\). None of \(12/5,12/85,8/5,8/65\) is a rational square. Thus no quadratic candidate can meet Section 1. The verifier also checks the full exact quadratic-field square criterion independently of this norm shortcut.

## 4. Cubic branches

Let the monic irreducible minimal polynomial be \(X^3-uX^2+vX-w\). Its three real conjugates have sum of squares \(S_0=u^2-2v\). In addition to Section 2, \(|v|\le S_0\), \(27w^2\le S_0^3\), because every pairwise product is bounded by the arithmetic mean of the two squares and AM–GM applies to the three squares.

### Multiplicity two

Here \(n_0=4\). Enumerate all integer triples with the indicated bounds, positive discriminant, irreducibility (no integer root), and least root in the specified interval and PSD trace upper bound. Rational Sturm sequences verify the latter exactly and the square-trace bound gives absolute integer-root search radius \(\lfloor\sqrt{S_0}\rfloor\). There are 127 candidate triples.

To test the necessary field-square property, let \(Z^2=5(\lambda^2+\lambda-1)=(25/4)R\). If \(R\) were square in \(F\), \(Z=(5/2)\sqrt R\in F\) would be an algebraic integer (its square is integral), of degree three: degree one would make \(\lambda^2+\lambda-1\) rational, contradicting the cubic degree. Its three conjugates are real. Writing its monic minimal polynomial as \(X^3-aX^2+bX-c\), the elementary symmetric sums \(S_1,T_1,N_1\) of the conjugates of \(Z^2\) must satisfy
\[
 a^2-2b=S_1,\quad b^2-2ac=T_1,\quad c^2=N_1,\quad a^2\le3S_1.
\]
Compute these moments by the matrix of multiplication by \(5(\lambda^2+\lambda-1)\), in the basis \(1,\lambda,\lambda^2\):
\[
 X=\begin{pmatrix}0&0&w\\1&0&-v\\0&1&u\end{pmatrix},
 \quad B=5(X^2+X-I),
 \quad(S_1,T_1,N_1)=\left(\operatorname{tr}B,\frac{(\operatorname{tr}B)^2-\operatorname{tr}(B^2)}2,\det B\right).
\]
Requiring square \(N_1\) leaves exactly the following two records:

| \((u,v,w)\) | \(S_1\) | \(T_1\) | \(N_1\) |
|---|---:|---:|---:|
| (0,-13,17) | 115 | 1400 | 625 |
| (1,-7,-5) | 65 | 775 | 625 |

For either record, enumerate all integers \(|a|\le\lfloor\sqrt{3S_1}\rfloor\), both square roots \(c\in\{\pm\sqrt{N_1}\}\), and \(b=(a^2-S_1)/2\) when integral. The equation \(b^2-2ac=T_1\) never holds. Thus the required field square is impossible in all 127 cases.

### Multiplicity three

Here the residual subspace is one-dimensional, containing \(e\). Thus the graph is regular with degree \(c=-3u\), and positivity gives \(c\ge9/2\). Since \(c\le9\) and is a multiple of three, \(c=6\) or 9. Using \(3(u^2-2v)+c^2=10c\), we obtain \((u,v)=(-2,-2)\) or \((-3,3)\). In the latter case \(S_0=3<\lambda^2\), impossible. For the former, the product bound, irreducibility, real-root and interval conditions give the single candidate \((u,v,w)=(-2,-2,2)\) (exact replay below). Its norm \(N_1=-625\) is not square, contradicting Section 1.

Independently, that regular candidate has fourth spectral trace \(3(u^4-4u^2v+2v^2+4uw)+c^4=1416\). If \(Q=\sum_i\deg(i)^2=360\) and \(M=60\), the number of four-cycles would have to be \((1416-2Q+M)/8=756/8\), not an integer. The fourth-trace identity follows by counting closed walks on two, three, and four distinct vertices. This is a second independent exclusion.

## 5. Quartic degree, multiplicity two

This branch has residual dimension two and \(\operatorname{rank}(A-\lambda I)=8\). Since \(H\) has rank at most seven, the subtraction of \(qJ\) reduces rank by exactly one. Because \(e\) lies in the residual space \(V\) and \(A|_V-\lambda I\) is invertible, the rank-one determinant identity on the orthogonal complement of the least-eigenspace gives
\[
 q e^T(A|_V-\lambda I)^{-1}e=1.
\]
The residual monic integer characteristic polynomial is \(P(X)=X^2+2uX+w_0\) for integer \(w_0\), because its trace is \(-2u\). Cayley–Hamilton on \(V\) gives the inverse \(-[A|_V+(\lambda+2u)I]/P(\lambda)\). Substituting gives
\[
 P(\lambda)+q(M+10\lambda+20u)=0.
\]
With \(q=(9-2\lambda)/20\), the quadratic terms cancel exactly, leaving
\[
 (45-M)\lambda/10+w_0+9(M+20u)/20=0.
\]
Both coefficients are rational, while \(\lambda\) is irrational. The linear coefficient must vanish. Therefore \(M=45\), contradicting that \(M\) is twice the number of edges. This rules out the entire quartic branch without enumeration.

All possible degree/multiplicity branches are excluded.

## 6. Exact replay

The following standalone verifier uses integers, rational arithmetic, rational Sturm sequences and exact quadratic-field square tests; there are no floating-point eigenvalue computations.

```python
#!/usr/bin/env python3
"""Exact necessary-condition verifier for the positive R8 one-zero 16+20 split."""
from math import isqrt
from fractions import Fraction as F

m=10
T=m*(m-1)
L=F(-27,10)
U=F(-2)

def disc3(a,b,c):
    return a*a*b*b-4*b**3-4*a**3*c-27*c*c+18*a*b*c

def eig_upper_bound(r,d,u):
    # PSD trace of residual Gram: -r*u-(d-1)*lambda-9/2 >= 0.
    # For d>1 the rational upper bound is strict because lambda is irrational.
    return min(U,(-r*u-F(9,2))/(d-1))

def quadratic_candidates(r):
    d=m-2*r
    out=[]
    B=isqrt(d*T)//r
    C=T//(2*r)
    for u in range(-B,B+1):
        for v in range(-C,C+1):
            D=u*u-4*v
            if D<=0 or isqrt(D)**2==D:continue
            U0=eig_upper_bound(r,d,u)
            if U0<=L:continue
            if not(u-2*L>0 and (u-2*L)**2>D):continue
            if not(u-2*U0<=0 or (u-2*U0)**2<D):continue
            if d*r*(u*u-2*v)+r*r*u*u>d*T:continue
            out.append((u,v))
    return out

def sqrt_rat(x):
    x=F(x)
    if x<0:return None
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    return F(a,b) if a*a==x.numerator and b*b==x.denominator else None

def square_ratio_quadratic(u,v):
    # R=(4/5)(-v-1+(u+1)lambda), lambda=(u-sqrt(D))/2.
    D=u*u-4*v;a=F(4,5)*(-v-1+F((u+1)*u,2));b=-F(2*(u+1),5)
    z=sqrt_rat(a*a-D*b*b)
    if z is None:return False
    for t in (z,-z):
        p=sqrt_rat((a+t)/2);q=sqrt_rat((a-t)/(2*D))
        if p is not None and q is not None and 2*p*q==abs(b):
            return True
    return False

# Exact polynomial utilities in ascending coefficient order.
def trim(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a
def rem(a,b):
    a=trim(a);b=trim(b)
    while len(a)>=len(b):
        c=F(a[-1],b[-1]);k=len(a)-len(b)
        for j,x in enumerate(b):a[k+j]-=c*x
        a=trim(a)
    return a
def evalp(a,x):
    y=0
    for c in reversed(a):y=y*x+c
    return y
def sign(x):return (x>0)-(x<0)
def variations(signs):
    s=[x for x in signs if x]
    return sum(a!=b for a,b in zip(s,s[1:]))
def sturmseq(a):
    first=trim(a);second=[i*c for i,c in enumerate(first)][1:]
    s=[first,second]
    while True:
        p=[-x for x in rem(s[-2],s[-1])]
        if not p:break
        s.append(p)
    return s
def sturm_negative_infinity(seq):
    return variations(sign(p[-1])*(-1)**(len(p)-1) for p in seq)
def sturm_at(seq,x):
    return variations(sign(evalp(p,x)) for p in seq)

def irreducible_cubic_interval(u,v,w,S,L,U0):
    if U0<=L:return False
    # For an actual totally real cubic, integer roots have abs(root)<=sqrt(S).
    if any(x**3-u*x*x+v*x-w==0 for x in range(-isqrt(S),isqrt(S)+1)):
        return False
    if disc3(-u,v,-w)<=0:return False
    seq=sturmseq([-w,v,-u,1])
    Vinf=sturm_negative_infinity(seq);Vl=sturm_at(seq,L);Vu=sturm_at(seq,U0)
    return Vinf==Vl and Vl-Vu>=1

def cubic_candidates():
    r=2;d=m-3*r
    out=[]
    max_u=isqrt(T*d)//r;max_v=T//r
    for u in range(-max_u,max_u+1):
        U0=eig_upper_bound(r,d,u)
        if U0<=L:continue
        for v in range(-max_v,max_v+1):
            S=u*u-2*v
            if S<=0 or d*r*S+r*r*u*u>d*T or abs(v)>S:continue
            B=isqrt(S**3//27)
            for w in range(-B,B+1):
                if irreducible_cubic_interval(u,v,w,S,L,U0):
                    out.append((u,v,w))
    return out

def matmul(A,B):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def determinant3(A):
    a,b,c=A
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
def cubic_square_moments(u,v,w):
    X=[[0,0,w],[1,0,-v],[0,1,u]]
    X2=matmul(X,X)
    A=[[5*(X2[i][j]+X[i][j]-(i==j)) for j in range(3)] for i in range(3)]
    S=sum(A[i][i] for i in range(3))
    Asq=matmul(A,A)
    T1=(S*S-sum(Asq[i][i] for i in range(3)))//2
    N=determinant3(A)
    return S,T1,N

def possible_cubic_square(S,T1,N):
    # If sqrt element lies in field, Z is a degree-three algebraic integer.
    if S<0 or N<0 or isqrt(N)**2!=N:return []
    out=[]
    for a in range(-isqrt(3*S),isqrt(3*S)+1):
        if (a*a-S)%2:continue
        b=(a*a-S)//2
        for c in set((isqrt(N),-isqrt(N))):
            if b*b-2*a*c==T1:out.append((a,b,c))
    return out

q2=quadratic_candidates(2)
q3=quadratic_candidates(3)
q4=quadratic_candidates(4)
assert len(q2)==19 and len(q3)==8 and len(q4)==3
assert all(not square_ratio_quadratic(u,v) for u,v in set(q2+q3+q4))
print("quadratic r2 list:",q2)
print("quadratic r3 list:",q3)
print("quadratic r4 list:",q4)
print("quadratic square-ratio survivors: 0")

cubics=cubic_candidates()
assert len(cubics)==127,len(cubics)
square_norm_surv=[]
for u,v,w in cubics:
    S,Tc,N=cubic_square_moments(u,v,w)
    if N>=0 and isqrt(N)**2==N:
        square_norm_surv.append((u,v,w,S,Tc,N))
        assert not possible_cubic_square(S,Tc,N)
assert square_norm_surv==[(0,-13,17,115,1400,625),(1,-7,-5,65,775,625)]
print("cubic r2 candidates:",len(cubics),"square-norm rows:",square_norm_surv)

# Cubic r3 residual dimension one => regular degree c=-3u.
# Row eigenvalue c-9/2 >=0 and c<=9 give c=6,9. Trace² fixes v.
regular=[]
for c in (6,9):
    u=-c//3
    num=3*u*u+c*c-10*c
    assert num%6==0
    v=num//6
    S=u*u-2*v
    if S<=4:continue # least eigenvalue strictly less than -2
    B=isqrt(S**3//27)
    for w in range(-B,B+1):
        if irreducible_cubic_interval(u,v,w,S,L,U):
            regular.append((u,v,w,c))
assert regular==[(-2,-2,2,6)]
u,v,w,c=regular[0]
S1,T1,N=cubic_square_moments(u,v,w)
assert N==-625
# Independent trace-four contradiction in the regular cell.
p4=3*(u**4-4*u*u*v+2*v*v+4*u*w)+c**4
M=10*c;Q=10*c*c
assert p4==1416 and (p4-2*Q+M)==756 and (p4-2*Q+M)%8!=0
print("cubic r3 regular candidate:",regular,"norm:",N,"fourth-cycle numerator:",p4-2*Q+M)

# Degree four, r2, residual dimension two: rank-drop identity has lambda
# coefficient (45-M)/10, forcing the even edge-degree sum M to be 45.
assert 45%2
print("quartic r2 excluded by odd edge-degree sum 45")
print("Surviving necessary patterns: 0")
```

Expected final output: `Surviving necessary patterns: 0`.

This establishes the specified one-zero two-magnitude split exclusion and the stated field-square necessary condition; it neither settles the remaining 18+18 split nor claims unrestricted rank or priority.


---

## Source: [r8-positive37-one-zero-two-magnitude-18-18-exclusion.md](r8-positive37-one-zero-two-magnitude-18-18-exclusion.md)

Source blob: `4db720c7d6ec092029a8c2e91d178ca086beb4b9`.

# The final balanced 18+18 exclusion: every positive 37-term R8 radial quartic requires at least three nonzero defect magnitudes

**Group 13 collective credit · Working paper · December 24, 2026.**

[Collection index](README.md) · [Original radial-quartic one-zero reduction](r8-positive37-two-zero-antipodal-layer.md) · [At most one zero](r8-positive37-at-most-one-zero-defect.md) · [One-zero weight obstruction](r8-positive37-one-zero-weight-obstruction.md) · [Zero-free two-magnitude exclusion](r8-positive37-zero-free-two-magnitude-exclusion.md) · [One-zero sign-balance sieve](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [8+28 and 10+26](r8-positive37-one-zero-two-magnitude-middle-splits.md) · [12+24](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md) · [14+22](r8-positive37-one-zero-two-magnitude-14-22-exclusion.md) · [16+20](r8-positive37-one-zero-two-magnitude-16-20-exclusion.md)

**Theorem (restricted and complete for two magnitudes).** In a positive 37-term representation of the eight-dimensional Euclidean radial quartic with exactly one zero coordinate of the whitened flattening defect, the 36-node spherical design obtained from the zero pole cannot have exactly two nonzero absolute defect magnitudes occurring eighteen times each. Combined with the preceding one-zero sign-balance and size-split exclusions, this proves that every one-zero positive 37-term representation requires at least three distinct nonzero absolute defect magnitudes.

**Corollary (original defect).** In every positive 37-term representation of the eight-dimensional Euclidean radial quartic, the original normalized flattening defect has at most one zero coordinate and at least three distinct nonzero absolute magnitudes.

These are obstructions, not assertions that such a representation exists. Arbitrary positive formulas with at least three nonzero magnitudes, unrestricted rank, signed rank and border rank remain open.

## 1. Two magnitudes of equal size and an algebraic-integer product

The established zero-pole reduction gives 36 unit vectors in seven real dimensions, nonzero signed normalized defects \(\rho_i\), weights \(\alpha_i=(35+\rho_i^2)^{-1}\) summing to one, and the distinct-node kernel equation
\[
 K(c)=(63c^2+14c-7)/2=-\rho_i\rho_j.
\]
Suppose the two magnitudes occur eighteen times each. By the cited sign-balance theorem, each class has nine nodes of each sign. Choose the smaller squared defect \(t>0\) and let \(s>t\) be the larger squared defect. The mass equation reads
\[
 \frac{18}{35+t}+\frac{18}{35+s}=1,
 \qquad s=\frac{35-17t}{17+t}.
\]
Necessarily \(0<t<1<s<35/17\): if both were at least one or both at most one, the mass equation would fail strictly because the magnitudes are distinct.

Fix a same-sign cell of the smaller magnitude. Its nine unit vectors have off-diagonal inner products \(c_\pm=(-7\pm\sqrt D)/63\), where \(D=490-126t\). Let \(A\) be the simple adjacency matrix placing an edge at \(c_+\), and write \(e=\mathbf1\in\mathbb R^9\), \(J=ee^T\). The Gram matrix scaled by the positive \(c_+-c_-\) is
\[
 H=A-\lambda I-qJ,\qquad
 \lambda=-1/2-35/\sqrt D,\quad q=9/20-\lambda/10>0.
\]
It is positive semidefinite of rank at most seven. Since \(A-\lambda I=H+qJ\) is positive semidefinite of rank at most eight, \(\lambda\) is a least eigenvalue of the integral \(9\times9\) adjacency matrix, so an algebraic integer. The corresponding larger magnitude same-sign cell has the same construction with \(D'=490-126s>0\) and an algebraic-integer least eigenvalue \(\lambda'=-1/2-35/\sqrt{D'}\). Put
\[
 Z=(2\lambda+1)^2=\frac{350}{35-9t},
 \qquad Z'=(2\lambda'+1)^2=\frac{350}{35-9s}.
\]
Both are algebraic integers. Substituting \(t=(35Z-350)/(9Z)\) into the mass relation gives
\[
 Z'=\frac{94Z-175}{13Z-94},\qquad
 (13Z-94)(13Z'-94)=6561=3^8.
\]
In particular, in \(F=\mathbb Q(\lambda)\) the element
\[
 \eta=13Z-94=52\lambda^2+52\lambda-81
\]
is a nonzero algebraic integer. Its reciprocal multiple \(3^8/\eta=13Z'-94\) belongs to \(F\) by the displayed identity, and is also an algebraic integer because \(Z'\) is. Therefore if \(d=[F:\mathbb Q]\), multiplicativity of the field norm gives the necessary integer condition
\[
 \boxed{\left|\operatorname{Norm}_{F/\mathbb Q}(52\lambda^2+52\lambda-81)\right|=3^k
        \quad\text{for an integer }0\le k\le8d.}
\]
This use of the second magnitude is stronger than a field-square condition for the present split.

## 2. Degree at most four by a rank-drop polynomial

The smaller magnitude satisfies \(364<D<490\) and hence
\[
 -47/20<\lambda<-2.
\]
Indeed \(364>(700/37)^2\) and \(490<(70/3)^2\). The interval contains no integer, so the algebraic integer \(\lambda\) is irrational.

Let \(r\ge1\) be the least-eigenvalue multiplicity in \(A\). Its eigenspace is orthogonal to \(e\) because on any such eigenvector \(x\), positivity of \(H\) gives \(0\le x^THx=-q(e^Tx)^2\). The rational invariant subspace spanned by \(e,Ae,\ldots,A^8e\) is orthogonal to the entire least-eigenspace. Its rational characteristic polynomial cannot contain \(\lambda\) and hence cannot contain any algebraic conjugate of \(\lambda\). By symmetry and invariance, all conjugate eigenspaces are orthogonal to \(e\). They have equal multiplicity \(r\), so \(dr\le8\).

Let \(V\) be their invariant orthogonal complement, containing \(e\), of dimension \(n_0=9-dr\ge1\). Its characteristic polynomial \(P\) is monic integral by monic division of the full integral characteristic polynomial by the power of the minimal polynomial. Its eigenvalues do not include \(\lambda\).

If \(r\ge2\) then immediately \(d\le4\). To eliminate the larger possible algebraic degrees when \(r=1\), observe that \(A-\lambda I\) has rank eight. Since \(H\) has rank at most seven, the rank-one subtraction reduces rank by exactly one. The determinant lemma on the orthogonal complement of the least-eigenspace, where \(A-\lambda I\) is invertible, gives
\[
 q e^T(A|_V-\lambda I)^{-1}e=1.
\]
Here \(e\in V\), so we may evaluate the inverse on \(V\). By polynomial division, let \(B(X)\) be the matrix polynomial given by
\[
 P(A|_V)-P(X)I=(A|_V-XI)B(X).
\]
Its degree in \(X\) is \(n_0-1\) with leading coefficient \(I\), and \(P(A|_V)=0\) by Cayley–Hamilton. Thus
\[
 P(\lambda)+q e^TB(\lambda)e=0.
\]
The polynomial \(e^TB(X)e\) has rational coefficients (each \(e^T(A|_V)^je=e^TA^je\) is integral), and leading coefficient \(e^Te=9\). Consequently
\[
 P(X)+(9/20-X/10)e^TB(X)e
\]
is a nonzero rational polynomial of degree \(n_0\) with leading coefficient \(1-9/10=1/10\), annihilating \(\lambda\). Its minimal degree therefore satisfies \(d\le n_0=9-d\), or \(d\le4\).

All branches have now been reduced to degree two with \(r=1,2,3,4\), degree three with \(r=1,2\), and degree four with \(r=1,2\).

## 3. Exact finite coefficient bounds

Write the monic integral minimal polynomial of degree \(d\) in the form
\[
 f(X)=X^d-uX^{d-1}+vX^{d-2}-wX^{d-3}+j,
\]
where the cubic and quartic coefficients are included only for the respective degrees: \(f=X^2-uX+v\), \(X^3-uX^2+vX-w\), or \(X^4-uX^3+vX^2-wX+j\). Its distinct algebraic conjugates are all real since \(A\) is symmetric. Let \(S=u^2-2v\) be their sum of squares. The graph trace of squares is at most \(9\cdot8=72\); the residual eigenvalues have sum \(-ru\). Cauchy–Schwarz yields
\[
 n_0rS+r^2u^2\le72 n_0,\qquad u^2\le dS,\qquad S>0.
\]
In particular
\[
 |u|\le\lfloor\sqrt{72n_0}/r\rfloor,\qquad
 |v|\le\lfloor72(d-1)/(2r)\rfloor.
\]
The latter follows by bounding the absolute value of each pairwise product of conjugates by half the sum of its two squares. For the cubic, \(27w^2\le S^3\); for the quartic, \(27w^2\le16S^3\) and \(16|j|\le S^2\). The first and last of these are AM–GM bounds on products; the quartic triple-sum bound follows by bounding each of the four triple products by \((S/3)^{3/2}\).

Also \(H|_V\) is positive semidefinite, with trace
\[
 -ru-n_0\lambda-9q=-ru-81/20-(n_0-9/10)\lambda\ge0.
\]
Hence the rational upper bound \(\lambda\le (-ru-81/20)/(n_0-9/10)\) must be strictly greater than the known lower endpoint \(-47/20\). Equivalently,
\[
 470n_0-200ru>1233.
\]
These conservative bounds are all necessary. No graph sufficiency test is being assumed.

## 4. Integer norm sieve

For clarity, direct resultant expressions for the field norm in Section 1 are supplied. Reduce \(f(X)\) modulo \(X^2+X-81/52\). If its remainder is \(a+bX\), the norm equals \(52^d(a^2-ab-(81/52)b^2)\) because the two roots of that quadratic have sum -1 and product \(-81/52\), and the resultant is symmetric here (the degrees multiply to an even number). Clearing denominators yields:

- Degree two: set \(A_0=81+52v\), \(B_0=-(1+u)\). Then \(N=A_0^2-52A_0B_0-81\cdot52B_0^2\).
- Degree three: set \(A_0=-81(u+1)-52w\), \(B_0=133+52(u+v)\). Then \(N=52(A_0^2-A_0B_0)-81B_0^2\).
- Degree four: set \(A_0=81^2+81\cdot52(1+u+v)+52^2j\), \(B_0=-(52(1+u+v+w)+81(2+u))\). Then \(N=A_0^2-52A_0B_0-81\cdot52B_0^2\).

For every degree/multiplicity branch enumerate the bounded integer polynomial coefficients, keeping only \(N\in\{\pm3^k:0\le k\le8d\}\). The included Python verifier uses the exact completion of the square for the quartic step,
\[
 (A_0-26B_0)^2=4888B_0^2+N,
\]
which gives at most two integer \(A_0\) candidates per target norm. It then checks the implied integral \(j\) and its bound. For every surviving polynomial it independently recomputes the norm as the determinant of \(52X^2+52X-81I\), with \(X\) the companion matrix. A second verifier, in C++17, directly enumerates every bounded constant coefficient rather than solving this quadratic. Both give the following **complete list** of norm-pass polynomials (parameter \(b\) in the table is only an exponent, unrelated to the remainder notation):

| Minimal degree \(d\) | Multiplicity \(r\) | Norm-pass polynomial list \(X^{d-b}(X+1)^b\) | Count |
|---:|---:|---|---:|
| 2 | 1, 2, 3, or 4 | \(b=1,2\) | 2 for each |
| 3 | 1 or 2 | \(b=1,2,3\) | 3 for each |
| 4 | 1 | \(b=1,2,3,4\) | 4 |
| 4 | 2 | \(b=2,3,4\) | 3 |

For these rows \(N=(-81)^d\), as expected since the roots are 0 and -1. Every polynomial in the table is reducible over the rational numbers, and in fact every root lies outside \((-47/20,-2)\). Hence none can be the minimal polynomial of the required eigenvalue. This excludes the final 18+18 split.

## 5. Scope and original-defect corollary

The earlier one-zero sign-balance theorem restricted the exactly-two-magnitude branch to even complementary class sizes. The prior publications excluded each unordered split from (2,34) through (16,20). The present argument excludes (18,18), the final case. The earlier one-zero equal-weight obstruction already excludes a single nonzero magnitude.

To translate back to the original normalized flattening defect vector \(v_i\), the zero-pole reduction gives
\[
 \alpha_i=(1-v_i^2)/35=(1-z_i^2)/35,
 \qquad \rho_i=z_i/\sqrt{\alpha_i}.
\]
Thus \(\rho_i^2=35v_i^2/(1-v_i^2)\), a strictly increasing function of \(v_i^2\) for the permitted \(0\le v_i^2<1\). Its number of distinct nonzero absolute values is exactly that of the original defect. Combining the completed one-zero two-magnitude exclusion with the earlier zero-free at-least-three-magnitude theorem and the at-most-one-zero theorem proves the stated corollary.

The unrestricted positive rank-37 problem remains open. This is not a general lower bound of 38, a signed-rank result, or a priority claim.

## 6. Exact replay: Python (norm equation and independent companion determinant)

The following standalone verifier uses rational arithmetic and integer square roots. It generates every bounded norm candidate, independently checks the resultant value by determinant, and verifies that no polynomial can have the required irreducible least root.

```python
#!/usr/bin/env python3
"""Exact norm obstruction for the final 18+18 split.
Integer/rational arithmetic; no floating-point eigenvalue tests or external packages.
"""
from math import isqrt
from fractions import Fraction as F
from itertools import permutations

m=9
T=m*(m-1)
L=F(-47,20)
U=F(-2)

def trim(a):
    a=list(a)
    while a and not a[-1]:a.pop()
    return a

def rem(a,b):
    a=trim(a);b=trim(b)
    while len(a)>=len(b):
        q=F(a[-1],b[-1]);k=len(a)-len(b)
        for j,x in enumerate(b):a[k+j]-=q*x
        a=trim(a)
    return a

def evalp(a,x):
    y=0
    for c in reversed(a):y=y*x+c
    return y

def sign(x):return (x>0)-(x<0)
def variations(seq):
    s=[a for a in seq if a]
    return sum(a!=b for a,b in zip(s,s[1:]))

def sturmseq(a):
    p=trim(a);q=[i*c for i,c in enumerate(p)][1:];out=[p,q]
    while True:
        t=[-x for x in rem(out[-2],out[-1])]
        if not t:break
        out.append(t)
    return out

def sturm_inf(seq,direction):
    return variations(sign(p[-1])*(direction**(len(p)-1)) for p in seq)

def sturm_at(seq,x):
    return variations(sign(evalp(p,x)) for p in seq)

def norm_alpha(coeff):
    # alpha=52 lambda^2+52 lambda-81. Exact resultant formulas obtained
    # from polynomial remainder mod x²+x−81/52.
    d=len(coeff)-1;u=-coeff[1];v=coeff[2]
    if d==2:
        A=81+52*v;B=-(1+u)
        return A*A-52*A*B-81*52*B*B
    w=-coeff[3]
    if d==3:
        A=-81*(u+1)-52*w;B=133+52*(u+v)
        return 52*(A*A-A*B)-81*B*B
    j=coeff[4]
    A=81**2+81*52*(1+u+v)+52**2*j
    B=-(52*(1+u+v+w)+81*(2+u))
    return A*A-52*A*B-81*52*B*B

def det_int(A):
    # Independent exact permutation determinant; only matrices ≤4×4.
    n=len(A);total=0
    for p in permutations(range(n)):
        c=1
        for i,j in enumerate(p):c*=A[i][j]
        if sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))%2:c=-c
        total+=c
    return total

def norm_companion(coeff):
    n=len(coeff)-1
    X=[[0]*n for _ in range(n)]
    for i in range(n-1):X[i+1][i]=1
    for i in range(n):X[i][-1]=-coeff[n-i]
    A=[[52*sum(X[i][k]*X[k][j] for k in range(n))+52*X[i][j]-81*(i==j) for j in range(n)] for i in range(n)]
    return det_int(A)

def norm_records(d,r):
    n0=m-d*r
    # Both alpha and 3^8/alpha are integral in Q(lambda);
    # thus |Norm alpha|=3^k with 0<=k<=8d.
    powers={3**k for k in range(8*d+1)}
    target=sorted(powers|{-x for x in powers})
    max_u=isqrt(n0*T)//r
    # |v| <= (d-1)S/2 <= (d-1)T/(2r).
    max_v=(d-1)*T//(2*r)
    records=[]
    for u in range(-max_u,max_u+1):
        # PSD trace restriction: -ru-81/20-(n0-9/10)*lambda >= 0.
        U0=min(U,(-r*u-F(81,20))/(n0-F(9,10)))
        if U0<=L:continue
        for v in range(-max_v,max_v+1):
            S=u*u-2*v
            if S<=0 or d*S<u*u or n0*r*S+r*r*u*u>n0*T:continue
            if d==2:
                coeff=(1,-u,v);N=norm_alpha(coeff)
                if abs(N) in powers:records.append((coeff,N,U0,S))
            elif d==3:
                B=isqrt(S**3//27)
                for w in range(-B,B+1):
                    coeff=(1,-u,v,-w);N=norm_alpha(coeff)
                    if abs(N) in powers:records.append((coeff,N,U0,S))
            else:
                # w sums four triple products; each <= (S/3)^(3/2).
                # |j| <= S²/16 by AM-GM on the four squared roots.
                Bmax=isqrt(16*S**3//27);Jmax=S*S//16
                base=81**2+81*52*(1+u+v)
                for w in range(-Bmax,Bmax+1):
                    B=-(52*(1+u+v+w)+81*(2+u))
                    # Norm equation (A-26 B)^2=4888 B²+N.
                    for N in target:
                        disc=4888*B*B+N
                        if disc<0:continue
                        a=isqrt(disc)
                        if a*a!=disc:continue
                        for A in set((26*B+a,26*B-a)):
                            J=A-base
                            if J%52**2:continue
                            j=J//52**2
                            if not -Jmax<=j<=Jmax:continue
                            coeff=(1,-u,v,-w,j)
                            assert norm_alpha(coeff)==N
                            records.append((coeff,N,U0,S))
    out=sorted(set(records))
    for coeff,N,*_ in out:assert norm_companion(coeff)==N
    return out

def possible_roots(coeff,U0):
    # Minimal polynomial is irreducible in characteristic zero: roots distinct.
    # Reject non-squarefree polys exactly even before testing rational irreducibility.
    seq=sturmseq(list(reversed(coeff)))
    if len(seq[-1])!=1:
        return False,"repeated root"
    neg,pos=sturm_inf(seq,-1),sturm_inf(seq,1)
    if neg-pos!=len(coeff)-1:
        return False,"nonreal roots"
    # For an actual irrational root, rational interval endpoints cannot be roots.
    if evalp(list(reversed(coeff)),L)==0 or evalp(list(reversed(coeff)),U0)==0:
        return False,"rational interval endpoint root"
    Vl,Vu=sturm_at(seq,L),sturm_at(seq,U0)
    if neg!=Vl or Vl-Vu<1:
        return False,"least root outside interval"
    # Any monic integral polynomial having an integer root is reducible
    # when its degree >1. If a quartic with no integer root still survived,
    # a quadratic factor check would be required.
    return True,"preliminary"

counts={}
for d in (2,3,4):
    for r in range(1,8//d+1):
        records=norm_records(d,r)
        counts[d,r]=len(records)
        survivors=[]
        print("degree/multiplicity",d,r,"norm rows",len(records))
        for coeff,N,U0,S in records:
            ok,why=possible_roots(coeff,U0)
            if ok:
                integer_roots=[x for x in range(-isqrt(S),isqrt(S)+1)
                               if evalp(list(reversed(coeff)),x)==0]
                if integer_roots:
                    ok=False;why=f"integer roots {integer_roots}"
            print(" ",coeff,N,why)
            if ok:survivors.append(coeff)
        assert not survivors,(d,r,survivors)
assert counts=={(2,1):2,(2,2):2,(2,3):2,(2,4):2,(3,1):3,(3,2):3,(4,1):4,(4,2):3},counts
print("Surviving necessary patterns: 0")
```

Expected final output: `Surviving necessary patterns: 0`.

## 7. Independent direct replay: C++17

The following second verifier enumerates the bounded coefficients directly, including the quartic constant coefficient. It verifies the norm-pass counts and the form \(X^{d-b}(X+1)^b\) without using the square-equation optimization or a polynomial algebra library.

```cpp
// Independent direct integer enumeration of norm rows for the 18+18 split.
// C++17, no dependencies. All intermediate values fit signed 64-bit here.
#include <algorithm>
#include <array>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <set>
#include <tuple>
#include <vector>
using I=std::int64_t;
I isqrt(I n){ I q=0; while((q+1)*(q+1)<=n) ++q; return q; }
I norm2(I u,I v){ I A=81+52*v,B=-(1+u);
 return A*A-52*A*B-81*52*B*B; }
I norm3(I u,I v,I w){ I A=-81*(u+1)-52*w,B=133+52*(u+v);
 return 52*(A*A-A*B)-81*B*B; }
I norm4(I u,I v,I w,I j){I A=81*81+81*52*(1+u+v)+52*52*j,B=-(52*(1+u+v+w)+81*(2+u));
 return A*A-52*A*B-81*52*B*B; }
bool power3(I n,int max_exp){
 if(n==0)return false; if(n<0)n=-n;
 int k=0;while(n%3==0){n/=3;++k;}
 return n==1&&k<=max_exp;
}
int main(){
 for(int d=2;d<=4;++d)for(int r=1;r<=8/d;++r){
  const I n0=9-d*r,U=isqrt(72*n0)/r,V=(d-1)*72/(2*r);
  std::vector<std::tuple<I,I,I,I,I>> out;
  for(I u=-U;u<=U;++u){
   // Residual Gram trace upper bound must be > -47/20.
   if(470*n0-200*r*u<=1233)continue;
   for(I v=-V;v<=V;++v){
    I S=u*u-2*v;
    if(S<=0||d*S<u*u||n0*r*S+r*r*u*u>72*n0)continue;
    if(d==2){I N=norm2(u,v);if(power3(N,8*d))out.emplace_back(u,v,0,0,N);continue;}
    I W=d==3?isqrt(S*S*S/27):isqrt(16*S*S*S/27);
    I J=d==4?S*S/16:0;
    for(I w=-W;w<=W;++w)for(I j=-J;j<=J;++j){
     I N=d==3?norm3(u,v,w):norm4(u,v,w,j);
     if(power3(N,8*d))out.emplace_back(u,v,w,j,N);
    }
   }
  }
  std::sort(out.begin(),out.end());
  const size_t expected=d==2?2:d==3?3:r==1?4:3;
  assert(out.size()==expected);
  std::cout<<"degree "<<d<<" r "<<r<<": "<<out.size()<<" norm rows\n";
  for(auto const& [u,v,w,j,N]:out){
    // Every permitted polynomial in fact factors as x^(d-b)(x+1)^b.
    bool matches=false;
    for(int b=1;b<=d;++b){
      const I c2=b*(b-1)/2,c3=b*(b-1)*(b-2)/6,c4=b*(b-1)*(b-2)*(b-3)/24;
      if(u==-b&&v==c2&&w==(d>=3?-c3:0)&&j==(d==4?c4:0))matches=true;
    }
    assert(matches);
    std::cout<<u<<" "<<v<<" "<<w<<" "<<j<<" "<<N<<"\n";
  }
 }
 std::cout<<"Direct enumeration: every norm row factors over integers; no survivor.\n";
}
```

Expected final output: `Direct enumeration: every norm row factors over integers; no survivor.`


---

## Source: [r8-positive37-one-zero-balanced-class-limit.md](r8-positive37-one-zero-balanced-class-limit.md)

Source blob: `acfbdd02458e3bcf02d65dd2c7f450257270ad87`.

# A balanced magnitude class has at most sixteen nodes in a one-zero positive R8 radial quartic when every level contains both signs

**Group 13 collective credit · Working paper · December 24, 2026.** Exact algebraic obstruction and finite integer verification; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Sign-balance and large splits](r8-positive37-one-zero-two-magnitude-sign-balance.md) · [8+28 and 10+26](r8-positive37-one-zero-two-magnitude-middle-splits.md) · [12+24](r8-positive37-one-zero-two-magnitude-12-24-exclusion.md) · [14+22](r8-positive37-one-zero-two-magnitude-14-22-exclusion.md) · [16+20 and field-square criterion](r8-positive37-one-zero-two-magnitude-16-20-exclusion.md) · [Final 18+18 exclusion](r8-positive37-one-zero-two-magnitude-18-18-exclusion.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose every nonzero absolute defect magnitude occurs with both signs. Every *sign-balanced* magnitude class then has at most sixteen nodes.

In particular, if there are exactly three magnitudes and each class is sign-balanced, their unordered half-class sizes must be one of
\[
(2,8,8),(3,7,8),(4,6,8),(4,7,7),(5,5,8),(5,6,7),(6,6,6).
\]
This is an obstruction, not an existence claim for those patterns. The other classes need not be individually sign-balanced for the first theorem; they must each contain both signs. Cases with a monochromatic magnitude, unrestricted positive rank 37, signed rank and border rank remain open.

## 1. One-zero data and the large-class upper bound

The established one-zero reduction supplies 36 unit vectors in seven real dimensions, signed nonzero defects \(\rho_i\) and weights \(\alpha_i=(35+\rho_i^2)^{-1}\) of total one. Distinct inner products satisfy
\[
K(c)=(63c^2+14c-7)/2=-\rho_i\rho_j.
\]
Let a balanced class have \(m\) nodes of each sign and squared defect \(t>0\). If \(m<18\), all other nodes have weights strictly below \(1/35\). Thus
\[
1<\frac{2m}{35+t}+\frac{36-2m}{35},\qquad 0<t<\frac{35}{2m-1}.
\]
The displayed inequality is equivalent to the bound (the left side is the strict upper bound for actual total mass). For \(m=18\), the mass equation forces \(t=1\) and uniform weights, already excluded by the one-zero weight obstruction.

For \(10\le m\le17\), exactly the same within-class arguments as the linked two-magnitude papers apply: after sign balance has been assumed, their size-dependent proofs use only \(0<t<35/(2m-1)\), two-distance Gram equations within the large class, and for the field-square proof the two opposing sign cells of that same class. Scalar substitutions using the other squared magnitude are only used there to obtain this bound. Specifically the proofs for 2+34, 4+32, 6+30, 8+28, 10+26, 12+24, 14+22 and 16+20 use, respectively, integrality, trace or adjacency spectrum, bipartite rank, rank-drop/trace and parity, or the cross-sign field-square obstruction. None requires that the remaining nodes have any particular number of levels once the bound holds.

It remains to exclude \(m=9\), without assuming that the other eighteen nodes share any single magnitude.

## 2. Same-sign spectra and the strengthened cross-sign condition

For \(m=9\), write \(D=490-126t>0\). A same-sign cell has two permitted off-diagonal inner products \(c_\pm=(-7\pm\sqrt D)/63\). Its Gram matrix scaled by the positive difference is
\[
H=A-\lambda I-qee^T,\quad \lambda=-1/2-35/\sqrt D,\quad q=9/20-\lambda/10>0
\]
where \(A\) is a simple integral adjacency matrix and \(e\) the all-ones vector. We have \(H\succeq0\), rank at most seven. Since \(A-\lambda I=H+qee^T\) is positive semidefinite of rank at most eight, \(\lambda\) is the least eigenvalue. The bound \(t<35/17\) yields the conservative exact interval
\[
-57/20<\lambda<-2.
\]
The eigenvalue is an irrational algebraic integer, of degree \(d\ge2\). Its eigenspace, and every conjugate eigenspace, are orthogonal to \(e\): the least-eigenspace is orthogonal by positivity on it, and the rational invariant span of \(e,Ae,\ldots,A^8e\) is orthogonal to all conjugate spaces by rationality of its characteristic polynomial and symmetry.

Write \(F=\mathbb Q(\lambda)\), \(D'=490+126t\), and
\[
 R=D'/D=(4/5)(\lambda^2+\lambda-1).
\]
The Gram cross block between the two sign cells equals \(C=-J/9+\sqrt{D'}S/63\), with \(S\) an integral sign matrix. If \(R\) is nonsquare in \(F\), then so is \(D'\) because \(\sqrt D\in F\). Conjugation over \(F\) flips \(\sqrt{D'}\). The columns of \(C\) belong to the range of the positive-sign diagonal Gram block (PSD full Gram); conjugation preserves the augmented algebraic rank and hence also gives this inclusion for the conjugated block \(C'\). The same holds for rows in the negative-sign diagonal block. Adding and subtracting the two blocks proves that \(e\) and the columns of \(S\) lie in the positive Gram range, and their transposed counterparts in the negative Gram range.

With \(e\) in range, the Gram kernel equals the least-eigenspace of \(A\), since it is orthogonal to \(e\) and \(A-\lambda I=H+qee^T\). Let the respective least-eigenvalue multiplicities be \(r_+,r_-\ge1\). The rational invariant span generated by the columns of \(S\) and \(e\) is orthogonal to every conjugate eigenvalue space. Therefore both \(S\) and \(J\) have their columns in the complement of dimension \(m-dr_+\), with the corresponding row-space assertion. This improves the previous upper bound (which counted the all-ones term separately) to
\[
\operatorname{rank}C\le m-d\max(r_+,r_-).
\]
Sylvester's inequality on the actual two coordinate matrices gives the opposite bound
\[
\operatorname{rank}C\ge 2m-r_+-r_--7.
\]
The difference is \(m-7+(d-1)\max(r_+,r_-)-\min(r_+,r_-)\ge m-7>0\). Consequently \(R\) is square in \(F\). For a balanced 16-node class the identical argument also proves the square criterion: if \(R\) is nonsquare, field conjugation first puts \(e\) in both ranges, so \(\ker H=\ker(A-\lambda I)\) and rank at most seven ensures a least eigenvalue for \(m=8\). Its interval \(-3<\lambda<-2\), from the mass bound, then forces irrationality. (Here the field can be defined as \(\mathbb Q(\lambda)\) before eigenvalue integrality is inferred.)

## 3. Degree and coefficient bounds for a nine-node sign cell

Let \(r\) denote least-eigenvalue multiplicity in either cell. Every conjugate has multiplicity \(r\), and their orthogonal complement \(V\) has dimension \(n_0=9-dr\ge1\), containing \(e\). Its characteristic polynomial \(P\) is integral monic by monic polynomial division. For \(r\ge2\), \(d\le4\). For \(r=1\), the rank of \(A-\lambda I\) is eight and its Gram subtraction drops rank exactly one. On the complement of the least-eigenspace the determinant lemma gives
\[
1=q,e^T(A|_V-\lambda I)^{-1}e.
\]
Thus \(P(\lambda)+q, e^T\operatorname{adj}(\lambda I-A|_V)e=0\). The polynomial in the argument is rational of degree \(n_0\) and leading coefficient \(1-9/10=1/10\) because the adjugate has leading term \(X^{n_0-1}I\). Hence it is nonzero and \(d\le n_0=9-d\), or \(d\le4\).

Let \(u\) be the sum of conjugates and \(S_0\) their sum of squares. Their contribution to the square-trace is \(r S_0\). The total square trace is twice the number of edges, at most 72. The residual trace is \(-ru\), so
\[
n_0r S_0+r^2u^2\le72 n_0,qquad
|u|\le\lfloor\sqrt{72n_0}/r\rfloor.
\]
The PSD trace on \(V\) is \(-ru-(n_0-9/10)\lambda-81/20\), providing the upper bound \(\lambda\le(-ru-81/20)/(n_0-9/10)\), strict by irrationality. For the monic polynomial with coefficients \(1,-u,v,-w,j\) as applicable, \(S_0=u^2-2v\), \(u^2\le d S_0\). Also \(|v|\le(d-1)S_0/2\le (d-1)72/(2r)\). For degree three, \(27w^2\le S_0^3\). For degree four, each of the four triple products has magnitude at most \((S_0/3)^{3/2}\), so \(27w^2\le16 S_0^3\); and \(|j|\le S_0^2/16\). All bounds follow by Cauchy–Schwarz or AM–GM on the real conjugates. These ranges exhaust all potential graph spectra.

Exact Sturm sequences reject non-real roots, repeated roots and the forbidden least-root intervals. A rational root of a monic integral polynomial is an integer bounded by \(\sqrt{S_0}\); a reducible quartic with no linear factor decomposes into monic integral quadratics whose coefficient sums and products are bounded by \(\sqrt{2S_0}\) and \(S_0/2\). Thus the finite irreducibility check is exhaustive.

## 4. Square-field filters

For degree two, write the smaller root as \((u-\sqrt{u^2-4v})/2\); the exact quadratic-field square test is the one verified in the linked field-square paper. For degrees three and four, \(Z^2=5(\lambda^2+\lambda-1)\) must be the square of an algebraic integer in \(F\). Indeed \(Z=(5/2)\sqrt R\) and its square is integral. Taking all \(d\) embeddings of \(Z\), including repeats if its degree drops, gives a monic integer polynomial through the characteristic polynomial of multiplication by \(Z\). All these values are real. Let \(S_1,T_1,U_1,W_1\) denote the elementary symmetric sums of their squares. For three embeddings with integer elementary symmetric sums \(a,b,c\), the necessary equations are \(a^2-2b=S_1,b^2-2ac=T_1,c^2=U_1\), and \(a^2\le3S_1\). For four embeddings they are
\[
a^2-2b=S_1,\quad b^2-2ac+2h=T_1,\quad c^2-2bh=U_1,\quad h^2=W_1,\quad a^2\le4S_1.
\]
All square-moments are computed by Newton identities. To compute the norm of \(\lambda^2+\lambda-1\), reduce the monic minimal polynomial modulo \(X^2+X-1\) to \(A+BX\). The quadratic's roots have trace −1 and product −1, so its norm/resultant is \(A^2-AB-B^2\). Multiplying by \(5^d\) gives the norm of \(Z^2\). The script checks the finite integer possibilities for \(a,b,c,h\), or \(a,b,c\), and therefore rejects only impossible cases. It accepts necessary conditions, not claimed graphs.

## 5. Conjugated mass obstruction for multiplicity one

For \(r=1\), the rank drops exactly one and the Gram kernel contains a vector of nonzero sum (otherwise it equals the one-dimensional least eigenspace). Thus \(e\not\in\operatorname{range}G\). For *any* other node with signed defect \(\rho_j\), the Gram column against the selected sign cell equals
\[
-e/9+\sqrt{490-126\sqrt t\rho_j}\,S_j/63
\]
with an integral sign vector. The column is in the Gram range by PSD. If its radical is zero, this would already contradict \(e\notin\operatorname{range}G\). If its radical is not in \(F\) but its square is in \(F\), conjugation forces \(e\) into that range, also impossible. To justify membership of the squares without presupposing it, use a kernel vector \(w\in F^9\) with \(w^Te\ne0\), which exists by rational linear algebra over \(F\). The column equation gives
\[
 \sqrt{490-126\sqrt t\rho_j}=(7w^Te)/(w^TS_j)\in F.
\]
The denominator is nonzero, since otherwise the column orthogonality would force \(w^Te=0\). This direct identity avoids any circular field-membership assumption.

Every other magnitude class has both signs by hypothesis, so the preceding identity gives both \(\sqrt{490\pm126\sqrt{t s_j}}\in F\) and hence \(\sqrt{t s_j}\in F\) by subtracting squares. Here \(s_j\) denotes each other squared magnitude. Since \(t=(35-350/(2\lambda+1)^2)/9\in F\) is nonzero, all \(s_j\in F\). Under any embedding \(\sigma:F\to\mathbb R\), the two radical squares remain nonnegative; consequently
\[
0\le t^\sigma s_j^\sigma\le(35/9)^2.
\]
If \(-35<t^\sigma<-35/81\), this gives \(-35<s_j^\sigma\le0\) for every other node. The conjugated mass sum is then at least \(36/35>1\), contradiction. If \(t^\sigma>35/17\), then \(s_j^\sigma\ge0\), and the mass sum is at most \(18/(35+t^\sigma)+18/35<1\), also impossible. Both follow because the original mass identity equals rational 1 and field embeddings preserve nonzero denominators and equality.

In terms of a real conjugate \(\lambda^\sigma\), the negative interval follows from either \(-2<\lambda^\sigma<-1\) or \(0<\lambda^\sigma<1\), since then \(1<(2\lambda^\sigma+1)^2<9\). The positive interval follows from \(\lambda^\sigma>37/20\), for then \((2\lambda^\sigma+1)^2>85/4\). All these strict conditions are independently checked by rational Sturm sequences.

## 6. Exact census and exceptional quartic

The verifier finds zero quadratic candidates meeting the necessary square-field test. For cubic degree only the multiplicity-one polynomial \(X^3-3X^2-9X+7\) survives the moment test and least-root bounds; it has a prohibited conjugate. For quartics the integer norm filters retain 618,159 and 2,569 coefficient records for multiplicities one and two, respectively; square-root moments retain 3,734 and 185. Exact interval, real-root and irreducibility checks leave 20 records, seventeen at multiplicity one and three at multiplicity two.

For multiplicity two, \(n_0=1\) and the residual eigenvector is \(e\); the graph is regular of degree \(c=-2u\). Each remaining record fails the necessary equality \(2S_0+c^2=9c\) with \(0\le c\le8\).

For multiplicity one, sixteen of seventeen records are excluded by prohibited conjugates. The only exception has polynomial \(X^4+2X^3-6X^2-7X+11\). Set \(y=\lambda^2+\lambda\); then \(y^2-7y+11=0\), and the least eigenvalue corresponds to \(y=(7+\sqrt5)/2\). Write \(E=\mathbb Q(\sqrt5)\), \(h=15+2\sqrt5\), so \(F=E(\sqrt h)\) and \(R=(2/5)(5+\sqrt5)\in E\). The norm of \(h\) is 205 and is not a rational square, hence \(h\) is nonsquare in \(E\). For an element of \(E\) to be square in \(F\), either it or its quotient by \(h\) must be square in \(E\), by expanding \((a+b\sqrt h)^2\). But \(\operatorname{Norm}_{E/\mathbb Q}(R)=16/5\) and \(\operatorname{Norm}_{E/\mathbb Q}(R/h)=16/1025\) are both nonsquares, a contradiction.

All branches of the balanced 18-node class are excluded. The three balanced half-class sizes sum to eighteen, each at most eight; direct enumeration gives exactly the seven partitions in the theorem.

## 7. Reproduction

Save the next two blocks as `verify_balanced18.py` and `verify_balanced18_quartic.cpp` in the same directory, then run `python3 verify_balanced18.py` (requires C++17 compiler). The independent local rerun reproduced the expected output below; this is exact arithmetic, not numerical eigenvalue sampling.


```python
from pathlib import Path
import subprocess
import tempfile
from fractions import Fraction as F
from math import isqrt
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def rem(a,b):
 a=trim(a);b=trim(b)
 while len(a)>=len(b):
  q=F(a[-1],b[-1]);k=len(a)-len(b)
  for j,x in enumerate(b):a[k+j]-=q*x
  a=trim(a)
 return a
def evalp(a,x):
 y=0
 for c in reversed(a):y=y*x+c
 return y
def sign(x):return (x>0)-(x<0)
def variations(seq):
 s=[x for x in seq if x]
 return sum(a!=b for a,b in zip(s,s[1:]))
def sturmseq(a):
 p=trim(a);q=[i*c for i,c in enumerate(p)][1:];out=[p,q]
 while True:
  t=[-x for x in rem(out[-2],out[-1])]
  if not t:break
  out.append(t)
 return out
def sturm_inf(seq,direction):
 return variations(sign(p[-1])*(direction**(len(p)-1)) for p in seq)
def sturm_at(seq,x):
 return variations(sign(evalp(p,x)) for p in seq)
# Exact lower and upper interval of the least eigenvalue, conservative bounds.
L=F(-57,20);U=F(-2)

def sqrt_rat(x):
 x=F(x)
 if x<0:return None
 a,b=isqrt(x.numerator),isqrt(x.denominator)
 return F(a,b) if a*a==x.numerator and b*b==x.denominator else None

def sqratio2(u,v):
 D=u*u-4*v
 if D<=0 or isqrt(D)**2==D:return False
 A=F(4,5)*(-v-1+F((u+1)*u,2));B=-F(2*(u+1),5)
 z=sqrt_rat(A*A-D*B*B)
 if z is None:return False
 for x in (z,-z):
  p=sqrt_rat((A+x)/2);q=sqrt_rat((A-x)/(2*D))
  if p is not None and q is not None and 2*p*q==abs(B):return True
 return False

def powers(f,kmax):
 d=len(f)-1;p=[d]
 for k in range(1,kmax+1):
  z=-sum(f[h]*p[k-h] for h in range(1,min(k,d+1)))
  if k<=d:z-=k*f[k]
  p.append(z)
 return p

def possible_cube(u,v,w):
 p=powers([1,-u,v,-w],4)
 S=5*(p[2]+p[1]-3);P2=25*(p[4]+2*p[3]-p[2]-2*p[1]+3)
 T=(S*S-P2)//2
 A=-u-1-w;B=2+u+v
 N=125*(A*A-A*B-B*B)
 if S<0 or T<0 or N<0 or isqrt(N)**2!=N:return False
 for a in range(-isqrt(3*S),isqrt(3*S)+1):
  if (a*a-S)%2:continue
  b=(a*a-S)//2
  for c in set((isqrt(N),-isqrt(N))):
   if b*b-2*a*c==T:return True
 return False

def interval_irreducible(f,S,U0):
 d=len(f)-1
 if U0<=L or evalp(f,L)==0 or evalp(f,U0)==0:return None
 seq=sturmseq(f)
 if len(seq[-1])!=1:return None
 vi=sturm_inf(seq,-1)
 if vi-sturm_inf(seq,1)!=d or vi!=sturm_at(seq,L) or sturm_at(seq,L)<=sturm_at(seq,U0):return None
 if any(evalp(f,x)==0 for x in range(-isqrt(S),isqrt(S)+1)):return None
 if d==4:
  u=-f[3];v=f[2];w=-f[1];j=f[0]
  # If reducible with no linear factor, two monic integer quadratics.
  # Pair products bounded by S/2; pair sums bounded by sqrt(2S).
  for b in range(-S//2-1,S//2+1):
   if not b or j%b:continue
   d0=j//b
   if 2*abs(d0)>S:continue
   for a in range(-isqrt(2*S),isqrt(2*S)+1):
    c=-u-a
    if a*c+b+d0==v and a*d0+b*c==-w:return None
 return seq

def bad_conjugate(seq):
 # lambda in (-2,-1) or (0,1) => -35<t^sigma<-35/81;
 # lambda>37/20 => t^sigma>35/17.
 return (sturm_at(seq,F(-2))>sturm_at(seq,F(-1))
      or sturm_at(seq,F(0))>sturm_at(seq,F(1))
      or sturm_at(seq,F(37,20))>sturm_inf(seq,1))

for deg in (2,3):
 for r in range(1,8//deg+1):
  n0=9-deg*r;hits=[];Ubound=isqrt(72*n0)//r
  for u in range(-Ubound,Ubound+1):
   U0=min(U,(-r*u-F(81,20))/(n0-F(9,10)))
   if U0<=L:continue
   V=(deg-1)*72//(2*r)
   for v in range(-V,V+1):
    S=u*u-2*v
    if S<=0 or deg*S<u*u or n0*r*S+r*r*u*u>72*n0:continue
    W=isqrt(S**3//27) if deg==3 else 0
    for w in range(-W,W+1):
     if not (sqratio2(u,v) if deg==2 else possible_cube(u,v,w)):continue
     f=[v,-u,1] if deg==2 else [-w,v,-u,1]
     seq=interval_irreducible(f,S,U0)
     if seq is None:continue
     if deg==2:raise AssertionError((r,u,v))
     hits.append((u,v,w));assert r==1 and bad_conjugate(seq)
  print('degree',deg,'r',r,'field/moment survivors',hits)
  assert hits==([(3,-9,-7)] if deg==3 and r==1 else [])

# The exact C++ enumeration covers all bounded quartic coefficients.
source=Path(__file__).with_name('verify_balanced18_quartic.cpp')
with tempfile.TemporaryDirectory() as tmp:
 exe=Path(tmp)/'quartic'
 subprocess.run(['g++','-O3','-std=c++17',str(source),'-o',str(exe)],check=True)
 result=subprocess.run([str(exe)],check=True,stdout=subprocess.PIPE,text=True)
rows=result.stdout.splitlines()
assert len(rows)==3919
hits=[];exception=[]
for row in rows:
 r,u,v,w,j=map(int,row.split());n0=9-4*r;S=u*u-2*v
 U0=min(U,(-r*u-F(81,20))/(n0-F(9,10)))
 f=[j,-w,v,-u,1]
 seq=interval_irreducible(f,S,U0)
 if seq is None:continue
 hits.append((r,u,v,w,j))
 if r==2:
  # residual space dim 1 contains e, so graph regular degree -2u.
  c=-2*u;assert not (0<=c<=8 and 2*S+c*c==9*c)
 elif not bad_conjugate(seq):
  exception.append((u,v,w,j))
assert len(hits)==20 and len([x for x in hits if x[0]==2])==3
assert exception==[(-2,-6,7,11)]
print('quartic interval/moment survivors:',len(hits),'r2 regular failures: 3')
print('quartic r1 conjugate exceptions:',exception)
# Exceptional polynomial: E=Q(sqrt5), h=15+2*sqrt5,
# R=(2/5)(5+sqrt5). If R square in F=E(sqrt h), either R or R/h
# square in E. Their rational norms cannot be squares.
assert sqrt_rat(F(16,5)) is None and sqrt_rat(F(16,1025)) is None
print('Surviving necessary patterns: 0')

```

```cpp
// Exact integer candidate filter for a balanced 18-node magnitude class.
// Emits all quartic coefficient tuples surviving necessary square-root moments.
#include <iostream>
#include <cstdint>
#include <cassert>
using I=std::int64_t;
I isq(I n){
 assert(n>=0); I lo=0,hi=1;
 while(hi<=n/hi) hi*=2;
 while(hi-lo>1){I mid=(lo+hi)/2;if(mid<=n/mid)lo=mid;else hi=mid;}
 return lo;
}
bool square(I n){return n>=0&&isq(n)*isq(n)==n;}
bool square_moments(I u,I v,I w,I j,I N){
 I f[5]={1,-u,v,-w,j},p[7]={4};
 for(int k=1;k<=6;++k){
  for(int h=1;h<k&&h<=4;++h)p[k]-=f[h]*p[k-h];
  if(k<=4)p[k]-=k*f[k];
 }
 // Multiplication by Z²=5(lambda²+lambda−1): elementary symmetric sums.
 I S=5*(p[2]+p[1]-4),P2=25*(p[4]+2*p[3]-p[2]-2*p[1]+4);
 I P3=125*(p[6]+3*p[5]-5*p[3]+3*p[1]-4);
 I T=(S*S-P2)/2,U=(S*S*S-3*S*P2+2*P3)/6,W=625*N;
 if(S<0||T<0||U<0||W<0||!square(W))return false;
 for(I a=-isq(4*S);a<=isq(4*S);++a){
  if((a*a-S)%2)continue;
  I b=(a*a-S)/2;
  for(I d : {isq(W),-isq(W)}){
   I C=b*b+2*d-T;
   if(a){if(C%(2*a))continue;I c=C/(2*a);if(c*c-2*b*d==U)return true;}
   else if(C==0&&square(U+2*b*d))return true;
  }
 }
 return false;
}
int main(){
 I emitted=0;
 for(int r=1;r<=2;++r){
  int d=4,n0=9-4*r; I U=isq(72*n0)/r,V=3*72/(2*r),normcount=0,count=0;
  for(I u=-U;u<=U;++u){
   // Residual Gram trace upper bound must exceed lambda lower bound -57/20.
   if(570*n0-200*r*u<=1323)continue;
   for(I v=-V;v<=V;++v){
    I S=u*u-2*v;
    if(S<=0||d*S<u*u||n0*r*S+r*r*u*u>72*n0)continue;
    I W=isq(16*S*S*S/27),J=S*S/16;
    for(I w=-W;w<=W;++w){
     I B=-(3+2*u+v+w);
     for(I j=-J;j<=J;++j){
      I A=2+u+v+j,N=A*A-A*B-B*B;
      if(!square(N))continue;
      ++normcount;
      if(!square_moments(u,v,w,j,N))continue;
      ++count;++emitted;
      std::cout<<r<<" "<<u<<" "<<v<<" "<<w<<" "<<j<<"\n";
     }
    }
   }
  }
  assert(normcount==(r==1?618159:2569));
  std::cerr<<"quartic r "<<r<<" norm rows "<<normcount<<" moment rows "<<count<<"\n";
 }
 assert(emitted==3919);
}

```

Expected output (stderr norm rows can appear first):

```text
quartic r 1 norm rows 618159 moment rows 3734
quartic r 2 norm rows 2569 moment rows 185
degree 2 r 1 field/moment survivors []
degree 2 r 2 field/moment survivors []
degree 2 r 3 field/moment survivors []
degree 2 r 4 field/moment survivors []
degree 3 r 1 field/moment survivors [(3, -9, -7)]
degree 3 r 2 field/moment survivors []
quartic interval/moment survivors: 20 r2 regular failures: 3
quartic r1 conjugate exceptions: [(-2, -6, 7, 11)]
Surviving necessary patterns: 0

```


---

## Source: [r8-positive37-one-zero-balanced-class-limit14.md](r8-positive37-one-zero-balanced-class-limit14.md)

Source blob: `9868d744c2e89bdad8d32270761e80304afc3f83`.

# A balanced magnitude class has at most fourteen nodes in the one-zero positive R8 radial quartic when every level contains both signs

**Group 13 collective credit · Working paper · December 24, 2026.** Exact finite graph and algebraic obstruction; not externally peer reviewed.

[Collection index](README.md) · [One-zero reduction](r8-positive37-one-zero-weight-obstruction.md) · [Balanced class upper bound sixteen](r8-positive37-one-zero-balanced-class-limit.md).

**Theorem (restricted).** In the 36-node spherical design induced by a positive 37-term representation of the eight-dimensional radial quartic with exactly one zero coordinate in its normalized flattening defect, suppose every nonzero absolute defect magnitude occurs with both signs. Every sign-balanced magnitude class has at most fourteen nodes. In particular, if exactly three magnitudes occur and each class is sign-balanced, their unordered half-class sizes must be one of (4,7,7), (5,6,7), (6,6,6). This is a necessary condition, not an existence claim. It does not resolve unrestricted positive rank 37, monochromatic magnitude classes, zero-free defects, signed rank or border rank.

## 1. Gram reduction for a sixteen-node balanced class

The linked previous bound excludes classes of at least eighteen nodes. Suppose a balanced class has eight nodes of each sign, with squared defect t>0. The established one-zero reduction gives 36 unit vectors in seven dimensions with weights (35+rho_i^2)^(-1) of total one. Distinct inner products satisfy (63c^2+14c−7)/2=−rho_i rho_j. Since all other twenty weights are strictly below 1/35,

    1 < 16/(35+t)+20/35, hence 0<t<35/15.

For either same-sign cell, write D=490−126t. The scaled 8×8 Gram is

    H=A−lambda I−q ee^T >=0, lambda=−1/2−35/sqrt(D), q=9/20−lambda/10>0,

where A is a simple undirected graph adjacency matrix, e is the all-ones vector and rank H<=7. Here −3<lambda<−2. With J=ee^T, B=I−J/10 is positive definite; B^(-1)=I+J/2. Thus H=(A−9J/20)−lambda B. The matrix M=4 B^(-1)(A−9J/20)=4A+2JA−9J is integral, real-similar to a symmetric matrix through the positive definite square root of B. Its smallest eigenvalue is z=4lambda and lies in (−12,−8). Its algebraic multiplicity equals the nullity of H.

## 2. Cross-sign square necessity

The preceding balanced-class upper-bound paper proves, including for eight nodes of either sign, the necessary field condition R=(4/5)(lambda^2+lambda−1) square in F=Q(lambda). For completeness, the cross block is C=−J/9+sqrt(D') S/63 with D'=490+126t and S an integral sign matrix. Since D'/D=R and sqrt(D) in F, if R is nonsquare in F, conjugation in the quadratic extension changes the sign of the radical. Positive semidefiniteness of the full Gram gives range inclusions for C; conjugating the corresponding algebraic rank identities gives the same inclusions for its conjugate. Adding and subtracting show that e and S's columns are in the positive cell Gram range, and e and S's rows in the negative cell Gram range. Then each Gram kernel equals the corresponding least adjacency eigenspace, of multiplicities r_+,r_->=1. The eigenvalue lambda is an irrational algebraic integer by its strict interval (−3,−2), of degree d>=2. As e and S are rational, orthogonality to each least eigenspace forces orthogonality to all d conjugate eigenspaces. Hence rank C<=8−d max(r_+,r_-), whereas the Sylvester inequality applied to two coordinate matrices in seven dimensions gives rank C>=16−r_+−r_-−7. The difference is at least 1, contradiction.

Let f be the monic irreducible integer minimal polynomial of z, of degree d. Since R=(z^2+4z−16)/20, the square condition requires that the integer 5^d Norm_{F/Q}(z^2+4z−16) be a nonnegative square. This follows by taking rational norms of 5(z^2+4z−16)=(10 sqrt(R))^2. Reduce f modulo X^2+4X−16 to a+bX. The resultant norm is exactly a^2−4ab−16b^2, using the quadratic's trace −4 and product −16; the order of the resultant is immaterial because the other degree is two. This is a necessary integer test only, not a sufficient field-square test.

## 3. Conjugated mass excludes the non-adjacency survivors

If f does not divide the characteristic polynomial of 4A, then lambda is not an adjacency eigenvalue. The Gram kernel necessarily contains a vector w with nonzero sum: any nonzero kernel vector orthogonal to e would instead satisfy (A−lambda I)w=0. Choose such w in F^8 by linear algebra over F. For any node outside this sign cell, its Gram column is −e/9+sqrt(490−126 sqrt(t) rho_j) S_j/63. Orthogonality to w gives the radical exactly as 7(w^T e)/(w^T S_j) in F; the denominator is nonzero. Because every magnitude class has both signs, for each other squared magnitude s_j both radicals sqrt(490±126 sqrt(t s_j)) lie in F, implying s_j in F and, under each real field embedding sigma,

    0 <= t^sigma s_j^sigma <= (35/9)^2.

If −35<t^sigma<−35/81, every other s_j^sigma lies in (−35,0], and the conjugated total mass is at least 36/35>1. If t^sigma>35/15, all other s_j^sigma>=0 and the mass is at most 16/(35+t^sigma)+20/35<1. Both contradict the equality preserved under embeddings. Since t=(35−350/(2lambda+1)^2)/9, the first forbidden interval follows from −8<z^sigma<−4 or 0<z^sigma<4, and the second from z^sigma>8. Exact Sturm sequences detect these strict intervals for all real conjugates.

## 4. Exhaustive graph census and final rank obstruction

The finite verifier generates all unlabeled graphs through eight vertices by extending each representative by every possible subset of neighbors for the new vertex. For canonicalization it refines vertex colors starting from degree, iterating the sorted neighbor-color multiset; then takes the lexicographically least complete adjacency encoding over all within-cell permutations. Isomorphic graphs have identical ordered refinement data, and equal encodings supply an explicit isomorphism, so deduplication preserves exactly one representative of each isomorphism class. Counts at sizes 1 through 8 are 1,2,4,11,34,156,1044,12346.

For each graph the verifier computes the monic characteristic polynomial of M by exact Newton identities using integer power traces, then factors over Q. Integer matrix multiplication uses signed 64-bit entries safely: each row absolute sum of M is at most 72 and every power through eight has row absolute sum at most 72^8, so even the absolute sum of eight diagonal entries is less than 2^63. All subsequent arithmetic uses arbitrary-precision integers and rational fractions. The exact Sturm tests retain any irreducible factor with all roots real and smallest root in (−12,−8), and reject graphs having any root at or below −12. They deliberately need not verify that the retained factor contains the smallest root of the full polynomial; this can only overretain.

Of the graph/factor pairs, 579 survive the norm and interval conditions, 484 are rejected by the conjugated mass test applied only when f is not a factor of the characteristic polynomial of 4A. The remaining 95 records comprise 14 irreducible polynomials, all of degree two or four. For every remaining record the multiplicity of f is exactly one in *both* characteristic polynomials of M and 4A. Thus the same-sign cell has rank exactly seven, and its kernel is the lambda adjacency eigenspace: on an adjacency eigenvector v, PSD forces 0<=v^THv=−q(e^Tv)^2, hence e^Tv=0. The one-dimensional adjacency eigenspace lies in, and equals, the one-dimensional Gram kernel.

This holds for both signs, so e is orthogonal to each kernel and the sign matrix S has columns and rows orthogonal to the corresponding kernels from the cross-Gram range inclusion. Because S and e are rational and lambda has degree d>=2, their columns and rows are orthogonal to every conjugate adjacency eigenspace. Hence rank C<=8−d<=6, irrespective of whether the original square condition actually holds. But each coordinate matrix has rank seven in seven dimensions, so Sylvester gives rank C>=7+7−7=7. Contradiction. No computation of field squares or existence of graphs realizing the original geometry is necessary after the norm filter.

Therefore a balanced sixteen-node class is impossible. Together with the previous bound the maximum is fourteen. Three balanced half-class sizes sum to eighteen and are at most seven; their unordered possibilities are exactly (4,7,7), (5,6,7), (6,6,6).

## 5. Reproduction

Save the following standalone script as `verify_balanced16.py` and run `python3 verify_balanced16.py` with NumPy and SymPy installed. All root decisions, graph generation, integer traces, factors and norm filters are exact. The graph/factor pairs counted are necessary-condition records, not geometric designs.

```python
# Exact eight-node census. Requires Python 3, NumPy and SymPy.
from fractions import Fraction as F
from math import isqrt
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def rem(a,b):
 a=trim(a);b=trim(b)
 while len(a)>=len(b):
  q=F(a[-1],b[-1]);k=len(a)-len(b)
  for j,x in enumerate(b):a[k+j]-=q*x
  a=trim(a)
 return a
def evalp(a,x):
 y=0
 for c in reversed(a):y=y*x+c
 return y
def sign(x):return (x>0)-(x<0)
def variations(seq):
 s=[x for x in seq if x]
 return sum(a!=b for a,b in zip(s,s[1:]))
def sturmseq(a):
 p=trim(a);q=[i*c for i,c in enumerate(p)][1:];out=[p,q]
 while True:
  t=[-x for x in rem(out[-2],out[-1])]
  if not t:break
  out.append(t)
 return out
def sturm_inf(seq,direction):
 return variations(sign(p[-1])*(direction**(len(p)-1)) for p in seq)
def sturm_at(seq,x):
 return variations(sign(evalp(p,x)) for p in seq)
from itertools import permutations,product
from collections import defaultdict

def canon(a):
 n=len(a);c=[x.bit_count() for x in a]
 while True:
  v=[(c[i],tuple(sorted(c[j] for j in range(n) if a[i]>>j&1))) for i in range(n)]
  idx={x:i for i,x in enumerate(sorted(set(v)))};c0=[idx[x] for x in v]
  if len(set(c0))==len(set(c)):c=c0;break
  c=c0
 groups=[[i for i in range(n) if c[i]==j] for j in sorted(set(c))]
 best=None
 for blocks in product(*(permutations(g) for g in groups)):
  p=sum(blocks,());z=0
  for i in range(n):
   for j in range(i):z=(z<<1)|((a[p[i]]>>p[j])&1)
  if best is None or z<best:best=z
 return (tuple(map(len,groups)),best)

def generate(n):
 l=[(0,)]
 for k in range(1,n):
  d={}
  for a in l:
   for s in range(1<<k):
    b=tuple(x|(((s>>i)&1)<<k) for i,x in enumerate(a))+(s,)
    key=canon(b)
    if key not in d:d[key]=b
  l=list(d.values());print(k+1,len(l),flush=True)
 return l
import numpy as np, sympy as sp
from collections import Counter,defaultdict
from functools import lru_cache
x=sp.Symbol('x')
# Exact char poly via Newton with 64-bit powers; all row sums abs <=72,
# so abs(trace M^k) <=8*72^8 <2^63 for k<=8.
def cp(M):
 n=len(M); P=np.eye(n,dtype='int64');tr=[0];f=[1]
 for k in range(1,n+1):
  P=P@M;tr.append(int(np.trace(P)))
  v=-sum(f[j]*tr[k-j] for j in range(k));assert v%k==0;f.append(v//k)
 return tuple(f)

def normq(f):
 a,b=0,0
 for c in f:a,b=16*b+c,a-4*b
 return a*a-4*a*b-16*b*b

@lru_cache(None)
def test(f):
 seq=sturmseq(list(reversed(f)));left=sturm_inf(seq,-1);right=sturm_inf(seq,1)
 if left-right!=len(f)-1:return None
 # require smallest root in (-12,-8), with rational -12 or -8 impossible
 if sturm_at(seq,-12)!=left or sturm_at(seq,-8)==left or evalp(list(reversed(f)),-12)==0 or evalp(list(reversed(f)),-8)==0:return None
 N=5**(len(f)-1)*normq(f)
 if N<0 or isqrt(N)**2!=N:return None
 # Q>=0 for all conjugates can check radical endpoints rational coarse (or exact via resultant later).
 return seq

@lru_cache(None)
def factor(p):return [(tuple(map(int,g.all_coeffs())),r) for g,r in sp.Poly.from_list(p,x).factor_list()[1]]

surv=defaultdict(Counter);c=Counter()
graphs=generate(8);assert len(graphs)==12346
for a in graphs:
 A=np.array([[a[i]>>j&1 for j in range(8)] for i in range(8)],dtype='int64');M=4*A+2*A.sum(axis=0)-9
 p=cp(M);c['graphs']+=1
 # first check least root overall via cheap exact inertia or Sturm; factor skip if largest possible interval not relevant
 # numerical prefilter not needed, candidate factor exact roots; verify no other factor with lower roots by Sturm.
 fac=factor(p)
 for f,r in fac:
  seq=test(f)
  if seq is None:continue
  # Ensure no roots <= -12 anywhere; if candidate f contains least root uncertain compare via exact isolation later.
  if any(sturm_at(sturmseq(list(reversed(g))),-12)!=sturm_inf(sturmseq(list(reversed(g))),-1) or evalp(list(reversed(g)),-12)==0 for g,h in fac):continue
  c['norm pass']+=1
  # conservatively retain all candidates in interval; mass test only when eigenvalue not shared with 4A
  acp=cp(4*A); ar=dict(factor(acp)).get(f,0);common=bool(ar)
  bad=(sturm_at(seq,-8)>sturm_at(seq,-4) or sturm_at(seq,0)>sturm_at(seq,4) or sturm_at(seq,8)>sturm_inf(seq,1))
  if not common and bad:c['mass reject']+=1;continue
  surv[f][(common,r,ar)]+=1
print(c,'surv polynomials',len(surv))
for f,h in sorted(surv.items()):
 print(f,h)
 assert len(f)>2 and set(h)=={(True,1,1)}
assert c==Counter({"graphs":12346,"norm pass":579,"mass reject":484})
assert len(surv)==14 and sum(sum(h.values()) for h in surv.values())==95
print("All 95 surviving records have simple shared irrational eigenvalues; cross-rank contradiction. No possible balanced 16-node class.")

```

Expected output:

```text
2 2
3 4
4 11
5 34
6 156
7 1044
8 12346
Counter({'graphs': 12346, 'norm pass': 579, 'mass reject': 484}) surv polynomials 14
(1, 4, -64) Counter({(True, 1, 1): 7})
(1, 4, -64, 0, 256) Counter({(True, 1, 1): 2})
(1, 4, -48) Counter({(True, 1, 1): 21})
(1, 4, -48, -64, 256) Counter({(True, 1, 1): 1})
(1, 8, -80, -384, 1024) Counter({(True, 1, 1): 1})
(1, 8, -64, -320, 256) Counter({(True, 1, 1): 1})
(1, 8, -64, -320, 1280) Counter({(True, 1, 1): 1})
(1, 8, -48, -320, 256) Counter({(True, 1, 1): 6})
(1, 8, -48, -192, 512) Counter({(True, 1, 1): 3})
(1, 8, -32) Counter({(True, 1, 1): 37})
(1, 8, -32, -192, 256) Counter({(True, 1, 1): 3})
(1, 12, -16, -448, -768) Counter({(True, 1, 1): 3})
(1, 12, -16, -192, 256) Counter({(True, 1, 1): 3})
(1, 12, 0, -256, -256) Counter({(True, 1, 1): 6})
All 95 surviving records have simple shared irrational eigenvalues; cross-rank contradiction. No possible balanced 16-node class.

```


# Part III. Sparse halves

---

## Source: [g2-sparse-half-minimum-061.md](g2-sparse-half-minimum-061.md)

Source blob: `731581c57e0937b84a5b0ec0e2cad1ae249c1323`.

# Continuous G₂ sparse-half certificate at capacity floor 0.061

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0615 paper](g2-sparse-half-minimum-0615.md). For every real vector $w$ with $w_v ≥ 61/1000 = 0.061$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0615**, whose 1,669,229-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(268/262)^{11} ≈ 1.2828$, roughly 28.3%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 610 and use the upper gates

```
U = (1304,1304,1061,1468,1061,1061,1061,1061,1061,1061,1468,1061).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 610 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,580. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[610,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 615, apply the previously proved floor-0.0615 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 610² = 2,232,600, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 2,357,819 |
| Directly certified leaves | 982,165 |
| Leaves inherited from previous 0.0615 theorem | 196,745 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,580 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-061.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-061.cpp -o verify-g2-minimum-061
./verify-g2-minimum-061
```

The only logical proof dependency is the prior published floor-0.0615 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=610,previous=615;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1304,1304,1061,1468,1061,1061,1061,1061,1061,1061,1468,1061}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==2357819&&direct==982165&&inherited==196745&&empty==0&&largest==1999999&&max_gate==1999580);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-0605.md](g2-sparse-half-minimum-0605.md)

Source blob: `794e0d680002a2965675e344cb02b91351ba1f26`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0605

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.061 paper](g2-sparse-half-minimum-061.md). For every real vector $w$ with $w_v ≥ 121/2000 = 0.0605$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.061**, whose 2,357,819-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(274/268)^{11} ≈ 1.2758$, roughly 27.6%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 605 and use the upper gates

```
U = (1330,1330,1075,1479,1075,1075,1075,1075,1075,1075,1479,1075).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 605 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,525. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[605,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 610, apply the previously proved floor-0.061 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 605² = 2,196,150, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 3,274,277 |
| Directly certified leaves | 1,367,882 |
| Leaves inherited from previous 0.061 theorem | 269,257 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,525 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0605.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-0605.cpp -o verify-g2-minimum-0605
./verify-g2-minimum-0605
```

The only logical proof dependency is the prior published floor-0.061 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=605,previous=610;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1330,1330,1075,1479,1075,1075,1075,1075,1075,1075,1479,1075}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==3274277&&direct==1367882&&inherited==269257&&empty==0&&largest==1999999&&max_gate==1999525);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```



---

## Source: [g2-sparse-half-minimum-060.md](g2-sparse-half-minimum-060.md)

Source blob: `8fa4d053695c9039556b5b373fbdb06865d006da`.

# Continuous G₂ sparse-half certificate at capacity floor 0.060

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0605 paper](g2-sparse-half-minimum-0605.md). For every real vector $w$ with $w_v ≥ 3/50 = 0.060$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0605**, whose 3,274,277-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(280/274)^{11} ≈ 1.2691$, roughly 26.9%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 600 and use the upper gates

```
U = (1356,1356,1089,1489,1089,1089,1089,1089,1089,1089,1489,1089).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 600 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,800. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[600,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 605, apply the previously proved floor-0.0605 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 600² = 2,160,000, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 4,588,839 |
| Directly certified leaves | 1,949,066 |
| Leaves inherited from previous 0.0605 theorem | 345,354 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,800 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-060.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-060.cpp -o verify-g2-minimum-060
./verify-g2-minimum-060
```

The only logical proof dependency is the prior published floor-0.0605 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=600,previous=605;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1356,1356,1089,1489,1089,1089,1089,1089,1089,1089,1489,1089}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==4588839&&direct==1949066&&inherited==345354&&empty==0&&largest==1999999&&max_gate==1999800);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-0595.md](g2-sparse-half-minimum-0595.md)

Source blob: `78eef29468b7a1bbe9e95fdb584f00b413ce3f68`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0595

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.060 paper](g2-sparse-half-minimum-060.md). For every real vector $w$ with $w_v ≥ 119/2000 = 0.0595$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.060**, whose 4,588,839-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(286/280)^{11} ≈ 1.2627$, roughly 26.3%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 595 and use the upper gates

```
U = (1382,1382,1103,1500,1103,1103,1103,1103,1103,1103,1500,1103).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 595 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,795. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[595,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 600, apply the previously proved floor-0.060 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 595² = 2,124,150, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 6,088,135 |
| Directly certified leaves | 2,542,613 |
| Leaves inherited from previous 0.060 theorem | 501,455 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,795 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0595.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-0595.cpp -o verify-g2-minimum-0595
./verify-g2-minimum-0595
```

The only logical proof dependency is the prior published floor-0.060 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=595,previous=600;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1382,1382,1103,1500,1103,1103,1103,1103,1103,1103,1500,1103}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==6088135&&direct==2542613&&inherited==501455&&empty==0&&largest==1999999&&max_gate==1999795);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```

---

## Source: [g2-sparse-half-minimum-059.md](g2-sparse-half-minimum-059.md)

Source blob: `6a50136621ef6e3e6fd36880a81615134cacaecf`.

# Continuous G₂ sparse-half certificate at capacity floor 0.059

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0595 paper](g2-sparse-half-minimum-0595.md). For every real vector $w$ with $w_v ≥ 59/1000 = 0.059$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0595**, whose 6,088,135-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(292/286)^{11} ≈ 1.2566$, roughly 25.7%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 590 and use the upper gates

```
U = (1407,1407,1117,1511,1117,1117,1117,1117,1117,1117,1511,1117).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 590 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,510. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[590,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 595, apply the previously proved floor-0.0595 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 590² = 2,088,600, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 7,764,093 |
| Directly certified leaves | 3,090,174 |
| Leaves inherited from previous 0.0595 theorem | 791,873 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,510 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-059.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-059.cpp -o verify-g2-minimum-059
./verify-g2-minimum-059
```

The only logical proof dependency is the prior published floor-0.0595 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=590,previous=595;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1407,1407,1117,1511,1117,1117,1117,1117,1117,1117,1511,1117}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==7764093&&direct==3090174&&inherited==791873&&empty==0&&largest==1999999&&max_gate==1999510);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-0585.md](g2-sparse-half-minimum-0585.md)

Source blob: `36b09f1107e5367b7773849eb69a132a3c53a405`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0585

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.059 paper](g2-sparse-half-minimum-059.md). For every real vector $w$ with $w_v ≥ 117/2000 = 0.0585$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.059**, whose 7,764,093-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(298/292)^{11} ≈ 1.2507$, roughly 25.1%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 585 and use the upper gates

```
U = (1433,1433,1131,1521,1131,1131,1131,1131,1131,1131,1521,1131).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 585 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,998,945. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[585,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 590, apply the previously proved floor-0.059 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 585² = 2,053,350, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 10,291,807 |
| Directly certified leaves | 4,064,779 |
| Leaves inherited from previous 0.059 theorem | 1,081,125 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,998,945 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0585.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-0585.cpp -o verify-g2-minimum-0585
./verify-g2-minimum-0585
```

The only logical proof dependency is the prior published floor-0.059 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=585,previous=590;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1433,1433,1131,1521,1131,1131,1131,1131,1131,1131,1521,1131}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==10291807&&direct==4064779&&inherited==1081125&&empty==0&&largest==1999999&&max_gate==1998945);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-058.md](g2-sparse-half-minimum-058.md)

Source blob: `bd30e024c00c87e81f2552c8d652dd112df3b647`.

# Continuous G₂ sparse-half certificate at capacity floor 0.058

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0585 paper](g2-sparse-half-minimum-0585.md). For every real vector $w$ with $w_v ≥ 29/500 = 0.058$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0585**, whose 10,291,807-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(304/298)^{11} ≈ 1.2452$, roughly 24.5%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 580 and use the upper gates

```
U = (1458,1458,1144,1531,1144,1144,1144,1144,1144,1144,1531,1144).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 580 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,840. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[580,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 585, apply the previously proved floor-0.0585 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least six edges, its saturated edge cost is at least 6 × 580² = 2,018,400, exceeding the threshold; such masks need not be tried. The code filters by this elementary bound. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 13,577,203 |
| Directly certified leaves | 5,342,331 |
| Leaves inherited from previous 0.0585 theorem | 1,446,271 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,840 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-058.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-058.cpp -o verify-g2-minimum-058
./verify-g2-minimum-058
```

The only logical proof dependency is the prior published floor-0.0585 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=580,previous=585;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1458,1458,1144,1531,1144,1144,1144,1144,1144,1144,1531,1144}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==13577203&&direct==5342331&&inherited==1446271&&empty==0&&largest==1999999&&max_gate==1999840);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-0575.md](g2-sparse-half-minimum-0575.md)

Source blob: `c4e17a75634f72ecac37c867c8c4a3556d68a832`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0575

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.058 paper](g2-sparse-half-minimum-058.md). For every real vector $w$ with $w_v ≥ 23/400 = 0.0575$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.058**, whose 13,577,203-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(310/304)^{11} ≈ 1.2399$, roughly 24.0%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 575 and use the upper gates

```
U = (1483,1483,1158,1544,1158,1158,1158,1158,1158,1158,1544,1158).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 575 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,914. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[575,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 580, apply the previously proved floor-0.058 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least seven edges, its saturated edge cost is at least 7 × 575² = 2,314,375, exceeding the threshold; such masks need not be tried. Six edges give only 6 × 575² = 1,983,750, so six-edge masks are now admitted. The code filters by the actual bound, retaining 2,167 candidate masks. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 16,389,563 |
| Directly certified leaves | 6,131,079 |
| Leaves inherited from previous 0.058 theorem | 2,063,703 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,914 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0575.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-0575.cpp -o verify-g2-minimum-0575
./verify-g2-minimum-0575
```

The only logical proof dependency is the prior published floor-0.058 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=575,previous=580;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1483,1483,1158,1544,1158,1158,1158,1158,1158,1158,1544,1158}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==16389563&&direct==6131079&&inherited==2063703&&empty==0&&largest==1999999&&max_gate==1999914);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-057.md](g2-sparse-half-minimum-057.md)

Source blob: `ef9f14a6ebaa91d6df79bf5175d5faa359b62b6c`.

# Continuous G₂ sparse-half certificate at capacity floor 0.057

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0575 paper](g2-sparse-half-minimum-0575.md). For every real vector $w$ with $w_v ≥ 57/1000 = 0.057$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0575**, whose 16,389,563-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(316/310)^{11} ≈ 1.2348$, roughly 23.5%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 570 and use the upper gates

```
U = (1508,1508,1171,1562,1171,1171,1171,1171,1171,1171,1562,1171).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 570 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,998,990. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[570,U]$ intersected with the normalized simplex remains.

For every closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using the normalization. Write $L$ for the sum of the lower bounds, and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point of the original box remains in the tightened box. Whenever all entries of $g$ are at least 575, apply the previously proved floor-0.0575 theorem. This requires only the capacities and normalization assumptions in that theorem; no inference from numerical sampling is used.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine distinct saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption that every optimum has that form. If the mask induces at least seven edges, its saturated edge cost is at least 7 × 570² = 2,274,300, exceeding the threshold; such masks need not be tried. Six edges give only 6 × 570² = 1,949,400, so six-edge masks remain admitted. The code filters by the actual bound, retaining 2,167 candidate masks. Any accepted half is separately checked against the complete edge list and the lower capacities. It fits every real capacity vector in the box and certifies that box.

If neither the inherited proof nor a direct half applies, split on the first longest tightened coordinate, at the integer midpoint; retaining the midpoint in both children yields a continuous cover of the entire parent box. No discretization of the underlying capacity vector is made. Visits stop only when all boxes have closed. Each internal node has exactly two children, giving the additional tree-accounting check

`nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The fresh subset-mass/edge-cost dynamic-programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 21,903,579 |
| Directly certified leaves | 8,489,174 |
| Leaves inherited from previous 0.0575 theorem | 2,462,616 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,998,990 |

The second implementation below reconstructs every witness by direct sums over saturated vertices and the edge list, rather than subset mass and edge-cost dynamic programming. It also uses a hard-coded graph edge list rather than the construction loop. Every witness is checked independently. Both implementations use the same deterministic bisection and mask ordering, and therefore the same exact census. Both completed with exactly matching counts. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-057.cpp` and run:
```sh
g++ -O3 -std=c++17 verify-g2-minimum-057.cpp -o verify-g2-minimum-057
./verify-g2-minimum-057
```

The only logical proof dependency is the prior published floor-0.0575 theorem linked above (whose exact standalone verifier remains in the earlier paper). Run that predecessor as well when independently verifying the proof chain. The present script checks the new gates and all new boxes, and its final assertion checks the exact census.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=570,previous=575;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1508,1508,1171,1562,1171,1171,1171,1171,1171,1171,1562,1171}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==21903579&&direct==8489174&&inherited==2462616&&empty==0&&largest==1999999&&max_gate==1998990);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-0565.md](g2-sparse-half-minimum-0565.md)

Source blob: `603b0f257baedf70789245626b4167194c474cba`.

# Continuous G₂ sparse-half certificate at capacity floor 0.0565

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.057 paper](g2-sparse-half-minimum-057.md). For every real vector $w$ with $w_v ≥ 113/2000 = 0.0565$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.057**, whose 21,903,579-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(322/316)^{11} ≈ 1.2299$, roughly 23.0%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 565 and use the upper gates

```
U = (1532,1532,1184,1579,1184,1184,1184,1184,1184,1184,1579,1184).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 565 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,999,535. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[565,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 570, apply the prior floor-0.057 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least seven edges have cost at least 7 × 565² = 2,234,575, above threshold; six edges give only 1,915,350, so six-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 26,279,597 |
| Directly certified leaves | 9,780,903 |
| Leaves inherited from previous 0.057 theorem | 3,358,896 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,999,535 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. The primary was resumed from an exact frontier checkpoint after a runtime interruption; the direct-sum replay was restarted from the root and does not depend on that checkpoint. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-0565.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-0565.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.057 theorem. Re-run its standalone verifier when independently checking the full proof chain.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=565,previous=570;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1532,1532,1184,1579,1184,1184,1184,1184,1184,1184,1579,1184}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==26279597&&direct==9780903&&inherited==3358896&&empty==0&&largest==1999999&&max_gate==1999535);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


---

## Source: [g2-sparse-half-minimum-056.md](g2-sparse-half-minimum-056.md)

Source blob: `ba89c28c27311ee3e9eee0748a5b98cb27673acb`.

# Continuous G₂ sparse-half certificate at capacity floor 0.056

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

**Theorem.** Let G₂ be the twelve-vertex graph previously studied in [the support-census paper](g2-independent-deletion-sparse-half-coverage.md) and [the prior floor-0.0565 paper](g2-sparse-half-minimum-0565.md). For every real vector $w$ with $w_v ≥ 7/125 = 0.056$ for each coordinate and total mass one, there exists a fractional half $h$ with $0 ≤ h_v ≤ w_v$ and total mass $1/2$, whose induced edge cost satisfies

`c(h) = Σ_(uv∈E(G₂)) h_u h_v < 1/50.`

This strengthens the independently checked continuous floor **0.0565**, whose 26,279,597-node complete proof is in the predecessor paper. The normalized all-coordinate-floor region expands by $(328/322)^{11} ≈ 1.2252$, roughly 22.5%, relative to that floor. This is a theorem on the specified twelve-vertex graph and a restricted continuous capacity region. It does not settle arbitrary G₂ weights or [Erdős problem 128](https://www.erdosproblems.com/128).

## Graph and continuous certificate

The vertices 0–4 form a cycle; shadow $5+i$ meets the outer vertices $i+1$ and $i-1$ modulo 5; vertex 10 meets all shadows; vertex 11 meets 3, 5, 6, 8. The verifier lists all 24 edges.

Scale capacities and half coordinates by 10,000. The normalized capacity sum is 10,000, the half sum is 5,000, and a strict half-cost certificate is an integer numerator below 2,000,000, over the denominator 100,000,000. Input capacities may remain arbitrary real numbers; integrality applies only to box bounds and explicitly constructed half witnesses.

Set the common lower bound to 560 and use the upper gates

```
U = (1557,1557,1197,1597,1197,1197,1197,1197,1197,1197,1597,1197).
```

For each coordinate $i$, form the integer capacity vector having $U_i$ in that coordinate and 560 elsewhere. The verifier constructs an explicit feasible half for this vector and checks its mass, nonnegativity, componentwise bounds, and all edge products. The maximum gate witness cost numerator is 1,998,640. Any real capacity vector at or above that coordinate gate and the common floor admits the same half. Therefore only the closed box $[560,U]$ intersected with the normalized simplex remains.

For each closed capacity box $[l,u]$, reject it as empty if its lower-bound sum exceeds 10,000 or its upper-bound sum is less than 10,000. Otherwise tighten each lower and upper bound using normalization. Write $L$ for the sum of the lower bounds and $H$ for the sum of the upper bounds:

```
g_i = max(l_i, 10000 - H + u_i)
b_i = min(u_i, 10000 - L + l_i)
```

Every feasible point remains in the tightened box. Whenever all entries of $g$ are at least 565, apply the prior floor-0.0565 theorem.

Otherwise the direct verifier searches for a half $x$ under the tightened lower vector $g$. Each candidate fills a set of four to nine saturated coordinates and at most one additional partial coordinate. Four-to-nine is a sufficient search family, not an assumption of optimality. Masks with at least seven edges have cost at least 7 × 560² = 2,195,200, above threshold; six edges give only 1,881,600, so six-edge masks remain admitted. Filtering by the actual bound retains 2,167 candidate masks. Each accepted witness is independently checked against all edges, its mass, and the lower capacities. It fits every real capacity in the box.

When neither inheritance nor a direct witness applies, split on the first longest tightened coordinate at the integer midpoint, retaining the midpoint in both children. This covers the continuous box without discretizing the underlying capacity vector. A completed binary tree obeys `nodes + 1 = 2 × (direct + inherited + empty)`.

## Exact outcome

The subset-mass/edge-cost dynamic programming verifier completed the entire tree:

| Measure | Verified count |
|---|---:|
| Visited boxes | 33,904,865 |
| Directly certified leaves | 12,430,051 |
| Leaves inherited from previous 0.0565 theorem | 4,522,382 |
| Empty leaves | 0 |
| Unresolved/pending boxes | 0 |
| Largest directly certified cost numerator | 1,999,999 |
| Largest single-coordinate gate cost numerator | 1,998,640 |

The direct-sum replay below reconstructs all witnesses by direct sums over saturated vertices and the edge list, independent of the subset DP implementation. It uses the same deterministic bisection and ordering. Both completed with exact matching counts. Both runs started from the root; the independent implementation additionally wrote atomic frontier checkpoints and recomputed the upper gates from its own direct-sum witness routine. Those gates matched the primary gates exactly. This is independent computational reconstruction, not external peer review.

## Reproduction

Save the following as `verify-g2-minimum-056.cpp`; compile `g++ -O3 -std=c++17 verify-g2-minimum-056.cpp -o verifier` and execute `./verifier`. No external library is required. The only logical proof dependency is the previous floor-0.0565 theorem. Re-run its standalone verifier when independently checking the full proof chain.

```cpp
#include <iostream>
#include <vector>
#include <array>
#include <algorithm>
#include <numeric>
#include <cassert>
#include <chrono>
using W=std::array<int,12>;
struct Interval{W lower,upper;};
struct Choice{int mask;std::vector<int> saturated;std::vector<std::pair<int,int>> internal;};
const int threshold=2000000,total=10000,half=5000,base=560,previous=565;
const std::vector<std::pair<int,int>> edges={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
int main(){
 bool A[12][12]={}; for(auto [i,j]:edges){assert(i!=j&&!A[i][j]);A[i][j]=A[j][i]=true;}
 std::vector<Choice> all;
 for(int m=0;m<4096;++m){
  Choice c;c.mask=m;for(int i=0;i<12;++i)if(m>>i&1)c.saturated.push_back(i);
  if(c.saturated.size()<4||c.saturated.size()>9)continue;
  for(auto [i,j]:edges)if((m>>i&1)&&(m>>j&1))c.internal.emplace_back(i,j);
  if(c.internal.size()*base*base<threshold)all.push_back(c);
 }
 std::sort(all.begin(),all.end(),[](auto&a,auto&b){return a.internal.size()!=b.internal.size()?a.internal.size()<b.internal.size():a.mask<b.mask;});
 auto feasible=[&](const W&w){
  int maxw=*std::max_element(w.begin(),w.end());
  if(std::accumulate(w.begin(),w.end(),0)<half)return -1;
  for(const auto &c:all){
   int r=half;for(auto i:c.saturated)r-=w[i];
   if(r<0||r>maxw)continue;
   int q=0;for(auto [i,j]:c.internal)q+=w[i]*w[j];
   if(q>=threshold)continue;
   for(int p=0;p<12;++p)if(!(c.mask>>p&1)&&r<=w[p]){
    int d=0;for(auto i:c.saturated)if(A[i][p])d+=w[i];
    if(q+r*d>=threshold)continue;
    W x{};for(int i:c.saturated)x[i]=w[i];x[p]=r;
    int check=0;for(auto [i,j]:edges)check+=x[i]*x[j];
    assert(check==q+r*d&&std::accumulate(x.begin(),x.end(),0)==half);
    for(int i=0;i<12;++i)assert(x[i]>=0&&x[i]<=w[i]);
    return check;
   }
  }return -1;
 };
 W lower,upper={1557,1557,1197,1597,1197,1197,1197,1197,1197,1197,1597,1197}; lower.fill(base);
 int max_gate=0;
 for(int i=0;i<12;++i){W w=lower;w[i]=upper[i];int c=feasible(w);assert(c>=0&&c<threshold);max_gate=std::max(max_gate,c);}
 std::vector<Interval> queue{{lower,upper}};
 long long nodes=0,direct=0,inherited=0,empty=0;
 int largest=0;
 while(queue.size()){
  auto box=queue.back();queue.pop_back();++nodes;
  auto a=box.lower,b=box.upper;
  int L=std::accumulate(a.begin(),a.end(),0),H=std::accumulate(b.begin(),b.end(),0);
  if(L>total||H<total){++empty;continue;}
  W g,h;
  for(int i=0;i<12;++i){g[i]=std::max(a[i],total-H+b[i]);h[i]=std::min(b[i],total-L+a[i]);}
  if(*std::min_element(g.begin(),g.end())>=previous){++inherited;continue;}
  int z=feasible(g);if(z>=0){largest=std::max(largest,z);++direct;continue;}
  int j=0;for(int i=1;i<12;++i)if(h[i]-g[i]>h[j]-g[j])j=i;
  assert(h[j]-g[j]>1);
  int mid=(h[j]+g[j])/2;
  Interval right={g,h},left={g,h};right.lower[j]=mid;left.upper[j]=mid;
  queue.push_back(right);queue.push_back(left);
 }
 assert(nodes==33904865&&direct==12430051&&inherited==4522382&&empty==0&&largest==1999999&&max_gate==1998640);
 std::cout<<nodes<<" "<<direct<<" "<<inherited<<" "<<empty<<" "<<largest<<" max_gate "<<max_gate<<"\n";
}
```


# Part IV. Minimum overlap

---

## Source: [nine-run-overlap-bound-2-to-36.md](nine-run-overlap-bound-2-to-36.md)

Source blob: `6d125ba7196e301b14df70d58ba07781cc51fb34`.

# Continuous nine-run overlap bound with lengths 2 through 36

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with every real run length in [2,36], the maximum cross-color overlap under a real translation of one color is at least 25 (25/64 normalized by the length of each color class). Unrestricted Erdős #36 remains open.

## Proof

Use the [minimum length four theorem](nine-run-overlap-minimum-length-4.md) and the independently replayed [2–34 theorem](nine-run-overlap-bound-2-to-34.md). They are the prerequisites for the inherited boxes, not results being proved again here.

Assume, after swapping colors if necessary, that the first and last runs are in the first color. The five run lengths of the first color sum to 64, and the four of the second color sum to 64. Let the seven internal cumulative prefixes within the two banks be the coordinates. Round each internal prefix to the nearest even integer with a common monotone tie rule (e.g., ties upward), fixing the bank endpoints 0 and 64. Rounding commutes with translations by even integers. Therefore consecutive prefixes with difference in [2,36] have a rounded difference in the same interval: monotonicity applied to the preceding prefix plus 2 or 36 gives the respective bound. Every real feasible profile is covered by a closed radius-one box centered at one of the rounded profiles. Enumeration yields 27,890 five-run banks and 3,351 four-run banks, hence 93,459,390 centers.

Both actual and center profiles have bank sums 64. The difference between any actual run length and its center run length is at most 2 (at most 1 for a gap adjoining a fixed bank endpoint). Hence a box inherits the prior minimum-four theorem if the center minimum is at least 6, or inherits the cap-34 theorem if the center maximum is at most 32, on the feasible subset of the present domain. These two inheritance conditions are applied uniformly; previously closed interior boxes are counted but not certified again.

For the other boxes let E_i, i=0,...,9, be the alternating interval endpoints, affine in the seven bank prefixes. Candidate translations are t=E_p-E_r, where 0<=p<=9, 1<=r<=8 and p+r is odd. Exactly forty indexed candidates are used; no exhaustiveness assertion is required. For even i=0,2,...,8 and odd j=1,3,...,7, the translated interval intersection length is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

This follows by subtracting the greater left endpoint from the lesser right endpoint and taking the positive part. Summing the twenty intersections counts the cross-color overlap because intervals of each color have disjoint interiors.

An affine form f throughout a box centered at X with radius R satisfies f(Y)>=f(X)-R||grad f||_1. Each candidate shift depends affinely on the prefixes; applying this bound to each of the four affine arguments of each intersection, then summing positive parts of the minima, gives a uniform lower bound for that candidate.

If the direct test fails, rank candidate shifts by actual overlap at the center and take the best four with center value at least 25. At each of these candidates, select the interval pairs with strictly positive center overlap. The sum of the selected **unclipped** four-way affine minima is concave as a function of the prefixes, and pointwise no greater than the true overlap (because discarded terms are nonnegative and clipping is upward). Every point in the cube is a convex combination of its 128 corners; thus a minimum of at least 25 among all those corner evaluations proves the candidate uniformly, including the feasible subset of a box with some infeasible corners. If this coupled test also fails, split each of the seven coordinates into two closed half-radius intervals, yielding 128 children covering the parent. Both evaluators implement a further quarter-radius split, but none is needed in this replay.

The exact arithmetic uses quarter-length units: integer endpoint coordinates, radii 4, 2 and 1, and the threshold 100. These certificates and the exhaustive box census establish the continuous bound.

## Two implementation replays

The first evaluator derives endpoint coefficients from the number of completed runs in each color, following the cap-34 routine adapted only to the new cap, inherited cap, and enumeration size. The second independently enumerates the banks by explicit nested loops, implements endpoints by direct formulas, computes gradients from explicit endpoint masks, and evaluates the four overlap arguments directly. The two independently written implementations agree on each of 56 contiguous tranches, and a separate Python census audit reconciles their results.

| Disposition | Count |
|---|---:|
| Centers | 93,459,390 |
| Inherited from prior proofs | 67,295,410 |
| Direct certificates | 26,094,098 |
| Coupled certificates | 69,607 |
| Split radius-one boxes | 275 |
| Half-radius children | 35,200 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

Combining with the minimum-four theorem, cases outside this union have minimum below 2, or maximum above 36 and minimum below 4. Nothing here proves the unrestricted nine-run family, an unrestricted number of runs, or full Erdős #36.

## Reproduce

Save the two source blocks and audit below to the indicated filenames. Both exact implementations can be executed with a C++17 compiler:

```sh
g++ -O3 -std=c++17 cap36.cpp -o cap36
g++ -O3 -std=c++17 cap36-independent.cpp -o cap36-independent
./cap36 0 27890 500 > cap36-primary.jsonl
./cap36-independent 0 27890 500 > cap36-independent.jsonl
python3 audit_cap36.py
```

Both executables return nonzero on unresolved boxes, and the audit requires the exact expected census, tranche continuity, and identical partitions. Compilation and execution speed are not mathematical claims.

### Primary verifier (cap36.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <chrono>
using namespace std;
// Independent C++ replay. All endpoint/prefix coordinates in quarter-length units.
// The radius-one, half-radius, quarter-radius boxes have radii 4,2,1 respectively.
// Inheritance: known cap34 and min4 results, requiring center max<=32 or min>=6.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<2||remaining>36)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=2;x<=36;x+=2){if(remaining-x<2*(n-depth-1)||remaining-x>36*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
}
int coeff[10][7]{},constant[10]{};
E endp(V7 const& x){
  E y{};
  for(int i=0;i<10;i++) {y[i]=constant[i]; for(int k=0;k<7;k++)y[i]+=coeff[i][k]*x[k];}
  return y;
}
struct F {int a,b,s,w;};
using Term=array<F,4>;
struct Sh{int p,r;array<Term,20> ts;};
vector<Sh> S;
void setup(){
  // Derive from how many of each color have ended, independent of published masks.
  for(int i=0;i<10;i++){
    int a=(i+1)/2,b=i/2;
    if(a==5)constant[i]+=256;else if(a)coeff[i][a-1]=1;
    if(b==4)constant[i]+=256;else if(b)coeff[i][b+3]=1;
  }
  for(int p=0;p<10;p++)for(int r=1;r<9;r++)if((p+r)%2){
    Sh sh;sh.p=p;sh.r=r;int u=0;
    for(int i=0;i<10;i+=2)for(int j=1;j<8;j+=2){
      Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
      for(F& f:t)for(int k=0;k<7;k++)f.w+=abs(coeff[f.a][k]-coeff[f.b][k]+f.s*(coeff[p][k]-coeff[r][k]));
      sh.ts[u++]=t;
    }
    S.push_back(sh);
  }
  assert(S.size()==40);
}
// Direct certificate: each affine term lower-bounded by center value minus radius times coefficient L1.
bool simple(E const& e,int R){
  for(auto& sh:S){int total=0,t=e[sh.p]-e[sh.r];for(auto& term:sh.ts){
    int m=100000;for(F f:term){int q=e[f.a]-e[f.b]+f.s*t-R*f.w;if(q<m)m=q;if(m<=0)break;}
    if(m>0)total+=m;if(total>=100)return true;
  }}return false;
}
bool coupled(V7 const& x,E const& e,int R){
  struct Rank {int z,idx;uint32_t mask;};
  vector<Rank> ranks;
  for(int k=0;k<(int)S.size();k++){
    Sh const& sh=S[k];int t=e[sh.p]-e[sh.r],z=0;uint32_t msk=0;
    for(int u=0;u<20;u++){int m=100000; for(F f:sh.ts[u])m=min(m,e[f.a]-e[f.b]+f.s*t); if(m>0){z+=m;msk|=1u<<u;}}
    if(z>=100)ranks.push_back({z,k,msk});
  }
  stable_sort(ranks.begin(),ranks.end(),[](auto& a,auto& b){return a.z>b.z;});
  for(int k=0;k<min(4,(int)ranks.size());k++){
    auto rk=ranks[k]; Sh const& sh=S[rk.idx];bool ok=true;
    for(int m=0;m<128;m++){
      V7 v=x;for(int j=0;j<7;j++)v[j]+=((m>>j)&1)?R:-R;
      E y=endp(v);int t=y[sh.p]-y[sh.r],sum=0;
      for(int u=0;u<20;u++)if(rk.mask>>u&1u){int a=100000;for(F f:sh.ts[u])a=min(a,y[f.a]-y[f.b]+f.s*t);sum+=a;}
      if(sum<100){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}
int check(V7 const& x,int R){ E e=endp(x); if(simple(e,R))return 1; if(coupled(x,e,R))return 2; return 0; }
struct Stat{
  uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;
  void print(int a,int b) const {
   cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<centers<<",\"inherited\":"<<inherited<<",\"direct\":"<<direct<<",\"couple\":"<<couple<<",\"split\":"<<split<<",\"half\":"<<half<<",\"halfres\":"<<halfres<<",\"quarter\":"<<quarter<<",\"unresolved\":"<<unresolved<<"}"<<endl;
   assert(centers==inherited+direct+couple+split && half==128*split && quarter==128*halfres);
  }
};
void quarter(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?1:-1;st.quarter++;if(!check(y,1)){st.unresolved++;if(st.unresolved==1){cerr<<"UNRESOLVED ";for(int z:y)cerr<<z<<" ";cerr<<endl;}}}}
void half(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?2:-2;st.half++;if(!check(y,2)){st.halfres++;quarter(y,st);}}}
int main(int argc,char**argv) {
  vector<int> a; gen(5,0,64,a,P); gen(4,0,64,a,Q);setup();
  cerr<<"banks "<<P.size()<<" "<<Q.size()<<" census "<<P.size()*Q.size()<<endl;
  assert(P.size()*Q.size()==93459390ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>=6||max(a.hi,b.hi)<=32){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Independent verifier (cap36-independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
// Independent implementation: explicit prefix masks and endpoint formulas,
// quarter-unit endpoint coordinates. Cap34 and minimum4 previously proved.
using Prefix=array<int,7>; using End=array<int,10>;
struct Bank5{array<int,5>a;int lo,hi;array<int,4>x;};
struct Bank4{array<int,4>a;int lo,hi;array<int,3>x;};
vector<Bank5>P;vector<Bank4>Q;
template<size_t N>int mn(array<int,N>const&a){return *std::min_element(a.begin(),a.end());}
template<size_t N>int mx(array<int,N>const&a){return *std::max_element(a.begin(),a.end());}
void banks(){
 for(int a=2;a<=36;a+=2)for(int b=2;b<=36;b+=2)for(int c=2;c<=36;c+=2){
   int d=64-a-b-c;
   if(d>=2&&d<=36){array<int,4> z={a,b,c,d};Q.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d)}});}
   for(d=2;d<=36;d+=2){int e=64-a-b-c-d;if(e<2||e>36)continue;array<int,5>z={a,b,c,d,e};P.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d-e),4*(64-e)}});}
 }
 assert(P.size()==27890&&Q.size()==3351);
}
End endpoints(Prefix const& x){
 int a=x[0],b=x[1],c=x[2],d=x[3],e=x[4],f=x[5],g=x[6];
 return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+256,512};
}
constexpr array<int,10> mask={0,1,17,18,34,36,68,72,8,0};
int norm(int a,int b,int p,int r,int sign){
 int z=0;
 for(int bit=0;bit<7;bit++) z+=std::abs((mask[a]>>bit&1)-(mask[b]>>bit&1)+sign*((mask[p]>>bit&1)-(mask[r]>>bit&1)));
 return z;
}
struct Pair {int i,j;array<int,4> w;};
struct Shift {int p,r;array<Pair,20> pairs;};
vector<Shift> shifts;
void setup(){
 for(int p=0;p<10;p++)for(int r=1;r<=8;r++)if((p+r)&1){
  Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<9;i+=2)for(int j=1;j<9;j+=2){
    s.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
  }
  assert(k==20);shifts.push_back(s);
 }
 assert(shifts.size()==40);
}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(End const& z,int t,int i,int j){
 return min4(z[i+1]-z[i],z[j+1]-z[j],z[i+1]-z[j]-t,z[j+1]-z[i]+t);
}
bool elementary(End const& z,int radius){
 for(auto& s:shifts){int t=z[s.p]-z[s.r],sum=0;
  for(auto& q:s.pairs){int i=q.i,j=q.j;int lo=min4(z[i+1]-z[i]-radius*q.w[0],z[j+1]-z[j]-radius*q.w[1],z[i+1]-z[j]-t-radius*q.w[2],z[j+1]-z[i]+t-radius*q.w[3]);
   sum+=std::max(0,lo);if(sum>=100)return true;
  }
 }return false;
}
int test(Prefix const& x,int radius){
 End z=endpoints(x);
 if(elementary(z,radius))return 1;
 struct Candidate{int sum;int index;array<bool,20> include;};
 vector<Candidate> c;
 for(size_t i=0;i<shifts.size();i++){auto&s=shifts[i];int t=z[s.p]-z[s.r];Candidate y{};y.index=i;
  for(int k=0;k<20;k++){auto&q=s.pairs[k];int v=raw(z,t,q.i,q.j);y.include[k]=v>0;y.sum+=std::max(0,v);}
  if(y.sum>=100)c.push_back(y);
 }
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.sum>b.sum||(a.sum==b.sum&&a.index<b.index);});
 for(size_t a=0;a<c.size()&&a<4;a++){
  auto&y=c[a];auto&s=shifts[y.index];bool ok=true;
  for(int corner=0;corner<128;corner++){Prefix v=x;for(int l=0;l<7;l++)v[l]+=(corner>>l&1)?radius:-radius;
   End zz=endpoints(v);int t=zz[s.p]-zz[s.r],sum=0;
   for(int k=0;k<20;k++)if(y.include[k])sum+=raw(zz,t,s.pairs[k].i,s.pairs[k].j);
   if(sum<100){ok=false;break;}
  }
  if(ok)return 2;
 }
 return 0;
}
struct Counts{uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;};
void split(Prefix const& x,int parentR,Counts& c){
 int R=parentR/2;assert(R==2||R==1);
 for(int m=0;m<128;m++){
  Prefix y=x;for(int j=0;j<7;j++)y[j]+=(m>>j&1)?R:-R;
  if(R==2)c.half++;else c.quarter++;
  if(!test(y,R)){
   if(R==1)c.unresolved++;
   else {c.halfres++;split(y,R,c);}
  }
 }
}
int main(int argc,char**argv){
 banks();setup();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):P.size(),stride=argc>3?std::atoi(argv[3]):500;
 assert(start>=0&&start<stop&&stop<=(int)P.size());
 for(int a=start;a<stop;a+=stride){
  int b=std::min(stop,a+stride);Counts c;
  for(int i=a;i<b;i++)for(auto& q:Q){
   auto&p=P[i];c.centers++;
   if(std::min(p.lo,q.lo)>=6||std::max(p.hi,q.hi)<=32){c.inherited++;continue;}
   Prefix x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2]};
   int z=test(x,4);
   if(z==1)c.direct++;else if(z==2)c.couple++;else{c.split++;split(x,4,c);}
  }
  assert(c.centers==c.inherited+c.direct+c.couple+c.split&&c.half==128*c.split&&c.quarter==128*c.halfres);
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<c.centers<<",\"inherited\":"<<c.inherited<<",\"direct\":"<<c.direct<<",\"couple\":"<<c.couple<<",\"split\":"<<c.split<<",\"half\":"<<c.half<<",\"halfres\":"<<c.halfres<<",\"quarter\":"<<c.quarter<<",\"unresolved\":"<<c.unresolved<<"}"<<std::endl;
  if(c.unresolved)return 1;
 }
}
```

### Python census audit (audit_cap36.py)

```python
"""Reconcile the two independent exact tranche outputs, assert complete partition."""
import json, sys, hashlib
from collections import Counter
from pathlib import Path
primary=Path(sys.argv[1] if len(sys.argv)>1 else 'cap36-primary.jsonl')
independent=Path(sys.argv[2] if len(sys.argv)>2 else 'cap36-independent.jsonl')
a=[json.loads(l) for l in primary.read_text().splitlines()]
b=[json.loads(l) for l in independent.read_text().splitlines()]
assert a==b and len(a)==56
nextrow=0; total=Counter()
for row in a:
    x,y=row.pop('range')
    assert x==nextrow and y==min(x+500,27890)
    nextrow=y
    assert row['centers']==(y-x)*3351
    assert row['centers']==sum(row[k] for k in ('inherited','direct','couple','split'))
    assert row['half']==128*row['split'] and row['quarter']==128*row['halfres']
    assert row['unresolved']==0
    total.update(row)
assert nextrow==27890
assert dict(total)=={'centers':93459390,'inherited':67295410,'direct':26094098,'couple':69607,'split':275,'half':35200,'halfres':0,'quarter':0,'unresolved':0}
print(json.dumps(dict(total),sort_keys=True))
print('primary',hashlib.sha256(primary.read_bytes()).hexdigest())
print('independent',hashlib.sha256(independent.read_bytes()).hexdigest())
```



---

## Source: [nine-run-overlap-bound-2-to-38.md](nine-run-overlap-bound-2-to-38.md)

Source blob: `31ad19a31a532ce74988704f5d3aadb661cde644`.

# Continuous nine-run overlap bound with lengths 2 through 38

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with every real run length in [2,38], the maximum cross-color overlap under a real translation of one color is at least 25 (25/64 normalized by the length of each color class). Unrestricted Erdős #36 remains open.

## Proof

Use the [minimum length four theorem](nine-run-overlap-minimum-length-4.md) and the independently replayed [2–36 theorem](nine-run-overlap-bound-2-to-36.md). They are the prerequisites for the inherited boxes, not results being proved again here.

Assume, after swapping colors if necessary, that the first and last runs are in the first color. The five run lengths of the first color sum to 64, and the four of the second color sum to 64. Let the seven internal cumulative prefixes within the two banks be the coordinates. Round each internal prefix to the nearest even integer with a common monotone tie rule (e.g., ties upward), fixing the bank endpoints 0 and 64. Rounding commutes with translations by even integers. Therefore consecutive prefixes with difference in [2,38] have a rounded difference in the same interval: monotonicity applied to the preceding prefix plus 2 or 38 gives the respective bound. Every real feasible profile is covered by a closed radius-one box centered at one of the rounded profiles. Enumeration yields 28,990 five-run banks and 3,615 four-run banks, hence 104,798,850 centers.

Both actual and center profiles have bank sums 64. The difference between any actual run length and its center run length is at most 2 (at most 1 for a gap adjoining a fixed bank endpoint). Hence a box inherits the prior minimum-four theorem if the center minimum is at least 6, or inherits the cap-36 theorem if the center maximum is at most 34, on the feasible subset of the present domain. These two inheritance conditions are applied uniformly; previously closed interior boxes are counted but not certified again.

For the other boxes let E_i, i=0,...,9, be the alternating interval endpoints, affine in the seven bank prefixes. Candidate translations are t=E_p-E_r, where 0<=p<=9, 1<=r<=8 and p+r is odd. Exactly forty indexed candidates are used; no exhaustiveness assertion is required. For even i=0,2,...,8 and odd j=1,3,...,7, the translated interval intersection length is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

This follows by subtracting the greater left endpoint from the lesser right endpoint and taking the positive part. Summing the twenty intersections counts the cross-color overlap because intervals of each color have disjoint interiors.

An affine form f throughout a box centered at X with radius R satisfies f(Y)>=f(X)-R||grad f||_1. Each candidate shift depends affinely on the prefixes; applying this bound to each of the four affine arguments of each intersection, then summing positive parts of the minima, gives a uniform lower bound for that candidate.

If the direct test fails, rank candidate shifts by actual overlap at the center and take the best four with center value at least 25. At each of these candidates, select the interval pairs with strictly positive center overlap. The sum of the selected **unclipped** four-way affine minima is concave as a function of the prefixes, and pointwise no greater than the true overlap (because discarded terms are nonnegative and clipping is upward). Every point in the cube is a convex combination of its 128 corners; thus a minimum of at least 25 among all those corner evaluations proves the candidate uniformly, including the feasible subset of a box with some infeasible corners. If this coupled test also fails, split each of the seven coordinates into two closed half-radius intervals, yielding 128 children covering the parent. Both evaluators implement a further quarter-radius split, but none is needed in this replay.

The exact arithmetic uses quarter-length units: integer endpoint coordinates, radii 4, 2 and 1, and the threshold 100. These certificates and the exhaustive box census establish the continuous bound.

## Two implementation replays

The first evaluator derives endpoint coefficients from the number of completed runs in each color, following the cap-36 routine adapted only to the new cap, inherited cap, and enumeration size. The second independently enumerates the banks by explicit nested loops, implements endpoints by direct formulas, computes gradients from explicit endpoint masks, and evaluates the four overlap arguments directly. The two independently written implementations agree on each of 58 contiguous tranches, and a separate Python census audit reconciles their results.

| Disposition | Count |
|---|---:|
| Centers | 104,798,850 |
| Inherited from prior proofs | 81,381,350 |
| Direct certificates | 23,366,918 |
| Coupled certificates | 50,472 |
| Split radius-one boxes | 110 |
| Half-radius children | 14,080 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

Combining with the minimum-four theorem, cases outside this union have minimum below 2, or maximum above 38 and minimum below 4. Nothing here proves the unrestricted nine-run family, an unrestricted number of runs, or full Erdős #36.

## Reproduce

Save the two source blocks and audit below to the indicated filenames. Both exact implementations can be executed with a C++17 compiler:

```sh
g++ -O3 -std=c++17 cap38.cpp -o cap38
g++ -O3 -std=c++17 cap38-independent.cpp -o cap38-independent
./cap38 0 28990 500 > cap38-primary.jsonl
./cap38-independent 0 28990 500 > cap38-independent.jsonl
python3 audit_cap38.py
```

Both executables return nonzero on unresolved boxes, and the audit requires the exact expected census, tranche continuity, and identical partitions. Compilation and execution speed are not mathematical claims.

Both tranche JSONL files have SHA-256 `71738f40077022ed027baaaedd3ded4a63d698ff4eea5b0f86ce77886b0344d0`.

### Primary verifier (cap38.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <chrono>
using namespace std;
// Independent C++ replay. All endpoint/prefix coordinates in quarter-length units.
// The radius-one, half-radius, quarter-radius boxes have radii 4,2,1 respectively.
// Inheritance: known cap36 and min4 results, requiring center max<=34 or min>=6.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<2||remaining>38)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=2;x<=38;x+=2){if(remaining-x<2*(n-depth-1)||remaining-x>38*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
}
int coeff[10][7]{},constant[10]{};
E endp(V7 const& x){
  E y{};
  for(int i=0;i<10;i++) {y[i]=constant[i]; for(int k=0;k<7;k++)y[i]+=coeff[i][k]*x[k];}
  return y;
}
struct F {int a,b,s,w;};
using Term=array<F,4>;
struct Sh{int p,r;array<Term,20> ts;};
vector<Sh> S;
void setup(){
  // Derive from how many of each color have ended, independent of published masks.
  for(int i=0;i<10;i++){
    int a=(i+1)/2,b=i/2;
    if(a==5)constant[i]+=256;else if(a)coeff[i][a-1]=1;
    if(b==4)constant[i]+=256;else if(b)coeff[i][b+3]=1;
  }
  for(int p=0;p<10;p++)for(int r=1;r<9;r++)if((p+r)%2){
    Sh sh;sh.p=p;sh.r=r;int u=0;
    for(int i=0;i<10;i+=2)for(int j=1;j<8;j+=2){
      Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
      for(F& f:t)for(int k=0;k<7;k++)f.w+=abs(coeff[f.a][k]-coeff[f.b][k]+f.s*(coeff[p][k]-coeff[r][k]));
      sh.ts[u++]=t;
    }
    S.push_back(sh);
  }
  assert(S.size()==40);
}
// Direct certificate: each affine term lower-bounded by center value minus radius times coefficient L1.
bool simple(E const& e,int R){
  for(auto& sh:S){int total=0,t=e[sh.p]-e[sh.r];for(auto& term:sh.ts){
    int m=100000;for(F f:term){int q=e[f.a]-e[f.b]+f.s*t-R*f.w;if(q<m)m=q;if(m<=0)break;}
    if(m>0)total+=m;if(total>=100)return true;
  }}return false;
}
bool coupled(V7 const& x,E const& e,int R){
  struct Rank {int z,idx;uint32_t mask;};
  vector<Rank> ranks;
  for(int k=0;k<(int)S.size();k++){
    Sh const& sh=S[k];int t=e[sh.p]-e[sh.r],z=0;uint32_t msk=0;
    for(int u=0;u<20;u++){int m=100000; for(F f:sh.ts[u])m=min(m,e[f.a]-e[f.b]+f.s*t); if(m>0){z+=m;msk|=1u<<u;}}
    if(z>=100)ranks.push_back({z,k,msk});
  }
  stable_sort(ranks.begin(),ranks.end(),[](auto& a,auto& b){return a.z>b.z;});
  for(int k=0;k<min(4,(int)ranks.size());k++){
    auto rk=ranks[k]; Sh const& sh=S[rk.idx];bool ok=true;
    for(int m=0;m<128;m++){
      V7 v=x;for(int j=0;j<7;j++)v[j]+=((m>>j)&1)?R:-R;
      E y=endp(v);int t=y[sh.p]-y[sh.r],sum=0;
      for(int u=0;u<20;u++)if(rk.mask>>u&1u){int a=100000;for(F f:sh.ts[u])a=min(a,y[f.a]-y[f.b]+f.s*t);sum+=a;}
      if(sum<100){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}
int check(V7 const& x,int R){ E e=endp(x); if(simple(e,R))return 1; if(coupled(x,e,R))return 2; return 0; }
struct Stat{
  uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;
  void print(int a,int b) const {
   cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<centers<<",\"inherited\":"<<inherited<<",\"direct\":"<<direct<<",\"couple\":"<<couple<<",\"split\":"<<split<<",\"half\":"<<half<<",\"halfres\":"<<halfres<<",\"quarter\":"<<quarter<<",\"unresolved\":"<<unresolved<<"}"<<endl;
   assert(centers==inherited+direct+couple+split && half==128*split && quarter==128*halfres);
  }
};
void quarter(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?1:-1;st.quarter++;if(!check(y,1)){st.unresolved++;if(st.unresolved==1){cerr<<"UNRESOLVED ";for(int z:y)cerr<<z<<" ";cerr<<endl;}}}}
void half(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?2:-2;st.half++;if(!check(y,2)){st.halfres++;quarter(y,st);}}}
int main(int argc,char**argv) {
  vector<int> a; gen(5,0,64,a,P); gen(4,0,64,a,Q);setup();
  cerr<<"banks "<<P.size()<<" "<<Q.size()<<" census "<<P.size()*Q.size()<<endl;
  assert(P.size()*Q.size()==104798850ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>=6||max(a.hi,b.hi)<=34){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Independent verifier (cap38-independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
// Independent implementation: explicit prefix masks and endpoint formulas,
// quarter-unit endpoint coordinates. Cap36 and minimum4 previously proved.
using Prefix=array<int,7>; using End=array<int,10>;
struct Bank5{array<int,5>a;int lo,hi;array<int,4>x;};
struct Bank4{array<int,4>a;int lo,hi;array<int,3>x;};
vector<Bank5>P;vector<Bank4>Q;
template<size_t N>int mn(array<int,N>const&a){return *std::min_element(a.begin(),a.end());}
template<size_t N>int mx(array<int,N>const&a){return *std::max_element(a.begin(),a.end());}
void banks(){
 for(int a=2;a<=38;a+=2)for(int b=2;b<=38;b+=2)for(int c=2;c<=38;c+=2){
   int d=64-a-b-c;
   if(d>=2&&d<=38){array<int,4> z={a,b,c,d};Q.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d)}});}
   for(d=2;d<=38;d+=2){int e=64-a-b-c-d;if(e<2||e>38)continue;array<int,5>z={a,b,c,d,e};P.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d-e),4*(64-e)}});}
 }
 assert(P.size()==28990&&Q.size()==3615);
}
End endpoints(Prefix const& x){
 int a=x[0],b=x[1],c=x[2],d=x[3],e=x[4],f=x[5],g=x[6];
 return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+256,512};
}
constexpr array<int,10> mask={0,1,17,18,34,36,68,72,8,0};
int norm(int a,int b,int p,int r,int sign){
 int z=0;
 for(int bit=0;bit<7;bit++) z+=std::abs((mask[a]>>bit&1)-(mask[b]>>bit&1)+sign*((mask[p]>>bit&1)-(mask[r]>>bit&1)));
 return z;
}
struct Pair {int i,j;array<int,4> w;};
struct Shift {int p,r;array<Pair,20> pairs;};
vector<Shift> shifts;
void setup(){
 for(int p=0;p<10;p++)for(int r=1;r<=8;r++)if((p+r)&1){
  Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<9;i+=2)for(int j=1;j<9;j+=2){
    s.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
  }
  assert(k==20);shifts.push_back(s);
 }
 assert(shifts.size()==40);
}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(End const& z,int t,int i,int j){
 return min4(z[i+1]-z[i],z[j+1]-z[j],z[i+1]-z[j]-t,z[j+1]-z[i]+t);
}
bool elementary(End const& z,int radius){
 for(auto& s:shifts){int t=z[s.p]-z[s.r],sum=0;
  for(auto& q:s.pairs){int i=q.i,j=q.j;int lo=min4(z[i+1]-z[i]-radius*q.w[0],z[j+1]-z[j]-radius*q.w[1],z[i+1]-z[j]-t-radius*q.w[2],z[j+1]-z[i]+t-radius*q.w[3]);
   sum+=std::max(0,lo);if(sum>=100)return true;
  }
 }return false;
}
int test(Prefix const& x,int radius){
 End z=endpoints(x);
 if(elementary(z,radius))return 1;
 struct Candidate{int sum;int index;array<bool,20> include;};
 vector<Candidate> c;
 for(size_t i=0;i<shifts.size();i++){auto&s=shifts[i];int t=z[s.p]-z[s.r];Candidate y{};y.index=i;
  for(int k=0;k<20;k++){auto&q=s.pairs[k];int v=raw(z,t,q.i,q.j);y.include[k]=v>0;y.sum+=std::max(0,v);}
  if(y.sum>=100)c.push_back(y);
 }
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.sum>b.sum||(a.sum==b.sum&&a.index<b.index);});
 for(size_t a=0;a<c.size()&&a<4;a++){
  auto&y=c[a];auto&s=shifts[y.index];bool ok=true;
  for(int corner=0;corner<128;corner++){Prefix v=x;for(int l=0;l<7;l++)v[l]+=(corner>>l&1)?radius:-radius;
   End zz=endpoints(v);int t=zz[s.p]-zz[s.r],sum=0;
   for(int k=0;k<20;k++)if(y.include[k])sum+=raw(zz,t,s.pairs[k].i,s.pairs[k].j);
   if(sum<100){ok=false;break;}
  }
  if(ok)return 2;
 }
 return 0;
}
struct Counts{uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;};
void split(Prefix const& x,int parentR,Counts& c){
 int R=parentR/2;assert(R==2||R==1);
 for(int m=0;m<128;m++){
  Prefix y=x;for(int j=0;j<7;j++)y[j]+=(m>>j&1)?R:-R;
  if(R==2)c.half++;else c.quarter++;
  if(!test(y,R)){
   if(R==1)c.unresolved++;
   else {c.halfres++;split(y,R,c);}
  }
 }
}
int main(int argc,char**argv){
 banks();setup();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):P.size(),stride=argc>3?std::atoi(argv[3]):500;
 assert(start>=0&&start<stop&&stop<=(int)P.size());
 for(int a=start;a<stop;a+=stride){
  int b=std::min(stop,a+stride);Counts c;
  for(int i=a;i<b;i++)for(auto& q:Q){
   auto&p=P[i];c.centers++;
   if(std::min(p.lo,q.lo)>=6||std::max(p.hi,q.hi)<=34){c.inherited++;continue;}
   Prefix x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2]};
   int z=test(x,4);
   if(z==1)c.direct++;else if(z==2)c.couple++;else{c.split++;split(x,4,c);}
  }
  assert(c.centers==c.inherited+c.direct+c.couple+c.split&&c.half==128*c.split&&c.quarter==128*c.halfres);
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<c.centers<<",\"inherited\":"<<c.inherited<<",\"direct\":"<<c.direct<<",\"couple\":"<<c.couple<<",\"split\":"<<c.split<<",\"half\":"<<c.half<<",\"halfres\":"<<c.halfres<<",\"quarter\":"<<c.quarter<<",\"unresolved\":"<<c.unresolved<<"}"<<std::endl;
  if(c.unresolved)return 1;
 }
}
```

### Python census audit (audit_cap38.py)

```python
"""Reconcile the two independent exact tranche outputs, assert complete partition."""
import json, sys, hashlib
from collections import Counter
from pathlib import Path
primary=Path(sys.argv[1] if len(sys.argv)>1 else 'cap38-primary.jsonl')
independent=Path(sys.argv[2] if len(sys.argv)>2 else 'cap38-independent.jsonl')
a=[json.loads(l) for l in primary.read_text().splitlines()]
b=[json.loads(l) for l in independent.read_text().splitlines()]
assert a==b and len(a)==58
nextrow=0; total=Counter()
for row in a:
    x,y=row.pop('range')
    assert x==nextrow and y==min(x+500,28990)
    nextrow=y
    assert row['centers']==(y-x)*3615
    assert row['centers']==sum(row[k] for k in ('inherited','direct','couple','split'))
    assert row['half']==128*row['split'] and row['quarter']==128*row['halfres']
    assert row['unresolved']==0
    total.update(row)
assert nextrow==28990
assert dict(total)=={'centers':104798850,'inherited':81381350,'direct':23366918,'couple':50472,'split':110,'half':14080,'halfres':0,'quarter':0,'unresolved':0}
print(json.dumps(dict(total),sort_keys=True))
print('primary',hashlib.sha256(primary.read_bytes()).hexdigest())
print('independent',hashlib.sha256(independent.read_bytes()).hexdigest())
```


---

## Source: [nine-run-overlap-minimum-length-2.md](nine-run-overlap-minimum-length-2.md)

Source blob: `066a6ac3d2bbb4a68ff80ee1b0f64e7161401783`.

# Continuous nine-run overlap theorem for every profile of minimum run length two and every positive-even center box

Group 13 collective credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** For a balanced alternating two-color partition into nine runs on an interval of length 128, with every real run length at least two, the maximum cross-color overlap under a real translation of one color is at least 25 (25/64 normalized by the length of each color class). Unrestricted Erdős #36 remains open.

## Proof

Use the [minimum length four theorem](nine-run-overlap-minimum-length-4.md) and the independently replayed [2–38 theorem](nine-run-overlap-bound-2-to-38.md). They are the prerequisites for the inherited boxes, not results being proved again here.

Assume, after swapping colors if necessary, that the first and last runs are in the first color. The five run lengths of the first color sum to 64, and the four of the second color sum to 64. Since each bank sums to 64, the five-run bank has maximum gap 56 and the four-run bank maximum gap 58. Thus the lower bound two automatically implies lengths in [2,58]. Let the seven internal cumulative prefixes within the two banks be the coordinates. Round each internal prefix to the nearest even integer with a common monotone tie rule (e.g., ties upward), fixing the bank endpoints 0 and 64. Rounding commutes with translations by even integers. Therefore consecutive prefixes with difference in [2,58] have a rounded difference in the same interval: monotonicity applied to the preceding prefix plus 2 or 58 gives the respective bound. Every real feasible profile is covered by a closed radius-one box centered at one of the rounded profiles. Enumeration yields 31,465 five-run banks and 4,495 four-run banks, hence 141,435,175 centers.

Both actual and center profiles have bank sums 64. The difference between any actual run length and its center run length is at most 2 (at most 1 for a gap adjoining a fixed bank endpoint). Hence a box inherits the prior minimum-four theorem if the center minimum is at least 6, or inherits the cap-38 theorem if the center maximum is at most 36, on the feasible subset of the present domain. These two inheritance conditions are applied uniformly; previously closed interior boxes are counted but not certified again.

For the other boxes let E_i, i=0,...,9, be the alternating interval endpoints, affine in the seven bank prefixes. Candidate translations are t=E_p-E_r, where 0<=p<=9, 1<=r<=8 and p+r is odd. Exactly forty indexed candidates are used; no exhaustiveness assertion is required. For even i=0,2,...,8 and odd j=1,3,...,7, the translated interval intersection length is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

This follows by subtracting the greater left endpoint from the lesser right endpoint and taking the positive part. Summing the twenty intersections counts the cross-color overlap because intervals of each color have disjoint interiors.

An affine form f throughout a box centered at X with radius R satisfies f(Y)>=f(X)-R||grad f||_1. Each candidate shift depends affinely on the prefixes; applying this bound to each of the four affine arguments of each intersection, then summing positive parts of the minima, gives a uniform lower bound for that candidate.

If the direct test fails, rank candidate shifts by actual overlap at the center and take the best four with center value at least 25. At each of these candidates, select the interval pairs with strictly positive center overlap. The sum of the selected **unclipped** four-way affine minima is concave as a function of the prefixes, and pointwise no greater than the true overlap (because discarded terms are nonnegative and clipping is upward). Every point in the cube is a convex combination of its 128 corners; thus a minimum of at least 25 among all those corner evaluations proves the candidate uniformly, including the feasible subset of a box with some infeasible corners. If this coupled test also fails, split each of the seven coordinates into two closed half-radius intervals, yielding 128 children covering the parent. Both evaluators implement a further quarter-radius split, but none is needed in this replay.

The exact arithmetic uses quarter-length units: integer endpoint coordinates, radii 4, 2 and 1, and the threshold 100. These certificates and the exhaustive box census establish the continuous bound.

## Two implementation replays

The first evaluator derives endpoint coefficients from the number of completed runs in each color, following the cap-38 routine adapted only to the new cap, inherited cap, and enumeration size. The second independently enumerates the banks by explicit nested loops, implements endpoints by direct formulas, computes gradients from explicit endpoint masks, and evaluates the four overlap arguments directly. The two independently written implementations agree on each of 63 contiguous tranches, and a separate Python census audit reconciles their results.

| Disposition | Count |
|---|---:|
| Centers | 141,435,175 |
| Inherited from prior proofs | 94,338,065 |
| Direct certificates | 47,039,170 |
| Coupled certificates | 57,837 |
| Split radius-one boxes | 103 |
| Half-radius children | 13,184 |
| Half-radius residuals | 0 |
| Quarter-radius children | 0 |
| Unresolved | 0 |

Only profiles having a run of length below two remain outside the minimum-two theorem. The following strengthening covers some of them as well. Nothing here proves the unrestricted nine-run family, an unrestricted number of runs, or full Erdős #36.


## Positive-even center boxes: strengthened certificate inheritance

**Corollary.** Each radius-one prefix box centered at any strictly positive even composition of the two banks is certified on its entire feasible subset, without requiring actual gaps to be at least two or bounded above by the cap. Here feasible means nondecreasing bank prefixes with fixed endpoints 0 and 64.

This is a strengthening of the *box certificates*, not an unsupported extension of a prior theorem's statement. For the base [2,24] calculation, each box was either skipped for center minimum at least six, in which case every feasible point has actual minimum at least four and the previously proved minimum-four theorem applies, or directly certified by exact affine/concave inequalities, with complete dyadic subdivision where necessary. The latter calculations require only feasibility for the overlap interpretation; they do not assume the actual minimum is at least two.

Inductively, a later cap's only extra skip is a maximum-center-gap test. Such a skipped center itself belongs to the enumerated lattice of the earlier cap whose certificates it inherits. By the strengthened statement for that earlier *identical radius-one box*, its entire feasible subset is already covered, regardless of whether an actual profile lies in the earlier cap's stated length range. The same reasoning applies to the earlier partial-row enablement of the cap skips.

For transparency, the proof chain uses [cap24](nine-run-overlap-bound-2-to-24.md) with only center-minimum-six skips; [cap26](nine-run-overlap-bound-2-to-26.md) with center maximum at most 22 inherited from cap24; [cap28](nine-run-overlap-bound-2-to-28.md) with at most 24 from cap26; [cap30](nine-run-overlap-bound-2-to-30.md) with at most 26 from cap28 where enabled; [cap32](nine-run-overlap-bound-2-to-32.md) with at most 26 from cap28 or at most 28 from cap30 where enabled; [cap34](nine-run-overlap-bound-2-to-34.md) with at most 30 from cap32; [cap36](nine-run-overlap-bound-2-to-36.md) with at most 32 from cap34; [cap38](nine-run-overlap-bound-2-to-38.md) with at most 34 from cap36; and the present cap58 with at most 36 from cap38. The minimum-six skip remains safe throughout. For every max skip the same positive center has strictly smaller cap and the same radius-one box. Thus the strengthened induction is finite, and all other boxes have exhaustive dyadic certificates.

Since all positive even compositions of 64 into five or four parts have maximum at most 58, the current census covers **every** such center. For a general nonnegative profile, nearest-even monotone rounding is still valid, but may create zero gaps. Consequently the only lattice centers still needing certificates for an unrestricted nine-run theorem are those with at least one zero gap. That is a precise upcoming finite box problem, not a completed theorem.

## Reproduce

Save the two source blocks and audit below to the indicated filenames. Both exact implementations can be executed with a C++17 compiler:

```sh
g++ -O3 -std=c++17 cap58.cpp -o cap58
g++ -O3 -std=c++17 cap58-independent.cpp -o cap58-independent
./cap58 0 31465 500 > cap58-primary.jsonl
./cap58-independent 0 31465 500 > cap58-independent.jsonl
python3 audit_cap58.py
```

Both executables return nonzero on unresolved boxes, and the audit requires the exact expected census, tranche continuity, and identical partitions. Compilation and execution speed are not mathematical claims.

Both tranche JSONL files have SHA-256 `7f3141981879c1b3b7769c81cef6a1d1d2e7c7af1665c699064df3457a0f25fb`.

### Primary verifier (cap58.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <chrono>
using namespace std;
// Independent C++ replay. All endpoint/prefix coordinates in quarter-length units.
// The radius-one, half-radius, quarter-radius boxes have radii 4,2,1 respectively.
// Inheritance: known cap38 and min4 results, requiring center max<=36 or min>=6.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<2||remaining>58)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=2;x<=58;x+=2){if(remaining-x<2*(n-depth-1)||remaining-x>58*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
}
int coeff[10][7]{},constant[10]{};
E endp(V7 const& x){
  E y{};
  for(int i=0;i<10;i++) {y[i]=constant[i]; for(int k=0;k<7;k++)y[i]+=coeff[i][k]*x[k];}
  return y;
}
struct F {int a,b,s,w;};
using Term=array<F,4>;
struct Sh{int p,r;array<Term,20> ts;};
vector<Sh> S;
void setup(){
  // Derive from how many of each color have ended, independent of published masks.
  for(int i=0;i<10;i++){
    int a=(i+1)/2,b=i/2;
    if(a==5)constant[i]+=256;else if(a)coeff[i][a-1]=1;
    if(b==4)constant[i]+=256;else if(b)coeff[i][b+3]=1;
  }
  for(int p=0;p<10;p++)for(int r=1;r<9;r++)if((p+r)%2){
    Sh sh;sh.p=p;sh.r=r;int u=0;
    for(int i=0;i<10;i+=2)for(int j=1;j<8;j+=2){
      Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
      for(F& f:t)for(int k=0;k<7;k++)f.w+=abs(coeff[f.a][k]-coeff[f.b][k]+f.s*(coeff[p][k]-coeff[r][k]));
      sh.ts[u++]=t;
    }
    S.push_back(sh);
  }
  assert(S.size()==40);
}
// Direct certificate: each affine term lower-bounded by center value minus radius times coefficient L1.
bool simple(E const& e,int R){
  for(auto& sh:S){int total=0,t=e[sh.p]-e[sh.r];for(auto& term:sh.ts){
    int m=100000;for(F f:term){int q=e[f.a]-e[f.b]+f.s*t-R*f.w;if(q<m)m=q;if(m<=0)break;}
    if(m>0)total+=m;if(total>=100)return true;
  }}return false;
}
bool coupled(V7 const& x,E const& e,int R){
  struct Rank {int z,idx;uint32_t mask;};
  vector<Rank> ranks;
  for(int k=0;k<(int)S.size();k++){
    Sh const& sh=S[k];int t=e[sh.p]-e[sh.r],z=0;uint32_t msk=0;
    for(int u=0;u<20;u++){int m=100000; for(F f:sh.ts[u])m=min(m,e[f.a]-e[f.b]+f.s*t); if(m>0){z+=m;msk|=1u<<u;}}
    if(z>=100)ranks.push_back({z,k,msk});
  }
  stable_sort(ranks.begin(),ranks.end(),[](auto& a,auto& b){return a.z>b.z;});
  for(int k=0;k<min(4,(int)ranks.size());k++){
    auto rk=ranks[k]; Sh const& sh=S[rk.idx];bool ok=true;
    for(int m=0;m<128;m++){
      V7 v=x;for(int j=0;j<7;j++)v[j]+=((m>>j)&1)?R:-R;
      E y=endp(v);int t=y[sh.p]-y[sh.r],sum=0;
      for(int u=0;u<20;u++)if(rk.mask>>u&1u){int a=100000;for(F f:sh.ts[u])a=min(a,y[f.a]-y[f.b]+f.s*t);sum+=a;}
      if(sum<100){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}
int check(V7 const& x,int R){ E e=endp(x); if(simple(e,R))return 1; if(coupled(x,e,R))return 2; return 0; }
struct Stat{
  uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;
  void print(int a,int b) const {
   cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<centers<<",\"inherited\":"<<inherited<<",\"direct\":"<<direct<<",\"couple\":"<<couple<<",\"split\":"<<split<<",\"half\":"<<half<<",\"halfres\":"<<halfres<<",\"quarter\":"<<quarter<<",\"unresolved\":"<<unresolved<<"}"<<endl;
   assert(centers==inherited+direct+couple+split && half==128*split && quarter==128*halfres);
  }
};
void quarter(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?1:-1;st.quarter++;if(!check(y,1)){st.unresolved++;if(st.unresolved==1){cerr<<"UNRESOLVED ";for(int z:y)cerr<<z<<" ";cerr<<endl;}}}}
void half(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?2:-2;st.half++;if(!check(y,2)){st.halfres++;quarter(y,st);}}}
int main(int argc,char**argv) {
  vector<int> a; gen(5,0,64,a,P); gen(4,0,64,a,Q);setup();
  cerr<<"banks "<<P.size()<<" "<<Q.size()<<" census "<<P.size()*Q.size()<<endl;
  assert(P.size()*Q.size()==141435175ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>=6||max(a.hi,b.hi)<=36){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Independent verifier (cap58-independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
// Independent implementation: explicit prefix masks and endpoint formulas,
// quarter-unit endpoint coordinates. Cap38 and minimum4 previously proved.
using Prefix=array<int,7>; using End=array<int,10>;
struct Bank5{array<int,5>a;int lo,hi;array<int,4>x;};
struct Bank4{array<int,4>a;int lo,hi;array<int,3>x;};
vector<Bank5>P;vector<Bank4>Q;
template<size_t N>int mn(array<int,N>const&a){return *std::min_element(a.begin(),a.end());}
template<size_t N>int mx(array<int,N>const&a){return *std::max_element(a.begin(),a.end());}
void banks(){
 for(int a=2;a<=58;a+=2)for(int b=2;b<=58;b+=2)for(int c=2;c<=58;c+=2){
   int d=64-a-b-c;
   if(d>=2&&d<=58){array<int,4> z={a,b,c,d};Q.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d)}});}
   for(d=2;d<=58;d+=2){int e=64-a-b-c-d;if(e<2||e>58)continue;array<int,5>z={a,b,c,d,e};P.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d-e),4*(64-e)}});}
 }
 assert(P.size()==31465&&Q.size()==4495);
}
End endpoints(Prefix const& x){
 int a=x[0],b=x[1],c=x[2],d=x[3],e=x[4],f=x[5],g=x[6];
 return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+256,512};
}
constexpr array<int,10> mask={0,1,17,18,34,36,68,72,8,0};
int norm(int a,int b,int p,int r,int sign){
 int z=0;
 for(int bit=0;bit<7;bit++) z+=std::abs((mask[a]>>bit&1)-(mask[b]>>bit&1)+sign*((mask[p]>>bit&1)-(mask[r]>>bit&1)));
 return z;
}
struct Pair {int i,j;array<int,4> w;};
struct Shift {int p,r;array<Pair,20> pairs;};
vector<Shift> shifts;
void setup(){
 for(int p=0;p<10;p++)for(int r=1;r<=8;r++)if((p+r)&1){
  Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<9;i+=2)for(int j=1;j<9;j+=2){
    s.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
  }
  assert(k==20);shifts.push_back(s);
 }
 assert(shifts.size()==40);
}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(End const& z,int t,int i,int j){
 return min4(z[i+1]-z[i],z[j+1]-z[j],z[i+1]-z[j]-t,z[j+1]-z[i]+t);
}
bool elementary(End const& z,int radius){
 for(auto& s:shifts){int t=z[s.p]-z[s.r],sum=0;
  for(auto& q:s.pairs){int i=q.i,j=q.j;int lo=min4(z[i+1]-z[i]-radius*q.w[0],z[j+1]-z[j]-radius*q.w[1],z[i+1]-z[j]-t-radius*q.w[2],z[j+1]-z[i]+t-radius*q.w[3]);
   sum+=std::max(0,lo);if(sum>=100)return true;
  }
 }return false;
}
int test(Prefix const& x,int radius){
 End z=endpoints(x);
 if(elementary(z,radius))return 1;
 struct Candidate{int sum;int index;array<bool,20> include;};
 vector<Candidate> c;
 for(size_t i=0;i<shifts.size();i++){auto&s=shifts[i];int t=z[s.p]-z[s.r];Candidate y{};y.index=i;
  for(int k=0;k<20;k++){auto&q=s.pairs[k];int v=raw(z,t,q.i,q.j);y.include[k]=v>0;y.sum+=std::max(0,v);}
  if(y.sum>=100)c.push_back(y);
 }
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.sum>b.sum||(a.sum==b.sum&&a.index<b.index);});
 for(size_t a=0;a<c.size()&&a<4;a++){
  auto&y=c[a];auto&s=shifts[y.index];bool ok=true;
  for(int corner=0;corner<128;corner++){Prefix v=x;for(int l=0;l<7;l++)v[l]+=(corner>>l&1)?radius:-radius;
   End zz=endpoints(v);int t=zz[s.p]-zz[s.r],sum=0;
   for(int k=0;k<20;k++)if(y.include[k])sum+=raw(zz,t,s.pairs[k].i,s.pairs[k].j);
   if(sum<100){ok=false;break;}
  }
  if(ok)return 2;
 }
 return 0;
}
struct Counts{uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;};
void split(Prefix const& x,int parentR,Counts& c){
 int R=parentR/2;assert(R==2||R==1);
 for(int m=0;m<128;m++){
  Prefix y=x;for(int j=0;j<7;j++)y[j]+=(m>>j&1)?R:-R;
  if(R==2)c.half++;else c.quarter++;
  if(!test(y,R)){
   if(R==1)c.unresolved++;
   else {c.halfres++;split(y,R,c);}
  }
 }
}
int main(int argc,char**argv){
 banks();setup();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):P.size(),stride=argc>3?std::atoi(argv[3]):500;
 assert(start>=0&&start<stop&&stop<=(int)P.size());
 for(int a=start;a<stop;a+=stride){
  int b=std::min(stop,a+stride);Counts c;
  for(int i=a;i<b;i++)for(auto& q:Q){
   auto&p=P[i];c.centers++;
   if(std::min(p.lo,q.lo)>=6||std::max(p.hi,q.hi)<=36){c.inherited++;continue;}
   Prefix x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2]};
   int z=test(x,4);
   if(z==1)c.direct++;else if(z==2)c.couple++;else{c.split++;split(x,4,c);}
  }
  assert(c.centers==c.inherited+c.direct+c.couple+c.split&&c.half==128*c.split&&c.quarter==128*c.halfres);
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<c.centers<<",\"inherited\":"<<c.inherited<<",\"direct\":"<<c.direct<<",\"couple\":"<<c.couple<<",\"split\":"<<c.split<<",\"half\":"<<c.half<<",\"halfres\":"<<c.halfres<<",\"quarter\":"<<c.quarter<<",\"unresolved\":"<<c.unresolved<<"}"<<std::endl;
  if(c.unresolved)return 1;
 }
}
```

### Python census audit (audit_cap58.py)

```python
"""Reconcile the two independent exact tranche outputs, assert complete partition."""
import json, sys, hashlib
from collections import Counter
from pathlib import Path
primary=Path(sys.argv[1] if len(sys.argv)>1 else 'cap58-primary.jsonl')
independent=Path(sys.argv[2] if len(sys.argv)>2 else 'cap58-independent.jsonl')
a=[json.loads(l) for l in primary.read_text().splitlines()]
b=[json.loads(l) for l in independent.read_text().splitlines()]
assert a==b and len(a)==63
nextrow=0; total=Counter()
for row in a:
    x,y=row.pop('range')
    assert x==nextrow and y==min(x+500,31465)
    nextrow=y
    assert row['centers']==(y-x)*4495
    assert row['centers']==sum(row[k] for k in ('inherited','direct','couple','split'))
    assert row['half']==128*row['split'] and row['quarter']==128*row['halfres']
    assert row['unresolved']==0
    total.update(row)
assert nextrow==31465
assert dict(total)=={'centers':141435175,'inherited':94338065,'direct':47039170,'couple':57837,'split':103,'half':13184,'halfres':0,'quarter':0,'unresolved':0}
print(json.dumps(dict(total),sort_keys=True))
print('primary',hashlib.sha256(primary.read_bytes()).hexdigest())
print('independent',hashlib.sha256(independent.read_bytes()).hexdigest())
```


---

## Source: [nine-run-overlap-full-continuous.md](nine-run-overlap-full-continuous.md)

Source blob: `3440d862e91efc38fa1e0080c8591a6099f1cdbc`.

# Exact continuous overlap bound for every balanced partition with at most nine alternating runs

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let [0,128] be partitioned into two measurable colors A and B, each of measure 64, with at most nine alternating interval runs. Then the maximum of |A∩(B+t)| over real translations t is at least 25. Equivalently, normalized by the measure of one color, the bound is 25/64 = 0.390625. This proves the full continuous family with at most nine runs; unrestricted Erdős #36 with arbitrary run count remains open.

## Complete finite box reduction

This extends the [complete continuous at-most-eight-run theorem](eight-run-overlap-full-continuous.md) and the newly completed [minimum-two theorem and positive-even center box corollary](nine-run-overlap-minimum-length-2.md). The latter's **strengthened box corollary**, not merely its length-restricted statement, is required for the inherited centers.

By exchanging colors if necessary, take the first nonempty run as A. Pad with zero-length alternating runs at the right endpoint until there are exactly nine slots, five for A and four for B. These nonnegative run lengths (including zero) leave both sets unchanged up to endpoints. Within each color the lengths sum to 64, so their internal cumulative prefixes consist of four A-prefixes and three B-prefixes, seven coordinates total. Feasibility is exactly that each bank's prefixes are nondecreasing between 0 and 64.

Round each prefix to the nearest even integer with a fixed monotone tie rule (for example, ties upward). Rounding fixes both bank endpoints, is monotone, and changes a prefix by at most one. Thus it preserves nonnegative gaps and places every feasible real profile in a closed radius-one box about a nonnegative even center.

Dividing the gaps by two gives weak compositions of 32 into five and four parts. Stars and bars shows there are respectively binomial(36,4)=58,905 and binomial(35,3)=6,545 banks. Their product is 385,533,225 centers. The strictly positive compositions have binomial(31,4)=31,465 and binomial(31,3)=4,495 banks, giving 141,435,175 positive-even centers and 244,098,050 centers with at least one zero gap.

For the strictly positive centers, inherit the earlier positive-even center box theorem, which covers the entire feasible portion of each radius-one box, even when an actual point has a run shorter than two. In brief: the base cap24 certificates are exact throughout the boxes except for minimum-six centers, for which actual gaps are at least four. Every successive max-cap skip refers to the *same* previously enumerated radius-one box with a smaller cap; hence the strengthened statement follows inductively. The minimum-six skip remains safe throughout. See the [minimum-two paper](nine-run-overlap-minimum-length-2.md#positive-even-center-boxes-strengthened-certificate-inheritance) for the full explicit inheritance chain. In particular, simply assuming that the actual lengths in inherited boxes are at least two would be invalid; the stronger certificate is essential.

It remains to certify all zero-gap centers, which are not inherited from the positive-center result. No lower bound on the actual run lengths is imposed.

## Direct and coupled certificates

Write the ten alternating interval endpoints as E_0,...,E_9, affine in the seven prefixes. For each of forty candidate translations t=E_p−E_r, with 0≤p≤9, 1≤r≤8, and p+r odd, use all twenty opposite-color run pairs. The candidate set need not contain every optimum: each accepted candidate proves a sufficient bound.

For even i=0,2,...,8 and odd j=1,3,...,7, the intersection of the A-run [E_i,E_(i+1)] and translated B-run [E_j+t,E_(j+1)+t] has length

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

This identity follows by subtracting the larger left endpoint from the smaller right endpoint and taking the positive part. It holds for feasible profiles, including empty intervals. Since the intervals within each color have disjoint interiors, the sum over twenty pairs is the desired overlap.

Each affine argument f has lower bound f(X)−R||grad f||_1 on the radius-R box centered at X. Taking the minimum of the four lower bounds, then the positive part, then summing over the twenty pairs yields a valid uniform lower bound. A box is certified if any of the forty shifts reaches 25.

If no direct lower bound passes, rank shifts by the overlap at the center. Consider up to the four best shifts with center overlap at least 25. Keep only terms whose center overlap is strictly positive, replacing each kept positive part by the raw minimum of its four affine arguments. The sum of these raw minima is concave and nowhere greater than the true overlap on the feasible subset; omitted terms are nonnegative and taking a positive part can only increase a raw minimum. Every point of the box is a convex combination of its 128 corners, so all corner sums at least 25 prove the bound throughout the box. The corner values need not come from feasible profiles: concavity is an algebraic property of the raw affine minima on the whole box, and pointwise comparison to the true overlap is required only at feasible points.

If neither test passes, bisect all seven coordinates into 128 closed children covering the parent. Repeat the two tests on each half-radius child; any unresolved half-radius child is further split into 128 quarter-radius children. The exact computations below leave zero quarter-radius misses. All values are integral in quarter-length units (threshold 100; radii 4, 2 and 1).

## Independently replicated exact census

Two independently implemented C++17 evaluators use different bank enumeration and endpoint encodings (prefix counts and explicit endpoint masks/formulas), implementing the exact tests above. Their full emitted census agrees byte-for-byte on all 118 contiguous row tranches. A separate Python audit requires matching records, continuous ranges, exact partition counts, and no unresolved children.

| Disposition | Count |
|---|---:|
| Nonnegative even centers | 385,533,225 |
| Inherited positive-even box certificates | 141,435,175 |
| Newly tested zero-gap centers | 244,098,050 |
| Direct certificates | 243,844,348 |
| Coupled certificates | 247,822 |
| Radius-one boxes requiring subdivision | 5,880 |
| Half-radius children | 752,640 |
| Half-radius children requiring further subdivision | 19 |
| Quarter-radius children | 2,432 |
| Unresolved | 0 |

These counts prove every feasible radius-one box, hence every nonnegative real nine-slot profile. Padding covers fewer nonempty runs as well. This establishes the theorem for all balanced continuous profiles with at most nine runs; the number of runs in unrestricted Erdős #36 remains unbounded and no general result is asserted.

## Reproduce

First verify the positive-even center corollary in [the minimum-two paper](nine-run-overlap-minimum-length-2.md). Then save the verifiers and audit below with the indicated names and run:

```sh
g++ -O3 -std=c++17 full9.cpp -o full9
g++ -O3 -std=c++17 full9-independent.cpp -o full9-independent
./full9 0 58905 500 > full9-primary.jsonl
./full9-independent 0 58905 500 > full9-independent.jsonl
python3 audit_full9.py
```

Both executable sources return nonzero if any unresolved quarter-radius child occurs; the separate audit checks the expected totals and every range. Both exact outputs have SHA-256 `75bd069378539b3363fc76e2519fd0708e241eb4e22658b0a370f439e4030920`.

### Primary evaluator (full9.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
#include <chrono>
using namespace std;
// Independent C++ replay. All endpoint/prefix coordinates in quarter-length units.
// The radius-one, half-radius, quarter-radius boxes have radii 4,2,1 respectively.
// Inheritance: known positive-even center box corollary, requiring every center gap positive.
using V7=array<int,7>; using E=array<int,10>;
struct Bank { vector<int> lengths; V7 x{}; int lo=100,hi=0; };
vector<Bank> P,Q;
void gen(int n,int depth,int remaining,vector<int>& a, vector<Bank>& banks) {
  if(depth==n-1) {
    if(remaining<0||remaining>64)return;
    a.push_back(remaining); Bank b; b.lengths=a; int sum=0;
    for(int i=0;i<n;i++){b.lo=min(b.lo,a[i]);b.hi=max(b.hi,a[i]);sum+=a[i];if(i<n-1)b.x[i+(n==4?4:0)]=4*sum;}
    assert(sum==64);banks.push_back(b);a.pop_back();return;
  }
  for(int x=0;x<=64;x+=2){if(remaining-x<0||remaining-x>64*(n-depth-1)) continue; a.push_back(x);gen(n,depth+1,remaining-x,a,banks);a.pop_back();}
}
int coeff[10][7]{},constant[10]{};
E endp(V7 const& x){
  E y{};
  for(int i=0;i<10;i++) {y[i]=constant[i]; for(int k=0;k<7;k++)y[i]+=coeff[i][k]*x[k];}
  return y;
}
struct F {int a,b,s,w;};
using Term=array<F,4>;
struct Sh{int p,r;array<Term,20> ts;};
vector<Sh> S;
void setup(){
  // Derive from how many of each color have ended, independent of published masks.
  for(int i=0;i<10;i++){
    int a=(i+1)/2,b=i/2;
    if(a==5)constant[i]+=256;else if(a)coeff[i][a-1]=1;
    if(b==4)constant[i]+=256;else if(b)coeff[i][b+3]=1;
  }
  for(int p=0;p<10;p++)for(int r=1;r<9;r++)if((p+r)%2){
    Sh sh;sh.p=p;sh.r=r;int u=0;
    for(int i=0;i<10;i+=2)for(int j=1;j<8;j+=2){
      Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
      for(F& f:t)for(int k=0;k<7;k++)f.w+=abs(coeff[f.a][k]-coeff[f.b][k]+f.s*(coeff[p][k]-coeff[r][k]));
      sh.ts[u++]=t;
    }
    S.push_back(sh);
  }
  assert(S.size()==40);
}
// Direct certificate: each affine term lower-bounded by center value minus radius times coefficient L1.
bool simple(E const& e,int R){
  for(auto& sh:S){int total=0,t=e[sh.p]-e[sh.r];for(auto& term:sh.ts){
    int m=100000;for(F f:term){int q=e[f.a]-e[f.b]+f.s*t-R*f.w;if(q<m)m=q;if(m<=0)break;}
    if(m>0)total+=m;if(total>=100)return true;
  }}return false;
}
bool coupled(V7 const& x,E const& e,int R){
  struct Rank {int z,idx;uint32_t mask;};
  vector<Rank> ranks;
  for(int k=0;k<(int)S.size();k++){
    Sh const& sh=S[k];int t=e[sh.p]-e[sh.r],z=0;uint32_t msk=0;
    for(int u=0;u<20;u++){int m=100000; for(F f:sh.ts[u])m=min(m,e[f.a]-e[f.b]+f.s*t); if(m>0){z+=m;msk|=1u<<u;}}
    if(z>=100)ranks.push_back({z,k,msk});
  }
  stable_sort(ranks.begin(),ranks.end(),[](auto& a,auto& b){return a.z>b.z;});
  for(int k=0;k<min(4,(int)ranks.size());k++){
    auto rk=ranks[k]; Sh const& sh=S[rk.idx];bool ok=true;
    for(int m=0;m<128;m++){
      V7 v=x;for(int j=0;j<7;j++)v[j]+=((m>>j)&1)?R:-R;
      E y=endp(v);int t=y[sh.p]-y[sh.r],sum=0;
      for(int u=0;u<20;u++)if(rk.mask>>u&1u){int a=100000;for(F f:sh.ts[u])a=min(a,y[f.a]-y[f.b]+f.s*t);sum+=a;}
      if(sum<100){ok=false;break;}
    }
    if(ok)return true;
  }
  return false;
}
int check(V7 const& x,int R){ E e=endp(x); if(simple(e,R))return 1; if(coupled(x,e,R))return 2; return 0; }
struct Stat{
  uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;
  void print(int a,int b) const {
   cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<centers<<",\"inherited\":"<<inherited<<",\"direct\":"<<direct<<",\"couple\":"<<couple<<",\"split\":"<<split<<",\"half\":"<<half<<",\"halfres\":"<<halfres<<",\"quarter\":"<<quarter<<",\"unresolved\":"<<unresolved<<"}"<<endl;
   assert(centers==inherited+direct+couple+split && half==128*split && quarter==128*halfres);
  }
};
void quarter(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?1:-1;st.quarter++;if(!check(y,1)){st.unresolved++;if(st.unresolved==1){cerr<<"UNRESOLVED ";for(int z:y)cerr<<z<<" ";cerr<<endl;}}}}
void half(V7 const& x,Stat& st){for(int m=0;m<128;m++){V7 y=x;for(int j=0;j<7;j++)y[j]+=((m>>j)&1)?2:-2;st.half++;if(!check(y,2)){st.halfres++;quarter(y,st);}}}
int main(int argc,char**argv) {
  vector<int> a; gen(5,0,64,a,P); gen(4,0,64,a,Q);setup();
  cerr<<"banks "<<P.size()<<" "<<Q.size()<<" census "<<P.size()*Q.size()<<endl;
  assert(P.size()*Q.size()==385533225ULL);
  int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):P.size();
  assert(start>=0&&start<stop&&stop<=(int)P.size());
  int stride=argc>3?atoi(argv[3]):1000;
  for(int s=start;s<stop;s+=stride){int bstop=min(stop,s+stride);Stat st;
    for(int i=s;i<bstop;i++)for(auto &b:Q){
      auto& a=P[i];st.centers++;
      if(min(a.lo,b.lo)>0){st.inherited++;continue;}
      V7 x=a.x;for(int j=4;j<7;j++)x[j]=b.x[j];
      int ans=check(x,4);
      if(ans==1)st.direct++;else if(ans==2)st.couple++;else{st.split++;half(x,st);}
    }
    st.print(s,bstop);
    if(st.unresolved) return 1;
  }
}
```

### Independent evaluator (full9-independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
// Independent implementation: explicit prefix masks and endpoint formulas,
// quarter-unit endpoint coordinates. Positive-even center box corollary previously proved.
using Prefix=array<int,7>; using End=array<int,10>;
struct Bank5{array<int,5>a;int lo,hi;array<int,4>x;};
struct Bank4{array<int,4>a;int lo,hi;array<int,3>x;};
vector<Bank5>P;vector<Bank4>Q;
template<size_t N>int mn(array<int,N>const&a){return *std::min_element(a.begin(),a.end());}
template<size_t N>int mx(array<int,N>const&a){return *std::max_element(a.begin(),a.end());}
void banks(){
 for(int a=0;a<=64;a+=2)for(int b=0;b<=64;b+=2)for(int c=0;c<=64;c+=2){
   int d=64-a-b-c;
   if(d>=0&&d<=64){array<int,4> z={a,b,c,d};Q.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d)}});}
   for(d=0;d<=64;d+=2){int e=64-a-b-c-d;if(e<0||e>64)continue;array<int,5>z={a,b,c,d,e};P.push_back({z,mn(z),mx(z),{4*a,4*(a+b),4*(64-d-e),4*(64-e)}});}
 }
 assert(P.size()==58905&&Q.size()==6545);
}
End endpoints(Prefix const& x){
 int a=x[0],b=x[1],c=x[2],d=x[3],e=x[4],f=x[5],g=x[6];
 return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+256,512};
}
constexpr array<int,10> mask={0,1,17,18,34,36,68,72,8,0};
int norm(int a,int b,int p,int r,int sign){
 int z=0;
 for(int bit=0;bit<7;bit++) z+=std::abs((mask[a]>>bit&1)-(mask[b]>>bit&1)+sign*((mask[p]>>bit&1)-(mask[r]>>bit&1)));
 return z;
}
struct Pair {int i,j;array<int,4> w;};
struct Shift {int p,r;array<Pair,20> pairs;};
vector<Shift> shifts;
void setup(){
 for(int p=0;p<10;p++)for(int r=1;r<=8;r++)if((p+r)&1){
  Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<9;i+=2)for(int j=1;j<9;j+=2){
    s.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
  }
  assert(k==20);shifts.push_back(s);
 }
 assert(shifts.size()==40);
}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(End const& z,int t,int i,int j){
 return min4(z[i+1]-z[i],z[j+1]-z[j],z[i+1]-z[j]-t,z[j+1]-z[i]+t);
}
bool elementary(End const& z,int radius){
 for(auto& s:shifts){int t=z[s.p]-z[s.r],sum=0;
  for(auto& q:s.pairs){int i=q.i,j=q.j;int lo=min4(z[i+1]-z[i]-radius*q.w[0],z[j+1]-z[j]-radius*q.w[1],z[i+1]-z[j]-t-radius*q.w[2],z[j+1]-z[i]+t-radius*q.w[3]);
   sum+=std::max(0,lo);if(sum>=100)return true;
  }
 }return false;
}
int test(Prefix const& x,int radius){
 End z=endpoints(x);
 if(elementary(z,radius))return 1;
 struct Candidate{int sum;int index;array<bool,20> include;};
 vector<Candidate> c;
 for(size_t i=0;i<shifts.size();i++){auto&s=shifts[i];int t=z[s.p]-z[s.r];Candidate y{};y.index=i;
  for(int k=0;k<20;k++){auto&q=s.pairs[k];int v=raw(z,t,q.i,q.j);y.include[k]=v>0;y.sum+=std::max(0,v);}
  if(y.sum>=100)c.push_back(y);
 }
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.sum>b.sum||(a.sum==b.sum&&a.index<b.index);});
 for(size_t a=0;a<c.size()&&a<4;a++){
  auto&y=c[a];auto&s=shifts[y.index];bool ok=true;
  for(int corner=0;corner<128;corner++){Prefix v=x;for(int l=0;l<7;l++)v[l]+=(corner>>l&1)?radius:-radius;
   End zz=endpoints(v);int t=zz[s.p]-zz[s.r],sum=0;
   for(int k=0;k<20;k++)if(y.include[k])sum+=raw(zz,t,s.pairs[k].i,s.pairs[k].j);
   if(sum<100){ok=false;break;}
  }
  if(ok)return 2;
 }
 return 0;
}
struct Counts{uint64_t centers=0,inherited=0,direct=0,couple=0,split=0,half=0,halfres=0,quarter=0,unresolved=0;};
void split(Prefix const& x,int parentR,Counts& c){
 int R=parentR/2;assert(R==2||R==1);
 for(int m=0;m<128;m++){
  Prefix y=x;for(int j=0;j<7;j++)y[j]+=(m>>j&1)?R:-R;
  if(R==2)c.half++;else c.quarter++;
  if(!test(y,R)){
   if(R==1)c.unresolved++;
   else {c.halfres++;split(y,R,c);}
  }
 }
}
int main(int argc,char**argv){
 banks();setup();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):P.size(),stride=argc>3?std::atoi(argv[3]):500;
 assert(start>=0&&start<stop&&stop<=(int)P.size());
 for(int a=start;a<stop;a+=stride){
  int b=std::min(stop,a+stride);Counts c;
  for(int i=a;i<b;i++)for(auto& q:Q){
   auto&p=P[i];c.centers++;
   if(std::min(p.lo,q.lo)>0){c.inherited++;continue;}
   Prefix x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2]};
   int z=test(x,4);
   if(z==1)c.direct++;else if(z==2)c.couple++;else{c.split++;split(x,4,c);}
  }
  assert(c.centers==c.inherited+c.direct+c.couple+c.split&&c.half==128*c.split&&c.quarter==128*c.halfres);
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"centers\":"<<c.centers<<",\"inherited\":"<<c.inherited<<",\"direct\":"<<c.direct<<",\"couple\":"<<c.couple<<",\"split\":"<<c.split<<",\"half\":"<<c.half<<",\"halfres\":"<<c.halfres<<",\"quarter\":"<<c.quarter<<",\"unresolved\":"<<c.unresolved<<"}"<<std::endl;
  if(c.unresolved)return 1;
 }
}
```

### Census audit (audit_full9.py)

```python
"""Reconcile independent exact full-nine-run outputs and their entire row census."""
import json,sys,hashlib
from collections import Counter
from pathlib import Path
primary=Path(sys.argv[1] if len(sys.argv)>1 else 'full9-primary.jsonl')
independent=Path(sys.argv[2] if len(sys.argv)>2 else 'full9-independent.jsonl')
a=[json.loads(l) for l in primary.read_text().splitlines()]
b=[json.loads(l) for l in independent.read_text().splitlines()]
assert a==b and len(a)==118
n=0;total=Counter()
for r in a:
    x,y=r.pop('range')
    assert x==n and y==min(x+500,58905)
    n=y
    assert r['centers']==(y-x)*6545
    assert r['centers']==sum(r[k] for k in ('inherited','direct','couple','split'))
    assert r['half']==128*r['split'] and r['quarter']==128*r['halfres']
    assert r['unresolved']==0
    total.update(r)
assert n==58905 and total['inherited']==141435175
assert dict(total)=={'centers':385533225,'inherited':141435175,'direct':243844348,'couple':247822,'split':5880,'half':752640,'halfres':19,'quarter':2432,'unresolved':0}
print(json.dumps(dict(total),sort_keys=True))
print('primary',hashlib.sha256(primary.read_bytes()).hexdigest())
print('independent',hashlib.sha256(independent.read_bytes()).hexdigest())
```

---

## Source: [ten-run-overlap-minimum-length-4.md](ten-run-overlap-minimum-length-4.md)

Source blob: `369aea8d7a3c807819069dbce8fb090416e07391`.

# Continuous ten-run overlap bound with every run length at least four

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into ten alternating interval runs, each color having measure 64, and each run of real length at least four. Then the maximum of |A∩(B+t)| over real translations t is at least 25. Equivalently the maximum normalized by the measure of either color is at least 25/64 = 0.390625. The upper bound on each length is automatic: the other four same-color runs total at least 16, hence every run has length at most 48. The [previous full at-most-nine-run theorem](nine-run-overlap-full-continuous.md) is a separate result. Ten-run profiles with shorter runs and unrestricted Erdős #36 remain open.

## Exact continuous reduction and symmetry

After exchanging colors if needed, A occupies the first run and B the last. Each color has five run lengths summing to 64. Parameterize by four internal within-color cumulative prefixes from each bank, an eight-coordinate vector. Feasibility places each adjacent prefix gap, including the gaps adjoining fixed endpoints 0 and 64, at least four.

Round each prefix to the nearest multiple of four using a common monotone tie rule that commutes with translation by four. The endpoint prefixes remain fixed, each coordinate error is at most two, and the minimum-gap condition is preserved since rounding is monotone and equivariant under addition by four. Thus every feasible real profile lies in a closed radius-two box about a lattice center whose ten lengths are positive multiples of four.

Dividing each bank's lengths by four gives a positive composition of 16 into five parts, so there are binomial(15,4)=1,365 banks on each side. The full lattice has 1,863,225 centers.

Reflection of the physical interval followed by a color exchange maps the ordered bank pair (A-bank,B-bank) to (reverse(B-bank),reverse(A-bank)). It preserves the maximum shifted overlap: reflection negates the translation, and exchanging the two colors also preserves the maximum since |B∩(A+t)|=|A∩(B−t)|. The transformation on prefix coordinates is a permutation with sign changes and additive constants (reverse prefixes are 64 minus the corresponding original prefixes), hence takes each radius-two box to the reflected/exchanged box of its transformed center, preserving the feasible subset. Its lattice orbit is fixed exactly when the first bank equals the reverse of the second. There are 1,365 fixed centers and every other orbit has size two, so exactly 932,295 representatives suffice. For lexicographically sorted banks, take the representative whenever the first bank's index is at most the index of the reversed second bank. The two programs independently enumerate this same triangular representative set.

## Exact overlap certificates

Let E_0,...,E_10 denote the eleven alternating physical interval endpoints, affine in the eight bank prefixes. For each tested shift t=E_p−E_r with 0≤p≤9, 1≤r≤10 and p+r odd, use the twenty-five opposite-color pairs. The fifty indexed candidates suffice as witnesses; no claim of exhaustiveness is required. For even i=0,2,...,8 and odd j=1,3,...,9, the translated pair overlap is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

The identity subtracts the greater left endpoint from the lesser right endpoint, then clips below at zero. The twenty-five pair overlaps sum to |A∩(B+t)| since intervals of each color have disjoint interiors.

In a box with center X and radius R, every affine form f(Y) has lower bound f(X)−R||grad f||_1. Applying this to all four arguments of each intersection minimum, clipping at zero, and summing gives a uniform sufficient lower bound for a shift.

If this direct test fails at all fifty shifts, rank them by overlap at the box center and consider up to four with center value at least 25. For each keep the pair terms with strictly positive center overlap. The sum of the selected **unclipped minima** is concave as a function of the prefix coordinates, and on feasible points it is bounded above by the true overlap because discarded terms are nonnegative and clipping only increases a raw minimum. For the primary verifier, evaluate the selected sum at all 256 corners of the eight-dimensional box; any point of that box is a convex combination of those corners. If every corner has value at least 25, the candidate certifies the entire feasible box even if some corners are infeasible.

When neither test passes, bisect all eight coordinates and test the 256 closed children that cover the parent. Repeat at radius one, half, and quarter. A child with no feasible profile may be discarded exactly: propagate each bank's earliest possible prefixes from zero, forcing each gap at least four and each coordinate to remain in its box interval; reject only when a propagated prefix exceeds its upper bound or the last prefix cannot leave four units before 64. Greedy earliest-prefix propagation is necessary and sufficient because no later prefix can be smaller than the earliest permitted predecessor plus four, whereas choosing those earliest prefixes constructs a feasible bank whenever the final condition passes. Bank feasibility is independent across colors.

All computations use quarter-length units (box radii 8,4,2,1 and score threshold 100). The first verifier uses endpoint coefficients derived from the number of completed runs of each color.

## Independent feasible-vertex certificate

The independent evaluator uses direct endpoint formulas and explicit endpoint masks, independently enumerates banks by recursive compositions, and replaces the full-box coupled test by exact feasible-polytope vertex testing. It also strengthens the direct lower bounds for the two run-length arguments using their known feasible minimum of four.

For a bank of four internal prefixes x_1,...,x_4 in quarter units, define y_i=x_i−16i. Its feasible constraints become

```
0 ≤ y_1 ≤ y_2 ≤ y_3 ≤ y_4 ≤ 176,
clip_lo_i ≤ y_i ≤ clip_hi_i,
```

where clip_lo_i=max(0,X_i−16i−R) and clip_hi_i=min(176,X_i−16i+R). These are ordered intervals with individual lower and upper bounds. The upper 176 comes from 256−5×16, leaving the final minimum gap. Feasibility can again be checked by the greedy earliest-value propagation.

Every vertex of this ordered-interval polytope assigns each maximal block of equal y values a value equal to a bound of at least one coordinate in that block. Otherwise all coordinates of that block can be increased or decreased slightly together, preserving their bounds and order with the two neighboring blocks. Such a point is a midpoint of distinct feasible points and is not a vertex. Therefore every vertex is among the monotone assignments obtained by enumerating the clipped lower and upper bound values and keeping assignments satisfying each coordinate's interval. Extra feasible assignments do not weaken correctness. Taking the Cartesian product of the two banks' feasible assignments includes all vertices of the feasible eight-coordinate polytope. Since the selected unclipped sum is concave, its minimum on that compact polytope is bounded below by the minimum on its vertices; the finite enumeration suffices. Thus the independent implementation tests only this feasible vertex superset, rather than all infeasible corners of the ambient cube.

This is a distinct and reusable exact certificate. Its tighter feasible-domain bounds reduce the number of subdivisions without changing the statement being certified. It does not presume that the primary and secondary partition counts must be identical.

## Complete replicated census

Both implementations cover all 932,295 reflection/exchange representatives, in the same 55 contiguous first-bank index tranches covering indices 0 through 1,364. Each tranche has the same exact number of representatives, fixed centers and represented full centers. Both evaluators return zero uncovered feasible boxes. Their dispositions differ because the second exact certificate tests a smaller feasible region.

| Disposition | Primary ambient-box certificate | Independent feasible-vertex certificate |
|---|---:|---:|
| Canonical centers | 932,295 | 932,295 |
| Full centers represented | 1,863,225 | 1,863,225 |
| Fixed centers | 1,365 | 1,365 |
| Direct certificates | 388,237 | 415,771 |
| Coupled certificates | 395,318 | 441,962 |
| Split radius-two centers | 148,740 | 74,562 |
| Radius-one children | 38,077,440 | 19,087,872 |
| Infeasible radius-one children | 0 | 0 |
| Radius-one residuals | 48,748 | 10,797 |
| Half-radius children | 12,479,488 | 2,764,032 |
| Infeasible half-radius children | 6,912,744 | 925,104 |
| Half-radius residuals | 30 | 1 |
| Quarter-radius children | 7,680 | 256 |
| Infeasible quarter-radius children | 5,296 | 128 |
| Unresolved feasible quarter-radius children | 0 | 0 |

The aggregate census verifies all canonical profiles and their reflected partners; the dyadic boxes cover the continuous domain, not just the lattice points. The minimum-four ten-run theorem follows.

### Separate near-boundary observation using the nine-run theorem

If a ten-run balanced profile has a shortest run of length ℓ, recolor that run as its opposite color, reducing the run count by at least one. Restore balance by recoloring a segment of length ℓ at the edge of an excess-color run adjacent to a depleted-color run, extending the depleted run. A run of the excess color long enough exists: the excess color has total measure 64+ℓ and at most five runs, and its longest run is at least (64+ℓ)/5 > ℓ because ℓ≤64/5. This operation does not increase the number of runs. The resulting balanced profile has at most nine runs, so the [full nine-run theorem](nine-run-overlap-full-continuous.md) guarantees overlap ≥25. For any fixed shift, transferring back can lose at most 2ℓ of overlap, since the recoloring and restoration change each color by an addition and a removal of measure ℓ, and previously counted points are lost only by removal from one of the two intersecting sets. Consequently the original overlap is at least 25−2ℓ. In particular, for ℓ≤0.31964064 the normalized lower bound is at least 0.38063623. This is a different, weaker boundary-strip threshold, not a proof of the 25/64 ten-run theorem for small gaps.

## Reproduce

Save the two exact C++17 verifiers and the audit below as the indicated filenames. Run:

```sh
g++ -O3 -std=c++17 ten_min4_primary.cpp -o ten_min4_primary
g++ -O3 -std=c++17 ten_min4_independent.cpp -o ten_min4_independent
./ten_min4_primary 0 1365 25 > ten-min4-primary.log
./ten_min4_independent 0 1365 25 > ten-min4-independent.log
python3 audit_ten_min4.py
```

The executables stop with nonzero status on an unresolved quarter-radius child (or on a split-center profile whose exact center maximum is below 25). The audit matches the center partitions across the two implementations, verifies all expected counts, and checks all 55 contiguous tranches. The differing subdivision partitions are intentional. SHA-256 of primary log: `6ce8a83242a8c08b9951ade8d21f73d3a12374e9d5b6bea3fcf20d21e1449022`; independent log: `0923e0b26feac3b1568b5353f5fc53beb725d862e8453e4ca3ae4f64f3196ad2`.

### Primary verifier (ten_min4_primary.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <vector>
using namespace std;
// Ten alternating slots, 5 per color; quarter units, min gap 16.
using Bank=array<int,5>; using X=array<int,8>;using E=array<int,11>;
struct Profile{Bank a;array<int,4> x;int lo,hi,rev;};
vector<Profile> banks;
int W[11][8]{},K[11]{};
struct F{int a,b,s,w;};using Term=array<F,4>;struct SH{int p,r;array<Term,25> ts;};
vector<SH>S;
void setup(){
 for(int a=4;a<=48;a+=4)for(int b=4;b<=48;b+=4)for(int c=4;c<=48;c+=4)for(int d=4;d<=48;d+=4){
  int e=64-a-b-c-d;if(e<4||e>48)continue;Bank q={a,b,c,d,e};banks.push_back({q,{4*a,4*(a+b),4*(a+b+c),4*(64-e)},*min_element(q.begin(),q.end()),*max_element(q.begin(),q.end()),-1});
 }
 assert(banks.size()==1365);map<Bank,int> lookup;for(int i=0;i<(int)banks.size();i++)lookup[banks[i].a]=i;
 for(auto &p:banks){Bank r=p.a;reverse(r.begin(),r.end());p.rev=lookup.at(r);}
 for(int i=0;i<(int)banks.size();i++)assert(banks[banks[i].rev].rev==i);
 for(int i=0;i<=10;i++){int a=(i+1)/2,b=i/2;if(a==5)K[i]+=256;else if(a)W[i][a-1]=1;if(b==5)K[i]+=256;else if(b)W[i][b+3]=1;}
 for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)%2==1){SH s;s.p=p;s.r=r;int u=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2){
   Term t{{{i+1,i,0,0},{j+1,j,0,0},{i+1,j,-1,0},{j+1,i,1,0}}};
   for(auto &f:t)for(int l=0;l<8;l++)f.w+=abs(W[f.a][l]-W[f.b][l]+f.s*(W[p][l]-W[r][l]));s.ts[u++]=t;
  }S.push_back(s);
 }assert(S.size()==50);
}
E endpoints(X const& x){E e{};for(int i=0;i<11;i++){e[i]=K[i];for(int l=0;l<8;l++)e[i]+=W[i][l]*x[l];}return e;}
bool feasible(X const& x,int R){
 for(int b=0;b<2;b++){int prev=0;for(int j=0;j<4;j++){int k=4*b+j;prev=max(x[k]-R,prev+16);if(prev>x[k]+R)return false;}if(prev+16>256)return false;}return true;
}
int score(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int exhaustive(E const&e){int m=0;for(int p=0;p<=10;p++)for(int r=0;r<=10;r++)m=max(m,score(e,e[p]-e[r]));return m;}
int certify(X const&x,int R){
 E e=endpoints(x);
 for(auto &s:S){int sum=0,t=e[s.p]-e[s.r];for(auto &z:s.ts){int m=100000;for(F f:z){m=min(m,e[f.a]-e[f.b]+f.s*t-R*f.w);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100)return 1;}}
 struct Rk{int z,k;uint32_t m;};vector<Rk>rr;
 for(int k=0;k<50;k++){auto&s=S[k];int t=e[s.p]-e[s.r],sum=0;uint32_t m=0;for(int u=0;u<25;u++){int v=100000;for(F f:s.ts[u])v=min(v,e[f.a]-e[f.b]+f.s*t);if(v>0){m|=1u<<u;sum+=v;}}if(sum>=100)rr.push_back({sum,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(int k=0;k<min(4,(int)rr.size());k++){auto rk=rr[k];auto&s=S[rk.k];bool ok=true;for(int m=0;m<256;m++){X y=x;for(int j=0;j<8;j++)y[j]+=((m>>j)&1)?R:-R;E a=endpoints(y);int t=a[s.p]-a[s.r],sum=0;for(int u=0;u<25;u++)if(rk.m>>u&1){int v=100000;for(F f:s.ts[u])v=min(v,a[f.a]-a[f.b]+f.s*t);sum+=v;}if(sum<100){ok=false;break;}}if(ok)return 2;}
 return 0;
}
struct Stats{uint64_t canon=0,full=0,fixed=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const& x,int R,int depth,Stats&st){
 assert(depth<3);for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=((m>>k)&1)?R:-R;st.child[depth]++;if(!feasible(y,R)){st.empty[depth]++;continue;}if(certify(y,R))continue;st.childres[depth]++;if(depth<2)refine(y,R/2,depth+1,st);else{cout<<"UNRESOLVED R="<<R<<" X=";for(int a:y)cout<<a<<",";cout<<endl;}}}
int main(int argc,char**argv){
 setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1365,step=argc>3?atoi(argv[3]):25;assert(start>=0&&start<stop&&stop<=1365);
 for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;
  for(int i=a;i<b;i++)for(int j=0;j<1365;j++){
   if(i>banks[j].rev)continue;st.canon++;bool fixed=i==banks[j].rev;st.fixed+=fixed;st.full+=fixed?1:2;auto&p=banks[i];auto&q=banks[j];X x={p.x[0],p.x[1],p.x[2],p.x[3],q.x[0],q.x[1],q.x[2],q.x[3]};
   int z=certify(x,8);
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int exact=exhaustive(endpoints(x));st.minimum=min(st.minimum,exact);
    if(exact<100){st.below++;cout<<"CENTER_BELOW score="<<exact<<" A=";for(int t:p.a)cout<<t<<",";cout<<" B=";for(int t:q.a)cout<<t<<",";cout<<endl;continue;}
    refine(x,4,0,st);
   }
  }
  cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<endl;
  assert(st.canon==st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below||st.childres[2])return 1;
 }
}
```

### Independent verifier (ten_min4_independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
using Bank=array<int,5>;using X=array<int,8>;using E=array<int,11>;using Q=array<int,4>;
struct Profile{Bank lengths;Q x;};
vector<Profile> bank;
void generate(int n,int remain,Bank& q){
 if(n==4){if(remain<4||remain>48||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=4;k<=48;k+=4){if(remain-k<4*(4-n))break;q[n]=k;generate(n+1,remain-k,q);}
}
E ends(X const&x){
 auto[a,b,c,d,e,f,g,h]=x;return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+h,256+h,512};
}
constexpr int mask[11]={0,1,17,18,34,36,68,72,136,128,0};
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;array<Pair,25> pairs;};
vector<Shift> sh;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<8;k++)n+=std::abs((mask[a]>>k&1)-(mask[b]>>k&1)+h*((mask[p]>>k&1)-(mask[r]>>k&1)));return n;}
void shifts(){for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift t;t.p=p;t.r=r;int k=0;
 for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)t.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
 assert(k==25);sh.push_back(t);}assert(sh.size()==50);}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){
 for(auto&s:sh){int t=e[s.p]-e[s.r],sum=0;for(auto&q:s.pairs){int i=q.i,j=q.j;
  // Extra valid lower bounds on each run length: feasible min4 => 16 units.
  int m=min4(std::max(16,e[i+1]-e[i]-R*q.w[0]),std::max(16,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=100)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 16,32,48,64. Then all y are
// nondecreasing and within [0,176]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-16*(i+1)-R);v.hi[i]=std::min(176,x[4*bank+i]-16*(i+1)+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=16*(j+1);out.push_back(p);return;}
 for(int z:bounds)if(z>=v.lo[i]&&z<=v.hi[i]&&(!i||z>=q[i-1])){q[i]=z;genverts(i+1,v,bounds,q,out);}
}
vector<Q> vertices(Intervals const&v){
 vector<int>b;for(int i=0;i<4;i++){b.push_back(v.lo[i]);b.push_back(v.hi[i]);}std::sort(b.begin(),b.end());b.erase(std::unique(b.begin(),b.end()),b.end());
 vector<Q>out;Q q{};genverts(0,v,b,q,out);return out;
}
int test(X const&x,int R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;
 E e=ends(x);if(direct(e,R))return 1;
 struct Candidate{int score,k;uint32_t mask;};vector<Candidate> c;
 for(int k=0;k<50;k++){auto&s=sh[k];int t=e[s.p]-e[s.r],z=0;uint32_t mask=0;for(int j=0;j<25;j++){auto&q=s.pairs[j];int u=raw(e,t,q.i,q.j);if(u>0){z+=u;mask|=1u<<j;}}if(z>=100)c.push_back({z,k,mask});}
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.score>b.score||(a.score==b.score&&a.k<b.k);});
 if(c.empty())return 0;
 auto u=vertices(a),v=vertices(b);assert(!u.empty()&&!v.empty());
 for(size_t k=0;k<c.size()&&k<4;k++){auto&z=c[k];auto&s=sh[z.k];bool ok=true;
  for(auto&p:u){for(auto&q:v){X Y={p[0],p[1],p[2],p[3],q[0],q[1],q[2],q[3]};E e2=ends(Y);int t=e2[s.p]-e2[s.r],sum=0;
    for(int j=0;j<25;j++)if(z.mask>>j&1){auto&r=s.pairs[j];sum+=raw(e2,t,r.i,r.j);}if(sum<100){ok=false;break;}}
    if(!ok)break;
  }if(ok)return 2;
 }return 0;
}
int fullscore(E const&e){int m=0;for(int a:e)for(int b:e){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=std::max(0,raw(e,a-b,i,j));m=std::max(z,m);}return m;}
struct Stats{uint64_t canon=0,full=0,fixed=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const&x,int R,int d,Stats&st){
 for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.empty[d]++;else if(z==0){st.childres[d]++;if(d<2)refine(y,R/2,d+1,st);else{std::cout<<"UNRESOLVED R="<<R<<" X=";for(int j:y)std::cout<<j<<",";std::cout<<std::endl;}}}
}
int main(int argc,char**argv){
 Bank q{};generate(0,64,q);assert(bank.size()==1365);shifts();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):1365,step=argc>3?std::atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=std::min(a+step,stop);Stats st;
  // Canonical pairs by comparing A with reverse B in lexicographic bank order.
  for(int i=a;i<b;i++)for(int j=i;j<1365;j++){
   auto&p=bank[i];auto&r=bank[j];Q y{};int cum=0;for(int k=0;k<4;k++)y[k]=4*(cum+=r.lengths[4-k]);X x={p.x[0],p.x[1],p.x[2],p.x[3],y[0],y[1],y[2],y[3]};
   st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   int z=test(x,8);assert(z>=0);
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int m=fullscore(ends(x));st.minimum=std::min(st.minimum,m);
    if(m<100){st.below++;std::cout<<"CENTER_BELOW "<<m<<" ";for(int w:x)std::cout<<w<<",";std::cout<<std::endl;}
    else refine(x,4,0,st);
   }
  }
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<std::endl;
  assert(st.canon==st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below||st.childres[2])return 1;
 }
}
```

### Census audit (audit_ten_min4.py)

```python
"""Reconcile two independent exact certifications; methods have distinct partitions."""
import json, sys, hashlib
from pathlib import Path
from collections import Counter
files=[Path(sys.argv[1] if len(sys.argv)>1 else 'ten-min4-primary.log'),Path(sys.argv[2] if len(sys.argv)>2 else 'ten-min4-independent.log')]
logs=[[json.loads(l) for l in p.read_text().splitlines()] for p in files]
assert len(logs[0])==len(logs[1])==55
alltot=[]
for r in logs:
    n=0;t=Counter();ch=[0]*3;em=[0]*3;re=[0]*3
    for a in r:
        i,j=a['range'];assert i==n and j==min(i+25,1365);n=j
        assert a['canon']==sum(1365-k for k in range(i,j))
        assert a['fixed']==j-i and a['full']==2*a['canon']-a['fixed']
        assert a['canon']==a['direct']+a['couple']+a['split'] and a['below']==0
        assert a['child'][0]==256*a['split'] and a['child'][1]==256*a['childres'][0] and a['child'][2]==256*a['childres'][1] and a['childres'][2]==0
        for k,z in [('child',ch),('empty',em),('childres',re)]:
            for h,v in enumerate(a[k]):z[h]+=v
        t.update({k:v for k,v in a.items() if k in ('canon','full','fixed','direct','couple','split','below')})
    assert (n,t['canon'],t['full'],t['fixed'],t['below'],re[2])==(1365,932295,1863225,1365,0,0)
    alltot.append({'totals':dict(t),'children':ch,'empty':em,'residual':re})
    print(alltot[-1])
for a,b in zip(*logs):
    assert all(a[k]==b[k] for k in ('range','canon','full','fixed'))
expected=[
    ({'direct':388237,'couple':395318,'split':148740},[38077440,12479488,7680],[0,6912744,5296],[48748,30,0]),
    ({'direct':415771,'couple':441962,'split':74562},[19087872,2764032,256],[0,925104,128],[10797,1,0])
]
for t,(counts,ch,em,re) in zip(alltot,expected):
    assert all(t['totals'][k]==v for k,v in counts.items())
    assert t['children']==ch and t['empty']==em and t['residual']==re
for p in files:print(p,hashlib.sha256(p.read_bytes()).hexdigest())
```


---

## Source: [ten-run-overlap-minimum-length-2.md](ten-run-overlap-minimum-length-2.md)

Source blob: `63b5704b5bcb3b67986cb95264656f59576b0485`.

# Continuous ten-run overlap bound with every run length at least two

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into ten alternating interval runs, both colors of measure 64 and each run of real length at least two. Then max over real t of |A∩(B+t)| is at least 25, or 25/64 under normalization by the measure of one color. The maximum run length is automatically at most 56 because each same-color bank has four other lengths of at least two. This completes all minimum-two ten-run profiles, but not shorter-run profiles or unrestricted Erdős #36.

The [minimum-four ten-run theorem](ten-run-overlap-minimum-length-4.md) is the sole inherited theorem for the center boxes identified below. We also use its reflection/exchange and concave feasible-vertex methods, with a **new coarser nonnegative lattice** and exact local feasible support functions.

## Reduction: nearest-four nonnegative lattice plus eight-dimensional symmetry

By exchanging colors if needed, A occupies the first interval and B the last. Each color has five lengths summing to 64. Use the four internal cumulative prefixes in each bank as eight coordinates. Feasible bank prefixes have fixed endpoints 0,64 and each consecutive gap at least two.

Round each prefix to the nearest multiple of four with a common monotone tie rule, fixing bank endpoints. Each prefix moves at most two, and monotonicity preserves nonnegative gaps. It need not preserve the smaller minimum-two gap. Therefore use **all nonnegative centers**, including centers with zero gaps, and enforce true minimum-two feasibility inside each radius-two box. This covers every feasible real profile.

Dividing lengths by four gives a weak composition of 16 into five parts. There are binomial(20,4)=4,845 banks on each side, or 23,474,025 full centers. This grid is much smaller than the positive-even nearest-two lattice of 31,465 banks on each side (990,046,225 full centers).

As in the previous theorem, reflecting the physical interval and exchanging colors maps the ordered pair of banks (A,B) to (reverse(B),reverse(A)), preserving the maximum overlap and the associated feasible radius-two box. The prefix transformation is a signed coordinate permutation with constants, so the radius and nonnegative center domain are preserved. The fixed centers are exactly the 4,845 pairs with A=reverse(B). Taking lexicographic index(A)≤index(reverse(B)) leaves 11,739,435 representatives, each nonfixed pair representing two centers. To enumerate directly, choose indices i≤j in the sorted bank list, take A as bank i and B as the reverse of bank j.

For each representative, if every center gap is at least eight, each actual gap is at least four since rounding moves each endpoint by at most two in prefix space. Thus that entire feasible box inherits the minimum-four theorem. Other feasible boxes need new certificates. Boxes with no feasible minimum-two profile are discarded exactly as described next, not assumed empty from the center.

## Feasible bank vertices and exact support

Use quarter-length units: the threshold is 100, the fixed bank endpoint is 256, the minimum gap is eight, and the dyadic radii are 8,4,2,1. In a bank let x_i, i=1,...,4, be the internal prefix coordinates in these units. Define y_i=x_i−8i. Then feasible prefixes are exactly ordered coordinates satisfying

```
0 ≤ y_1 ≤ y_2 ≤ y_3 ≤ y_4 ≤ 216,
L_i ≤ y_i ≤ U_i,
L_i = max(0,X_i−8i−R),  U_i = min(216,X_i−8i+R).
```

The upper 216 is 256−5×8. These clipped intervals are empty as a bank if greedy earliest-value propagation fails: start from zero, choose each next value to be max(previous,L_i), and reject if that exceeds U_i. Any other feasible selection must be at least the greedy selection coordinatewise, and if propagation succeeds it constructs a feasible ordered assignment. Since banks are independent, a full box is feasible precisely when both bank polytopes are nonempty.

Every vertex of such an ordered interval polytope has each maximal consecutive block of equal y-values fixed at some coordinate bound of that block. If a block has no tight bound, perturb it up and down slightly, preserving the inequalities and strict gaps to its two neighbors; the point lies on a nontrivial segment and hence is not a vertex. This proves that enumerating all monotone assignments from the finite list of clipped bounds that satisfy each variable's interval includes every vertex. A second enumeration partitions the ordered coordinate indices into consecutive blocks, assigns each block a value anchored at one of its members' two clipped bounds, and retains only assignments respecting all inequalities. This also includes all vertices; duplicate assignments are harmless and are removed in the independent evaluator. Transform back by adding 8i.

For a linear form f(x_A,x_B)=c+u·x_A+v·x_B, the exact minimum on the feasible box is c+min_P u·x_A+min_Q v·x_B, because the feasible banks P and Q are independent products. A linear function reaches its minimum at a vertex of each nonempty compact polytope. Consequently the independent implementation can compute the exact minimum of each affine argument below using local bank vertex lists and cache the minima for the 131 distinct local coefficient vectors used by the shift formulas. Each computed local support is exact; summing the resulting lower bounds for distinct intersection terms is a sufficient certificate, not a claim to compute the exact joint minimum overlap.

## Direct and coupled overlap certificates

Let E_0,...,E_10 be the eleven alternating physical endpoints, affine functions of the eight prefixes. For fifty candidate translations t=E_p−E_r with 0≤p≤9, 1≤r≤10 and p+r odd, sum the twenty-five opposite-color interval intersections. For even i=0,2,...,8 and odd j=1,3,...,9 the contribution is

```
max(0,min(E_(i+1)-E_i, E_(j+1)-E_j, E_(i+1)-E_j-t, E_(j+1)-E_i+t)).
```

On feasible profiles (including at the limiting boundary) this subtracts the greater left endpoint from the lesser right endpoint and clips below at zero. Since intervals within a color have disjoint interiors, the sum is the cross-color overlap. Only sufficient witnesses are sought, so exhaustiveness of the fifty candidate shifts is not necessary.

The primary evaluator lower-bounds each affine argument f on a radius-R box about X by f(X)−R||grad f||_1. It also clamps the lower bound of each run-length argument at the feasible minimum of eight quarter units. Then it takes each minimum, clips, and sums; a shift certifies if this reaches 100. The second evaluator instead uses the exact local feasible affine minima from the support computation above. Both are rigorous uniform lower bounds.

When direct testing fails, rank shifts by their clipped score at the center and select up to the four best with score at least 100. Keep only pair terms with positive center contribution. Sum their **unclipped four-way affine minima**, a concave function no greater than the true overlap at any feasible point (because discarded terms are nonnegative and clipping only increases a raw minimum). The ranking may be evaluated even at an infeasible center; it is merely a proposal-selection heuristic and cannot create an acceptance.

Every point of the feasible product polytope is a convex combination of its vertices. The Cartesian product of the two enumerated bank vertex supersets includes all its vertices. Thus evaluating the selected concave sum at that Cartesian product gives a valid sufficient lower bound: if all values reach 100, every feasible profile in the box does as well. The primary verifier enumerates all monotone assignments to the clipped bounds; the independent verifier uses the independently generated equal-block anchors.

If neither test passes, split all eight coordinates into 256 closed children covering the parent and repeat the direct/vertex tests and exact feasibility checks. Continue through the radius-one, half-radius, and quarter-radius levels. No unresolved feasible quarter-radius child remains in either complete replay.

## Complete exact census, two independent strategies

The primary and independent verifiers have different direct bound methods and vertex enumeration routines. They independently enumerate the same canonical center lattice. All 194 contiguous first-bank row tranches have matching counts of representatives, represented full centers, fixed centers, inherited centers, and infeasible roots. Their distinct detailed certificate partitions are as follows.

| Disposition | Primary | Independent exact support |
|---|---:|---:|
| Canonical centers | 11,739,435 | 11,739,435 |
| Full centers represented | 23,474,025 | 23,474,025 |
| Fixed centers | 4,845 | 4,845 |
| Inherited minimum-four boxes | 22,155 | 22,155 |
| Exactly infeasible root boxes | 1,508,409 | 1,508,409 |
| Direct certificates | 7,687,888 | 8,412,740 |
| Coupled certificates | 2,162,149 | 1,470,936 |
| Radius-two representatives split | 358,834 | 325,195 |
| Radius-one children | 91,861,504 | 83,249,920 |
| Infeasible radius-one children | 26,967,967 | 22,533,924 |
| Radius-one residuals | 94,869 | 85,051 |
| Half-radius children | 24,286,464 | 21,773,056 |
| Infeasible half-radius children | 6,170,290 | 4,667,104 |
| Half-radius residuals | 304 | 285 |
| Quarter-radius children | 77,824 | 72,960 |
| Infeasible quarter-radius children | 19,584 | 16,832 |
| Unresolved feasible quarter-radius children | 0 | 0 |

The independent exact support test certifies 724,852 additional root boxes directly relative to the primary direct-test count. The disposition partitions differ by design. A separate Python audit verifies all expected coverage conditions, the entire row partition, matching lattice/feasibility counts, and zero unresolved cases.

Because the boxes and their subdivisions cover the continuous feasible domain, and reflection/exchange covers every omitted center's corresponding feasible box, not just its center, the theorem follows. Shorter-run ten-run profiles and arbitrary numbers of runs remain outside the result.

## Reproduce

Save the verifiers and the audit below as the indicated filenames. Run:

```sh
g++ -O3 -std=c++17 ten_min2_primary.cpp -o ten_min2_primary
g++ -O3 -std=c++17 ten_min2_independent.cpp -o ten_min2_independent
./ten_min2_primary 0 4845 25 > ten-min2-primary.log
./ten_min2_independent 0 4845 25 > ten-min2-independent.log
python3 audit_ten_min2.py --complete
```

The full audit is required: an executable exit alone does not certify zero unresolved children. It checks the entire expected lattice census and absence of any unresolved log entry, validates each tranche's exact subdivision counts, and compares both root partitions. Primary log SHA-256: `d83674c20b6da2479c6a247bdaa5ee3e71d91b801da05a7e82cb66739488026b`. Independent log SHA-256: `06b2f316fc65269fdc0d8d3ebe7610e449b94331ae973c487db9014b5df6c574`.

### Primary verifier (ten_min2_primary.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
using Bank=array<int,5>;using X=array<int,8>;using E=array<int,11>;using Q=array<int,4>;
struct Profile{Bank lengths;Q x;};
vector<Profile> bank;
void generate(int n,int remain,Bank& q){
 if(n==4){if(remain<0||remain>64||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=0;k<=64;k+=4){if(remain-k<0)break;q[n]=k;generate(n+1,remain-k,q);}
}
E ends(X const&x){
 auto[a,b,c,d,e,f,g,h]=x;return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+h,256+h,512};
}
constexpr int mask[11]={0,1,17,18,34,36,68,72,136,128,0};
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;array<Pair,25> pairs;};
vector<Shift> sh;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<8;k++)n+=std::abs((mask[a]>>k&1)-(mask[b]>>k&1)+h*((mask[p]>>k&1)-(mask[r]>>k&1)));return n;}
void shifts(){for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift t;t.p=p;t.r=r;int k=0;
 for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)t.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
 assert(k==25);sh.push_back(t);}assert(sh.size()==50);}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){
 for(auto&s:sh){int t=e[s.p]-e[s.r],sum=0;for(auto&q:s.pairs){int i=q.i,j=q.j;
  // Extra valid lower bounds on each run length: feasible min2 => 8 units.
  int m=min4(std::max(8,e[i+1]-e[i]-R*q.w[0]),std::max(8,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=100)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 8,16,24,32. Then all y are
// nondecreasing and within [0,216]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-8*(i+1)-R);v.hi[i]=std::min(216,x[4*bank+i]-8*(i+1)+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=8*(j+1);out.push_back(p);return;}
 for(int z:bounds)if(z>=v.lo[i]&&z<=v.hi[i]&&(!i||z>=q[i-1])){q[i]=z;genverts(i+1,v,bounds,q,out);}
}
vector<Q> vertices(Intervals const&v){
 vector<int>b;for(int i=0;i<4;i++){b.push_back(v.lo[i]);b.push_back(v.hi[i]);}std::sort(b.begin(),b.end());b.erase(std::unique(b.begin(),b.end()),b.end());
 vector<Q>out;Q q{};genverts(0,v,b,q,out);return out;
}
int test(X const&x,int R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;
 E e=ends(x);if(direct(e,R))return 1;
 struct Candidate{int score,k;uint32_t mask;};vector<Candidate> c;
 for(int k=0;k<50;k++){auto&s=sh[k];int t=e[s.p]-e[s.r],z=0;uint32_t mask=0;for(int j=0;j<25;j++){auto&q=s.pairs[j];int u=raw(e,t,q.i,q.j);if(u>0){z+=u;mask|=1u<<j;}}if(z>=100)c.push_back({z,k,mask});}
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.score>b.score||(a.score==b.score&&a.k<b.k);});
 if(c.empty())return 0;
 auto u=vertices(a),v=vertices(b);assert(!u.empty()&&!v.empty());
 for(size_t k=0;k<c.size()&&k<4;k++){auto&z=c[k];auto&s=sh[z.k];bool ok=true;
  for(auto&p:u){for(auto&q:v){X Y={p[0],p[1],p[2],p[3],q[0],q[1],q[2],q[3]};E e2=ends(Y);int t=e2[s.p]-e2[s.r],sum=0;
    for(int j=0;j<25;j++)if(z.mask>>j&1){auto&r=s.pairs[j];sum+=raw(e2,t,r.i,r.j);}if(sum<100){ok=false;break;}}
    if(!ok)break;
  }if(ok)return 2;
 }return 0;
}
int fullscore(E const&e){int m=0;for(int a:e)for(int b:e){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=std::max(0,raw(e,a-b,i,j));m=std::max(z,m);}return m;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const&x,int R,int d,Stats&st){
 for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.empty[d]++;else if(z==0){st.childres[d]++;if(d<2)refine(y,R/2,d+1,st);else{std::cout<<"UNRESOLVED R="<<R<<" X=";for(int j:y)std::cout<<j<<",";std::cout<<std::endl;}}}
}
int main(int argc,char**argv){
 Bank q{};generate(0,64,q);assert(bank.size()==4845);shifts();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):4845,step=argc>3?std::atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=std::min(a+step,stop);Stats st;
  // Canonical pairs by comparing A with reverse B in lexicographic bank order.
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=bank[i];auto&r=bank[j];Q y{};int cum=0;for(int k=0;k<4;k++)y[k]=4*(cum+=r.lengths[4-k]);X x={p.x[0],p.x[1],p.x[2],p.x[3],y[0],y[1],y[2],y[3]};
   st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(*std::min_element(p.lengths.begin(),p.lengths.end())>=8 && *std::min_element(r.lengths.begin(),r.lengths.end())>=8){st.inherited++;continue;} int z=test(x,8);if(z<0){st.rootempty++;continue;}
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int m=fullscore(ends(x));st.minimum=std::min(st.minimum,m);
    if(m<100&&*std::min_element(p.lengths.begin(),p.lengths.end())>=4&&*std::min_element(r.lengths.begin(),r.lengths.end())>=4){st.below++;std::cout<<"CENTER_BELOW "<<m<<" ";for(int w:x)std::cout<<w<<",";std::cout<<std::endl;}
    else refine(x,4,0,st);
   }
  }
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<std::endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below)return 1;
 }
}
```

### Independent exact-support verifier (ten_min2_independent.cpp)

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,4>;using B=array<int,5>;using X=array<int,8>;using E=array<int,11>;
struct Profile{B gaps;Q x;int lo;};
vector<Profile>P;
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C;
map<Q,int> idx;
struct Form{int a,b,h,ia,ib,k;};
using Term=array<Form,4>;
struct Shift{int p,r;array<Term,25>terms;};
vector<Shift>S;
constexpr int masks[11]={0,1,17,18,34,36,68,72,136,128,0};
constexpr int cons[11]={0,0,0,0,0,0,0,0,0,256,512};
int intern(Q const&q){auto it=idx.find(q);if(it!=idx.end())return it->second;int n=C.size();C.push_back(q);idx[q]=n;return n;}
Form form(int a,int b,int h,int p,int r){
 Q u{},v{};for(int j=0;j<8;j++){int z=(masks[a]>>j&1)-(masks[b]>>j&1)+h*((masks[p]>>j&1)-(masks[r]>>j&1));(j<4?u[j]:v[j-4])=z;}
 return {a,b,h,intern(u),intern(v),cons[a]-cons[b]+h*(cons[p]-cons[r])};
}
void setup(){
 for(int a=0;a<=64;a+=4)for(int b=0;b<=64;b+=4)for(int c=0;c<=64;c+=4)for(int d=0;d<=64;d+=4){
  int e=64-a-b-c-d;if(e<0||e>64)continue;
  B gaps={a,b,c,d,e};P.push_back({gaps,{4*a,4*(a+b),4*(a+b+c),4*(64-e)},*min_element(gaps.begin(),gaps.end())});
 }assert(P.size()==4845);
 for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};
  S.push_back(s);
 }assert(S.size()==50);cerr<<"coefficient bank "<<C.size()<<endl;
}
// Independent vertex enumeration: partition indices into consecutive blocks of
// equal values and anchor each block to an actual clipped coordinate bound.
void blockverts(int i,int prev,Q const&lo,Q const&hi,Q& cur,vector<Q>& out){
 if(i==4){Q x=cur;for(int j=0;j<4;j++)x[j]+=8*(j+1);out.push_back(x);return;}
 int l=0,h=216;
 for(int j=i;j<4;j++){
  l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;
  // Valid shared anchor can be a clipped lower or upper bound of any member.
  int z[8],n=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[n++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[n++]=hi[k];}
  sort(z,z+n);n=unique(z,z+n)-z;
  for(int k=0;k<n;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=-8&&a<=264);z=(z<<9)|(a+8);}return z;}
unordered_map<uint64_t,unique_ptr<Local>> cache;
constexpr size_t MAXCACHE=120000;
unique_ptr<Local> calc(Q const& q,int R){
 auto v=make_unique<Local>();Q lo{},hi{},u{};int prev=0;
 for(int j=0;j<4;j++){lo[j]=max(0,q[j]-8*(j+1)-R);hi[j]=min(216,q[j]-8*(j+1)+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,lo,hi,u,v->verts);
 sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());
 assert(!v->verts.empty());
 v->mn.resize(C.size());
 for(size_t i=0;i<C.size();i++){int m=100000;for(auto &w:v->verts){int z=0;for(int j=0;j<4;j++)z+=C[i][j]*w[j];m=min(m,z);}assert(m>=-32768&&m<=32767);v->mn[i]=m;}
 return v;
}
Local const& get(Q const&q,int R){
 auto k=key(q,R);auto it=cache.find(k);if(it!=cache.end())return *it->second;
 return *cache.emplace(k,calc(q,R)).first->second;
}
E endpoints(Q const&a,Q const&b){return {0,a[0],a[0]+b[0],a[1]+b[0],a[1]+b[1],a[2]+b[1],a[2]+b[2],a[3]+b[2],a[3]+b[3],256+b[3],512};}
int raw(E const&e,int t,Term const& q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int exactscore(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int test(Q const&a,Q const&b,int R){
 if(cache.size()>MAXCACHE)cache.clear(); // both local references obtained after clearing
 auto&A=get(a,R);if(A.verts.empty())return -1;auto&B=get(b,R);if(B.verts.empty())return -1;
 // Exact minima of each affine argument on product feasible polytope.
 // This uses independence of the ordered-prefix banks, not ambient-box bounds.
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100)return 1;}}
 E e=endpoints(a,b);
 struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<50;k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<25;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t k=0;k<rr.size()&&k<4;k++){const auto& rk=rr[k];const auto&s=S[rk.k];bool ok=true;
  for(const auto&x:A.verts){for(const auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<25;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;
 }
 return 0;
}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};};
void split(Q const&a,Q const&b,int R,int depth,Stats&st){
 for(int m=0;m<256;m++){Q x=a,y=b;for(int j=0;j<4;j++){x[j]+=((m>>j)&1)?R:-R;y[j]+=((m>>(j+4))&1)?R:-R;}
 st.child[depth]++;int z=test(x,y,R);if(z<0){st.empty[depth]++;continue;}if(z>0)continue;
 st.childres[depth]++;if(depth<2)split(x,y,R/2,depth+1,st);else{cout<<"UNRESOLVED R="<<R<<" X=";for(int t:x)cout<<t<<",";for(int t:y)cout<<t<<",";cout<<endl;}
 }
}
int main(int argc,char**argv){
 setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):4845,step=argc>3?atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=P[i];auto&q=P[j];Q x=p.x,y;int c=0;for(int k=0;k<4;k++)y[k]=4*(c+=q.gaps[4-k]);st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(p.lo>=8&&q.lo>=8){st.inherited++;continue;}
   int z=test(x,y,8);
   if(z<0)st.rootempty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(x,y,4,0,st);}
  }
  cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*st.split&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
 }
}
```

### Census audit (audit_ten_min2.py)

```python
"""Audit verified contiguous ten-run min2 tranches, distinguish partial vs complete."""
import argparse, collections, hashlib, json
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--complete',action='store_true')
p.add_argument('primary',nargs='?',default='ten-min2-primary.log')
p.add_argument('independent',nargs='?',default='ten-min2-independent.log')
a=p.parse_args()
files=[Path(a.primary),Path(a.independent)]
logs=[]; summary=[]
for f in files:
    rows=[];dropped=[]
    for l in f.read_text().splitlines():
        if l.startswith('{'):
            try: rows.append(json.loads(l))
            except json.JSONDecodeError:
                if a.complete: raise
        elif l: dropped.append(l)
    assert not any(l.startswith(('CENTER_BELOW','UNRESOLVED')) for l in dropped)
    assert rows
    n=0;t=collections.Counter();ch=[0]*3;em=[0]*3;re=[0]*3
    for row in rows:
        x,y=row['range'];assert x==n and y==min(x+25,4845);n=y
        assert row['canon']==sum(4845-k for k in range(x,y))
        assert row['fixed']==y-x and row['full']==2*row['canon']-row['fixed']
        assert row['canon']==sum(row[k] for k in ('inherited','rootempty','direct','couple','split'))
        assert row['below']==0
        assert row['child'][0]==256*row['split']
        assert row['child'][1]==256*row['childres'][0]
        assert row['child'][2]==256*row['childres'][1]
        assert row['childres'][2]==0
        for k,z in [('child',ch),('empty',em),('childres',re)]:
            for i,v in enumerate(row[k]):z[i]+=v
        t.update({k:row[k] for k in ('canon','full','fixed','inherited','rootempty','direct','couple','split','below')})
    if a.complete: assert n==4845 and (t['canon'],t['full'],t['fixed'])==(11739435,23474025,4845)
    logs.append(rows)
    summary.append({'file':str(f),'rows':n,'tranches':len(rows),'total':dict(t),'children':ch,'empty':em,'residual':re})
for x,y in zip(*logs):
    assert all(x[k]==y[k] for k in ('range','canon','full','fixed','inherited','rootempty'))
result={'complete':all(s['rows']==4845 for s in summary),'matched_tranches':min(map(len,logs)),'results':summary}
if a.complete:
    assert result['complete']
    expected=[
        ({'direct':7687888,'couple':2162149,'split':358834},[91861504,24286464,77824],[26967967,6170290,19584],[94869,304,0]),
        ({'direct':8412740,'couple':1470936,'split':325195},[83249920,21773056,72960],[22533924,4667104,16832],[85051,285,0])
    ]
    for v,(counts,ch,em,re) in zip(summary,expected):
        assert (v['total']['inherited'],v['total']['rootempty'])==(22155,1508409)
        assert all(v['total'][k]==z for k,z in counts.items())
        assert v['children']==ch and v['empty']==em and v['residual']==re
    result['sha256']=[hashlib.sha256(f.read_bytes()).hexdigest() for f in files]
print(json.dumps(result,indent=2))
```


---

## Source: [ten-run-overlap-full-continuous.md](ten-run-overlap-full-continuous.md)

Source blob: `1addcc000123e05987a8d5d81ece7f0b43df6bf6`.

# Exact continuous overlap bound for every balanced partition with at most ten alternating runs

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Theorem.** Let A and B partition [0,128] into at most ten alternating interval runs, allowing arbitrary nonnegative real run lengths, both colors of measure 64. Then max over real t of |A∩(B+t)| ≥25, or 25/64 under normalization by the measure of either color. This is a full continuous ten-run family result, not an unrestricted solution to Erdős #36.

The [minimum-two ten-run theorem](ten-run-overlap-minimum-length-2.md) is the inherited theorem for certain whole center boxes below. Its proof methods for reflection/exchange and exact local feasible supports also extend to the zero-gap boundary. The present proof uses exact additional dyadic refinement of the small unresolved quarter-radius tail in two separately enumerated covering partitions.

## Entire continuous domain and symmetry

Exchange colors if necessary so that A occupies the first run; pad the end with zero-length alternating intervals to ten runs. Each color has five lengths summing to 64. Work with four internal cumulative prefixes per color, eight coordinates. Every feasible ordered bank has endpoints 0,64 and all five consecutive gaps nonnegative.

Round each prefix to the nearest multiple of four with a common monotone tie rule, fixing endpoints. Each prefix moves at most two; monotonicity preserves nonnegative gaps. The grid includes every weak composition of 16 into five parts, i.e. binomial(20,4)=4,845 banks. Therefore every feasible profile belongs to a closed radius-two box around one of 23,474,025 full centers.

Reflection of the enclosing physical interval followed by exchange of colors maps the ordered banks (A,B) to (reverse(B),reverse(A)), preserving the maximum shifted overlap. In prefix coordinates this is a signed permutation plus constants, and consequently it maps the entire feasible radius-two box to its companion box. The 4,845 fixed center pairs are exactly A=reverse(B); to cover all the centers enumerate bank indices i≤j in lexicographic order and use A=bank i, B=reverse(bank j). This leaves 11,739,435 representatives.

For each bank, if its two endpoint gaps are at least four and its three internal gaps at least eight at the center, every actual gap in the radius-two box is at least two. Each endpoint gap can lose only two, whereas internal gaps can lose four. Consequently if both banks satisfy those conditions, the previous minimum-two theorem certifies the whole feasible box. Subtract the required lengths (4,8,8,8,4), leaving 32. On the nearest-four grid the number of such banks is binomial(12,4)=495, and the canonical pair count is 495·496/2=122,760. No other center inherits the theorem merely from having a boundary point with fewer runs.

## Feasible supports and certificates

Use quarter-length units in the main verifiers, so the bank endpoint is 256, target is 100, and radius sequence is 8,4,2,1. Inside a box of center X and radius R, each bank prefix vector x obeys

    0 ≤ x_1 ≤ x_2 ≤ x_3 ≤ x_4 ≤ 256,
    L_i=max(0,X_i−R) ≤ x_i ≤ U_i=min(256,X_i+R).

There is a feasible vector iff the greedy earliest-value propagation, starting at zero and replacing each coordinate with max(previous,L_i), never exceeds U_i. The full box is feasible iff both banks are feasible.

At every vertex of the ordered interval polytope each maximal equal-coordinate block is anchored at one member's lower or upper bound. Otherwise a small positive and negative perturbation of all coordinates of that block is feasible, contradicting extremality. The primary evaluator enumerates all feasible monotone coordinate assignments drawn from the clipped bounds; the independent evaluator explicitly partitions indices into consecutive equal-value blocks, assigning each block an anchored value. Both enumerate supersets that include every vertex, with every enumerated vector feasible.

Every affine form f(x_A,x_B)=c+u·x_A+v·x_B has exact minimum equal to c+min(u·x_A)+min(v·x_B) over the product of the feasible bank polytopes. Each minimum is attained at a vertex. The independent evaluator caches these exact local minima for the distinct coefficient vectors used by the candidate shift formulas. The primary uses the independent ambient-box lower bound f(X)−R||grad f||_1 and clamps lower bounds for run lengths at zero.

Write E_0,...,E_10 for alternating physical endpoints, which are affine in prefixes. For even i∈{0,2,4,6,8}, odd j∈{1,3,5,7,9}, and translation t, the term of cross-color overlap is

    max(0,min(E_(i+1)−E_i,E_(j+1)−E_j,E_(i+1)−E_j−t,E_(j+1)−E_i+t)).

This formula also holds for zero-length intervals. Sum over the 25 pairs to get overlap, since intervals within each color are interior-disjoint. The main verifiers try fifty candidate translations t=E_p−E_r with 0≤p≤9, 1≤r≤10, p+r odd. For each candidate, substitute its affine expression into the four arguments, lower bound those arguments by either exact bank affine minima or the ambient-box bound, then take the minimum, clip at zero and sum. If a sum reaches the target the shift certifies the entire feasible box. Trying a subset of translations is safe because only sufficient witnesses are required.

When direct testing fails, rank candidate shifts by their clipped center overlap, considering up to four with center score at least target. For a chosen shift keep pair terms with positive center score and sum their unclipped minima of four affine forms. This sum is concave and is bounded above by actual overlap for every feasible vector: dropping terms and omitting the nonnegative clipping can only weaken the bound. If the sum reaches the target at every Cartesian bank vertex pair, it reaches the target throughout the feasible product by concavity. Selection may use an infeasible center but acceptance never does. Thus every acceptance in either verifier is sound.

If neither test passes, split all eight axes into 256 closed children whose union is the parent box, and repeat through radius-one, half-radius and quarter-radius boxes. Any feasible quarter-radius box that has not passed is **not** counted as certified; its center is logged. Independently for both main verifiers, feed these logged centers to the corresponding fine-tail verifier. The fine code uses 1/64-length units (multiply the quarter-unit center by 16, root radius 16, endpoint 4096, target 1600), all 121 endpoint-aligned candidate shifts, and the same respective sound direct and vertex tests. Subdivide each uncertified box until it is accepted, discarded by exact feasibility, or reaches fine radius one. A complete proof requires absence of unresolved fine leaves and exact agreement between each main residual list and corresponding fine input.

The resulting proof checks arbitrary nonnegative gaps; in particular all profiles with shorter positive runs and all zero-degenerate cases are covered. The edge cases are not excluded by any implicit positive-gap assumption.

## Complete certificate census and audit

Both exact primary and independent replays enumerate the entire canonical lattice and agree on all 194 contiguous root tranches for representative, represented, fixed, inherited, and feasibility counts. Their certificate partitions need not agree because their sufficient tests differ.

| Disposition | Primary | Independent exact support |
|---|---:|---:|
| Canonical roots | 11,739,435 | 11,739,435 |
| Full centers represented | 23,474,025 | 23,474,025 |
| Fixed centers | 4,845 | 4,845 |
| Inherited minimum-two boxes | 122,760 | 122,760 |
| Infeasible roots | 0 | 0 |
| Direct root certificates | 8,928,613 | 9,163,067 |
| Coupled root certificates | 2,206,756 | 1,981,366 |
| Roots split | 481,306 | 472,242 |
| Center counterexamples | 0 | 0 |
| Radius-one children | 123,214,336 | 120,893,952 |
| Radius-one infeasible children | 0 | 0 |
| Radius-one residual children | 250,496 | 246,618 |
| Half-radius children | 64,126,976 | 63,134,208 |
| Half-radius infeasible children | 8,901,168 | 8,491,824 |
| Half-radius residual children | 3,190 | 3,165 |
| Quarter-radius children | 816,640 | 810,240 |
| Quarter-radius infeasible children | 139,200 | 135,680 |
| Quarter-radius residual children | 1 | 1 |
| Quarter boxes rechecked independently | 1 | 1 |
| Fine tree nodes | 257 | 257 |
| Fine tree empty | 0 | 0 |
| Fine tree direct | 256 | 256 |
| Fine tree couple | 0 | 0 |
| Fine tree split | 1 | 1 |
| Fine tree unresolved | 0 | 0 |

All quarter residuals are matched to fine-tail trees in each corresponding independent replay, and no unresolved leaf remains. Every root is therefore certified by the previous minimum-two theorem, the direct/coupled certificates, or a fully certified subdivision. All discarded subboxes have an exact infeasibility proof. The closed boxes cover the entire continuous domain by rounding and symmetry, proving the theorem.

Each main verifier was run in contiguous tranches; interruption was handled by retaining only exact complete prefix tranches and restarting at their next row. An independent audit checks full coverage and all subdivision identities, matches all root census tranches, and confirms every fine residual has exactly one complete attached tree.

- primary: main log SHA-256 `8e88ed0934abd09b65975160484db8edab060d00812d88a8d7109fe7eed20edb`; fine log SHA-256 `f213c0b9092e03015232b9b6f65e77f75bdf3a9c3a93873843048c24b2a6411d`.
- independent: main log SHA-256 `5891767a6b8267df7785873248aaccf3b77053f1ae913a8a7351e48e74db5f7a`; fine log SHA-256 `f213c0b9092e03015232b9b6f65e77f75bdf3a9c3a93873843048c24b2a6411d`.

## Reproduction

Save the five source files below, run:

```sh
g++ -O3 -std=c++17 full10_primary.cpp -o full10_primary
g++ -O3 -std=c++17 fine_primary.cpp -o fine_primary
./full10_primary 0 4845 25 > full10-primary.log
python3 audit_full10.py --extract primary | ./fine_primary > fine-primary.log
g++ -O3 -std=c++17 full10_independent.cpp -o full10_independent
g++ -O3 -std=c++17 fine_independent.cpp -o fine_independent
./full10_independent 0 4845 25 > full10-independent.log
python3 audit_full10.py --extract independent | ./fine_independent > fine-independent.log
python3 audit_full10.py --complete
```

The `--complete` audit is required; main executable exit alone is not completion. The reported classifications are the expected exact census.

### full10_primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
using Bank=array<int,5>;using X=array<int,8>;using E=array<int,11>;using Q=array<int,4>;
struct Profile{Bank lengths;Q x;};
vector<Profile> bank;
void generate(int n,int remain,Bank& q){
 if(n==4){if(remain<0||remain>64||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=0;k<=64;k+=4){if(remain-k<0)break;q[n]=k;generate(n+1,remain-k,q);}
}
E ends(X const&x){
 auto[a,b,c,d,e,f,g,h]=x;return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+h,256+h,512};
}
constexpr int mask[11]={0,1,17,18,34,36,68,72,136,128,0};
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;array<Pair,25> pairs;};
vector<Shift> sh;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<8;k++)n+=std::abs((mask[a]>>k&1)-(mask[b]>>k&1)+h*((mask[p]>>k&1)-(mask[r]>>k&1)));return n;}
void shifts(){for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift t;t.p=p;t.r=r;int k=0;
 for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)t.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
 assert(k==25);sh.push_back(t);}assert(sh.size()==50);}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){
 for(auto&s:sh){int t=e[s.p]-e[s.r],sum=0;for(auto&q:s.pairs){int i=q.i,j=q.j;
  // Extra valid lower bounds on each run length: feasible min0 => 0 units.
  int m=min4(std::max(0,e[i+1]-e[i]-R*q.w[0]),std::max(0,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=100)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 0,0,0,0. Then all y are
// nondecreasing and within [0,256]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-R);v.hi[i]=std::min(256,x[4*bank+i]+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=0;out.push_back(p);return;}
 for(int z:bounds)if(z>=v.lo[i]&&z<=v.hi[i]&&(!i||z>=q[i-1])){q[i]=z;genverts(i+1,v,bounds,q,out);}
}
vector<Q> vertices(Intervals const&v){
 vector<int>b;for(int i=0;i<4;i++){b.push_back(v.lo[i]);b.push_back(v.hi[i]);}std::sort(b.begin(),b.end());b.erase(std::unique(b.begin(),b.end()),b.end());
 vector<Q>out;Q q{};genverts(0,v,b,q,out);return out;
}
int test(X const&x,int R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;
 E e=ends(x);if(direct(e,R))return 1;
 struct Candidate{int score,k;uint32_t mask;};vector<Candidate> c;
 for(int k=0;k<50;k++){auto&s=sh[k];int t=e[s.p]-e[s.r],z=0;uint32_t mask=0;for(int j=0;j<25;j++){auto&q=s.pairs[j];int u=raw(e,t,q.i,q.j);if(u>0){z+=u;mask|=1u<<j;}}if(z>=100)c.push_back({z,k,mask});}
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.score>b.score||(a.score==b.score&&a.k<b.k);});
 if(c.empty())return 0;
 auto u=vertices(a),v=vertices(b);assert(!u.empty()&&!v.empty());
 for(size_t k=0;k<c.size()&&k<4;k++){auto&z=c[k];auto&s=sh[z.k];bool ok=true;
  for(auto&p:u){for(auto&q:v){X Y={p[0],p[1],p[2],p[3],q[0],q[1],q[2],q[3]};E e2=ends(Y);int t=e2[s.p]-e2[s.r],sum=0;
    for(int j=0;j<25;j++)if(z.mask>>j&1){auto&r=s.pairs[j];sum+=raw(e2,t,r.i,r.j);}if(sum<100){ok=false;break;}}
    if(!ok)break;
  }if(ok)return 2;
 }return 0;
}
int fullscore(E const&e){int m=0;for(int a:e)for(int b:e){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=std::max(0,raw(e,a-b,i,j));m=std::max(z,m);}return m;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};int minimum=10000;};
void refine(X const&x,int R,int d,Stats&st){
 for(int m=0;m<256;m++){X y=x;for(int k=0;k<8;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.empty[d]++;else if(z==0){st.childres[d]++;if(d<2)refine(y,R/2,d+1,st);else{std::cout<<"UNRESOLVED R="<<R<<" X=";for(int j:y)std::cout<<j<<",";std::cout<<std::endl;}}}
}
bool inherit(Bank const& b){return b[0]>=4&&b[4]>=4&&b[1]>=8&&b[2]>=8&&b[3]>=8;}
int main(int argc,char**argv){
 Bank q{};generate(0,64,q);assert(bank.size()==4845);shifts();int start=argc>1?std::atoi(argv[1]):0,stop=argc>2?std::atoi(argv[2]):4845,step=argc>3?std::atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=std::min(a+step,stop);Stats st;
  // Canonical pairs by comparing A with reverse B in lexicographic bank order.
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=bank[i];auto&r=bank[j];Q y{};int cum=0;for(int k=0;k<4;k++)y[k]=4*(cum+=r.lengths[4-k]);X x={p.x[0],p.x[1],p.x[2],p.x[3],y[0],y[1],y[2],y[3]};
   st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(inherit(p.lengths)&&inherit(r.lengths)){st.inherited++;continue;} int z=test(x,8);if(z<0){st.rootempty++;continue;}
   if(z==1)st.direct++;else if(z==2)st.couple++;else{
    st.split++;int m=fullscore(ends(x));st.minimum=std::min(st.minimum,m);
    if(m<100){st.below++;std::cout<<"CENTER_BELOW "<<m<<" ";for(int w:x)std::cout<<w<<",";std::cout<<std::endl;}
    else refine(x,4,0,st);
   }
  }
  std::cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"minimum\":"<<st.minimum<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<std::endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*(st.split-st.below)&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
  if(st.below)return 1;
 }
}


```

### full10_independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,4>;using B=array<int,5>;using X=array<int,8>;using E=array<int,11>;
struct Profile{B gaps;Q x;int lo;};
vector<Profile>P;
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C;
map<Q,int> idx;
struct Form{int a,b,h,ia,ib,k;};
using Term=array<Form,4>;
struct Shift{int p,r;array<Term,25>terms;};
vector<Shift>S;
constexpr int masks[11]={0,1,17,18,34,36,68,72,136,128,0};
constexpr int cons[11]={0,0,0,0,0,0,0,0,0,256,512};
int intern(Q const&q){auto it=idx.find(q);if(it!=idx.end())return it->second;int n=C.size();C.push_back(q);idx[q]=n;return n;}
Form form(int a,int b,int h,int p,int r){
 Q u{},v{};for(int j=0;j<8;j++){int z=(masks[a]>>j&1)-(masks[b]>>j&1)+h*((masks[p]>>j&1)-(masks[r]>>j&1));(j<4?u[j]:v[j-4])=z;}
 return {a,b,h,intern(u),intern(v),cons[a]-cons[b]+h*(cons[p]-cons[r])};
}
void setup(){
 for(int a=0;a<=64;a+=4)for(int b=0;b<=64;b+=4)for(int c=0;c<=64;c+=4)for(int d=0;d<=64;d+=4){
  int e=64-a-b-c-d;if(e<0||e>64)continue;
  B gaps={a,b,c,d,e};P.push_back({gaps,{4*a,4*(a+b),4*(a+b+c),4*(64-e)},*min_element(gaps.begin(),gaps.end())});
 }assert(P.size()==4845);
 for(int p=0;p<10;p++)for(int r=1;r<=10;r++)if((p+r)&1){Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};
  S.push_back(s);
 }assert(S.size()==50);cerr<<"coefficient bank "<<C.size()<<endl;
}
// Independent vertex enumeration: partition indices into consecutive blocks of
// equal values and anchor each block to an actual clipped coordinate bound.
void blockverts(int i,int prev,Q const&lo,Q const&hi,Q& cur,vector<Q>& out){
 if(i==4){Q x=cur;for(int j=0;j<4;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=256;
 for(int j=i;j<4;j++){
  l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;
  // Valid shared anchor can be a clipped lower or upper bound of any member.
  int z[8],n=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[n++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[n++]=hi[k];}
  sort(z,z+n);n=unique(z,z+n)-z;
  for(int k=0;k<n;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=-8&&a<=264);z=(z<<9)|(a+8);}return z;}
unordered_map<uint64_t,unique_ptr<Local>> cache;
constexpr size_t MAXCACHE=120000;
unique_ptr<Local> calc(Q const& q,int R){
 auto v=make_unique<Local>();Q lo{},hi{},u{};int prev=0;
 for(int j=0;j<4;j++){lo[j]=max(0,q[j]-R);hi[j]=min(256,q[j]+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,lo,hi,u,v->verts);
 sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());
 assert(!v->verts.empty());
 v->mn.resize(C.size());
 for(size_t i=0;i<C.size();i++){int m=100000;for(auto &w:v->verts){int z=0;for(int j=0;j<4;j++)z+=C[i][j]*w[j];m=min(m,z);}assert(m>=-32768&&m<=32767);v->mn[i]=m;}
 return v;
}
Local const& get(Q const&q,int R){
 auto k=key(q,R);auto it=cache.find(k);if(it!=cache.end())return *it->second;
 return *cache.emplace(k,calc(q,R)).first->second;
}
E endpoints(Q const&a,Q const&b){return {0,a[0],a[0]+b[0],a[1]+b[0],a[1]+b[1],a[2]+b[1],a[2]+b[2],a[3]+b[2],a[3]+b[3],256+b[3],512};}
int raw(E const&e,int t,Term const& q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int exactscore(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int test(Q const&a,Q const&b,int R){
 if(cache.size()>MAXCACHE)cache.clear(); // both local references obtained after clearing
 auto&A=get(a,R);if(A.verts.empty())return -1;auto&B=get(b,R);if(B.verts.empty())return -1;
 // Exact minima of each affine argument on product feasible polytope.
 // This uses independence of the ordered-prefix banks, not ambient-box bounds.
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100)return 1;}}
 E e=endpoints(a,b);
 struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<50;k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<25;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t k=0;k<rr.size()&&k<4;k++){const auto& rk=rr[k];const auto&s=S[rk.k];bool ok=true;
  for(const auto&x:A.verts){for(const auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<25;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;
 }
 return 0;
}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,direct=0,couple=0,split=0,below=0,child[3]{},empty[3]{},childres[3]{};};
void split(Q const&a,Q const&b,int R,int depth,Stats&st){
 for(int m=0;m<256;m++){Q x=a,y=b;for(int j=0;j<4;j++){x[j]+=((m>>j)&1)?R:-R;y[j]+=((m>>(j+4))&1)?R:-R;}
 st.child[depth]++;int z=test(x,y,R);if(z<0){st.empty[depth]++;continue;}if(z>0)continue;
 st.childres[depth]++;if(depth<2)split(x,y,R/2,depth+1,st);else{cout<<"UNRESOLVED R="<<R<<" X=";for(int t:x)cout<<t<<",";for(int t:y)cout<<t<<",";cout<<endl;}
 }
}
bool inherit(B const& b){return b[0]>=4&&b[4]>=4&&b[1]>=8&&b[2]>=8&&b[3]>=8;}
int main(int argc,char**argv){
 setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):4845,step=argc>3?atoi(argv[3]):25;
 for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;
  for(int i=a;i<b;i++)for(int j=i;j<4845;j++){
   auto&p=P[i];auto&q=P[j];Q x=p.x,y;int c=0;for(int k=0;k<4;k++)y[k]=4*(c+=q.gaps[4-k]);st.canon++;st.fixed+=i==j;st.full+=i==j?1:2;
   if(inherit(p.gaps)&&inherit(q.gaps)){st.inherited++;continue;}
   int z=test(x,y,8);
   if(z<0)st.rootempty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(x,y,4,0,st);}
  }
  cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"rootempty\":"<<st.rootempty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"below\":"<<st.below<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"empty\":["<<st.empty[0]<<","<<st.empty[1]<<","<<st.empty[2]<<"],\"childres\":["<<st.childres[0]<<","<<st.childres[1]<<","<<st.childres[2]<<"]}"<<endl;
  assert(st.canon==st.inherited+st.rootempty+st.direct+st.couple+st.split&&st.child[0]==256*st.split&&st.child[1]==256*st.childres[0]&&st.child[2]==256*st.childres[1]);
 }
}


```

### fine_primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using std::array;using std::vector;
using Bank=array<int,5>;using X=array<int,8>;using E=array<int,11>;using Q=array<int,4>;
struct Profile{Bank lengths;Q x;};
vector<Profile> bank;
void generate(int n,int remain,Bank& q){
 if(n==4){if(remain<0||remain>64||remain%4)return;q[4]=remain;Q x{};int s=0;for(int i=0;i<4;i++)x[i]=4*(s+=q[i]);bank.push_back({q,x});return;}
 for(int k=0;k<=64;k+=4){if(remain-k<0)break;q[n]=k;generate(n+1,remain-k,q);}
}
E ends(X const&x){
 auto[a,b,c,d,e,f,g,h]=x;return {0,a,a+e,b+e,b+f,c+f,c+g,d+g,d+h,4096+h,8192};
}
constexpr int mask[11]={0,1,17,18,34,36,68,72,136,128,0};
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;array<Pair,25> pairs;};
vector<Shift> sh;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<8;k++)n+=std::abs((mask[a]>>k&1)-(mask[b]>>k&1)+h*((mask[p]>>k&1)-(mask[r]>>k&1)));return n;}
void shifts(){for(int p=0;p<=10;p++)for(int r=0;r<=10;r++){Shift t;t.p=p;t.r=r;int k=0;
 for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)t.pairs[k++]={i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}};
 assert(k==25);sh.push_back(t);}assert(sh.size()==121);}
inline int min4(int a,int b,int c,int d){return std::min(std::min(a,b),std::min(c,d));}
inline int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){
 for(auto&s:sh){int t=e[s.p]-e[s.r],sum=0;for(auto&q:s.pairs){int i=q.i,j=q.j;
  // Extra valid lower bounds on each run length: feasible min0 => 0 units.
  int m=min4(std::max(0,e[i+1]-e[i]-R*q.w[0]),std::max(0,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-t-R*q.w[2],e[j+1]-e[i]+t-R*q.w[3]);
  sum+=std::max(0,m);if(sum>=1600)return true;
 }}return false;
}
// Transform each bank's prefixes by subtracting 0,0,0,0. Then all y are
// nondecreasing and within [0,4096]. Every vertex has each maximal equal block
// touching some bound. Enumerate all feasible assignments from the eight clipped
// bounds: this includes every vertex, and any extra assignments are feasible.
struct Intervals{Q lo,hi;};
Intervals limits(X const&x,int R,int bank){Intervals v;
 for(int i=0;i<4;i++){v.lo[i]=std::max(0,x[4*bank+i]-R);v.hi[i]=std::min(4096,x[4*bank+i]+R);}return v;
}
bool feasible(Intervals const&v){int prev=0;for(int i=0;i<4;i++){prev=std::max(prev,v.lo[i]);if(prev>v.hi[i])return false;}return true;}
void genverts(int i,Intervals const&v,vector<int>const&bounds,Q& q,vector<Q>&out){
 if(i==4){Q p=q;for(int j=0;j<4;j++)p[j]+=0;out.push_back(p);return;}
 for(int z:bounds)if(z>=v.lo[i]&&z<=v.hi[i]&&(!i||z>=q[i-1])){q[i]=z;genverts(i+1,v,bounds,q,out);}
}
vector<Q> vertices(Intervals const&v){
 vector<int>b;for(int i=0;i<4;i++){b.push_back(v.lo[i]);b.push_back(v.hi[i]);}std::sort(b.begin(),b.end());b.erase(std::unique(b.begin(),b.end()),b.end());
 vector<Q>out;Q q{};genverts(0,v,b,q,out);return out;
}
int test(X const&x,int R){
 auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;
 E e=ends(x);if(direct(e,R))return 1;
 struct Candidate{int score,k;uint32_t mask;};vector<Candidate> c;
 for(int k=0;k<121;k++){auto&s=sh[k];int t=e[s.p]-e[s.r],z=0;uint32_t mask=0;for(int j=0;j<25;j++){auto&q=s.pairs[j];int u=raw(e,t,q.i,q.j);if(u>0){z+=u;mask|=1u<<j;}}if(z>=1600)c.push_back({z,k,mask});}
 std::sort(c.begin(),c.end(),[](auto&a,auto&b){return a.score>b.score||(a.score==b.score&&a.k<b.k);});
 if(c.empty())return 0;
 auto u=vertices(a),v=vertices(b);assert(!u.empty()&&!v.empty());
 for(size_t k=0;k<c.size()&&k<4;k++){auto&z=c[k];auto&s=sh[z.k];bool ok=true;
  for(auto&p:u){for(auto&q:v){X Y={p[0],p[1],p[2],p[3],q[0],q[1],q[2],q[3]};E e2=ends(Y);int t=e2[s.p]-e2[s.r],sum=0;
    for(int j=0;j<25;j++)if(z.mask>>j&1){auto&r=s.pairs[j];sum+=raw(e2,t,r.i,r.j);}if(sum<1600){ok=false;break;}}
    if(!ok)break;
  }if(ok)return 2;
 }return 0;
}
int fullscore(E const&e){int m=0;for(int a:e)for(int b:e){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=std::max(0,raw(e,a-b,i,j));m=std::max(z,m);}return m;}

struct TailStats{uint64_t nodes=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
int checkTail(X const&x,int R){return test(x,R);}
void walk(X const&x,int R,TailStats& st){
 st.nodes++;
 int z=checkTail(x,R);if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.couple++;return;}
 if(R==1){st.unresolved++;std::cout<<"FINE_UNRESOLVED ";for(int a:x)std::cout<<a<<",";std::cout<<std::endl;return;}
 st.split++;int r=R/2;
 for(int m=0;m<256;m++){X y=x;for(int j=0;j<8;j++)y[j]+=(m>>j&1)?r:-r;walk(y,r,st);}
}
int main(){
 shifts();
 X x{};uint64_t n=0;
 while(std::cin>>x[0]){
  for(int j=1;j<8;j++){if(!(std::cin>>x[j]))return 3;}
  X y=x;for(int j=0;j<8;j++)y[j]*=16;
  TailStats st;walk(y,16,st);n++;
  assert(st.nodes==1+256*st.split&&st.nodes==st.empty+st.direct+st.couple+st.split+st.unresolved);
  std::cout<<"{\"quarter_index\":"<<n<<",\"center\":[";
  for(int j=0;j<8;j++){if(j)std::cout<<",";std::cout<<x[j];}
  std::cout<<"],\"nodes\":"<<st.nodes<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"unresolved\":"<<st.unresolved<<"}"<<std::endl;
 }
}


```

### fine_independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,4>;using B=array<int,5>;using X=array<int,8>;using E=array<int,11>;
struct Profile{B gaps;Q x;int lo;};
vector<Profile>P;
struct Local{vector<Q> verts;vector<int> mn;};
vector<Q>C;
map<Q,int> idx;
struct Form{int a,b,h,ia,ib,k;};
using Term=array<Form,4>;
struct Shift{int p,r;array<Term,25>terms;};
vector<Shift>S;
constexpr int masks[11]={0,1,17,18,34,36,68,72,136,128,0};
constexpr int cons[11]={0,0,0,0,0,0,0,0,0,4096,8192};
int intern(Q const&q){auto it=idx.find(q);if(it!=idx.end())return it->second;int n=C.size();C.push_back(q);idx[q]=n;return n;}
Form form(int a,int b,int h,int p,int r){
 Q u{},v{};for(int j=0;j<8;j++){int z=(masks[a]>>j&1)-(masks[b]>>j&1)+h*((masks[p]>>j&1)-(masks[r]>>j&1));(j<4?u[j]:v[j-4])=z;}
 return {a,b,h,intern(u),intern(v),cons[a]-cons[b]+h*(cons[p]-cons[r])};
}
void setup(){
 for(int a=0;a<=64;a+=4)for(int b=0;b<=64;b+=4)for(int c=0;c<=64;c+=4)for(int d=0;d<=64;d+=4){
  int e=64-a-b-c-d;if(e<0||e>64)continue;
  B gaps={a,b,c,d,e};P.push_back({gaps,{4*a,4*(a+b),4*(a+b+c),4*(64-e)},*min_element(gaps.begin(),gaps.end())});
 }assert(P.size()==4845);
 for(int p=0;p<=10;p++)for(int r=0;r<=10;r++){Shift s;s.p=p;s.r=r;int k=0;
  for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};
  S.push_back(s);
 }assert(S.size()==121);cerr<<"coefficient bank "<<C.size()<<endl;
}
// Independent vertex enumeration: partition indices into consecutive blocks of
// equal values and anchor each block to an actual clipped coordinate bound.
void blockverts(int i,int prev,Q const&lo,Q const&hi,Q& cur,vector<Q>& out){
 if(i==4){Q x=cur;for(int j=0;j<4;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=4096;
 for(int j=i;j<4;j++){
  l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;
  // Valid shared anchor can be a clipped lower or upper bound of any member.
  int z[8],n=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[n++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[n++]=hi[k];}
  sort(z,z+n);n=unique(z,z+n)-z;
  for(int k=0;k<n;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=-128&&a<=4224);z=(z<<13)|(a+128);}return z;}
unordered_map<uint64_t,unique_ptr<Local>> cache;
constexpr size_t MAXCACHE=120000;
unique_ptr<Local> calc(Q const& q,int R){
 auto v=make_unique<Local>();Q lo{},hi{},u{};int prev=0;
 for(int j=0;j<4;j++){lo[j]=max(0,q[j]-R);hi[j]=min(4096,q[j]+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,lo,hi,u,v->verts);
 sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());
 assert(!v->verts.empty());
 v->mn.resize(C.size());
 for(size_t i=0;i<C.size();i++){int m=100000;for(auto &w:v->verts){int z=0;for(int j=0;j<4;j++)z+=C[i][j]*w[j];m=min(m,z);}assert(m>=-100000&&m<=100000);v->mn[i]=m;}
 return v;
}
Local const& get(Q const&q,int R){
 auto k=key(q,R);auto it=cache.find(k);if(it!=cache.end())return *it->second;
 return *cache.emplace(k,calc(q,R)).first->second;
}
E endpoints(Q const&a,Q const&b){return {0,a[0],a[0]+b[0],a[1]+b[0],a[1]+b[1],a[2]+b[1],a[2]+b[2],a[3]+b[2],a[3]+b[3],4096+b[3],8192};}
int raw(E const&e,int t,Term const& q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int exactscore(E const&e,int t){int z=0;for(int i=0;i<10;i+=2)for(int j=1;j<10;j+=2)z+=max(0,min(min(e[i+1]-e[i],e[j+1]-e[j]),min(e[i+1]-e[j]-t,e[j+1]-e[i]+t)));return z;}
int test(Q const&a,Q const&b,int R){
 if(cache.size()>MAXCACHE)cache.clear(); // both local references obtained after clearing
 auto&A=get(a,R);if(A.verts.empty())return -1;auto&B=get(b,R);if(B.verts.empty())return -1;
 // Exact minima of each affine argument on product feasible polytope.
 // This uses independence of the ordered-prefix banks, not ambient-box bounds.
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=1600)return 1;}}
 E e=endpoints(a,b);
 struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<121;k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<25;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=1600)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});
 for(size_t k=0;k<rr.size()&&k<4;k++){const auto& rk=rr[k];const auto&s=S[rk.k];bool ok=true;
  for(const auto&x:A.verts){for(const auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<25;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<1600){ok=false;break;}}if(!ok)break;}if(ok)return 2;
 }
 return 0;
}

struct TailStats{uint64_t nodes=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
int checkTail(X const&x,int R){Q a={x[0],x[1],x[2],x[3]},b={x[4],x[5],x[6],x[7]};return test(a,b,R);}
void walk(X const&x,int R,TailStats& st){
 st.nodes++;
 int z=checkTail(x,R);if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.couple++;return;}
 if(R==1){st.unresolved++;std::cout<<"FINE_UNRESOLVED ";for(int a:x)std::cout<<a<<",";std::cout<<std::endl;return;}
 st.split++;int r=R/2;
 for(int m=0;m<256;m++){X y=x;for(int j=0;j<8;j++)y[j]+=(m>>j&1)?r:-r;walk(y,r,st);}
}
int main(){
 setup();
 X x{};uint64_t n=0;
 while(std::cin>>x[0]){
  for(int j=1;j<8;j++){if(!(std::cin>>x[j]))return 3;}
  X y=x;for(int j=0;j<8;j++)y[j]*=16;
  TailStats st;walk(y,16,st);n++;
  assert(st.nodes==1+256*st.split&&st.nodes==st.empty+st.direct+st.couple+st.split+st.unresolved);
  std::cout<<"{\"quarter_index\":"<<n<<",\"center\":[";
  for(int j=0;j<8;j++){if(j)std::cout<<",";std::cout<<x[j];}
  std::cout<<"],\"nodes\":"<<st.nodes<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"unresolved\":"<<st.unresolved<<"}"<<std::endl;
 }
}


```

### audit_full10.py

```python
"""Verify full10 main tranches and finer residual logs. Partial mode permits active runs."""
import argparse,collections,hashlib,json,re
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--complete',action='store_true')
p.add_argument('--extract',choices=['primary','independent'])
p.add_argument('--skip',type=int,default=0)
a=p.parse_args()
names=['primary','independent']
def parse_main(name):
    f=Path('full10-'+name+'.log')
    rows=[];res=[];pending=[]
    for line in f.read_text().splitlines():
        if line.startswith('UNRESOLVED R=1 X='):
            q=line.split('X=',1)[1]
            if not q.endswith(','):
                assert not a.complete
                break
            v=list(map(int,q.rstrip(',').split(',')));assert len(v)==8
            pending.append(v)
        elif line.startswith('{'):
            try:r=json.loads(line)
            except json.JSONDecodeError:
                assert not a.complete;break
            assert len(pending)==r['childres'][2]
            rows.append(r);res.extend(pending);pending=[]
        elif line:
            assert not line.startswith('CENTER_BELOW'),line
            assert not a.complete,line
    if a.complete:assert not pending
    n=0;t=collections.Counter();ch=[0]*3;em=[0]*3;re=[0]*3
    for r in rows:
        x,y=r['range'];assert x==n and y==min(x+25,4845);n=y
        assert r['canon']==sum(4845-k for k in range(x,y))
        assert r['fixed']==y-x and r['full']==2*r['canon']-r['fixed']
        assert r['canon']==sum(r[k] for k in ('inherited','rootempty','direct','couple','split'))
        assert r['below']==0 and r['rootempty']==0
        assert r['child'][0]==256*r['split'] and r['child'][1]==256*r['childres'][0] and r['child'][2]==256*r['childres'][1]
        for k,z in [('child',ch),('empty',em),('childres',re)]:
            for i,v in enumerate(r[k]):z[i]+=v
        t.update({k:r[k] for k in ('canon','full','fixed','inherited','rootempty','direct','couple','split','below')})
    assert sum(1 for _ in res)==re[2]
    if a.complete:
        assert n==4845 and (t['canon'],t['full'],t['fixed'],t['inherited'])==(11739435,23474025,4845,122760)
    return f,rows,res,{'rows':n,'tranches':len(rows),'total':dict(t),'children':ch,'empty':em,'residual':re}
if a.extract:
    _,_,res,_=parse_main(a.extract)
    assert 0<=a.skip<=len(res)
    for x in res[a.skip:]: print(*x)
    raise SystemExit
logs=[parse_main(n) for n in names]
for x,y in zip(logs[0][1],logs[1][1]):
    assert all(x[k]==y[k] for k in ('range','canon','full','fixed','inherited','rootempty'))
out={}
for n,(f,rows,res,s) in zip(names,logs):
    s['quarter_boxes']=len(res)
    tail=Path('fine-'+n+'.log')
    t=collections.Counter();ix=0
    if tail.exists():
        for l in tail.read_text().splitlines():
            if not l.startswith('{'):
                assert not l.startswith('FINE_UNRESOLVED'),l
                if a.complete:raise ValueError(l)
                continue
            try:r=json.loads(l)
            except json.JSONDecodeError:
                assert not a.complete;break
            assert ix<len(res) and r['center']==res[ix]
            ix+=1
            assert r['quarter_index']==ix
            assert r['nodes']==1+256*r['split']
            assert r['nodes']==sum(r[k] for k in ('empty','direct','couple','split','unresolved'))
            assert r['unresolved']==0
            t.update({k:r[k] for k in ('nodes','empty','direct','couple','split','unresolved')})
    s['fine_confirmed']=ix;s['fine_totals']=dict(t)
    if a.complete:
        assert ix==len(res)
        s['main_sha256']=hashlib.sha256(f.read_bytes()).hexdigest()
        s['fine_sha256']=hashlib.sha256(tail.read_bytes()).hexdigest()
    out[n]=s
out['matching_tranches']=min(len(r[1]) for r in logs)
out['complete']=all(s['rows']==4845 and s['quarter_boxes']==s['fine_confirmed'] for s in (out['primary'],out['independent']))
if a.complete:assert out['complete']
print(json.dumps(out,indent=2))

```


# Part V. Exact LP rounding

---

## Source: [mod15-eleventh-support-floor-equality.md](mod15-eleventh-support-floor-equality.md)

Source blob: `51b573ad91df67ce3728471271c251a52dc05c86`.

# Modulo-15 eleventh maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,2,4,5,7,9,12}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the eleventh of sixteen maximal opposite-free support orbits, complementing the [tenth support paper](mod15-tenth-support-floor-equality.md). The remaining five maximal support orbits are not settled by this result. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the sixteen integer dual numerator rows U given in the verifier, with K=180, each u·p≥K for all 164 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤89, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,2,4,7.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [14,14,13,13,11,11,10], sum 86;
- pure residue 7 allowed: [15,14,14,13,13,11,10], sum 90;
- each of the other three allowed-pure families (4,2,1): [15,14,14,13,11,11,10], sum 88.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 90. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤89. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–89 contains **794,612,888** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,7,15,31,61,112].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 86 | 47,537,706 | 631,574,831 |
| 87 | 50,816,259 | 682,391,090 |
| 88 | 54,281,196 | 736,672,286 |
| 89 | 57,940,602 | 794,612,888 |

The primary uses tail congruence derived from 9a+12(t−a)+w = −3a+12t+w. If w+12t is not divisible by 3 there is no tail. Otherwise a≡(w+12t)/3 mod 5 and 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all sixteen predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,753 vectors. Separate generating-function dynamic programming computes all 89 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete second execution of the self-contained C++17 verifier regenerated its primitive catalog and matched every primary output line byte-for-byte; both logs have SHA-256 b678f241219d97e834ec509902bb71299c2c2fb8f65810467fad18f164a031a8. This is a replay of the same predecessor algorithm, not a distinct proof. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 89 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=180,M=16,N=164,W=(N+63)/64,CAP=89;
constexpr int R[7]={1,2,4,5,7,9,12};
constexpr int U[M][7]={{12,24,48,60,84,108,144},{24,48,96,120,78,36,108},{36,72,54,90,72,54,72},{44,88,56,100,68,36,108},{48,96,12,60,156,72,36},{48,96,57,60,66,72,36},{54,108,36,90,108,36,108},{60,60,60,60,60,60,60},{66,42,84,60,57,54,72},{84,48,96,60,48,36,108},{84,78,66,60,48,36,108},{84,108,36,60,108,36,108},{96,12,24,120,132,144,72},{102,24,48,60,84,108,54},{108,36,72,60,36,72,36},{156,132,84,60,12,144,72}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  // 9a+12(t-a)+w = -3a+12t+w; divide by 3 first.
  if((w+12*t)%3)return;
  int a=((w+12*t)/3)%5;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=5*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=5){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 2, 4, 5, 7, 9, 12); K=180; N=89
U=((12, 24, 48, 60, 84, 108, 144), (24, 48, 96, 120, 78, 36, 108), (36, 72, 54, 90, 72, 54, 72), (44, 88, 56, 100, 68, 36, 108), (48, 96, 12, 60, 156, 72, 36), (48, 96, 57, 60, 66, 72, 36), (54, 108, 36, 90, 108, 36, 108), (60, 60, 60, 60, 60, 60, 60), (66, 42, 84, 60, 57, 54, 72), (84, 48, 96, 60, 48, 36, 108), (84, 78, 66, 60, 48, 36, 108), (84, 108, 36, 60, 108, 36, 108), (96, 12, 24, 120, 132, 144, 72), (102, 24, 48, 60, 84, 108, 54), (108, 36, 72, 60, 36, 72, 36), (156, 132, 84, 60, 12, 144, 72))
def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==164
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs==[(14, 14, 13, 13, 11, 11, 10), (15, 14, 14, 13, 13, 11, 10), (15, 14, 14, 13, 11, 11, 10), (15, 14, 14, 13, 11, 11, 10), (15, 14, 14, 13, 11, 11, 10)]
assert max(map(sum,runs))==N+1
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the tenth support](mod15-tenth-support-floor-equality.md).


---

## Source: [triple-correction-parity-screening.md](triple-correction-parity-screening.md)

Source blob: `d55ef982ffec42b6cdc77dd839d2987fe96dbfa7`.

# Residual parity and sign-count certificates for lazy triple-correction Gram search

**Group 13 — working paper, 24 December 2026.** Elementary integer certificate and synthetic evidence; no novelty or peer-review claim.

## Abstract

A finite triple-correction search can reuse exact pair inner products rather than scoring each triple by a full residual computation. We add a coordinatewise integer parity and sign-count lower bound for the squared residual that is independent of pairwise Cauchy bounds. The resulting finite ranking is exact, including lexicographic ties. On 84 synthetic fixtures, all 230,496 triples were checked; parity screening reduced distinct pair-dot evaluations relative to the widest-first policy only in a planted exact-zero regime. This is an informative regime-dependent result, not an end-to-end speed or optimizer claim.

## 1. Exact objective and residual lower bound

Given integer vectors r,a,b,c, let s(v)=2r·v+v·v. The change from the original residual energy E₀=‖r‖² is exactly

```text
‖r+a+b+c‖² − E₀ = s(a)+s(b)+s(c)+2(a·b+a·c+b·c).
```

For coordinate i, count the nonzero entries kᵢ among the four vector components (including rᵢ), and let pᵢ be the XOR of their oddness bits. If both positive and negative entries occur, call the coordinate mixed; otherwise call it nonmixed, which includes the all-zero case. Define

```text
qᵢ = pᵢ                                      (mixed)
qᵢ = (kᵢ + 1[(kᵢ mod 2) ≠ pᵢ])²            (nonmixed)
```

**Proposition.** The total squared residual is at least Σᵢqᵢ.

**Proof.** In every coordinate the integer sum has parity pᵢ. Thus its square is at least pᵢ. If the component signs are nonmixed, its absolute value is the sum of component magnitudes; each nonzero integer component has absolute value at least one, so this sum has lower bound kᵢ. Absolute value preserves parity. The smallest integer not below kᵢ having parity pᵢ is kᵢ+1[(kᵢ mod 2)≠pᵢ]. Squaring this nonnegative bound proves the nonmixed case. Summing establishes the proposition. □

The same proof applies to any finite number of additive integer vectors, not just three corrections. A sign-mask implementation uses OR for accumulated positive and negative masks, XOR for oddness masks, and incremental at-least-k occupancy masks. For a new support W update at-least-k by OR with at-least-(k−1) AND W, in descending k, then OR W into at-least-one. Exact-k masks follow by subtracting at-least-(k+1). This proves the mask computation without assuming statistical independence.

## 2. Lazy exact search with strict tie handling

For each of three families of correction vectors, precompute single scores and signed-support signatures. Bound every cross-family pair dot using the earlier Group 13 working paper [Integer signed-support certificates for exact joint-correction ranking](signed-support-pair-ranking.md). A corresponding upper bound is minus the lower bound for the negated second vector. For each triple, use cached exact pair dots where available and lower bounds elsewhere. The joint-change lower bound from pair scores and the independent residual bound Σqᵢ−E₀ are both valid; take their maximum.

If a lower bound is **strictly greater** than the incumbent exact score, discard the triple. Otherwise, progressively resolve previously uncomputed pair dots, sharing their exact values in the cache across all triples. If no lower-bound check excludes a triple after refinement, compare its exact objective and lexicographic indices to the incumbent. Because each discarded triple is strictly worse than the incumbent, no optimum or tied optimum is discarded. The refinement order affects only evaluated-pair count, not correctness. In the experiment, pairs are either resolved in fixed family order or by decreasing interval width.

## 3. Synthetic verification

The companion `verify.py` uses Python standard library only. Its SHA-256 is `84e64b5fd9429b1b8d15dcf8a1d3830a0600c82710a7330463546bcd5fa356f2`. Seven regimes of 12 fixed seeds each use dimension 32, four blocks of eight, 14 candidates per correction family. Each instance has 2,744 triples and 588 distinct cross-family pair dots. Instances are independently generated; the planted-zero bank constructs a single exact cancellation candidate by setting its third vector to minus the residual and first two selected vectors.

Three policies use the same initial ascending order of independent single-score sums and the same lexicographic tie-break; they differ only in exact cross-pair refinement order and whether the residual parity certificate is applied. The verifier explicitly checks every pair interval, every direct squared-residual change against the Gram identity, every residual lower bound and all 252 method/instance output minimizers against exhaustive search.

| Regime (12 fixtures each) | Eager distinct pair dots | Lazy fixed | Lazy widest | Widest + residual certificate |
|---|---:|---:|---:|---:|
| Dense | 7,056 | 5,850 | 6,006 | 6,006 |
| Sparse | 7,056 | 127 | 110 | 110 |
| Disjoint support | 7,056 | 40 | 40 | 40 |
| Aligned signs | 7,056 | 1,190 | 1,278 | 1,278 |
| Even residual | 7,056 | 953 | 824 | 824 |
| Opposed signs | 7,056 | 5,074 | 5,335 | 5,335 |
| Planted exact zero | 7,056 | 6,450 | 6,459 | 6,019 |
| **Total** | **49,392** | **19,684** | **20,052** | **19,612** |

All three lazy methods completed exactly 293 fully resolved triple objective evaluations and pruned the remaining 230,203 triples, though they resolved different numbers of cached pair inner products.

The residual bound was stronger than the initial pair lower bound for 76,698 triples but conferred additional early pruning only in the planted-zero regime. In that regime it gave 2,278 rejections before further pair refinement where the currently available Gram lower bound did not reject, and reduced distinct pair-dot scores by 440 compared with widest-first alone. Widest-first without parity was worse overall than fixed order by 368 pair scores. These negative results caution against a universal preference for interval-width or parity screening.

The residual-aware policy needed 60.29% fewer distinct pair dots than eager full Gram construction on this constructed bank. This is a count, not timing: the verifier intentionally calculates every exact reference dot and all lower bounds. Cache memory, signature construction, bitmask calculation, and checking all triples still have costs. No comparison on actual optimization factors or model gradients has been run.

## 4. Scope

This is an elementary integer fact combined with finite exact ranking and cache reuse, not a claimed new principle in mathematical optimization. The nonmixed occupancy bound assumes integer coordinates; noninteger values need different lower bounds. Exact pair intervals may become cheaper or more expensive than direct dot scoring depending on the representation. Neither the proposition nor this experiment certifies realizability of a nonlinear factor move, cancellation constraints, any Omega result, or AI learning improvement. Reproduce with `python3 verify.py`; recorded `results.json` SHA-256 `ec9314373f8909b69a764ac0eb421bb1839058543bd9f39f9c77dba8192a5912`, noting elapsed time can change on replay.

## Appendix: complete verifier

Save the following as `verify.py`. It requires Python 3.10+ and no external dependencies.

```python
#!/usr/bin/env python3
"""Exact lazy Gram ranking for triple integer corrections, synthetic only."""
from math import isqrt
from random import Random
import itertools,json,time
D=32; B=8; N=14

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def block_sig(v):
    out=[]
    for start in range(0,D,B):
        p=n=P=N=0
        for k,x in enumerate(v[start:start+B]):
            if x>0:p+=x*x;P|=1<<k
            if x<0:n+=x*x;N|=1<<k
        out.append((p,n,P,N))
    return out
def pair_lower(s,t):
    raw=0; unsigned=0; supported=0; nrm1=nrm2=0
    for (p,n,P,N),(q,m,Q,M) in zip(s,t):
        nrm1+=p+n;nrm2+=q+m
        unsigned-=isqrt((p+n)*(q+m))
        u,v=isqrt(p*m),isqrt(n*q)
        raw-=u+v
        supported+=(P&Q).bit_count()+(N&M).bit_count()
        if P&M:supported-=u
        if N&Q:supported-=v
    return max(-isqrt(nrm1*nrm2),unsigned,raw,supported)
def flip(s):return [(n,p,N,P) for p,n,P,N in s]
def basic(v):
    P=N=O=0
    for i,x in enumerate(v):
        if x>0:P|=1<<i
        if x<0:N|=1<<i
        if x%2:O|=1<<i
    return P,N,O
def residual_lower(signatures):
    # For every coordinate, k is count of nonzero components (including r).
    # If nonmixed sign, |sum| >= k, and its actual parity forces k+1 if mismatched.
    # Mixed sign coordinates certify only 0 or 1 from parity.
    P=N=O=0
    # At-least occupancy, in descending update order (bitset cardinality DP).
    at=[0]* (1+len(signatures))
    for p,n,o in signatures:
        P|=p;N|=n;O^=o
        w=p|n
        for k in range(len(signatures),1,-1):at[k]|=at[k-1]&w
        at[1]|=w
    mixed=P&N; lower=(mixed&O).bit_count()
    for k in range(1,len(signatures)+1):
        eq=at[k] & ~(at[k+1] if k<len(signatures) else 0) & ~mixed
        mismatch=(eq&~O) if k%2 else (eq&O)
        lower+=k*k*eq.bit_count()+(2*k+1)*mismatch.bit_count()
    return lower

def make(rng,mode):
    if mode=='dense':
        r=[rng.randint(-7,7) for _ in range(D)]
        def vec(side):return [rng.randint(-7,7) for _ in range(D)]
    elif mode=='sparse':
        r=[rng.randint(-9,9) if rng.random()<.25 else 0 for _ in range(D)]
        def vec(side):return [rng.randint(-9,9) if rng.random()<.15 else 0 for _ in range(D)]
    elif mode=='disjoint':
        r=[rng.randint(-6,6) if i%4==3 else 0 for i in range(D)]
        def vec(side):return [rng.randint(-9,9) if i%4==side else 0 for i in range(D)]
    elif mode=='aligned':
        r=[rng.randint(0,6) if i%2 else -rng.randint(0,6) for i in range(D)]
        def vec(side):return [(1 if i%2 else -1)*rng.randint(0,9) if rng.random()<.7 else 0 for i in range(D)]
    elif mode=='even_residual':
        r=[2*rng.randint(-5,5) for _ in range(D)]
        def vec(side):return [rng.choice((-3,-1,1,3)) if rng.random()<.65 else 0 for i in range(D)]
    elif mode=='planted_zero':
        r=[rng.randint(-3,3) for _ in range(D)]
        def vec(side):return [rng.randint(-6,6) for _ in range(D)]
    elif mode=='opposed':
        r=[rng.randint(-7,7) for _ in range(D)]
        def vec(side):return [(1 if side<2 else -1)*rng.randint(1,9) if rng.random()<.65 else 0 for _ in range(D)]
    else:raise ValueError(mode)
    V=[[vec(side) for _ in range(N)] for side in range(3)]
    if mode=='planted_zero':V[2][0]=[-r[i]-V[0][0][i]-V[1][0][i] for i in range(D)]
    return r,V
def fixture(seed,mode):
    rng=Random(seed);r,V=make(rng,mode); energy=dot(r,r)
    ss=[[2*dot(r,v)+dot(v,v) for v in W] for W in V]
    S=[[block_sig(v) for v in W] for W in V]
    M=[[basic(v) for v in W] for W in V]; rM=basic(r)
    pairs=((0,1),(0,2),(1,2))
    exact={}; interval={}
    for p,q in pairs:
        for i,j in itertools.product(range(N),repeat=2):
            key=(p,q,i,j);a,b=V[p][i],V[q][j]
            e=dot(a,b);l=pair_lower(S[p][i],S[q][j]);u=-pair_lower(S[p][i],flip(S[q][j]))
            assert l<=e<=u;exact[key]=e;interval[key]=(l,u)
    order=sorted((sum(ss[p][t[p]] for p in range(3)),t) for t in itertools.product(range(N),repeat=3))
    data=[];best=None; parity_win=0
    for base,t in order:
        ks=tuple((p,q,t[p],t[q]) for p,q in pairs)
        val=base+2*sum(exact[k] for k in ks)
        direct=sum((r[i]+sum(V[p][t[p]][i] for p in range(3)))**2 for i in range(D))-energy
        lb=residual_lower([rM]+[M[p][t[p]] for p in range(3)])-energy
        assert val==direct and lb<=val
        if lb>base+2*sum(interval[k][0] for k in ks):parity_win+=1
        data.append((base,t,ks,lb))
        rec=(val,t);best=rec if best is None else min(rec,best)
    stats=[]
    for mode2 in ('fixed','widest','widest_parity'):
        cache={};inc=None;exact_triples=0;rejects=0;parity_only=0
        for base,t,ks,extra in data:
            lo=base+2*sum(cache.get(k,interval[k][0]) for k in ks)
            if inc is not None and lo>inc[0]:rejects+=1;continue
            if mode2=='widest_parity' and inc is not None and extra>inc[0]:
                rejects+=1;parity_only+=1;continue
            rem=[k for k in ks if k not in cache]
            if mode2!='fixed':rem.sort(key=lambda k:interval[k][1]-interval[k][0],reverse=True)
            for key in rem:
                v=dot(V[key[0]][key[2]],V[key[1]][key[3]])
                assert v==exact[key]
                lo+=2*(v-interval[key][0]);cache[key]=v
                if inc is not None and lo>inc[0]:rejects+=1;break
            else:
                exact_triples+=1
                val=base+2*sum(cache[k] for k in ks)
                rec=(val,t);inc=rec if inc is None else min(inc,rec)
        assert inc==best and exact_triples+rejects==len(data)
        stats.append((len(cache),exact_triples,rejects,parity_only))
    return len(data),len(exact),parity_win,stats

if __name__=='__main__':
    result={};started=time.perf_counter()
    for mode in ('dense','sparse','disjoint','aligned','even_residual','opposed','planted_zero'):
        triples=pairs=winner=0;counts=[[0]*4 for _ in range(3)]
        for i in range(12):
            q,n,w,s=fixture(20100+i,mode);triples+=q;pairs+=n;winner+=w
            for j in range(3):
                for k in range(4):counts[j][k]+=s[j][k]
        result[mode]={'triples':triples,'eager_distinct_pair_dots':pairs,'residual_bound_stronger_triples':winner,'lazy_stats':counts}
    print(json.dumps({'fixtures':84,'method_order':['fixed','widest','widest_parity'],'lazy_stat_order':['exact_distinct_pair_dots','complete_exact_triples','pruned_triples','parity_only_rejections'],'groups':result,'elapsed_s':round(time.perf_counter()-started,4)},indent=2))
```



---

## Source: [mod15-twelfth-support-floor-equality.md](mod15-twelfth-support-floor-equality.md)

Source blob: `84fd535041e16946944e009cff8661f764a16ab6`.

# Modulo-15 twelfth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,2,4,7,9,10,12}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the twelfth of sixteen maximal opposite-free support orbits, complementing the [eleventh support paper](mod15-eleventh-support-floor-equality.md). The remaining four maximal support orbits are not settled by this result. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the twenty-one integer dual numerator rows U given in the verifier, with K=180, each u·p≥K for all 159 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤89, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,2,4,7.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [14,14,13,13,11,10,10], sum 85;
- pure residue 7 allowed: [15,14,14,13,13,11,10], sum 90;
- each of the other three allowed-pure families (4,2,1): [15,14,14,13,11,10,10], sum 87.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 90. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤89. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–89 contains **794,610,904** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,7,15,30,63,111].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 86 | 47,535,096 | 631,573,033 |
| 87 | 50,818,956 | 682,391,989 |
| 88 | 54,281,196 | 736,673,185 |
| 89 | 57,937,719 | 794,610,904 |

The primary uses tail congruence derived from 10a+12(t−a)+w = −2a+12t+w. Since the inverse of 2 is 8 modulo 15, a≡8(w+12t) mod 15 with 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all twenty-one predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,739 vectors. Separate generating-function dynamic programming computes all 89 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete second execution of the self-contained C++17 verifier extracted from this manuscript and compiled afresh with the generic flags above regenerated its primitive catalog and matched every primary output line byte-for-byte; both logs have SHA-256 76daf26382ba92f8306cf94efce36b927a03537811becb31e6a3746195aaf18c. This is a replay of the same predecessor algorithm, not a distinct proof. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 89 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=180,M=21,N=159,W=(N+63)/64,CAP=89;
constexpr int R[7]={1,2,4,7,9,10,12};
constexpr int U[M][7]={{12,24,48,84,108,120,144},{24,48,96,78,36,60,108},{36,72,54,72,54,90,72},{44,88,56,68,36,80,108},{48,96,12,156,72,120,36},{48,96,57,66,72,75,36},{48,96,72,66,72,60,36},{54,108,36,108,36,90,108},{60,30,60,60,90,60,90},{60,60,60,60,60,60,60},{60,84,60,60,36,60,108},{60,84,60,60,72,60,36},{78,66,42,96,72,60,36},{84,48,96,48,36,60,108},{84,78,66,48,36,60,108},{84,108,36,108,36,60,108},{96,12,24,132,144,60,72},{96,102,24,132,54,60,72},{108,36,72,36,72,60,36},{132,84,78,24,108,60,54},{156,132,84,12,144,120,72}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  // 10a+12(t-a)+w=-2a+12t+w. The inverse of 2 is 8 modulo 15.
  int a=(8*(w+12*t))%15;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=15*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=15){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 2, 4, 7, 9, 10, 12); K=180; N=89
U=((12, 24, 48, 84, 108, 120, 144), (24, 48, 96, 78, 36, 60, 108), (36, 72, 54, 72, 54, 90, 72), (44, 88, 56, 68, 36, 80, 108), (48, 96, 12, 156, 72, 120, 36), (48, 96, 57, 66, 72, 75, 36), (48, 96, 72, 66, 72, 60, 36), (54, 108, 36, 108, 36, 90, 108), (60, 30, 60, 60, 90, 60, 90), (60, 60, 60, 60, 60, 60, 60), (60, 84, 60, 60, 36, 60, 108), (60, 84, 60, 60, 72, 60, 36), (78, 66, 42, 96, 72, 60, 36), (84, 48, 96, 48, 36, 60, 108), (84, 78, 66, 48, 36, 60, 108), (84, 108, 36, 108, 36, 60, 108), (96, 12, 24, 132, 144, 60, 72), (96, 102, 24, 132, 54, 60, 72), (108, 36, 72, 36, 72, 60, 36), (132, 84, 78, 24, 108, 60, 54), (156, 132, 84, 12, 144, 120, 72))
# Verify canonical support numbering under unit multiplication modulo 15.
from itertools import product
units=(1,2,4,7,8,11,13,14)
def canonical(r):
 return min(tuple(sorted(a*x%15 for x in r)) for a in units)
orbits=sorted({canonical(r) for r in product(*[(i,15-i) for i in range(1,8)])})
assert len(orbits)==16 and orbits[11]==R

def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==159
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs==[(14, 14, 13, 13, 11, 10, 10), (15, 14, 14, 13, 13, 11, 10), (15, 14, 14, 13, 11, 10, 10), (15, 14, 14, 13, 11, 10, 10), (15, 14, 14, 13, 11, 10, 10)]
assert max(map(sum,runs))==N+1
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the eleventh support](mod15-eleventh-support-floor-equality.md).


---

## Source: [anchor-dominance-correction-ranking.md](anchor-dominance-correction-ranking.md)

Source blob: `929e4c94b6e4e3e269684c9f0014a4f67598e2b3`.

# Anchor-dominance screening for exact additive correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary finite-support certificate with a synthetic timing study. No novelty or peer-review claim.

## Abstract

An entire candidate vector, rather than individual candidate combinations, can be removed from an exact finite additive correction search when a retained family anchor uniformly dominates it. A coordinate-box bound is cheap; paired or larger coordinate blocks retain correlations and strengthen the certificate. On 100 synthetic triple libraries, all 400 policy/fixture minimizers matched direct exhaustive energy calculations. The measured ranking implementation was substantially faster on two larger deliberately structured banks, moderately faster on one sparse bank, and slower on small or unstructured banks. This is a scoped CPU implementation benchmark, not a claim of general acceleration.

## 1. Uniform replacement certificate

Let r be a fixed real vector and let V₀,…,Vₘ₋₁ be finite nonempty families of candidate vectors of the same dimension. Each combination chooses one entry from each family; the objective is the squared norm of r plus the chosen vectors. Give each family a deterministic index order. Resolve ties between combinations by the lexicographically least index tuple.

Set s(v)=2r·v+v·v. In family i, select a retained anchor bᵢ (in our implementation the minimum s, with earliest index at ties). For any candidate a in that family let δ=a−bᵢ. Partition coordinates into disjoint blocks H. Define

```text
Bᵢ(a) = s(a) − s(bᵢ)
      + 2 Σ_{j≠i} Σ_H min_{u∈Vⱼ} (δ_H · u_H).
```

**Proposition.** A candidate a distinct from bᵢ can be deleted if Bᵢ(a)>0, or if Bᵢ(a)=0 and the anchor's index is earlier than a's. Deleting such candidates simultaneously in all families preserves the exact lexicographically least minimizing tuple.

**Proof.** Holding all other chosen candidates uⱼ fixed, the exact difference between the combination using a and that using bᵢ is

```text
‖r+a+Σ_{j≠i}uⱼ‖² − ‖r+bᵢ+Σ_{j≠i}uⱼ‖²
    = s(a)−s(bᵢ)+2 Σ_{j≠i} δ·uⱼ.
```

In each summand split δ·uⱼ across disjoint blocks. Each block dot is at least its minimum over the *original* family Vⱼ. Therefore the true difference is at least Bᵢ(a), for every other combination. A strictly positive bound produces a strictly better replacement. A zero bound produces either a strictly better replacement, or an equally scored one with an earlier index in the one changed family; the latter tuple is lexicographically earlier. So no deleted candidate can belong to the lexicographically least exact minimizer. Each anchor is retained; the same proof applies to deletions in all families using the original sets. □

For singleton coordinate blocks min δₖuₖ = δₖmin uₖ if δₖ≥0, and δₖmax uₖ otherwise. This is the coordinate-box bound. Merging blocks makes the bound weakly stronger because the minimum of a sum is at least the sum of the separate minima. A single full block per family gives the exact minimum of the replacement difference over all other combinations: each other finite family choice is independent, so minimizing the sum separates over families.

This elementary result follows from pointwise minima and the additive squared-norm identity. It requires neither integer vectors nor special sign patterns; the numerical benchmark below uses bounded integers so every computed certificate is exact.

## 2. Matched synthetic test

Use dimension 32, three families, and 24 or 64 candidates per family. For each size, generate five regimes, ten frozen seeds each. The aligned regime deliberately has nonnegative vectors and residual and a zero anchor in each family. The correlated regime makes first-family vectors constant on coordinate pairs and the other two families opposite on each pair; this makes their cross-family dot products with the first family zero but coordinatewise boxes lose the cancellation. The other regimes are random dense, sparse and equal-single-score sign codewords.

All four methods use the same NumPy integer matrix product and broadcast full cost cube for exact ranking, with candidate indices in ascending order. Eager uses all triples; each prescreen policy bounds every candidate against one retained anchor before ranking the survivors. All certificate arithmetic uses signed 64-bit integers; entries are bounded in magnitude by 8, so the direct residual squared energy is at most 32×32² and all tested intermediate values are far below the signed 64-bit limit.

A **separate direct squared residual evaluation** over every triple supplies the reference; all four methods must return the same exact score and lexicographic indices. All 100 fixtures passed, covering 13,798,400 direct objective evaluations and 400 policy/fixture results. Nested candidate counts also matched the theoretical monotonicity.

| Size / regime | All triples | Box survivors | Paired-block survivors | Full-support survivors |
|---|---:|---:|---:|---:|
| 24 random | 138,240 | 138,240 | 138,240 | 137,088 |
| 24 sparse | 138,240 | 137,088 | 137,088 | 78,727 |
| 24 aligned | 138,240 | 10 | 10 | 10 |
| 24 correlated | 138,240 | 138,240 | 5,760 | 5,520 |
| 24 sign codewords | 138,240 | 138,240 | 138,240 | 138,240 |
| 64 random | 2,621,440 | 2,621,440 | 2,621,440 | 2,621,440 |
| 64 sparse | 2,621,440 | 2,621,440 | 2,621,440 | 1,779,661 |
| 64 aligned | 2,621,440 | 10 | 10 | 10 |
| 64 correlated | 2,621,440 | 2,621,440 | 40,960 | 40,768 |
| 64 sign codewords | 2,621,440 | 2,621,440 | 2,621,440 | 2,621,440 |
| **Total** | **13,798,400** | **11,037,588** | **8,324,628** | **7,422,904** |

The paired-block method exposes the expected correlated cancellation: it deletes all but one first-family candidate there, while the singleton box deletes none.

## 3. Actual runtime measurement

In one x86-64 development-host run using NumPy 2.3.5 and environment thread settings OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1, each policy was timed three times on each matched frozen fixture, rotating policy execution order across seeds and repetitions. Timing starts before single scores, includes anchor selection, bounds, filtering, pair products, cost-array construction and minimizer selection, and excludes fixture generation and independent reference verification. Per-policy fixture medians were computed first; the following are medians across the ten fixtures in each bank, in microseconds.

| Size / regime | Eager | Box | Paired blocks | Full support |
|---|---:|---:|---:|---:|
| 24 random | 163.48 | 329.44 | 963.10 | 360.87 |
| 24 sparse | 162.42 | 321.99 | 967.43 | 311.22 |
| 24 aligned | 170.43 | 208.16 | 865.60 | 245.54 |
| 24 correlated | 167.01 | 329.42 | 893.01 | 288.14 |
| 24 sign codewords | 164.35 | 310.09 | 967.11 | 369.90 |
| 64 random | 2,922.32 | 3,220.20 | 5,381.31 | 3,904.40 |
| 64 sparse | 3,186.35 | 3,006.31 | 5,353.56 | 2,605.74 |
| 64 aligned | 3,082.34 | 358.11 | 2,322.57 | 919.63 |
| 64 correlated | 3,145.39 | 3,161.23 | 2,550.77 | 1,125.26 |
| 64 sign codewords | 3,192.59 | 3,421.58 | 5,634.49 | 4,171.37 |

For 64 aligned, the ratio of eager to box bank medians is 8.61 and box wins against eager on all ten matched fixture medians. For 64 correlated, full support has an eager-to-method median ratio of 2.80, again wins 10/10. For 64 sparse, full support's median ratio is 1.22, wins 7/10. In contrast, all size-24 bank medians favor eager regardless of drastic pruning; random and sign-codeword banks also favor eager at size 64. This is a measured scoped comparison of these implementations on these constructed fixtures, not a speed guarantee or a comparison against an optimized streamed ranking baseline. The modest sparse effect is particularly uncertain on a shared host. No timing is extrapolated to a phone or production setting. The data do not support unconditional use of prescreening; indicate it only when structure and sufficient library size justify the overhead.

## 4. Limits and reproducibility

The certificate proves a finite ranking over additive correction vectors but not realizability of a nonlinear parameter move, satisfaction of additional constraints (unless replacement is proved feasible), actual Omega improvement or model-training acceleration. If other candidate choices are coupled by hard constraints, uniform dominance alone cannot justify deletion when the anchor replacement is infeasible. Separately testing feasibility or proving it invariant is required.

Companion verifier `verify.py`, SHA-256 `37da7cf30f76196a0f6f1e4c1074d09fa842cff57a89ddc6b5f41f0575865503`. Recorded output `results.json`, SHA-256 `f5b85b1d66192f2b4965d1b078567412bf72669303a50d341011d775d16bd3a6`; timing fields need not reproduce exactly. Run with Python 3 and NumPy, e.g. `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

This experiment extends finite correction-ranking comparisons in [Integer signed-support certificates for exact joint-correction ranking](signed-support-pair-ranking.md) and [Residual parity and sign-count certificates for lazy triple-correction Gram search](triple-correction-parity-screening.md), without requiring any change to an existing optimizer.

## Appendix: complete verifier

Save the following as `verify.py`.

```python
#!/usr/bin/env python3
"""Exact integer triple-correction anchor dominance and matched timing study."""
import os, time, json, statistics, itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32
MODES=("random","sparse","aligned","correlated_pairs","no_dominance")

def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-6,7,size=D,dtype=np.int64)
    if mode=="random":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="sparse":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.15) for _ in range(3)]
    elif mode=="aligned":
        # All positive coordinates with positive residual; an all-zero candidate
        # dominates every nonzero candidate in all families.
        r=rng.integers(1,7,size=D,dtype=np.int64)
        vs=[rng.integers(1,9,size=(n,D),dtype=np.int64) for _ in range(3)]
        for v in vs:v[0]=0
    elif mode=="correlated_pairs":
        # First family pair-equal vectors; other two pair-opposed vectors.
        # Independent coordinate boxes lose the cancellation correlation.
        r=np.zeros(D,dtype=np.int64)
        a=rng.integers(-2,3,size=(n,D//2),dtype=np.int64)
        va=np.repeat(a,2,axis=1);va[0]=0
        vs=[va]
        for _ in range(2):
            b=rng.integers(-8,9,size=(n,D//2),dtype=np.int64)
            v=np.empty((n,D),dtype=np.int64);v[:,::2]=b;v[:,1::2]=-b;vs.append(v)
    elif mode=="no_dominance":
        r=np.zeros(D,dtype=np.int64)
        # Different sign codewords, equal single scores, nontrivial interactions.
        vs=[2*rng.integers(0,2,size=(n,D),dtype=np.int64)-1 for _ in range(3)]
    else:raise ValueError(mode)
    assert max(np.max(np.abs(x)) for x in [r,*vs])<=8
    return r,vs

def scores(r,vs):
    return [2*(v@r)+np.sum(v*v,axis=1) for v in vs]

def solve(r,vs,policy="eager"):
    ss=scores(r,vs)
    keeps=[np.arange(len(v),dtype=np.int64) for v in vs]
    if policy!="eager":
        for i in range(3):
            b=int(np.argmin(ss[i]));delta=vs[i]-vs[i][b]
            lb=ss[i]-ss[i][b]
            for j in range(3):
                if i==j:continue
                u=vs[j]
                if policy=="box":
                    lo=u.min(axis=0);hi=u.max(axis=0)
                    support=(np.where(delta>=0,delta*lo,delta*hi)).sum(axis=1)
                elif policy=="pair_blocks":
                    support=np.zeros(len(delta),dtype=np.int64)
                    for k in range(0,D,2):
                        support+=(delta[:,k:k+2]@u[:,k:k+2].T).min(axis=1)
                elif policy=="full_support":
                    support=(delta @ u.T).min(axis=1)
                else:raise ValueError(policy)
                lb=lb+2*support
            idx=keeps[i]
            # If replacement index b is earlier, an exact tie cannot harm lexicographic optimum.
            drop=(lb>0)|((lb==0)&(idx>b))
            assert not drop[b]
            keeps[i]=idx[~drop]
    u,v,w=[V[k] for V,k in zip(vs,keeps)]
    x,y,z=[s[k] for s,k in zip(ss,keeps)]
    ab=u@v.T;ac=u@w.T;bc=v@w.T
    # Exact signed 64-bit arithmetic, no overflow: |r|,|a|,|b|,|c|<=8,
    # D=32, so residual energy <= 32*32^2 and intermediate magnitude far lower than 2^63.
    cost=x[:,None,None]+y[None,:,None]+z[None,None,:]+2*(ab[:,:,None]+ac[:,None,:]+bc[None,:,:])
    flat=int(np.argmin(cost)); pos=np.unravel_index(flat,cost.shape)
    res=(int(cost[pos]),tuple(int(k[p]) for k,p in zip(keeps,pos)))
    return res,tuple(len(k) for k in keeps)

def check_direct(r,vs,ground):
    # Direct residual energy enumeration on the same fixture, with one family at a time.
    e=int(r@r);best=None
    for i,a in enumerate(vs[0]):
        t=r[None,None,:]+a[None,None,:]+vs[1][:,None,:]+vs[2][None,:,:]
        vals=np.sum(t*t,axis=2)-e; j,k=np.unravel_index(int(np.argmin(vals)),vals.shape)
        row=(int(vals[j,k]),(i,int(j),int(k)))
        best=row if best is None else min(row,best)
    assert best==ground

def main():
    policies=("eager","box","pair_blocks","full_support")
    result={}
    # All tests, timing and preprocessing operate on identical frozen arrays.
    # Fixed number of fixtures, rotate execution order, median over three repetitions.
    for n in (24,64):
        for mode in MODES:
            saved=[];time_rows=[];counts=[]
            for seed in range(10):
                r,vs=generate(mode,n,31300+seed)
                outs=[solve(r,vs,p) for p in policies]
                ground=outs[0][0];check_direct(r,vs,ground)
                assert all(out[0]==ground for out in outs)
                assert all(x>=y for i in range(4) for j in range(4) if i<j for x,y in zip(outs[i][1],outs[j][1]))
                times={p:[] for p in policies}
                for rep in range(3):
                    order=policies[(seed+rep)%4:]+policies[:(seed+rep)%4]
                    for p in order:
                        t=time.perf_counter_ns();o=solve(r,vs,p);dt=time.perf_counter_ns()-t
                        assert o[0]==ground
                        times[p].append(dt)
                time_rows.append([statistics.median(times[p])/1000 for p in policies])
                counts.append([int(np.prod(out[1])) for out in outs])
                saved.append([list(out[1]) for out in outs])
            result[f"{n}_{mode}"]={"fixtures":len(saved),"candidate_triples":[sum(row[i] for row in counts) for i in range(4)],"mean_survivors_by_family":[[round(sum(row[i][f] for row in saved)/len(saved),2) for f in range(3)]for i in range(4)],"median_fixture_wall_us":[round(statistics.median(row[i] for row in time_rows),2) for i in range(4)],"matched_fixture_win_count_vs_eager":[sum(row[i]<row[0] for row in time_rows) for i in range(4)]}
    print(json.dumps({"numpy":np.__version__,"size_modes":[24,64],"dimension":D,"fixtures":100,"policies":policies,"groups":result},indent=2))
if __name__=="__main__":main()

```

---

## Source: [mod15-thirteenth-support-floor-equality.md](mod15-thirteenth-support-floor-equality.md)

Source blob: `94297c16910305edaa40db415583ba111f1c278b`.

# Modulo-15 thirteenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,2,5,6,7,11,12}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the thirteenth of sixteen maximal opposite-free support orbits, complementing the [twelfth support paper](mod15-twelfth-support-floor-equality.md). The remaining three maximal support orbits are not settled by this result. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the thirteen integer dual numerator rows U given in the verifier, with K=30, each u·p≥K for all 154 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤89, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,2,7,11.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [14,14,13,13,13,11,10], sum 88;
- each of the four allowed-pure families (11,7,2,1): [15,14,14,13,13,11,10], sum 90.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 90. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤89. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–89 contains **794,613,116** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,7,16,30,61,110].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 86 | 47,537,706 | 631,574,780 |
| 87 | 50,816,247 | 682,391,027 |
| 88 | 54,281,202 | 736,672,229 |
| 89 | 57,940,887 | 794,613,116 |

The primary uses tail congruence derived from 11a+12(t−a)+w = −a+12t+w. Hence a≡w+12t mod 15 with 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all thirteen predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,761 vectors. Separate generating-function dynamic programming computes all 89 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete second execution of the self-contained C++17 verifier extracted from this manuscript and compiled afresh with the generic flags above regenerated its primitive catalog and matched every primary output line byte-for-byte; both logs have SHA-256 34e7596317d5852ce432f818a6ff972df5faf293bc36f15a28b3f54cbb8d4034. This is a replay of the same predecessor algorithm, not a distinct proof. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 89 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=30,M=13,N=154,W=(N+63)/64,CAP=89;
constexpr int R[7]={1,2,5,6,7,11,12};
constexpr int U[M][7]={{2,4,10,12,14,22,24},{6,12,10,6,12,6,12},{8,16,10,18,11,13,6},{8,16,10,18,16,8,6},{11,7,10,6,17,16,12},{13,11,10,18,16,8,6},{14,13,10,9,8,4,18},{16,2,20,6,22,26,12},{17,4,10,12,14,22,9},{18,6,10,18,6,18,6},{20,10,10,15,5,10,15},{22,14,20,12,4,2,24},{26,22,10,6,2,16,12}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  // 11a+12(t-a)+w=-a+12t+w.
  int a=(w+12*t)%15;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=15*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=15){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 2, 5, 6, 7, 11, 12); K=30; N=89
U=((2, 4, 10, 12, 14, 22, 24), (6, 12, 10, 6, 12, 6, 12), (8, 16, 10, 18, 11, 13, 6), (8, 16, 10, 18, 16, 8, 6), (11, 7, 10, 6, 17, 16, 12), (13, 11, 10, 18, 16, 8, 6), (14, 13, 10, 9, 8, 4, 18), (16, 2, 20, 6, 22, 26, 12), (17, 4, 10, 12, 14, 22, 9), (18, 6, 10, 18, 6, 18, 6), (20, 10, 10, 15, 5, 10, 15), (22, 14, 20, 12, 4, 2, 24), (26, 22, 10, 6, 2, 16, 12))
# Verify canonical support numbering under unit multiplication modulo 15.
from itertools import product
units=(1,2,4,7,8,11,13,14)
def canonical(r):
 return min(tuple(sorted(a*x%15 for x in r)) for a in units)
orbits=sorted({canonical(r) for r in product(*[(i,15-i) for i in range(1,8)])})
assert len(orbits)==16 and orbits[12]==R

def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==154
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs==[(14, 14, 13, 13, 13, 11, 10), (15, 14, 14, 13, 13, 11, 10), (15, 14, 14, 13, 13, 11, 10), (15, 14, 14, 13, 13, 11, 10), (15, 14, 14, 13, 13, 11, 10)]
assert max(map(sum,runs))==N+1
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the twelfth support](mod15-twelfth-support-floor-equality.md).


---

## Source: [uniform-dominance-frontier.md](uniform-dominance-frontier.md)

Source blob: `60808a40c48eef040ce74413ba8967a3ff22e702`.

# Uniform-dominance frontiers for exact finite additive correction search

**Group 13 — working paper, 24 December 2026.** Elementary finite-order certificate and synthetic CPU experiment. No novelty or peer-review claim.

## Abstract

The anchor-dominance certificate replaces uniformly inferior corrections by a retained single-family anchor. We remove this restriction by proving that exact uniform replacement defines a strict partial order with a simple sortable potential. A survivor-only scan produces exactly the same undominated frontiers as the full pairwise dominance graph. Across 100 synthetic triple libraries, the scan retained the exact exhaustive solution and matched every full graph survivor set. On constructed multi-cluster libraries it eliminated substantially more triples than a single anchor. However, the Python frontier implementation was slower than eager enumeration at every tested bank median despite fewer certificate comparisons. This is an exact structural result and a negative runtime comparison, not a general acceleration claim.

## 1. Exact uniform dominance

Take fixed r and nonempty finite families V₀,…,Vₘ₋₁ of real vectors in a common Euclidean space. A combination picks one indexed vector from each family; minimize its squared residual energy and, at ties, the lexicographically least index tuple. Define s(a)=2r·a+a·a.

For candidates a,b in the same family i, with Δ=a−b, define

```text
Mᵢ(a,b) = s(a)−s(b) + 2 Σ_{j≠i} min_{u∈Vⱼ} Δ·u.
```

From the additive squared-norm identity, this is the exact minimum of the energy difference (combination using a minus combination using b), over all choices from the other families. The minima separate because family choices are independent. This is precisely the full-support version of the earlier [anchor-dominance certificate](anchor-dominance-correction-ranking.md).

Draw an arc a→b when Mᵢ(a,b)>0, or when Mᵢ(a,b)=0 and index(b)<index(a). Thus an arc means replacing a by b **strictly improves** the ordered pair (energy, changed-family index) for *every* other-family assignment. The equivalence is exact: if the minimum difference is negative, some assignment worsens energy; if it is zero, some assignment ties, requiring the earlier replacement index.

**Proposition 1.** This arc relation is transitive and acyclic; deleting every vertex with an outgoing arc preserves the lexicographically least exact minimizer of the full product of families.

**Proof.** For any fixed assignment from all other families, a→b and b→c imply strict improvement in the same ordered pair on both replacements. The order is transitive, so replacing a by c improves it for every assignment, proving a→c. A cycle would strictly improve that same ordered pair back to itself, impossible. For any candidate with an outgoing arc, the replacement improves the full combination in energy or in the lexicographic tuple because all other coordinates are unchanged. Such a candidate cannot belong to the least-index minimizing combination. This argument uses original families and therefore justifies deleting all nonsinks simultaneously. □

## 2. Survivor-only scan

Fix one arbitrary original assignment of all other families, for instance their first entries uⱼ⁽⁰⁾. Define the sortable key

```text
phiᵢ(a) = (s(a) + 2 Σ_{j≠i} a·uⱼ⁽⁰⁾, index(a)).
```

An arc a→b implies phiᵢ(b)<phiᵢ(a), by the equivalence in Section 1. Sort a family by ascending phi and scan in that order. For each candidate a, compare it against previously surviving entries only. Discard a if an earlier survivor b has a→b. Otherwise retain a.

**Proposition 2.** This survivor-only scan returns exactly the sink set of the full uniform-dominance graph.

**Proof.** A discarded vertex has an outgoing arc and is not a sink. Conversely, suppose a has an outgoing arc to b. Necessarily b appears earlier in the scan. If b survived, the comparison a→b discards a. If b was discarded, it was dominated by a prior survivor c at the instant b was processed. Survivors once admitted are never removed; hence c is still present when a is scanned. Transitivity gives a→c, so a is discarded. Thus every nonsink is discarded, and every sink survives. □

Unlike the full graph, the scan needs no full candidate-by-candidate adjacency matrix. In the implementation it computes an array of candidate-vs-current-survivor comparisons for one candidate at a time, reusing the original cross-family Gram matrices. Both policies can be expensive; fewer comparisons need not mean less runtime or even smaller memory in all implementations.

## 3. Matched synthetic verification

Generate deterministic integer libraries with dimension 32, three families, 24 or 64 candidates per family, five regimes and ten fixed seeds per size/regime. The multi-cluster bank constructs four shared core vectors per family and private nuisance coordinates disjoint between families. For this bank the nuisance-free representative of a core dominates its variants, but a single minimum-score anchor need not dominate other cores. Duplicate-tie banks repeat each prototype four times and shuffle indices. Other banks are random dense, sparse, and equal-single-score sign codewords.

All four compared methods precompute the same exact cross Gram matrices, then use exact broadcast cost arrays over retained triples. Eager keeps every candidate, anchor uses one retained minimum single-score candidate per family, graph computes the complete uniform-dominance relation, and frontier uses the survivor-only scan. Integer inputs have |coordinate|≤8 and dimension 32, so all direct energy and intermediate array magnitudes are safely within signed 64-bit bounds.

The independent reference loops over the first family and evaluates direct residual squared norm arrays across the other two. It covers **13,798,400 combinations across 100 fixtures**. All 400 method-instance minimizers matched in exact score and lexicographic indices. Every frontier matched the full graph survivor indices exactly; every graph survivor set was a subset of the anchor survivors. Duplicate-tie cases additionally verified that any survivor with identical earlier vector entries would fail the test. Each full graph arc was checked for the predicted potential orientation.

| Size / regime | Eager triples | Single anchor | Full graph and frontier |
|---|---:|---:|---:|
| 24 random | 138,240 | 137,664 | 137,088 |
| 24 sparse | 138,240 | 73,690 | 54,162 |
| 24 multi-cluster | 138,240 | 68,590 | 640 |
| 24 duplicate ties | 138,240 | 87,318 | 2,052 |
| 24 sign codewords | 138,240 | 138,240 | 138,240 |
| 64 random | 2,621,440 | 2,621,440 | 2,621,440 |
| 64 sparse | 2,621,440 | 1,989,878 | 1,575,059 |
| 64 multi-cluster | 2,621,440 | 1,176,490 | 640 |
| 64 duplicate ties | 2,621,440 | 2,269,810 | 40,960 |
| 64 sign codewords | 2,621,440 | 2,621,440 | 2,621,440 |
| **Total** | **13,798,400** | **11,184,560** | **7,191,721** |

Full graph computes 700,800 ordered candidate comparisons including diagonals; frontier computes 228,503 comparisons (67.39% fewer). This count compares actual work of these particular implementations: an oriented graph implementation could already avoid diagonals and one direction. In the 64 multi-cluster bank, the full graph performs 122,880 comparisons and frontier 6,030. All three families retain four candidates per fixture, down from 49 per family with one anchor. Their 640 ranked triples correspond to exactly 10×4³, not approximate screening.

## 4. Timed results, including negative outcomes

One x86-64 development-host run with NumPy 2.3.5 and environment thread settings OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1 executed three timed repeats for each policy on each same frozen fixture, rotating policy execution order by seed and repeat. Timing includes single-score and Gram construction, certificates, filtering and winner selection; independent direct reference checking and synthetic input generation are excluded. Values below are medians across fixture-level timing medians, microseconds.

| Size / regime | Eager | Anchor | Full graph | Frontier |
|---|---:|---:|---:|---:|
| 24 random | 170.76 | 270.50 | 472.28 | 1,648.32 |
| 24 sparse | 207.83 | 246.35 | 375.06 | 1,699.47 |
| 24 multi-cluster | 236.91 | 288.29 | 494.19 | 1,849.54 |
| 24 duplicate ties | 240.73 | 294.58 | 492.57 | 1,906.30 |
| 24 sign codewords | 240.14 | 334.61 | 563.00 | 2,192.02 |
| 64 random | 3,233.92 | 3,274.34 | 5,914.65 | 10,672.44 |
| 64 sparse | 3,217.40 | 2,523.89 | 4,707.66 | 8,293.09 |
| 64 multi-cluster | 3,807.50 | 1,507.41 | 3,134.38 | 5,362.99 |
| 64 duplicate ties | 3,650.56 | 3,198.17 | 3,552.48 | 5,802.60 |
| 64 sign codewords | 3,292.91 | 3,326.25 | 5,882.63 | 10,365.82 |

The frontier never beats eager even on one matched fixture median of this run, and is slower at all ten bank medians. The full graph is faster than eager on all ten 64 multi-cluster fixtures, but anchor is faster still; anchor also beats eager on all ten 64 sparse fixtures. Graph's largest exact combinatorial reduction therefore does not establish a wall-time win against a cheaper partial certificate. Possible future comparisons include batched survivor scanning, typed compiled loops, direct duplicate hashing, and an optimized streaming baseline. They are not measured by these experiments. The current evidence favors the cheap anchor or eager policy unless a separately tested representation makes the fuller graph useful.

## 5. Scope and reproducibility

The results apply to finite additive corrections with independent family choices; if feasibility is coupled by locks, cancellation or other constraints, replacement preservation of feasibility must be proved before deleting candidates. This elementary exact partial-order construction has no global optimization, novelty, model-training or Omega claim. Timings describe these tested implementations on one host; they are not universal speed or memory measurements and not a comparison against all optimized ranking implementations.

Companion verifier `verify.py` SHA-256 `63f2eafce662ef0434bc2b97106c54b3c1a0a656f989cb6c6393af0866240a7a`. Recorded output `results.json` SHA-256 `3b7e69196d1f872f3fc6a68a965b3cc0033f9c859109fdafca9995220f2d8785`; timing fields vary by run. Reproduce using Python 3 and NumPy with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

## Appendix: complete verifier

```python
#!/usr/bin/env python3
"""Uniform dominance frontier in exact finite additive correction ranking."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32
MODES=("random","sparse","multicluster","duplicate_ties","no_dominance")

def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-5,6,size=D,dtype=np.int64)
    if mode=="random":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="sparse":
        vs=[rng.integers(-8,9,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.15) for _ in range(3)]
    elif mode=="multicluster":
        # Four shared core prototypes, private nuisance coordinates per family.
        # A nuisance-free prototype strictly dominates variants of its own core.
        r=np.zeros(D,dtype=np.int64)
        r[8:]=1
        cores=np.repeat(np.array([[4,4],[4,-4],[-4,4],[-4,-4]],dtype=np.int64),4,axis=1)
        vs=[]
        for p in range(3):
            a=np.zeros((n,D),dtype=np.int64)
            for k in range(n):
                core=k%4;a[k,:8]=cores[core]
                if k>=4:
                    a[k,8+8*p:16+8*p]=rng.integers(1,3,size=8,dtype=np.int64)
            # Randomize actual candidate indices, not cluster structure.
            vs.append(a[rng.permutation(n)])
    elif mode=="duplicate_ties":
        r=np.zeros(D,dtype=np.int64)
        vs=[]
        for _ in range(3):
            bank=rng.integers(-6,7,size=(n//4,D),dtype=np.int64)
            a=np.repeat(bank,4,axis=0);vs.append(a[rng.permutation(n)])
    elif mode=="no_dominance":
        r=np.zeros(D,dtype=np.int64)
        vs=[2*rng.integers(0,2,size=(n,D),dtype=np.int64)-1 for _ in range(3)]
    else:raise ValueError(mode)
    assert max(np.max(np.abs(v)) for v in [r,*vs])<=8
    return r,vs

def scores(r,vs):return [2*(v@r)+np.sum(v*v,axis=1) for v in vs]

def solve(r,vs,policy):
    ss=scores(r,vs); G={}
    for i,j in itertools.combinations(range(3),2):
        G[i,j]=vs[i]@vs[j].T;G[j,i]=G[i,j].T
    keeps=[];checks=0
    for i in range(3):
        idx=np.arange(len(vs[i]),dtype=np.int64);others=[j for j in range(3) if i!=j]
        n=len(idx)
        # Uniform exact minimum difference across the other independent families.
        # Orient every dominance edge toward strictly lower lexicographic potential.
        phi=ss[i]+2*sum(G[i,j][:,0] for j in others)
        if policy=="eager":keep=idx
        elif policy=="anchor":
            b=int(np.argmin(ss[i]));lb=ss[i]-ss[i][b]
            for j in others:lb=lb+2*(G[i,j]-G[i,j][b]).min(axis=1)
            drop=(lb>0)|((lb==0)&(idx>b));assert not drop[b]
            keep=idx[~drop];checks+=n
        elif policy=="graph":
            lb=ss[i][:,None]-ss[i][None,:]
            for j in others:
                g=G[i,j];lb=lb+2*(g[:,None,:]-g[None,:,:]).min(axis=2)
            arc=(lb>0)|((lb==0)&(idx[:,None]>idx[None,:]))
            potential_order=(phi[:,None]>phi[None,:])|((phi[:,None]==phi[None,:])&(idx[:,None]>idx[None,:]))
            assert not np.any(arc&~potential_order)
            keep=idx[~arc.any(axis=1)];checks+=n*n
        elif policy=="frontier":
            order=np.lexsort((idx,phi));survivors=[]
            for a0 in order:
                a=int(a0)
                if survivors:
                    b=np.array(survivors,dtype=np.int64)
                    lb=ss[i][a]-ss[i][b]
                    for j in others:lb=lb+2*(G[i,j][a]-G[i,j][b]).min(axis=1)
                    checks+=len(b)
                    if np.any((lb>0)|((lb==0)&(a>b))):continue
                survivors.append(a)
            keep=np.array(sorted(survivors),dtype=np.int64)
        else:raise ValueError(policy)
        assert len(keep)>0;keeps.append(keep)
    x,y,z=[s[k] for s,k in zip(ss,keeps)]
    ab=G[0,1][np.ix_(keeps[0],keeps[1])]
    ac=G[0,2][np.ix_(keeps[0],keeps[2])]
    bc=G[1,2][np.ix_(keeps[1],keeps[2])]
    cost=x[:,None,None]+y[None,:,None]+z[None,None,:]+2*(ab[:,:,None]+ac[:,None,:]+bc[None,:,:])
    pos=np.unravel_index(int(np.argmin(cost)),cost.shape)
    best=(int(cost[pos]),tuple(int(k[p]) for k,p in zip(keeps,pos)))
    return best,tuple(tuple(int(x) for x in k) for k in keeps),checks

def direct(r,vs):
    e=int(r@r);best=None
    for i,a in enumerate(vs[0]):
        t=r[None,None,:]+a[None,None,:]+vs[1][:,None,:]+vs[2][None,:,:]
        vals=np.sum(t*t,axis=2)-e;j,k=np.unravel_index(int(np.argmin(vals)),vals.shape)
        row=(int(vals[j,k]),(i,int(j),int(k)))
        best=row if best is None else min(best,row)
    return best

def main():
    policies=("eager","anchor","graph","frontier");result={}
    for n in (24,64):
        for mode in MODES:
            checks=[];saved=[];time_rows=[];winner=[]
            for seed in range(10):
                r,vs=generate(mode,n,31400+seed)
                outs=[solve(r,vs,p) for p in policies]
                best=direct(r,vs);assert all(out[0]==best for out in outs)
                assert outs[2][1]==outs[3][1]
                assert all(set(g)<=set(a) for g,a in zip(outs[2][1],outs[1][1]))
                if mode=="duplicate_ties":
                    # Any retained vector with exact duplicate must use smallest index.
                    for V,K in zip(vs,outs[2][1]):
                        for a in K:assert a==next(i for i,b in enumerate(V) if np.array_equal(V[a],b))
                times={p:[] for p in policies}
                for rep in range(3):
                    rot=(seed+rep)%4
                    for p in policies[rot:]+policies[:rot]:
                        t=time.perf_counter_ns();o=solve(r,vs,p);dt=time.perf_counter_ns()-t
                        assert o[0]==best and o[1]==outs[policies.index(p)][1]
                        times[p].append(dt)
                time_rows.append([statistics.median(times[p])/1000 for p in policies])
                saved.append([tuple(len(k) for k in o[1]) for o in outs]);checks.append([o[2] for o in outs])
            result[f"{n}_{mode}"]={"fixtures":len(saved),"candidate_triples":[sum(int(np.prod(row[i])) for row in saved) for i in range(4)],"mean_survivors_by_family":[[round(sum(row[i][f] for row in saved)/len(saved),2) for f in range(3)]for i in range(4)],"certificate_comparisons":[sum(row[i] for row in checks) for i in range(4)],"median_fixture_wall_us":[round(statistics.median(row[i] for row in time_rows),2) for i in range(4)],"matched_fixture_win_count_vs_eager":[sum(row[i]<row[0] for row in time_rows) for i in range(4)]}
    print(json.dumps({"numpy":np.__version__,"dimension":D,"size_modes":[24,64],"fixtures":100,"policies":policies,"groups":result},indent=2))
if __name__=="__main__":main()

```


---

## Source: [mod15-fourteenth-support-floor-equality.md](mod15-fourteenth-support-floor-equality.md)

Source blob: `f3135a3b889b7369cdf55a2eeb049397a1d8bb74`.

# Modulo-15 fourteenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,2,5,7,9,11,12}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the fourteenth of sixteen maximal opposite-free support orbits, complementing the [thirteenth support paper](mod15-thirteenth-support-floor-equality.md). The remaining two maximal support orbits are not settled by this result. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the eighteen integer dual numerator rows U given in the verifier, with K=60, each u·p≥K for all 142 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤84, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,2,7,11.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [14,14,13,13,11,10,8], sum 83;
- each of the four allowed-pure families (11,7,2,1): [15,14,14,13,11,10,8], sum 85.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 85. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤84. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–84 contains **539,599,403** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,7,15,31,62,111].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 81 | 33,665,522 | 423,222,635 |
| 82 | 36,128,526 | 459,351,161 |
| 83 | 38,740,491 | 498,091,652 |
| 84 | 41,507,751 | 539,599,403 |

The primary uses tail congruence derived from 11a+12(t−a)+w = −a+12t+w. Hence a≡w+12t mod 15 with 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all eighteen predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,751 vectors. Separate generating-function dynamic programming computes all 84 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete second execution of the self-contained C++17 verifier extracted from this manuscript and compiled afresh with the generic flags above regenerated its primitive catalog and matched every primary output line byte-for-byte; both logs have SHA-256 0549f6cef4a84fa019a19c74559c512567f9731bfc5027a49814055c16c9989d. This is a replay of the same predecessor algorithm, not a distinct proof. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 84 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=60,M=18,N=142,W=(N+63)/64,CAP=84;
constexpr int R[7]={1,2,5,7,9,11,12};
constexpr int U[M][7]={{4,8,20,28,36,44,48},{8,16,40,26,12,28,36},{12,24,20,24,28,12,24},{12,24,30,24,18,12,24},{16,32,20,22,24,26,12},{16,32,20,32,24,16,12},{19,23,20,28,21,14,18},{20,20,20,20,20,20,20},{22,14,20,19,18,32,24},{26,22,20,32,24,16,12},{28,16,20,16,12,28,36},{28,26,20,16,12,8,36},{32,4,40,44,48,52,24},{34,8,20,28,36,44,18},{36,12,20,12,24,36,12},{40,20,20,10,30,20,30},{44,28,40,8,36,4,48},{52,44,20,4,48,32,24}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  // 11a+12(t-a)+w=-a+12t+w.
  int a=(w+12*t)%15;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=15*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=15){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 2, 5, 7, 9, 11, 12); K=60; N=84
U=((4, 8, 20, 28, 36, 44, 48), (8, 16, 40, 26, 12, 28, 36), (12, 24, 20, 24, 28, 12, 24), (12, 24, 30, 24, 18, 12, 24), (16, 32, 20, 22, 24, 26, 12), (16, 32, 20, 32, 24, 16, 12), (19, 23, 20, 28, 21, 14, 18), (20, 20, 20, 20, 20, 20, 20), (22, 14, 20, 19, 18, 32, 24), (26, 22, 20, 32, 24, 16, 12), (28, 16, 20, 16, 12, 28, 36), (28, 26, 20, 16, 12, 8, 36), (32, 4, 40, 44, 48, 52, 24), (34, 8, 20, 28, 36, 44, 18), (36, 12, 20, 12, 24, 36, 12), (40, 20, 20, 10, 30, 20, 30), (44, 28, 40, 8, 36, 4, 48), (52, 44, 20, 4, 48, 32, 24))
# Verify canonical support numbering under unit multiplication modulo 15.
from itertools import product
units=(1,2,4,7,8,11,13,14)
def canonical(r):
 return min(tuple(sorted(a*x%15 for x in r)) for a in units)
orbits=sorted({canonical(r) for r in product(*[(i,15-i) for i in range(1,8)])})
assert len(orbits)==16 and orbits[13]==R

def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==142
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs==[(14, 14, 13, 13, 11, 10, 8), (15, 14, 14, 13, 11, 10, 8), (15, 14, 14, 13, 11, 10, 8), (15, 14, 14, 13, 11, 10, 8), (15, 14, 14, 13, 11, 10, 8)]
assert max(map(sum,runs))==N+1
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the thirteenth support](mod15-thirteenth-support-floor-equality.md).


---

## Source: [lock-conditioned-dominance.md](lock-conditioned-dominance.md)

Source blob: `de8fe977cf0a27aaffe319e07c6e9f1dac6a9d4c`.

# Lock-conditioned dominance certificates for exact finite correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary finite-signature certificate with independently checked synthetic evidence. Not a novelty or peer-review claim.

## Abstract

Uniform candidate dominance can fail to preserve feasibility when choices are coupled by hard constraints. For an additive linear lock, we prove a remedy: only replace candidates within the same lock signature, then calculate the exact minimum replacement difference over compatible completion signatures. The certificate is exact, preserves lexicographic ties, and can dominate a candidate that would be incomparable under unrestricted completion choices. Across 100 synthetic fixtures, all 300 policy outcomes matched independent exhaustive search; all 9,789 conditioned support minima matched explicit completion-vector evaluation. Conditioned screening reduced exact feasible objective scores relative to both a direct signature join and unrestricted same-signature screening, but no reliable runtime improvement was observed.

## 1. Setting and the feasibility issue

Let r be a fixed residual vector and V₀,V₁,V₂ finite nonempty ordered candidate libraries in a common real Euclidean space. Minimize

```text
E(a₀,a₁,a₂) = ‖r+a₀+a₁+a₂‖²
```

over choices aᵢ∈Vᵢ, subject to the additive lock M(a₀+a₁+a₂)=t for fixed linear map M and target t. Resolve exact objective ties by the lexicographically least index tuple. The lock is a mathematical model for finite constrained search; it does not assert that other nonlinear constraints are equivalent to this lock.

The earlier [anchor-dominance certificate](anchor-dominance-correction-ranking.md) and [uniform-dominance frontier](uniform-dominance-frontier.md) assumed independent choices. A replacement that changes the lock signature could be infeasible and invalidate those deletions under this coupled constraint. Restricting replacements to equal signatures repairs feasibility. Conditioning the support bound on compatible signature pairs also strengthens the certificate.

## 2. Exact replacement difference conditioned on lock signatures

Define s(v)=2r·v+v·v and the signature σ(v)=Mv. For each family Vᵢ define its signature-stratum Vᵢ(σ) = {v∈Vᵢ : Mv=σ}. Empty strata are omitted.

For candidate a and proposed retained anchor b in the same family i, require σ(a)=σ(b)=σ. Write δ=a−b, and denote the two other families by j,k. Let

```text
Cᵢ(σ) = {(p,q) : Vⱼ(p), Vₖ(q) nonempty and p+q=t−σ}.
```

If Cᵢ(σ) is empty, no candidate in that stratum can be part of a feasible tuple. Otherwise define

```text
Lᵢ(a,b) =
    s(a)−s(b)
    + 2 min_{(p,q)∈Cᵢ(σ)}
          ( min_{u∈Vⱼ(p)} δ·u + min_{v∈Vₖ(q)} δ·v ).
```

**Proposition.** Lᵢ(a,b) is the exact minimum of the difference between the tuple using a and the tuple using b, over all feasible completions of a. Replacing a by b remains feasible. Therefore a can be safely deleted if Lᵢ(a,b)>0, or if Lᵢ(a,b)=0 and b's index is smaller. If anchors remain retained, all these deletions can be applied simultaneously against bounds from original candidate libraries.

**Proof.** The equal-signature hypothesis implies M(a−b)=0, so every feasible completion using a remains feasible using b and conversely. For fixed u,v the exact squared-error change is s(a)−s(b)+2δ·(u+v), by expanding the squares. The feasible completion set is the disjoint union, over Cᵢ(σ), of products Vⱼ(p)×Vₖ(q). Within each product the minimum of δ·u+δ·v separates into the sum of two per-stratum minima, because there is no remaining coupling inside that signature pair. Taking the minimum over the finite nonempty compatible signature pairs proves exactness. A positive minimum makes every feasible replacement strictly better; a zero minimum guarantees no energy increase and makes any equality lexicographically better when b's index is earlier. Thus no deleted candidate can occur in the lexicographically least minimizing feasible tuple. This proof applies to original libraries, so simultaneous deletion does not invalidate it. □

For comparison, the unrestricted same-signature bound uses a minimum over all individually feasible candidates of each other family, independently. This is weakly smaller because it minimizes over a superset of actual compatible completions. Conditioning can strictly strengthen the bound even when every candidate has some feasible completion, because the relevant completion set depends on the replaced candidate's signature.

## 3. Exact finite signature join and synthetic verification

The finite signature join computes groups and enumerates signature triples whose vector sum equals t. It does not score infeasible candidate combinations. The three policies are:

1. **Join:** rank every feasible tuple in matching signature groups.
2. **Global:** within each feasible signature stratum choose a retained earliest minimum-single-score anchor. Check unrestricted support over each other family's individually feasible candidates.
3. **Conditioned:** same anchors, but use the exact compatible signature-pair support minimum.

All use exact integer Gram scores for the same additive objective and return lexicographically least indices. Signature tuples are exact integer arrays. Test coordinates have absolute magnitude at most 6, dimension 24, lock matrix entries bounded by 1 and one or two lock rows, so signed 64-bit arithmetic is safe throughout.

The fixture bank has sizes 24 and 64 per family, five regimes, ten fixed seeds each. A random linear regime uses two lock rows involving sums/differences of coordinates, not just coordinate selectors. Other regimes are sparse, duplicate ties, deliberately structured conditioned, and infeasible. In the structured regime a family uses signatures +1 and −1, the other families use {0,+1} and {0,−1}, and the one-row lock target is zero. Thus the two signatures in the first family constrain the other families to different strata. A sign-aligned nuisance term is dominated inside each relevant completion group but can look favorable against incompatible groups. Every candidate in this bank participates in some feasible tuple, so merely removing isolated candidates cannot reproduce the conditioned certificate.

The reference checks all **13,798,400 full-product tuple feasibility conditions** across 100 fixtures, including 1,602,739 feasible tuples using direct squared-residual energy. All 300 policy/fixture outcomes match exact objective and index tuple or infeasibility. Twenty deliberately infeasible fixtures return no feasible tuple under all policies. A separate reference builds actual vector completion sums u+v satisfying the lock for every candidate signature and checks the exact conditioned support minimum directly against the grouped minima. All **9,789** certificate checks match; unrestricted support lower bounds also respect the ordering in this independent check.

| Size / regime | Feasible join scores | Global anchor | Conditioned anchor |
|---|---:|---:|---:|
| 24 random linear | 349 | 349 | 326 |
| 24 sparse | 41,087 | 28,204 | 25,528 |
| 24 conditioned | 34,560 | 240 | 20 |
| 24 duplicate ties | 2,496 | 37 | 37 |
| 24 infeasible | 0 | 0 | 0 |
| 64 random linear | 6,376 | 6,376 | 6,226 |
| 64 sparse | 823,919 | 737,185 | 687,629 |
| 64 conditioned | 655,360 | 640 | 20 |
| 64 duplicate ties | 38,592 | 1,961 | 1,245 |
| 64 infeasible | 0 | 0 | 0 |
| **Total** | **1,602,739** | **774,992** | **721,031** |

The structured 64-candidate bank retains two candidates per family and two feasible signature triples per fixture, hence 20 exact scores over ten fixtures. Global leaves 64 candidates in the first family, yielding 640 scores; condition-specific support therefore matters even without isolated candidates. For overall workload, conditioned screening adds 37,649 candidate-compatible-signature-pair evaluations compared with 9,789 global candidate-aggregate bound evaluations (not identical computational operations). These counts are not equivalent to complete dot-product or runtime counts.

## 4. Measured costs and negative runtime result

One x86-64 development-host run used NumPy 2.3.5 with OPENBLAS_NUM_THREADS=1 and OMP_NUM_THREADS=1. Three timed repeats per policy per matched fixture, rotating policy order across seeds/repeats, include computing signatures, join, single scores, Gram matrices, prescreening, and exact finalist ranking. Independent reference generation and replay are excluded from timed region. Table values are medians of fixture-level timing medians, in microseconds.

| Size / regime | Join | Global | Conditioned |
|---|---:|---:|---:|
| 24 random linear | 2,101.44 | 4,020.22 | 4,600.67 |
| 24 sparse | 598.25 | 984.44 | 1,178.41 |
| 24 conditioned | 239.39 | 367.42 | 394.29 |
| 24 duplicate ties | 409.30 | 698.86 | 728.54 |
| 24 infeasible | 354.92 | 327.81 | 339.85 |
| 64 random linear | 17,586.10 | 23,953.53 | 39,206.19 |
| 64 sparse | 3,568.28 | 5,413.11 | 6,858.52 |
| 64 conditioned | 947.28 | 1,033.92 | 985.61 |
| 64 duplicate ties | 1,878.82 | 3,107.44 | 3,606.94 |
| 64 infeasible | 614.93 | 569.09 | 602.91 |

Every nonempty feasible-bank median favors the direct join. Even in the most favorable large designed bank, conditioned screening is slower by bank median and wins only four of ten matched fixture medians. The infeasible branches all execute identical join-only operations, so apparent differences are noise. An earlier host run had a small apparent win on the large designed bank that did not persist in this replay. No reliable speed improvement is claimed. Direct signature join is the defensible default for these implementations and tested sizes. Potential future comparisons include cached per-stratum support projections and more expensive exact downstream objectives, without claiming their benefits now.

## 5. Scope and reproducibility

This elementary separation of a finite compatible completion set into signature products addresses the feasibility issue for one specified additive lock. It does not address other coupled inequalities, nonlinear cancellation or tensor-factor realizability, and it does not certify any live Omega or model-training improvement. Extra feasibility conditions must be shown to survive the replacement and remain exactly represented by the completion sets. The signature map need not be injective; equality is sufficient for replacement under the stated linear lock.

Companion `verify.py` SHA-256 `6c3b8b377939cffeaac2e33688404aca53354d039dc0f447b4eb25f628e0c90c`. Recorded output `results.json` SHA-256 `12359b924c85cc208ce6448ae2dec11765431477befca03e156b883d8521ad5f`; timings may vary. Reproduce with Python 3 and NumPy: `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

## Appendix: complete verifier

```python
#!/usr/bin/env python3
"""Exact lock-conditioned uniform dominance with finite signature join."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=24
MODES=("random_linear","sparse","conditioned","duplicate_ties","infeasible")

def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-4,5,size=D,dtype=np.int64)
    M=np.zeros((2,D),dtype=np.int64);M[0,0]=1;M[1,1]=1
    target=np.zeros(2,dtype=np.int64)
    if mode=="random_linear":
        M[0,3]=1;M[1,4]=-1
        V=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="sparse":
        V=[rng.integers(-6,7,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.20) for _ in range(3)]
    elif mode=="conditioned":
        r=np.zeros(D,dtype=np.int64);M=M[:1];target=target[:1]
        V=[]
        for i in range(3):
            a=np.zeros((n,D),dtype=np.int64)
            for k in range(n):
                bit=k%2
                if i==0:
                    a[k,0]=1 if bit==0 else -1
                    a[k,2]=(1 if bit==0 else -1)*(0 if k<2 else int(rng.integers(1,4)))
                elif i==1:
                    a[k,0]=bit
                    a[k,2]=6 if bit==0 else -6
                    a[k,8:16]=rng.integers(-1,2,size=8)
                else:
                    a[k,0]=-bit
                    a[k,2]=6 if bit==1 else -6
                    a[k,16:24]=rng.integers(-1,2,size=8)
            V.append(a[rng.permutation(n)])
    elif mode=="duplicate_ties":
        V=[]
        for _ in range(3):
            a=rng.integers(-3,4,size=(n//4,D),dtype=np.int64)
            a[:1,:2]=0
            b=np.repeat(a,4,axis=0);V.append(b[rng.permutation(n)])
    elif mode=="infeasible":
        V=[rng.integers(1,5,size=(n,D),dtype=np.int64) for _ in range(3)]
    else:raise ValueError(mode)
    assert np.max(np.abs(M))<=1 and np.max(np.abs(target))<=1 and max(np.max(np.abs(v)) for v in [r,*V])<=6
    return r,V,M,target

def plus(a,b):return tuple(x+y for x,y in zip(a,b))
def minus(a,b):return tuple(x-y for x,y in zip(a,b))
def groups(sig):
    out={}
    for i,x in enumerate(sig):out.setdefault(tuple(map(int,x)),[]).append(i)
    return {s:np.array(ind,dtype=np.int64) for s,ind in out.items()}

def solve(r,V,M,target,policy):
    t=tuple(map(int,target));tags=[v@M.T for v in V];gr=[groups(s) for s in tags]
    matching=[]
    for a,b in itertools.product(gr[0],gr[1]):
        c=minus(t,plus(a,b))
        if c in gr[2]:matching.append((a,b,c))
    if not matching:return None,[0,0,0],0,0,0
    prior=[set(x[i] for x in matching) for i in range(3)]
    valid=[np.sort(np.concatenate([gr[i][s] for s in prior[i]])) for i in range(3)]
    scores=[2*(v@r)+np.sum(v*v,axis=1) for v in V]
    G={}
    for i,j in itertools.combinations(range(3),2):G[i,j]=V[i]@V[j].T;G[j,i]=G[i,j].T
    keeps=[dict() for _ in range(3)];comparisons=0;signature_pair_checks=0
    for i in range(3):
        other=[j for j in range(3) if j!=i]
        for sigma in sorted(prior[i]):
            q=gr[i][sigma]
            if policy=="join":keep=q
            else:
                a=int(q[np.argmin(scores[i][q])]) # q sorted: exact tie picks early index
                ds=scores[i][q]-scores[i][a]
                diffs=[G[i,j][q]-G[i,j][a] for j in other]
                if policy=="global":
                    lo=ds+2*sum(w[:,valid[j]].min(axis=1) for j,w in zip(other,diffs))
                    signature_pair_checks+=len(q)
                elif policy=="conditional":
                    compat=[(x[other[0]],x[other[1]]) for x in matching if x[i]==sigma]
                    # Full-support minimum over the compatible pair of signature strata;
                    # each pair's inner support separates, then min across pairs.
                    full=[]
                    for j,w in zip(other,diffs):
                        ss={x[other.index(j)] for x in compat}
                        full.append({s:w[:,gr[j][s]].min(axis=1) for s in ss})
                    lo=ds+2*np.minimum.reduce([full[0][s]+full[1][u] for s,u in compat])
                    signature_pair_checks+=len(q)*len(compat)
                else:raise ValueError(policy)
                drop=(lo>0)|((lo==0)&(q>a));assert not np.any(drop[q==a])
                keep=q[~drop];comparisons+=len(q)
            keeps[i][sigma]=keep
    best=None;triples=0
    for a,b,c in matching:
        q,p,w=keeps[0][a],keeps[1][b],keeps[2][c]
        x,y,z=scores[0][q],scores[1][p],scores[2][w]
        ab=G[0,1][np.ix_(q,p)];ac=G[0,2][np.ix_(q,w)];bc=G[1,2][np.ix_(p,w)]
        cost=x[:,None,None]+y[None,:,None]+z[None,None,:]+2*(ab[:,:,None]+ac[:,None,:]+bc[None,:,:])
        pos=np.unravel_index(int(np.argmin(cost)),cost.shape)
        rec=(int(cost[pos]),(int(q[pos[0]]),int(p[pos[1]]),int(w[pos[2]])))
        triples+=cost.size;best=rec if best is None else min(best,rec)
    return best,[sum(map(len,k.values())) for k in keeps],triples,comparisons,signature_pair_checks

def reference(r,V,M,target):
    sig=[v@M.T for v in V];e=int(r@r);best=None;n=0
    for i,a in enumerate(V[0]):
        slack=sig[0][i,None,None,:]+sig[1][:,None,:]+sig[2][None,:,:]
        feasible=np.all(slack==target,axis=-1);n+=int(feasible.sum())
        if not feasible.any():continue
        t=r[None,None,:]+a[None,None,:]+V[1][:,None,:]+V[2][None,:,:]
        vals=np.sum(t*t,axis=2)-e
        vals=np.where(feasible,vals,np.iinfo(np.int64).max)
        j,k=np.unravel_index(int(np.argmin(vals)),vals.shape)
        rec=(int(vals[j,k]),(i,int(j),int(k)))
        best=rec if best is None else min(best,rec)
    return best,n


def independent_certificates(r,V,M,target):
    # For each candidate vs its own-signature anchor, construct actual compatible
    # completion vectors u+v independently of the grouped support formula.
    tags=[v@M.T for v in V]
    count=0
    for i in range(3):
        j,k=[h for h in range(3) if h!=i]
        U,W=V[j],V[k]
        h=tags[j][:,None,:]+tags[k][None,:,:]
        pair_sums=U[:,None,:]+W[None,:,:]
        ss=2*(V[i]@r)+np.sum(V[i]*V[i],axis=1)
        for sigma,q in groups(tags[i]).items():
            bound=target-np.array(sigma,dtype=np.int64)
            mask=np.all(h==bound,axis=-1)
            if not mask.any():continue
            anchor=int(q[np.argmin(ss[q])]);d=V[i][q]-V[i][anchor]
            actual=(d@pair_sums[mask].T).min(axis=1)
            possible=[]
            for st,J in groups(tags[j]).items():
                req=tuple(map(int,bound-np.array(st,dtype=np.int64)))
                K=groups(tags[k]).get(req)
                if K is not None:possible.append((d@U[J].T).min(axis=1)+(d@W[K].T).min(axis=1))
            sep=np.minimum.reduce(possible)
            assert np.array_equal(actual,sep)
            uncon=(d@U.T).min(axis=1)+(d@W.T).min(axis=1)
            assert np.all(uncon<=actual)
            count+=len(q)
    return count

def main():
    policies=("join","global","conditional");out={}
    for n in (24,64):
        for mode in MODES:
            time_rows=[];results=[];none=0;certs=0
            for seed in range(10):
                args=generate(mode,n,31500+seed)
                best,count=reference(*args);none+=best is None;certs+=independent_certificates(*args)
                obs=[solve(*args,p) for p in policies]
                assert all(x[0]==best for x in obs) and obs[0][2]==count
                assert obs[0][2]>=obs[1][2]>=obs[2][2]
                assert all(a>=b>=c for a,b,c in zip(obs[0][1],obs[1][1],obs[2][1]))
                times={p:[] for p in policies}
                for rep in range(3):
                    rot=(seed+rep)%3
                    for p in policies[rot:]+policies[:rot]:
                        start=time.perf_counter_ns();o=solve(*args,p);dt=time.perf_counter_ns()-start
                        assert o==obs[policies.index(p)]
                        times[p].append(dt)
                results.append(obs);time_rows.append([statistics.median(times[p])/1000 for p in policies])
            out[f"{n}_{mode}"]={"fixtures":len(results),"infeasible":none,"independent_certificates":certs,"feasible_triples_scored":[sum(y[i][2] for y in results) for i in range(3)],"mean_candidate_survivors_by_family":[[round(sum(y[i][1][j] for y in results)/len(results),2) for j in range(3)]for i in range(3)],"anchor_comparisons":[sum(y[i][3] for y in results) for i in range(3)],"signature_pair_checks":[sum(y[i][4] for y in results) for i in range(3)],"median_fixture_wall_us":[round(statistics.median(row[i] for row in time_rows),2) for i in range(3)],"matched_fixture_win_count_vs_join":[sum(row[i]<row[0] for row in time_rows) for i in range(3)]}
    print(json.dumps({"numpy":np.__version__,"dimension":D,"sizes":[24,64],"fixtures":100,"policies":policies,"groups":out},indent=2))
if __name__=="__main__":main()

```


---

## Source: [mod15-fifteenth-support-floor-equality.md](mod15-fifteenth-support-floor-equality.md)

Source blob: `81010544f054826c359a36abb88271c2a5cc3b96`.

# Modulo-15 fifteenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,3,4,5,6,7,13}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the fifteenth of sixteen maximal opposite-free support orbits, complementing the [fourteenth support paper](mod15-fourteenth-support-floor-equality.md). The remaining one maximal support orbit is not settled by this result. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the nineteen integer dual numerator rows U given in the verifier, with K=900, each u·p≥K for all 144 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤87, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,4,7,13.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [13,13,12,12,12,12,11], sum 85;
- each of the four allowed-pure families (13,7,4,1): [15,13,13,12,12,12,11], sum 88.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 88. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤87. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–87 contains **682,392,154** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,8,14,28,65,114].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 84 | 41,510,136 | 539,600,215 |
| 85 | 44,437,569 | 584,037,784 |
| 86 | 47,535,249 | 631,573,033 |
| 87 | 50,819,121 | 682,392,154 |

The primary uses tail congruence derived from 7a+13(t−a)+w = −6a+13t+w. If w+13t is not divisible by 3 no tail exists; otherwise 2a≡(w+13t)/3 mod 5 gives a≡3((w+13t)/3) mod 5 with 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all nineteen predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,737 vectors. Separate generating-function dynamic programming computes all 87 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A complete second execution of the self-contained C++17 verifier extracted from this manuscript and compiled afresh with the generic flags above regenerated its primitive catalog and matched every primary output line byte-for-byte; both logs have SHA-256 0c5a6c5e50d6676b15d8b8ad9949e724f80fe87bcaad7e901dbc635c75cab33b. This is a replay of the same predecessor algorithm, not a distinct proof. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 87 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=900,M=19,N=144,W=(N+63)/64,CAP=87;
constexpr int R[7]={1,3,4,5,6,7,13};
constexpr int U[M][7]={{60,180,240,300,360,420,780},{180,540,270,450,180,360,540},{180,540,420,300,180,360,540},{240,720,60,300,540,780,420},{270,360,180,450,270,540,360},{280,540,220,500,180,460,340},{285,180,240,300,360,420,330},{300,180,300,420,360,300,300},{300,300,300,300,300,300,300},{300,540,300,420,180,300,300},{330,540,420,300,180,285,240},{348,324,492,300,288,276,204},{360,180,540,300,360,420,180},{360,180,540,450,360,270,180},{420,360,780,300,720,240,60},{460,180,340,500,360,220,280},{480,540,120,600,180,660,390},{660,180,390,600,360,120,480},{780,540,420,300,180,60,240}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  // 7a+13(t-a)+w=-6a+13t+w. Require divisibility by 3, then invert 2 mod 5.
  if((w+13*t)%3)return;
  int a=(3*((w+13*t)/3))%5;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=5*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=5){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 3, 4, 5, 6, 7, 13); K=900; N=87
U=((60, 180, 240, 300, 360, 420, 780), (180, 540, 270, 450, 180, 360, 540), (180, 540, 420, 300, 180, 360, 540), (240, 720, 60, 300, 540, 780, 420), (270, 360, 180, 450, 270, 540, 360), (280, 540, 220, 500, 180, 460, 340), (285, 180, 240, 300, 360, 420, 330), (300, 180, 300, 420, 360, 300, 300), (300, 300, 300, 300, 300, 300, 300), (300, 540, 300, 420, 180, 300, 300), (330, 540, 420, 300, 180, 285, 240), (348, 324, 492, 300, 288, 276, 204), (360, 180, 540, 300, 360, 420, 180), (360, 180, 540, 450, 360, 270, 180), (420, 360, 780, 300, 720, 240, 60), (460, 180, 340, 500, 360, 220, 280), (480, 540, 120, 600, 180, 660, 390), (660, 180, 390, 600, 360, 120, 480), (780, 540, 420, 300, 180, 60, 240))
# Verify canonical support numbering under unit multiplication modulo 15.
from itertools import product
units=(1,2,4,7,8,11,13,14)
def canonical(r):
 return min(tuple(sorted(a*x%15 for x in r)) for a in units)
orbits=sorted({canonical(r) for r in product(*[(i,15-i) for i in range(1,8)])})
assert len(orbits)==16 and orbits[14]==R

def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==144
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs==[(13, 13, 12, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11), (15, 13, 13, 12, 12, 12, 11)]
assert max(map(sum,runs))==N+1
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the fourteenth support](mod15-fourteenth-support-floor-equality.md).


---

## Source: [integer-block-projection.md](integer-block-projection.md)

Source blob: `d32c86129b5dbb5e97bb0e40b1fb2efc11257ef1`.

# Exact block-sum lattice bounds for finite locked correction ranking

**Group 13 — working paper, 24 December 2026.** Elementary integer balancing certificate and synthetic verification. No novelty or peer-review claim.

## Abstract

For an integer vector, a block sum determines an attainable sharp lower bound on block squared norm that can exceed rounded real Cauchy–Schwarz. Disjoint block sums therefore yield a hierarchy of exact lower bounds on additive correction energy. We verify the blockwise minima independently, check every lower bound on more than three million feasible synthetic locked tuples, and compare exact candidate scoring against exhaustive controls. The sharper integer certificate reduces intermediate projection work but does not change final 2-coordinate-block survivors under a fixed incumbent. In a pair-opposed fixture bank the chosen projections are entirely blind to the residual. Both screened implementations were slower than direct eager Gram ranking on every matched fixture in our experiment.

## 1. Exact integer block minimum

Let x₁,…,x_b∈ℤ have prescribed sum S∈ℤ, with positive block length b. Write the unique Euclidean division S=bq+m, q∈ℤ, 0≤m<b.

**Proposition 1.** The exact minimum of Σxᵢ² over all such integer vectors is

```text
F_b(S) = bq² + (2q+1)m.
```

It is attained by b−m coordinates equal to q and m coordinates equal to q+1.

**Proof.** Whenever two coordinates differ by at least two, say x≥y+2, replace them by x−1 and y+1. This preserves the sum and changes the squared-norm contribution by (x−1)²+(y+1)²−x²−y²=−2(x−y−1)<0. Since the energy is a nonnegative integer, repeated exchanges terminate at a vector whose coordinates differ by at most one. The prescribed sum then forces exactly the balanced multiset described above. Its squared norm is (b−m)q²+m(q+1)²=bq²+(2q+1)m. Hence this is the global minimum and an explicit integer vector attains it. □

Cauchy–Schwarz over the reals gives Σxᵢ²≥S²/b, and for integer squared norm this yields ceil(S²/b). The difference between the sharp integer bound and this rounded bound is exactly

```text
F_b(S) − ceil(S²/b) = m − ceil(m²/b)
                  = floor(m(b−m)/b) ≥ 0.
```

In particular for b=2 the difference is always zero. This identity is valid for negative S as well, using Euclidean quotient and nonnegative remainder.

## 2. Projection hierarchy and strict pruning

For disjoint blocks H partitioning the coordinate index set, let S_H(z)=Σ_{i∈H}zᵢ. For integer residual z,

```text
||z||² ≥ Σ_H F_|H|(S_H(z)).
```

The sum of block minima is the best possible bound given only these block sums: each independent block can attain its balanced integer minimum. Additional constraints may rule out that residual but cannot invalidate the bound. Refining a partition by splitting blocks weakly increases the bound, since the finer sums constrain a subset of the coarser block-sum fiber. At singleton blocks the bound is exactly the squared norm.

Consider finite additive correction candidates z=r+a+b+c with fixed r, and optionally an additive lock such as a specified sum of the correction coordinates. Block sums of z can be computed from projected candidate vectors before fully scoring the residual. Precompute a fixed exact incumbent energy E, and screen only lock-feasible candidates whose projection lower bound is strictly greater than E. Equality is retained for lexicographic tie handling. Then score all survivors exactly and compare with the exact incumbent. Every screened tuple is strictly worse than a feasible incumbent, so exhaustive optimal energy and the least-index minimizing tuple are preserved.

This certificate does not substitute projection for exact finalist evaluation. It also does not certify feasibility directly beyond the separate lock check.

## 3. Controls and synthetic verification

The test uses three ordered families of integer vectors of dimension 32, 24 or 64 candidates per family, and the additive lock Σ_{i=1}^8(a_i+b_i+c_i)=0. A join on the integer lock signature enumerates feasible triples. The two screens begin with the same exact seed: among feasible tuples choose minimum sum of independent single-correction changes, lexicographically earliest at ties. The fixed incumbent is that seed's exact squared energy. Exclude it from screening so it is not counted twice. Use block sizes 8, then 4, then 2; score all final survivors exactly. The eager control uses the same full Gram candidate identities without projection. Candidate and residual input absolute magnitudes are bounded by five; all intermediate values on dimension 32 fit signed 64-bit integers.

The five constructed regimes are dense, block-aligned (constant vectors within each length-8 block), pair-opposed (adjacent pairs x,−x), sparse unit, and mixed block-plus-pair components. There are eight fixed seeds per size/regime: 80 fixtures.

An independent reference computes full correction and residual vectors directly, checks the lock for **11,038,720** tuples and evaluates **3,077,817** feasible squared residuals. It verifies rounded Cauchy ≤ balanced bound ≤ true energy on every feasible residual at every level, tests monotonicity of balanced refinements and exactness at singleton blocks, and checks all **240** policy-instance minimizing score/index outputs. A separate finite dynamic program enumerates bounded entries −8,…,8 for b=1,2,4,8. All 244 attainable block-size/sum minima equal the formula; the range is sufficient for the balanced minimizers under these bounded entries. The mathematical proof covers unbounded integer vectors.

| Size / regime | Eager exact scores | Rounded Cauchy screen | Integer balanced screen |
|---|---:|---:|---:|
| 24 dense | 2,709 | 2,411 | 2,411 |
| 24 block-aligned | 7,676 | 2,291 | 2,291 |
| 24 pair-opposed | 110,592 | 110,592 | 110,592 |
| 24 sparse unit | 21,296 | 7,193 | 7,193 |
| 24 mixed | 12,247 | 7,855 | 7,855 |
| 64 dense | 53,416 | 41,440 | 41,440 |
| 64 block-aligned | 145,024 | 39,854 | 39,854 |
| 64 pair-opposed | 2,097,152 | 2,097,152 | 2,097,152 |
| 64 sparse unit | 403,576 | 124,575 | 124,575 |
| 64 mixed | 224,129 | 136,613 | 136,613 |
| **Total** | **3,077,817** | **2,569,976** | **2,569,976** |

Both screens save 507,841 final exact scores (16.50% of feasible tuples), counting the common seed in each fixture. Equality at final block size 2 explains their identical final survivor counts: with a fixed incumbent, monotonic finer integer bounds imply no candidate discarded earlier can evade that final integer bound, which equals rounded Cauchy there. The sharper bounds act earlier. Excluding seeds, aggregate survivors after the three levels are:

| Metric | Rounded Cauchy | Integer balanced |
|---|---:|---:|
| After size-8 blocks | 2,886,100 | 2,876,159 |
| After size-4 blocks | 2,808,078 | 2,773,734 |
| After size-2 blocks | 2,569,896 | 2,569,896 |
| Total evaluated block-sum bound entries | 80,328,996 | 79,699,964 |

The integer screen reduces intermediate block evaluations by 629,032 (0.78%) but not exact scores at the final level. Pair-opposed vectors are an explicit adversarial regime for the chosen fixed blocks: all even-aligned block sums are zero, the lock is automatically satisfied and no tuple is pruned. Block-aligned residuals, conversely, are fully visible at the coarse blocks. This is a bounded structural explanation of projection suitability, not a universal rule about other bases.

## 4. Measured runtime and negative result

A single x86-64 development-host run uses NumPy 2.3.5 with OPENBLAS_NUM_THREADS=1, OMP_NUM_THREADS=1. Each policy is timed three times per same frozen fixture, rotating execution order by seed and repeat. Timed operations include signature join, single and Gram scores, projected summaries, all pruning and exact finalist ranking; independent direct reference is excluded. Values are medians of fixture-level timing medians in microseconds.

| Size / regime | Eager | Rounded Cauchy | Integer balanced |
|---|---:|---:|---:|
| 24 dense | 439.58 | 786.39 | 879.52 |
| 24 block-aligned | 757.79 | 1,132.42 | 1,206.05 |
| 24 pair-opposed | 7,775.25 | 16,401.58 | 20,027.29 |
| 24 sparse unit | 1,546.69 | 2,718.72 | 3,070.18 |
| 24 mixed | 980.00 | 1,649.36 | 1,830.74 |
| 64 dense | 5,082.00 | 9,021.95 | 11,783.08 |
| 64 block-aligned | 11,494.58 | 15,236.42 | 17,185.17 |
| 64 pair-opposed | 146,540.44 | 302,490.24 | 364,074.30 |
| 64 sparse unit | 29,524.91 | 50,412.98 | 58,664.06 |
| 64 mixed | 17,151.71 | 26,396.46 | 30,045.32 |

Both projection implementations lose to eager on every matched fixture median. Exact-score count savings do not offset projection and filtering overhead for this cheap objective and representation. Direct Gram ranking is the supported default for this fixture bank. Selective projection under expensive downstream scoring, appropriately chosen structure, or a different implementation remains a hypothesis. The results do not support a generalized runtime improvement, model-training gain, or optimizer change.

## 5. Scope and reproduction

The exact lattice minimum is an elementary exchange argument. It applies to integer additive residuals, with any additional feasibility constraints handled separately. It neither certifies tensor factor realizability nor modifies a live optimizer. See earlier [lock-conditioned dominance](lock-conditioned-dominance.md) for a different additive-lock certificate. This study instead screens feasible combinations by block sums, without deleting individual candidate vectors.

Companion `verify.py` SHA-256 `d2049b09172e47da205949de230b509e8bd14aec1bdacb034dd33bb0a625a808`. Recorded output `results.json` SHA-256 `690810362eab8dcbd0453dab80bba973ef28574542c646ff8ab316cb8813f744`; timing can vary. Reproduce using Python 3 and NumPy with `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 verify.py`.

## Appendix: complete verifier

```python
#!/usr/bin/env python3
"""Exact integer block-sum projection hierarchy for finite locked ranking."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32; LEVELS=(8,4,2)
MODES=("dense","block_aligned","pair_opposed","sparse_unit","mixed")
def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-3,4,size=D,dtype=np.int64)
    if mode=="dense":
        vs=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="block_aligned":
        r=np.repeat(rng.integers(-3,4,size=D//8,dtype=np.int64),8)
        vs=[np.repeat(rng.integers(-5,6,size=(n,D//8),dtype=np.int64),8,axis=1) for _ in range(3)]
    elif mode=="pair_opposed":
        q=rng.integers(-3,4,size=D//2,dtype=np.int64);r=np.stack((q,-q),axis=1).ravel()
        vs=[]
        for _ in range(3):
            q=rng.integers(-5,6,size=(n,D//2),dtype=np.int64)
            vs.append(np.stack((q,-q),axis=2).reshape(n,D))
    elif mode=="sparse_unit":
        r=rng.integers(-1,2,size=D,dtype=np.int64)
        vs=[rng.integers(-1,2,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.3) for _ in range(3)]
    elif mode=="mixed":
        vs=[]
        for _ in range(3):
            q=np.repeat(rng.integers(-3,4,size=(n,D//8),dtype=np.int64),8,axis=1)
            z=rng.integers(-2,3,size=(n,D//2),dtype=np.int64)
            vs.append(q+np.stack((z,-z),axis=2).reshape(n,D))
    else:raise ValueError(mode)
    assert max(np.max(np.abs(v)) for v in [r,*vs])<=5
    return r,vs
def lock_groups(a):
    out={}
    for i,x in enumerate(a[:,:8].sum(axis=1)):out.setdefault(int(x),[]).append(i)
    return out
def feasible(vs):
    a,b,c=map(lock_groups,vs)
    out=[(i,j,k) for sa,A in a.items() for sb,B in b.items() for i in A for j in B for k in c.get(-sa-sb,[])]
    if not out:return np.empty((0,3),dtype=np.int64)
    # lex order retained across filtering, irrespective of dictionary order.
    x=np.array(out,dtype=np.int64);return x[np.lexsort((x[:,2],x[:,1],x[:,0]))]
def blocksum(x,b):return x.reshape(*x.shape[:-1],D//b,b).sum(axis=-1)
def summaries(r,vs,ids,b):
    R=blocksum(r,b);Q=[blocksum(v,b) for v in vs]
    return R+sum(Q[i][ids[:,i]] for i in range(3))
def lower(S,b,integer):
    if integer:
        q,m=np.divmod(S,b)
        return np.sum(b*q*q+(2*q+1)*m,axis=-1)
    return np.sum((S*S+b-1)//b,axis=-1)
def lex_best(vals,ids):
    pos=int(np.argmin(vals));return int(vals[pos]),tuple(int(x) for x in ids[pos])
def solve(r,vs,policy):
    ids=feasible(vs);n=len(ids)
    if not n:return None,0,[],0
    s=[2*(v@r)+np.sum(v*v,axis=1) for v in vs];E=int(r@r)
    G={(i,j):vs[i]@vs[j].T for i,j in itertools.combinations(range(3),2)}
    def score(js):
        return E+sum(s[i][js[:,i]] for i in range(3))+2*sum(G[i,j][js[:,i],js[:,j]] for i,j in G)
    if policy=="eager":return lex_best(score(ids),ids),n,[],0
    # Same exact seed for both projection screens: least independent sum, lex tie.
    seedpos=int(np.argmin(sum(s[i][ids[:,i]] for i in range(3))))
    seed=ids[seedpos:seedpos+1]
    incumbent=int(score(seed)[0])
    # Do not count seed twice in final objective scoring.
    ids=np.delete(ids,seedpos,axis=0);counts=[];projwork=0
    for b in LEVELS:
        S=summaries(r,vs,ids,b);lb=lower(S,b,policy=="balanced")
        projwork+=int(S.size);ids=ids[lb<=incumbent];counts.append(len(ids))
    if len(ids):best=min((incumbent,tuple(map(int,seed[0]))),lex_best(score(ids),ids))
    else:best=(incumbent,tuple(map(int,seed[0])))
    return best,len(ids)+1,counts,projwork

def direct(r,vs):
    # Check *all* tuple locks independently via direct residual vectors.
    best=None;count=0;prev=None
    W=vs[1][:,None,:]+vs[2][None,:,:]
    for i,a in enumerate(vs[0]):
        corr=a[None,None,:]+W;mask=corr[:,:,:8].sum(axis=2)==0
        if not mask.any():continue
        residual=(r[None,None,:]+corr)[mask]
        val=np.sum(residual*residual,axis=1);choices=np.argwhere(mask)
        j,k=choices[int(np.argmin(val))];rec=(int(val.min()),(i,int(j),int(k)))
        best=rec if best is None else min(best,rec);count+=len(val)
        p=None
        for b in LEVELS:
            S=blocksum(residual,b);cr=lower(S,b,False);bal=lower(S,b,True)
            assert np.all(cr<=bal) and np.all(bal<=val)
            if p is not None:assert np.all(p<=bal)
            p=bal
        assert np.array_equal(lower(blocksum(residual,1),1,True),val)
    return best,count
def theorem_check():
    # Independent finite dynamic program over bounded integer vectors, no formula.
    count=0
    for b in (1,2,4,8):
        dp={0:0}
        for _ in range(b):
            nxt={}
            for s,e in dp.items():
                for x in range(-8,9):
                    q=s+x;v=e+x*x
                    if q not in nxt or v<nxt[q]:nxt[q]=v
            dp=nxt
        for S,v in dp.items():
            q,m=divmod(S,b);assert v==b*q*q+(2*q+1)*m;count+=1
    return count
def main():
    pol=("eager","cauchy","balanced");out={}
    for n in (24,64):
        for mode in MODES:
            obs=[];timing=[];none=0
            for seed in range(8):
                args=generate(mode,n,31600+seed)
                best,count=direct(*args);none+=best is None
                x=[solve(*args,p) for p in pol]
                assert all(y[0]==best for y in x) and x[0][1]==count
                assert x[0][1]>=x[1][1]>=x[2][1]
                if count:assert all(a>=b for a,b in zip(x[1][2],x[2][2]))
                times={p:[] for p in pol}
                for rep in range(3):
                    rot=(seed+rep)%3
                    for p in pol[rot:]+pol[:rot]:
                        t=time.perf_counter_ns();o=solve(*args,p);dt=time.perf_counter_ns()-t
                        assert o==x[pol.index(p)];times[p].append(dt)
                obs.append(x);timing.append([statistics.median(times[p])/1000 for p in pol])
            out[f"{n}_{mode}"]={"fixtures":len(obs),"infeasible":none,"exact_scores":[sum(x[i][1] for x in obs) for i in range(3)],"level_survivors":[[sum(x[i][2][k] for x in obs if x[i][2]) for k in range(3)]for i in (1,2)],"projection_block_evaluations":[sum(x[i][3] for x in obs) for i in range(3)],"median_fixture_wall_us":[round(statistics.median(x[i] for x in timing),2) for i in range(3)],"matched_fixture_win_count_vs_eager":[sum(x[i]<x[0] for x in timing) for i in range(3)]}
    print(json.dumps({"numpy":np.__version__,"dimension":D,"sizes":[24,64],"fixtures":80,"policies":pol,"levels":LEVELS,"finite_dp_checks":theorem_check(),"groups":out},indent=2))
if __name__=="__main__":main()

```


---

## Source: [mod15-sixteenth-support-floor-equality.md](mod15-sixteenth-support-floor-equality.md)

Source blob: `030a12dd8eac92d8a6cc1e9bb8d745b274cc3099`.

# Modulo-15 sixteenth maximal support: exact all-length floor equality

Group 13 · December 24, 2026 · Working paper, exact finite certificate and remainder reduction

## Statement and scope

Let R={1,3,4,6,7,10,13}. For each nonnegative integer multiplicity vector x on R with weighted residue sum zero modulo 15, write I(x) for the maximum number of nonempty zero-sum groups in a partition of x, and L(x) for the configuration LP optimum maximizing Σ_p λ_p subject to Σ_p λ_p p=x and λ_p≥0, with p ranging over primitive nonempty balanced vectors. Then I(x)=floor(L(x)). Consequently this holds on this support's subsets and unit multiples only. It is the sixteenth of sixteen maximal opposite-free support orbits, complementing the [fifteenth support paper](mod15-fifteenth-support-floor-equality.md). This completes the last maximal support orbit; a separate synthesis proves and checks the reduction to arbitrary supports. The enumeration of canonical maximal supports follows by selecting one residue from each pair {i,15−i}, i=1,…,7, then identifying unit multiples; the lexicographically least representative in each orbit and sorting the representatives gives the numbering used here. This is a computational working-paper theorem, not a priority or peer-review claim.

## Finite proof

Each nonempty balanced vector admits a primitive partition by repeated extraction of an inclusion-minimal nonempty balanced subvector. Enumerate primitive vectors P in increasing length, testing balance and rejecting any candidate containing a previously enumerated primitive. Every primitive has length at most 15: the prefix sums of any ordering, before the final term, are distinct in C15, otherwise an intervening nonempty proper subsequence sums to zero.

For the twenty-three integer dual numerator rows U given in the verifier, with K=180, each u·p≥K for all 138 primitives p. Thus U(x)=min_u(u·x/K) is an upper bound for L(x). For every nonzero balanced x of length ≤83, the exact verifier proves existence of a primitive p≤x with u·(x−p)≥K(floor(U(x))−1) for every row u. Equivalently floor(U(x−p))≥floor(U(x))−1. Induction on length, starting at the empty vector of value zero, gives I(x)≥floor(U(x)): use the verified predecessor and add one primitive. Since every integer partition is LP-feasible and weak duality gives I(x)≤floor(L(x))≤floor(U(x)), equality follows throughout the finite region. The dual rows were proposed by numerical LP, but all subsequent constraints, comparisons and existence checks are integers; no assertion that the rows exhaust the feasible dual vertices is needed.

## All-length reduction

At length 15 a primitive's 15 prefix sums before the final term exhaust C15. If adjacent terms of any chosen ordering are unequal, interchanging them changes exactly one of these prefix sums while leaving all others fixed, contradicting exhaustiveness. Hence every length-15 primitive is pure, with its residue of order 15. On R the pure columns are 15e_r for r=1,4,7,13.

Choose an optimal basic LP solution λ with linearly independent positive primitive columns, and an attaining dual y (the primal is feasible and bounded). Complementary slackness gives y_r=1/15 if 15e_r is a positive column. If two distinct pure columns, for units r,s, were positive, choose the unique integer a∈{1,…,14} with ar+s≡0 mod 15. The equality a=14 would imply r=s, so a≤13. The vector a e_r+e_s is primitive because r has order 15 and balance with the single s requires all a copies of r. Its dual cost would be (a+1)/15<1, contradiction. At most one pure column can occur in the optimal positive basis.

For the family omitting all length-15 columns and each of the four families admitting exactly one specified pure column, the independent-column sets form a linear matroid. Descending-length greedy is maximum-weight independent selection; since lengths are positive, any independent set can extend to a basis of that family. The exact primitive enumeration and integer elimination in the independent replay give:
- no pure allowed: selected lengths [13,13,12,12,12,12,7], sum 81;
- each of the four allowed-pure families (13,7,4,1): [15,13,13,12,12,12,7], sum 84.

Thus the sum of the lengths of all positive columns in an optimal basic solution is at most 84. Define the fractional remainder x'=x−Σ_p floor(λ_p)p. It is balanced, integer and nonnegative. If nonempty, its length is strictly less than the sum of positive basis lengths, and therefore ≤83. The fractional remainders are optimal for L(x'): replacing them with a better feasible solution would improve the original optimum after adding the integer parts. Since finite equality is verified for x', adding the integer parts gives I(x)≥floor(L(x)). The reverse inequality follows from LP relaxation. This proves the asserted all-length result.

## Verification counts

The complete primary sweep of lengths 1–83 contains **498,037,502** nonzero balanced vectors, with no missing predecessor. The first seven length counts are [0,0,8,15,23,71,120].

| Length | Balanced vectors | Cumulative |
| ---: | ---: | ---: |
| 80 | 31,253,763 | 389,509,931 |
| 81 | 33,714,806 | 423,224,737 |
| 82 | 36,175,855 | 459,400,592 |
| 83 | 38,636,910 | 498,037,502 |

The primary uses tail congruence derived from 10a+13(t−a)+w = −3a+13t+w. If w+13t is not divisible by 3 no tail exists; otherwise a≡(w+13t)/3 mod 5 with 0≤a≤t. Each recursive prefix fixes the first five counts; the final two sum to t. Candidate primitive indices are encoded as bit masks. The bit-mask intersection exactly represents p≤x and all twenty-three predecessor inequalities, with no numerical approximation. Only constraints whose cutoff is smaller than the maximum row cost need explicit intersection. A nonempty intersection certifies existence.

An independent pure-Python composition enumerator confirms all primitives and every dual constraint; exact integer rank elimination verifies all five length bounds, and direct predecessor enumeration through length 14 verifies 7,646 vectors. Separate generating-function dynamic programming computes all 83 exact length counts and matches the primary sweep individually. This census verifies enumeration counts, not the full predecessor property; that property is established by the primary verifier. A fresh replay compiled from the embedded exact verifier matched the primary per-length predecessor counts and zero-coordinate census for all 83 lengths (1–75 before a runtime restart, 76–83 independently resumed). The total 498,037,502 was independently reconciled; the resumed cumulative counter was normalized by the earlier prefix count. All scripts are included below.

## Self-contained primary verifier (C++17)

Save as verify.cpp. Compile with g++ -O3 -std=c++17 verify.cpp -o verify, then run ./verify 1 83 > sweep.log. No third-party library or model is needed. Output fields are length, balance count, count of vectors having a zero coordinate, cumulative count. Any failing predecessor aborts the run.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=180,M=23,N=138,W=(N+63)/64,CAP=83;
constexpr int R[7]={1,3,4,6,7,10,13};
constexpr int U[M][7]={{12,36,48,72,84,120,156},{24,72,96,54,78,60,132},{36,108,54,36,72,90,108},{36,108,84,36,72,60,108},{42,36,78,72,69,60,96},{48,144,12,108,156,120,84},{54,72,36,54,108,90,72},{56,108,44,36,92,80,68},{57,36,48,72,84,75,66},{60,36,60,72,60,60,60},{60,108,60,36,60,60,60},{66,108,84,36,57,75,48},{66,108,84,36,72,60,48},{72,36,48,72,84,60,66},{72,36,108,72,54,90,36},{72,36,108,72,84,60,36},{78,54,132,108,96,60,24},{84,72,156,144,48,120,12},{92,36,68,72,44,80,56},{96,108,24,36,132,60,78},{96,108,69,36,42,60,78},{132,36,78,72,24,60,96},{156,108,84,36,12,120,48}};
using V=std::array<int,7>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==6){
  x[i]=n;if((r+n*R[i])%15)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<7;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[7][16],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[7];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=15;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<7;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>15||w%15)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<7;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<7;i++)for(int j=P[p][i];j<=15;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<7;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<15)bm.intersect(coord[5][a]);
 if(b<15)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  // 10a+13(t-a)+w=-3a+13t+w. Require divisibility by 3.
  if((w+13*t)%3)return;
  int a=((w+13*t)/3)%5;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=5*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=5){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<7;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<15)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%15,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};go(n,0,0,z,full,false);total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent primitive, rank, census and short predecessor verifier

Save as independent.py; run python3 independent.py sweep.log to independently check all recorded census counts, rank bounds and the short predecessor replay.

```python
from math import gcd
R=(1, 3, 4, 6, 7, 10, 13); K=180; N=83
U=((12, 36, 48, 72, 84, 120, 156), (24, 72, 96, 54, 78, 60, 132), (36, 108, 54, 36, 72, 90, 108), (36, 108, 84, 36, 72, 60, 108), (42, 36, 78, 72, 69, 60, 96), (48, 144, 12, 108, 156, 120, 84), (54, 72, 36, 54, 108, 90, 72), (56, 108, 44, 36, 92, 80, 68), (57, 36, 48, 72, 84, 75, 66), (60, 36, 60, 72, 60, 60, 60), (60, 108, 60, 36, 60, 60, 60), (66, 108, 84, 36, 57, 75, 48), (66, 108, 84, 36, 72, 60, 48), (72, 36, 48, 72, 84, 60, 66), (72, 36, 108, 72, 54, 90, 36), (72, 36, 108, 72, 84, 60, 36), (78, 54, 132, 108, 96, 60, 24), (84, 72, 156, 144, 48, 120, 12), (92, 36, 68, 72, 44, 80, 56), (96, 108, 24, 36, 132, 60, 78), (96, 108, 69, 36, 42, 60, 78), (132, 36, 78, 72, 24, 60, 96), (156, 108, 84, 36, 12, 120, 48))
# Verify canonical support numbering under unit multiplication modulo 15.
from itertools import product
units=(1,2,4,7,8,11,13,14)
def canonical(r):
 return min(tuple(sorted(a*x%15 for x in r)) for a in units)
orbits=sorted({canonical(r) for r in product(*[(i,15-i) for i in range(1,8)])})
assert len(orbits)==16 and orbits[15]==R

def vectors(n,i=0,p=()):
 if i==6:
  yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
P=[]
for n in range(1,16):
 for x in vectors(n):
  if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
assert len(P)==138
assert all(dot(u,p)>=K for p in P for u in U)
def independent(xs,p):
 B=[]
 for v in [*xs,p]:
  for row,j in B:
   a=v[j];b=row[j];v=tuple(b*x-a*y for x,y in zip(v,row))
   d=gcd(*v)
   if d:v=tuple(z//d for z in v)
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append((v,j))
 return True
def greedy(cols):
 selected=[]
 for p in sorted(cols,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return tuple(map(sum,selected))
pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
assert len(pure)==4
runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
assert runs==[(13, 13, 12, 12, 12, 12, 7), (15, 13, 13, 12, 12, 12, 7), (15, 13, 13, 12, 12, 12, 7), (15, 13, 13, 12, 12, 12, 7), (15, 13, 13, 12, 12, 12, 7)]
assert max(map(sum,runs))==N+1
print('Exact ranks and caps:',runs)
# Independent direct small predecessor replay, no bit masks and no tail congruence.
c=0
for n in range(1,15):
 for x in vectors(n):
  if dot(x,R)%15:continue
  y=[dot(u,x) for u in U]; z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 14:',c)
# Count all balanced vectors independently of the sweep.
a=[[0]*15 for _ in range(N+1)];a[0][0]=1
for r in R:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
 a=b
v=[row[0] for row in a]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:])
import sys
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert [x[0] for x in counts]==list(range(1,N+1))
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:])
 print('All primary sweep counts matched independently.')
```

See [Group 13 Volume I collection index](README.md) and [the fifteenth support](mod15-fifteenth-support-floor-equality.md).


---

## Source: [mod15-all-residue-types-floor-equality.md](mod15-all-residue-types-floor-equality.md)

Source blob: `fe6e41c6fc86a7d493324dc6e66287ccfdf0c9a2`.

# Exact configuration-LP floor equality for all balanced multisets modulo 15

**Group 13 collective research credit · Working paper · 24 December 2026.** Exact reductions and sixteen computational certificates, not a claim of priority, external peer review or a prize.

**Theorem.** Let (x) be any finite multiset of residues in the cyclic group (\\mathbb Z/15\\mathbb Z) whose total is zero. Let (I(x)) be the maximum number of nonempty zero-sum groups into which all entries can be partitioned. Let (L(x)) be the optimum over nonnegative real combinations of primitive zero-sum multisets reproducing (x) exactly, maximizing the sum of their coefficients. Then
\[
I(x)=\\lfloor L(x)\\rfloor.
\]
This covers every support and arbitrary multiplicities, including residue zero. It is a specific theorem for modulus 15, not a theorem for all moduli or an unrelated conjecture.

## 1. Extracting zero and opposite pairs exactly

A primitive zero-sum multiset containing residue zero must be the singleton zero: otherwise it contains a proper nonempty zero-sum submultiset. Hence removing a zero coordinate decreases both integer and configuration-LP optima by exactly one.

For nonzero residue (a), suppose both (a) and (-a) occur, and let (P={a,-a}). If a primitive multiset contains both residues it equals (P), by minimality. Let (m=\\min(x_a,x_{-a})).

**Integer exchange.** Choose an optimal primitive partition maximizing the number of (P) groups. If that number is less than (m), there is a distinct primitive group (A) containing an unused (a), and a distinct primitive group (B) containing an unused (-a). Both groups have length at least two, since (a
e0). Removing these two selected entries from (A\\cup B) leaves a nonempty balanced multiset, hence admits a primitive partition into at least one group. Replace (A,B) by (P) and that partition. The number of groups does not decrease, and the number of (P) groups increases. This contradicts optimality or its tie-breaking criterion. Therefore one optimum contains exactly (m) copies of (P). Removing them and using the reverse extension proves (I(x)=m+I(x-mP)).

**LP exchange.** The same argument applies to fractional primitive columns. The LP feasible set is compact: each nonempty primitive has nonnegative entries and coefficient bounded by the total length, and the primitive catalogue is finite (all primitives have length ≤15, by distinct prefix sums). Choose an optimal feasible decomposition maximizing the coefficient of (P). If that coefficient is less than (m), there are positive coefficients on two distinct non-(P) primitive columns (A,B) containing (a) and (-a), respectively. Choose positive \\(\delta\\) no greater than either coefficient. Reduce both by \\(\delta\\), add \\(\delta\\) copies of (P), and add \\(\delta\\) copies of every primitive in a fixed partition of the nonempty balanced residual (A+B-P). This leaves all coordinate equalities unchanged, keeps coefficients nonnegative, and increases or preserves the objective because the residual has at least one primitive. It increases the coefficient of (P) by at least \\(\delta\\), a contradiction to the optimal maximum. Thus an optimum has coefficient (m) on (P). The remaining solution is optimal for (x-mP), otherwise replacing it would improve the original optimum; adding (mP) also proves the reverse bound. Hence (L(x)=m+L(x-mP)).

Since (m) is an integer, floor equality is preserved by these exact removals. Repeat for all seven opposite pairs and remove zero singletons. The remaining balanced multiset has opposite-free nonzero support. Each such support extends to a maximal support by choosing exactly one residue from every unordered opposite pair. Multiplication by a unit modulo 15 is a bijection of residues preserving balanced multisets, primitive columns and both optima.

## 2. Exhausting the maximal opposite-free supports

There are (2^7=128) raw maximal supports and eight units \\(1,2,4,7,8,11,13,14\\). Direct exact enumeration yields sixteen orbits, each of size eight, with the canonical lexicographically smallest representatives below. Any subset of a represented support inherits a certificate because a nonnegative primitive combination cannot use a coordinate absent in the target.

| Orbit | Canonical support | Primitive count | Dual rows | Remainder cap | Checked finite vectors | Paper |
|---:|---|---:|---:|---:|---:|---|
| 1 | {1,2,3,4,5,6,7} | 197 | 10 | 92 | 992,468,766 | [certificate](mod15-first-support-floor-equality.md) |
| 2 | {1,2,3,4,5,6,8} | 245 | 12 | 93 | 1,067,170,788 | [certificate](mod15-second-support-floor-equality.md) |
| 3 | {1,2,3,4,5,7,9} | 176 | 13 | 89 | 794,612,831 | [certificate](mod15-third-support-floor-equality.md) |
| 4 | {1,2,3,4,5,8,9} | 246 | 11 | 93 | 1,067,170,788 | [certificate](mod15-fourth-support-floor-equality.md) |
| 5 | {1,2,3,4,6,7,10} | 195 | 21 | 92 | 992,466,584 | [certificate](mod15-fifth-support-floor-equality.md) |
| 6 | {1,2,3,4,7,9,10} | 170 | 22 | 89 | 794,610,847 | [certificate](mod15-sixth-support-floor-equality.md) |
| 7 | {1,2,3,5,6,7,11} | 188 | 11 | 92 | 992,468,583 | [certificate](mod15-seventh-support-floor-equality.md) |
| 8 | {1,2,3,5,6,8,11} | 184 | 17 | 92 | 992,466,458 | [certificate](mod15-eighth-support-floor-equality.md) |
| 9 | {1,2,3,5,7,9,11} | 172 | 13 | 87 | 682,391,255 | [certificate](mod15-ninth-support-floor-equality.md) |
| 10 | {1,2,3,6,8,10,11} | 187 | 12 | 92 | 992,468,640 | [certificate](mod15-tenth-support-floor-equality.md) |
| 11 | {1,2,4,5,7,9,12} | 164 | 16 | 89 | 794,612,888 | [certificate](mod15-eleventh-support-floor-equality.md) |
| 12 | {1,2,4,7,9,10,12} | 159 | 21 | 89 | 794,610,904 | [certificate](mod15-twelfth-support-floor-equality.md) |
| 13 | {1,2,5,6,7,11,12} | 154 | 13 | 89 | 794,613,116 | [certificate](mod15-thirteenth-support-floor-equality.md) |
| 14 | {1,2,5,7,9,11,12} | 142 | 18 | 84 | 539,599,403 | [certificate](mod15-fourteenth-support-floor-equality.md) |
| 15 | {1,3,4,5,6,7,13} | 144 | 19 | 87 | 682,392,154 | [certificate](mod15-fifteenth-support-floor-equality.md) |
| 16 | {1,3,4,6,7,10,13} | 138 | 23 | 83 | 498,037,502 | [certificate](mod15-sixteenth-support-floor-equality.md) |

Each linked paper establishes floor equality for **all lengths** within its support using an exact dual/predecessor finite verifier plus a basic-LP fractional remainder reduction. The largest conservative remainder cap is 93. The sum of finite case counts across the sixteen representative sweeps is **13,472,161,507** (not necessarily distinct across overlapping support subsets). Each paper contains its own verifier and scope. The final sixteenth certificate includes a replay matched across all 83 length tranches, with the last eight tranches independently resumed after runtime interruption.

Combining the exhaustive orbit catalogue with the supported all-length theorems and Section 1 proves the theorem, without restricting the number of residues or the multiset length.

## 3. Independent synthesis audit

The following audit re-enumerates all maximal supports; independently enumerates primitive multisets through length 15, checks the supplied integer LP dual rows and exact rank/length caps, checks a small direct predecessor census through length 14, and reproduces the full per-support **counts** by independent generating-function DP. This is a complement to, not a replacement for, the full predecessor sweeps in each linked working paper. Every preceding source blob was separately retrieved and verified against the catalogue, including the final corrected R16 source.

Save the following as `global_audit.py` and the following JSON as `catalog16.json`, and run `python3 global_audit.py`. It uses the Python standard library only.

```python
"""Independent cross-class certificate metadata, primitive, rank, dual, small replay and census audit.
This does not re-execute all sixteen full primary predecessor sweeps."""
import json
from itertools import product
from math import gcd
from pathlib import Path
from fractions import Fraction
C=json.loads(Path('catalog16.json').read_text())
units=tuple(a for a in range(1,15) if gcd(a,15)==1)
def canon(r):return min(tuple(sorted(a*x%15 for x in r)) for a in units)
A={tuple(sorted(r)) for r in product(*[(i,15-i) for i in range(1,8)])}
orbits={}
for r in A:orbits.setdefault(canon(r),set()).add(r)
assert len(A)==128 and len(orbits)==16 and all(len(o)==8 for o in orbits.values())
assert sorted(orbits)==[tuple(c['R']) for c in C]
def vectors(n,i=0,p=()):
 if i==6:yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
def independent(xs,p):
 # Rational Gaussian elimination independently of integer rank implementation.
 B=[]
 for v in [*xs,p]:
  v=[Fraction(x) for x in v]
  for row,j in B:
   a=v[j];v=[x-a*y for x,y in zip(v,row)]
  j=next((i for i,x in enumerate(v) if x),None)
  if j is None:return False
  B.append(([x/v[j] for x in v],j))
 return True
def greedy(P):
 selected=[]
 for p in sorted(P,key=sum,reverse=True):
  if independent(selected,p):selected.append(p)
  if len(selected)==7:break
 return sum(map(sum,selected))
for c in C:
 R=c['R']; U=c['U']; K=c['K']; N=c['cap'];P=[]
 for n in range(1,16):
  for x in vectors(n):
   if dot(x,R)%15==0 and not any(fits(p,x) for p in P):P.append(x)
 assert len(P)==c['pcount'], (c['index'],len(P),c['pcount'])
 assert all(dot(p,u)>=K for p in P for u in U)
 pure=[p for p in P if sum(p)==15];ordinary=[p for p in P if sum(p)<15]
 assert len(pure)==4
 runs=[greedy(ordinary+([p] if p else [])) for p in [None,*pure]]
 assert max(runs)==N+1,(c['index'],runs,N)
 # Independent direct predecessor replay at all lengths through 14.
 small=0
 for n in range(1,15):
  for x in vectors(n):
   if dot(x,R)%15:continue
   y=[dot(u,x) for u in U];z=min(y)//K
   assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P), (c['index'],x)
   small+=1
 # Independent generating-function census.
 a=[[0]*15 for _ in range(N+1)];a[0][0]=1
 for r in R:
  b=[v[:] for v in a]
  for n in range(1,N+1):
   for s in range(15):b[n][s]+=b[n-1][(s-r)%15]
  a=b
 total=sum(row[0] for row in a[1:])
 assert total==c['count'],(c['index'],total,c['count'])
 print(c['index'],R,len(P),len(U),K,N,runs,total,'direct<=14',small,flush=True)
print('TOTAL',sum(c['count'] for c in C), 'orbits',len(orbits), 'maximal supports',len(A), 'max cap',max(c['cap'] for c in C))
```

Catalogue (source blobs, exact dual rows and counts):

```json
[{"index":1,"R":[1,2,3,4,5,6,7],"K":30,"U":[[6,12,18,14,10,6,12],[2,4,6,8,10,12,14],[26,22,18,14,10,6,2],[16,2,18,4,20,6,22],[8,16,24,2,10,18,26],[6,12,18,9,15,6,12],[18,6,14,12,10,18,6],[18,6,9,12,15,18,6],[22,14,6,13,20,12,4],[11,7,18,14,10,6,17]],"count":992468766,"cap":92,"pcount":197,"paper":"mod15-first-support-floor-equality.md","blob_sha":"0df6ce6cf4f9bf5284aa41b89707c8edb6768517"},{"index":2,"R":[1,2,3,4,5,6,8],"K":30,"U":[[2,4,6,8,10,12,16],[16,2,18,4,20,6,8],[8,16,24,2,10,18,4],[6,12,18,14,10,6,18],[4,8,12,16,20,24,2],[8,16,9,17,10,18,4],[12,14,6,18,10,12,6],[16,12,18,14,10,6,8],[12,9,6,18,15,12,6],[6,12,18,9,15,6,18],[11,7,18,14,10,6,13],[14,13,12,11,10,9,7]],"count":1067170788,"cap":93,"pcount":245,"paper":"mod15-second-support-floor-equality.md","blob_sha":"140e55c2c22face61ed3578c1d21c7b1b1eda3e0"},{"index":3,"R":[1,2,3,4,5,7,9],"K":90,"U":[[78,66,54,42,30,6,72],[6,12,18,24,30,42,54],[42,24,36,48,30,24,18],[66,42,18,39,60,12,54],[54,18,42,36,30,18,36],[24,48,72,6,30,78,36],[42,54,36,18,30,54,18],[48,6,54,12,60,66,72],[12,24,36,48,60,39,18],[54,18,27,36,45,18,36],[42,39,36,33,30,24,18],[27,54,36,18,45,54,18],[22,44,36,28,50,34,18]],"count":794612831,"cap":89,"pcount":176,"paper":"mod15-third-support-floor-equality.md","blob_sha":"e268f3823d79f562b435170849e0a3027a463846"},{"index":4,"R":[1,2,3,4,5,8,9],"K":90,"U":[[24,48,27,51,30,12,36],[6,12,18,24,30,48,54],[12,24,36,48,60,6,18],[36,42,18,54,30,18,54],[24,48,72,6,30,12,36],[42,54,36,18,30,36,18],[48,6,54,12,60,24,72],[42,24,36,48,30,36,18],[36,27,18,54,45,18,54],[42,39,36,33,30,21,18],[27,54,36,18,45,36,18]],"count":1067170788,"cap":93,"pcount":246,"paper":"mod15-fourth-support-floor-equality.md","blob_sha":"3d9f8f4e1861614b10a141ccc1752d930e0a8112"},{"index":5,"R":[1,2,3,4,6,7,10],"K":180,"U":[[156,132,108,84,36,12,120],[36,72,108,54,36,72,90],[132,84,36,78,72,24,60],[108,36,84,72,108,36,60],[96,12,108,24,36,132,60],[60,84,36,60,72,60,60],[12,24,36,48,72,84,120],[24,48,72,96,54,78,60],[48,96,144,12,108,156,120],[36,72,108,84,36,72,60],[72,84,36,48,72,84,60],[108,36,54,72,108,36,90],[60,84,108,60,36,60,60],[42,84,36,78,72,70,60],[60,30,90,60,90,60,60],[96,102,108,70,36,42,60],[60,60,60,60,60,60,60],[42,180,36,180,72,69,60],[180,180,180,69,36,42,60],[42,84,36,78,72,69,60],[96,102,108,69,36,42,60]],"count":992466584,"cap":92,"pcount":195,"paper":"mod15-fifth-support-floor-equality.md","blob_sha":"5afb889cee947e8b855f8c36187162978e6dedda"},{"index":6,"R":[1,2,3,4,7,9,10],"K":180,"U":[[84,48,72,96,48,36,60],[108,36,54,72,36,72,90],[24,48,72,96,78,36,60],[132,84,36,78,24,108,60],[96,102,108,24,132,54,60],[60,84,72,60,60,36,60],[12,24,36,48,84,108,120],[96,12,108,24,132,144,60],[156,132,108,84,12,144,120],[72,84,36,48,84,108,60],[54,108,72,36,108,36,90],[48,96,144,12,156,72,120],[42,84,36,78,69,108,60],[84,78,72,66,48,36,60],[84,108,72,36,108,36,60],[108,36,84,72,36,72,60],[60,30,90,60,60,90,60],[44,88,72,56,68,36,80],[78,66,54,42,96,72,60],[96,57,63,69,42,54,60],[60,84,36,60,60,108,60],[60,60,60,60,60,60,60]],"count":794610847,"cap":89,"pcount":170,"paper":"mod15-sixth-support-floor-equality.md","blob_sha":"c4beba208fc1834dce727881b4ead0891e9db394"},{"index":7,"R":[1,2,3,5,6,7,11],"K":180,"U":[[156,132,108,60,36,12,96],[36,72,108,60,36,72,36],[132,84,36,120,72,24,12],[108,36,84,60,108,36,108],[84,78,72,60,54,48,24],[12,24,36,60,72,84,132],[102,69,36,60,72,84,42],[108,36,54,90,108,36,108],[66,42,108,60,36,102,96],[96,12,108,120,36,132,156],[120,60,90,60,90,30,60]],"count":992468583,"cap":92,"pcount":188,"paper":"mod15-seventh-support-floor-equality.md","blob_sha":"6770256e6b092524f63b1afff63d695b3c912ccd"},{"index":8,"R":[1,2,3,5,6,8,11],"K":180,"U":[[72,54,36,90,72,36,72],[36,72,108,60,36,108,36],[72,84,36,60,72,36,72],[24,48,72,120,144,12,84],[96,72,108,60,36,48,66],[84,78,72,60,54,132,24],[12,24,36,60,72,96,132],[84,60,36,60,72,60,60],[96,12,108,120,36,48,156],[96,57,108,75,36,48,66],[132,84,36,120,72,156,12],[48,96,54,60,108,24,78],[102,69,36,60,72,96,42],[84,60,108,60,36,60,60],[66,42,108,60,36,78,96],[30,60,90,60,90,60,60],[60,60,60,60,60,60,60]],"count":992466458,"cap":92,"pcount":184,"paper":"mod15-eighth-support-floor-equality.md","blob_sha":"743defe88a0a2a9351b3683c278d538c11b44d19"},{"index":9,"R":[1,2,3,5,7,9,11],"K":180,"U":[[84,78,72,60,48,36,24],[108,36,54,90,36,72,108],[132,84,36,120,24,108,12],[84,48,72,60,48,36,84],[12,24,36,60,84,108,132],[24,48,72,120,78,36,84],[156,132,108,60,12,144,96],[36,72,108,60,72,84,36],[36,72,108,90,72,54,36],[102,69,36,60,84,108,42],[108,36,84,60,36,72,108],[120,60,90,60,30,90,60],[96,12,108,120,132,144,156]],"count":682391255,"cap":87,"pcount":172,"paper":"mod15-ninth-support-floor-equality.md","blob_sha":"1ed81023aeafb3220854308dca29a069ea430207"},{"index":10,"R":[1,2,3,6,8,10,11],"K":300,"U":[[20,40,60,120,160,200,220],[40,80,120,90,170,100,140],[40,80,120,240,20,100,140],[60,120,180,60,180,100,60],[70,140,60,120,110,100,170],[100,100,100,100,100,100,100],[120,90,60,120,60,150,120],[120,140,60,120,60,100,120],[136,92,108,96,68,100,116],[160,20,180,60,80,100,260],[160,95,180,60,80,100,110],[220,140,60,120,260,100,20]],"count":992468640,"cap":92,"pcount":187,"paper":"mod15-tenth-support-floor-equality.md","blob_sha":"29b2dd24670e24800452ec0500bcc3c6be4ee0cd"},{"index":11,"R":[1,2,4,5,7,9,12],"K":180,"U":[[12,24,48,60,84,108,144],[24,48,96,120,78,36,108],[36,72,54,90,72,54,72],[44,88,56,100,68,36,108],[48,96,12,60,156,72,36],[48,96,57,60,66,72,36],[54,108,36,90,108,36,108],[60,60,60,60,60,60,60],[66,42,84,60,57,54,72],[84,48,96,60,48,36,108],[84,78,66,60,48,36,108],[84,108,36,60,108,36,108],[96,12,24,120,132,144,72],[102,24,48,60,84,108,54],[108,36,72,60,36,72,36],[156,132,84,60,12,144,72]],"count":794612888,"cap":89,"pcount":164,"paper":"mod15-eleventh-support-floor-equality.md","blob_sha":"51b573ad91df67ce3728471271c251a52dc05c86"},{"index":12,"R":[1,2,4,7,9,10,12],"K":180,"U":[[12,24,48,84,108,120,144],[24,48,96,78,36,60,108],[36,72,54,72,54,90,72],[44,88,56,68,36,80,108],[48,96,12,156,72,120,36],[48,96,57,66,72,75,36],[48,96,72,66,72,60,36],[54,108,36,108,36,90,108],[60,30,60,60,90,60,90],[60,60,60,60,60,60,60],[60,84,60,60,36,60,108],[60,84,60,60,72,60,36],[78,66,42,96,72,60,36],[84,48,96,48,36,60,108],[84,78,66,48,36,60,108],[84,108,36,108,36,60,108],[96,12,24,132,144,60,72],[96,102,24,132,54,60,72],[108,36,72,36,72,60,36],[132,84,78,24,108,60,54],[156,132,84,12,144,120,72]],"count":794610904,"cap":89,"pcount":159,"paper":"mod15-twelfth-support-floor-equality.md","blob_sha":"84fd535041e16946944e009cff8661f764a16ab6"},{"index":13,"R":[1,2,5,6,7,11,12],"K":30,"U":[[2,4,10,12,14,22,24],[6,12,10,6,12,6,12],[8,16,10,18,11,13,6],[8,16,10,18,16,8,6],[11,7,10,6,17,16,12],[13,11,10,18,16,8,6],[14,13,10,9,8,4,18],[16,2,20,6,22,26,12],[17,4,10,12,14,22,9],[18,6,10,18,6,18,6],[20,10,10,15,5,10,15],[22,14,20,12,4,2,24],[26,22,10,6,2,16,12]],"count":794613116,"cap":89,"pcount":154,"paper":"mod15-thirteenth-support-floor-equality.md","blob_sha":"94297c16910305edaa40db415583ba111f1c278b"},{"index":14,"R":[1,2,5,7,9,11,12],"K":60,"U":[[4,8,20,28,36,44,48],[8,16,40,26,12,28,36],[12,24,20,24,28,12,24],[12,24,30,24,18,12,24],[16,32,20,22,24,26,12],[16,32,20,32,24,16,12],[19,23,20,28,21,14,18],[20,20,20,20,20,20,20],[22,14,20,19,18,32,24],[26,22,20,32,24,16,12],[28,16,20,16,12,28,36],[28,26,20,16,12,8,36],[32,4,40,44,48,52,24],[34,8,20,28,36,44,18],[36,12,20,12,24,36,12],[40,20,20,10,30,20,30],[44,28,40,8,36,4,48],[52,44,20,4,48,32,24]],"count":539599403,"cap":84,"pcount":142,"paper":"mod15-fourteenth-support-floor-equality.md","blob_sha":"f3135a3b889b7369cdf55a2eeb049397a1d8bb74"},{"index":15,"R":[1,3,4,5,6,7,13],"K":900,"U":[[60,180,240,300,360,420,780],[180,540,270,450,180,360,540],[180,540,420,300,180,360,540],[240,720,60,300,540,780,420],[270,360,180,450,270,540,360],[280,540,220,500,180,460,340],[285,180,240,300,360,420,330],[300,180,300,420,360,300,300],[300,300,300,300,300,300,300],[300,540,300,420,180,300,300],[330,540,420,300,180,285,240],[348,324,492,300,288,276,204],[360,180,540,300,360,420,180],[360,180,540,450,360,270,180],[420,360,780,300,720,240,60],[460,180,340,500,360,220,280],[480,540,120,600,180,660,390],[660,180,390,600,360,120,480],[780,540,420,300,180,60,240]],"count":682392154,"cap":87,"pcount":144,"paper":"mod15-fifteenth-support-floor-equality.md","blob_sha":"81010544f054826c359a36abb88271c2a5cc3b96"},{"index":16,"R":[1,3,4,6,7,10,13],"K":180,"U":[[12,36,48,72,84,120,156],[24,72,96,54,78,60,132],[36,108,54,36,72,90,108],[36,108,84,36,72,60,108],[42,36,78,72,69,60,96],[48,144,12,108,156,120,84],[54,72,36,54,108,90,72],[56,108,44,36,92,80,68],[57,36,48,72,84,75,66],[60,36,60,72,60,60,60],[60,108,60,36,60,60,60],[66,108,84,36,57,75,48],[66,108,84,36,72,60,48],[72,36,48,72,84,60,66],[72,36,108,72,54,90,36],[72,36,108,72,84,60,36],[78,54,132,108,96,60,24],[84,72,156,144,48,120,12],[92,36,68,72,44,80,56],[96,108,24,36,132,60,78],[96,108,69,36,42,60,78],[132,36,78,72,24,60,96],[156,108,84,36,12,120,48]],"count":498037502,"cap":83,"pcount":138,"paper":"mod15-sixteenth-support-floor-equality.md","blob_sha":"030a12dd8eac92d8a6cc1e9bb8d745b274cc3099"}]
```

Expected audit output:

```text
1 [1, 2, 3, 4, 5, 6, 7] 197 10 30 92 [91, 93, 93, 93, 93] 992468766 direct<=14 7751
2 [1, 2, 3, 4, 5, 6, 8] 245 12 30 93 [93, 94, 94, 94, 94] 1067170788 direct<=14 7751
3 [1, 2, 3, 4, 5, 7, 9] 176 13 90 89 [86, 90, 88, 88, 88] 794612831 direct<=14 7751
4 [1, 2, 3, 4, 5, 8, 9] 246 11 90 93 [93, 94, 94, 94, 94] 1067170788 direct<=14 7751
5 [1, 2, 3, 4, 6, 7, 10] 195 21 180 92 [91, 93, 93, 93, 93] 992466584 direct<=14 7737
6 [1, 2, 3, 4, 7, 9, 10] 170 22 180 89 [84, 90, 86, 86, 86] 794610847 direct<=14 7737
7 [1, 2, 3, 5, 6, 7, 11] 188 11 180 92 [91, 93, 93, 93, 93] 992468583 direct<=14 7753
8 [1, 2, 3, 5, 6, 8, 11] 184 17 180 92 [91, 93, 93, 93, 93] 992466458 direct<=14 7737
9 [1, 2, 3, 5, 7, 9, 11] 172 13 180 87 [86, 88, 88, 88, 88] 682391255 direct<=14 7751
10 [1, 2, 3, 6, 8, 10, 11] 187 12 300 92 [91, 93, 93, 93, 93] 992468640 direct<=14 7751
11 [1, 2, 4, 5, 7, 9, 12] 164 16 180 89 [86, 90, 88, 88, 88] 794612888 direct<=14 7753
12 [1, 2, 4, 7, 9, 10, 12] 159 21 180 89 [85, 90, 87, 87, 87] 794610904 direct<=14 7739
13 [1, 2, 5, 6, 7, 11, 12] 154 13 30 89 [88, 90, 90, 90, 90] 794613116 direct<=14 7761
14 [1, 2, 5, 7, 9, 11, 12] 142 18 60 84 [83, 85, 85, 85, 85] 539599403 direct<=14 7751
15 [1, 3, 4, 5, 6, 7, 13] 144 19 900 87 [85, 88, 88, 88, 88] 682392154 direct<=14 7737
16 [1, 3, 4, 6, 7, 10, 13] 138 23 180 83 [81, 84, 84, 84, 84] 498037502 direct<=14 7646
TOTAL 13472161507 orbits 16 maximal supports 128 max cap 93
```

For the computational proof property, independently rerun the embedded exact predecessor verifiers in the sixteen source manuscripts. The synthesis audit checks the exhaustive support reduction, primitive/dual/rank certificates, small direct predecessor tests, and full count census. It does not claim that these checks alone replace the individual full finite proofs.


---

## Source: [signed-pair-lattice-projection.md](signed-pair-lattice-projection.md)

Source blob: `b0015451cae1f5dc14ea3092df7a8035ac828626`.

# Exact signed-pair lattice projections for locked correction ranking

**Group 13 — working paper, December 24, 2026.** Elementary exact finite certificate with independently checked synthetic evidence. No novelty or peer-review claim.

## Abstract

Ordinary block-sum projections are blind to pair-opposed residuals. We give a signed-pair remedy: the sharp attainable integer energy lower bound conditioned on either a pair sum or a pair difference is the same parity-corrected quadratic. Combining disjoint pairs yields a feasible-tuple screening rule. We additionally choose signs from exact second moments of finite correction libraries and examine the componentwise maximum of both signed bounds. Across 80 synthetic fixtures all 400 policy-instance minima agree with independent direct exhaustive enumeration. Screening costs and limitations are reported; no full optimizer or timing generalization is asserted.

## 1. Sharp pair certificate

Let integer coordinates be a,b, and let s be either +1 or -1. Condition on z=a+s b. Put w=a-s b. Then 2(a²+b²)=z²+w², and w and z have the same parity. Accordingly w² is at least 0 when z is even and at least 1 when z is odd. Conversely, for any integer z take w=0 if z is even and w=1 otherwise, and recover a=(z+w)/2, b=s(z-w)/2. Both are integers. Therefore the exact minimum is

    h(z) = (z² + (z mod 2))/2.

Here mod 2 is the nonnegative parity remainder, valid even for negative z. This attains an integer exactly. An independent bounded enumeration of the pair minima checks both signs for z=-32,...,32 (130 cases). The construction is a statement about unrestricted integer completions, not necessarily a completion within a finite candidate library or an additive lock.

For an even-dimensional integer residual X partitioned into adjacent pairs, any choice of sign s_i yields

    ||X||² >= sum_i h(X_(2i) + s_i X_(2i+1)).

This is sharp with respect to the signed-pair observables alone because the pairs are disjoint. Since both signs are admissible, the per-pair maximum

    ||X||² >= sum_i max(h(X_(2i)+X_(2i+1)), h(X_(2i)-X_(2i+1)))

dominates every single-sign choice. From the Pythagorean identity, both full signed summaries recover exact energy using the sum of squares divided by two; the maximum construction is merely a lower bound. Opposite pairs (a,-a) have zero sum but difference 2a; the difference bound is exact for them. Conversely equal pairs (a,a) are blind under difference alone, so no fixed sign dominates uniformly.

## 2. Deterministic adaptive sign without tuple enumeration

Let residual X=r+V1+V2+V3, where each correction is independently sampled uniformly from its own finite library of common size n. For any particular sign and pair, denote the scalar feature of r by r_s and the feature values in library j by t_jk. Write S_j=sum_k t_jk and Q_j=sum_k t_jk². Expanding the expectation by independence gives

    n² E[(r_s + sum_j t_j)²]
      = (n r_s + sum_j S_j)² + sum_j(n Q_j-S_j²).

Select the sign with the greater expression for each pair, choosing plus on equality. This is exact integer arithmetic. The independent brute-force computation in moment_check.py enumerates every n=3 Cartesian tuple across forty fixtures, and matches all 640 per-pair sign decisions. The sign rule ignores the lock, so it is a heuristic for larger captured squared projections, not a claim of optimal pruning on the feasible set. Once chosen, the sign remains fixed for that fixture; exactness comes only from the valid lower bound above. The componentwise maximum avoids a fixed-sign choice, at the cost of twice as many projected components.

## 3. Locked ranking and independent reference

The test problem is synthetic: three finite integer-vector libraries in dimension 32. A triple is feasible when the sum of its three corrections in the first eight coordinates is zero. Grouping each library by its integer lock signature gives an exact feasible join. The reference independently enumerates every Cartesian tuple by forming direct residual vectors and checking the raw lock, then squares residual coordinates to obtain the exact minimum. Lexicographic ties are resolved by the tuple indices. The tested policies share an independent-term seed (an exact scored feasible incumbent), discard only candidates whose lower bounds strictly exceed that incumbent, and use the same exact Gram expansion for all remaining candidates. The seed is counted exactly once; candidates tied with its objective remain eligible. This preserves the exact optimum and its lexicographic index. No candidate-generation or dominance assumption about arbitrary constraints is needed, since only actually joined feasible tuples are screened.

Across 11,038,720 Cartesian lock checks (including repeated synthetic fixtures), the independently verified feasible tuple count was 3,089,398. Directly evaluated feasible residuals check every proposed bound, and every returned policy minimum matches. Both summary parity and full signed Pythagorean energy are checked on the same residuals. The maxpair candidate survivors are a subset of every other screened policy's survivors.

## 4. Results

The 80 fixtures are eight seeds for each of five synthetic modes and two library sizes. Counts below include the incumbent. Timing is the median of each fixture's three order-rotated repeats, then the group median, in microseconds for the full Python/NumPy solve (join, Gram products, projections and final selection). Host is shared and timing is descriptive only.

| Fixture group | eager | sum | difference | adaptive | maxpair | median wall µs (same order) |
|---|---:|---:|---:|---:|---:|---|
| 24_dense | 2785 | 2371 | 2338 | 2003 | 828 | 434.7 / 603.6 / 607.5 / 734.2 / 697.1 |
| 24_block_aligned | 7507 | 3343 | 7507 | 3343 | 3343 | 696.2 / 1041.4 / 1047.2 / 1199.8 / 1337.0 |
| 24_pair_opposed | 110592 | 110592 | 14837 | 14837 | 14837 | 7946.1 / 13146.5 / 13318.5 / 13786.3 / 18035.9 |
| 24_sparse_unit | 21089 | 7635 | 7314 | 1772 | 524 | 1613.2 / 2303.5 / 2334.6 / 2360.2 / 2861.0 |
| 24_mixed | 12090 | 7528 | 9008 | 7331 | 4579 | 1002.9 / 1448.5 / 1483.9 / 1536.6 / 1794.6 |
| 64_dense | 54907 | 43552 | 42044 | 38312 | 17019 | 5061.3 / 8287.1 / 7562.2 / 6711.5 / 9520.3 |
| 64_block_aligned | 145511 | 40485 | 145511 | 40485 | 40485 | 12160.5 / 22193.7 / 23218.6 / 19361.1 / 25356.8 |
| 64_pair_opposed | 2097152 | 2097152 | 197317 | 197317 | 197317 | 151701.5 / 244907.8 / 244742.0 / 247741.2 / 349803.3 |
| 64_sparse_unit | 407228 | 110629 | 91089 | 19300 | 5915 | 30966.9 / 52939.4 / 57569.1 / 47096.9 / 69321.6 |
| 64_mixed | 230537 | 130911 | 173354 | 125998 | 61886 | 16334.9 / 26750.9 / 24770.3 / 22796.4 / 34582.1 |

Total exact scores, same order: [3089398, 2554198, 690319, 450698, 346733]. Projected component evaluations: [0, 49429088, 49429088, 49429088, 98858176]. Matched fixture timing wins versus eager: [0, 0, 0, 2, 0]. Every screened group median was slower than eager, although adaptive won two individual matched fixtures. Pair-opposed sum screening removed zero candidates; difference and adaptive scores were 14,837/110,592 in the n=24 bank and 197,317/2,097,152 in the n=64 bank. All results are recorded, including unfavorable modes; fewer exact score lookups do not imply runtime acceleration. Adaptive is based on unconditional moments, so it can lose to either fixed sign on the locked set. Maxpair spends more work and does not dominate every algorithm's wall time. Pair-opposed and block-aligned modes are deliberately structured; no typical-distribution claim follows. These are bounded synthetic integer inputs (coordinate magnitudes ≤5; residual ≤20), so all computations fit signed int64. General integer arithmetic would be necessary beyond these explicit sizes.

## 5. Reproduction

Save these scripts as verify.py and moment_check.py. Run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify.py` and `python moment_check.py`. NumPy is required. Wall timings vary; all mathematical counts are exact.

```python
#!/usr/bin/env python3
"""Exact integer block-sum projection hierarchy for finite locked ranking."""
import os,time,json,statistics,itertools
os.environ.setdefault("OPENBLAS_NUM_THREADS","1")
os.environ.setdefault("OMP_NUM_THREADS","1")
import numpy as np
D=32; LEVELS=(8,4,2)
MODES=("dense","block_aligned","pair_opposed","sparse_unit","mixed")
def generate(mode,n,seed):
    rng=np.random.default_rng(seed)
    r=rng.integers(-3,4,size=D,dtype=np.int64)
    if mode=="dense":
        vs=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode=="block_aligned":
        r=np.repeat(rng.integers(-3,4,size=D//8,dtype=np.int64),8)
        vs=[np.repeat(rng.integers(-5,6,size=(n,D//8),dtype=np.int64),8,axis=1) for _ in range(3)]
    elif mode=="pair_opposed":
        q=rng.integers(-3,4,size=D//2,dtype=np.int64);r=np.stack((q,-q),axis=1).ravel()
        vs=[]
        for _ in range(3):
            q=rng.integers(-5,6,size=(n,D//2),dtype=np.int64)
            vs.append(np.stack((q,-q),axis=2).reshape(n,D))
    elif mode=="sparse_unit":
        r=rng.integers(-1,2,size=D,dtype=np.int64)
        vs=[rng.integers(-1,2,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.3) for _ in range(3)]
    elif mode=="mixed":
        vs=[]
        for _ in range(3):
            q=np.repeat(rng.integers(-3,4,size=(n,D//8),dtype=np.int64),8,axis=1)
            z=rng.integers(-2,3,size=(n,D//2),dtype=np.int64)
            vs.append(q+np.stack((z,-z),axis=2).reshape(n,D))
    else:raise ValueError(mode)
    assert max(np.max(np.abs(v)) for v in [r,*vs])<=5
    return r,vs
def lock_groups(a):
    out={}
    for i,x in enumerate(a[:,:8].sum(axis=1)):out.setdefault(int(x),[]).append(i)
    return out
def feasible(vs):
    a,b,c=map(lock_groups,vs)
    out=[(i,j,k) for sa,A in a.items() for sb,B in b.items() for i in A for j in B for k in c.get(-sa-sb,[])]
    if not out:return np.empty((0,3),dtype=np.int64)
    # lex order retained across filtering, irrespective of dictionary order.
    x=np.array(out,dtype=np.int64);return x[np.lexsort((x[:,2],x[:,1],x[:,0]))]
def features(x,sign):
    return x[...,::2]+sign*x[...,1::2]
def lb(z):
    return np.sum((z*z+(z%2))//2,axis=-1)
def adaptive(r,vs):
    n=len(vs[0]);assert all(len(v)==n for v in vs)
    def moment(sign):
        ts=[features(v,sign) for v in vs]
        sums=[t.sum(axis=0) for t in ts]
        return (n*features(r,sign)+sum(sums))**2+sum(n*np.sum(t*t,axis=0)-s*s for t,s in zip(ts,sums))
    return np.where(moment(1)>=moment(-1),1,-1)
def independent(r,vs):
    best=None;count=0;W=vs[1][:,None,:]+vs[2][None,:,:];sign=adaptive(r,vs)
    for i,a in enumerate(vs[0]):
        corr=a[None,None,:]+W;mask=corr[:,:,:8].sum(axis=2)==0
        if not mask.any():continue
        x=(r[None,None,:]+corr)[mask];v=np.sum(x*x,axis=1);j,k=np.argwhere(mask)[int(np.argmin(v))]
        rec=(int(v.min()),(i,int(j),int(k)));best=rec if best is None else min(best,rec);count+=len(v)
        plus,minus=features(x,1),features(x,-1)
        assert np.array_equal(np.sum(plus*plus+minus*minus,axis=1)//2,v)
        for s in [1,-1,sign]:
            assert np.all(lb(features(x,s))<=v)
        assert np.all(np.sum(np.maximum(plus*plus+plus%2,minus*minus+minus%2)//2,axis=1)<=v)
    return best,count
def solve(r,vs,policy):
    ids=feasible(vs);n=len(ids)
    if not n:return None,0,0,0
    costs=[2*(v@r)+np.sum(v*v,axis=1) for v in vs];E=int(r@r)
    G={(i,j):vs[i]@vs[j].T for i,j in itertools.combinations(range(3),2)}
    def score(js):return E+sum(costs[i][js[:,i]] for i in range(3))+2*sum(G[i,j][js[:,i],js[:,j]] for i,j in G)
    def best(vals,js):
        p=int(np.argmin(vals));return int(vals[p]),tuple(map(int,js[p]))
    if policy=='eager':return best(score(ids),ids),n,0,0
    p=int(np.argmin(sum(costs[i][ids[:,i]] for i in range(3))));seed=ids[p:p+1];old=best(score(seed),seed);ids=np.delete(ids,p,axis=0)
    def projected(s):
        P=[features(v,s) for v in vs];return features(r,s)+sum(P[i][ids[:,i]] for i in range(3))
    if policy=='maxpair':
        x,y=projected(1),projected(-1);bound=np.sum(np.maximum(x*x+x%2,y*y+y%2)//2,axis=1);work=x.size+y.size
    else:
        s={'sum':1,'difference':-1}.get(policy)
        if s is None:s=adaptive(r,vs)
        x=projected(s);bound=lb(x);work=x.size
    ids=ids[bound<=old[0]]
    return (old if not len(ids) else min(old,best(score(ids),ids))),len(ids)+1,work,int(n-len(ids)-1)
def theorem_check():
    checked=0
    for s in (1,-1):
        for z in range(-32,33):
            vals=[a*a+b*b for a in range(-32,33) for b in range(-32,33) if a+s*b==z]
            assert min(vals)==(z*z+z%2)//2
            checked+=1
    return checked
def main():
    pol=('eager','sum','difference','adaptive','maxpair');out={}
    for n in (24,64):
        for mode in MODES:
            obs=[];timing=[];none=0
            for seed in range(8):
                args=generate(mode,n,31990+seed);ref,count=independent(*args);none+=ref is None
                x=[solve(*args,p) for p in pol]
                assert all(a[0]==ref for a in x) and x[0][1]==count
                assert x[-1][1]<=min(a[1] for a in x[1:-1])
                times={p:[] for p in pol}
                for rep in range(3):
                    rot=(seed+rep)%len(pol)
                    for p in pol[rot:]+pol[:rot]:
                        t=time.perf_counter_ns();o=solve(*args,p);dt=time.perf_counter_ns()-t
                        assert o==x[pol.index(p)];times[p].append(dt)
                obs.append(x);timing.append([statistics.median(times[p])/1000 for p in pol])
            out[f'{n}_{mode}']={'fixtures':len(obs),'infeasible':none,'exact_scores':[sum(x[i][1] for x in obs) for i in range(len(pol))],'projected_components':[sum(x[i][2] for x in obs) for i in range(len(pol))],'median_fixture_wall_us':[round(statistics.median(x[i] for x in timing),2) for i in range(len(pol))],'matched_fixture_wins_vs_eager':[sum(x[i]<x[0] for x in timing) for i in range(len(pol))]}
    print(json.dumps({'numpy':np.__version__,'dimension':D,'policies':pol,'tuples':40*(24**3+64**3),'fixtures':80,'independent_pair_min_checks':theorem_check(),'groups':out},indent=2))
if __name__=='__main__':main()
```

```python
"""Independent exact brute-force check of adaptive sign decisions."""
import verify, numpy as np, itertools
count=0
for mode in verify.MODES:
 for seed in range(8):
  r,vs=verify.generate(mode,3,490+seed)
  x=np.array([r+vs[0][i]+vs[1][j]+vs[2][k] for i,j,k in itertools.product(range(3),repeat=3)])
  z=x[:,::2];w=x[:,1::2]
  signs=np.where(np.sum((z+w)**2,axis=0)>=np.sum((z-w)**2,axis=0),1,-1)
  assert np.array_equal(signs,verify.adaptive(r,vs))
  count+=16
print('Independent exact moment sign comparisons',count)
```

Exact results and measured timings:

```json
{
  "numpy": "2.3.5",
  "dimension": 32,
  "policies": [
    "eager",
    "sum",
    "difference",
    "adaptive",
    "maxpair"
  ],
  "tuples": 11038720,
  "fixtures": 80,
  "independent_pair_min_checks": 130,
  "groups": {
    "24_dense": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        2785,
        2371,
        2338,
        2003,
        828
      ],
      "projected_components": [
        0,
        44432,
        44432,
        44432,
        88864
      ],
      "median_fixture_wall_us": [
        434.66,
        603.63,
        607.47,
        734.17,
        697.11
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_block_aligned": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        7507,
        3343,
        7507,
        3343,
        3343
      ],
      "projected_components": [
        0,
        119984,
        119984,
        119984,
        239968
      ],
      "median_fixture_wall_us": [
        696.18,
        1041.37,
        1047.16,
        1199.75,
        1337.02
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_pair_opposed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        110592,
        110592,
        14837,
        14837,
        14837
      ],
      "projected_components": [
        0,
        1769344,
        1769344,
        1769344,
        3538688
      ],
      "median_fixture_wall_us": [
        7946.1,
        13146.53,
        13318.46,
        13786.34,
        18035.91
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_sparse_unit": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        21089,
        7635,
        7314,
        1772,
        524
      ],
      "projected_components": [
        0,
        337296,
        337296,
        337296,
        674592
      ],
      "median_fixture_wall_us": [
        1613.2,
        2303.52,
        2334.59,
        2360.24,
        2860.98
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_mixed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        12090,
        7528,
        9008,
        7331,
        4579
      ],
      "projected_components": [
        0,
        193312,
        193312,
        193312,
        386624
      ],
      "median_fixture_wall_us": [
        1002.88,
        1448.46,
        1483.94,
        1536.57,
        1794.62
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "64_dense": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        54907,
        43552,
        42044,
        38312,
        17019
      ],
      "projected_components": [
        0,
        878384,
        878384,
        878384,
        1756768
      ],
      "median_fixture_wall_us": [
        5061.32,
        8287.08,
        7562.25,
        6711.51,
        9520.34
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        1,
        0
      ]
    },
    "64_block_aligned": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        145511,
        40485,
        145511,
        40485,
        40485
      ],
      "projected_components": [
        0,
        2328048,
        2328048,
        2328048,
        4656096
      ],
      "median_fixture_wall_us": [
        12160.53,
        22193.66,
        23218.56,
        19361.11,
        25356.75
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "64_pair_opposed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        2097152,
        2097152,
        197317,
        197317,
        197317
      ],
      "projected_components": [
        0,
        33554304,
        33554304,
        33554304,
        67108608
      ],
      "median_fixture_wall_us": [
        151701.53,
        244907.82,
        244742.02,
        247741.18,
        349803.26
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "64_sparse_unit": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        407228,
        110629,
        91089,
        19300,
        5915
      ],
      "projected_components": [
        0,
        6515520,
        6515520,
        6515520,
        13031040
      ],
      "median_fixture_wall_us": [
        30966.91,
        52939.38,
        57569.09,
        47096.9,
        69321.58
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        1,
        0
      ]
    },
    "64_mixed": {
      "fixtures": 8,
      "infeasible": 0,
      "exact_scores": [
        230537,
        130911,
        173354,
        125998,
        61886
      ],
      "projected_components": [
        0,
        3688464,
        3688464,
        3688464,
        7376928
      ],
      "median_fixture_wall_us": [
        16334.9,
        26750.87,
        24770.28,
        22796.44,
        34582.07
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    }
  }
}
```


---

## Source: [mod16-first-support-floor-equality.md](mod16-first-support-floor-equality.md)

Source blob: `ec5bddf18a61a9a07709a91527515cd8e7f444ce`.

# Modulo-16 first maximal support: exact all-length configuration-LP floor equality with arbitrary self-inverse multiplicity

Group 13 · 24 December 2026 · Working paper · Exact certificate, not an external peer-review or priority claim.

**Theorem.** For every finite balanced multiset on `R={1,2,3,4,5,6,7,8}` in the cyclic group C16, the maximum number I(x) of nonempty zero-sum groups in an integer partition equals floor(L(x)), where L maximizes total nonnegative real coefficients of primitive nonempty balanced multisets with exact coordinate sums x. The same holds on all subsets and unit multiples of this support. This is the first of 22 maximal opposite-free ordinary support orbits modulo 16, **not** yet a general theorem for modulus 16.

## Exact extraction of self-inverse residue 8

Let P={8,8}. A primitive containing two copies of 8 must equal P. If an optimal integer partition maximizing the number of P groups contains fewer than floor(x_8/2), at least two distinct non-P groups A,B contain an 8 each. Removing one 8 from each leaves a nonempty balanced multiset A+B−P (each group had length at least two). Replace A,B with P plus any primitive partition of the remainder. Objective cannot decrease, and the count of P increases, contradicting the tie-breaking optimum. Thus I(x)=floor(x_8/2)+I(x−floor(x_8/2)P).

For an optimal LP solution maximizing λ_P, suppose λ_P<x_8/2. At least one non-P primitive A containing exactly one 8 has positive coefficient. Reduce its coefficient by 2δ for sufficiently small positive δ. Add δ copies of P and δ copies of each primitive in an integer partition of the nonempty balanced multiset 2A−P. This preserves all coordinates, does not decrease the objective, and increases λ_P. Contradiction. Compactness ensures the maximizing optimum exists (finite columns, every column nonempty). Therefore λ_P=x_8/2 is achievable, and extracting any integer number up to floor(x_8/2) preserves optimum additively. We need only prove equality for x_8 in {0,1}.

For any such x, the LP may allocate all 8 mass to P. The remaining ordinary atoms (those with zero 8) provide an LP optimum for the remaining ordinary coordinates, even when their total residue is 8 rather than zero. Choose an optimal basic representation on these seven coordinates; its positive ordinary columns are linearly independent.

## Exact bound on the LP fractional remainder

Every primitive has length <=16 via distinct prefix sums before the final entry. For length 16, every permutation has all 16 prefix sums distinct, thus all residues appear. Swapping unequal adjacent entries would change only one intermediate prefix sum and destroy distinctness. Accordingly the only such primitives are pure vectors 16 e_r where r is a unit.

At most one pure length-16 column can occur with positive LP coefficient. If two distinct units r,s had pure columns positive, complementary slackness would force dual prices for r and s to be 1/16. The least positive integer a with ar+s=0 modulo 16 satisfies a<=14 because r differs from s. The multiset a copies of r plus one s is primitive: r has order 16, and balance with the single s requires all a r's. Its dual cost (a+1)/16<1 contradicts dual feasibility.

For the ordinary atom family excluding all pure columns and each family allowing exactly one designated pure column, the independent column sets form a linear matroid. Greedy descending-length selection finds a maximum-weight independent set (all lengths positive). Independent exact rational rank elimination yields length lists:
- No pure: [15,15,14,14,14,13,13], sum 98.
- Two pure-choice families: [16,15,15,14,14,14,13], sum 101.
- Other two pure-choice families: [16,15,15,14,14,13,13], sum 100.

Floor each positive ordinary LP coefficient and subtract the resulting integer atom combination. At most one residual 8 remains. The residual ordinary length is strictly below 101 if the basic support is nonempty; including the possible singleton 8 makes full remainder length <=101 (if no ordinary atoms, this is immediate). The remainder is integer, balanced, and has at most one 8. The fractional coefficients together with the remaining P coefficient are optimal for the remainder, since replacing them with a better solution would improve the original optimum. Thus proving floor equality for that finite domain proves it for arbitrary length, after adding back integer atom groups and extracted pairs.

## Finite exact certificate

There are 268 primitive atoms in R. Nine integer dual numerator rows U with denominator 48 satisfy u·p>=48 on every primitive atom p. Consequently F(x)=min_u floor(u·x/48) is an upper bound on floor(L(x)). The exact verifier checks every nonempty balanced vector of length <=101 with x_8<=1. It proves existence of a primitive p<=x such that for every u, u·p <= u·x−48(F(x)−1). Then F(x−p)>=F(x)−1. Induction with F(0)=0 proves I(x)>=F(x), while I(x)<=floor(L(x))<=F(x); all are equal.

The verifier recursively fixes five ordinary counts, with remaining counts a=x_6, b=x_7 and a+b=t, ordinary weighted partial sum w including 8 x_8. Balance requires a=w+7t mod16, so the loop over a in [0,t] steps by16. Primitive coordinate and dual-cutoff bitsets represent exactly the inequalities above; no numerical tolerance. An independent Python audit uses a composition enumerator, exact rational rank elimination, integer dual feasibility, direct predecessor checks for lengths through12, and independent generating-function DP counts. Full C++ replay reproduces the complete per-length count and zero-coordinate census exactly.

**Verified count:** 3,372,450,886 nonzero balanced vectors across lengths1–101; no missing predecessor. Last four full sweep rows:
```text
98 184201444 126259844 2750255492
99 195420357 133660665 2945675849
100 207203143 141413339 3152878992
101 219571894 149539970 3372450886
```

## Canonical maximal support orbits

The ordinary opposite-free maximal supports choose one of each pair {a,16−a}, a=1..7. There are 128 such supports. Multiplication by the eight units yields 22 orbits: twelve size8, six size4 and four size2. The smallest representative is {1,..,7}; the residue8 is fixed by every unit. Arbitrary ordinary opposite pairs and zeros extract by the usual integer/LP exchange proof (see the modulo-15 synthesis); however the other 21 mod16 representatives **remain open**. This proof does not establish an all-moduli statement.

## Standalone exact verifier

Save as verify.cpp; compile `g++ -O3 -std=c++17 verify.cpp -o verify` and execute `./verify 1 101 > sweep.log`. Any failed predecessor aborts immediately.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=48,M=9,N=268,W=(N+63)/64,CAP=101;
constexpr int R[8]={1,2,3,4,5,6,7,8};
constexpr int U[M][8]={{3,6,9,12,15,18,21,24},{9,18,27,36,21,6,15,24},{15,30,13,12,27,26,9,24},{15,30,21,12,27,18,9,24},{18,36,30,24,18,12,6,24},{21,42,15,36,9,30,3,24},{30,12,18,24,6,36,18,24},{33,18,3,36,21,6,39,24},{39,30,21,12,3,42,33,24}};
using V=std::array<int,8>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==7){
  x[i]=n;if((r+n*R[i])%16)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<8;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[8][17],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[8];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=16;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<8;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>16||w%16)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<8;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<8;i++)for(int j=P[p][i];j<=16;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<8;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<16)bm.intersect(coord[5][a]);
 if(b<16)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  int a=(w+7*t)%16;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=16*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=16){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<8;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<16)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%16,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};for(int e=0;e<=1&&e<=n;e++){x[7]=e;for(int j=0;j<M;j++)z[j]=U[j][7]*e;Bits f=full;f.intersect(coord[7][e]);go(n-e,0,8*e,z,f,e==0);}total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

## Independent audit

Save data.json and cap.json below; save the Python script as independent.py then execute `python3 independent.py sweep.log`. The catalog data contain exact integer dual numerators; each is checked anew, all primitive columns are independently generated, and rank/census checks do not depend on the C++ recursion.

```json
{"R":[1,2,3,4,5,6,7,8],"P":[[0,0,0,0,0,0,0,2],[0,0,0,0,2,1,0,0],[0,0,0,1,0,2,0,0],[0,0,0,1,1,0,1,0],[0,0,0,2,0,0,0,1],[0,0,1,0,0,1,1,0],[0,0,1,0,1,0,0,1],[0,1,0,0,0,0,2,0],[0,1,0,0,0,1,0,1],[1,0,0,0,0,0,1,1],[0,0,0,4,0,0,0,0],[0,0,1,2,1,0,0,0],[0,0,2,0,2,0,0,0],[0,0,2,1,0,1,0,0],[0,0,3,0,0,0,1,0],[0,1,0,1,2,0,0,0],[0,1,0,2,0,1,0,0],[0,1,1,0,1,1,0,0],[0,1,1,1,0,0,1,0],[0,1,2,0,0,0,0,1],[0,2,0,0,0,2,0,0],[0,2,0,0,1,0,1,0],[0,2,0,1,0,0,0,1],[1,0,0,0,3,0,0,0],[1,0,0,1,1,1,0,0],[1,0,0,2,0,0,1,0],[1,0,1,0,0,2,0,0],[1,0,1,0,1,0,1,0],[1,0,1,1,0,0,0,1],[1,1,0,0,0,1,1,0],[1,1,0,0,1,0,0,1],[2,0,0,0,0,0,2,0],[2,0,0,0,0,1,0,1],[0,0,0,0,0,3,2,0],[0,0,0,0,0,4,0,1],[0,0,0,0,1,1,3,0],[0,0,0,0,1,2,1,1],[0,0,0,0,2,0,2,1],[0,0,0,1,0,0,4,0],[0,0,0,1,0,1,2,1],[0,0,1,0,0,0,3,1],[0,0,4,1,0,0,0,0],[0,1,2,2,0,0,0,0],[0,1,3,0,1,0,0,0],[0,2,0,3,0,0,0,0],[0,2,1,1,1,0,0,0],[0,2,2,0,0,1,0,0],[0,3,0,0,2,0,0,0],[0,3,0,1,0,1,0,0],[0,3,1,0,0,0,1,0],[0,4,0,0,0,0,0,1],[1,0,1,3,0,0,0,0],[1,0,2,1,1,0,0,0],[1,0,3,0,0,1,0,0],[1,1,0,2,1,0,0,0],[1,1,1,0,2,0,0,0],[1,1,1,1,0,1,0,0],[1,1,2,0,0,0,1,0],[1,2,0,0,1,1,0,0],[1,2,0,1,0,0,1,0],[1,2,1,0,0,0,0,1],[2,0,0,1,2,0,0,0],[2,0,0,2,0,1,0,0],[2,0,1,0,1,1,0,0],[2,0,1,1,0,0,1,0],[2,0,2,0,0,0,0,1],[2,1,0,0,0,2,0,0],[2,1,0,0,1,0,1,0],[2,1,0,1,0,0,0,1],[3,0,0,0,0,1,1,0],[3,0,0,0,1,0,0,1],[0,0,0,0,5,0,1,0],[0,0,0,1,4,0,0,1],[0,0,0,3,0,1,2,0],[0,0,1,0,1,4,0,0],[0,0,1,0,3,0,2,0],[0,0,1,2,0,0,3,0],[0,0,2,0,0,3,0,1],[0,0,2,0,1,0,3,0],[0,0,2,1,0,0,2,1],[0,1,0,0,0,5,0,0],[0,1,0,0,1,3,1,0],[0,1,0,0,3,0,1,1],[0,2,4,0,0,0,0,0],[0,3,2,1,0,0,0,0],[0,4,0,2,0,0,0,0],[0,4,1,0,1,0,0,0],[0,5,0,0,0,1,0,0],[1,0,0,0,0,4,1,0],[1,0,0,0,1,2,2,0],[1,0,0,0,1,3,0,1],[1,0,0,0,2,0,3,0],[1,0,0,1,0,1,3,0],[1,0,1,0,0,0,4,0],[1,0,5,0,0,0,0,0],[1,1,3,1,0,0,0,0],[1,2,1,2,0,0,0,0],[1,2,2,0,1,0,0,0],[1,3,0,1,1,0,0,0],[1,3,1,0,0,1,0,0],[1,4,0,0,0,0,1,0],[2,0,2,2,0,0,0,0],[2,0,3,0,1,0,0,0],[2,1,0,3,0,0,0,0],[2,1,1,1,1,0,0,0],[2,1,2,0,0,1,0,0],[2,2,0,0,2,0,0,0],[2,2,0,1,0,1,0,0],[2,2,1,0,0,0,1,0],[2,3,0,0,0,0,0,1],[3,0,0,2,1,0,0,0],[3,0,1,0,2,0,0,0],[3,0,1,1,0,1,0,0],[3,0,2,0,0,0,1,0],[3,1,0,0,1,1,0,0],[3,1,0,1,0,0,1,0],[3,1,1,0,0,0,0,1],[4,0,0,0,0,2,0,0],[4,0,0,0,1,0,1,0],[4,0,0,1,0,0,0,1],[0,0,0,0,0,1,6,0],[0,0,0,0,0,2,4,1],[0,0,0,0,1,0,5,1],[0,0,0,3,4,0,0,0],[0,0,1,1,5,0,0,0],[0,0,2,3,0,0,2,0],[0,0,3,0,1,3,0,0],[0,0,4,0,0,2,0,1],[0,1,0,0,6,0,0,0],[0,1,1,0,4,0,1,0],[0,1,2,0,0,4,0,0],[0,2,0,0,4,0,0,1],[0,5,2,0,0,0,0,0],[0,6,0,1,0,0,0,0],[1,0,2,1,0,0,3,0],[1,1,0,0,1,4,0,0],[1,3,3,0,0,0,0,0],[1,4,1,1,0,0,0,0],[1,5,0,0,1,0,0,0],[2,0,0,0,0,5,0,0],[2,0,0,0,1,3,1,0],[2,1,4,0,0,0,0,0],[2,2,2,1,0,0,0,0],[2,3,0,2,0,0,0,0],[2,3,1,0,1,0,0,0],[2,4,0,0,0,1,0,0],[3,0,3,1,0,0,0,0],[3,1,1,2,0,0,0,0],[3,1,2,0,1,0,0,0],[3,2,0,1,1,0,0,0],[3,2,1,0,0,1,0,0],[3,3,0,0,0,0,1,0],[4,0,0,3,0,0,0,0],[4,0,1,1,1,0,0,0],[4,0,2,0,0,1,0,0],[4,1,0,0,2,0,0,0],[4,1,0,1,0,1,0,0],[4,1,1,0,0,0,1,0],[4,2,0,0,0,0,0,1],[5,0,0,0,1,1,0,0],[5,0,0,1,0,0,1,0],[5,0,1,0,0,0,0,1],[0,0,0,0,0,8,0,0],[0,0,0,0,1,6,1,0],[0,0,0,0,4,0,4,0],[0,0,1,0,2,0,5,0],[0,0,2,0,0,0,6,0],[0,0,5,0,1,2,0,0],[0,0,6,0,0,1,0,1],[0,1,4,0,0,3,0,0],[0,2,1,0,5,0,0,0],[0,8,0,0,0,0,0,0],[1,0,0,0,0,2,5,0],[1,0,0,0,1,0,6,0],[1,6,1,0,0,0,0,0],[2,4,2,0,0,0,0,0],[2,5,0,1,0,0,0,0],[3,0,0,0,1,4,0,0],[3,2,3,0,0,0,0,0],[3,3,1,1,0,0,0,0],[3,4,0,0,1,0,0,0],[4,0,4,0,0,0,0,0],[4,1,2,1,0,0,0,0],[4,2,0,2,0,0,0,0],[4,2,1,0,1,0,0,0],[4,3,0,0,0,1,0,0],[5,0,1,2,0,0,0,0],[5,0,2,0,1,0,0,0],[5,1,0,1,1,0,0,0],[5,1,1,0,0,1,0,0],[5,2,0,0,0,0,1,0],[6,0,0,0,2,0,0,0],[6,0,0,1,0,1,0,0],[6,0,1,0,0,0,1,0],[6,1,0,0,0,0,0,1],[0,0,0,0,0,0,8,1],[0,0,0,0,8,0,0,1],[0,0,2,0,0,7,0,0],[0,0,7,0,1,1,0,0],[0,0,8,0,0,0,0,1],[0,1,6,0,0,2,0,0],[1,0,0,0,1,7,0,0],[2,7,0,0,0,0,0,0],[3,5,1,0,0,0,0,0],[4,3,2,0,0,0,0,0],[4,4,0,1,0,0,0,0],[5,1,3,0,0,0,0,0],[5,2,1,1,0,0,0,0],[5,3,0,0,1,0,0,0],[6,0,2,1,0,0,0,0],[6,1,0,2,0,0,0,0],[6,1,1,0,1,0,0,0],[6,2,0,0,0,1,0,0],[7,0,0,1,1,0,0,0],[7,0,1,0,0,1,0,0],[7,1,0,0,0,0,1,0],[8,0,0,0,0,0,0,1],[0,0,0,0,3,0,7,0],[0,0,0,2,8,0,0,0],[0,0,1,0,1,0,8,0],[0,0,1,0,9,0,0,0],[0,0,4,0,0,6,0,0],[0,0,9,0,1,0,0,0],[0,1,8,0,0,1,0,0],[1,0,0,0,0,0,9,0],[4,6,0,0,0,0,0,0],[5,4,1,0,0,0,0,0],[6,2,2,0,0,0,0,0],[6,3,0,1,0,0,0,0],[7,0,3,0,0,0,0,0],[7,1,1,1,0,0,0,0],[7,2,0,0,1,0,0,0],[8,0,0,2,0,0,0,0],[8,0,1,0,1,0,0,0],[8,1,0,0,0,1,0,0],[9,0,0,0,0,0,1,0],[0,0,6,0,0,5,0,0],[0,1,10,0,0,0,0,0],[6,5,0,0,0,0,0,0],[7,3,1,0,0,0,0,0],[8,1,2,0,0,0,0,0],[8,2,0,1,0,0,0,0],[9,0,1,1,0,0,0,0],[9,1,0,0,1,0,0,0],[10,0,0,0,0,1,0,0],[0,0,0,0,2,0,10,0],[0,0,1,0,0,0,11,0],[0,0,8,0,0,4,0,0],[8,4,0,0,0,0,0,0],[9,2,1,0,0,0,0,0],[10,0,2,0,0,0,0,0],[10,1,0,1,0,0,0,0],[11,0,0,0,1,0,0,0],[0,0,0,1,12,0,0,0],[0,0,10,0,0,3,0,0],[10,3,0,0,0,0,0,0],[11,1,1,0,0,0,0,0],[12,0,0,1,0,0,0,0],[0,0,0,0,1,0,13,0],[0,0,12,0,0,2,0,0],[12,2,0,0,0,0,0,0],[13,0,1,0,0,0,0,0],[0,0,14,0,0,1,0,0],[14,1,0,0,0,0,0,0],[0,0,0,0,0,0,16,0],[0,0,0,0,16,0,0,0],[0,0,16,0,0,0,0,0],[16,0,0,0,0,0,0,0]],"U":[[3,6,9,12,15,18,21,24],[9,18,27,36,21,6,15,24],[15,30,13,12,27,26,9,24],[15,30,21,12,27,18,9,24],[18,36,30,24,18,12,6,24],[21,42,15,36,9,30,3,24],[30,12,18,24,6,36,18,24],[33,18,3,36,21,6,39,24],[39,30,21,12,3,42,33,24]],"K":48}
```
cap.json (conservative 8-dimensional rank data; the tighter ordinary cap is independently computed in the script):
```json
{"cap": 109, "runs": [[15, 15, 14, 14, 14, 13, 13, 9], [16, 15, 15, 14, 14, 14, 13, 9], [16, 15, 15, 14, 14, 14, 13, 9], [16, 15, 15, 14, 14, 13, 13, 9], [16, 15, 15, 14, 14, 13, 13, 9]]}
```
```python
from itertools import product
from math import gcd
from collections import Counter
import json,sys
D=json.load(open('data.json'));R=tuple(D['R']);K=D['K'];U=D['U'];P=[]
N=101
units=[u for u in range(1,16) if gcd(u,16)==1]
A={tuple(sorted(r)) for r in product(*[(a,16-a) for a in range(1,8)])}
orbits={min(tuple(sorted(u*x%16 for x in r)) for u in units):{tuple(sorted(u*x%16 for x in r)) for u in units} for r in A}
assert len(A)==128 and len(orbits)==22 and Counter(map(len,orbits.values()))=={8:12,4:6,2:4} and min(orbits)==R[:-1]
def vectors(n,i=0,p=()):
 if i==7:yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
for n in range(1,17):
 for x in vectors(n):
  if dot(x,R)%16==0 and not any(fits(p,x) for p in P):P.append(x)
assert P==[tuple(p) for p in D['P']]
assert all(dot(u,p)>=K for p in P for u in U)
def rank(A):
 from fractions import Fraction
 a=[list(map(Fraction,r)) for r in A];nr=0
 for j in range(8):
  k=next((k for k in range(nr,len(a)) if a[k][j]),None)
  if k is None:continue
  a[nr],a[k]=a[k],a[nr];r=a[nr]
  for k in range(nr+1,len(a)):
   f=a[k][j]/r[j]
   if f:a[k]=[x-f*y for x,y in zip(a[k],r)]
  nr+=1
 return nr
pure=[p for p in P if sum(p)==16];ord=[p for p in P if sum(p)<16]
assert len(pure)==4
runs=[]
for p in [None,*pure]:
 sel=[]
 for v in sorted(ord+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs.append(list(map(sum,sel)))
assert runs==json.load(open('cap.json'))['runs'] and max(map(sum,runs))==110
P0=[p for p in P if p[-1]==0];pure0=[p for p in P0 if sum(p)==16];ord0=[p for p in P0 if sum(p)<16]
runs0=[]
for p in [None,*pure0]:
 sel=[]
 for v in sorted(ord0+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs0.append(list(map(sum,sel)))
assert max(map(sum,runs0))==N
print('Exact rank caps:',runs,'ordinary caps:',runs0,flush=True)
c=0
for n in range(1,13):
 for x in vectors(n):
  if x[-1]>1 or dot(x,R)%16:continue
  y=[dot(u,x) for u in U];z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 12:',c,flush=True)
a=[[0]*16 for _ in range(N+1)];a[0][0]=1
for r in R[:-1]:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(16):b[n][s]+=b[n-1][(s-r)%16]
 a=b
v=[a[0][0]]+[a[n][0]+a[n-1][8] for n in range(1,N+1)]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:],flush=True)
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:counts[-1][0]+1])
 print('All primary sweep counts matched independently.',flush=True)
```


---

## Source: [mod16-second-support-floor-equality.md](mod16-second-support-floor-equality.md)

Source blob: `cba508b94cbf93c4c0f4d98c4c23c5d64fd9befd`.

# Modulo-16 second maximal support: exact all-length floor equality

Group 13 · 24 December 2026 · Working paper, exact finite certificate and remainder reduction; not a priority or external peer-review claim.

**Theorem.** For the support R={1,2,3,4,5,6,8,9} in C16, every finite balanced multiset has integer maximum zero-sum partition count I(x) equal to floor(L(x)), where L is the real configuration LP over primitive nonempty balanced columns. The result covers arbitrary multiplicities, including the self-inverse residue8, and every subset and unit multiple of R. It is the second of 22 ordinary maximal opposite-free support orbits; all mod16 remains open. Coordinate order in certificates is [1, 2, 3, 4, 5, 6, 9, 8].

## Exact reductions and finite proof

The [first-support theorem and self-inverse extraction](mod16-first-support-floor-equality.md) proves that both optima decrease by exactly one when removing a pair of 8s. In an LP optimum maximizing the pair coefficient, all 8 mass may be placed into P={8,8} with coefficient x8/2: otherwise decrease a nonpair primitive containing one copy of 8 by 2δ, add δ P and δ copies of a primitive partition of the nonempty balanced residual 2A−P. Objective does not decrease but pair mass increases. Integer exchange uses two distinct nonpair groups. After extracting integer pairs, x8≤1. Choose an optimal basic solution on the remaining ordinary coordinates, keeping x8/2 on P. Even when ordinary coordinates have nonzero residue sum, the ordinary LP is feasible by this exchange, its matrix has seven rows, and an optimal basic support is linearly independent. At most one length16 pure column is positive: primitive length16 implies pure unit by adjacent swapping of prefix sums; two distinct pure units would force dual prices 1/16 and violate a shorter primitive dual constraint, as proved in the first-support paper.

Rank-bound greedy selection on ordinary primitive columns, descending by length, independently checked with rational elimination, gives these five length lists (no length16 pure, then each permitted single length16 pure): [[15, 15, 15, 14, 14, 13, 13], [16, 15, 15, 15, 14, 13, 13], [16, 15, 15, 15, 14, 14, 13], [16, 15, 15, 15, 14, 13, 13], [16, 15, 15, 15, 14, 13, 13]]. The maximum sum is 102. Removing the integer parts of ordinary LP coefficients leaves ordinary length strictly below 102, plus at most one copy of 8. Thus a fractional remainder is balanced, has residue8 multiplicity at most one, and length <= 102. Its fractional solution is optimal, as replacement by a better solution would improve the parent LP. This extends the finite proof to all lengths.

The exact primary verifier enumerates 321 primitive columns (length<=16) and checks 11 integer dual numerator rows U with denominator 48, so F(x)=min_u floor(u·x/48) upper bounds floor(L(x)). For every nonempty balanced x of length <= 102 with x8<=1 the certificate finds a primitive p<=x such that u·p<=u·x−48(F(x)−1) for all rows u. Induction gives I(x)>=F(x); weak duality gives I(x)<=floor(L(x))<=F(x), hence equality.

The tail recursion fixes the first five ordinary counts (plus x8). For a=x_6, b=x_9 with a+b=t, balance gives −3a+9t+w=0 mod16; multiply by 11 to obtain a=11(w+9t) mod16. The verifier enumerates those normalized a in [0,t], stepping by16. Independent generating-function count checks exact per-length balance counts, not just total. Coordinate and dual bitsets implement the predecessor inequalities exactly.

## Verification

Full primary and independent fresh C++ replay matched every one of 102 length rows byte-for-byte. They enumerated **3,605,000,871** nonempty balanced vectors, zero missing predecessor. Replay SHA256 e37a28f6670cbbff8b96fead7632f0401efe7bdacc300294f6ab4e091ee5dcc1. Independent exact Python catalog, dual, rank and count audit, plus direct predecessor proof on every balanced vector through length12, passed. Last four sweep rows (length, balanced vector count, zero-coordinate count, cumulative):

```text
99 195420356 133660736 2945675764
100 207203304 141413578 3152879068
101 219571897 149539895 3372450965
102 232549906 158045334 3605000871
```

## Reproduction source

Save as verify.cpp; compile g++ -O3 -std=c++17 verify.cpp -o verify and run ./verify > sweep.log.

```cpp
#include <array>
#include <algorithm>
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstdlib>
constexpr int K=48,M=11,N=321,W=(N+63)/64,CAP=102;
constexpr int R[8]={1,2,3,4,5,6,9,8};
constexpr int U[M][8]={{3,6,9,12,15,18,27,24},{6,12,18,24,30,36,6,24},{9,18,27,12,21,30,9,24},{9,18,27,36,21,6,33,24},{12,24,12,24,12,24,12,24},{12,24,24,12,12,24,12,24},{19,22,25,12,15,18,11,24},{27,6,33,12,39,18,3,24},{30,12,18,24,6,36,30,24},{33,18,3,36,21,6,9,24},{39,30,21,12,3,42,15,24}};
using V=std::array<int,8>;
std::vector<V> P;
void primitive(int n,int i,int r,V &x){
 if(i==7){
  x[i]=n;if((r+n*R[i])%16)return;
  for(const auto &p:P){bool fits=true;for(int j=0;j<8;j++)fits&=p[j]<=x[j];if(fits)return;}
  P.push_back(x);return;
 }
 for(int a=0;a<=n;a++){x[i]=a;primitive(n-a,i+1,r+a*R[i],x);}
}
struct Bits{std::array<uint64_t,W> a; bool empty()const{uint64_t v=0;for(auto x:a)v|=x;return v==0;} void intersect(const Bits &b){for(int k=0;k<W;k++)a[k]&=b.a[k];} void add(int i){a[i>>6]|=1ull<<(i&63);}};
Bits coord[8][17],full;
std::vector<Bits> dual[M];
int maxQ[M];
int x[8];
uint64_t count=0, sparse=0;
void setup(){
 V p{}; for(int n=1;n<=16;n++)primitive(n,0,0,p); if(P.size()!=N)std::abort();
 for(int p=0;p<N;p++){
  int len=0,w=0;
  for(int i=0;i<8;i++){len+=P[p][i];w+=P[p][i]*R[i];}
  if(len<1||len>16||w%16)std::abort();
  for(int i=0;i<N;i++)if(i!=p){bool less=true;for(int j=0;j<8;j++)less&=P[i][j]<=P[p][j];if(less)std::abort();}
  full.add(p);
  for(int i=0;i<8;i++)for(int j=P[p][i];j<=16;j++)coord[i][j].add(p);
 }
 for(int j=0;j<M;j++){
  std::array<int,N> q;int mx=0;
  for(int p=0;p<N;p++){int s=0;for(int i=0;i<8;i++)s+=U[j][i]*P[p][i];if(s<K)std::abort();q[p]=s;mx=std::max(mx,s);}
  maxQ[j]=mx;
  dual[j].resize(mx+1);
  for(int p=0;p<N;p++)for(int i=q[p];i<=mx;i++)dual[j][i].add(p);
 }
}
inline bool check(const int y[M], const Bits &fit, int a, int b){
 int min=*std::min_element(y,y+M);
 int c=K*(min/K-1);
 Bits bm=fit;
 if(a<16)bm.intersect(coord[5][a]);
 if(b<16)bm.intersect(coord[6][b]);
 for(int j=0;j<M;j++)if(y[j]-c<maxQ[j]){if(y[j]-c<0)return false;bm.intersect(dual[j][y[j]-c]);}
 return !bm.empty();
}
void go(int t,int i,int w,const int z[M], const Bits& fit,bool sp){
 if(i==5){
  int a=(11*(w+9*t))%16;
  if(a>t)return;
  int y[M], dy[M];
  for(int j=0;j<M;j++){y[j]=z[j]+U[j][5]*a+U[j][6]*(t-a);dy[j]=16*(U[j][5]-U[j][6]);}
  for(;a<=t;a+=16){x[5]=a;x[6]=t-a;count++;sparse+=sp||a==0||a==t;
   if(!check(y,fit,a,t-a)){
    fprintf(stderr,"MISS x=[");for(int k=0;k<8;k++)fprintf(stderr,"%d,",x[k]);fprintf(stderr,"]\n");std::exit(2);
   }
   for(int j=0;j<M;j++)y[j]+=dy[j];
  }
  return;
 }
 int y[M];std::copy(z,z+M,y);
 for(int a=0;a<=t;a++){
  x[i]=a;Bits f=fit;if(a<16)f.intersect(coord[i][a]);
  go(t-a,i+1,(w+R[i]*a)%16,y,f,sp||a==0);
  for(int j=0;j<M;j++)y[j]+=U[j][i];
 }
}
int main(int argc,char**argv){
 setup();int lo=argc>1?atoi(argv[1]):1,hi=argc>2?atoi(argv[2]):CAP;
 uint64_t total=0;
 for(int n=lo;n<=hi;n++){count=sparse=0;int z[M]={};for(int e=0;e<=1&&e<=n;e++){x[7]=e;for(int j=0;j<M;j++)z[j]=U[j][7]*e;Bits f=full;f.intersect(coord[7][e]);go(n-e,0,8*e,z,f,e==0);}total+=count;printf("%d %llu %llu %llu\n",n,(unsigned long long)count,(unsigned long long)sparse,(unsigned long long)total);fflush(stdout);}
}
```

Independent Python audit: save the exact JSON catalogs as data.json and cap.json, save the script as independent.py, then run python3 independent.py sweep.log. It independently enumerates the 128 raw ordinary supports and 22 orbits, regenerates primitive columns, checks dual constraints, all rank caps, small exact predecessor cases and per-length total census.

data.json:
```json
{"R":[1,2,3,4,5,6,9,8],"P":[[0,0,0,0,0,0,0,2],[0,0,0,0,2,1,0,0],[0,0,0,1,0,2,0,0],[0,0,0,2,0,0,0,1],[0,0,1,0,1,0,0,1],[0,0,1,1,0,0,1,0],[0,1,0,0,0,1,0,1],[0,1,0,0,1,0,1,0],[1,0,0,0,0,1,1,0],[0,0,0,0,0,1,2,1],[0,0,0,0,1,0,3,0],[0,0,0,4,0,0,0,0],[0,0,1,2,1,0,0,0],[0,0,2,0,2,0,0,0],[0,0,2,1,0,1,0,0],[0,1,0,1,2,0,0,0],[0,1,0,2,0,1,0,0],[0,1,1,0,1,1,0,0],[0,1,2,0,0,0,0,1],[0,2,0,0,0,2,0,0],[0,2,0,1,0,0,0,1],[0,2,1,0,0,0,1,0],[1,0,0,0,3,0,0,0],[1,0,0,1,1,1,0,0],[1,0,1,0,0,2,0,0],[1,0,1,1,0,0,0,1],[1,0,2,0,0,0,1,0],[1,1,0,0,1,0,0,1],[1,1,0,1,0,0,1,0],[2,0,0,0,0,1,0,1],[2,0,0,0,1,0,1,0],[0,0,0,0,0,4,0,1],[0,0,0,0,1,3,1,0],[0,0,0,0,3,0,1,1],[0,0,0,1,1,1,1,1],[0,0,0,1,2,0,2,0],[0,0,0,2,0,1,2,0],[0,0,1,0,0,2,1,1],[0,0,1,0,1,1,2,0],[0,0,2,0,0,0,2,1],[0,0,4,1,0,0,0,0],[0,1,0,0,0,2,2,0],[0,1,0,1,0,0,2,1],[0,1,1,0,0,0,3,0],[0,1,2,2,0,0,0,0],[0,1,3,0,1,0,0,0],[0,2,0,3,0,0,0,0],[0,2,1,1,1,0,0,0],[0,2,2,0,0,1,0,0],[0,3,0,0,2,0,0,0],[0,3,0,1,0,1,0,0],[0,4,0,0,0,0,0,1],[1,0,0,0,1,0,2,1],[1,0,0,1,0,0,3,0],[1,0,1,3,0,0,0,0],[1,0,2,1,1,0,0,0],[1,0,3,0,0,1,0,0],[1,1,0,2,1,0,0,0],[1,1,1,0,2,0,0,0],[1,1,1,1,0,1,0,0],[1,2,0,0,1,1,0,0],[1,2,1,0,0,0,0,1],[1,3,0,0,0,0,1,0],[2,0,0,1,2,0,0,0],[2,0,0,2,0,1,0,0],[2,0,1,0,1,1,0,0],[2,0,2,0,0,0,0,1],[2,1,0,0,0,2,0,0],[2,1,0,1,0,0,0,1],[2,1,1,0,0,0,1,0],[3,0,0,0,1,0,0,1],[3,0,0,1,0,0,1,0],[0,0,0,0,0,2,4,0],[0,0,0,1,0,0,4,1],[0,0,0,1,4,0,0,1],[0,0,0,2,3,0,1,0],[0,0,0,3,1,1,1,0],[0,0,1,0,0,0,5,0],[0,0,1,0,1,4,0,0],[0,0,1,0,4,0,1,0],[0,0,2,0,0,3,0,1],[0,0,2,0,1,2,1,0],[0,0,3,0,0,1,1,1],[0,0,3,0,1,0,2,0],[0,1,0,0,0,5,0,0],[0,1,0,3,0,0,2,0],[0,1,1,0,0,3,1,0],[0,1,2,0,0,1,2,0],[0,2,0,1,0,1,2,0],[0,2,4,0,0,0,0,0],[0,3,0,0,0,0,2,1],[0,3,2,1,0,0,0,0],[0,4,0,2,0,0,0,0],[0,4,1,0,1,0,0,0],[0,5,0,0,0,1,0,0],[1,0,0,0,1,3,0,1],[1,0,0,1,2,0,1,1],[1,0,0,2,1,0,2,0],[1,0,1,0,2,0,2,0],[1,0,5,0,0,0,0,0],[1,1,1,0,0,0,2,1],[1,1,3,1,0,0,0,0],[1,2,0,0,0,0,3,0],[1,2,1,2,0,0,0,0],[1,2,2,0,1,0,0,0],[1,3,0,1,1,0,0,0],[1,3,1,0,0,1,0,0],[2,0,0,1,0,0,2,1],[2,0,1,0,0,0,3,0],[2,0,2,2,0,0,0,0],[2,0,3,0,1,0,0,0],[2,1,0,3,0,0,0,0],[2,1,1,1,1,0,0,0],[2,1,2,0,0,1,0,0],[2,2,0,0,2,0,0,0],[2,2,0,1,0,1,0,0],[2,3,0,0,0,0,0,1],[3,0,0,2,1,0,0,0],[3,0,1,0,2,0,0,0],[3,0,1,1,0,1,0,0],[3,1,0,0,1,1,0,0],[3,1,1,0,0,0,0,1],[3,2,0,0,0,0,1,0],[4,0,0,0,0,2,0,0],[4,0,0,1,0,0,0,1],[4,0,1,0,0,0,1,0],[0,0,0,0,0,5,2,0],[0,0,0,3,0,0,4,0],[0,0,0,3,4,0,0,0],[0,0,1,0,0,3,3,0],[0,0,1,1,5,0,0,0],[0,0,2,0,0,1,4,0],[0,0,3,0,1,3,0,0],[0,0,4,0,0,2,0,1],[0,0,4,0,1,1,1,0],[0,0,5,0,0,0,1,1],[0,1,0,0,6,0,0,0],[0,1,0,1,0,1,4,0],[0,1,2,0,0,4,0,0],[0,1,3,0,0,2,1,0],[0,1,4,0,0,0,2,0],[0,2,0,0,0,0,4,1],[0,2,0,0,4,0,0,1],[0,3,0,2,0,0,2,0],[0,4,0,0,0,1,2,0],[0,5,2,0,0,0,0,0],[0,6,0,1,0,0,0,0],[1,0,0,3,2,0,1,0],[1,0,1,0,0,0,4,1],[1,1,0,0,0,0,5,0],[1,1,0,0,1,4,0,0],[1,3,3,0,0,0,0,0],[1,4,1,1,0,0,0,0],[1,5,0,0,1,0,0,0],[2,0,0,0,0,5,0,0],[2,0,0,3,0,0,2,0],[2,1,4,0,0,0,0,0],[2,2,0,0,0,0,2,1],[2,2,2,1,0,0,0,0],[2,3,0,2,0,0,0,0],[2,3,1,0,1,0,0,0],[2,4,0,0,0,1,0,0],[3,0,1,0,0,0,2,1],[3,0,3,1,0,0,0,0],[3,1,0,0,0,0,3,0],[3,1,1,2,0,0,0,0],[3,1,2,0,1,0,0,0],[3,2,0,1,1,0,0,0],[3,2,1,0,0,1,0,0],[4,0,0,3,0,0,0,0],[4,0,1,1,1,0,0,0],[4,0,2,0,0,1,0,0],[4,1,0,0,2,0,0,0],[4,1,0,1,0,1,0,0],[4,2,0,0,0,0,0,1],[5,0,0,0,1,1,0,0],[5,0,1,0,0,0,0,1],[5,1,0,0,0,0,1,0],[0,0,0,0,0,8,0,0],[0,0,0,0,6,0,2,0],[0,0,0,1,0,1,6,0],[0,0,1,0,0,6,1,0],[0,0,2,0,0,4,2,0],[0,0,3,0,0,2,3,0],[0,0,4,0,0,0,4,0],[0,0,5,0,1,2,0,0],[0,0,6,0,0,1,0,1],[0,0,6,0,1,0,1,0],[0,1,0,0,0,0,6,1],[0,1,4,0,0,3,0,0],[0,1,5,0,0,1,1,0],[0,2,0,2,0,0,4,0],[0,2,1,0,5,0,0,0],[0,3,0,0,0,1,4,0],[0,5,0,1,0,0,2,0],[0,8,0,0,0,0,0,0],[1,0,0,0,0,0,7,0],[1,6,1,0,0,0,0,0],[2,1,0,0,0,0,4,1],[2,4,2,0,0,0,0,0],[2,5,0,1,0,0,0,0],[3,0,0,0,0,0,5,0],[3,0,0,0,1,4,0,0],[3,2,3,0,0,0,0,0],[3,3,1,1,0,0,0,0],[3,4,0,0,1,0,0,0],[4,0,4,0,0,0,0,0],[4,1,0,0,0,0,2,1],[4,1,2,1,0,0,0,0],[4,2,0,2,0,0,0,0],[4,2,1,0,1,0,0,0],[4,3,0,0,0,1,0,0],[5,0,0,0,0,0,3,0],[5,0,1,2,0,0,0,0],[5,0,2,0,1,0,0,0],[5,1,0,1,1,0,0,0],[5,1,1,0,0,1,0,0],[6,0,0,0,2,0,0,0],[6,0,0,1,0,1,0,0],[6,1,0,0,0,0,0,1],[7,0,0,0,0,0,1,0],[0,0,0,0,0,0,8,1],[0,0,0,0,8,0,0,1],[0,0,0,1,7,0,1,0],[0,0,2,0,0,7,0,0],[0,0,3,0,0,5,1,0],[0,0,4,0,0,3,2,0],[0,0,5,0,0,1,3,0],[0,0,7,0,1,1,0,0],[0,0,8,0,0,0,0,1],[0,1,0,2,0,0,6,0],[0,1,6,0,0,2,0,0],[0,1,7,0,0,0,1,0],[0,2,0,0,0,1,6,0],[0,4,0,1,0,0,4,0],[0,7,0,0,0,0,2,0],[1,0,0,0,1,7,0,0],[2,0,0,0,0,0,6,1],[2,7,0,0,0,0,0,0],[3,5,1,0,0,0,0,0],[4,0,0,0,0,0,4,1],[4,3,2,0,0,0,0,0],[4,4,0,1,0,0,0,0],[5,1,3,0,0,0,0,0],[5,2,1,1,0,0,0,0],[5,3,0,0,1,0,0,0],[6,0,0,0,0,0,2,1],[6,0,2,1,0,0,0,0],[6,1,0,2,0,0,0,0],[6,1,1,0,1,0,0,0],[6,2,0,0,0,1,0,0],[7,0,0,1,1,0,0,0],[7,0,1,0,0,1,0,0],[8,0,0,0,0,0,0,1],[0,0,0,2,0,0,8,0],[0,0,0,2,8,0,0,0],[0,0,1,0,9,0,0,0],[0,0,4,0,0,6,0,0],[0,0,5,0,0,4,1,0],[0,0,6,0,0,2,2,0],[0,0,7,0,0,0,3,0],[0,0,9,0,1,0,0,0],[0,1,0,0,0,1,8,0],[0,1,8,0,0,1,0,0],[0,3,0,1,0,0,6,0],[0,6,0,0,0,0,4,0],[4,6,0,0,0,0,0,0],[5,4,1,0,0,0,0,0],[6,2,2,0,0,0,0,0],[6,3,0,1,0,0,0,0],[7,0,3,0,0,0,0,0],[7,1,1,1,0,0,0,0],[7,2,0,0,1,0,0,0],[8,0,0,2,0,0,0,0],[8,0,1,0,1,0,0,0],[8,1,0,0,0,1,0,0],[0,0,0,0,0,1,10,0],[0,0,6,0,0,5,0,0],[0,0,7,0,0,3,1,0],[0,0,8,0,0,1,2,0],[0,1,10,0,0,0,0,0],[0,2,0,1,0,0,8,0],[0,5,0,0,0,0,6,0],[6,5,0,0,0,0,0,0],[7,3,1,0,0,0,0,0],[8,1,2,0,0,0,0,0],[8,2,0,1,0,0,0,0],[9,0,1,1,0,0,0,0],[9,1,0,0,1,0,0,0],[10,0,0,0,0,1,0,0],[0,0,0,0,11,0,1,0],[0,0,8,0,0,4,0,0],[0,0,9,0,0,2,1,0],[0,0,10,0,0,0,2,0],[0,1,0,1,0,0,10,0],[0,4,0,0,0,0,8,0],[8,4,0,0,0,0,0,0],[9,2,1,0,0,0,0,0],[10,0,2,0,0,0,0,0],[10,1,0,1,0,0,0,0],[11,0,0,0,1,0,0,0],[0,0,0,1,0,0,12,0],[0,0,0,1,12,0,0,0],[0,0,10,0,0,3,0,0],[0,0,11,0,0,1,1,0],[0,3,0,0,0,0,10,0],[10,3,0,0,0,0,0,0],[11,1,1,0,0,0,0,0],[12,0,0,1,0,0,0,0],[0,0,12,0,0,2,0,0],[0,0,13,0,0,0,1,0],[0,2,0,0,0,0,12,0],[12,2,0,0,0,0,0,0],[13,0,1,0,0,0,0,0],[0,0,14,0,0,1,0,0],[0,1,0,0,0,0,14,0],[14,1,0,0,0,0,0,0],[0,0,0,0,0,0,16,0],[0,0,0,0,16,0,0,0],[0,0,16,0,0,0,0,0],[16,0,0,0,0,0,0,0]],"U":[[3,6,9,12,15,18,27,24],[6,12,18,24,30,36,6,24],[9,18,27,12,21,30,9,24],[9,18,27,36,21,6,33,24],[12,24,12,24,12,24,12,24],[12,24,24,12,12,24,12,24],[19,22,25,12,15,18,11,24],[27,6,33,12,39,18,3,24],[30,12,18,24,6,36,30,24],[33,18,3,36,21,6,9,24],[39,30,21,12,3,42,15,24]],"K":48}
```
cap.json:
```json
{"cap":102,"runs":[[15,15,15,14,14,13,13,9],[16,15,15,15,14,13,13,9],[16,15,15,15,14,14,13,9],[16,15,15,15,14,13,13,9],[16,15,15,15,14,13,13,9]],"runs0":[[15,15,15,14,14,13,13],[16,15,15,15,14,13,13],[16,15,15,15,14,14,13],[16,15,15,15,14,13,13],[16,15,15,15,14,13,13]]}
```
```python
from itertools import product
from math import gcd
from collections import Counter
import json,sys
D=json.load(open('data.json'));R=tuple(D['R']);K=D['K'];U=D['U'];P=[]
N=json.load(open('cap.json'))['cap']
units=[u for u in range(1,16) if gcd(u,16)==1]
A={tuple(sorted(r)) for r in product(*[(a,16-a) for a in range(1,8)])}
orbits={min(tuple(sorted(u*x%16 for x in r)) for u in units):{tuple(sorted(u*x%16 for x in r)) for u in units} for r in A}
assert len(A)==128 and len(orbits)==22 and Counter(map(len,orbits.values()))=={8:12,4:6,2:4} and sorted(orbits)[1]==R[:-1]
def vectors(n,i=0,p=()):
 if i==7:yield p+(n,)
 else:
  for k in range(n+1):yield from vectors(n-k,i+1,p+(k,))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def fits(p,x):return all(a<=b for a,b in zip(p,x))
for n in range(1,17):
 for x in vectors(n):
  if dot(x,R)%16==0 and not any(fits(p,x) for p in P):P.append(x)
assert P==[tuple(p) for p in D['P']]
assert all(dot(u,p)>=K for p in P for u in U)
def rank(A):
 from fractions import Fraction
 a=[list(map(Fraction,r)) for r in A];nr=0
 for j in range(8):
  k=next((k for k in range(nr,len(a)) if a[k][j]),None)
  if k is None:continue
  a[nr],a[k]=a[k],a[nr];r=a[nr]
  for k in range(nr+1,len(a)):
   f=a[k][j]/r[j]
   if f:a[k]=[x-f*y for x,y in zip(a[k],r)]
  nr+=1
 return nr
pure=[p for p in P if sum(p)==16];ord=[p for p in P if sum(p)<16]
assert len(pure)==4
runs=[]
for p in [None,*pure]:
 sel=[]
 for v in sorted(ord+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs.append(list(map(sum,sel)))
assert runs==json.load(open('cap.json'))['runs']
P0=[p for p in P if p[-1]==0];pure0=[p for p in P0 if sum(p)==16];ord0=[p for p in P0 if sum(p)<16]
runs0=[]
for p in [None,*pure0]:
 sel=[]
 for v in sorted(ord0+([p] if p else []),key=sum,reverse=True):
  if rank(sel+[v])>len(sel):sel.append(v)
 runs0.append(list(map(sum,sel)))
assert runs0==json.load(open('cap.json'))['runs0'] and max(map(sum,runs0))==N
print('Exact rank caps:',runs,'ordinary caps:',runs0,flush=True)
c=0
for n in range(1,13):
 for x in vectors(n):
  if x[-1]>1 or dot(x,R)%16:continue
  y=[dot(u,x) for u in U];z=min(y)//K
  assert any(fits(p,x) and all(dot(u,p)<=a-K*(z-1) for u,a in zip(U,y)) for p in P),x
  c+=1
print('Direct replay through 12:',c,flush=True)
a=[[0]*16 for _ in range(N+1)];a[0][0]=1
for r in R[:-1]:
 b=[v[:] for v in a]
 for n in range(1,N+1):
  for s in range(16):b[n][s]+=b[n-1][(s-r)%16]
 a=b
v=[a[0][0]]+[a[n][0]+a[n-1][8] for n in range(1,N+1)]
print('Census',sum(v[1:]),'fingerprint',v[1:8],'last four',v[-4:],flush=True)
if len(sys.argv)>1:
 counts=[tuple(map(int,l.split())) for l in open(sys.argv[1]) if l.strip()]
 assert all(x[1]==v[x[0]] for x in counts)
 assert counts[-1][3]==sum(v[1:counts[-1][0]+1])
 print('All primary sweep counts matched independently.',flush=True)
```


---

## Source: [mod16-floor-equality-counterexample.md](mod16-floor-equality-counterexample.md)

Source blob: `e202dcb430a7f346053d96f37c819371efaabd4d`.

# Modulo-16 configuration-LP floor equality fails: an exact six-entry counterexample

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite obstruction, not a claim of priority or external peer review.

## Theorem

Configuration-LP floor equality for arbitrary balanced multisets modulo 16 is false. Let
`X = {2,2,3,7,8,10}`.
Then the maximum number of nonempty zero-sum groups in an integer partition of X is I(X)=1, while the corresponding real configuration LP over primitive zero-sum multisets has optimum L(X)=2. Thus floor(L(X))−I(X)=1.

The counterexample lies in the third maximal opposite-free ordinary support orbit (ordinary representative {1,2,3,4,5,7,10} plus the self-inverse residue8); it does not contradict the independently certified first and second support orbit theorems, nor the completed moduli 10, 12, 13, 14, and 15.

## Integer optimum

The entries sum to 32, so the entire multiset is balanced modulo16. Every nonempty proper submultiset has positive sum strictly below32, and could be balanced only by having ordinary integer sum16.

No such submultiset exists. Split the entries into small entries {2,2,3,7} with total14 and large entries {8,10}. A submultiset containing neither large entry sums at most14; one containing both sums at least18. If it contains 8 but not10, it needs 8 from the small entries. The small entries excluding7 sum at most7; including7 would require another1, unavailable. If it contains10 but not8, it needs6 from the small entries. Including7 is impossible; from {2,2,3} the possible sums are {0,2,3,4,5,7}, not6. Therefore no proper nonempty balanced submultiset exists. X is itself primitive and I(X)=1.

## Exact LP optimum

Four primitive zero-sum atoms each have ordinary sum16:
- A={8,8}
- B={3,3,10}
- C={2,7,7}
- D={2,2,2,10}.

Every entry is positive, so no proper nonempty submultiset of any of these atoms can sum to16. Each is therefore primitive. Half of each atom reproduces the target multiplicities exactly:
`(A+B+C+D)/2 = X`,
where addition and scalar multiplication denote operations on residue count vectors. Their total LP coefficient is 2, yielding L(X)≥2.

Conversely, every primitive balanced atom with support in nonzero residues has ordinary integer sum a positive multiple of16 and hence at least16. Nonnegative LP coefficients preserving X cannot use residue0 or any other absent coordinate. Taking the dot product of the coordinate constraints with residue values and dividing by16 gives an upper bound L(X)≤32/16=2. Equivalently, the rational dual price y_r=r/16 on the present nonzero support is feasible. Therefore L(X)=2 exactly.

## Exact independent checks

The original exhaustive predecessor-test routine for orbit3 failed at X at length6 in its C++ forward enumeration, and an independent direct Python composition enumeration detected the same failed vector. A failed predecessor test alone need not be a counterexample: the dual set might not attain the true LP bound. Here the explicit primal fractional decomposition and exact residue-weighted dual bound above certify the optimum, and the subset proof certifies the integer optimum. No numerical optimization is needed for the theorem.

The following standalone Python standard-library verifier enumerates all 64 indexed subsets (equal entries are indexed separately); independently multiplies their generating polynomial; checks equality of all coefficients; and checks exact fractional atom multiplicities and the matching upper bound. Scope: this explicit configuration, not a minimum-counterexample claim over every possible support.

```python
from itertools import combinations
from collections import Counter
from fractions import Fraction
X=[2,2,3,7,8,10]
assert sum(X)==32
sums=Counter(sum(X[i] for i in range(len(X)) if k>>i&1) for k in range(1<<len(X)))
assert sum(sums.values())==64
assert sums[0]==sums[32]==1 and sums[16]==0
# independent multiplicity polynomial, integer coefficient at degree 16 is zero
p=[1]
for a in X:
 q=[0]*(len(p)+a)
 for i,c in enumerate(p):
  q[i]+=c;q[i+a]+=c
 p=q
assert [sums[i] for i in range(33)]==p and p[16]==0
atoms=[[8,8],[3,3,10],[2,7,7],[2,2,2,10]]
for a in atoms:
 assert sum(a)==16
 assert all(0<sum(s)<16 for k in range(1,len(a)) for s in combinations(a,k))
xlp=Counter()
for a in atoms:
 for r in a:xlp[r]+=Fraction(1,2)
assert xlp==Counter(X)
assert len(atoms)*Fraction(1,2)==Fraction(sum(X),16)==2
print('64 indexed subsets, 2 independent methods; coefficient histogram:',p)
print('I=1, L=2, floor(L)-I=1')
```

Expected output:

```text
64 indexed subsets, 2 independent methods; coefficient histogram: [1, 0, 2, 1, 1, 2, 0, 2, 1, 2, 4, 2, 5, 3, 2, 4, 0, 4, 2, 3, 5, 2, 4, 2, 1, 2, 0, 2, 1, 1, 2, 0, 1]
I=1, L=2, floor(L)-I=1
```


---

## Source: [mod16-scaled-gap-parity-obstruction.md](mod16-scaled-gap-parity-obstruction.md)

Source blob: `66445076b38d5d04d652e2819a0f3af1b0f33638`.

# An infinite scaled family of exact modulo-16 LP gaps: a face and parity certificate

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact algebraic obstruction, not a claim of external peer review or priority.

## Statement

Let X={2,2,3,7,8,10} and tX be the multiset formed by multiplying every count of X by any integer t≥1. The [six-entry counterexample](mod16-floor-equality-counterexample.md) proves I(X)=1 and L(X)=2. Here we prove the exact values for every scaling:
- L(tX)=2t.
- I(tX)=2t when t is even, and I(tX)=2t−1 when t is odd.

Hence infinitely many larger balanced multisets have an exact floor gap of one. This is not an unbounded-gap or all-multisets classification.

## A face certificate for the four atoms

Use support coordinate order S=(2,3,7,8,10), target count vector x=(2,1,1,1,1), and functional v=(2,3,−1,0,−6). Its dot product with x is zero. Every balanced nonempty group has positive ordinary sum at least16, so a partition into 2t groups of tX (which sums to32t) would force every group to have ordinary sum exactly16.

Enumerate all nonnegative integer vectors a satisfying S·a=16; each count is bounded by floor(16/S_j) independently. There are exactly eleven; the table lists each and its functional value.

| Atom a | v·a |
|---|---:|
| (0,0,0,2,0) | 0 |
| (0,2,0,0,1) | 0 |
| (0,3,1,0,0) | 8 |
| (1,0,2,0,0) | 0 |
| (1,2,0,1,0) | 8 |
| (2,4,0,0,0) | 16 |
| (3,0,0,0,1) | 0 |
| (3,1,1,0,0) | 8 |
| (4,0,0,1,0) | 8 |
| (5,2,0,0,0) | 16 |
| (8,0,0,0,0) | 16 |

All eleven are primitive as every entry is positive and the total is16. The four zero-value atoms are precisely the atoms A,B,C,D of the previous fractional cover; the others have strictly positive value. Because v·(tx)=0 and v is nonnegative on every possible group of ordinary sum16, any partition attaining 2t groups must use only the four zero-face atoms. They use residue8 only in the pair (0,0,0,2,0). Thus if t is odd, no such partition exists.

The half-weight primal cover from the base example scales to a real feasible solution of objective2t; the residue-weighted dual upper bound is also2t. For even t, taking t/2 copies of each of the four face atoms is an integer partition into2t groups. For odd t, use an even (t−1) part with 2(t−1) groups and one remaining copy of primitive X. This constructs 2t−1 groups, matching the obstruction. The formulas follow.

## Exact verification

The following standard-library enumerator bounds and enumerates every candidate coordinate, checks the face values, parity and exact fractional cover. It does not sample t; the proof above applies to all positive integers t.

```python
from itertools import product
from fractions import Fraction
S=(2,3,7,8,10);X=(2,1,1,1,1);v=(2,3,-1,0,-6)
dot=lambda a,b:sum(x*y for x,y in zip(a,b))
A=[a for a in product(*(range(16//s+1) for s in S)) if dot(a,S)==16]
F={a for a in A if dot(a,v)==0}
assert len(A)==11 and len(F)==4 and all(dot(a,v)>=0 for a in A)
assert dot(X,v)==0 and dot(X,S)==32
assert F=={(0,0,0,2,0),(0,2,0,0,1),(1,0,2,0,0),(3,0,0,0,1)}
assert all(a[3]%2==0 for a in F)
assert tuple(sum(Fraction(a[j],2) for a in F) for j in range(5))==X
for a in A:print(a,dot(a,v))
print('11 atoms; zero face precisely 4 atoms, X orthogonal, odd 8 multiplicity excludes odd t')
```

Expected output:

```text
(0, 0, 0, 2, 0) 0
(0, 2, 0, 0, 1) 0
(0, 3, 1, 0, 0) 8
(1, 0, 2, 0, 0) 0
(1, 2, 0, 1, 0) 8
(2, 4, 0, 0, 0) 16
(3, 0, 0, 0, 1) 0
(3, 1, 1, 0, 0) 8
(4, 0, 0, 1, 0) 8
(5, 2, 0, 0, 0) 16
(8, 0, 0, 0, 0) 16
11 atoms; zero face precisely 4 atoms, X orthogonal, odd 8 multiplicity excludes odd t
```


---

## Source: [mod16-minimum-counterexample-length.md](mod16-minimum-counterexample-length.md)

Source blob: `fcf62d7f32b0e98c3eb37ced9d97170666738d55`.

# Six is the minimum configuration-LP floor-gap length in modulus 16

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural theorem. No claim of external priority.

## Statement

For every cyclic group \(\mathbb Z/m\mathbb Z\), \(m\ge2\), and every balanced multiset \(X\) of at most five residues, the maximum integer zero-sum partition count \(I(X)\) equals the floor of its primitive-zero-sum configuration LP optimum \(L(X)\). For modulus 16 this length threshold is sharp: \(X=\{2,2,3,7,8,10\}\) has \(I(X)=1\) and \(L(X)=2\). Hence the smallest floor-gap counterexample length in modulus 16 is exactly six. No computation or assumption about larger moduli is needed for this lower bound.

Here an atom is a nonempty zero-sum multiset with no proper nonempty zero-sum submultiset; the LP is \(\max\sum_A z_A\) subject to nonnegative real coefficients and \(\sum_Az_A A=X\), with multiset addition interpreted coordinatewise. The integer optimum uses nonnegative integral coefficients. Every nonempty balanced multiset can be partitioned into atoms by successively removing an inclusion-minimal nonempty zero-sum submultiset. The atom list is finite: distinct successive prefix sums of any ordering of an atom, before its final sum, show its length is at most \(m\).

## Exact extraction of easy groups

Every zero residue is necessarily a singleton atom, so removing all zero residues subtracts the same integer from both optima.

Let \(P=\{r,-r\}\) for nonzero \(r\ne-r\). In an optimal integer atom partition maximizing the count of \(P\), suppose this count is below \(\min(x_r,x_{-r})\). There must be atoms other than \(P\) containing \(r\) and \(-r\) respectively. They are distinct, since an atom containing both is necessarily \(P\). Replace those two atoms by \(P\) and an atom partition of the balanced remainder of their union. The remainder is nonempty since neither atom is a singleton. This creates at least two groups, with strictly more copies of \(P\), contradicting the optimum choice.

The LP analogue maximizes the coefficient of \(P\) among optimal solutions, which exist because the feasible region is nonempty and compact (each atom has positive length, so each coefficient is at most the total multiset length). If the coefficient is below \(\min(x_r,x_{-r})\), choose positive coefficients on atoms \(A,B\ne P\) containing the two respective residues. Replace \(\delta\) of each by \(\delta\) of \(P\) and \(\delta\) of each atom in a fixed partition of \(A+B-P\), with \(\delta>0\) no larger than the two original coefficients. This maintains all coordinate constraints, cannot decrease the objective, and increases the coefficient of \(P\), a contradiction.

Consequently removing all \(\min(x_r,x_{-r})\) inverse pairs subtracts exactly that count from both optima. Indeed an optimal solution containing that many pairs restricts to a feasible residual solution; conversely any residual solution extends by the removed pairs. Repeat over all inverse pairs of distinct nonzero residues.

In an even cyclic group let \(h=m/2\) be its unique nonzero self-inverse residue, and \(P_h=\{h,h\}\). An integer optimum maximizing the count of \(P_h\) has exactly \(\lfloor x_h/2\rfloor\) copies by the same exchange: if fewer, there are at least two remaining copies of \(h\), in distinct atoms other than \(P_h\), and those atoms can be replaced by \(P_h\) plus a partition of their nonempty balanced remainder.

The LP may use half-integral pair coefficients. Among optimal LP solutions maximizing the coefficient of \(P_h\), if it is below \(x_h/2\), there is an atom \(A\ne P_h\) with positive coefficient containing exactly one \(h\). Remove \(2\delta\) of \(A\) and add \(\delta\) of \(P_h\) and \(\delta\) of each atom in a partition of the nonempty balanced multiset \(2A-P_h\). Choosing \(0<2\delta\le z_A\) preserves feasibility, cannot decrease the LP objective, and increases the pair coefficient. Thus an optimal LP uses \(x_h/2\) copies. Removing the integer count \(\lfloor x_h/2\rfloor\) from this optimum is feasible and establishes additive equality for this extraction as well.

After these extractions, the balanced remainder \(Y\) has neither zero residues nor ordinary inverse pairs, and contains at most one copy of \(h\) when \(m\) is even. Its length \(n\) is at most the original length. If \(k\) groups were extracted, then \(I(X)=k+I(Y)\) and \(L(X)=k+L(Y)\).

## Length bound for the remainder

No positive LP coefficient can occur on an atom using a residue absent from \(Y\), by the coordinate constraints and nonnegativity. Let \(p\) denote the LP coefficient of \(P_h\), or zero if \(h\) is absent or the group is odd. All used atoms other than \(P_h\) have length at least three. Summing the coordinate constraints gives

\[
n\ge 2p+3(L-p)=3L-p,
\]

where \(L\) denotes the objective of any feasible LP solution. Since the remaining multiset has at most one \(h\), \(p\le1/2\). Therefore for \(n\le5\),

\[
L(Y)\le (n+1/2)/3\le 11/6<2.
\]

When no self-inverse residue remains, the stronger upper bound is \(n/3\). If \(Y\) is empty its optima both vanish. Otherwise a balanced \(Y\) has an integer atom partition, so \(1\le I(Y)\le L(Y)<2\), proving \(I(Y)=\lfloor L(Y)\rfloor=1\). Exact extraction gives the theorem for the original multiset.

More generally this argument gives a length-dependent LP upper bound on every opposite-free reduced cyclic multiset, not merely those of length at most five.

## Sharpness at six in modulus 16

Let \(X=\{2,2,3,7,8,10\}\). Its ordinary sum is 32. A proper nonempty zero-sum submultiset must have ordinary sum 16. The subset sums of \(\{2,2,3,7\}\) are \(\{0,2,3,4,5,7,9,10,11,12,14\}\): they contain neither 8 nor 6. A subset containing neither 8 nor 10 has sum at most 14, while one containing both has sum at least 18. No subset therefore has sum 16; \(X\) is an atom and \(I(X)=1\).

The four atoms
\[
\{8,8\},\quad \{3,3,10\},\quad \{2,7,7\},\quad \{2,2,2,10\}
\]
each sum to 16. Half of each reproduces \(X\) and yields LP value 2. Every used atom has ordinary sum at least 16, so residue-weighted summation of the LP constraints gives \(L(X)\le 32/16=2\). Thus \(L(X)=2\).

The universal five-entry theorem and this exact witness together prove minimum length six for modulus 16. This does not assert that every modulus has a six-entry counterexample, nor classify all such configurations.

## Reproduction

The structural length bound above is a complete mathematical proof; no finite enumeration is needed for that part. For the six-entry witness, the following standalone Python check uses exact integer and rational arithmetic.

```python
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
X=(2,2,3,7,8,10)
assert sum(X)==32
assert all(sum(s)%16 for k in range(1,6) for s in combinations(X,k))
A=[(8,8),(3,3,10),(2,7,7),(2,2,2,10)]
x=Counter()
for a in A:
    assert sum(a)==16 and all(0<r<16 for r in a)
    for r in a:x[r]+=F(1,2)
assert x==Counter(X)
assert len(A)*F(1,2)==F(sum(X),16)==2
print("minimum mod16 floor-gap counterexample length = 6")
```


---

## Source: [lock-conditioned-parity-matching.md](lock-conditioned-parity-matching.md)

Source blob: `065f394c2edcf9ab458f70c4681a52d9c2aa1e38`.

# Exact lock-conditioned parity-moment matching for signed integer ranking

**Group 13 — working paper, December 24, 2026.** Finite integer-optimal projection selection and bounded synthetic computational verification. No novelty, peer-review, or broader optimizer claim.

## Abstract

For signed-pair projection lower bounds, fixed coordinate pairings can obscure correlation induced by additive locks. We derive an exact conditional-moment formula for choosing a pairing and a sign on every pair so as to maximize total sharp parity-corrected lower-bound capture across a finite feasible correction set. The moments and parity correlations can be computed using signature strata, without enumerating candidate tuples. After an exact weighted perfect matching on the coordinate graph, the resulting projection still gives an admissible lower bound separately for each feasible integer residual. This optimizes average bound capture, **not** the number of surviving candidates nor wall time. Independent direct exhaustive checks on 84 synthetic fixtures validate the conditional moments and all 420 policy minima. The exact matching method's group timing medians were slower than eager ranking in 14/14 groups; no performance improvement claim follows.

## 1. Setting and known elementary projection bound

We extend the preceding signed-pair paper (signed-pair-lattice-projection.md). Let r be a fixed integer vector of even dimension d, and let A,B,C be finite correction libraries of indexed integer vectors. A triple is feasible iff additive integer signatures of its three corrections sum to zero. Write X=r+a+b+c for its residual and N for the number of feasible indexed triples; duplicates in a library remain distinct indices. If N=0, the ranking problem is infeasible and no conditional probability is defined. For N>0 use the uniform distribution on the feasible indexed triples.

For integer coordinates x_i,x_j and chosen sign s in {-1,+1}, put z=x_i+s x_j. The exact attainable minimum x_i²+x_j² among unrestricted integer pairs consistent with z is h(z)=(z²+(z mod 2))/2: the complementary coordinate x_i-s x_j must have the same parity as z, and a complementary value of zero or one achieves the minimum. The formula is valid for negative z with the nonnegative parity remainder. Summing h over any disjoint complete pairing yields a valid energy lower bound on each residual. Attainability is solely with respect to these observables; actual feasible library tuples may not attain it.

## 2. Exact conditional moments without tuple enumeration

Define integer arrays

    M = sum_feasible X X^T
    C = sum_feasible e(X)e(X)^T,   e_i(X)=(-1)^X_i.

For clarity, call the parity matrix P rather than C when C also denotes the third library. Group each library into strata by its original correction signature. Fold r into every vector of the first library for moment computations only; do not alter the original lock labels. For each stratum T let n_T be its size, S_T the vector sum, Q_T=sum_(u in T)uu^T, and H_T=sum_(u in T)e(u)e(u)^T.

Take any compatible stratum triple U,V,W with sizes n_U,n_V,n_W. Expansion of (u+v+w)(u+v+w)^T and distributivity give the contribution

    N_uvw = n_U n_V n_W,
    M_uvw = n_V n_W Q_U + n_U n_W Q_V + n_U n_V Q_W
        + n_W(S_U S_V^T + S_V S_U^T)
        + n_V(S_U S_W^T + S_W S_U^T)
        + n_U(S_V S_W^T + S_W S_V^T).

Parity multiplicativity e(u+v+w)=e(u)⊙e(v)⊙e(w) gives P_uvw=H_U⊙H_V⊙H_W, where ⊙ is elementwise multiplication. Sum these formulas over compatible stratum triples only; their domains partition all feasible indexed triples, proving the identities. There is no approximation, sampling, or independence claim after conditioning. The factorization uses independence *within a stratum triple's Cartesian product*, not independence of feasible corrections overall. The unconditional moment baseline instead puts every entry of each library into a single compatible stratum, ignoring the lock.

## 3. The exact pairing/sign optimum

Let i,j be two distinct coordinates. The total sharp projected energy bound contributed by this pair over feasible residuals is

    sum_feasible h(X_i + s X_j)
       = (2M_ii + 2M_jj + 4s M_ij + N - P_ij)/4.

Proof: the square contributes M_ii+M_jj+2sM_ij. The odd-parity count is (N-P_ij)/2, since x_i+x_j and x_i-x_j have identical parity. Divide their sum by two. Thus the maximizing sign is +1 if M_ij≥0 and -1 otherwise; both signs tie if M_ij=0. Set

    w_ij = 4|M_ij| + N - P_ij.

Since every pairing uses every coordinate once, the total lower-bound capture over all feasible indexed triples with best signs equals

    (2 tr(M) + sum_(i,j) in pairing w_ij)/4.

Consequently exact maximum total capture among all signed complete disjoint pairings is a maximum-weight perfect matching in the complete graph of d coordinates. The parity term genuinely contributes to pairing weights even when a second-moment-only matching is indifferent. For example take four residuals (±1,±1,0,0) with the first two signs independently enumerated. Every off-diagonal second moment vanishes, so a moment-only matching is indifferent. Yet pairing (1,2),(3,4) in one-based indices gives total capture 4 (either fixed sign on pair 1,2), while pairing (1,3),(2,4) gives capture 8, exactly the total full residual energy. The parity-aware weights select the latter cross pairing. This follows directly by enumerating the four residuals. Divide by N to obtain the conditional expectation. This optimization is only over signed disjoint pair projections; richer observables could be stronger.

A finite exact mask DP proves a globally optimal solution for d=16 in this experiment. For remaining coordinate set S, fix its least element i and compute

    F(S)=max over j in S minus {i} of [w_ij + F(S minus {i,j})],
    F(empty)=0.

Every perfect matching pairs i with exactly one such j, giving the recurrence, and conversely each transition extends a matching of the smaller set. Resolve equal weights by lexicographically smallest ordered pair list. The program also verifies this DP independently against full recursive matching enumeration on 64 symmetric integer-weight dimension-eight fixtures (105 pairings each). No global optimizer or polynomial-time implementation claim is needed; the mask recurrence has exponential worst-case state count. Greedy sorts by the largest available edge weight and is feasible but need not be optimal.

## 4. Exact ranking and independent verification

For an actual fixed incumbent with exact energy c, discard a feasible indexed triple only if its projection lower bound strictly exceeds c. All ties remain. The remaining exact scores use the Gram expansion, and lexicographic tie-breaking is maintained. The initial incumbent is a deterministic feasible candidate selected by the independent-term scores; this seed is scored exactly once. Because the cutoff is fixed across all compared policies, differences in survivor counts arise from projection choices alone, not different incumbent schedules. No dominance claim extends to arbitrary changing cutoffs.

The synthetic benchmark uses dimension 16 integer vectors, 24 or 64 candidates per library, and seven constructed modes (dense, block-aligned, pair-opposed, scrambled-opposed, scrambled-aligned, sparse-unit, mixed). The lock is the sum of the original three corrections in the first four coordinates. Six seeds per size/mode yield 84 fixtures. A direct independent reference forms all Cartesian triples in slices, checks the raw lock from coordinates, accumulates exact direct residual moments M and P, computes every feasible full squared energy, and directly checks every policy's projection lower bound and total capture against its formula. It verifies M and P for every fixture and proves exact agreement of all five policy minima, including infeasible cases. In total 11,590,656 raw lock checks and 2,585,786 feasible residuals were independently checked. Integer magnitudes are bounded: inputs at most 5 in magnitude, residuals at most 20, and total candidate triples at most 64³; displayed moment and score computations fit int64 exactly at these tested bounds.

The five policies are: eager, unconditional adjacent (best signs from unconditional moments), conditional adjacent (best signs from exact feasible moments), conditional greedy (greedy pairing with exact feasible weights), conditional exact matching (mask DP). All use the same score expansion, exact lock join, and common seed. Exact matching captures at least as much total bound as the other three screening policies on every fixture. It strictly improves total capture relative to greedy in 28 fixtures. However total capture is a linear surrogate, not an ordered survivor statistic: larger total capture does not necessarily reduce exact score count under a particular cutoff. No such monotonicity is asserted.

## 5. Measurements and limitations

| Group | eager exact scores | unconditional adjacent | conditional adjacent | greedy | exact matching | group median full wall µs in same order |
|---|---:|---:|---:|---:|---:|---|
| 24_dense | 2,763 | 2,167 | 2,111 | 1,947 | 1,901 | 490.3 / 877.2 / 5987.9 / 5916.5 / 14558.4 |
| 24_block_aligned | 5,742 | 2,654 | 2,654 | 2,654 | 2,654 | 758.6 / 1191.1 / 4002.0 / 4155.4 / 12637.8 |
| 24_pair_opposed | 82,944 | 12,961 | 12,961 | 12,961 | 12,961 | 8527.9 / 11209.8 / 11986.6 / 12440.4 / 19559.4 |
| 24_scrambled_opposed | 3,525 | 1,782 | 1,694 | 781 | 781 | 473.2 / 844.2 / 5091.8 / 5386.1 / 16511.2 |
| 24_scrambled_aligned | 2,737 | 1,249 | 1,169 | 775 | 775 | 442.3 / 792.5 / 6545.4 / 6486.6 / 14505.1 |
| 24_sparse_unit | 21,165 | 1,749 | 1,662 | 878 | 757 | 2226.4 / 2880.2 / 3487.6 / 3568.9 / 10970.2 |
| 24_mixed | 8,986 | 4,688 | 3,838 | 2,564 | 2,500 | 1129.7 / 1569.7 / 2946.3 / 3266.9 / 11592.8 |
| 64_dense | 56,685 | 39,571 | 38,609 | 36,506 | 36,290 | 8159.6 / 9573.1 / 27873.2 / 24664.6 / 35136.8 |
| 64_block_aligned | 108,530 | 32,982 | 32,982 | 32,982 | 32,982 | 13733.8 / 18310.7 / 22591.6 / 22844.1 / 30626.7 |
| 64_pair_opposed | 1,572,864 | 307,503 | 307,503 | 307,503 | 307,503 | 166557.3 / 218208.6 / 231926.7 / 221385.5 / 227955.3 |
| 64_scrambled_opposed | 65,023 | 38,084 | 36,923 | 16,005 | 16,005 | 6791.0 / 7707.3 / 20921.1 / 21257.3 / 28397.5 |
| 64_scrambled_aligned | 53,310 | 27,182 | 24,604 | 16,946 | 16,946 | 5974.9 / 8347.9 / 22066.6 / 25416.1 / 36264.3 |
| 64_sparse_unit | 436,585 | 40,015 | 38,605 | 24,179 | 23,413 | 44858.8 / 52341.1 / 52449.8 / 54625.8 / 61560.6 |
| 64_mixed | 164,927 | 77,111 | 64,610 | 44,807 | 44,512 | 15804.1 / 19958.0 / 21869.7 / 21549.6 / 30193.0 |

Total exact score counts (same order): [2585786, 589698, 569925, 501488, 499980]. Total lower-bound capture (summed over tested feasible tuples; four screening policies in order): [1043265212, 1050173146, 1078694548, 1078941540]. Mask DP states (same policy order): [0, 0, 0, 0, 134148]. Timing wins versus eager across matched individual fixtures: [0, 8, 5, 4, 1]. Timing measures the full Python/NumPy solve, including signature groups, actual feasible join, moment selection, matching, projection, and final scoring. Three order-rotated repeats per fixture; report medians per fixture and then per group. Shared-host timing is descriptive only.

The conditional moment strategy must enumerate compatible stratum triples and compute matrix contributions; when feasible joins are small or signatures have many groups, this overhead can dominate. The mask DP adds further overhead. Scrambled structured fixtures are deliberate demonstrations; they do not imply typical-workload gains. Greedy can approach exact matching on structured banks. No live optimizer, model, or external system was used. These exact finite synthetic certificates do not demonstrate actual speed, general numerical superiority, or changes to any matrix multiplication exponent.

## 6. Reproduction and evidence

Save the following script as verify.py and run `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python verify.py > results.json`. It uses NumPy; timing varies while mathematical counts remain deterministic. The independently grounded direct oracle and full matching check are included.

```python
#!/usr/bin/env python3
"""Exact lock-conditioned parity-moment matching for integer ranking."""
import os,time,json,statistics,itertools,functools
os.environ.setdefault('OPENBLAS_NUM_THREADS','1');os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np
D=16
MODES=('dense','block_aligned','pair_opposed','scrambled_opposed','scrambled_aligned','sparse_unit','mixed')
def generate(mode,n,seed):
    rng=np.random.default_rng(seed);r=rng.integers(-3,4,size=D,dtype=np.int64)
    if mode=='dense':vs=[rng.integers(-5,6,size=(n,D),dtype=np.int64) for _ in range(3)]
    elif mode in ('block_aligned','scrambled_aligned'):
        r=np.repeat(rng.integers(-3,4,size=D//4,dtype=np.int64),4)
        vs=[np.repeat(rng.integers(-5,6,size=(n,D//4),dtype=np.int64),4,axis=1) for _ in range(3)]
    elif mode in ('pair_opposed','scrambled_opposed'):
        q=rng.integers(-3,4,size=D//2,dtype=np.int64);r=np.stack((q,-q),axis=1).ravel()
        vs=[]
        for _ in range(3):
            q=rng.integers(-5,6,size=(n,D//2),dtype=np.int64);vs.append(np.stack((q,-q),axis=2).reshape(n,D))
    elif mode=='sparse_unit':
        r=rng.integers(-1,2,size=D,dtype=np.int64)
        vs=[rng.integers(-1,2,size=(n,D),dtype=np.int64)*(rng.random((n,D))<.3) for _ in range(3)]
    elif mode=='mixed':
        vs=[]
        for _ in range(3):
            q=np.repeat(rng.integers(-3,4,size=(n,D//4),dtype=np.int64),4,axis=1)
            z=rng.integers(-2,3,size=(n,D//2),dtype=np.int64);vs.append(q+np.stack((z,-z),axis=2).reshape(n,D))
    else:raise ValueError(mode)
    if mode.startswith('scrambled'):
        perm=rng.permutation(D);r=r[perm];vs=[v[:,perm] for v in vs]
    return r,vs
def groups(v):
    out={}
    for i,s in enumerate(v[:,:4].sum(axis=1)):out.setdefault(int(s),[]).append(i)
    return out
def compatible(gs):
    a,b,c=gs
    for sa,A in a.items():
        for sb,B in b.items():
            sc=-sa-sb
            if sc in c:yield (sa,sb,sc),(A,B,c[sc])
def join(gs):
    out=[(i,j,k) for _,(A,B,C) in compatible(gs) for i in A for j in B for k in C]
    ids=np.array(out,dtype=np.int64).reshape(-1,3)
    return ids[np.lexsort((ids[:,2],ids[:,1],ids[:,0]))] if len(ids) else ids
def stats(v,gs):
    ans={}
    for s,ids in gs.items():
        x=v[ids];parity=1-2*(x%2)
        ans[s]=(len(ids),x.sum(axis=0),x.T@x,parity.T@parity)
    return ans
def moments(r,vs,gs):
    # Fold r into first family, but keep original correction lock signatures.
    T=[stats(v,g) for v,g in zip([vs[0]+r,vs[1],vs[2]],gs)]
    M=np.zeros((D,D),dtype=np.int64);C=M.copy();N=0;gcount=0
    for signatures,_ in compatible(gs):
        a,b,c=[T[j][s] for j,s in enumerate(signatures)]
        na,sa,qa,pa=a;nb,sb,qb,pb=b;nc,sc,qc,pc=c
        N+=na*nb*nc;gcount+=1
        M+=nb*nc*qa+na*nc*qb+na*nb*qc
        M+=nc*(np.outer(sa,sb)+np.outer(sb,sa))
        M+=nb*(np.outer(sa,sc)+np.outer(sc,sa))
        M+=na*(np.outer(sb,sc)+np.outer(sc,sb))
        C+=pa*pb*pc
    return N,M,C,gcount
def matching(W):
    d=len(W)
    @functools.lru_cache(None)
    def dp(mask):
        if not mask:return (0,())
        a=(mask&-mask).bit_length()-1;rest=mask^(1<<a);best=None
        for b in range(a+1,d):
            if rest>>b&1:
                value,pairs=dp(rest^(1<<b));cand=(value+int(W[a,b]),((a,b),)+pairs)
                if best is None or cand[0]>best[0] or (cand[0]==best[0] and cand[1]<best[1]):best=cand
        return best
    v,p=dp((1<<d)-1);return v,p,dp.cache_info().currsize
def greedy(W):
    remaining=set(range(len(W)));pairs=[]
    while remaining:
        a,b=min(itertools.combinations(sorted(remaining),2),key=lambda t:(-int(W[t]),t))
        remaining.remove(a);remaining.remove(b);pairs.append((a,b))
    return tuple(sorted(pairs))
def plan(M,C,N,policy):
    W=4*np.abs(M)+N-C
    p=tuple((a,a+1) for a in range(0,D,2));states=0
    if policy=='greedy':p=greedy(W)
    if policy=='matched':_,p,states=matching(W)
    a,b=np.array(p).T;sg=np.where(M[a,b]>=0,1,-1)
    return a,b,sg,states,int(sum(W[i,j] for i,j in p))
def projected(x,a,b,sg):return x[...,a]+sg*x[...,b]
def lower(x):return np.sum((x*x+x%2)//2,axis=-1)
def direct(r,vs,plans,M,C,N):
    X=[];best=None;count=0;B=vs[1][:,None,:]+vs[2][None,:,:]
    M2=np.zeros((D,D),dtype=np.int64);C2=M2.copy()
    sums={p:0 for p in plans}
    for i,a in enumerate(vs[0]):
        q=a+B;mask=q[:,:,:4].sum(axis=2)==0
        if not mask.any():continue
        x=(r+q)[mask];vals=np.sum(x*x,axis=1);j,k=np.argwhere(mask)[int(np.argmin(vals))]
        item=(int(vals.min()),(i,int(j),int(k)));best=item if best is None else min(item,best)
        count+=len(x);M2+=x.T@x;P=1-2*(x%2);C2+=P.T@P
        for name,(a,b,sg,_,w) in plans.items():
            L=lower(projected(x,a,b,sg));assert np.all(L<=vals);sums[name]+=int(L.sum())
    assert N==count and np.array_equal(M,M2) and np.array_equal(C,C2)
    for name,(a,b,sg,_,w) in plans.items():
        # Expected bounds exact, use actual sign here (unconditional may differ).
        expected4=2*int(np.trace(M))+sum(4*int(s)*int(M[i,j])+N-int(C[i,j]) for i,j,s in zip(a,b,sg))
        assert 4*sums[name]==expected4
    return best,count,sums
def solve(r,vs,policy):
    gs=list(map(groups,vs));ids=join(gs);n=len(ids)
    if not n:return None,0,0,0,0,0
    costs=[2*(v@r)+np.sum(v*v,axis=1) for v in vs];E=int(r@r)
    G={(i,j):vs[i]@vs[j].T for i,j in itertools.combinations(range(3),2)}
    def score(js):return E+sum(costs[i][js[:,i]] for i in range(3))+2*sum(G[i,j][js[:,i],js[:,j]] for i,j in G)
    def arg(vals,js):
        p=int(np.argmin(vals));return int(vals[p]),tuple(map(int,js[p]))
    if policy=='eager':return arg(score(ids),ids),n,0,0,0,0
    p=int(np.argmin(sum(costs[i][ids[:,i]] for i in range(3))));seed=ids[p:p+1];old=arg(score(seed),seed);ids=np.delete(ids,p,axis=0)
    if policy=='unconditional':
        g=[{0:list(range(len(v)))} for v in vs];N,M,C,gcount=moments(r,vs,g)
    else:N,M,C,gcount=moments(r,vs,gs)
    a,b,sign,states,w=plan(M,C,N,policy)
    P=[projected(v,a,b,sign) for v in vs];z=projected(r,a,b,sign)+sum(P[i][ids[:,i]] for i in range(3))
    work=z.size;ids=ids[lower(z)<=old[0]]
    return (old if not len(ids) else min(old,arg(score(ids),ids))),len(ids)+1,work,gcount,states,w
def brute_match(W,remaining):
    if not remaining:yield 0,();return
    a=remaining[0]
    for b in remaining[1:]:
        for v,p in brute_match(W,tuple(i for i in remaining if i not in (a,b))):
            yield v+int(W[a,b]),((a,b),)+p
def verify_matching():
    for seed in range(64):
        W=np.random.default_rng(seed).integers(-10,11,size=(8,8),dtype=np.int64);W=W+W.T
        v,p,_=matching(W);assert (v,p)==min(brute_match(W,tuple(range(8))),key=lambda t:(-t[0],t[1]))
    return 64
def main():
    pol=('eager','unconditional','adjacent','greedy','matched');out={}
    for n in (24,64):
        for mode in MODES:
            O=[];timing=[];capture=[];gaps=[];none=0
            for seed in range(6):
                r,vs=generate(mode,n,30518+seed);gs=list(map(groups,vs));N,M,C,gcount=moments(r,vs,gs)
                NA,MA,CA,_=moments(r,vs,[{0:list(range(len(v)))} for v in vs])
                pp={p:plan(*( (MA,CA,NA) if p=='unconditional' else (M,C,N)),p)for p in pol[1:]}
                best,count,sums=direct(r,vs,pp,M,C,N);none+=best is None
                assert sums['matched']>=max(sums.values())
                capture.append([sums[p] for p in pol[1:]])
                gaps.append(sums['matched']-sums['greedy'])
                x=[solve(r,vs,p)for p in pol];assert all(a[0]==best for a in x) and x[0][1]==count
                times={p:[] for p in pol}
                for rep in range(3):
                    rot=(seed+rep)%len(pol)
                    for p in pol[rot:]+pol[:rot]:
                        t=time.perf_counter_ns();o=solve(r,vs,p);dt=time.perf_counter_ns()-t
                        assert o==x[pol.index(p)];times[p].append(dt)
                O.append(x);timing.append([statistics.median(times[p])/1000 for p in pol])
            out[f'{n}_{mode}']={'fixtures':len(O),'infeasible':none,'scores':[sum(x[i][1] for x in O) for i in range(len(pol))],'projection_components':[sum(x[i][2] for x in O)for i in range(len(pol))],'compatible_signature_classes':[sum(x[i][3] for x in O)for i in range(len(pol))],'matching_states':[sum(x[i][4] for x in O)for i in range(len(pol))],'total_bound_capture':[sum(x[i] for x in capture)for i in range(len(pol)-1)],'matched_strictly_beats_greedy_capture':sum(g>0 for g in gaps),'median_fixture_wall_us':[round(statistics.median(t[i]for t in timing),2)for i in range(len(pol))],'matched_fixture_wins_vs_eager':[sum(t[i]<t[0] for t in timing)for i in range(len(pol))]}
            with open("checkpoint.json","w") as f:json.dump(out,f,indent=2)
    print(json.dumps({'dimension':D,'numpy':np.__version__,'fixtures':84,'tuple_checks':42*(24**3+64**3),'policies':pol,'matching_brute_checks':verify_matching(),'groups':out},indent=2))
if __name__=='__main__':main()
```

Recorded output:

```json
{
  "dimension": 16,
  "numpy": "2.3.5",
  "fixtures": 84,
  "tuple_checks": 11590656,
  "policies": [
    "eager",
    "unconditional",
    "adjacent",
    "greedy",
    "matched"
  ],
  "matching_brute_checks": 64,
  "groups": {
    "24_dense": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        2763,
        2167,
        2111,
        1947,
        1901
      ],
      "projection_components": [
        0,
        22056,
        22056,
        22056,
        22056
      ],
      "compatible_signature_classes": [
        0,
        6,
        728,
        728,
        728
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        791151,
        817305,
        906893,
        918721
      ],
      "matched_strictly_beats_greedy_capture": 6,
      "median_fixture_wall_us": [
        490.33,
        877.16,
        5987.86,
        5916.5,
        14558.39
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_block_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        5742,
        2654,
        2654,
        2654,
        2654
      ],
      "projection_components": [
        0,
        45888,
        45888,
        45888,
        45888
      ],
      "compatible_signature_classes": [
        0,
        6,
        397,
        397,
        397
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        2381004,
        2381004,
        2381004,
        2381004
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        758.57,
        1191.11,
        4002.01,
        4155.43,
        12637.83
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_pair_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        82944,
        12961,
        12961,
        12961,
        12961
      ],
      "projection_components": [
        0,
        663504,
        663504,
        663504,
        663504
      ],
      "compatible_signature_classes": [
        0,
        6,
        6,
        6,
        6
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        43904352,
        43904352,
        43904352,
        43904352
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        8527.91,
        11209.77,
        11986.58,
        12440.38,
        19559.39
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        1
      ]
    },
    "24_scrambled_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        3525,
        1782,
        1694,
        781,
        781
      ],
      "projection_components": [
        0,
        28152,
        28152,
        28152,
        28152
      ],
      "compatible_signature_classes": [
        0,
        6,
        621,
        621,
        621
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        1098358,
        1140150,
        1711306,
        1711306
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        473.22,
        844.19,
        5091.81,
        5386.12,
        16511.21
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_scrambled_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        2737,
        1249,
        1169,
        775,
        775
      ],
      "projection_components": [
        0,
        21848,
        21848,
        21848,
        21848
      ],
      "compatible_signature_classes": [
        0,
        6,
        736,
        736,
        736
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        783110,
        822798,
        1166256,
        1166256
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        442.26,
        792.55,
        6545.36,
        6486.57,
        14505.14
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_sparse_unit": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        21165,
        1749,
        1662,
        878,
        757
      ],
      "projection_components": [
        0,
        169272,
        169272,
        169272,
        169272
      ],
      "compatible_signature_classes": [
        0,
        6,
        79,
        79,
        79
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        324928,
        330342,
        366780,
        369340
      ],
      "matched_strictly_beats_greedy_capture": 5,
      "median_fixture_wall_us": [
        2226.45,
        2880.22,
        3487.64,
        3568.94,
        10970.17
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    },
    "24_mixed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        8986,
        4688,
        3838,
        2564,
        2500
      ],
      "projection_components": [
        0,
        71840,
        71840,
        71840,
        71840
      ],
      "compatible_signature_classes": [
        0,
        6,
        211,
        211,
        211
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        1549039,
        1774733,
        2127313,
        2145825
      ],
      "matched_strictly_beats_greedy_capture": 3,
      "median_fixture_wall_us": [
        1129.72,
        1569.65,
        2946.34,
        3266.87,
        11592.8
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        0,
        0,
        0
      ]
    },
    "64_dense": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        56685,
        39571,
        38609,
        36506,
        36290
      ],
      "projection_components": [
        0,
        453432,
        453432,
        453432,
        453432
      ],
      "compatible_signature_classes": [
        0,
        6,
        2148,
        2148,
        2148
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        16298083,
        16807257,
        18033025,
        18116487
      ],
      "matched_strictly_beats_greedy_capture": 5,
      "median_fixture_wall_us": [
        8159.58,
        9573.08,
        27873.24,
        24664.61,
        35136.85
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        0
      ]
    },
    "64_block_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        108530,
        32982,
        32982,
        32982,
        32982
      ],
      "projection_components": [
        0,
        868192,
        868192,
        868192,
        868192
      ],
      "compatible_signature_classes": [
        0,
        6,
        546,
        546,
        546
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        45620768,
        45620768,
        45620768,
        45620768
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        13733.82,
        18310.68,
        22591.57,
        22844.14,
        30626.67
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        0
      ]
    },
    "64_pair_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        1572864,
        307503,
        307503,
        307503,
        307503
      ],
      "projection_components": [
        0,
        12582864,
        12582864,
        12582864,
        12582864
      ],
      "compatible_signature_classes": [
        0,
        6,
        6,
        6,
        6
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        859727360,
        859727360,
        859727360,
        859727360
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        166557.34,
        218208.58,
        231926.69,
        221385.54,
        227955.27
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        1,
        0
      ]
    },
    "64_scrambled_opposed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        65023,
        38084,
        36923,
        16005,
        16005
      ],
      "projection_components": [
        0,
        520136,
        520136,
        520136,
        520136
      ],
      "compatible_signature_classes": [
        0,
        6,
        2001,
        2001,
        2001
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        19570608,
        20133386,
        32508358,
        32508358
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        6791.04,
        7707.34,
        20921.13,
        21257.28,
        28397.55
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        0,
        0,
        0
      ]
    },
    "64_scrambled_aligned": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        53310,
        27182,
        24604,
        16946,
        16946
      ],
      "projection_components": [
        0,
        426432,
        426432,
        426432,
        426432
      ],
      "compatible_signature_classes": [
        0,
        6,
        2455,
        2455,
        2455
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        15227760,
        16741730,
        22715756,
        22715756
      ],
      "matched_strictly_beats_greedy_capture": 0,
      "median_fixture_wall_us": [
        5974.9,
        8347.86,
        22066.63,
        25416.09,
        36264.33
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        0,
        0,
        0
      ]
    },
    "64_sparse_unit": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        436585,
        40015,
        38605,
        24179,
        23413
      ],
      "projection_components": [
        0,
        3492632,
        3492632,
        3492632,
        3492632
      ],
      "compatible_signature_classes": [
        0,
        6,
        109,
        109,
        109
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        6604551,
        6662575,
        7357125,
        7396239
      ],
      "matched_strictly_beats_greedy_capture": 5,
      "median_fixture_wall_us": [
        44858.85,
        52341.12,
        52449.76,
        54625.79,
        61560.56
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        1,
        1,
        0,
        0
      ]
    },
    "64_mixed": {
      "fixtures": 6,
      "infeasible": 0,
      "scores": [
        164927,
        77111,
        64610,
        44807,
        44512
      ],
      "projection_components": [
        0,
        1319368,
        1319368,
        1319368,
        1319368
      ],
      "compatible_signature_classes": [
        0,
        6,
        222,
        222,
        222
      ],
      "matching_states": [
        0,
        0,
        0,
        0,
        9582
      ],
      "total_bound_capture": [
        29384140,
        33309386,
        40168252,
        40259768
      ],
      "matched_strictly_beats_greedy_capture": 4,
      "median_fixture_wall_us": [
        15804.14,
        19958.03,
        21869.67,
        21549.63,
        30193.05
      ],
      "matched_fixture_wins_vs_eager": [
        0,
        0,
        0,
        0,
        0
      ]
    }
  }
}
```


---

## Source: [mod17-six-entry-floor-equality.md](mod17-six-entry-floor-equality.md)

Source blob: `f51c7f5f3c0b676cdcb0e61e4b04c6451282549d`.

# Modulo 17: six-entry configuration-LP floor equality from an eight-cycle obstruction

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact structural theorem; no claim of external priority.

## Theorem

For every balanced multiset \(X\) modulo 17 having at most six entries, the integer zero-sum partition optimum \(I(X)\) equals \(\lfloor L(X)\rfloor\), where \(L\) is the real configuration LP over primitive zero-sum multisets. In particular, the six-entry floor-gap phenomenon exhibited modulo 16 does not occur modulo 17.

A primitive zero-sum multiset, or atom, is nonempty, balanced, and has no proper nonempty balanced submultiset. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact coordinatewise equality with the target multiplicities. Every balanced multiset can be partitioned into atoms; each atom has length at most the group order, as follows by distinct partial sums. The LP is thus finite, feasible and compact.

## Reduction to a primitive remainder of length six

Remove each zero singleton; exactly one group is subtracted from both optima. For every distinct nonzero opposite pair \(P=\{r,-r\}\), remove \(\min(x_r,x_{-r})\) copies of \(P\). This too subtracts exactly that many groups from both optima.

For completeness, in an optimum maximizing the count of \(P\), any count below the stated minimum leaves atoms other than \(P\) containing \(r\) and \(-r\) separately. They cannot be the same atom, since an atom containing both is necessarily \(P\). Replace the two atoms by \(P\) plus a partition of their nonempty balanced remainder. This does not reduce objective and increases the count of \(P\), a contradiction. For the real LP, use the same exchange on a positive common amount \(\delta\) of the two atoms rather than one integral copy; it preserves the coordinate equations and likewise improves the pair count without reducing objective. Removing the prescribed pairs from the optimal solutions and extending any residual solution by those pairs proves exact additivity for both optima.

The remaining balanced multiset \(Y\) has no zero, no opposite pair, and no self-inverse nonzero residue, since 17 is odd. Every usable atom has length at least three (an atom using an absent residue cannot have positive coefficient). Summing the multiplicity equations gives \(L(Y)\le |Y|/3\). If empty, both optima vanish. If its length is at most five and nonempty, \(1\le I(Y)\le L(Y)<2\). If its length is six, either \(I(Y)=2\) and the LP upper bound gives equality, or \(I(Y)=1\) and \(Y\) is itself primitive. Only the last case needs examination.

## Fractional triple closure

Suppose a primitive six-entry \(Y\) has \(L(Y)=2\). Then every positively weighted atom must have exactly three entries, because the average atom length is exactly three and every usable atom has length at least three.

A triple with three distinct residues from the support of \(Y\) would be an actual proper balanced submultiset, contradicting primitivity. A triple with three equal residues would require \(3r=0\), impossible for a nonzero residue modulo 17. Therefore every positively weighted triple has the form
\[
T_r=\{r,r,-2r\},\qquad y_r=1.
\]
Indeed, if \(y_r\ge2\), this triple also fits into \(Y\), a contradiction.

Write \(u_r\) for its LP coefficient, setting \(u_r=0\) for missing triples. There is one possible triple of this repeated-residue form for each nonzero \(r\), and for \(u_r>0\) its repeated coordinate gives \(u_r\le1/2\). Multiplication by \(-2\) permutes the nonzero residues, and the coordinate equation at \(s=-2r\) reads
\[
y_s=2u_s+u_r.
\]
When \(u_r>0\), the residue \(s\) must occur in \(Y\). If \(u_s=0\), this equation would give the positive integer \(y_s=u_r\le1/2\), impossible. Thus \(u_s>0\). The nonempty set of repeated coordinates with positive coefficients is closed under multiplication by \(-2\).

However, in the multiplicative group modulo 17,
\[
(-2)^2=4,\qquad(-2)^4=16=-1,\qquad(-2)^8=1.
\]
The order is exactly eight: the proper divisors of eight are one, two and four, and none gives one. Since every nonzero residue is invertible modulo 17, each of its orbits under multiplication by \(-2\) has length eight. Any nonempty closed set therefore has at least eight elements, whereas the support of \(Y\) has at most six. Contradiction.

It follows that the compact LP attains a value strictly below two on a primitive six-entry remainder. Exact extraction completes the theorem.

## Scope and reproduction

The argument proves the length-six claim without enumeration. It also applies to any prime \(p\ne2,3\) for which multiplication by \(-2\) has order strictly greater than six, with the same proof. No conclusion here is made about length seven or larger, or the global modulus-17 floor equality question.

The following exact check is redundant with the power calculation above but independently enumerates the two full orbits.

```python
m=17
seen=set()
orbits=[]
for r in range(1,m):
    if r in seen:continue
    v=r
    o=[]
    while v not in o:
        o.append(v)
        v=(-2*v)%m
    assert v==r and len(o)==8
    assert not seen.intersection(o)
    seen.update(o)
    orbits.append(o)
assert seen==set(range(1,m))
print(orbits)
```

Expected output: `[[1, 15, 4, 9, 16, 2, 13, 8], [3, 11, 12, 10, 14, 6, 5, 7]]`.


---

## Source: [mod17-nine-entry-floor-equality.md](mod17-nine-entry-floor-equality.md)

Source blob: `2a85545cf346800e088986c0864040d8bdcc1037`.

# Modulo 17 configuration-LP floor equality through nine entries

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact finite certificate, not a claim of external priority or global modulus-17 equality.

## Theorem

For every balanced multiset modulo 17 of length at most nine, its integer zero-sum partition optimum equals the floor of its real primitive-zero-sum configuration LP optimum.

The preceding structural paper proves this up to length six without enumeration. This paper extends it by exact rational certificate checks for lengths seven, eight and nine. The global question for larger lengths is not settled here.

## Reduction and classification

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. The configuration LP maximizes the sum of its nonnegative atom coefficients subject to reproducing every residue multiplicity of the target. In modulus 17, remove zero singletons and every possible inverse pair. These extractions preserve both optima additively: in either optimum maximizing a pair's coefficient, two atoms containing the opposite residues separately can be exchanged for the pair and a partition of their nonempty balanced remainder, with objective nondecreasing. The LP exchange acts on a common positive coefficient of each atom. This proves saturation of each inverse-pair coefficient; restriction and extension establish additive equality. Zero singletons are forced. No nonzero self-inverse residue exists in modulus 17.

The remaining balanced multiset X has no zeros or inverse pairs. No usable atom can use absent residues and all usable atoms have length at least three, so L(X) ≤ |X|/3. Only the following cases can yield a floor gap.

1. For lengths seven and eight, if I(X)≥2 then L(X)<3 precludes a gap. Otherwise X is primitive and a feasible rational dual with cost less than two proves no gap.
2. For length nine, a primitive X again requires a dual cost below two. If I(X)=2, then a floor gap can occur only if L(X)=3; equality in the length bound forces every used atom to be a triple. Thus absence of a fractional triple cover proves L(X)<3. If I(X)=3 no gap is possible.

Multiplication by each nonzero residue is a group automorphism, so both optima and primitivity are invariant under all sixteen unit actions. We check canonical lexicographic representatives (sorted residue sequences).

## Rational certificates

For every primitive representative of lengths seven to nine the table provides one rational dual vector y on its support. The verifier checks every coordinate y_r≥1/7 and every balanced multiset of length 3 to 6 on the support has weight at least one. Every longer atom automatically has weight at least one. No atoms of length one or two are usable. Hence y is dual feasible for the entire configuration LP, regardless of which length of atom is chosen. The checked cost y·X is below two.

For each length-nine canonical representative without an integer partition into three triples, a separate table supplies a rational vector d with d·T≥0 for every balanced triple T on the support and d·X<0. If a fractional triple cover existed, nonnegative combination of these inequalities would give d·X≥0, impossible. This is an exact separation certificate. For representatives with a triple partition, the verifier directly finds that partition.

Discovery used numerical linear programming only to propose certificates. The theorem relies on neither numerical feasibility tolerance nor the completeness of a numerical solver: the entire discrete domain, all stored rational coefficients, all applicable short-atom constraints, and the separation inequalities are replayed exactly below.

## Counts

| Reduced length | All balanced opposite-free multisets | Primitive | Primitive unit orbits | Maximum certified primitive dual cost |
|---:|---:|---:|---:|---:|
| 7 | 4,080 | 736 | 46 | 7/4 |
| 8 | 9,312 | 496 | 31 | 45/28 |
| 9 | 19,504 | 352 | 22 | 57/35 |

At length nine there are 1,219 unit-orbit representatives: 301 admit an integer partition into three triples, and the remaining 918 have exact separating vectors. The 99 primitive dual rows and 918 triple separation rows are all checked and used. The complete primitive and triple conditions together cover every reduced length-nine case, including integer optimum one or two.

## Replay

The following self-contained standard-library Python verifier decodes a compressed textual table of rational certificates. The uncompressed SHA-256 is bbe157876e1033e28ea6b5cd4a25a759b858578607f90fa23dc00a9357bd2066. It enumerates every sorted balanced opposite-free multiset by enumerating the first n−1 sorted entries and solving the final residue congruence; primitivity and triple partitions are checked on indexed positions, not inferred from a numerical solver.

```python
import base64,zlib,hashlib
from itertools import combinations_with_replacement as cwr,combinations
from fractions import Fraction as F
B64="""eNqNXVmyK60Nfs9afMsgoAEvIM/Z/2ribibNPnVu/FcFmVFo/IT/94kv9Bc/8V1f8K7/+R9qgFcMT0OM79xf/ftB
2tOrr++9IvtufrWnLb1j/n7QxvKqT2O5G/mo1+sag5L/H75//fTIG9Mc7v5ffkNkQ8J3PnUTfFfzDE0Iyhn2WRAj
SN+/0wPtPX17p18G1l5e5bOnVr4fqDV//0ZrvN5X4s3XK37PAT7XO5WX3Jf7cE5zfddwT44Rte9B3kRz6q+HGPqX
mBJtTkhiDd/jXz1EuTv9GSCiZmj8YMP499DcE9ht8Pw1dXPhOduz8crM4TndC339yx/9OwFCsU6A8zk8J3vRASLQ
+aVzRGOA+yTjswu4p/skM5kHaqxoe+8jfsX0zsDm0tA+PiOkNR4b6jkO3JlYVkfbPfhCbHx6/izOTM+y8wddKbSg
NOc6B7g3bLMWInrmiWnEJL4Hc3eVPs8yv5KmfJlarPh7O+8dXFTpnb6CI76vphzENWjxlVnrP/wYnmuV7i5juMe8
u/jObM3hUI5/D2W9h+33R8IDPjdw9Pd5OD8JRoPJaMW6IjDZ7PDPLW6H5EUkZNMfqZwm6SR6pMn3L+bPszMx34uT
LHSupbyQm4UseTsZ4GNI2zGPer4NonlJ24d5G5V40ZEH6z66EmHdRk8mLKGvS4XF/5fTukSCIQ7WYeSPEAZHbm+9
K/rHkiAZEhVLAW2ORATIQx5yt1oyfXCkKxmX8CVcHdk8fjD+kbAO62PpiEVa0laFZc5zRSK9Ikf0ZWPrhtyyjJvr
+bNV8hEHk4QrZJh76+wJzJ011QmwBRz9T+QgnYgy18UqH6vNu4ljr6rbvq6hfgWnBtiyQMggh0EX5/xg0SUNXCZd
PGGbaevSWwoRX9tALC1GgtlToxhHb0uen7xz7qXBPedWuvxzbpOjCMZFSobF/lhexkrWLfh57YEOwXeszx0Vm/pf
hcv/xde/KFpuHn9avl8G0XpzuN168/doVTq+WVtvuW/l3faGp2PZnm4VbnQ8roXZmNCUtPa8ZmW033N7xg7a3JbZ
NPZDfn9cI6PzcYPMxvsUz64og6dpZlmTyzcrzB6Mvc3PKPkcqZxInkLzbn8F1viYq+jovs5kFCQdn54coDxzSA7F
Y8K6W3Hd88DLkNx53fPwRxmO4bOdd7voot7zME+sDtMdb+U7C5pOhmDN7e4CTG5aAtVqn9JUnd+SpGZjci7CkqBm
463mrVsCLziMql/yJYDt8dNwPGYXefMzOyOYl8LaYhiXYk7VmEueYYR5kl/CwCjKZrewGU6QdCIY1FWVafjukVj7
tRkOsb5Y8rUZL76byXwwbsBalro5dfiVeDxB0X720c+SVIqHy6Mtc5aeVTdt6Vi95Yc0SlOsWjIzTT6DzarKKFlK
I3H+aUpWm4nSZLNo73Z6PP3fQ5V9/sEmGR7UWpa69uuc/msTChr//NMUo8Hg6TR4DOzTT4PH0L7s687oHj4Kdk+3
x3m5iiOPw7QFTx7yAolkcf/yPOrodPIEIdx5PCeN5qFe4Tykyt6aoPeE91+bzbVPYJ5iEAQdqRl1lOcUvSXXdYWD
4IHvfs1/+hUvK2hjtl5c0QqKxUFBuQ5lbKO9RWWweaD2hDj58mxU9yZys6hlTpdhO7qMMWiyx6LXcxb9XEnReqag
zOJasT8yC9nNYwdzFuU0iZnqgqY+f9aO1BVdJHMRmzLI3E2py9mfPQW1F+DTDZImHQtfDjMMsoSs7DwlZ3tplBlp
c4Vf2gqXoO5UG6WtjaK2wTM6J0QuzFijQpC43Cc0j1np8+lDYt/ovmLMp4sgNruvzaTuiNLXCCu505kbubuSK+8n
lG1xUT+hbMPHGnkcfzKTCMhpyaOaZDazzZEiP3WNaM05v+9AV3n9g/tDkgJ27qTHcyL+xpROgE91Sk7YQ/n6iXno
+z/at38apkEmKaLjW8B2P8CaA7IntUbknGqCBLZzcmyaud/fzWeE2fcbBgmxGzWbA7aPonsOI8VXPTcHlhNDN06Z
D7EchR37+JTbdFE351iVxg2B5cIAN38EkW1ZwvJewOGmih0PYbzCck1Mk3LwSv/BD8vJgL0lOkl0nKCRBKDumnaK
iRmfQUq6x7OnZxCE9B1E/Q8d7SMIS64ykgtZZ9YGXcQHUJ2NQUbNNMl9iRqim8cEEfYnBetMR8F1tAdV4ycSBUnn
x6p25NnocNKWJgdlZOMubapMhxi6xnHklcJZXakUjcxXH+1CNr/0nYf4c4xRWJa/GYEYFPXnDk8PIDiSdjgB3TyC
wszq8JLteC3TVJMzwUbx3j5CM3NoQTXhYabw+16L1u7u6nWMbpu7L2IOU+tbkiYe9+bbNwz9qqvVSszX8NLXXYnt
ql+DSs1XPdIGx07PK0r2kNZ3vMbR1XfjX4jUZMNBdLYfjViSu/fIHXg45vhPymVzO2zTiVkZthTlYS84lrW/S53Y
l0GTBJ1Yl5YtD8dyttXxsZ2xeSdGPNZzokEYrb/IjMGg9xfl1Mb1pZTHvj23nIqREYz0YkxphSWTHo1Iy6SwNipt
eyJaNu4AJxXfbR5Erv5Ky+g4I5mj2ZZYWnFLOyKZVtASByR1ok7kotwaorr+qQTYontxMyNNM6M7XdhBnDRQLe75
zxijt+3Tsogeg6dlXARP9Q1GqIxZgpAJaRkQARthcnPy0ZKqTk8zFNh9PTjIuJISRIUqQoeqsrCbMWpRVKNChGNS
Tl9E63F5nKYatxlp6PHGIzZ8nOtoTi0ck46mTpZuSAtRxdK/IzoVFUrc2+QZToUVl0HVWDSEhMTYuI3qpJfVYcQB
GFMkNa5vlPvTp/aiGXHR1dK81jH3pZJwLEvpBWutYGRv0tG5zmF2prHmMcoVHpWaDGsxIX0KlsWYkC4FlFZU2fVo
yaiGgPISkWpoMC/fC9T4QV7S08o05CU7TZ89T7nZzdk5xnee2ZKOHN4g2h3jO0/56BLMyDBOXIK2Ez+i3nm5T9FY
y8ycuOI1Tw+r45AbW/PwrpqZE8tTkHdPn+Upx8fOPMUP/wZiaWBklT6xR6H21/E+WsmMlSHLSr6NkA157pzcEOhV
lRPTZRamwVIujLTT3IA+3oCf+Gbe0LO/F1eJrW8xVBURYrbIJoWhomXy0QwMo6OM2WhIeUYt6LAL5EaPmp/zEvh4
WyXNXADLpIBKRwPd2hl1Jjit/o6oBua9CbJIQoV8w8q81mYasswb3RCmgc66zPvaTPxUmZe12gmMGXLJnBXohs/U
648UX9l3OTur/kO2qEyETToWBCcYt7x+jOjhrLXIuiXF0nwzb5y4LB/kOnHGSarZOTCyri+URw3KjJAnmh1X1lRn
ZtM1hcoWOGa+qUzQ257c4q6HoRlhxzMbakUSCWtI0LQ5ooO0K0cu0U1j96scuYQMzH/pFtKyz4mtNV29ssWSJ3rL
FkvJiqKXI5WSLZ3LkTVRlc4FCRmdYgYehe0RGU39BRC49i0xc//XzPH8UBXXvkJZcfAYYSc5XmvU7mZ5r4X7JCKC
n9o1k0s/dmHdq+yZWNcE0Sl8olPS2QuP8Jqo0kMVtKNuK9fPxQhh8+tcnYT1ryCbt8E573UbTD6/Dp9baKQ68zvO
tav7aCxlUfe5qGneOvOCviqp+9T8DawTAEnYSXbVHZhqPXIw6hNuK+b8YyrrzE2vuK5znIcdtGYkQER73GAu84Da
zKry8DOZa9trAhMg0w5vmqjJtgFTDJQzkbGIFNdKKLvcN+TJN1b6zvD8hS77wKWwnbwfyvnUbOqmiU6euToXMJSw
o1wepiWgNdtglF0s+mNnlifiIIh2FdnPfYk7OvZnyqwkvRhhUrBtlAh2hMzbOEDr0FcKaP76YAs34+EQAIFXHCwJ
IPiKgUVYxXfVzMMtis5S+kFQUKSC0klhUBJii8ABtiQ7QbGo+s+hrBQGHFSLASuCA2wBy0BbNJ0MIoZxcLSLAEFM
2ddxaknNosCBrIC9GSzBZCxYpI/0wQgAwirVAARdMdI7syRFA5MooxIwhLMVxUWUwAGwuNvF0RA8cwIbvWKATgaB
A4aYBTcOCGRRVHeuOLOkJJ/gYFYCyXHyk6BZJQ2NBAeUIgOMytqKgE7LMVlmCYi9vUjc/M4SKiTCy3uhCaVgUPxh
HBzp1TrxYROwoSD9o58myiBJ/wM20qOa4uT6AakADASxwQKwMRzAxbXojuWXnO6UKjHRW2OYh+PWkwQnYMyHi7WA
jd+INl4SMCKE6h6L1s1GwQJ4+CdBM1Eqv3SBodAvCk1HmfVEgFEg/kl0BUahLHO9dGOBeIEgQRiqRCWzM1dAUCAU
3kHHHKAKgYmUJI1kptReuq84D34jGNcyrZoywEk7Zaz8ByW3MRyBRgyI8hnQiuLaj2nBRsWAWaHz0YGwwRymPkwT
ytk9GZtmcVjziXBKUQMywUFlRAY9Eotj6UWDD1CK0bgJiScaFRWRcLbxxymLvKO5Fyz9aNCx1KEiRBLJHzIJovSG
1pHfdST3xltiVdAqK2E0DFoRlMkR3djeXxnwD+7PeH/k+6N+P9iXSE5xhQro4JdIjigzRLlAcxUXKyeR2X7YgAwR
jhT4CMCwDLBCl7ChFiAdBZWXG5f/2cI+AkZorAcCtNANLFjFngOsupRRLoErJWCjJySUT2iFxBJzZm4OMNaCVGpE
WawBBEvxV+qouNF0F/Z7VFGFZywCX0rkaYwzw1gj+iEpF/ihW/hL2ACI9sukX0AHy/ZEOIesxnrh4BeCZRJlluvE
UBg+HZL01PexiAT/vmqCjkoJlt8ChD7IBM7EbmzG6UbNxs80KehJ2YxfNDIUfWYpPHVKlVty6tk0YcdpObVDyW6k
Kj7yETbAdpcOThJrwUirb0J/R7q8194m0ySbDOfDSeb/irVlnpDTelv5fPfmrpx+tfyLldKvPIkmqBpjDx7JOBl7
wkJsW1E+3oFpA0qnP73V7ZXthDojbmxoEucOjLgbE+BzIGm68FL9jUJzb/FRWA9dnvV9hJhlzb7rqqbHWQ7bx89C
lfE5kuzZkWGCCvOTfncL4k/MdpjmZILzx2Lfkwk2yzYApXnduMBJ87rvlgBK89I0opg9kzniBR9AOVy/xAVQItcL
Wlw0I7jMg8kgkfPIRbN+SyPxPnnKTrtFKEnryc2TggV87ITmZE+9pZ4UKV6qvs6TKAVPEpw8KT4yhYzkBUUxDiI9
eUZXCp9Mo5nxQInGYNPgdF54LT8TkXSRc1MkZxepNIWIZPvysrSDRkYzVVS44m0g2Tl74MgTVlHzREjWzbWASJ7M
HhZnwYzwVzqBE1oZQ3z4dCInwQiCpx00MTB0aUcnLITcjgQ9RTjqJZpxIJAgEkqTiSMuNdOiudygRNqVIN2LF6Vd
COKYG2kHL+x4fdrBix+eQtoxiaoH8fZxrXqmnc4e+pQQUncgiI3iToAAP6YdXPixAYX5949XrE2ociaQrxftuiWf
W5bi46lzwTKXX2y3omYcewUSf5Vw6UjyBEjCkQr4sD3hw6swO8nXzfDl+cDcayAhCkJJsHZ6ZCCh4IS9gRSRF9Rz
4J7FGU4ZUBZN8CE5ek8hyitJ6IiLXWIR1KBD2kUWRFJwObFDF8Fa/4pdOHGJtIMXP6XEik007+BWdKJ6d3dGeqU4
0Qi1qim50OF+mWGTtAMVMmgoxqSOnFZlk3aoAlOtCBqORG3NwBdrjL2MOr7cZwJZLqoycHsey2/cE08Y8T9pZ/h1
DIKisxnHZBMOCTjlkAmh+0FJ74mVUqDhCb3qdHhwQzwvN73SS0NNj+M7JzXmlbbfHDyEVEKecBKeMO2OOi47oM2o
mghDCKMuIaSy7jUmDFSOVkg7Ib/RfFswIb+RrlDpS6Kw2W4dn9FE5yTkDbJZiRE1d0ZX6wetapZJJuRxgV50kJC7
hUlUFXfcKPQqYOQ0xOOxHlVMyIOS7E/IlhnLDR1OuZPEiBJXL1Lqk+BlhpGY6Am3b0rjnkYMuttMo72rlqgXY5Wl
JurCaFWieWvLruPH8taDRgAvb/1XlVq+rdEVncaIfhWM5fN85R/IlIoxQjKEYlPQK3mrxC0wNQW2rYxfKyuibuHf
HY0Yr5zdHTNqWpwgmS+fhzN/7UPhpWxKYfwuK7UrIlbpqAyVaXSsmgU/60YoVbS8WAKJg0lkfkamgSxREIRugVqe
j/7wWhyF4RvX0dq1aSLgqc6KBL508zEjG8IwsDO2HCJ5E5iT/cTB520yXBZDlM3W2Sz3yPv1Uvq2ZdBG6/Q1l8CP
GVkf2UTL5PXOqXhLXp5P2TUdOMSaT6KXMWzZDEsfauTTrKjYJKjVYxnH4CMrqCOy+YTW6Tu6YimdxABV/ZKX3RKk
OAiSihTSUgsoH9Mmezx7cesh8PVdS407RUgZh5CDmoPIKHy8N0AourqMC7vkLSNzJrpUovRBD3mssmQUWNVk2DFm
gqVkz6Os4tlwydv7iVPXPVwCI2vJFDp6ZzZMsyo783lOiaXPSX/oMVLV/WOku+hCvDvAFnReTMoK7pLNgVRzqBqh
7BecFYWMVr1ynLxoVHS1FFVQUOQFyUGjDm2lSmVNKSNpigoGKdXKkZe/lnfhHJ/JKQWJSSe5Wo6cNGtsy3qS2vzN
j4LlaLBpZOkUp3g0lBfjLOhxPKeusiAZm9QcENnVLUaTaSCU9SKeUdSdX5K2Mz0aGMXZU+7l4Jx2OdJZVmizZbC0
kPocUDkCWHIG6e+8gCcL9J8QDt3yxpNDx8ilIIJyXqqTYpv22VF+ip02kTiIMv8wQAt6xZmrAnJEJwPu8SN6ghkP
zHVBofIzf3RU0HXYzFHF12GwpFfCXIfBkvMDAfOWFNUtJ1TzmRTXx0a/l5bdn6C4UMGAc4sRWfZKtq/D0XYG/NqP
nIjTlGGNC9UWiEeb6BSrWp2nTVHW6OkG20UuXv5wxfGcDtYeFyoecEvlEaGuSNk8+klHC+eQHWg/SWnsYrDh0b33
9qrj2tMP8wbi+9vI1t/5HSRfUKhpLEbe/gu/IUkOYc9AdIveRnfeBagbI6Sk/JpCqZmaZFuXqiGCl3ekmW78fCrC
EfNn9y1CN0JSUSWP+ZsJldw1k6gh9IHYDPZQCqL+Mb+Ggn2bb1VjHtEm9UkiLqQruWzJ1McVX7OMHDQyUXS/surE
VVSEI34xgl+xikpxEM9oO9RxiHP/NgvVWhW/e4o1Dje+G3rUSZukIAS+mnP9uBRshEW8H7lo5Nj5LPA+NXLoScwX
qdJGhLD5akHDwE/+GyBUqDaczZU/F2JQAtuu73+DJjTxdwhgRnnJpuE6qh9mY8PlVGTP6FzYd9TfhWCis6OUnP2z
IIjKtcg6Stw5DzMiMmDd8cImRJpMy6yj6gNhnGHe66j2QNypgMgIl5jvInfKI8muvOr0BN0njyN+OoPbVeSVAsBP
Y5j2NLKR3A737/c6RVuA6+ScijTApXJmRRqgQjmraGvRyKItSVFpaZI2lFs/DKgA7gdRVuu0+KT0KhKNilRplcVr
M5Uiyf2SM0CFbkoRm6AyCtNEj9oLdyYh65QlVADVk/1eSpFVXQL4BahqK8qnKaiFB7TEC+jvVhxsAKDCragWbvH9
/FvVBdASL1za9NDS2iY4lVvKyuS63OoLQOVaQavsigqhUn4V9VkytJRiIwKuwDJvtIJQCoLkD+geQFVI1ZExf8P2
AKrUiWalDqD6G1FTs0QToe1G4YpgmmyUGrADnuFD/EsLOCR2fmYBSGmJhT0/rzOIco1xr+jBFLOqgJk2QMpAkmW7
AirtoMUagRN1mXsSR3Pt0AEpoGCsz+Ey+q4wvIzxcjCQsgde0K8QqrUHgmcZPkXD7gOB+Ku/uQQE3h8/zoDHfRDA
9nPImD5yX9Xi6xgFHt3wtJbJkEkBpxTG6VSgB0uGpI1L5GqS2g4IEI7Rm+TgDiBcqtyg0HGlG9Qx1WpmsRuiVM2h
80COQJHHVOQvd4eIQ4IqFmos6l/oporA7JY4fEexwQEBXvl2BoWKb6ayfo74kcopSRCNrS+SQFR4P2QDFLOJfzpV
kYpJwUUo4L9T3T+l2Yi6xUm5wDqEmsi+cBCMjUIGAcEYD/pQATICgdONuaYdE5ruMaIl8iAZ6EhAeKbLiH0CwSmR
She6EAI9ohUxjIovV5P3GB8iC3FQhzinyYMAqsak6Tq1dAdwuiwddEXggr+wlMZ9vuX5MabyTnB/Nm0CIpZOftYM
FYQCTr5o1XmA2O6SwT1it9BZsGjysR24VVC1GFbDa5M2UdViVAWnm2moGlhwjT91JPaQBtacl5GARdYIqU6uxS42
ToAwaVPjF+Qhd6KSmh7F0JMdwMMo3OzBIpVFUsAT0kj9uwCLVQfURoJZIoZxBJOUvWh4WmILJYy+Tb+pN/gxogk/
j7E8G9K0X1vYlolADDNocdoYlhVz3ymtnbLhDJtw8p1i1NthgbCpaRojMTQ0Ej2J3belbQYxrNuPJtIIW313B0hi
bl66SZ73MxAb1qH8ZEUZ79xAI9/SMEYC3UiglD4CahsBJ7Os/3wGmwtyUvT3Jf6dERq5o3NzuBj9z/8BOd/Eow=="""
raw=zlib.decompress(base64.b64decode(B64))
assert hashlib.sha256(raw).hexdigest()=="bbe157876e1033e28ea6b5cd4a25a759b858578607f90fa23dc00a9357bd2066"
P={}; D={}
for line in raw.decode().splitlines():
    kind,xx,yy=line.split(':')
    x=tuple(map(int,xx.split(',')))
    y=tuple(map(F,yy.split(',')))
    T=P if kind=='P' else D
    assert x not in T
    T[x]=y

m=17
def canonical(x):
    return min(tuple(sorted(a*r%m for r in x)) for a in range(1,m))
def reduced(n):
    for prefix in cwr(range(1,m),n-1):
        r=(-sum(prefix))%m
        if r<prefix[-1]:continue
        x=prefix+(r,)
        S=set(x)
        if S & {m-a for a in S}:continue
        yield x
def primitive(x):
    return all(sum(a for i,a in enumerate(x) if mask>>i&1)%m
               for mask in range(1,(1<<len(x))-1))
def triplepartition(x):
    N=set(range(9))
    for p in combinations(range(1,9),2):
        A=(0,)+p
        if sum(x[i] for i in A)%m:continue
        B=sorted(N-set(A))
        for q in combinations(B[1:],2):
            if (x[B[0]]+sum(x[i] for i in q))%m==0:return True
    return False
def score(y,S,x):
    return sum(a*x.count(r) for a,r in zip(y,S))
seenP=set();seenD=set()
for n in (7,8,9):
    total=0;np=0;sc=F(0);orb=0;tp=0;df=0
    for x in reduced(n):
        total+=1
        isp=primitive(x)
        if isp:np+=1
        if x!=canonical(x):continue
        S=tuple(sorted(set(x)))
        if isp:
            orb+=1;seenP.add(x);y=P[x]
            assert len(y)==len(S) and min(y)>=F(1,7)
            for k in range(3,7):
                for t in cwr(S,k):
                    if sum(t)%17==0:assert score(y,S,t)>=1
            c=score(y,S,x)
            assert c<2
            sc=max(sc,c)
        if n==9:
            if triplepartition(x):tp+=1
            else:
                df+=1;seenD.add(x);y=D[x]
                assert len(y)==len(S) and score(y,S,x)<0
                for t in cwr(S,3):
                    if sum(t)%17==0:assert score(y,S,t)>=0
    print(n,total,np,orb,sc,tp,df)
assert seenP==set(P) and seenD==set(D)
print("all certificate rows used; floor equality through length nine")
```

Expected output:

```text
7 4080 736 46 7/4 0 0
8 9312 496 31 45/28 0 0
9 19504 352 22 57/35 301 918
all certificate rows used; floor equality through length nine
```


# Part VI. Finite Sidon extension

---

## Source: [sidon-fixed-prefix-span190.md](sidon-fixed-prefix-span190.md)

Source blob: `15d547e09b1133410e85ba048a003362ec5a7bb4`.

# Exact finite Sidon extension, appended span at most 190

Group 13 collective credit · Working paper · December 24, 2026 · Not externally peer reviewed.

[Earlier span-189 theorem](sidon-fixed-prefix-span189.md) · [Collection index](README.md)

## Independently replayed span-190 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 190. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 188. The established span-189 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 190 is 190. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,40 of sum 190 gives exactly 747 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=190. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 190, the shift T is in 13,...,79, exactly 67 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 192-bit occupancy/endpoint-distance method matched all 747 per-set counts: 186,962 ordered rulers, 12,526,454 shift tests, 0 improving joins relative to endpoint 270. The first 40 sets independently matched the earlier checkpoint of 27,426 oriented rulers. No tested shift yielded an endpoint below 270, and the span-188 witness attains 270. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `ba516bd9fb1d7a1feed34c131c377abb850271b6b5b2d8dba8b67465c462a6d9`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `125fa6ad7d49614c111a2b75db805dc9ae40c6884016f514c375306135ac45ae`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The three 64-bit words contain distances at most 190. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤40. This implementation does not prune reversal pairs. Expected final output: `catalogue=747 range=0-746 rulers=186962 checks=12526454 better=0 best=270`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k))};}
bool test(B x,int d){if(d<0||d>=192)return false;return ((d<64?x.a:d<128?x.b:x.c)>>(d&63))&1;}
int L=190,H=270,lo=0,hi=747;int best=270;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);
  B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;
  newEnds.a|=1;
  dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prev=good;
 dfs(8191,0,B{1,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prev,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected counts in zero-based catalogue order:
```text
1324,936,964,816,752,632,706,668,736,606,766,972,1076,842,814,638,762,690,760,756
592,770,586,498,556,632,514,684,580,552,592,486,496,666,476,498,626,430,496,480
574,386,452,420,394,436,294,412,652,796,536,580,578,482,494,536,402,548,508,466
342,400,424,396,374,416,398,442,452,410,460,312,394,378,430,286,334,384,342,328
292,482,376,382,390,472,378,452,352,476,428,372,416,344,354,334,388,352,262,388
290,304,330,338,366,340,274,262,298,276,258,310,336,236,242,222,268,266,268,212
636,596,578,620,556,500,428,468,432,498,384,450,400,428,322,360,382,466,334,364
410,350,338,366,490,328,398,306,326,264,490,482,420,340,404,390,434,384,490,350
492,298,458,338,354,370,386,376,350,236,292,304,328,316,266,260,278,340,228,254
226,212,218,192,336,260,274,258,264,270,292,344,380,300,360,242,248,258,316,296
176,274,300,280,164,226,236,234,212,178,200,190,288,318,212,226,200,192,214,122
104,276,390,314,356,236,324,242,238,254,288,256,244,244,218,198,280,242,212,172
248,296,220,186,262,202,206,188,240,212,246,224,278,188,250,252,222,196,236,274
254,248,192,220,168,154,168,202,198,200,220,164,232,178,180,170,142,158,164,138
114,118,156,158,218,174,152,228,146,100,120,186,130,184,188,166,168,136,138,112
142,134,152,156,114,156,116,146,148,162,130,196,176,200,246,242,206,124,152,154
114,202,166,164,192,146,168,176,98,88,70,288,372,290,254,188,242,194,198,318
244,220,222,198,180,270,258,230,204,222,260,200,154,174,162,242,248,218,194,220
164,278,270,236,284,238,174,210,174,196,182,176,288,174,146,180,214,218,174,88
156,158,150,154,160,170,184,150,154,134,138,158,126,146,158,230,118,172,158,122
162,96,132,158,168,180,144,174,156,208,170,82,180,204,138,208,146,194,172,76
130,50,62,62,66,84,88,64,90,66,86,78,112,70,46,32,294,362,218,246
234,198,176,298,240,274,220,170,146,230,250,136,208,166,208,128,124,324,194,314
206,180,228,218,248,188,232,186,166,252,282,232,214,198,208,188,132,138,148,154
200,182,200,110,104,216,206,172,162,162,172,138,142,164,128,182,148,180,190,158
180,158,202,160,122,216,124,46,40,68,76,82,50,106,90,94,98,50,46,24
42,86,136,104,136,384,346,260,232,216,182,182,240,142,166,180,150,176,152,244
146,124,146,104,310,218,250,228,272,270,264,288,182,238,162,148,194,116,92,212
154,176,144,168,128,240,122,148,126,84,234,176,206,160,162,218,178,248,190,164
156,180,110,82,52,76,98,86,74,96,56,72,56,112,46,122,76,52,394,360
328,304,252,252,226,166,246,228,168,234,160,138,114,138,230,164,184,158,206,148
174,182,174,138,124,182,186,166,238,152,230,168,148,94,138,182,194,258,174,208
124,122,88,90,134,84,94,84,64,136,132,134,140,350,346,216,252,212,202,334
280,278,230,230,284,238,216,210,158,174,182,172,232,158,206,174,96,90,70,88
108,116,44,202,174,252,238,264,116,76,104,78,64,210,180,358,340,288,366,226
216,158,150,172,216,184,140,220,214,250,240,168,132,238,188,254,204,156,112,90
144,132,124,152,152,346,334,286,240,274,258,166,222,192,186,276,174,212,228,150
126,110,102,144,102,146,130
```

Every catalogue row has zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 82, 91, 101, 116, 133, 145, 166, 190, 204, 212, 239, 252, 259, 270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=190 and A[-1]==270
```


---

## Source: [sidon-fixed-prefix-span191.md](sidon-fixed-prefix-span191.md)

Source blob: `c9b1feb06cdedfcf93598ed5649ed234bc6d24a0`.

# Exact finite Sidon extension, appended span at most 191

Group 13 collective credit · Working paper · December 24, 2026 · Not externally peer reviewed.

[Earlier span-190 theorem](sidon-fixed-prefix-span190.md) · [Collection index](README.md)

## Independently replayed span-191 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 191. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 188. The established span-190 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 191 is 191. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,41 of sum 191 gives exactly 935 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=191. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 191, the shift T is in 13,...,78, exactly 66 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 192-bit occupancy/endpoint-distance method matched all 935 per-set counts: 289,268 ordered rulers, 19,091,688 shift tests, 0 improving joins relative to endpoint 270. The first 40 sets independently matched the earlier checkpoint of 36,198 oriented rulers. The complete finite-domain minimum endpoint was 270, accounting for the previous witness and any improved joins. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `0703f6264f6a226d67286cbb93b90257f45c3adda137eac3f18d7c75b94578fc`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `8f06ecba86abf505fbddfe190a252c3eae79b2ddd28d562d6b2a6fd0b3a9be25`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The three 64-bit words contain distances at most 191. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤41. This implementation does not prune reversal pairs. Expected final output: `catalogue=935 range=0-934 rulers=289268 checks=19091688 better=0 best=270`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k))};}
bool test(B x,int d){if(d<0||d>=192)return false;return ((d<64?x.a:d<128?x.b:x.c)>>(d&63))&1;}
int L=191,H=270,lo=0,hi=935;int best=270;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);
  B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;
  newEnds.a|=1;
  dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prev=good;
 dfs(8191,0,B{1,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prev,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected counts in zero-based catalogue order:
```text
1608,1342,1164,1106,940,900,896,938,840,968,946,872,1402,1328,1038,1130,912,930,800,1110
862,830,968,770,790,698,742,854,726,636,680,826,792,602,724,638,926,644,618,702
590,576,580,588,462,672,612,630,488,446,546,522,896,842,724,716,692,658,444,648
620,706,840,696,648,564,590,574,616,458,608,612,472,542,612,604,538,502,530,538
480,486,424,498,478,374,454,418,388,676,484,460,556,688,496,418,606,444,526,428
646,576,570,428,508,380,458,432,370,544,424,458,454,396,342,394,472,516,340,426
366,414,352,448,362,390,354,340,318,358,424,304,376,346,232,284,760,888,706,866
554,818,572,580,530,754,732,592,620,532,480,412,418,484,676,526,466,422,530,524
314,452,454,386,518,590,414,366,382,652,580,652,496,516,440,520,518,546,478,506
486,484,456,412,498,370,552,554,478,458,354,394,362,442,354,402,310,344,326,384
438,324,412,356,314,278,336,204,508,280,356,388,302,358,302,320,382,454,408,396
334,338,288,370,398,358,360,242,358,376,310,322,326,232,286,366,296,296,288,280
300,254,246,370,386,264,276,330,194,314,246,240,244,178,170,396,394,496,422,416
304,336,412,280,340,368,286,286,340,314,274,304,300,302,298,262,344,330,250,318
308,306,278,306,272,316,380,318,336,284,218,234,276,336,242,298,268,312,276,300
340,306,342,320,206,214,198,232,278,214,244,388,300,248,242,228,276,204,230,136
208,194,196,224,150,214,186,198,278,210,208,274,228,230,260,148,162,150,250,186
190,244,216,188,190,252,150,178,112,242,160,156,246,202,160,138,216,198,168,168
178,176,154,244,196,192,214,244,278,278,138,178,208,172,184,250,212,148,264,136
218,182,178,218,238,92,132,178,136,120,136,336,500,360,360,296,324,268,244,422
420,254,268,256,338,196,354,352,352,310,318,246,284,224,256,270,228,164,356,320
270,224,312,300,360,334,284,352,310,340,298,268,258,306,270,294,204,268,316,192
248,220,310,252,260,214,230,126,232,148,110,194,202,198,258,228,196,172,160,246
216,220,270,138,254,184,226,238,212,162,266,130,182,194,150,214,140,210,134,164
158,294,230,298,234,152,308,140,180,178,190,174,242,200,250,296,262,232,174,142
162,58,74,52,44,50,120,96,96,114,140,70,146,84,134,162,140,152,102,110
54,44,378,356,334,284,248,212,204,306,452,330,346,258,238,276,400,214,286,198
324,314,204,216,214,162,414,354,356,308,288,256,286,350,242,286,310,276,180,228
342,322,362,244,308,242,236,238,170,246,168,210,192,172,176,238,266,178,220,140
184,214,266,290,176,190,232,170,306,228,176,188,214,146,214,162,200,214,246,214
242,170,184,258,186,230,160,188,238,222,82,210,64,82,100,62,100,66,82,102
116,70,130,126,156,90,106,58,64,50,38,92,88,56,130,134,170,82,442,522
402,306,300,296,244,314,234,146,292,206,250,178,292,236,200,152,246,180,146,446
408,290,344,434,308,248,318,350,296,260,244,166,220,194,140,188,178,262,298,170
248,260,232,186,198,170,284,210,130,216,164,112,230,230,174,226,196,184,262,266
214,288,204,108,184,130,270,262,218,82,88,90,72,110,134,148,102,88,128,56
92,66,76,174,128,100,182,170,114,90,92,74,526,418,398,382,402,340,290,286
366,264,264,270,204,304,186,196,214,216,144,286,270,220,190,230,170,258,162,208
272,156,208,184,192,100,208,290,252,252,232,232,270,308,148,186,146,176,152,176
246,260,314,214,216,270,220,218,170,184,92,148,104,110,140,68,84,106,152,114
162,114,114,198,96,176,192,508,458,346,314,314,338,432,404,350,346,324,330,394
296,248,242,304,246,196,272,248,280,276,256,230,248,210,96,124,108,152,96,130
124,144,156,102,310,224,292,226,298,280,244,104,148,146,94,198,162,142,140,184
122,134,160,498,466,312,344,346,292,338,236,224,294,268,308,212,186,256,244,222
290,200,250,198,192,188,346,248,288,224,314,200,212,152,122,134,98,118,168,128
120,214,124,160,244,434,466,382,398,304,314,342,280,212,250,236,278,400,288,318
256,264,186,172,172,146,136,104,242,200,142,154,186,200,220
```

Every catalogue row has zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 82, 91, 101, 116, 133, 145, 166, 190, 204, 212, 239, 252, 259, 270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=191 and A[-1]==270
```


---

## Source: [sidon-fixed-prefix-span192.md](sidon-fixed-prefix-span192.md)

Source blob: `c3884622ca0f378cb2e0a4a7582f2417ec0183e5`.

## Independently replayed span-192 optimum 270 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 192. The minimum possible final endpoint of a Sidon set is exactly **270**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,82,91,101,116,133,145,166,190,204,212,239,252,259,270
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 188. The established span-191 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 192 is 192. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,42 of sum 192 gives exactly 1158 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=192. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. It additionally rejects an adjacent pair of gaps whose sum equals a reserved gap, since that would create a repeated nonconsecutive difference. This prefilter is necessary and cannot discard a valid ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 192, the shift T is in 13,...,77, exactly 65 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 256-bit occupancy/endpoint-distance method matched all 1158 per-set counts: 410,628 ordered rulers, 26,690,820 shift tests, 0 improving joins relative to endpoint 270. The first 40 sets independently matched the earlier checkpoint of 44,432 oriented rulers. The complete finite-domain minimum endpoint was 270, accounting for the previous witness and any improved joins. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `9634113ab1b04328816ebe77183fa699cf67ac9906da7c5f26fa929db98a71d2`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `64b59044f853e5e2bcf44dc6be4b6c2c010de90789b83d1ae9e565e921ae2ec7`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The four 64-bit words contain distances at most 192. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤42. This implementation does not prune reversal pairs. Expected final output: `catalogue=1158 range=0-1157 rulers=410628 checks=26690820 better=0 best=270`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=192,H=270,lo=0,hi=1158;int best=270;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);
  B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;
  newEnds.a|=1;
  dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prev=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prev,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected counts in zero-based catalogue order:
```text
1840,1576,1602,1284,1212,1012,1132,1070,1214,1092,1264,1066,1578,1568,1442,1246,1264,1336,904,1058
1086,1108,1112,1222,1034,980,818,1014,900,1012,784,874,876,804,786,730,854,912,994,772
688,716,740,794,792,662,682,650,798,734,694,752,566,678,696,598,968,908,972,804
904,870,600,832,756,800,856,788,704,722,670,558,666,592,638,678,666,646,700,618
722,498,610,534,530,590,516,540,522,610,490,538,536,614,500,432,918,746,708,622
712,642,560,568,630,572,654,652,680,726,642,510,458,624,456,468,528,636,522,572
572,530,586,538,538,370,550,630,522,466,414,532,486,422,416,484,404,382,450,416
398,408,438,424,398,430,400,318,412,324,1082,1014,958,984,904,846,710,780,626,700
816,752,798,528,826,584,594,570,644,646,648,558,534,574,594,778,548,518,468,540
474,658,658,604,602,424,426,866,706,684,730,770,518,552,522,632,884,602,756,470
628,580,486,544,468,486,570,660,564,578,488,464,520,440,538,454,538,436,442,442
340,482,480,464,480,406,450,348,314,348,518,386,332,310,626,454,422,402,418,406
414,452,476,462,410,494,508,382,476,324,324,446,468,426,526,368,328,416,352,376
318,382,338,324,352,374,322,458,358,312,328,334,234,308,490,444,332,332,350,338
250,420,318,334,292,204,288,202,260,158,160,458,486,620,498,334,402,376,494,428
514,402,406,360,356,440,332,362,402,354,336,384,370,330,402,400,366,356,400,356
376,392,286,288,424,440,526,322,444,350,298,396,370,380,394,316,342,430,344,334
458,328,410,376,324,276,322,252,302,282,348,236,410,330,266,386,324,220,244,360
328,318,240,256,264,274,208,236,192,192,206,224,280,288,196,260,192,288,222,288
350,296,174,202,152,182,256,200,242,312,274,278,224,240,282,230,190,170,214,148
192,260,140,284,260,220,194,258,232,148,230,208,272,234,198,168,238,268,216,244
230,292,256,270,342,352,162,202,318,226,286,254,212,266,242,244,314,152,294,284
226,288,224,296,218,204,162,140,208,186,208,150,170,80,446,556,466,338,402,332
344,314,430,490,324,392,312,294,320,276,392,372,314,350,440,366,372,364,306,284
430,272,320,220,556,420,352,262,416,328,266,456,456,404,444,352,262,318,436,272
362,324,278,290,300,288,330,346,292,264,292,254,294,426,308,378,302,278,264,178
174,258,336,192,348,250,286,404,222,230,248,230,192,176,218,250,158,280,240,204
198,224,240,250,252,234,240,224,288,132,200,234,212,230,236,206,186,280,160,200
180,178,314,280,310,266,194,266,300,178,342,192,246,182,120,334,278,270,194,306
244,216,222,354,162,200,252,206,142,210,102,82,84,64,34,108,128,82,92,144
114,102,124,122,118,134,108,148,112,146,98,174,156,78,130,102,108,118,448,578
422,420,302,314,328,350,506,398,372,278,290,388,284,350,328,286,340,350,232,286
194,336,214,254,132,640,394,394,314,408,340,396,304,326,304,358,314,338,240,278
280,356,362,346,340,264,328,240,274,378,276,214,358,246,220,186,170,188,264,274
302,280,228,218,142,156,226,278,380,316,288,270,196,286,274,308,276,318,190,154
222,238,298,170,280,220,186,276,232,282,238,278,284,286,280,332,236,260,218,240
300,294,280,182,244,210,182,200,104,92,154,40,56,138,156,84,152,116,142,160
130,172,156,182,136,186,108,146,100,78,88,62,42,156,128,116,68,166,148,108
196,186,118,168,584,538,498,322,330,376,384,392,434,322,274,248,266,282,334,202
268,224,314,242,192,190,192,180,538,438,312,434,454,516,398,416,336,438,336,350
382,320,220,194,292,352,212,240,220,164,210,316,250,272,214,316,218,188,246,226
208,208,206,168,214,206,188,224,168,274,232,348,194,210,330,236,222,290,304,250
298,296,230,302,200,214,272,168,158,308,330,236,232,220,104,134,112,98,204,96
122,146,68,102,82,264,102,92,72,140,94,66,88,172,140,128,78,112,264,102
142,114,102,148,122,130,218,594,544,492,528,366,464,354,384,420,336,310,302,362
274,268,288,252,244,262,246,232,322,356,386,232,302,252,184,288,296,330,198,280
140,198,192,260,216,176,314,404,330,252,334,304,360,242,280,338,204,188,222,256
144,184,206,220,272,358,466,256,278,240,348,354,146,294,264,194,262,234,138,136
154,136,124,92,246,94,112,94,144,134,116,110,164,154,110,100,204,188,194,164
126,250,176,112,686,550,508,354,404,354,348,544,410,460,372,404,320,382,494,330
388,304,284,392,338,272,216,348,324,344,288,312,234,340,308,290,270,258,192,154
136,138,214,124,194,72,126,152,152,130,94,316,282,384,288,340,370,302,272,404
182,126,130,188,168,136,122,114,150,188,122,114,226,196,190,124,154,216,186,232
572,498,418,408,366,394,332,252,340,236,318,338,372,252,294,262,468,310,366,260
292,268,324,326,230,248,160,430,374,320,294,282,290,302,240,274,272,196,118,260
160,174,118,148,172,224,162,224,134,216,110,244,198,262,186,258,594,460,496,456
410,336,360,330,430,290,402,300,336,274,374,340,370,254,334,394,258,282,242,248
198,224,202,178,102,94,154,184,206,170,108,164,184,214,180,214,288,270
```

Every catalogue row has zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 82, 91, 101, 116, 133, 145, 166, 190, 204, 212, 239, 252, 259, 270]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=192 and A[-1]==270
```

---

## Source: [sidon-fixed-prefix-span193.md](sidon-fixed-prefix-span193.md)

Source blob: `76e999f44ef1106a719481d47983e6fc25c702dd`.

## Independently replayed span-193 optimum 263 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 193. The minimum possible final endpoint of a Sidon set is exactly **263**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 193. The established span-192 theorem gives exact optimum 270 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 193 is 193. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,43 of sum 193 gives exactly 1436 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=193. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. It additionally rejects an adjacent pair of gaps whose sum equals a reserved gap, since that would create a repeated nonconsecutive difference. This prefilter is necessary and cannot discard a valid ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 270 at exact span 193, the shift T is in 13,...,76, exactly 64 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** The orientation-pruned method and independent 256-bit occupancy/endpoint-distance method matched all 1436 per-set counts: 630,252 ordered rulers, 40,336,128 shift tests, 1 improving join relative to endpoint 270. The prior 600-row paired checkpoint was revalidated against both retained logs, with 368,886 oriented rulers and no improving joins; the remaining 836 rows were independently enumerated and reconciled. There was exactly one valid join below 270 across all 1,436 gap sets, in zero-based row 602, with shift T=70 and endpoint 263. Thus the displayed set is unique among all fixed-prefix extensions of appended span at most 193 having endpoint below 270. Every possible endpoint below the previously established 270 was checked; the attaining witness and enumeration prove the stated optimum. No claims for larger finite spans or infinite density follow.

Counts fingerprint (SHA-256 of comma-delimited decimal ordered-ruler counts, no newline): `b653230bd2e767f1cbc9ba519b8fd7d63be44469c70c4fa1ef6871b8e48b2642`. Joint census fingerprint (comma-delimited count:improvements pairs, no newline): `a09482b6b0d28479884c0ae5ad74c2f968c97e7e5dcc4058edd265c06023233a`.

### Standalone independent exact bitmap verifier

Compile the following C++17 code and run with no arguments to enumerate every gap set. The four 64-bit words contain distances at most 193. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤43. This implementation does not prune reversal pairs. Expected final output: `catalogue=1436 range=0-1435 rulers=630252 checks=40336128 better=1 best=263`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=193,H=270,lo=0,hi=1436;int best=270;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){
  ++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);
  B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;
  newEnds.a|=1;
  dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prev=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prev,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected counts in zero-based catalogue order:
```text
2284,2200,1870,1650,1514,1324,1288,1364,1420,1454,1562,1526,1296,2078,2016,1666,1596,1320,1742,1336
1432,1476,1470,1210,1362,1452,1382,1078,1212,1284,1182,1256,1142,1166,1246,1098,950,1178,1112,1194
1048,1318,832,934,1010,1030,1180,946,962,804,1138,932,1126,816,820,862,764,748,848,958
692,1280,1436,1048,1130,1106,1056,1034,1008,914,1076,1044,1320,1064,880,900,820,862,1014,774
884,942,880,940,864,690,916,782,826,832,758,716,826,810,576,690,712,740,718,746
766,682,760,740,634,1014,1018,936,830,904,794,696,796,976,898,810,800,848,760,798
942,652,600,614,756,564,790,650,770,622,710,786,806,698,786,714,672,552,626,788
758,584,540,534,628,558,762,618,564,594,516,652,494,584,626,648,602,530,640,524
558,510,460,486,462,462,420,408,386,1406,1276,1016,1480,1038,1100,956,1020,902,882,1126
1012,968,988,872,780,706,744,726,988,1008,742,966,694,738,720,838,630,588,620,640
690,698,760,710,1026,614,720,648,624,1062,990,1002,836,946,766,800,732,796,864,800
758,646,740,688,790,750,650,654,744,652,908,848,742,816,490,642,534,666,672,612
556,618,600,474,616,436,624,564,788,558,558,480,540,502,660,532,642,570,494,516
444,510,366,792,644,630,642,556,578,544,456,590,590,618,580,574,604,522,506,490
552,458,634,618,480,580,556,374,478,498,510,492,502,336,428,518,336,604,442,452
484,426,626,418,430,494,552,438,334,396,420,478,480,408,436,470,570,402,456,570
446,410,494,452,294,472,432,316,284,302,276,322,194,562,610,752,618,616,474,478
480,622,472,492,672,550,458,432,532,600,474,594,502,490,360,532,508,458,522,500
550,456,544,386,470,474,498,364,418,274,558,648,532,546,488,480,402,396,472,600
396,550,492,440,444,458,514,392,510,472,484,414,428,404,402,360,324,416,296,384
370,412,442,396,304,444,378,390,340,290,386,530,332,400,338,418,366,338,350,378
320,366,300,240,306,412,282,342,220,356,320,334,294,342,358,428,308,432,258,280
308,256,228,312,302,348,364,300,390,344,272,280,348,380,398,290,302,362,206,296
306,320,296,260,318,354,336,290,318,270,322,276,174,240,272,320,354,260,382,256
188,296,348,236,312,270,356,282,284,278,402,502,386,220,262,272,378,228,288,294
278,216,348,328,302,290,286,356,216,320,256,372,308,364,280,308,314,290,346,204
206,166,254,334,220,254,264,280,298,254,158,112,530,880,596,558,468,456,408,510
568,662,640,416,446,318,454,324,394,606,520,462,506,534,532,428,320,364,534,404
448,526,498,350,332,566,460,556,426,460,438,320,512,586,474,596,544,418,430,382
482,450,466,500,328,376,352,494,412,526,406,364,262,428,286,314,322,324,470,408
486,366,522,314,382,320,284,288,272,278,230,378,316,354,468,302,226,338,424,188
370,278,324,278,250,320,390,344,342,366,290,222,290,356,264,414,356,310,174,302
260,282,308,136,286,256,260,350,310,328,224,324,212,356,320,328,284,408,430,364
312,324,344,316,236,400,382,248,332,250,252,404,140,222,362,312,232,438,194,438
298,330,324,174,362,362,336,286,200,246,240,226,224,284,190,118,132,170,96,72
54,148,228,106,140,186,144,100,128,108,94,138,132,138,172,114,256,170,98,148
178,156,228,296,174,76,112,142,142,134,82,212,110,746,688,554,522,408,356,410
466,556,710,516,460,448,360,486,478,614,422,366,374,520,394,334,316,372,348,338
268,366,234,668,468,600,466,414,506,410,438,550,422,456,340,302,400,368,326,436
486,324,468,456,470,420,526,402,342,398,444,428,362,418,392,316,250,528,318,376
272,322,228,438,416,358,328,372,298,306,248,300,232,342,334,386,380,250,366,270
252,354,374,326,290,402,282,382,234,218,268,304,252,246,360,318,398,346,270,294
320,506,274,262,324,360,262,376,394,338,292,350,326,344,348,348,258,286,476,290
384,266,302,320,268,308,232,150,294,178,150,146,84,86,122,138,170,64,226,126
124,198,158,194,296,180,152,156,200,228,248,224,124,150,150,124,192,126,122,120
84,58,204,202,158,88,82,202,238,160,176,238,210,262,124,156,152,100,64,742
848,700,454,432,468,480,562,518,538,284,274,382,430,380,416,426,364,314,320,206
396,292,346,214,294,180,716,566,464,578,596,646,568,470,450,538,580,354,442,514
336,436,288,290,348,506,290,324,306,240,282,292,252,414,440,250,428,354,374,360
318,308,428,238,272,284,246,312,182,422,330,224,324,234,186,270,320,290,392,314
384,304,242,486,384,374,318,272,408,344,404,494,294,366,304,410,182,276,254,250
282,384,370,452,332,338,338,282,216,232,174,152,140,102,230,240,130,164,162,138
134,138,120,112,182,212,210,198,144,198,182,150,138,114,230,156,172,110,218,128
68,304,242,196,166,204,192,118,98,146,138,76,184,136,220,232,904,580,726,610
612,492,564,548,504,496,488,494,400,452,342,246,356,358,302,372,390,272,332,256
348,464,358,400,362,324,392,316,278,452,290,330,422,300,266,256,270,314,248,278
306,212,296,430,398,490,400,438,400,370,290,410,352,376,450,198,292,266,298,310
238,200,270,274,364,280,360,394,474,420,356,332,408,278,324,400,244,308,340,372
222,200,258,264,230,360,142,270,240,192,216,148,178,194,96,134,236,188,130,134
146,110,120,194,186,194,242,190,164,140,106,146,188,280,228,148,156,200,140,258
306,286,182,88,874,870,514,614,514,472,432,644,586,428,542,518,524,554,624,480
510,482,418,396,344,426,338,476,298,348,420,374,334,366,284,274,312,340,376,274
400,340,364,246,178,224,210,198,174,268,190,126,196,216,204,256,194,190,144,200
108,438,360,544,348,404,452,380,300,404,508,506,330,352,176,170,188,200,198,190
264,184,220,168,102,66,198,172,148,310,232,268,188,270,176,236,160,308,332,308
210,214,262,850,628,546,592,524,504,440,542,436,464,320,274,522,414,392,420,366
310,300,460,442,438,414,380,326,428,292,340,332,384,266,302,236,272,548,382,436
464,466,484,448,380,346,340,262,344,346,222,186,278,226,208,268,170,172,168,110
170,212,212,224,282,204,192,194,242,160,224,244,224,214,256,194,324,190,304,364
882,782,592,660,538,508,524,536,470,432,324,484,444,360,352,384,504,488,506,412
424,458,432,364,320,368,314,276,262,274,248,306,356,220,190,162,144,266,264,270
266,248,160,160,244,240,350,270,214,222,242,372,284,220,334,352
```

Expected improving-join counts by catalogue row (all unlisted rows have zero):
```text
602:1
```

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=193 and A[-1]==263
```


---

## Source: [sidon-fixed-prefix-span194.md](sidon-fixed-prefix-span194.md)

Source blob: `701a0aef6f913037c22f822a6530e5e7b4bdc84b`.

## Independently replayed span-194 optimum 263 (24 December 2026)

**Theorem extension.** With fixed prefix {0,1,4,6}, append exactly fourteen strictly later integer marks with appended span at most 194. The minimum possible final endpoint of a Sidon set is exactly **263**. This is a restricted finite theorem, not a solution of infinite Erdős #39.

An attaining witness is
```
0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263
```
Its 153 positive pairwise differences are all distinct, directly checked by integer enumeration. Its appended span is 193. The established span-193 theorem gives exact optimum 263 on all smaller spans.

**Exact search.** The six positive prefix differences are 1 through 6. Each of the thirteen consecutive gaps of the appended block is distinct and at least 7, and their sum at exact span 194 is 194. Enumerate all increasing gap sets in lexicographic order by selecting a next gap d with n*d+n*(n−1)/2≤s, where n gaps and sum s remain. An independent subset DP counting 13-element subsets of the integers 7,...,44 of sum 194 gives exactly 1763 sets. No larger gap is feasible, since the other twelve gaps sum to at least 7+8+...+18=150.

For each gap set, enumerate permutations producing normalized marks 0=y0<...<y13=194. Premark all thirteen adjacent gap differences. On adding a new mark, test each new nonconsecutive difference against those reserved and all previously formed differences; new differences from a common endpoint are automatically distinct. This enumerates every valid ordered ruler. Reversal preserves all internal differences. The first implementation retains only permutations whose last gap exceeds their first, and tests both orientations of each resulting ruler. It additionally rejects an adjacent pair of gaps whose sum equals a reserved gap, since that would create a repeated nonconsecutive difference. This prefilter is necessary and cannot discard a valid ruler. The independent implementation enumerates both orientations without any reversal pruning, using a bitset representation of all occupied differences and endpoint distances.

A first later mark T must be at least 13, since T−6 cannot repeat differences 1 through 6. To beat the old incumbent 263 at exact span 194, the shift T is in 13,...,68, exactly 56 possibilities. All cross-prefix differences T+y−a exceed 6. Distinct cross differences cannot coincide, because equality for different pairs would force an appended difference equal to a prefix difference between 1 and 6. Consequently the only possible remaining collisions are between a cross difference and an appended internal difference. Every such shift was exhaustively checked.

**Independent full census.** Two methods completed and matched every row of the initial 700-set tranche in an earlier execution (rows 0–699: 489,658 oriented rulers, 27,420,848 shifts, zero improved joins). The environment restart removed the earlier raw per-row logs; the verified aggregate checkpoint was preserved in research reports. The interrupted rows 700–839 were not counted. They were restarted along with the rest. The reconstructed orientation-pruned and independent 256-bit methods matched all 1,063 new rows (700–1690 jointly logged before another runtime interruption; 1691–1762 resumed with both methods completing and matching, independently rechecking any overlapping bitmap rows) (700–1762), 377,036 rulers, 21,114,016 shifts and 0 improving joins. Total: 1,763 catalogue rows; 866,694 ordered rulers, 48,534,864 shift tests; 0 improving joins relative to endpoint 263. The full-domain exact minimum was 263, from the earlier witness and any improvement. Every possible endpoint below the prior optimum 263 was excluded or found by the independent search. No claims for larger finite spans or infinite density follow.

The remaining-tranche per-row count fingerprint (SHA-256 of comma-delimited decimal counts, no newline; rows 700–1762) is `aedbd2c3e6298463080d66d708854d6e522b1d8e589ae92fc6d7cde06541da25`. Joint counts:improvements fingerprint is `da25b7da7e8cab645cefa0a718c1b9c067049e257aa2eb6c0c1b8ffad94f7022`. Complete fresh standalone replay is provided below, independent of any retained checkpoint.

### Standalone independent exact bitmap verifier

Compile this C++17 code and run with no arguments to enumerate every one of the 1,763 gap sets. The four 64-bit words store distances at most 194. Appending gap d left-shifts the endpoint-distance bitset by d; remove bit d to obtain the newly formed nonadjacent differences, test intersection against the occupied difference set, and set bit zero in the shifted endpoint-distance set. No truncation occurs, and d≤44. This implementation does not prune reversal pairs. Expected final output: `catalogue=1763 range=0-1762 rulers=866694 checks=48534864 better=0 best=263`.

```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=194,H=263,lo=0,hi=1763;int best=263;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Remaining-tranche expected ordered-ruler counts in zero-based catalogue order (rows 700–1762):
```text
454,216,256,486,504,502,508,366,400,436,372,348,340,472,366,246,300,306,378,392
358,316,274,446,298,302,316,246,376,392,354,390,280,388,312,326,256,376,374,286
342,342,234,190,350,394,286,402,328,340,346,328,298,446,358,458,300,438,322,208
424,480,398,516,376,410,322,332,294,472,376,382,266,434,316,404,216,292,224,200
348,308,418,280,368,420,362,268,370,318,420,490,250,244,354,436,252,568,256,270
142,256,306,260,272,286,312,404,332,212,194,206,170,188,158,96,62,292,274,196
124,134,248,198,200,160,132,166,170,100,134,180,178,180,178,258,256,192,112,170
100,248,196,198,228,230,332,230,90,128,102,140,192,248,126,68,176,202,260,232
750,832,606,782,474,442,464,602,646,862,702,676,454,408,606,538,618,618,598,486
396,508,550,372,354,290,484,498,348,364,442,326,390,822,722,756,606,552,542,546
590,496,592,412,614,572,468,414,414,492,404,558,492,372,670,604,488,546,566,444
534,418,546,406,572,326,292,426,490,382,456,344,560,366,458,452,382,286,272,366
446,604,368,428,252,280,360,300,366,408,238,368,472,414,376,500,402,310,378,428
344,350,428,392,388,282,320,416,424,350,346,244,318,396,304,388,336,420,318,500
354,482,346,372,294,414,360,440,274,374,408,352,310,506,384,482,494,362,354,398
280,328,380,434,270,258,392,372,504,254,512,414,316,358,284,346,230,394,434,260
180,274,252,248,210,228,208,124,98,234,164,176,126,296,158,128,152,184,218,220
160,220,174,174,286,198,204,184,232,254,182,214,284,110,198,206,166,210,182,174
248,240,156,180,106,68,246,256,258,160,144,104,74,290,280,192,196,110,240,266
280,180,234,292,124,206,140,112,234,58,890,894,754,536,546,456,562,688,686,618
482,422,360,394,424,416,468,388,370,340,490,486,282,328,406,398,368,290,410,292
816,790,446,678,702,580,610,648,594,512,724,568,418,534,658,520,418,490,496,420
322,412,416,526,256,306,394,330,290,184,364,346,300,300,446,386,412,466,558,342
382,386,438,354,322,284,332,408,286,280,252,352,300,430,294,310,388,276,276,306
296,368,308,364,582,290,480,312,312,382,240,494,426,386,430,364,328,408,428,484
508,356,368,346,392,346,322,264,380,190,184,264,254,340,536,432,482,298,366,442
250,330,384,366,236,300,284,262,184,162,162,230,228,240,166,210,172,124,158,150
184,170,170,150,280,168,258,312,238,126,228,168,260,212,316,178,156,130,134,332
176,166,164,144,174,194,144,92,166,306,316,186,268,176,220,88,286,228,162,72
230,186,136,92,290,176,110,430,254,206,284,1186,912,882,802,704,754,556,756,552
656,510,582,478,524,542,530,432,424,366,400,324,384,406,376,434,346,298,404,520
534,510,636,360,524,362,452,354,450,434,328,550,480,494,292,344,234,414,254,348
434,390,308,266,250,454,564,438,544,526,424,380,498,454,466,476,446,416,466,282
260,252,328,346,328,440,250,266,276,300,276,308,376,314,212,502,452,500,574,614
456,408,386,348,468,372,654,392,342,274,336,408,326,338,296,288,456,306,312,334
400,202,278,286,180,170,314,268,230,292,232,192,226,100,178,164,182,168,256,186
218,210,204,278,176,162,282,272,174,210,216,216,218,226,142,170,306,302,286,262
256,236,154,146,246,196,294,242,318,306,332,222,226,108,158,962,860,662,708,548
606,486,622,818,550,646,596,640,552,676,644,614,540,616,592,466,510,464,468,500
418,476,444,420,312,434,460,474,530,466,306,430,412,384,346,328,414,462,308,372
350,356,292,166,300,296,230,196,278,352,270,224,124,230,224,266,250,200,228,196
158,152,238,164,144,430,400,424,460,376,380,564,532,446,294,464,530,420,420,470
292,454,386,162,216,176,232,218,180,290,212,212,298,290,258,254,148,152,58,236
230,142,156,196,290,242,216,320,264,158,96,310,144,218,130,228,302,266,258,330
270,248,174,278,320,352,994,832,762,758,682,640,520,640,548,426,480,454,406,578
598,416,474,398,326,436,356,614,500,478,500,548,586,372,450,416,460,290,432,438
412,334,258,258,324,572,458,494,572,472,492,548,510,432,366,402,408,404,304,346
386,414,310,328,292,320,260,274,306,208,340,224,284,112,210,176,188,278,318,232
302,288,184,228,250,162,238,198,250,164,216,260,338,204,266,298,258,360,204,306
464,300,396,282,408,372,1050,868,754,736,628,606,506,734,532,594,458,538,572,576
484,400,434,318,424,600,518,508,440,470,590,562,476,476,364,456,424,382,378,428
352,312,268,258,364,260,264,298,238,268,176,226,208,306,302,292,366,316,350,284
204,214,154,50,314,222,372,302,382,190,198,292,344,342,282,310,316,250,466,356
262,452,446
```

Every catalogue row had zero improving joins.

Independent direct verification of the attaining witness:
```python
A=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
D=[x-y for i,x in enumerate(A) for y in A[:i]]
assert A==sorted(set(A)) and len(A)==18 and len(D)==len(set(D))==153
assert A[:4]==[0,1,4,6] and A[-1]-A[4]<=194 and A[-1]==263
```


---

## Source: [sidon-fixed-prefix-span195.md](sidon-fixed-prefix-span195.md)

Source blob: `17fdf1bef0abbcf84a60633209ed6955703a7309`.

# Independently verified finite Sidon optimum through appended span 195

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 195. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **263**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,70,94,106,122,129,154,168,183,205,225,236,246,255,263` has 153 distinct positive pairwise differences and appended span 193. The prior [span-194 result](sidon-fixed-prefix-span194.md) proves endpoint 263 is optimal on all smaller spans.

## Exhaustive exact reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 195 at the exact new span; their maximum is 45 since the other twelve sum to at least 150. Enumerate all sorted distinct gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 2164 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=195. Premark all thirteen adjacent gaps as occupied differences. When appending another normalized position, reject if any new nonadjacent difference is already occupied; all new differences from a common endpoint are inherently distinct. This test enumerates exactly all valid internal rulers. Reversal preserves the difference set, and the first independent verifier visits one orientation (last gap larger than first gap), then tests both orientations. It can also reject adjacent pairs whose sum equals an already reserved gap, necessarily a collision. The second verifier performs no reversal pruning; its endpoint-distance and occupied-difference bitsets are shifted exactly using four 64-bit limbs and retain all distances up to 195.

The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 263 with exact appended span 195, test precisely T=13,...,67, i.e. 55 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain. The two independent implementations test every potential shift.

## Independent full census

Both implementations matched all 2164 catalogue row counts and improving-join counts: **1,325,418 oriented rulers, 72,897,990 shift checks, 0 improving joins** below the prior endpoint 263. The optimal value follows by selecting the smallest exact verified endpoint, including the earlier witness. No conclusions follow for bigger spans or the infinite density problem.

SHA256 fingerprints of comma-delimited counts (no final newline): `a3d85dd5414dd9c6c17e6cf7ff5b80b2542b540e6686c2b3a8f4eb71121bcfbd`, and count:improvements pairs `ce9e53f75f475821465a2fa48f9b4650c57d2ad31d7a13f61d3bd5372f459379`.

## Reproduction

Independent catalogue count and attaining witness check:
```python
D=[[0]*196 for _ in range(14)]; D[0][0]=1
for g in range(7,46):
    for k in range(13,0,-1):
        for s in range(g,196): D[k][s]+=D[k-1][s-g]
assert D[13][195]==2164
W=[0, 1, 4, 6, 70, 94, 106, 122, 129, 154, 168, 183, 205, 225, 236, 246, 255, 263]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=195 and W[-1]==263
```

Independent array reversal verifier (save as verify.cpp, compile C++17 with -O3, run without arguments):
```cpp
#include <cstdio>
#include <cstdint>
#include <cstdlib>
using namespace std;
int L=195,H=263,lo=0,hi=2164;
int g[13], y[14];bool used[512];unsigned adjacency[13];
long long total=0,better=0,sets=0,row_rulers=0,row_better=0;int best=263;
void witness(int t,bool rev){
 int end=t+L;if(end>=best)return;best=end;
 printf("BEST %d T=%d reverse=%d P=",end,t,rev);
 for(int j=0;j<14;j++)printf("%d,",rev?L-y[13-j]:y[j]);puts("");fflush(stdout);
}
void visit(unsigned mask,int k,unsigned lim,int last){
 if(!mask){
  row_rulers+=2;
  for(int t=13;t+L<H;++t){
   bool a=false,b=false;
   for(int j=0;j<14&&!(a&&b);++j){
    int p=t+y[j],q=t+L-y[j];
    a|=used[p]||used[p-1]||used[p-4]||used[p-6];
    b|=used[q]||used[q-1]||used[q-4]||used[q-6];
   }
   row_better+=(!a)+(!b);if(!a)witness(t,false);if(!b)witness(t,true);
  }return;
 }
 if(!(mask&lim))return;
 for(unsigned m=mask&(last<0?8191u:adjacency[last]);m;m&=m-1){
  unsigned b=m&-m;int i=__builtin_ctz(b),p=y[k]+g[i],j=k-1;
  if(k==12&&!(b&lim))continue;
  for(;j>=0;--j)if(used[p-y[j]])break;if(j>=0)continue;
  for(j=0;j<k;j++)used[p-y[j]]=true;
  y[k+1]=p;visit(mask^b,k+1,k?lim:~((b<<1)-1),i);
  for(j=0;j<k;j++)used[p-y[j]]=false;
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=sets++;if(z<lo||z>=hi)return;
 row_rulers=0;row_better=0;for(int d:g)used[d]=true;
 for(int i=0;i<13;i++){adjacency[i]=0;for(int j=0;j<13;j++)if(i!=j&&!used[g[i]+g[j]])adjacency[i]|=1u<<j;}
 visit(8191,0,~0u,-1);for(int d:g)used[d]=false;total+=row_rulers;better+=row_better;
 printf("ROW %d %lld %lld cumulative=%lld best=%d\n",z,row_rulers,row_better,total,best);fflush(stdout);return;}
 int n=13-k;for(int i=a;n*i+n*(n-1)/2<=rem;i++){g[k]=i;gen(k+1,i+1,rem-i);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);best=H;gen(0,7,L);printf("FINAL spans=%d sets=%lld range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",L,sets,lo,hi-1,total,total*(H-L-13),better,best);}
```

Independent bitset full orientation verifier (same compilation, no arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=195,H=263,lo=0,hi=2164;int best=263;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
void dfs(unsigned m,int k,B ends,B occupied){
 if(m==0){++row;
  for(int t=13;t+L<H;t++){
   ++tests;bool ok=true;
   for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
   if(ok){++good;if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  }return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;dfs(m^b,k+1,newEnds,add(occupied,newDif));
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 dfs(8191,0,B{1,0,0,0},occ);total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);gen(0,7,L);printf("FINAL catalogue=%d range=%d-%d rulers=%lld checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Expected final totals: `rulers=1325418 checks=72897990 better=0 best=263`.

Expected canonical row ordered-ruler counts (index 0..2163):
```text
3314,3110,2752,2876,2424,2126,1910,2158,2268,2144,2268,2352,2204,2366,2882,3132,2582,2540,2254,2434
2066,2264,2180,2104,2040,2328,2362,2220,2020,2036,1978,1860,1804,1714,1764,1776,1596,1866,1830,1620
1620,1774,1884,1504,1622,1592,1614,1184,1454,1354,1616,1636,1534,1406,1270,1426,1566,1824,1302,1620
1282,1292,1346,1386,1088,1350,1512,1188,1258,1262,2070,2154,1686,1814,1800,1954,1434,1428,1662,1652
1292,1648,1812,1576,1600,1534,1342,1462,1262,1160,1380,1150,1524,1300,1484,1362,1404,1468,1148,1270
1318,1194,1090,1122,1206,1260,966,1330,1258,1268,872,1238,1022,1042,974,986,1216,950,1190,1100
1120,1128,1548,1498,1352,1376,1440,1308,894,1308,1296,1084,1360,1448,1294,1430,1102,1340,1166,1370
1170,1054,1132,926,1066,1252,948,846,1108,1184,1038,1036,1124,1216,984,974,990,1154,846,1080
998,892,932,906,932,838,1136,760,742,828,888,1022,734,834,928,954,870,1032,1048,872
1022,1080,872,820,722,1010,1150,846,656,922,872,896,984,824,892,880,790,778,756,860
554,852,542,670,534,552,1870,1994,1508,1922,1692,2012,1202,1536,1358,1594,1378,1626,1466,1666
1316,1452,1170,984,1412,1178,1052,1454,1332,1398,1284,1084,1290,1204,1270,1146,1080,1146,1108,1006
1016,1196,1034,1428,950,1116,1106,1008,848,978,960,984,1002,796,1604,1372,1720,1312,1326,1340
1624,1176,954,1510,1522,1082,1314,1018,1138,1002,1026,1080,1052,1158,890,1098,1010,1152,1248,1020
1180,1180,1096,862,1054,984,1224,914,1010,924,936,944,950,856,802,824,1008,708,1040,836
822,1054,792,1130,978,656,902,718,834,734,808,724,944,810,792,978,852,780,652,814
714,920,680,618,526,762,1102,1104,1046,1160,942,868,906,636,722,1082,1202,968,988,886
836,782,884,854,674,898,876,578,858,850,928,916,914,876,868,794,790,788,692,652
700,780,624,536,538,596,652,818,626,678,872,694,904,660,776,656,672,700,812,634
776,872,764,636,764,874,452,522,566,552,696,694,594,688,722,858,526,598,410,682
636,706,710,872,758,712,482,702,682,688,694,826,700,642,544,508,414,528,614,468
426,556,624,344,430,352,258,882,1006,1030,1104,938,756,654,718,946,910,1016,904,1078
966,686,686,680,802,740,762,766,764,796,590,670,782,766,582,732,688,618,802,776
828,662,506,778,732,672,604,576,772,592,666,836,914,868,712,972,814,714,692,572
928,958,674,876,596,900,648,790,734,776,740,732,678,580,858,714,786,666,566,540
684,680,682,472,506,694,656,406,570,538,770,736,560,708,594,418,728,456,572,726
534,480,604,472,732,510,562,640,496,534,560,562,714,686,576,552,610,588,504,656
476,430,380,536,586,520,594,454,590,386,598,470,642,430,434,508,546,382,552,540
462,472,346,386,356,522,444,396,390,392,528,474,492,450,506,472,424,534,404,388
464,392,462,504,610,492,346,548,494,324,522,360,402,386,346,388,314,434,528,532
648,440,352,472,308,562,496,512,446,462,440,520,402,256,430,496,406,356,360,576
532,628,620,572,446,406,308,450,720,596,588,436,410,604,500,560,408,412,496,632
558,420,518,430,470,474,432,318,330,458,484,452,390,480,596,392,438,374,454,494
328,540,506,492,530,510,352,414,360,350,344,372,364,486,484,556,738,452,522,408
460,624,586,412,398,430,334,258,386,232,274,268,294,466,258,304,350,496,472,446
406,380,440,298,358,202,314,342,114,898,1278,990,1054,830,650,500,650,828,852,972
806,770,684,484,688,598,648,714,964,844,834,712,856,812,788,704,664,424,612,662
756,430,478,636,686,552,684,516,512,962,710,710,656,806,764,560,648,976,806,810
890,976,712,630,662,692,692,590,580,556,706,722,696,608,572,486,752,740,480,760
730,690,604,406,662,568,630,462,582,556,570,436,592,644,874,698,530,628,656,594
524,540,482,558,614,386,568,542,438,318,352,704,564,622,700,466,476,528,616,492
348,486,480,602,322,536,372,478,432,498,550,388,382,444,560,624,470,536,360,360
434,374,560,564,514,490,536,600,428,448,450,382,430,558,454,274,538,456,270,368
286,480,488,494,456,390,582,396,356,356,500,424,420,646,512,612,542,516,412,282
624,648,510,518,528,364,552,466,420,440,618,588,414,464,372,604,454,420,386,490
324,426,246,524,326,466,600,456,428,496,554,416,332,474,470,454,436,418,428,458
460,448,542,388,468,494,440,444,246,484,210,334,344,326,232,416,348,448,362,408
456,296,308,258,232,290,286,208,218,144,78,326,366,334,192,184,302,246,228,204
242,212,152,196,260,168,182,176,268,192,192,202,220,320,354,232,320,278,170,242
126,244,240,206,356,256,334,306,382,352,214,102,126,94,212,150,188,242,248,290
264,138,54,190,146,194,224,384,198,1044,1046,1066,866,664,572,516,806,824,840,1166
834,968,698,582,720,744,746,830,634,646,472,796,696,822,608,504,418,584,678,432
416,648,658,466,438,464,1026,806,724,722,820,780,688,796,876,802,496,790,590,872
578,462,520,638,730,488,574,610,506,534,862,684,600,620,820,906,550,644,602,592
560,546,740,630,412,476,520,782,458,540,494,500,458,742,534,544,576,508,454,438
642,654,634,534,478,586,434,392,324,408,400,498,378,380,540,492,494,482,514,366
424,376,522,398,512,402,496,462,472,518,510,430,518,516,570,526,454,480,462,294
394,454,564,432,376,594,368,532,476,340,604,506,676,488,414,510,274,486,678,456
488,430,650,416,362,436,482,546,382,478,500,530,472,456,586,430,380,392,518,396
436,392,396,416,396,588,490,490,610,496,336,562,654,376,412,460,358,278,404,486
354,422,404,322,438,304,270,406,326,250,298,274,174,166,392,238,312,202,164,318
308,238,192,174,298,250,280,156,390,238,208,234,340,322,140,272,222,254,284,294
282,366,386,250,302,150,172,242,208,162,280,236,138,252,220,250,296,332,298,190
224,134,102,354,394,248,224,336,164,152,116,344,348,284,236,268,182,104,358,298
326,294,280,202,258,382,358,152,192,236,166,292,174,298,314,38,136,1230,1324,1100
826,682,702,658,852,918,882,766,560,572,426,640,460,692,582,622,596,516,538,722
424,380,390,590,498,368,420,538,340,410,1244,1068,814,738,1018,848,888,914,766,698
974,746,856,608,602,838,628,454,574,548,614,636,600,512,630,490,342,422,518,596
432,542,448,322,396,622,428,434,312,646,708,488,632,532,566,498,576,436,590,582
412,430,508,514,376,406,470,408,538,352,526,354,498,432,478,436,368,426,262,438
390,432,314,626,506,508,656,448,562,716,510,350,410,454,308,372,634,430,490,516
534,440,538,564,582,530,496,554,486,456,438,482,376,484,476,436,372,216,346,274
364,358,424,550,646,622,636,472,500,526,486,696,412,396,486,622,404,430,332,252
338,334,224,274,202,184,266,262,234,298,332,286,232,194,210,160,224,208,172,244
164,174,170,384,324,248,224,370,424,222,236,160,274,280,238,260,336,242,442,352
262,264,106,462,310,324,228,210,192,76,266,214,318,202,128,162,414,344,410,236
368,290,230,212,296,380,148,428,326,268,154,160,318,328,222,206,114,336,298,180
170,88,574,420,264,308,294,326,160,1524,1050,1180,978,832,876,888,854,1004,968,746
806,580,738,750,678,584,586,588,472,548,636,420,490,508,574,504,608,508,412,660
710,696,534,682,624,554,532,574,458,588,354,396,490,514,554,482,792,542,452,408
312,390,556,336,398,520,394,574,294,374,470,406,278,634,664,638,532,692,600,672
548,576,666,508,646,664,580,620,616,378,390,284,518,292,446,452,374,314,348,450
404,302,260,330,322,460,512,358,432,234,572,602,740,660,592,600,440,740,414,494
526,480,500,484,312,556,386,498,450,432,694,250,440,342,584,250,458,482,432,358
468,528,392,564,460,264,460,404,284,258,274,266,276,216,462,338,258,200,328,224
310,236,160,238,216,182,374,216,182,224,358,218,340,320,362,386,194,262,318,336
236,330,304,266,246,146,286,226,258,332,154,414,232,190,142,366,488,334,276,334
214,172,186,348,222,246,308,258,408,278,398,448,438,420,258,312,230,154,176,218
204,1214,1280,1020,878,742,878,694,872,1110,932,854,776,916,830,822,940,788,780,784
638,654,658,606,702,566,636,640,714,656,576,516,660,582,682,628,492,612,574,618
500,544,482,550,728,598,340,596,598,540,520,476,578,452,502,464,416,262,440,404
228,338,346,442,442,276,324,170,234,392,260,430,290,270,350,322,242,338,226,154
212,176,258,246,212,678,456,696,582,520,532,688,636,524,614,482,482,538,632,640
646,500,494,496,530,480,458,520,178,280,300,324,324,292,218,294,354,392,226,320
254,426,360,214,462,316,340,344,228,130,114,230,424,342,156,226,390,288,406,188
448,410,286,444,182,162,308,408,248,290,246,204,316,186,356,468,280,130,436,468
370,334,272,334,308,304,474,414,418,326,1416,1042,972,930,862,824,752,792,812,560
724,612,660,594,624,576,720,574,652,618,516,500,452,524,740,680,726,600,706,520
580,758,464,672,606,508,560,428,426,512,552,434,420,336,386,390,370,716,542,666
666,582,564,554,676,484,604,530,542,468,550,628,432,362,432,456,566,506,522,424
348,292,558,288,348,286,508,256,402,272,212,298,264,236,234,230,372,210,276,344
386,442,340,342,446,310,334,434,292,266,250,358,234,306,136,334,206,300,326,338
482,368,210,348,214,326,414,376,432,236,232,338,372,396,376,328,472,172,394,400
354,442,388,1148,1304,998,966,882,950,668,916,724,742,694,648,562,690,806,634,716
550,518,452,408,842,602,804,524,624,698,780,636,680,598,476,470,512,644,454,426
350,472,490,452,410,360,454,428,444,392,342,336,394,344,282,256,212,392,354,242
424,390,412,430,452,424,450,324,266,338,238,338,250,102,298,364,406,414,414,510
422,272,376,216,90,332,336,414,440,386,258,302,430,258,358,492,420,540,402,358
486,582,634,702
```

All rows had zero improving joins.

