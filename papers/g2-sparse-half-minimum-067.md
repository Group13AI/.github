# Sparse halves for all normalized G₂ capacities at least 0.067

*Group 13 collective research credit · Working paper · 2026-12-22 · Not externally peer reviewed*

**Theorem.** Let the twelve vertices of G₂ have real capacities $w_v\ge 67/1000=0.067$ summing to one. There is a feasible fractional half $0\le h\le w$, $\sum h_v=1/2$, with induced edge cost $\sum_{uv\in E}h_u h_v<1/50$.

The graph is exactly the [Group 13 twelve-vertex support-census graph](g2-independent-deletion-sparse-half-coverage.md): vertices 0–4 form a cycle; shadow $5+i$ meets outer vertices $i\pm1\pmod5$; vertex 10 meets each shadow; vertex 11 meets 3, 5, 6 and 8. This strengthens the earlier minimum-1/14 sufficient condition and includes cases where vertices 3 and 10 carry the largest weights. In the 11-dimensional normalized simplex, the region has over 32 times the volume of the whole region with every capacity at least 1/14: subtracting a common floor t rescales that simplex by 1−12t in every dimension. It is a theorem on a restricted capacity region of this graph, **not** a full G₂ theorem or a solution to [Erdős problem 128](https://www.erdosproblems.com/128).

## Finite certificate of a continuous domain

Scale all capacities and all half coordinates by 10,000; the required total is then 5,000. All weights are at least 670. Coordinates of an input may still be arbitrary real numbers; only box endpoints and certificates are integral.

1. For each vertex $i$ the table in the verifier gives a half feasible when its capacity reaches $U_i=670+b_i$ and the remaining capacities are at least 670. The listed mask contains saturated coordinates and the one partial coordinate is outside the mask. The verifier checks each row's total, capacity bounds, and edge cost. Thus only the closed box with all coordinates in $[670,U_i]$ still needs certification; it is harmless to check the endpoints twice.
2. In any such box $[L,H]$, the normalization $\sum w_i=10{,}000$ gives the tightened lower and upper bounds $G_i=\max(L_i, 10{,}000-\sum_{j\ne i} H_j)$ and $J_i=\min(H_i,10{,}000-\sum_{j\ne i} L_j)$. Boxes with the total outside the sum bounds are empty. Otherwise, the verifier tries to find a feasible half using the lower vector $G$ as caps. A half feasible at $G$ is feasible throughout the box's intersection with the normalized simplex. Its cost is calculated from the half, independent of the actual capacity vector. The verifier searches a fixed family of masks and one partial vertex as a sufficient certificate; its completeness as an optimization procedure is not required.
3. A box without an immediate certificate is bisected on one coordinate. The two closed children cover the entire feasible parent region. The exact run visits **13,549** boxes, yielding **6,775** certified leaves and no unresolved or empty leaves. The largest certified leaf cost is **1,999,969/10,000²**; each of the twelve initial single-coordinate witnesses independently satisfies the strict threshold.

For a concrete hard-regime example, the normalized capacity numerators
`(861,996,829,670,977,714,903,702,904,680,1008,756)`
have minimum capacity 0.067, unique maximum at vertex 10, maximum independent mass 0.3944 and minimum weighted degree 0.2539. The half with numerators `(0,996,829,0,977,0,0,0,0,444,998,756)` has cost 0.01268796. This example lies below the previous minimum-capacity threshold and below the high-degree and high-independence screens.

## Standalone verifier

Save as `verify-g2-minimum-067.js` and run with Node. All inequalities are tested on small exact integers; no numerical linear program or point sample is used as proof.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=670, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const rows=[[315,933,11,665],[315,978,11,665],[209,2741,10,101],[640,489,9,340],[209,2774,10,101],[209,997,3,101],[209,1002,4,101],[209,997,4,101],[209,1001,1,101],[209,1010,2,101],[640,3221,9,340],[209,3733,1,101]];
const upper=rows.map(([bump])=>base+bump);
for(let i=0;i<12;i++){
 const [,mask,j,last]=rows[i];
 const cap=upper.map((u,k)=>k===i?u:base);
 if(mask>>j&1)throw Error('partial vertex overlaps mask');
 const h=cap.map((x,k)=>mask>>k&1?x:k===j?last:0);
 if(!check(h,cap))throw Error('single-coordinate witness');
}
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==13549||certified!==6775||empty!==0||maxCost!==1999969)throw Error('box census');
const ex=[861,996,829,670,977,714,903,702,904,680,1008,756],half=[0,996,829,0,977,0,0,0,0,444,998,756];
let alpha=0,degree=D;
for(let m=0;m<4096;m++)if(!E.some(([a,b])=>(m>>a&1)&&(m>>b&1)))alpha=Math.max(alpha,sum(ex.filter((_,i)=>m>>i&1)));
for(let i=0;i<12;i++)degree=Math.min(degree,sum(ex.filter((_,j)=>adj[i]>>j&1)));
if(sum(ex)!==D||Math.min(...ex)!==base||!check(half,ex)||cost(half)!==1268796||alpha!==3944||degree!==2539)throw Error('example');
console.log({nodes,certified,empty,maxCost,alpha,degree,exampleCost:cost(half)});
```

## Complementary analytic region without a pointwise shadow floor

Let $B=\sum_{i=5}^{9}w_i$ denote total shadow mass. If $B\ge1/2$, a half supported entirely on the independent shadow set has cost zero. Otherwise set $d=1/2-B$. Suppose each of the five outer capacities is at least $d/2$. Saturate the shadows and allocate $d/2$ to each member of one nonadjacent outer pair. There are five such pairs. The shadow-neighbor price of outer vertex $i$ is $p_i=w_{5+(i-1\bmod5)}+w_{5+(i+1\bmod5)}$. The five pair-price sums have average $2\sum_i p_i/5=4B/5$. The cheapest pair therefore gives a feasible half of cost at most $2Bd/5$. For $B>(5+\sqrt5)/20$, this is strictly below $1/50$; equality at the boundary gives the non-strict threshold. In particular $B\ge0.37$ and every outer capacity at least $0.065$ imply cost at most $0.01924$. This complementary region permits zero shadow capacities and does not require a lower bound on vertices 10 and 11; it is not a universal minimum-capacity theorem.

### Unequal outer capacities and two disjoint refill pairs

For shadow mass B<1/2 and deficit d=1/2−B, take any two disjoint nonadjacent outer pairs with each pair's capacity sum at least d. In each pair choose feasible fills summing to d to minimize their larger coordinate. Its larger fill is max(d/2, d−min(w_i,w_j)). Let M be the larger of these two maxima. The average of the two refill vectors has each coordinate at most M/2. Since the cost is linear in the refill vector with nonnegative prices p_i and Σp_i=2B, the cheaper of the two feasible halves has cost at most BM. Thus BM≤1/50 is sufficient, strict if BM<1/50. This admits unequal capacities, including one unused zero outer capacity. In particular if four surviving outers have capacity at least d/2, their disjoint nonadjacent matching gives M=d/2, hence B≥0.4 suffices (non-strict at 0.4).

### Two-neighborhood overlap certificate

In any triangle-free graph choose I=N(u), T=N(v)∖I and C=N(u)∩N(v). Both I and T are independent, and vertices of T have no neighbors in C since both belong to N(v). If a=w(I)≤1/2, and w(T)≥d=1/2−a, saturate I and place d arbitrarily within T. The cost is at most d(a−w(C)). Thus the condition d(a−w(C))≤1/50 certifies a half. In G₂, I=N(3)={2,4,7,9,11}, N(8)={2,4,10,11}; T={10}, and its charge is w7+w9. In particular a≥0.34, a<0.5, w7+w9≤0.12 and w10≥0.16 give cost≤0.0192. This region allows zero entries and does not rely on an individual capacity floor. Reversing I and N(8), the residual T={7,9} is independent and each member is adjacent within N(8) only to 10, likewise giving cost d w10 when the residual capacity suffices.

## Stronger continuous minimum-capacity floor: 0.0665

**Theorem (extension).** Every normalized real weighting of the same G₂ graph with all twelve capacities at least 0.0665 admits a fractional half of cost strictly less than 1/50. This enlarges the simplex volume by the factor (202/196)^11≈1.393 relative to the 0.067 floor. The full G₂ case remains open.

The earlier continuous box-cover proof applies with base 665/10000 and the upper vector below. The standalone verifier now derives/verifies each single-coordinate upper witness by the same mask search used for boxes. Every terminal certified leaf has cost ≤1,999,999/10,000²<1/50. The complete run visits 24,555 nodes with 12,278 certified leaves, zero empty leaves, and no residual. Both the research lane and an independently replayed run matched these counts. No new assumption about individual capacities above the lower floor is required.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=665, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1009,1009,895,1338,895,895,895,895,895,895,1338,895];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==24555||certified!==12278||empty!==0||maxCost!==1999999)throw Error('box census');
console.log({nodes,certified,empty,maxCost});
```

