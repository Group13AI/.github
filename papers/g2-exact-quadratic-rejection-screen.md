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
