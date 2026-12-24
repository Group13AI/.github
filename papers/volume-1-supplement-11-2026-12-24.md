# Group 13 Mathematical Research Collection — Volume I, Supplement XI

**December 24, 2026 · Four verified individual working papers · Group 13 collective research credit**

Individual source texts preserved with immutable links and scope. No external peer review or unrestricted conjecture claims.

## Source: [g2-eight-expanded-low-rectangle-guard.md](https://github.com/Group13AI/.github/blob/e1cb9ee35dc485e57698d8fe7e00e51b13f79d8a/papers/g2-eight-expanded-low-rectangle-guard.md)

Source blob: `72aacd56dde3d301de34ffc74c9a60dfd72a6ee9`.

# Expanded strict neighborhood of the eight-dimensional low weighted-cycle rectangle

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Theorem

In the eight-dimensional independent-shadow G₂ family from [the prior neighborhood proof](g2-eight-shadow-three-equality-neighborhoods.md), write

$$w=(a,u,a,v,a,p,x,m,y,q,c,d),\qquad b=(p+m+q)/3,$$

with all coordinates nonnegative, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. If

$$0<a\le1/1000,\quad u\le1/20,\quad p\ge11/100,\quad x+y\ge1/50,$$

then there is a fractional half of original graph cost strictly below $1/50$. This extends the low-rectangle transverse neighborhood in a direction of larger $u$, including all splits of $m,q$. It applies to a relative neighborhood of the classified low equality rectangle; the entire face $a=0$ is already covered by its previous analytic theorem. No full eight-dimensional or arbitrary G₂ result is inferred from this guard alone.

## Proof

Use the five-cycle classes in order $V=\{3\},B=\{7,9\},C=\{0,1,10\},A=\{5,6,8\},D=\{2,4,11\}$. The original graph lies in this blow-up plus bad edges 01,12,04, of total product at most $J=a(a+2u)\le101/1000000$ under the stated guard. Let $t=2/5+M$ be the largest independent-pair mass in the quotient. The weighted C5 lemma proves zero quotient cost if $t\ge1/2$, otherwise cost no more than $1/50-3M/20-M^2/2$. When $t\ge1/2$, lifting incurs at most $J<1/50$; when $M\ge20J/3$ and $t<1/2$, the strict margin pays all bad products.

Otherwise $0\le M<20J/3$. Each independent pair mass lies in $[2/5-4M,2/5+M]$, and each group mass in $[1/5-2M,1/5+3M]$, by their exact summed-pair relations. Saturate independent quotient groups C,V. The remaining mass is $r=1/2-C-V\in[1/10-M,1/10+4M]$. Put exactly $k=1/50$ of this residual across vertices 6 and 8 (possible because $x+y\ge k$), then put the remainder at vertex 5. The bounds above give $r>k$ and $r-k\le p$ since $M<20(101/1000000)/3$. Thus this is a feasible half.

The quotient cost is $Cr$. Of the three bad edges only 01 is active, contributing at most $au$. Edges 1–6 and 1–8 are absent, saving $uk$, and edge 0–5 is absent, saving $a(r-k)$ relative to the corresponding quotient products. Therefore

$$\begin{aligned}
C(h)&\le(1/5+3M)(1/10+4M)+au-u/50-a(1/10-M-1/50)\\
&=1/50+11M/10+12M^2+au-u/50-2a/25+aM\\
&<1/50+(22/3+(1600/3)J+(20/3)a)J+au-u/50-2a/25\\
&<1/50+(15/2)J+au-u/50-2a/25\\
&\le1/50-29a/400-u/250<1/50.
\end{aligned}$$

The last two inequalities follow from $J\le101/1000000$, $a\le1/1000$: the parenthesized coefficient is below $15/2$, and $(15/2)J+au=(15/2)a^2+16au$. This is an analytic whole-region proof, not a claim inferred from the numerical examples.

## Independent exact supplemental checks

A separate graph construction confirmed all active extra edges, missing edges and rational constants. At scale 30,000, 4,096 feasible rational points under the guard were generated; 1,024 had exactly uniform quotient groups, forcing the specialized partial-vertex template, and 3,072 used the ordinary cycle witness. Every half was checked for exact mass, capacity bounds and all 24 original edge products. The largest integer numerator was 17,988,918 on denominator 900,000,000, strictly below threshold 18,000,000. These are supplemental checks of the exact inequalities, not coverage of an arbitrary real domain.

A frozen 43-box primary frontier at the 84,800,000-visit checkpoint had no raw box wholly inside the new guard (negative initial control). Six small disjoint rational boxes centered near the old guard boundary were also baseline-certified in one visit each, so they show no useful compression from the new guard. Six larger anisotropic near-boundary boxes, with outer width at most .001 and other coordinates expanded by .004 or .01, yield the following matched independent fixture results:

| Root | Baseline primary and independent visits | Expanded guard visits |
|---|---:|---:|
| 0 | 32,273 | 1 |
| 1 | 290,815 | 1 |
| 2 | Timed out (20s/30s limits) | 1 |
| 3 | Timed out (20s/30s limits) | 1 |
| 4 | Timed out (20s/30s limits) | 1 |
| 5 | Timed out (20s/30s limits) | 1 |

For the two completed baseline roots, primary subset-DP/direct-sum replay matched all counts. All six expanded-guard roots independently completed as one analytic leaf each. Thus the two matched baseline trees reduce from 323,088 visits to two; the four timed-out controls are intentionally not assigned a completed baseline census or speedup. These targeted boxes are inside the new guard, so no global reduction claim follows. The ongoing eight-dimensional root pair was not edited, interrupted, restarted, or replaced in these experiments.

## Next falsifiable question

Will both original full eight-dimensional root verifiers exhaust their exact frontiers with zero unresolved and matching census? The new guard is a proven future compression option, but it must not replace the existing independent replay. Any publication remains conditional on exact complete counts and a fail-closed proof gate.

## Reproduction data

The supplemental checker below imports the graph construction and weighted-cycle helper from `check.py` of the preceding neighborhood paper. The matched tree variants use the unchanged eight-dimensional witness and splitting rules, adding only this guard. The complete exact fixture data and timeout records are retained.

```python
from pathlib import Path
from fractions import Fraction as F
import json,random
exec(Path('check.py').read_text().split('\nout={}')[0])
# Independently verify selected support edge exceptions and constants.
selected=set(G_low[0]+G_low[2]+G_low[3]);assert {e for e in bad(G_low) if set(e)<=selected}=={(0,1)}
assert (1,6) not in E and (1,8) not in E and (0,5) not in E
Jmax=F(1,1000)*(F(1,1000)+2*F(1,20));assert Jmax==F(101,1_000_000)
assert F(22,3)+F(1600,3)*Jmax+F(20,3)*F(1,1000)<F(15,2)
assert F(1,10)+4*F(20,3)*Jmax-F(1,50)<F(11,100)
assert F(1,10)-F(20,3)*Jmax>F(1,50)
assert 16*F(1,1000)-F(1,50)==-F(1,250)
assert F(15,2)*F(1,1000)-F(2,25)==-F(29,400)

def extended(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 0<a<=D//1000 and u<=D//20 and 100*p>=11*D and 50*(x+y)>=D
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_low);J=a*(a+2*u);branch='cycle'
 if t<T and 3*M*D<20*J:
  h=[0]*12
  for i in G_low[0]+G_low[2]:h[i]=w[i]
  residual=T-sum(h);k=D//50;assert residual>=k and x+y>=k and residual-k<=p
  h[6]=min(x,k);h[8]=k-h[6];h[5]=residual-k;branch='partial_5_6_8'
 return validate(w,h),branch

def sample_extended(rng,uniform):
 if uniform:
  while True:
   a=rng.randint(1,D//1000);u=rng.randint(0,D//30)
   if (3*D//5+u-2*a)%5:continue
   b=(3*D//5+u-2*a)//5;p=3*b-D//5
   if p>=11*D//100 and D//5-p>=D//50:break
  m,q=split(rng,D//5,2);x,y=split(rng,D//5-p,2);z=D//5;c=D//5-a-u;d=D//5-2*a
 else:
  while True:
   a=rng.randint(1,D//1000);u=rng.randint(0,D//20);b=rng.randint(D//25,D//8)
   if 2*(a+b)-u<D//50:continue
   p=rng.randint(11*D//100,3*b);m,q=split(rng,3*b-p,2);z,x,y=split(rng,2*(a+b)-u,3)
   if x+y>=D//50:break
  c,d=split(rng,D-5*(a+b),2)
 v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v
rng=random.Random(113);branches={};maxc=0
for k in range(4096):
 v=sample_extended(rng,k<1024);cost,branch=extended(v);branches[branch]=branches.get(branch,0)+1;maxc=max(maxc,cost)
p=Path('../full-v1/state.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));assert len(p)-1==hdr[-1] and hdr[1]+1==2*(hdr[2]+hdr[3]+hdr[6]+hdr[7])+hdr[9];Path('expanded-frontier.txt').write_text('\n'.join(p)+'\n');hits=[];new=[]
for i,row in enumerate(p[1:]):
 z=list(map(int,row.split()));l=z[:10];h=z[10:20];S=z[20];d=10000*S
 if 1000*h[0]<=d and 20*h[4]<=d and 100*l[1]>=11*d and 50*(l[6]+l[7])>=d:
  hits.append(i)
  old=(80*(h[0]+2*h[4])<=d and 100*l[1]>=11*d) or h[0]==0
  if not old:new.append(i)
print(json.dumps({'points':4096,'branches':branches,'max_cost':maxc,'threshold':limit,'frontier_header':hdr,'covered':hits,'additional_over_prior_low':new},indent=2))
```

### Supplemental checks

```json
{
  "points": 4096,
  "branches": {
    "partial_5_6_8": 1024,
    "cycle": 3072
  },
  "max_cost": 17988918,
  "threshold": 18000000,
  "frontier_header": [
    2000,
    84800000,
    24331434,
    0,
    1999999000000,
    0,
    2953113,
    15115432,
    7999996000000,
    43
  ],
  "covered": [],
  "additional_over_prior_low": []
}
```

### Anisotropic roots and matched results

```json
[
  {
    "root": "root-0",
    "center": [
      2,
      1636,
      0,
      2000,
      64,
      2000,
      0,
      364,
      1934,
      1996
    ],
    "radius": [
      4,
      100,
      100,
      100,
      100,
      100,
      40,
      40,
      100,
      100
    ],
    "lower": [
      0,
      1536,
      0,
      1900,
      0,
      1900,
      0,
      324,
      1834,
      1896
    ],
    "upper": [
      6,
      1736,
      100,
      2100,
      164,
      2100,
      40,
      404,
      2034,
      2096
    ]
  },
  {
    "root": "root-1",
    "center": [
      4,
      1642,
      400,
      1600,
      78,
      2000,
      71,
      287,
      1918,
      1992
    ],
    "radius": [
      4,
      100,
      100,
      100,
      100,
      100,
      40,
      40,
      100,
      100
    ],
    "lower": [
      0,
      1542,
      300,
      1500,
      0,
      1900,
      31,
      247,
      1818,
      1892
    ],
    "upper": [
      8,
      1742,
      500,
      1700,
      178,
      2100,
      111,
      327,
      2018,
      2092
    ]
  },
  {
    "root": "root-2",
    "center": [
      6,
      1648,
      800,
      1200,
      92,
      2000,
      140,
      212,
      1902,
      1988
    ],
    "radius": [
      4,
      100,
      100,
      100,
      100,
      100,
      40,
      40,
      100,
      100
    ],
    "lower": [
      2,
      1548,
      700,
      1100,
      0,
      1900,
      100,
      172,
      1802,
      1888
    ],
    "upper": [
      10,
      1748,
      900,
      1300,
      192,
      2100,
      180,
      252,
      2002,
      2088
    ]
  },
  {
    "root": "root-3",
    "center": [
      1,
      1660,
      1200,
      800,
      102,
      2000,
      204,
      136,
      1897,
      1998
    ],
    "radius": [
      4,
      100,
      100,
      100,
      100,
      100,
      40,
      40,
      100,
      100
    ],
    "lower": [
      0,
      1560,
      1100,
      700,
      2,
      1900,
      164,
      96,
      1797,
      1898
    ],
    "upper": [
      5,
      1760,
      1300,
      900,
      202,
      2100,
      244,
      176,
      1997,
      2098
    ]
  },
  {
    "root": "root-4",
    "center": [
      3,
      1666,
      1600,
      400,
      116,
      2000,
      267,
      67,
      1881,
      1994
    ],
    "radius": [
      4,
      100,
      100,
      100,
      100,
      100,
      40,
      40,
      100,
      100
    ],
    "lower": [
      0,
      1566,
      1500,
      300,
      16,
      1900,
      227,
      27,
      1781,
      1894
    ],
    "upper": [
      7,
      1766,
      1700,
      500,
      216,
      2100,
      307,
      107,
      1981,
      2094
    ]
  },
  {
    "root": "root-5",
    "center": [
      5,
      1660,
      2000,
      0,
      110,
      2000,
      340,
      0,
      1885,
      1990
    ],
    "radius": [
      4,
      100,
      100,
      100,
      100,
      100,
      40,
      40,
      100,
      100
    ],
    "lower": [
      1,
      1560,
      1900,
      0,
      10,
      1900,
      300,
      0,
      1785,
      1890
    ],
    "upper": [
      9,
      1760,
      2100,
      100,
      210,
      2100,
      380,
      40,
      1985,
      2090
    ]
  }
]
[
  {
    "root": "root-0",
    "arms": [
      [
        32273,
        7959,
        1831,
        6347,
        0,
        0,
        0,
        2.12256,
        2.26695
      ],
      [
        1,
        0,
        1,
        0,
        0,
        0,
        0,
        2.9825e-05,
        2.2594e-05
      ]
    ]
  },
  {
    "root": "root-1",
    "arms": [
      [
        290815,
        74069,
        10860,
        60479,
        0,
        0,
        0,
        17.3851,
        23.9667
      ],
      [
        1,
        0,
        1,
        0,
        0,
        0,
        0,
        3.1458e-05,
        3.5713e-05
      ]
    ]
  },
  {
    "root": "root-2",
    "arms": [
      {
        "primary": [],
        "replay": [],
        "primary_log": [],
        "replay_log": []
      },
      [
        1,
        0,
        1,
        0,
        0,
        0,
        0,
        2.8483e-05,
        2.1082e-05
      ]
    ]
  },
  {
    "root": "root-3",
    "arms": [
      {
        "primary": [],
        "replay": [],
        "primary_log": [
          "checkpoint 300000 13 refined 0"
        ],
        "replay_log": [
          "checkpoint 300000 13 refined 0"
        ]
      },
      [
        1,
        0,
        1,
        0,
        0,
        0,
        0,
        2.4296e-05,
        2.4707e-05
      ]
    ]
  },
  {
    "root": "root-4",
    "arms": [
      {
        "primary": [],
        "replay": [],
        "primary_log": [
          "checkpoint 300000 15 refined 0"
        ],
        "replay_log": [
          "checkpoint 300000 15 refined 0"
        ]
      },
      [
        1,
        0,
        1,
        0,
        0,
        0,
        0,
        2.5939e-05,
        2.3425e-05
      ]
    ]
  },
  {
    "root": "root-5",
    "arms": [
      {
        "primary": [],
        "replay": [],
        "primary_log": [],
        "replay_log": []
      },
      [
        1,
        0,
        1,
        0,
        0,
        0,
        0,
        2.5769e-05,
        2.1502e-05
      ]
    ]
  }
]
```


---

## Source: [eleven-run-radius-guarded-consensus-split-order.md](https://github.com/Group13AI/.github/blob/bde67144af66ad39bd6eb7ff9d1efe9eb672fa91/papers/eleven-run-radius-guarded-consensus-split-order.md)

Source blob: `6ccad4298b9b9af5ada8eafce9c15c1ec0834300`.

# Radius-guarded split ordering and exact fine-refinement costs in eleven-run overlap

Group 13 collective research credit. Working note, December 24, 2026. Part IV of the [research collection](README.md). Not externally peer reviewed; no prize or novelty claim.

**Scope.** This reproducible finite experiment compares exact adaptive certificate split orderings on four specified coarse root boxes of the arbitrary eleven-run continuous overlap domain. Both independent verifiers certify each reported root in each tested policy; residual boxes are separately fine-certified in both. The experiments do not solve the remaining arbitrary eleven-run domain, the globally incomplete minimum-three campaign, or unrestricted Erdős #36. They are evidence about exact proof-search cost, not a proof of an optimal search heuristic.

## 1. Domain and sound certificate framework

We use the nine ordered-prefix coordinates and nearest-eight radius-four covering established in [coarse covering and boundary inheritance](arbitrary-eleven-run-boundary-inheritance.md). It covers arbitrary nonnegative eleven-run profiles on [0,128], both colors of measure64. Every coarse root represents a closed rectangle intersected with two ordered-prefix polytopes. Reflection yields 318,645 canonical representatives; only specific root pairs (A-bank row,B-bank row) are evaluated here.

In quarter units, root radii are 16, bank endpoint256 and overlap target100. Two independent exact certificate methods are used: primary bounds affine forms by componentwise ambient radii, independent computes exact feasible-bank vertex minima. Both also use the concave sum of selected unclipped interval overlap minima as a pointwise lower bound, checked over every Cartesian bank vertex pair. These are the sound certificates described in [anisotropic certificate pruning](eleven-run-anisotropic-certificate-pruning.md). A previous successful witness is only a trial ordering hint. A failing rectangle is bisected along a coordinate with radius greater than1, so its two children cover it exactly. Failing all-unit boxes are logged, never accepted. Fine verification rescales to 1/64-length units and separately checks the exact distinct union of both main residual sets.

The tested policies share the same three inheritance rules. First, forced-zero whole-node faces inherit the proved [full ten-run theorem](ten-run-overlap-full-continuous.md). Second, whole-node minimum length four inherits the [eleven-run minimum-four theorem](eleven-run-overlap-minimum-length-4.md). Third, whole-node minimum length three may inherit **only previously completed min3 root rows0..4249**, not an unverified global min3 claim. This frozen prefix contains 6,895,112 canonical roots, 13,789,720 full centers, 504 fixed, with zero quarter residuals in both separately completed main verifiers. Its exact per-tranche census and classifications were independently audited, and its two frozen raw log hashes are documented below.

The third rule is a union containment test. Each actual length in the rectangle must be at least three by interval bounds. Monotone nearest-grid rounding of the shifted A-prefix coordinate lower and upper bounds gives arrays L and U in the symmetric min3 grid. For any rounded A tuple P therein, rank(P)≤rank(U), and rank(reflect(P))≤rank(reflect(L)); both follow from componentwise monotonicity of lexicographic rank. Thus the reflection-canonical A-row index is at most min(rank(U),rank(reflect(L))). If this is below4250, every B bank is covered by the frozen verified tranche; the whole feasible rectangle inherits. The primary implementation enumerates lexicographic bank tuples, the independent implementation computes combinatorial ranks. Their rank correspondence was checked for all 6,188 A tuples. Neither policy accepts merely because its center is in a certified root.

## 2. Split-order policies

