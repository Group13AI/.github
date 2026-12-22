# Exact modulo-14 LP rounding with residue 7 on support {1,6,9,10,11,12,7}

Group 13 collective credit. Working paper, December 22, 2026. Part V of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem.** Every balanced finite multiset supported on {1,6,9,10,11,12,7} has integer maximum zero-sum group count equal to floor of the unrestricted primitive-configuration LP optimum. This extends the [ordinary support theorem](mod14-ordinary-169101112-floor-equality-2026-12-22.md) to any multiplicity of residue7 on this particular support; it does not prove the other eleven maximal singleton supports.

Remove pairs of 7 by the exact rational-scaling exchange in the [ordinary modulo-14 theorem](mod14-all-ordinary-residue-types-floor-equality.md). Thus only exactly one7 needs new work. Write the ordinary counts b, whose total weighted residue is7 modulo14.

## LP identity and remainder cap

The ordinary primitive LP L(b) is feasible even for ordinary unbalanced integer b: each residue r has a pure primitive of length ord(r), permitting fractional multiples. Any ordinary dual y satisfies y·p≥1/2 for every singleton-7 primitive p+e7, because 2p is nonempty and ordinary balanced and can be partitioned into at least one primitive. Thus the lifted dual (y,1/2) is feasible for the unrestricted LP, including the pure pair77. Conversely an ordinary optimal primal plus half a copy of77 is feasible. Strong duality gives the exact value L(b)+1/2.

Choose an optimal ordinary independent basis; the rank threshold and pure-column clashes proven in the linked ordinary theorem imply sum of positive basis-column lengths≤57, regardless of whether b itself is balanced. Append the half77 column of length2 and floor all coefficients. The integer remainder retains one7, has total length strictly less than59, and is balanced; its fractional solution is optimal, otherwise an improvement would improve the original LP. It suffices to verify all singleton-7 balanced counts through total58.

## Exact core

The prior ordinary rows are lifted by adding price28 on residue7 (denominator56). There are80 ordinary primitives and22 singleton-7 primitives (ordinary part weight7, no contained ordinary primitive). Test all rows on both classes. For singleton counts define f as floor of their cheapest price. A fitting ordinary or singleton primitive leaving floor price≥f−1 gives the induction step; a singleton removal leaves an ordinary balanced count, which is handled by the ordinary linked theorem and its finite certificate (ordinary remainder length is at most56 since at least two atoms are removed). A pure77 cannot fit. Together with feasible prices and the ordinary certificates this gives equality on the finite core. Root and lane independently checked every singleton subrange using the exact predecessor scan, no remaining misses.

Counts by total length: ≤30 115,891;31–40 465,789;41–50 1,488,803;51–58 2,782,447; total4,852,930. All149 rows are feasible. The exact LP remainder argument extends the finite proof to all lengths.

## Standalone singleton-core verifier

This script uses the previously certified ordinary theorem's finite core through56 as the ordinary-predecessor base; its price rows are the same rows. It requires Node only.

