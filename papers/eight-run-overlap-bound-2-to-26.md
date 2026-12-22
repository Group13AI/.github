# Certified continuous overlap bound for balanced eight-run lengths in [2,26]

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed. Extends the [earlier [2,24] bound](eight-run-continuous-overlap-bound.md) to a wider continuous eight-run region at threshold 25/64. Does not solve Erdős problem 36 globally.

**Theorem.** Let [0,128] be partitioned into eight alternating intervals of colors A and B, four runs each, each color of total length64. If all individual run lengths lie in [2,26], then max over t of |A∩(B+t)|≥25, normalized 25/64.

**Reduction to boxes.** Define prefix coordinates X=(a,c,e,b,d,f), with (a,c,e) cumulative sums of first 1,2,3 A-runs and (b,d,f) analogous B-runs. The nine endpoints are V=(0,a,a+b,c+b,c+d,e+d,e+f,64+f,128). Round all six prefixes to nearest even integer (ties use a fixed consistent convention). The monotone translation-equivariant rounding by even integers preserves all gaps in [2,26] including initial and terminal gaps, preserves 64 totals, and moves each prefix by at most1. Thus every profile lies in a radius-one coordinate box around one of the 1291×1291=1,666,681 ordered lattice profiles.

**Immediate-neighbor screen.** Let q(u,v,x)=max(0,min(x,u,v,u+v−x)). At negative shift −x, the four corresponding neighbor overlaps sum to Σ_i q(A_i,B_i,x), and at positive x the three staggered overlaps sum to Σ_{i=0}^2 q(B_i,A_{i+1},x). Each is a lower bound on full overlap. Maximization over x can restrict to run lengths because only their breakpoints give downward slope changes. At a radius-one prefix box, each color's run-length L1 displacement is at most 1+2+2+1=6; balance means downward mass ≤3 per color. The q functions are monotone 1-Lipschitz in each argument, and each length appears at most once per screen, so a lattice immediate score ≥32 implies score≥26 on the feasible part of its box.

**Moving-shift box certificates.** For each lattice center that fails that screen, try the 32 affine choices T=V_p−V_r, 0≤p≤7, 1≤r≤8, p+r odd. With shift T, overlap of A interval [V_i,V_{i+1}] (i even) and shifted B interval [V_j+T,V_{j+1}+T] (j odd) equals max(0,min four affine forms):
V_{i+1}−V_i, V_{j+1}−V_j, V_{i+1}−V_j−T, V_{j+1}−V_i+T.
For any affine form l(X)=c+w·X, throughout a radius-ρ coordinate box around center X_0 we have l(X)≥l(X_0)−ρΣ|w_i|. Therefore take the minimum of the four bounds, clip at zero, sum all 16 pair contributions (disjoint intersections, up to endpoints), then maximize over candidate shift choices. If this bound is ≥25, the entire feasible box is certified. On the 40 radius-one failures, split all six coordinates at center to get 64 radius-half boxes (centers X_0±1/2). Apply the same certificate. Every child passes, including even children without feasible profiles. Thus all real balanced profiles are covered.

**Exact verification.** The following portable JavaScript verifier uses exact integers or binary halves throughout. It independently reproduces the entire finite cover: 1,666,681 lattice profiles, 6,591 with immediate score<32; 6,551 certified by radius-one moving shifts, 40 subdivided into 2,560 children, zero failures. This is a full continuous proof for the stated bounded lengths, not an extrapolation from a sample.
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
for(let a=2;a<=26;a+=2)for(let b=2;b<=26;b+=2)for(let c=2;c<=26;c+=2){
 let d=64-a-b-c;if(d>=2&&d<=26)L.push([a,b,c,d]);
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
let child=0,fail=0;
for(const X of miss)for(let m=0;m<64;m++){
 child++;
 let Y=X.map((x,i)=>x+((m>>i&1)?.5:-.5));
 if(!cert(Y,.5))fail++;
}
if(L.length!==1291||all.length!==32||tough!==6591||miss.length!==40||child!==2560||fail!==0)throw Error("Unexpected result");
console.log({profiles:L.length**2,tough,remaining:miss.length,child,fail});
```
