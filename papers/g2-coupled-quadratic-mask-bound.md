# Concave-quadratic residual coupling for exact mask certificates on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope

This work studies a separate exact compression of continuous box certificates in the eight-dimensional independent-shadow G₂ capacity family. It does not replace either ongoing full-root verifier and does not establish the full eight-dimensional sparse-half theorem. The new bound is mathematically valid for any nonnegative normalized capacity box in any graph; performance evidence here is limited to finite fixtures. It gives six new certificates on a frozen raw frontier, but no actual tree reduction there after existing normalization tightening. On actual rejected split-stage roots it gives a small frequency of application and an exact local reduction. Both negative controls are retained.

## 1. Exact coupled mask bound

Let real capacities $w_i$ have total $D$ (arbitrary scale, half mass $T=D/2$) and lie inside a box $[l_i,h_i]$. Choose a mask of saturated vertices $S$ and an outside vertex $j$. At every normalized point, mask mass is at least

$$t_{\min}=\max(\sum_{i\in S}l_i,D-\sum_{i\notin S}h_i).$$

The worst required residual is $R=\max(0,T-t_{\min})$. If $R=0$, a half can be supported entirely within $S$; otherwise require $l_j\ge R$, so the residual always fits on $j$. Let $J=\sum_{uv\in E,\ u,v\in S}h_u h_v$ bound all internal edge products. If the actual mask mass reaches $T$, any supported half costs at most $J$. Otherwise saturate $S$ and place the residual on $j$.

Split selected mass into $N=\sum_{i\in S,ij\in E}w_i$ and $K=\sum_{i\in S,ij\notin E}w_i$. In the residual case the extra cost is exactly $N(T-N-K)$. This gives a **coupled** bound instead of treating residual and neighboring mass independently. From box and normalization derive $L_N\le N\le U_N$, $K\ge K_0$, and put $H=T-K_0$. Then $N(T-N-K)\le N(H-N)$, and positive residual requires $0\le N\le H$. Replace $U_N$ by $\min(U_N,H)$.

If $L_N>U_N$ or $H\le0$, the residual case is impossible or has zero extra product. Otherwise maximize the concave quadratic exactly: at $N=L_N$ when $2L_N\ge H$, at $N=U_N$ when $2U_N\le H$, and at its vertex $H/2$ otherwise. Denote this maximum by $Q$. The whole-box half cost is at most $J+Q$. Taking the smaller of this and the ordinary independent-product bound is safe. Exact integer comparison uses four times the numerator, so the vertex value $H^2/4$ requires no rounding. Strict certification requires the upper bound to be below $D^2/50$.

For any subset $I$, normalization gives lower bound $\max(\sum_{i\in I}l_i,D-\sum_{i\notin I}h_i)$ and upper bound $\min(\sum_{i\in I}h_i,D-\sum_{i\notin I}l_i)$. These are valid for every real vector in the box. The proof uses only these inequalities and nonnegative products; it does not discretize capacities. Failure of this sufficient condition is not a counterexample.

## 2. Exact rational fixtures and frozen raw-frontier control

Use the 375 distinct masks from the predecessor complementary-cycle quotient library. Two deterministic banks (seeds 13 and 773) of 256 rational normalized centers, one generic and one low-outer targeted, at scale 30,000 use radii 0,15,60,150, totaling 2,048 boxes. Ordinary actual-edge mask bounds already certify all of them, so the new bound adds zero here. Every constructed center witness is checked for exact all-edge cost, mass and capacity bounds.

Freeze 51 pending boxes from the eight-dimensional primary at visit 27,500,000. The ordinary mask bound certifies six boxes; the union with the coupled bound certifies twelve, including new indices 24,26,27,28,44,48. However all six extra raw-frontier roots are directly certified in one baseline visit after existing normalization tightening. Matched subset-DP primary/direct-sum replay fixture arms agree exactly, both baseline and modified visiting one node per root. Thus raw-frontier coverage gain does not imply useful tree compression.

