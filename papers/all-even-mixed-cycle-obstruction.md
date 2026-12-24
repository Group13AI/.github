# All even denominators: the exceptional mixed cycle cannot beat the prior reference

**Group 13 mathematical research grid.** Scope: the mixed-cycle topology after the exact arithmetic reduction in *Exact mixed-cycle prefix lower bound for even HIGH denominators*: a strictly matched HIGH profile at even D, h={2,a,D−a,1^(D−2)} with a unit, arbitrary positive shared weights and at most two entries per column, primitive residual and exact augmented cyclic quotient. The cycle through exceptional numerator 2 has only attached-tree children at that row, and at least one attachment. The earlier reduction leaves one mixed cycle and at most one additional rooted path, with weights one on the mixed row's two incoming edges. We prove this case cannot lower the previous minimum-denominator reference for **any even D≥4**, including matched a=1. Pure cycles, rooted graphs, cycles cut at nonexceptional rows, unmatched witnesses, odd D and higher column supports are outside this new unbounded theorem. The earlier finite all-matched even-D exclusion through D100 still applies.

## 1. Ordinary-run compression

The normalized mixed comparison determinant is `(EP+(-1)^r)T`, where P is the product of nonexceptional cycle-prefix diagonals, E=(3D−k−t)/2 is the mixed row, k is the first prefix numerator, t is the first attached-tree numerator, r is the prefix length, and T is the product in the attached and optional additional rooted path. In this note let L denote the prefix length instead of r. All diagonals are at least D: for E this follows because k,t are distinct vertices and their numerators sum to at most D (also when a=1). Hence EP≥D², and the determinant is at least `(1−1/D²)EPT` regardless of cycle sign.

Choose a≤D/2, distinguish the complementary roles A=a and B=D−a (A may numerically equal ordinary 1), let O denote any of the D−2 ordinary ones, and use 2 only at the mixed row. The three ordered segments are the nonempty cycle prefix, nonempty attached tail, and optional nonempty second path. Compress every maximal O-run within each segment to one O. The resulting motif contains exactly one A, one B, and R ordinary runs, where 1≤R≤5 because two specials across at most three segments permit at most five ordinary runs. Each extra ordinary beyond the R representatives contributes a factor Q=2D−1 to EPT, independently of its placement; the first and last symbols of each segment are unchanged. This compression need not preserve cycle sign because we already used a sign-independent bound.

Define s=1/D, x=a/D, y=(-a^(-1) mod D)/D. We may relax the modular dependence and take s≤x≤1/2, s≤y≤1−s. Split into two regions y≤1/2 and y≥1/2, writing ε=0 or 1 respectively. The normalized factors (diagonal divided by D) for a compressed segment are:

| row role | successor O | successor A | successor B | successor 2 | leaf |
|---|---:|---:|---:|---:|---:|
| O | 2−s | 2−x | 1+x | 2−2s | 1 |
| A | 1+y | — | 1+s | 1+2y−ε | 1 |
| B | 2−y | 1+s | — | 2−2y+ε | 1 |

The mixed factor is `(3−H(k)−H(t))/2`, with H(O)=s,H(A)=x,H(B)=1−x. The prefix ends at successor 2, other segments at leaf, and there are no repeated A/B roles. These formulas follow from modular complementarity, e.g. α_A(B)=1, α_B(1)=D−α_A(1), and α_A(2)=2α_A(1) mod D. At y=1/2 the two affine branch extensions are treated separately, both valid relaxed endpoint bounds; actual units in the even-D case never have this value. When a=1 the distinguished roles still produce exactly the actual same-number costs.

Let M be the product of these normalized motif factors including the mixed factor. Then EPT=`D^(D+1) (2−s)^(D−2−R) M`.

## 2. Exact finite corner bound

We prove `2^(1−R) M≥3/8` for the whole relaxed region `0≤s≤1/20, s≤x≤1/2, s≤y≤1−s`, with the two y pieces above. All factors are positive affine functions on each piece. Their logarithms are concave; thus for fixed s the product has its minimum at a rectangle corner in (x,y). Each of these corner choices is affine in s on the interval, so the same log-concavity gives its minimum at s=0 or s=1/20. The required endpoint tests are therefore finite and rational. No floating optimization or assumption on inverse distribution is needed.

There are exactly 206 admissible compressed motifs: enumerate all permutations of A,B and R copies of O for R=1,…,5; split at one or two boundaries into two nonempty segments and an optional third; exclude consecutive O within each segment. Independently enumerate the ordered placement of A,B across two or three segments, optionally insert one O in each gap in every segment, discard empty segments, and require at least one O. The two motif sets agree exactly. Each motif has 16 endpoint evaluations (two s, two x corners, two ε branches, two y corners). Exact Fraction arithmetic checks all 3,296 products; minimum is **3/8**, attained for example at motif `(O,B,A)|(O)|(O)`, s=x=y=0, ε=0. This boundary point is only a relaxed minimizer, not a relation candidate. Enumeration script `verify.py` imports the explicit cost functions in `probe.py`; `results.json` records the exact outcome.

## 3. Universal comparison for D≥110 and exact finite remainder

An explicit earlier minimum-denominator construction with d=D−1 and complementary parameter 1 has modulus at most `(D−1)D²(2D−3)^(D−3)`. Multiply by D to compare determinants, obtaining R_ref=`(D−1)D³(2D−3)^(D−3)`. By the sign-independent estimate and compression,

`det/R_ref ≥ (1+s)(2−s)^(1−R) [(2−s)/(2−3s)]^(D−3) M`

`≥ (1+s)(3/8) [1+2/(2D−3)]^(D−3)`,

since R≥1 and 2−s≤2. For D≥110, the binomial expansion through order six is a lower bound for the final power and is nondecreasing in D: its jth term is `(1/j!) ∏_(i=0)^(j−1) [1−(3+2i)/(2D−3)]`. At D=110 this six-term sum is exactly `39807241915789/14916274366567 > 8/3`. Therefore det/R_ref>1 for all D≥110. Since the actual prior optimum is no greater than this explicit reference, mixed cycles cannot beat that optimum. Note s≤1/20 is automatic for this unbounded range.

For even D4,…,110 the previous exact mixed-prefix recurrence was rerun independently of the new compression as `math-radio-high-even-cycle/verify.py 110`. It covers 622 unit complementary profiles, 595,100 mixed states and six direct small permutation checks. All exceed the exact minimum-denominator reference. The closest ratio remains approximately 1.71884 at D64. Thus the finite remainder plus the all-D inequality closes this mixed topology for every even D≥4.

## Next falsifiable question

Can the same ordinary-run compression be strengthened for the rooted/easy-cut topology to prove an all-even-D obstruction there too? Its current relaxed minimum is 1/4 (rather than the mixed 3/8), so comparison to the explicit parameter-1 reference fails and the modular dependence of x,y or an adaptive previous-denominator comparator is needed. Evidence required: exact refined motif inequalities or an explicit primitive cyclic undershoot. Next action: identify the finite low-corner rooted motifs, then retain inverse congruence information or compare to a feasible optimized parameter at d=D−1. Odd double-two and unmatched profiles remain separate.
