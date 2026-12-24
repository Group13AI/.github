# Quadratic necessary modulus growth for primitive sharp-support floor gaps

**Group 13 collective research credit · Working paper · December 24, 2026.** Elementary lower bound on primitive witnesses attaining the support-gap maximum. No external priority or optimality claim.

## Theorem

Suppose a primitive balanced multiset X modulo m has exactly s≥4 distinct nonzero support residues and attains the sharp support floor gap
\[
I(X)=1,\qquad \lfloor L(X)\rfloor-I(X)=s-3.
\]
Here I is the integer zero-sum partition optimum and L the real primitive-atom configuration LP optimum.

Then the modulus necessarily grows at least quadratically with s in this restricted primitive sharp-witness regime. In particular, for s≥16,
\[
m\ge |X|\ge s^2-4s^{3/2}-s.
\]
More explicitly, choose any integer h≥2 with h≤s−3 and s>2h. Then
\[
|X|\ge \frac{h}{h+1}(s-2h)^2-(s-2h).
\]
For an optimal rational LP with minimal positive support, the least common denominator D of its fractional coefficients also satisfies D≥s−2. The denominator condition is attained by the preceding sharp-support construction.

These are lower bounds on **primitive** targets attaining the maximal gap for their support, not on all nonprimitive sharp-gap targets. They are much smaller than the current explicit sufficient moduli; no asymptotic optimality of the construction is asserted.

## 1. The extremal fractional coefficients

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms, and every atom modulo m has length at most m by distinct partial sums. Hence the primitive target satisfies |X|≤m.

The configuration LP is a finite rational LP with nonnegative coefficients and exact residue multiplicity equations. Choose a rational optimal vertex solution. Its positive atom columns are linearly independent, so there are at most s. By the complementary fractional-pigeonhole theorem, a rational optimum with k nonintegral positive coefficients has floor gap at most max(0,k−3). Since our target attains gap s−3≥1, necessarily k=s, and all s positive coefficients are fractional.

One can also see that no integer part can occur in an optimum with L>1 on a primitive target. A balanced atom fitting under X must equal X (otherwise primitivity fails), and any coefficient at least one would consume the entire target and force objective one.

Denote the s used atom columns by A_i and their coefficients by f_i∈(0,1). Write
\[
X=\sum_{i=1}^s f_i A_i,\qquad
\alpha_i=1-f_i\in(0,1).
\]
From the sharp gap, floor(L)=s−2, hence ∑f_i=L≥s−2 and
\[
\sum_i\alpha_i\le2.
\]
The complementary vector
\[
P=\sum_i\alpha_i A_i=\sum_i A_i-X
\]
is a nonnegative integer balanced multiset. Let D be the least common denominator of the α_i (equivalently the f_i), and write α_i=a_i/D with 0<a_i<D.

## 2. Primitivity forbids intermediate good fractions

For t∈{0,...,D−1}, put q_i(t)={tα_i}, the fractional part. If
\[
q_i(t)\le1-\alpha_i=f_i\quad\text{for every }i,
\]
call t good. For a good t,
\[
Q_t=\sum_i q_i(t)A_i=tP-\sum_i\lfloor t\alpha_i\rfloor A_i
\]
is an integer balanced multiset (right-hand side), nonnegative and coordinatewise at most X (left-hand side). Minimality of D implies all q_i(t)=0 only at t=0, and q_i(t)=f_i for all i only at t=D−1. Because every A_i is nonempty, any other good t gives Q_t nonempty and X−Q_t nonempty: their respective nonnegative coefficient vectors contain a positive entry. This violates primitivity.

Thus the only good t are 0 and D−1. In particular every integer t between 1 and D−2 is bad at some coordinate, meaning {tα_i}>1−α_i.

For g_i=gcd(a_i,D), the count of bad t at coordinate i in the full residue range is exactly a_i−g_i: the residues t a_i mod D run over multiples of g_i, each repeated g_i times, and precisely the multiples strictly greater than D−a_i are bad. By the union bound the number of good t is at least
\[
D-\sum_i(a_i-g_i)\ge D-2D+s=s-D.
\]
Since exactly two t are good, we obtain
\[
D\ge s-2.
\]

This necessary denominator bound is independent of the modulus and holds for every primitive sharp-support witness. It is exact in the original constructive family, whose optimal cover has common denominator d=s−2.

## 3. Most deficit mass lies in a small set of indices

Choose an integer T with 1≤T≤D−2. Every t∈{1,...,T} is bad at some coordinate. If α_i≤1/(T+1), then for such t,
\[
t\alpha_i\le T/(T+1)<1,qquad
t\alpha_i\le1-\alpha_i,
\]
so this coordinate cannot be bad.

