# Complementary five-cycle quotient certificates and a larger analytic high region on G₂

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

## Scope and outcomes

Use the seven-dimensional normalized capacity family

$$w=(a,u,a,v,a,p,x,b,y,q,c,d),\qquad b=(p+q)/2,$$

with nonnegative variables, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. The graph is G₂ as defined in [the uniform weighted-C5 classification](g2-seven-dimensional-twin-classification-neighborhood.md): outer cycle 0–4, shadow 5+i adjacent to outer i−1,i+1 modulo five, vertex 10 adjacent to every shadow, vertex 11 adjacent to 3,5,6,8.

We establish a disjoint analytic extension: the entire region $3a+2b\ge1/2$ admits a fractional half of edge cost at most $1/50$, with strictness except at the known high weighted-cycle rectangle $a=1/5,b=c=d=0,u+x=v+y=1/5$. This strengthens the previous high-outer-layer guard $a\ge19/100$ and covers $a\ge1/6$ as a corollary.

We also establish finite exact quotient and direct-mask fixture coverage. There are exactly 20 five-cycle maps with three bad edges and none with fewer, after fixing a cycle rotation and identifying reflection. Their margin bounds cover 8,104 of 8,192 specified rational boxes. Restricted actual-edge mask templates improve the union to 8,187; extending to 616 further maps with four bad edges and ordered two-partial witnesses improves it to 8,191. The enlarged analytic high region certifies the final box, giving full coverage of these specific fixtures. Separately, restricted masks and the enlarged high region certify 11 of 35 frozen pending boxes from a different independent replay. These are scoped fixture results, **not** coverage of the entire seven-dimensional simplex or a substitute for its active independent verifier. No conclusion about arbitrary G₂ weights or Erdős problem 128 is inferred.

## 1. Enlarged analytic high region

Let $Q=a+b$, $\delta=c+d=1-5Q$, and $s=(p-q)/2$, so $p=b+s,q=b-s$. Assume $3a+2b\ge1/2$. Then

$$r=3a+2b-1/2=3Q-1/2-b\ge0,\quad Q\ge1/6,\quad 0\le\delta\le1/6,$$

and $r-a=2Q-1/2\le-1/10$, hence $r\le a$. Also $b\le3Q-1/2=1/10-3\delta/5$. The two explicit witnesses from the previous high-region proof use outer masses $(a,0,a,0,r)$ or $(r,0,a,0,a)$, shadows $(p,0,b,0,q)$, and full $c,d$ at 10,11. Their total mass is $1/2$ and all coordinates fit. At $s=0$ their common edge cost is

$$C_0=1/50-(7/50)\delta+(3/25)\delta^2-b^2+bd+3bc.$$

For $s\ge0$ take the first witness: its cost change $s(r+d-a)\le s(1/2-3Q)\le0$, since $d\le1-5Q$. For $s\le0$ take the second witness: its cost change $s(a+d-r)\le0$. Therefore it suffices to bound

$$C_0-1/50\le-7\delta/50+3\delta^2/25+3b\delta-b^2.$$

For fixed $\delta$, maximize the right side over $0\le b\le1/10-3\delta/5$. If $\delta\le1/21$, the unconstrained optimizer $b=3\delta/2$ is feasible, giving

$$\delta(-7/50+237\delta/100)\le-19\delta/700.$$

If $\delta\ge1/21$, the maximum occurs at $b=1/10-3\delta/5$, giving

$$-1/100+7\delta/25-51\delta^2/25<0,$$

since this quadratic has negative leading coefficient and discriminant $-2/625$. If $\delta=0$, the direct bound is $-b^2$, strict unless $b=0$. At the latter boundary $a=1/5$ and the exact weighted-twin argument in the predecessor paper gives equality only if $u+x=v+y=1/5$. This proves the claimed strengthened analytic region. In particular $a\ge1/6$ implies the guard, even when $b=0$.

## 2. Near-cycle quotient complementarity

