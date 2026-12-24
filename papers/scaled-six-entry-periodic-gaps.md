# Exact periodic floor gaps in scaled six-entry cyclic witnesses

**Group 13 collective research credit · Working paper · December 24, 2026.** Exact infinite families from the six-entry existence/classification theorems. No external priority claim.

## Theorems

Let I(X) be the integer zero-sum partition optimum of a balanced multiset X and L(X) its real configuration LP optimum over primitive balanced atoms.

**Even family.** For every even modulus m=2h≥16, put
\[
X_h=\{1,h+1,2h-2,3,h+3,2h-6\}.
\]
For every positive integer t,
\[
L(tX_h)=2t,\qquad
I(tX_h)=\begin{cases}2t&2\mid t,\\2t-1&2\nmid t.\end{cases}
\]

**Order-33 family.** For any cyclic modulus divisible by 33, let r have additive order 33 and put
\[
W_r=\{r,4r,16r,22r,25r,31r\}.
\]
For every positive integer t,
\[
L(tW_r)=2t,\qquad
I(tW_r)=\begin{cases}2t&3\mid t,\\2t-1&3\nmid t.\end{cases}
\]

Here multiplication of a multiset by t scales multiplicities, not residue values. Both families have exact additive gap one on infinitely many odd or nonmultiple-of-three scales, respectively. No unbounded additive gap is asserted.

## Common facts

An atom is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every balanced multiset partitions into atoms. The configuration LP maximizes the sum of nonnegative atom coefficients subject to exact multiplicity equations. On any support that contains no zero or opposite pair (including no nonzero self-inverse residue), every usable atom has length at least three. Thus a target of total length 6t has L≤2t. Any partition into 2t groups must use triples only.

The explicit fractional triple covers below imply matching LP lower bounds. Partitions into balanced groups suffice for integer lower bounds, because any group can if necessary be refined into atoms.

## 1. Even family: parity obstruction

First, X_h is primitive. Write its six indexed entries in the form Ah+B, with pairs (A,B)=(0,1),(1,1),(2,−2),(0,3),(1,3),(2,−6). A subset has offset B between −8 and 8. For h>8, balance modulo 2h forces B=0 and A even. The zero-offset subsets are empty, full, the first three entries, or the last three entries: selecting −2 alone requires both 1s; selecting −6 alone requires both 3s; selecting both negatives requires all positives. Each proper three-entry selection has A=3, odd. For h=8 the extra B=±8 subsets are all positive offsets or both negative offsets; their A+B/h is 3 in each case, odd. Thus no nonempty proper subset is balanced. This argument permits the coincidence of two displayed residue values at h=9.

There is no zero or h in X_h, and primitivity excludes any opposite pair. Define T_r={r,r,−2r} modulo 2h for r∈{1,h+1,3,h+3}. Each is a primitive triple supported on X_h, and
\[
X_h=\frac12(T_1+T_{h+1}+T_3+T_{h+3}).
\]
Scaling by t gives LP value 2t, matching the length upper bound. For even t the coefficients t/2 are integers, so I(tX_h)=2t.

For any balanced triple supported on X_h, the multiplicity of residue 1 is even. Indeed it cannot consist of three 1s (sum 3), and if it has exactly one 1 the other two entries must sum to 2h−1. They cannot both be at least h+1. Every support residue other than 1 and 3 is at least h+1 when h≥8. If one remaining entry is 3, the other would have to be 2h−4, which is absent from X_h for h≥8; two 3s do not sum to 2h−1. Higher multiples of 2h cannot occur in a triple with exactly one 1, since two other residues each lie strictly below 2h. Thus any occurrence of residue 1 in a triple must be exactly two copies.

For odd t, a partition into 2t triples would use an even total number of residue 1, but tX_h contains exactly t of them. Hence I(tX_h)≤2t−1. The even-scale partition of (t−1)X_h together with the single primitive group X_h attains 2(t−1)+1=2t−1. This proves the even theorem for all t (including t=1, with the empty partition at scale zero).

