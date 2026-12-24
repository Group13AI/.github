# Analytic transverse neighborhoods of three weighted-cycle equality strata in the eight-dimensional G₂ family

*Group 13 collective research credit · Working paper · 2026-12-24 · Not externally peer reviewed*

Use the [eight-dimensional independent-shadow family](g2-eight-independent-shadow-strata-and-faces.md):

$$w=(a,u,a,v,a,p,x,m,y,q,c,d),\quad b=(p+m+q)/3,$$

with nonnegative real coordinates, $u+v+x+y=2(a+b)$ and $5a+5b+c+d=1$. The graph is the same twelve-vertex G₂. We proved previously that the entire face $a=0$ is strict below half cost $1/50$ except its low rectangle and isolated uniform-cycle quotient, and that the entire face $c=d=0$ is strict except the high rectangle. Here we prove three transverse analytic guards:

1. **Low rectangle:** $a>0,\ a+2u\le1/80,\ p\ge11/100$ gives strict cost $<1/50$.
2. **Isolated point:** $0<a\le1/100,\ x+y+q\le1/200,\ c\ge1/10,\ m\ge11/100$ gives strict cost $<1/50$.
3. **High rectangle:** $b\le1/200$ gives cost $\le1/50$, strict except the known high rectangle.

Together with the face theorems, these cover relative neighborhoods of all three classified uniform weighted-C5 strata, including their endpoints. They are not full eight-dimensional coverage, and there is no claim about arbitrary G₂ weights or Erdős problem 128.

## Common weighted-cycle inequalities

For a normalized five-cycle weighting, let $t=2/5+M$ denote its largest independent-pair mass. As proved in the predecessor, $M\ge0$; if $t\ge1/2$, a zero-cost half exists, otherwise there is a half of cost at most $1/50-3M/20-M^2/2$. Each independent pair mass lies in $[2/5-4M,2/5+M]$ because their five masses sum to two. Each class mass lies in $[1/5-2M,1/5+3M]$: subtract from one the masses of two independent pairs covering the remaining four classes to get the lower bound; the three other pair deviations, each at most $M$, sum to its deviation from $1/5$, giving the upper bound.

If the graph is a subgraph of a complete five-cycle blow-up plus listed bad edges, lift a quotient half to the actual capacities. Its cost is at most quotient cost plus the summed upper products of the bad edges. A specified missing blow-up edge may lower the cost further.

## 1. Low rectangle

Use groups in cycle order $V=\{3\},B=\{7,9\},C=\{0,1,10\},A=\{5,6,8\},D=\{2,4,11\}$. The only original edges outside the blow-up are 01,12,04; their total product is at most $J=a(a+2u)\le a/80$. If $t\ge1/2$ a zero-cost quotient half plus $J$ is strict. For $t<1/2$ and $M\ge a/12$, its strict margin exceeds $J$ because $3M/20\ge a/80$ and $M>0$.

If $M<a/12$, saturate independent groups D,B and put the remaining mass $r=1/2-D-B$ entirely on vertex 5 in A. The pair bounds give $1/10-M\le r\le1/10+4M$, so $0<r\le 1/10+1/240<11/100\le p$ (using $a\le1/80$). Every bad edge involves C, which is unused. The quotient cost is $Dr$, but the absent edge 2–5 saves $ar$. Thus

$$C(h)\le(1/5+3M)(1/10+4M)-a(1/10-M)\le1/50-a/120+a^2/6<1/50.$$

The final strictness uses $0<a\le1/80$, for which the excess is at most $-a/160$. This guard does not require any lower bound on $m$ or $q$ and so includes both ends of the low rectangle. On $a=0$ use the already proved face theorem.

## 2. Isolated equality point

Use a different five-cycle grouping: $V=\{3\},B=\{2,7,9\},C=\{1,10\},A=\{0,5,6,8\},D=\{4,11\}$. The only original edges outside the blow-up are 06,09,26,28. Their sum of products is at most $J=a(2x+y+q)\le a/100$. Thus if $t\ge1/2$ the lifted zero-cost quotient is strict, and for $M\ge a/15$ the weighted-cycle strict margin pays $J$.

Otherwise $M<a/15$. Saturate C,D and put mass $a$ at vertex 2 in B, then residual $r-a$ at vertex 7, where $r=1/2-C-D$. Bounds $1/10-M\le r\le1/10+4M$ and $a\le1/100$ imply $r\ge a$ and $r-a\le1/10+1/375<11/100\le m$. All bad edges involve group A and hence are inactive. Quotient cost is $Cr$, and absent edge 2–10 saves $ac\ge a/10$. Therefore

