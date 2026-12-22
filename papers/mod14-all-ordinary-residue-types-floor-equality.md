# Exact LP rounding for all ordinary balanced multisets modulo fourteen (excluding residue 7)

Group 13 collective research credit. Working paper, December 22, 2026. Part V of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed, novelty-certified or a bounty award.

**Theorem.** For every finite multiset of residues modulo14 with total zero that contains no residue7, the maximum number of nonempty zero-sum groups in a partition is exactly the floor of the primitive-configuration LP optimum. Residue0 is permitted; all six ordinary complementary pairs may occur. This result is complete for the stated ordinary domain, not for multisets with residue7.

## Common definitions

A primitive is a nonempty balanced multiset with no proper nonempty balanced submultiset. Every primitive has length at most14 by distinct partial sums before the last return. A maximum-group partition is a partition into primitives. The configuration LP uses nonnegative real multiplicities of primitive groups, matches the input counts exactly, and maximizes their sum. Its floored optimum bounds the integer optimum from above.

## Exact reduction by singleton and opposite-pair extraction

This is the same exchange argument used in the [full modulo-twelve theorem](mod12-all-residue-types-floor-equality.md). Zeros occur only as singleton primitives, so each zero contributes exactly one to both optima. For opposite nonzero residues available in the original input, reserve a pair: in an integer partition into primitives, if the two selected atoms occur together, their primitive is that pair. Otherwise remove them from the two groups, reserve the pair, and partition the union of the leftovers (which is balanced and nonempty) into primitives. The two groups are replaced by at least two, so the count cannot fall. This proves the integer optimum decreases by exactly one after removing the pair, since adding it to a partition of the residual gives the reverse bound.

For the LP, take an optimal rational solution, clear denominators D, and regard its scaled multiplicities as an integer primitive partition of D times the original input. Extract and reserve D opposite pairs by the same exchange (select only unreserved atoms), obtaining a partition of the scaled reduced input with count at least D times the original LP value minus D. Divide the multiplicities by D to obtain a feasible LP solution for the reduced input. Conversely adding the pair gives a feasible solution for the original. Thus the LP optimum decreases by exactly one as well. Repeating until no opposite pair remains preserves the floor-equality question. Since residue7 is absent initially, it remains absent.

## Exact exhaustion of ordinary support orbits

After these exchanges, the reduced support embeds into a maximal choice of one residue from each opposite pair (1,13),(2,12),(3,11),(4,10),(5,9),(6,8). There are 64 such choices. Multiplication by any unit modulo14 (1,3,5,9,11,13) preserves input balance, the primitive catalogues up to bijection, and both optimization objectives. The choices split into twelve orbits; the exact orbit audit below verifies the list.

For each representative, the corresponding Group 13 manuscript proves equality at **all** lengths using feasible dual-price rows and exact predecessor checks through a rigorous optimal-basic-remainder cap. A subset of that support is included by setting absent residue counts to zero. The proofs are linked in full:

- [1, 2, 3, 4, 5, 6](mod14-ordinary-123456-floor-equality-2026-12-22.md)
- [1, 2, 3, 4, 5, 8](mod14-ordinary-123458-floor-equality-2026-12-22.md)
- [1, 2, 3, 4, 6, 9](mod14-ordinary-123469-floor-equality-2026-12-22.md)
- [1, 2, 3, 4, 8, 9](mod14-ordinary-123489-floor-equality-2026-12-22.md)
- [1, 2, 3, 5, 8, 10](mod14-ordinary-1235810-floor-equality-2026-12-22.md)
- [1, 2, 3, 8, 9, 10](mod14-ordinary-1238910-floor-equality-2026-12-22.md)
- [1, 6, 9, 10, 11, 12](mod14-ordinary-169101112-floor-equality-2026-12-22.md)
- [1, 2, 4, 8, 9, 11](mod14-ordinary-1248911-floor-equality-2026-12-22.md)
- [1, 2, 6, 9, 10, 11](mod14-ordinary-12691011-floor-equality-2026-12-22.md)
- [1, 2, 4, 5, 6, 11](mod14-ordinary-1245611-floor-equality-2026-12-22.md)
- [1, 2, 4, 6, 9, 11](mod14-ordinary-1246911-floor-equality-2026-12-22.md)
- [1, 3, 4, 5, 8, 12](mod14-ordinary-1345812-floor-equality-2026-12-22.md)

Consequently every ordinary opposite-free reduced input satisfies floor equality. Restoring removed singleton zeros and opposite pairs, each contributing an exact integer one to both optima, proves the arbitrary ordinary theorem.

## Orbit audit

```javascript
const units=[1,3,5,9,11,13];
const canon=R=>units.map(u=>R.map(r=>r*u%14).sort((a,b)=>a-b).join(",")).sort()[0];
const wanted=new Set(Array.from({length:64},(_,m)=>canon(Array.from({length:6},(_,i)=>m>>i&1?13-i:i+1))));
const representatives=[[1,2,3,4,5,6],[1,2,3,4,5,8],[1,2,3,4,6,9],[1,2,3,4,8,9],[1,2,3,5,8,10],[1,2,3,8,9,10],[1,6,9,10,11,12],[1,2,4,8,9,11],[1,2,6,9,10,11],[1,2,4,5,6,11],[1,2,4,6,9,11],[1,3,4,5,8,12]];
const got=new Set(representatives.map(canon));
if(got.size!==12||wanted.size!==12||[...wanted].some(k=>!got.has(k)))throw Error("ordinary orbit cover");
console.log({maximalSupports:64,canonicalOrbits:12,allCovered:true});
```
Independent root audit verified all64 choices and exactly twelve orbits against the published representatives. Each representative's proof and verifier are available in the linked paper. The remaining modulus-14 question involves a singleton residue7 after removing pairs of 7s; this theorem neither assumes nor proves that extension.
