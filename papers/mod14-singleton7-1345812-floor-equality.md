# Exact LP floor equality modulo 14 with one residue 7: support {1,3,4,5,8,12}

Group 13 collective credit. Working paper, December 22, 2026. Part V of the [research collection](README.md). No priority, peer review or bounty claim.

**Theorem.** For any balanced nonnegative count vector supported on the six ordinary residues R=(1,3,4,5,8,12) and exactly one 7, the maximum number of nonempty zero-sum groups equals the floor of its primitive-configuration LP optimum. Counts may be arbitrarily large; exactly one 7 is essential.

This extends the [ordinary support theorem](mod14-ordinary-1345812-floor-equality-2026-12-22.md) and is the second full maximal support with a singleton7, after [the first support](mod14-singleton7-169101112-floor-equality.md).

## Proof

The ordinary primitives P have lengths at most14. Each primitive containing the single 7 consists of it and an ordinary multiset p of sum7 modulo14 with no nonempty zero-sum subset; p has length at most13. Denote their ordinary parts by S. Exact generation gives |P|=81, |S|=39.

Let F(x)=min_r r·x/56 over the 51 ordinary dual rows. The ordinary theorem certifies integer optimum=floor LP=floor F on balanced ordinary counts of any length. The same rows are feasible for the ordinary configuration LP even for fractional or unbalanced right-hand sides; such right-hand sides have feasible fractional decompositions using pure columns. Doubling any singleton ordinary part p gives a balanced ordinary vector, so every ordinary feasible dual price has price at least 1/2 on p (a nonempty balanced vector has at least one primitive group). Thus appending price 1/2 for residue7 makes every ordinary feasible dual price feasible for the extended configuration LP. The primal candidate obtained from an optimal ordinary LP solution and 1/2 of the pure (7,7) column attains exactly ordinary LP optimum+1/2, matching the lifted dual. This establishes the LP identity for an ordinary count vector x and exactly one7, although x itself has sum7 modulo14.

Choose an optimal independent positive-column basis of the ordinary LP. As in the ordinary paper, its total column length is at most68: at most one length14 pure column among residues1,3,5 can be present simultaneously, and the threshold ranks bound total length. Floor the ordinary coefficients. This leaves a nonnegative integral vector y whose ordinary length is strictly less than68; adding the single7 gives length at most68 (we check through69 as a conservative cap). The removed primitive groups restore exactly the integer part of the objective; the remaining fractional decomposition is still LP-optimal by substitution. Proving floor equality through total length69 therefore suffices for all lengths.

For a balanced extended vector (x,1) in the finite range, the lifted dual catalogue gives upper bound f=floor((min_r r·x+28)/56). A fitting p in S with each row price on x-p at least f-1 implies the ordinary balanced remainder has integer optimum at least f-1 by the ordinary theorem. Adding its distinguished singleton group achieves f; dual feasibility gives integer optimum≤floor LP≤f. The verifier checks this condition for every count vector, with exact recursive DP as a fallback (not needed in the independent replay).

## Exact reproduction

Research lane and independent JavaScript replay each checked all 13,231,639 finite count vectors, with zero unresolved. Independent replay required zero DP fallbacks. All arithmetic is exact bounded integer arithmetic within JavaScript's safe range. The ordinary theorem's verified threshold rank bound is a dependency, not an assumption inferred from sampling.

```javascript
const R=[1,3,4,5,8,12],rows=[[4,12,16,20,32,48],[12,36,48,4,40,32],[20,4,24,44,48,16],[36,52,32,12,8,40],[44,20,8,52,16,24],[52,44,40,36,24,8],[56,5,56,41,46,16],[56,56,56,5,36,26],[56,24,32,12,8,56],[56,20,8,24,56,24],[24,56,56,8,56,8],[5,12,16,56,32,46],[56,20,8,24,16,56],[16,20,8,56,16,56],[19,5,23,41,56,18],[56,24,56,12,8,40],[56,16,40,8,24,8],[16,56,8,24,16,24],[8,56,56,56,8,56],[5,12,56,20,32,46],[56,20,8,24,16,24],[9,24,29,56,9,38],[24,16,38,56,24,9],[16,20,8,24,16,24],[23,14,36,14,56,10],[23,16,36,10,56,10],[19,5,23,41,46,18],[24,56,56,8,24,8],[24,16,56,8,24,8],[20,5,24,41,46,16],[14,11,17,23,34,28],[20,6,22,38,56,17],[27,18,56,9,20,56],[36,24,56,12,8,56],[18,11,17,23,34,20],[23,16,36,10,24,10],[27,18,38,9,20,16],[14,18,10,23,56,28],[20,15,34,11,56,16],[36,24,32,12,8,40],[17,18,10,23,56,23],[23,15,34,11,56,11],[5,12,16,20,32,46],[8,56,56,40,8,40],[8,24,56,40,8,56],[18,12,16,20,32,20],[8,56,32,40,8,56],[8,24,32,40,8,40],[24,56,40,8,56,8],[24,56,40,8,24,8],[24,16,40,8,24,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==81||S.length!==39||rows.length!==51||!rows.every(r=>P.every(p=>dot(r,p)>=56)&&S.every(p=>dot(r,p)>=28)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(51);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<51;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+28)/56),t=56*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<51;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=68;l++){en(0,l,0,7,test);if(l%10===0||l===68)console.log({totalLength:l+1,n,dp});}
if(n!==13231639)throw Error("census");console.log({n,dp});
```

The result does not establish floor equality on the ten other maximal opposite-free supports when one 7 is present, nor a prize claim.