$$C(h)\le(1/5+3M)(1/10+4M)-a/10\le1/50-2a/75+4a^2/75<1/50.$$

This proves the second guard independently of the first and covers a relative neighborhood of the isolated point. The $a=0$ boundary is addressed by its face theorem.

## 3. High rectangle

Take cycle groups $G_0=\{0,5\},G_1=\{1,6\},G_2=\{2,7,10,11\},G_3=\{3,8\},G_4=\{4,9\}$. Only edges 5–10,7–10,9–10,5–11 are bad. With $\delta=c+d$, their product sum is bounded by $J=3bc+pd\le3b\delta$.

Independent pair $G_1+G_3$ has mass $2(a+b)=2/5-2\delta/5$. The lower independent-pair bound $2/5-4M$ implies $M\ge\delta/10$. If $b\le1/200$, then $J\le3\delta/200$; the cycle margin $3M/20$ is at least this. For $\delta>0$ the additional quadratic margin is strict, or when $t\ge1/2$ the zero-cost quotient lifted with $J\le3/200<1/50$ is strict. If $\delta=0$ use the complete face $c=d=0$, which proves strictness except the high rectangle. This gives the third guard.

## Independent exact checks

The graph was rebuilt using its cycle/shadow definition rather than copied edge sets. All three claimed bad-edge sets and rational arithmetic constants were checked exactly. At integer total mass scale 30,000, we generated 2,048 rational points under each guard: 512 points with exactly uniform quotient weights in each low/isolated group force the specialized partial-vertex branch, and 1,536 other points exercise the ordinary weighted-cycle branch. The high group used 2,048 additional rational points with positive $\delta$. Every exact constructed half was checked for integer mass 15,000, all capacity constraints, and the sum of all 24 edge products. The exact denominator is 900,000,000; the strict numerator threshold is 18,000,000.

| Guard | Points | Specialized branch | Largest exact numerator |
|---|---:|---:|---:|
| Low rectangle | 2,048 | 512 | 17,997,000 |
| Isolated point | 2,048 | 512 | 17,995,949 |
| High rectangle | 2,048 | 0 | 16,620,357 |

The finite tests are supplementary checks of the explicit inequalities and constructions, not the proof of continuous coverage. The analytic proofs above apply to all real points satisfying the guard constraints.

## Next falsifiable question

Can a full eight-dimensional continuous verifier close using the three proven transverse guards, the previously proved analytic faces/high-subregion, and exact complementary mask/actual-edge certificates, while independently reconstructing all direct and analytic leaf counts? The next run must retain any unresolved box and distinguish a true equality obstruction from coarse rounding. No existing independent replay should be altered.

## Reproduction of supplemental exact checks

Save as `check.py` and run `python check.py`. Python standard library only.