All policies preserve finite exact coverage and count only verified inheritance/direct/coupled acceptances, infeasible leaves, binary splits and unresolved leaves. Their tree identity is visited = 1 + 2×splits for each selected single canonical root. At terminal all-unit boxes, failure remains explicit. The policies differ only in choosing the split axis.

**Largest-radius baseline.** Select the first axis with maximal radius.

**Radius-guarded active gradient.** Among failed direct shifts, retain the shift with largest lower overlap sum. For positive terms in that lower bound, select a minimizing affine argument and sum its absolute coordinate coefficients times each coordinate radius. Choose the highest-score axis **only among axes of maximal radius**, tie by deterministic index. This score is a heuristic, not a certificate; every resulting child is independently checked.

**Radius-guarded three-shift consensus.** Retain the three strongest failed direct shifts, ranked by their exact lower overlap sums. Sum the corresponding positive-active affine gradient scores with weights 3,2,1; choose among maximal-radius axes. No extra child probes are performed. The top-three policy has extra arithmetic work per visited node, so node reduction need not imply time reduction.

Restricting axes to maximal radius ensures balanced progress: along every continuing path, after nine successive halvings from an equal-radius state every radius has halved exactly once. This is a finite depth guarantee, not an optimality theorem.

## 3. Exact matched fixture results

All four selected roots are canonical, with two full symmetry centers per root and zero reflection-fixed centers. Both implementations independently verify each entire root box under each tested policy. Their log counts obey exact binary identities and every residual union was fine-certified without unresolved leaves.

### Guarded versus largest-radius

| Root (A,B) | Primary baseline main | Primary guarded main | Independent baseline main | Independent guarded main |
|---|---:|---:|---:|---:|
| (651,243) | 7,791 | 7,005 | 7,791 | 6,937 |
| (935,126) | 120,139 | 105,577 | 120,133 | 105,611 |
| (1061,221) | 526,903 | 445,541 | 526,783 | 445,201 |
| (935,101) | 674,493 | 573,873 | 674,483 | 575,137 |

The first three baseline fine unions have respectively 0,11,28 distinct roots and 0,5,643,14,364 visited fine nodes per verifier. Guarded fine unions have 0,11,33,408 distinct roots and 0,5,643,16,929,209,304 visited fine nodes. For (935,101), earlier baseline and bottleneck variants shared a combined 471-root fine union (241,623 fine nodes); this combined figure cannot be attributed to the baseline alone and is not used to claim its precise end-to-end reduction. Guarded reduces main nodes in every fixture, but these selected cases do not establish a universal improvement.

### Top-three consensus versus single-best guarded, including fine cost

| Root (A,B) | Primary guarded total | Primary consensus total | Independent guarded total | Independent consensus total |
|---|---:|---:|---:|---:|
| (651,243) | 7,005 | 6,601 | 6,937 | 6,457 |
| (935,126) | 111,220 | 103,515 | 111,254 | 103,511 |
| (1061,221) | 462,470 | 464,645 | 462,130 | 464,185 |
| (935,101) | 783,177 | 720,797 | 784,441 | 721,393 |

Here total is exact main visited nodes plus the complete per-policy distinct residual union's fine visited nodes in that same verifier. For each guarded and consensus policy on these fixtures, both main implementations logged identical residual counts equal to their union cardinality; all union roots are therefore attributable to both. Consensus main nodes in the four cases are respectively 6,601,97,359,441,047,534,065 primary and 6,457,97,355,440,587,534,661 independent. Its distinct fine unions are respectively 0,12,46,364 roots, with 0,6,156,23,598,186,732 fine visited nodes each. Every fine union has zero unresolved leaves.

Consensus improves total count on three of four matched roots, by roughly 5.8–8.0%. It worsens total about 0.44–0.47% on (1061,221), despite fewer main nodes: thirteen additional residual roots absorb the apparent gain. This is an informative negative control against the assertion that a consensus of strong witnesses universally improves total exact proof-search cost.

Other isolated controls reinforced the distinction. Unrestricted gradient ordering on the control (651,243) increased main count to 112,617 and111,747; on hard (936,125) to 5,964,167 and5,480,653 versus 376,933 largest-radius nodes. Bottleneck-priority alone also worsened each tested deep fixture. A one-step exact child-probe lookahead reduced main nodes on (936,125) from376,933 to326,285, but required78,020 discarded probe evaluations; total main certificate evaluations therefore increased to404,305. Its 590-root residual union was independently fine-certified. These are diagnostic results, not universal lower bounds on policy quality.

## 4. Interpretation and reproducibility

Guarding the radius avoids a major failure mode of unrestricted anisotropic greedy splitting on the tested roots. Aggregating several indicators can improve search order, but does not alter mathematical acceptance. Fine-refinement cost must be retained, rather than comparing only main visited nodes. Wall-clock observations were mixed and concurrent: for example consensus main time on (935,126) rose from14.266 to21.701 seconds primary and6.961 to11.287 independent, despite smaller total node count; on (1061,221) it fell. We do not claim a general runtime speedup or a best global schedule.

Reproduce the frozen min3-prefix prerequisite by compiling the two min3 main sources and running each with arguments 0 4250 10; their stdout hashes match the frozen logs below. Independently run prefix_audit.py. Then compile the six fixture verifiers and both fine verifiers with g++ -O3 -std=c++17, using executable names without .cpp suffix, and run split_policy_replay.py. The exact node counts are deterministic for each corresponding implementation and policy; measured times need not reproduce. The working note does not attach the much larger entire-domain proof logs because it asserts only the four fixture results.

- min3-certified-prefix-primary.log: `f4c663428b117c89f8361e92c9ab617cfa95e9d48c59cda3096b9d99f0f4205f`
- min3-certified-prefix-independent.log: `8f21e981d72ecf9ce2aef33decbb67f5f631bcb18992635d125798ff92b2631f`
- min3-prefix-evidence.json: `11296d34f3f16fa5dbdce6445ade48e7b6b37f06dd4052eb0d0f4b92b9549620`
- prefix_audit.py: `21dab4bb56477927ea5a5d5a0c91cc4c4db5eaa2b9176084cb5c663b195450e3`
- ../math36-min3-11/primary.cpp: `4172b62cb717b3f4f01875b1e44484ae61e272ce58a13ff7bb9ba7275a8edef9`
- ../math36-min3-11/independent.cpp: `464189960c1a5ed498e9569bc35506a4c698d069d6d52086c10efebb3ee03793`
- census.py: `f729e35dfd6440f0264abd96b65708e6b88a67fdf5c7f417285c69f03dc81025`
- primary_union_min3_single.cpp: `198e926bab1d81033c745274a0f5da60f9d4fdacc5dc34dcd00d24724e8c39cf`
- independent_union_min3_single.cpp: `5e9fd83b8ddc10c6f72e4a33f535908f6d9c300d233a3cfe66df86eeff52f2e9`
- primary_guarded_gradient_single.cpp: `572d59f64bd203857640bb47640f1d92105aded1aefc9a2cadb2a3409d866de1`
- independent_guarded_gradient_single.cpp: `45ad1dc6771d23af222bc134bb9d2850fabaa4843b2707d63e6f34db9855d7bd`
- primary_consensus_single.cpp: `9dd47afec1e930456d0c03cb923efd10db9cbdfae1ecabe8d2ccd56c82e85cdb`
- independent_consensus_single.cpp: `975b79f573bb5929dac8824903168528328359b7f6f5e898355699efaa1bef96`
- fine_primary.cpp: `d766372b8a681cf2a29852d2e1579ee4e3d22d57c2568a0b4a6067f17d3fda2b`
- fine_independent.cpp: `bf3b3b9a5ce9df84974c571e534915be50ee7befe6d35519d237626f03369a7d`
- split_policy_replay.py: `0fc3d4d1399ef77b3bfb35854d42fe1d2acda07bae51336a00385b62f82d7fed`
- guarded_gradient_trial.json: `927c4904e353ee320f0a5988667ab2b6da7417f26367cdb8d8413d03e24546c3`
- guarded_deep_trial.json: `e8ba0e20cede64f840aa8d16e479d27a8fa71ed9d464f981856bdfcf5427f6bf`
- consensus_trial.json: `63b44faf87ebf5caf1731f65cf1e40b698347742e8b9a58a9e235ee81cd1cec2`
- consensus_deep_trial.json: `0db939360671edd3b177132a37f512ca3205891a76471ad61019729700b92152`
- bottleneck_trial.json: `d16a36ea8567ba2d7f883d9e1821b83e4a0b691272f8d366cac094edacb19ef4`
- lookahead_trial.json: `fe3593de9bf262db5ce3a7f54c70e4f9579131cc4193cca2c0b155fa8efe6ae5`
- gradient_trial.json: `218cb7d989f0a41b99a20e12117d6e04fbc3a4907b0173cd2f40f3206d6372eb`

### ../math36-min3-11/primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(3+v-prev);prev=v;}g.push_back(3+grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]+3*(j+1)));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(5,{0,3,7,11,15,19,23,27,31,35,39,43,46},0,g,banks[0]);gen(4,{0,4,8,12,16,20,24,25,29,33,37,41,45,49},0,g,banks[1]);assert(banks[0].size()==6188&&banks[1].size()==2380);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,int R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(12,e[i+1]-e[i]-R*q.w[0]),max(12,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=256-12*(n+1);Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i]-12*(i+1);l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=12*(j+1);out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,int R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,empty=0,direct=0,couple=0,split=0,below=0,child[3]{},ce[3]{},cr[3]{};};
void refine(X const&x,int R,int d,Stats&st){for(int m=0;m<512;m++){X y=x;for(int k=0;k<9;k++)y[k]+=(m>>k&1)?R:-R;st.child[d]++;int z=test(y,R);if(z<0)st.ce[d]++;else if(!z){st.cr[d]++;if(d<2)refine(y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int w:y)cout<<w<<",";cout<<endl;}}}}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188,step=argc>3?atoi(argv[3]):10,depth=argc>4?atoi(argv[4]):3;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats t;for(int i=a;i<b;i++)for(auto&v:banks[1]){auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}int z=test(x,8);if(z<0)t.empty++;else if(z==1)t.direct++;else if(z==2)t.couple++;else{t.split++;int sc=score(ends(x));if(sc<100){t.below++;cout<<"CENTER_BELOW "<<sc<<" ";for(int w:x)cout<<w<<",";cout<<endl;}else if(depth)refine(x,4,0,t);}}cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"below\":"<<t.below<<",\"child\":["<<t.child[0]<<","<<t.child[1]<<","<<t.child[2]<<"],\"ce\":["<<t.ce[0]<<","<<t.ce[1]<<","<<t.ce[2]<<"],\"cr\":["<<t.cr[0]<<","<<t.cr[1]<<","<<t.cr[2]<<"]}"<<endl;assert(t.canon==t.inherited+t.empty+t.direct+t.couple+t.split);if(t.below)return 1;}}

```

### ../math36-min3-11/independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]+3*(i+1));g.push_back(3+p[i]-prev);prev=p[i];}g.push_back(3+end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=6&&g.back()>=6&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=8;});}
void setup(){vector<int>A{0,3,7,11,15,19,23,27,31,35,39,43,46},B{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},46);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},49);
 assert(P[0].size()==6188&&P[1].size()==2380);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=12*(j+1);out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
uint64_t key(Q const&q,int R){uint64_t z=R;for(int a:q){assert(a>=0&&a<=256);z=(z<<9)|a;}return z;}
unordered_map<uint64_t,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256-12*(n+1),prev=0;
 for(int j=0;j<n;j++){int z=q[j]-12*(j+1);lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){auto k=key(q,R);auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,empty=0,direct=0,couple=0,split=0,child[3]{},ce[3]{},cr[3]{};};
void split(Q const&a,Q const&b,int R,int d,Stats&st){for(int m=0;m<512;m++){Q x=a,y=b;for(int j=0;j<5;j++)x[j]+=(m>>j&1)?R:-R;for(int j=0;j<4;j++)y[j]+=(m>>(j+5)&1)?R:-R;st.child[d]++;int z=test(x,y,R);if(z<0)st.ce[d]++;else if(z==0){st.cr[d]++;if(d<2)split(x,y,R/2,d+1,st);else{cout<<"UNRESOLVED "<<R<<" ";for(int t:x)cout<<t<<",";for(int j=0;j<4;j++)cout<<y[j]<<",";cout<<endl;}}}}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):6188,step=argc>3?atoi(argv[3]):10;for(int a=start;a<stop;a+=step){int b=min(a+step,stop);Stats st;for(int i=a;i<b;i++)for(auto&v:P[1]){auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;st.canon++;bool fixed=!aa&&!bb;st.fixed+=fixed;st.full+=fixed?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){st.inherited++;continue;}int z=test(u.x,v.x,8);if(z<0)st.empty++;else if(z==1)st.direct++;else if(z==2)st.couple++;else{st.split++;split(u.x,v.x,4,0,st);}}
 cout<<"{\"range\":["<<a<<","<<b<<"],\"canon\":"<<st.canon<<",\"full\":"<<st.full<<",\"fixed\":"<<st.fixed<<",\"inherited\":"<<st.inherited<<",\"empty\":"<<st.empty<<",\"direct\":"<<st.direct<<",\"couple\":"<<st.couple<<",\"split\":"<<st.split<<",\"child\":["<<st.child[0]<<","<<st.child[1]<<","<<st.child[2]<<"],\"ce\":["<<st.ce[0]<<","<<st.ce[1]<<","<<st.ce[2]<<"],\"cr\":["<<st.cr[0]<<","<<st.cr[1]<<","<<st.cr[2]<<"]}"<<endl;assert(st.canon==st.inherited+st.empty+st.direct+st.couple+st.split&&st.child[0]==512*st.split&&st.child[1]==512*st.cr[0]&&st.child[2]==512*st.cr[1]);}}

```

### prefix_audit.py

```python
#!/usr/bin/env python3
import json,hashlib
from itertools import combinations_with_replacement
from math import comb
A=list(combinations_with_replacement([0,3,7,11,15,19,23,27,31,35,39,43,46],5))
B=list(combinations_with_replacement([0,4,8,12,16,20,24,25,29,33,37,41,45,49],4))
assert len(A)==6188 and len(B)==2380
def rankA(p):
 G=[0,3,7,11,15,19,23,27,31,35,39,43,46];r=0;lo=0
 for j,a in enumerate(p):
  v=G.index(a);rem=4-j
  for u in range(lo,v):r+=comb(len(G)-u+rem-1,rem)
  lo=v
 return r
assert all(rankA(p)==i for i,p in enumerate(A))
def inherit(p,end):
 h=(0,)+p+(end,);g=tuple(3+y-x for x,y in zip(h,h[1:]));return g[0]>=6 and g[-1]>=6 and all(x>=8 for x in g[1:-1])
bfix=sum(b==tuple(49-x for x in b[::-1]) for b in B)
expected=[]
for a in A[:4250]:
 rev=tuple(46-x for x in a[::-1]);i=inherit(a,46)
 if a>rev:expected.append((0,0,0,0))
 elif a<rev:expected.append((len(B),2*len(B),0,sum(inherit(b,49) for b in B) if i else 0))
 else:expected.append(((len(B)+bfix)//2,len(B),bfix,sum(inherit(b,49) and b<=tuple(49-x for x in b[::-1]) for b in B) if i else 0))
E=json.load(open('min3-prefix-evidence.json'))
for mode in ('primary','independent'):
 raw=open('min3-certified-prefix-'+mode+'.log','rb').read();assert hashlib.sha256(raw).hexdigest()==E['records'][mode]['sha256']
 through=0
 for l in raw.decode().splitlines():
  r=json.loads(l);a,b=r['range'];assert through==a<b<=4250
  assert tuple(r[k] for k in ('canon','full','fixed','inherited'))==tuple(map(sum,zip(*expected[a:b])))
  assert r['canon']==sum(r[k] for k in ('inherited','empty','direct','couple','split'))
  assert r['child']==[512*(r['split']-r.get('below',0)),512*r['cr'][0],512*r['cr'][1]]
  assert r['cr'][2]==r.get('below',0)==0
  assert all(0<=x+y<=z for x,y,z in zip(r['ce'],r['cr'],r['child']))
  through=b
 assert through==4250
print('frozen paired min3 prefix census and all 6188 A lexicographic ranks verified')

```

### census.py

```python
#!/usr/bin/env python3
from itertools import combinations_with_replacement
import json
def bank(n):
 out=[]
 for p in combinations_with_replacement(range(0,65,8),n):
  r=tuple(64-x for x in p[::-1]);h=(0,)+p+(64,);g=tuple(y-x for x,y in zip(h,h[1:]))
  inherited=g[0]>=8 and g[-1]>=8 and all(x>=12 for x in g[1:-1])
  out.append((p,r,g,inherited))
 return out
A,B=bank(5),bank(4)
assert len(A)==1287 and len(B)==495
fixedA=sum(p==r for p,r,g,i in A);fixedB=sum(p==r for p,r,g,i in B)
assert fixedA==fixedB==15
expected=[]
for a,r,g,i in A:
 pairs=[(b,s,h,j) for b,s,h,j in B if a<r or (a==r and b<=s)]
 fixed=sum(a==r and b==s for b,s,h,j in pairs)
 expected.append((len(pairs),2*len(pairs)-fixed,fixed,sum(i and j for b,s,h,j in pairs)))
out={'A_count':len(A),'B_count':len(B),'canonical':sum(x[0] for x in expected),'full':sum(x[1] for x in expected),'fixed':sum(x[2] for x in expected),'inherited':sum(x[3] for x in expected)}
assert out['canonical']==318645 and out['full']==637065 and out['fixed']==225
if __name__=='__main__':print(json.dumps(out,indent=2))

```

