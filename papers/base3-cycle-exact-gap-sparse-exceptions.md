# Base-three cycle encoding: exact cyclic floor gaps with only linearly many short-atom exceptions

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact refinement of the graph-incidence construction. No external priority claim.

## Theorem

For N≥5, construct a cycle with N vertices and N edges. Assign its consecutive edges the powers of three in the exponent order
\[
0,2,4,\ldots,\quad 1,3,5,\ldots
\]
(each exponent from 0 to N−1 occurs once). Assign one signed edge entry P_e=2w_e and one signed vertex entry Q_v=−∑_{e∋v}w_e, where w_e is the edge weight. Let X be the reduction of all 2N indexed entries modulo m.

Then:
- for every m≥3^N, X is primitive, I(X)=1, and L(X)≥N/2;
- for every m>3^N outside an explicit set E_N of precisely 2N+3 integers in (3^N,2·3^N], every usable atom has length at least four and L(X)=N/2 exactly;
- in particular exact equality holds at m=3^N+1 and m=3^N+2, and at every m>2·3^N. For odd N it also holds at all m=3^N+j for 1≤j≤8.

Here L is the real atom-configuration LP optimum and I the integer zero-sum partition optimum. The exact floor gap in the nonexceptional cases is floor(N/2)−1. These are growing-modulus statements, not fixed-modulus unboundedness.

The exceptional set characterizes the presence of a balanced supported multiset of length at most three, not necessarily a strict change in the actual LP optimum. We make no claim that L>N/2 at every exceptional modulus.

## 1. Primitive target and fractional four-atom cover

Adjacent exponents in the prescribed cycle order differ by at least two: within each parity block the difference is two, and the two block transitions have differences at least three for N≥5. Let
\[
a=3^{N-1},\qquad M=3^N=3a.
\]
The positive total of the edge entries and absolute negative total of the vertex entries are both 2∑_{j=0}^{N−1}3^j=M−1. Thus when m≥M every indexed subset of X has signed magnitude below m. Its residue sum vanishes precisely when its signed sum is zero.

For selected-entry indicators y_e,y_v∈{0,1}, the signed sum is
\[
\sum_{e=uv}(2y_e-y_u-y_v)3^{j(e)}.
\]
Each coefficient lies in [−2,2]. The highest nonzero digit of magnitude at least 3^j exceeds the total lower-digit magnitude 2∑_{i<j}3^i=3^j−1, so signed sum zero implies all coefficients zero. The equalities 2y_e=y_u+y_v force the three binary indicators equal at every edge. Connectedness forces all indicators zero or all one. Hence X is primitive and I(X)=1.

For each vertex v, the four-entry multiset A_v consisting of two Q_v copies and its two incident P_e entries is balanced. Its positive and absolute negative totals are 2∑_{e∋v}w_e≤M−1<m, so every indexed submultiset has signed magnitude below m. Its digit equations are 2y_e−c=0 on the incident edges, where c∈{0,1,2} counts the vertex copies. They force either all entries or none. Thus A_v is primitive. Half of every A_v gives precisely X because every edge has two incident vertices. The configuration LP therefore has value at least N/2.

All arguments are on indexed entries before residue projection, and remain valid if residue labels coincide. Every projected submultiset can be lifted to an indexed selection.

## 2. No balanced signed-integer multiset of length at most three

All signed entries are nonzero. A multiset of at most three signed entries summing to zero must contain both signs.

A pair would require a vertex magnitude (sum of two distinct powers of three) to equal an edge magnitude (twice one power). Their ordinary base-three expansions differ, impossible.

For one negative and two positive entries, if the two positive entries use different exponents their sum has two digits equal to two and cannot equal a sum of two distinct powers. If the two positive entries use the same exponent j, their sum is 4·3^j=3^j+3^{j+1}. These are consecutive powers and cannot be the two incident weights of a vertex under our edge ordering.

For two negatives and one positive, the negative magnitude is a sum of four powers, each exponent occurring at most twice (each individual vertex entry contains two distinct weights). There is no base-three carry, so its digit sum is four, whereas a single positive edge entry has digit sum two. They cannot be equal.

Thus no nonempty signed-integer multiset of length at most three sums to zero.

## 3. Complete set of possible short modular wraps

Every signed entry has absolute value at most 2a; hence any selection of at most three entries, allowing repeated entries, has absolute sum at most 6a=2M. For m>M we have 2m>2M. In view of the previous section, a supported balanced multiset of length at most three exists modulo m exactly when m equals an absolute nonzero signed sum of at most three entries. It suffices to classify such absolute sums strictly exceeding M=3a.

Let the two edge weights neighboring the largest weight a in the cycle be p=a/9 and q, where q=1 if N is even and q=3 if N is odd. This follows directly from the prescribed parity-block order. In particular p>q for N≥5. Write b_v=−Q_v for the sum of the two weights incident to vertex v.

### All-positive selections

With at most two positive entries, the only way to exceed 3a is to take the largest edge entry 2a twice, yielding 4a. With three positive entries:
- if at least two are the largest, their sum is 4a+2·3^j for some exponent j∈{0,...,N−1};
- if exactly one is the largest, to exceed 3a both others must be the next largest 2a/3, because if either is smaller it is at most 2a/9 and the sum is at most 2a+2a/3+2a/9<3a; taking both next largest gives 10a/3;
- with no largest entry, the sum is at most 2a.

Hence the positive wrap set is exactly
\[
E_{+}=\{4a,10a/3\}\cup\{4a+2\cdot3^j:0\le j<N\}.
\]
These N+2 integers are distinct.

### All-negative selections

