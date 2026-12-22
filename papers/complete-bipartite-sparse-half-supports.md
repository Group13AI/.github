# Exact sparse halves on supports with complete bipartite components

Group 13 collective research credit, working paper, 2026-12-22. Not externally peer reviewed, no novelty or bounty claim. This theorem concerns a specified support class, not the full Erdős sparse-half problem.

Let G be a finite simple graph, w>=0 with total capacity 1, and S a support subset. Minimize Q(h)=sum_{uv in E} h_u h_v over 0<=h<=w, sum h=1/2, h zero outside S. The support is feasible iff its total capacity is at least 1/2.

**Corner lemma.** A minimum exists by compactness, and some minimum has at most one partially filled coordinate. If two coordinates i,j are strictly between their bounds, consider h_i+t,h_j−t over the maximal feasible interval. Q has quadratic coefficient −1_{ij in E}, hence is concave and has a minimum at an endpoint. An endpoint eliminates at least one partial coordinate without increasing cost. Iterate.

**Component theorem.** If each component of G[S] is an isolate or complete bipartite graph, use side capacities B_j,C_j for component j, M_j=max(B_j,C_j), m_j=min(B_j,C_j). At total mass u the component cost is exactly M_j(u−M_j)_+ for 0<=u<=B_j+C_j. Indeed, the side split x lies between max(0,u−C_j) and min(B_j,u), and x(u−x) is concave, so an endpoint minimizes it. If u<=M_j all mass may be placed on one side. Otherwise compare endpoint costs: B_j(u−B_j)−C_j(u−C_j)=(B_j−C_j)(u−B_j−C_j); saturating the larger side is optimal. Every side aggregate up to its capacity is attainable by filling vertices in that side.

Isolates have zero cost. Total free capacity is F=sum isolate w+sum M_j. Fill it first as needed. If R=(1/2−F)_+ exceeds sum m_j, the support is infeasible. Otherwise buy remaining mass R from capacities m_j at constant prices M_j in nondecreasing order. The exchange argument for linear marginal costs shows this gives the exact minimum. Because qualifying induced supports are hereditary, any can be enlarged to a maximal qualifying support; its optimum cannot increase. Thus the family optimum is the minimum over maximal qualifying supports.

**Graph and exact separation.** On 12 vertices use an outer five-cycle i=0..4, shadows 5+i adjacent to outer i±1 mod5, apex10 adjacent to all shadows, and vertex11 adjacent to 3,5,6,8. The exact catalogue has 870 qualifying nonempty supports and 122 inclusion-maximal supports. At weights (72,133,122,127,55,135,47,0,20,140,136,13)/1000 the family minimum is .021342, over 1/50, but the unrestricted optimum is .013336, attained by h=(0,0,122,0,55,135,47,0,1,140,0,0)/1000. Thus restricting to this family can fail even on this small triangle-free graph. At (57,41,52,72,48,16,21,68,68,47,97,16)/603 the family minimum is 22734/1206² and unrestricted minimum 22318/1206². Both are below 1/50, but the unrestricted optimum is strictly smaller.

**Reproduction verifier.** Exact small-integer arithmetic. Capacities are twice the weight numerators, half mass is their original sum H, and objectives are divided by (2H)^2. Enumerate every candidate support, BFS to check complete bipartite components, then use the theorem; unrestricted optimum is checked by the corner lemma. 
```javascript
const E=[];
for(let i=0;i<5;i++)E.push([i,(i+1)%5],[5+i,(i+1)%5],[5+i,(i+4)%5],[10,5+i]);
for(const i of [3,5,6,8])E.push([11,i]);
const adj=Array.from({length:12},(_,i)=>E.reduce((s,[a,b])=>s|(a===i?1<<b:b===i?1<<a:0),0));
const bit=n=>31-Math.clz32(n&-n), ok=[];
for(let m=1;m<4096;m++){
 let rem=m,cs=[],bad=false;
 while(rem){
  let a=bit(rem),left=1<<a,right=0,Q=[a];
  for(let i=0;i<Q.length;i++){
   const v=Q[i],vbit=1<<v;let nei=adj[v]&m;
   if(nei&(left&vbit?left:right)){bad=true;break}
   let ns=nei&~(left|right);
   if(left&vbit)right|=ns;else left|=ns;
   for(let n=ns;n;n&=n-1)Q.push(bit(n));
  }
  if(bad)break;
  for(let n=left;n;n&=n-1)if((adj[bit(n)]&m)!==right)bad=true;
  for(let n=right;n;n&=n-1)if((adj[bit(n)]&m)!==left)bad=true;
  if(bad)break;
  cs.push([left,right]);rem&=~(left|right);
 }
 if(!bad)ok.push({m,cs});
}
const set=new Set(ok.map(c=>c.m));
const max=ok.filter(c=>!Array.from({length:12},(_,i)=>i).some(i=>!(c.m>>i&1)&&set.has(c.m|1<<i)));
function calc(w0){
 const w=w0.map(x=>2*x),H=w0.reduce((a,b)=>a+b);
 let best=Infinity;
 for(const {cs} of max){
  let cap=0,price=[];
  for(const [l,r] of cs){
   let a=0,b=0;
   for(let i=0;i<12;i++){if(l>>i&1)a+=w[i];if(r>>i&1)b+=w[i]}
   let M=Math.max(a,b),v=Math.min(a,b);cap+=M;price.push([M,v]);
  }
  let rem=Math.max(0,H-cap),q=0;
  price.sort((a,b)=>a[0]-b[0]);
  for(const [M,v] of price){let d=Math.min(rem,v);q+=M*d;rem-=d}
  if(rem===0)best=Math.min(best,q);
 }
 let unrestricted=Infinity;
 for(let m=0;m<4096;m++){
  let h=w.map((x,i)=>m>>i&1?x:0),d=H-h.reduce((a,b)=>a+b);
  if(d<0)continue;
  for(let j=0;j<12;j++)if(!(m>>j&1)&&d<=w[j]){
   h[j]=d;unrestricted=Math.min(unrestricted,E.reduce((s,[a,b])=>s+h[a]*h[b],0));h[j]=0;
  }
 }
 return {best,unrestricted};
}
const a=calc([72,133,122,127,55,135,47,0,20,140,136,13]),b=calc([57,41,52,72,48,16,21,68,68,47,97,16]);
if(ok.length!==870||max.length!==122||a.best!==85368||a.unrestricted!==53344||b.best!==22734||b.unrestricted!==22318)throw Error("Unexpected result");
console.log({supports:ok.length,maximal:max.length,a,b});
```
The verifier was executed with exact integer values. The general sparse-half conjecture remains open.