### primary_union_min3_single.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0;
bool direct(E const&e,Radii const&R){for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool forcedzero(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]+R[o]<=0||x[o+n-1]-R[o+n-1]>=256)return true;
 for(int j=1;j<n;j++)if(x[o+j]+R[o+j]<=x[o+j-1]-R[o+j-1])return true;}
 return false;
}
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
vector<vector<int>> min3A;
void genmin3(int n,int k,vector<int>&p){if((int)p.size()==n){min3A.push_back(p);return;}for(int i=k;i<(int)GA.size();i++){p.push_back(GA[i]);genmin3(n,i,p);p.pop_back();}}
bool bankcontain(X const&x,Radii const&R,int o,int n,vector<int>const&G,vector<int>&p){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=x[o+j]-12*(j+1);int best=G[0];for(int g:G)if(abs(4*g-z)<abs(4*best-z))best=g;
 if(abs(4*best-z)+R[o+j]>8||best<prev)return false;p.push_back(best);prev=best;}
 return true;
}
bool mingap3(X const&x,Radii const&R,int o,int n){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;return true;
}
int nearA(int z){int best=GA[0];for(int g:GA)if(abs(4*g-z)<abs(4*best-z))best=g;return best;}
int rankA(vector<int>const&p){auto it=lower_bound(min3A.begin(),min3A.end(),p);assert(it!=min3A.end()&&*it==p);return it-min3A.begin();}
bool certified_min3(X const&x,Radii const&R){
 if(!mingap3(x,R,0,5)||!mingap3(x,R,5,4))return false;
 vector<int>lo,hi;for(int j=0;j<5;j++){int z=x[j]-12*(j+1);lo.push_back(nearA(z-R[j]));hi.push_back(nearA(z+R[j]));}
 assert(is_sorted(lo.begin(),lo.end())&&is_sorted(hi.begin(),hi.end()));
 reverse(lo.begin(),lo.end());for(int&v:lo)v=46-v;
 return min(rankA(hi),rankA(lo))<MIN3_CUTOFF;
}
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(R.begin(),R.end())-R.begin();
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();vector<int>mp;genmin3(5,0,mp);assert(min3A.size()==6188);int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){if(argc>3 && (&v-banks[1].data())!=atoi(argv[3]))continue;auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_union_min3_single.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankzero(Q const&p,Q const&R,int n){
 if(p[0]+R[0]<=0||p[n-1]-R[n-1]>=256)return true;
 for(int j=1;j<n;j++)if(p[j]+R[j]<=p[j-1]-R[j-1])return true;return false;
}
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
int choose(int n,int k){int v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
int rankA(vector<int>const&p){int rank=0,lo=0;for(int j=0;j<5;j++){int v=lower_bound(GA.begin(),GA.end(),p[j])-GA.begin();assert(v>=lo&&v<(int)GA.size()&&GA[v]==p[j]);int rem=4-j;for(int u=lo;u<v;u++)rank+=choose((int)GA.size()-u+rem-1,rem);lo=v;}return rank;}
bool bankcontain(Q const&p,Q const&R,int n,vector<int>const&G,vector<int>&c){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=p[j]-12*(j+1);bool ok=false;for(int g:G)if(g>=prev&&z-R[j]>=4*g-8&&z+R[j]<=4*g+8){c.push_back(g);prev=g;ok=true;break;}if(!ok)return false;}
 return true;
}
bool mingap3(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;return true;
}
int nearA(int z){for(int i=0;i+1<(int)GA.size();i++)if(2*z<=4*(GA[i]+GA[i+1]))return GA[i];return GA.back();}
bool certified_min3(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 if(!mingap3(a,Ra,5)||!mingap3(b,Rb,4))return false;
 vector<int>lo,hi;for(int j=0;j<5;j++){int z=a[j]-12*(j+1);lo.push_back(nearA(z-Ra[j]));hi.push_back(nearA(z+Ra[j]));}
 assert(is_sorted(lo.begin(),lo.end())&&is_sorted(hi.begin(),hi.end()));
 reverse(lo.begin(),lo.end());for(int&v:lo)v=46-v;
 return min(rankA(hi),rankA(lo))<MIN3_CUTOFF;
}
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 int R=max(Ra[k],Rb[j]);if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(Ra[k]>=Rb[j]){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){if(argc>3 && (&v-P[1].data())!=atoi(argv[3]))continue;auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### primary_guarded_gradient_single.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0,bestshift=0;
bool direct(E const&e,Radii const&R){int best=-1;for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}if(z>best){best=z;bestshift=kk;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool forcedzero(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]+R[o]<=0||x[o+n-1]-R[o+n-1]>=256)return true;
 for(int j=1;j<n;j++)if(x[o+j]+R[o+j]<=x[o+j-1]-R[o+j-1])return true;}
 return false;
}
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
vector<vector<int>> min3A;
void genmin3(int n,int k,vector<int>&p){if((int)p.size()==n){min3A.push_back(p);return;}for(int i=k;i<(int)GA.size();i++){p.push_back(GA[i]);genmin3(n,i,p);p.pop_back();}}
bool bankcontain(X const&x,Radii const&R,int o,int n,vector<int>const&G,vector<int>&p){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=x[o+j]-12*(j+1);int best=G[0];for(int g:G)if(abs(4*g-z)<abs(4*best-z))best=g;
 if(abs(4*best-z)+R[o+j]>8||best<prev)return false;p.push_back(best);prev=best;}
 return true;
}
bool mingap3(X const&x,Radii const&R,int o,int n){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;return true;
}
int nearA(int z){int best=GA[0];for(int g:GA)if(abs(4*g-z)<abs(4*best-z))best=g;return best;}
int rankA(vector<int>const&p){auto it=lower_bound(min3A.begin(),min3A.end(),p);assert(it!=min3A.end()&&*it==p);return it-min3A.begin();}
bool certified_min3(X const&x,Radii const&R){
 if(!mingap3(x,R,0,5)||!mingap3(x,R,5,4))return false;
 vector<int>lo,hi;for(int j=0;j<5;j++){int z=x[j]-12*(j+1);lo.push_back(nearA(z-R[j]));hi.push_back(nearA(z+R[j]));}
 assert(is_sorted(lo.begin(),lo.end())&&is_sorted(hi.begin(),hi.end()));
 reverse(lo.begin(),lo.end());for(int&v:lo)v=46-v;
 return min(rankA(hi),rankA(lo))<MIN3_CUTOFF;
}
int gradient_axis(X const&x,Radii const&R){
 E e=ends(x);auto&t=s[bestshift];int d=e[t.p]-e[t.r];Radii score{};
 for(auto&q:t.pairs){int i=q.i,j=q.j;array<int,4>m{e[i+1]-e[i]-penalty(R,q.w[0]),e[j+1]-e[j]-penalty(R,q.w[1]),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3])};int h=min_element(m.begin(),m.end())-m.begin();if(m[h]>0)for(int k=0;k<9;k++)if(R[k]>1)score[k]+=q.w[h][k]*R[k];}
 int k=max_element(R.begin(),R.end())-R.begin();for(int j=0;j<9;j++)if(R[j]==R[k]&&score[j]>score[k])k=j;return k;
}
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=gradient_axis(x,R);
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();vector<int>mp;genmin3(5,0,mp);assert(min3A.size()==6188);int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){if(argc>3 && (&v-banks[1].data())!=atoi(argv[3]))continue;auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_guarded_gradient_single.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0,bestshift=0;
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 int best=-1;for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}if(sum>best){best=sum;bestshift=kk;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankzero(Q const&p,Q const&R,int n){
 if(p[0]+R[0]<=0||p[n-1]-R[n-1]>=256)return true;
 for(int j=1;j<n;j++)if(p[j]+R[j]<=p[j-1]-R[j-1])return true;return false;
}
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
int choose(int n,int k){int v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
int rankA(vector<int>const&p){int rank=0,lo=0;for(int j=0;j<5;j++){int v=lower_bound(GA.begin(),GA.end(),p[j])-GA.begin();assert(v>=lo&&v<(int)GA.size()&&GA[v]==p[j]);int rem=4-j;for(int u=lo;u<v;u++)rank+=choose((int)GA.size()-u+rem-1,rem);lo=v;}return rank;}
bool bankcontain(Q const&p,Q const&R,int n,vector<int>const&G,vector<int>&c){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=p[j]-12*(j+1);bool ok=false;for(int g:G)if(g>=prev&&z-R[j]>=4*g-8&&z+R[j]<=4*g+8){c.push_back(g);prev=g;ok=true;break;}if(!ok)return false;}
 return true;
}
bool mingap3(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;return true;
}
int nearA(int z){for(int i=0;i+1<(int)GA.size();i++)if(2*z<=4*(GA[i]+GA[i+1]))return GA[i];return GA.back();}
bool certified_min3(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 if(!mingap3(a,Ra,5)||!mingap3(b,Rb,4))return false;
 vector<int>lo,hi;for(int j=0;j<5;j++){int z=a[j]-12*(j+1);lo.push_back(nearA(z-Ra[j]));hi.push_back(nearA(z+Ra[j]));}
 assert(is_sorted(lo.begin(),lo.end())&&is_sorted(hi.begin(),hi.end()));
 reverse(lo.begin(),lo.end());for(int&v:lo)v=46-v;
 return min(rankA(hi),rankA(lo))<MIN3_CUTOFF;
}
int gradient_axis(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 auto&A=get(a,Ra,0);auto&B=get(b,Rb,1);Q Sa{},Sb{};
 for(auto&t:S[bestshift].terms){int m=100000,idx=0;for(int h=0;h<4;h++){auto f=t[h];int u=f.k+A.mn[f.ia]+B.mn[f.ib];if(u<m){m=u;idx=h;}}if(m>0){auto f=t[idx];for(int j=0;j<5;j++)if(Ra[j]>1)Sa[j]+=abs(C[0][f.ia][j])*Ra[j];for(int j=0;j<4;j++)if(Rb[j]>1)Sb[j]+=abs(C[1][f.ib][j])*Rb[j];}}
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 for(int i=0;i<5;i++)if(Ra[i]==Ra[k]&&Sa[i]>Sa[k])k=i;
 for(int i=0;i<4;i++)if(Rb[i]==Rb[j]&&Sb[i]>Sb[j])j=i;
 return Ra[k]>Rb[j]||(Ra[k]==Rb[j]&&Sa[k]>=Sb[j])?k:5+j;
}
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int axis=gradient_axis(a,b,Ra,Rb),k=axis<5?axis:0,j=axis>=5?axis-5:0;bool splitA=axis<5;
 int R=splitA?Ra[k]:Rb[j];if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(splitA){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){if(argc>3 && (&v-P[1].data())!=atoi(argv[3]))continue;auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### primary_consensus_single.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,vector<int>const&grid,int k,vector<int>&p,vector<Bank>&out){
 if((int)p.size()==n){vector<int>g;int prev=0;for(int v:p){g.push_back(v-prev);prev=v;}g.push_back(grid.back()-prev);auto r=g;reverse(r.begin(),r.end());Bank z{g,{},g<=r,g==r};for(int j=0;j<n;j++)z.pref.push_back(4*(p[j]));out.push_back(z);return;}
 for(int i=k;i<(int)grid.size();i++){p.push_back(grid[i]);gen(n,grid,i,p,out);p.pop_back();}
}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,256,512};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
using Radii=array<int,9>;
struct Pair{int i,j,p,r;array<Radii,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
Radii weights(int a,int b,int p,int r,int h){Radii n{};for(int k=0;k<9;k++)n[k]=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
int penalty(Radii const&a,Radii const&b){int z=0;for(int k=0;k<9;k++)z+=a[k]*b[k];return z;}
void setup(){vector<int>g;gen(5,{0,8,16,24,32,40,48,56,64},0,g,banks[0]);gen(4,{0,8,16,24,32,40,48,56,64},0,g,banks[1]);assert(banks[0].size()==1287&&banks[1].size()==495);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,p,r,{weights(i+1,i,p,r,0),weights(j+1,j,p,r,0),weights(i+1,j,p,r,-1),weights(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
int hint=0,bestshift=0;array<int,3>topshift{},topscore{};
void remember(int z,int k){for(int j=0;j<3;j++)if(z>topscore[j]){for(int i=2;i>j;i--){topscore[i]=topscore[i-1];topshift[i]=topshift[i-1];}topscore[j]=z;topshift[j]=k;break;}}
bool direct(E const&e,Radii const&R){int best=-1;topscore.fill(-1);for(int k=0;k<(int)s.size();k++){int kk=(k+hint)%s.size();auto&t=s[kk];int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-penalty(R,q.w[0])),max(0,e[j+1]-e[j]-penalty(R,q.w[1])),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3]));z+=max(0,m);if(z>=100){hint=kk;return true;}}remember(z,kk);if(z>best){best=z;bestshift=kk;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,Radii const&R,int b){int n=b?4:5,off=b?5:0,K=256;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R[off+i]));l.hi.push_back(min(K,z+R[off+i]));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,Radii const&R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=100)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool forcedzero(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]+R[o]<=0||x[o+n-1]-R[o+n-1]>=256)return true;
 for(int j=1;j<n;j++)if(x[o+j]+R[o+j]<=x[o+j-1]-R[o+j-1])return true;}
 return false;
}
bool wholemin4(X const&x,Radii const&R){
 for(int a=0;a<2;a++){int o=a?5:0,n=a?4:5;
 if(x[o]-R[o]<16||256-x[o+n-1]-R[o+n-1]<16)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<16)return false;}
 return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
vector<vector<int>> min3A;
void genmin3(int n,int k,vector<int>&p){if((int)p.size()==n){min3A.push_back(p);return;}for(int i=k;i<(int)GA.size();i++){p.push_back(GA[i]);genmin3(n,i,p);p.pop_back();}}
bool bankcontain(X const&x,Radii const&R,int o,int n,vector<int>const&G,vector<int>&p){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=x[o+j]-12*(j+1);int best=G[0];for(int g:G)if(abs(4*g-z)<abs(4*best-z))best=g;
 if(abs(4*best-z)+R[o+j]>8||best<prev)return false;p.push_back(best);prev=best;}
 return true;
}
bool mingap3(X const&x,Radii const&R,int o,int n){
 if(x[o]-R[o]<12||256-x[o+n-1]-R[o+n-1]<12)return false;
 for(int j=1;j<n;j++)if(x[o+j]-x[o+j-1]-R[o+j]-R[o+j-1]<12)return false;return true;
}
int nearA(int z){int best=GA[0];for(int g:GA)if(abs(4*g-z)<abs(4*best-z))best=g;return best;}
int rankA(vector<int>const&p){auto it=lower_bound(min3A.begin(),min3A.end(),p);assert(it!=min3A.end()&&*it==p);return it-min3A.begin();}
bool certified_min3(X const&x,Radii const&R){
 if(!mingap3(x,R,0,5)||!mingap3(x,R,5,4))return false;
 vector<int>lo,hi;for(int j=0;j<5;j++){int z=x[j]-12*(j+1);lo.push_back(nearA(z-R[j]));hi.push_back(nearA(z+R[j]));}
 assert(is_sorted(lo.begin(),lo.end())&&is_sorted(hi.begin(),hi.end()));
 reverse(lo.begin(),lo.end());for(int&v:lo)v=46-v;
 return min(rankA(hi),rankA(lo))<MIN3_CUTOFF;
}
int gradient_axis(X const&x,Radii const&R){
 E e=ends(x);Radii score{};
 for(int z=0;z<3;z++){auto&t=s[topshift[z]];int d=e[t.p]-e[t.r],mult=3-z;
  for(auto&q:t.pairs){int i=q.i,j=q.j;array<int,4>m{e[i+1]-e[i]-penalty(R,q.w[0]),e[j+1]-e[j]-penalty(R,q.w[1]),e[i+1]-e[j]-d-penalty(R,q.w[2]),e[j+1]-e[i]+d-penalty(R,q.w[3])};int h=min_element(m.begin(),m.end())-m.begin();if(m[h]>0)for(int k=0;k<9;k++)if(R[k]>1)score[k]+=mult*q.w[h][k]*R[k];}
 }
 int k=max_element(R.begin(),R.end())-R.begin();for(int j=0;j<9;j++)if(R[j]==R[k]&&score[j]>score[k])k=j;return k;
}
void run(X const&x,Radii const&R,Stats&t,bool root){
 t.visited++;if(!root&&(wholemin4(x,R)||forcedzero(x,R)||certified_min3(x,R))){t.interior++;return;}int z=test(x,R);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int k=gradient_axis(x,R);
 if(R[k]==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:x)cout<<i<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;Radii r=R;r[k]/=2;
 X a=x,b=x;a[k]-=r[k];b[k]+=r[k];run(a,r,t,false);run(b,r,t,false);
}
int main(int argc,char**argv){setup();vector<int>mp;genmin3(5,0,mp);assert(min3A.size()==6188);int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Radii R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:banks[1]){if(argc>3 && (&v-banks[1].data())!=atoi(argv[3]))continue;auto&u=banks[0][i];if(!u.canonical||(u.fixed&&!v.canonical))continue;X x{};copy(u.pref.begin(),u.pref.end(),x.begin());copy(v.pref.begin(),v.pref.end(),x.begin()+5);t.canon++;bool f=u.fixed&&v.fixed;t.fixed+=f;t.full+=f?1:2;if(inherit(u.lengths)&&inherit(v.lengths)){t.inherited++;continue;}run(x,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### independent_consensus_single.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int16_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?256:ap?a[ap-1]:0)+(bp==5?256:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> p,int end){Q x{};vector<int>g;int prev=0;for(int i=0;i<(int)p.size();i++){x[i]=4*(p[i]);g.push_back(p[i]-prev);prev=p[i];}g.push_back(end-prev);P[b].push_back({x,g});}
bool inherit(vector<int>const&g){return g.front()>=8&&g.back()>=8&&all_of(g.begin()+1,g.end()-1,[](int a){return a>=12;});}
void setup(){vector<int>A{0,8,16,24,32,40,48,56,64},B{0,8,16,24,32,40,48,56,64};
 for(int a:A)for(int b:A)if(b>=a)for(int c:A)if(c>=b)for(int d:A)if(d>=c)for(int e:A)if(e>=d)add(0,{a,b,c,d,e},64);
 for(int a:B)for(int b:B)if(b>=a)for(int c:B)if(c>=b)for(int d:B)if(d>=c)add(1,{a,b,c,d},64);
 assert(P[0].size()==1287&&P[1].size()==495);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<Q,Q>;map<Key,unique_ptr<Local>>cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,Q const&R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=256,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R[j]);hi[j]=min(K,z+R[j]);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,Q const&R,int b){Key k={q,R};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int hint=0,bestshift=0;array<int,3>topshift{},topscore{};
void remember(int z,int k){for(int j=0;j<3;j++)if(z>topscore[j]){for(int i=2;i>j;i--){topscore[i]=topscore[i-1];topshift[i]=topshift[i-1];}topscore[j]=z;topshift[j]=k;break;}}
int test(Q const&a,Q const&b,Q const&Ra,Q const&Rb){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,Ra,0);if(A.verts.empty())return -1;auto&B=get(b,Rb,1);if(B.verts.empty())return -1;
 int best=-1;topscore.fill(-1);for(int k=0;k<(int)S.size();k++){int kk=(k+hint)%S.size();auto&s=S[kk];int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=100){hint=kk;return 1;}}remember(sum,kk);if(sum>best){best=sum;bestshift=kk;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=100)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<100){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct Stats{uint64_t canon=0,full=0,fixed=0,inherited=0,rootempty=0,rootdirect=0,rootcouple=0,rootsplit=0,visited=0,interior=0,empty=0,direct=0,couple=0,split=0,unresolved=0;};
bool bankzero(Q const&p,Q const&R,int n){
 if(p[0]+R[0]<=0||p[n-1]-R[n-1]>=256)return true;
 for(int j=1;j<n;j++)if(p[j]+R[j]<=p[j-1]-R[j-1])return true;return false;
}
bool bankmin4(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<16||256-p[n-1]-R[n-1]<16)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<16)return false;return true;
}
constexpr int MIN3_CUTOFF=4250;
const vector<int> GA{0,3,7,11,15,19,23,27,31,35,39,43,46},GB{0,4,8,12,16,20,24,25,29,33,37,41,45,49};
int choose(int n,int k){int v=1;for(int i=1;i<=k;i++)v=v*(n-i+1)/i;return v;}
int rankA(vector<int>const&p){int rank=0,lo=0;for(int j=0;j<5;j++){int v=lower_bound(GA.begin(),GA.end(),p[j])-GA.begin();assert(v>=lo&&v<(int)GA.size()&&GA[v]==p[j]);int rem=4-j;for(int u=lo;u<v;u++)rank+=choose((int)GA.size()-u+rem-1,rem);lo=v;}return rank;}
bool bankcontain(Q const&p,Q const&R,int n,vector<int>const&G,vector<int>&c){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;
 int prev=-1;
 for(int j=0;j<n;j++){int z=p[j]-12*(j+1);bool ok=false;for(int g:G)if(g>=prev&&z-R[j]>=4*g-8&&z+R[j]<=4*g+8){c.push_back(g);prev=g;ok=true;break;}if(!ok)return false;}
 return true;
}
bool mingap3(Q const&p,Q const&R,int n){
 if(p[0]-R[0]<12||256-p[n-1]-R[n-1]<12)return false;
 for(int j=1;j<n;j++)if(p[j]-p[j-1]-R[j]-R[j-1]<12)return false;return true;
}
int nearA(int z){for(int i=0;i+1<(int)GA.size();i++)if(2*z<=4*(GA[i]+GA[i+1]))return GA[i];return GA.back();}
bool certified_min3(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 if(!mingap3(a,Ra,5)||!mingap3(b,Rb,4))return false;
 vector<int>lo,hi;for(int j=0;j<5;j++){int z=a[j]-12*(j+1);lo.push_back(nearA(z-Ra[j]));hi.push_back(nearA(z+Ra[j]));}
 assert(is_sorted(lo.begin(),lo.end())&&is_sorted(hi.begin(),hi.end()));
 reverse(lo.begin(),lo.end());for(int&v:lo)v=46-v;
 return min(rankA(hi),rankA(lo))<MIN3_CUTOFF;
}
int gradient_axis(Q const&a,Q const&b,Q const&Ra,Q const&Rb){
 auto&A=get(a,Ra,0);auto&B=get(b,Rb,1);Q Sa{},Sb{};
 for(int z=0;z<3;z++){int mult=3-z;
  for(auto&t:S[topshift[z]].terms){int m=100000,idx=0;for(int h=0;h<4;h++){auto f=t[h];int u=f.k+A.mn[f.ia]+B.mn[f.ib];if(u<m){m=u;idx=h;}}if(m>0){auto f=t[idx];for(int j=0;j<5;j++)if(Ra[j]>1)Sa[j]+=mult*abs(C[0][f.ia][j])*Ra[j];for(int j=0;j<4;j++)if(Rb[j]>1)Sb[j]+=mult*abs(C[1][f.ib][j])*Rb[j];}}
 }
 int k=max_element(Ra.begin(),Ra.end())-Ra.begin(),j=max_element(Rb.begin(),Rb.begin()+4)-Rb.begin();
 for(int i=0;i<5;i++)if(Ra[i]==Ra[k]&&Sa[i]>Sa[k])k=i;
 for(int i=0;i<4;i++)if(Rb[i]==Rb[j]&&Sb[i]>Sb[j])j=i;
 return Ra[k]>Rb[j]||(Ra[k]==Rb[j]&&Sa[k]>=Sb[j])?k:5+j;
}
void run(Q const&a,Q const&b,Q const&Ra,Q const&Rb,Stats&t,bool root){
 t.visited++;if(!root&&((bankmin4(a,Ra,5)&&bankmin4(b,Rb,4))||bankzero(a,Ra,5)||bankzero(b,Rb,4)||certified_min3(a,b,Ra,Rb))){t.interior++;return;}int z=test(a,b,Ra,Rb);
 if(z<0){t.empty++;t.rootempty+=root;return;}
 if(z==1){t.direct++;t.rootdirect+=root;return;}
 if(z==2){t.couple++;t.rootcouple+=root;return;}
 int axis=gradient_axis(a,b,Ra,Rb),k=axis<5?axis:0,j=axis>=5?axis-5:0;bool splitA=axis<5;
 int R=splitA?Ra[k]:Rb[j];if(R==1){t.unresolved++;cout<<"UNRESOLVED ";for(int i:a)cout<<i<<",";for(int j=0;j<4;j++)cout<<b[j]<<",";cout<<endl;return;}
 t.rootsplit+=root;t.split++;
 if(splitA){Q r=Ra;r[k]/=2;Q x=a,y=a;x[k]-=r[k];y[k]+=r[k];run(x,b,r,Rb,t,false);run(y,b,r,Rb,t,false);}
 else{Q r=Rb;r[j]/=2;Q x=b,y=b;x[j]-=r[j];y[j]+=r[j];run(a,x,Ra,r,t,false);run(a,y,Ra,r,t,false);}
}
int compare(vector<int>const&x){for(size_t i=0;i<x.size()/2;i++)if(x[i]!=x[x.size()-1-i])return x[i]<x[x.size()-1-i]?-1:1;return 0;}
int main(int argc,char**argv){setup();int start=argc>1?atoi(argv[1]):0,stop=argc>2?atoi(argv[2]):1287;
 Stats t;Q R{};R.fill(16);
 for(int i=start;i<stop;i++)for(auto&v:P[1]){if(argc>3 && (&v-P[1].data())!=atoi(argv[3]))continue;auto&u=P[0][i];int aa=compare(u.gaps),bb=compare(v.gaps);if(aa>0||(!aa&&bb>0))continue;t.canon++;bool f=!aa&&!bb;t.fixed+=f;t.full+=f?1:2;if(inherit(u.gaps)&&inherit(v.gaps)){t.inherited++;continue;}run(u.x,v.x,R,R,t,true);}
 assert(t.visited==t.canon-t.inherited+2*t.split);
 assert(t.visited==t.interior+t.empty+t.direct+t.couple+t.split+t.unresolved);
 assert(t.canon==t.inherited+t.rootempty+t.rootdirect+t.rootcouple+t.rootsplit);
 cout<<"{\"range\":["<<start<<","<<stop<<"],\"canon\":"<<t.canon<<",\"full\":"<<t.full<<",\"fixed\":"<<t.fixed<<",\"inherited\":"<<t.inherited<<",\"rootempty\":"<<t.rootempty<<",\"rootdirect\":"<<t.rootdirect<<",\"rootcouple\":"<<t.rootcouple<<",\"rootsplit\":"<<t.rootsplit<<",\"visited\":"<<t.visited<<",\"interior\":"<<t.interior<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"couple\":"<<t.couple<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;
}

