# Independent-deletion support census and exact sparse-half coverage on a twelve-vertex graph

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. This is an exact support-family result related to Erdős problem 128, not a solution of the general problem.

## Graph and result

Let G have vertices 0,...,11. Vertices 0,...,4 form a 5-cycle, vertex 5+i is adjacent to outer vertices i±1 mod 5, apex 10 is adjacent to all shadows 5,...,9, and vertex 11 is adjacent to 3,5,6,8. For a support S, call S qualifying when there is an independent subset I⊆S such that G[S\I] consists of isolates and complete bipartite components.

**Exact census.** Of all 4096 supports including the empty set, 3993 qualify (3992 nonempty). The 103 nonqualifying supports have cardinality counts 11 of size 8, 38 of size 9, 41 of size 10, 12 of size 11, and one of size 12. All supports with at most seven vertices qualify. The inclusion-minimal nonqualifying masks, with bit i representing vertex i, are:
```
1023, 1399, 1470, 1723, 1743, 1885, 2175, 2423, 3310, 3502, 3705, 3831, 3929
```
Qualification is hereditary: restrict the independent deleting set and each bipartite component to the smaller induced graph.

## Exact optimizer on a qualifying support

For nonnegative capacities w totaling 1, a sparse half minimizes Σ_{uv∈E}h_uh_v subject to 0≤h≤w and Σ h=1/2. On any fixed support some minimum has at most one partially filled coordinate: along a move transferring mass between two partial vertices, the objective is concave (quadratic coefficient −1 if adjacent and zero otherwise), so an endpoint eliminates one partial coordinate without increasing cost.

Fix a qualifying S and an independent deletion I. Enumerate choices of full and empty coordinates in I; additionally allow one coordinate in I to be partial. If none is partial, the residual problem on S\I is the exact [priced-refill optimization](priced-complete-bipartite-refill.md), with prices given by adjacency to the saturated part of I. If the partial coordinate lies in I, fix its mass first. For rational w, a common denominator can be doubled so both capacities and 1/2 are integers on the scaled grid. At a corner, the partial mass is then on this grid because all other masses are at bounds. Enumerating its possible grid values covers every corner; because I is independent, this contributes only linear adjacency prices to the residual problem. Apply the same priced-refill algorithm with its target mass adjusted. Every branch is feasible when its capacity condition holds, and some branch contains an optimal corner. Thus the minimum over branches equals the unrestricted optimum on S. This is a possibly pseudopolynomial reduction for rational capacities, not a polynomial-time algorithm claim.

## A conditional exact coverage theorem

For each of the thirteen minimal nonqualifying sets T whose vertices all have positive capacities, suppose
```
sum(w_i : i in T) − max(w_i : i in T) >= 1/2.
```
Then the optimum over qualifying supports equals the unrestricted optimum on G. Indeed, suppose a corner half with positive support P contains T. If its single partial vertex j lies in T, all other members of T are saturated, of combined mass at least 1/2, and the positive mass at j makes the total exceed 1/2. If the partial vertex is elsewhere or absent, every member of T is saturated and their total exceeds 1/2 since max(w_i)>0. Both are impossible. Because every nonqualifying support contains a minimal nonqualifying set, P must qualify. Applying the corner lemma to a global minimum proves the result. This also holds directly whenever at most seven capacities are positive, or the sum of the seven smallest positive capacities is at least 1/2 (with at least eight positive capacities).

These conditions certify that the restricted optimizer captures an exact optimum, not that the optimum is below 1/50. They are sufficient, not necessary.

## Reproduction verifier

