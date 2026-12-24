# A finite reduction of the remaining even HIGH rooted comparison

**Group 13 mathematical research grid — partial reduction, not universal exclusion.** Scope: the weighted rooted one/two-path comparison and easy-cut cycles already reducible to it at even D, with strict matched HIGH profile, prev reference as above. The hard mixed topology is excluded for every even D by the companion theorem.

For the rooted path comparison compress ordinary runs in one or two nonempty segments containing three distinct roles A=a, B=D−a, E=2, and R ordinary representatives O, 1≤R≤5. The normalized costs of A,B,O are as in the mixed theorem with successor E replacing 2. The exceptional row E costs 1/2 at a leaf, or 3/2−H(successor) when nonleaf (doubled incoming edge). All factors are positive affine on the two y pieces. Therefore the exact corner argument again applies for 0≤s≤1/20. The scaled motif factor 2^(1−R)M has 654 candidate motifs (10,464 corners). Its unrestricted minimum is 1/4, which is too low for the parameter-1 preceding-denominator reference comparison.

However, of these 654 motifs only **12** have minimum below 3/10. The complete list (each vertical bar separates two paths) is:

- E | O B A O; O B A O | E
- E B A O | O; O | E B A O
- O B A E | O; O | O B A E
- O | O B A O E; O B A O E | O
- O | O E B A O; O E B A O | O
- O B A O | O E; O E | O B A O

Every other motif is excluded for D≥110: its comparison determinant relative to the earlier parameter-1 reference is at least `(3/10)/(1−s) · [1+2/(2D−3)]^(D−3)>4/5` by the six-term binomial bound. At d=D−1 odd, the alternative feasible preceding comparator a0=(d−1)/2 has u0=2. Its determinant relative to the parameter-1 reference is exactly `(3D−4)(D+1)/(2D(2D−3))≤4/5` for D≥20, by multiplication and `D²−19D+20≥0`. Therefore all but the listed motifs cannot improve even this explicit preceding comparator.

The 12 low motifs admit an exact simplification. Put u=−a^(-1) mod D, v=2u mod D, q=2D−1 and K=(D/2)D(D+a)(D+1). Reversing the order of the two whole paths has no effect. The listed products are among

`L0=K(D+u)q^(D−4)`,
`L1=L0(D+2a)/(D+a)`,
`L2=K(D+v)q^(D−4)`,
`L3=L0(2D−2)/q`,
`L4=L1(2D−2)/q`.

These follow immediately from O→B cost D+a, B→A cost D+1, A→O cost D+u, A→E cost D+v, O→E cost 2D−2, E→B cost D/2+a, E leaf D/2, and ordinary leaf D. L1>L0 and L4>L3, while L3<L0. Hence the exact lower envelope of these 12 motifs (for enough ordinary representatives) is

`K q^(D−5) min{(D+u)(2D−2),(D+v)q}`.

This reduces every possible all-even rooted comparison escape for D≥110 to a single modular inverse relation and two explicit products. Small D was already checked by the rooted DP through D100; the formula can also serve as a lower relaxation there, but the all-motif exclusion bound above is only asserted for D≥110.

Exact scan of the two low-motif products through D4000: 811,155 complementary profiles, and one exact comparison of the minimum low-motif product vs the exact preceding-denominator optimum at each D. No low-motif improvement; closest ratio about 1.0953955747866857 at D136,a9,u15. Exact integer minimum numerator and denominator are recorded in `rooted_low_scan4000.json`. This does not bound every high motif below D110 and is not a proof for D>4000. The scan selects the exact minimum using integer cross products; floating ratio is a display only. Code `rooted_probe.py` and `scan_low.py` preserve the calculations.

## Next falsifiable question

Can the explicit remaining modular-inverse products be bounded for all even D by an adaptive preceding-denominator comparator, or does a denominator beyond 4000 permit a lower rooted product with an actual primitive residual? Evidence required: a proof coupling the inverse pairs modulo D and D−1, or an exact finite candidate subsequently checked for cyclic quotient, primitive residual and positive dual. Next action: seek a number-theoretic comparator bound for odd d or a structural primitive obstruction specific to the low motifs; extend the exact low-product search as a falsification control rather than claim proof from finite data.