```

### fine_primary.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std; using X=array<int,9>; using E=array<int,12>;
struct Bank{vector<int> lengths,pref; bool canonical,fixed;};
vector<Bank> banks[2];
void gen(int n,int rem,vector<int>&g,vector<Bank>&out){
 if(n==1){g.push_back(rem);auto r=g;reverse(r.begin(),r.end());Bank b{g,{},g<=r,g==r};int s=0;for(int i=0;i+1<(int)g.size();i++)b.pref.push_back(16*(s+=g[i]+1));out.push_back(b);g.pop_back();return;}
 for(int k=0;k<=rem;k++){g.push_back(k);gen(n-1,rem-k,g,out);g.pop_back();}
}
constexpr E masks={0,1,33,34,66,68,132,136,264,272,16,0};
constexpr E con={0,0,0,0,0,0,0,0,0,0,4096,8192};
E ends(X const&x){E e=con;for(int i=1;i<11;i++)for(int k=0;k<9;k++)if(masks[i]>>k&1)e[i]+=x[k];return e;}
struct Pair{int i,j;array<int,4>w;};struct Shift{int p,r;vector<Pair> pairs;};vector<Shift> s;
int norm(int a,int b,int p,int r,int h){int n=0;for(int k=0;k<9;k++)n+=abs((masks[a]>>k&1)-(masks[b]>>k&1)+h*((masks[p]>>k&1)-(masks[r]>>k&1)));return n;}
void setup(){vector<int>g;gen(6,10,g,banks[0]);gen(5,11,g,banks[1]);assert(banks[0].size()==3003&&banks[1].size()==1365);for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift t{p,r,{}};for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)t.pairs.push_back({i,j,{norm(i+1,i,p,r,0),norm(j+1,j,p,r,0),norm(i+1,j,p,r,-1),norm(j+1,i,p,r,1)}});s.push_back(t);}}
int min4(int a,int b,int c,int d){return min(min(a,b),min(c,d));}
int raw(E const&e,int t,int i,int j){return min4(e[i+1]-e[i],e[j+1]-e[j],e[i+1]-e[j]-t,e[j+1]-e[i]+t);}
bool direct(E const&e,int R){for(auto&t:s){int z=0,d=e[t.p]-e[t.r];for(auto&q:t.pairs){int i=q.i,j=q.j;int m=min4(max(0,e[i+1]-e[i]-R*q.w[0]),max(0,e[j+1]-e[j]-R*q.w[1]),e[i+1]-e[j]-d-R*q.w[2],e[j+1]-e[i]+d-R*q.w[3]);z+=max(0,m);if(z>=1600)return true;}}return false;}
struct Lim{vector<int>lo,hi;int K;};
Lim limits(X const&x,int R,int b){int n=b?4:5,off=b?5:0,K=4096;Lim l{{},{},K};for(int i=0;i<n;i++){int z=x[off+i];l.lo.push_back(max(0,z-R));l.hi.push_back(min(K,z+R));}return l;}
bool feasible(Lim const&l){int p=0;for(int i=0;i<(int)l.lo.size();i++){p=max(p,l.lo[i]);if(p>l.hi[i])return false;}return true;}
void genverts(Lim const&l,int k,vector<int>const&v,vector<int>&p,vector<vector<int>>&out){if(k==(int)l.lo.size()){auto q=p;for(int j=0;j<k;j++)q[j]+=0;out.push_back(q);return;}for(int z:v)if(z>=l.lo[k]&&z<=l.hi[k]&&(!k||z>=p[k-1])){p.push_back(z);genverts(l,k+1,v,p,out);p.pop_back();}}
vector<vector<int>> verts(Lim const&l){auto v=l.lo;v.insert(v.end(),l.hi.begin(),l.hi.end());sort(v.begin(),v.end());v.erase(unique(v.begin(),v.end()),v.end());vector<vector<int>>out;vector<int>p;genverts(l,0,v,p,out);return out;}
int test(X const&x,int R){auto a=limits(x,R,0),b=limits(x,R,1);if(!feasible(a)||!feasible(b))return -1;E e=ends(x);if(direct(e,R))return 1;struct Cand{int z,k;uint32_t mask;};vector<Cand>c;for(int k=0;k<(int)s.size();k++){auto&t=s[k];int d=e[t.p]-e[t.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){auto&q=t.pairs[j];int u=raw(e,d,q.i,q.j);if(u>0){z+=u;m|=1u<<j;}}if(z>=1600)c.push_back({z,k,m});}stable_sort(c.begin(),c.end(),[](auto&a,auto&b){return a.z>b.z;});if(c.empty())return 0;auto A=verts(a),B=verts(b);assert(!A.empty()&&!B.empty());for(int k=0;k<(int)c.size()&&k<5;k++){auto&t=s[c[k].k];bool ok=true;for(auto&p:A){for(auto&q:B){X y{};copy(p.begin(),p.end(),y.begin());copy(q.begin(),q.end(),y.begin()+5);auto f=ends(y);int d=f[t.p]-f[t.r],z=0;for(int j=0;j<30;j++)if(c[k].mask>>j&1){auto&r=t.pairs[j];z+=raw(f,d,r.i,r.j);}if(z<1600){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}
int score(E const&e){int best=0;for(int a:e)for(int b:e){int sum=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)sum+=max(0,raw(e,a-b,i,j));best=max(sum,best);}return best;}

struct FStats{uint64_t visited=0,empty=0,direct=0,coupled=0,split=0,unresolved=0;};
void run(X const&x,int R,FStats&st){st.visited++;int z=test(x,R);
 if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.coupled++;return;}
 if(R==1){st.unresolved++;cout<<"FINE_UNRESOLVED ";for(int w:x)cout<<w<<",";cout<<endl;return;}
 st.split++;for(int m=0;m<512;m++){X y=x;for(int k=0;k<9;k++)y[k]+=(m>>k&1)?R/2:-R/2;run(y,R/2,st);}
}
int main(){setup();X x{};while(cin>>x[0]){for(int k=1;k<9;k++)cin>>x[k];cout<<"{\"root\":[";for(int i=0;i<9;i++)cout<<(i?",":"")<<x[i];cout<<"]";for(int&w:x)w*=16;FStats t;run(x,16,t);cout<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"coupled\":"<<t.coupled<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;assert(t.visited==1+512*t.split&&t.visited==t.empty+t.direct+t.coupled+t.split+t.unresolved);}}

```

### fine_independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <map>
#include <memory>
#include <unordered_map>
#include <vector>
using namespace std;
using Q=array<int,5>; using E=array<int,12>;
struct Profile{Q x;vector<int> gaps;};vector<Profile>P[2];
struct Local{vector<Q> verts;vector<int32_t> mn;};
vector<Q>C[2];map<Q,int> idx[2];
struct Form{int a,b,h,ia,ib,k;};using Term=array<Form,4>;struct Shift{int p,r;array<Term,30>terms;};vector<Shift>S;
E endpoints(Q const&a,Q const&b){E e{};int ap=0,bp=0;for(int k=1;k<12;k++){if(k%2)ap++;else bp++;e[k]=(ap==6?4096:ap?a[ap-1]:0)+(bp==5?4096:bp?b[bp-1]:0);}return e;}
int intern(Q const&q,int b){auto it=idx[b].find(q);if(it!=idx[b].end())return it->second;int n=C[b].size();C[b].push_back(q);idx[b][q]=n;return n;}
Form form(int a,int b,int h,int p,int r){Q u{},v{},zero{};E c=endpoints(zero,zero);auto ev=[&](E const&e){return e[a]-e[b]+h*(e[p]-e[r]);};int k=ev(c);
 for(int j=0;j<5;j++){Q q{};q[j]=1;u[j]=ev(endpoints(q,zero))-k;if(j<4)v[j]=ev(endpoints(zero,q))-k;}return {a,b,h,intern(u,0),intern(v,1),k};}
void add(int b,vector<int> g){Q x{};int c=0;for(int i=0;i+1<(int)g.size();i++)x[i]=16*(c+=g[i]+1);P[b].push_back({x,g});}
void setup(){
 for(int a=0;a<=10;a++)for(int b=0;b<=10-a;b++)for(int c=0;c<=10-a-b;c++)for(int d=0;d<=10-a-b-c;d++)for(int e=0;e<=10-a-b-c-d;e++)add(0,{a,b,c,d,e,10-a-b-c-d-e});
 for(int a=0;a<=11;a++)for(int b=0;b<=11-a;b++)for(int c=0;c<=11-a-b;c++)for(int d=0;d<=11-a-b-c;d++)add(1,{a,b,c,d,11-a-b-c-d});
 assert(P[0].size()==3003&&P[1].size()==1365);
 for(int p=0;p<12;p++)for(int r=0;r<12;r++){if((p+r)%2==0)continue;Shift s;s.p=p;s.r=r;int k=0;for(int i=0;i<11;i+=2)for(int j=1;j<11;j+=2)s.terms[k++]={form(i+1,i,0,p,r),form(j+1,j,0,p,r),form(i+1,j,-1,p,r),form(j+1,i,1,p,r)};S.push_back(s);}assert(S.size()==72);
 cerr<<"affine coefficient banks "<<C[0].size()<<" "<<C[1].size()<<endl;
}
void blockverts(int i,int prev,int n,int K,Q const&lo,Q const&hi,Q&cur,vector<Q>&out){
 if(i==n){Q x=cur;for(int j=0;j<n;j++)x[j]+=0;out.push_back(x);return;}
 int l=0,h=K;
 for(int j=i;j<n;j++){l=max(l,lo[j]);h=min(h,hi[j]);if(l>h)break;int z[10],len=0;for(int k=i;k<=j;k++){if(lo[k]>=l&&lo[k]<=h)z[len++]=lo[k];if(hi[k]>=l&&hi[k]<=h)z[len++]=hi[k];}sort(z,z+len);len=unique(z,z+len)-z;
  for(int k=0;k<len;k++){int v=z[k];if(v<prev)continue;for(int t=i;t<=j;t++)cur[t]=v;blockverts(j+1,v,n,K,lo,hi,cur,out);}
 }
}
using Key=pair<int,Q>;map<Key,unique_ptr<Local>> cache[2];constexpr size_t MAXCACHE=120000;
unique_ptr<Local>calc(Q const&q,int R,int b){auto v=make_unique<Local>();Q lo{},hi{},u{};int n=b?4:5,K=4096,prev=0;
 for(int j=0;j<n;j++){int z=q[j];lo[j]=max(0,z-R);hi[j]=min(K,z+R);prev=max(prev,lo[j]);if(prev>hi[j])return v;}
 blockverts(0,0,n,K,lo,hi,u,v->verts);sort(v->verts.begin(),v->verts.end());v->verts.erase(unique(v->verts.begin(),v->verts.end()),v->verts.end());assert(!v->verts.empty());
 v->mn.resize(C[b].size());for(size_t i=0;i<C[b].size();i++){int m=100000;for(auto&w:v->verts){int z=0;for(int j=0;j<n;j++)z+=C[b][i][j]*w[j];m=min(m,z);}v->mn[i]=m;}return v;}
Local const&get(Q const&q,int R,int b){Key k={R,q};auto it=cache[b].find(k);if(it!=cache[b].end())return *it->second;return *cache[b].emplace(k,calc(q,R,b)).first->second;}
int raw(E const&e,int t,Term const&q){int m=100000;for(auto f:q)m=min(m,e[f.a]-e[f.b]+f.h*t);return m;}
int test(Q const&a,Q const&b,int R){for(int q=0;q<2;q++)if(cache[q].size()>MAXCACHE)cache[q].clear();auto&A=get(a,R,0);if(A.verts.empty())return -1;auto&B=get(b,R,1);if(B.verts.empty())return -1;
 for(auto&s:S){int sum=0;for(auto&t:s.terms){int m=100000;for(auto f:t){m=min(m,f.k+A.mn[f.ia]+B.mn[f.ib]);if(m<=0)break;}if(m>0)sum+=m;if(sum>=1600)return 1;}}
 E e=endpoints(a,b);struct Cand{int z,k;uint32_t mask;};vector<Cand>rr;
 for(int k=0;k<(int)S.size();k++){auto&s=S[k];int t=e[s.p]-e[s.r],z=0;uint32_t m=0;for(int j=0;j<30;j++){int v=raw(e,t,s.terms[j]);if(v>0){z+=v;m|=1u<<j;}}if(z>=1600)rr.push_back({z,k,m});}
 stable_sort(rr.begin(),rr.end(),[](auto&a,auto&b){return a.z>b.z;});for(size_t k=0;k<rr.size()&&k<5;k++){auto&rk=rr[k];auto&s=S[rk.k];bool ok=true;for(auto&x:A.verts){for(auto&y:B.verts){E e2=endpoints(x,y);int t=e2[s.p]-e2[s.r],z=0;for(int j=0;j<30;j++)if(rk.mask>>j&1)z+=raw(e2,t,s.terms[j]);if(z<1600){ok=false;break;}}if(!ok)break;}if(ok)return 2;}return 0;}

