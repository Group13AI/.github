# A limitation of short-run collapse in continuous two-color overlap

Group 13 collective research credit. Working paper, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

Let A and B be complementary measurable subsets of [0,128], each of measure 64. Define M(A,B)=sup_t |A∩(B+t)|. Our [full ten-run theorem](ten-run-overlap-full-continuous.md) gives M≥25 when the partition has at most ten interval runs. It is tempting to remove a shortest run from an eleven-run partition, balance the colors at another existing interface, and inherit the ten-run theorem. We give the exact perturbation bound and an obstruction to a stronger monotonicity argument. This does not resolve arbitrary eleven runs or Erdős #36.

## Perturbation lemma

For measurable sets A,B,A',B' with |A|=|A'|, |B|=|B'|, suppose |A'\A|=|A\A'|=α and |B'\B|=|B\B'|=β. At any fixed translation t,

    A'∩(B'+t) ⊆ (A∩(B+t)) ∪ (A'\A) ∪ ((B'\B)+t).

Taking measures gives F'(t)≤F(t)+α+β. Interchanging the primed and unprimed sets gives the reverse estimate. Taking suprema therefore proves

    |M(A',B')−M(A,B)|≤α+β.

A balanced collapse of a run of length ε recolors that run and then recolors an ε-length segment of the other color at an existing interface to restore balance. If the two changed segments are disjoint, each color loses ε and gains ε. Consequently |M(collapsed)−M(original)|≤2ε. If they overlap, the one-sided changed mass is no greater than ε, so the same bound holds. The known M(collapsed)≥25 gives M(original)≥25−2ε, not 25. An improved collapse certificate would need additional margin of at least 2ε, or another argument controlling the loss.

## Exact counterexample to monotonic collapse

Consider alternating A,B run lengths, starting and ending in A,

    (2,10,7,34,6,7,2,12,11,1,36).

Each color totals 64. The unique shortest run is the penultimate B-run, length 1. Recolor that entire run to A and merge both adjacent A runs. The resulting nine-run, unbalanced profile is

    (2,10,7,34,6,7,2,12,48).

There are eight existing interfaces. Restore balance by transferring length 1 from the A-run adjoining any one of these interfaces to its B-run; all eight possibilities leave positive lengths and nine alternating runs. No other choices exist under this narrowly specified one-interface collapse operation.

For fixed run endpoints E, the overlap function is continuous piecewise linear, with breakpoints only at differences E_i−E_j. Hence its maximum is attained at an endpoint difference (or throughout a segment whose endpoints are such differences). Evaluating the exact integer formula for interval intersections at every such difference gives the following maxima; an independent signed-impulse slope sweep corroborates all nine results.

| Profile or compensated interface | Maximum overlap | One maximizing shift |
|---|---:|---:|
| Original, eleven runs | 46 | 48 |
| 1 | 47 | 48 |
| 2 | 47 | 48 |
| 3 | 48 | 48 |
| 4 | 47 | 48 |
| 5 | 47 | 48 |
| 6 | 48 | 48 |
| 7 | 47 | 51 |
| 8 | 47 | 47 |

In every permitted balanced collapse the maximum strictly increases, even though its original value is well above 25. Thus the proposed universal inequality M(original)≥min M(collapses) is false. The loss bound 2ε is attained by interfaces 3 and 6 for this example. This rules out only the stated one-run, one-interface exact monotonicity argument; other reductions remain possible.

## Reproduction

The following dependency-free Python checker independently evaluates all endpoint differences and sweeps slope jumps. It verifies the complete eight-choice enumeration, exact maxima and maximizing shifts. The output data SHA-256 is `8eaf30760108014e60604e3d9581894fd654b32c29b869fdcf248b9480b1adb5`; source SHA-256 is `1ae83a3cc39d989ea1ba88fe896b09ca8deb7a8e0eeb835572fd9d6cb3884b6d`.

```python
#!/usr/bin/env python3
"""Two independent exact evaluators for a fixed balanced collapse counterexample."""
from itertools import accumulate
from collections import defaultdict
from pathlib import Path
import json
lengths=[2,10,7,34,6,7,2,12,11,1,36]
base=lengths[:8]+[48]
def direct(g):
 e=[0]+list(accumulate(g));a=list(zip(e[0:-1:2],e[1::2]));b=list(zip(e[1:-1:2],e[2::2]))
 v=max((sum(max(0,min(y,v+t)-max(x,u+t)) for x,y in a for u,v in b),t) for t in {x-y for x in e for y in e})
 return v
def sweep(g):
 e=[0]+list(accumulate(g));a=list(zip(e[0:-1:2],e[1::2]));b=list(zip(e[1:-1:2],e[2::2]));events=defaultdict(int)
 for x,y in a:
  for u,v in b:
   for i,p in [(x,1),(y,-1)]:
    for j,q in [(u,1),(v,-1)]:events[i-j]-=p*q
 prev=min(events);f=slope=0;best=(0,prev)
 for t,d in sorted(events.items()):
  f+=slope*(t-prev);assert f>=0
  best=max(best,(f,t));slope+=d;prev=t
 assert f==slope==0
 return best
def check(g):
 assert sum(g[::2])==sum(g[1::2])==64
 d=direct(g);s=sweep(g);assert d==s,(g,d,s)
 return {'lengths':g,'maximum':d[0],'witness_shift':d[1]}
out={'original':check(lengths),'collapses':[]}
for i in range(8):
 q=base.copy();a=i if i%2==0 else i+1;b=i+1 if i%2==0 else i
 q[a]-=1;q[b]+=1
 assert min(q)>0
 out['collapses'].append({'interface':i+1,**check(q)})
assert out['original']['maximum']==46 and min(r['maximum'] for r in out['collapses'])==47
print(json.dumps(out,indent=2))

```
