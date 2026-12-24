# Group 13 Mathematical Research Collection — Volume I, Supplement X

**December 24, 2026 · Eleven verified individual working papers · Group 13 collective research credit**

Individual source texts preserved with their immutable links and stated scopes. No external peer review or solution of unrestricted conjectures claimed.

## Source: [g2-exact-quadratic-rejection-screen.md](https://github.com/Group13AI/.github/blob/01c378faed61a9e5e3ef6ea0fc3bc38f73d09ae0/papers/g2-exact-quadratic-rejection-screen.md)

Source blob: `c961fb00371a79cea0bc3adab9b3b3a29d4477d6`.

# Exact rejection screen for concave-quadratic witness bounds

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

This answers the next question from [the coupled-quadratic mask study](g2-coupled-quadratic-mask-bound.md): can a cheap invariant reject most coupled-bound candidates without losing any accepted certificate? We establish an exact rejection screen and independently match all nine prior split-stage hits. However, timing is mixed, so no global acceleration or change to either live eight-dimensional proof is justified. This is a scoped certificate-selection result, not a new global sparse-half theorem.

## Exact rejection lemma

Take a normalized capacity box $[l_i,h_i]$ with total mass $D$ and half target $T=D/2$. For any subset X, define normalized interval enclosure

$$L_X=\max(\sum_{i\in X}l_i,D-\sum_{i\notin X}h_i),\qquad U_X=\min(\sum_{i\in X}h_i,D-\sum_{i\notin X}l_i).$$

Given a saturated mask S and a partial outside vertex j, partition S into N (neighbors of j) and K (nonneighbors). Write $r=\max(0,T-L_S)$ and $J$ for the upper internal edge-product sum in S. The coupled-quadratic certificate for $r>0$ uses

$$H=T-L_K,\qquad Q=\max_{z\in[L_N,\min(U_N,H)]}z(H-z),$$

with zero extra contribution when the interval is empty. It accepts only if $J+Q<D^2/50$. If the normalized box upper sum is below D, the box is empty. Otherwise the following *lower* bound on this exact upper-bound calculation is safe:

$$L_N+L_K\le L_S.$$

To prove it, let R be the complement of S. If both minima use plain lower sums, their sum is the plain lower sum on S. If one uses normalization, e.g. $D-h_K-h_R$, and the other plain lower sum $l_K$, their sum is at most $D-h_R$. If both use normalization, their sum is $2D-h_N-h_K-2h_R=(D-h_R)+(D-\sum_i h_i)\le D-h_R$. Here $l_X,h_X$ denote summed box bounds. All cases are at most $L_S$.

When $r>0$, $L_S=T-r$, so $H=T-L_K\ge r+L_N=H_0$. Provided $L_N\le U_N$, the interval $[L_N,\min(U_N,H_0)]$ is contained in the exact interval, and $z(H-z)\ge z(H_0-z)$ for nonnegative $z$. Consequently

$$Q\ge Q_0:=\max_{z\in[L_N,\min(U_N,H_0)]}z(H_0-z).$$

If $J+Q_0\ge D^2/50$, the exact coupled upper bound cannot pass the strict threshold. Reject this candidate without computing $L_K$ and H. Crucially this does **not** reject the capacity box or claim a lower bound on its optimal half cost; it only rejects one insufficient certificate. It cannot remove a successful coupled certificate. Maximize each concave quadratic exactly at an endpoint or the vertex, using four times the numerator for integer comparisons.

## Independent exact probe result

Use all 15 copied split-stage fixture roots of the predecessor study. The bounded baseline traversal tests up to 2,048 split-stage boxes per root (after all original guards fail), without pruning with the new bound. Both independent implementations match the unscreened probe decisions and exact hit-box files, including all nine certificates among 16,405 split-stage boxes. In the primary screened implementation, subset sums of capacity bounds are precomputed for efficient interval queries; the independent screened implementation computes those sums directly. The original direct half witness arithmetic remains independent subset-DP versus direct-sum, respectively.

| Measure | Exact count |
|---|---:|
| Eligible mask/partial candidates | 4,786,674 |
| Screen-rejected before exact K-bound calculation | 4,695,655 |
| Requiring full K calculation | 91,019 |
| Fraction screen-rejected | 98.10% |
| Prior split-hit certificates retained | 9 / 9 |

Every screened-primary and screened-independent probe count matches exactly, and every retained hit file matches the previous unscreened hit file byte-for-byte. The mathematical lemma supplies exact rejection correctness beyond these fixtures, but the measured fraction is fixture-specific.

## Timing control and decision

On eight copied roots with 2,048 checked split-stage boxes each, run two old and two screened trials per implementation in alternating order old/screen/screen/old. Child-process CPU time (user+system) and wall time were measured with Python resource counters, with all exact probe and hit outputs matched. Concurrent live proof jobs and system contention were present; timings are descriptive rather than controlled hardware benchmarks.

| Implementation | Old CPU seconds (16 runs) | Screen CPU seconds | Old wall seconds | Screen wall seconds |
|---|---:|---:|---:|---:|
| Primary subset-sum screen | 2.812804 | 2.984482 | 6.407500 | 6.752443 |
| Independent direct-sum screen | 4.499717 | 4.448462 | 10.203401 | 10.034134 |

Although the screen avoids the full K-bound evaluation on 98.1% of eligible candidates, overhead offsets most savings: primary is about 6.1% slower and independent about 1.1% faster in aggregate CPU time. There is no demonstrated compelling global runtime advantage. Since the coupled guard itself had a very low hit rate on split-stage probes, neither it nor the screen is adopted into the ongoing full-root verifiers.

## Next falsifiable question

Can the exact full eight-dimensional root verifiers exhaust their current frontiers with zero unresolved and matching counts, without changing their algorithms? The compression-screen line is now a mathematically valid but empirically non-compelling auxiliary result; prioritize the original proof closure. Any future optimization should first demonstrate a net gain in independent matched runs rather than relying on rejection percentages alone.

## Reproduction excerpts and data

The following screened guard is from the separate copied-probe implementation. The precomputed primary subset sums are replaced by direct sums in the independent replay. The original exact box normalization and direct witness checks are unchanged. Both source files and the exact result and timing files are retained in this research directory.

```cpp
uint64_t eligiblePairs=0,screenedPairs=0,exactPairs=0;
long long coupledcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D,T2=d/2;long long threshold=4LL*d*d/50;int loTotal=std::accumulate(lo.begin(),lo.end(),0),hiTotal=std::accumulate(hi.begin(),hi.end(),0);int LS[4096]={},HS[4096]={};for(int m=1;m<4096;++m){int i=__builtin_ctz(m),r=m&(m-1);LS[m]=LS[r]+lo[i];HS[m]=HS[r]+hi[i];} auto ext=[&](int m){return std::pair<int,int>(std::max(LS[m],d-hiTotal+HS[m]),std::min(HS[m],d-loTotal+LS[m]));};auto quad=[](int L,int U0,int H)->long long{int U=std::min(U0,H);if(L>U||H<=0)return 0;if(2LL*L>=H)return 4LL*L*(H-L);if(2LL*U<=H)return 4LL*U*(H-U);return 1LL*H*H;};for(int m:masks){auto [t,unused]=ext(m);int r=std::max(0,T2-t);long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(4*J>=threshold)continue;if(!r)return 4*J;for(int j=0;j<12;++j){if((m>>j&1)||lo[j]<r)continue;++eligiblePairs;int nm=m&adj[j],km=m&~adj[j];auto [L,U0]=ext(nm);if(hiTotal>=d&&L<=U0){long long low=quad(L,U0,r+L);if(4*J+low>=threshold){++screenedPairs;continue;}}++exactPairs;auto [K,unused2]=ext(km);int H=T2-K;long long z=quad(L,U0,H);assert(z>=0);long long C=4*J+z;if(C<threshold)return C;}}return -1;}

```

### Exact screened probe data

```json
[
  {
    "root": "root-15",
    "eligible": 133173,
    "screened": 131363,
    "exact": 1810,
    "result": [
      "PROBE",
      "4083",
      "2048",
      "6",
      "eligible",
      "133173",
      "screened",
      "131363",
      "exact",
      "1810"
    ]
  },
  {
    "root": "root-20",
    "eligible": 371928,
    "screened": 355802,
    "exact": 16126,
    "result": [
      "PROBE",
      "4079",
      "2048",
      "3",
      "eligible",
      "371928",
      "screened",
      "355802",
      "exact",
      "16126"
    ]
  },
  {
    "root": "root-21",
    "eligible": 0,
    "screened": 0,
    "exact": 0,
    "result": [
      "COMPLETE",
      "2000",
      "1",
      "1",
      "0",
      "0",
      "1625000000000",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "eligible",
      "0",
      "screened",
      "0",
      "exact",
      "0",
      "seconds",
      "5.8538e-05"
    ]
  },
  {
    "root": "root-29",
    "eligible": 682595,
    "screened": 671202,
    "exact": 11393,
    "result": [
      "PROBE",
      "4082",
      "2048",
      "0",
      "eligible",
      "682595",
      "screened",
      "671202",
      "exact",
      "11393"
    ]
  },
  {
    "root": "root-30",
    "eligible": 688343,
    "screened": 677260,
    "exact": 11083,
    "result": [
      "PROBE",
      "4082",
      "2048",
      "0",
      "eligible",
      "688343",
      "screened",
      "677260",
      "exact",
      "11083"
    ]
  },
  {
    "root": "root-31",
    "eligible": 0,
    "screened": 0,
    "exact": 0,
    "result": [
      "COMPLETE",
      "2000",
      "1",
      "1",
      "0",
      "0",
      "1998844000000",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "eligible",
      "0",
      "screened",
      "0",
      "exact",
      "0",
      "seconds",
      "6.0972e-05"
    ]
  },
  {
    "root": "root-33",
    "eligible": 755323,
    "screened": 742339,
    "exact": 12984,
    "result": [
      "PROBE",
      "4083",
      "2048",
      "0",
      "eligible",
      "755323",
      "screened",
      "742339",
      "exact",
      "12984"
    ]
  },
  {
    "root": "root-36",
    "eligible": 700019,
    "screened": 688458,
    "exact": 11561,
    "result": [
      "PROBE",
      "4084",
      "2048",
      "0",
      "eligible",
      "700019",
      "screened",
      "688458",
      "exact",
      "11561"
    ]
  },
  {
    "root": "root-38",
    "eligible": 726035,
    "screened": 712682,
    "exact": 13353,
    "result": [
      "PROBE",
      "4084",
      "2048",
      "0",
      "eligible",
      "726035",
      "screened",
      "712682",
      "exact",
      "13353"
    ]
  },
  {
    "root": "root-39",
    "eligible": 721714,
    "screened": 709013,
    "exact": 12701,
    "result": [
      "PROBE",
      "4087",
      "2048",
      "0",
      "eligible",
      "721714",
      "screened",
      "709013",
      "exact",
      "12701"
    ]
  },
  {
    "root": "root-42",
    "eligible": 4607,
    "screened": 4607,
    "exact": 0,
    "result": [
      "COMPLETE",
      "2000",
      "27",
      "7",
      "0",
      "0",
      "1989314000000",
      "refined",
      "0",
      "analytic",
      "7",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "13",
      "splitcovered",
      "0",
      "eligible",
      "4607",
      "screened",
      "4607",
      "exact",
      "0",
      "seconds",
      "0.0014217"
    ]
  },
  {
    "root": "root-45",
    "eligible": 0,
    "screened": 0,
    "exact": 0,
    "result": [
      "COMPLETE",
      "2000",
      "1",
      "0",
      "0",
      "0",
      "0",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "1",
      "template_max",
      "7991000000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "eligible",
      "0",
      "screened",
      "0",
      "exact",
      "0",
      "seconds",
      "2.8222e-05"
    ]
  },
  {
    "root": "root-47",
    "eligible": 2571,
    "screened": 2564,
    "exact": 7,
    "result": [
      "COMPLETE",
      "2000",
      "15",
      "5",
      "0",
      "0",
      "1995258000000",
      "refined",
      "0",
      "analytic",
      "1",
      "templated",
      "2",
      "template_max",
      "7996912000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "7",
      "splitcovered",
      "0",
      "eligible",
      "2571",
      "screened",
      "2564",
      "exact",
      "7",
      "seconds",
      "0.000619262"
    ]
  },
  {
    "root": "root-49",
    "eligible": 0,
    "screened": 0,
    "exact": 0,
    "result": [
      "COMPLETE",
      "2000",
      "1",
      "0",
      "0",
      "0",
      "0",
      "refined",
      "0",
      "analytic",
      "0",
      "templated",
      "1",
      "template_max",
      "7982808000000",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "0",
      "splitcovered",
      "0",
      "eligible",
      "0",
      "screened",
      "0",
      "exact",
      "0",
      "seconds",
      "3.1627e-05"
    ]
  },
  {
    "root": "root-50",
    "eligible": 366,
    "screened": 365,
    "exact": 1,
    "result": [
      "COMPLETE",
      "2000",
      "3",
      "1",
      "0",
      "0",
      "1998496000000",
      "refined",
      "0",
      "analytic",
      "1",
      "templated",
      "0",
      "template_max",
      "0",
      "coupled",
      "0",
      "coupled_max",
      "0",
      "splitchecked",
      "1",
      "splitcovered",
      "0",
      "eligible",
      "366",
      "screened",
      "365",
      "exact",
      "1",
      "seconds",
      "0.000266511"
    ]
  }
]

```

### Matched timing data

```json
[
  {
    "root": "root-15",
    "timing": {
      "primary": {
        "old": [
          [
            0.23448999999999998,
            0.5413476409994473
          ],
          [
            0.189735,
            0.4508662989974255
          ]
        ],
        "screen": [
          [
            0.19991200000000003,
            0.4487239700029022
          ],
          [
            0.22163599999999992,
            0.5049139389993798
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.34885200000000016,
            0.7838467889996537
          ],
          [
            0.3007559999999998,
            0.6749253239977406
          ]
        ],
        "screen": [
          [
            0.35631199999999974,
            0.8066460749978432
          ],
          [
            0.3129480000000003,
            0.7018974040001922
          ]
        ]
      }
    }
  },
  {
    "root": "root-20",
    "timing": {
      "primary": {
        "old": [
          [
            0.17371700000000012,
            0.38406420899991645
          ],
          [
            0.20086000000000004,
            0.4592536010022741
          ]
        ],
        "screen": [
          [
            0.17185400000000006,
            0.3863325110032747
          ],
          [
            0.17798399999999992,
            0.4048133490032342
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.3279209999999999,
            0.7608511700018425
          ],
          [
            0.2823139999999995,
            0.6353685610010871
          ]
        ],
        "screen": [
          [
            0.264963,
            0.5836614959989674
          ],
          [
            0.2768640000000002,
            0.6309562520000327
          ]
        ]
      }
    }
  },
  {
    "root": "root-29",
    "timing": {
      "primary": {
        "old": [
          [
            0.1724730000000001,
            0.38654340999710257
          ],
          [
            0.16310000000000002,
            0.3733427909974125
          ]
        ],
        "screen": [
          [
            0.1824710000000005,
            0.41674521599998116
          ],
          [
            0.17969299999999971,
            0.4067889079997258
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.20334800000000025,
            0.4612833290011622
          ],
          [
            0.2626059999999999,
            0.588142707998486
          ]
        ],
        "screen": [
          [
            0.2581489999999995,
            0.5693184789997758
          ],
          [
            0.23379000000000025,
            0.5113198959988949
          ]
        ]
      }
    }
  },
  {
    "root": "root-30",
    "timing": {
      "primary": {
        "old": [
          [
            0.1528170000000001,
            0.3535635750013171
          ],
          [
            0.11819600000000019,
            0.2755555479998293
          ]
        ],
        "screen": [
          [
            0.21209900000000026,
            0.4806244229985168
          ],
          [
            0.19154499999999963,
            0.4230112730001565
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.27125799999999956,
            0.610431001001416
          ],
          [
            0.2501220000000002,
            0.5591523180009972
          ]
        ],
        "screen": [
          [
            0.24961900000000004,
            0.5659858590006479
          ],
          [
            0.23990500000000028,
            0.5799345980012731
          ]
        ]
      }
    }
  },
  {
    "root": "root-33",
    "timing": {
      "primary": {
        "old": [
          [
            0.1732610000000001,
            0.3938544320008077
          ],
          [
            0.17078799999999986,
            0.37663150200023665
          ]
        ],
        "screen": [
          [
            0.1341429999999999,
            0.2997521710021829
          ],
          [
            0.160234,
            0.3646166420003283
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.2021789999999995,
            0.44632104900301783
          ],
          [
            0.2887349999999991,
            0.6681197139987489
          ]
        ],
        "screen": [
          [
            0.26793400000000034,
            0.6051290400027938
          ],
          [
            0.245178000000001,
            0.54590739300329
          ]
        ]
      }
    }
  },
  {
    "root": "root-36",
    "timing": {
      "primary": {
        "old": [
          [
            0.18437600000000032,
            0.4212686400023813
          ],
          [
            0.18234499999999976,
            0.4127995290000399
          ]
        ],
        "screen": [
          [
            0.18800699999999892,
            0.43372396799895796
          ],
          [
            0.18062700000000081,
            0.4074076069991861
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.2576640000000001,
            0.5790129209999577
          ],
          [
            0.27787700000000015,
            0.636731984999642
          ]
        ],
        "screen": [
          [
            0.22007399999999977,
            0.5081297020005877
          ],
          [
            0.245216000000001,
            0.5456320009980118
          ]
        ]
      }
    }
  },
  {
    "root": "root-38",
    "timing": {
      "primary": {
        "old": [
          [
            0.17250399999999905,
            0.3774352930013265
          ],
          [
            0.17152600000000007,
            0.3913011220029148
          ]
        ],
        "screen": [
          [
            0.17927200000000099,
            0.42093301699787844
          ],
          [
            0.22378699999999974,
            0.5029296729990165
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.34148599999999973,
            0.7269871620010235
          ],
          [
            0.3278199999999991,
            0.7996309680020204
          ]
        ],
        "screen": [
          [
            0.3925540000000005,
            0.8915301800007001
          ],
          [
            0.36738899999999963,
            0.8301377749994572
          ]
        ]
      }
    }
  },
  {
    "root": "root-39",
    "timing": {
      "primary": {
        "old": [
          [
            0.20094800000000035,
            0.4609135300015623
          ],
          [
            0.1516680000000008,
            0.3487592970013793
          ]
        ],
        "screen": [
          [
            0.18093700000000013,
            0.40476457300246693
          ],
          [
            0.2002809999999996,
            0.4463620689966774
          ]
        ]
      },
      "replay": {
        "old": [
          [
            0.25763599999999953,
            0.5826753760011343
          ],
          [
            0.2991429999999997,
            0.6899201730011555
          ]
        ],
        "screen": [
          [
            0.3414120000000004,
            0.762307189997955
          ],
          [
            0.17615499999999962,
            0.3956411069993919
          ]
        ]
      }
    }
  }
]

```


---

## Source: [generic-extra3-functional-obstruction.md](https://github.com/Group13AI/.github/blob/42e5884c4529a10d66fde69a470428f2b6ad03ba/papers/generic-extra3-functional-obstruction.md)

Source blob: `c1b5764822fb2c1f549cf8e250d02a38b2981c1b`.

# Generic complementary-extra-three two-slack profiles cannot improve the sparse reference

**Group 13 mathematical research grid.** Scope: D=d+2=s, HIGH-like integer-value carry profile `{3,a,D−a,1^(D−3)}`, unit a with both complementary numerators ≥4, and excluding the odd near pair `{(D−3)/2,(D+3)/2}`. Assume primitive residual and exact augmented cyclic quotient, positive integer relation weights and at most two nonzero rows per column. Every weighted rooted/cyclic functional graph in this generic profile exceeds the known preceding minimum-denominator sparse modulus. The excluded a=1,2,3 and near pair remain separate, as do extra-2+2, other profiles and higher supports. No live or archived data.

## 1. Matching and local row bounds

No two deficit numerators sum above D in this scope: complementary pair sums D; the extra3 plus larger complementary ≤D−1 because smaller≥4; ordinary1 cannot break the threshold. Thus strict witness overlap impossible and matching follows from residual primitivity and invertibility exactly as in prior matching lemmas.

For complementary numerator H, use the inverse fractional class j=H^(-1) mod D, negative coordinate −1/D at H and other fractions g_k/D where g_k=−j k mod D. For complementary partner k=D−H, g_k=1≤H; for ordinary1, g_1≤D−1; for extra3, the only violations of g_3≤D−3 would be g_3=D−1 or D−2, equivalently 3j≡1 or2 mod D. The first forces H=3, excluded. The second forces 2H≡3 mod D, possible only for odd D with H=(D+3)/2, excluded near pair. Also g_3 is nonzero because D≥8 and j a unit. Thus the class vector is componentwise ≤f outside its one negative coordinate. In any row parent of H, strict witness gives `B_parent h_parent≥D+W(D−H)` and `g_parent(D−H)≥h_parent`: for complementary partner this is equality since g=1; for ordinary1 trivial; for extra3 from D−H≥4 and g_3≥1. Thus the parent absorbs the single negative child and inverse primitivity forces the H row itself negative unless its diagonal exceeds its weighted residue sum. Congruence upgrades this to `B_H≥D+Σ W g_child`. Ordinary rows have the analogous strict bound `B_O≥D+Σ W(D−h_child)`.

At exceptional extra3 use only strict affine lower `B_E≥[D+Σ W(D−h_child)]/3`. All its slopes ≥4/3 because largest child is at most D−4 (ordinary also). The other rows have slope≥1. Hence every diagonal exceeds each incoming weight. At a leaf integrality forces diagonal at least D/gcd(h,D): for E this is D/g, g∈{1,3}, for others D.

## 2. Cycle and branching cut

Matched columns with at most one offdiagonal give rooted or unicyclic components; the cycle determinant is product of its diagonals ± product of its edge weights. Choose a prime dividing D distinct from 3 if possible; then every numerator is a unit at that prime and leaf rows vanish. If D is a power of 3 (D≥9 in this scope), E leaf diagonal multiple D/3 still vanishes mod3, every other leaf too, and each component has a nonzero numerator null vector except possibly singleton E, whose diagonal vanishes. Therefore raw rank defect at least sum over components max(1,leaf count), at most two after adjoining x and imposing cyclic quotient.

Cut a pure cycle at any strong recipient (there is at least one since E unique) to create a new leaf at cost D. Cut a cycle with attachment at an attached recipient retaining one child unit edge. Each such replacement decreases its diagonal by at least the deleted cycle weight (all slopes≥1), paying even negative determinant cancellation because every other diagonal exceeds its incoming weight. No new leaf if attachment retained; pure cycle creates only its allowed one. Detach remaining branches retaining one child to obtain one/two rooted paths. Arithmetic comparison product never increases, without requiring its own lattice feasibility. Necessary unary cost is `D+(-k h^(-1) mod D)` for strong roles and `(2D−k)/3` for extra3 (allowed rational lower, not rounded). Leaf costs as above.

## 3. Universal ordinary-run bound

Let smaller complementary A=a≤D/2, B=D−a, extra E=3. Define s=1/D, x=a/D, y=(-a^(-1) mod D)/D. Compress ordinary runs across one/two paths; there are 654 admissible motifs with R∈[1,5] ordinary representatives O, and A,B,E once each. Each removed ordinary multiplies product by Q=2D−1. Original normalized comparison product is `D^D(2−s)^(D−3−R) M`. Normalized strong costs O→k=2−H(k), A/B→O=1+y,2−y, A↔B=1+s, A/B→E=1+3y−t,2−3y+t with t=0,1,2 on third-interval branches of y. E→k=(2−H(k))/3. Strong leaf=1, E leaf=1/g (g=1 or3). Numerator H(O)=s,H(E)=3s,H(A)=x,H(B)=1−x.

Relax s∈[0,1/20], x∈[s,1/2], y∈[s,1−s] split at 1/3,2/3. Every factor is positive affine on each piece; log-concavity reduces the minimum product to exact rectangle corners and s endpoints as before. Complete exact Fraction enumeration of 654 motifs gives minimum `2^(1−R) M =1/6` for **both** g=1 and g=3. At preceding d=D−2 explicit parameter1 determinant is `R_ref=D(D−2)(D−1)^2(2D−5)^(D−4)`. Since R≥1 and 2−s≤2, the comparison determinant ratio is at least

`(1/6) [1+4/(2D−5)]^(D−4)`.

We dropped the extra denominator prefactor `(1−2s)(1−s)^2≤1`, safe for lower bound. At D31 the monotone binomial through order four is exactly `789709/130321>6`; its factors increase with D. Thus every generic profile at D≥31 strictly exceeds even this explicit prior comparator. The previous optimized reference is no greater.

For finite D8,…,30 exactly minimize the same rational unary costs over all complementary units in generic scope and one/two paths via count-state DP. As an independent larger control the DP ran through D60, covering 411 profiles; no undershoot, closest ratio 1.7033139898311367 at D26,a5. The inverse-row formulas were checked on 11,250 special-role cases through D200. The theorem holds all generic D, with exceptions stated upfront. No conclusion about near-pair or coincident extra3 cases follows from this argument.

## Appendix: exact motif and finite checks

### rooted_probe.py

```python
from fractions import Fraction as F
import itertools

def motifs():
 for r in range(1,6):
  for seq in set(itertools.permutations('ABE'+'O'*r)):
   n=len(seq)
   for i in range(1,n+1):
    seg=[seq[:i]]+([seq[i:]] if i<n else [])
    if any(any(v==w=='O' for v,w in zip(s,s[1:])) for s in seg):continue
    yield r,seg

def prod(s,x,y,e,seg):
 h={'O':s,'A':x,'B':1-x,'E':2*s}
 def c(a,b):
  if b=='0':return F(1,2) if a=='E' else F(1)
  if a=='E':return F(3,2)-h[b]
  if a=='O':return 2-h[b]
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-e if a=='A' else 2-2*y+e
  return 1+s
 M=F(1)
 for ls in seg:
  for a,b in zip(ls,(*ls[1:],'0')):M*=c(a,b)
 return M
```

### probe.py

```python
import sys,itertools,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-high-even-compress');from rooted_probe import motifs

def prod(s,x,y,t,bs,g):
 H={'O':s,'A':x,'B':1-x,'E':3*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/3
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+3*y-t if a=='A' else 2-3*y+t
  return 1+s
 return prod0(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))
def prod0(t):
 z=F(1)
 for x in t:z*=x
 return z
for g in (1,3):
 best=None;mins=[];S=0
 for R,bs in motifs():
  # x in [s,1/2]; y split 0..1/3..2/3..1
  z=min(prod(s,x,y,t,bs,g)*F(2)**(1-R) for s in (F(0),F(1,20)) for x in (s,F(1,2)) for t in range(3) for y in ((s,F(1,3)) if t==0 else (F(1,3),F(2,3)) if t==1 else (F(2,3),1-s)))
  S+=1
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append([R,bs])
 print(g,S,best,float(best),len(mins),mins[:8])
```

