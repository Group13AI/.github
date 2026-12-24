# Group 13 Mathematical Research Collection — Volume I Supplement XXXII

**December 24, 2026 · Group 13 collective research credit · One working paper.**

Full denominator-slack-six obstruction within the primitive balanced cyclic nonnegative integral two-sparse relation model. All 24 unmatched branches closed; no unrestricted rank or Omega claim.

## Source manifest

1. [complete-slack-six-sparse-functional-obstruction.md](https://github.com/Group13AI/.github/blob/49d64844ddeb1c04f939691d0bbcbf04148d2f80/papers/complete-slack-six-sparse-functional-obstruction.md) · Git blob `35a0cc58e4cfcddd3482ca38a500230687a9b88a`

---

# Complete denominator-slack-six obstruction in the primitive cyclic two-sparse relation model

**Group 13 mathematical research grid — final scoped theorem.** For D=d+6≥8, s=d+2=D−4, let a nonsingular nonnegative integral s×s relation matrix A have column support at most two, each column a primitive balanced relation atom. Let x=A f be an integral primitive box residual with strictly fractional f_i=(D−h_i)/D, least denominator D, positive dual and augmented cyclic quotient, and Σf_i≥d. Under the exact hypotheses of the preceding sparse-reference comparison, no such relation realizes strict determinant improvement over the earlier sparse reference R(D,d). This is a necessary obstruction in the specified model, not a general integer or LP gap optimum, not an unrestricted column-support theorem, and not a result about any live optimization target.

The full theorem assembles the independently verified six-slack carry classification (H=Σh≤2D), inherited six H<2D levels, eleven complementary generic/near families, broad small complements, eleven noncomplementary families, and 256 distinct residual top profile lists. D8 support4 follows the earlier explicit small LP certificate. The previous residual paper excluded every strictly matched branch of the 256 lists, and gave automatic strict matching for232 by exact Hall row-box certificates. The final missing 24 profiles had31 candidate minimal Hall deficient sets. Here every one is eliminated or its nonstrict weighted realization strictly exceeds R. The branch inventory is disjoint by (D, sorted nonordinary profile, deficient mask).

## 1. General nonstrict matching and signed class reductions

Every column has a strict witness (otherwise its nonzero atom lies in x-box, contradiction). In minimal Hall deficient set S, the strict-neighbor union has |S|−1 rows, each with ≥2 strict S neighbors. Every pair outside S is nonoverlapping in the unresolved profiles; their strict rows are disjoint from the shared S rows because no outside role can share all necessary S strict roles. Thus ≥s−1 strict rows; if a signed class must violate in a row with no strict columns, that row is unique. Removing any one i from minimal S permits strict matching within S\{i}; all outside strict columns occupy their distinct rows. A positive coefficient of i in the nonstrict row completes a nonzero support matching. The resulting graph is functional because each column has at most two nonzeros. No claim of strictness at marked row.

For a class λ≡−j h modD, 2≤j<D, y=Aλ/D is integral in the augmented lattice, distinct from0,x (nonsingularity and least denominator). Primitivity forces a box violation. Normalize v=A_r/x_r, q_i=D−h_i, Σq v=D; strict v_i≥1 (closure) and nonstrict0≤v_i≤1. Exact row extrema give safety on designated row types. If upper violation uniquely positive δ_i=λ_i−q_i>0, marked row inequality `δ_i B_i≥D+Σ(-δ_k)W_k`; if lower violation uniquely negative λ_i, `−λ_i B_i≥D+Σ λ_k W_k`. At other rows strict affine and safe inverse strong bounds as in previous papers. Inverse class parent safety at a nonstrict marked recipient must be rechecked: if strong child H has parent mark i, require paid slope s_H times its inverse residue g_i≥1; otherwise degrade to strict affine. Ordinary strict bound already equals its strong bound. Marked row itself treated weak for cycle cuts.

Paid affine lower products with positive intercepts and every even-cycle slope product≥1 permit the previous exact negative-cycle/branch cuts; bare pure weak cycle unit signed factor, possibly multiple independent cycles under rank budget `2+min_p #{h:p^v_p(D)|h}`. For failed even slope products only bad 2cycles, separate them: if no two disjoint bad pairs possible, at most one actual such cycle. Incomparable relation atoms imply the absolute determinant of the two-column block ≥3 regardless of chosen nonzero orientation (larger orientation has both diagonals exceeding incoming weights). Remove the pair and bound offcycle graph by full original path budget, a safe relaxation. No feasibility claim for modified comparison products.

## 2. Six duplicate-high matching certificates

Two copies of B>D/2, q=D−B, all other h≤q, B≤2q. If unmatched, copies share unique strict row r, others assigned disjoint strict rows. Class j=D−1 numerators λneg=−q, λpos=B, others h. At r, strict positive copy gives lower safety; strict negative copy gives q Wpos<B Wneg, so upper difference `(B−q)Wpos−2qWneg−Σ(D−2h)W_h≤0` because `(B−q)B/q≤2q`. At another strict weak row, own strict inequality pays negative λneg and own deficit D−2h≥B−q pays positive upper difference on high copy (that copy is nonstrict there). At the unique possible unused nonstrict row s, choose negative copy with smaller coefficient, ensuring lower safety. Upper safe there: other weighted deficit Σ(D−h)W_h≥B Wpos−q Wneg from Wpos≤x_s, and `(D−2h)/(D−h)≥(B−q)/B`; this pays positive upper difference. All rows safe, contradict primitive. If no unused row, even simpler. Six profiles meet inequalities exactly: D9(2,2,4,5,5),(3,4,5,5); D11(2,5,6,6),(4,7,7); D12(5,7,7); D13(6,7,7). This is matching only (their weighted strict branches already excluded).

## 3. Eleven direct paid masks and six conditional paid masks

For eleven masks, exact row-box certificate gives one marked nonstrict inequality whenever Hall deficiency holds. For six more masks, choose a finite set of signed classes each safe outside shared and nonstrict rows; whenever class is safe in the shared row, every possible violation at nonstrict row has unique marked column and its paid determinant lower bound passes. To prove some class safe in shared row, enumerate all combinations of invalid sides and rational max common positive slack; no positive slack. Independent replay uses strict Fourier–Motzkin elimination, grouped exact row vertices, and entirely separate path-partition DP and actual multiset even-cycle states. Total 28 selected paid bounds, 188 row patterns,1,317 vertices,2,498 even-cycle endpoint states,13 shared invalid-side patterns,386 FM pairing eliminations, all exact. The direct masks include two of the three unresolved D9(2,3,5,7) sets (masks12,14); final mask10 below. Complete selected class and marked-affine records included.

## 4. Two triple Hall deficiencies ruled out by support exhaustion

D9(2,6,8) and D10(2,6,9), mask7. Shared strict rows must each contain center B=D−1 and respectively h2 or h6 (weak pair cannot share). B column then exhausts two-sparse support, hence its coefficient is exactly zero everywhere else. Choose signed λ1/λ2, D9 `(5,−3,2,7O)/(3,0,3,6O)`, D10 `(6,−2,2,8O)/(4,2,3,7O)`, classes j2,3. Both safe in all outside rows (B absent, h6 nonstrict; its negative contribution paid by remaining positive weighted mass), and both safe at h2/B shared row from strict h2. At h6/B shared row, λ1 upper-safe by strict h6, λ2 lower-safe by nonnegative coefficients. Componentwise λ2−λ1≤q, so λ1 lower failure and λ2 upper failure cannot coexist. At least one class safe everywhere, contradiction. Independent grouped exact vertex replay checks row types and difference inequality.

## 5. Pair spare-support exact SAT and independent strict FM

For minimal deficient pair H,K, both strict only at common r, each has at most one other nonzero (spare row). All outside roles pairwise disjoint as strict witnesses; outside strict type singleton or empty, at most one empty row. Exhaust layouts: neither spare, one spare, both spare in same row, or separate spare rows, with all possible outside strict types and at most one empty. Set absent pair coefficients to zero, not unknown. Select classes safe in all rows with neither pair coefficient. For each class to violate, it must assign a violation (strict lower or upper) to r or possible spare rows. Backtrack over all row/side assignments; at each row exact grouped polytope feasibility with a common positive slack for assigned strict violations. Independent strict Fourier–Motzkin elimination with exact rational constraints, normalize/deduplicate, strictness inherited if either paired inequality strict. Same feasibility decisions and layout flags. Five profiles yield84 coarse layouts: D9(2,6,8)18, D9(7,8)10, D10(2,6,9)18,D10(7,9)10 all excluded. D9(2,3,5,7)28, 25 excluded; three relaxed possible layouts below. Primary and FM counts per layout included. These are row-polytope relaxations: feasible assignment is not a matrix witness.

## 6. Last D9 profile: exhaust all remaining full-column-support layouts

D9(2,3,5,7), mask10 pair{3,7}. The sole three relaxed pair-spare layouts: high3 spare at empty s/high7 spare at strict h5 row u; reverse; or both spare at distinct strict h5 rows. Label actual five rows r,u,s,t,o: shared r, two spare rows u/s, strict h2 t, strict O o. In first two cases, h5 has strict u and optional one other nonzero; h2/O each strict assigned row and optional one other. Exactly two times5^3=250 support refinements. In third, h5 supports both u,s and is zero elsewhere, h2/O each optional one spare, 5²=25. No other support topology possible in square size5 with two-sparse columns. For each of all275 full-support layouts set every absent coefficient to zero. Check nonzero matching support (nonsingularity necessity), exact row polytope feasibility, all signed classes j2…8 and all32 negative-shift masks. 144 layouts have impossible normalized row,16 a single class safe everywhere,115 require multi-class coverage. Primary rational vertex feasibility (18,078 vertex trials) and independent strict FM (4,213 pairing eliminations) match all275 reason flags and1,132 search states. Zero possible layouts. This excludes final deficient mask10 without determinant bound, while masks12,14 were already paid cases. No global assumption that signed row-box certificates always suffice.

## 7. D11(3,4,5,7) lone exact nonstrict weighted graph branch

Mask12 pair{5,7}. Signed j5 λ=(7,2,8,−2,6O) safe on every nonempty strict row and lower-safe globally; hence upper violation forces marked h5 at unique nonstrict row, `B_5≥11/2+(1/2)W_3+(5/2)W_4+3W_7+2W_O`. Verify grouped row extrema. Marked column h5 also strict in unique shared h7 row, so its offdiag parent mandatory h7, and that row strict both. More generally shared strict row i and child k gives combined bound by eliminating their two strict inequalities: `B_i≥[D+Σ_other (D−h_j)W_j]/(h_i+h_k−D)`. Include exact original strict and combined affine constraints. Since A columns are lattice atoms and augmented lattice index det(A)/D, every entry≤index (order of single-coordinate unit class≤index; any larger entry would contain a smaller nonnegative lattice element). Under det<R, cap floor((R−1)/D), including zero-slope cases. Rank defect budget≤2 (D11 prime). Canonical rooted/cyclic shape enumeration with mandatory Hall topology, marked nonstrict rows exactly all coefficients≤x, shared row strict both. Shape determinant lower monotone: 2cycle absolute≥sum diagonal−1 by incomparable atoms; odd diagonal product; even cycles with slope-product L≥1 use `∏ B_i−∏(B_i−a_i)/L` (monotone), with weaker integer unit lower for L<1 (finite atom cap still bounds every row). Continuous positive class upper rejection and exact finite rows. **No cycle diagonal compression** beyond dedup at fixed full cycle diagonal/cycle weight/mask, because reversed 2cycle absolute determinant may not be monotone. Offcycle min-diagonal compression is absence-only; if positive survivor full replay required. Independent diagonal-first and weight-first local enumerations agree:44,866 canonical shapes,37,860 topology reject,4,019 affine impossible,1,810 marked leaf impossible,37 below shape,18 continuous reject,19 exact rows, zero positive survivors and zero unresolved. The strictly matched branch was separately closed.

## 8. Disjoint final branch inventory and conclusion

All masks are binary over the sorted nonordinary list (bit0 first). The31 checked masks across24 profiles:

|D|nonordinary profile|Hall mask → method|
|---|---|---|
|9|(2, 2, 4, 5, 5)|24: duplicate-high matching|
|9|(2, 3, 5, 7)|10: spare support SAT + final full support; 12: direct paid nonstrict; 14: direct paid nonstrict|
|9|(2, 4, 5, 6)|12: direct paid nonstrict|
|9|(2, 6, 8)|6: spare support SAT; 7: triple center support exhaustion|
|9|(2, 7, 7)|6: conditional paid nonstrict|
|9|(3, 4, 5, 5)|12: duplicate-high matching|
|9|(4, 5, 7)|6: direct paid nonstrict; 7: direct paid nonstrict|
|9|(7, 8)|3: spare support SAT|
|10|(2, 6, 9)|6: spare support SAT; 7: triple center support exhaustion|
|10|(2, 7, 8)|6: conditional paid nonstrict|
|10|(3, 7, 7)|6: conditional paid nonstrict|
|10|(7, 9)|3: spare support SAT|
|11|(2, 3, 5, 9)|10: direct paid nonstrict; 12: direct paid nonstrict; 14: direct paid nonstrict|
|11|(2, 5, 6, 6)|12: duplicate-high matching|
|11|(2, 7, 9)|6: conditional paid nonstrict|
|11|(3, 4, 5, 7)|12: exact nonstrict weighted graph gate|
|11|(4, 7, 7)|6: duplicate-high matching|
|11|(7, 10)|3: conditional paid nonstrict|
|12|(5, 7, 7)|6: duplicate-high matching|
|12|(7, 11)|3: conditional paid nonstrict|
|13|(2, 3, 5, 11)|10: direct paid nonstrict|
|13|(2, 7, 11)|6: direct paid nonstrict|
|13|(6, 7, 7)|6: duplicate-high matching|
|15|(2, 7, 13)|6: direct paid nonstrict|

No remaining Hall deficiency, or no primitive weighted realization in each nonstrict alternative. Therefore the 24 missing unmatched branches are all excluded. Together with the 232 unconditional matched and all conditional strict branches, all256 residual profiles closed. Combined with preceding classification, inherited, generic, near, small and parametric theorems, D=d+6 is entirely excluded from strict improvement within exactly stated primitive cyclic nonnegative integral two-sparse relation model. No extension to larger column supports, other denominator slack, or actual Omega claim.

## 9. References to exact preceding scoped papers
- `six-slack-carry-profile-classification.md` SHA-256 `dfcbe360ef02ea86b77209b4eeb35984ad4957e8373d0fbf84d373ac6dc7ee87`
- `six-slack-inherited-profile-obstruction.md` SHA-256 `dc5956b4e143f0e781f46e0f6fc82cd9d151a33b34ef34f907ce1afa60d9de96`
- `generic-slack-six-functional-obstruction.md` SHA-256 `5c103bfcda4fbbe2dc2bdaed1eb07fade2129b3f3e99eec43926bea8f930bcae`
- `near-slack-six-functional-obstruction.md` SHA-256 `eb8632063c3d80968ab52ed1087d484999a76577225a4b3e7978ee8abb31240a`
- `parametric-slack-six-functional-obstruction.md` SHA-256 `e353de5939dd5b0d75baa884dba57a0f5059a83626f04f0a386d031e42690c35`
- `small-complement-slack-six-functional-obstruction.md` SHA-256 `a837957ec5c25c59fc6a78726a545aa8c9dcc862e978b24120fe52adab4b80b4`
- `strict-matched-residual-slack-six-obstruction.md` SHA-256 `f5dabb96dbe5b177f7b244563303051fc59dc2039b71c0acbca77f4a1e560ff7`

## Appendix A: compact exact selected receipts

### Direct paid branches

```json
{"D":9,"sp":[2,3,5,7],"mask":12,"result":{"strong":[1,2],"blocks":2,"even_cycles":80,"min_even_slope":"1","path":"3267","mixed_min":"3267","reference":2160,"ratio":1.5125,"passed":true},"certificate":{"j":2,"lam":[5,3,-1,4,7],"side":"upper","marked":3,"intercept":"9/2","slopes":["1","3/2","5/2","-1","1/2"],"allowed":5}}
{"D":9,"sp":[2,3,5,7],"mask":14,"result":{"strong":[1,2],"blocks":2,"even_cycles":80,"min_even_slope":"1","path":"3267","mixed_min":"3267","reference":2160,"ratio":1.5125,"passed":true},"certificate":{"j":2,"lam":[5,3,-1,4,7],"side":"upper","marked":3,"intercept":"9/2","slopes":["1","3/2","5/2","-1","1/2"],"allowed":5}}
{"D":9,"sp":[2,4,5,6],"mask":12,"result":{"strong":[1,4],"blocks":2,"even_cycles":80,"min_even_slope":"1","path":"4212","mixed_min":"4212","reference":2160,"ratio":1.95,"passed":true},"certificate":{"j":2,"lam":[5,1,-1,6,7],"side":"upper","marked":3,"intercept":"3","slopes":["2/3","4/3","5/3","-1","1/3"],"allowed":5}}
{"D":9,"sp":[4,5,7],"mask":6,"result":{"strong":[1],"blocks":2,"even_cycles":46,"min_even_slope":"1","path":"11583/4","mixed_min":"11583/4","reference":2160,"ratio":1.340625,"passed":true},"certificate":{"j":2,"lam":[1,-1,4,7,7],"side":"upper","marked":2,"intercept":"9/2","slopes":["2","5/2","-1","1/2","1/2"],"allowed":5}}
{"D":9,"sp":[4,5,7],"mask":7,"result":{"strong":[1],"blocks":2,"even_cycles":46,"min_even_slope":"1","path":"11583/4","mixed_min":"11583/4","reference":2160,"ratio":1.340625,"passed":true},"certificate":{"j":2,"lam":[1,-1,4,7,7],"side":"upper","marked":2,"intercept":"9/2","slopes":["2","5/2","-1","1/2","1/2"],"allowed":5}}
{"D":11,"sp":[2,3,5,9],"mask":10,"result":{"strong":[1,2],"blocks":2,"even_cycles":208,"min_even_slope":"1","path":"3208920","mixed_min":"3208920","reference":1309770,"ratio":2.4499874023683548,"passed":true},"certificate":{"j":2,"lam":[7,5,1,4,9,9,9],"side":"upper","marked":3,"intercept":"11/2","slopes":["1","3/2","5/2","-1","1/2","1/2","1/2"],"allowed":7}}
{"D":11,"sp":[2,3,5,9],"mask":12,"result":{"strong":[1,2],"blocks":2,"even_cycles":208,"min_even_slope":"1","path":"3208920","mixed_min":"3208920","reference":1309770,"ratio":2.4499874023683548,"passed":true},"certificate":{"j":2,"lam":[7,5,1,4,9,9,9],"side":"upper","marked":3,"intercept":"11/2","slopes":["1","3/2","5/2","-1","1/2","1/2","1/2"],"allowed":7}}
{"D":11,"sp":[2,3,5,9],"mask":14,"result":{"strong":[1,2],"blocks":2,"even_cycles":208,"min_even_slope":"1","path":"3208920","mixed_min":"3208920","reference":1309770,"ratio":2.4499874023683548,"passed":true},"certificate":{"j":2,"lam":[7,5,1,4,9,9,9],"side":"upper","marked":3,"intercept":"11/2","slopes":["1","3/2","5/2","-1","1/2","1/2","1/2"],"allowed":7}}
{"D":13,"sp":[2,3,5,11],"mask":10,"result":{"strong":[1,2],"blocks":2,"even_cycles":336,"min_even_slope":"1","path":"6513834600","mixed_min":"6513834600","reference":1871316720,"ratio":3.4808830223031406,"passed":true},"certificate":{"j":2,"lam":[9,7,3,4,11,11,11,11,11],"side":"upper","marked":3,"intercept":"13/2","slopes":["1","3/2","5/2","-1","1/2","1/2","1/2","1/2","1/2"],"allowed":9}}
{"D":13,"sp":[2,7,11],"mask":6,"result":{"strong":[1,2],"blocks":2,"even_cycles":134,"min_even_slope":"1","path":"13727025000","mixed_min":"13727025000","reference":1871316720,"ratio":7.335489953833149,"passed":true},"certificate":{"j":2,"lam":[9,-1,4,11,11,11,11,11,11],"side":"upper","marked":2,"intercept":"13/2","slopes":["1","7/2","-1","1/2","1/2","1/2","1/2","1/2","1/2"],"allowed":9}}
{"D":15,"sp":[2,7,13],"mask":6,"result":{"strong":[1,2],"blocks":2,"even_cycles":178,"min_even_slope":"1","path":"43805024366400","mixed_min":"43805024366400","reference":4659757695450,"ratio":9.400708626796888,"passed":true},"certificate":{"j":2,"lam":[11,1,4,13,13,13,13,13,13,13,13],"side":"upper","marked":2,"intercept":"15/2","slopes":["1","7/2","-1","1/2","1/2","1/2","1/2","1/2","1/2","1/2","1/2"],"allowed":11}}
```

### Conditional paid branches

```json
{"D":9,"sp":[2,7,7],"mask":6,"proof":{"classes":[0,1,2],"regions":[[["lower","lower","lower"],"None",0],[["lower","lower","upper"],"0",5]]},"classes":[{"j":2,"lam":[5,-5,4,7,7],"cases":[{"side":"upper","marked":2,"intercept":"9/2","slopes":["1","7/2","-1","1/2","1/2"],"result":{"strong":[1,2],"blocks":2,"even_cycles":69,"min_even_slope":"1","path":"44550/7","mixed_min":"44550/7","bad_pair_bounds":[],"reference":2160,"ratio":2.9464285714285716,"passed":true}}],"shared_ranges":{"6":["-27/2","9"]}},{"j":2,"lam":[5,4,-5,7,7],"cases":[{"side":"upper","marked":1,"intercept":"9/2","slopes":["1","-1","7/2","1/2","1/2"],"result":{"strong":[1,2],"blocks":2,"even_cycles":69,"min_even_slope":"1","path":"44550/7","mixed_min":"44550/7","bad_pair_bounds":[],"reference":2160,"ratio":2.9464285714285716,"passed":true}}],"shared_ranges":{"6":["-27/2","9"]}},{"j":3,"lam":[3,-3,6,6,6],"cases":[{"side":"upper","marked":2,"intercept":"9/4","slopes":["1","5/4","-1","1/2","1/2"],"result":{"strong":[1,2],"blocks":2,"even_cycles":69,"min_even_slope":"1","path":"49005/14","mixed_min":"3159","bad_pair_bounds":[[[7,0],[7,1],"3159"]],"reference":2160,"ratio":1.4625,"passed":true}}],"shared_ranges":{"6":["-9/2","18"]}}]}
{"D":10,"sp":[2,7,8],"mask":6,"proof":{"classes":[0,1],"regions":[[["lower","lower"],"0",5]]},"classes":[{"j":2,"lam":[6,-4,4,8,8,8],"cases":[{"side":"upper","marked":2,"intercept":"5","slopes":["1","7/2","-1","1/2","1/2","1/2"],"result":{"strong":[1],"blocks":2,"even_cycles":75,"min_even_slope":"1","path":"772200/7","mixed_min":"772200/7","bad_pair_bounds":[],"reference":49000,"ratio":2.25131195335277,"passed":true}}],"shared_ranges":{"6":["-20/3","10"]}},{"j":2,"lam":[6,6,-6,8,8,8],"cases":[{"side":"upper","marked":1,"intercept":"10/3","slopes":["2/3","-1","8/3","1/3","1/3","1/3"],"result":{"strong":[1],"blocks":2,"even_cycles":75,"min_even_slope":"1","path":"64350","mixed_min":"64350","bad_pair_bounds":[],"reference":49000,"ratio":1.313265306122449,"passed":true}}],"shared_ranges":{"6":["-15","10"]}}]}
{"D":10,"sp":[3,7,7],"mask":6,"proof":{"classes":[0,1],"regions":[[["lower","lower"],"None",0]]},"classes":[{"j":2,"lam":[4,-4,6,8,8,8],"cases":[{"side":"upper","marked":2,"intercept":"10/3","slopes":["1","7/3","-1","1/3","1/3","1/3"],"result":{"strong":[1,3],"blocks":2,"even_cycles":75,"min_even_slope":"1","path":"2416700/21","mixed_min":"2416700/21","bad_pair_bounds":[],"reference":49000,"ratio":2.3485908649173957,"passed":true}}],"shared_ranges":{"6":["-10/3","10"]}},{"j":2,"lam":[4,6,-4,8,8,8],"cases":[{"side":"upper","marked":1,"intercept":"10/3","slopes":["1","-1","7/3","1/3","1/3","1/3"],"result":{"strong":[1,3],"blocks":2,"even_cycles":75,"min_even_slope":"1","path":"2416700/21","mixed_min":"2416700/21","bad_pair_bounds":[],"reference":49000,"ratio":2.3485908649173957,"passed":true}}],"shared_ranges":{"6":["-10/3","10"]}}]}
{"D":11,"sp":[2,7,9],"mask":6,"proof":{"classes":[0,1],"regions":[[["lower","lower"],"None",0]]},"classes":[{"j":2,"lam":[7,-3,4,9,9,9,9],"cases":[{"side":"upper","marked":2,"intercept":"11/2","slopes":["1","7/2","-1","1/2","1/2","1/2","1/2"],"result":{"strong":[1,2],"blocks":2,"even_cycles":75,"min_even_slope":"1","path":"45302400/7","mixed_min":"45302400/7","bad_pair_bounds":[],"reference":1309770,"ratio":4.941151063600043,"passed":true}}],"shared_ranges":{"6":["-11/4","11"]}},{"j":2,"lam":[7,8,-7,9,9,9,9],"cases":[{"side":"upper","marked":1,"intercept":"11/4","slopes":["1/2","-1","9/4","1/4","1/4","1/4","1/4"],"result":{"strong":[1,2],"blocks":2,"even_cycles":75,"min_even_slope":"1","path":"2516800","mixed_min":"2516800","bad_pair_bounds":[],"reference":1309770,"ratio":1.9215587469555724,"passed":true}}],"shared_ranges":{"6":["-33/2","11"]}}]}
{"D":11,"sp":[7,10],"mask":3,"proof":{"classes":[0,1,3,4],"regions":[[["lower","lower","lower","lower"],"0",4],[["lower","lower","lower","upper"],"None",0],[["lower","lower","upper","lower"],"0",4],[["lower","lower","upper","upper"],"None",0]]},"classes":[{"j":2,"lam":[8,-9,9,9,9,9,9],"cases":[{"side":"upper","marked":0,"intercept":"11/4","slopes":["-1","5/2","1/4","1/4","1/4","1/4","1/4"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"2881494","mixed_min":"2881494","bad_pair_bounds":[],"reference":1309770,"ratio":2.2,"passed":true}}],"shared_ranges":{"3":["-55","11"]}},{"j":3,"lam":[-10,3,8,8,8,8,8],"cases":[{"side":"lower","marked":0,"intercept":"11/10","slopes":["-1","3/10","4/5","4/5","4/5","4/5","4/5"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"9124731/5","mixed_min":"9124731/5","bad_pair_bounds":[[[7,1],[10,0],"3361743"]],"reference":1309770,"ratio":1.3933333333333333,"passed":true}}],"shared_ranges":{"3":["-22","11"]}},{"j":4,"lam":[-6,4,7,7,7,7,7],"cases":[{"side":"lower","marked":0,"intercept":"11/6","slopes":["-1","2/3","7/6","7/6","7/6","7/6","7/6"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"2881494","mixed_min":"2881494","bad_pair_bounds":[[[7,1],[10,0],"3361743"]],"reference":1309770,"ratio":2.2,"passed":true}}],"shared_ranges":{"3":["-11","22"]}},{"j":5,"lam":[9,-6,6,6,6,6,6],"cases":[{"side":"upper","marked":0,"intercept":"11/5","slopes":["-1","7/5","4/5","4/5","4/5","4/5","4/5"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"2881494","mixed_min":"2881494","bad_pair_bounds":[[[7,1],[10,0],"3361743"]],"reference":1309770,"ratio":2.2,"passed":true}}],"shared_ranges":{"3":["-33","33/2"]}}]}
{"D":12,"sp":[7,11],"mask":3,"proof":{"classes":[0,1,4,6],"regions":[[["lower","lower","lower","lower"],"0",4],[["lower","lower","lower","upper"],"0",4],[["lower","lower","upper","lower"],"None",0],[["lower","lower","upper","upper"],"None",0]]},"classes":[{"j":2,"lam":[10,-10,10,10,10,10,10,10],"cases":[{"side":"upper","marked":0,"intercept":"12/5","slopes":["-1","11/5","1/5","1/5","1/5","1/5","1/5","1/5"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"5033633904/55","mixed_min":"5033633904/55","bad_pair_bounds":[],"reference":51653448,"ratio":1.7718200813305558,"passed":true}}],"shared_ranges":{"3":["-60","12"]}},{"j":3,"lam":[-9,3,9,9,9,9,9,9],"cases":[{"side":"lower","marked":0,"intercept":"4/3","slopes":["-1","1/3","1","1","1","1","1","1"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"903472752/11","mixed_min":"903472752/11","bad_pair_bounds":[[[7,1],[11,0],"120891312"]],"reference":51653448,"ratio":1.5900949447838322,"passed":true}}],"shared_ranges":{"3":["-84/5","12"]}},{"j":5,"lam":[-11,5,7,7,7,7,7,7],"cases":[{"side":"lower","marked":0,"intercept":"12/11","slopes":["-1","5/11","7/11","7/11","7/11","7/11","7/11","7/11"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"7356849552/121","mixed_min":"7356849552/121","bad_pair_bounds":[[[7,1],[11,0],"120891312"]],"reference":51653448,"ratio":1.1770832708140055,"passed":true}}],"shared_ranges":{"3":["-96/5","24"]}},{"j":6,"lam":[-6,6,6,6,6,6,6,6],"cases":[{"side":"lower","marked":0,"intercept":"2","slopes":["-1","1","1","1","1","1","1","1"],"result":{"strong":[1],"blocks":2,"even_cycles":10,"min_even_slope":"1","path":"1161607824/11","mixed_min":"1161607824/11","bad_pair_bounds":[[[7,1],[11,0],"120891312"]],"reference":51653448,"ratio":2.0444077861506416,"passed":true}}],"shared_ranges":{"3":["-36/5","36"]}}]}
```

### Independent paid replay

```json
{"stats":{"row_vertices":1317,"row_patterns":188,"cycle_states":2498,"paid_cases":28,"fm_pairs":386,"shared_patterns":13},"cases":[{"D":9,"sp":[2,3,5,7],"mask":12,"kind":"direct","minimum":"3267"},{"D":9,"sp":[2,3,5,7],"mask":14,"kind":"direct","minimum":"3267"},{"D":9,"sp":[2,4,5,6],"mask":12,"kind":"direct","minimum":"4212"},{"D":9,"sp":[4,5,7],"mask":6,"kind":"direct","minimum":"11583/4"},{"D":9,"sp":[4,5,7],"mask":7,"kind":"direct","minimum":"11583/4"},{"D":11,"sp":[2,3,5,9],"mask":10,"kind":"direct","minimum":"3208920"},{"D":11,"sp":[2,3,5,9],"mask":12,"kind":"direct","minimum":"3208920"},{"D":11,"sp":[2,3,5,9],"mask":14,"kind":"direct","minimum":"3208920"},{"D":13,"sp":[2,3,5,11],"mask":10,"kind":"direct","minimum":"6513834600"},{"D":13,"sp":[2,7,11],"mask":6,"kind":"direct","minimum":"13727025000"},{"D":15,"sp":[2,7,13],"mask":6,"kind":"direct","minimum":"43805024366400"},{"D":9,"sp":[2,7,7],"mask":6,"kind":"conditional_cover","classes":3},{"D":10,"sp":[2,7,8],"mask":6,"kind":"conditional_cover","classes":2},{"D":10,"sp":[3,7,7],"mask":6,"kind":"conditional_cover","classes":2},{"D":11,"sp":[2,7,9],"mask":6,"kind":"conditional_cover","classes":2},{"D":11,"sp":[7,10],"mask":3,"kind":"conditional_cover","classes":4},{"D":12,"sp":[7,11],"mask":3,"kind":"conditional_cover","classes":4}]}
```

### Duplicate and triple structural replay

```json
{"triple":[{"D":9,"sp":[2,6,8],"rows":[{"T":[],"present":[0,1,3,4],"class1":["9/7","63/8"],"class2":["18/7","27/4"],"vertices":10},{"T":[3],"present":[0,1,3,4],"class1":["6","63/8"],"class2":["6","27/4"],"vertices":8},{"T":[4],"present":[0,1,3,4],"class1":["6","63/8"],"class2":["6","27/4"],"vertices":8},{"T":[0,2],"present":[0,1,2,3,4],"class1":["6","9"],"class2":["6","9"],"vertices":8},{"T":[1,2],"present":[0,1,2,3,4],"class1":["-6","9"],"class2":["3","18"],"vertices":8}],"difference_le_q":true},{"D":10,"sp":[2,6,9],"rows":[{"T":[],"present":[0,1,3,4,5],"class1":["5/2","80/9"],"class2":["5","70/9"],"vertices":10},{"T":[3],"present":[0,1,3,4,5],"class1":["15/2","80/9"],"class2":["15/2","70/9"],"vertices":8},{"T":[4],"present":[0,1,3,4,5],"class1":["15/2","80/9"],"class2":["15/2","70/9"],"vertices":8},{"T":[5],"present":[0,1,3,4,5],"class1":["15/2","80/9"],"class2":["15/2","70/9"],"vertices":8},{"T":[0,2],"present":[0,1,2,3,4,5],"class1":["15/2","10"],"class2":["15/2","10"],"vertices":8},{"T":[1,2],"present":[0,1,2,3,4,5],"class1":["-5/2","10"],"class2":["15/2","20"],"vertices":8}],"difference_le_q":true}],"duplicate":[{"D":9,"sp":[2,2,4,5,5],"B":5,"q":4,"shared_upper_margin":"27/4","weak_ratio":"1/5"},{"D":9,"sp":[3,4,5,5],"B":5,"q":4,"shared_upper_margin":"27/4","weak_ratio":"1/5"},{"D":11,"sp":[2,5,6,6],"B":6,"q":5,"shared_upper_margin":"44/5","weak_ratio":"1/6"},{"D":11,"sp":[4,7,7],"B":7,"q":4,"shared_upper_margin":"11/4","weak_ratio":"3/7"},{"D":12,"sp":[5,7,7],"B":7,"q":5,"shared_upper_margin":"36/5","weak_ratio":"2/7"},{"D":13,"sp":[6,7,7],"B":7,"q":6,"shared_upper_margin":"65/6","weak_ratio":"1/7"}],"D11_marked_class":[{"T":[],"bounds":["0","99/8"],"vertices":21},{"T":[0],"bounds":["11/2","11"],"vertices":5},{"T":[1],"bounds":["0","22/3"],"vertices":9},{"T":[2,3],"bounds":["11/2","22/3"],"vertices":5},{"T":[4],"bounds":["11/2","22/3"],"vertices":6},{"T":[5],"bounds":["11/2","22/3"],"vertices":6},{"T":[6],"bounds":["11/2","22/3"],"vertices":6}]}
```

### Pair layout primary

```json
{"D":9,"sp":[2,3,5,7],"pair":[3,7],"classes":[[3,0,[3,0,3,6,6]],[3,2,[3,-9,3,6,6]],[3,8,[3,0,3,-3,6]],[3,10,[3,-9,3,-3,6]],[7,0,[4,6,1,5,2]],[7,2,[4,-3,1,5,2]],[7,8,[4,6,1,-4,2]],[7,10,[4,-3,1,-4,2]]],"layouts":[{"layout":[[10,10]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,2],[4,8]],"states":9,"possible":true,"assignment":[[[2,0],[4,1],[3,0],[1,0],[7,0]],[[5,0]],[[0,1],[6,0]]]},{"layout":[[10,10],[0,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,10]],"states":2,"possible":false,"assignment":null},{"layout":[[10,10],[1,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[0,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[4,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,10]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,2],[0,8]],"states":9,"possible":true,"assignment":[[[2,0],[4,1],[3,0],[1,0],[7,0]],[[5,0]],[[0,1],[6,0]]]},{"layout":[[10,10],[4,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,2],[4,8]],"states":9,"possible":true,"assignment":[[[2,0],[4,1],[3,0],[1,0],[7,0]],[[5,0]],[[0,1],[6,0]]]},{"layout":[[10,10],[4,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,10]],"states":4,"possible":false,"assignment":null},{"layout":[[10,10],[16,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[0,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[4,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,10]],"states":1,"possible":false,"assignment":null}],"stats":{"search_states":56,"vertex_trials":3323},"excluded":false}
{"D":9,"sp":[2,6,8],"pair":[6,8],"classes":[[2,0,[5,6,2,7,7]],[2,2,[5,-3,2,7,7]],[2,4,[5,6,-7,7,7]],[2,6,[5,-3,-7,7,7]],[3,0,[3,0,3,6,6]],[3,2,[3,-9,3,6,6]],[3,4,[3,0,-6,6,6]],[3,6,[3,-9,-6,6,6]],[4,0,[1,3,4,5,5]],[4,2,[1,-6,4,5,5]],[4,4,[1,3,-5,5,5]],[4,6,[1,-6,-5,5,5]],[6,0,[6,0,6,3,3]],[6,2,[6,-9,6,3,3]],[6,4,[6,0,-3,3,3]],[6,6,[6,-9,-3,3,3]],[7,0,[4,3,7,2,2]],[7,2,[4,-6,7,2,2]],[7,4,[4,3,-2,2,2]],[7,6,[4,-6,-2,2,2]],[8,0,[2,6,8,1,1]],[8,2,[2,-3,8,1,1]],[8,4,[2,6,-1,1,1]],[8,6,[2,-3,-1,1,1]]],"layouts":[{"layout":[[6,6]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[0,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[1,4]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,6]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[1,2]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[8,4]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,6]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[8,4]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[8,4]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[8,6]],"states":5,"possible":false,"assignment":null}],"stats":{"vertex_trials":1339,"search_states":66},"excluded":true}
{"D":9,"sp":[7,8],"pair":[7,8],"classes":[[2,0,[4,2,7,7,7]],[2,1,[-5,2,7,7,7]],[2,2,[4,-7,7,7,7]],[2,3,[-5,-7,7,7,7]],[3,0,[6,3,6,6,6]],[3,1,[-3,3,6,6,6]],[3,2,[6,-6,6,6,6]],[3,3,[-3,-6,6,6,6]],[4,0,[8,4,5,5,5]],[4,1,[-1,4,5,5,5]],[4,2,[8,-5,5,5,5]],[4,3,[-1,-5,5,5,5]],[5,0,[1,5,4,4,4]],[5,1,[-8,5,4,4,4]],[5,2,[1,-4,4,4,4]],[5,3,[-8,-4,4,4,4]],[6,0,[3,6,3,3,3]],[6,1,[-6,6,3,3,3]],[6,2,[3,-3,3,3,3]],[6,3,[-6,-3,3,3,3]],[7,0,[5,7,2,2,2]],[7,1,[-4,7,2,2,2]],[7,2,[5,-2,2,2,2]],[7,3,[-4,-2,2,2,2]],[8,0,[7,8,1,1,1]],[8,1,[-2,8,1,1,1]],[8,2,[7,-1,1,1,1]],[8,3,[-2,-1,1,1,1]]],"layouts":[{"layout":[[3,3]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[0,1]],"states":27,"possible":false,"assignment":null},{"layout":[[3,3],[0,1],[4,2]],"states":27,"possible":false,"assignment":null},{"layout":[[3,3],[0,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[0,3]],"states":31,"possible":false,"assignment":null},{"layout":[[3,3],[4,1]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[0,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[4,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,3]],"states":22,"possible":false,"assignment":null}],"stats":{"vertex_trials":44497,"search_states":239},"excluded":true}
{"D":10,"sp":[2,6,9],"pair":[6,9],"classes":[[2,0,[6,8,2,8,8,8]],[2,2,[6,-2,2,8,8,8]],[2,4,[6,8,-8,8,8,8]],[2,6,[6,-2,-8,8,8,8]],[3,0,[4,2,3,7,7,7]],[3,2,[4,-8,3,7,7,7]],[3,4,[4,2,-7,7,7,7]],[3,6,[4,-8,-7,7,7,7]],[4,0,[2,6,4,6,6,6]],[4,2,[2,-4,4,6,6,6]],[4,4,[2,6,-6,6,6,6]],[4,6,[2,-4,-6,6,6,6]],[5,0,[0,0,5,5,5,5]],[5,2,[0,-10,5,5,5,5]],[5,4,[0,0,-5,5,5,5]],[5,6,[0,-10,-5,5,5,5]],[6,0,[8,4,6,4,4,4]],[6,2,[8,-6,6,4,4,4]],[6,4,[8,4,-4,4,4,4]],[6,6,[8,-6,-4,4,4,4]],[7,0,[6,8,7,3,3,3]],[7,2,[6,-2,7,3,3,3]],[7,4,[6,8,-3,3,3,3]],[7,6,[6,-2,-3,3,3,3]],[8,0,[4,2,8,2,2,2]],[8,2,[4,-8,8,2,2,2]],[8,4,[4,2,-2,2,2,2]],[8,6,[4,-8,-2,2,2,2]],[9,0,[2,6,9,1,1,1]],[9,2,[2,-4,9,1,1,1]],[9,4,[2,6,-1,1,1,1]],[9,6,[2,-4,-1,1,1,1]]],"layouts":[{"layout":[[6,6]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[1,4]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,6]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[1,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,6]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,6]],"states":3,"possible":false,"assignment":null}],"stats":{"vertex_trials":882,"search_states":52},"excluded":true}
{"D":10,"sp":[7,9],"pair":[7,9],"classes":[[2,0,[6,2,8,8,8,8]],[2,1,[-4,2,8,8,8,8]],[2,2,[6,-8,8,8,8,8]],[2,3,[-4,-8,8,8,8,8]],[3,0,[9,3,7,7,7,7]],[3,1,[-1,3,7,7,7,7]],[3,2,[9,-7,7,7,7,7]],[3,3,[-1,-7,7,7,7,7]],[4,0,[2,4,6,6,6,6]],[4,1,[-8,4,6,6,6,6]],[4,2,[2,-6,6,6,6,6]],[4,3,[-8,-6,6,6,6,6]],[5,0,[5,5,5,5,5,5]],[5,1,[-5,5,5,5,5,5]],[5,2,[5,-5,5,5,5,5]],[5,3,[-5,-5,5,5,5,5]],[6,0,[8,6,4,4,4,4]],[6,1,[-2,6,4,4,4,4]],[6,2,[8,-4,4,4,4,4]],[6,3,[-2,-4,4,4,4,4]],[7,0,[1,7,3,3,3,3]],[7,1,[-9,7,3,3,3,3]],[7,2,[1,-3,3,3,3,3]],[7,3,[-9,-3,3,3,3,3]],[8,0,[4,8,2,2,2,2]],[8,1,[-6,8,2,2,2,2]],[8,2,[4,-2,2,2,2,2]],[8,3,[-6,-2,2,2,2,2]],[9,0,[7,9,1,1,1,1]],[9,1,[-3,9,1,1,1,1]],[9,2,[7,-1,1,1,1,1]],[9,3,[-3,-1,1,1,1,1]]],"layouts":[{"layout":[[3,3]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[0,1]],"states":3,"possible":false,"assignment":null},{"layout":[[3,3],[0,1],[4,2]],"states":3,"possible":false,"assignment":null},{"layout":[[3,3],[0,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[0,3]],"states":2,"possible":false,"assignment":null},{"layout":[[3,3],[4,1]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[0,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[4,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,3]],"states":6,"possible":false,"assignment":null}],"stats":{"vertex_trials":497,"search_states":50},"excluded":true}
```

### Pair layout independent FM

```json
{"D":9,"sp":[2,3,5,7],"pair":[3,7],"classes":[[3,0,[3,0,3,6,6]],[3,2,[3,-9,3,6,6]],[3,8,[3,0,3,-3,6]],[3,10,[3,-9,3,-3,6]],[7,0,[4,6,1,5,2]],[7,2,[4,-3,1,5,2]],[7,8,[4,6,1,-4,2]],[7,10,[4,-3,1,-4,2]]],"layouts":[{"layout":[[10,10]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,2],[4,8]],"states":9,"possible":true,"assignment":[[[2,0],[4,1],[3,0],[1,0],[7,0]],[[5,0]],[[0,1],[6,0]]]},{"layout":[[10,10],[0,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[0,10]],"states":2,"possible":false,"assignment":null},{"layout":[[10,10],[1,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[0,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[4,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[1,10]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,2],[0,8]],"states":9,"possible":true,"assignment":[[[2,0],[4,1],[3,0],[1,0],[7,0]],[[5,0]],[[0,1],[6,0]]]},{"layout":[[10,10],[4,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,2],[4,8]],"states":9,"possible":true,"assignment":[[[2,0],[4,1],[3,0],[1,0],[7,0]],[[5,0]],[[0,1],[6,0]]]},{"layout":[[10,10],[4,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[4,10]],"states":4,"possible":false,"assignment":null},{"layout":[[10,10],[16,2]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[0,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[1,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[4,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,2],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,8]],"states":1,"possible":false,"assignment":null},{"layout":[[10,10],[16,10]],"states":1,"possible":false,"assignment":null}],"stats":{"search_states":56,"elimination_pairs":277},"excluded":false}
{"D":9,"sp":[2,6,8],"pair":[6,8],"classes":[[2,0,[5,6,2,7,7]],[2,2,[5,-3,2,7,7]],[2,4,[5,6,-7,7,7]],[2,6,[5,-3,-7,7,7]],[3,0,[3,0,3,6,6]],[3,2,[3,-9,3,6,6]],[3,4,[3,0,-6,6,6]],[3,6,[3,-9,-6,6,6]],[4,0,[1,3,4,5,5]],[4,2,[1,-6,4,5,5]],[4,4,[1,3,-5,5,5]],[4,6,[1,-6,-5,5,5]],[6,0,[6,0,6,3,3]],[6,2,[6,-9,6,3,3]],[6,4,[6,0,-3,3,3]],[6,6,[6,-9,-3,3,3]],[7,0,[4,3,7,2,2]],[7,2,[4,-6,7,2,2]],[7,4,[4,3,-2,2,2]],[7,6,[4,-6,-2,2,2]],[8,0,[2,6,8,1,1]],[8,2,[2,-3,8,1,1]],[8,4,[2,6,-1,1,1]],[8,6,[2,-3,-1,1,1]]],"layouts":[{"layout":[[6,6]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[0,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[1,4]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,6]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[1,2]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[8,4]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,6]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[8,4]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[8,4]],"states":5,"possible":false,"assignment":null},{"layout":[[6,6],[8,6]],"states":5,"possible":false,"assignment":null}],"stats":{"elimination_pairs":164,"search_states":66},"excluded":true}
{"D":9,"sp":[7,8],"pair":[7,8],"classes":[[2,0,[4,2,7,7,7]],[2,1,[-5,2,7,7,7]],[2,2,[4,-7,7,7,7]],[2,3,[-5,-7,7,7,7]],[3,0,[6,3,6,6,6]],[3,1,[-3,3,6,6,6]],[3,2,[6,-6,6,6,6]],[3,3,[-3,-6,6,6,6]],[4,0,[8,4,5,5,5]],[4,1,[-1,4,5,5,5]],[4,2,[8,-5,5,5,5]],[4,3,[-1,-5,5,5,5]],[5,0,[1,5,4,4,4]],[5,1,[-8,5,4,4,4]],[5,2,[1,-4,4,4,4]],[5,3,[-8,-4,4,4,4]],[6,0,[3,6,3,3,3]],[6,1,[-6,6,3,3,3]],[6,2,[3,-3,3,3,3]],[6,3,[-6,-3,3,3,3]],[7,0,[5,7,2,2,2]],[7,1,[-4,7,2,2,2]],[7,2,[5,-2,2,2,2]],[7,3,[-4,-2,2,2,2]],[8,0,[7,8,1,1,1]],[8,1,[-2,8,1,1,1]],[8,2,[7,-1,1,1,1]],[8,3,[-2,-1,1,1,1]]],"layouts":[{"layout":[[3,3]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[0,1]],"states":27,"possible":false,"assignment":null},{"layout":[[3,3],[0,1],[4,2]],"states":27,"possible":false,"assignment":null},{"layout":[[3,3],[0,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[0,3]],"states":31,"possible":false,"assignment":null},{"layout":[[3,3],[4,1]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[0,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[4,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,2]],"states":22,"possible":false,"assignment":null},{"layout":[[3,3],[4,3]],"states":22,"possible":false,"assignment":null}],"stats":{"elimination_pairs":8242,"search_states":239},"excluded":true}
{"D":10,"sp":[2,6,9],"pair":[6,9],"classes":[[2,0,[6,8,2,8,8,8]],[2,2,[6,-2,2,8,8,8]],[2,4,[6,8,-8,8,8,8]],[2,6,[6,-2,-8,8,8,8]],[3,0,[4,2,3,7,7,7]],[3,2,[4,-8,3,7,7,7]],[3,4,[4,2,-7,7,7,7]],[3,6,[4,-8,-7,7,7,7]],[4,0,[2,6,4,6,6,6]],[4,2,[2,-4,4,6,6,6]],[4,4,[2,6,-6,6,6,6]],[4,6,[2,-4,-6,6,6,6]],[5,0,[0,0,5,5,5,5]],[5,2,[0,-10,5,5,5,5]],[5,4,[0,0,-5,5,5,5]],[5,6,[0,-10,-5,5,5,5]],[6,0,[8,4,6,4,4,4]],[6,2,[8,-6,6,4,4,4]],[6,4,[8,4,-4,4,4,4]],[6,6,[8,-6,-4,4,4,4]],[7,0,[6,8,7,3,3,3]],[7,2,[6,-2,7,3,3,3]],[7,4,[6,8,-3,3,3,3]],[7,6,[6,-2,-3,3,3,3]],[8,0,[4,2,8,2,2,2]],[8,2,[4,-8,8,2,2,2]],[8,4,[4,2,-2,2,2,2]],[8,6,[4,-8,-2,2,2,2]],[9,0,[2,6,9,1,1,1]],[9,2,[2,-4,9,1,1,1]],[9,4,[2,6,-1,1,1,1]],[9,6,[2,-4,-1,1,1,1]]],"layouts":[{"layout":[[6,6]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[1,4]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[0,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[0,6]],"states":2,"possible":false,"assignment":null},{"layout":[[6,6],[1,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[1,6]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[0,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[1,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,2],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,4]],"states":3,"possible":false,"assignment":null},{"layout":[[6,6],[8,6]],"states":3,"possible":false,"assignment":null}],"stats":{"elimination_pairs":105,"search_states":52},"excluded":true}
{"D":10,"sp":[7,9],"pair":[7,9],"classes":[[2,0,[6,2,8,8,8,8]],[2,1,[-4,2,8,8,8,8]],[2,2,[6,-8,8,8,8,8]],[2,3,[-4,-8,8,8,8,8]],[3,0,[9,3,7,7,7,7]],[3,1,[-1,3,7,7,7,7]],[3,2,[9,-7,7,7,7,7]],[3,3,[-1,-7,7,7,7,7]],[4,0,[2,4,6,6,6,6]],[4,1,[-8,4,6,6,6,6]],[4,2,[2,-6,6,6,6,6]],[4,3,[-8,-6,6,6,6,6]],[5,0,[5,5,5,5,5,5]],[5,1,[-5,5,5,5,5,5]],[5,2,[5,-5,5,5,5,5]],[5,3,[-5,-5,5,5,5,5]],[6,0,[8,6,4,4,4,4]],[6,1,[-2,6,4,4,4,4]],[6,2,[8,-4,4,4,4,4]],[6,3,[-2,-4,4,4,4,4]],[7,0,[1,7,3,3,3,3]],[7,1,[-9,7,3,3,3,3]],[7,2,[1,-3,3,3,3,3]],[7,3,[-9,-3,3,3,3,3]],[8,0,[4,8,2,2,2,2]],[8,1,[-6,8,2,2,2,2]],[8,2,[4,-2,2,2,2,2]],[8,3,[-6,-2,2,2,2,2]],[9,0,[7,9,1,1,1,1]],[9,1,[-3,9,1,1,1,1]],[9,2,[7,-1,1,1,1,1]],[9,3,[-3,-1,1,1,1,1]]],"layouts":[{"layout":[[3,3]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[0,1]],"states":3,"possible":false,"assignment":null},{"layout":[[3,3],[0,1],[4,2]],"states":3,"possible":false,"assignment":null},{"layout":[[3,3],[0,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[0,3]],"states":2,"possible":false,"assignment":null},{"layout":[[3,3],[4,1]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[0,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,1],[4,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,2]],"states":6,"possible":false,"assignment":null},{"layout":[[3,3],[4,3]],"states":6,"possible":false,"assignment":null}],"stats":{"elimination_pairs":159,"search_states":50},"excluded":true}
```

### Last D9 full-support primary

```json
{"stats":{"infeasible_row":144,"search_states":1132,"vertices":18078,"multi_class":115,"one_class":16},"layouts":[{"cols":[[3],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null}],"classes":[[2,0,[5,3,8,4,7]],[2,1,[-4,3,8,4,7]],[2,2,[5,-6,8,4,7]],[2,3,[-4,-6,8,4,7]],[2,4,[5,3,-1,4,7]],[2,5,[-4,3,-1,4,7]],[2,6,[5,-6,-1,4,7]],[2,7,[-4,-6,-1,4,7]],[2,8,[5,3,8,-5,7]],[2,9,[-4,3,8,-5,7]],[2,10,[5,-6,8,-5,7]],[2,11,[-4,-6,8,-5,7]],[2,12,[5,3,-1,-5,7]],[2,13,[-4,3,-1,-5,7]],[2,14,[5,-6,-1,-5,7]],[2,15,[-4,-6,-1,-5,7]],[2,16,[5,3,8,4,-2]],[2,17,[-4,3,8,4,-2]],[2,18,[5,-6,8,4,-2]],[2,19,[-4,-6,8,4,-2]],[2,20,[5,3,-1,4,-2]],[2,21,[-4,3,-1,4,-2]],[2,22,[5,-6,-1,4,-2]],[2,23,[-4,-6,-1,4,-2]],[2,24,[5,3,8,-5,-2]],[2,25,[-4,3,8,-5,-2]],[2,26,[5,-6,8,-5,-2]],[2,27,[-4,-6,8,-5,-2]],[2,28,[5,3,-1,-5,-2]],[2,29,[-4,3,-1,-5,-2]],[2,30,[5,-6,-1,-5,-2]],[2,31,[-4,-6,-1,-5,-2]],[3,0,[3,0,3,6,6]],[3,1,[-6,0,3,6,6]],[3,2,[3,-9,3,6,6]],[3,3,[-6,-9,3,6,6]],[3,4,[3,0,-6,6,6]],[3,5,[-6,0,-6,6,6]],[3,6,[3,-9,-6,6,6]],[3,7,[-6,-9,-6,6,6]],[3,8,[3,0,3,-3,6]],[3,9,[-6,0,3,-3,6]],[3,10,[3,-9,3,-3,6]],[3,11,[-6,-9,3,-3,6]],[3,12,[3,0,-6,-3,6]],[3,13,[-6,0,-6,-3,6]],[3,14,[3,-9,-6,-3,6]],[3,15,[-6,-9,-6,-3,6]],[3,16,[3,0,3,6,-3]],[3,17,[-6,0,3,6,-3]],[3,18,[3,-9,3,6,-3]],[3,19,[-6,-9,3,6,-3]],[3,20,[3,0,-6,6,-3]],[3,21,[-6,0,-6,6,-3]],[3,22,[3,-9,-6,6,-3]],[3,23,[-6,-9,-6,6,-3]],[3,24,[3,0,3,-3,-3]],[3,25,[-6,0,3,-3,-3]],[3,26,[3,-9,3,-3,-3]],[3,27,[-6,-9,3,-3,-3]],[3,28,[3,0,-6,-3,-3]],[3,29,[-6,0,-6,-3,-3]],[3,30,[3,-9,-6,-3,-3]],[3,31,[-6,-9,-6,-3,-3]],[4,0,[1,6,7,8,5]],[4,1,[-8,6,7,8,5]],[4,2,[1,-3,7,8,5]],[4,3,[-8,-3,7,8,5]],[4,4,[1,6,-2,8,5]],[4,5,[-8,6,-2,8,5]],[4,6,[1,-3,-2,8,5]],[4,7,[-8,-3,-2,8,5]],[4,8,[1,6,7,-1,5]],[4,9,[-8,6,7,-1,5]],[4,10,[1,-3,7,-1,5]],[4,11,[-8,-3,7,-1,5]],[4,12,[1,6,-2,-1,5]],[4,13,[-8,6,-2,-1,5]],[4,14,[1,-3,-2,-1,5]],[4,15,[-8,-3,-2,-1,5]],[4,16,[1,6,7,8,-4]],[4,17,[-8,6,7,8,-4]],[4,18,[1,-3,7,8,-4]],[4,19,[-8,-3,7,8,-4]],[4,20,[1,6,-2,8,-4]],[4,21,[-8,6,-2,8,-4]],[4,22,[1,-3,-2,8,-4]],[4,23,[-8,-3,-2,8,-4]],[4,24,[1,6,7,-1,-4]],[4,25,[-8,6,7,-1,-4]],[4,26,[1,-3,7,-1,-4]],[4,27,[-8,-3,7,-1,-4]],[4,28,[1,6,-2,-1,-4]],[4,29,[-8,6,-2,-1,-4]],[4,30,[1,-3,-2,-1,-4]],[4,31,[-8,-3,-2,-1,-4]],[5,0,[8,3,2,1,4]],[5,1,[-1,3,2,1,4]],[5,2,[8,-6,2,1,4]],[5,3,[-1,-6,2,1,4]],[5,4,[8,3,-7,1,4]],[5,5,[-1,3,-7,1,4]],[5,6,[8,-6,-7,1,4]],[5,7,[-1,-6,-7,1,4]],[5,8,[8,3,2,-8,4]],[5,9,[-1,3,2,-8,4]],[5,10,[8,-6,2,-8,4]],[5,11,[-1,-6,2,-8,4]],[5,12,[8,3,-7,-8,4]],[5,13,[-1,3,-7,-8,4]],[5,14,[8,-6,-7,-8,4]],[5,15,[-1,-6,-7,-8,4]],[5,16,[8,3,2,1,-5]],[5,17,[-1,3,2,1,-5]],[5,18,[8,-6,2,1,-5]],[5,19,[-1,-6,2,1,-5]],[5,20,[8,3,-7,1,-5]],[5,21,[-1,3,-7,1,-5]],[5,22,[8,-6,-7,1,-5]],[5,23,[-1,-6,-7,1,-5]],[5,24,[8,3,2,-8,-5]],[5,25,[-1,3,2,-8,-5]],[5,26,[8,-6,2,-8,-5]],[5,27,[-1,-6,2,-8,-5]],[5,28,[8,3,-7,-8,-5]],[5,29,[-1,3,-7,-8,-5]],[5,30,[8,-6,-7,-8,-5]],[5,31,[-1,-6,-7,-8,-5]],[6,0,[6,0,6,3,3]],[6,1,[-3,0,6,3,3]],[6,2,[6,-9,6,3,3]],[6,3,[-3,-9,6,3,3]],[6,4,[6,0,-3,3,3]],[6,5,[-3,0,-3,3,3]],[6,6,[6,-9,-3,3,3]],[6,7,[-3,-9,-3,3,3]],[6,8,[6,0,6,-6,3]],[6,9,[-3,0,6,-6,3]],[6,10,[6,-9,6,-6,3]],[6,11,[-3,-9,6,-6,3]],[6,12,[6,0,-3,-6,3]],[6,13,[-3,0,-3,-6,3]],[6,14,[6,-9,-3,-6,3]],[6,15,[-3,-9,-3,-6,3]],[6,16,[6,0,6,3,-6]],[6,17,[-3,0,6,3,-6]],[6,18,[6,-9,6,3,-6]],[6,19,[-3,-9,6,3,-6]],[6,20,[6,0,-3,3,-6]],[6,21,[-3,0,-3,3,-6]],[6,22,[6,-9,-3,3,-6]],[6,23,[-3,-9,-3,3,-6]],[6,24,[6,0,6,-6,-6]],[6,25,[-3,0,6,-6,-6]],[6,26,[6,-9,6,-6,-6]],[6,27,[-3,-9,6,-6,-6]],[6,28,[6,0,-3,-6,-6]],[6,29,[-3,0,-3,-6,-6]],[6,30,[6,-9,-3,-6,-6]],[6,31,[-3,-9,-3,-6,-6]],[7,0,[4,6,1,5,2]],[7,1,[-5,6,1,5,2]],[7,2,[4,-3,1,5,2]],[7,3,[-5,-3,1,5,2]],[7,4,[4,6,-8,5,2]],[7,5,[-5,6,-8,5,2]],[7,6,[4,-3,-8,5,2]],[7,7,[-5,-3,-8,5,2]],[7,8,[4,6,1,-4,2]],[7,9,[-5,6,1,-4,2]],[7,10,[4,-3,1,-4,2]],[7,11,[-5,-3,1,-4,2]],[7,12,[4,6,-8,-4,2]],[7,13,[-5,6,-8,-4,2]],[7,14,[4,-3,-8,-4,2]],[7,15,[-5,-3,-8,-4,2]],[7,16,[4,6,1,5,-7]],[7,17,[-5,6,1,5,-7]],[7,18,[4,-3,1,5,-7]],[7,19,[-5,-3,1,5,-7]],[7,20,[4,6,-8,5,-7]],[7,21,[-5,6,-8,5,-7]],[7,22,[4,-3,-8,5,-7]],[7,23,[-5,-3,-8,5,-7]],[7,24,[4,6,1,-4,-7]],[7,25,[-5,6,1,-4,-7]],[7,26,[4,-3,1,-4,-7]],[7,27,[-5,-3,1,-4,-7]],[7,28,[4,6,-8,-4,-7]],[7,29,[-5,6,-8,-4,-7]],[7,30,[4,-3,-8,-4,-7]],[7,31,[-5,-3,-8,-4,-7]],[8,0,[2,3,5,7,1]],[8,1,[-7,3,5,7,1]],[8,2,[2,-6,5,7,1]],[8,3,[-7,-6,5,7,1]],[8,4,[2,3,-4,7,1]],[8,5,[-7,3,-4,7,1]],[8,6,[2,-6,-4,7,1]],[8,7,[-7,-6,-4,7,1]],[8,8,[2,3,5,-2,1]],[8,9,[-7,3,5,-2,1]],[8,10,[2,-6,5,-2,1]],[8,11,[-7,-6,5,-2,1]],[8,12,[2,3,-4,-2,1]],[8,13,[-7,3,-4,-2,1]],[8,14,[2,-6,-4,-2,1]],[8,15,[-7,-6,-4,-2,1]],[8,16,[2,3,5,7,-8]],[8,17,[-7,3,5,7,-8]],[8,18,[2,-6,5,7,-8]],[8,19,[-7,-6,5,7,-8]],[8,20,[2,3,-4,7,-8]],[8,21,[-7,3,-4,7,-8]],[8,22,[2,-6,-4,7,-8]],[8,23,[-7,-6,-4,7,-8]],[8,24,[2,3,5,-2,-8]],[8,25,[-7,3,5,-2,-8]],[8,26,[2,-6,5,-2,-8]],[8,27,[-7,-6,5,-2,-8]],[8,28,[2,3,-4,-2,-8]],[8,29,[-7,3,-4,-2,-8]],[8,30,[2,-6,-4,-2,-8]],[8,31,[-7,-6,-4,-2,-8]]]}
```

### Last D9 full-support independent FM

```json
{"stats":{"infeasible_row":144,"search_states":1132,"elimination_pairs":4213,"multi_class":115,"one_class":16},"layouts":[{"cols":[[3],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,0],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,0],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,2],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,3],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,3],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,4],[0,1],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,2],[1,4],[0,1],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1,0],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,0],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1,3],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,3],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,2],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"one_class","j":3,"shift":0},{"cols":[[3,4],[0,1],[1,4],[0,2],[4]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,0]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,1]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,2]],"strict":[10,4,0,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,4],[0,2],[4,3]],"strict":[10,4,0,1,16],"reason":"infeasible_row"},{"cols":[[3],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,0],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,1],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,2],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,0]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,1]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,2]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null},{"cols":[[3,4],[0,1],[1,2],[0,2],[4,3]],"strict":[10,4,4,1,16],"reason":"multi_class","assignment":null}],"classes":[[2,0,[5,3,8,4,7]],[2,1,[-4,3,8,4,7]],[2,2,[5,-6,8,4,7]],[2,3,[-4,-6,8,4,7]],[2,4,[5,3,-1,4,7]],[2,5,[-4,3,-1,4,7]],[2,6,[5,-6,-1,4,7]],[2,7,[-4,-6,-1,4,7]],[2,8,[5,3,8,-5,7]],[2,9,[-4,3,8,-5,7]],[2,10,[5,-6,8,-5,7]],[2,11,[-4,-6,8,-5,7]],[2,12,[5,3,-1,-5,7]],[2,13,[-4,3,-1,-5,7]],[2,14,[5,-6,-1,-5,7]],[2,15,[-4,-6,-1,-5,7]],[2,16,[5,3,8,4,-2]],[2,17,[-4,3,8,4,-2]],[2,18,[5,-6,8,4,-2]],[2,19,[-4,-6,8,4,-2]],[2,20,[5,3,-1,4,-2]],[2,21,[-4,3,-1,4,-2]],[2,22,[5,-6,-1,4,-2]],[2,23,[-4,-6,-1,4,-2]],[2,24,[5,3,8,-5,-2]],[2,25,[-4,3,8,-5,-2]],[2,26,[5,-6,8,-5,-2]],[2,27,[-4,-6,8,-5,-2]],[2,28,[5,3,-1,-5,-2]],[2,29,[-4,3,-1,-5,-2]],[2,30,[5,-6,-1,-5,-2]],[2,31,[-4,-6,-1,-5,-2]],[3,0,[3,0,3,6,6]],[3,1,[-6,0,3,6,6]],[3,2,[3,-9,3,6,6]],[3,3,[-6,-9,3,6,6]],[3,4,[3,0,-6,6,6]],[3,5,[-6,0,-6,6,6]],[3,6,[3,-9,-6,6,6]],[3,7,[-6,-9,-6,6,6]],[3,8,[3,0,3,-3,6]],[3,9,[-6,0,3,-3,6]],[3,10,[3,-9,3,-3,6]],[3,11,[-6,-9,3,-3,6]],[3,12,[3,0,-6,-3,6]],[3,13,[-6,0,-6,-3,6]],[3,14,[3,-9,-6,-3,6]],[3,15,[-6,-9,-6,-3,6]],[3,16,[3,0,3,6,-3]],[3,17,[-6,0,3,6,-3]],[3,18,[3,-9,3,6,-3]],[3,19,[-6,-9,3,6,-3]],[3,20,[3,0,-6,6,-3]],[3,21,[-6,0,-6,6,-3]],[3,22,[3,-9,-6,6,-3]],[3,23,[-6,-9,-6,6,-3]],[3,24,[3,0,3,-3,-3]],[3,25,[-6,0,3,-3,-3]],[3,26,[3,-9,3,-3,-3]],[3,27,[-6,-9,3,-3,-3]],[3,28,[3,0,-6,-3,-3]],[3,29,[-6,0,-6,-3,-3]],[3,30,[3,-9,-6,-3,-3]],[3,31,[-6,-9,-6,-3,-3]],[4,0,[1,6,7,8,5]],[4,1,[-8,6,7,8,5]],[4,2,[1,-3,7,8,5]],[4,3,[-8,-3,7,8,5]],[4,4,[1,6,-2,8,5]],[4,5,[-8,6,-2,8,5]],[4,6,[1,-3,-2,8,5]],[4,7,[-8,-3,-2,8,5]],[4,8,[1,6,7,-1,5]],[4,9,[-8,6,7,-1,5]],[4,10,[1,-3,7,-1,5]],[4,11,[-8,-3,7,-1,5]],[4,12,[1,6,-2,-1,5]],[4,13,[-8,6,-2,-1,5]],[4,14,[1,-3,-2,-1,5]],[4,15,[-8,-3,-2,-1,5]],[4,16,[1,6,7,8,-4]],[4,17,[-8,6,7,8,-4]],[4,18,[1,-3,7,8,-4]],[4,19,[-8,-3,7,8,-4]],[4,20,[1,6,-2,8,-4]],[4,21,[-8,6,-2,8,-4]],[4,22,[1,-3,-2,8,-4]],[4,23,[-8,-3,-2,8,-4]],[4,24,[1,6,7,-1,-4]],[4,25,[-8,6,7,-1,-4]],[4,26,[1,-3,7,-1,-4]],[4,27,[-8,-3,7,-1,-4]],[4,28,[1,6,-2,-1,-4]],[4,29,[-8,6,-2,-1,-4]],[4,30,[1,-3,-2,-1,-4]],[4,31,[-8,-3,-2,-1,-4]],[5,0,[8,3,2,1,4]],[5,1,[-1,3,2,1,4]],[5,2,[8,-6,2,1,4]],[5,3,[-1,-6,2,1,4]],[5,4,[8,3,-7,1,4]],[5,5,[-1,3,-7,1,4]],[5,6,[8,-6,-7,1,4]],[5,7,[-1,-6,-7,1,4]],[5,8,[8,3,2,-8,4]],[5,9,[-1,3,2,-8,4]],[5,10,[8,-6,2,-8,4]],[5,11,[-1,-6,2,-8,4]],[5,12,[8,3,-7,-8,4]],[5,13,[-1,3,-7,-8,4]],[5,14,[8,-6,-7,-8,4]],[5,15,[-1,-6,-7,-8,4]],[5,16,[8,3,2,1,-5]],[5,17,[-1,3,2,1,-5]],[5,18,[8,-6,2,1,-5]],[5,19,[-1,-6,2,1,-5]],[5,20,[8,3,-7,1,-5]],[5,21,[-1,3,-7,1,-5]],[5,22,[8,-6,-7,1,-5]],[5,23,[-1,-6,-7,1,-5]],[5,24,[8,3,2,-8,-5]],[5,25,[-1,3,2,-8,-5]],[5,26,[8,-6,2,-8,-5]],[5,27,[-1,-6,2,-8,-5]],[5,28,[8,3,-7,-8,-5]],[5,29,[-1,3,-7,-8,-5]],[5,30,[8,-6,-7,-8,-5]],[5,31,[-1,-6,-7,-8,-5]],[6,0,[6,0,6,3,3]],[6,1,[-3,0,6,3,3]],[6,2,[6,-9,6,3,3]],[6,3,[-3,-9,6,3,3]],[6,4,[6,0,-3,3,3]],[6,5,[-3,0,-3,3,3]],[6,6,[6,-9,-3,3,3]],[6,7,[-3,-9,-3,3,3]],[6,8,[6,0,6,-6,3]],[6,9,[-3,0,6,-6,3]],[6,10,[6,-9,6,-6,3]],[6,11,[-3,-9,6,-6,3]],[6,12,[6,0,-3,-6,3]],[6,13,[-3,0,-3,-6,3]],[6,14,[6,-9,-3,-6,3]],[6,15,[-3,-9,-3,-6,3]],[6,16,[6,0,6,3,-6]],[6,17,[-3,0,6,3,-6]],[6,18,[6,-9,6,3,-6]],[6,19,[-3,-9,6,3,-6]],[6,20,[6,0,-3,3,-6]],[6,21,[-3,0,-3,3,-6]],[6,22,[6,-9,-3,3,-6]],[6,23,[-3,-9,-3,3,-6]],[6,24,[6,0,6,-6,-6]],[6,25,[-3,0,6,-6,-6]],[6,26,[6,-9,6,-6,-6]],[6,27,[-3,-9,6,-6,-6]],[6,28,[6,0,-3,-6,-6]],[6,29,[-3,0,-3,-6,-6]],[6,30,[6,-9,-3,-6,-6]],[6,31,[-3,-9,-3,-6,-6]],[7,0,[4,6,1,5,2]],[7,1,[-5,6,1,5,2]],[7,2,[4,-3,1,5,2]],[7,3,[-5,-3,1,5,2]],[7,4,[4,6,-8,5,2]],[7,5,[-5,6,-8,5,2]],[7,6,[4,-3,-8,5,2]],[7,7,[-5,-3,-8,5,2]],[7,8,[4,6,1,-4,2]],[7,9,[-5,6,1,-4,2]],[7,10,[4,-3,1,-4,2]],[7,11,[-5,-3,1,-4,2]],[7,12,[4,6,-8,-4,2]],[7,13,[-5,6,-8,-4,2]],[7,14,[4,-3,-8,-4,2]],[7,15,[-5,-3,-8,-4,2]],[7,16,[4,6,1,5,-7]],[7,17,[-5,6,1,5,-7]],[7,18,[4,-3,1,5,-7]],[7,19,[-5,-3,1,5,-7]],[7,20,[4,6,-8,5,-7]],[7,21,[-5,6,-8,5,-7]],[7,22,[4,-3,-8,5,-7]],[7,23,[-5,-3,-8,5,-7]],[7,24,[4,6,1,-4,-7]],[7,25,[-5,6,1,-4,-7]],[7,26,[4,-3,1,-4,-7]],[7,27,[-5,-3,1,-4,-7]],[7,28,[4,6,-8,-4,-7]],[7,29,[-5,6,-8,-4,-7]],[7,30,[4,-3,-8,-4,-7]],[7,31,[-5,-3,-8,-4,-7]],[8,0,[2,3,5,7,1]],[8,1,[-7,3,5,7,1]],[8,2,[2,-6,5,7,1]],[8,3,[-7,-6,5,7,1]],[8,4,[2,3,-4,7,1]],[8,5,[-7,3,-4,7,1]],[8,6,[2,-6,-4,7,1]],[8,7,[-7,-6,-4,7,1]],[8,8,[2,3,5,-2,1]],[8,9,[-7,3,5,-2,1]],[8,10,[2,-6,5,-2,1]],[8,11,[-7,-6,5,-2,1]],[8,12,[2,3,-4,-2,1]],[8,13,[-7,3,-4,-2,1]],[8,14,[2,-6,-4,-2,1]],[8,15,[-7,-6,-4,-2,1]],[8,16,[2,3,5,7,-8]],[8,17,[-7,3,5,7,-8]],[8,18,[2,-6,5,7,-8]],[8,19,[-7,-6,5,7,-8]],[8,20,[2,3,-4,7,-8]],[8,21,[-7,3,-4,7,-8]],[8,22,[2,-6,-4,7,-8]],[8,23,[-7,-6,-4,7,-8]],[8,24,[2,3,5,-2,-8]],[8,25,[-7,3,5,-2,-8]],[8,26,[2,-6,5,-2,-8]],[8,27,[-7,-6,5,-2,-8]],[8,28,[2,3,-4,-2,-8]],[8,29,[-7,3,-4,-2,-8]],[8,30,[2,-6,-4,-2,-8]],[8,31,[-7,-6,-4,-2,-8]]]}
```

### D11 graph primary and independent

```json
{"primary":{"D":11,"sp":[3,4,5,7],"marked":5,"stats":{"canonical_shapes":44866,"hall_topology_reject":37860,"nonstrict_affine_impossible":4019,"marked_leaf_impossible":1810,"below_shape_bounds":37,"continuous_reject":18,"exact_rows_processed":19},"survivors":[]},"replay":{"D":11,"sp":[3,4,5,7],"marked":5,"stats":{"canonical_shapes":44866,"hall_topology_reject":37860,"nonstrict_affine_impossible":4019,"marked_leaf_impossible":1810,"below_shape_bounds":37,"continuous_reject":18,"exact_rows_processed":19},"survivors":[]}}
```

## Appendix B: exact source and hashes

### `common.py` SHA-256 `5b47045e1b2a88df03fe7ab0e166618f7f3628f71477618331aa0a19de978b2c`

```python
import itertools,math
from fractions import Fraction as F
def comp(n):
 # p[j] parent of child j; root = -1
 yield tuple([-1]+list(range(n-1))),1
 # rooted Y: trunk length r, arms x,y
 for r in range(1,n-1):
  for x in range(1,n-r):
   y=n-r-x
   p=[-1]+list(range(r-1))+[r-1]+list(range(r,r+x-1))+[r-1]+list(range(r+x,n-1));assert len(p)==n
   yield tuple(p),2
 # cyclic shapes
 for c in range(2,n+1):
  base=[(i+1)%c for i in range(c)];z=n-c
  if not z:yield tuple(base),1;continue
  yield tuple(base+[0]+list(range(c,n-1))),1
  for x in range(1,z):
   y=z-x
   for j in range(c):
    p=base+[0]+list(range(c,c+x-1))+[j]+list(range(c+x,n-1));assert len(p)==n
    yield tuple(p),2
  for r in range(1,z-1):
   for x in range(1,z-r):
    y=z-r-x
    p=base+[0]+list(range(c,c+r-1))+[c+r-1]+list(range(c+r,c+r+x-1))+[c+r-1]+list(range(c+r+x,n-1));assert len(p)==n
    yield tuple(p),2

def graphs(n):
 for p,b in comp(n):yield p
 for n1 in range(1,n):
  for p1,b1 in comp(n1):
   if b1!=1:continue
   for p2,b2 in comp(n-n1):
    if b2!=1:continue
    yield p1+tuple(x+n1 if x>=0 else -1 for x in p2)

def shapes(n):
 yield tuple([-1]+list(range(n-1)))
 for i in range(1,n):yield tuple([-1]+list(range(i-1))+[-1]+list(range(i,n-1)))
 for r in range(1,n-1):
  for u in range(1,n-r):yield tuple([-1]+list(range(r-1))+[r-1]+list(range(r,r+u-1))+[r-1]+list(range(r+u,n-1)))

def canon(p,h=None):
 ch=[[] for _ in p]
 for i,j in enumerate(p):
  if j>=0:ch[j].append(i)
 seen=set();cyc=[]
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in cur and j not in seen:cur.append(j);j=p[j]
  if j in cur:cyc.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 cset={j for c in cyc for j in c}
 def tree(i):return ('' if h is None else h[i])+'('+''.join(sorted(tree(j) for j in ch[i] if j not in cset))+')'
 out=['R'+tree(i) for i,j in enumerate(p) if j<0]
 for c in cyc:
  z=tuple(tree(i) for i in c);out.append('C'+min(''.join(z[j:]+z[:j]) for j in range(len(z))))
 return tuple(sorted(out))

def cycles(p):
 C=[];seen=set()
 for i in range(len(p)):
  cur=[];j=i
  while j>=0 and j not in seen and j not in cur:cur.append(j);j=p[j]
  if j in cur:C.append(tuple(cur[cur.index(j):]))
  seen.update(cur)
 return C

def box(D,A,x,h):
 n=len(h);m=[[F(A[i][j]) for j in range(n)]+[F(i==j) for j in range(n)] for i in range(n)]
 for i in range(n):
  k=next(j for j in range(i,n) if m[j][i]);m[i],m[k]=m[k],m[i];p=m[i][i];m[i]=[v/p for v in m[i]]
  for j in range(n):
   if i!=j:
    q=m[j][i];m[j]=[a-q*b for a,b in zip(m[j],m[i])]
 inv=[row[n:] for row in m];lo=[];hi=[]
 for i in range(n):
  a=sum(min(0,inv[i][j]*x[j]*D) for j in range(n));b=sum(max(0,inv[i][j]*x[j]*D) for j in range(n));lo.append(math.ceil(a));hi.append(math.floor(b))
 for j in range(D):
  ranges=[range(lo[i]+((-j*h[i]-lo[i])%D),hi[i]+1,D) for i in range(n)];count=0
  for lam in itertools.product(*ranges):
   if all(0<=sum(A[i][k]*lam[k] for k in range(n))<=D*x[i] for i in range(n)):
    count+=1
    if j not in (0,1) or count>1:return False,j,lam
  if count!=1 and j in (0,1):raise AssertionError((D,j,count))
 return True,None,None

```

### `nonstrict_cert.py` SHA-256 `508149467d1f538da6486574a2cf26cbfc45522778b5698a24eeae8c1677b676`

```python
import json,itertools,math,functools
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');A=json.loads((p/'hall_results.json').read_text());out=[]
for z in A:
 if not z['miss']:continue
 D=z['D'];sp=z['sp'];h=tuple(sp)+(1,)*(D-4-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0);cert=[];miss=[]
 for s,_ in z['miss']:
  allowed=[t for t in T if (s&t).bit_count()!=1];I=[i for i in range(n) if s>>i&1];cands=[]
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=[g[i]-(D if m>>i&1 else 0) for i in range(n)];pos=[i for i in range(n) if lam[i]>q[i]];neg=[i for i in range(n) if lam[i]<0]
    U=len(pos)==1 and pos[0] in I;L=len(neg)==1 and neg[0] in I
    if not U and not L:continue
    order=sorted(range(n),key=lambda i:F(lam[i],q[i]))
    def bounds(t):
     base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
     def opt(order):
      z=F(base);r=rem
      for i in order:
       w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
       if not r:return z
     return opt(order),opt(order[::-1])
    B0=[bounds(t) for t in allowed if t]
    if not all(0<=l and u<=D for l,u in B0):continue
    l,u=bounds(0)
    if U and l>=0 and u>D:
     i=pos[0];de=[lam[k]-q[k] for k in range(n)];cands.append(dict(j=j,lam=lam,side='upper',marked=i,intercept=str(F(D,de[i])),slopes=[str(F(-de[k],de[i])) for k in range(n)],allowed=len(allowed)))
    if L and l<0 and u<=D:
     i=neg[0];cands.append(dict(j=j,lam=lam,side='lower',marked=i,intercept=str(F(D,-lam[i])),slopes=[str(F(lam[k],-lam[i])) for k in range(n)],allowed=len(allowed)))
  if cands:cert.append((s,cands))
  else:miss.append((s,[h[i] for i in I]))
 r=dict(D=D,sp=sp,groups=z['groups'],certificates=cert,miss=miss);out.append(r);print(D,sp,'cert',[(mask,len(C)) for mask,C in cert],'miss',miss,flush=True)
(p/'nonstrict_cert_results.json').write_text(json.dumps(out,indent=2))

```

### `nonstrict_path.py` SHA-256 `b18e27cc81798b1f689dfa668ac3515758f11331092216ec4895a023938b274c`

```python
import math,itertools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-six-slack-residual');from path_nonstrict_fast import solve
p=Path('math-radio-six-slack-residual');A=json.loads((p/'nonstrict_cert_results.json').read_text());out=[]
for z in A:
 D,sp=z['D'],z['sp'];h=list(sp)+[1]*(D-4-len(sp));B=max(h);q=D-B
 dup=B*2<=2*D and h.count(B)==2 and B<=2*q and all(k<=q for k in h if k!=B)
 if dup:out.append(dict(D=D,sp=sp,duplicate_match=True));continue
 cases=[]
 for mask,cs in z['certificates']:
  best=None;cert=None
  for C in cs:
   i=h[C['marked']];S={k:F(v) for k,v in zip(h,C['slopes']) if k!=i};S[i]=F(C['slopes'][next(j for j,k in enumerate(h) if k==i and j!=C['marked'])]) if h.count(i)>1 else F(1)
   if any(v<=0 for k,v in S.items() if k!=i or h.count(i)>1):continue
   # Inverse strong parent safety for a child H whose parent is now the marked nonstrict row i.
   weak={i}
   for H in set(h):
    if H==1 or math.gcd(H,D)>1 or H==i:continue
    g=(-i*pow(H,-1,D))%D
    if g*S[H]<1:weak.add(H)
   M={i:(F(C['intercept']),S)};r=solve(D,sp,M,weak)
   if r.get('ratio',0)>(best or {}).get('ratio',0):best=r;cert=C
   if r.get('passed'):break
  cases.append(dict(mask=mask,result=best,certificate=cert))
 row=dict(D=D,sp=sp,cases=cases,uncertified=z['miss']);out.append(row);print(D,sp,[(x['mask'],(x['result'] or {}).get('ratio')) for x in cases],z['miss'],flush=True)
(p/'nonstrict_path_results.json').write_text(json.dumps(out,indent=2))

```

### `path_nonstrict_fast.py` SHA-256 `82f4bd743d4e1fe07adeaa6d91cb55742a7a1fa7823f91710f58f1a1b9a5b727`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None,force_weak=()):
 h=list(sp)+[1]*(D-4-len(sp));V0=sorted(set(h));strong={1};d=D-6;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 strong-=set(force_weak)-{1}
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=None;ct=0
 for first in V:
  fi=V.index(first)
  @functools.lru_cache(None)
  def cyc(rem,last):
   if sum(rem)==1:return F(1) if last==first and rem[fi] else None
   j=V.index(last);q=rem[:j]+(rem[j]-1,)+rem[j+1:];z=[]
   for k,v in enumerate(V):
    if q[k] and (v,last) in S:
     x=cyc(q,v)
     if x is not None:z.append(x*S[v,last])
   return min(z) if z else None
  for rem in itertools.product(*(range(x+1) for x in cnt)):
   if not rem[fi] or sum(rem)<2 or sum(rem)%2:continue
   for j,last in enumerate(V):
    if not rem[j] or (last,first) not in S:continue
    x=cyc(rem,last)
    if x is None:continue
    z=x*S[last,first];ct+=1
    if z<1:return {'reason':'even-cycle','slope':str(z),'strong':sorted(strong)}
    mc=z if mc is None else min(mc,z)
 if mc is None:mc=F(1)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `nonstrict_highpair_cover.py` SHA-256 `1ba7c68cf5c251c0cb130a9d4e3b6d78481ce74d17b283fa7505c9dfa71614c6`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from pathlib import Path
sys.path.insert(0,'math-radio-six-slack-residual');from path_nonstrict_highpair import solve
p=Path('math-radio-six-slack-residual');A=json.loads((p/'nonstrict_path_results.json').read_text());out=[]
for z in A:
 if z.get('duplicate_match'):continue
 masks=[q[0] for q in z['uncertified']]+[q['mask'] for q in z['cases'] if not (q['result'] or {}).get('passed')]
 if not masks:continue
 D,sp=z['D'],z['sp'];h=tuple(sp)+(1,)*(D-4-len(sp));n=len(h);q=tuple(D-k for k in h);T=[]
 def collect(i,w,t):
  T.append(t)
  for k in range(i,n):
   if w+q[k]<D:collect(k+1,w+q[k],t|(1<<k))
 collect(0,0,0)
 @functools.lru_cache(None)
 def bounds(lam,t):
  order=sorted(range(n),key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in range(n) if t>>i&1);rem=D-sum(q[i] for i in range(n) if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
  return opt(order),opt(order[::-1])
 @functools.lru_cache(None)
 def marked(i,inter,slopes):
  H=h[i];S={k:v for k,v in zip(h,slopes) if k!=H};S[H]=next((slopes[j] for j,k in enumerate(h) if k==H and j!=i),F(1))
  if any(v<=0 for k,v in S.items() if k!=H or h.count(H)>1):return None
  weak={H}
  for k in set(h):
   if k==1 or math.gcd(k,D)>1 or k==H:continue
   if ((-H*pow(k,-1,D))%D)*S[k]<1:weak.add(k)
  return solve(D,sp,{H:(inter,S)},weak)
 for mask in masks:
  I=[i for i in range(n) if mask>>i&1];alone=[t for t in T if t and not t&mask];shared=[t for t in T if (t&mask).bit_count()>=2];good=[];bad=[]
  for j in range(2,D):
   g=[(-j*k)%D for k in h]
   for m in range(1<<len(sp)):
    lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
    if not all(0<=bounds(lam,t)[0] and bounds(lam,t)[1]<=D for t in alone):continue
    lo,hi=bounds(lam,0);cases=[];valid=True
    for side in ('lower','upper'):
     if side=='lower' and lo>=0 or side=='upper' and hi<=D:continue
     a=tuple(-x for x in lam) if side=='lower' else tuple(x-y for x,y in zip(lam,q));pos=[i for i in range(n) if a[i]>0]
     if len(pos)!=1 or pos[0] not in I:valid=False;break
     i=pos[0];inter=F(D,a[i]);slope=tuple(F(-x,a[i]) for x in a);r=marked(i,inter,slope)
     if not r or not r.get('passed'):valid=False;bad.append((j,m,side,i,None if not r else r.get('ratio')));break
     cases.append(dict(side=side,marked=i,intercept=str(inter),slopes=list(map(str,slope)),result=r))
    if valid and cases:
     U={str(t):list(map(str,bounds(lam,t))) for t in shared};good.append(dict(j=j,lam=lam,cases=cases,shared_ranges=U))
  r=dict(D=D,sp=sp,mask=mask,good=good,bad_count=len(bad),bad_sample=bad[:8],shared=shared);out.append(r);print(D,sp,mask,'good',len(good),'bad',len(bad),'shared',shared,flush=True)
(p/'nonstrict_highpair_candidates.json').write_text(json.dumps(out,indent=2))

```

### `path_nonstrict_highpair.py` SHA-256 `949d0d8acc7b68b07c5b29d022593e545eac3d9c45d9f8877e2e77b012e2ab7e`

```python
import itertools,math,functools,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');A=json.loads((p/'hall_results.json').read_text());out=[]

def solve(D,sp,marks=None,force_weak=()):
 h=list(sp)+[1]*(D-4-len(sp));V0=sorted(set(h));strong={1};d=D-6;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 for H in V0:
  if math.gcd(H,D)>1:continue
  oth=h[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()):strong.add(H)
 strong-=set(force_weak)-{1}
 def base(i,k):return F((-k*pow(i,-1,D))%D) if i in strong else F(D-k,i)
 marks=marks or {};roles=[(i,0) for i in h]
 for i in marks:roles.remove((i,0));roles.append((i,1))
 V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);O=roles.count((1,0));special=[v for v in roles if v[0]!=1]
 def affine(v,k):
  i,t=v
  if t:return marks[i][0],marks[i][1][k]
  return F(D,1 if i in strong else i),base(i,k)
 S={(i,k):affine(i,k[0])[1] for i in V for k in V if i!=k or cnt[V.index(i)]>1};C={(i,k):sum(affine(i,k[0])) for i,k in S};L={v:F(D,math.gcd(D,v[0])) for v in V}
 if min(S.values())<=0:return {'reason':'nonpositive-slope','strong':sorted(strong)}
 mc=None;ct=0;bad=set()
 for m in range(1,len(special)+1):
  for q in set(itertools.permutations(special,m)):
   for bits in itertools.product((0,1),repeat=m):
    seq=tuple(v for k,b in zip(q,bits) for v in ((k,(1,0)) if b else (k,)));r=sum(bits)
    if len(seq)<2 or r>O:continue
    z=math.prod(S[i,k] for i,k in zip(seq,seq[1:]+seq[:1]));ct+=1
    if len(seq)%2 and 0<r<O:z*=D-1
    elif len(seq)%2:continue
    if z<1:
     if len(seq)!=2:return {'reason':'long-even-cycle','slope':str(z),'strong':sorted(strong)}
     bad.add(tuple(sorted(seq)))
    else:mc=z if mc is None else min(mc,z)
 if any(all(roles.count(v)>=list(a+b).count(v) for v in a+b) for a,b in itertools.combinations_with_replacement(sorted(bad),2)):return {'reason':'disjoint-bad-pairs','strong':sorted(strong)}
 if mc is None:mc=F(1)
 primes=[p for p in range(2,D+1) if D%p==0 and all(p%j for j in range(2,int(p**.5)+1))]
 def pe(p):
  q=p
  while D%(q*p)==0:q*=p
  return q
 blocks=2+min(sum(k%pe(p)==0 for k in h) for p in primes)
 def sub(rem,i):return rem[:i]+(rem[i]-1,)+rem[i+1:]
 @functools.lru_cache(None)
 def path(rem,last,b):
  if not any(rem):return L[last] if last is not None else F(1)
  if b==0:return None
  z=[]
  for i,v in enumerate(V):
   if not rem[i]:continue
   q=sub(rem,i);p=path(q,v,b);z.append(p*(C[last,v] if last is not None else 1))
   if last is not None and b>1:z.append(L[last]*path(q,v,b-1))
  return min(z)
 weak=[v for v in special if v[0] not in strong];cycle_options={}
 for m in range(2,len(weak)+1):
  for cyc in set(itertools.permutations(weak,m)):
   if m==2 and tuple(sorted(cyc)) in bad:continue
   use=tuple(cyc.count(v) for v in V);z=math.prod(C[i,k] for i,k in zip(cyc,cyc[1:]+cyc[:1]))+(-1)**(m-1)
   old=cycle_options.get(use);cycle_options[use]=z if old is None else min(z,old)
 @functools.lru_cache(None)
 def mixed(rem,b):
  if not any(rem):return F(1)
  if b==0:return None
  vals=[path(rem,None,b)]
  if b>1:
   for use,z in cycle_options.items():
    if all(x>=y for x,y in zip(rem,use)):
     q=tuple(x-y for x,y in zip(rem,use));r=mixed(q,b-1)
     if r is not None:vals.append(z*r)
  else:
   if rem in cycle_options:vals.append(cycle_options[rem])
  return min(vals)
 z=path(cnt,None,blocks);v=mixed(cnt,blocks);P=[]
 for i,k in sorted(bad):
  rem=list(cnt);rem[V.index(i)]-=1;rem[V.index(k)]-=1
  a=3*mixed(tuple(rem),blocks);P.append((i,k,str(a)));v=min(v,a)
 return {'strong':sorted(strong),'blocks':blocks,'even_cycles':ct,'min_even_slope':str(mc),'path':str(z),'mixed_min':str(v),'bad_pair_bounds':P,'reference':ref,'ratio':float(v/ref),'passed':v>ref}


```

### `nonstrict_highpair_cover_replay.py` SHA-256 `3a200279f385a2be37d97ca5e9e15972d3a8c54c7df93df6df685975a3aa157e`

```python
import itertools,math,json,collections
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');A=json.loads((p/'nonstrict_highpair_candidates.json').read_text());out=[]
def linear(M,b):
 N=len(M);R=[list(map(F,row))+[F(v)] for row,v in zip(M,b)]
 for k in range(N):
  z=next((j for j in range(k,N) if R[j][k]),None)
  if z is None:return None
  R[k],R[z]=R[z],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(N):
   if j!=k and R[j][k]:
    v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)