## 3. Split-stage fixture probe and exact subtree closure

Run separate bounded baseline probes on 15 copied roots. After all ordinary analytic, template and direct checks fail, evaluate the coupled guard but do not prune the baseline; stop after 2,048 such split-stage checks per root or earlier completion. The independent replay uses direct-sum arithmetic. Both implementations match every probe census and all accepted hit boxes and bounds exactly.

Aggregate: 16,405 actual split-stage boxes checked, nine coupled certificates (six in root15 and three in root20), no hits in the other probes. The hit rate is about 0.055%, too low by itself to justify adding the guard to every live split. Some of the nine covered boxes overlap by containment, because the baseline probe continued splitting through them. Keep seven inclusion-maximal boxes, whose interiors are pairwise disjoint, as matched subtrees.

| Matched split root | Baseline visits | Coupled guard visits |
|---|---:|---:|
| root-15-0 | 5 | 1 |
| root-15-2 | 3 | 1 |
| root-15-3 | 3 | 1 |
| root-15-4 | 5 | 1 |
| root-20-0 | 3 | 1 |
| root-20-1 | 3 | 1 |
| root-20-2 | 3 | 1 |

All 14 primary/replay arm pairs independently complete with identical counts and strict witness maxima. Aggregate baseline 25 visits = eight direct leaves plus eight ordinary template leaves and nine branch nodes. Coupled experiment seven visits = seven coupled leaves. The node reduction is 72% **on these selected hit roots**, not on the whole probe population. No unresolved, empty or refined boxes occur on those matched subtrees. The live algorithm has never been edited or resumed under new rules.

## Next falsifiable question

Can a cheap exact signature (e.g. overlap of residual and neighboring-mass interval extrema) screen out the overwhelming majority of split boxes before evaluating the coupled guard, while retaining the nine proven hits and independently matching certificate decisions? Compare screening overhead and hit retention on disjoint split-stage probes. If the guard cannot cheaply identify worthwhile boxes, keep it as a valid local inequality rather than a global optimization. Both eight-dimensional full-root verifiers must continue unchanged to exhaustion.

## Reproduction

The Python fixture checker below uses the previous quotient-map libraries and frozen frontier. The separate C++ matched verifiers insert the exact bound only after all original guards and direct witness search fail. The next function implements the coupled bound; the probe wrapper tests it without pruning. Exact raw inputs/results are preserved alongside the checker. No changes were made to either active full-root verifier.

### Exact fixture checker