## Further improvement: minimum capacity 0.066

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.066 has a fractional half of cost strictly below 1/50. This enlarges the all-coordinate-floor region by the factor (208/202)^11≈1.3798491827041954 compared with 0.0665. The proof checks the new upper gates, then covers the remaining continuous simplex as above, reusing the prior theorem whenever every tightened lower bound is at least 665/10000. Independent complete replay verified 43,331 nodes, 21,601 directly certified leaves, 65 inherited leaves, zero empty, and maximum direct numerator 1,999,999 over 10,000². There are no unresolved boxes. This remains a restricted graph and weight-region result.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=660, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1036,1036,910,1350,910,910,910,910,910,910,1350,910];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=665)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==43331||certified!==21601||prior!==65||empty!==0||maxCost!==1999999)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});
```

## Further improvement: minimum capacity 0.0655

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.0655 has a fractional half of cost strictly less than1/50. The normalized simplex volume expands by (214/208)^11 relative to the 0.066 floor. Use the same exact continuous box method with base655/10000, new upper gates below, and inherited 0.066 certificate whenever all tightened lower bounds are at least660/10000. The original and independent replay both exhausted 72,313 nodes: 36,070 directly certified leaves,87 inherited leaves, zero empty, maximum direct numerator1,999,991 over10,000², no unresolved. Scope is the specified graph and continuous weighting region, not general Erdős #128.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=655, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1063,1063,926,1363,926,926,926,926,926,926,1363,926];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=660)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==72313||certified!==36070||prior!==87||empty!==0||maxCost!==1999991)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});

```