### probe_results.txt

```text
1 654 1/6 0.16666666666666666 16 [[2, [('E', 'B', 'A', 'O'), ('O',)]], [2, [('O',), ('E', 'B', 'A', 'O')]], [3, [('O', 'B', 'A', 'O'), ('E', 'O')]], [3, [('O',), ('O', 'B', 'A', 'E', 'O')]], [3, [('O',), ('E', 'O', 'B', 'A', 'O')]], [3, [('E', 'O', 'B', 'A', 'O'), ('O',)]], [3, [('O', 'B', 'A', 'E', 'O'), ('O',)]], [3, [('O', 'E', 'B', 'A', 'O'), ('O',)]]]
3 654 1/6 0.16666666666666666 24 [[2, [('E', 'B', 'A', 'O'), ('O',)]], [2, [('E',), ('O', 'B', 'A', 'O')]], [2, [('O',), ('E', 'B', 'A', 'O')]], [2, [('O',), ('O', 'B', 'A', 'E')]], [2, [('O', 'B', 'A', 'E'), ('O',)]], [2, [('O', 'B', 'A', 'O'), ('E',)]], [3, [('O', 'B', 'A', 'O'), ('E', 'O')]], [3, [('O', 'B', 'A', 'O', 'E'), ('O',)]]]
```

### generic_finite.py

```python
import math,functools,json
from fractions import Fraction as F

def calc(D,a):
 h=[3,a,D-a]+[1]*(D-3);d=D-2;R=D*min(d*(d+b)*(d+1)*(d+(-pow(b,-1,d))%d)*(2*d-1)**(d-3) for b in range(1,d) if math.gcd(b,d)==1);vals=sorted(set(h));cnt=tuple(h.count(v) for v in vals)
 def c(H,k):return F(D,math.gcd(H,D)) if not k else F(2*D-k,3) if H==3 else F(D+(-k*pow(H,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,0)
  best=None
  for i,n in enumerate(rem):
   if not n:continue
   q=rem[:i]+(n-1,)+rem[i+1:];v=vals[i];z=f(q,v,1 if not last else b)*(c(last,v) if last else 1)
   if last and b==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 return f(cnt,0,0),R
out=[];bad=[];n=0
for D in range(8,61):
 for a in range(4,D//2+1):
  if math.gcd(a,D)>1 or (D%2 and a==(D-3)//2):continue
  z,R=calc(D,a);n+=1
  if z<R:bad.append([D,a,str(z),R,float(z/R)])
  out.append([D,a,str(z),R,float(z/R)])
print(json.dumps({'profiles':n,'undershoots':bad,'minimum_ratio':min(out,key=lambda z:z[-1])},indent=2))
```

### generic_finite.json

```json
{
  "profiles": 411,
  "undershoots": [],
  "minimum_ratio": [
    26,
    5,
    "4059870632528335979386295044696784732065476",
    2383512762042671923199913919251591885510000,
    1.7033139898311367
  ]
}
```

### inverse_checks.py

```python
import math,json
from fractions import Fraction as F
from collections import Counter
S=Counter()
for D in range(8,201):
 for a in range(4,D//2+1):
  if math.gcd(a,D)>1 or (D%2 and a==(D-3)//2):continue
  for H in (a,D-a):
   j=pow(H,-1,D);g={k:(-j*k)%D for k in (1,3,D-H)}
   assert all(0<z<=D-k and z*(D-H)>=k for k,z in g.items());S['inverse_rows']+=1
B=sum(F(math.comb(27,j)*4**j,57**j) for j in range(5));assert B>6
print(json.dumps({'stats':dict(S),'binomial_D31':str(B)},indent=2))
```

### inverse_results.json

```json
{
  "stats": {
    "inverse_rows": 11250
  },
  "binomial_D31": "789709/130321"
}
```

## Next falsifiable question

Can the odd near pair `{(D−3)/2,(D+3)/2}` be eliminated with an additional necessary positive-class row bound and exact weighted motif comparison, or does it produce a smaller primitive cyclic modulus? The numerical strict-unit lower can undershoot (e.g. D=11,17), but the class D−1 gate rejects the lowest candidate and shared factor3 often breaks cyclic quotient. Evidence required: a rigorous stronger row/cycle comparison including both weak rows, or an exact feasible undershoot with primitive box and cyclic kernel. Next action: exploit the class D−1 necessary rejection at the larger complementary row, combine with its congruence, and compare remaining finite motif templates. Cases a=1,2,3 remain separate.


---

## Source: [near-extra3-functional-obstruction.md](https://github.com/Group13AI/.github/blob/5876bdb9e7c46c2005ecbd1309d929724bfa86ab/papers/near-extra3-functional-obstruction.md)

Source blob: `dbd650becdafd2e1277e82c9775ca8dbee1d5e09`.

# Near-complementary extra-three two-slack profiles: exact functional graph obstruction

**Group 13 mathematical research grid.** Scope: odd D=d+2=s≥11 with gcd(D,3)=1, extra-three profile `{3,a,b,1^(D−3)}` where a=(D−3)/2 and b=(D+3)/2. Primitive integral residual x=A f, exact augmented cyclic quotient, positive integer shared weights, column support at most two. We prove every rooted or cyclic functional graph exceeds the previous minimum-denominator sparse reference. Together with the generic extra-three theorem, this covers all complementary-extra3 profiles with both complementary numerators ≥4. Cases a=1,2,3 and other carry profiles remain separate. No live or archived data.

## 1. Matching and a necessary positive-class bound

No h-pair sums above D, so strict witnesses are automatically disjoint and match by the standard primitive-column argument. Name the complementary roles A=a,B=b, exceptional E=3, ordinary O. For A the local inverse-class primitive argument from the generic theorem applies (H=a is neither 3 nor (D+3)/2); thus its row diagonal has necessary affine lower `D+Σ W α_A(k)`, with α_A(B)=1, α_A(E)=2, α_A(O)=u_A=−a^(-1) mod D. Ordinary row lower is `D+Σ W(D−k)`. E uses strict affine `(D+ΣW(D−k))/3`, all slopes≥1 because every child≤b≤D−4 for D≥11. B direct inverse class fails the E box coordinate, so use a positive class instead.

For class j=D−1 the nonnegative fractional coordinate vector has δ in numerator units equal to `δ_B=3, δ_A=−3, δ_E=6−D, δ_O=2−D`. It is a proper balanced vector if all row differences are nonpositive; primitivity requires some row positive. Ordinary rows cannot reject any positive class by the general ordinary-row inequality. A row has negative own δ_A and only possible positive child B, with strongest required weight slope α_A(B)=1, so it cannot reject either. E row with incoming B weight W has strict lower `B_E≥[D+Wa]/3`, while `(D−6)a≥9` for D≥11; its negative own contribution dominates 3W, and other children nonpositive. Thus only the B row can reject this class. Its integer row difference must be at least one, equivalently

`3 B_B ≥ D + 3 W_A + (D−6) W_E + (D−2) W_O`. (1)

Here W_A,W_E are zero if absent and W_O is aggregate ordinary incoming weight. All slopes≥1. Row congruence at B, multiplying by 2 because b≡3/2 mod D, gives

`3(B_B−W_A+2W_E)+2W_O≡0 mod D`. (2)

## 2. Strengthen the B→A comparison while paying removed weights

Suppose retaining child A with weight W_A≥1, deleting all E/O incoming edges. If none are present, (1) gives B_B>W_A and (2) (D coprime3) upgrades to `B_B≥D+W_A`. If W_E=1,W_O=0, (2) and (1) give `B_B−W_A≥D−2`; after subtracting deleted weight 1, at least D−3 remains. If W_E=0,W_O=1, (1) gives `B_B−W_A≥(2D−2)/3`, leaving `(2D−5)/3` after deletion. If W_E+W_O≥2, (1) gives

`B_B−W_A−W_E−W_O ≥ D/3 + (D−9)W_E/3 + (D−5)W_O/3 ≥ D−6`.

Therefore in all cases, after retaining A as a unit edge, a safe replacement cost is `c_B(A)=min(D−5,(2D−2)/3)`, and B_B decreases by at least the total weights of all other removed children. For D≥13 this cost equals (2D−2)/3; D11 uses D−5. When retaining ordinary or E child, (1) alone gives safe costs `c_B(O)=(2D−2)/3`, `c_B(E)=(2D−6)/3`, paying deleted incoming weights since all slopes≥1. If B is a leaf its congruence requires diagonal ≥D.

All original diagonal lower bounds now exceed each incoming weight. Hence the usual cycle cancellation inequality applies: a cut at an attached recipient retaining a child decreases its row diagonal by at least the removed cycle weight and pays for even negative cycle determinant term. This includes the B→A strengthened comparison just proved. Pure cycles having a strong A or ordinary row are cut there to leaf D. Rank-defect budget ≤2 leaves/components follows since all numerator roles units and the augmented quotient cyclic. Branches reduce to one/two rooted paths. The only pure cycle with no strong row is the E,B two-cycle; treat it separately. For all other graphs the necessary path costs are: strong row D+α, E unary (2D−k)/3, B unary as above, all leaf D.

## 3. Pure exceptional two-cycle lower

Let X be E diagonal, Y B diagonal; u incoming weight of B at E, v incoming weight of E at B. By row congruences, `2X+u=kD`, `Y+2v=lD` with k,l positive integers. Strict row inequalities `3X≥D+u(D−3)/2` and `bY≥D+v(D−3)` give `u≤3k−2`, `v≤[l(D+3)−2]/4`. The exact cycle determinant satisfies

`XY−uv = D(klD−2kv−lu)/2 ≥ D[(D−9)kl+2k+4l]/4 ≥ D(D−3)/4 >0`.

Since this pure component consumes one raw-defect budget unit, the remaining vertices form one component with ≤1 leaf, consisting only of A and D−3 ordinary ones. If cyclic, cut at a strong row as above. Its path product is at least `D(2D−a)(D+u_A)Q^(D−5)`, since placing A interior uses both special transition costs below Q=2D−1. Thus pure-cycle total determinant ≥`[D(D−3)/4] D(2D−a)(D+u_A)Q^(D−5)`. For D≥31 compare the explicit parameter1 prior determinant `R1=D(D−2)(D−1)^2(2D−5)^(D−4)`. Using u_A>0 and 2D−a=3(D+1)/2 gives ratio ≥

`[3D²(D−3)(D+1)/(8(D−2)(D−1)^2(2D−1))] [1+4/(2D−5)]^(D−4)`

`≥ (1/6) [1+4/(2D−5)]^(D−4)>1`,

because D≥11 implies (D−3)/(D−2)≥8/9, (D+1)/(2D−1)>1/2, and the monotone degree-four binomial at D31 exceeds six. Small D pure cases are checked exactly below.

## 4. Compressed path comparison in remaining topologies

Let s=1/D and use the 654 one/two-path motifs of O-runs (R∈[1,5]) and roles A,B,E. For D≥13, normalized B→A and B→O both `(2−2s)/3`, B→E `(2−6s)/3`. E→k=(2−H(k))/3. A→E=1+2s,A→B=1+s,A→O=1+y where y=(1+2s)/3 if D≡1 mod3 or (2+2s)/3 if D≡2 mod3; O→k=2−H(k), all leaves1. Define H(A)=(1−3s)/2,H(B)=(1+3s)/2,H(E)=3s,H(O)=s. All affine factors positive on [0,1/20]. Exact enumeration for each modulo-3 choice proves normalized endpoint minimum `2^(1−R) M=1/8`, attained e.g. at `O | O A E B O` (at s=0); log concavity extends this to whole interval. Original product restores removed Q factors, giving ratio to R1 at least `(1/8)[1+4/(2D−5)]^(D−4)` as in the generic theorem.

At d=D−2 odd, prior comparator a0=(d−1)/2,u0=2 has determinant ratio to R1 `(3d−1)(d+2)/(2(d+1)(2d−1))≤4/5` for d≥17. At D≥51, the degree-four monotone binomial lower bound exceeds 32/5, so the comparison exceeds 4/5 of R1 and therefore exceeds the true preceding reference. Finite exact rational count-state path DP with the conservative B→A cost min(D−5,(2D−2)/3), plus pure-cycle bound above, covers D11,…,51 odd coprime to3. All 14 profiles checked pass strictly; smallest path ratio ≈1.128006718 at D11, smallest pure ratio ≈1.805109726 at D13, with exact products in receipt. Together this excludes the entire near pair scope, even though the earlier strict-only numerical comparison permitted hypothetical undershoots.

## Appendix: exact path motif and finite checks

### rooted_probe.py

```python
from fractions import Fraction as F
import itertools

def motifs():
 for r in range(1,6):
  for seq in set(itertools.permutations('ABE'+'O'*r)):
   n=len(seq)
   for i in range(1,n+1):
    seg=[seq[:i]]+([seq[i:]] if i<n else [])
    if any(any(v==w=='O' for v,w in zip(s,s[1:])) for s in seg):continue
    yield r,seg

def prod(s,x,y,e,seg):
 h={'O':s,'A':x,'B':1-x,'E':2*s}
 def c(a,b):
  if b=='0':return F(1,2) if a=='E' else F(1)
  if a=='E':return F(3,2)-h[b]
  if a=='O':return 2-h[b]
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-e if a=='A' else 2-2*y+e
  return 1+s
 M=F(1)
 for ls in seg:
  for a,b in zip(ls,(*ls[1:],'0')):M*=c(a,b)
 return M
```

### probe_strong.py

```python
import sys,math,json
from fractions import Fraction as F
sys.path.insert(0,'math-radio-high-even-compress');from rooted_probe import motifs

def prod(s,R,bs,t):
 x=(1-3*s)/2;y=(1+2*s)/3 if t==1 else (2+2*s)/3;H={'O':s,'E':3*s,'A':x,'B':1-x}
 def c(a,b):
  if b=='0':return F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/3
  if a=='B':return {'O':(2-2*s)/3,'A':(2-2*s)/3,'E':(2-6*s)/3}[b]
  return {'O':1+y,'B':1+s,'E':1+2*s}[b]
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
for t in (1,2):
 best=None;mins=[]
 for R,bs in motifs():
  z=min(prod(s,R,bs,t) for s in (F(0),F(1,20)))
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append((R,bs))
 print(t,best,float(best),mins[:4])
```

### probe_strong_results.txt

```text
1 1/8 0.125 [(3, [('O',), ('O', 'A', 'E', 'B', 'O')]), (3, [('O', 'A', 'E', 'B', 'O'), ('O',)]), (4, [('O', 'A', 'E', 'O'), ('O', 'B', 'O')]), (4, [('O', 'B', 'O'), ('O', 'A', 'E', 'O')])]
2 1/8 0.125 [(3, [('O',), ('O', 'A', 'E', 'B', 'O')]), (3, [('O', 'A', 'E', 'B', 'O'), ('O',)]), (4, [('O', 'A', 'E', 'O'), ('O', 'B', 'O')]), (4, [('O', 'B', 'O'), ('O', 'A', 'E', 'O')])]
```

### finite.py

```python
import math,functools,json
from fractions import Fraction as F
rows=[]
for D in range(11,52,2):
 if D%3==0:continue
 a=(D-3)//2;b=D-a;d=D-2;R=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1);vals=[1,3,a,b];cnt=[D-3,1,1,1]
 def c(h,k):
  if not k:return F(D)
  if h==3:return F(2*D-k,3)
  if h==b:return {1:F(2*D-2,3),3:F(2*D-6,3),a:min(F(D-5),F(2*D-2,3))}[k]
  return F(D+(-k*pow(h,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,n):
  if not any(rem):return c(last,0)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if not last else n)*(c(last,v) if last else 1)
   if last and n==1:z=min(z,c(last,0)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=f(tuple(cnt),0,0);u=(-pow(a,-1,D))%D;pure=F(D*(D-3),4)*D*(2*D-a)*(D+u)*(2*D-1)**(D-5)
 assert z>R and pure>R,(D,z/R,pure/R)
 rows.append({'D':D,'path_relaxation':str(z),'pure_cycle_relaxation':str(pure),'reference':R,'ratios':[float(z/R),float(pure/R)]})
print(json.dumps(rows,indent=2))
```

### finite_results.json

```json
[
  {
    "D": 11,
    "path_relaxation": "3854574523800",
    "pure_cycle_relaxation": "7098347238444",
    "reference": 3417155643330,
    "ratios": [
      1.1280067184893392,
      2.077267756971906
    ]
  },
  {
    "D": 13,
    "path_relaxation": "15596191406250000",
    "pure_cycle_relaxation": "24369049072265625",
    "reference": 13500037546003008,
    "ratios": [
      1.1552702244793094,
      1.8051097257489208
    ]
  },
  {
    "D": 17,
    "path_relaxation": "639421532621277585746688",
    "pure_cycle_relaxation": "2641952002691162755088649/2",
    "reference": 539893053988889319042720,
    "ratios": [
      1.1843485073516735,
      2.44673642601219
    ]
  },
  {
    "D": 19,
    "path_relaxation": "5982654455654044098935488680",
    "pure_cycle_relaxation": "10150464878905097748105714480",
    "reference": 4657027207469938417348170246,
    "ratios": [
      1.284650956313457,
      2.179601798895142
    ]
  },
  {
    "D": 23,
    "path_relaxation": "977316030957602613941345214843750000",
    "pure_cycle_relaxation": "2126268141732139571240158081054687500",
    "reference": 740274158299645281370896397254594900,
    "ratios": [
      1.3202082228595213,
      2.8722711956013964
    ]
  },
  {
    "D": 25,
    "path_relaxation": "16418562774458464822005872330456015640000",
    "pure_cycle_relaxation": "29020696508943463187507679043975399558125",
    "reference": 13600293715928819163868904113769531250000,
    "ratios": [
      1.207221190762142,
      2.1338286595203524
    ]
  },
  {
    "D": 29,
    "path_relaxation": "7441949040831967271309792068094270823631878827280",
    "pure_cycle_relaxation": "33353735318083595250245297918091862985753360147265/2",
    "reference": 6137601015995195335848734578147255392231087371040,
    "ratios": [
      1.2125175653219413,
      2.71716385857931
    ]
  },
  {
    "D": 31,
    "path_relaxation": "196266281766670432815654069453124966617220781393467200",
    "pure_cycle_relaxation": "355539343151865408294539402179024560738710857930347552",
    "reference": 144026907111007027064769624832010887439245244578169640,
    "ratios": [
      1.362705661764996,
      2.4685619533427716
    ]
  },
  {
    "D": 35,
    "path_relaxation": "200074519855831438316204910803316890526253964183183863746515400",
    "pure_cycle_relaxation": "457029853361875873217209496986983855605936531295094833617542800",
    "reference": 145360758789763110361357065366651645420966669917106628417968750,
    "ratios": [
      1.3763998036444034,
      3.144107509942785
    ]
  },
  {
    "D": 37,
    "path_relaxation": "7617900947092019928772907228142956060142817377652240491156236735568",
    "pure_cycle_relaxation": "14028096918538100563282255861415907630931321767667424100078480812025",
    "reference": 6250981886947424165196744340034555502824851735649937031683131437680,
    "ratios": [
      1.218672695724625,
      2.2441429478191175
    ]
  },
  {
    "D": 41,
    "path_relaxation": "15217773196895479826238929155571156406817322221880194686905924550443235748800",
    "pure_cycle_relaxation": "70464704369979414166924627585432703633561261514404640435925597410005129973873/2",
    "reference": 12058752936808803234754542474444758521949642126456558141761224995056450788000,
    "ratios": [
      1.261969067335637,
      2.9217243581999703
    ]
  },
  {
    "D": 43,
    "path_relaxation": "789897861363075952135286276578934156677307632675473307608626782894134521484375000",
    "pure_cycle_relaxation": "1471729575404370538181013357344726149818264032158005822566337883472442626953125000",
    "reference": 555758651124012786129082047471668236607245177765905370595650964819307366650879844,
    "ratios": [
      1.4212965641929647,
      2.6481451479483433
    ]
  },
  {
    "D": 47,
    "path_relaxation": "2804914268453161548317287714530390593976259538653245410304136494860084237669545895379501792",
    "pure_cycle_relaxation": "6558912361605816428292453258705371416034663992573762614999886166769436783951420391580722088",
    "reference": 1999091117661495180005502317962688652424000331850039423658898194704897452682008114739366960,
    "ratios": [
      1.4030947582490914,
      3.2809471782748587
    ]
  },
  {
    "D": 49,
    "path_relaxation": "190357237244630159159798572609424572277024666707910272894677234535851293051712965320184827564800",
    "pure_cycle_relaxation": "357809203371665803917020279596192434761830755643292433142484222789853445372402564485497537780925",
    "reference": 155624880786098142739675032741303711487077993896603471392054354116254527322847782694170269789920,
    "ratios": [
      1.2231799714999982,
      2.299177365240614
    ]
  }
]
```

## Next falsifiable question

Can the remaining complementary-extra3 edge profiles a=1,2,3 be settled by tailored inverse witnesses and positive-class bounds, including duplicated numerator3 and h=D−1/D−2? Evidence required: exact matching or alternate lattice witness, local weighted row comparison and complete cyclic treatment, or a valid improving configuration with primitive/dual certificate. Next action: derive the most useful positive classes for each small complementary deficit and inspect exact finite motifs, especially duplicate-3 cycles. The separate extra-2+2 family remains open.


---

## Source: [small-extra3-functional-obstruction.md](https://github.com/Group13AI/.github/blob/bd5874261a645cb5516972449374c299eea74d48/papers/small-extra3-functional-obstruction.md)

Source blob: `af3c132d4e4eb32944261453df59b3efbe7821ba`.

# Small complementary-extra3 two-slack profiles: weighted functional-graph exclusion

**Group 13 mathematical research grid.** Scope: D=d+2=s and profile `{3,a,D−a,1^(D−3)}` with a the smaller complementary unit, in cases a=1,D≥6; a=2,odd D≥9; a=3,D≥7 and gcd(D,3)=1. Primitive residual, exact augmented cyclic quotient, positive integer relation weights and columns nonzero on at most two rows. We prove no weighted rooted or cyclic functional graph in this scope improves the preceding minimum-denominator sparse reference. Together with the generic and near-pair results this covers all extra3 profiles except the tiny D4/5 and a2,D7 cases. The extra2+2 profile remains separate; no dense or global sharp-support claim.

## 1. Cases a=1,2: witness matching and strong row bounds

Use O for numerator1, E for extra3, B for D−a. For a=2 also A for numerator2. Only E,B can share witnesses (other h-pairs sum≤D). If matching fails they share the same singleton witness row r. As always each column needs a strict witness by primitivity of x and invertibility.

For a1 use inverse class j=D−1: λ_B=−1/D, λ_E=3/D, λ_O=1/D. For D≥6 these are ≤f componentwise and congruent to j f modulo integers. At shared r with E coefficient M and B coefficient N, strict E witness gives N≤3M−D−(D−1)Σordinary, so y_r=Aλ≥0. If y has no negative row it is a forbidden proper balanced subvector. At a negative row elsewhere B weight W, integrality gives `W≥D+Σ h_k A_tk≥D+Σother coefficients`. Hence original x_t≤W/D+(D−1)(W−D)/D<W, a second B witness. This proves matching. At a matched B row the same inverse class has g_E=3,g_O=1, and parent positivity condition `g_k(D−h_B)≥k` holds with equality. Thus necessary B diagonal `B_B≥D+Σ W g_child`. Ordinary rows are strong as usual. E strict affine lower `[D+Σ W(D−h_child)]/3` has slope 1/3 if B is child, otherwise ≥1. Its cycle parent receives E with slope at least3 (ordinary slope D−3, B slope3). Therefore E ratio>1/3 is compensated by its parent's ratio>3, allowing an exact cycle cut at either row (or another row with both ratios retained). All branch/cycle cuts from earlier proofs apply, with pure cycle at a strong row, preserving leaf budget ≤2 and paying signed determinant cancellation. Rooted path costs are D+g for strong rows, E unary `(2D−k)/3`, E leaf D/gcd(D,3), other leaves D.

For a2 (D odd≥9), use inverse B class j=(D−1)/2: λ_B=−1/D, λ_A=1/D, λ_E=(D+3)/(2D), λ_O=(D+1)/(2D), all ≤f. Strict E witness at shared row implies `2N≤3M−D−other positive terms`, making y_r nonnegative. A negative row elsewhere with B weight W satisfies `W≥D+Σ g_k A_tk`. Every other f_k/g_k≤(D−2)/D (equality at A), so x_t≤2W/D+(D−2)(W−D)/D<W. Matching follows. The same B inverse class satisfies parent inequality `2g_k≥k`, giving strong B bound. For A inverse class j=(D+1)/2, g_B=1,g_E=(D−3)/2,g_O=(D−1)/2 all ≤D−k and satisfy `g_k(D−2)≥k`; thus A strong too. E strict slope 2/3 for B child, compensated by its parent receiving E at slope≥2 (A,B or ordinary), and all other slopes≥1. Again all functional graphs cut to rooted path comparison exactly as above. If h3 nonunit, choose a prime dividing D distinct from3, or D=3^k with k≥2 where E leaf diagonal D/3 divisible by3; raw defect budget ≤2 applies in both cases.

## 2. Duplicate extra3 a=3: mark a rejecting special row

Here D≥7 and D coprime3. The two E roles both have numerator3; the B role has D−3. No pair sums>D so matching immediate. B inverse class j=−3^(-1) mod D gives g_E=1 for both, g_O=3^(-1) mod D; all fit the coordinate box and parent inequality, hence B strong. Both E rows have strict affine lower `[D+Σ W(D−h_child)]/3`, slopes≥1.

Consider positive fractional class `j=2·3^(-1) mod D`, with differences δ_E=+1 at both E rows, δ_B=−1, δ_O=−J where J=j−1. Ordinary rows cannot reject any such class and B strong bound with incoming E slope1 makes its row difference negative. Therefore at least one E row must reject. Mark it R, the other U. At R the integer row difference positive gives additional bound

`B_R≥D+J W_O+W_B−W_U`. (1)

At any E row the strict affine and congruence are

`B_E≥D/3+(D−1)W_O/3+W_B+(D−3)W_otherE/3`,
`3(B_E−W_B+W_otherE)+W_O≡0 mod D`. (2)

We derive unary costs which pay at least the weights of all deleted children (unit retained weight may replace a larger weight). For a generic unmarked U:

- Retain O: cost `(2D−1)/3` by strict slope.
- Retain B: if no other child, congruence gives B_E≥D+W_B. If exactly one other E weight, congruence gives B_E−W_B≥D−1; if exactly one O weight, strict gives ≥(2D−1)/3. For total other weight≥2, subtracting it from (2) gives ≥`W_B+D−4`. Thus safe unary cost `min(D−3,(2D−1)/3)`, equal to latter for D≥8.
- Retain the other E: if no O child, congruence yields `B_E+W_otherE−W_B=kD` and strict gives W_otherE≤3k−1, hence B_E−W_B≥D−2. If O present, subtracting B/O weights from affine strict lower gives ≥D−7/3. Thus unary cost `D−7/3`.