For any assignment $f:V(G_2)\to\mathbb Z/5\mathbb Z$, call an original edge bad if its endpoint images are not adjacent in the cycle. The remaining edges lie in a five-cycle blow-up. Fix $f(10)=0$ by rotation and identify the reflection $f\mapsto-f$. A pruned depth-first exact enumeration assigns vertices in a fixed graph order and discards only when the number of already determined bad edges exceeds the chosen limit. An independent brute force checks all $5^{11}=48,828,125$ normalized assignments and canonicalizes reflection. Both enumerations agree on every retained map:

| Bad edges | Number of maps |
|---:|---:|
| 0 | 0 |
| 1 | 0 |
| 2 | 0 |
| 3 | 20 |
| 4 | 616 |

The twenty minimal-error maps yield 41 distinct vertex masks consisting of a union of two independent cycle classes. Including the 616 four-error maps yields 375 distinct masks. These families are useful because different maps place their few bad edges on different capacity coordinates, rather than requiring one quotient to work equally well everywhere.

For a capacity box, let $\ell_i,h_i$ be lower and upper vertex bounds (possibly rational), and let $L_j,H_j$ be their sums in cycle class $j$. For every normalized feasible point the largest independent pair mass is at least

$$t_0=\max\left(2/5,\max_j\{L_j+L_{j+2},\ 1-\sum_{k\notin\{j,j+2\}}H_k\}\right).$$

The weighted-cycle lemma from the predecessor paper gives a zero-cost quotient half if $t_0\ge1/2$, and otherwise cost at most $(t_0/2)(1/2-t_0)$; this is decreasing for $t_0\in[2/5,1/2]$. Any capacity-respecting lift pays at most $J=\sum_{ij\text{ bad}}h_i h_j$ additional cost. Thus the box is strictly certified whenever the quotient upper bound plus $J$ is below $1/50$. This is a whole-box bound valid for arbitrary real normalized points, not just fixture-center evaluation.

## 3. Actual-edge restricted-mask certificates

Let $S$ be a union of two independent cycle classes from any retained map. For the same box, the mass on $S$ is at least $t=\max(\sum_{i\in S}\ell_i,1-\sum_{i\notin S}h_i)$, so the worst residual is $R=\max(0,1/2-t)$. Write $J_S=\sum_{ij\in E,\ i,j\in S}h_i h_j$.

If the actual mass on $S$ is at least one half, use only vertices in $S$ at cost at most $J_S$. Otherwise saturate all vertices of $S$ and place the residual on an outside vertex $j$ with $\ell_j\ge R$. The actual cost is bounded by

$$J_S+R\sum_{i\in S:\ ij\in E}h_i.$$

This uses only actual edges, thus exploiting every missing quotient edge in the selected support. The same inequality certifies both the saturation and at-least-half cases. When two outside vertices $j,k$ are allowed, if $\ell_j+\ell_k\ge R$, assign residual greedily to $j$ up to its lower bound and then to $k$. Let $\alpha=\min(R,\ell_j)$, $\beta=R-\alpha$. The uniform upper bound is

$$J_S+\alpha\sum_{i\in S:ij\in E}h_i+\beta\sum_{i\in S:ik\in E}h_i+\mathbf1_{jk\in E}\alpha\beta.$$

For every actually needed residual at most $R$, both allocated masses are nondecreasing functions of it, so the displayed cost upper bound is safe even if $j,k$ are adjacent. Both rules are exact sufficient conditions for continuous box coverage; failure says nothing about the optimal half.

## 4. Exact fixture experiment

Generate two disjoint deterministic banks of 1,024 integer rational centers each (seeds 13 and 773). Choose $a+b\le2000$ in 10,000 scale, split the five outer/shadow masses, and choose the other coordinates to satisfy both normalization equations exactly. For each center create coordinate boxes of radii 0, 5, 20 and 50 on that scale, yielding 8,192 boxes. Scale vertex bounds by twice this denominator to represent $b=(p+q)/2$ exactly. All quotient and actual-edge inequalities then use integer products and strict integer threshold comparisons. Every successful template or quotient check also constructs a witness at the fixture center and verifies its mass, capacity and all original edge products; the inequalities above, not the center check alone, certify the entire box.