## Further improvement: minimum capacity 0.065

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.065 has a fractional half of cost strictly below 1/50. This expands the all-coordinate-floor region by the factor (220/214)^11 relative to 0.0655. The exact continuous box method uses the new upper gates below and inherits the 0.0655 theorem wherever all tightened lower bounds are at least 655/10000. Both original and independent replay certified 117,125 nodes, 58,520 directly certified leaves, 43 inherited leaves, zero empty, and maximum direct cost 1,999,998/100,000,000. No unresolved boxes remain. This is not a general solution to Erdős #128.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=650, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1090,1090,942,1375,942,942,942,942,942,942,1375,942];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=655)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==117125||certified!==58520||prior!==43||empty!==0||maxCost!==1999998)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});


```

## Further improvement: minimum capacity 0.0645

**Theorem (extension).** Every normalized real weighting on G₂ with each capacity at least 0.0645 admits a fractional half of cost strictly less than 1/50. The complete original and independent integer box replays both exhausted 201,213 nodes, 100,486 directly certified leaves and 121 leaves inherited from the 0.065 theorem, with no empty or unresolved boxes. Maximum new direct cost 1,999,998/100,000,000. This expands the normalized all-coordinate-floor region by (226/220)^11 relative to 0.065. The general Erdős #128 conjecture remains open.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=645, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1117,1117,957,1387,957,957,957,957,957,957,1387,957];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){const cap=upper.map((u,k)=>k===i?u:base);if(witness(cap)===null)throw Error('upper gate '+i);}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=650)){prior++;continue;}
 let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}
if(nodes!==201213||certified!==100486||prior!==121||empty!==0||maxCost!==1999998)throw Error('box census');
console.log({nodes,certified,prior,empty,maxCost});



```

## Further improvement: minimum capacity 0.064