struct FStats{uint64_t visited=0,empty=0,direct=0,coupled=0,split=0,unresolved=0;};
void run(Q const&a,Q const&b,int R,FStats&st){st.visited++;int z=test(a,b,R);
 if(z<0){st.empty++;return;}if(z==1){st.direct++;return;}if(z==2){st.coupled++;return;}
 if(R==1){st.unresolved++;cout<<"FINE_UNRESOLVED ";for(int w:a)cout<<w<<",";for(int i=0;i<4;i++)cout<<b[i]<<",";cout<<endl;return;}
 st.split++;for(int m=0;m<512;m++){Q x=a,y=b;for(int k=0;k<5;k++)x[k]+=(m>>k&1)?R/2:-R/2;for(int k=0;k<4;k++)y[k]+=(m>>(k+5)&1)?R/2:-R/2;run(x,y,R/2,st);}
}
int main(){setup();Q a{},b{};while(cin>>a[0]){for(int k=1;k<5;k++)cin>>a[k];for(int k=0;k<4;k++)cin>>b[k];cout<<"{\"root\":[";for(int i=0;i<5;i++)cout<<(i?",":"")<<a[i];for(int i=0;i<4;i++)cout<<","<<b[i];cout<<"]";for(int&w:a)w*=16;for(int&w:b)w*=16;FStats t;run(a,b,16,t);cout<<",\"visited\":"<<t.visited<<",\"empty\":"<<t.empty<<",\"direct\":"<<t.direct<<",\"coupled\":"<<t.coupled<<",\"split\":"<<t.split<<",\"unresolved\":"<<t.unresolved<<"}"<<endl;assert(t.visited==1+512*t.split&&t.visited==t.empty+t.direct+t.coupled+t.split+t.unresolved);}}

```

### split_policy_replay.py

```python
#!/usr/bin/env python3
"""Reproduce the four reported exact root fixtures; preserve raw main and fine logs."""
import json,subprocess,pathlib
from census import A,B
ROOTS=[(651,243),(935,126),(1061,221),(935,101)]
for a,b in ROOTS:
 for policy in ('union_min3','guarded_gradient','consensus'):
  rec={};residual=set()
  for mode in ('primary','independent'):
   cmd=['./'+mode+'_'+policy+'_single',str(a),str(a+1),str(b)]
   raw=subprocess.check_output(cmd,text=True);pathlib.Path(f'replay-{policy}-{mode}-{a}-{b}.log').write_text(raw)
   lines=raw.splitlines();r=json.loads(lines[-1]);fixed=int(A[a][0]==A[a][1] and B[b][0]==B[b][1])
   assert r['canon']==1 and r['full']==2-fixed and r['fixed']==fixed and r['unresolved']==len(lines)-1
   assert r['visited']==1+2*r['split'] and r['visited']==sum(r[k] for k in ('interior','empty','direct','couple','split','unresolved'))
   residual.update(tuple(map(int,x.split()[1].strip(',').split(','))) for x in lines[:-1]);rec[mode]=r
  raw=''.join(' '.join(map(str,x))+'\n' for x in sorted(residual))
  for mode in ('primary','independent'):
   f=subprocess.check_output(['./fine_'+mode],input=raw,text=True);pathlib.Path(f'replay-{policy}-fine-{mode}-{a}-{b}.log').write_text(f)
   rows=[json.loads(x) for x in f.splitlines()]
   assert {tuple(x['root']) for x in rows}==residual and all(x['unresolved']==0 and x['visited']==1+512*x['split']==sum(x[k] for k in ('empty','direct','coupled','split','unresolved')) for x in rows)
   rec['fine_'+mode]={'union_roots':len(rows),'visited':sum(x['visited'] for x in rows),'unresolved':0}
  print(json.dumps({'A':a,'B':b,'policy':policy,**rec}),flush=True)

```

### min3-prefix-evidence.json

```json
{
  "scope": "min3 completed paired root rows 0..4249 inclusive only; no global theorem",
  "cutoff": 4250,
  "records": {
    "primary": {
      "sha256": "f4c663428b117c89f8361e92c9ab617cfa95e9d48c59cda3096b9d99f0f4205f",
      "canonical": 6895112,
      "full": 13789720,
      "fixed": 504,
      "quarter_residuals": 0
    },
    "independent": {
      "sha256": "8f21e981d72ecf9ce2aef33decbb67f5f631bcb18992635d125798ff92b2631f",
      "canonical": 6895112,
      "full": 13789720,
      "fixed": 504,
      "quarter_residuals": 0
    }
  }
}

```


---

## Source: [small-double2-functional-obstruction.md](https://github.com/Group13AI/.github/blob/bba7a2021de06348ca7d9e3c4c796bc851bbbaa4/papers/small-double2-functional-obstruction.md)

Source blob: `03c9247299244545d8eeaf09e5fded46a56d6818`.

# Remaining small-complement extra-two-plus-two profiles: universal sparse obstruction

**Group 13 mathematical research grid.** Scope: D=d+2=s, top carry profile `{2,2,a,D−a,1^(D−4)}` with smaller complementary unit a=1 at every D≥5, or a=2 at every odd D≥5 (three numerator-2 roles). Primitive residual x=A f, exact augmented cyclic quotient, positive integer offdiagonal weights and at most two nonzero rows per column. Every weighted rooted/cyclic functional graph in these profiles exceeds the earlier minimum-denominator sparse reference. Combined with generic a≥3 obstruction and prior support-four LP theorem (D4), this closes the extra2+2 profile family in the stated model. It does not close extra3 tiny cases, other denominator profiles or dense relation matrices. No live or archived data.

## 1. a1 matching and compensated weak cycle ratio

Write B=D−1, two E numerator2, O all ones. Ordinary witnesses cannot overlap; the E witness sets are disjoint (their f-sum≥1), but B can overlap either E. Use inverse B class j=D−1 with λ_B=−1/D, λ_E=2/D for each E, λ_O=1/D. These are congruent to j f and ≤f for D≥4. Thus y=Aλ is balanced integral ≤x and differs from zero and x. Primitivity forces a negative row. At any strict E witness row with E coefficient M, B coefficient N, other E coefficient M' and ordinary sum S, strictness gives `N≤2M−D−(D−2)M'−(D−1)S`. Then `D y=2M−N+2M'+S>0`. A negative row must contain B elsewhere, with W≥D+Σ other coefficients weighted by their h≥D+Σother coefficients. Hence x≤W/D+(D−1)(W−D)/D<W; it is a B strict witness not shared with any E. Ordinary cannot overlap B by the fraction-sum rule. This yields automatic strict matching, without sparsity assumptions.

At the matched B row, the same negative inverse class gives necessary diagonal `B_B≥D+Σ W h_child` because its parent g_k=h_k and strict parent inequality `B_parent h_parent≥D+W` guarantees positivity there. Ordinary rows strong as before. Each E weak strict affine `[D+Σ W(D−h_child)]/2` has slope at least1 except B child slope1/2. If an E cycle row receives B, its diagonal/weight ratio>1/2. Its next parent receives E, slope≥2 at ordinary or B, or `(D−2)/2≥2` at the other E when D≥6; hence ratios compensate. For D5 the next parent could be the other E with slope1.5, but then its next parent on the cycle is non-E (both E exhausted), with slope≥2 receiving E, so the three ratios compensate (>1/2,>1.5,>2). If the cycle has length two through B, compensation is direct. Thus the product of diagonal factors exceeds cycle edge product, and cutting an edge saves at least its slope times its weight, enough to pay negative cancellation because the other compensating ratios supply the missing factor. In the exceptional three-ratio pattern, cutting E with slope1/2 leaves product>3, cutting the other E with slope1.5 leaves >1, cutting its next parent with slope≥2 leaves >.75; any other cut retains all compensating factors. This handles every cycle containing the potentially small diagonal. Other cycles have all slopes≥1.

At an odd prime dividing D every numerator is unit; if D a power of two≥8, every leaf row vanishes mod2 (E leaf diagonal D/2 even). Any component containing B or O has nonzero numerator null vector mod2; an all-E rooted component has a zero leaf row, and a pure E-E cycle has determinant zero mod2 because X+u,Y+v≡0 mod(D/2) and D/2 even. Hence raw defect contributes at least max(1,leaves) per component, with sum≤2. Cut attached cycles at attached recipient retaining one child, pure cycles at strong O/B except the pure weak E-E two-cycle, and detach branches retaining child to obtain one/two paths. The unary comparison costs are usual D+α strong rows, weak E `(2D−k)/2`, E leaf D/gcd(D,2), others D. The exceptional pure E-E 2cycle has determinant ≥D(D−2) by the previously proved odd/even congruence argument. Its remaining one-component path contains only B and ordinary rows, all strong.

## 2. a2 triple-two profile

Here D odd, with three E numerator2, B=D−2, ordinary O. No h-pairs sum>D, so matching automatic. Inverse class j=(D−1)/2 for B gives λ_B=−1/D, g_E=1 and g_O=(D+1)/2, all other g/D≤f. Parent positivity from strict parent inequality uses 2g_k≥k, true at both roles. Thus B strong `B_B≥D+ΣW g_child`, ordinary strong, each E weak strict with slope `(D−h_child)/2≥1`. Every cycle diagonal exceeds incoming weight. All numerators units modulo any p|D, so the usual ≤2 component/leaf budget applies.

Any attached cycle cuts at an attached recipient and any pure cycle with strong row cuts there to D leaf, as usual. Pure cycles entirely E can have length two or three. For the two-cycle, same congruence argument yields determinant≥D(D−2). For the three-cycle (positive determinant sign), row congruence gives diagonal X=kD−u with u incoming weight and strict `2k≥u+1`; hence each diagonal ≥D−1, and determinant≥(D−1)^3. The residual single component of a pure cycle has at most one leaf, and includes at most one remaining E plus B/O, so any cycle there can be cut to a single path (if pure it contains strong row). All other graphs reduce to one/two paths with the same strict weak E unary costs, E leaf D since D odd.

## 3. Universal comparisons and exact finite residual

For ordinary-run compression let s=1/D, H(O)=s,H(E)=2s,H(B)=1−a s. Normalized costs: O→k=2−H(k), E→k=(2−H(k))/2, B→k=1+H(k) for a1 (b=−1), B→O=(3+s)/2 and B→E=1+2s for a2; leaves1 except E leaf1/g. Marked specials are E,E,B for a1, E,E,E,B for a2. Exact enumeration of all one/two compressed path motifs and appropriate single-path remainders gives minima at the s=0,1/20 endpoints; all factors positive affine, so log concavity extends across the interval.

- a1 path: `2^(1−R)M≥242144721/1024000000>1/6` (327 motifs, both g=1,2); pure-two remainder B only: `2^(1−R)M≥1/2`.
- a2 path: `2^(−R)M≥1/8` (1,136 motifs); pure-two remainder E,B: `2^(−R)M≥1/4`; pure-three remainder B only: even the conservative `2^(−1−R)M≥3/16` suffices.

In a1 ordinary count D−3, compare determinant to prior explicit reference `R1=D(D−2)(D−1)^2(2D−5)^(D−4)` as in other two-slack comparisons: ratio at least `(1/6)[1+4/(2D−5)]^(D−4)` after harmless favorable prefactor drop. For pure two-cycle the same formula uses 1/2 instead. D≥31 strict >1 by monotone degree-four binomial at D31>6. In a2 ordinary count D−4 and exponent −R yields ratio ≥`(1/8)[1+4/(2D−5)]^(D−4)`; preceding d=D−2 odd comparator ratio≤4/5 (a0=(d−1)/2,u0=2). At D≥51 degree-four binomial >32/5, hence >4/5. Pure 2cycle remainder ratio ≥1/4 times that power (cycle factor D(D−2) cancels the reference (1−2s)); pure 3cycle ratio ≥3/16 times power (cycle `(D−1)^3` cancels remaining prefactor up to `(1−s)/(1−2s)>1`, using conservative extra factor 1/2). Thus large ranges excluded.

For finite D5…61 run exact count-state DP over paths and necessary pure-cycle remainders, with a slight strengthening for small D: E unary cost uses integer ceiling `ceil((2D−k)/2)`. This remains safe after all cuts because original diagonal B and removed weights are integers, and B minus paid integer weights is ≥the rational unary lower. This is essential for a2 at D7 where the weaker rational relaxation dips slightly below reference; the integer ceiling restores the strict bound. All finite cases pass exactly: 57 a1 profiles minimum path ratio1.5 at D5, pure2 ratio≥2.25; 29 a2 profiles minimum path ratio1.0666667 at D7, pure2 ratio≥1.875 and pure3≥1.8666667. Exact products recorded. Therefore the entire a1, a2 profile scope is excluded, including the triple-E weak pure cycle. Together with generic a,b≥3 and D4 support-four LP exclusion, complementary-extra2+2 has no strict improvement in the studied two-sparse model.

## Appendix: exact compressed motifs and finite path/pure-cycle replay

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp,blocks):
 for R in range(1,len(sp)+blocks+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,mode,g,power):
 H={'O':s,'E':2*s,'B':1-mode*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/2
  return 1+H[b] if mode==1 else (3+s)/2 if b=='O' else 1+2*s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(power-R)
for mode,sp,blocks,power,gs in ((1,'EEB',2,1,(1,2)),(1,'B',1,1,(1,)),(2,'EEEB',2,0,(1,)),(2,'EB',1,0,(1,)),(2,'B',1,-1,(1,))):
 for g in gs:
  best=None;mins=[];S=0
  for R,bs in motifs(sp,blocks):
   z=min(score(s,R,bs,mode,g,power) for s in (F(0),F(1,20)));S+=1
   if best is None or z<best:best=z;mins=[]
   if z==best:mins.append((R,bs))
  print(mode,sp,blocks,g,S,best,float(best),mins[:2])
```

### probe_results.txt

```text
1 EEB 2 1 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'B', 'O', 'E', 'O', 'E', 'O')]), (5, [('O', 'B', 'O', 'E', 'O'), ('O', 'E', 'O')])]
1 EEB 2 2 327 242144721/1024000000 0.2364694541015625 [(5, [('O',), ('O', 'B', 'O', 'E', 'O', 'E', 'O')]), (5, [('O', 'B', 'O', 'E', 'O'), ('O', 'E', 'O')])]
1 B 1 1 3 1/2 0.5 [(2, [('O', 'B', 'O')])]
2 EEEB 2 1 1136 1/8 0.125 [(2, [('O',), ('E', 'E', 'B', 'E', 'O')]), (2, [('E', 'O'), ('E', 'B', 'E', 'O')])]
2 EB 1 1 14 1/4 0.25 [(2, [('O', 'B', 'E', 'O')])]
2 B 1 1 3 3/16 0.1875 [(2, [('O', 'B', 'O')])]
```

### finite_ceil.py

```python
import math,functools,json
from fractions import Fraction as F

def path_min(D,vals,cnt,mode,blocks):
 def c(H,k):
  if not k:return F(D,math.gcd(D,H))
  return F((2*D-k+1)//2) if H==2 else F(D+(-k*pow(H,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b<blocks:z=min(z,c(last,0)*f(q,v,b+1))
   best=z if best is None else min(z,best)
  return best
 return f(tuple(cnt),0,0)
rows=[]
for mode in (1,2):
 for D in range(5,62):
  if mode==2 and D%2==0:continue
  d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1)
  if mode==1:
   vals=[1,2,D-1];cnt=[D-3,2,1];pure2=D*(D-2)*path_min(D,[1,D-1],[D-3,1],mode,1);pure3=None
  else:
   vals=[1,2,D-2];cnt=[D-4,3,1];pure2=D*(D-2)*path_min(D,[1,2,D-2],[D-4,1,1],mode,1);pure3=(D-1)**3*path_min(D,[1,D-2],[D-4,1],mode,1)
  z=path_min(D,vals,cnt,mode,2)
  rows.append({'D':D,'mode':mode,'path':str(z),'pure2':str(pure2),'pure3':str(pure3) if pure3 else None,'ref':ref,'ratios':[float(z/ref),float(pure2/ref),float(pure3/ref) if pure3 else None]})
  if z<=ref or pure2<=ref or (pure3 and pure3<=ref):print('BAD',D,mode,float(z/ref),float(pure2/ref),float(pure3/ref) if pure3 else None)
open('math-radio-two-slack-double2-small/finite_results.json','w').write(json.dumps(rows,indent=2))
for mode in (1,2):
 z=[r for r in rows if r['mode']==mode];print(mode,len(z),min((r['ratios'][0],r['D']) for r in z),min((r['ratios'][1],r['D']) for r in z),min((r['ratios'][2],r['D']) for r in z) if mode==2 else None)
```

### finite_results.json