The fixed map is the one used in the previous low-neighborhood proof, with groups $V,B,C,A,D$. The prior analytic guards include the earlier high region, the $a=0$ face and both proved low-neighborhood criteria. Results are exact counts on these fixtures:

| Seed | Radius | Fixed quotient | All 20 quotients | All 20 outside prior guards | 41-mask templates | Union |
|---:|---:|---:|---:|---:|---:|---:|
| 13 | 0 | 835 | 1022 | 1012 | 1024 | 1024 |
| 13 | 5 | 834 | 1021 | 1019 | 1024 | 1024 |
| 13 | 20 | 822 | 1014 | 1014 | 1024 | 1024 |
| 13 | 50 | 808 | 1000 | 1000 | 1021 | 1022 |
| 773 | 0 | 843 | 1021 | 1015 | 1024 | 1024 |
| 773 | 5 | 839 | 1019 | 1016 | 1024 | 1024 |
| 773 | 20 | 824 | 1012 | 1011 | 1024 | 1024 |
| 773 | 50 | 790 | 995 | 995 | 1021 | 1021 |

Aggregates: fixed quotient 6,595; all 20 quotient bounds 8,104 (8,082 outside prior analytic guards); all 1,509 added over the fixed map are outside those guards. Restricted actual-edge single-partial templates alone cover 8,186; their union with quotient margins covers 8,187. The five uncovered boxes all have radius 50. The 636-map family (375 masks) closes one more. Ordered two-partial templates from that family close three more, and the remaining box has lower bounds $a=1704,p=302,q=0$ on scale 10,000, hence $3a+p+q=5414>5000$. It is wholly inside the enlarged analytic high region of Section 1. Thus every one of the 8,192 boxes has an exact certificate by this union, though the fixture set itself does not cover the full family.

A separate negative control copied the 35 pending boxes of an active independent replay at its 36,000,000-visit checkpoint. The active replay was not modified. The 20 global quotient-margin certificates cover zero of these large pending boxes. The restricted actual-edge template certifies eight (indices 0,1,4,5,12,13,33,34), two with zero cost bound. The enlarged analytic high region certifies five (indices 23,31,32,33,34). Overlap of two gives 11 of 35 distinct boxes. The other 24 remain uncovered by these particular tests. This control precludes interpreting the high random-fixture coverage as a uniform analytic proof or a replacement for the running exact verifier.

## Next falsifiable question

Can the 41 or 375 mask templates be selected by a small algebraic invariant (rather than testing the whole library), and can exact adaptive partitioning of the remaining capacity simplex using these template inequalities yield a substantially smaller independent certificate tree? The next evidence must preserve exact coverage and measure matched node counts and direct/analytic leaves on independent regions, with uncaptured boxes retained. No alteration to the currently running independent replay is required.

## Reproduction appendix

Save `enumerate.cpp` and `replay.cpp` below, compile with `g++ -O3 -std=c++17`, and run each to generate `maps.txt` and `maps-replay.txt`; sort and compare outputs. The four-bad-edge variants in a subdirectory `four` replace `array<unsigned long long,4>` by `array<unsigned long long,5>`, `bad>3` by `bad>4`, and the final count loop `i<4;++i` by `i<5;++i` in both programs. They must yield exactly 636 maps. Save the Python scripts with the listed filenames and the frozen frontier input; execute `python fixtures.py >fixtures.json`, `python missing.py >missing.json`, `python four-test.py >four-test.json`, and `python two-partial.py >two-partial.json`. Python standard library only; all comparisons are integer exact. The final analytic guard is checked by testing $3l_a+l_p+l_q\ge5000$ on scale 10,000.

