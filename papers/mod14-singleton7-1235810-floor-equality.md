# Exact LP floor equality modulo 14 with one residue 7: support {1,2,3,5,8,10}

Group 13 collective credit. Working paper, December 23, 2026. Part V of the [research collection](README.md). No novelty, peer-review or bounty claim.

**Theorem.** Every balanced nonnegative integral count vector on ordinary residues R=(1,2,3,5,8,10) plus exactly one residue 7 has zero-sum partition optimum equal to the floor of its primitive-configuration LP optimum, at arbitrary length. Exactly one 7 is essential.

## Proof

This uses the [ordinary support certificate](mod14-ordinary-1235810-floor-equality-2026-12-22.md) and the [preceding singleton certificate](mod14-singleton7-12691011-floor-equality.md).

Let P be the ordinary minimal nonempty zero-sum columns of length at most 14. Let S be the ordinary parts of singleton-7 primitives, generated as nonempty ordinary multisets of sum 7 modulo 14 with length at most 13 and no ordinary zero-sum submultiset. The exact catalogues have 115 and 40 entries. All extended primitives are ordinary, a singleton-7 primitive, or (7,7).

For any feasible ordinary LP dual r (unscaled), and any p in S, the balanced ordinary multiset 2p has at least one ordinary primitive in a partition, giving r·p≥1/2. Extending r by price 1/2 for 7 is feasible for the extended LP. Conversely the ordinary fractional solution plus half of (7,7) is feasible for the extended LP. The ordinary LP is feasible for arbitrary nonnegative right-hand sides using fractional pure columns and bounded, so strong duality gives extended LP value = ordinary LP value + 1/2.

As proved in the ordinary certificate, an optimal independent positive ordinary basis has sum of column lengths at most 72 (threshold ranks 6 for lengths 1–8, 5 for 9–12, 3 for 13, 1 for 14, at most one pure length-14 column). Floor the basis coefficients. Their removal leaves nonnegative integral ordinary counts of sum 7 modulo 14 and length strictly less than 72; the remaining fractional solution is still optimal by substitution. The singleton extended remainder has length at most 72. We verify through total length 73 conservatively. Restoring the removed groups then proves equality at arbitrary length.

On each bounded extended vector (x,1), the 108 ordinary numerator rows r/14 are feasible, and lift by 7/14. Thus f=floor((min_r r·x+7)/14) is an integral upper bound. If some fitting p in S has every r·(x−p)≥14(f−1), the ordinary balanced remainder x−p has length at most 71. In the ordinary certificate's bounded range its optimum equals the floor of the minimum row value /14. This gives ≥f−1 ordinary groups, plus one singleton group. If x−p=0 the assertion follows directly. Integer optimum≤floor LP≤f closes the chain. The finite verifier proves the fitting property for every vector, with an exact DP fallback included but never reached.

## Exact reproduction

Independent root replay from the public ordinary rows checked 18,345,879 balanced count vectors, zero missed bounds, zero DP fallbacks. The research lane independently reported the same census. All integer values fit the JavaScript safe-integer range. No dual repairs were needed. The ordinary theorem and its exact rank bounds are explicit proof dependencies.