def max_slack(D,h,t,classes,sides):
 G=collections.Counter((D-h[i],bool(t>>i&1),tuple(c['lam'][i] for c in classes)) for i in range(len(h)));V=list(G);g=len(V);N=g+1
 eq=tuple(k[0] for k in V)+(0,);constraints=[]
 for i,k in enumerate(V):
  v=[0]*N;v[i]=-1;constraints.append((tuple(v),-G[k] if k[1] else 0))
  if not k[1]:v[i]=1;constraints.append((tuple(v),G[k]))
 v=[0]*N;v[-1]=-1;constraints.append((tuple(v),0))
 for j,s in enumerate(sides):
  v=tuple(k[2][j] if s=='lower' else -k[2][j] for k in V)+(1,);constraints.append((v,0 if s=='lower' else -D))
 best=None;ct=0
 for I in itertools.combinations(constraints,g):
  x=linear((eq,*[a for a,b in I]),(D,*[b for a,b in I]));
  if x is None:continue
  if all(sum(a*b for a,b in zip(v,x))<=rhs for v,rhs in constraints):
   best=x[-1] if best is None else max(best,x[-1]);ct+=1
 return best,ct
for z in A:
 if not z['good'] or len(z['shared'])!=1:continue
 D,sp=z['D'],z['sp'];h=tuple(sp)+(1,)*(D-4-len(sp));t=z['shared'][0];C=z['good'];proof=None
 for m in range(1,len(C)+1):
  if proof:break
  for ix in itertools.combinations(range(len(C)),m):
   cc=[C[i] for i in ix];opts=[]
   for c in cc:
    l,u=map(F,c['shared_ranges'][str(t)]);opts.append([s for s,b in [('lower',l<0),('upper',u>D)] if b])
   rr=[];ok=True
   for sides in itertools.product(*opts):
    best,ct=max_slack(D,h,t,cc,sides);rr.append((sides,str(best),ct))
    if best is not None and best>0:ok=False;break
   if ok:proof=dict(classes=ix,regions=rr);break
 r=dict(D=D,sp=sp,mask=z['mask'],proof=proof);out.append(r);print(r,flush=True)
