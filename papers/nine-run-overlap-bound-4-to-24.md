# Continuous overlap theorem for balanced nine-run profiles with run lengths 4 to 24

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Suppose [0,128] is partitioned into nine alternating runs whose lengths all lie in [4,24], with A and B each of measure 64. Then max over real t of |A∩(B+t)| is at least 25. In normalized units (each color of measure 1), the lower bound is 25/64=0.390625, above 0.38063623. This extends the earlier complete eight-run result to a specified continuous nine-run family, not to unrestricted nine-run profiles or the general Erdős problem 36.

## Continuous-domain certificate

Interchanging colors if necessary, there are five A runs and four B runs. Let their internal cumulative prefixes be (a,c,e,g) and (b,d,f), respectively. The ordered endpoints are (0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128). Each within-color prefix list starts at 0, ends at 64, and has consecutive gaps in [4,24]. Round all seven internal prefixes to nearest multiples of 4 with consistent ties. The rounding map is monotone and commutes with addition of 4 and 24; hence it preserves the gap bounds and fixes the boundary prefixes. Every original profile belongs to a closed radius-two box centered at one of 735 A and 125 B lattice compositions.

For a pair of runs [V_i,V_{i+1}] of A and [V_j+t,V_{j+1}+t] of B, the overlap length equals the nonnegative part of the minimum of their two run lengths and the two cross-endpoint differences V_{i+1}−V_j−t and V_{j+1}−V_i+t. Summing all 20 disjoint run-pair overlap lengths gives the overlap. Select any moving shift t=V_p−V_r; the verifier tries 40 such choices, and each of the four forms for each pair is affine in the seven prefixes. An affine form's minimum on a box equals its center value minus radius times the L1 norm of its coefficient vector. Taking the clipped minimum and summing yields a valid lower bound.

For boxes where that test fails, choose the four shifts with largest center overlap and, for each, keep only the pairs with positive overlap at the center. The sum of their *unclipped* minima of affine forms is concave, is bounded above by actual overlap on feasible profiles, and takes its minimum over the box at a corner. Thus checking all 128 corners certifies the entire feasible box if the minimum is at least 25. Center ranking and pair selection are merely efficiency heuristics; passing bounds are exact.

Each unsuccessful box is subdivided into 128 closed children of half the radius. At the last two levels we discard empty boxes exactly by propagating the interval of feasible prefixes independently per color. Starting at [0,0], intersect [lo+4,hi+24] with each child prefix interval in order, with the last prefix fixed at 64. A resulting empty interval implies no feasible profile. The recurrence is exact because sums of real intervals are intervals and each allowed prefix depends only on its predecessor.

## Exact census

- Initial 91,875 radius-two boxes: 62,203 pass independent minima, 29,672 need coupled minima.
- Coupled test leaves 5,044.
- Radius-one children: 645,632 total, 639,881 pass, 5,751 remain.
- Radius-half children: 736,128 total, 425,077 empty, 311,025 pass, 26 remain.
- Radius-quarter children: 3,328 total, 1,832 empty, all 1,496 feasible boxes pass.

Every feasible profile is covered. All endpoint, coefficient, and threshold computations are exactly representable integer or binary dyadic arithmetic. The full verifier was independently replayed with every census matching.

## Standalone verifier

Save as nine-run-4-24-verifier.js and run under Node.js. No dependencies; the exhaustive calculation may take several minutes.