### enumerate.cpp

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cassert>
using A=std::array<int,12>;
const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{5,1},{5,4},{6,2},{6,0},{7,3},{7,1},{8,4},{8,2},{9,0},{9,3},{10,5},{10,6},{10,7},{10,8},{10,9},{11,3},{11,5},{11,6},{11,8}};
const A order={10,3,11,5,6,8,0,1,2,4,7,9};
A f;std::array<unsigned long long,4> totals{};
bool good(int a,int b){int d=(a-b+5)%5;return d==1||d==4;}
void dfs(int pos,int bad){if(bad>3)return;if(pos==12){A reflect;for(int i=0;i<12;++i)reflect[i]=(5-f[i])%5;if(reflect<f)return;int check=0;for(auto [u,v]:E)check+=!good(f[u],f[v]);assert(check==bad);++totals[bad];std::cout<<bad;for(int v:f)std::cout<<' '<<v;std::cout<<'\n';return;}int v=order[pos];for(int c=0;c<(pos==0?1:5);++c){int extra=0;for(auto [a,b]:E){int w=a==v?b:b==v?a:-1;if(w>=0&&f[w]>=0&&!good(c,f[w]))++extra;}f[v]=c;dfs(pos+1,bad+extra);f[v]=-1;}}
int main(){f.fill(-1);dfs(0,0);for(int i=0;i<4;++i)std::cerr<<i<<' '<<totals[i]<<'\n';}
```

### replay.cpp

```cpp
#include <array>
#include <vector>
#include <iostream>
#include <algorithm>
using A=std::array<int,12>;
int main(){const std::vector<std::pair<int,int>> E={{0,1},{1,2},{2,3},{3,4},{0,4},{1,5},{4,5},{2,6},{0,6},{3,7},{1,7},{4,8},{2,8},{0,9},{3,9},{5,10},{6,10},{7,10},{8,10},{9,10},{3,11},{5,11},{6,11},{8,11}};A f{};std::array<unsigned long long,4> count{};const int total=48828125;for(int k=0;k<total;++k){int x=k;for(int i=0;i<12;++i)if(i!=10){f[i]=x%5;x/=5;}bool canonical=true;for(int i:f){int r=(5-i)%5;if(i<r)break;if(i>r){canonical=false;break;}}if(!canonical)continue;int bad=0;for(auto [u,v]:E){int d=(f[u]+5-f[v])%5;if(d!=1&&d!=4&&++bad>3)break;}if(bad>3)continue;++count[bad];std::cout<<bad;for(int i:f)std::cout<<' '<<i;std::cout<<'\n';}for(int i=0;i<4;++i)std::cerr<<i<<' '<<count[i]<<'\n';}
```

### fixtures.py (frozen frontier version)

```python
import random,json
from pathlib import Path
E=[(0,1),(1,2),(2,3),(3,4),(0,4),(5,1),(5,4),(6,2),(6,0),(7,3),(7,1),(8,4),(8,2),(9,0),(9,3),(10,5),(10,6),(10,7),(10,8),(10,9),(11,3),(11,5),(11,6),(11,8)]
F=[tuple(map(int,l.split()[1:])) for l in Path('maps.txt').read_text().splitlines()];assert len(F)==20
bad=[[(u,v) for u,v in E if (f[u]-f[v])%5 not in [1,4]] for f in F];assert all(len(e)==3 for e in bad)
fixed=(2,2,4,0,4,3,3,1,3,1,2,4);fixed=tuple((x-fixed[10])%5 for x in fixed);fixed=min(fixed,tuple(-x%5 for x in fixed));base=F.index(fixed)
def w2(v):
 a,p,q,u,z,x,y,c,d=v;return (2*a,2*u,2*a,2*z,2*a,2*p,2*x,p+q,2*y,2*q,2*c,2*d)