(p/'nonstrict_highpair_cover_results.json').write_text(json.dumps(out,indent=2))

```

### `nonstrict_paid_replay.py` SHA-256 `9dc2b3f92fbb5daae038eb463dfd3266108d9e6a7f541d09d833bc2ba3f80cef`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');A=json.loads((p/'nonstrict_path_results.json').read_text());B=json.loads((p/'nonstrict_highpair_cover_results.json').read_text());C={(x['D'],tuple(x['sp']),x['mask']):x for x in json.loads((p/'nonstrict_highpair_candidates.json').read_text())};out=[];stats=collections.Counter()

def bounds(D,h,lam,t):
 G=collections.Counter((D-h[i],lam[i],bool(t>>i&1)) for i in range(len(h)));V=list(G);lo=[G[g] if g[2] else 0 for g in V];hi=[None if g[2] else G[g] for g in V];z=[]
 for free in range(len(V)):
  other=[i for i in range(len(V)) if i!=free]
  for x in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in other]):
   rem=D-sum(V[i][0]*v for i,v in zip(other,x));w=F(rem,V[free][0])
   if w<lo[free] or hi[free] is not None and w>hi[free]:continue
   z.append(sum(V[i][1]*v for i,v in zip(other,x))+V[free][1]*w);stats['row_vertices']+=1
 assert z;stats['row_patterns']+=1;return min(z),max(z)

def fm_shared(D,h,t,classes,sides):
 G=collections.Counter((D-h[i],bool(t>>i&1),tuple(c['lam'][i] for c in classes)) for i in range(len(h)));V=list(G);R=[];g=len(V)
 def add(a,b,z=False):R.append((tuple(map(F,a)),F(b),z))
 add([x[0] for x in V],D);add([-x[0] for x in V],-D)
 for k,v in enumerate(V):
  a=[0]*g;a[k]=-1;add(a,-G[v] if v[1] else 0)
  if not v[1]:a[k]=1;add(a,G[v])
 for j,s in enumerate(sides):add([v[2][j] if s=='lower' else -v[2][j] for v in V],0 if s=='lower' else -D,True)
 def reduce(R):
  M={}
  for a,b,t in R:
   if not any(a):
    if b<0 or b==0 and t:return None
    continue
   k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
   if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
  return [(a,b,t) for a,(b,t) in M.items()]
 R=reduce(R)
 while R is not None and R:
  g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];stats['fm_pairs']+=len(P)*len(N)
  for a,b,t in P:
   for c,d,u in N:
    x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
  R=reduce(Z)
 return R is not None

def paid(D,sp,c,r):
 h=list(sp)+[1]*(D-4-len(sp));i=c['marked'];H=h[i];a=F(c['intercept']);slopes=list(map(F,c['slopes']));S={k:v for k,v in zip(h,slopes) if k!=H};S[H]=next((slopes[j] for j,k in enumerate(h) if k==H and j!=i),F(1));strong=set(r['strong']);assert H not in strong or H==1
 for k in strong-{1}:assert ((-H*pow(k,-1,D))%D)*S[k]>=1
 roles=[(k,0) for k in h];roles.remove((H,0));roles.append((H,1));V=sorted(set(roles));cnt=tuple(roles.count(v) for v in V);n=len(V);blocks=r['blocks']
 def aff(i,k):
  v,m=V[i];K=V[k][0]
  if m:return a,S[K]
  return F(D,1 if v in strong else v),F((-K*pow(v,-1,D))%D) if v in strong else F(D-K,v)
 C={(i,k):sum(aff(i,k)) for i in range(n) for k in range(n) if i!=k or cnt[i]>1};G={(i,k):aff(i,k)[1] for i,k in C};L=[F(D,math.gcd(D,v[0])) for v in V];bad={tuple(sorted((V.index(tuple(i)),V.index(tuple(k))))) for i,k,_ in r.get('bad_pair_bounds',[])}
 def sub(q,i):return q[:i]+(q[i]-1,)+q[i+1:]
 @functools.lru_cache(None)
 def chain(q,last):
  if sum(q)==1:return F(1)
  z=sub(q,last);return min(chain(z,i)*C[i,last] for i in range(n) if z[i])
 @functools.lru_cache(None)
 def one(q):return min(chain(q,i)*L[i] for i in range(n) if q[i]) if any(q) else F(1)
 @functools.lru_cache(None)
 def split(q,b):
  if b==1 or not any(q):return one(q)
  return min(one(t)*split(tuple(x-y for x,y in zip(q,t)),b-1) for t in itertools.product(*(range(v+1) for v in q)))
 z=split(cnt,blocks);assert z==F(r['path']);seen=set()
 for first in range(n):
  @functools.lru_cache(None)
  def cyc(q,last):
   if sum(q)==1:return F(1) if q[first] and last==first else None
   t=sub(q,last);v=[w*G[i,last] for i in range(n) if t[i] and (w:=cyc(t,i)) is not None];return min(v) if v else None
  for q in itertools.product(*(range(v+1) for v in cnt)):
   if not q[first] or sum(q)<2 or sum(q)%2:continue
   for last in range(n):
    if not q[last] or (last,first) not in G:continue
    w=cyc(q,last)
    if w is None:continue
    w*=G[last,first];stats['cycle_states']+=1
    if w<1:assert sum(q)==2 and tuple(sorted((first,last))) in bad;seen.add(tuple(sorted((first,last))))
 assert seen==bad
 weak=[V.index(v) for v in roles if v[0]!=1 and v[0] not in strong];opts={}
 for m in range(2,len(weak)+1):
  for q in set(itertools.permutations(weak,m)):
   if m==2 and tuple(sorted(q)) in bad:continue
   use=tuple(q.count(i) for i in range(n));w=math.prod(C[i,k] for i,k in zip(q,q[1:]+q[:1]))+(-1)**(m-1);opts[use]=min(opts.get(use,w),w)
 @functools.lru_cache(None)
 def mix(q,b):
  if not any(q):return F(1)
  if b==0:return None
  z=[split(q,b)]
  for use,v in opts.items():
   if all(x>=y for x,y in zip(q,use)):
    t=mix(tuple(x-y for x,y in zip(q,use)),b-1)
    if t is not None:z.append(v*t)
  return min(z)
 v=mix(cnt,blocks)
 for i,k,x in r.get('bad_pair_bounds',[]):
  Q=sub(sub(cnt,V.index(tuple(i))),V.index(tuple(k)));w=3*mix(Q,blocks);assert w==F(x);v=min(v,w)
 assert v==F(r['mixed_min']) and v>r['reference'];stats['paid_cases']+=1
 return str(v)

def rows(D,sp):
 h=tuple(sp)+(1,)*(D-4-len(sp));T=[t for t in range(1<<len(h)) if sum(D-h[i] for i in range(len(h)) if t>>i&1)<D];return h,T
for x in A:
 if x.get('duplicate_match'):continue
 D,sp=x['D'],x['sp'];h,T=rows(D,sp)
 for z in x['cases']:
  if not (z['result'] or {}).get('passed'):continue
  c=z['certificate'];lam=c['lam'];mask=z['mask'];assert all((v+c['j']*k)%D==0 for v,k in zip(lam,h));allowed=[t for t in T if (t&mask).bit_count()!=1];assert len(allowed)==c['allowed']
  for t in allowed:
   l,u=bounds(D,h,lam,t)
   if t:assert 0<=l and u<=D
   elif c['side']=='upper':assert l>=0 and u>D
   else:assert l<0 and u<=D
  a=[-v for v in lam] if c['side']=='lower' else [v-(D-k) for v,k in zip(lam,h)];i=c['marked'];assert [j for j,v in enumerate(a) if v>0]==[i];assert F(D,a[i])==F(c['intercept']) and tuple(F(-v,a[i]) for v in a)==tuple(map(F,c['slopes']));v=paid(D,sp,c,z['result']);out.append(dict(D=D,sp=sp,mask=mask,kind='direct',minimum=v))
for x in B:
 if not x['proof']:continue
 D,sp,mask=x['D'],x['sp'],x['mask'];h,T=rows(D,sp);z=C[D,tuple(sp),mask];cc=[z['good'][i] for i in x['proof']['classes']];shared=z['shared'];assert len(shared)==1;t=shared[0];opts=[]
 for c in cc:
  lam=c['lam'];assert all((v+c['j']*k)%D==0 for v,k in zip(lam,h))
  for row in T:
   if row and not row&mask:l,u=bounds(D,h,lam,row);assert 0<=l and u<=D
  l,u=bounds(D,h,lam,t);assert list(map(str,(l,u)))==c['shared_ranges'][str(t)];opts.append([s for s,b in [('lower',l<0),('upper',u>D)] if b]);l,u=bounds(D,h,lam,0);expect={s for s,b in [('lower',l<0),('upper',u>D)] if b};assert expect=={z['side'] for z in c['cases']}
  for case in c['cases']:
   a=[-v for v in lam] if case['side']=='lower' else [v-(D-k) for v,k in zip(lam,h)];i=case['marked'];assert [j for j,v in enumerate(a) if v>0]==[i];assert F(D,a[i])==F(case['intercept']) and tuple(F(-v,a[i]) for v in a)==tuple(map(F,case['slopes']));paid(D,sp,case,case['result'])
 for sides in itertools.product(*opts):assert not fm_shared(D,h,t,cc,sides);stats['shared_patterns']+=1
 out.append(dict(D=D,sp=sp,mask=mask,kind='conditional_cover',classes=len(cc)))
print(json.dumps(dict(stats=dict(stats),cases=out),indent=2))

```