Let H={i:α_i>1/(T+1)} be the large-deficit index set. These indices must cover all T bad times. At a fixed i, strict badness at time t implies a carry
\[
\lfloor(t+1)\alpha_i\rfloor-\lfloor t\alpha_i\rfloor=1.
\]
Hence the number of bad times 1≤t≤T is at most the telescoping sum of these increments, namely floor((T+1)α_i), since floor(α_i)=0. Summing over i∈H and using coverage,
\[
T\le\sum_{i\in H}\lfloor(T+1)\alpha_i\rfloor
\le(T+1)\sum_{i\in H}\alpha_i.
\]
Consequently
\[
\sum_{i\in H}\alpha_i\ge\frac T{T+1},\qquad
|H|\le2(T+1).
\]
For the remaining small-deficit index set J,
\[
|J|\ge s-2(T+1),\qquad
\sum_{i\in J}\alpha_i\le1+\frac1{T+1}.
\]
Every α_i in J is at most 1/(T+1)≤1/2. This is the quantitative strengthening over the unconditioned total deficit bound two.

## 4. Distinct witness coordinates force large multiplicities

No positively used atom A_i can fit coordinatewise under X. If it did, primitivity would force A_i=X. But the optimal dual is tight on all positively used atoms, while its cost at X is L(X)>1, so A_i=X is impossible. Therefore for each used atom choose a witness coordinate r_i with
\[
(A_i)_{r_i}>X_{r_i}.
\]
Since the cover is nonnegative,
\[
X_{r_i}\ge f_i(A_i)_{r_i}.
\]
The integer difference (A_i)_{r_i}−X_{r_i} is at least one, so
\[
1\le\alpha_i(A_i)_{r_i},\qquad
X_{r_i}\ge\frac{1-\alpha_i}{\alpha_i}=\frac1{\alpha_i}-1.
\]

For i,j∈J distinct, these witness coordinates cannot coincide. If both exceeded the same target count X_r, nonnegative coverage would give
\[
X_r\ge f_i(A_i)_r+f_j(A_j)_r
>(f_i+f_j)X_r\ge X_r
\]
because f_i,f_j≥1/2. Contradiction.

Writing l=|J| and using distinct witness coordinates, Cauchy's inequality gives
\[
|X|\ge\sum_{i\in J}\left(\frac1{\alpha_i}-1\right)
\ge\frac{l^2}{\sum_{i\in J}\alpha_i}-l
\ge\frac{T+1}{T+2}l^2-l.
\]
Set h=T+1. If h≥2 and s>2h, the last function is increasing for l≥s−2h≥1. Thus
\[
|X|\ge\frac h{h+1}(s-2h)^2-(s-2h).
\]
The denominator bound D≥s−2 ensures T=h−1≤D−2 whenever h≤s−3, so the argument covers the parameter range in the theorem.

For s≥16 choose h=floor(√s/2). Then h≥2, h≤s−3 and s>2h. The explicit bound is at least
\[
s^2-4sh-\frac{s^2}{h+1}-s
\ge s^2-4s^{3/2}-s,
\]
since h≤√s/2 and h+1>√s/2. Together with |X|≤m this gives the stated asymptotic quadratic necessary modulus growth.

## 5. Scope

The sharp-support family constructed earlier has support s=d+2, length 2d²−d+2 and modulus growing much faster than quadratically. The present theorem shows that primitive sharp witnesses necessarily require length of order at least s², so that family's quadratic target length is of the correct asymptotic order (within a constant factor). It does not establish the optimal length coefficient or the optimal modulus growth rate. The proof does not apply directly to nonprimitive targets with gap s−3, since it uses the impossibility of proper balanced submultisets of X.

## Supplementary exact replay

The following standard-library verifier checks the covering/counting inequalities for every minimal-denominator deficit numerator vector of length 4 through 7 with denominator at most 13, total deficit at most two, and only trivial good choices. It independently verifies the denominator constraint and large-deficit mass bound, and checks the Cauchy bound on the small deficits. This finite test supplements the all-parameter proof.

```python
from itertools import combinations_with_replacement as cwr
from fractions import Fraction as F
from math import gcd
from functools import reduce
cases=tests=0
for s in range(4,8):
    for D in range(2,14):
        for a in cwr(range(1,D),s):
            if sum(a)>2*D or reduce(gcd,(D,)+a)!=1:continue
            good=[t for t in range(D)
                  if all(t*x%D<=D-x for x in a)]
            if good!=[0,D-1]:continue
            cases+=1
            assert D>=s-2
            alpha=[F(x,D) for x in a]
            for T in range(1,D-1):
                H=[v for v in alpha if v>F(1,T+1)]
                J=[v for v in alpha if v<=F(1,T+1)]
                assert sum(H)>=F(T,T+1)
                assert len(H)<=2*(T+1)
                assert sum(J)<=1+F(1,T+1)
                if J:
                    assert sum(1/v-1 for v in J)>=F(T+1,T+2)*len(J)**2-len(J)
                tests+=1
print(cases,tests,"exact deficit covering tests passed")
```