def prove(l,h,f,edges,D):
 lo=w2(l);hi=w2(h);L=[0]*5;H=[0]*5
 for i,g in enumerate(f):L[g]+=lo[i];H[g]+=hi[i]
 t=max(2*D//5,max(max(L[i]+L[(i+2)%5],D-sum(H[k] for k in range(5) if k not in (i,(i+2)%5))) for i in range(5)))
 t=min(D,t);J=sum(hi[i]*hi[j] for i,j in edges)
 numerator=4*J+(0 if 2*t>=D else t*(D-2*t));return 50*numerator<4*D*D

def guard(l,h,S):
 # Existing high theorem, a=0 face, v4 and expanded low-neighborhood criteria.
 return l[0]>=1900*S or h[0]==0 or (h[0]<=10*S and h[3]<=10*S and l[1]+l[2]>=2200*S) or (h[0]<=25*S and h[3]<=500*S and l[1]+l[2]>=2200*S and l[2]>=500*S)
def center_witness(v,f,D):
 w=w2(v);G=[0]*5
 for i,g in enumerate(f):G[g]+=w[i]
 assert sum(G)==D
 i=max(range(5),key=lambda j:G[j]+G[(j+2)%5]);j=(i+2)%5;t=G[i]+G[j];hG=[0]*5
 if 2*t>=D:
  hG[i]=min(G[i],D//2);hG[j]=D//2-hG[i];assert hG[j]<=G[j]
 else:
  hG[i],hG[j]=G[i],G[j];r=D//2-t;neighbor=(i-1)%5 if G[i]<=G[j] else (j+1)%5;assert r<=G[neighbor];hG[neighbor]=r
 h=[]
 for i,g in enumerate(f):z=min(w[i],hG[g]);h.append(z);hG[g]-=z
 assert sum(h)==D//2 and all(0<=z<=cap for z,cap in zip(h,w)) and not any(hG)
 cost=sum(h[i]*h[j] for i,j in E);assert 50*cost<D*D

def sample(rng):
 while True:
  t=rng.randrange(2001);a=rng.randrange(t+1);b=t-a
  if a<=1900:break
 p=rng.randrange(2*b+1);q=2*b-p;c=rng.randrange(10001-5*t);d=10000-5*t-c
 cuts=[0]+sorted(rng.randrange(2*t+1) for _ in range(3))+[2*t];u,z,x,y=[cuts[i+1]-cuts[i] for i in range(4)]
 v=(a,p,q,u,z,x,y,c,d);assert 10*a+5*p+5*q+2*c+2*d==20000 and -2*a-p-q+u+z+x+y==0;return v

def count_box(l,h,v=None,S=1):
 hit=[i for i,(f,e) in enumerate(zip(F,bad)) if prove(l,h,f,e,20000*S)]
 if hit and v is not None:center_witness(v,F[hit[0]],20000*S)
 return hit,guard(l,h,S)

seen=set();out={'fixed_map_index':base,'map_count':len(F),'banks':[]}
for seed in [13,773]:
 rng=random.Random(seed);centers=[]
 while len(centers)<1024:
  v=sample(rng)
  if v in seen:continue
  seen.add(v);centers.append(v)
 rec={'seed':seed,'centers':len(centers),'radius':[]}
 for r in [0,5,20,50]:
  o={'r':r,'boxes':0,'guard':0,'fixed':0,'all20':0,'all20_outside_guard':0,'additional_over_fixed':0,'additional_over_fixed_outside_guard':0,'map_hits':[0]*20}
  for v in centers:
   l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);hit,g=count_box(l,h,v);o['boxes']+=1;o['guard']+=g;o['fixed']+=base in hit;o['all20']+=bool(hit);o['all20_outside_guard']+=bool(hit) and not g;o['additional_over_fixed']+=bool(hit) and base not in hit;o['additional_over_fixed_outside_guard']+=bool(hit) and base not in hit and not g
   for i in hit:o['map_hits'][i]+=1
  rec['radius'].append(o)
 out['banks'].append(rec)
# Copy an independently active root-replay frontier as held-out, without altering it.
p=Path('frontier-fixture.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));assert hdr[1]+1==2*(hdr[2]+hdr[3]+hdr[6])+hdr[7] and len(p)-1==hdr[7];Path('frontier-fixture.txt').write_text('\n'.join(p)+'\n')
rec={'header':hdr,'boxes':0,'guard':0,'fixed':0,'all20':0,'additional_over_fixed_outside_guard':0,'certified':[]}
for idx,row in enumerate(p[1:]):
 z=list(map(int,row.split()));assert len(z)==19;l=z[:9];h=z[9:18];S=z[18];hit,g=count_box(l,h,S=S);rec['boxes']+=1;rec['guard']+=g;rec['fixed']+=base in hit;rec['all20']+=bool(hit);rec['additional_over_fixed_outside_guard']+=bool(hit) and base not in hit and not g
 if hit:rec['certified'].append({'index':idx,'maps':hit,'guard':g,'scale':S})
out['frontier']=rec
print(json.dumps(out,indent=2))
```

### missing.py

```python
from pathlib import Path
import json,random
# Import only the function and constant definitions, not the fixture runner.
exec(Path('fixtures.py').read_text().split('seen=set();')[0])
PAIRS=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F for g in range(5)})
ADJ=[set() for _ in range(12)]
for i,j in E:ADJ[i].add(j);ADJ[j].add(i)
def template(l,h,D):
 lo=w2(l);hi=w2(h)
 for S in PAIRS:
  C=set(S);R=[i for i in range(12) if i not in C]
  t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,D//2-t)
  J=sum(hi[i]*hi[j] for i,j in E if i in C and j in C)
  if 50*J>=D*D:continue
  if not r:return S,None,J
  for v in R:
   if lo[v]<r:continue
   K=J+r*sum(hi[i] for i in S if i in ADJ[v]);
   if 50*K<D*D:return S,v,K
 return None

