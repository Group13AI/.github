# Certified continuous overlap bound for balanced eight-run lengths in [2,28]

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. Extends the [earlier [2,26] bound](eight-run-overlap-bound-2-to-26.md) to a wider continuous eight-run region at threshold 25/64. Does not solve Erdős problem 36 globally.

**Theorem.** Let [0,128] be partitioned into eight alternating intervals of colors A and B, four runs each, each color of total length64. If all individual run lengths lie in [2,28], then max over t of |A∩(B+t)|≥25, normalized 25/64.

**Reduction to boxes.** Define prefix coordinates X=(a,c,e,b,d,f), with (a,c,e) cumulative sums of first 1,2,3 A-runs and (b,d,f) analogous B-runs. The nine endpoints are V=(0,a,a+b,c+b,c+d,e+d,e+f,64+f,128). Round all six prefixes to nearest even integer (ties use a fixed consistent convention). The monotone translation-equivariant rounding by even integers preserves all gaps in [2,28] including initial and terminal gaps, preserves 64 totals, and moves each prefix by at most1. Thus every profile lies in a radius-one coordinate box around one of the 1781×1781=3,171,961 ordered lattice profiles.

**Immediate-neighbor screen.** Let q(u,v,x)=max(0,min(x,u,v,u+v−x)). At negative shift −x, the four corresponding neighbor overlaps sum to Σ_i q(A_i,B_i,x), and at positive x the three staggered overlaps sum to Σ_{i=0}^2 q(B_i,A_{i+1},x). Each is a lower bound on full overlap. Maximization over x can restrict to run lengths because only their breakpoints give downward slope changes. At a radius-one prefix box, each color's run-length L1 displacement is at most 1+2+2+1=6; balance means downward mass ≤3 per color. The q functions are monotone 1-Lipschitz in each argument, and each length appears at most once per screen, so a lattice immediate score ≥32 implies score≥26 on the feasible part of its box.

**Moving-shift box certificates.** For each lattice center that fails that screen, try the 32 affine choices T=V_p−V_r, 0≤p≤7, 1≤r≤8, p+r odd. With shift T, overlap of A interval [V_i,V_{i+1}] (i even) and shifted B interval [V_j+T,V_{j+1}+T] (j odd) equals max(0,min four affine forms):
V_{i+1}−V_i, V_{j+1}−V_j, V_{i+1}−V_j−T, V_{j+1}−V_i+T.
For any affine form l(X)=c+w·X, throughout a radius-ρ coordinate box around center X_0 we have l(X)≥l(X_0)−ρΣ|w_i|. Therefore take the minimum of the four bounds, clip at zero, sum all 16 pair contributions (disjoint intersections, up to endpoints), then maximize over candidate shift choices. If this bound is ≥25, the entire feasible box is certified. On the 924 radius-one failures, split all six coordinates at center to get 64 radius-half boxes per failure. Of these 59,136 children, 246 need a further split into 64 radius-quarter boxes each. Every one of the 15,744 grandchildren passes, including even children without feasible profiles. Thus all real balanced profiles are covered.

**Exact verification.** The following portable JavaScript verifier uses exact integers and binary quarters throughout. It independently reproduces the entire finite cover: 3,171,961 lattice profiles, 65,771 with immediate score<32; 64,847 certified by radius-one moving shifts, 924 subdivided into 59,136 children; 246 children subdivided into 15,744 grandchildren, zero failures. This is a full continuous proof for the stated bounded lengths, not an extrapolation from a sample.
```javascript
const W=[[0,0,0,0,0,0],[1,0,0,0,0,0],[1,0,0,1,0,0],[0,1,0,1,0,0],[0,1,0,0,1,0],[0,0,1,0,1,0],[0,0,1,0,0,1],[0,0,0,0,0,1],[0,0,0,0,0,0]];
const C=[0,0,0,0,0,0,0,64,128];
const sub=(a,b)=>a.map((x,i)=>x-b[i]),sum=(a,b)=>a.map((x,i)=>x+b[i]),dot=(a,b)=>a.reduce((s,x,i)=>s+x*b[i],0);
let all=[];
for(let p=0;p<8;p++)for(let r=1;r<=8;r++)if((p+r)%2===1){
 let w=sub(W[p],W[r]),c=C[p]-C[r],pairs=[];
 for(let i=0;i<4;i++)for(let j=0;j<4;j++){
  let l=2*i,h=l+1,m=2*j+1,n=m+1;
  let ff=[[sub(W[h],W[l]),C[h]-C[l]],[sub(W[n],W[m]),C[n]-C[m]],[sub(sub(W[h],W[m]),w),C[h]-C[m]-c],[sum(sub(W[n],W[l]),w),C[n]-C[l]+c]];
  pairs.push(ff.map(([a,b])=>[a,b,a.reduce((s,x)=>s+Math.abs(x),0)]));
 }
 all.push(pairs);
}
function cert(X,r){
 for(const pairs of all){
  let val=0;
  for(const ff of pairs){
   let v=Infinity;
   for(const [a,b,L] of ff)v=Math.min(v,dot(a,X)+b-r*L);
   val+=Math.max(0,v);
  }
  if(val>=25)return true;
 }
 return false;
}
const L=[];
for(let a=2;a<=28;a+=2)for(let b=2;b<=28;b+=2)for(let c=2;c<=28;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=28)L.push([a,b,c,d]);
}
const q=(a,b,x)=>Math.max(0,Math.min(x,a,b,a+b-x));
let tough=0,miss=[];
for(const A of L)for(const B of L){
 let best=0;
 for(let x of [...A,...B]){
  let f=0,g=0;
  for(let i=0;i<4;i++){f+=q(A[i],B[i],x);if(i)g+=q(A[i],B[i-1],x)}
  best=Math.max(best,f,g);if(best>=32)break;
 }
 if(best>=32)continue;
 tough++;
 let X=[A[0],A[0]+A[1],64-A[3],B[0],B[0]+B[1],64-B[3]];
 if(!cert(X,1))miss.push(X);
}
let child=0,miss2=[];for(const X of miss)for(let m=0;m<64;m++){child++;let Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));if(!cert(Y,.5))miss2.push(Y)} let grandchildren=0,fail=0;for(const X of miss2)for(let m=0;m<64;m++){grandchildren++;let Y=X.map((x,i)=>x+((m>>i&1)?.25:-.25));if(!cert(Y,.25))fail++} if(L.length!==1781||all.length!==32||tough!==65771||miss.length!==924||child!==59136||miss2.length!==246||grandchildren!==15744||fail!==0)throw Error(JSON.stringify({profiles:L.length**2,tough,miss:miss.length,child,miss2:miss2.length,grandchildren,fail}));console.log({profiles:L.length**2,tough,miss:miss.length,child,miss2:miss2.length,grandchildren,fail})
```