### `structural_replay.py` SHA-256 `1c8e3437ea827b30ee22689f16024637313b5373d86af78dd557729014ddee82`

```python
import itertools,collections,json
from fractions import Fraction as F
out=[]
for D,sp in [(9,[2,6,8]),(10,[2,6,9])]:
 h=sp+[1]*(D-4-len(sp));q=[D-v for v in h];n=len(h);B=2
 l1=[5,-3,2,7,7] if D==9 else [6,-2,2,8,8,8];l2=[3,0,3,6,6] if D==9 else [4,2,3,7,7,7]
 assert all((a+2*k)%D==0 and (b+3*k)%D==0 and b-a<=Q for a,b,k,Q in zip(l1,l2,h,q))
 def vertices(lam,T,present):
  G=collections.Counter((q[i],lam[i],i in T) for i in present);V=list(G);lo=[G[v] if v[2] else 0 for v in V];hi=[None if v[2] else G[v] for v in V];z=[]
  for free in range(len(V)):
   I=[i for i in range(len(V)) if i!=free]
   for x in itertools.product(*[(lo[i],) if hi[i] is None else (lo[i],hi[i]) for i in I]):
    rem=D-sum(V[i][0]*v for i,v in zip(I,x));w=F(rem,V[free][0])
    if w<lo[free] or hi[free] is not None and w>hi[free]:continue
    z.append(sum(V[i][1]*v for i,v in zip(I,x))+V[free][1]*w)
  assert z;return min(z),max(z),len(z)
 rows=[]
 for T in [set(),*[{i} for i in range(3,n)],{0,2},{1,2}]:
  P=set(range(n)) if B in T else set(range(n))-{B};a,b,c=vertices(l1,T,P);x,y,z=vertices(l2,T,P)
  if T=={1,2}:assert b<=D and x>=0
  else:assert a>=0 and b<=D and x>=0 and y<=D
  rows.append({'T':sorted(T),'present':sorted(P),'class1':[str(a),str(b)],'class2':[str(x),str(y)],'vertices':c+z})
 out.append({'D':D,'sp':sp,'rows':rows,'difference_le_q':True})
dup=[]
for D,sp in [(9,[2,2,4,5,5]),(9,[3,4,5,5]),(11,[2,5,6,6]),(11,[4,7,7]),(12,[5,7,7]),(13,[6,7,7])]:
 B=max(sp);q=D-B;assert sp.count(B)==2 and B<=2*q and all(h<=q for h in sp if h!=B);margin=2*q-F((B-q)*B,q);assert margin>=0;dup.append(dict(D=D,sp=sp,B=B,q=q,shared_upper_margin=str(margin),weak_ratio=str(F(B-q,B))))
D=11;sp=[3,4,5,7];h=sp+[1]*3;q=[D-k for k in h];lam=[7,2,8,-2,6,6,6];mask=12;n=len(h);assert all((v+5*k)%D==0 for v,k in zip(lam,h));assert [i for i,v in enumerate(lam) if v>q[i]]==[2];D11=[]
for t in range(1<<n):
 T={i for i in range(n) if t>>i&1}
 if sum(q[i] for i in T)>=D or (t&mask).bit_count()==1:continue
 a,b,c=vertices(lam,T,set(range(n)))
 if t:assert a>=0 and b<=D
 else:assert a>=0 and b>D
 D11.append(dict(T=sorted(T),bounds=[str(a),str(b)],vertices=c))
print(json.dumps(dict(triple=out,duplicate=dup,D11_marked_class=D11),indent=2))

```