```javascript
const rows=[[4,24,36,40,44,48],[12,16,52,8,20,32],[20,8,12,32,52,16],[36,48,44,24,4,40],[44,40,4,48,36,24],[52,32,20,16,12,8],[56,8,12,32,24,56],[12,56,16,24,20,56],[12,56,16,24,56,32],[12,56,16,56,20,32],[16,12,56,56,24,24],[8,20,16,56,32,56],[56,16,20,16,20,56],[56,8,12,56,24,16],[16,56,56,12,16,24],[16,56,20,56,12,24],[20,56,16,24,56,16],[12,16,16,24,56,56],[12,16,16,56,20,56],[56,56,24,8,20,56],[56,56,8,56,16,20],[20,56,56,56,12,16],[24,56,56,16,12,8],[24,56,16,56,56,12],[12,16,24,8,56,56],[56,8,12,32,24,16],[12,56,16,24,20,32],[12,16,16,24,20,56],[12,16,16,24,20,32],[12,16,20,16,56,32],[16,12,16,24,24,24],[56,16,20,16,20,24],[12,56,20,16,20,56],[12,56,24,8,20,32],[16,56,16,24,16,56],[16,56,20,16,12,24],[16,32,20,56,12,24],[20,16,16,24,20,16],[12,16,20,16,20,32],[56,16,24,8,20,56],[56,16,12,56,20,16],[20,56,20,16,12,16],[24,56,20,16,56,8],[24,56,20,16,12,8],[20,8,12,56,24,16],[12,16,24,8,20,56],[20,56,12,56,16,16],[16,24,56,12,16,56],[56,24,8,56,16,20],[16,24,56,12,16,24],[16,20,56,12,20,24],[12,16,24,8,56,32],[16,56,56,20,8,24],[12,16,24,8,20,32],[8,20,16,24,56,56],[56,56,8,40,16,20],[20,32,56,56,12,16],[24,24,56,20,16,12],[24,20,16,56,20,12],[24,20,16,24,20,12],[20,56,12,32,16,16],[16,32,20,16,12,56],[20,16,12,56,20,16],[24,32,56,56,12,8],[24,32,56,16,12,8],[16,24,20,16,16,24],[16,24,24,12,16,24],[20,24,20,16,16,16],[56,16,12,32,20,16],[20,8,12,32,24,16],[16,32,20,16,12,24],[20,32,20,16,12,16],[24,28,20,16,16,12],[24,32,20,16,12,8],[20,16,12,32,20,16],[20,24,12,56,16,16],[56,24,8,40,16,20],[16,40,56,20,8,24],[8,20,16,24,56,40],[16,56,32,20,8,24],[20,24,12,32,16,16],[32,24,8,56,16,20],[8,20,16,24,32,56],[32,24,8,40,16,20],[16,40,32,20,8,24],[8,20,16,24,32,40],[14,56,14,56,14,56],[14,56,14,28,14,56],[14,20,14,56,18,56],[14,56,14,56,14,28],[14,20,14,28,18,56],[14,56,14,28,14,28],[14,20,14,56,18,28],[14,24,14,56,16,56],[16,56,14,56,14,24],[14,56,16,24,14,56],[14,20,14,28,18,28],[14,24,14,28,16,56],[14,24,14,56,16,28],[16,56,14,28,14,24],[16,28,14,56,14,24],[14,28,16,24,14,56],[14,56,16,24,14,28],[20,56,14,56,14,16],[14,14,14,56,22,56],[14,56,20,16,14,56],[14,24,14,28,16,28],[16,28,14,28,14,24],[14,28,16,24,14,28],[20,56,14,28,14,16],[20,28,14,56,14,16],[14,14,14,28,22,56],[14,14,14,56,22,28],[14,28,20,16,14,56],[14,56,20,16,14,28],[20,56,12,56,15,16],[15,56,23,17,11,56],[11,17,15,56,23,56],[23,30,17,22,13,11],[17,11,13,30,23,22],[13,22,23,11,17,30],[23,56,11,34,15,17],[23,26,11,56,15,17],[14,16,14,56,20,56],[15,34,23,17,11,56],[11,17,15,26,23,56],[15,56,23,17,11,26],[11,17,15,56,23,34],[21,28,14,28,14,14],[23,26,11,34,15,17],[15,56,20,16,12,56],[12,16,15,56,20,56],[14,14,14,28,21,28],[14,28,21,14,14,28],[15,34,23,17,11,26],[11,17,15,26,23,34],[20,56,12,32,15,16],[20,26,12,56,15,16],[15,32,20,16,12,56],[12,16,15,26,20,56],[15,56,20,16,12,26],[12,16,15,56,20,32],[14,28,14,56,14,56],[20,26,12,32,15,16],[15,32,20,16,12,26],[12,16,15,26,20,32],[14,28,14,28,14,56],[14,28,14,56,14,28],[14,28,14,28,14,28]],R=[1,6,9,10,11,12],p=[],sp=[];
let x=Array(6).fill(0);
function en(i,left,s,fn){if(i===5){x[i]=left;fn((s+left*12)%14);return}for(let k=0;k<=left;k++){x[i]=k;en(i+1,left-k,s+k*R[i],fn)}}
for(let l=1;l<=14;l++)en(0,l,0,s=>{if(s===0&&!p.some(q=>q.every((v,i)=>v<=x[i])))p.push([...x])});
for(let l=1;l<=13;l++)en(0,l,0,s=>{if(s===7&&!p.some(q=>q.every((v,i)=>v<=x[i])))sp.push([...x])});
const dot=(q,r)=>q.reduce((s,v,i)=>s+v*r[i],0);
if(p.length!==80||sp.length!==22||rows.length!==149||!rows.every(r=>p.every(q=>dot(q,r)>=56)&&sp.every(q=>dot(q,r)>=28)))throw Error("catalogue");
const all=[...p.map(q=>[q,0]),...sp.map(q=>[q,1])],cuts=all.map(([q,s])=>rows.map(r=>dot(q,r)+28*s));
let n=0,vals=new Int32Array(rows.length);
function test(){
 n++;let best=Infinity;
 for(let j=0;j<rows.length;j++){const z=dot(x,rows[j])+28;vals[j]=z;if(z<best)best=z}
 const tar=56*(Math.floor(best/56)-1);
 outer:for(let j=0;j<all.length;j++){const [q]=all[j];if(!q.every((v,i)=>v<=x[i]))continue;for(let k=0;k<rows.length;k++)if(vals[k]-cuts[j][k]<tar)continue outer;return}
 throw Error("predecessor "+x);
}
for(let l=0;l<=57;l++)en(0,l,0,s=>{if(s===7)test()});
if(n!==4852930)throw Error("census "+n);
console.log({verified:n});
```