```javascript
// Standalone exact verifier. Run: node nine-run-4-24-verifier.js
// Dyadic coordinates of magnitude <= 128 are represented exactly in JS.
// Work may take several minutes. No dependencies.
// Nearest multiples of 4 for each prefix preserve gaps [4,24]: rounding is
// monotone and commutes with translation by either bound; 0 and 64 stay fixed.
// Each radius-2 prefix box is covered by its 128 closed radius-1 children,
// and likewise at subsequent subdivisions. Mask coordinates: a,c,e,g,b,d,f.
// All threshold tests lower bound true overlap at the selected moving shift:
// clipped independent minima, or selected pair minima summed and minimized
// on 128 corners by concavity. Selection at center is only a heuristic.
// Feasibility propagates independent prefix intervals for each color.
function check(label, got, want){ console.log(label,got); if(JSON.stringify(got)!==JSON.stringify(want)) throw Error("Wrong census at "+label); }
let P=[],Q=[];for(let a=4;a<=24;a+=4)for(let b=4;b<=24;b+=4)for(let c=4;c<=24;c+=4){let d=64-a-b-c;if(d>=4&&d<=24)Q.push([a,b,c,d]);for(let d=4;d<=24;d+=4){let e=64-a-b-c-d;if(e>=4&&e<=24)P.push([a,b,c,d,e])}}const K=[0,1,17,18,34,36,68,72,8,0].map(m=>Array.from({length:7},(_,k)=>m>>k&1)),V=([a,c,e,g,b,d,f])=>[0,a,a+b,c+b,c+d,e+d,e+f,g+f,g+64,128];let S=[];for(let p=0;p<10;p++)for(let r=1;r<=8;r++)if((p+r)%2==1){let L=[];for(let i=0;i<=8;i+=2)for(let j=1;j<=7;j+=2)L.push([[i+1,i,0],[j+1,j,0],[i+1,j,-1],[j+1,i,1]].map(([a,b,s])=>[a,b,s,K[a].reduce((v,k,l)=>v+Math.abs(k-K[b][l]+s*(K[p][l]-K[r][l])),0)]));S.push([p,r,L])}function pass(X,R){let W=V(X);return S.some(([p,r,L])=>L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h,w])=>W[a]-W[b]+h*(W[p]-W[r])-R*w))),0)>=25)}
let bad=[],worst=999;for(let A of P)for(let B of Q){let X=[A[0],A[0]+A[1],64-A[3]-A[4],64-A[4],B[0],B[0]+B[1],64-B[3]];if(!pass(X,2))bad.push(X);}check("initial",[P.length,Q.length,S.length,bad.length],[735,125,40,29672]);
function couple(X,R){let W=V(X),ranked=S.map(([p,r,L])=>[p,r,L,L.reduce((s,l)=>s+Math.max(0,Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))),0)]).sort((a,b)=>b[3]-a[3]);for(let [p,r,L,s] of ranked.slice(0,4)){if(s<25)break;let sel=L.filter(l=>Math.min(...l.map(([a,b,h])=>W[a]-W[b]+h*(W[p]-W[r])))>0);let ok=true;for(let m=0;m<128;m++){let Y=V(X.map((v,k)=>v+((m>>k&1)?R:-R))),z=0;for(let l of sel)z+=Math.min(...l.map(([a,b,h])=>Y[a]-Y[b]+h*(Y[p]-Y[r])));if(z<25){ok=false;break}}if(ok)return true}return false}
const coupled=bad.filter(X=>!couple(X,2));check("after radius-2 coupling",[coupled.length],[5044]);
function feasible(W,R){let lo=0,hi=0;for(let k=1;k<W.length;k++){let rad=k===W.length-1?0:R;lo=Math.max(W[k]-rad,lo+4);hi=Math.min(W[k]+rad,hi+24);if(lo>hi)return false}return true}
function split(C,R,useFeasibility){let empty=0,done=0,U=[];for(const X of C)for(let m=0;m<128;m++){const Y=X.map((v,k)=>v+((m>>k&1)?R:-R));if(useFeasibility&&(!feasible([0,...Y.slice(0,4),64],R)||!feasible([0,...Y.slice(4),64],R))){empty++;continue}if(!pass(Y,R)&&!couple(Y,R))U.push(Y);else done++}return {U,empty,done}}
let r1=split(coupled,1,false);check("radius 1",[r1.empty,r1.done,r1.U.length],[0,639881,5751]);
let rh=split(r1.U,.5,true);check("radius 1/2",[rh.empty,rh.done,rh.U.length],[425077,311025,26]);
let rq=split(rh.U,.25,true);check("radius 1/4",[rq.empty,rq.done,rq.U.length],[1832,1496,0]);
console.log("Verified bounded nine-run theorem: maximum overlap >= 25/64.");

```