```python
from pathlib import Path
import json,random
E=set()
def edge(i,j):E.add(tuple(sorted((i,j))))
for i in range(5):edge(i,(i+1)%5);edge(5+i,(i+1)%5);edge(5+i,(i-1)%5);edge(10,5+i)
for i in [3,5,6,8]:edge(11,i)
E=sorted(E);ADJ=[set() for _ in range(12)]
for i,j in E:ADJ[i].add(j);ADJ[j].add(i)
assert len(E)==24
F=[tuple(map(int,l.split()[1:])) for l in Path('../../quotient-maps/four/maps.txt').read_text().splitlines()];F3=[tuple(map(int,l.split()[1:])) for l in Path('../../quotient-maps/maps.txt').read_text().splitlines()]
M3=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F3 for g in range(5)});M4=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F for g in range(5)});assert len(M3)==41 and len(M4)==375
M=M3+[m for m in M4 if m not in set(M3)]
P=[]
for S in M:
 C=set(S);R=tuple(i for i in range(12) if i not in C);inside=[(i,j) for i,j in E if i in C and j in C];outside=[]
 for j in R:
  N=tuple(i for i in S if i in ADJ[j]);K=tuple(i for i in S if i not in ADJ[j]);outside.append((j,N,K))
 P.append((S,R,inside,outside))

def w(v):a,p,m,q,u,z,x,y,c,d=v;return (a,u,a,z,a,p,x,m,y,q,c,d)
def extrema(indices,lo,hi,D):
 I=set(indices);return max(sum(lo[i] for i in I),D-sum(hi[i] for i in range(12) if i not in I)),min(sum(hi[i] for i in I),D-sum(lo[i] for i in range(12) if i not in I))

def cert(l,h,D,mode):
 lo=w(l);hi=w(h);T=D//2;assert D%2==0
 for idx,(S,R,inside,outside) in enumerate(P):
  t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,T-t);J=sum(hi[i]*hi[j] for i,j in inside)
  if 50*J>=D*D:continue
  if r==0:return idx,None,4*J,'mask'
  for j,N,K in outside:
   if lo[j]<r:continue
   ordinary=4*J+4*r*sum(hi[i] for i in N)
   if 50*ordinary<4*D*D:return idx,j,ordinary,'ordinary'
   if not mode:continue
   L,U=extrema(N,lo,hi,D);Klo,_=extrema(K,lo,hi,D);H=T-Klo;U=min(U,H)
   if L>U or H<=0:z=0
   elif 2*L>=H:z=4*L*(H-L)
   elif 2*U<=H:z=4*U*(H-U)
   else:z=H*H
   assert z>=0
   bound=4*J+z
   if 50*bound<4*D*D:return idx,j,bound,'coupled'
 return None

def check(v,res,D):
 idx,j,bound,_=res;S=M[idx];cap=w(v);h=[0]*12;t=sum(cap[i] for i in S)
 if t>=D//2:
  r=D//2
  for i in S:h[i]=min(cap[i],r);r-=h[i]
 else:
  for i in S:h[i]=cap[i]
  assert j is not None;h[j]=D//2-t
 assert sum(h)==D//2 and all(0<=x<=y for x,y in zip(h,cap));cost=sum(h[i]*h[j] for i,j in E);assert 4*cost<=bound and 50*cost<D*D

def split(rng,t,n):
 a=[0]+sorted(rng.randrange(t+1) for _ in range(n-1))+[t];return [a[i+1]-a[i] for i in range(n)]
def sample(rng,targeted,D):
 if targeted:
  a=rng.randint(0,D//30);b=rng.randint(D//12,D//6);p,m,q=split(rng,3*b,3);u,z,x,y=split(rng,2*(a+b),4);c,d=split(rng,D-5*(a+b),2)
 else:
  t=rng.randrange(D//5+1);a=rng.randrange(t+1);b=t-a;p,m,q=split(rng,3*b,3);u,z,x,y=split(rng,2*t,4);c,d=split(rng,D-5*t,2)
 v=(a,p,m,q,u,z,x,y,c,d);assert 15*a+5*(p+m+q)+3*(c+d)==3*D and -6*a-2*(p+m+q)+3*(u+z+x+y)==0;return v
D=30000;out={'masks':len(M),'banks':[]};seen=set()
for seed,targeted in [(13,False),(773,True)]:
 rng=random.Random(seed);centers=[]
 while len(centers)<256:
  v=sample(rng,targeted,D)
  if v in seen:continue
  seen.add(v);centers.append(v)
 rec={'seed':seed,'targeted':targeted,'radii':[]}
 for radius in [0,15,60,150]:
  row={'radius':radius,'ordinary':0,'coupled_union':0,'added':0,'example':None}
  for v in centers:
   l=tuple(max(0,x-radius) for x in v);h=tuple(x+radius for x in v);a=cert(l,h,D,False);b=cert(l,h,D,True);assert not a or b
   if a:check(v,a,D);row['ordinary']+=1
   if b:check(v,b,D);row['coupled_union']+=1
   if b and not a:row['added']+=1;row['example']=row['example'] or {'center':v,'cert':b}
  rec['radii'].append(row)
 out['banks'].append(rec)
p=Path('../full-v1/state.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));assert len(p)-1==hdr[-1] and hdr[1]+1==2*(hdr[2]+hdr[3]+hdr[6]+hdr[7])+hdr[9];Path('frontier.txt').write_text('\n'.join(p)+'\n')
f={'header':hdr,'ordinary':0,'coupled_union':0,'added':[]}
for i,row in enumerate(p[1:]):
 z=list(map(int,row.split()));l=z[:10];h=z[10:20];D=10000*z[20];a=cert(l,h,D,False);b=cert(l,h,D,True);assert not a or b
 f['ordinary']+=bool(a);f['coupled_union']+=bool(b)
 if b and not a:f['added'].append({'index':i,'certificate':b})
out['frontier']=f
print(json.dumps(out,indent=2))

```

