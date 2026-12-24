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