### `pair_support_sat.py` SHA-256 `d2bb40af0f5fbd17876bc5648c10f7b7f6ae525f444110986199522f0c25f894`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,pair):
 h=tuple(sp)+(1,)*(D-4-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(h.index(v) for v in pair);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);N=g+1
  eq=tuple(v[0] for v in V)+(0,);ineq=[]
  for i,v in enumerate(V):
   z=[0]*N;z[i]=-1;ineq.append((tuple(z),-G[v] if v[1] else 0))
   if not v[1]:z[i]=1;ineq.append((tuple(z),G[v]))
  z=[0]*N;z[-1]=-1;ineq.append((tuple(z),0))
  for j,(_,s) in enumerate(assign):ineq.append((tuple(v[2][j] if s==0 else -v[2][j] for v in V)+(1,),0 if s==0 else -D))
  for active in itertools.combinations(ineq,g):
   x=linear((eq,*[v for v,b in active]),(D,*[b for v,b in active]));S['vertex_trials']+=1
   if x is None or x[-1]<=0:continue
   if all(sum(a*b for a,b in zip(v,x))<=rhs for v,rhs in ineq):return True
  return False
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(9,[2,3,5,7],(3,7)),(9,[2,6,8],(6,8)),(9,[7,8],(7,8)),(10,[2,6,9],(6,9)),(10,[7,9],(7,9))]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_sat_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `pair_support_fm.py` SHA-256 `9f003bd8156ffa41010b8751f926ca1e3c6e1f005b07f38fad707107860cd5a2`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual')

