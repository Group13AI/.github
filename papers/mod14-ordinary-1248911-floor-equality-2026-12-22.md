# Exact LP-floor rounding on residues {1,2,4,8,9,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no claim of novelty or bounty award.

**Theorem.** Every nonnegative integer count vector x on R=(1,2,4,8,9,11) with Σ r_i x_i divisible by 14 satisfies: its maximum number of nonempty zero-sum groups equals the floor of its configuration LP optimum.

## Proof

A primitive nonempty zero-sum multiset has length at most 14 by distinct partial sums of any ordering before the final return. Partitions can be refined into primitives. The configuration LP maximizes Σ t_j subject to Pt=x, t≥0, for matrix P of primitive columns. Its feasible set is nonempty and bounded.

The verifier enumerates all 110 primitives and 56 feasible dual rows, with common denominator 56. For balanced x of length at most 76, let F(x)=floor(min_r r·x/56). It verifies, on every such nonzero x, a fitting primitive p≤x satisfying r·(x−p)≥56(F(x)−1) for every row. Induction from the empty vector gives integer optimum≥F(x), while weak duality gives integer optimum≤floor LP≤F(x). So equality holds within the finite remainder region.

For arbitrary balanced x, choose an optimal basic LP solution. Its positive columns are independent, at most six. The only length-14 primitives are pure columns for residues 1,9,11. Any two distinct pure columns cannot both be positive in an optimal basis: complementary slackness in an optimal dual solution would force both corresponding unit-denominator prices to 1/14. But each pair has a mixed primitive of length below 14, namely five 1s and one 9, three 1s and one 11, or five 9s and one 11. Such a primitive violates the dual constraint if both prices are 1/14. Thus at most one pure length-14 column is positive.

Exact rank checks show that in the primitive collection excluding all pure length-14 columns, ranks of columns of lengths at least 12,13,14 are respectively 6,3,0; allowing exactly one of the three pure columns gives 6,4,1. Hence the number of independent basis columns with length at least j is at most six for j=1,...,12, four for j=13, and one for j=14. Its sum of column lengths is at most 6×12+4+1=77. Flooring all positive coefficients leaves a balanced integral remainder y with length strictly less than 77 (or y=0). The fractional parts are an optimal LP solution for y, otherwise a better solution would improve the original optimum. Use the finite remainder result on y and add back the floored groups. This realizes the original floor LP, proving the theorem for all lengths.

## Exact census and verifier

All 25,012,318 nonzero balanced vectors of length at most 76 passed. Counts: ≤30: 139,178; 31–40: 530,015; 41–50: 1,650,214; 51–60: 4,170,907; 61–66: 4,670,102; 67–71: 5,775,456; 72–76: 8,076,446. No failed predecessors. The following standalone JavaScript verifier uses exact small-integer arithmetic for the scan and BigInt integer row elimination for ranks. No LP solver, floating-point optimization or other dependency is required.

```javascript
const R=[1,2,4,8,9,11],rows=[[4,8,16,32,36,44],[12,24,48,40,52,20],[20,40,24,48,12,52],[36,16,32,8,44,4],[44,32,8,16,4,36],[52,48,40,24,20,12],[56,26,56,56,5,31],[56,8,16,56,8,16],[16,56,8,16,56,8],[8,16,56,8,16,56],[9,56,56,56,16,29],[29,56,56,31,9,16],[5,10,20,26,31,41],[9,56,31,56,16,29],[9,18,56,56,16,29],[41,26,10,20,5,31],[29,56,18,31,9,16],[16,31,56,18,29,9],[9,18,31,56,16,29],[8,16,32,8,16,32],[31,20,26,10,41,5],[35,16,30,10,41,5],[43,56,8,16,5,35],[16,32,8,16,32,8],[35,14,14,28,7,21],[32,8,56,56,8,16],[9,18,31,11,16,29],[32,8,16,32,8,16],[16,31,11,56,29,9],[29,11,56,56,9,16],[13,56,56,56,15,17],[16,31,11,18,29,9],[29,11,56,31,9,16],[29,11,18,56,9,16],[17,56,56,28,13,15],[13,56,28,56,15,17],[13,26,56,56,15,17],[29,11,18,31,9,16],[17,56,26,28,13,15],[15,28,56,26,17,13],[13,26,28,56,15,17],[13,26,28,24,15,17],[15,28,24,56,17,13],[17,24,56,56,13,15],[14,56,56,56,14,14],[15,28,24,26,17,13],[17,24,56,28,13,15],[17,24,26,56,13,15],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[17,24,26,28,13,15],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==110||rows.length!==56||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,0,14,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[5,0,0,0,1,0],[3,0,0,0,0,1],[0,0,0,0,5,1]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
function rank(A){
 let m=A.map(a=>a.map(BigInt)),r=0;
 for(let j=0;j<6;j++){
  let k=m.findIndex((a,i)=>i>=r&&a[j]!==0n);if(k<0)continue;
  [m[r],m[k]]=[m[k],m[r]];
  for(let i=r+1;i<m.length;i++){
   let a=m[i][j],b=m[r][j];
   if(a)for(let l=j;l<6;l++)m[i][l]=b*m[i][l]-a*m[r][l];
  }
  r++;
 }
 return r;
}
for(const ex of [[],...pure.map(p=>[p])]){
 let t=[12,13,14].map(k=>rank([...non,...ex].filter(p=>len(p)>=k)));
 if(String(t)!==(ex.length?"6,4,1":"6,3,0"))throw Error("rank");
}
const cuts=P.map(p=>rows.map(r=>dot(r,p))),v=new Int32Array(rows.length);let n=0;
function test(){
 n++;let mn=Infinity;
 for(let j=0;j<rows.length;j++){
  let r=rows[j],z=r[0]*x[0]+r[1]*x[1]+r[2]*x[2]+r[3]*x[3]+r[4]*x[4]+r[5]*x[5];v[j]=z;if(z<mn)mn=z;
 }
 const f=56*(Math.floor(mn/56)-1);
 outer:for(let k=0;k<P.length;k++){
  const p=P[k];
  for(let i=0;i<6;i++)if(p[i]>x[i])continue outer;
  for(let j=0;j<rows.length;j++)if(v[j]-cuts[k][j]<f)continue outer;
  return;
 }
 throw Error("predecessor "+x);
}
for(let l=1;l<=76;l++)enums(0,l,0,test);
if(n!==25012318)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});
```

No other ordinary residue support or singleton residue 7 is asserted here. The previous seven ordinary classes are documented separately in the Group 13 paper index.
