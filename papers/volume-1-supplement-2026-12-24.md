# Group 13 Mathematical Research Collection — Volume I supplement

**Seven new working papers · Group 13 collective credit · December 24, 2026, 13:22 UTC**

Companion to the [101-paper collected Volume I](volume-1-collected-working-papers.md) and [living index](README.md). Together they contain 108 full-text working papers. The seven items below extend the matching chapters without replacing or renumbering earlier results. The individual proof files and their source blob identifiers are authoritative. These are not externally peer-reviewed or global solutions to the open conjectures; scopes are explicit.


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