**Theorem (extension).** Every normalized real weighting on G₂ with all capacities at least 0.064 has a fractional half of cost strictly less than 1/50. The same continuous simplex box certificate below has new upper gates and inherits the 0.0645 proof wherever all tightened lower bounds are at least 645/10000. The original and independent full replays both exhausted 302,627 nodes: 150,977 certified directly, 337 inherited, zero empty or unresolved. Maximum new direct cost 1,999,998/100,000,000. This expands the certified all-coordinate-floor region by (232/226)^11, about 33.4 percent, relative to 0.0645. It does not settle all G₂ weightings or general Erdős #128.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=640, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1144,1144,972,1399,972,972,972,972,972,972,1399,972];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){let L=Array(12).fill(base);L[i]=upper[i];if(witness(L)===null)throw Error('gate');}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=645)){prior++;continue;} let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}

if(nodes!==302627||certified!==150977||prior!==337||empty!==0||maxCost!==1999998)throw Error('census');console.log({nodes,certified,empty,maxCost,prior});
```


## Further improvement: minimum capacity 0.0635

**Theorem (extension).** Every normalized real weighting on G₂ with every capacity at least 0.0635 has a fractional half of cost strictly less than 1/50. The continuous simplex box proof uses the new gates below and inherits the established 0.064 proof on boxes whose tightened lower capacities are all at least 640/10000. Both the worker full computation and independent complete root replay exhausted **471,247 nodes**, with 235,092 directly certified leaves and 532 inherited leaves, zero empty and zero unresolved. Largest new direct cost is 1,999,998/100,000,000. The all-coordinate-floor simplex region expands by (238/232)^11, about 32.4 percent relative to 0.064. This is a scoped continuous theorem, not all G₂ weightings or the full Erdős #128 conjecture.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=635, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
const upper=[1171,1171,987,1411,987,987,987,987,987,987,1411,987];
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const masks=Array.from({length:4096},(_,m)=>m).map(m=>
 [m,Array.from({length:12},(_,i)=>i).filter(i=>m>>i&1),E.filter(([a,b])=>(m>>a&1)&&(m>>b&1))])
 .filter(([,I])=>I.length>=4&&I.length<=9).sort((a,b)=>a[2].length-b[2].length);
function witness(L){
 for(const [m,I,ed] of masks){
  let d=target;for(const i of I)d-=L[i];if(d<0)continue;
  let c=0;for(const [a,b] of ed)c+=L[a]*L[b];if(50*c>=D*D)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=L[j]){
   let z=c,Y=adj[j]&m;for(;Y;Y&=Y-1)z+=d*L[31-Math.clz32(Y&-Y)];
   if(50*z<D*D){
    const h=L.map((v,i)=>m>>i&1?v:i===j?d:0);
    if(!check(h,L)||cost(h)!==z)throw Error('box witness');
    return z;
   }
  }
 }
 return null;
}
for(let i=0;i<12;i++){let L=Array(12).fill(base);L[i]=upper[i];if(witness(L)===null)throw Error('gate');}
const stack=[[Array(12).fill(base),upper]];
let nodes=0,certified=0,empty=0,maxCost=0,prior=0;
while(stack.length){
 const [L,U]=stack.pop();nodes++;
 const l=sum(L),u=sum(U);
 if(l>D||u<D){empty++;continue;}
 const G=L.map((x,i)=>Math.max(x,D-u+U[i]));
 const H=U.map((x,i)=>Math.min(x,D-l+L[i]));
 const q=witness(G);
 if(q!==null){certified++;maxCost=Math.max(maxCost,q);continue;}
 if(G.every(x=>x>=640)){prior++;continue;} let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
 if(H[j]-G[j]<=1)throw Error('unresolved box');
 const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
 stack.push([lo,H],[G,hi]);
}

if(nodes!==471247||certified!==235092||prior!==532||empty!==0||maxCost!==1999998)throw Error('census');console.log({nodes,certified,empty,maxCost,prior});
```


## Further improvement: minimum capacity 0.063

**Theorem (extension).** Every normalized real weighting on G₂ whose twelve capacities are all at least 0.063 admits a fractional half of cost strictly less than 1/50. The two independently implemented exact continuous simplex-box replays exhausted **708,381 nodes**, with **353,098** directly certified leaves and **1,093** inherited leaves; no empty or unresolved boxes. Largest new directly certified cost is 1,999,998/100,000,000. The all-coordinate-floor region has expanded by (244/238)^11 relative to the 0.0635 certificate. This does not settle arbitrary G₂ weights or Erdős #128.

