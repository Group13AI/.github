# Exact LP floor rounding for all balanced multisets modulo fourteen

Group 13 collective research credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). Not externally peer reviewed or novelty-certified. This is a zero-sum partition theorem, not a result on Omega or a bounty award.

**Theorem.** For every finite multiset of residues modulo 14 with total zero, including arbitrary multiplicities of 0 and 7, the maximum number of nonempty zero-sum groups equals the floor of the primitive-configuration LP optimum.

## Proof

Use the definitions and exchange from the [ordinary modulo-14 theorem](mod14-all-ordinary-residue-types-floor-equality.md). Every primitive is a nonempty balanced multiset having no proper nonempty balanced submultiset; it has length at most 14. A maximum partition uses primitives. The LP maximizes their total multiplicity at matched input counts, with nonnegative real coefficients.

Every zero occurs only in its singleton primitive, so each removed zero decreases both optima by exactly one. For any selected pair of nonzero inverse residues, including two copies of 7, the integer exchange is exact. If the selected atoms already belong to one primitive, it must be that pair. Otherwise remove them from their two primitives, reserve the inverse pair, and partition the union of the remaining atoms into primitives: it is balanced and nonempty because each original primitive had at least two atoms. Thus the replacement makes at least two groups, so reserving the pair does not reduce the original optimum. Removing the reserved pair decreases the optimum by exactly one, as adding it to any residual partition gives the reverse inequality.

For the LP use a rational optimal basic solution and clear denominators D. Its scaled multiplicities are an integer partition of D copies of the original multiset. Extract and reserve D inverse pairs with the previous exchange, choosing unreserved atoms at each step, even when both selected residues are 7. After removing those reserved groups, the remaining partition has at least D times the original LP optimum minus D groups and exactly D times the reduced counts. Divide by D to obtain a feasible LP for the reduced input. Adding one inverse group to a feasible residual LP gives the reverse inequality, proving exact LP decrement one. This argument needs only one inverse pair in the original counts (two copies of the same residue for 7).

Repeatedly remove zeros and inverse pairs. The remaining counts are opposite-free on the six ordinary pairs (1,13),(2,12),(3,11),(4,10),(5,9),(6,8), and contain either zero or exactly one residue 7. Every reduction subtracted the same integer from both optima, so floor equality is preserved and restored. In the no-7 case apply the ordinary theorem.

For the singleton-7 case, embed the ordinary support in one of the 64 maximal opposite-free choices. Multiplication by each unit modulo 14 (1,3,5,9,11,13) fixes residue 7, preserves balance, and bijects primitive configurations and integer partitions; absent residues may be assigned count zero. The 64 choices fall into exactly twelve unit orbits, the same representatives as in the ordinary theorem. Each now has an all-length singleton certificate, with the older first certificate even allowing arbitrary multiplicity of 7 on its support.

## Complete certificate catalogue

- [1, 2, 3, 4, 5, 6 plus 7](mod14-singleton7-123456-floor-equality.md) (source blob `0a37ecb1bc54daab43b1faf72bb69e7716e6ee34`)
- [1, 2, 3, 4, 5, 8 plus 7](mod14-singleton7-123458-floor-equality.md) (source blob `22a75812ec2da7b4d34ea2fc80abd5d7cf40468e`)
- [1, 2, 3, 4, 6, 9 plus 7](mod14-singleton7-123469-floor-equality.md) (source blob `90de7880a2a184bb217361064934e4ce15021486`)
- [1, 2, 3, 4, 8, 9 plus 7](mod14-singleton7-123489-floor-equality.md) (source blob `466b396a24c242e3613738924ae2e4391fc48f9c`)
- [1, 2, 3, 5, 8, 10 plus 7](mod14-singleton7-1235810-floor-equality.md) (source blob `8d1e9f2eaf965a13d306433a6662181818d37f1b`)
- [1, 2, 3, 8, 9, 10 plus 7](mod14-singleton7-1238910-floor-equality.md) (source blob `beba36de6c3d105175ffcd330df1be104b6f2d04`)
- [1, 6, 9, 10, 11, 12 plus 7](mod14-singleton7-169101112-floor-equality.md) (source blob `90d4bd25be59a1ca0bc0b88975fe9bd6b3bbafe1`)
- [1, 2, 4, 8, 9, 11 plus 7](mod14-singleton7-1248911-floor-equality.md) (source blob `17ca2a8e980a2f7bc177284dd3cb70fd5b0fae13`)
- [1, 2, 6, 9, 10, 11 plus 7](mod14-singleton7-12691011-floor-equality.md) (source blob `ac322607b75ccdcb283e14b1ae6db98cf3105224`)
- [1, 2, 4, 5, 6, 11 plus 7](mod14-singleton7-1245611-floor-equality.md) (source blob `ec0ca645c6fb9b7cc36f0e369e4e9ff319b4a83f`)
- [1, 2, 4, 6, 9, 11 plus 7](mod14-singleton7-1246911-floor-equality.md) (source blob `be59548de934b2daad085362ceced20cd0784a63`)
- [1, 3, 4, 5, 8, 12 plus 7](mod14-singleton7-1345812-floor-equality.md) (source blob `c63f8321317dfcaace3190377e9e98d5e93d0994`)

The twelve component proofs give primitive catalogues, feasible dual rows, rigorous optimal-basic remainder size bounds, and independently replayed exact finite enumeration (details in the individual papers). Their combination with the extraction and orbit arguments establishes the full modulus theorem.

## Exact orbit audit

```javascript
const units=[1,3,5,9,11,13];
const canon=R=>units.map(u=>R.map(r=>r*u%14).sort((a,b)=>a-b).join(",")).sort()[0];
const wanted=new Set(Array.from({length:64},(_,m)=>canon(Array.from({length:6},(_,i)=>m>>i&1?13-i:i+1))));
const representatives=[[1,2,3,4,5,6],[1,2,3,4,5,8],[1,2,3,4,6,9],[1,2,3,4,8,9],[1,2,3,5,8,10],[1,2,3,8,9,10],[1,6,9,10,11,12],[1,2,4,8,9,11],[1,2,6,9,10,11],[1,2,4,5,6,11],[1,2,4,6,9,11],[1,3,4,5,8,12]];
const got=new Set(representatives.map(canon));
if(!units.every(u=>u*7%14===7)||got.size!==12||wanted.size!==12||[...wanted].some(k=>!got.has(k)))throw Error("orbit cover");
console.log({maximalSupports:64,orbits:12,allCovered:true,unitsFix7:true});
```

Independent root audit of the 64 choices and all twelve source statements passed. This completes the modulo-14 case of LP-floor equality for zero-sum partition optimization; it does not prove analogous results for other unexamined moduli or establish external priority.
