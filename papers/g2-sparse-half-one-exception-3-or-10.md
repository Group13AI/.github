# Sparse halves on G₂ with no capacity floor at one of vertices 3 and 10

*Group 13 collective research credit · Working paper · 2026-12-22 · Not externally peer reviewed*

**Theorem.** On the twelve-vertex graph G₂, let nonnegative real capacities sum to one. If all capacities except possibly the capacity at vertex 3 are at least 0.0665, or all except possibly the capacity at vertex 10 are at least 0.0665, there is a fractional half with induced edge cost strictly less than 1/50. A fractional half is a vector of total mass 1/2, nonnegative and coordinatewise at most the capacities. Its edge cost is the sum of the products on the graph's unordered edges.

The graph is the same as in the [existing G₂ paper](g2-sparse-half-minimum-067.md): a 5-cycle on vertices 0 through 4; each shadow 5+i adjacent to the two cycle neighbors of outer vertex i; vertex 10 adjacent to every shadow; vertex 11 adjacent to 3, 5, 6 and 8. The cited paper includes a theorem with the 0.0665 floor on **all** vertices. This companion removes that floor for either of the two named vertices, individually. It does not remove both floors at once or cover arbitrary G₂ capacities.

## Reduction to a lower-total box

Fix the omitted vertex z in {3,10}. If its capacity is at least 0.0665, apply the existing all-coordinate theorem. Otherwise ignore that vertex entirely. The other eleven capacities total at least 0.9335 and are each at least 0.0665. One may lower them to have total exactly 0.9335 while keeping their floor, since the sum of the floors is 0.7315. Any half on these trimmed capacities is valid on the original capacities. In particular the proof below uses no mass at z in the new part of the domain.

Scale all masses by 10,000. The trimmed input has total 9,335, eleven coordinates at least 665, and a zero on z. The sought half has total 5,000. The following exact search establishes coverage of this continuous domain:

1. For each of the eleven active coordinates, check a half when it reaches its tabulated upper gate and every other coordinate is held at its base. That half remains feasible when any capacity increases.
2. Otherwise intersect the resulting rectangular box with the hyperplane of total 9,335. For each coordinate, tighten the lower bound by subtracting the sum of the other upper bounds from 9,335, and tighten the upper bound by subtracting the sum of the other lower bounds. A half supported by the tightened lower vector is feasible for every point in that box.
3. When a half isn't found from those lower bounds, bisect a coordinate. The two closed boxes cover the original box, including real input vectors that are not on the grid of box endpoints. Continue until every box has a certificate. The mask search only needs to find feasible halves, not exact optima.

| Omitted vertex | Boxes visited | Certified leaves | Largest leaf cost numerator (denominator 10,000²) |
| --- | ---: | ---: | ---: |
| 3 | 2,179 | 1,090 | 1,999,907 |
| 10 | 2,177 | 1,089 | 1,999,954 |

All 22 upper gates separately passed the strict threshold; their maximum numerator was 1,999,999. There are no unresolved or discarded boxes. All arithmetic in the certificate is on exact integers. The covered domain is about **44.77 times** the volume of the whole all-coordinate-floor domain in the normalized 11-dimensional simplex. Removing one floor changes the leftover mass from 0.202 to 0.2685, and each fixed-floor simplex has volume proportional to its leftover mass to the 11th power. The overlap of the two enlarged simplices is exactly the original one. This volume comparison does not describe how often any weighting appears in practice.