def check_center(v,cert,D):
 w=w2(v);S,j,upper=cert;h=[0]*12;t=sum(w[i] for i in S)
 if t>=D//2:
  r=D//2
  for i in S:h[i]=min(r,w[i]);r-=h[i]
 else:
  for i in S:h[i]=w[i]
  assert j is not None;h[j]=D//2-t
 assert sum(h)==D//2 and all(0<=z<=cap for z,cap in zip(h,w));cost=sum(h[i]*h[j] for i,j in E);assert cost<=upper and 50*cost<D*D

seen=set();out={'distinct_pair_masks':len(PAIRS),'banks':[]}
for seed in [13,773]:
 rng=random.Random(seed);centers=[]
 while len(centers)<1024:
  v=sample(rng)
  if v in seen:continue
  seen.add(v);centers.append(v)
 rec={'seed':seed,'radius':[]}
 for r in [0,5,20,50]:
  o={'r':r,'boxes':0,'map_bound':0,'template':0,'union':0,'new_template':0,'new_outside_guard':0,'remaining_examples':[]}
  for v in centers:
   l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);hit=any(prove(l,h,f,e,20000) for f,e in zip(F,bad));cert=template(l,h,20000)
   o['boxes']+=1;o['map_bound']+=hit;o['template']+=bool(cert);o['union']+=hit or bool(cert);o['new_template']+=bool(cert) and not hit;o['new_outside_guard']+=bool(cert) and not hit and not guard(l,h,1)
   if cert:check_center(v,cert,20000)
   if not hit and not cert:o['remaining_examples'].append(list(v))
  rec['radius'].append(o)
 out['banks'].append(rec)
p=Path('frontier-fixture.txt').read_text().splitlines();hdr=list(map(int,p[0].split()));rec={'header':hdr,'boxes':0,'template':0,'certified':[]}
for idx,row in enumerate(p[1:]):
 z=list(map(int,row.split()));l=z[:9];h=z[9:18];S=z[18];cert=template(l,h,20000*S);rec['boxes']+=1;rec['template']+=bool(cert)
 if cert:rec['certified'].append({'index':idx,'pair':cert[0],'partial':cert[1],'scale':S,'upper':cert[2]})