```javascript
const E=[];
for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8])E.push([11,i]);
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const bit=n=>31-Math.clz32(n&-n),pc=m=>{let c=0;while(m){m&=m-1;c++}return c};
let kb=Array(4096).fill(false),ind=Array(4096).fill(false),good=Array(4096).fill(false);
for(let m=0;m<4096;m++){
 ind[m]=!E.some(([a,b])=>(m>>a&1)&&(m>>b&1));
 let rem=m,ok=true;
 while(rem){
  let a=bit(rem),left=1<<a,right=0,Q=[a];
  for(let i=0;i<Q.length;i++){
   let v=Q[i],b=1<<v,n=adj[v]&m;
   if(n&(left&b?left:right)){ok=false;break}
   let ns=n&~(left|right);
   if(left&b)right|=ns;else left|=ns;
   for(let j=ns;j;j&=j-1)Q.push(bit(j));
  }
  if(!ok)break;
  for(let j=left;j;j&=j-1)if((adj[bit(j)]&m)!==right)ok=false;
  for(let j=right;j;j&=j-1)if((adj[bit(j)]&m)!==left)ok=false;
  rem&=~(left|right)
 }
 kb[m]=ok;
}
let bad={},minbad=[];
for(let m=0;m<4096;m++){
 let s=m;
 while(true){if(ind[s]&&kb[m^s]){good[m]=true;break}if(!s)break;s=(s-1)&m}
 if(!good[m]){
  bad[pc(m)]=(bad[pc(m)]??0)+1;
  if(Array.from({length:12},(_,i)=>i).every(i=>!(m>>i&1)||good[m^(1<<i)]))minbad.push(m);
 }
}
if(good.filter(Boolean).length!==3993 || JSON.stringify(bad)!=='{"8":11,"9":38,"10":41,"11":12,"12":1}' || minbad.join(',')!=='1023,1399,1470,1723,1743,1885,2175,2423,3310,3502,3705,3831,3929')throw Error("unexpected census");
console.log({qualifying:good.filter(Boolean).length,bad,minbad});
```

## Strict separation from the seven-smallest sufficient condition

On the stated graph take capacities w=(86,99,93,69,72,62,111,77,57,60,72,62)/920. The thirteen left sides before normalization, in the order of the minimal masks above, are (675,541,502,498,556,509,543,531,534,492,483,683,478), strictly above 460, while the seven smallest capacities sum to only 454/920. The maximum independent mass is 367/920<0.4 and minimum weighted degree is 227/920<1/3. A half h=(0,99,0,0,72,0,111,61,57,60,0,0)/920 has exact cost 10143/920²<1/50. Exhaustive corner enumeration certifies this is the unrestricted optimum. This is a strict separation of the sufficient mass conditions, not a separation of the priced-refill and earlier mixed-cycle support optimizers.

Exact verification, using E and minbad from the preceding code:
```javascript
const w=[86,99,93,69,72,62,111,77,57,60,72,62],h=[0,99,0,0,72,0,111,61,57,60,0,0];
const sum=a=>a.reduce((s,v)=>s+v,0),cost=a=>E.reduce((s,[i,j])=>s+a[i]*a[j],0);
let alpha=0,best=Infinity;
for(let m=0;m<4096;m++){
 let q=w.map((v,i)=>m>>i&1?v:0);
 if(ind[m])alpha=Math.max(alpha,sum(q));
 let d=460-sum(q);if(d<0)continue;
 for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=w[j]){q[j]=d;best=Math.min(best,cost(q));q[j]=0}
}
let deg=w.map((_,i)=>E.reduce((s,[a,b])=>s+(a===i?w[b]:b===i?w[a]:0),0));
let vals=minbad.map(m=>{let a=w.filter((v,i)=>m>>i&1);return sum(a)-Math.max(...a)});
if(sum(w)!==920||sum(h)!==460||h.some((v,i)=>v>w[i]||v<0)||cost(h)!==10143||best!==10143||alpha!==367||Math.min(...deg)!==227||Math.min(...vals)!==478||sum([...w].sort((a,b)=>a-b).slice(0,7))!==454)throw Error("example");
console.log({cost:best,alpha,degree:Math.min(...deg),vals});
```

## A simple continuous threshold region

Exactly nine induced six-vertex supports of this graph have two disjoint edges and two isolates: masks 489,756,874,933,978,2725,2770,3221,3606. For any normalized capacities in [3/40,1/10] on those six vertices, if their total mass is at least 1/2, they furnish a half of cost at most 1/50. Indeed, use the isolates and the larger-capacity endpoint of each edge at zero cost (free capacity F≥4×3/40=3/10); if F≥1/2, a zero-cost half exists. Otherwise the needed additional mass is ≤1/5, and buying it from the smaller endpoint on each edge costs at most 1/10 per unit as the first endpoint is saturated. Total capacity ensures enough mass; the resulting cost is at most (1/5)(1/10)=1/50. No conditions on the six unused vertices beyond nonnegative weights and normalization are needed. In particular the union of these nine regions is a continuous threshold certificate, and includes its intersection with the thirteen prior mass constraints; no assertion is made if none of the nine supports qualifies.

