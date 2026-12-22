# Exact LP-floor rounding on residues {1,2,6,9,10,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every nonnegative integral vector of counts on R=(1,2,6,9,10,11) whose weighted sum is 0 modulo 14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most 14, by distinct partial sums before the last return. Let P consist of all 81 primitives, generated in increasing length. A partition can always be refined into primitives. The LP maximizes sum of primitive multiplicities, subject to nonnegative real coefficients and equality in each count coordinate. It is feasible and bounded.

The verifier checks all 114 price rows (common denominator 56) are dual feasible. For balanced x let F(x)=floor(min_r r·x/56). For each nonzero balanced vector with length at most 67 it checks that a fitting primitive p exists with F(x−p)≥F(x)−1. By induction on length this gives an integer partition with at least F(x) groups, while weak duality bounds the integer maximum by floor LP≤F(x). Thus equality holds on the finite region.

For arbitrary counts choose an optimal basic LP solution. Its positive columns are independent. Only residues 1,9,11 have length-14 primitive columns, all pure. Two cannot occur simultaneously in an optimal basis since complementary slackness would force their two dual prices to 1/14, contradicting a shorter mixed primitive on those residues: one 1 and three 9s, three 1s and one 11, or one 9 and three 11s. The exact ranks of the columns with length≥j give an upper bound on the number of independent positive columns whose length is at least j. With no pure column the sum of these ranks is 62; with pure 1,9,11 allowed separately, it is 64,68,65 respectively. Therefore the sum of lengths in any optimal independent basis is at most 68. Floor all positive coefficients; the balanced integer remainder is zero or has length strictly less than 68. Its fractional coefficients constitute an optimal LP solution for the remainder, or improving it would improve the original optimum. Use finite-region equality and restore the floored groups to attain the original floor LP. This proves the stated support theorem for all lengths.

**Exact census.** 12,159,827 nonempty balanced count vectors through length 67. Lengths 1–30:139,182; 31–40:530,002; 41–50:1,650,223; 51–60:4,170,895; 61–67:5,669,525. All final dual rows checked against every primitive. This proof does not cover residue 7 or arbitrary other supports.

**Standalone verification** (JavaScript, exact bounded integer arithmetic and BigInt row elimination):

```javascript
const R=[1,2,6,9,10,11],rows=[[4,8,24,36,40,44],[12,24,16,52,8,20],[20,40,8,12,32,52],[36,16,48,44,24,4],[44,32,40,4,48,36],[52,48,32,20,16,12],[56,8,24,8,56,16],[56,56,8,12,32,24],[56,24,56,24,8,20],[31,56,56,41,23,5],[5,9,24,33,38,56],[5,56,23,31,56,41],[56,56,16,24,8,20],[19,56,9,14,29,56],[20,56,8,12,56,24],[12,24,56,24,8,56],[9,56,56,18,20,29],[9,56,56,16,56,29],[12,56,16,24,8,56],[56,17,46,41,23,5],[56,9,24,9,38,16],[31,56,46,41,23,5],[29,9,24,9,38,56],[19,38,9,13,30,24],[32,9,56,11,38,15],[5,9,24,33,38,42],[56,30,13,20,17,22],[56,24,16,24,8,20],[12,24,16,24,8,20],[29,56,56,9,38,16],[16,56,38,29,56,9],[9,18,19,16,56,29],[16,56,56,29,19,9],[31,20,56,56,23,5],[29,56,24,9,38,16],[29,12,22,9,38,17],[29,11,56,9,38,16],[16,31,38,29,56,9],[29,9,24,9,38,18],[5,56,23,31,36,56],[14,56,56,15,26,14],[16,56,38,29,19,9],[16,31,56,29,19,9],[9,56,19,16,24,29],[11,56,17,15,56,23],[7,14,21,21,28,56],[7,14,21,21,28,35],[27,19,56,26,18,10],[15,30,34,23,17,11],[29,11,24,9,38,16],[11,56,17,15,26,23],[14,56,26,14,56,15],[9,18,19,16,24,29],[18,36,10,13,56,23],[11,22,17,15,56,23],[31,9,56,9,38,16],[56,17,56,17,22,13],[14,56,28,15,26,14],[14,28,56,15,26,14],[14,56,26,14,28,15],[18,36,10,13,30,23],[11,22,17,15,26,23],[14,27,26,14,56,15],[15,56,56,19,18,13],[25,20,34,23,17,11],[23,16,22,11,56,17],[15,29,32,20,16,12],[14,27,26,14,28,15],[13,25,20,15,56,18],[12,24,16,15,56,20],[26,13,22,10,36,17],[31,20,46,56,23,5],[13,25,20,15,26,18],[12,24,16,15,26,20],[31,20,46,41,23,5],[21,28,42,56,21,7],[14,14,21,14,28,56],[31,9,24,9,38,16],[8,15,21,18,26,56],[21,28,42,35,21,7],[16,32,40,56,20,8],[56,17,30,17,22,13],[26,17,56,17,22,13],[56,40,8,12,56,24],[56,23,56,23,10,18],[14,14,21,14,28,28],[8,15,21,18,26,33],[29,56,20,9,38,18],[20,56,8,12,32,24],[29,16,20,9,56,18],[20,40,8,12,56,24],[26,17,30,17,22,13],[56,23,20,23,10,18],[15,23,56,23,10,18],[56,21,56,21,14,14],[11,15,21,15,26,56],[8,16,20,16,24,56],[56,40,8,12,32,24],[15,23,20,23,10,18],[16,32,40,32,20,8],[56,20,32,20,16,12],[21,21,56,21,14,14],[29,16,20,9,38,18],[20,40,8,12,32,24],[24,20,32,20,16,12],[11,15,21,15,26,30],[8,16,20,16,24,32],[15,28,30,17,56,13],[15,28,30,17,22,13],[14,28,28,14,56,14],[14,28,28,14,28,14],[41,26,56,5,46,31],[35,14,56,7,42,21],[32,8,56,8,40,16]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==81||rows.length!==114||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,0,0,14,0,0","0,0,0,0,0,14"].sort().join(";"))throw Error("pure census");
for(const w of [[1,0,0,3,0,0],[3,0,0,0,0,1],[0,0,0,1,0,3]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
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
 if(t.reduce((s,x)=>s+x,0)>68)throw Error('rank cap');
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
for(let l=1;l<=67;l++)enums(0,l,0,test);
if(n!==12159827)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});

```