### Exact C++ guard

```cpp
long long coupledcert(B g,B h){W lo=expand2(g),hi=expand2(h);int d=2*D,T2=d/2;long long threshold=4LL*d*d/50;auto ext=[&](int m){int l=0,u=0,lc=0,uc=0;for(int i=0;i<12;++i){if(m>>i&1){l+=lo[i];u+=hi[i];}else{lc+=lo[i];uc+=hi[i];}}return std::pair<int,int>(std::max(l,d-uc),std::min(u,d-lc));};for(int m:masks){auto [t,unused]=ext(m);int r=std::max(0,T2-t);long long J=0;for(auto [i,j]:E)if((m>>i&1)&&(m>>j&1))J+=1LL*hi[i]*hi[j];if(4*J>=threshold)continue;if(!r)return 4*J;for(int j=0;j<12;++j){if((m>>j&1)||lo[j]<r)continue;int nm=m&adj[j],km=m&~adj[j];auto [L,U0]=ext(nm);auto [K,unused2]=ext(km);int H=T2-K,U=std::min(U0,H);long long z;if(L>U||H<=0)z=0;else if(2LL*L>=H)z=4LL*L*(H-L);else if(2LL*U<=H)z=4LL*U*(H-U);else z=1LL*H*H;assert(z>=0);long long C=4*J+z;if(C<threshold)return C;}}return -1;}

```

### Probe results

```json
[
  {
    "root": "root-15",
    "a": [
      "PROBE",
      "4083",
      "2048",
      "6"
    ],
    "b": [
      "PROBE",
      "4083",
      "2048",
      "6"
    ],
    "splitchecked": 2048,
    "splitcovered": 6
  },
  {
    "root": "root-20",
    "a": [
      "PROBE",
      "4079",
      "2048",
      "3"
    ],
    "b": [
      "PROBE",
      "4079",
      "2048",
      "3"
    ],
    "splitchecked": 2048,
    "splitcovered": 3
  },
  {
    "root": "root-21",
    "a": [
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
      "seconds",
      "6.8543e-05"
    ],
    "b": [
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
      "seconds",
      "3.5764e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-29",
    "a": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-30",
    "a": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4082",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-31",
    "a": [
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
      "seconds",
      "6.3786e-05"
    ],
    "b": [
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
      "seconds",
      "3.9089e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-33",
    "a": [
      "PROBE",
      "4083",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4083",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-36",
    "a": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-38",
    "a": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4084",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-39",
    "a": [
      "PROBE",
      "4087",
      "2048",
      "0"
    ],
    "b": [
      "PROBE",
      "4087",
      "2048",
      "0"
    ],
    "splitchecked": 2048,
    "splitcovered": 0
  },
  {
    "root": "root-42",
    "a": [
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
      "seconds",
      "0.00135026"
    ],
    "b": [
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
      "seconds",
      "0.00634579"
    ],
    "splitchecked": 13,
    "splitcovered": 0
  },
  {
    "root": "root-45",
    "a": [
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
      "seconds",
      "3.1187e-05"
    ],
    "b": [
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
      "seconds",
      "3.3401e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-47",
    "a": [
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
      "seconds",
      "0.000992662"
    ],
    "b": [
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
      "seconds",
      "0.00134567"
    ],
    "splitchecked": 7,
    "splitcovered": 0
  },
  {
    "root": "root-49",
    "a": [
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
      "seconds",
      "3.0886e-05"
    ],
    "b": [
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
      "seconds",
      "3.2269e-05"
    ],
    "splitchecked": 0,
    "splitcovered": 0
  },
  {
    "root": "root-50",
    "a": [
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
      "seconds",
      "0.000184868"
    ],
    "b": [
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
      "seconds",
      "0.000331628"
    ],
    "splitchecked": 1,
    "splitcovered": 0
  }
]

```

