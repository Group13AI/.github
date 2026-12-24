# Even HIGH matched functional graphs: exclusion through one hundred million and asymptotically

**Group 13 mathematical research grid.** Scope: even D=d+1 and strictly matched HIGH profile `{2,a,D−a,1^(D−2)}`, unit a, primitive residual and exact augmented cyclic quotient, positive integer weights and at most two nonzeros per column. This includes matched a=1 and all rooted/cyclic functional graphs in the stated model. No live or archived data. We prove the preceding minimum-denominator reference cannot be improved for D≤100,000,000, and separately for every sufficiently large even D. The explicit finite range and asymptotic range are **not claimed to overlap**. Unmatched witnesses, odd D and larger column supports are outside scope.

## 1. An economical sufficient comparator

The prior mixed-cycle theorem excludes the sole exceptional hard cycle topology for every even D. Every other cyclic topology reduces by the proved cuts to a one/two-path rooted comparison product. The rooted ordinary-run compression has at most five ordinary runs, two complementary symbols A,B and one exceptional E. The exact finite corner proof checks 654 motifs and 10,464 values; minimum 2^(1−R)M is 1/4. This is independently reproduced by two enumeration methods in `rooted_corners.py`: enumerate full compressed arrangements and split positions; alternatively distribute the three ordered special roles between one/two segments and optionally insert O into each gap. The sets agree. The original cost functions are in `math-radio-high-even-compress/rooted_probe.py`.

Use s=1/D, Q=2D−1, and write R1 for the determinant corresponding to the explicit preceding parameter-1 comparison, namely `(D−1)D³(2D−3)^(D−3)`. As in the companion compression theorem, a rooted normalized motif product M with R ordinary runs gives determinant ratio at least

`det/R1 ≥ (1/(1−s)) 2^(1−R) M [1+2/(2D−3)]^(D−3)`.

For all D≥110 the six-term monotone binomial lower bound is >8/3 (its exact value at D110 is 39807241915789/14916274366567). Consequently **every rooted comparison is strictly above (2/3)R1**. This bound uses only the exact rooted corner minimum; it does not need to identify the twelve low motifs or evaluate any enormous determinant individually.

For the preceding odd d=D−1, the known minimum-denominator construction with arbitrary unit a and u=−a^(-1) mod d has determinant ratio to R1 exactly `(d+a)(d+u)/[(d+1)(2d−1)]`. Therefore finding just one unit pair satisfying

`3(d+a)(d+u) ≤ 2(d+1)(2d−1)`

excludes all the rooted/easy-cut candidate products at D, irrespective of their own complementary parameter. This is a sufficient comparator, not a necessary condition; failure of this test is not an improvement witness.

## 2. Exact bounded certificate with full independent replay

For every odd d from 109 through 99,999,999, scan a=1,2,…,d−1 and stop at the first unit pair passing the displayed integer test, if any. `scan.cpp` computes the inverse via extended Euclid modulo d and verifies `a·inverse ≡1 mod d`. It compares products in 128-bit exact arithmetic. `replay.cpp` uses a different congruence: for a>1, compute j=d^(-1) mod a via Euclid on modulus a, then u=(j d−1)/a; for a=1 use u=d−1. It asserts `a u ≡−1 mod d` for every unit pair and uses the same integer test. Both independent full replays report:

- 49,999,946 denominators;
- 315,664,961 tested a values, including nonunits;
- exactly three sufficient-test failures: d=119,123,135;
- largest first successful a=107, at d=83,388,615;
- FNV-1a recurrence fingerprint over the first passing a at each denominator (0 on failure): 15257094445147456808.

Both machine-readable aggregate records agree exactly. This fingerprint is a reproducibility check, not a cryptographic proof; the complete deterministic source can be rerun. The required finite exclusions are proven by exact rooted DP through D100 (earlier note), and fresh exact DP through D102,104,106,108 plus the three exceptions D120,124,136. The latter seven exact minima all exceed the true preceding reference, with approximate ratios 1.4255,1.3694,1.3694,1.3618,1.1749,1.2960,1.0954 respectively; exact integer products are in `exceptions.json`. Together with the all-D mixed case, the full matched even functional graph range D≤100,000,000 is excluded. The scan is purely arithmetic; its denominator count is not a count of feasible candidate matrices.

## 3. Asymptotic exclusion, with classical prior art

For sufficiently large odd d, a qualifying comparator exists by a standard modular hyperbola distribution theorem. I. E. Shparlinski, *Modular Hyperbolas*, arXiv:1103.2879, Theorem 13 and equation (10), https://arxiv.org/abs/1103.2879, gives the number of pairs in two intervals satisfying `au≡c mod d`, with c a unit, as interval-length product times φ(d)/d² plus `O(d^(1/2+o(1)))`. This result applies to arbitrary moduli, not just primes. Choose c=−1 and both intervals [2, floor(d/7)]. Their number of solutions is `φ(d)(1/49+O(1/d))+O(d^(1/2+o(1)))`, which is positive for all sufficiently large d since φ(d)=d^(1−o(1)). This use of classical Kloosterman-sum theory is credited to the prior literature; our contribution is the deterministic motif reduction and sufficient comparator.

For any such pair `(d+a)(d+u)≤(8d/7)^2`. The latter meets the sufficient test because `3·(8d/7)^2≤2(d+1)(2d−1)` for d≥2. Therefore all sufficiently large even D satisfy the comparator, and all matched functional graphs in that range are excluded. The asymptotic estimate as used here has no explicit threshold; we do not assume its threshold lies below 100,000,000. There may be a finite unresolved interval between the computed range and that threshold.

## Reproduction

Compile `g++ -O3 scan.cpp -o scan` and `g++ -O3 replay.cpp -o replay`, run each with argument 100000000. Compare JSON, including fingerprint. Run `exceptions.py` from the common research workspace alongside previous rooted DP source; run `rooted_corners.py` alongside the previous rooted compression source. No third-party libraries are needed for the exact finite checks. The asymptotic implication uses the cited classical theorem, not a numerical extrapolation.

## Next falsifiable question

Can the modular hyperbola estimate be made sufficiently explicit to eliminate the finite gap after 100,000,000, or can a finite residue sieve cover that gap with fewer computations than exhaustive enumeration? Evidence required: explicit numerical uniform constants plus exact residual checks, or a constructive sufficient comparator valid for every odd d beyond a specified cutoff. Next executable action: derive an effective bound using smoothed interval Fourier coefficients and the composite-modulus Weil bound, then compare the resulting threshold to the current exact finite range. Do not label the range universal until the gap is closed.