```javascript
const R=[1,2,3,5,8,10],rows=[[1,2,3,5,8,10],[3,6,9,1,10,2],[5,10,1,11,12,8],[9,4,13,3,2,6],[11,8,5,13,4,12],[13,12,11,9,6,4],[14,3,3,5,8,8],[2,14,4,14,6,14],[2,14,14,14,2,6],[14,14,5,3,4,5],[14,3,4,4,6,14],[14,14,2,14,14,2],[14,4,6,3,2,14],[2,3,4,14,6,8],[14,4,4,3,6,6],[2,3,4,4,8,8],[14,5,3,5,8,4],[14,4,5,3,4,6],[3,14,6,9,2,6],[14,4,6,3,2,6],[14,5,4,2,6,4],[2,4,14,14,2,6],[3,5,6,7,4,5],[2,3,4,6,6,8],[4,5,6,2,8,4],[4,3,4,4,6,8],[3,3,3,5,8,8],[14,6,2,14,10,2],[4,4,4,3,7,6],[7,14,5,3,4,14],[3,4,6,9,2,14],[4,5,5,5,5,5],[4,6,7,2,8,3],[5,5,4,3,6,5],[3,4,6,9,2,6],[5,5,5,2,7,4],[7,14,5,3,4,5],[7,4,5,3,4,6],[4,14,8,2,14,2],[7,14,3,5,14,4],[7,4,6,5,2,6],[7,14,4,4,14,3],[5,5,5,3,6,4],[8,14,6,3,3,14],[8,4,6,3,3,14],[6,5,4,2,6,4],[8,14,6,4,2,14],[4,14,8,2,10,2],[7,14,4,4,8,3],[6,14,2,8,10,6],[8,4,6,3,3,6],[4,6,8,2,14,2],[7,5,3,5,14,4],[7,14,3,5,8,4],[7,6,4,4,14,3],[14,14,2,8,10,2],[14,6,2,8,14,2],[8,14,6,4,2,6],[8,4,6,4,2,6],[2,14,5,14,4,7],[9,14,6,3,2,6],[9,4,6,3,2,14],[2,4,5,14,4,14],[7,6,5,14,14,2],[8,6,2,14,14,4],[2,14,6,14,2,14],[2,4,5,14,4,7],[9,4,6,3,2,6],[7,5,3,14,8,4],[4,6,8,2,10,2],[7,6,4,4,8,3],[8,6,3,5,8,3],[8,14,4,14,14,2],[2,4,6,14,2,6],[8,14,4,14,10,2],[9,14,2,14,10,3],[8,6,4,14,14,2],[9,6,2,14,14,3],[7,14,5,5,14,2],[8,14,4,6,14,2],[9,14,2,8,14,3],[2,14,14,7,5,6],[8,6,4,14,10,2],[2,4,14,8,4,14],[7,6,5,5,10,2],[8,6,4,6,10,2],[9,6,2,8,10,3],[2,14,14,9,3,14],[2,4,14,6,6,6],[2,14,14,8,4,6],[2,14,5,8,4,7],[2,4,14,7,5,6],[9,6,3,7,10,2],[2,4,14,8,4,6],[2,4,5,8,4,14],[2,4,5,8,4,7],[2,14,14,9,3,6],[2,14,6,9,3,14],[2,4,14,9,3,6],[2,14,6,9,3,6],[2,4,6,9,3,14],[2,4,6,9,3,6],[10,6,2,8,10,2],[2,14,14,10,2,14],[2,14,14,10,2,6],[2,14,6,10,2,14],[2,4,14,10,2,6],[2,4,6,10,2,6]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let x=Array(6).fill(0),P=[],S=[];
function en(i,left,s,r,fn){if(i===5){x[i]=left;if((s+left*R[5])%14===r)fn();return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],r,fn)}}
const fit=(p,x)=>p.every((v,i)=>v<=x[i]);
for(let l=1;l<=14;l++)en(0,l,0,0,()=>{if(!P.some(p=>fit(p,x)))P.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,7,()=>{if(!P.some(p=>fit(p,x)))S.push([...x])});
if(P.length!==115||S.length!==40||rows.length!==108||!rows.every(r=>P.every(p=>dot(r,p)>=14)&&S.every(p=>dot(r,p)>=7)))throw Error("catalogue");
const cuts=S.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0,dp=0;const memo=new Map([["0,0,0,0,0,0",0]]);
function opt(a){let key=a.join(","),z=memo.get(key);if(z!==undefined)return z;let b=-1;for(const p of P)if(fit(p,a))b=Math.max(b,1+opt(a.map((v,i)=>v-p[i])));if(b<0)throw Error("no partition");memo.set(key,b);return b;}
function test(){n++;let mn=Infinity;for(let j=0;j<rows.length;j++){const r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;}let f=Math.floor((mn+7)/14),t=14*(f-1);
outer:for(let k=0;k<S.length;k++){let p=S[k];for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<t)continue outer;return;}
dp++;let best=-1;for(const p of S)if(fit(p,x))best=Math.max(best,1+opt(x.map((v,i)=>v-p[i])));if(best!==f)throw Error("failed "+x+" "+f+" "+best);}
for(let l=1;l<=72;l++){en(0,l,0,7,test);if(l%10===0)console.log({totalLength:l+1,n,dp});}
if(n!==18345879)throw Error("census");console.log({n,dp});
```

This is the seventh of twelve maximal ordinary opposite-free supports with a singleton 7. Five remain; arbitrary multiplicities of 7 need a separate argument. It does not resolve Omega or a bounty problem.
