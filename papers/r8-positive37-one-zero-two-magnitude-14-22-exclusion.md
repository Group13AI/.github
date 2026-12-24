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