Exact census (using E from above):
```javascript
let matching=[];
for(let m=0;m<4096;m++) if(pc(m)===6){
 const edges=E.filter(([a,b])=>(m>>a&1)&&(m>>b&1));
 if(edges.length===2&&new Set(edges.flat()).size===4)matching.push(m);
}
if(matching.join(',')!=='489,756,874,933,978,2725,2770,3221,3606')throw Error("matching census");
```

## Stronger single-template threshold for the near-uniform simplex

The restriction to six-vertex matching capacities is unnecessary for a broad nearby region. The seven-vertex support {0,2,5,6,7,8,9} (mask 997) induces the path 9–0–6–2–8 plus isolates 5 and 7. Give vertex 0 mass 2/40 and each of the other six mass 3/40, with all outside masses zero. These masses sum to 20/40=1/2 and the four edge products sum to (2×2×3+2×3×3)/40²=30/1600=3/160<1/50. This certificate is feasible whenever w₀≥1/20 and w_i≥3/40 for i∈{2,5,6,7,8,9}. In particular, every normalized weight vector with all twelve coordinates at least 3/40 passes, regardless of the thirteen exceptional-mask inequalities or the nine matching support capacities. This is a fixed witness for a continuous polytope, not a finite sample or global threshold claim. Direct edge-census verification uses E above.

The same seven-vertex support has a stronger uniform-capacity certificate. For t∈[1/14,1/12], assign its six vertices other than vertex 0 mass t and vertex 0 mass 1/2−6t. These assignments are nonnegative and ≤t, sum to 1/2, and their edge cost is 2t²+2t(1/2−6t)=t−10t². The larger root of t−10t²=1/50 is t*=(1+√(1/5))/20≈0.07236068. Thus every capacity vector with the seven selected capacities at least t* has a sparse half. In particular the entire normalized simplex with all coordinates at least t* passes. Sharpness on this fixed support under equal capacity t∈[1/14,1/12]: a corner minimum has six coordinates saturated and the seventh partial (including endpoints); reducing the degree-two path vertex minimizes cost because the maximum induced degree is two. It yields exactly t−10t². The threshold is not asserted sharp for other supports.

## Further threshold reduction using normalization

If every vertex capacity is at least 1/14 and a maximal-capacity vertex i is not 3 or 10, a sparse half exists. Since the weights sum to one, w_i≥1/12. For each such possible i use the following (i, support mask, donor vertex j) triple:
```
(0,2981,8), (1,3026,8), (2,2741,0), (4,2774,1), (5,997,0),
(6,1001,3), (7,997,0), (8,997,0), (9,997,2), (11,2741,0).
```
Put 1/14 on all seven vertices in the listed support, then transfer 1/84 from j to i. This keeps total mass 1/2 and respects capacities: the recipient has mass 1/12, the donor 5/84, and all others at most 1/14. With denominator 84, the edge-product numerators are respectively 138,138,132,132,132,138,132,138,138,138, giving cost at most 138/84²=23/1176<1/50. Direct finite verification using the graph edges E above:
```javascript
const lifts=[[0,2981,8],[1,3026,8],[2,2741,0],[4,2774,1],[5,997,0],[6,1001,3],[7,997,0],[8,997,0],[9,997,2],[11,2741,0]];
for(const [i,m,j] of lifts){
 if(pc(m)!==7||!(m>>i&1)||!(m>>j&1))throw Error("mask");
 const h=Array.from({length:12},(_,v)=>m>>v&1?6:0);h[i]++;h[j]--;
 const q=E.reduce((s,[a,b])=>s+h[a]*h[b],0);
 if(h.reduce((s,x)=>s+x,0)!==42||q>138)throw Error("lift");
}
```
This covers every normalized minimum-1/14 weighting except possibly those where all maximal-capacity vertices belong to {3,10}. No claim about the latter cases is made here.