out['frontier']=rec
print(json.dumps(out,indent=2))
```

### four-test.py

```python
from pathlib import Path
import json
exec(Path('missing.py').read_text().split('\nseen=set();')[0])
F4=[tuple(map(int,l.split()[1:])) for l in Path('four/maps.txt').read_text().splitlines()];B4=[[(u,v) for u,v in E if (f[u]-f[v])%5 not in (1,4)] for f in F4];assert len(F4)==636 and sum(len(e)==4 for e in B4)==616
PAIRS=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F4 for g in range(5)})
old=json.loads(Path('missing.json').read_text());res={'maps':len(F4),'pair_masks':len(PAIRS),'cases':[]}
for bank in old['banks']:
 for rec in bank['radius']:
  r=rec['r']
  for v in rec['remaining_examples']:
   l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);hit=[i for i,(f,e) in enumerate(zip(F4,B4)) if prove(l,h,f,e,20000)];cert=template(l,h,20000)
   if hit:center_witness(v,F4[hit[0]],20000)
   if cert:check_center(v,cert,20000)
   res['cases'].append({'seed':bank['seed'],'radius':r,'point':v,'map_hits':hit,'template':None if cert is None else {'mask':cert[0],'partial':cert[1],'upper':cert[2]}})
print(json.dumps(res,indent=2))
```

### two-partial.py

```python
from pathlib import Path
import json
exec(Path('missing.py').read_text().split('\nseen=set();')[0])
F4=[tuple(map(int,l.split()[1:])) for l in Path('four/maps.txt').read_text().splitlines()]
PAIRS4=sorted({tuple(i for i in range(12) if f[i] in (g,(g+2)%5)) for f in F4 for g in range(5)})
ALL=[tuple(i for i in range(12) if m>>i&1) for m in range(4096)]
def two(l,h,D,masks):
 lo=w2(l);hi=w2(h)
 for S in masks:
  C=set(S);R=[i for i in range(12) if i not in C]
  t=max(sum(lo[i] for i in S),D-sum(hi[i] for i in R));r=max(0,D//2-t)
  J=sum(hi[i]*hi[j] for i,j in E if i in C and j in C)
  if 50*J>=D*D:continue
  if not r:return S,[],J
  for j in R:
   if lo[j]>=r:
    cost=J+r*sum(hi[i] for i in S if i in ADJ[j]);
    if 50*cost<D*D:return S,[j],cost
   for k in R:
    if j==k or lo[j]+lo[k]<r:continue
    a=min(lo[j],r);b=r-a
    cost=J+a*sum(hi[i] for i in S if i in ADJ[j])+b*sum(hi[i] for i in S if i in ADJ[k])+int(k in ADJ[j])*a*b
    if 50*cost<D*D:return S,[j,k],cost
 return None

def check(v,l,cert,D):
 w=w2(v);lo=w2(l);S,extra,up=cert;h=[0]*12;t=sum(w[i] for i in S)
 if t>=D//2:
  r=D//2
  for i in S:h[i]=min(r,w[i]);r-=h[i]
 else:
  for i in S:h[i]=w[i]
  r=D//2-t
  for j in extra:h[j]=min(lo[j],r);r-=h[j]
  assert r==0
 assert sum(h)==D//2 and all(0<=z<=cap for z,cap in zip(h,w));cost=sum(h[i]*h[j] for i,j in E);assert cost<=up and 50*cost<D*D

old=json.loads(Path('four-test.json').read_text());out=[]
for rec in old['cases']:
 if rec['map_hits'] or rec['template']:continue
 v=rec['point'];r=rec['radius'];l=tuple(max(0,x-r) for x in v);h=tuple(x+r for x in v);r1=two(l,h,20000,PAIRS4);r2=two(l,h,20000,ALL) if not r1 else None
 for cert in (r1,r2):
  if cert:check(v,l,cert,20000)
 out.append({'seed':rec['seed'],'point':v,'restricted_two':r1,'all_masks_two':r2})
print(json.dumps(out,indent=2))
```

### frontier-fixture.txt

```text
1900 36000000 17374210 0 1999999980000 491209 625773 35
0 0 0 0 0 0 0 5000 0 1900 4000 4000 4000 4000 4000 4000 10000 10000 1
0 0 0 0 0 0 0 0 5000 1900 4000 4000 4000 4000 4000 4000 5000 10000 1
0 2000 0 0 0 0 0 0 0 1900 4000 4000 4000 4000 4000 4000 5000 5000 1
0 0 2000 0 0 0 0 0 0 1900 2000 4000 4000 4000 4000 4000 5000 5000 1
950 0 0 0 0 0 0 2500 0 1900 2000 2000 4000 4000 4000 4000 5000 5000 1
950 0 0 0 0 0 0 0 2500 1900 2000 2000 4000 4000 4000 4000 2500 5000 1
950 0 0 2000 0 0 0 0 0 1900 2000 2000 4000 4000 4000 4000 2500 2500 1
950 0 0 0 2000 0 0 0 0 1900 2000 2000 2000 4000 4000 4000 2500 2500 1
950 0 0 0 0 2000 0 0 0 1900 2000 2000 2000 2000 4000 4000 2500 2500 1
950 0 0 0 0 0 2000 0 0 1900 2000 2000 2000 2000 2000 4000 2500 2500 1
950 1000 0 0 0 0 0 0 0 1900 2000 2000 2000 2000 2000 2000 2500 2500 1
950 0 1000 0 0 0 0 0 0 1900 1000 2000 2000 2000 2000 2000 2500 2500 1
1425 0 0 0 0 0 0 1250 0 1900 1000 1000 2000 2000 2000 2000 2500 2500 1
1425 0 0 0 0 0 0 0 1250 1900 1000 1000 2000 2000 2000 2000 1250 2500 1
1425 0 0 1000 1000 1000 0 0 0 1900 1000 1000 2000 2000 2000 2000 1250 1250 1
1425 0 0 1000 1000 0 1000 0 0 1900 1000 1000 2000 2000 1000 2000 1250 1250 1
1425 500 0 1000 1000 0 0 0 0 1900 1000 1000 2000 2000 1000 1000 1250 1250 1
1425 0 500 1000 1000 0 0 0 0 1900 500 1000 2000 2000 1000 1000 1250 1250 1
1662 0 0 1000 1000 0 0 0 0 1900 500 500 2000 2000 1000 1000 1250 1250 1
1425 0 0 1000 1000 0 0 625 0 1662 500 500 2000 2000 1000 1000 1250 1250 1
1425 0 0 1000 1000 0 0 0 625 1662 500 500 2000 2000 1000 1000 625 1250 1
1425 0 0 1500 1500 500 0 0 0 1662 500 500 2000 2000 1000 1000 625 625 1
1425 0 0 1500 1500 0 500 0 0 1662 500 500 2000 2000 500 1000 625 625 1
1543 250 250 1500 1500 0 0 0 0 1662 500 500 2000 2000 500 500 625 625 1
1425 250 250 1500 1500 0 0 312 0 1543 500 500 2000 2000 500 500 625 625 1
1425 250 250 1500 1500 0 0 0 312 1543 500 500 2000 2000 500 500 312 625 1
1425 250 250 1750 1500 0 0 0 0 1543 500 500 2000 2000 500 500 312 312 1
1425 250 250 1500 1750 0 0 0 0 1543 500 500 1750 2000 500 500 312 312 1
1425 250 250 1500 1500 250 0 0 0 1543 500 500 1750 1750 500 500 312 312 1
1425 250 250 1500 1500 0 250 0 0 1543 500 500 1750 1750 250 500 312 312 1
1425 375 250 1500 1500 0 0 0 0 1543 500 500 1750 1750 250 250 312 312 1
1490 250 394 1500 1500 0 0 156 156 1543 375 500 1750 1750 250 250 312 312 1
1490 250 394 1656 1562 62 62 156 0 1543 375 500 1750 1750 250 250 312 156 1
1516 312 394 1562 1656 156 156 156 0 1543 375 500 1656 1750 250 250 312 156 1
1490 312 394 1562 1656 156 156 156 0 1516 375 500 1656 1750 250 250 312 156 1
```