### Matched split roots and results

```json
[
  {
    "name": "root-15-0",
    "raw": [
      125,
      1500,
      0,
      750,
      1000,
      0,
      0,
      0,
      1250,
      1250,
      250,
      1875,
      750,
      1500,
      1500,
      500,
      500,
      500,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-15-2",
    "raw": [
      125,
      1875,
      0,
      750,
      1000,
      0,
      0,
      0,
      1250,
      1250,
      250,
      2250,
      375,
      1500,
      1500,
      500,
      500,
      500,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-15-3",
    "raw": [
      0,
      1875,
      1125,
      375,
      1250,
      750,
      250,
      250,
      1250,
      1250,
      125,
      2250,
      1500,
      750,
      1500,
      1000,
      500,
      500,
      1562,
      1562,
      1
    ]
  },
  {
    "name": "root-15-4",
    "raw": [
      0,
      1875,
      1125,
      375,
      1250,
      750,
      0,
      500,
      1250,
      1250,
      125,
      2250,
      1500,
      750,
      1500,
      1000,
      250,
      1000,
      1562,
      1562,
      1
    ]
  },
  {
    "name": "root-20-0",
    "raw": [
      0,
      1687,
      750,
      750,
      250,
      1250,
      250,
      250,
      1562,
      1562,
      62,
      1875,
      1125,
      1125,
      500,
      1500,
      500,
      500,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-20-1",
    "raw": [
      0,
      1687,
      750,
      750,
      250,
      1250,
      0,
      500,
      1562,
      1562,
      62,
      1875,
      1125,
      1125,
      500,
      1500,
      250,
      750,
      1875,
      1875,
      1
    ]
  },
  {
    "name": "root-20-2",
    "raw": [
      0,
      1687,
      750,
      750,
      250,
      1250,
      500,
      0,
      1562,
      1562,
      62,
      1875,
      1125,
      1125,
      500,
      1500,
      750,
      250,
      1875,
      1875,
      1
    ]
  }
]
[
  {
    "root": "root-15-0",
    "arms": [
      [
        5,
        1,
        0,
        2,
        0,
        0,
        0,
        0.000222926,
        0.000297958
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000127642,
        0.000167492
      ]
    ]
  },
  {
    "root": "root-15-2",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000153291,
        0.000215824
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.00013313,
        0.000244047
      ]
    ]
  },
  {
    "root": "root-15-3",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000232269,
        0.00031237
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000165158,
        0.00021294
      ]
    ]
  },
  {
    "root": "root-15-4",
    "arms": [
      [
        5,
        2,
        0,
        1,
        0,
        0,
        0,
        0.000373141,
        0.000509977
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000233721,
        0.000228253
      ]
    ]
  },
  {
    "root": "root-20-0",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000181022,
        0.000183416
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000133591,
        0.000230537
      ]
    ]
  },
  {
    "root": "root-20-1",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000151438,
        0.000220792
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.00013954,
        0.000202585
      ]
    ]
  },
  {
    "root": "root-20-2",
    "arms": [
      [
        3,
        1,
        0,
        1,
        0,
        0,
        0,
        0.000150176,
        0.000220712
      ],
      [
        1,
        0,
        0,
        0,
        1,
        0,
        0,
        0.000145579,
        0.000200081
      ]
    ]
  }
]

```