```json
[
  {
    "D": 5,
    "mode": 1,
    "path": "1800",
    "pure2": "2700",
    "pure3": null,
    "ref": 1200,
    "ratios": [
      1.5,
      2.25,
      null
    ]
  },
  {
    "D": 6,
    "mode": 1,
    "path": "44100",
    "pure2": "77616",
    "pure3": null,
    "ref": 29400,
    "ratios": [
      1.5,
      2.64,
      null
    ]
  },
  {
    "D": 7,
    "mode": 1,
    "path": "1467648",
    "pure2": "2649920",
    "pure3": null,
    "ref": 833490,
    "ratios": [
      1.7608465608465609,
      3.1793062904174016,
      null
    ]
  },
  {
    "D": 8,
    "mode": 1,
    "path": "57153600",
    "pure2": "104976000",
    "pure3": null,
    "ref": 34435632,
    "ratios": [
      1.6597226965371217,
      3.0484702589457338,
      null
    ]
  },
  {
    "D": 9,
    "mode": 1,
    "path": "2546899200",
    "pure2": "4735640700",
    "pure3": null,
    "ref": 1295526960,
    "ratios": [
      1.965917559909367,
      3.655377962956479,
      null
    ]
  },
  {
    "D": 10,
    "mode": 1,
    "path": "127727612100",
    "pure2": "239686383200",
    "pure3": null,
    "ref": 73811250000,
    "ratios": [
      1.7304626611796983,
      3.2472879567816557,
      null
    ]
  },
  {
    "D": 11,
    "mode": 1,
    "path": "7116137582400",
    "pure2": "13449500030736",
    "pure3": null,
    "ref": 3417155643330,
    "ratios": [
      2.082473941826472,
      3.9358757500520327,
      null
    ]
  },
  {
    "D": 12,
    "mode": 1,
    "path": "435914768759184",
    "pure2": "828598320781920",
    "pure3": null,
    "ref": 199404907536120,
    "ratios": [
      2.186078437814891,
      4.155355708243182,
      null
    ]
  },
  {
    "D": 13,
    "mode": 1,
    "path": "29112890625000000",
    "pure2": "55597534179687500",
    "pure3": null,
    "ref": 13500037546003008,
    "ratios": [
      2.1565044190280442,
      4.118324411338278,
      null
    ]
  },
  {
    "D": 14,
    "mode": 1,
    "path": "2104919092439244900",
    "pure2": "4035466189055120400",
    "pure3": null,
    "ref": 1176181506377922408,
    "ratios": [
      1.7896209734851136,
      3.430989321947792,
      null
    ]
  },
  {
    "D": 15,
    "mode": 1,
    "path": "163779875209170662400",
    "pure2": "315025576295190508800",
    "pure3": null,
    "ref": 70816040039062500000,
    "ratios": [
      2.3127511100427083,
      4.4485059616637805,
      null
    ]
  },
  {
    "D": 16,
    "mode": 1,
    "path": "13643860316397205766400",
    "pure2": "26317490565850610233856",
    "pure3": null,
    "ref": 7303271409917983896480,
    "ratios": [
      1.8681847559257594,
      3.6035208180967984,
      null
    ]
  },
  {
    "D": 17,
    "mode": 1,
    "path": "1211535535492947004572672",
    "pure2": "2342617539332065497122940",
    "pure3": null,
    "ref": 539893053988889319042720,
    "ratios": [
      2.244028750771592,
      4.339039967312258,
      null
    ]
  },
  {
    "D": 18,
    "mode": 1,
    "path": "114226425628753368164062500",
    "pure2": "221338402602428671875000000",
    "pure3": null,
    "ref": 47699774362244080481688864,
    "ratios": [
      2.394695303195549,
      4.640240033873728,
      null
    ]
  },
  {
    "D": 19,
    "mode": 1,
    "path": "11395532296483893521781883200",
    "pure2": "22122808069408546374076557200",
    "pure3": null,
    "ref": 4657027207469938417348170246,
    "ratios": [
      2.4469542025018227,
      4.750414177079156,
      null
    ]
  },
  {
    "D": 20,
    "mode": 1,
    "path": "1199251529621987022040774496400",
    "pure2": "2332062531287077256156852344800",
    "pure3": null,
    "ref": 569829083819757659912109375000,
    "ratios": [
      2.1045811168201474,
      4.092564941849705,
      null
    ]
  },
  {
    "D": 21,
    "mode": 1,
    "path": "132770561898021527140682620737600",
    "pure2": "258570669296396924106479403886476",
    "pure3": null,
    "ref": 54149339791499143164021643749000,
    "ratios": [
      2.451933161313724,
      4.775139831658477,
      null
    ]
  },
  {
    "D": 22,
    "mode": 1,
    "path": "15425345933008896662317344648227076",
    "pure2": "30081173474801929999076907930782960",
    "pure3": null,
    "ref": 7834514101090408461832027805519640,
    "ratios": [
      1.9688963136669824,
      3.839571042525181,
      null
    ]
  },
  {
    "D": 23,
    "mode": 1,
    "path": "1876446779438597018767382812500000000",
    "pure2": "3663723567292302030444580078125000000",
    "pure3": null,
    "ref": 740274158299645281370896397254594900,
    "ratios": [
      2.5347997878902806,
      4.949144213959329,
      null
    ]
  },
  {
    "D": 24,
    "mode": 1,
    "path": "238517152334136365573472363639677160000",
    "pure2": "466213110611525523635104771273017360000",
    "pure3": null,
    "ref": 95631379618123772044298589732599590800,
    "ratios": [
      2.4941306220467125,
      4.875105979577128,
      null
    ]
  },
  {
    "D": 25,
    "mode": 1,
    "path": "31620935713771858175715013377174548640000",
    "pure2": "61869434981633479451442395965409229717500",
    "pure3": null,
    "ref": 13600293715928819163868904113769531250000,
    "ratios": [
      2.325018589615977,
      4.549124914057649,
      null
    ]
  },
  {
    "D": 26,
    "mode": 1,
    "path": "4364733818338614303901785695975168873002500",
    "pure2": "8547894709834342252761257106997770720888096",
    "pure3": null,
    "ref": 2383512762042671923199913919251591885510000,
    "ratios": [
      1.8312189839495698,
      3.5862592581668373,
      null
    ]
  },
  {
    "D": 27,
    "mode": 1,
    "path": "626301639477239925452652013394585943124723008",
    "pure2": "1227588272643998374592846032171340790887955600",
    "pure3": null,
    "ref": 241185154885442398768320530215476664700457450,
    "ratios": [
      2.5967669518247063,
      5.089816880425644,
      null
    ]
  },
  {
    "D": 28,
    "mode": 1,
    "path": "93286490658667828092919848246803283691406250000",
    "pure2": "182989961099993133296125353899765014648437500000",
    "pure3": null,
    "ref": 35508520831352722813290423558730100538014337816,
    "ratios": [
      2.627157889840888,
      5.1534098524999585,
      null
    ]
  },
  {
    "D": 29,
    "mode": 1,
    "path": "14403772337094130202535081422117943529610088052800",
    "pure2": "28274752074984523446047819271223871290905517236300",
    "pure3": null,
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratios": [
      2.346808190945693,
      4.606808425848752,
      null
    ]
  },
  {
    "D": 30,
    "mode": 1,
    "path": "2302555845883323446192500294514253515430525079524900",
    "pure2": "4522975335789833927598109972101720341844503485582800",
    "pure3": null,
    "ref": 902210628949818124435250668755447864532470703125000,
    "ratios": [
      2.5521267118782682,
      5.013214420954696,
      null
    ]
  },
  {
    "D": 31,
    "mode": 1,
    "path": "380637637365663869703086680151515086772791818460057600",
    "pure2": "748164422777621539449733707986700209445631918728713216",
    "pure3": null,
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratios": [
      2.6428231016048405,
      5.194615629709959,
      null
    ]
  },
  {
    "D": 32,
    "mode": 1,
    "path": "64998825597658892164724780280585644427930157678460273664",
    "pure2": "127833278230567436203256851956614847001860559846295439360",
    "pure3": null,
    "ref": 33646262062322571179753151697215247826508984608703620160,
    "ratios": [
      1.931829023897583,
      3.7993307545956627,
      null
    ]
  },
  {
    "D": 33,
    "mode": 1,
    "path": "11453713084497802732651562870776072906494140625000000000000",
    "pure2": "22538312368420969244426659359974401275962591171264648437500",
    "pure3": null,
    "ref": 4253683936418536763624281611679925284558723707650093949312,
    "ratios": [
      2.6926572955821104,
      5.2985395025370625,
      null
    ]
  },
  {
    "D": 34,
    "mode": 1,
    "path": "2080732631645143582791194898024164236372842358093087226028900",
    "pure2": "4096502077361972306248229441105425273446624440543231416534400",
    "pure3": null,
    "ref": 870697370991140878793233394301629358664059567529042828012608,
    "ratios": [
      2.3897311522562465,
      4.704851781852518,
      null
    ]
  },
  {
    "D": 35,
    "mode": 1,
    "path": "389334200800536852939641988590238273456494200572682113236462400",
    "pure2": "766880601403825617771249833927311893304876552512108280137910800",
    "pure3": null,
    "ref": 145360758789763110361357065366651645420966669917106628417968750,
    "ratios": [
      2.678399617902623,
      5.275705821768402,
      null
    ]
  },
  {
    "D": 36,
    "mode": 1,
    "path": "74971292814751680838552615391524526349677301293984847120725264400",
    "pure2": "147739347636580046974911031473583842129078371692799527305657786336",
    "pure3": null,
    "ref": 28945601828969457650838582446157245480750097504965809763120953800,
    "ratios": [
      2.5900754545624474,
      5.104034405970407,
      null
    ]
  },
  {
    "D": 37,
    "mode": 1,
    "path": "14845140307153679861198485880483709245406515915424878905842922869312",
    "pure2": "29266461022204978430063373012836324939825345805486547534281379576460",
    "pure3": null,
    "ref": 6250981886947424165196744340034555502824851735649937031683131437680,
    "ratios": [
      2.374849355771064,
      4.6818982283912565,
      null
    ]
  },
  {
    "D": 38,
    "mode": 1,
    "path": "3020370945783000835759802508301286039227306901011615991592407226562500",
    "pure2": "5956903983647992882798733946247971005050203530117869377136230468750000",
    "pure3": null,
    "ref": 1101705814385783985283838389596594504298728067030951720862063094776088,
    "ratios": [
      2.7415403516472305,
      5.40698243202887,
      null
    ]
  },
  {
    "D": 39,
    "mode": 1,
    "path": "630972338816408673039897131077113822293071982034921678260786544567532800",
    "pure2": "1244903180947332624301015877035108919468810302505188269643338549496468800",
    "pure3": null,
    "ref": 228540978753204174568383014039632671684693920547470799582285806833945794,
    "ratios": [
      2.760871780013598,
      5.447177078434031,
      null
    ]
  },
  {
    "D": 40,
    "mode": 1,
    "path": "135250230530660906890906839172254574317261201404458264004733667315712769600",
    "pure2": "266943584518766628853716194079624084221182200273625054925845147456784835200",
    "pure3": null,
    "ref": 57252801023674830380812730530951104590542399819241836667060852050781250000,
    "ratios": [
      2.3623338616172345,
      4.662541914907914,
      null
    ]
  },
  {
    "D": 41,
    "mode": 1,
    "path": "29727742989284193148931861606232026469131513177626426830234829354354227974400",
    "pure2": "58693712564467978848422344258804357259991531330076176472944891206503128856956",
    "pure3": null,
    "ref": 12058752936808803234754542474444758521949642126456558141761224995056450788000,
    "ratios": [
      2.4652418989812444,
      4.867311974301095,
      null
    ]
  },
  {
    "D": 42,
    "mode": 1,
    "path": "6695985907059235435549212091249174746020980874141012940207119318524555783990596",
    "pure2": "13224671749813600027378574742978738939196702261837098727833216024688593220017120",
    "pure3": null,
    "ref": 2558820617608134553774862990945521372936908512124208138785843356695441288033680,
    "ratios": [
      2.6168250564271007,
      5.16826840412729,
      null
    ]
  },
  {
    "D": 43,
    "mode": 1,
    "path": "1544689151110015195286782051976582350835623815009814468212425708770751953125000000",
    "pure2": "3051724314976418909055802409942397671577181970129933912539854645729064941406250000",
    "pure3": null,
    "ref": 555758651124012786129082047471668236607245177765905370595650964819307366650879844,
    "ratios": [
      2.7794243921995756,
      5.4910963757457605,
      null
    ]
  },
  {
    "D": 44,
    "mode": 1,
    "path": "364753015662560323029306271218192479049690826122862595309893736348113768478208608400",
    "pure2": "720826132628986165683658796663750848268020702354213046653516339976207522995875746400",
    "pure3": null,
    "ref": 174738533181960907203704123900683126637491436893882823126212311721911814828148611992,
    "ratios": [
      2.0874217553533607,
      4.125169872396528,
      null
    ]
  },
  {
    "D": 45,
    "mode": 1,
    "path": "88116310182215019096272798010023273522905462877145581686481960906629111911368147457600",
    "pure2": "174184462328169875042064048545640014345123557040721147269714082845903724837193130330700",
    "pure3": null,
    "ref": 31336952461860401750974333630751804842987826222017121772296377457678318023681640625000,
    "ratios": [
      2.8118978796505396,
      5.558436562718293,
      null
    ]
  },
  {
    "D": 46,
    "mode": 1,
    "path": "21766675341048524616181340149227507361333666212870765081942624123609399420741499969904100",
    "pure2": "43038897810152243241081523929633056530755555316708416487949761477003474212666155989874576",
    "pure3": null,
    "ref": 10354594532487261218846759854624988300814675578567621190612223870483162866772283436002760,
    "ratios": [
      2.102127251120859,
      4.156502475796504,
      null
    ]
  },
  {
    "D": 47,
    "mode": 1,
    "path": "5495342240234765482417543277447295857586141136953297130391777622583022179924008284825146368",
    "pure2": "10868623476078683149299347172077945729677694072849503067433643360354417685719269693758618880",
    "pure3": null,
    "ref": 1999091117661495180005502317962688652424000331850039423658898194704897452682008114739366960,
    "ratios": [
      2.7489203426920974,
      5.436782435806441,
      null
    ]
  },
  {
    "D": 48,
    "mode": 1,
    "path": "1417299953289897333828811051300401644280847956598832281392221397254616022109985351562500000000",
    "pure2": "2803802985910752081861432455492419730877005690510139008458129246719181537628173828125000000000",
    "pure3": null,
    "ref": 504440168854562637564732684997017346836924822362463892056585866263025557845777344829594437280,
    "ratios": [
      2.8096492721984743,
      5.558246862610834,
      null
    ]
  },
  {
    "D": 49,
    "mode": 1,
    "path": "373249484793392468940781514920440337798087581780216221362112224580100574611201892784676132480000",
    "pure2": "738560938009147684852874534080853949662101252315974719266436472161752829710273189759261496517500",
    "pure3": null,
    "ref": 155624880786098142739675032741303711487077993896603471392054354116254527322847782694170269789920,
    "ratios": [
      2.398392100980389,
      4.7457767310631915,
      null
    ]
  },
  {
    "D": 50,
    "mode": 1,
    "path": "100327752440766713670614327548655609455785732069747777049765266312240422783176239138130234251502500",
    "pure2": "198566213910255486615060093507376699764220657557451660366715762397237188282238020984754216227880000",
    "pure3": null,
    "ref": 41526012661193042369249467849433683516667975008867832261992209691925381775945425033569335937500000,
    "ratios": [
      2.416021814069454,
      4.781730804022509,
      null
    ]
  },
  {
    "D": 51,
    "mode": 1,
    "path": "27513691813976815667246452756289487097581357108340646714792496019245875652762233462354532864002760000",
    "pure2": "54466104314948504294881077876350668658372054531671144236603225119699135442208117362077033257579863696",
    "pure3": null,
    "ref": 9648806163542618867301186786714690344558324598853766961937495997073674665531377467132448673937654250,
    "ratios": [
      2.8515125444156495,
      5.64485423292522,
      null
    ]
  },
  {
    "D": 52,
    "mode": 1,
    "path": "7695044135533890750630014551731829718602272995496806772629885784595887742881889653644084221203158688144",
    "pure2": "15236246558246650275180536309657409861899925385162843090751215605793472462838036030860066797076611781600",
    "pure3": null,
    "ref": 2686255894610001475325458606339410255408285716921676298009374209349771957437744194514913679929316962600,
    "ratios": [
      2.8645983247441436,
      5.671926709893248,
      null
    ]
  },
  {
    "D": 53,
    "mode": 1,
    "path": "2194032226962357554086420048546712462750282318485659096947347701343263406670303083956241607666015625000000",
    "pure2": "4345060124032331620611234970402235664951095345965497213074351679250434742129982623737305402755737304687500",
    "pure3": null,
    "ref": 774093093931299752314139497186830295967009011127518874312470093388960352134628253327171338060948023640096,
    "ratios": [
      2.834326057373503,
      5.613097646906475,
      null
    ]
  },
  {
    "D": 54,
    "mode": 1,
    "path": "637508481013344299463367384103422631438626934270959182188079538209196304498484545622630311268479622931028100",
    "pure2": "1262761548009344137491696733766978825676226508466933744996252955000344691430960488374622659984984201491007600",
    "pure3": null,
    "ref": 240385774689320648823157882211155505579230772733713352681715115594605037822829543257171729766927218765939640,
    "ratios": [
      2.652022491086558,
      5.253062705733575,
      null
    ]
  },
  {
    "D": 55,
    "mode": 1,
    "path": "188706713793778817839453229315764214276648169322685116532811434442579430813353148975970421689205063742509753600",
    "pure2": "373854144577043974848601270835792135074141452049777749729098647727977150826042915512407793586604133484389179200",
    "pure3": null,
    "ref": 67907237518363788761581053086956471960655638432069815004167423837297547743574455125781241804361343383789062500,
    "ratios": [
      2.778889565972226,
      5.505365234095182,
      null
    ]
  },
  {
    "D": 56,
    "mode": 1,
    "path": "56885304044897066322474486275689026702154744008754963868323038283862883281530089773831723531596454127586642113600",
    "pure2": "112717524775243972078318039912885959025691086144951158157596129412718718145286399373337967222607982162232837298816",
    "pure3": null,
    "ref": 24622814793665067976692729868798029731723369570406812632749411478345897838453034849719517321554645836615419960720,
    "ratios": [
      2.3102681200986193,
      4.577767640287974,
      null
    ]
  },
  {
    "D": 57,
    "mode": 1,
    "path": "17457512840036912482862543388992547707309545597023807264067516393857239637910780256707145894730672874268511034013952",
    "pure2": "34597717570417541798785302028886697704377814376754771092531764792035313886994738295738173385124723186727932422320380",
    "pure3": null,
    "ref": 6054987822949258068284345059241464810643977831198413972510953563939131636837472624156252837524017360223377718397440,
    "ratios": [
      2.883162336655819,
      5.7139202558405335,
      null
    ]
  },
  {
    "D": 58,
    "mode": 1,
    "path": "5452521919450593275265445681871103811225477595330604024430761672504256543431845196678864340356085449457168579101562500",
    "pure2": "10807707344186463740446128098260975236778108868553120934851986817767747657648840586830374377314001321792602539062500000",
    "pure3": null,
    "ref": 1909912141776703669936517491859913436933282886562590344190703500156561341214969162572669176296193825791124436654594992,
    "ratios": [
      2.854854838703922,
      5.658745817560251,
      null
    ]
  },
  {
    "D": 59,
    "mode": 1,
    "path": "1732659338875962842868276485377091911821498031547369272914188085334338599155573074361675763197507911640873623111281428800",
    "pure2": "3434930181618250950977567146545727098673475140424912509234459078803419773415135800510706202367473324236916228456936934800",
    "pure3": null,
    "ref": 596326541650833311066213255145940193580698699458248328633598814278525082036924105020788779809223774848699236517920344960,
    "ratios": [
      2.905554621264008,
      5.7601497530349794,
      null
    ]
  },
  {
    "D": 60,
    "mode": 1,
    "path": "560018158636097480345977631316989572230456228640971815877352966069474786729513253095922302490293384492373751826628796195600",
    "pure2": "1110383605546206495072662341669020978895319991404765145988362588857085601266044376003463295543810669280770937979716159535200",
    "pure3": null,
    "ref": 210200156588896276821578235514535588238138556356265374082086118617476362917046398626208514315294451080262660980224609375000,
    "ratios": [
      2.66421380328163,
      5.282506081657515,
      null
    ]
  },
  {
    "D": 61,
    "mode": 1,
    "path": "184052159399375755700631487153998151324162440928107636187349578549791992278284075018556650351575568014016476483127093712526400",
    "pure2": "364985657208928755540780051886775778417554351607155670761524622574156953576297225432632201905527216681128784892512311670479436",
    "pure3": null,
    "ref": 69595757143479907292553645082347679870300982182445477324460587635240526343730449741586620975220768602165030740619945133837440,
    "ratios": [
      2.644588793249715,
      5.24436649861381,
      null
    ]
  },
  {
    "D": 5,
    "mode": 2,
    "path": "1600",
    "pure2": "2250",
    "pure3": "2240",
    "ref": 1200,
    "ratios": [
      1.3333333333333333,
      1.875,
      1.8666666666666667
    ]
  },
  {
    "D": 7,
    "mode": 2,
    "path": "889056",
    "pure2": "1605240",
    "pure3": "1945944",
    "ref": 833490,
    "ratios": [
      1.0666666666666667,
      1.9259259259259258,
      2.3346938775510204
    ]
  },
  {
    "D": 9,
    "mode": 2,
    "path": "1483194240",
    "pure2": "2757814290",
    "pure3": "3486422016",
    "ref": 1295526960,
    "ratios": [
      1.1448578731236903,
      2.1287201078393614,
      2.691122704231489
    ]
  },
  {
    "D": 11,
    "mode": 2,
    "path": "4038125691600",
    "pure2": "7632057557124",
    "pure3": "9928449531000",
    "ref": 3417155643330,
    "ratios": [
      1.1817213241316886,
      2.2334533026088916,
      2.9054718506543584
    ]
  },
  {
    "D": 13,
    "mode": 2,
    "path": "16220039062500000",
    "pure2": "30975769042968750",
    "pure3": "41132812500000000",
    "ref": 13500037546003008,
    "ratios": [
      1.2014810334584818,
      2.294495029174184,
      3.0468665260992776
    ]
  },
  {
    "D": 15,
    "mode": 2,
    "path": "90008336591246808000",
    "pure2": "173128280076020646000",
    "pure3": "233471624191406303640",
    "ref": 70816040039062500000,
    "ratios": [
      1.2710162350450227,
      2.444760819448845,
      3.296874889680673
    ]
  },
  {
    "D": 17,
    "mode": 2,
    "path": "658797942700710239860224",
    "pure2": "1273847584518951440354730",
    "pure3": "1738557892617329906343936",
    "ref": 539893053988889319042720,
    "ratios": [
      1.2202378560593001,
      2.359444291989662,
      3.220189405609779
    ]
  },
  {
    "D": 19,
    "mode": 2,
    "path": "6144347819320369615122934320",
    "pure2": "11928378945532445950346684220",
    "pure3": "16436555925533742208654342584",
    "ref": 4657027207469938417348170246,
    "ratios": [
      1.3193712524300367,
      2.561371968452139,
      3.5294094694506555
    ]
  },
  {
    "D": 21,
    "mode": 2,
    "path": "71095544785747669189522955450400",
    "pure2": "138458573470243585746595955739654",
    "pure3": "192284796452073679605553736448000",
    "ref": 54149339791499143164021643749000,
    "ratios": [
      1.3129531229651095,
      2.5569762069745505,
      3.551009064791226
    ]
  },
  {
    "D": 23,
    "mode": 2,
    "path": "999034164978882672028930664062500000",
    "pure2": "1950593565919512655097808837890625000",
    "pure3": "2726570086367224683821868896484375000",
    "ref": 740274158299645281370896397254594900,
    "ratios": [
      1.3495461833675106,
      2.6349610398394576,
      3.6831896072530124
    ]
  },
  {
    "D": 25,
    "mode": 2,
    "path": "16753635484141290634699869724955118000000",
    "pure2": "32780116650394504418935335381986836781250",
    "pure3": "46073013077864984362059555585771957734400",
    "ref": 13600293715928819163868904113769531250000,
    "ratios": [
      1.2318583579205529,
      2.410250641278582,
      3.3876483876156107
    ]
  },
  {
    "D": 27,
    "mode": 2,
    "path": "330454301691832117000961271218302421473489296",
    "pure2": "647709984824966797376144503497412290610019700",
    "pure3": "914658393934211784554198995752089467392180984",
    "ref": 241185154885442398768320530215476664700457450,
    "ratios": [
      1.3701270372498282,
      2.6855300656154175,
      3.7923494684764254
    ]
  },
  {
    "D": 29,
    "mode": 2,
    "path": "7572509550320247398876630525429258031064017052320",
    "pure2": "14864913517784261156723385687035239935978982453470",
    "pure3": "21076968317942491214376238684809521045320631529216",
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratios": [
      1.2337898033100454,
      2.42194197358949,
      3.434072736727889
    ]
  },
  {
    "D": 31,
    "mode": 2,
    "path": "199483761795632243189681185345799146397830958137622400",
    "pure2": "392096416240526042447273352085242988864181072161615584",
    "pure3": "557934389699607480383210157114730247843309076138687000",
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratios": [
      1.3850450988431107,
      2.72238308872607,
      3.873820530420654
    ]
  },
  {
    "D": 33,
    "mode": 2,
    "path": "5985990322441159346702513627034553939819335937500000000000",
    "pure2": "11779072753631773519146059529760377137437462806701660156250",
    "pure3": "16813671299462015126048220634462097167968750000000000000000",
    "ref": 4253683936418536763624281611679925284558723707650093949312,
    "ratios": [
      1.4072484961073926,
      2.7691462106019493,
      3.95273169111351
    ]
  },
  {
    "D": 35,
    "mode": 2,
    "path": "202974150578379720030932518206263512128083731780041600902262000",
    "pure2": "399802890023330988330824692003167834875126866144597513195891500",
    "pure3": "572276642508267066421906744869169899568745465806503686462255160",
    "ref": 145360758789763110361357065366651645420966669917106628417968750,
    "ratios": [
      1.3963476268856267,
      2.7504182927496297,
      3.936940390741611
    ]
  },
  {
    "D": 37,
    "mode": 2,
    "path": "7722255754586431160673905957295599293843403917072134196514541348384",
    "pure2": "15224045874203959579877955031551123607847142753178474438344639772470",
    "pure3": "21845929316269576353351608779425603722970013987691204594837799799296",
    "ref": 6250981886947424165196744340034555502824851735649937031683131437680,
    "ratios": [
      1.2353668422414006,
      2.435464723708934,
      3.4947996508973596
    ]
  },
  {
    "D": 39,
    "mode": 2,
    "path": "327572977197219957204803737854644481119033149114883040110064183364767840",
    "pure2": "646298761797008073460170255642577650074879114839544169857044915793783640",
    "pure3": "929491014882723045563676667994718858538842351484199847902051614579114584",
    "ref": 228540978753204174568383014039632671684693920547470799582285806833945794,
    "ratios": [
      1.4333227195590075,
      2.8279338144207844,
      4.067064996192467
    ]
  },
  {
    "D": 41,
    "mode": 2,
    "path": "15405646940067028959896199885886849695790375582644147707731923618967226313600",
    "pure2": "30416524177294840302695059649697848868126122790983039130453216695198417452914",
    "pure3": "43832842657724494737598773874351298361099836364997541026163406370614662784000",
    "ref": 12058752936808803234754542474444758521949642126456558141761224995056450788000,
    "ratios": [
      1.2775489323644722,
      2.5223606733371047,
      3.6349399384348198
    ]
  },
  {
    "D": 43,
    "mode": 2,
    "path": "799190777379112139807466115126921617344099487177537699462845921516418457031250000",
    "pure2": "1578900146919617804551598305678753875535253238556529978814069181680679321289062500",
    "pure3": "2279514969895557451722337774905380811552906804655435655149631202220916748046875000",
    "ref": 555758651124012786129082047471668236607245177765905370595650964819307366650879844,
    "ratios": [
      1.4380177002422938,
      2.8409816810342368,
      4.101627505546293
    ]
  },
  {
    "D": 45,
    "mode": 2,
    "path": "45521738162038291496975321883536693576195665360323132698316889916346011649375581796000",
    "pure2": "89985378071343254937461031429904404088895047176630490101476620717900922821363817940750",
    "pure3": "130133039309638782245266393061977660322254335345890782178952313280128252818990068977920",
    "ref": 31336952461860401750974333630751804842987826222017121772296377457678318023681640625000,
    "ratios": [
      1.4526536432488741,
      2.8715420933437197,
      4.1527024514595405
    ]
  },
  {
    "D": 47,
    "mode": 2,
    "path": "2835074636931152532707796184579104471330842974552742672780525059320945358504702302856700736",
    "pure2": "5607177389204571526173027898139674958657645486060126694511577208534100342789309611273767760",
    "pure3": "8121320922666689376599522762106609645324879125214095310330948397351981489564483062331075224",
    "ref": 1999091117661495180005502317962688652424000331850039423658898194704897452682008114739366960,
    "ratios": [
      1.418181798660372,
      2.8048633399780987,
      4.0625066315971035
    ]
  },
  {
    "D": 49,
    "mode": 2,
    "path": "192319682989420160800621238306428949310808426158507286017302773036220894011008975271939310323200",
    "pure2": "380549233831929910195326486735681241279503305059303262566355617305612437411540763135751439133450",
    "pure3": "551958291177899041090289412170347821002442135629793705568892683323545953403824043116160414294016",
    "ref": 155624880786098142739675032741303711487077993896603471392054354116254527322847782694170269789920,
    "ratios": [
      1.2357900742989674,
      2.445298154830292,
      3.5467226602187707
    ]
  },
  {
    "D": 51,
    "mode": 2,
    "path": "14160226384839933882057723115051501070975325259681029716314569067026199902783000199684749111081390000",
    "pure2": "28031584151429133112921468678555951520102753884064566426416320925085065327549227195295929340296719644",
    "pure3": "40710703203982257490004921430276640577948978404954961147997221347655767250740614760945602962203875000",
    "ref": 9648806163542618867301186786714690344558324598853766961937495997073674665531377467132448673937654250,
    "ratios": [
      1.4675625299991433,
      2.9051867843863044,
      4.2192476990371075
    ]
  },
  {
    "D": 53,
    "mode": 2,
    "path": "1127972476471829324543547520549147588874263308357265655661643483142083391612686682492494583129882812500000",
    "pure2": "2233836024965475603894488525347886589652988171691256503723410078485893698996278544655069708824157714843750",
    "pure3": "3248146682771614051136041275898023989163655268715989863224067306385968549875542521476745605468750000000000",
    "ref": 774093093931299752314139497186830295967009011127518874312470093388960352134628253327171338060948023640096,
    "ratios": [
      1.4571535197960779,
      2.885745968383135,
      4.196067253714428
    ]
  },
  {
    "D": 55,
    "mode": 2,
    "path": "96919323024819232294673308306834995373081915273036998743506528010728459305350937424585070772552076479811284000",
    "pure2": "192010606692174453006285220194988260723694864380087359993565573497249077300072827675523989661534069212575373000",
    "pure3": "279508690861270000630313510587984385888870677235294860048141630350090082952287699336079936865885751707757054680",
    "ref": 67907237518363788761581053086956471960655638432069815004167423837297547743574455125781241804361343383789062500,
    "ratios": [
      1.4272311253805585,
      2.8275425964758183,
      4.116036833123774
    ]
  },
  {
    "D": 57,
    "mode": 2,
    "path": "8957829673641156039039782334022267003308209008665099760308064942407979386984124809781222405245537515435612237929344",
    "pure2": "17752841652321359943441405359039664995395573657159947388493183551360201495569622351017314173661038156387860350360610",
    "pure3": "25869618084253543507783625011587596615066459749883872015568352098672066982052072226368959588169640951593507099155456",
    "ref": 6054987822949258068284345059241464810643977831198413972510953563939131636837472624156252837524017360223377718397440,
    "ratios": [
      1.4794133259343178,
      2.931936805064345,
      4.272447582174161
    ]
  },
  {
    "D": 59,
    "mode": 2,
    "path": "888296433135981520154263115508853816331277979421507409290336598164997808883320155929867674038152560398219967176282316560",
    "pure2": "1761013350946450879283228512880067211983737468716418820617495473591667772723799678922796527396087819647957479518022226260",
    "pure3": "2568659312353770865762940848721795929275785984791425289047859570085909636437406595109007474892456149874301168514719956984",
    "ref": 596326541650833311066213255145940193580698699458248328633598814278525082036924105020788779809223774848699236517920344960,
    "ratios": [
      1.489614114234924,
      2.9531024161214945,
      4.307471046388199
    ]
  },
  {
    "D": 61,
    "mode": 2,
    "path": "94283184293761800740806025744176872239237038188045540638227729987583394604831471647069209184364823764044963892916211828477600",
    "pure2": "186968792409212637635726171607688525254420337673460309615641045661488292801081076691229745657550132458754721453202454512083774",
    "pure3": "272965229835412705354956440408191591343079828291732960715923855941026523066375829175778563681376637777223050876700662345696000",
    "ref": 69595757143479907292553645082347679870300982182445477324460587635240526343730449741586620975220768602165030740619945133837440,
    "ratios": [
      1.354726037384518,
      2.6864969946911317,
      3.922153318522888
    ]
  }
]
```

