# The pure double-numerator-two cycle cannot beat the HIGH reference

**Group 13 mathematical research grid — exact subcase of the HIGH cycle question.** Scope: next denominator D=d+1 odd with D≥5, complementary-plus-two HIGH profile, strict diagonal witness matching, arbitrary positive shared weights, and exact cyclic augmented relation quotient. A connected component is the pure two-row directed cycle whose two deficits are both 2. No general cyclic HIGH theorem or live data.

The HIGH profile with two values 2 has its complementary special numerator D−2 and D−2 ordinary ones. The pure double-2 cycle consumes one connected component; since all deficit numerators are units modulo odd D, every component contributes at least one mod-p defect before adjoining the residual, and each leaf adds a zero-row defect. A cyclic quotient after adjoining one relation therefore permits at most one additional component, with at most one leaf.

The two cycle edge weights W₁,W₂ are positive integers. Row integrality and the strict witness x_i<D_i give
~~~text
D₁ = k₁ D − W₂,   2k₁ ≥ W₂+1,
D₂ = k₂ D − W₁,   2k₂ ≥ W₁+1.
~~~
Indeed the row congruence is 2(D_i+W_in)≡0 mod D and D is odd, and strictness requires 2D_i≥D+W_in(D−2). Hence
~~~text
det(cycle) = D₁D₂−W₁W₂
           = D[k₁k₂D−k₁W₁−k₂W₂]
           ≥ D[(D−4)k₁k₂+k₁+k₂] ≥ D(D−2).
~~~
The bound is positive for D≥5 and attained by both weights one, both k one. This is an exact determinant inequality, allowing the cycle cancellation term.

The remaining component has no exceptional h=2 row. All its ordinary and non-2 special rows obey the already proved inverse-class primitive row lower bound. Thus ordinary/non-2 unit reductions and the weighted cycle cut theorem apply to it. If it is cyclic, cut a cycle edge entering a row with attached tree when present, otherwise any edge; this reduces determinant and yields a rooted topology with at most one leaf, hence a single path. If it is already rooted it is a path. This comparison is purely arithmetic and need not preserve cyclic quotient. The remaining path has length D−1, one special numerator b=D−2, and D−2 ordinary ones. Its diagonal minimum is h=1 row followed by b: D+2; b followed by ordinary: D+(D+1)/2 (because −(D−2)^(-1)=(D+1)/2 mod D); any other nonterminal ordinary 2D−1; terminal D. Placing b in the interior minimizes the product, because both special adjacency values are less than 2D−1 for D≥5. The minimum is
~~~text
P_path = D(D+2)(3D+1)/2 · (2D−1)^(D−4).
~~~
Consequently total determinant divided by D is at least
~~~text
m ≥ D(D−2)(D+2)(3D+1)/2 · (2D−1)^(D−4).
~~~
This strictly exceeds the known denominator-d reference upper bound at d=D−1 using complementary parameter a=1:
~~~text
M_ref ≤ (D−1)D²(2D−3)^(D−3).
~~~
To prove the strict comparison, use (1+2/(2D−3))^(D−4)≥1+2(D−4)/(2D−3). After multiplying positive denominators the required difference is
~~~text
(D²−4)(3D+1)(4D−11) − 2(D−1)D(2D−3)²
= 4t^4+83t³+544t²+1349t+1064 > 0,  t=D−5≥0.
~~~
Thus even this exceptional cycle, which cannot always be cut to a lower-product terminal path locally, does not beat the valid prior construction. Its small-coefficient D=3 case is not covered.

The verifier independently enumerates bounded positive edge weights and diagonal increments, every location of the remaining special numerator in the comparison path, and exact polynomial inequalities. This is one subcase; a cycle entering an exceptional branching row still requires separate parity/cap analysis.

## Next falsifiable question

When an exceptional numerator-2 row has both a cycle incoming edge and attached-tree children, can the cycle be cut without losing the determinant lower bound after the parity-dependent unary comparison? The hard odd-D case has an even-numerator deleted cycle child and only odd retained tree children. Required evidence: a local inequality controlling that parity loss with another row's savings, or an explicit valid weighted cyclic undershoot. Next action: enumerate the exact local branch weights and neighboring deficits, then check the whole minimal block product, not merely a single row difference.

## Appendix: exact bounded checks

~~~python
import math,json,itertools
from collections import Counter
S=Counter()
for D in range(5,82,2):
    for W1,W2 in itertools.product(range(1,16),repeat=2):
        k1=(W2+2)//2;k2=(W1+2)//2
        for i,j in itertools.product(range(2),repeat=2):
            a=k1+i;b=k2+j;D1=a*D-W2;D2=b*D-W1
            assert 2*D1>=D+W2*(D-2) and 2*D2>=D+W1*(D-2)
            det=D1*D2-W1*W2
            assert det==D*(a*b*D-a*W1-b*W2) and det>=D*((D-4)*a*b+a+b)>=D*(D-2)
            S['double2_determinants']+=1
    # independent enumeration of b=D-2 in every position of remaining path
    n=D-1;best=None
    for i in range(n):
        h=[1]*n;h[i]=D-2
        di=[D+(-h[j+1]*pow(h[j],-1,D))%D for j in range(n-1)]+[D]
        p=math.prod(di);best=p if best is None else min(best,p)
    target=D*(D+2)*((3*D+1)//2)*(2*D-1)**(D-4)
    assert best==target
    m=(D-2)*target
    d=D-1;upper=d*D*D*(2*D-3)**(D-3)
    t=D-5
    poly=4*t**4+83*t**3+544*t*t+1349*t+1064
    assert poly==(D*D-4)*(3*D+1)*(4*D-11)-2*(D-1)*D*(2*D-3)**2 and poly>0
    assert m>upper;S['remaining_path_minima']+=1
print(json.dumps(dict(S),indent=2))
~~~

~~~json
{
  "double2_determinants": 35100,
  "remaining_path_minima": 39
}
~~~