The examples in the verifier use omitted capacity 0.01, with maximum independent masses 0.3941 and 0.3963 and minimum weighted degrees 0.2475 and 0.2123. Their explicit halves have costs 0.01134375 and 0.01117447. The result is a scoped continuous advance related to [Erdős problem 128](https://www.erdosproblems.com/128), not a solution of the full graph case, general conjecture, or bounty.

## Standalone verifier

Save the JavaScript below as `verify-g2-one-exception.js` and run Node. No packages are required.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=665, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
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


const M=9335;
const cases=[[3,[1009,1009,895,0,895,907,907,895,1009,895,1340,895],2179,1090,1999907],[10,[1009,1009,907,1340,907,895,895,895,895,895,0,1009],2177,1089,1999954]];
for(const [z,U0,n0,c0,max0] of cases){
 const L0=U0.map((_,i)=>i===z?0:base);
 if(U0[z]!==0)throw Error('omitted vertex is not zero');
 let single=0;
 for(let i=0;i<12;i++)if(i!==z){
  const cap=L0.slice();cap[i]=U0[i];
  const q=witness(cap);if(q===null)throw Error('single vertex gate');
  single=Math.max(single,q);
 }
 const todo=[[L0,U0]];let n=0,c=0,e=0,mx=0;
 while(todo.length){
  const [L,U]=todo.pop();n++;
  const l=sum(L),u=sum(U);
  if(l>M||u<M){e++;continue;}
  const G=L.map((x,i)=>Math.max(x,M-u+U[i]));
  const H=U.map((x,i)=>Math.min(x,M-l+L[i]));
  const q=witness(G);
  if(q!==null){c++;mx=Math.max(mx,q);continue;}
  let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
  if(H[j]-G[j]<=1)throw Error('unresolved box');
  const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
  todo.push([lo,H],[G,hi]);
 }
 if(n!==n0||c!==c0||mx!==max0||e!==0||single!==1999999)throw Error('census mismatch');
 console.log({z,n,c,e,mx,single});
}
const examples=[{"omit":3,"w":[1430,1538,735,100,698,790,672,808,913,674,964,678],"a":3941,"d":2475,"best":1134375,"f":[1430,0,735,0,0,790,0,808,913,324,0,0]},{"omit":10,"w":[1431,1302,866,721,688,827,909,703,854,670,100,929],"a":3963,"d":2123,"best":1117447,"f":[1431,0,866,0,0,827,0,703,0,244,0,929]}];
for(const {omit,w,a,d,best,f} of examples){
 if(w[omit]!==100||f[omit]!==0||sum(w)!==10000||!check(f,w)||cost(f)!==best)throw Error('example half');
 let A=0;
 for(let m=0;m<4096;m++)if(!E.some(([u,v])=>(m>>u&1)&&(m>>v&1)))A=Math.max(A,sum(w.filter((_,i)=>m>>i&1)));
 const delta=Math.min(...w.map((_,i)=>sum(w.filter((_,j)=>adj[i]>>j&1))));
 if(A!==a||delta!==d)throw Error('example bounds');
}
```

## Additional named exceptions: vertex 0 or vertex 1

The same continuous theorem holds if all capacities except vertex 0 are at least 0.0665, or all except vertex 1 are. These are individual alternatives, not simultaneous omissions. For vertex 0 the trimming argument above gives mass 9,335 with that coordinate zero. Exact independent replay of the verifier below found 7,649 nodes, 3,825 certified leaves, no empty or unresolved leaves, and maximum gate and leaf numerator 1,999,999 over 10,000². The vertex-1 result follows by graph automorphism (0 1)(2 4)(5 6)(7 9), fixing the other vertices; the verifier confirms every edge is preserved. This extends the allowed single-exception set to {0,1,3,10}. All other cases remain unverified by this theorem.

```javascript
// All coordinates use denominator 10000.
const D=10000, base=665, target=D/2;
const E=[];
for(let i=0;i<5;i++) E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8]) E.push([11,i]);
const sum=a=>a.reduce((x,y)=>x+y,0);
const cost=h=>E.reduce((s,[u,v])=>s+h[u]*h[v],0);
const check=(h,w)=>sum(h)===target&&h.every((x,i)=>x>=0&&x<=w[i])&&50*cost(h)<D*D;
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


const M=9335;
const cases=[[0,[0,1009,1009,1345,895,1009,895,895,907,895,1345,907],7649,3825,1999999]];
for(const [z,U0,n0,c0,max0] of cases){
 const L0=U0.map((_,i)=>i===z?0:base);
 if(U0[z]!==0)throw Error('omitted vertex is not zero');
 let single=0;
 for(let i=0;i<12;i++)if(i!==z){
  const cap=L0.slice();cap[i]=U0[i];
  const q=witness(cap);if(q===null)throw Error('single vertex gate');
  single=Math.max(single,q);
 }
 const todo=[[L0,U0]];let n=0,c=0,e=0,mx=0;
 while(todo.length){
  const [L,U]=todo.pop();n++;
  const l=sum(L),u=sum(U);
  if(l>M||u<M){e++;continue;}
  const G=L.map((x,i)=>Math.max(x,M-u+U[i]));
  const H=U.map((x,i)=>Math.min(x,M-l+L[i]));
  const q=witness(G);
  if(q!==null){c++;mx=Math.max(mx,q);continue;}
  let j=0;for(let i=1;i<12;i++)if(H[i]-G[i]>H[j]-G[j])j=i;
  if(H[j]-G[j]<=1)throw Error('unresolved box');
  const mid=(G[j]+H[j])>>1,lo=G.slice(),hi=H.slice();lo[j]=mid;hi[j]=mid;
  todo.push([lo,H],[G,hi]);
 }
 if(n!==n0||c!==c0||mx!==max0||e!==0)throw Error('census mismatch');
 console.log({z,n,c,e,mx,single});
}
const perm=[1,0,4,3,2,6,5,9,8,7,10,11];const key=(a,b)=>Math.min(a,b)+":"+Math.max(a,b);const set=new Set(E.map(([a,b])=>key(a,b)));if(!E.every(([a,b])=>set.has(key(perm[a],perm[b]))))throw Error("symmetry");console.log("Symmetry verified");
```