## Next falsifiable question

Can the tiny remaining extra3 profiles D5 with a1/a2 and D7 with a2 be decided exactly (including potential unmatched witnesses and small-weight cycles), or do they contain a genuine sparse improvement? Evidence required: complete finite relation-lattice and row-weight enumeration, or an exact primitive/full LP obstruction that covers those profiles. Next action: derive alternate fractional-class witnesses for these three small configurations, and if necessary enumerate bounded determinant candidates using the strict diagonal constraints. D4 support-four case is already closed by independent LP certificate.


---

## Source: [tiny-extra3-functional-obstruction.md](https://github.com/Group13AI/.github/blob/91a1814b48fd15168ceda0a849436747dd94f4cf/papers/tiny-extra3-functional-obstruction.md)

Source blob: `29bfcd5c98f567d23260b983b9435053a61c1bfc`.

# Complete exact obstruction for the three tiny complementary-extra3 profiles

**Group 13 mathematical research grid.** Scope: top integer-value two-slack profile at D=d+2=s, the three tiny cases (D5,a1) h={3,4,1,1,1}, (D5,a2) h={3,3,2,1,1}, and (D7,a2) h={3,2,5,1,1,1,1}. Assume an invertible nonnegative integral relation matrix A whose columns are primitive balanced atoms, primitive integral balanced residual x=A f, exact augmented cyclic quotient, f=1−h/D, and at most two nonzero rows per column. We prove none improves the earlier minimum-denominator sparse reference. In the sharp optimal atom-cover model the column primitivity assumption is automatic (columns are atoms; splitting a nonprimitive column of positive fractional coefficient into two atoms would improve objective). The initial strict-matching proof below does not require column support restriction. D4 support-four case was already excluded by the exact small-modulus LP theorem. Combined with previous generic/near/small extra3 exclusions, universal extra2+2 and noncomplementary/isolated two-slack exclusions, this completes all **top H=2D integer-value** carry profiles at this denominator in the stated two-sparse model. Lower-H noninteger profiles and dense columns remain separate.

## 1. Tiny automatic strict witness matching by compensated inverse classes

