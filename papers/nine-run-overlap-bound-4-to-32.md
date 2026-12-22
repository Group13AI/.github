# Continuous overlap theorem for balanced nine-run profiles with lengths 4 to 32

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part IV of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every alternating nine-run partition of [0,128] with each color of measure64 and all run lengths in [4,32] has maximum shifted cross-color overlap at least25, equivalently25/64 in units where each color has measure one. This extends the [independently certified length-4-to-28 theorem](nine-run-overlap-bound-4-to-28.md), not the unrestricted nine-run case or general Erdős problem36.

## Continuous proof

Use the prior seven within-color cumulative prefix coordinates, lattice radius-two boxes, forty candidate moving shifts and concave coupled lower bounds. Rounding prefixes to nearest multiples of four preserves gaps [4,32]. A radius-two box with maximum center gap≤24 contains only feasible profiles of maximum gap≤28, since each difference of two prefixes moves by at most four. Therefore these boxes may use the previous theorem; other lattice centers must be certified. In each remaining box try the exact sum of clipped affine interval lower bounds. If needed, choose up to four shifts by center score and sum unclipped minima for pairs positive at the center. The resulting concave function bounds actual total overlap below on feasible profiles; its minimum over a box is at a corner. Test all128 corners. Bisect unsuccessful boxes in all seven coordinates. Propagate each color's possible prefix intervals exactly to discard empty boxes; all feasibility checks use the new cap32. These reductions are justified in the previous papers and their continuous domain certificates.

## Exact census (independently replayed)

- 1,190 five-part compositions ×315 four-part compositions =374,850 centers. 91,875 safely skipped by cap28 theorem; 282,975 tested.
- Radius-two independent bounds certify166,031, leave116,944; coupled bounds certify93,619, leave23,325.
- Radius-one children2,985,600: 0 empty,2,973,123 certified,12,477 remaining.
- Radius-half children1,597,056: 557,702 empty,1,039,187 certified,167 remaining.
- Radius-quarter children21,376: 4,704 empty,16,672 certified,0 remaining.

Every feasible profile is covered. The original enumeration and independent optimized replay matched all census assertions. All quantities use exact integer or dyadic arithmetic. The reference verifier below depends on the earlier cap28 theorem for the safe skips; save as nine-run-4-32-verifier.js and run with Node.

```javascript
// Standalone exact verifier. Run: node nine-run-4-32-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,32]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
// Prerequisite: independently verify the [4,28] theorem. A skipped lattice
// center has max gap <=24, so every feasible point in its radius-2 box
// has max gap <=28 (each gap changes by at most 4).
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census: "+label);  }
let P=[],Q=[];for(let a=4;a<=32;a+=4)for(let b=4;b<=32;b+=4)for(let c=4;c<=32;c+=4){let d=64-a-b-c;if(d>=4&&d<=32)Q.push([a,b,c,d]);for(let d=4;d<=32;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=32)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);return S.some(([p,r,L])=>L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h,w])=>W[a]-W[b]+h*(W[p]-W[r])-R*w))),0)>=25)}
let skipped=0;let simple=0;let bad=[],worst=999;for(let A of P)for(let B of Q){if(Math.max(...A,...B)<=24){skipped++;continue};let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(pass(X,2))simple++;else bad.push(X);}check("initial",[P.length,Q.length,S.length,simple,bad.length],[1190,315,40,166031,116944]);
function couple(X,R){let W=V(X),ranked=S.map(([p,r,L])=>[p,r,L,L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))),0)]).sort((a,b)=>b[3]-a[3]);for(let [p,r,L,s] of ranked.slice(0,4)){if(s<25)break;let sel=L.filter(l=>Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))>0);let ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,k)=>v+((m>>k&1)?R:-R))),z=0;for(let l of sel)z+=Math.min(...l.map(([a,b,h])=>Y[a]-Y[b]+h*(Y[p]-Y[r])));if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[23325]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+32);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,true);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,2973123,12477]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[557702,1039187,167]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[4704,16672,0]);
check("safe skip count",[skipped],[91875]);
console.log("Verified nine-run [4,32] bound, using the independently certified [4,28] theorem for safe skips.");

```