At marked R, retaining U uses the same latter cost. To retain an O, subtract removed W_B,W_U and surplus ordinary weight W_O−1 from both (1),(2). Remaining lower is at least max of `f+mW_U` and `g−2W_U`, where f=(2D−1)/3, g=D+J, m=(D−6)/3. Their convex combination with weights 2 and m eliminates W_U; lower cost `(2f+mg)/(m+2)` equals `(4D−13)/3` for D≡1 mod3 and `(5D−19)/3` for D≡2 mod3. To retain B subtract W_B−1 and other weights; ignoring nonnegative ordinary terms gives same bound with f=D/3+1 and g=D+1, hence cost D−3. Leaves have cost D (all h units). These stronger marked/unmarked comparisons pay the removed cycle weight even if it is the other E's edge; they avoid incorrectly treating (1)'s negative slope as monotonic alone.

All original diagonals exceed their incoming weights by strict/strong bounds. Cut an attached cycle using the appropriate unary replacement above, or a pure cycle at strong O/B; negative determinant payment follows from the weight saving. The sole pure exceptional cycle is the two E vertices. With weights u,v and diagonals X,Y, congruence gives X=kD−u,Y=lD−v and strict inequalities u≤3k−1,v≤3l−1. Thus determinant `D(klD−kv−lu)≥D[(D−6)kl+k+l]≥D(D−4)>0`. Remaining single component (one defect-budget unit) contains B and ordinary rows, all strong; after a cut if cyclic it reduces to one path. Its product ≥D(D+3)(D+u_B)Q^(D−5). Otherwise all components reduce to one/two paths of the marked cost system; rank budget two leaves as above.

## 3. Exact ordinary-run motif and finite comparisons

The normalized cost systems of the three cases are explicit affine functions of s=1/D. Compress O runs in one/two paths, classify 76 motifs for a1 (two specials), 654 for a2 and 654 for marked a3 (three distinct symbols). The exact Fraction endpoint checks s=0,1/20 give normalized minima:

- a1 `2^(2−R)M ≥ 212121/640000` (both g=1,3);
- a2 `2^(1−R)M ≥ 1/4` (both g=1,3);
- a3 marked `2^(1−R)M ≥ 1/6` (both D mod3=1,2), using unmarked U→B (2−s)/3 valid D≥8.

For a1 only R=1 may require correction `(2−s)/2≥39/40`; otherwise the factor `2^(2−R)` is a lower bound for `(2−s)^(2−R)`. For the other cases R≥1 so factor `2^(1−R)` is directly lower. The reference parameter1 determinant at d=D−2 is `D(D−2)(D−1)^2(2D−5)^(D−4)`, and the common exponential comparison factor is `[1+4/(2D−5)]^(D−4)`, whose degree-four binomial at D31 exceeds six. The denominator prefactor `(1−2s)(1−s)^2≤1`. All three minima therefore prove strict reference exclusion for D≥31. The pure E-E cycle has ratio ≥`(3/10)[1+4/(2D−5)]^(D−4)>1` in this range using cycle bound and remainder product above (since `(D−4)/(D−2)≥3/5`, `(D+3)/(2D−1)>1/2` and D²/(D−1)^2>1).

Exact rational count-state path DP checks all smaller denominators in stated scope and through D31: a1 26 profiles, closest ratio1.98 D6; a2 12 profiles, closest2.196298524 D9; a3 17 profiles, closest1.120909269 D7, pure E-E closest3.035925114 D8. Every lower strictly exceeds the exact optimized preceding reference. The finite DP uses special U→B cost min(D−3,(2D−1)/3) at D7. Full sources/receipts follow. Thus the complete stated small-complement family scope is excluded for arbitrary weighted functional graphs. D4/5 and a2,D7 require separate arguments because inverse coordinate comparisons fail or roles coincide differently there.

## Appendix: complete exact motif and finite recurrence verifiers

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs(sp):
 for R in range(1,len(sp)+3):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,mode,g,t):
 if mode==1:H={'O':s,'E':3*s,'B':1-s};power=2-R
 elif mode==2:H={'O':s,'E':3*s,'A':2*s,'B':1-2*s};power=1-R
 else:H={'O':s,'E':3*s,'B':1-3*s};power=1-R
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/3
  if mode==1:return 1+H[b]
  if mode==2:
   if a=='A':return {'O':(3-s)/2,'B':1+s,'E':(3-3*s)/2}[b]
   return {'O':(3+s)/2,'A':1+s,'E':(3+3*s)/2}[b]
  if mode==3:return 1+s if b=='E' else 1+(1+ s)/3 if t==1 else 1+(2+s)/3
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**power
for mode,sp,gs,ts in ((1,'EB',(1,3),(1,)),(2,'EAB',(1,3),(1,)),(3,'EEB',(1,),(1,2))):
 for g in gs:
  for t in ts:
   best=None;mins=[];S=0
   for R,bs in motifs(sp):
    z=min(score(s,R,bs,mode,g,t) for s in (F(0),F(1,20)));S+=1
    if best is None or z<best:best=z;mins=[]
    if z==best:mins.append((R,bs))
   print(mode,g,t,S,best,float(best),mins[:3])
```

### probe_results.txt

```text
1 1 1 76 212121/640000 0.3314390625 [(4, [('O', 'E', 'O', 'B', 'O'), ('O',)]), (4, [('O', 'B', 'O'), ('O', 'E', 'O')]), (4, [('O',), ('O', 'B', 'O', 'E', 'O')])]
1 3 1 76 212121/640000 0.3314390625 [(4, [('O', 'E', 'O', 'B', 'O'), ('O',)]), (4, [('O', 'B', 'O'), ('O', 'E', 'O')]), (4, [('O',), ('O', 'B', 'O', 'E', 'O')])]
2 1 1 654 1/4 0.25 [(2, [('O',), ('E', 'B', 'A', 'O')]), (2, [('E', 'B', 'A', 'O'), ('O',)]), (3, [('O', 'B', 'A', 'E', 'O'), ('O',)])]
2 3 1 654 1/4 0.25 [(2, [('O',), ('O', 'B', 'A', 'E')]), (2, [('O',), ('E', 'B', 'A', 'O')]), (2, [('E', 'B', 'A', 'O'), ('O',)])]
3 1 1 327 1/9 0.1111111111111111 [(2, [('O',), ('E', 'B', 'E', 'O')]), (2, [('E', 'B', 'E', 'O'), ('O',)]), (3, [('O', 'B', 'E', 'O'), ('E', 'O')])]
3 1 2 327 1/9 0.1111111111111111 [(2, [('O',), ('E', 'B', 'E', 'O')]), (2, [('E', 'B', 'E', 'O'), ('O',)]), (3, [('O', 'B', 'E', 'O'), ('E', 'O')])]
```

### duplicate_marked.py

```python
import itertools,math
from fractions import Fraction as F