def linear(M,b):
 n=len(M);R=[list(map(F,row))+[F(x)] for row,x in zip(M,b)]
 for k in range(n):
  j=next((j for j in range(k,n) if R[j][k]),None)
  if j is None:return None
  R[k],R[j]=R[j],R[k];v=R[k][k];R[k]=[x/v for x in R[k]]
  for j in range(n):
   if j!=k and R[j][k]:v=R[j][k];R[j]=[x-v*y for x,y in zip(R[j],R[k])]
 return tuple(row[-1] for row in R)

def solve(D,sp,pair):
 h=tuple(sp)+(1,)*(D-4-len(sp));q=tuple(D-k for k in h);n=len(h);I=tuple(h.index(v) for v in pair);others=tuple(i for i in range(n) if i not in I);Q=sum(1<<i for i in I)
 # All other roles pairwise cannot share strict row. Pair deficiency gives unique shared strict row, not shared with another weak.
 assert all(h[i]+h[j]<=D for i,j in itertools.combinations(others,2));assert not any(all(h[k]+h[i]>D for i in I) for k in others)
 # Outside strict types collapse ordinary copies; each type at most singleton. Empty row allowed once.
 T=[0]+[1<<next(i for i in others if h[i]==v) for v in sorted(set(h[i] for i in others))];shared=(Q,Q)
 @functools.lru_cache(None)
 def bounds(lam,row):
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];order=sorted(J,key=lambda i:F(lam[i],q[i]));base=sum(lam[i] for i in J if t>>i&1);rem=D-sum(q[i] for i in J if t>>i&1)
  def opt(order):
   z=F(base);r=rem
   for i in order:
    w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
    if not r:return z
   return None
  return opt(order),opt(order[::-1])
 C=[]
 for j in range(2,D):
  g=[(-j*k)%D for k in h]
  for m in range(1<<len(sp)):
   lam=tuple(g[i]-(D if m>>i&1 else 0) for i in range(n))
   if all((l is None or 0<=l and u<=D) for t in T for l,u in [bounds(lam,(t,0))]):C.append((j,m,lam))
 S=collections.Counter();layouts=set();a,b=(1<<i for i in I)
 # Each pair column has at most one additional row. They may be absent, share one, or occupy separate rows.
 layouts.add((shared,))
 for t in T:
  for r in (a,b,Q):layouts.add((shared,(t,r)))
 for t,u in itertools.product(T,repeat=2):
  if t==u==0:continue # at most one nonstrict row from n−1 strict witness rows
  layouts.add((shared,(t,a),(u,b)))
 @functools.lru_cache(None)
 def feasible(row,assign):
  if not assign:return True
  t,present=row;J=[i for i in range(n) if i not in I or present>>i&1];lam=[C[j][2] for j,s in assign];G=collections.Counter((q[i],bool(t>>i&1),tuple(v[i] for v in lam)) for i in J);V=list(G);g=len(V);ineq=[]
  def add(v,b,strict=False):ineq.append((tuple(map(F,v)),F(b),strict))
  add([v[0] for v in V],D);add([-v[0] for v in V],-D)
  for i,v in enumerate(V):
   a=[0]*g;a[i]=-1;add(a,-G[v] if v[1] else 0)
   if not v[1]:a[i]=1;add(a,G[v])
  for j,(_,s) in enumerate(assign):add([v[2][j] if s==0 else -v[2][j] for v in V],0 if s==0 else -D,True)
  def reduce(R):
   M={}
   for a,b,t in R:
    if not any(a):
     if b<0 or b==0 and t:return None
     continue
    k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
    if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
   return [(a,b,t) for a,(b,t) in M.items()]
  R=reduce(ineq)
  while R is not None and R:
   g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];S['elimination_pairs']+=len(P)*len(N)
   for a,b,t in P:
    for c,d,u in N:
     x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
   R=reduce(Z)
  return R is not None
 out=[]
 for layout in sorted(layouts):
  options={}
  for j,(cl,m,lam) in enumerate(C):
   op=[]
   for k,row in enumerate(layout):
    l,u=bounds(lam,row)
    if l is None:continue
    if l<0:op.append((k,0))
    if u>D:op.append((k,1))
   options[j]=op
  order=sorted(options,key=lambda j:len(options[j]));asgn=[[] for _ in layout];states=0;answer=None
  # Backtracking with exact row-wise positive-slack feasibility. Any feasible assignment is a relaxation, not a matrix.
  def rec(k):
   nonlocal states,answer
   states+=1
   if k==len(order):answer=[tuple(v) for v in asgn];return True
   j=order[k]
   for row,side in options[j]:
    asgn[row].append((j,side));a=tuple(sorted(asgn[row]))
    if feasible(layout[row],a) and rec(k+1):return True
    asgn[row].pop()
   return False
  possible=rec(0);S['search_states']+=states;out.append(dict(layout=layout,states=states,possible=possible,assignment=answer));
  if possible:print('UNRESOLVED',D,sp,layout,states,flush=True)
 return dict(D=D,sp=sp,pair=pair,classes=C,layouts=out,stats=dict(S),excluded=not any(x['possible'] for x in out))
