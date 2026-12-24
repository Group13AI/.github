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