The upper gates are rechecked using only lower capacities, and each directly accepted witness fits every member of its tightened box. Inherited leaves are justified by the already-proved .064 bound for the first 20,000 visits (three leaves) and .0635 thereafter (1,090 leaves). Both thresholds refer to previously complete theorems, not candidate assumptions. The bisection is of a closed continuous box; endpoints are covered by both children. All costs and coordinates are checked as integers at denominator 10,000. The independent verifier uses subset mass and edge-cost dynamic programming rather than the original per-mask arithmetic; it independently checks each explicit accepted half with the full edge list. The final counts match the original exactly. Invoke this standalone script with a standard JavaScript runtime; it may take substantial time.

```js
const run=(function(state,limit){
const D=10000,T=5000,F=630, U0=[1198,1198,1002,1422,1002,1002,1002,1002,1002,1002,1422,1002];
const edges=[];for(let i=0;i<5;i++){edges.push([i,(i+1)%5],[(i+1)%5,5+i],[(i+4)%5,5+i],[5+i,10]);}for(let i of [3,5,6,8])edges.push([i,11]);
const neighbor=new Int32Array(12);for(const [i,j] of edges){neighbor[i]|=1<<j;neighbor[j]|=1<<i;}
const pop=new Uint8Array(4096),bit=new Uint8Array(4096),ec=new Uint8Array(4096),order=[];
for(let m=1;m<4096;m++){let k=31-Math.clz32(m&-m),rest=m&(m-1);bit[m]=k;pop[m]=pop[rest]+1;ec[m]=ec[rest]+pop[neighbor[k]&rest];if(pop[m]>=4&&pop[m]<=9)order.push(m);}
order.sort((a,b)=>ec[a]-ec[b]||a-b);
const mass=new Int32Array(4096),price=new Int32Array(4096);
function witness(c){
for(let m=1;m<4096;m++){let k=m&(m-1),i=bit[m];mass[m]=mass[k]+c[i];price[m]=price[k]+c[i]*mass[neighbor[i]&k];}
let largest=Math.max(...c);for(let m of order){let r=T-mass[m];if(r<0||r>largest)continue;
let q=price[m];
if(q>=2000000)continue;
for(let j=0;j<12;j++)if(!(m>>j&1)&&r<=c[j]){let z=q+r*mass[neighbor[j]&m];if(z<2000000){let h=c.map((x,i)=>m>>i&1?x:i===j?r:0);let chk=edges.reduce((a,[u,v])=>a+h[u]*h[v],0);if(chk!==z||h.reduce((a,b)=>a+b,0)!==T||h.some((x,i)=>x<0||x>c[i]))throw Error('bad witness');return z;}}
}return -1;}
for(let i=0;i<12;i++){let c=Array(12).fill(F);c[i]=U0[i];if(witness(c)<0)throw Error('gate');}
let {nodes=0,direct=0,inherited=0,empty=0,max=0,stack=[[Array(12).fill(F),U0]]}=state||{};
let end=nodes+limit;
while(stack.length&&nodes<end){let [l,u]=stack.pop();nodes++;let sl=0,su=0;for(let i=0;i<12;i++){sl+=l[i];su+=u[i];}if(sl>D||su<D){empty++;continue;}let g=[],h=[];for(let i=0;i<12;i++){g[i]=Math.max(l[i],D-su+u[i]);h[i]=Math.min(u[i],D-sl+l[i]);}
let z=witness(g);if(z>=0){direct++;max=Math.max(max,z);continue;}let bound=nodes<=20000?640:635;if(g.every(x=>x>=bound)){inherited++;continue;}let j=0;for(let i=1;i<12;i++)if(h[i]-g[i]>h[j]-g[j])j=i;if(h[j]-g[j]<=1)throw Error('unresolved');let p=Math.floor((g[j]+h[j])/2),l2=g.slice(),u1=h.slice();l2[j]=p;u1[j]=p;stack.push([l2,h],[g,u1]);}
return {nodes,direct,inherited,empty,max,stack};
});
const r=run(null,1000000);
if(r.nodes!==708381||r.direct!==353098||r.inherited!==1093||r.empty!==0||r.max!==1999998||r.stack.length)throw Error('census');
console.log(r);
```