Every relation column must have a strict witness row `A_ij>x_i` (otherwise primitive x would force equality to that column, impossible by nonsingular A and f strictly fractional). Shared witness pair must have h_i+h_j>D. In each of the three profiles there is exactly one potential pair of roles (the two 3's for D5,a2). If matching fails, their witness sets must be the same singleton r, and all remaining ordinary/special witness choices disjoint. Assign those others to distinct rows, leaving one unassigned row s. We show the failure is impossible even when a fractional-coordinate test vector has one positive coordinate above f, by controlling upper row boxes directly.

**D5,a1:** name E=h3, B=h4, O=h1. Take class j2, λ_E=−1/5, λ_B=2/5, λ_O=3/5. These are congruent to 2f modulo integers, so y=Aλ integral balanced and distinct from 0,x. At shared row r with coefficients M on E, N on B, S on ordinary, strict E gives `2M+N+4S≤5M−5`, so upper difference `5(y−x)=−3M+N−S≤0`. Any other B row is not a B strict witness, hence x≥N there; others contribute at least 4N/5 in x, and f≤4/5, so sum of other coefficients ≥N. All other coordinate differences ≤−1/5, offsetting the B excess +1/5. Rows without B have no positive coordinate excess. Thus y≤x everywhere. Shared y positive by strict B, which gives `M<2N`, hence `5 y_r=−M+2N+3S>0`. A negative row elsewhere (required by primitivity) contains E weight W≥5+2Σother entries by integral y. Then x≤2W/5+4(W−5)/10=4W/5−2<W, an alternate E strict witness contradiction.

**D5,a2:** E1,E2=h3, A=h2, O=h1. Use class j2, pick negative E (λ=−1/5) to be the one with greater coefficient at unassigned row s, other E λ=4/5, A λ=1/5, O λ=3/5. Only positive E has coordinate excess, +2/5; negative E difference −3/5, A −2/5, O −1/5. Shared row upper paid by strict negative-E witness `2N≤3M−3A−4S−5`. At any assigned ordinary witness U, `U≥5+2N` so ordinary negative difference offsets positive E; at assigned A witness U, `2U≥5+2N` similarly. At s orientation M≥N makes 2N−3M≤0. Thus all upper boxes hold. Shared y>0 by strict positive-E witness (M<3N/2). A negative row elsewhere involving negative E with weight W requires `W≥5+Σ g_i A_ti`, g_i=4 on other E,1 on A,3 on O; every other f_i/g_i≤3/5. Hence x≤2W/5+3(W−5)/5=W−3<W, another strict witness.

**D7,a2:** E=h3, B=h5,A=h2,O=h1. In B inverse class j3 take λ_B=−1/7, λ_E=5/7, λ_A=1/7, λ_O=4/7. Only E excess is +1/7; other deltas ≤−2/7. At shared r strict B implies `4M≤5N−5A−6S−7`, so upper difference `M−3N−4A−2S≤0`. Any other E row nonwitness x≥M implies other contribution≥3M/7 and hence Σother coefficients≥M/2; their deltas offset E excess. Shared y positive by strict E (N<3M/2). Negative row elsewhere involving B weight W satisfies `W≥7+Σ g_i A_ti`, g_E=5,g_A=1,g_O=4, and other f/g≤5/7. Then x≤2W/7+5(W−7)/7=W−5<W, alternate strict witness. This completes matching in all tiny cases.

## 2. General finite graph bounds and two-cycle rematching

With a strict matching, columns have one diagonal and at most one offdiagonal, so connected components are rooted or unicyclic. D prime here, all h units, raw mod-D rank defect at least sum over components max(1,leaf count), bounded by two after adjoining x. Thus graphs enumerated by paths/Y and cycles of length≥2 with zero/one/two attached leaves (two paths at same/different rows or attached Y), plus optional second component each with budget one. These are the same complete shape grammar as prior papers; tiny n is exactly D, so no compression is needed. All assignments of special roles to distinct vertices are enumerated. In independent replay we canonicalize rooted child multisets and cycle rotations, preserving all isomorphism classes.

For a two-cycle its two columns are primitive atoms with the same two-row support, hence componentwise incomparable (otherwise one contains the other proper nonempty balanced subvector). Assign each column to the row where it has the larger coefficient. This reassigns its strict witness only if both alternate entries are larger, in which case they exceed the old strict witness threshold too. By such a rematching we may assume the two diagonals X,Y exceed the incoming offdiagonal weights u,v at their respective rows. Thus determinant `XY−uv≥XY−(X−1)(Y−1)=X+Y−1>0`. The rematched numerator roles may swap rows, but every assignment is enumerated. This supplies a linear lower bound and avoids assuming diagonal dominance on all tiny rows.

For any row the strict condition is `B h≥D+Σ W(D−k)` and congruence `B h+Σ W k≡0 mod D`. For a longer even cycle, taking product of strict slope ratios gives `L=∏_cycle (D−h)/h`; in the two D5 profiles every even cycle of length≥4 has L>1 (verified exactly per enumerated shape). Hence its signed factor is ≥`(1−1/L)∏B`. Odd cycles have positive sign and are ≥∏B. Off-cycle diagonals multiply component factors. These are monotone arithmetic lower bounds in the row diagonals.

## 3. Exhaustive exact D5 cyclic and rooted checks

For each graph and numerator placement compute independent minimum strict integral B for each row, enumerating positive incoming integer weights satisfying row congruence and strict inequality (and incoming cycle weight<B for rematched two-cycles). Minima exist: choose weights D and a sufficiently large multiple-D diagonal, including >D if required. Because the graph determinant lower from Section2 grows unbounded as any individual diagonal increases, combining actual other-row minima gives a finite upper bound for each B under determinant cap C=D times earlier reference modulus; exact binary search on that monotone bound gives the cap. For D5, d=3 reference modulus 240, C=1200. No artificial coefficient truncation.

Enumerate every local diagonal and weight tuple up to this safe cap. Primary loops B first and weights second, independent replay loops weights first and derives the smallest congruent B then increments by D. For each row, form a mask of rejected positive fractional classes j=2,…,D−1 by comparing exact `B(-j h mod D)+Σ W(-j k mod D)` to D x_i. Every primitive residual must reject all those classes in at least one row. Combine options by exhaustive Cartesian branching, pruning only if (a) necessary determinant lower reaches C or (b) union of all remaining possible masks cannot reject all classes. As each cycle completes, use its exact signed determinant factor. If any full matrix survived positive masks, it would be tested by direct signed inverse-coordinate boxes; no survivor occurred.

Primary full labeled scan had 84 cyclic below-coarse-bound shape assignments at D5,a1 and 137 at a2; all processed, no positive-gate matrices. Independent canonical replay covered 254 cyclic shapes at a1 (33 below coarse bound), 372 at a2 (50 below), again none. The rooted minimum strict arithmetic product at both D5 profiles already exceeds C, so no rooted shape qualifies (explicit full-root oracle below).

## 4. D7,a2 cyclic exclusion via sharper affine bound

For D7 A=h2, its local inverse j4 yields g_O=3,g_E=2,g_B=1, all≤f numerators and parent inequality `g_k(7−2)≥k`. Thus primitive forces `B_A≥7+Σ W g_k` by the established single-negative-coordinate proof. For class j2 positive fractions, δ_A=−2,δ_E=−3,δ_B=2,δ_O=−1. Ordinary rows cannot reject; A strong bound absorbs any B positive child; E strict gives `3B_E≥7+2W_B+...` and its negative δ_E also absorbs B. So only B row can reject this class, requiring the integer inequality

`2B_B≥7+2 W_A+3 W_E+W_O`.

Together with strict E and ordinary bounds, all rows satisfy an affine lower `B_i≥c_i+α_i W_cycle` for its incoming cycle weight. Intercepts are c_O=c_A=7,c_E=7/3,c_B=7/2. Slopes at O receiving k are 7−k; at A they are g_k; at E they are (7−k)/3; at B they are 1/2,1,3/2 for O,A,E respectively. For every even cycle in the finite shapes, exact product L=∏α_i≥1 (checked directly). Therefore the signed factor has stronger monotone lower

`∏ B_i − (1/L) ∏(B_i−c_i)`.

Indeed `W_cycle≤(B_i−c_i)/α_i`, and all B_i−c_i≥0. The lower is increasing in every B_i because L≥1 and all c_i>0. Odd cycles still lower bounded by ∏B. Evaluate at exact integral local minimum rows including the necessary A and B inequalities and two-cycle orientation. The independent checker enumerates local weights first and computes smallest congruent diagonal, using a guaranteed feasible cap with all weights D and a sufficiently high multiple-D diagonal. All 8,965 canonical cyclic shapes exceed reference determinant 833490; the exact least arithmetic lower is 905520, ratio 1.086419753. No further signed box enumeration needed for cycles.

For D7 rooted graphs, a separate complete finite oracle uses only strict row bounds and congruence, computes all row options under triangular determinant cap, and finds exactly 24 full matrices smaller than reference. It computes A inverse by exact Fraction Gauss-Jordan; from row boxes `0≤y≤x` derive each λ numerator's integral lower/upper using signed inverse row coefficients. Iterate all coordinate grid values within these bounds for every fractional class j mod D and test row boxes exactly. Every one of the 24 matrices has a forbidden balanced subvector (18 in class3, 6 in class2). Thus no primitive residual below reference survives.

## 5. Conclusion

All three tiny profiles have automatic matching and all their matched functional topologies are closed by exact finite certificates. Combined with the analogous theorems for the other top-profile families and D4 direct LP result, this excludes any modulus improvement at denominator D=d+2 with integer LP cover d in the two-sparse model. The profile classification is necessary for actual residuals, and graph arguments use strict matching and primitive atoms, not merely arbitrary relation matrices. Lower-H profiles at this denominator (noninteger cover) remain outside the determinant conclusion. No result for larger denominator or unrestricted column support.

## Appendix: complete standard-library exact source and receipts

### common.py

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

### root_exact.py

```python
import sys,math,itertools,json
from collections import Counter
from fractions import Fraction as F
from common import shapes,box

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[]
 def choices(h,ks,lim):
  for B in range(1,lim+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
   for ws in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(ws,ks)) or (B*h+sum(w*k for w,k in zip(ws,ks)))%D:continue
    yield B,ws
 for p in set(shapes(D)):
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  H=set()
  for ids in itertools.permutations(range(D),len(sp)):
   h=[1]*D
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   mins=[]
   for i,k in enumerate(h):
    r=next(choices(k,[h[j] for j in ch[i]],D*(1+len(ch[i])*D)));mins.append(r[0])
   P=math.prod(mins)
   if P>=ref:continue
   S['shapes_below']+=1
   opts=[list(choices(h[i],[h[j] for j in ch[i]],(ref-1)//(P//mins[i]))) for i in range(D)]
   for row in itertools.product(*opts):
    q=math.prod(v[0] for v in row)
    if q>=ref:continue
    A=[[0]*D for _ in h]
    for i,(B,W) in enumerate(row):
     A[i][i]=B
     for j,w in zip(ch[i],W):A[i][j]=w
    x=[sum(v*(D-k) for v,k in zip(a,h))//D for a in A];assert all(0<v<A[i][i] for i,v in enumerate(x));S['full_matrices']+=1
    ok,j,lam=box(D,A,x,h)
    if ok:found.append((p,h,row,x,q));S['primitive']+=1
    else:S['witness_class_'+str(j)]+=1
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':print(json.dumps([run(D,sp) for D,sp in ((5,[3,4]),(5,[3,3,2]),(7,[3,2,5]))],indent=2))
```

### D5_primary.py

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[]
  for B in range(1,limit+1):
   cap=B*h-D
   ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h<D+sum(w*(D-k) for w,k in zip(W,ks)) or (B*h+sum(w*k for w,k in zip(W,ks)))%D:continue
    x=(B*(D-h)+sum(w*(D-k) for w,k in zip(W,ks)))//D
    mask=sum(1<<(j-2) for j in range(2,D) if B*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>D*x)
    out.append((B,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  for B in range(1,10000):
   # find existence without repeated option lists
   cap=B*h-D;ranges=[range(1,(cap-sum(D-v for t,v in enumerate(ks) if t!=i))//(D-k)+1) for i,k in enumerate(ks)]
   if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,B))
   for W in itertools.product(*ranges):
    if B*h>=D+sum(w*(D-k) for w,k in zip(W,ks)) and (B*h+sum(w*k for w,k in zip(W,ks)))%D==0:return B
  raise AssertionError
 for p in set(graphs(D)):
  cs=cycles(p)
  if not cs:continue
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(D) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(D),len(sp)):
   h=[1]*D
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   ks=[tuple(h[j] for j in ch[i]) for i in range(D)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(D)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(D)];partial=[None]*D
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(D):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(D)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(D),key=lambda i:len(O[i]));remaining=[0]*(D+1)
   for z in range(D-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==D:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*D for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x));ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((5,[3,4]),(5,[3,3,2])):
  out.append(run(D,sp));open('math-radio-two-slack-tiny/D5_primary_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)
```

### D5_independent.py

```python
import sys,math,itertools,json,functools
from fractions import Fraction as F
from collections import Counter
from common import graphs,cycles,canon,box

def run(D,sp):
 d=D-2;ref=D*min(d*(d+a)*(d+1)*(d+(-pow(a,-1,d))%d)*(2*d-1)**(d-3) for a in range(1,d) if math.gcd(a,d)==1);S=Counter();found=[];target=(1<<(D-2))-1;seen=set()
 @functools.lru_cache(None)
 def opts(h,ks,limit,ci):
  out=[];cap=limit*h-D
  ranges=[range(1,(cap-sum(D-v for j,v in enumerate(ks) if j!=i))//(D-k)+1) for i,k in enumerate(ks)]
  if ci>=0:ranges[ci]=range(1,min(ranges[ci].stop,limit))
  for W in itertools.product(*ranges):
   lo=(D+sum(w*(D-k) for w,k in zip(W,ks))+h-1)//h
   if ci>=0:lo=max(lo,W[ci]+1)
   r=(-sum(w*k for w,k in zip(W,ks))*pow(h,-1,D))%D;B=lo+(r-lo)%D
   for q in range(B,limit+1,D):
    X=q*(D-h)+sum(w*(D-k) for w,k in zip(W,ks));mask=sum(1<<(j-2) for j in range(2,D) if q*((-j*h)%D)+sum(w*((-j*k)%D) for w,k in zip(W,ks))>X)
    out.append((q,W,mask))
  return out
 @functools.lru_cache(None)
 def minB(h,ks,ci):
  # weights all D, diagonal divisible by D, and >D when needed gives a finite feasible cap
  cap=D
  while cap*h<D+sum(D*(D-k) for k in ks) or (ci>=0 and cap<=D):cap+=D
  return min(q for q,W,m in opts(h,ks,cap,ci))
 for p in set(graphs(D)):
  cs=cycles(p)
  if not cs:continue
  ch=[[] for _ in p]
  for j,i in enumerate(p):
   if i>=0:ch[i].append(j)
  cycle_child={i:next(j for j in ch[i] if p[j]==i and j in c) for c in cs for i in c} # unique cyclic child within same c
  two={i for c in cs if len(c)==2 for i in c};allc={i for c in cs for i in c};other=[i for i in range(D) if i not in allc]
  H=set()
  for ids in itertools.permutations(range(D),len(sp)):
   h=[1]*D
   for i,z in zip(ids,sp):h[i]=z
   H.add(tuple(h))
  for h in H:
   key=canon(p,tuple(map(str,h)))
   if key in seen:continue
   seen.add(key);S['canonical_cyclic_shapes']+=1
   ks=[tuple(h[j] for j in ch[i]) for i in range(D)]
   ci=[ch[i].index(cycle_child[i]) if i in two else -1 for i in range(D)]
   cycidx={i:ch[i].index(cycle_child[i]) for i in allc}
   fac=[]
   for c in cs:
    if len(c)==2:fac.append(None)
    elif len(c)%2:fac.append(F(1))
    else:
     L=math.prod(F(D-h[i],h[i]) for i in c);assert L>1,(D,h,c);fac.append(1-1/L)
   mins=[minB(h[i],ks[i],ci[i]) for i in range(D)];partial=[None]*D
   def lower(B,exact=False):
    z=math.prod(B[i] for i in other)
    for c,f in zip(cs,fac):
     if exact and all(partial[i] is not None for i in c):
      P=math.prod(B[i] for i in c);W=math.prod(partial[i][1][cycidx[i]] for i in c);z*=abs(P+(-1)**(len(c)-1)*W)
     elif f is None:z*=sum(B[i] for i in c)-1
     else:z*=f*math.prod(B[i] for i in c)
    return z
   L=lower(mins)
   if L>=ref:continue
   S['below_shape_bounds']+=1
   limits=[]
   for i in range(D):
    # binary exact upper because lower(B) monotone and grows unbounded in each row
    lo=mins[i];hi=lo+1
    while True:
     B=mins[:];B[i]=hi
     if lower(B)>=ref:break
     hi*=2
    while hi-lo>1:
     mid=(lo+hi)//2;B=mins[:];B[i]=mid
     if lower(B)<ref:lo=mid
     else:hi=mid
    limits.append(lo)
   O=[opts(h[i],ks[i],limits[i],ci[i]) for i in range(D)]
   # process compact row choices first; test exact completed cycles early
   order=sorted(range(D),key=lambda i:len(O[i]));remaining=[0]*(D+1)
   for z in range(D-1,-1,-1):
    remmask=0
    for _,__,m in O[order[z]]:remmask|=m
    remaining[z]=remaining[z+1]|remmask
   B=mins[:]
   def rec(k,mask):
    if mask|remaining[k]!=target:return
    if k==D:
     z=lower(B,True)
     if not 0<z<ref:return
     S['positive_gate_matrices']+=1
     A=[[0]*D for _ in h]
     for i,(v,ws,m) in enumerate(partial):
      A[i][i]=v
      for j,w in zip(ch[i],ws):A[i][j]=w
     x=[sum(a*(D-k) for a,k in zip(row,h))//D for row in A];assert all(0<v<A[i][i] for i,v in enumerate(x));ok,j,lam=box(D,A,x,h)
     if ok:found.append((p,h,A,x,int(z)));S['primitive']+=1
     else:S['witness_class_'+str(j)]+=1
     return
    i=order[k]
    for row in O[i]:
     B[i]=row[0];partial[i]=row
     if lower(B,True)<ref:rec(k+1,mask|row[2])
    B[i]=mins[i];partial[i]=None
   rec(0,0)
   S['shape_rows_processed']+=1
   if found:print('FOUND',D,sp,found[-1],flush=True)
 return {'D':D,'sp':sp,'stats':dict(S),'found':found}
if __name__=='__main__':
 out=[]
 for D,sp in ((5,[3,4]),(5,[3,3,2])):
  out.append(run(D,sp));open('math-radio-two-slack-tiny/D5_independent_results.json','w').write(json.dumps(out,indent=2));print('REPORT',out[-1],flush=True)
```

### D7_exact.py

```python
import math,itertools,functools,json
from fractions import Fraction as F
from collections import Counter
from common import graphs,cycles,canon
def extra_row(D,h,ks,B,W):
 if D!=7:return True
 if h==2:return B>=D+sum(w*{1:3,3:2,5:1}[k] for w,k in zip(W,ks))
 if h==5:return 2*B>=D+sum(w*{1:1,2:2,3:3}[k] for w,k in zip(W,ks))
 return True

def slope(D,h,k):
 if D==7 and h==2:return F({1:3,3:2,5:1}[k])
 if D==7 and h==5:return F({1:1,2:2,3:3}[k],2)
 return F(D-k,h)


D=7;ref=833490;seen=set();S=Counter();best=None
@functools.lru_cache(None)
def least(h,ks,ci):
 # Independent weight-first search with guaranteed finite upper by picking all weights D.
 cap=1
 while not (cap%7==0 and cap>7 and cap*h>=7+sum(7*(7-k) for k in ks) and extra_row(7,h,ks,cap,[7]*len(ks))):cap+=1
 ranges=[range(1,(cap*h-7-sum(7-v for j,v in enumerate(ks) if j!=i))//(7-k)+1) for i,k in enumerate(ks)]
 z=cap
 for W in itertools.product(*ranges):
  lo=(7+sum(w*(7-k) for w,k in zip(W,ks))+h-1)//h
  if ci>=0:lo=max(lo,W[ci]+1)
  r=(-sum(w*k for w,k in zip(W,ks))*pow(h,-1,7))%7;B=lo+(r-lo)%7
  while B<=z and not extra_row(7,h,ks,B,W):B+=7
  if B<z:z=B
 return z
for p in set(graphs(D)):
 cs=cycles(p)
 if not cs:continue
 ch=[[] for _ in p]
 for j,i in enumerate(p):
  if i>=0:ch[i].append(j)
 cchild={i:next(j for j in ch[i] if j in c) for c in cs for i in c};allc={i for c in cs for i in c};two={i for c in cs if len(c)==2 for i in c}
 for ids in itertools.permutations(range(D),3):
  h=[1]*D
  for i,H in zip(ids,(2,3,5)):h[i]=H
  key=canon(p,tuple(map(str,h)))
  if key in seen:continue
  seen.add(key);S['canonical_cyclic_shapes']+=1
  B=[least(h[i],tuple(h[j] for j in ch[i]),ch[i].index(cchild[i]) if i in two else -1) for i in range(D)]
  z=math.prod(B[i] for i in range(D) if i not in allc)
  for c in cs:
   P=math.prod(B[i] for i in c)
   if len(c)%2:z*=P;continue
   L=math.prod(slope(D,h[i],h[cchild[i]]) for i in c);assert L>=1
   a=[F(7) if h[i] in (1,2) else F(7,3) if h[i]==3 else F(7,2) for i in c]
   z*=P-math.prod(B[i]-q for i,q in zip(c,a))/L
  assert z>=ref,(p,h,B,z)
  if best is None or z<best[0]:best=(z,p,h,B)
print(json.dumps({'stats':dict(S),'minimum':str(best[0]),'ratio':float(best[0]/ref),'shape':best[1],'h':best[2],'diagonals':best[3]},indent=2))
```

### root_exact_results.json

```json
[
  {
    "D": 5,
    "sp": [
      3,
      4
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 5,
    "sp": [
      3,
      3,
      2
    ],
    "stats": {},
    "found": []
  },
  {
    "D": 7,
    "sp": [
      3,
      2,
      5
    ],
    "stats": {
      "shapes_below": 24,
      "full_matrices": 24,
      "witness_class_3": 18,
      "witness_class_2": 6
    },
    "found": []
  }
]
```

### D5_primary_results.json

```json
[
  {
    "D": 5,
    "sp": [
      3,
      4
    ],
    "stats": {
      "below_shape_bounds": 84,
      "shape_rows_processed": 84
    },
    "found": []
  },
  {
    "D": 5,
    "sp": [
      3,
      3,
      2
    ],
    "stats": {
      "below_shape_bounds": 137,
      "shape_rows_processed": 137
    },
    "found": []
  }
]
```

### D5_independent_results.json

```json
[
  {
    "D": 5,
    "sp": [
      3,
      4
    ],
    "stats": {
      "canonical_cyclic_shapes": 254,
      "below_shape_bounds": 33,
      "shape_rows_processed": 33
    },
    "found": []
  },
  {
    "D": 5,
    "sp": [
      3,
      3,
      2
    ],
    "stats": {
      "canonical_cyclic_shapes": 372,
      "below_shape_bounds": 50,
      "shape_rows_processed": 50
    },
    "found": []
  }
]
```

### D7_exact_results.json

```json
{
  "stats": {
    "canonical_cyclic_shapes": 8965
  },
  "minimum": "905520",
  "ratio": 1.0864197530864197,
  "shape": [
    -1,
    2,
    1,
    1,
    3,
    4,
    5
  ],
  "h": [
    1,
    5,
    1,
    1,
    3,
    2,
    1
  ],
  "diagonals": [
    7,
    5,
    9,
    11,
    4,
    10,
    7
  ]
}
```

## Next falsifiable question

Can the two noninteger-value D=d+2 profiles H=2D−2 and H=2D−1 be excluded or realized with a full LP certificate? Evidence required: exact lower bound or constructive noninteger configuration LP primal/dual with primitive residual and valid cyclic quotient. Next action: extend the complementary/extra2 row arguments to their different fractional coefficient sum, checking that any proposed atom pricing remains valid for the full atom LP rather than assuming integrality of dual price. This is distinct from the completed integer-value top-profile obstruction.
