# Exact LP floor equality modulo 14 with one residue 7: support {1,2,6,9,10,11}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,2,6,9,10,11) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-12691011-floor-equality-2026-12-22.md) and is the sixth full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md), [the second](mod14-singleton7-1345812-floor-equality.md), [the third](mod14-singleton7-123458-floor-equality.md), [the fourth](mod14-singleton7-123456-floor-equality.md), and [the fifth](mod14-singleton7-1238910-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=81, |S|=32.

Let F(x)=min_r r·x/56 over the 123 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most68: at most one length14 pure column among residues1,9,11 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than68; adding the single7 gives length at most68 (we check through69 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length69 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+28)/56). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

Nine additional feasible ordinary numerator rows (denominator56) were needed to tighten the initial catalogue on the singleton-7 domain. They were each checked against all81 ordinary and32 singleton ordinary parts, with lift28. Initial discrepancies at lengths38–50 were thereby resolved; they were loose dual upper bounds, not actual LP gaps.

## Exact reproduction

Research lane and independent JavaScript replay each checked all 13,231,644 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,2,6,9,10,11],rows=[[4,8,24,36,40,44],[12,24,16,52,8,20],[20,40,8,12,32,52],[36,16,48,44,24,4],[44,32,40,4,48,36],[52,48,32,20,16,12],[56,8,24,8,56,16],[56,56,8,12,32,24],[56,24,56,24,8,20],[31,56,56,41,23,5],[5,9,24,33,38,56],[5,56,23,31,56,41],[56,56,16,24,8,20],[19,56,9,14,29,56],[20,56,8,12,56,24],[12,24,56,24,8,56],[9,56,56,18,20,29],[9,56,56,16,56,29],[12,56,16,24,8,56],[56,17,46,41,23,5],[56,9,24,9,38,16],[31,56,46,41,23,5],[29,9,24,9,38,56],[19,38,9,13,30,24],[32,9,56,11,38,15],[5,9,24,33,38,42],[56,30,13,20,17,22],[56,24,16,24,8,20],[12,24,16,24,8,20],[29,56,56,9,38,16],[16,56,38,29,56,9],[9,18,19,16,56,29],[16,56,56,29,19,9],[31,20,56,56,23,5],[29,56,24,9,38,16],[29,12,22,9,38,17],[29,11,56,9,38,16],[16,31,38,29,56,9],[29,9,24,9,38,18],[5,56,23,31,36,56],[14,56,56,15,26,14],[16,56,38,29,19,9],[16,31,56,29,19,9],[9,56,19,16,24,29],[11,56,17,15,56,23],[7,14,21,21,28,56],[7,14,21,21,28,35],[27,19,56,26,18,10],[15,30,34,23,17,11],[29,11,24,9,38,16],[11,56,17,15,26,23],[14,56,26,14,56,15],[9,18,19,16,24,29],[18,36,10,13,56,23],[11,22,17,15,56,23],[31,9,56,9,38,16],[56,17,56,17,22,13],[14,56,28,15,26,14],[14,28,56,15,26,14],[14,56,26,14,28,15],[18,36,10,13,30,23],[11,22,17,15,26,23],[14,27,26,14,56,15],[15,56,56,19,18,13],[25,20,34,23,17,11],[23,16,22,11,56,17],[15,29,32,20,16,12],[14,27,26,14,28,15],[13,25,20,15,56,18],[12,24,16,15,56,20],[26,13,22,10,36,17],[31,20,46,56,23,5],[13,25,20,15,26,18],[12,24,16,15,26,20],[31,20,46,41,23,5],[21,28,42,56,21,7],[14,14,21,14,28,56],[31,9,24,9,38,16],[8,15,21,18,26,56],[21,28,42,35,21,7],[16,32,40,56,20,8],[56,17,30,17,22,13],[26,17,56,17,22,13],[56,40,8,12,56,24],[56,23,56,23,10,18],[14,14,21,14,28,28],[8,15,21,18,26,33],[29,56,20,9,38,18],[20,56,8,12,32,24],[29,16,20,9,56,18],[20,40,8,12,56,24],[26,17,30,17,22,13],[56,23,20,23,10,18],[15,23,56,23,10,18],[56,21,56,21,14,14],[11,15,21,15,26,56],[8,16,20,16,24,56],[56,40,8,12,32,24],[15,23,20,23,10,18],[16,32,40,32,20,8],[56,20,32,20,16,12],[21,21,56,21,14,14],[29,16,20,9,38,18],[20,40,8,12,32,24],[24,20,32,20,16,12],[11,15,21,15,26,30],[8,16,20,16,24,32],[15,28,30,17,56,13],[15,28,30,17,22,13],[14,28,28,14,56,14],[14,28,28,14,28,14],[41,26,56,5,46,31],[35,14,56,7,42,21],[32,8,56,8,40,16],[56,26,36,5,46,31],[56,14,28,7,42,21],[56,8,24,8,40,16],[41,26,36,5,56,31],[35,14,28,7,56,21],[32,8,24,8,56,16],[41,26,36,5,46,31],[35,14,28,7,42,21],[32,8,24,8,40,16]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==81||S.length!==32||rows.length!==123||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=68;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==13231644)throw Error("census");console.log({n,dp});


```

Six other maximal opposite-free supports with one 7 remain open in this collection; no full modulus or prize claim.