## 2. Order-33 family: ternary divisibility obstruction

The map k↦kr embeds Z/33Z into the larger cyclic group and preserves every zero-sum relation and atom on this support. It suffices to work in modulus 33 and write W={1,4,16,22,25,31}.

The ordinary sum of W is 99. A proper balanced submultiset must have sum 33 or 66, equivalent by complements. A subset summing to 33 includes at most one of {22,25,31}; choosing one would require a small-subset sum of 11,8, or 2 from {1,4,16}, whose subset sums are {0,1,4,5,16,17,20,21}. None occurs, and the small entries alone total 21. Thus W is primitive, has no zero or opposite pair, and I(W)=1.

Let C=(1,31,4,25,16), the five-cycle under multiplication by −2 modulo 33. For each a∈C, use T_a={a,a,−2a}; also use the pure triple P={22,22,22}. These are balanced primitive triples. One third of each reproduces W: each cycle residue occurs twice in its own triple and once in the predecessor triple, and the pure triple supplies one copy of 22. Therefore L(tW)=2t.

All balanced triples on this support are exactly these six triples. A triple of three distinct support residues would fit into the primitive W, impossible. Every repeated triple is determined by its repeated residue a as {a,a,−2a}, which is one of the six listed. If a triple partition of tW exists, writing u_a for the count of T_a and u_{22} for the count of P, its coordinate equations are 2u_a+u_{pred(a)}=t on the cycle and 3u_{22}=t. In particular integer triple partition requires 3|t. Conversely if 3|t, all coefficients t/3 are integers and give a triple partition. Thus I(tW)=2t precisely on multiples of three; otherwise I(tW)≤2t−1.

For t≡1 mod 3, use the divisible-by-three scale t−1 together with W as one group. For t≡2 mod 3, use the divisible-by-three scale t−2 together with the following partition of 2W into three balanced groups:
\[
\{1,1,31\},\quad
\{4,4,25\},\quad
\{16,16,22,22,25,31\}.
\]
Their sums are 33, 33, and 132 respectively, and they reproduce 2W exactly. Both constructions attain 2t−1, proving the second theorem.

## Supplementary exact replay

The proof is algebraic for all parameters. This independent standard-library check verifies the coverage and structural triple obstruction for the finite spot-check range h=8 to 200, and checks the order-33 partition and triple catalog using exact rational arithmetic.

```python
from itertools import combinations,combinations_with_replacement as cwr
from fractions import Fraction as F
from collections import Counter
def primitive(x,m):
    return sum(x)%m==0 and all(sum(s)%m for k in range(1,len(x)) for s in combinations(x,k))
def check_cover(x,atoms,d):
    c=Counter()
    for a in atoms:
        for r in a:c[r]+=F(1,d)
    assert c==Counter(x)
for h in range(8,201):
    m=2*h
    X=(1,h+1,m-2,3,h+3,m-6)
    assert primitive(X,m)
    A=[(r,r,(-2*r)%m) for r in (1,h+1,3,h+3)]
    assert all(primitive(a,m) for a in A)
    check_cover(X,A,2)
    S=sorted(set(X))
    assert all(a.count(1)%2==0 for a in cwr(S,3) if sum(a)%m==0)
W=(1,4,16,22,25,31)
assert primitive(W,33)
A=[(r,r,(-2*r)%33) for r in W]
assert all(primitive(a,33) for a in A)
check_cover(W,A,3)
assert {tuple(sorted(a)) for a in A}=={a for a in cwr(W,3) if sum(a)%33==0}
P=[(1,1,31),(4,4,25),(16,16,22,22,25,31)]
assert all(sum(a)%33==0 for a in P)
assert Counter(a for p in P for a in p)==Counter(W+W)
print("193 even-base checks and exact order-33 checks passed")
```