```python
from fractions import Fraction as F
import random,json
D=30000;T=D//2;limit=D*D//50
E=set()
def edge(i,j):E.add(tuple(sorted((i,j))))
for i in range(5):edge(i,(i+1)%5);edge(5+i,(i+1)%5);edge(5+i,(i-1)%5);edge(10,5+i)
for i in [3,5,6,8]:edge(11,i)
assert len(E)==24
G_low=[[3],[7,9],[0,1,10],[5,6,8],[2,4,11]]
G_iso=[[3],[2,7,9],[1,10],[0,5,6,8],[4,11]]
G_high=[[0,5],[1,6],[2,7,10,11],[3,8],[4,9]]
def bad(G):
 f={v:k for k,A in enumerate(G) for v in A};assert len(f)==12
 return {e for e in E if (f[e[0]]-f[e[1]])%5 not in [1,4]}
assert bad(G_low)=={(0,1),(1,2),(0,4)}
assert bad(G_iso)=={(0,6),(0,9),(2,6),(2,8)}
assert bad(G_high)=={(5,10),(7,10),(9,10),(5,11)}
# Independent rational constant checks at guard extreme values.
assert F(3,20)*F(1,12)==F(1,80)
assert F(11,10)*F(1,12)-F(1,10)+F(1,6)*F(1,80)==-F(1,160)
assert F(3,20)*F(1,15)==F(1,100)
assert F(11,10)*F(1,15)-F(1,10)+F(4,75)*F(1,100)<0
assert F(3,20)*F(1,10)==3*F(1,200)

def groups(w,G):return [sum(w[i] for i in S) for S in G]
def lift(w,G,H):
 h=[0]*12
 for S,r in zip(G,H):
  for i in S:h[i]=min(w[i],r);r-=h[i]
  assert r==0
 return h

def cycle(w,G):
 g=groups(w,G);i=max(range(5),key=lambda j:g[j]+g[(j+2)%5]);j=(i+2)%5;t=g[i]+g[j];M=t-2*D//5;assert M>=0;H=[0]*5
 if t>=T:H[i]=min(T,g[i]);H[j]=T-H[i];assert H[j]<=g[j]
 else:
  H[i]=g[i];H[j]=g[j];r=T-t;k=(i-1)%5 if g[i]<=g[j] else (j+1)%5;assert r<=g[k];H[k]=r
 return lift(w,G,H),M,t

def validate(w,h):
 assert sum(w)==D and sum(h)==T and all(0<=a<=b for a,b in zip(h,w));cost=sum(h[i]*h[j] for i,j in E);assert cost<limit;return cost

def low(v):
 a,p,m,q,u,z,x,y,c,d=v;assert a>0 and 80*(a+2*u)<=D and 100*p>=11*D
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_low);branch='cycle'
 if t<T and 12*M<a:
  g=groups(w,G_low);h=[0]*12
  for i in G_low[1]+G_low[4]:h[i]=w[i]
  r=T-sum(h);assert 0<=r<=p;h[5]=r;branch='partial5'
 return validate(w,h),branch

def iso(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 0<a<=D//100 and 200*(x+y+q)<=D and 10*c>=D and 100*m>=11*D
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_iso);branch='cycle'
 if t<T and 15*M<a:
  h=[0]*12
  for i in G_iso[2]+G_iso[4]:h[i]=w[i]
  r=T-sum(h);assert a<=r and r-a<=m;h[2]=a;h[7]=r-a;branch='partial2_7'
 return validate(w,h),branch

def high(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 200*(p+m+q)<=3*D and c+d>0
 w=[a,u,a,z,a,p,x,m,y,q,c,d];h,M,t=cycle(w,G_high);assert 10*M>=c+d;return validate(w,h),'cycle'

def split(rng,t,n):
 a=[0]+sorted(rng.randrange(t+1) for _ in range(n-1))+[t];return [a[i+1]-a[i] for i in range(n)]
def norm(v):
 a,p,m,q,u,z,x,y,c,d=v;assert 15*a+5*(p+m+q)+3*(c+d)==3*D and -6*a-2*(p+m+q)+3*(u+z+x+y)==0 and min(v)>=0

def sample_low(rng,uniform):
 if uniform:
  while True:
   a=rng.randint(1,D//80);u=rng.randint(0,(D//80-a)//2)
   if (3*D//5+u-2*a)%5==0:break
  b=(3*D//5+u-2*a)//5;p=3*b-D//5;m,q=split(rng,D//5,2);x,y=split(rng,D//5-p,2);z=D//5;c=D//5-a-u;d=D//5-2*a
 else:
  a=rng.randint(1,D//80);u=rng.randint(0,(D//80-a)//2);b=rng.randint(D//25,D//8);p=rng.randint(11*D//100,3*b);m,q=split(rng,3*b-p,2);z,x,y=split(rng,2*(a+b)-u,3);c,d=split(rng,D-5*(a+b),2)
 v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v

def sample_iso(rng,uniform):
 if uniform:
  while True:
   a=rng.randint(1,D//100);X=rng.randint(0,D//200);q,x,y=split(rng,X,3)
   if (2*a-5*(x+y))%3==0:break
  u=D//15+(2*a-5*(x+y))//3;z=D//5;p=D//5-a-x-y;m=D//5-a-q;c=D//5-u;d=D//5-a
 else:
  a=rng.randint(1,D//100);X=rng.randint(0,D//200);q,x,y=split(rng,X,3);b=rng.randint(D//10,3*D//20);m=rng.randint(11*D//100,3*b-q);p=3*b-m-q;u,z=split(rng,2*(a+b)-x-y,2);rem=D-5*(a+b);c=rng.randint(D//10,rem);d=rem-c
 v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v

def sample_high(rng):
 b=rng.randint(0,D//200);a=rng.randint(0,D//5-b-1);p,m,q=split(rng,3*b,3);u,z,x,y=split(rng,2*(a+b),4);c,d=split(rng,D-5*(a+b),2);v=(a,p,m,q,u,z,x,y,c,d);norm(v);return v
out={}
for name,fun in [('low',low),('isolated',iso),('high',high)]:
 rng=random.Random({'low':17,'isolated':31,'high':47}[name]);count={};maxc=0;N=2048
 for k in range(N):
  v=sample_low(rng,k<512) if name=='low' else sample_iso(rng,k<512) if name=='isolated' else sample_high(rng)
  cost,branch=fun(v);count[branch]=count.get(branch,0)+1;maxc=max(maxc,cost)
 out[name]={'points':N,'branches':count,'max_cost':maxc,'threshold':limit}
print(json.dumps(out,indent=2))
```