The two vertices incident to edge a have magnitudes a+p and a+q, each at most 10a/9. All other vertex magnitudes are at most a/3+a/9=4a/9. With at most two negative entries, the absolute sum is at most 20a/9<3a. With three, if any comes from a vertex not incident to a, the absolute sum is at most 20a/9+4a/9=8a/3<3a. Therefore every absolute negative sum exceeding 3a uses three vertex entries from the two endpoints of edge a. Repeated entries are allowed. Its value is
\[
E_{-}=\{3a+jp+(3-j)q: j=0,1,2,3\}.
\]
These four integers are distinct and lie strictly above 3a and at most 10a/3. The last one, at j=3, is 10a/3. Hence the intersection with E_+ is exactly that one value.

### Mixed-sign selections

A selection of one positive and one negative has absolute sum below 3a; either side alone is at most 2a. With two negative and one positive, the negative magnitude before subtracting the positive term is at most 20a/9<3a, and the positive magnitude is at most 2a. Thus neither can wrap.

With two positive and one negative, the negative magnitude is less than 3a. The positive sum can exceed 3a only if both positive entries are the largest 2a; otherwise it is at most 2a+2a/3<3a. Subtracting b_v from 4a leaves a value above 3a exactly when b_v<a, that is, when v is not incident to edge a. Hence the mixed wrap set is
\[
E_{\pm}=\{4a-b_v: v\text{ not incident to edge }a\}.
\]
The N−2 values are distinct because each b_v is the sum of a unique pair of distinct powers of three, whose base-three digits identify the pair. They lie strictly below 4a and at least 4a−4a/9=32a/9>10a/3. Hence this set is disjoint from E_+ and E_-.

Combining the three exhaustive signed cases,
\[
E_N=E_+\cup E_-\cup E_{\pm},\qquad |E_N|=(N+2)+4+(N-2)-1=2N+3.
\]
Every listed value is attained by an explicit short multiset, and no other absolute sum above 3a is possible. This is the exact short-wrap set.

The smallest member of E_N is 3a+3q. Indeed the least all-negative value is 3a+3q; the other sets start at 10a/3 and 32a/9, respectively. For N≥5 these exceed 3a+3q because a≥81 and q≤3. Thus M+1 and M+2 always avoid E_N, and for odd N q=3 so M+1 through M+8 all avoid it.

## 4. Exact LP value outside the exceptions

For m>M outside E_N, no balanced multiset supported on X has length one, two or three. Nonnegative LP coefficients cannot use absent support residues, so every usable atom has length at least four. The multiplicity sum gives L(X)≤2N/4=N/2. The fractional four-atom cover attains equality. Together with I(X)=1, this establishes the exact floor gap.

This improves the earlier exact cycle modulus scale from base seven to base three: exact L=N/2 already holds at m=3^N+1, with only 2N+3 possible short-atom exceptions throughout the interval above 3^N and with unconditional exactness for m>2·3^N. For each sufficiently large modulus one may choose an N obeying this unconditional threshold to obtain a logarithmically growing exact gap lower bound. The fixed-modulus upper bound from the earlier graph construction paper is unaffected.

## Supplementary exact replay

The following standalone standard-library verifier independently enumerates all signed short multisets, checks the explicit exceptional-set formulas, verifies primitive targets and atom covers at several moduli, and checks absence/presence of short modular balanced multisets around the exceptional values. The finite checks supplement the complete algebraic proof.

```python
from itertools import combinations,combinations_with_replacement as cwr
from collections import Counter
from fractions import Fraction as F
def data(N):
    exps=list(range(0,N,2))+list(range(1,N,2))
    assert all(abs(exps[i]-exps[(i+1)%N])>=2 for i in range(N))
    w=[3**j for j in exps]
    P=[2*r for r in w]
    b=[w[v-1]+w[v] for v in range(N)]
    S=P+[-r for r in b]
    a=3**(N-1);M=3*a
    j=w.index(a)
    p,q=sorted((w[j-1],w[(j+1)%N]),reverse=True)
    assert p==a//9 and q==(1 if N%2==0 else 3)
    Ep={4*a,10*a//3}|{4*a+2*3**i for i in range(N)}
    En={3*a+j*p+(3-j)*q for j in range(4)}
    Em={4*a-r for r in b if r<a}
    E=Ep|En|Em
    assert len(Ep)==N+2 and len(En)==4 and len(Em)==N-2
    assert Ep&En=={10*a//3} and not Em&(Ep|En)
    assert len(E)==2*N+3 and min(E)==M+3*q
    short=[sum(t) for k in range(1,4) for t in cwr(S,k)]
    assert 0 not in short
    assert {abs(v) for v in short if abs(v)>M}==E
    assert all(abs(v)<=2*M for v in short)
    return w,S,M,E
def primitive(X,m):
    return sum(X)%m==0 and all(sum(s)%m
        for k in range(1,len(X)) for s in combinations(X,k))
def verify_cover(w,S,m):
    N=len(w);X=tuple(r%m for r in S)
    assert primitive(X,m)
    c=Counter()
    for v in range(N):
        Q=S[N+v]
        A=tuple(r%m for r in (Q,Q,2*w[v-1],2*w[v]))
        assert primitive(A,m)
        for r in A:c[r]+=F(1,2)
    assert c==Counter(X)
for N in range(5,13):
    w,S,M,E=data(N)
    for m in {M+1,M+2,2*M+1}|E:
        short=[sum(t) for k in range(1,4) for t in cwr(S,k)]
        assert any(v%m==0 for v in short)==(m in E)
    if N<=8:
        for m in (M,M+1,2*M+1):
            verify_cover(w,S,m)
    print(N,len(E),min(E)-M)
print("exact wrap sets and small primitive/cover checks passed")
```

Expected first three columns for N=5 through 12: (5,13,9), (6,15,3), (7,17,9), (8,19,3), (9,21,9), (10,23,3), (11,25,9), (12,27,3).