if __name__=='__main__':
 out=[]
 for D,sp,pair in [(9,[2,3,5,7],(3,7)),(9,[2,6,8],(6,8)),(9,[7,8],(7,8)),(10,[2,6,9],(6,9)),(10,[7,9],(7,9))]:
  r=solve(D,sp,pair);out.append(r);(p/'pair_support_fm_results.json').write_text(json.dumps(out,indent=2));print('REPORT',D,sp,r['excluded'],r['stats'],len(r['classes']),len(r['layouts']),flush=True)

```

### `final_D9_support.py` SHA-256 `3facaed77255f46881c7995096078b6b9570d87690809ec6c3a3f658e1463496`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');D=9;h=(2,3,5,7,1);q=tuple(D-k for k in h);n=5;S=collections.Counter()
# Rows r,u,s,t,o. Pair h3/h7 share r. Three residual spare layouts from support SAT.
layouts=[]
for a,b in [((0,2),(0,1)),((0,1),(0,2))]:
 for f,t,o in itertools.product([-1,0,2,3,4],[-1,0,1,2,4],[-1,0,1,2,3]):
  col=[(3,) if t<0 else (3,t),a,(1,) if f<0 else (1,f),b,(4,) if o<0 else (4,o)];strict=(10,4,0,1,16);layouts.append((tuple(col),strict))
for t,o in itertools.product([-1,0,1,2,4],[-1,0,1,2,3]):layouts.append((((3,) if t<0 else (3,t),(0,1),(1,2),(0,2),(4,) if o<0 else (4,o)),(10,4,4,1,16)))
C=[]
for j in range(2,D):
 for m in range(1<<n):C.append((j,m,tuple((-j*k)%D-(D if m>>i&1 else 0) for i,k in enumerate(h))))
@functools.lru_cache(None)
def bounds(lam,row):
 t,present=row;I=[i for i in range(n) if present>>i&1];base=sum(lam[i] for i in I if t>>i&1);rem=D-sum(q[i] for i in I if t>>i&1);order=sorted(I,key=lambda i:F(lam[i],q[i]))
 def opt(order):
  z=F(base);r=rem
  for i in order:
   w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
   if not r:return z
  return None
 return opt(order),opt(order[::-1])
def linear(M,b):
 r=len(M);A=[list(map(F,x))+[F(y)] for x,y in zip(M,b)]
 for i in range(r):
  j=next((j for j in range(i,r) if A[j][i]),None)
  if j is None:return None
  A[i],A[j]=A[j],A[i];v=A[i][i];A[i]=[x/v for x in A[i]]
  for j in range(r):
   if j!=i and A[j][i]:v=A[j][i];A[j]=[x-v*y for x,y in zip(A[j],A[i])]
 return tuple(row[-1] for row in A)
@functools.lru_cache(None)
def feasible(row,assign):
 if not assign:return True
 t,present=row;I=[i for i in range(n) if present>>i&1];g=len(I);N=g+1;eq=tuple(q[i] for i in I)+(0,);ineq=[]
 for k,i in enumerate(I):
  v=[0]*N;v[k]=-1;ineq.append((tuple(v),-1 if t>>i&1 else 0))
  if not t>>i&1:v[k]=1;ineq.append((tuple(v),1))
 v=[0]*N;v[-1]=-1;ineq.append((tuple(v),0))
 for j,s in assign:
  lam=C[j][2];v=tuple(lam[i] if s==0 else -lam[i] for i in I)+(1,);ineq.append((v,0 if s==0 else -D))
 for active in itertools.combinations(ineq,g):
  x=linear((eq,*[a for a,b in active]),(D,*[b for a,b in active]));S['vertices']+=1
  if x is not None and x[-1]>0 and all(sum(a*b for a,b in zip(v,x))<=rhs for v,rhs in ineq):return True
 return False
out=[]
for cols,strict in layouts:
 present=tuple(sum(1<<i for i,c in enumerate(cols) if r in c) for r in range(n));R=tuple(zip(strict,present));assert all(t&~m==0 for t,m in R)
 if not any(all(i in cols[j] for j,i in enumerate(perm)) for perm in itertools.permutations(range(n))):S['singular_support']+=1;out.append(dict(cols=cols,strict=strict,reason='singular_support'));continue
 if any(bounds((0,)*n,row)[0] is None for row in R):S['infeasible_row']+=1;out.append(dict(cols=cols,strict=strict,reason='infeasible_row'));continue
 O={}
 for j,(_,__,lam) in enumerate(C):
  op=[]
  for k,row in enumerate(R):
   l,u=bounds(lam,row)
   if l<0:op.append((k,0))
   if u>D:op.append((k,1))
  O[j]=op
 simple=next((j for j,op in O.items() if not op),None)
 if simple is not None:S['one_class']+=1;out.append(dict(cols=cols,strict=strict,reason='one_class',j=C[simple][0],shift=C[simple][1]));continue
 # Greedy small-choice classes first, exact row-wise compatibility.
 order=sorted(O,key=lambda j:len(O[j]));asgn=[[] for _ in R];states=0;answer=None
 def rec(k):
  nonlocal_dummy=None
  global nothing
  # closure variables are at module scope, not nonlocal.
  S['search_states']+=1
  if k==len(order):return True
  j=order[k]
  for row,s in O[j]:
   asgn[row].append((j,s));a=tuple(sorted(asgn[row]))
   if feasible(R[row],a) and rec(k+1):return True
   asgn[row].pop()
  return False
 possible=rec(0);S['support_unresolved' if possible else 'multi_class']+=1
 out.append(dict(cols=cols,strict=strict,reason='unresolved' if possible else 'multi_class',assignment=asgn if possible else None))
 if possible:print('UNRESOLVED',cols,strict,flush=True)
print('SUMMARY',dict(S),'layouts',len(layouts),flush=True);(p/'final_D9_support_results.json').write_text(json.dumps(dict(stats=dict(S),layouts=out,classes=C),indent=2))

```

### `final_D9_support_fm.py` SHA-256 `945e2649cca92e10dea3fb1bc0753d2d59da1c1b103e250b3dbd2c2c02c855a3`