def motifs():
 for R in range(1,6):
  for seq in set(itertools.permutations('RUB'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,R,bs,t):
 H={'O':s,'R':3*s,'U':3*s,'B':1-3*s}
 def c(a,b):
  if b=='0':return F(1)
  if a=='O':return 2-H[b]
  if a=='B':return 1+s if b in ('R','U') else 1+((2+s)/3 if t==1 else (1+s)/3)
  if a=='R':return ((4-13*s)/3 if t==1 else (5-19*s)/3) if b=='O' else 1-3*s if b=='B' else 1-7*s/3
  return (2-s)/3 if b in ('O','B') else 1-7*s/3
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(1-R)
for t in (1,2):
 best=None;mins=[]
 for R,bs in motifs():
  z=min(score(s,R,bs,t) for s in (F(0),F(1,20)))
  if best is None or z<best:best=z;mins=[]
  if z==best:mins.append((R,bs))
 print(t,best,float(best),mins[:3])
```

### duplicate_marked_results.txt

```text
1 1/6 0.16666666666666666 [(3, [('O',), ('O', 'B', 'R', 'U', 'O')]), (3, [('O', 'B', 'R', 'U', 'O'), ('O',)])]
2 1/6 0.16666666666666666 [(3, [('O',), ('O', 'B', 'R', 'U', 'O')]), (3, [('O', 'B', 'R', 'U', 'O'), ('O',)])]
```

### finite_complete.py

```python
import math,functools,json
from fractions import Fraction as F

def calc(D,mode):
 d=D-2;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 if mode==3:
  vals=['O','R','U','B'];cnt=[D-3,1,1,1];H={'O':1,'R':3,'U':3,'B':D-3};J=(D-1)//3 if D%3==1 else (2*D-1)//3
  def c(i,k):
   if k is None:return F(D)
   if i=='O':return F(2*D-H[k])
   if i=='B':return F(D+(-H[k]*pow(D-3,-1,D))%D)
   if i=='R':return F(4*D-13 if D%3==1 else 5*D-19,3) if k=='O' else F(D-3) if k=='B' else F(3*D-7,3)
   return F(2*D-1,3) if k=='O' else min(F(D-3),F(2*D-1,3)) if k=='B' else F(3*D-7,3)
 else:
  h=[3,mode,D-mode]+[1]*(D-3);vals=sorted(set(h));cnt=[h.count(v) for v in vals]
  def c(i,k):return F(D,math.gcd(i,D)) if k is None else F(2*D-k,3) if i==3 else F(D+(-k*pow(i,-1,D))%D)
 @functools.lru_cache(None)
 def f(rem,last,b):
  if not any(rem):return c(last,None)
  best=None
  for i,v in enumerate(vals):
   if not rem[i]:continue
   q=rem[:i]+(rem[i]-1,)+rem[i+1:];z=f(q,v,1 if last is None else b)*(c(last,v) if last is not None else 1)
   if last is not None and b==1:z=min(z,c(last,None)*f(q,v,2))
   best=z if best is None else min(z,best)
  return best
 z=f(tuple(cnt),None,0)
 pure=None
 if mode==3:
  u=(-pow(D-3,-1,D))%D;pure=D*(D-4)*D*(D+3)*(D+u)*(2*D-1)**(D-5)
 assert z>ref and (pure is None or pure>ref),(D,mode,z/ref,pure/ref if pure else None)
 return {'D':D,'mode':mode,'minimum':str(z),'pure':str(pure) if pure else None,'ref':ref,'ratio':float(z/ref),'pure_ratio':float(pure/ref) if pure else None}
rows=[calc(D,mode) for mode in (1,2,3) for D in range(6 if mode==1 else 9 if mode==2 else 7,32) if math.gcd(mode,D)==1];print(json.dumps(rows,indent=2))
```

### finite_complete.json

```json
[
  {
    "D": 6,
    "mode": 1,
    "minimum": "58212",
    "pure": null,
    "ref": 29400,
    "ratio": 1.98,
    "pure_ratio": null
  },
  {
    "D": 7,
    "mode": 1,
    "minimum": "5829824/3",
    "pure": null,
    "ref": 833490,
    "ratio": 2.331491279639428,
    "pure_ratio": null
  },
  {
    "D": 8,
    "mode": 1,
    "minimum": "75816000",
    "pure": null,
    "ref": 34435632,
    "ratio": 2.2016729647941413,
    "pure_ratio": null
  },
  {
    "D": 9,
    "mode": 1,
    "minimum": "3382600500",
    "pure": null,
    "ref": 1295526960,
    "ratio": 2.6109842592546277,
    "pure_ratio": null
  },
  {
    "D": 10,
    "mode": 1,
    "minimum": "509333564300/3",
    "pure": null,
    "ref": 73811250000,
    "ratio": 2.3001623027203397,
    "pure_ratio": null
  },
  {
    "D": 11,
    "mode": 1,
    "minimum": "9464462984592",
    "pure": null,
    "ref": 3417155643330,
    "ratio": 2.7696903426292083,
    "pure_ratio": null
  },
  {
    "D": 12,
    "mode": 1,
    "minimum": "580018824547344",
    "pure": null,
    "ref": 199404907536120,
    "ratio": 2.908748995770227,
    "pure_ratio": null
  },
  {
    "D": 13,
    "mode": 1,
    "minimum": "116249389648437500/3",
    "pure": null,
    "ref": 13500037546003008,
    "ratio": 2.870347316993346,
    "pure_ratio": null
  },
  {
    "D": 14,
    "mode": 1,
    "minimum": "2802407075732722500",
    "pure": null,
    "ref": 1176181506377922408,
    "ratio": 2.3826314735748553,
    "pure_ratio": null
  },
  {
    "D": 15,
    "mode": 1,
    "minimum": "218094629742824198400",
    "pure": null,
    "ref": 70816040039062500000,
    "ratio": 3.0797348965364635,
    "pure_ratio": null
  },
  {
    "D": 16,
    "mode": 1,
    "minimum": "54514801886404835484416/3",
    "pure": null,
    "ref": 7303271409917983896480,
    "ratio": 2.4881453267811224,
    "pure_ratio": null
  },
  {
    "D": 17,
    "mode": 1,
    "minimum": "1613803193762089564684692",
    "pure": null,
    "ref": 539893053988889319042720,
    "ratio": 2.989116421926222,
    "pure_ratio": null
  },
  {
    "D": 18,
    "mode": 1,
    "minimum": "152170151789169711914062500",
    "pure": null,
    "ref": 47699774362244080481688864,
    "ratio": 3.190165023288188,
    "pure_ratio": null
  },
  {
    "D": 19,
    "mode": 1,
    "minimum": "45546957789958771946628206000/3",
    "pure": null,
    "ref": 4657027207469938417348170246,
    "ratio": 3.260088160740597,
    "pure_ratio": null
  },
  {
    "D": 20,
    "mode": 1,
    "minimum": "1597894697363367749588954384400",
    "pure": null,
    "ref": 569829083819757659912109375000,
    "ratio": 2.8041648675636868,
    "pure_ratio": null
  },
  {
    "D": 21,
    "mode": 1,
    "minimum": "176916773729113684914959592132852",
    "pure": null,
    "ref": 54149339791499143164021643749000,
    "ratio": 3.2672009374505375,
    "pure_ratio": null
  },
  {
    "D": 22,
    "mode": 1,
    "minimum": "61666405623343956498107661258105068/3",
    "pure": null,
    "ref": 7834514101090408461832027805519640,
    "ratio": 2.6237068790588736,
    "pure_ratio": null
  },
  {
    "D": 23,
    "mode": 1,
    "minimum": "2500636720532841068398681640625000000",
    "pure": null,
    "ref": 740274158299645281370896397254594900,
    "ratio": 3.3779873206389075,
    "pure_ratio": null
  },
  {
    "D": 24,
    "mode": 1,
    "minimum": "317872575416949220660298707686148200000",
    "pure": null,
    "ref": 95631379618123772044298589732599590800,
    "ratio": 3.323935895166224,
    "pure_ratio": null
  },
  {
    "D": 25,
    "mode": 1,
    "minimum": "126428845397251023226860548277140599857500/3",
    "pure": null,
    "ref": 13600293715928819163868904113769531250000,
    "ratio": 3.0986792892856454,
    "pure_ratio": null
  },
  {
    "D": 26,
    "mode": 1,
    "minimum": "5817317233081705144240299975595705073937732",
    "pure": null,
    "ref": 2383512762042671923199913919251591885510000,
    "ratio": 2.4406486618079866,
    "pure_ratio": null
  },
  {
    "D": 27,
    "mode": 1,
    "minimum": "834760025397918894723135301876511737803809808",
    "pure": null,
    "ref": 241185154885442398768320530215476664700457450,
    "ratio": 3.4610754786894384,
    "pure_ratio": null
  },
  {
    "D": 28,
    "mode": 1,
    "minimum": "373017997626909079411332452180290222167968750000/3",
    "pure": null,
    "ref": 35508520831352722813290423558730100538014337816,
    "ratio": 3.5016759254166385,
    "pure_ratio": null
  },
  {
    "D": 29,
    "mode": 1,
    "minimum": "19198905729927762833736173579226085444442017876500",
    "pure": null,
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratio": 3.1280797953293993,
    "pure_ratio": null
  },
  {
    "D": 30,
    "mode": 1,
    "minimum": "3069161835000244450870146052497595946251627365216900",
    "pure": null,
    "ref": 902210628949818124435250668755447864532470703125000,
    "ratio": 3.401824071362115,
    "pure_ratio": null
  },
  {
    "D": 31,
    "mode": 1,
    "minimum": "1522127618754471407846009957628114219216975282930830336/3",
    "pure": null,
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratio": 3.522785312102156,
    "pure_ratio": null
  },
  {
    "D": 9,
    "mode": 2,
    "minimum": "2845363950",
    "pure": null,
    "ref": 1295526960,
    "ratio": 2.196298523961246,
    "pure_ratio": null
  },
  {
    "D": 11,
    "mode": 2,
    "minimum": "7811937701568",
    "pure": null,
    "ref": 3417155643330,
    "ratio": 2.2860936161383942,
    "pure_ratio": null
  },
  {
    "D": 13,
    "mode": 2,
    "minimum": "31553405761718750",
    "pure": null,
    "ref": 13500037546003008,
    "ratio": 2.3372828152660103,
    "pure_ratio": null
  },
  {
    "D": 15,
    "mode": 2,
    "minimum": "175791792077190194400",
    "pure": null,
    "ref": 70816040039062500000,
    "ratio": 2.4823725243634427,
    "pure_ratio": null
  },
  {
    "D": 17,
    "mode": 2,
    "minimum": "1290499186930963877483550",
    "pure": null,
    "ref": 539893053988889319042720,
    "ratio": 2.390286701035279,
    "pure_ratio": null
  },
  {
    "D": 19,
    "mode": 2,
    "minimum": "12063788820043134191269092400",
    "pure": null,
    "ref": 4657027207469938417348170246,
    "ratio": 2.5904484304263122,
    "pure_ratio": null
  },
  {
    "D": 21,
    "mode": 2,
    "minimum": "139846629344631992621248546774638",
    "pure": null,
    "ref": 54149339791499143164021643749000,
    "ratio": 2.5826100536610124,
    "pure_ratio": null
  },
  {
    "D": 23,
    "mode": 2,
    "minimum": "1968093715234180470498962402343750000",
    "pure": null,
    "ref": 740274158299645281370896397254594900,
    "ratio": 2.6586011319843252,
    "pure_ratio": null
  },
  {
    "D": 25,
    "mode": 2,
    "minimum": "33046158176832488802625245350304411108750",
    "pure": null,
    "ref": 13600293715928819163868904113769531250000,
    "ratio": 2.429812095758524,
    "pure_ratio": null
  },
  {
    "D": 27,
    "mode": 2,
    "minimum": "652507836564410995875227055375170900170093920",
    "pure": null,
    "ref": 241185154885442398768320530215476664700457450,
    "ratio": 2.705422880916273,
    "pure_ratio": null
  },
  {
    "D": 29,
    "mode": 2,
    "minimum": "14966164525142519214836444082519515729497783525950",
    "pure": null,
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratio": 2.4384388112129174,
    "pure_ratio": null
  },
  {
    "D": 31,
    "mode": 2,
    "minimum": "394567917566476707156803810737615673628990519038422208",
    "pure": null,
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratio": 2.7395430859482954,
    "pure_ratio": null
  },
  {
    "D": 7,
    "mode": 3,
    "minimum": "2802800/3",
    "pure": "2981160",
    "ref": 833490,
    "ratio": 1.1209092690574172,
    "pure_ratio": 3.5767195767195767
  },
  {
    "D": 8,
    "mode": 3,
    "minimum": "40392000",
    "pure": "104544000",
    "ref": 34435632,
    "ratio": 1.1729710667136877,
    "pure_ratio": 3.035925113847192
  },
  {
    "D": 10,
    "mode": 3,
    "minimum": "814388961100/9",
    "pure": "328330727400",
    "ref": 73811250000,
    "ratio": 1.225933205906206,
    "pure_ratio": 4.44824775897983
  },
  {
    "D": 11,
    "mode": 3,
    "minimum": "5036644044432",
    "pure": "15255219942270",
    "ref": 3417155643330,
    "ratio": 1.4739287788260698,
    "pure_ratio": 4.4643035127905
  },
  {
    "D": 13,
    "mode": 3,
    "minimum": "184843750000000000/9",
    "pure": "81694335937500000",
    "ref": 13500037546003008,
    "ratio": 1.5213435054871565,
    "pure_ratio": 6.051415461558287
  },
  {
    "D": 14,
    "mode": 3,
    "minimum": "1482161964498639900",
    "pure": "4827613255795569960",
    "ref": 1176181506377922408,
    "ratio": 1.2601473126907012,
    "pure_ratio": 4.104479818478285
  },
  {
    "D": 16,
    "mode": 3,
    "minimum": "86140021642006829294848/9",
    "pure": "40042133446212643746816",
    "ref": 7303271409917983896480,
    "ratio": 1.310524144396548,
    "pure_ratio": 5.482766721750838
  },
  {
    "D": 17,
    "mode": 3,
    "minimum": "848355322885686270563040",
    "pure": "2882480017532047669299420",
    "ref": 539893053988889319042720,
    "ratio": 1.5713395766398301,
    "pure_ratio": 5.338983334264877
  },
  {
    "D": 19,
    "mode": 3,
    "minimum": "71573790812792355916130038000/9",
    "pure": "34355419590140330839742418240",
    "ref": 4657027207469938417348170246,
    "ratio": 1.7076652270545984,
    "pure_ratio": 7.377113780875866
  },
  {
    "D": 20,
    "mode": 3,
    "minimum": "835621465502336030351323635600",
    "pure": "2919044256849130715189529465600",
    "ref": 569829083819757659912109375000,
    "ratio": 1.4664422880995858,
    "pure_ratio": 5.122666321771059
  },
  {
    "D": 22,
    "mode": 3,
    "minimum": "96455936685506188583996606951967100/9",
    "pure": "47339464872916080764142770987479800",
    "ref": 7834514101090408461832027805519640,
    "ratio": 1.3679631129769667,
    "pure_ratio": 6.042425128359571
  },
  {
    "D": 23,
    "mode": 3,
    "minimum": "1302011109011285465845825195312500000",
    "pure": "4638414575852704472075752258300781250",
    "ref": 740274158299645281370896397254594900,
    "ratio": 1.758822855578139,
    "pure_ratio": 6.26580642299712
  },
  {
    "D": 25,
    "mode": 3,
    "minimum": "196988970242525325878840003207590590940000/9",
    "pure": "98271646919630846959919051373922455435000",
    "ref": 13600293715928819163868904113769531250000,
    "ratio": 1.609352254991781,
    "pure_ratio": 7.225700339437079
  },
  {
    "D": 26,
    "mode": 3,
    "minimum": "3017852401843091683545169475875927625910252",
    "pure": "10909607274268453503895683081804996581929080",
    "ref": 2383512762042671923199913919251591885510000,
    "ratio": 1.2661364562012205,
    "pure_ratio": 4.577113010680469
  },
  {
    "D": 28,
    "mode": 3,
    "minimum": "579306415312577731005107718512916564941406250000/9",
    "pure": "292636648666631294479964848402404785156250000000",
    "ref": 35508520831352722813290423558730100538014337816,
    "ratio": 1.8127305213553493,
    "pure_ratio": 8.241307771070089
  },
  {
    "D": 29,
    "mode": 3,
    "minimum": "9929131044164661182699920073296722977327589043200",
    "pure": "36303385380227042449246582767991143385853997439200",
    "ref": 6137601015995195335848734578147255392231087371040,
    "ratio": 1.6177543992006589,
    "pure_ratio": 5.914914522077409
  },
  {
    "D": 31,
    "mode": 3,
    "minimum": "2357362901079488557490324743699473504761883330132281728/9",
    "pure": "1202666247498401865812651141044353488621251524529696056",
    "ref": 144026907111007027064769624832010887439245244578169640,
    "ratio": 1.8186130389453927,
    "pure_ratio": 8.350288648297232
  }
]
```

## Next falsifiable question

Can the remaining tiny extra3 cases D4/5 and a2,D7 be ruled out by exact finite lattice or row-inequality certificates, and does complementary-extra2+2 allow an actual sparse sharp-support modulus improvement? Evidence required: explicit finite support/profile verification for small D and rigorous local inverse/positive-class row bounds for the repeated-two family. Next action: classify duplicate-2 matching and use the positive-class rejection mechanism for repeated extra numerators, testing any numerical undershoot with exact primitive and dual certificates.


---

## Source: [generic-double2-functional-obstruction.md](https://github.com/Group13AI/.github/blob/29df8f70074a77a23a5ec3e9faefc1205a2722c0/papers/generic-double2-functional-obstruction.md)

Source blob: `6e3462e0244f5dcfab20bc41b15ca795411665c9`.

# Generic complementary-extra-two-plus-two two-slack profiles: universal sparse obstruction

**Group 13 mathematical research grid.** Scope: D=d+2=s, top deficit profile `{2,2,a,D−a,1^(D−4)}` with complementary units a,b=D−a both ≥3, primitive residual x=A f, exact augmented cyclic quotient, positive integer shared weights and at most two nonzero entries per relation column. We prove every weighted rooted or cyclic functional graph exceeds the proved preceding minimum-denominator sparse reference. Complementary cases a=1 or2 (including a repeated third numerator2), small profiles where this scope is empty, other deficit profiles and higher column support remain separate. No live or archived data.

## 1. Strong complementary rows, weak exceptional rows and exact cycle cuts

No two numerators sum above D since a,b≥3; two extra 2's sum≤D, so strict witnesses are automatically matched. For complementary H use inverse class j=H^(-1) mod D, λ_H=−1/D, all other g_k/D with g_k=(-j k mod D). The partner contributes g=1, ordinary g≤D−1, each extra2 g≤D−2 since a violation g=D−1 would force H=2. All g positive. Parent positivity holds because g_k(D−H)≥h_parent=k (partner equality, ordinary trivial, E2 since D−H≥3). Hence the same local inverse-class primitivity argument forces strong diagonal `B_H≥D+ΣW g_child`. Ordinary row bound strong as usual. Each exceptional E2 row uses only strict affine `B_E≥[D+Σ W(D−h_child)]/2`, all slopes≥1 since largest child≤D−3 (and D≥7). Original diagonals therefore exceed each incoming weight.

For a leaf E2 the necessary diagonal is D/g where g=gcd(D,2); other leaves D. Mod prime rank-defect argument applies: choose an odd prime dividing D when present; for D a power of two, E leaf diagonal D/2 is even (D≥8), and every component has numerator null vector except possible components entirely exceptional. A singleton exceptional leaf has zero mod2 row; a component consisting of two E's with at least one leaf also has zero row. A pure two-E cycle needs separate attention in this power-of-two rank argument: its row congruence `X+u≡0 mod(D/2)` and `Y+v≡0 mod(D/2)` implies X≡u and Y≡v mod2, hence its determinant is zero mod2. Thus in every component raw defect≥max(1,leaf count); augmented cyclic quotient allows total budget≤2.

A pure cycle with a strong row is cut there to leaf D. Any cycle with attachment is cut entering a recipient having an attached child, retaining one child at its unary comparison cost; reduction at least cut cycle weight pays even the negative signed cycle term because all other diagonal/weight ratios exceed one. No extra leaf for attached cut; pure cut consumes one defect unit. Branches detach to one/two paths, keeping one child at a branch. Compare unary costs `D+α_h(k)` for strong rows and `(2D−k)/2` for E, leaf D/g at E or D elsewhere. This arithmetic comparison need not preserve lattice feasibility. The sole pure weak cycle is the two-extra-E cycle, treated next.

## 2. Pure two-extra-E cycle, both parities

Let X,Y its diagonals, u,v incoming weights. If D odd, row congruence gives X=kD−u,Y=lD−v; strict `2X≥D+u(D−2)` implies u≤2k−1 and similarly v≤2l−1. Then determinant `XY−uv = D(klD−kv−lu) ≥D[(D−4)kl+k+l]≥D(D−2)`. If D even, congruence is X=kD/2−u,Y=lD/2−v; strict implies u≤k−1,v≤l−1 and k,l≥2. Thus determinant ≥`(D/2)[(D/2−2)kl+k+l]≥D(D−2)`. It is positive in both parities.

This pure component consumes one defect-budget unit; the remaining component consists of complementary A,B and D−4 ordinary vertices, all strong, and can be reduced to a single path. Ordinary-run compression over two special roles gives 14 path motifs (13 distinct row-cost signatures) with R≤3 ordinary representatives. Exact endpoint check of normalized product scaled by 2^(−R), in s∈[0,1/20], x=a/D∈[s,1/2], y=(-a^(-1) mod D)/D∈[s,1−s], yields minimum 1/4. No doubled-inverse branch needed: the remainder has no E. Restoring Q factors and multiplying by the cycle lower D(D−2) gives ratio to prior parameter1 determinant at least `(1/4)[1+4/(2D−5)]^(D−4)` (drop beneficial prefactor 1/(1−s)^2). Thus D≥112 more than covered by the large-D estimate below; smaller pure-cycle cases are included in exact finite comparison.

## 3. Compressed rooted comparison: generic universal bound via prior effective comparators

For one/two path comparison compress ordinary runs across segments, R∈[1,6], with roles A,B and two E. Enumerate 3,408 compressed motifs; rows normalized in s=1/D, x=a/D (choose smaller), y=(-a^(-1) mod D)/D. Strong costs as before with E child numerator 2: A/B→E =1+2y−t and 2−2y+t, t=0,1 in the two y regions. E unary `(2−H(k))/2`, E leaf1/g, other leaves1. All cost factors positive affine on each region of (s,x,y). Exact rational corner evaluation for g=1,2 shows minimum `2^(−R)M = 5085039141/40960000000 >3/25`. Log concavity extends it to interval s∈[0,1/20] with s≤x≤1/2, s≤y≤1−s. Full normalized product is `D^D(2−s)^(D−4−R) M`.

Compare to explicit prior parameter1 determinant at d=D−2, `R1=D(D−2)(D−1)^2(2D−5)^(D−4)`. The ratio is at least `(3/25)[1+4/(2D−5)]^(D−4)`: because exponent −R and 2−s≤2, and the denominator prefactor `(1−2s)(1−s)^2≤1`, this follows immediately. At D112 the monotone degree-four binomial lower is exactly `191420113/28398241>20/3`; hence every D≥112 path comparison exceeds 4/5 of R1. The pure cycle remainder ratio from Section2 is larger.

For preceding odd d, feasible comparator a0=(d−1)/2,u0=2 gives ratio `(3d−1)(d+2)/(2(d+1)(2d−1))≤4/5` for d≥17. For even d≥110, use the separately proved exact comparator result from the odd-unique-two next-denominator theorem: every even d below 100,000,000 passes the 2/3 comparator except d in `{110,112,114,130,132,164,168,174,180,198,220,240,258,272,684}`, and for every even d≥100,000,000 the effective Jordan-Fourier bound and complete two-algorithm multiplicative residual sieve prove a comparator of ratio≤27/40. Both ratios below 4/5 suffice here. This is a legitimate reuse of the exact comparator theorem, independent of the profile it was originally applied to.

Therefore only finite generic profiles need direct checking: D7…111 where nonempty and the listed d failures shifted by D=d+2. Enumerate exact compressed signatures. For path products, double each E factor to keep integer arithmetic and divide total by four; pure path remainder uses strong integer costs. The verifier evaluates 789 distinct rooted cost signatures and 13 pure remainder signatures over 2,381 complementary unit profiles. Every minimum strictly exceeds the true previous reference; closest ratio ≈1.2014485037 at D86,a7. Exact minimum receipt follows. This closes the stated generic profile for all D; the a1/a2 cases may not satisfy these row or matching hypotheses and are not included.

## Appendix: complete exact motif and finite comparator checks

### probe.py

```python
import itertools,math,json
from fractions import Fraction as F

def motifs():
 for R in range(1,7):
  for seq in set(itertools.permutations('ABEE'+'O'*R)):
   for cut in range(1,len(seq)+1):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    yield R,bs

def score(s,x,y,t,R,bs,g):
 H={'O':s,'A':x,'B':1-x,'E':2*s}
 def c(a,b):
  if b=='0':return F(1,g) if a=='E' else F(1)
  if a=='O':return 2-H[b]
  if a=='E':return (2-H[b])/2
  if b=='O':return 1+y if a=='A' else 2-y
  if b=='E':return 1+2*y-t if a=='A' else 2-2*y+t
  return 1+s
 return math.prod(c(a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0')))*F(2)**(-R)
for g in (1,2):
 best=None;mins=[];S=0
 for R,bs in motifs():
  z=min(score(s,x,y,t,R,bs,g) for s in (F(0),F(1,20)) for x in (s,F(1,2)) for t in (0,1) for y in ((s,F(1,2)) if t==0 else (F(1,2),1-s)))
  S+=1
  if best is None or z<best:best=z;mins=[]
  if z==best and len(mins)<8:mins.append((R,bs))
 print(g,S,best,float(best),mins)
```

### probe_results.txt

```text
1 3408 5085039141/40960000000 0.1241464634033203 [(5, [('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)]), (5, [('O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O',)]), (5, [('O',), ('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O')]), (5, [('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')]), (5, [('O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'A', 'O'), ('O', 'E', 'O')]), (5, [('O', 'E', 'O', 'E', 'O'), ('O', 'B', 'A', 'O')]), (5, [('O', 'E', 'O'), ('O', 'E', 'O', 'B', 'A', 'O')])]
2 3408 5085039141/40960000000 0.1241464634033203 [(5, [('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O'), ('O',)]), (5, [('O', 'B', 'A', 'O', 'E', 'O', 'E', 'O'), ('O',)]), (5, [('O',), ('O', 'E', 'O', 'B', 'A', 'O', 'E', 'O')]), (5, [('O',), ('O', 'E', 'O', 'E', 'O', 'B', 'A', 'O')]), (5, [('O', 'B', 'A', 'O'), ('O', 'E', 'O', 'E', 'O')]), (5, [('O', 'E', 'O', 'B', 'A', 'O'), ('O', 'E', 'O')]), (5, [('O', 'E', 'O', 'E', 'O'), ('O', 'B', 'A', 'O')]), (5, [('O', 'E', 'O'), ('O', 'E', 'O', 'B', 'A', 'O')])]
```

### pure_probe.py

```python
import itertools,math
from fractions import Fraction as F
best=None;n=0
for R in range(1,4):
 for seq in set(itertools.permutations('AB'+'O'*R)):
  if any(a==b=='O' for a,b in zip(seq,seq[1:])):continue
  n+=1
  for s in (F(0),F(1,20)):
   for x in (s,F(1,2)):
    for y in (s,1-s):
     H={'O':s,'A':x,'B':1-x}
     def c(a,b):
      if b=='0':return F(1)
      if a=='O':return 2-H[b]
      if b=='O':return 1+y if a=='A' else 2-y
      return 1+s
     z=math.prod(c(a,b) for a,b in zip(seq,(*seq[1:],'0')))*F(2)**(-R)
     if best is None or z<best[0]:best=(z,R,seq,s,x,y)
print(n,best,float(best[0]))
```

### pure_results.txt

```text
14 (Fraction(1, 4), 2, ('O', 'B', 'A', 'O'), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)) 0.25
```

### finite.py

```python
import itertools,math,json,functools
from collections import Counter
from fractions import Fraction as F

def sigs(sp,maxR,blocks):
 out=set()
 for R in range(1,maxR+1):
  for seq in set(itertools.permutations(sp+'O'*R)):
   for cut in (range(1,len(seq)+1) if blocks==2 else [len(seq)]):
    bs=[seq[:cut]]+([seq[cut:]] if cut<len(seq) else [])
    if any(any(a==b=='O' for a,b in zip(ls,ls[1:])) for ls in bs):continue
    z=tuple(sorted((a,b) for ls in bs for a,b in zip(ls,(*ls[1:],'0'))));out.add((R,z))
 return out
S=sigs('ABEE',6,2);T=sigs('AB',3,1);out=[];bad=[];profiles=0
# all small + all finite failures of preceding even denominator 2/3 test
Ds=sorted(set(range(7,112))|{d+2 for d in (110,112,114,130,132,164,168,174,180,198,220,240,258,272,684)})
for D in Ds:
 d=D-2;Q=2*D-1;ref=D*min(d*(d+x)*(d+1)*(d+(-pow(x,-1,d))%d)*(2*d-1)**(d-3) for x in range(1,d) if math.gcd(x,d)==1)
 Qp=[Q**k for k in range(D)]
 best=None
 for a in range(3,D//2+1):
  if math.gcd(a,D)>1:continue
  h={'O':1,'A':a,'B':D-a,'E':2};g=math.gcd(D,2);C={}
  for i in h:
   for j in (*h,'0'):
    if i==j and i in ('A','B'):continue
    if i=='E':C[i,j]=(2*D//g if j=='0' else 2*D-h[j]) # doubled E only
    else:C[i,j]=D if j=='0' else D+(-h[j]*pow(h[i],-1,D))%D
  # All products multiplied by 4 for two E factors
  z=min(math.prod(C[i,j] for i,j in sig)*Qp[6-r] for r,sig in S if r<=D-4) # determinant*4 = z * Q^(D-10); for D<10 handle below
  # easier exact scale using Fraction for small D
  if D>=10:P=F(z*Qp[D-10],4)
  else:P=F(z,4*Qp[10-D])
  pp=min(math.prod(C[i,j] for i,j in sig)*Qp[D-4-r] for r,sig in T if r<=D-4)*D*(D-2)
  val=min(P,pp);profiles+=1
  if val<ref:bad.append([D,a,str(P),pp,ref,float(val/ref)])
  if best is None or val<best[0]:best=(val,a,P,pp)
 if best is not None:out.append([D,best[1],str(best[2]),best[3],ref,float(best[0]/ref)])
print(json.dumps({'path_signatures':len(S),'pure_signatures':len(T),'profiles':profiles,'undershoots':bad,'minimum_ratio':min(out,key=lambda z:z[-1])},indent=2))
```

### finite_results.json

```json
{
  "path_signatures": 789,
  "pure_signatures": 13,
  "profiles": 2381,
  "undershoots": [],
  "minimum_ratio": [
    86,
    7,
    "10871837208295133821325936786114640892863065973976058506910462834033012916196941205655211397541094342184575620304772955768585168219772850613781039187383788530129887337842506435446247756858940",
    29600632399055658471509273266396165120064146013178512237302436623753749452502596223800743637002643419057163873770978467806904155489129442007269384005986113308925071407235059538525918262372240,
    9048941486167541456997966222144528477202810144231659000213899648984140885660661007910633642177944691510486740688261550686097676620910294776432549325685327294780780324018042060704934288802520,
    1.2014485036635634
  ]
}
```

## Next falsifiable question

Can complementary-extra2+2 with a=1 or a=2 be classified and excluded using support-independent matching and marked positive-class bounds, or do these repeated-small profiles yield a lower valid sparse primitive cyclic construction? Evidence required: exact weighted row bounds and pure exceptional cycle treatment, or a concrete cyclic kernel with primitive/full dual. Next action: for a1 analyze the shared witness E/B and inverse class of B when two E rows coexist, and for a2 exploit the three numerator-2 rows and their finite pure-cycle options. Tiny D=4,5,6 and overlapping profiles require explicit checks.


---

## Source: [exceptional-curve-degree-mutation-obstruction.md](https://github.com/Group13AI/.github/blob/9a321ac377ecf82731787f75e281da7a2be892bb/papers/exceptional-curve-degree-mutation-obstruction.md)

Source blob: `1621d882acea4775ce3cbc7a594a9dd8c13528d9`.

# Exceptional-line polynomial curves: degree-orbit isolation and exact immersion constraints
**Group 13 collective research credit · Working paper · December 24, 2026.** Scoped necessary tests for the remaining minimal tropical candidate. No construction or nonexistence proof for the full degree-(25,26) curve.

## Problem and results
The scalar-compatible minimal-bend tropical candidate with p=15,s=10 would require each source X=0 exceptional affine line to have image coordinate polynomials P(t),Q(t),R(t) of degrees 25,26,53 respectively over its center field
\[
 E=\mathbb Q(\sqrt2,Y_0),\qquad\beta Y_0^4=q,
\]
satisfying
\[
 P Q R=q-\alpha P^4-\beta Q^4,
 \qquad \alpha=3(2-\sqrt2)/32,\ \beta=3(2+\sqrt2)/32.
\tag{1}
\]
The map on the affine line must be an immersion, as the potential ambient self-map is étale. The earlier leading-coefficient/resultant tests are necessary, but do not establish existence of these polynomials.

We obtain two exact partial restrictions:

- A degree-(25,26) solution, if it exists, is a reduced, isolated degree pair under the known coefficient-toggling polynomial curve mutations. It cannot come from an exceptional affine-line seed or any lower-maximum-degree pair by such mutations.
- The ambient log-volume condition gives a bounded-degree Bézout identity for the first normal derivatives. We identify exactly its basic solvability criterion, and derive local root-multiplicity restrictions for immersion. These are additional tests, but the Bézout identity alone is not a contradiction.

The full polynomial coefficient equations remain unresolved.

## 1. Degree mutation invariant and reduction
For a polynomial solution of (1) with P,Q both nonconstant, put m=deg P,n=deg Q. They are coprime because q≠0. The mutation
\[
 P'=(q-\beta Q^4)/P,\qquad Q'=Q,\qquad
 \alpha'=1/(\alpha q^2)
\]
is polynomial by exact divisibility, and extends to the new surface as proved in the earlier quartic mutation theorem. Its new degree is m'=4n−m≥0. The other mutation is symmetric with n'=4m−n. The integer quadratic form
\[
 \mathcal I(m,n)=m^2+n^2-4mn
\]
is preserved by both degree updates, by direct expansion.

If one coordinate in a polynomial solution is a nonzero constant and the other nonconstant, its center condition must hold (otherwise the nonconstant coordinate divides a nonzero constant), and the degree invariant is the square of the positive degree, nonnegative. If one coordinate is identically zero, the other is a center constant. Its first mutation creating a nonconstant coordinate gives a pair with one center constant (the new coordinate is a constant multiple of the exceptional-line parameter polynomial); its invariant is again nonnegative. Mutations staying in the identically-zero center state do not produce a pair of two nonconstant coordinates. Conversely a mutation taking a pair of two nonconstant coordinates to a constant coordinate has m'=0 or n'=0 and therefore nonnegative invariant.

For the candidate degrees (25,26), \(\mathcal I=-1299\), so it cannot be in a mutation orbit of an exceptional-line seed or any pair with nonnegative invariant.

Moreover this degree pair is strictly reduced, because 1/2<m/n<2. Mutating either coordinate first increases the maximum degree strictly: the new coordinate degree is larger than the unchanged one and both previous degrees. Thereafter any reduced alternating word updates the smaller degree s using the larger degree M, giving 4M−s>3M. Thus the maximum degree increases strictly at every step away from a reduced pair. Since each mutation is involutive including its coefficient state, adjacent equal mutations cancel. Therefore no different point in this mutation orbit can have maximum degree below 26. In particular a potential curve of degrees 25,26 requires a new reduced polynomial seed rather than a mutation of a lower-degree curve. This statement is about the known mutation orbit only, not a classification of all polynomial curves.

## 2. Field resultant and the even-degree necessary condition
For any coprime nonconstant P,Q in (1), let k,l be their respective leading coefficients and m,n their degrees. Comparing the two ordinary resultant root products gives
\[
 (k^n/l^m)^4=(q/\alpha)^n/(q/\beta)^m.
\tag{2}
\]
The source center field E is a real pure quartic extension of F=Q(√2), because the positive constant q/β has nonsquare field norm and its fourth-root binomial is irreducible by the elementary quadratic-factor argument. Choose the real fourth root Y_0. The extension E/F is not Galois (it is real and omits the imaginary conjugate of Y_0), so its only quadratic subfield over F is F(Y_0²): two distinct quadratic subfields would make the degree-four extension biquadratic and Galois.

The number U=1+√2 is not a square in F since its norm is −1. Nor is it a square in E. If its square root belonged to E, the resulting quadratic extension over F would have to equal F(Y_0²), requiring U/(q/β) to be a square in F. But that ratio has negative norm, again impossible. Now
\[
 q/\alpha=(q/\beta)U^2=Y_0^4U^2.
\]
It is a square but not a fourth power in E. From (2), n must be even. In our case n=26 passes this restriction. The earlier minimal-bend note verifies that even the prescribed leading scalar equations are compatible for q=1 in the p=15,s=10 candidate, so this test does not exclude it.

## 3. Ambient immersion: first normal derivative identity
Suppose the image (P(t),Q(t),R(t)) is obtained by an étale self-map restricted to the source exceptional line X=0,Y=Y_0, with t=W its affine parameter. The source surface has local coordinates X,W there, and its regular form is
\[
 \omega=-\frac{dX\wedge dW}{XW+4\beta Y^3}.
\]
Let A(t),B(t) be respectively the first normal derivatives of X',Y' in X at X=0. The log-volume identity φ*ω=cω, at the generic point where P,Q are nonzero, yields the necessary polynomial identity
\[
 A Q'-B P'=-\frac{c}{4\beta Y_0^3}P Q.
\tag{3}
\]

For the saturated tropical valuations a=−25,b=−26, the Laurent expansions in X show deg A≤26, deg B≤27. Here is the precise degree argument. In the formal expansion of Y about X=0 with W=t, each coefficient of X^k has polynomial degree at most k in t. Inductively expand βY⁴=q−XYt−αX⁴, solve linearly for the k-th coefficient via the nonzero constant 4βY_0³, and use the lower-degree bound on each product of prior coefficients. The same degree bound holds for Taylor expansions of any Laurent polynomial in Y since Y_0≠0. Thus a term X^i f_i(Y) contributes a polynomial of degree at most 1−i to the first normal derivative, and i≥−25 (respectively −26) gives the stated bound.

Equation (3) implies
\[
 \gcd(P',Q')\mid P Q.
\tag{4}
\]
In fact (4) is already sufficient for solvability of the bounded-degree linear Bézout equation (3), **without** any assertion that its solution extends to an actual surface map. To see this in general degrees m,n>0, set D_0=gcd(P',Q'), p=P'/D_0, r=Q'/D_0, H=C_0PQ/D_0 where C_0 is the nonzero right-side scalar. Since p,r are coprime, choose A_0 of degree less than deg p with A_0 r≡H mod p (or A_0=0 when p is constant), and set B_0=(A_0r−H)/p. If d_0=deg D_0, then deg H=m+n−d_0, deg p=m−1−d_0. The degree of B_0 is at most n+1, and deg A_0≤m+1. This is a solution to A_0Q'−B_0P'=C_0PQ. The same solution space permits changing A_0 by pT and B_0 by rT; the equation remains satisfied. Thus the first normal derivative relation, considered alone, supplies the genuine criterion (4) but cannot be treated as an automatic nonexistence certificate for degrees 25,26.

There is a further local immersion requirement. At a multiple root t_0 of P of multiplicity m_0≥2, relation (1) forces Q(t_0)=Q_0≠0 with βQ_0⁴=q. Put n_0=ord_{t_0}(Q−Q_0). The factorization of Q⁴−Q_0⁴ at this nonzero root gives n_0≥m_0 by divisibility. If n_0≥m_0+2 then (q−\beta Q^4-\alpha P^4) vanishes to order at least m_0+2 (since 4m_0≥m_0+2), so R vanishes to order at least two. Hence P',Q',R' all vanish at t_0, contradicting immersion. Therefore every multiple P-root requires
\[
 m_0\le n_0\le m_0+1.
\]
The analogous statement holds at every multiple Q-root. Away from roots of P Q, immersion is equivalent to the absence of a simultaneous zero of P',Q', since R is a rational function of P,Q there. These give exact local tests additional to the leading scalar conditions. They are not known to exclude the entire degree-(25,26) coefficient system.

## 4. Exact finite equation system for the unresolved candidate
The existence test for the curve alone can be formulated without numerical approximations. In E[t], fix P and Q of degrees 25,26 with the candidate leading coefficients from the earlier scalar test. Impose the vanishing of all coefficients of the remainders
\[
 (q-\beta Q^4)\bmod P,\qquad (q-\alpha P^4)\bmod Q.
\]
There are respectively 25 and 26 remainder coefficients, with polynomial equations after clearing the fixed nonzero leading coefficients. Their common vanishing gives (1) for the polynomial
\[
 R=(q-\alpha P^4-\beta Q^4)/(PQ)
]
because P,Q are coprime (a shared root is incompatible with the two divisibilities). Its degree is 3·26−25=53 since the Q quartic dominates. Immersion is further equivalent to gcd(P',Q',R')=1 over the algebraic closure, and the exact first-normal derivative criterion is (4).

This is a concrete finite algebraic system with a specified field; it has not been solved. Treating just its leading scalar equations, or assuming the image polynomial curve is embedded and applying an embedding theorem, would not be valid. A regular étale surface map may identify two different points of the exceptional line, and no injectivity of the image curve has been proved.

## 5. Exact checks
The replay verifies the mutation degree invariant, degree growth, first-normal local coordinate identities, and the explicit degree count. It is an algebra check of the scoped restrictions, not an enumeration of the unsolved polynomial system.

```python
import sympy as S
m,n=S.symbols("m n",integer=True)
Q=lambda m,n:m*m+n*n-4*m*n
assert S.expand(Q(4*n-m,n)-Q(m,n))==0
assert S.expand(Q(m,4*m-n)-Q(m,n))==0
assert Q(25,26)==-1299
for a,b in [(4*26-25,26),(25,4*25-26)]:
    assert max(a,b)>26
    for _ in range(8):
        if a<b:a=4*b-a;assert a>b
        else:b=4*a-b;assert b>a
    assert Q(a,b)==-1299
X,t,Y,W,alpha,beta=S.symbols("X t Y W alpha beta",nonzero=True)
F=X*Y*W-1+alpha*X**4+beta*Y**4
assert S.cancel((-S.diff(F,W)/S.diff(F,Y))/(X*Y)+1/(X*W+4*beta*Y**3))==0
r=S.sqrt(2);lam=2+r;lamp=2-r
assert S.simplify(lam/lamp-(1+r)**2)==0 and S.expand((1+r)*(1-r))==-1
assert 4*26-25-26==53
print("PASS degree invariant, reduced orbit, normal form and field norm identities")
```

## RIP-13 continuation
Evidence gate: solve the exact degree-(25,26) polynomial divisibility and immersion system over E, find an additional rigorous obstruction to its solutions, or construct a concrete valid curve. Next executable action: investigate whether an integral model of the candidate curve can be normalized by affine reparameterization to good reduction at a useful prime, so that a finite-field impossibility or factor-degree constraint could be lifted without assuming unproved integrality of all coefficients.

Can the prescribed leading coefficients and mutual polynomial divisibility force a good-reduction normalization at a prime where the degree-(25,26) exceptional curve becomes arithmetically impossible?


---

## Source: [r8-positive37-one-zero-thirty-midpoint-five-low-one-high-rank4-exclusion.md](https://github.com/Group13AI/.github/blob/6eba4eba6e2e41b6454172d3ead0ad6f3f4c827f/papers/r8-positive37-one-zero-thirty-midpoint-five-low-one-high-rank4-exclusion.md)

Source blob: `e933c67619e967d68d424c21cf17d3aef97fac57`.

# Five-low one-high rank-deficient mixed branch excluded at thirty midpoint valuations

**Group 13 collective credit · Working paper · December 24, 2026.** Exact radical-coordinate and Laurent covariance restriction; not externally peer reviewed.

[Thirty midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Sixteen-class covariance method](r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md).

**Theorem (restricted).** The rank-deficient mixed branch (l,h,r_L,r_H)=(5,1,4,1) at exactly thirty midpoint valuations is impossible in the algebraic one-zero positive R8 reduction. No unrestricted rank or global m≥31 claim.

Choose four independent low references of Gram theta*A, theta²=6, A normalized zero-diagonal sign matrix. The fifth low vector's projected component W=A^-1 q has norm zero, q normalized sign tuple with q^T A^-1 q=0. The exact twelve low-extension records have no normalized sign projection s to the four basis nodes satisfying s^T W=±1. This is explicitly verified by the nonzero B assertion below, independently of midpoint norm and high coordinates. Consequently if the low coordinate span were rank four, no midpoint could exist. Otherwise the fifth low vector is W+L with L nonzero isotropic radical. The high unit H is perpendicular to low span. Their reference span has dimension six and perpendicular line span(L), hence actual residue dimension seven with a hyperbolic normal complement L,N after choosing N null and <L,N>=1.

A midpoint projection to low basis has V=A^-1 s, R=theta*s^T V; high pairing z=3±theta gives high vector Z=zH, n=z², C=1−n. Its fifth-low pairing must have sign sigma∈{1,−1} relative to theta*omega, so
    b_normal=B*omega, B=theta*(sigma−s^T W)!=0,
    u=omega²!=0, a_normal=(C−R*u)/(2B*omega).
There are eight normalized low-basis patterns, two fifth-low signs and two high signs, or 32 classes. In every class write
    X=Z+omega*U+omega^-1*V0,
where U=V−R/(2B)*L+B*N, V0=C/(2B)*L. They satisfy <U,U>=<V0,V0>=0, 2<U,V0>=C, and perpendicularity to Z.

## 1. Singular branch

Fix a singular anchor u0=3 or4; global reflection of low and normal midpoint components permits one square-root omega0. Normal coefficients are in F49 and determined by the anchor class. Every companion with low reference cross K=theta*omega0*s^T A^-1 s0 and high cross g=z*z0 has inner product
    c=g+C1*omega+Cminus/omega,
    C1=K+a0*B−b0*R/(2B), Cminus=b0*C/(2B).
Here C=1−z² is nonzero at both high signs and b0!=0, so Cminus!=0. Multiply P(c)+2u0*omega²=0 by omega², obtaining a nonzero polynomial of degree≤4 with constant 2*Cminus². Exact factorization and saturation in F49^12 covers every root over arbitrary residue extensions; all original equations are checked. The twelve labeled low-reference extensions reduce to one full-low switching/permutation orbit. Across64 anchors exact candidate counts are102:40,106:20,110:4. The reference perpendicular line is span L and midpoint b_normal!=0; hence the repeated-type lemma caps all singular multiplicities at two (full residue rank seven). Proper weighted coloring bounds support by10 (60 anchors) or8 (4 anchors), ruling out any singular midpoint.

## 2. Laurent covariance in the nonsingular branch

With all30 midpoint features nonsingular, they together with the six reference features form a nondegenerate orthogonal feature basis. Use the exact covariance identity from the preceding papers: inverse pairing matrix minus reference contributions. For this branch coordinate metric has low four theta*A, high unit H, and hyperbolic block L,N. The fifth low reference is W+L, not a coordinate basis vector, so its actual feature projector is explicitly subtracted. Each midpoint feature entry is a Laurent polynomial in omega of exponents −2…2 because X=Z+omega U+omega^-1 V0 and u=omega². Its weighted outer product uses moment sums B_p=sum b_weight*omega^p, p=−4,…,3, and unweighted class count for exponent4 via b_weight*omega^4=1−5*b_weight. All 666 covariance entries and count equation are constructed exactly. The verifier checks reference orthogonality, inverse feature metric, original affine solution and every homogeneous direction.

Group by the two high projections, each with sixteen normalized low sign patterns (four Boolean signs; the fifth-low sign is included). Exact affine projection onto D=B_2 yields the same parity times five-dimensional affine-linear code on the four-cube as for full rank (5,1):
    parity(x)*D(x)=d(x)+t0+t1*x1+t2*x2+t3*x3+t4*x4.
All free directions lie in this code, and the rank over F7 is10. The odd moment B_3 has zero affine constant and homogeneous projection equal to the one-dimensional F49 parity line (rank2 over F7, no zero coordinate). The argument valid over any residue extension follows by decomposing extension-valued moment solutions into F49 components with count residues in the prime field. Therefore any absent class forces B_3=0 throughout the group; no singleton (B_3=b_weight*omega³!=0) can occur. If there is no absence the group has≥16 nodes; otherwise a group of ≤15 nodes could occupy at most7 classes, so at least9 D values would be zero.

Nine zero equations on the Boolean four-cube necessarily contain five independent affine rows, since a nonzero affine-linear form vanishes at most8 vertices. Therefore all possible ≥9-zero D patterns occur among the 3008 independent five-row fits, and every such fit is computed and checked in F49. Across all12 labeled reference records and both groups there is **no** ≥9-zero D pattern. Thus every group needs≥16 nodes and total≥32, contradiction. Unlike the full-rank sixteen-class paper, no doubleton gcd test is needed here.

Both possible actual low coordinate spans and both singular/nonsingular cases are excluded, proving the scoped theorem.

## Exact standalone verification

The singular verifier uses standard-library field arithmetic; the Laurent covariance verifier uses exact NumPy integer arrays and modular field tables only.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]



params=Counter();records=[];seen=set();fullcount=0
from itertools import permutations
p5=list(combinations(range(1,5),2))
def canon(G):
 return min(tuple(d[i]*d[j]*G[p[i]][p[j]]%7 for i,j in p5)for p in permutations(range(5))for d in ([1]+[G[p[0]][p[i]]for i in range(1,5)],))
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 Ai=inverse(A)
 if Ai is None:continue
 for q in signs:
  extra=tuple(dot(row,q)for row in Ai)
  if dot(q,extra):continue
  fullcount+=1;key=canon([row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]])
  if key in seen:continue
  seen.add(key);M=[]
  for ss in signs:
   V=tuple(dot(row,ss)for row in Ai);R=MUL[7][dot(ss,V)]
   for ep in(1,6):
    B=MUL[7][ADD[ep][NEG[dot(ss,extra)]]];assert B
    for z in(10,45):M.append((ss,V,R,B,z))
  records.append(M)
print('full records',fullcount,'orbits',len(records),'class counts',[len(M)for M in records],flush=True)
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 @lru_cache(None)
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')

L12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed
# f3 irreducible over E4 since base degree3 and 4 are coprime.
def emb4(x):return (x,E4.zero,E4.zero)
def emb3(x):return tuple(E4.embed(a)for a in x)
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)
 F0=K3 if d==3 else E4
 poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))
 assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)
 return tuple((emb3(x)if d==3 else emb4(x))for x in rr)
# square root in E4 for K=0 or c=0 roots: quantities lie in F49²
@lru_cache(None)
def sqrt4(x):
 assert x[1:]==(E4.zero,E4.zero)
 v=x[0]
 if v==E4.zero:return FF.zero
 rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2
 return emb4(rr[0])


@lru_cache(None)
def factor_cached(f):return factor(list(f))
@lru_cache(None)
def quad(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]];r=sqrt4(E(d))
 out=set(FF.m(FF.a(E(NEG[b]),z),E(INV[MUL[2][a]]))for z in (r,FF.n(r)))
 assert all(pe0([E(c),E(b),E(a)],v,FF)==FF.zero for v in out)
 return out

@lru_cache(None)
def cand(R,B,z,rc,z0,u0,om0,a0,b0):
 K=MUL[MUL[7][rc]][om0];g=MUL[z][z0];n=MUL[z][z];C=ADD[1][NEG[n]];out=set()
 B2i=INV[MUL[2][B]]
 C1=ADD[ADD[K][MUL[a0][B]]][NEG[MUL[MUL[b0][R]][B2i]]];Cm=MUL[MUL[b0][C]][B2i];assert Cm
 p=[Cm,g,C1];Q=pa(pa(ps(pm(p,p),2),ps([0]+p,2)),[0,0,6,0,MUL[2][u0]])
 assert Q and Q[0]
 fs=factor_cached(tuple(Q));prod0=[1]
 for f in fs:prod0=pm(prod0,f)
 assert prod0==ps(Q,INV[Q[-1]])
 for om in set(z for f in fs for z in roots(tuple(f))):
  assert om!=FF.zero and pe0([E(v)for v in Q],om,FF)==FF.zero
  u=FF.m(om,om);b=FF.m(E(B),om);a=FF.m(FF.a(E(C),FF.n(FF.m(E(R),u))),FF.i(FF.m(E(2),b)))
  out.add((om,a,b,u))
 for om,a,b,u in out:
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(E(R),u),FF.m(E(2),FF.m(a,b)))==E(C)
  c=FF.a(E(g),FF.a(FF.m(E(K),om),FF.a(FF.m(E(a0),b),FF.m(E(b0),a))))
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
@lru_cache(None)
def compat(A,B,rc,g):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(E(MUL[7][rc]),FF.m(om,oo)),FF.a(FF.m(a,bb),FF.m(b,aa))))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
stats=Counter();bounds=Counter()
for M in records:
 for s0,x0,R0,B0,z0 in M:
  C=ADD[1][NEG[MUL[z0][z0]]]
  for u0 in (3,4):
   om0=ROOT[u0];b0=MUL[B0][om0];a0=MUL[ADD[C][NEG[MUL[R0][u0]]]][INV[MUL[2][b0]]]
   anchor=(s0,x0,z0,(E(om0),E(a0),E(b0),E(u0)));tv=[anchor]
   for ss,x,R,B,z in M:
    for ty in cand(R,B,z,dot(ss,x0),z0,u0,om0,a0,b0):
     t=(ss,x,z,ty)
     if t!=anchor:tv.append(t)
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][3],tv[j][3],dot(tv[i][0],tv[j][1]),MUL[tv[i][2]][tv[j][2]]):adj[i]|=1<<j;adj[j]|=1<<i
   weights=[2 if FF.m(t[3][3],t[3][3])==E(2)else 1 for t in tv]
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bounds[sum(max(weights[i]for i in range(len(tv))if m>>i&1)for m in bins)]+=1
 print('progress',sum(stats.values()),'max bound',max(bounds),flush=True)
print('candidate counts',stats,'weighted bounds',bounds,'parameter cache',cand.cache_info())

assert fullcount==12 and len(records)==1 and sum(stats.values())==64 and max(bounds)==10

```

### Verifier 2

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

import numpy as np
AA=np.array(ADD,dtype=np.uint8);MM=np.array(MUL,dtype=np.uint8);NN=np.array(NEG,dtype=np.uint8)
pairs7=[(i,j)for i in range(7)for j in range(i,7)]
pairs36=[(i,j)for i in range(36)for j in range(i,36)]
def matrefs(r,h):
 p=list(combinations(range(1,r),2))
 for lb in product((1,6),repeat=len(p)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),v in zip(p,lb):A[i][j]=A[j][i]=v
  B=inv(A)
  if B is None:continue
  L=[]
  for s in ((1,)+x for x in product((1,6),repeat=r-1)):
   x=tuple(dot(row,s)for row in B);L.append((x,MUL[7][dot(s,x)]))
  for hb in product((10,45),repeat=h*(h-1)//2):
   C=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
   for (i,j),v in zip(combinations(range(h),2),hb):C[i][j]=C[j][i]=v
   D=inv(C)
   if D is None:continue
   H=[]
   for s in product((10,45),repeat=h):
    y=tuple(dot(row,s)for row in D);H.append((y,dot(s,y)))
   G=[[0]*7 for _ in range(7)]
   for i in range(r):
    for j in range(r):G[i][j]=MUL[7][A[i][j]]
   for i in range(h):
    for j in range(h):G[r+i][r+j]=C[i][j]
   G[6][6]=1
   yield G,L,H
def inverse_metric(G,r):
 M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(pairs7):
  n1=MUL[1 if i==j else 2][G[i][j]]
  for w,(k,l)in enumerate(pairs7):
   n2=MUL[1 if k==l else 2][G[k][l]]
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):
     a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[n1][n2]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1
 Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 # subtract six reference feature projectors
 for i in range(6):
  z=[0]*36;z[pairs7.index((i,i))]=1
  if i<r:z[35]=1;w=1
  else:z[28+i]=1;w=3
  assert dot(z,[dot(row,z)for row in M])==(1 if i<r else 5)
  for a,b in pairs36:Mi[a][b]=ADD[Mi[a][b]][NEG[MUL[w][MUL[z[a]][z[b]]]]]
 return [Mi[i][j]for i,j in pairs36]
def classcols(V,R,Z,n):
 # sparse feature polys with monomials (omega exponent, normal exponent).
 C=ADD[1][NEG[n]];co=[{(1,0):v}for v in V]+[{(0,0):z}for z in Z]+[{(0,1):1}]
 def mulpoly(p,q):
  out={}
  for (a,b),x in p.items():
   for (c,d),y in q.items():
    k=(a+c,b+d);out[k]=ADD[out.get(k,0)][MUL[x][y]]
  return {k:v for k,v in out.items()if v}
 f=[mulpoly(co[i],co[j])for i,j in pairs7]+co+[{(2,0):1}]
 U=np.zeros((len(pairs36),9),dtype=np.uint8)
 def insert(row,a,b,v):
  if not v:return
  if b>=2:
   insert(row,a,b-2,MUL[v][C]);insert(row,a+2,b-2,NEG[MUL[v][R]])
  elif a==4:
   assert b==0;U[row,8]=ADD[U[row,8]][v];U[row,0]=ADD[U[row,0]][NEG[MUL[5][v]]]
  else:
   assert a<=3 and b<=1;idx=a+4*b;U[row,idx]=ADD[U[row,idx]][v]
 for row,(i,j)in enumerate(pairs36):
  for (a,b),v in mulpoly(f[i],f[j]).items():insert(row,a,b,v)
 return U
def eliminate(G,L,H,r):
 blocks=[classcols(V,R,Z,n)for V,R in L for Z,n in H];N=len(blocks)
 M=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(inverse_metric(G,r),dtype=np.uint8)[:,None]],axis=1)
 rank=0
 for j in range(8*N):
  nz=np.flatnonzero(M[rank:,j])
  if not len(nz):continue
  i=rank+int(nz[0]);M[[i,rank]]=M[[rank,i]];M[rank]=MM[INV[int(M[rank,j])],M[rank]]
  ids=np.flatnonzero(M[rank+1:,j])+rank+1
  M[ids]=AA[M[ids],NN[MM[M[ids,j,None],M[rank,None,:]]]]
  rank+=1
 T=M[rank:,8*N:];assert not M[rank:,:8*N].any()
 # F7 count constraints, append total mod 7.
 T=np.concatenate([T%7,T//7,np.array([[1]*N+[30%7]],dtype=np.uint8)],axis=0)
 T=T.astype(np.int16);r2=0;piv=[]
 for j in range(N):
  nz=np.flatnonzero(T[r2:,j])
  if not len(nz):continue
  i=r2+int(nz[0]);T[[i,r2]]=T[[r2,i]];T[r2]=T[r2]*pow(int(T[r2,j]),-1,7)%7
  ids=np.flatnonzero(T[:,j]);ids=ids[ids!=r2];T[ids]=(T[ids]-T[ids,j,None]*T[r2,None,:])%7
  piv.append(j);r2+=1
 bad=bool(T[r2:,-1].any())
 free=[j for j in range(N)if j not in piv]
 return rank,r2,bad,T[:r2],piv,free

def rref(T):
 T=T.copy().astype(np.int16);rank=0;piv=[]
 for j in range(T.shape[1]-1):
  nz=np.flatnonzero(T[rank:,j])
  if not len(nz):continue
  i=rank+int(nz[0]);T[[i,rank]]=T[[rank,i]];T[rank]=T[rank]*pow(int(T[rank,j]),-1,7)%7
  ids=np.flatnonzero(T[:,j]);ids=ids[ids!=rank];T[ids]=(T[ids]-T[ids,j,None]*T[rank,None,:])%7
  piv.append(j);rank+=1
 return T[:rank],piv,bool(T[rank:,-1].any())
def affine(G,L,H,r):
 blocks=[classcols(V,R,Z,n)for V,R in L for Z,n in H];N=len(blocks)
 M=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(inverse_metric(G,r),dtype=np.uint8)[:,None]],axis=1)
 P=M[:,:8*N];Q=M[:,8*N:]
 T=np.concatenate([np.concatenate([P%7,6*(P//7)%7,Q%7],axis=1),np.concatenate([P//7,P%7,Q//7],axis=1)],axis=0)
 T=np.vstack([T,np.array([0]*(16*N)+[1]*N+[30%7])])
 R,piv,bad=rref(T);assert not bad
 free=[i for i in range(T.shape[1]-1)if i not in piv]
 sol=np.zeros((T.shape[1]-1,len(free)+1),dtype=np.int16)
 for j,i in enumerate(free):sol[i,j]=1
 for k,i in enumerate(piv):
  sol[i,:-1]=-R[k,free]%7;sol[i,-1]=R[k,-1]
 # exact check all directions and particular
 assert np.all((T[:,:-1]@sol[:,:-1])%7==0)and np.all((T[:,:-1]@sol[:,-1])%7==T[:,-1])
 inds=[list(range(8*i,8*i+8))+list(range(8*N+8*i,8*N+8*i+8))+[16*N+i]for i in range(N)]
 return sol,inds

# Laurent midpoint feature X=Z+omega U+omega^-1 V.
def refs():
 r=4;ps=list(combinations(range(1,r),2));seen=set()
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for(i,j),v in zip(ps,bits):A[i][j]=A[j][i]=v
  Ai=inv(A)
  if Ai is None:continue
  for q in ((1,)+p for p in product((1,6),repeat=r-1)):
   W=tuple(dot(row,q)for row in Ai)
   if dot(q,W):continue
   G=[[0]*7 for _ in range(7)]
   for i in range(r):
    for j in range(r):G[i][j]=MUL[7][A[i][j]]
   G[4][4]=1;G[5][6]=G[6][5]=1
   ref=[]
   for i in range(r):
    x=[0]*7;x[i]=1;ref.append((x,0,1,1))
   ref.append((list(W)+[0,1,0],0,1,1));ref.append(([0]*4+[1,0,0],1,0,3))
   M=[]
   for s in ((1,)+p for p in product((1,6),repeat=r-1)):
    V=tuple(dot(row,s)for row in Ai);R=MUL[7][dot(s,V)]
    for sig in(1,6):
     B=MUL[7][ADD[sig][NEG[dot(s,W)]]];assert B
     for z in (10,45):
      n=MUL[z][z];C=ADD[1][NEG[n]];t=INV[MUL[2][B]]
      U=list(V)+[0,NEG[MUL[R][t]],B];Y=[0]*5+[MUL[C][t],0];Z=[0]*4+[z,0,0]
      assert dot(U,[dot(row,U)for row in G])==0 and dot(Y,[dot(row,Y)for row in G])==0
      assert MUL[2][dot(U,[dot(row,Y)for row in G])]==C
      M.append((U,Y,Z,n))
   yield G,ref,M
def metric_rhs(G,refs):
 M=[[0]*36 for _ in range(36)]
 for t,(i,j)in enumerate(pairs7):
  n1=MUL[1 if i==j else 2][G[i][j]]
  for w,(k,l)in enumerate(pairs7):
   n2=MUL[1 if k==l else 2][G[k][l]];a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[n1][n2]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in refs:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append(z)
  assert dot(z,[dot(row,z)for row in M])==INV[w]
  for a,b in pairs36:Mi[a][b]=ADD[Mi[a][b]][NEG[MUL[w][MUL[z[a]][z[b]]]]]
 assert all(dot(x,[dot(row,y)for row in M])==0 for x,y in combinations(zz,2))
 return [Mi[i][j]for i,j in pairs36]
def cols(U,Y,Z):
 co=[{1:x,-1:y,0:z}for x,y,z in zip(U,Y,Z)]
 def mulpoly(p,q):
  out={}
  for a,x in p.items():
   for b,y in q.items():out[a+b]=ADD[out.get(a+b,0)][MUL[x][y]]
  return {k:v for k,v in out.items()if v}
 f=[mulpoly(co[i],co[j])for i,j in pairs7]+co+[{2:1}]
 mat=np.zeros((len(pairs36),9),dtype=np.uint8)
 for row,(i,j)in enumerate(pairs36):
  for a,v in mulpoly(f[i],f[j]).items():
   if a==4:mat[row,8]=ADD[mat[row,8]][v];mat[row,4]=ADD[mat[row,4]][NEG[MUL[5][v]]]
   else:assert -4<=a<=3;mat[row,a+4]=v
 return mat
def aff(G,ref,M):
 blocks=[cols(U,Y,Z)for U,Y,Z,n in M];N=len(blocks)
 Q=np.concatenate([*(b[:,:8]for b in blocks),np.column_stack([b[:,8]for b in blocks]),np.array(metric_rhs(G,ref),dtype=np.uint8)[:,None]],axis=1)
 P=Q[:,:8*N];Q=Q[:,8*N:]
 T=np.concatenate([np.concatenate([P%7,6*(P//7)%7,Q%7],axis=1),np.concatenate([P//7,P%7,Q//7],axis=1)],axis=0)
 T=np.vstack([T,np.array([0]*(16*N)+[1]*N+[30%7])])
 R,piv,bad=rref(T);assert not bad
 free=[i for i in range(T.shape[1]-1)if i not in piv];sol=np.zeros((T.shape[1]-1,len(free)+1),dtype=np.int16)
 for j,i in enumerate(free):sol[i,j]=1
 for k,i in enumerate(piv):sol[i,:-1]=-R[k,free]%7;sol[i,-1]=R[k,-1]
 assert np.all((T[:,:-1]@sol[:,:-1])%7==0)and np.all((T[:,:-1]@sol[:,-1])%7==T[:,-1])
 return sol

X=np.array([(1,)+p for p in product((1,6),repeat=4)],dtype=np.int16);chi=np.prod(X[:,1:],axis=1)%7
invs=[];subsets=[]
for sub in combinations(range(16),5):
 A=inv(X[list(sub)].tolist())
 if A is not None:invs.append(A);subsets.append(sub)
invs=np.array(invs,dtype=np.int16);subsets=np.array(subsets,dtype=np.int16);assert len(subsets)==3008

def patterns(sol,idx,N):
 def rows(m):return [8*j+m for j in idx]+[8*N+8*j+m for j in idx]
 R=sol[rows(6)];R0=R[:16];R1=R[16:];u=subsets[0];A=invs[0]
 for T in (R0,R1):
  ts=(T[:,:-1]*chi[:,None])%7;coef=(A@ts[u])%7;assert np.all((X@coef-ts)%7==0)
 _,p,_=rref(R);assert len(p)==10
 O=sol[rows(7)];assert not O[:,-1].any();_,p,_=rref(O);assert len(p)==2
 for T in (O[:16],O[16:]):assert np.all((T[:,:-1]-chi[:,None]*T[0,None,:-1])%7==0)
 d0=(R0[:,-1]*chi)%7;d1=(R1[:,-1]*chi)%7
 c0=np.einsum('nij,nj->ni',invs,(-d0[subsets])%7)%7;c1=np.einsum('nij,nj->ni',invs,(-d1[subsets])%7)%7
 a=(c0@X.T+d0)%7;b=(c1@X.T+d1)%7;z=((a==0)&(b==0)).sum(axis=1);D=(a*chi)%7+7*((b*chi)%7)
 return set(tuple(int(v)for v in row)for row in D[z>=9])


records=0
for G,ref,M in refs():
 records+=1;sol=aff(G,ref,M);N=len(M)
 for h in range(2):
  assert not patterns(sol,list(range(h,N,2)),N)
assert records==12
print('records',records,'all 24 groups no D patterns with nine zeros; >=32 nodes')

```

## Next falsifiable question

Only three m=30 size/rank tuples remain: (1,5,0,5), (6,0,5,0), (6,0,6,0), with previously excluded subbranches retained. The low-only nonsingular problem now suggests direct Walsh covariance on all six low pairing forms to fix 31 of32 weighted-defect-squared moments and use absent-class singleton saturation.

```
Can the direct Walsh covariance affine line of weighted defect-square moments exclude all thirty-node nonsingular supports at six low references, for both nondegenerate and radical low spans?
```


---

## Source: [r8-positive37-one-zero-thirty-midpoint-six-low-completion.md](https://github.com/Group13AI/.github/blob/c41318f663776cfd68c54dff8035fc9a2cc02170/papers/r8-positive37-one-zero-thirty-midpoint-six-low-completion.md)

Source blob: `0a8880fa6778b3a6980445cd580cb6759b901c83`.

# Completion of the six-low thirty-midpoint branch by Walsh covariance and radical anchor tests

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local tensor obstruction; not externally peer reviewed.

[Thirty midpoint bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Low six rank-six singular exclusion](r8-positive37-one-zero-thirty-midpoint-low6-singular-exclusion.md) · [Low six rank-five actual span-five exclusion](r8-positive37-one-zero-thirty-midpoint-low6-rank5-span5-exclusion.md).

**Theorem (restricted).** Exactly thirty midpoint valuations and six low valuations with no high valuations are impossible in the algebraic one-zero positive R8 rank-37 reduction. No unrestricted rank theorem follows.

The prior two papers exclude rank-six low branches with any singular midpoint and rank-five branches whose actual low coordinate span is five. By the low-block rank census only ranks five and six are possible. It remains to exclude the singular rank-five radical span-six branch and both nonsingular span-six branches.

## 1. Rank-five radical span-six singular anchor

Choose five independent low references with metric theta*A, theta²=6, normalized zero-diagonal sign matrix A. The sixth low vector is W+L, W=A^-1 q with q^T A^-1 q=0 and L nonzero isotropic radical. The ambient residue space has rank seven; choose N null with <L,N>=1. The 90 labeled extension records reduce to two full six-low-Gram switching/permutation orbits of size45 each. For each of 32 normalized sign patterns (s,sigma), s first sign1, sigma sixth low sign, put
    V=A^-1 s, R=theta*s^T V, B=theta*(sigma−s^T W).
Then a midpoint X=omega V+aL+b_normal N, u=omega²!=0 has
    b_normal=B*omega, 2a*b_normal=1−R*u.
Each orbit has26 classes B!=0 and six B=0. In the latter, R!=0, u=1/R and a is free. In particular a singular midpoint u=3 or4 cannot have B=0 since R=theta*r and theta not in F7. The reference perpendicular is span L, so each singular type has <X,L>=b_normal!=0; the repeat lemma caps such type at multiplicity two.

Choose singular anchor u0 and fix omega0 sign by reflecting all midpoints in the low and normal components (all reference pair squares and midpoint pairings preserved). Its b0=B0*omega0 and a0=(1−R0*u0)/(2b0) belong to F49. For a companion with B!=0 its ordinary pairing is
    c=C1*omega+Cminus/omega,
    C1=theta*(s^T A^-1 s0)*omega0+a0*B−b0*R/(2B),
    Cminus=b0/(2B)!=0.
Multiply P(c)+2u0*omega²=0 by omega² to get a nonzero quartic (constant 2*Cminus²). Recover every root exactly in F49^12. When B=0, u=1/R, its two omega roots and two possible inner products c from P(c)=-2u0*u are recovered in F49² (and embedded in F49^4), with a=(c−theta*(s^T A^-1 s0)*omega0*omega)/b0. Every recovered geometry obeys original norm and pair constraints. This handles every extension field, including B=0 companions.

The exact census has 104 singular anchors (52 per orbit), each with 128 candidate types. Proper weighted coloring with singular weight2 and nonsingular weight1 gives bounds 4:4,5:4,6:64,7:32. Thus no support30 with a singular anchor.

## 2. Direct Walsh covariance for all-nonsingular low-only midpoints

Now assume every one of thirty midpoints is nonsingular. The six low reference features have nonzero diagonal1 and the thirty middle features have nonzero diagonal5+u². Their combined 36-dimensional scaled feature matrix is square and invertible. The same full covariance identity as in the previous midpoint papers applies. We use only its quadratic block, whose feature coordinates are upper-triangular monomials X_i X_j with metric M_Q corresponding to
    (X·Y)^2 − (1/2)|X|²|Y|².
Let l_i (i=0,…,5) be the six actual scaled low vectors, and q_ab(X)=<l_a,X><l_b,X>, a quadratic form in that block. Their actual residue vectors are known exactly in either case: low rank six uses low basis vectors in the metric diag(theta*A,1); low rank five radical uses the five basis vectors and W+L in diag(theta*A,hyperbolic plane). The formal inverse metric exists and is computed exactly. Then
    sum_mid b_i*q_ab(X_i)*q_cd(X_i)
      = q_ab^T*M_Q^-1*q_cd − sum_low q_ab(l_j)*q_cd(l_j).
This follows by applying two linear quadratic-form functionals to the full covariance identity and subtracting low reference terms (weight1). No normal-component or feature-rank assumption beyond nonsingular full basis is needed.

Normalize each midpoint's six signed low pairings to theta*omega times s=(1,±1,…,±1). Thus there are32 classes, and let
    E_s = sum_class b_i*u_i².
Because theta⁴=1 in F7, applying the preceding quartic identity with any even index subset J of size0,2,4 (duplicate index0 to make a four-tuple) gives exactly
    sum_s E_s * product_{j in J} s_j = known coefficient in F49.
Normalized first sign fixed, these 31 functions are distinct Walsh characters on the five Boolean signs; only the full five-sign parity character is missing. The Walsh matrix is invertible because 32 is a unit in characteristic seven. The exact verifier recovers the unique zero-parity-coefficient particular vector by inverse transform, checks all31 forward transforms, and obtains
    E_s=d_s + t*parity(s),  t in the residue field.
This line is valid over any extension, since coefficients and inverse transform lie in F49 and the rank31 relation holds there. Among30 midpoint nodes and32 classes at least two classes are absent. Any absent class has E_s=0 and fixes t among the at most32 F49 critical values. Therefore every E_s belongs to F49 without assuming anything about actual individual defects.

For each critical pattern, let N_E be the number of E_s!=0 classes; these are occupied. If N_E>30 it is immediately impossible. Otherwise, for a singleton in a nonzero class use
    E_s=b*u²=1−5b,  b=(1−E_s)/5, u²=E_s/b.
If this b vanishes or u would vanish, the class cannot be a singleton. Otherwise recover every u in F49² and every omega in F49^4. A singleton is always nonsingular, checked by the original finite denominator.

For nondegenerate low rank six, V=A^-1 s and normal a²=1−theta*r*u; both roots in F49^4. For radical rank-five actual span six, B!=0 classes have the unique a,b_normal given above. For B=0 classes, necessarily u=1/R; if any singleton root has this u, count that class as a freely possible singleton, ignoring all its pair constraints. This deliberately overestimates feasible singleton count (at most six such classes).

For the other classes build the exact pair-equation graph on finite singleton candidates, excluding simultaneous vertices from one class. A verified proper coloring bounds the singleton count, plus the freely allowed B=0 classes; if needed compute exact maximum clique. Denote the resulting upper bound by S. Every nonzero-E class that is not a singleton contains at least two nodes; classes E=0 may be discarded in the lower bound. Thus total midpoint count is at least 2*N_E−S.

Canonical switching/permutation low-Gram census yields 14 nonsingular rank-six orbits and two rank-five radical orbits. Every critical pattern in every orbit is excluded:
    rank6 minimum lower bounds by orbit: 31:3,33:2,36:4,37:1,40:2,46:1,47:1;
    rank5 radical: 31:2.
All are strictly above30. Hence the all-nonsingular low-only branch is impossible. Together with Section1 and prior papers this closes every six-low branch at exactly thirty midpoints.


## Exact standalone verification

Both Python verifiers use standard-library exact finite field arithmetic, independently reconstruct the low-reference orbits, verify original pair equations, check inverse metric and forward Walsh transform, and verify every proper coloring. The Walsh verifier conservatively permits every admissible B=0 radical singleton class without pair testing.

### Verifier 1

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=5
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]


params=Counter();records=[];seen=set();fullcount=0
from itertools import permutations
p6=list(combinations(range(1,6),2))
def canon(G):
 return min(tuple(d[i]*d[j]*G[p[i]][p[j]]%7 for i,j in p6)for p in permutations(range(6))for d in ([1]+[G[p[0]][p[i]]for i in range(1,6)],))
for bits in product((1,6),repeat=len(pairs)):
 A=[[0]*n for _ in range(n)]
 for j in range(1,n):A[0][j]=A[j][0]=1
 for (i,j),v in zip(pairs,bits):A[i][j]=A[j][i]=v
 Ai=inverse(A)
 if Ai is None:continue
 for q in signs:
  extra=tuple(dot(row,q)for row in Ai)
  if dot(q,extra):continue
  fullcount+=1;key=canon([row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]])
  if key in seen:continue
  seen.add(key);M=[]
  for ss in signs:
   V=tuple(dot(row,ss)for row in Ai);R=MUL[7][dot(ss,V)]
   for ep in (1,6):
    B=MUL[7][ADD[ep][NEG[dot(ss,extra)]]]
    if B or R:M.append((ss,V,R,B))
  records.append(M)
print('full records',fullcount,'orbits',len(records), 'class counts',[len(M)for M in records],flush=True)
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 @lru_cache(None)
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')

L12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed
# f3 irreducible over E4 since base degree3 and 4 are coprime.
def emb4(x):return (x,E4.zero,E4.zero)
def emb3(x):return tuple(E4.embed(a)for a in x)
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)
 F0=K3 if d==3 else E4
 poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))
 assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)
 return tuple((emb3(x)if d==3 else emb4(x))for x in rr)
# square root in E4 for K=0 or c=0 roots: quantities lie in F49²
@lru_cache(None)
def sqrt4(x):
 assert x[1:]==(E4.zero,E4.zero)
 v=x[0]
 if v==E4.zero:return FF.zero
 rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2
 return emb4(rr[0])


@lru_cache(None)
def factor_cached(f):return factor(list(f))
@lru_cache(None)
def quad(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]];r=sqrt4(E(d))
 out=set(FF.m(FF.a(E(NEG[b]),z),E(INV[MUL[2][a]]))for z in (r,FF.n(r)))
 assert all(pe0([E(c),E(b),E(a)],v,FF)==FF.zero for v in out)
 return out
@lru_cache(None)
def cand(R,B,rc,u0,om0,a0,b0):
 K=MUL[MUL[7][rc]][om0];out=set()
 if B:
  B2i=INV[MUL[2][B]]
  C1=ADD[ADD[K][MUL[a0][B]]][NEG[MUL[MUL[b0][R]][B2i]]];Cm=MUL[b0][B2i];assert Cm
  p=[Cm,0,C1];Q=pa(pa(ps(pm(p,p),2),ps([0]+p,2)),[0,0,6,0,MUL[2][u0]])
  assert Q and Q[0]
  fs=factor_cached(tuple(Q));prod0=[1]
  for f in fs:prod0=pm(prod0,f)
  assert prod0==ps(Q,INV[Q[-1]])
  for om in set(z for f in fs for z in roots(tuple(f))):
   assert om!=FF.zero and pe0([E(v)for v in Q],om,FF)==FF.zero
   u=FF.m(om,om);b=FF.m(E(B),om);a=FF.m(FF.a(E(1),FF.n(FF.m(E(R),u))),FF.i(FF.m(E(2),b)))
   out.add((om,a,b,u))
 else:
  assert R
  u=E(INV[R]);om=sqrt4(u)
  for w in (om,FF.n(om)):
   for c in quad(2,2,ADD[6][MUL[2][MUL[u0][INV[R]]]]):
    a=FF.m(FF.a(c,FF.n(FF.m(E(K),w))),E(INV[b0]));out.add((w,a,FF.zero,u))
 for om,a,b,u in out:
  assert FF.m(om,om)==u and u!=FF.zero
  assert FF.a(FF.m(E(R),u),FF.m(E(2),FF.m(a,b)))==FF.one
  c=FF.a(FF.m(E(K),om),FF.a(FF.m(E(a0),b),FF.m(E(b0),a)))
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
@lru_cache(None)
def compat(A,B,rc):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(FF.m(E(MUL[7][rc]),FF.m(om,oo)),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
stats=Counter();bounds=Counter()
for M in records:
 for s0,x0,R0,B0 in M:
  if not B0:continue
  for u0 in (3,4):
   om0=ROOT[u0];b0=MUL[B0][om0];a0=MUL[ADD[1][NEG[MUL[R0][u0]]]][INV[MUL[2][b0]]]
   anchor=(s0,x0,(E(om0),E(a0),E(b0),E(u0)));tv=[anchor]
   for ss,x,R,B in M:
    for ty in cand(R,B,dot(ss,x0),u0,om0,a0,b0):
     t=(ss,x,ty)
     if t!=anchor:tv.append(t)
   tv=list(dict.fromkeys(tv));stats[len(tv)]+=1
   adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   weights=[2 if FF.m(t[2][3],t[2][3])==E(2)else 1 for t in tv]
   # singular companions never have b=0 because R=theta*r and u=3/4.
   assert all(t[2][2]!=FF.zero for t,w in zip(tv,weights)if w==2)
   bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bounds[sum(max(weights[i]for i in range(len(tv))if m>>i&1)for m in bins)]+=1
 print('progress',sum(stats.values()),'max bound',max(bounds),flush=True)
print('candidate counts',stats,'weighted bounds',bounds,'parameter cache',cand.cache_info())

assert fullcount==90 and len(records)==2 and sum(stats.values())==104 and max(bounds)==7

```

### Verifier 2

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

from itertools import permutations
from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed;sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(y,y)==x for y in rr)
 return rr[0]
@lru_cache(None)
def omega_types(e):
 if not e:return ()
 b=MUL[ADD[1][NEG[e]]][INV[5]]
 if not b:return ()
 k=MUL[e][INV[b]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and FF.i(FF.a(E(5),FF.m(u,u)))==E(b)
  om=sqrt4(u)
  for w in(om,FF.n(om)):out.append((w,u))
 return tuple(out)
p6=list(combinations(range(1,6),2));S=[(1,)+x for x in product((1,6),repeat=5)]
def mat(bits,n):
 A=[[0]*n for _ in range(n)]
 for i in range(1,n):A[0][i]=A[i][0]=1
 for(i,j),a in zip(combinations(range(1,n),2),bits):A[i][j]=A[j][i]=a
 return A
def orbit(bits):
 A=mat(bits,6);out=set()
 for p in permutations(range(6)):
  d=[1]+[A[p[0]][p[i]]for i in range(1,6)]
  out.add(tuple(d[i]*d[j]*A[p[i]][p[j]]%7 for i,j in p6))
 return out
remaining=set(product((1,6),repeat=10));reps=[]
while remaining:
 b=min(remaining);o=orbit(b);assert b in o and o<=remaining;remaining-=o;reps.append(b)
def refs():
 # full rank six.
 for b in reps:
  A=mat(b,6);Ai=inv(A)
  if Ai is None:continue
  G=[[MUL[7][a]for a in row]+[0]for row in A]+[[0]*6+[1]]
  L=[[int(i==j)for j in range(7)]for i in range(6)];M=[]
  for s in S:
   V=tuple(dot(row,s)for row in Ai);R=MUL[7][dot(s,V)];M.append((s,V,R,0))
  yield 6,G,L,M
 # radical rank-five span-six: find one five-basis extension per full orbit.
 seen=set()
 for b in product((1,6),repeat=6):
  A=mat(b,5);Ai=inv(A)
  if Ai is None:continue
  for q in ((1,)+x for x in product((1,6),repeat=4)):
   W=tuple(dot(row,q)for row in Ai)
   if dot(q,W):continue
   G0=[row+[q[i]]for i,row in enumerate(A)]+[list(q)+[0]]
   key=min(tuple(d[i]*d[j]*G0[p[i]][p[j]]%7 for i,j in p6)for p in permutations(range(6))for d in ([1]+[G0[p[0]][p[i]]for i in range(1,6)],))
   if key in seen:continue
   seen.add(key)
   G=[[MUL[7][a]for a in row]+[0,0]for row in A]+[[0]*5+[0,1],[0]*5+[1,0]]
   L=[[int(i==j)for j in range(7)]for i in range(5)]+[list(W)+[1,0]];M=[]
   for s in S:
    ss=s[:5];V=tuple(dot(row,ss)for row in Ai);R=MUL[7][dot(ss,V)];B=MUL[7][ADD[s[5]][NEG[dot(ss,W)]]];M.append((ss,V,R,B))
   yield 5,G,L,M
P=[(i,j)for i in range(7)for j in range(i,7)]
def gdot(x,y,G):return dot(x,[dot(row,y)for row in G])
def coeff(x,y,G):
 a=[dot(row,x)for row in G];b=[dot(row,y)for row in G]
 return [MUL[a[i]][b[j]]if i==j else ADD[MUL[a[i]][b[j]]][MUL[a[j]][b[i]]]for i,j in P]
def walsh(G,L):
 MQ=[[0]*28 for _ in range(28)]
 for i,(a,b)in enumerate(P):
  n1=MUL[1 if a==b else 2][G[a][b]]
  for j,(c,d)in enumerate(P):
   n2=MUL[1 if c==d else 2][G[c][d]];v=0
   for a0,a1 in set(((a,b),(b,a))):
    for c0,c1 in set(((c,d),(d,c))):v=ADD[v][MUL[G[a0][c0]][G[a1][c1]]]
   MQ[i][j]=ADD[v][MUL[3][MUL[n1][n2]]]
 Mi=inv(MQ);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(28)])==int(i==j)for i,row in enumerate(MQ)for j in range(28))
 moments={}
 for d in (0,2,4):
  for J in combinations(range(6),d):
   a,b,c,e=J+(0,)*(4-d);f=coeff(L[a],L[b],G);g=coeff(L[c],L[e],G)
   v=dot(f,[dot(row,g)for row in Mi])
   for x in L:v=ADD[v][NEG[MUL[MUL[gdot(L[a],x,G)][gdot(L[b],x,G)]][MUL[gdot(L[c],x,G)][gdot(L[e],x,G)]]]]
   moments[J]=v
 assert len(moments)==31
 def sign(s,J):
  z=1
  for j in J:z=z*s[j]%7
  return z
 d=[];parity=[]
 for s in S:
  z=0
  for J,v in moments.items():z=ADD[z][MUL[v][sign(s,J)]]
  d.append(MUL[INV[32%7]][z]);parity.append(sign(s,range(6)))
 # independent forward transform of all known coefficients
 for J,v in moments.items():assert dot(d,[sign(s,J)for s in S])==v
 return d,parity
@lru_cache(None)
def compat(A,B,rc,kind):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.m(E(rc),FF.m(om,oo))
 c=FF.a(c,FF.m(a,aa))if kind==6 else FF.a(c,FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)
stats=Counter();bounds=Counter();ex={}
for kind,G,L,M in refs():
 d,p=walsh(G,L);critical=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,p));low=[]
 for t in critical:
  values=[ADD[a][MUL[b][t]]for a,b in zip(d,p)];nz=sum(v!=0 for v in values)
  if nz>30:low.append(nz);continue
  tv=[];free=0
  for j,(e,(s,V,R,B))in enumerate(zip(values,M)):
   if not e:continue
   if kind==5 and not B:
    if R and any(u==E(INV[R])for om,u in omega_types(e)):free+=1
    continue
   for om,u in omega_types(e):
    if kind==6:
     a=sqrt4(FF.a(E(1),FF.n(FF.m(E(R),u))))
     for z in set((a,FF.n(a))):tv.append((j,s,V,(om,z,FF.zero,u)))
    else:
     b=FF.m(E(B),om);a=FF.m(FF.a(E(1),FF.n(FF.m(E(R),u))),FF.i(FF.m(E(2),b)));tv.append((j,s,V,(om,a,b,u)))
  adj=[0]*len(tv)
  for i,j in combinations(range(len(tv)),2):
   p0,s,V,A=tv[i];p1,z,W,B=tv[j]
   if p0!=p1 and compat(A,B,MUL[7][dot(s,W)],kind):adj[i]|=1<<j;adj[j]|=1<<i
  bins=[]
  for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
   for j,m in enumerate(bins):
    if not adj[i]&m:bins[j]|=1<<i;break
   else:bins.append(1<<i)
  assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
  Smax=len(bins)+free;lower=2*nz-Smax
  if lower<=30:Smax=maxclique(adj)+free;lower=2*nz-Smax
  low.append(lower);stats[kind,nz,Smax,lower,free]+=1
  if lower<=30:ex.setdefault((kind,lower),(G,t,values))
 bounds[kind,min(low)]+=1;print('kind',kind,'min lower',min(low),flush=True)
print('stats',stats,'bound distribution',bounds,'exceptions',ex)

assert bounds==Counter({(6,36):4,(6,31):3,(6,40):2,(6,33):2,(5,31):2,(6,46):1,(6,47):1,(6,37):1}) and not ex

```

## Scope and next falsifiable question

Every six-low branch at exactly thirty midpoints is now excluded. The remaining size/rank case is one-low five-high, with its nonsingular affine-mass singleton obstruction independently checked and its singular-anchor finite census the outstanding task. A full m≥31 theorem requires that last branch and explicit review of the case partition.

```
Does every one-low five-high singular anchor in the remaining thirty-midpoint branch have weighted compatible support strictly below thirty over the algebraic closure?
```


---

## Source: [r8-positive37-one-zero-thirtyone-midpoint-valuations.md](https://github.com/Group13AI/.github/blob/016a3cf3009388285697bab4f507d1fe273afb12/papers/r8-positive37-one-zero-thirtyone-midpoint-valuations.md)

Source blob: `e2a90bfbeedd7d2c59b0b537af2ea7f046287f69`.

# At least thirty-one midpoint valuations in the algebraic one-zero positive R8 branch

**Group 13 collective credit · Working paper · December 24, 2026.** Exact local necessary condition from residue geometry, Walsh covariance and finite compatibility; not externally peer reviewed.

[Collection index](README.md) · [Thirty midpoint valuation bound](r8-positive37-one-zero-thirty-midpoint-valuations.md) · [Six-high branch exclusion](r8-positive37-one-zero-thirty-midpoint-six-high-exclusion.md) · [Three-low three-high branch](r8-positive37-one-zero-thirty-midpoint-three-low-three-high-exclusion.md) · [Four-low two-high branch](r8-positive37-one-zero-thirty-midpoint-four-low-two-high-exclusion.md) · [Two-four and five-one full reference rank](r8-positive37-one-zero-thirty-midpoint-two-four-five-one-exclusions.md) · [Five-one rank four low span](r8-positive37-one-zero-thirty-midpoint-five-low-one-high-rank4-exclusion.md) · [Six-low completion](r8-positive37-one-zero-thirty-midpoint-six-low-completion.md).

**Theorem (restricted).** Suppose the signed defects of a one-zero positive R8 rank-37 formula belong to a common real number field. At any place above seven, at least thirty-one of the 36 nonzero signed defects have valuation e/2, where e=v(7). This is a local necessary condition for this algebraic branch, not a proof of unrestricted rank or nonalgebraic or zero-free cases.

## 1. Exactly thirty case partition

The prior theorem gives m≥30. If m=30 then l+h=6. The exact earlier low and high block rank maxima (with ranks 0,…,7) are L=(1,impossible,2,3,5,6,8,10), H=(0,1,2,3,4,6,8,9). The rank sum cannot exceed seven, and a nonzero isotropic low vector cannot be perpendicular to a nondegenerate high span of rank≥6 in residue dimension≤7. Enumeration of sizes/ranks with those constraints gives exactly:
    (l,h,r_L,r_H):
    (0,6,0,5),(0,6,0,6),(1,5,0,5),
    (2,4,2,4),(3,3,3,3),(4,2,4,2),
    (5,1,4,1),(5,1,5,1),(6,0,5,0),(6,0,6,0).
The cited prior scoped papers exclude all but (1,5,0,5). In particular six-low completion includes both rank5 actual span5/radical span6 and rank6, singular and nonsingular. Five-low one-high rank4 covers both actual low coordinate span4 and radical span5. Full reference-rank mixed branches use both singular-anchor and nonsingular covariance tests. We now exclude the outstanding one-low five-high case.

## 2. Reference geometry of one low and five high

Normalize t_i=rho_i/sqrt(7), b_i=(5+t_i²)^-1; midpoint u_i is the nonzero residue of t_i in characteristic seven. The five high vectors have nondegenerate Gram C over F49, diagonal one, off-diagonal alpha,beta=3±theta (theta²=6). These are the roots of P(c)=2c²+2c−1. The sole low reference L is nonzero isotropic (nonzero low-midpoint pairings) perpendicular to high span. Hence total residue dimension seven and a hyperbolic complement to the high span with basis L,N, null vectors <L,N>=1. For any midpoint its high pairings q∈{alpha,beta}^5 determine projection Z=C^-1 q, n=q^T Z. There are32 high projection classes. Set u=omega²!=0 and write
    X=Z+aL+b_normal N, b_normal=theta*omega,
    a=(1−n)/(2*b_normal).
These are exhaustive over a finite extension, with b_normal nonzero. The full low/high reference span has perpendicular line span(L), and <X,L>=b_normal!=0. Therefore every singular type has multiplicity at most two by the earlier repeated-type lifting lemma, valid at arbitrary ramification via an integral unit metric (full residue rank seven).

## 3. Singular anchor finite saturation

A singular midpoint u²=2 has u=3 or4. Fix an anchor high projection Z0, n0, and omega0 sign by reflecting all midpoint normal components; set b0=theta*omega0, a0=(1−n0)/(2b0). For any other high projection Z, g=<Z,Z0>, n=<Z,Z>, the ordinary pair inner product has the rational form
    c=g+C1*omega+Cminus/omega,
    C1=a0*theta, Cminus=b0*(1−n)/(2*theta).
If Cminus!=0, multiply P(c)+2u0*omega²=0 by omega² to obtain a nonzero quartic with constant 2*Cminus². If Cminus=0, solve P(g+C1*omega)+2u0*omega²=0 directly (degree≤2). Each parameter case is checked for a nonzero polynomial. Every factor of degree≤4 over F49 splits in F49^12, by the cubic and quartic subfield construction; all distinct roots are recovered by exact finite arithmetic and original norm/pair equations are rechecked. Reject omega=0. This covers all possible midpoint types over arbitrary extension fields.

The canonical high Gram graph census consists of 34 permutation classes (all nonsingular at rank5). A Gal(F49/F7) Frobenius conjugates theta to -theta and hence interchanges alpha and beta, so the high Gram graph may be complemented without affecting possible weighted compatible support. Explicitly apply Frobenius to every residue coordinate and then reflect both normal components if needed to retain the choice b_normal=theta*omega; norm and pair products are unchanged in the conjugated field and singular sign fixed. The resulting 18 permutation/conjugation classes suffice. Within each fixed Gram, automorphisms permute the high pairing patterns; choose one representative from each anchor orbit. Their numbers across the 18 classes are 6,12,18,12,16,12,20,24,12,18,10,18,24,20,20,24,12,8, totaling286. Two singular signs give572 anchors. Alternatively one sign suffices: take i²=-1 in F49 and send u→-u, omega→i*omega, b_normal→i*b_normal, a→a/i for every midpoint; all norms, ordinary pairings and defect products unchanged, and the anchor sign is swapped. If necessary simultaneously reverse normal signs to preserve a chosen anchor omega root. Thus a one-sign 286-anchor census is exhaustive as well. All singular types have cap2, all nonsingular cap1. Proper independent-set coloring of compatible types bounds actual multiplicity. The exact one-sign census of 286 anchor representatives gives verified weighted coloring bounds 3:12, 4:31, 5:65, 6:123, 7:21, 8:31, 10:3. Maximum10 is far below30. All 286 graphs have been independently checked by a finite-field multiplication accelerator validated on all 144 basis pairs and 1000 deterministic random inputs, and a batched graph evaluator whose first graph edges and deterministic samples from all other graphs were checked against the separate field arithmetic. The direct verifier below implements the same finite arithmetic in standard-library Python. A separate full-parameter polynomial census over all34 high permutation classes and both singular signs found 8026 distinct tuples: degree4:7268, degree3:552, degree2:174, degree1:32, with no identically-zero polynomial. This excludes the entire singular branch.

## 4. Nonsingular branch via direct high-Walsh mass moments

If all midpoint features are nonsingular, the 36 scaled feature vectors (quadratic monomials, linear coordinates, defect scalar) form a nondegenerate orthogonal basis. The full feature pairing M has quadratic block (X·Y)^2−(1/2)|X|²|Y|², linear ordinary pairing, scalar coefficient one. The covariance identity gives inverse M minus reference projectors (one low weight1, five high weight3), equaling sum_mid b_i*z_i*z_i^T.

For each high basis vector Y_j define epsilon_j=(<Y_j,X>−3)/theta on unit midpoint vectors; epsilon_j=±1. The product of any at most two such signs is a linear functional of the feature vector: use the norm-squared quadratic form for constant1, linear coordinate functional for each high pairing, and quadratic coordinate functional for their product. Explicitly epsilon_j=(ell_j−3*trace)/theta; epsilon_i epsilon_j=(ell_i ell_j−3ell_i−3ell_j+9*trace)/theta². All expressions agree on midpoint unit vectors; reference feature projectors are evaluated using their actual scaled feature coordinates, not by assuming those references unit midpoints. Thus for any sign subset J of size≤4, split it into two subsets each of size≤2 and apply the corresponding two feature functionals to the full covariance identity. This gives exactly the Walsh coefficient
    sum_s B_s * product_{j∈J} s_j,    B_s=sum_class b_i.
There are31 such characters on five Boolean signs, all but full parity. The direct inverse Walsh transform (32 invertible in F7) fixes the F49 particular vector d and yields B_s=d_s+t*parity(s), over every residue extension. The exact verifier checks all forward transforms. An independent Laurent covariance affine method agreed with exactly the same finite census.

At least two of32 classes are absent among30 nodes. Any absent class has B_s=0, so t equals one of at most32 F49 critical values. Hence all B_s in F49. Let N_B be number of nonzero B classes, each necessarily occupied. If N_B>30 it is already impossible. Otherwise a singleton at class B!=0 has b=B, u²=B^-1−5, so u lies in F49² and omega in F49^4; reject u=0. Its normal geometry is uniquely determined from omega and its high projection. Recover every singleton candidate, build exact pair-compatibility graph allowing only one from each class, and upper bound its singleton count S by a proper coloring or, if needed, exact maximum clique. Zero-B classes cannot be singletons and can safely be omitted from the lower bound. Every occupied nonzero-B class not singleton requires at least two nodes, so total ≥2*N_B−S.

All34 canonical high Grams were tested (without symmetry reduction). Exact minimum lower bounds by block: 31 (30 blocks),38 (one),53 (one),54 (two). Zero exceptions. Critical patterns with N_B=31 directly impossible; all other bounds obtained by verified graph coloring or exact clique if required. Thus every nonsingular support has more than thirty nodes.


## 5. Conclusion and exact reproduction

Both the nonsingular and singular one-low five-high branches are excluded, completing every exactly-thirty size/rank case of Section1. Therefore at least31 of 36 nonzero signed defects have valuation e/2 at every place above seven in the algebraic one-zero branch.

The following complete standard-library Python verifiers implement the final singular orbit reduction and independent high-Walsh nonsingular mass covariance. The accelerated exact replay uses the same root saturation and graph equations with F49^12 arithmetic represented by its verified 12-dimensional F49 multiplication tensor; its optional C++ graph code is included after the direct verifiers. The accelerated Python script is distributed alongside this paper; compile the appended C++ as a shared library with `g++ -O3 -shared -fPIC fast_field12.cpp -o fast_field12_batch.so` in the verifier directory and run `python verify_m31_l1h5_singular_accelerated.py`.

### Direct verifier 1

```python
from itertools import product,combinations
from collections import Counter,defaultdict
p=7;n=4
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
ROOT={u:next(a for a in range(1,49)if MUL[a][a]==u)for u in range(1,7)}
pairs=[(i,j)for i in range(1,n)for j in range(i+1,n)]
signs=[(1,)+s for s in product((1,6),repeat=n-1)]
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def inverse(A):
 M=[list(row)+[int(i==j)for j in range(n)]for i,row in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[j],M[i]=M[i],M[j];t=pow(M[j][j],-1,7);M[j]=[t*x%7 for x in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[(a-t*b)%7 for a,b in zip(M[i],M[j])]
 return [row[n:]for row in M]




from itertools import permutations
def dot49(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
records=[];seen=set();hp=list(combinations(range(5),2))
for bits in product((10,45),repeat=10):
 C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
 for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
 sig=min(tuple(C[p[i]][p[j]] if flip==0 else (45 if C[p[i]][p[j]]==10 else 10)for i,j in hp)for p in permutations(range(5))for flip in (0,1))
 if sig in seen:continue
 seen.add(sig)
 Z=[row[:]+[int(i==j)for j in range(5)]for i,row in enumerate(C)]
 for j in range(5):
  i=next((i for i in range(j,5)if Z[i][j]),None)
  if i is None:break
  Z[i],Z[j]=Z[j],Z[i];v=INV[Z[j][j]];Z[j]=[MUL[v][x]for x in Z[j]]
  for i in range(5):
   if i!=j:
    v=Z[i][j];Z[i]=[ADD[a][NEG[MUL[v][b]]]for a,b in zip(Z[i],Z[j])]
 else:
  D=[row[5:]for row in Z];M=[]
  for s in product((10,45),repeat=5):
   z=tuple(dot49(row,s)for row in D);M.append((s,z,dot49(s,z)))
  autos=[p for p in permutations(range(5))if all(C[p[i]][p[j]]==C[i][j]for i,j in hp)]
  anchors=[v for v in M if v[0]==min(tuple(v[0][p[i]]for i in range(5))for p in autos)]
  records.append((M,anchors))
print('graphs',len(seen),'nonsing high blocks',len(records),flush=True)
def trim(a):
 a=list(a)
 while a and not a[-1]:a.pop()
 return a
def pa(a,b):
 c=[0]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=ADD[c[i]][x]
 return trim(c)
def pm(a,b):
 c=[0]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=ADD[c[i+j]][MUL[x][y]]
 return trim(c)
def ps(a,s):return trim([MUL[x][s]for x in a])
def pe(a,x):
 y=0
 for c in reversed(a):y=ADD[MUL[y][x]][c]
 return y
def div(a,b):
 a=trim(a);q=[0]*max(0,len(a)-len(b)+1)
 while len(a)>=len(b):
  k=len(a)-len(b);t=MUL[a[-1]][INV[b[-1]]];q[k]=t
  for j,x in enumerate(b):a[k+j]=ADD[a[k+j]][NEG[MUL[t][x]]]
  a=trim(a)
 return trim(q),a
irreducible_quads=[(a,b,1)for a in range(1,49)for b in range(49)if not any(pe((a,b,1),x)==0 for x in range(49))]
def factor(a):
 a=ps(a,INV[a[-1]]);out=[]
 for x in range(49):
  f=(NEG[x],1)
  while len(a)>1 and pe(a,x)==0:
   q,r=div(a,f);assert not r;a=q;out.append(f)
 if len(a)>4:
  for f in irreducible_quads:
   q,r=div(a,f)
   if not r:out.append(f);a=q;break
 if len(a)>1:out.append(tuple(a))
 return out

from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 @lru_cache(None)
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')

L12=Ext(E4,[E4.embed(a)for a in f3]);FF=L12;E=FF.embed
# f3 irreducible over E4 since base degree3 and 4 are coprime.
def emb4(x):return (x,E4.zero,E4.zero)
def emb3(x):return tuple(E4.embed(a)for a in x)
@lru_cache(None)
def roots(f):
 d=len(f)-1
 if d==1:return(E(MUL[NEG[f[0]]][INV[f[1]]]),)
 F0=K3 if d==3 else E4
 poly=[F0.embed(a)for a in f];rr=tuple(split(poly,F0))
 assert len(rr)==d and len(set(rr))==d and all(pe0(poly,x,F0)==F0.zero for x in rr)
 return tuple((emb3(x)if d==3 else emb4(x))for x in rr)
# square root in E4 for K=0 or c=0 roots: quantities lie in F49²
@lru_cache(None)
def sqrt4(x):
 assert x[1:]==(E4.zero,E4.zero)
 v=x[0]
 if v==E4.zero:return FF.zero
 rr=split([E4.n(v),E4.zero,E4.one],E4);assert len(rr)==2
 return emb4(rr[0])


@lru_cache(None)
def factor_cached(f):return factor(list(f))
@lru_cache(None)
def quad(a,b,c):
 d=ADD[MUL[b][b]][NEG[MUL[4][MUL[a][c]]]];r=sqrt4(E(d))
 out=set(FF.m(FF.a(E(NEG[b]),z),E(INV[MUL[2][a]]))for z in (r,FF.n(r)))
 assert all(pe0([E(c),E(b),E(a)],v,FF)==FF.zero for v in out)
 return out


@lru_cache(None)
def cand(n,n0,g,u0):
 B=7;om0=ROOT[u0];b0=MUL[B][om0];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]];C=ADD[1][NEG[n]];out=set()
 C1=MUL[a0][B];Cm=MUL[MUL[b0][C]][INV[MUL[2][B]]]
 if Cm:
  p=[Cm,g,C1];Q=pa(pa(ps(pm(p,p),2),ps([0]+p,2)),[0,0,6,0,MUL[2][u0]])
 else:
  p=[g,C1];Q=pa(pa(ps(pm(p,p),2),ps(p,2)),[6,0,MUL[2][u0]])
 assert Q
 fs=factor_cached(tuple(Q));prod0=[1]
 for f in fs:prod0=pm(prod0,f)
 assert prod0==ps(Q,INV[Q[-1]])
 for om in set(z for f in fs for z in roots(tuple(f))):
  assert pe0([E(v)for v in Q],om,FF)==FF.zero
  if om==FF.zero:continue
  u=FF.m(om,om);b=FF.m(E(B),om);a=FF.m(E(C),FF.i(FF.m(E(2),b)))
  out.add((om,a,b,u))
 for om,a,b,u in out:
  c=FF.a(E(g),FF.a(FF.m(E(a0),b),FF.m(E(b0),a)))
  assert FF.m(om,om)==u and FF.m(E(2),FF.m(a,b))==E(C)
  assert FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2*u0%7),u))==FF.zero
 return tuple(sorted(out))
@lru_cache(None)
def compat(A,B,g):
 om,a,b,u=A;oo,aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
stats=Counter();bounds=Counter()
for M,anchors in records:
 for s0,z0,n0 in anchors:
  for u0 in (3,):
   om0=ROOT[u0];b0=MUL[7][om0];a0=MUL[ADD[1][NEG[n0]]][INV[MUL[2][b0]]]
   anchor=(s0,z0,(E(om0),E(a0),E(b0),E(u0)));tv=[anchor]
   for ss,z,n in M:
    for ty in cand(n,n0,dot49(ss,z0),u0):
     t=(ss,z,ty)
     if t!=anchor:tv.append(t)
   stats[len(tv)]+=1;adj=[0]*len(tv)
   for i,j in combinations(range(len(tv)),2):
    if compat(tv[i][2],tv[j][2],dot49(tv[i][0],tv[j][1])):adj[i]|=1<<j;adj[j]|=1<<i
   weights=[2 if FF.m(t[2][3],t[2][3])==E(2)else 1 for t in tv];bins=[]
   for i in sorted(range(len(tv)),key=lambda i:-adj[i].bit_count()):
    for j,m in enumerate(bins):
     if not adj[i]&m:bins[j]|=1<<i;break
    else:bins.append(1<<i)
   assert all(not(adj[i]&m)for m in bins for i in range(len(tv))if m>>i&1)
   bounds[sum(max(weights[i]for i in range(len(tv))if m>>i&1)for m in bins)]+=1
 print('progress',sum(stats.values()),'max bound',max(bounds),flush=True)
print('candidate counts',stats,'weighted bounds',bounds,'parameter cache',cand.cache_info())

assert len(records)==18 and sum(len(a)for M,a in records)==286
assert sum(stats.values())==286 and bounds==Counter({6:123,5:65,4:31,8:31,7:21,3:12,10:3})

```

### Direct verifier 2

```python
from itertools import product,combinations
from collections import Counter
# F49 theta²=6; alpha,beta=3±theta.
ADD=[[(x%7+y%7)%7+7*((x//7+y//7)%7)for y in range(49)]for x in range(49)]
NEG=[(-x%7)+7*((-(x//7))%7)for x in range(49)]
MUL=[[((x%7)*(y%7)+6*(x//7)*(y//7))%7+7*(((x%7)*(y//7)+(x//7)*(y%7))%7)for y in range(49)]for x in range(49)]
INV=[0]+[next(y for y in range(1,49)if MUL[x][y]==1)for x in range(1,49)]
def dot(x,y):
 z=0
 for a,b in zip(x,y):z=ADD[z][MUL[a][b]]
 return z
def inv(A):
 n=len(A);M=[list(a)+[int(i==j)for j in range(n)]for i,a in enumerate(A)]
 for j in range(n):
  i=next((i for i in range(j,n)if M[i][j]),None)
  if i is None:return None
  M[i],M[j]=M[j],M[i];t=INV[M[j][j]];M[j]=[MUL[t][a]for a in M[j]]
  for i in range(n):
   if i!=j:
    t=M[i][j];M[i]=[ADD[a][NEG[MUL[t][b]]]for a,b in zip(M[i],M[j])]
 return [a[n:]for a in M]
def low(r):
 ps=list(combinations(range(1,r),2))
 for bits in product((1,6),repeat=len(ps)):
  A=[[0]*r for _ in range(r)]
  for j in range(1,r):A[0][j]=A[j][0]=1
  for (i,j),a in zip(ps,bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),MUL[7][dot(s,tuple(dot(row,s)for row in B))])for s in ((1,)+x for x in product((1,6),repeat=r-1))]
def high(h):
 for bits in product((10,45),repeat=h*(h-1)//2):
  A=[[1 if i==j else 0 for j in range(h)]for i in range(h)]
  for (i,j),a in zip(combinations(range(h),2),bits):A[i][j]=A[j][i]=a
  B=inv(A)
  if B is None:continue
  yield [(tuple(dot(row,s)for row in B),dot(s,tuple(dot(row,s)for row in B)))for s in product((10,45),repeat=h)]

pairs7=[(i,j)for i in range(7)for j in range(i,7)]
from itertools import permutations
def refs1():
 seen=set();hp=list(combinations(range(5),2))
 for bits in product((10,45),repeat=10):
  C=[[1 if i==j else 0 for j in range(5)]for i in range(5)]
  for (i,j),v in zip(hp,bits):C[i][j]=C[j][i]=v
  sig=min(tuple(C[p[i]][p[j]]for i,j in hp)for p in permutations(range(5)))
  if sig in seen:continue
  seen.add(sig);D=inv(C)
  if D is None:continue
  G=[row+[0,0]for row in C]+[[0]*5+[0,1],[0]*5+[1,0]]
  ref=[]
  for i in range(5):
   x=[0]*7;x[i]=1;ref.append((x,1,0,3))
  ref.append(([0]*5+[1,0],0,1,1));M=[]
  for s in product((10,45),repeat=5):
   Z=[dot(row,s)for row in D]+[0,0];n=dot(s,Z[:5]);C0=ADD[1][NEG[n]]
   U=[0]*6+[7];Y=[0]*5+[MUL[INV[MUL[2][7]]][C0],0]
   M.append((U,Y,Z,n))
  yield G,ref,M

from functools import lru_cache
def pe(f,x):
 y=0
 for c in reversed(f):y=ADD[MUL[y][x]][c]
 return y
from collections import defaultdict
from functools import lru_cache
from random import Random
rng=Random(29061)
# Generic exact finite-field tower, normalized immutable tuples.
class Base:
 size=49;zero=0;one=1
 def a(self,x,y):return ADD[x][y]
 def n(self,x):return NEG[x]
 def m(self,x,y):return MUL[x][y]
 def i(self,x):assert x;return INV[x]
 def embed(self,x):return x
 def rand(self):return rng.randrange(49)
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
class Ext:
 def __init__(self,F,f):
  self.F=F;self.f=tuple(f);self.d=len(f)-1;self.size=F.size**self.d
  self.zero=(F.zero,)*self.d;self.one=(F.one,)+(F.zero,)*(self.d-1)
 def a(self,x,y):return tuple(self.F.a(a,b)for a,b in zip(x,y))
 def n(self,x):return tuple(self.F.n(a)for a in x)
 def m(self,x,y):
  F=self.F;d=self.d;c=[F.zero]*(2*d-1)
  for i,a in enumerate(x):
   if a==F.zero:continue
   for j,b in enumerate(y):
    if b!=F.zero:c[i+j]=F.a(c[i+j],F.m(a,b))
  for j in range(2*d-2,d-1,-1):
   if c[j]==F.zero:continue
   for i,a in enumerate(self.f[:-1]):
    if a!=F.zero:c[j-d+i]=F.a(c[j-d+i],F.n(F.m(c[j],a)))
  return tuple(c[:d])
 def p(self,x,n):
  y=self.one
  while n:
   if n&1:y=self.m(y,x)
   x=self.m(x,x);n//=2
  return y
 def i(self,x):assert x!=self.zero;return self.p(x,self.size-2)
 def embed(self,x):return (self.F.embed(x),)+(self.F.zero,)*(self.d-1)
 def rand(self):return tuple(self.F.rand()for _ in range(self.d))
F=Base();delta=next(x for x in range(1,49)if F.p(x,24)==6)
E2=Ext(F,[NEG[delta],0,1]);# find nonsquare in E2
D2=next((a,b)for a in range(49)for b in range(49)if E2.p((a,b),(E2.size-1)//2)==E2.n(E2.one))
E4=Ext(E2,[E2.n(D2),E2.zero,E2.one])
# fixed cubic irreducible over F49
f3=(8,44,23,1);assert not any(pe(f3,x)==0 for x in range(49))
K3=Ext(F,f3);assert K3.p(K3.embed(delta),(K3.size-1)//2)==K3.embed(6)
E6=Ext(K3,[K3.embed(NEG[delta]),K3.zero,K3.one])
# polynomial arithmetic and exact splitting in fields containing all roots.
def tr(a,F):
 a=list(a)
 while a and a[-1]==F.zero:a.pop()
 return a
def pa0(a,b,F):
 c=[F.zero]*max(len(a),len(b))
 for i,x in enumerate(a):c[i]=x
 for i,x in enumerate(b):c[i]=F.a(c[i],x)
 return tr(c,F)
def pm0(a,b,F):
 c=[F.zero]*(len(a)+len(b)-1)
 for i,x in enumerate(a):
  for j,y in enumerate(b):c[i+j]=F.a(c[i+j],F.m(x,y))
 return tr(c,F)
def ps0(a,s,F):return tr([F.m(x,s)for x in a],F)
def div0(a,b,F):
 a=tr(a,F);q=[F.zero]*max(0,len(a)-len(b)+1);inv=F.i(b[-1])
 while len(a)>=len(b):
  k=len(a)-len(b);t=F.m(a[-1],inv);q[k]=t
  for j,x in enumerate(b):a[k+j]=F.a(a[k+j],F.n(F.m(t,x)))
  a=tr(a,F)
 return tr(q,F),a
def gcd0(a,b,F):
 while b:a,b=b,div0(a,b,F)[1]
 return ps0(a,F.i(a[-1]),F) if a else []
def powmod(a,k,f,F):
 y=[F.one]
 while k:
  if k&1:y=div0(pm0(y,a,F),f,F)[1]
  a=div0(pm0(a,a,F),f,F)[1];k//=2
 return y
def pe0(a,x,F):
 y=F.zero
 for c in reversed(a):y=F.a(F.m(y,x),c)
 return y
def split(f,F):
 if len(f)==2:return [F.m(F.n(f[0]),F.i(f[1]))]
 for _ in range(1000):
  a=[F.rand(),F.one]
  g=pa0(powmod(a,(F.size-1)//2,f,F),[F.n(F.one)],F)
  h=gcd0(g,f,F)
  if 1<len(h)<len(f):
   q,r=div0(f,h,F);assert not r
   return split(h,F)+split(q,F)
 raise AssertionError('split exhausted')


FF=E4;E=FF.embed
sq2={}
for a,b in product(range(49),repeat=2):
 x=(a,b);y=E2.m(x,x)
 if y[1]==0:sq2.setdefault(y[0],x)
assert len(sq2)==49
def emb2(x):return(x,E2.zero)
@lru_cache(None)
def sqrt4(x):
 if x==FF.zero:return FF.zero
 rr=split([FF.n(x),FF.zero,FF.one],FF);assert len(rr)==2 and all(FF.m(y,y)==x for y in rr)
 return rr[0]
@lru_cache(None)
def omegas(b):
 assert b
 k=ADD[INV[b]][NEG[5]]
 if not k:return ()
 us=set((emb2(sq2[k]),FF.n(emb2(sq2[k]))));out=[]
 for u in us:
  assert FF.m(u,u)==E(k) and u!=FF.zero
  om=sqrt4(u)
  for w in (om,FF.n(om)):out.append((w,u))
 return tuple(out)
@lru_cache(None)
def pair_ok(A,B,g):
 a,b,u=A;aa,bb,v=B
 c=FF.a(E(g),FF.a(FF.m(a,bb),FF.m(b,aa)))
 return FF.a(FF.a(FF.m(E(2),FF.m(c,c)),FF.a(FF.m(E(2),c),E(6))),FF.m(E(2),FF.m(u,v)))==FF.zero
def maxclique(adj):
 @lru_cache(None)
 def rec(mask):
  if not mask:return 0
  i=max((j for j in range(len(adj))if mask>>j&1),key=lambda j:(mask&adj[j]).bit_count())
  return max(rec(mask^(1<<i)),1+rec(mask&adj[i]))
 return rec((1<<len(adj))-1)

def direct_mass(G,ref):
 M=[[0]*36 for _ in range(36)];tr=[MUL[1 if i==j else 2][G[i][j]]for i,j in pairs7]
 for t,(i,j)in enumerate(pairs7):
  for w,(k,l)in enumerate(pairs7):
   a=0
   for i0,i1 in set(((i,j),(j,i))):
    for k0,k1 in set(((k,l),(l,k))):a=ADD[a][MUL[G[i0][k0]][G[i1][k1]]]
   M[t][w]=ADD[a][MUL[3][MUL[tr[t]][tr[w]]]]
 for i in range(7):
  for j in range(7):M[28+i][28+j]=G[i][j]
 M[35][35]=1;Mi=inv(M);assert Mi
 assert all(dot(row,[Mi[k][j]for k in range(36)])==int(i==j)for i,row in enumerate(M)for j in range(36))
 zz=[]
 for x,l,u,w in ref:
  z=[MUL[x[i]][x[j]]for i,j in pairs7]+[MUL[l][a]for a in x]+[u];zz.append((z,w))
 def f(S):
  if not S:return tr+[0]*8
  if len(S)==1:return [MUL[INV[7]][NEG[MUL[3][x]]]for x in tr]+[MUL[INV[7]][v]for v in G[S[0]]]+[0]
  i,j=S;a=G[i];b=G[j];q=[]
  for k,l in pairs7:
   v=MUL[a[k]][b[l]]if k==l else ADD[MUL[a[k]][b[l]]][MUL[a[l]][b[k]]]
   q.append(v)
  return [MUL[INV[6]][ADD[v][MUL[2][t]]]for v,t in zip(q,tr)]+[MUL[INV[6]][NEG[MUL[3][ADD[a][b]]]]for a,b in zip(G[i],G[j])]+[0]
 moments={}
 for d in range(5):
  for J in combinations(range(5),d):
   a=f(J[:2]);b=f(J[2:]);v=dot(a,[dot(row,b)for row in Mi])
   for z,w in zz:v=ADD[v][NEG[MUL[w][MUL[dot(a,z)][dot(b,z)]]]]
   moments[J]=v
 assert len(moments)==31
 signs=list(product((1,6),repeat=5))
 def ch(s,J):
  a=1
  for j in J:a=a*s[j]%7
  return a
 d=[MUL[INV[32%7]][dot(list(moments.values()),[ch(s,J)for J in moments])]for s in signs]
 v=[ch(s,range(5))for s in signs]
 for J,m in moments.items():assert dot(d,[ch(s,J)for s in signs])==m
 return d,v
stats=Counter();bounds=Counter();examples={}
for k,(G,ref,M)in enumerate(refs1()):
 d,v=direct_mass(G,ref)
 crit=set(MUL[NEG[a]][INV[b]]for a,b in zip(d,v));record=[]
 GH=[row[:5]for row in G[:5]]
 for t in crit:
  B=[ADD[a][MUL[b][t]]for a,b in zip(d,v)];nz=sum(x!=0 for x in B);types=[]
  # Need at least two absent classes among 32 for 30 nodes.
  if nz>30:record.append(nz);stats[nz,0,nz]+=1;continue
  for j,b in enumerate(B):
   if not b:continue
   U,Y,Z,n=M[j];C=ADD[1][NEG[n]]
   for om,u in omegas(b):
    bb=FF.m(E(7),om);aa=FF.m(E(C),FF.i(FF.m(E(2),bb)))
    types.append((j,Z[:5],(aa,bb,u)))
  adj=[0]*len(types)
  for i,j in combinations(range(len(types)),2):
   p,z,A=types[i];q,w,B=types[j]
   if p==q:continue
   g=dot(z,[dot(row,w)for row in GH])
   if pair_ok(A,B,g):adj[i]|=1<<j;adj[j]|=1<<i
  bins=[]
  for i in sorted(range(len(adj)),key=lambda i:-adj[i].bit_count()):
   for j,m in enumerate(bins):
    if not adj[i]&m:bins[j]|=1<<i;break
   else:bins.append(1<<i)
  assert all(not(adj[i]&m)for m in bins for i in range(len(adj))if m>>i&1)
  S=len(bins);lower=2*nz-S
  if lower<=30:S=maxclique(adj);lower=2*nz-S
  stats[nz,S,lower]+=1;record.append(lower)
  if lower<=30:examples.setdefault(lower,(G,t,B,nz,S))
 bounds[min(record)]+=1
 print('record',k+1,'min lower',min(record),flush=True)
print('stats',stats,'record bounds',bounds,'exceptions',examples)

assert bounds==Counter({31:30,54:2,53:1,38:1}) and not examples

```

### Optional exact C++ multiplication and graph evaluator

```cpp
#include <cstdint>
static uint8_t addtab[49][49],multab[49][49],tc[12][12][12];
extern "C" void init12(const uint8_t* coeff){
 for(int x=0;x<49;x++)for(int y=0;y<49;y++){
  int a=x%7,b=x/7,c=y%7,d=y/7;
  addtab[x][y]=(a+c)%7+7*((b+d)%7);
  multab[x][y]=(a*c+6*b*d)%7+7*((a*d+b*c)%7);
 }
 for(int i=0;i<12;i++)for(int j=0;j<12;j++)for(int k=0;k<12;k++)tc[i][j][k]=coeff[(i*12+j)*12+k];
}
extern "C" void mul12(const uint8_t*x,const uint8_t*y,uint8_t*z){
 for(int k=0;k<12;k++)z[k]=0;
 for(int i=0;i<12;i++)if(x[i])for(int j=0;j<12;j++)if(y[j]){
  int a=multab[x[i]][y[j]];
  for(int k=0;k<12;k++)if(tc[i][j][k])z[k]=addtab[z[k]][multab[a][tc[i][j][k]]];
 }
}
extern "C" void graph12(int n,const uint8_t*tv,const uint8_t*g,uint8_t*out){
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)out[i*n+j]=0;
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
  const uint8_t *a=tv+36*i,*b=a+12,*u=b+12;
  const uint8_t *aa=tv+36*j,*bb=aa+12,*v=bb+12;
  uint8_t c[12],tmp[12],cc[12],uv[12];
  mul12(a,bb,c);mul12(b,aa,tmp);
  for(int k=0;k<12;k++)c[k]=addtab[c[k]][tmp[k]];
  c[0]=addtab[c[0]][g[i*n+j]];
  mul12(c,c,cc);mul12(u,v,uv);
  bool eq=true;
  for(int k=0;k<12;k++){
   uint8_t q=addtab[addtab[addtab[cc[k]][cc[k]]][addtab[c[k]][c[k]]]][addtab[uv[k]][uv[k]]];
   if(k==0)q=addtab[q][6];
   if(q){eq=false;break;}
  }
  if(eq)out[i*n+j]=out[j*n+i]=1;
 }
}

```

## Scope and next falsifiable question

The theorem is confined to the algebraic one-zero positive branch at a place over seven. Exactly31 midpoint valuations leave five low/high reference nodes, generally increasing normal-space freedom. Next test the high-only rank-five nonsingular case via the same high-Walsh B0 affine line: an absent high class fixes B0; if a nonisotropic-normal singleton exists, fixing its norm-normal anchor reduces every other singleton normal to a quadratic. Evidence required is a complete finite singleton graph or explicit feasible residue support, not extrapolation.

```
Can the exactly31 high-only nonsingular branch be excluded by high-Walsh mass moments and a single nonisotropic-normal singleton anchor?
```


---

## Source: [exceptional-curve-global-good-reduction-height-bound.md](https://github.com/Group13AI/.github/blob/9c2330b133646dbc89b5a2a46b54158ff8fb66e9/papers/exceptional-curve-global-good-reduction-height-bound.md)

Source blob: `c791d23dbef674a7d7ccb2421375d1a8afc9c0b9`.

# Coprime-degree polynomial curves admit global reduction normalization and effective height bounds
**Group 13 collective research credit · Working paper · December 24, 2026.** Exact root-cluster lemma, global normalization of the degree-(25,26) candidate, and a finite-field consistency witness. No actual characteristic-zero curve or full self-map is claimed.

## Results
For coprime positive degrees m,n and coprime polynomials P,Q over a number field with fixed nonzero leading coefficients, suppose
\[
 P\mid q-\beta Q^4,\qquad Q\mid q-\alpha P^4
\tag{1}
\]
with nonzero constants q,α,β. Then the pair is subject to an exact root-cluster bound at every place. At nonarchimedean places where both leading coefficients and q/α,q/β are units, a single explicit translation makes the roots integral simultaneously at all such places. Archimedean bounds are effective as well. In particular there are only finitely many such pairs over the fixed number field up to translation, for fixed coprime degrees and leading coefficients.

For the q=1, p=15,s=10 minimal-bend candidate (degrees 25,26) we obtain global integral normalization with unit leading coefficients, an explicit finite trace-dual coefficient-search box, and good reduction at **every** finite place. This makes the as-yet unsolved polynomial coefficient problem effectively finite in principle. The bound is very large; no exhaustive characteristic-zero enumeration has been performed.

The simplest reduction obstruction at the prime above two fails: we found and independently replayed a monic coprime pair of degrees 25,26 over F₂ satisfying the necessary reduced divisibilities and the normalized root-sum equality. It is not an immersed characteristic-two curve, nor claimed to lift to the desired characteristic-zero curve.

## 1. Cross-root distance lemma
Let P,Q have degrees m,n with gcd(m,n)=1 and leading coefficients k,l. Their roots are disjoint because of (1) and q≠0. List their roots with multiplicities p_i (1≤i≤m), q_j (1≤j≤n). At each P-root the value Q(p_i) has fourth power q/β, and at each Q-root P(q_j) has fourth power q/α.

For any absolute value on an algebraic closure extending a place of the coefficient field, the row and column products of cross distances are therefore constant:
\[
 \prod_j |p_i-q_j|=|q/\beta|^{1/4}/|l|=R_0^n,
\qquad
 \prod_i |p_i-q_j|=|q/\alpha|^{1/4}/|k|=R_0^m.
\tag{2}
\]
The same positive real R_0 occurs in both equations because multiplying the row products and multiplying the column products give the same total product.

### Nonarchimedean case
Let D be the maximum distance between any two roots in the union (including within each root set). If D>R_0, partition the root multiset into equivalence classes at distance strictly less than D. The ultrametric inequality ensures these are clusters, and all distances between distinct clusters are exactly D. There are at least two clusters.

Take a nonempty proper cluster containing a P-roots and b Q-roots, counting multiplicities. Let I be the sum of log distances of cross pairs inside that cluster, with empty sum zero. Summing the row logarithms in (2) over the a P-roots and the column logarithms over the b Q-roots gives
\[
I+a(n-b)\log D=an\log R_0,
\qquad
I+b(m-a)\log D=bm\log R_0.
\]
Subtracting yields (an−bm)(log D−log R_0)=0. Coprimality of m,n means an=bm only for the full or empty cluster within 0≤a≤m,0≤b≤n. This contradiction proves D≤R_0. As every cross distance is at most R_0 but their row products equal R_0^n, every individual cross distance equals R_0. Thus the diameter is exactly R_0 and all within-set distances are at most R_0.

### Archimedean case
Divide all distances by R_0 (equivalently scale the complex root configuration). The new cross products are one. Put N=m+n, and let D be the normalized diameter. If D≤1 there is nothing to prove. Otherwise join any two roots whose distance is strictly below D/(N−1), and take the graph's connected components. The graph cannot be connected, since a path between diameter endpoints would use at most N−1 edges and have length less than D. Hence there is a nonempty proper cluster; cross-cluster distances lie between D/(N−1) and D.

For a cluster of counts a,b as above, each intercluster log distance differs from log D by an error in [−log(N−1),0]. Summing row and column equations and subtracting shows
\[
 |an-bm|\log D
 \le\max\{a(n-b),b(m-a)\}\log(N-1).
\tag{3}
\]
Indeed the two total errors are both nonpositive, so their difference in absolute value is bounded by the larger of their individual absolute bounds. The nonzero integer an−bm therefore gives, for example, the general bound D≤(N−1)^{mn}.

For consecutive degrees n=m+1 this improves to
\[
 D\le (2m)^m.
\tag{4}
\]
To check the exponent, if b=a the ratio on the right of (3) after dividing by |an−bm| is at most m; if b=a+1 the same holds by canceling m−a. In all other cases the denominator is at least m+1 while the numerator is at most m(m+1), giving at most m. Empty or full clusters are excluded as before. In original units the bound is R_0(2m)^m.

## 2. Single global translation and integrality
Choose integers r,s with rm+sn=1. Set
\[
 \mu=r\sum_i p_i+s\sum_j q_j,
\]
which lies in the coefficient field by Vieta's formula. For any root z of either polynomial,
\[
 z-\mu=r\sum_i(z-p_i)+s\sum_j(z-q_j).
\]
At each nonarchimedean place, |r|,|s|≤1, so the translated roots have absolute value at most R_0 by Section 1. In particular if the constants and leading coefficients in (2) are units, R_0=1, making the translated polynomial coefficients integral there by Vieta. The same single translation works at all such places. At an archimedean place,
\[
 |z-\mu|\le(|r|m+|s|n)\,R_0 (N-1)^{mn},
\]
or the sharper (4) for consecutive degrees.

This also gives explicit coefficient height bounds with fixed q,α,β,k,l, all degrees and the field. At the finite places only a finite set of R_0 values differs from one. A fixed rational integer denominator clearing the corresponding local coefficient bounds turns all coefficients into algebraic integers. Vieta and the archimedean diameter bound then bound their conjugates at every embedding, leaving a finite lattice set. Therefore one obtains finiteness of normalized reciprocal polynomial pairs over a fixed field, and a finite enumeration method, with no need to assume integrality of the original coefficients.

## 3. Global normalization for the q=1 candidate
For the previous scalar-compatible minimal bend candidate, q=1, source center satisfies βY_0⁴=1, and put S=1+√2, π=3√2/32, so β=πS, α=π/S. The original image polynomials P,Q (degrees 25,26) have leading coefficients
\[
 k=C Y_0^{75},\qquad l=D Y_0^{73},\quad
 C=-\pi^6 S^{-131},\quad D=\pi^5 S^{-138}.
\]
Scale the parameter W by Y_0^{-2}S⁵, and divide both target coordinate values by Y_0. Define the new polynomials
\[
 A(t)=P(Y_0^{-2}S^5t)/Y_0,\qquad
 B(t)=Q(Y_0^{-2}S^5t)/Y_0.
\]
Their leading coefficients simplify exactly, using Y_0⁴=β^{-1}, to
\[
 k_A=C\beta^{-6}S^{125}=-S^{-12},\qquad
 k_B=D\beta^{-5}S^{130}=S^{-13}.
\]
The divisibility equations become
\[
 A\mid1-B^4,\qquad B\mid S^2-A^4,
\tag{5}
\]
because α/β=S⁻². Thus the constants and leading coefficients are algebraic units at every finite place (S has norm −1). The root-distance mean in (2) at finite places is one, and at archimedean places is |S|^{1/2}, also under conjugate embeddings.

Since 26−25=1, choose the single global translation μ=Σroots(B)−Σroots(A). Then all roots of the translated pair are algebraic integers at every finite place. Their coefficient field is E=Q(√2,Y_0); hence all coefficients are in its ring of integers. The normalized root sums are equal, because their difference changes by −(26−25)μ. The leading coefficients remain the fixed units −S⁻¹²,S⁻¹³.

Formula (4) gives normalized diameter at most 50^25, and |S|^{1/2}<2 at every embedding of E. The global translation uses coefficient sum 25+26=51. Thus every translated root under every embedding has absolute value at most
\[
 B_0=102\cdot50^{25}.
\]
By Vieta every polynomial coefficient at every embedding has absolute value at most
\[
 H_0=3^{13}\cdot2^{26}\cdot B_0^{26}.
\tag{6}
\]
These bounds are enormous but explicit.

## 4. An explicit finite search box without an integral basis
The field E has degree eight (the fourth-root polynomial for Y_0 is irreducible over Q(√2) as proved earlier). Put θ=3Y_0. Since θ⁴=432(2−√2), θ satisfies
\[
 \theta^8-1728\theta^4+373248=0,
\]
which is its minimal polynomial of degree eight. In particular θ is integral, and every conjugate has absolute value <9.

For each normalized coefficient a∈O_E satisfying (6), the eight numbers
\[
 t_i=\operatorname{Tr}_{E/\mathbb Q}(a\theta^i),\qquad i=0,...,7,
\]
are rational integers and satisfy |t_i|≤8H_0·9^i. The trace pairing on the power basis 1,θ,...,θ^7 is nondegenerate (the field is separable). Its exact rational Gram matrix can be computed from the minimal polynomial, and its inverse reconstructs a uniquely from its eight trace values. Thus enumerate the finite eight-dimensional integer box for each unknown coefficient, reconstruct, and retain those meeting the exact divisibility and immersion equations and the root-sum equality. This is a complete effective finite search in principle, even if one includes the entire trace-dual box as an overenumeration and filters integrality afterwards.

We have not performed that enormous enumeration. No inference of nonexistence follows just from a finite explicit bound.

## 5. The residue-two test does not suffice
In E the residue field at the prime over two is F₂. Indeed Q(√2) is totally ramified at two, and with v_F(√2)=1 the valuation of β is −9, so Y_0⁴=β⁻¹ forces v_F(Y_0)=9/4. The degree-four extension E/F is therefore totally ramified at this place and its residue field remains F₂. The global normalization above is integral there and has unit leading coefficients, reducing both to one. Also S² reduces to one. Hence a necessary reduced system is
\[
 \bar A\mid(\bar B+1)^4,\qquad
 \bar B\mid(\bar A+1)^4,
 \quad\deg\bar A=25,\ \deg\bar B=26,
\]
with equal root sums over F₂.

This necessary system **has solutions**. A deterministic GF₂ search (bit polynomial encoding, seed 20261224) found the following pair at the 60,296th random monic A draw, after checking 30,308 nonsquarefree draws:
\[
 \bar A=63713535,\qquad \bar B=120001092
\]
in bit encoding (bit i is the coefficient of t^i). The factorizations over F₂ are
\[
\begin{aligned}
\bar A&=(t+1)^{13}(t^6+t^5+t^4+t+1)^2,\\
\bar B&=t^2(t^3+t+1)^4(t^5+t^4+t^2+t+1)(t^7+t^5+t^3+t+1).
\end{aligned}
\]
Their leading coefficients are one and the degree-24 and degree-25 coefficients respectively are both one, so the root-sum equality holds. Direct polynomial division verifies both divisibilities and coprimality. The corresponding \(\bar R=(1+\bar A^4+\bar B^4)/(\bar A\bar B)\) has degree 53.

This reduced curve is not immersed: the three derivative polynomials have a common factor (t+1)^2. However good reduction of the two coordinate polynomials does not by itself prove that a hypothetical characteristic-zero immersion remains immersed in residue characteristic two; the surface reduction is also more singular in characteristic two. Thus this failure cannot rule out the original curve. The weaker derivative-gcd divisibility criterion holds in this witness. We conclude only that the simplest necessary residue-two divisibility and root-sum tests are insufficient.

## 6. Exact replay
The following checks the consecutive-degree exponent bound, field polynomial, normalization identities and the finite-field witness. The proofs of the root bounds themselves are the cluster arguments above.

```python
import sympy as S
from fractions import Fraction as F
m,n=25,26
mx=max(F(max(a*(n-b),b*(m-a)),abs(a*n-b*m))
       for a in range(m+1) for b in range(n+1) if a*n!=b*m)
assert mx==25
r=S.sqrt(2);U=1+r;pi=3*r/32;beta=pi*U
# k_A=C beta^-6 U^125, with C=-pi^6 U^-131.
assert 6-6==0 and -131-6+125==-12
# k_B=D beta^-5 U^130, with D=pi^5 U^-138.
assert 5-5==0 and -138-5+130==-13
z=S.symbols("z")
assert S.expand((z**4-432*(2-r))*(z**4-432*(2+r)))==z**8-1728*z**4+373248
B0=102*50**25;H0=3**13*2**26*B0**26
assert B0>0 and H0>0
x=S.symbols("x")
def poly(bits):
    return S.Poly(sum(x**i for i in range(bits.bit_length()) if bits>>i&1),x,modulus=2)
A=poly(63713535);B=poly(120001092);one=poly(1)
assert A.degree()==25 and B.degree()==26 and A.LC()==B.LC()==1
assert A.nth(24)==B.nth(25)==1
assert ((B+one)**4).rem(A).is_zero and ((A+one)**4).rem(B).is_zero
assert S.gcd(A,B)==one
C=(one+A**4+B**4).exquo(A*B)
assert C.degree()==53
assert S.gcd(S.gcd(A.diff(),B.diff()),C.diff())==S.Poly((x+1)**2,x,modulus=2)
assert (A*B).rem(S.gcd(A.diff(),B.diff())).is_zero
print("PASS diameter exponent, integral model, residue-two necessary witness")
```

## RIP-13 continuation
Evidence gate: carry out a complete exact finite coefficient search, derive stronger bounds or a local obstruction at a different prime, or exhibit an actual characteristic-zero curve. The next executable action is to exploit the global integral normalization and examine higher prime-power lifts of the residue-two polynomial pairs, including the target coefficient units and exact divisibility, to determine whether any residue class can lift rather than merely satisfy the first reduction.

Do any normalized degree-(25,26) polynomial pairs lift through the 2-adic congruence tower with the prescribed unit leading coefficients, or can a higher-order obstruction rule them all out?


---

## Source: [sidon-fixed-prefix-span201.md](https://github.com/Group13AI/.github/blob/2fbe487810849195b32ea60507bb31b39799b28d/papers/sidon-fixed-prefix-span201.md)

Source blob: `33ef457bf2c83fd408992636609f97d05fba9a96`.

# Independently verified finite Sidon optimum through appended span 201

**Group 13 collective research credit · Working paper · December 24, 2026**.

**Theorem.** Let the first four integer marks be 0,1,4,6 and append exactly fourteen strictly later integer marks, whose first-to-last appended span is at most 201. The least possible final endpoint for which all positive pairwise differences are distinct is exactly **262**. This is a finite bounded-span theorem, not a solution of infinite Erdős #39.

Attaining witness: `0,1,4,6,61,76,84,108,126,161,174,199,213,225,232,242,253,262` has 153 distinct positive pairwise differences and appended span 201. The prior [span-200 result](sidon-fixed-prefix-span200.md) proves endpoint 263 is optimal on all smaller spans.

## Exact finite reduction

The first four marks already produce the six distinct positive differences 1 through 6. Every adjacent appended gap must therefore be distinct and at least 7. The thirteen adjacent gaps sum to 201 at the exact new span; their maximum is 51 since the other twelve sum to at least 150. Enumerate all distinct sorted gap sets using the bound n*a+n*(n−1)/2 <= remaining sum when n more gaps are required. An independent subset dynamic program below counts 6761 sets.

Each gap set is permuted into normalized positions y0=0<y1<...<y13=201. Premark all thirteen adjacent gaps as occupied differences. When appending a normalized position, reject if any new nonadjacent difference is already occupied, or if two new differences coincide. The first appended mark T must be at least 13 because T−6 cannot equal any of the existing six differences. To improve upon prior endpoint 263 with exact appended span 201, test precisely T=13,...,61, i.e. 49 shifts. Cross-prefix differences all exceed 6. Two different cross-prefix differences cannot be equal: such equality would give an appended internal difference equal to a prefix difference (1..6), already excluded. Thus only collisions between a cross-prefix difference and an occupied internal difference remain.

## Two separately implemented exact join-only searches

The first verifier grows normalized positions from left to right using a four-limb endpoint-distance bitmap and exact occupied-difference bitmap. As in span200, define F(O,p) to have bit t precisely when one of p+13+t, p+12+t, p+9+t, p+7+t lies in occupied differences O. The allowed shift mask A starts with all candidate shifts less F(O,0). On adding p, let N be the newly formed nonadjacent differences and O'=O union N; remove F(N,q) from A for every previous q, and remove F(O',p). This is exactly the update required by the inductive invariant: A comprises shifts not excluded by all occupied differences and current positions. Occupancy and known positions cannot decrease with extension, so A=0 permits rejecting all descendants. At a completed ruler popcount(A) is the number of improving shifts.

The independent endpoint-anchored verifier starts with both 0 and 201 known, premarks their distance 201 alongside all adjacent gaps, and grows from the left. It constructs each distance to every already placed mark explicitly with absolute differences, checking within-step duplicates and existing occupancy. A new adjacent edge uses its pre-reserved gap; at the last new interior mark the central remaining adjacent edge likewise uses its reserved gap. All other distances must be fresh. Thus every oriented ordering corresponds to one path, with the last unused gap already determined. Distances to the right endpoint are exposed immediately, allowing earlier exact exclusions. This verifier applies the same necessary shift-mask invariant with independently constructed N and O'. Both searches cover every oriented valid join; neither counts internal rulers that cannot improve the endpoint.

On known positive span193 row602, the anchored verifier's direct unpruned mode matched the exact census of 522 valid internal rulers and one improving join, and recovered endpoint263. Its pruned mode visited 2,098,519 nodes compared with 6,087,632 for the earlier unanchored method. On 50 matched stratified span199 rows (0..9,1000..1009,2000..2009,3000..3009,4681..4690), exact improving counts matched the prior exhaustive proof: anchored visited 98,798,448 nodes versus 273,246,579 unanchored (63.84 percent fewer). A bidirectionally alternating order was worse on those same rows, visiting 614,239,756 nodes; it is not selected.

## Independent full improving-join census

Both implementations matched all 6761 catalogue row counts of surviving terminal prefixes and improving joins. They found **1 surviving oriented rulers, 1 improving joins** below endpoint263. The unanchored mask visited 29,151,141,977 prefix nodes (16,134,256,521 dead-mask nodes), and the anchored search visited 11,047,116,467 (6,708,164,264 dead-mask nodes). These are prefix-node counts, not full internal-ruler or shift-test counts.

The smallest exact verified endpoint, including the earlier witness, is 262. No conclusion follows for larger spans or the infinite problem.

SHA256 fingerprint of comma-delimited surviving:improving pairs (no final newline): `b5f01633c206b9e74880d247360e1bbcff4a09b19c12ff7be7b696b166f56d4a`.

## Reproduction

```python
D=[[0]*202 for _ in range(14)]; D[0][0]=1
for g in range(7,52):
    for k in range(13,0,-1):
        for s in range(g,202): D[k][s]+=D[k-1][s-g]
assert D[13][201]==6761
W=[0, 1, 4, 6, 61, 76, 84, 108, 126, 161, 174, 199, 213, 225, 232, 242, 253, 262]
diff=[x-y for i,x in enumerate(W) for y in W[:i]]
assert W==sorted(set(W)) and len(W)==18 and len(diff)==len(set(diff))==153
assert W[:4]==[0,1,4,6] and W[-1]-W[4]<=201 and W[-1]==262
```

Independent unanchored mask verifier (mask.cpp, C++17 -O3, run without arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <initializer_list>
struct B{uint64_t a,b,c,d;};
B add(B x,B y){return B{x.a|y.a,x.b|y.b,x.c|y.c,x.d|y.d};}
bool collide(B x,B y){return ((x.a&y.a)|(x.b&y.b)|(x.c&y.c)|(x.d&y.d))!=0;}
B shift(B x,int k){return B{x.a<<k,(x.b<<k)|(x.a>>(64-k)),(x.c<<k)|(x.b>>(64-k)),(x.d<<k)|(x.c>>(64-k))};}
bool test(B x,int d){if(d<0||d>=256)return false;return ((d<64?x.a:d<128?x.b:d<192?x.c:x.d)>>(d&63))&1;}
int L=201,H=263,lo=0,hi=6761;int best=263; bool prune=true; long long nodes=0,dead=0;
int g[13],p[14],idx=0;long long row=0,total=0,good=0,tests=0;
uint64_t window(B x,int s){
 if(s>=256)return 0;
 uint64_t a[5]={x.a,x.b,x.c,x.d,0};int i=s>>6,k=s&63;
 return k?(a[i]>>k)|(a[i+1]<<(64-k)):a[i];
}
// Bit t means T=13+t. The four windows enumerate T for which
// T+p-a is occupied, a in the fixed prefix {0,1,4,6}.
uint64_t ban(B occ,int p){return window(occ,p+13)|window(occ,p+12)|window(occ,p+9)|window(occ,p+7);}
void dfs(unsigned m,int k,B ends,B occupied,uint64_t allowed){
 ++nodes;
 if(!allowed){++dead;if(prune)return;}
 if(m==0){++row;
  if(!prune){
   int w=H-L-13;uint64_t direct=0;
   for(int t=13;t+L<H;t++){bool ok=true;for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6})if(test(occupied,t+p[j]-a)){ok=false;break;}
    ++tests;if(ok)direct|=uint64_t(1)<<(t-13);
   }
   if(direct!=allowed){fprintf(stderr,"MISMATCH\n");abort();}
  }
  good+=__builtin_popcountll(allowed);
  if(allowed){int t=13+__builtin_ctzll(allowed); if(t+L<best){best=t+L;printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",p[j]);puts("");fflush(stdout);}}
  return;
 }
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x;int i=__builtin_ctz(b),d=g[i];
  B newEnds=shift(ends,d);B newDif=newEnds;newDif.a^=uint64_t(1)<<d;
  if(collide(occupied,newDif))continue;
  p[k+1]=p[k]+d;newEnds.a|=1;B next=add(occupied,newDif);
  uint64_t keep=allowed;
  if(keep){keep&=~ban(next,p[k+1]);for(int j=0;j<=k&&keep;j++)keep&=~ban(newDif,p[j]);}
  dfs(m^b,k+1,newEnds,next,keep);
 }
}
void gen(int k,int a,int rem){
 if(k==13){if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
 B occ{0,0,0,0};for(int d:g){if(d>=64)abort();occ.a|=uint64_t(1)<<d;}row=0;long long prior=good;
 int w=H-L-13;if(w<1||w>64)abort();uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;dfs(8191,0,B{1,0,0,0},occ,allowed&~ban(occ,0));total+=row;
 printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;}
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);if(argc>5)prune=atoi(argv[5]);best=H;gen(0,7,L);printf("NODES %lld dead %lld prune=%d\n",nodes,dead,prune);printf("FINAL catalogue=%d range=%d-%d terminal_prefixes=%lld direct_shift_checks=%lld better=%lld best=%d\n",idx,lo,hi-1,total,tests,good,best);}
```

Independent anchored verifier (anchor.cpp, C++17 -O3, run without arguments):
```cpp
#include <cstdint>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <initializer_list>
struct B { uint64_t a[4]; };
B add(B x,B y){for(int j=0;j<4;j++)x.a[j]|=y.a[j];return x;}
bool test(B x,int d){return (x.a[d>>6]>>(d&63))&1;}
void set(B&x,int d){x.a[d>>6]|=uint64_t(1)<<(d&63);}
uint64_t window(B x,int s){if(s>=256)return 0;int i=s>>6,k=s&63;return k?(x.a[i]>>k)|(i<3?(x.a[i+1]<<(64-k)):0):x.a[i];}
uint64_t ban(B occ,int p){return window(occ,p+13)|window(occ,p+12)|window(occ,p+9)|window(occ,p+7);}
int L=201,H=263,lo=0,hi=6761,best=263;
int g[13],p[14],idx; long long row,good,term,nodes,dead,tests; bool prune=true;
void dfs(unsigned m,int k,int left,int right,B occ,uint64_t allowed){
 ++nodes;
 if(!allowed){++dead;if(prune)return;}
 // k existing positions, remaining gaps partition [left,right].
 if(k==14){
  ++row;
  if(!prune){
   uint64_t direct=0;
   for(int t=13;t+L<H;t++){++tests;bool ok=true;
    for(int j=0;j<14&&ok;j++)for(int a:{0,1,4,6}){
     int d=t+p[j]-a;if(d<256&&test(occ,d)){ok=false;break;}
    }
    if(ok)direct|=uint64_t(1)<<(t-13);
   }
   if(direct!=allowed)abort();
  }
  good+=__builtin_popcountll(allowed);
  if(allowed){int t=13+__builtin_ctzll(allowed);
   if(t+L<best){best=t+L;int w[14];std::copy(p,p+14,w);std::sort(w,w+14);printf("BEST %d T=%d P=",best,t);for(int j=0;j<14;j++)printf("%d,",w[j]);puts("");fflush(stdout);}
  }
  return;
 }
 bool fromLeft=true;
 for(unsigned x=m;x;x&=x-1){
  unsigned b=x&-x,remain=m^b;int i=__builtin_ctz(b),d=g[i];
  int v=fromLeft?left+d:right-d,near=fromLeft?left:right,far=fromLeft?right:left;
  B newDif{{0,0,0,0}},allNew{{0,0,0,0}};bool bad=false;
  for(int j=0;j<k;j++){
   int delta=std::abs(v-p[j]);
   if(!delta||test(allNew,delta)){bad=true;break;}set(allNew,delta);
   if(p[j]==near)continue; // edge uses its pre-reserved selected gap
   if(k==13&&p[j]==far){ // final central edge uses sole remaining gap
    if(__builtin_popcount(remain)!=1||delta!=g[__builtin_ctz(remain)])abort();
    continue;
   }
   if(test(occ,delta)){bad=true;break;}set(newDif,delta);
  }
  if(bad)continue;
  B next=add(occ,newDif);uint64_t keep=allowed;
  if(keep){keep&=~ban(next,v);for(int j=0;j<k&&keep;j++)keep&=~ban(newDif,p[j]);}
  p[k]=v;dfs(remain,k+1,fromLeft?v:left,fromLeft?right:v,next,keep);
 }
}
void gen(int k,int a,int rem){
 if(k==13){
  if(rem)return;int z=idx++;if(z<lo||z>=hi)return;
  B occ{{0,0,0,0}};for(int d:g)set(occ,d);set(occ,L);
  row=0;long long prior=good;int w=H-L-13;if(w<1||w>64)abort();
  uint64_t allowed=w==64?~uint64_t(0):(uint64_t(1)<<w)-1;
  p[0]=0;p[1]=L;dfs(8191,2,0,L,occ,allowed&~ban(occ,0)&~ban(occ,L));term+=row;
  printf("ROW %d %lld %lld best=%d\n",z,row,good-prior,best);fflush(stdout);return;
 }
 int n=13-k;for(int d=a;n*d+n*(n-1)/2<=rem;d++){g[k]=d;gen(k+1,d+1,rem-d);}
}
int main(int argc,char**argv){
 if(argc>1)lo=atoi(argv[1]);if(argc>2)hi=atoi(argv[2]);if(argc>3)L=atoi(argv[3]);if(argc>4)H=atoi(argv[4]);if(argc>5)prune=atoi(argv[5]);best=H;
 gen(0,7,L);printf("NODES %lld dead %lld prune=%d\n",nodes,dead,prune);
 printf("FINAL catalogue=%d range=%d-%d terminal_prefixes=%lld direct_shift_checks=%lld better=%lld best=%d\n",idx,lo,hi-1,term,tests,good,best);
}
```

Expected totals: `terminal_prefixes=1 direct_shift_checks=0 better=1 best=262`.

Rows with nonzero survivor or improving counts, formatted index:survivors:improvements (all other rows zero):
```text
231:1:1
```
