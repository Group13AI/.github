# Exact LP-floor rounding on residues {1,2,4,5,6,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every nonnegative integral count vector on R=(1,2,4,5,6,11) whose weighted sum is 0 modulo 14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most 14, by distinct partial sums before the last return. Let P consist of all 104 primitives, generated in increasing length. A partition can be refined into primitives. The LP maximizes the sum of primitive multiplicities subject to nonnegative real coefficients and equality in each count coordinate. It is feasible and bounded.

The verifier checks all 45 price rows (common denominator 56) are dual feasible. Let F(x)=floor(min_r r·x/56) on balanced counts. For each nonzero balanced vector with length at most 72 it checks a fitting primitive p with F(x−p)≥F(x)−1. Induction on length gives an integer partition with at least F(x) groups, while weak duality bounds the integer maximum by floor LP≤F(x). Thus equality holds on the finite region.

For arbitrary counts select an optimal basic LP solution with independent positive columns. Only residues 1,5,11 have length-14 primitives, all pure. No two can occur simultaneously in an optimal basis by complementary slackness: the two pure prices would equal 1/14, contradicting respectively the mixed primitives with nine 1s and one 5, three 1s and one 11, or nine 5s and one 11. The rank of the columns of length at least j bounds how many independent positive columns can have length at least j. The verifier computes the ranks by exact integer elimination. With no pure column the ranks at j=1,...,11 are all six, then j=12,13,14 have ranks 4,1,0, giving sum 71. With any single pure column allowed the final ranks are 4,2,1, giving sum 73. Thus every optimal independent basis has total column length at most 73. Floor all positive coefficients: the balanced integral remainder is zero or has length strictly less than 73. Its fractional coefficients are optimal for the remainder (an improvement would improve the original LP). Apply the finite-region result and restore the floored groups to achieve the original floor LP. This proves the theorem for all lengths.

**Exact census.** 18,347,188 balanced nonempty vectors through length 72: through 50, 2,319,407; lengths 51–60, 4,170,894; 61–66, 4,670,130; 67–72, 7,186,757. All final rows checked dual feasible against every primitive. Exact enumeration and independent replay of the tranches found zero unresolved cases. No claim for residue 7 or other supports.

**Standalone verifier (JavaScript, exact bounded integer arithmetic and BigInt rank elimination):**

```javascript
const R=[1,2,4,5,6,11],rows=[[4,8,16,20,24,44],[12,24,48,4,16,20],[20,40,24,44,8,52],[36,16,32,12,48,4],[44,32,8,52,40,36],[52,48,40,36,32,12],[56,56,8,24,56,8],[56,8,16,20,24,16],[20,56,24,56,8,24],[5,56,16,56,56,41],[20,56,24,16,8,56],[5,56,16,20,24,41],[31,56,26,56,46,5],[5,10,17,56,23,41],[20,56,24,16,8,24],[16,56,8,56,40,8],[16,56,10,23,36,10],[19,38,24,16,9,24],[5,10,16,20,24,41],[18,36,23,17,10,23],[32,8,16,20,56,16],[32,8,56,20,24,16],[16,30,10,23,36,10],[5,10,17,20,23,41],[11,56,20,18,17,23],[35,16,30,13,46,5],[32,8,16,20,24,16],[14,28,21,18,14,21],[11,22,20,18,17,23],[15,30,11,23,34,11],[13,25,18,19,20,18],[12,24,20,18,16,20],[31,20,26,15,56,5],[21,28,14,21,56,7],[16,32,8,24,56,8],[20,40,56,16,8,24],[20,40,24,56,8,24],[20,40,24,16,8,56],[20,40,24,16,8,24],[56,56,26,15,46,5],[56,56,14,21,42,7],[56,56,8,24,40,8],[31,20,26,15,46,5],[21,28,14,21,42,7],[16,32,8,24,40,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==104||rows.length!==45||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,14,0,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[9,0,0,1,0,0],[3,0,0,0,0,1],[0,0,0,9,0,1]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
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
 let t=Array.from({length:14},(_,j)=>rank([...non,...ex].filter(p=>len(p)>=j+1)));
 if(t.reduce((s,x)=>s+x,0)>73)throw Error('rank cap');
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
for(let l=1;l<=72;l++)enums(0,l,0,test);
if(n!==18347188)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});


```
