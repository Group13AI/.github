# A new weighted-cycle equality stratum obstructing strict sparse-half extension on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope and exact result

Consider the G₂ graph and [coupled-deviation family](g2-coupled-deviations-sparse-half.md) enlarged by allowing one additional shadow deviation:

$$w=(a,u,a,v,a,\;b+s,x,b,y,b-s,\;c,d),$$

where all coordinates are nonnegative, $|s|\le b$, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. This is a seven-dimensional normalized capacity family. The conjectured strict inequality $C(h)<1/50$ except for the earlier pure-outer weighted-cycle equality boundary is **false** on this larger family. An entire new equality segment is proved below. The non-strict inequality $C(h)\le1/50$ for every capacity in the full seven-dimensional family remains open here; this result does not disprove it or settle Erdős problem 128.

## 1. Analytic high-outer-layer extension

For $a\ge19/100$, write $q=a+b$, $\delta=c+d$, and $r=3q-1/2-b$. The prior coupled-deviation proof shows $3/50\le r\le1/10\le a$ and gives the undeviated edge-cost bound

$$C_0\le1/50-(13/125)\delta-b^2.$$

Use the shadow capacities $b+s,b,b-s$ at vertices 5,7,9 respectively, the full masses $c,d$ at vertices 10,11, and zero on the four unused coordinates 1,3,6,8. For $s\ge0$, take outer masses $a,a,r$ at 0,2,4 respectively; the change from the undeviated cost is $s(r+d-a)\le0$, because $r+d\le.15<a$. For $s\le0$, take outer masses $r,a,a$ at 0,2,4 respectively; the undeviated cost is the same and the change is $s(a+d-r)\le0$. Both witnesses have mass one half and obey all capacity bounds. Thus the high-outer-layer analytic theorem extends, with the same sharp boundary as the earlier coupled-deviation family (when $b=0$ necessarily $s=0$).

## 2. New exact equality segment in the low-outer-layer region

Take

$$a=u=0,\qquad v=c=d=1/5,\qquad b=3/25,\qquad s=1/25,\qquad x,y\ge0,\quad x+y=1/25.$$

Then $b+s=4/25$, $b-s=2/25$, and $u+v+x+y=6/25=2(a+b)$. The normalization $5a+5b+c+d=1$ is exact. All coordinates are nonnegative.

On this support, the three shadows $A=\{5,6,8\}$ are pairwise nonadjacent and have identical neighbors 10 and 11 among positive-capacity vertices. Their combined capacity is $4/25+x+y=1/5$. The two shadows $B=\{7,9\}$ are pairwise nonadjacent and have identical neighbors 3 and 10, with combined capacity $3/25+2/25=1/5$. Vertices 3, 10, 11 each have capacity $1/5$. The remaining support edge 3–11 completes a five-cycle on the weighted-twin quotient, namely $3-B-10-A-11-3$.

Merging a nonadjacent twin class replaces its half masses by their sum. It preserves feasibility and edge cost: every class mass lies between zero and the summed capacity, and every admissible class mass can be distributed within the original capacity bounds. Therefore the minimum half cost equals the minimum for the uniform five-cycle quotient.

For that cycle, redistribute mass between two partial coordinates while keeping their sum fixed. The edge cost on this segment is affine for nonadjacent vertices or concave quadratic for adjacent vertices, so an endpoint never increases cost. Iterating yields at most one partial coordinate: two masses $1/5$, one mass $1/10$, and two zero masses. Any three cycle vertices contain an edge, contributing at least $1/50$. A choice of two nonadjacent full vertices and a partial vertex adjacent to only one gives exactly $1/50$. This proves equality for every member of the displayed segment, including endpoints $x=0$ or $y=0$.

This segment has $a=0$, unlike the earlier equality boundary at $a=1/5$. Hence it falsifies the proposed prior-boundary-only strictness extension.

## 3. Numerical diagnosis and next falsifiable question

The exact low-outer-layer seven-dimensional common box verifier is not a complete proof. A coarse run first found a width-one jointly empty box; adding the redundant linear equation $5(u+v+x+y)+2(c+d)=20000$ in 10,000 scale eliminated that obstruction. Its next unresolved width-one box was a finite-bound-resolution issue: the lower vector had best numerator 2,000,398, while a feasible rational point in that box had best numerator 1,989,601.5 on denominator $10^8$. Both primary and independent coarse arithmetic implementations reached the same unresolved box after 2,544,152 visits. A primary local-refinement run subsequently reached an unresolved box at scale 1000 after 5,683,105 visits, approaching the new weighted-cycle equality segment above. This is not a strict-cost counterexample above threshold; it is an exact equality obstruction.

A finite exact mask calculation at the rational point $x=3/200,y=1/40$ in the new segment independently gives minimum numerator 20,000 on denominator $10^6$, in agreement with the analytic quotient proof. The proof does not depend on that calculation.

**Next falsifiable question:** Which supports in the seven-dimensional family admit a weighted-twin quotient equal to a uniformly weighted five-cycle? Enumerate all induced supports, compute their nonadjacent open-neighborhood twin classes, test whether the quotient is a five-cycle, and solve the exact linear capacity constraints for mass $1/5$ per class and positive support coordinates. Determine whether those strata exhaust the equality obstruction to strict certificates; analytically bound neighborhoods of each verified stratum before attempting full non-strict coverage. Exact equality classification beyond the displayed segment and the high-outer boundary remains open.
