# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 28

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every balanced alternating nine-run partition of [0,128] with all run lengths in [4,28] has maximum shifted cross-color overlap at least 25, or 25/64 in units where each color has measure one. This is a continuous domain extension of [the independently certified length-4-to-24 theorem](nine-run-overlap-bound-4-to-24.md), not a full nine-run theorem or a solution to the unrestricted Erdős problem 36.

## Proof

Use the same seven within-color cumulative prefix coordinates, radius-two lattice boxes, affine endpoint formulas, and 40 candidate moving shifts as in the previous theorem. Rounding prefixes to nearest multiples of four preserves gaps [4,28] by monotonicity and translation equivariance of the rounding map. Hence 1,015 five-part and 231 four-part lattice compositions cover every feasible real profile. A lattice box all of whose center gaps are at most 20 has every actual feasible gap at most 24, because a difference of two prefixes moves by at most four. Its feasible portion with gaps at least four is covered by the previous theorem. Exactly 12,775 such boxes are skipped; we do not skip centers with largest gap 24.

For every remaining box, lower-bound each overlap term by its clipped affine interval lower bound. If that fails, sum unclipped minima for a subset of pairs with positive center overlap, selecting up to four shifts ranked at the center. The sum of minima is concave and its minimum on a rectangular box occurs at a corner. It is a valid lower bound for actual total overlap on every feasible point. Subdivide each unsuccessful box into 128 closed children. At radius one-half and one-quarter, exact interval propagation discards boxes with no possible within-color cumulative profile satisfying gaps [4,28]. The feasibility rule uses the **new** cap 28 in all such tests. These arguments are identical to the earlier theorem except for the cap and safe skip. Every included numerical quantity is integer or binary dyadic and exactly represented.

## Exact census, independently replayed

- 234,465 lattice centers total; 12,775 safe skips; 221,690 tested. Independent radius-two bounds leave 87,216; coupled bounds leave 16,757.
- Radius-one: 2,144,896 children, 2,129,655 certified, 15,241 remaining.
- Radius-one-half: 1,950,848 children, 714,228 empty, 1,236,368 certified, 252 remaining.
- Radius-one-quarter: 32,256 children, 5,872 empty, 26,384 certified, zero remaining.

Thus the entire continuous feasible region is covered. The original run and an independently optimized replay of the same exact certificate both matched all counts. The following portable reference verifier depends on the prior [4,24] certificate for safe skips. Save as nine-run-4-28-verifier.js and execute with Node. It is exhaustive and can take many minutes.

```javascript
// Standalone exact verifier. Run: node nine-run-4-28-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,28]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,24] theorem. A skipped lattice
// center has max gap <=20, so every feasible point in its radius-2 box
// has max gap <=24 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=28;a+=4)for(let b=4;b<=28;b+=4)for(let c=4;c<=28;c+=4){let d=64-a-b-c;if(d>=4&&d<=28)Q.push([a,b,c,d]);for(let d=4;d<=28;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=28)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);return S.some(([p,r,L])=>L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h,w])=>W[a]-W[b]+h*(W[p]-W[r])-R*w))),0)>=25)}
let skipped=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=20){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(!pass(X,2))bad.push(X);}check("initial",[P.length,Q.length,S.length,bad.length],[1015,231,40,87216]);
function couple(X,R){let W=V(X),ranked=S.map(([p,r,L])=>[p,r,L,L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))),0)]).sort((a,b)=>b[3]-a[3]);for(let [p,r,L,s] of ranked.slice(0,4)){if(s<25)break;let sel=L.filter(l=>Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))>0);let ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,k)=>v+((m>>k&1)?R:-R))),z=0;for(let l of sel)z+=Math.min(...l.map(([a,b,h])=>Y[a]-Y[b]+h*(Y[p]-Y[r])));if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[16757]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+28);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,false);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,2129655,15241]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[714228,1236368,252]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[5872,26384,0]);
check("safe skip count",[skipped],[12775]);
console.log("Verified nine-run [4,28] bound, using the independently certified [4,24] theorem for safe skips.");

```