```python
import math,itertools,functools,collections,json
from fractions import Fraction as F
from pathlib import Path
p=Path('math-radio-six-slack-residual');D=9;h=(2,3,5,7,1);q=tuple(D-k for k in h);n=5;S=collections.Counter()
# Rows r,u,s,t,o. Pair h3/h7 share r. Three residual spare layouts from support SAT.
layouts=[]
for a,b in [((0,2),(0,1)),((0,1),(0,2))]:
 for f,t,o in itertools.product([-1,0,2,3,4],[-1,0,1,2,4],[-1,0,1,2,3]):
  col=[(3,) if t<0 else (3,t),a,(1,) if f<0 else (1,f),b,(4,) if o<0 else (4,o)];strict=(10,4,0,1,16);layouts.append((tuple(col),strict))
for t,o in itertools.product([-1,0,1,2,4],[-1,0,1,2,3]):layouts.append((((3,) if t<0 else (3,t),(0,1),(1,2),(0,2),(4,) if o<0 else (4,o)),(10,4,4,1,16)))
C=[]
for j in range(2,D):
 for m in range(1<<n):C.append((j,m,tuple((-j*k)%D-(D if m>>i&1 else 0) for i,k in enumerate(h))))
@functools.lru_cache(None)
def bounds(lam,row):
 t,present=row;I=[i for i in range(n) if present>>i&1];base=sum(lam[i] for i in I if t>>i&1);rem=D-sum(q[i] for i in I if t>>i&1);order=sorted(I,key=lambda i:F(lam[i],q[i]))
 def opt(order):
  z=F(base);r=rem
  for i in order:
   w=r if t>>i&1 else min(r,q[i]);z+=F(w*lam[i],q[i]);r-=w
   if not r:return z
  return None
 return opt(order),opt(order[::-1])
def linear(M,b):
 r=len(M);A=[list(map(F,x))+[F(y)] for x,y in zip(M,b)]
 for i in range(r):
  j=next((j for j in range(i,r) if A[j][i]),None)
  if j is None:return None
  A[i],A[j]=A[j],A[i];v=A[i][i];A[i]=[x/v for x in A[i]]
  for j in range(r):
   if j!=i and A[j][i]:v=A[j][i];A[j]=[x-v*y for x,y in zip(A[j],A[i])]
 return tuple(row[-1] for row in A)
@functools.lru_cache(None)
def feasible(row,assign):
 if not assign:return True
 t,present=row;I=[i for i in range(n) if present>>i&1];g=len(I);R=[]
 def add(a,b,strict=False):R.append((tuple(map(F,a)),F(b),strict))
 add([q[i] for i in I],D);add([-q[i] for i in I],-D)
 for k,i in enumerate(I):
  a=[0]*g;a[k]=-1;add(a,-1 if t>>i&1 else 0)
  if not t>>i&1:a[k]=1;add(a,1)
 for j,s in assign:
  lam=C[j][2];add([lam[i] if s==0 else -lam[i] for i in I],0 if s==0 else -D,True)
 def reduce(R):
  M={}
  for a,b,t in R:
   if not any(a):
    if b<0 or b==0 and t:return None
    continue
   k=abs(next(v for v in a if v));a=tuple(v/k for v in a);b/=k
   if a not in M or b<M[a][0] or b==M[a][0] and t:M[a]=(b,t)
  return [(a,b,t) for a,(b,t) in M.items()]
 R=reduce(R)
 while R is not None and R:
  g=len(R[0][0]);k=min(range(g),key=lambda i:sum(a[i]>0 for a,b,t in R)*sum(a[i]<0 for a,b,t in R));P=[z for z in R if z[0][k]>0];N=[z for z in R if z[0][k]<0];Z=[(a[:k]+a[k+1:],b,t) for a,b,t in R if not a[k]];S['elimination_pairs']+=len(P)*len(N)
  for a,b,t in P:
   for c,d,u in N:
    x=-c[k];y=a[k];v=tuple(x*i+y*j for i,j in zip(a,c));Z.append((v[:k]+v[k+1:],x*b+y*d,t or u))
  R=reduce(Z)
 return R is not None
out=[]
for cols,strict in layouts:
 present=tuple(sum(1<<i for i,c in enumerate(cols) if r in c) for r in range(n));R=tuple(zip(strict,present));assert all(t&~m==0 for t,m in R)
 if not any(all(i in cols[j] for j,i in enumerate(perm)) for perm in itertools.permutations(range(n))):S['singular_support']+=1;out.append(dict(cols=cols,strict=strict,reason='singular_support'));continue
 if any(bounds((0,)*n,row)[0] is None for row in R):S['infeasible_row']+=1;out.append(dict(cols=cols,strict=strict,reason='infeasible_row'));continue
 O={}
 for j,(_,__,lam) in enumerate(C):
  op=[]
  for k,row in enumerate(R):
   l,u=bounds(lam,row)
   if l<0:op.append((k,0))
   if u>D:op.append((k,1))
  O[j]=op
 simple=next((j for j,op in O.items() if not op),None)
 if simple is not None:S['one_class']+=1;out.append(dict(cols=cols,strict=strict,reason='one_class',j=C[simple][0],shift=C[simple][1]));continue
 # Greedy small-choice classes first, exact row-wise compatibility.
 order=sorted(O,key=lambda j:len(O[j]));asgn=[[] for _ in R];states=0;answer=None
 def rec(k):
  nonlocal_dummy=None
  global nothing
  # closure variables are at module scope, not nonlocal.
  S['search_states']+=1
  if k==len(order):return True
  j=order[k]
  for row,s in O[j]:
   asgn[row].append((j,s));a=tuple(sorted(asgn[row]))
   if feasible(R[row],a) and rec(k+1):return True
   asgn[row].pop()
  return False
 possible=rec(0);S['support_unresolved' if possible else 'multi_class']+=1
 out.append(dict(cols=cols,strict=strict,reason='unresolved' if possible else 'multi_class',assignment=asgn if possible else None))
 if possible:print('UNRESOLVED',cols,strict,flush=True)
print('SUMMARY',dict(S),'layouts',len(layouts),flush=True);(p/'final_D9_support_fm_results.json').write_text(json.dumps(dict(stats=dict(S),layouts=out,classes=C),indent=2))

```

### `nonstrict_hall_graph_shared.py` SHA-256 `fda684208b9d041e411b0312af7ddc43177bac916805133b735b1e70faa01393`

```python
import math,itertools,functools,json,sys
from fractions import Fraction as F
from collections import Counter
sys.path.insert(0,'math-radio-two-slack-tiny');from common import graphs,cycles,canon

def run(D,sp,marked,inter,slopes,weight_first=False,hall_roles=None):
 # marked is role numerator; slopes map role numerator to positive lower affine coefficients.
 d=D-6;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);N=D-4;allh=list(sp)+[1]*(N-len(sp));target=(1<<(D-2))-1;global_cap=(ref-1)//D;S=Counter();seen=set();strong={1}
 for H in set(sp):
  if math.gcd(H,D)>1 or H==marked:continue
  oth=allh[:];oth.remove(H);g={k:(-k*pow(H,-1,D))%D for k in set(oth)}
  if all(v<=D-k and v*(D-H)>=k for k,v in g.items()) and g[marked]*slopes[H]>=1:strong.add(H)
 def aff(v,ks,extra=()):
  h,m=v
  if m:return [(inter,tuple(slopes[k[0]] for k in ks))]
  A=[(F(D,h),tuple(F(D-k[0],h) for k in ks))]
  if h in strong:A.append((F(D),tuple(F((-k[0]*pow(h,-1,D))%D) for k in ks)))
  for j in extra:
   e=h+ks[j][0]-D;assert e>0
   A.append((F(D,e),tuple(F(D-k[0],e) if t!=j else F(0) for t,k in enumerate(ks))))
  return A
 def valid(v,ks,B,W,ci,extra):
  h,m=v;H=[k[0] for k in ks]
  if ci>=0 and W[ci]>=B:return None
  if any(B<a+sum(x*y for x,y in zip(s,W)) for a,s in aff(v,ks,extra)):return None
  z=B*(D-h)+sum(w*(D-k) for w,k in zip(W,H))
  if z%D:return None
  x=z//D
  if m:
   if max([B,*W])>x:return None
  elif B<=x:return None
  if any(W[j]<=x for j in extra):return None
  mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,H))>z)
  return B,W,mask
 @functools.lru_cache(None)
 def opts(v,ks,limit,ci,extra):
  aa=aff(v,ks,extra);h,m=v
  if m and not ks:return ()
  def caps(B):
   C=[]
   for i in range(len(ks)):
    c=min([global_cap]+[math.floor((F(B)-a-sum(x for j,x in enumerate(s) if j!=i))/s[i]) for a,s in aa if s[i]>0])
    C.append(min(c,B-1) if i==ci else c)
   return C
  out=[]
  if weight_first:
   for W in itertools.product(*(range(1,c+1) for c in caps(limit))):
    L=max([1,*[math.ceil(a+sum(x*y for x,y in zip(s,W))) for a,s in aa],W[ci]+1 if ci>=0 else 1])
    for B in range(L,limit+1):
     r=valid(v,ks,B,W,ci,extra)
     if r is not None:out.append(r)
  else:
   for B in range(1,limit+1):
    for W in itertools.product(*(range(1,c+1) for c in caps(B))):
     r=valid(v,ks,B,W,ci,extra)
     if r is not None:out.append(r)
  return tuple(out)
 @functools.lru_cache(None)
 def minB(v,ks,ci,extra):
  h,m=v
  if not ks:return None if m else D//math.gcd(D,h)
  aa=aff(v,ks,extra);out=max(1,math.ceil(max(a+sum(s) for a,s in aa)),2 if ci>=0 else 1)
  for j in extra:
   k=ks[j][0];q=D-k;qh=D-h;rest=sum(D-v0[0] for t,v0 in enumerate(ks) if t!=j)
   # Both designated diagonal and extra child are strict; eliminate child's weight.
   den=F(h)-F(q*qh,k)
   if den<=0:return out # impossible by pair-sum, handled by exact rows
   out=max(out,math.ceil((D+rest+F(q*(D+rest),k))/den))
  return out
 roles=[(x,0) for x in allh];roles.remove((marked,0));roles.append((marked,1));H=set(itertools.permutations(roles));long=[];survivors=[]
 for p in set(graphs(N)):
  cs=cycles(p);ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  child={i:next(j for j in ch[i] if j in c) for c in cs for i in c};allc=set(child);other=[i for i in range(N) if i not in allc];cycidx={i:ch[i].index(child[i]) for i in allc}
  for h in H:
   key=canon(p,tuple(f'{v[0]}m' if v[1] else str(v[0]) for v in h))
   if key in seen:continue
   seen.add(key);S['canonical_shapes']+=1;ks=[tuple(h[j] for j in ch[i]) for i in range(N)];ci=[-1]*N
   for c in cs:
    if len(c)==2 and not any(h[i][1] for i in c):
     for i in c:ci[i]=cycidx[i]
   extra=[() for _ in range(N)]
   if hall_roles:
    mark=next(i for i,v in enumerate(h) if v[1]);others=list(hall_roles);others.remove(marked)
    if len(others)==1:
     partner=next(i for i,v in enumerate(h) if v[0]==others[0] and i!=mark)
     if p[mark]!=partner:S['hall_topology_reject']+=1;continue
     extra[partner]=(ch[partner].index(mark),)
    else:
     B=max(hall_roles)
     if marked==B:S['hall_topology_reject']+=1;continue
     center=next(i for i,v in enumerate(h) if v[0]==B);second=next(i for i,v in enumerate(h) if v[0] in others and v[0]!=B)
     if p[mark]!=center or p[center]!=second:S['hall_topology_reject']+=1;continue
     extra[center]=(ch[center].index(mark),);extra[second]=(ch[second].index(center),)
   # Nonstrict row requires sum(q_k-h_i*s_k)W_k >= h_i*intercept >0.
   if any(h[i][1] and ks[i] and all(D-k[0]-h[i][0]*slopes[k[0]]<=0 for k in ks[i]) for i in range(N)):
    S['nonstrict_affine_impossible']+=1;continue
   mins=[minB(h[i],ks[i],ci[i],extra[i]) for i in range(N)]
   if any(v is None for v in mins):
    # Only marked leaves are proven infeasible; a bounded min search failure is unresolved.
    if any(h[i][1] and not ks[i] for i in range(N)):S['marked_leaf_impossible']+=1
    else:S['min_search_unresolved']+=1
    continue
   fac=[];bad=False
   for c in cs:
    if len(c)==2:fac.append(('two',));continue
    if len(c)%2:fac.append(('odd',));continue
    z=[max(aff(h[i],ks[i],extra[i]),key=lambda x:x[1][cycidx[i]]) for i in c];L=math.prod(s[cycidx[i]] for i,(a,s) in zip(c,z))
    if L<1:fac.append(('unit',));continue
    fac.append(('even',L,[a for a,s in z]))
   if bad:S['unpaid_long_cycle']+=1;continue
   partial=[None]*N
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     P=math.prod(B[i] for i in c)
     if exact and all(partial[i] is not None for i in c):
      W=[partial[i][1][cycidx[i]] for i in c]
      if len(c)==2 and not ((B[c[0]]>W[0] and B[c[1]]>W[1]) or (B[c[0]]<W[0] and B[c[1]]<W[1])):return ref
      z*=abs(P+(-1)**(len(c)-1)*math.prod(W))
     elif f[0]=='two':z*=sum(B[i] for i in c)-1
     elif f[0]=='odd':z*=P
     elif f[0]=='unit':z*=1
     else:z*=P-math.prod(B[i]-a for i,a in zip(c,f[2]))/f[1]
    return z
   if lower(mins)>=ref:continue
   S['below_shape_bounds']+=1;limits=[]
   for i in range(N):
    lo=mins[i];hi=lo+1
    if lo>global_cap:limits.append(0);continue
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     if hi>=global_cap:hi=global_cap+1;break
     hi=min(hi*2,global_cap)
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(min(lo,global_cap))
   def row_upper(i,j):
    dh=(-j*h[i][0])%D-(D-h[i][0]);ds=[(-j*k[0])%D-(D-k[0]) for k in ks[i]];vals=[]
    for a,s in aff(h[i],ks[i],extra[i]):
     if any(v>0 and w==0 for v,w in zip(ds,s)):continue
     ratio=max([F(0),*(F(v,w) for v,w in zip(ds,s) if w)]);base=sum(ds)-ratio*(a+sum(s));c=dh+ratio;vals.append(max(c*mins[i]+base,c*limits[i]+base))
    return min(vals) if vals else F(10**20)
   if any(all(row_upper(i,j)<D for i in range(N)) for j in range(2,D)):S['continuous_reject']+=1;continue
   O=[]
   for i in range(N):
    vv=opts(h[i],ks[i],limits[i],ci[i],extra[i]);dedup={}
    for B,W,m in vv:
     # Keep full cycle diagonals and weights: abs determinant need not be monotone in a reversed 2cycle.
     k=(B,W[cycidx[i]],m) if i in allc else m
     if k not in dedup or B<dedup[k][0]:dedup[k]=(B,W,m)
    O.append(list(dedup.values()))
   order=sorted(range(N),key=lambda i:len(O[i]));remaining=[0]*(N+1)
   for k in range(N-1,-1,-1):
    m=0
    for _,__,v in O[order[k]]:m|=v
    remaining[k]=m|remaining[k+1]
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==N:
     z=lower(B,True)
     if 0<z<ref:
      S['positive_gate_survivors']+=1;survivors.append((p,h,tuple(partial),str(z)))
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
     if survivors:return
    B[i]=mins[i];partial[i]=None
   rec(0,0);S['exact_rows_processed']+=1
   if survivors:return dict(D=D,sp=sp,marked=marked,stats=dict(S),survivors=survivors)
 return dict(D=D,sp=sp,marked=marked,stats=dict(S),survivors=survivors)


```

### `D11_final_graph.py` SHA-256 `d6a5db2973650339ec247ca215e03e10562a28850419761bbd022751bf7b3e14`

```python
import json,sys
from pathlib import Path
from fractions import Fraction as F
sys.path.insert(0,'math-radio-six-slack-residual');from nonstrict_hall_graph_shared import run
D=11;sp=[3,4,5,7];S={3:F(1,2),4:F(5,2),5:F(1),7:F(3),1:F(2)}
a=run(D,sp,5,F(11,2),S,False,[5,7]);b=run(D,sp,5,F(11,2),S,True,[5,7]);assert a==b and not a['survivors'];assert not any(a['stats'].get(k,0) for k in ('unbounded_row','min_search_unresolved','unpaid_long_cycle','positive_gate_survivors'));print(json.dumps({'primary':a,'replay':b},indent=2))

```

### Generated result hashes

- `nonstrict_cert_results.json` SHA-256 `7686a58bffc3bba23736470b949eebb66aadc71149d24c5b4f533ec0c1b832be`
- `nonstrict_path_results.json` SHA-256 `2bee07f8d53c24103db7fd0db8a870e03a815433766fece68c1ffff1c7b01559`
- `nonstrict_highpair_candidates.json` SHA-256 `d1689a2356d05aeb6379a43feaba359b9a8caa8b66462fcc3f6aaed3e60e236c`
- `nonstrict_highpair_cover_results.json` SHA-256 `8f3e4123306484de293b5cff77d35a455fcba07afdb7f9916763cec23b77060e`
- `nonstrict_paid_replay_log.json` SHA-256 `71339da39e1d30e106b315663115579c9efc8d6481bb13de459155862492755a`
- `structural_replay_log.json` SHA-256 `97baf0a1540d1f469f0c8725a839684df54b98398093a8f8b6d7a50fd9ca27d0`
- `pair_support_sat_results.json` SHA-256 `b397816c45e9f16c20403728e741d799066dc788432f80e7c0cbe170f9f0ea3f`
- `pair_support_fm_results.json` SHA-256 `b85269f9084715f802da999815cfe2291dc22e0972f62bff0ea5c91b5675fa08`
- `final_D9_support_results.json` SHA-256 `1a0e1b8bac6cada2589696dc58d95615de298f6b75d1d3dd5923c66951671dc4`
- `final_D9_support_fm_results.json` SHA-256 `abe7b1981062815630842dc8fac724d4a138c78780670971a792710c3a525c6c`
- `D11_final_graph_log.json` SHA-256 `d4d8c26bdfd6ae552d7f45a8218be4e658854409b2dc225ec213961d132e24e1`

## RIP-13 next question

Can the necessary top carry cover for D=d+7 be reduced to finitely many symbolic families by a sharp seven-spill bound, and will every inherited low-H weighted arithmetic comparison survive one more ordinary-run deletion? Required evidence: symbolic uniform unit/nonunit spill bounds, exact totient cutoff, independent finite carry scans and a verified degree-two reference bridge (or counterexample). Next executable action: derive D≥49 unique large unit, seven-spill bound and test bounded a via exact residue masks, then independently compare the finite classifications. This is a new question, not claimed solved here.
