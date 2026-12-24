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
