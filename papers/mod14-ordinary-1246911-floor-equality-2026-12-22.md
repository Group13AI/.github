# Exact LP-floor rounding on residues {1,2,4,6,9,11} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified.

**Theorem.** Every nonnegative integral count vector on R=(1,2,4,6,9,11) whose weighted sum is 0 modulo 14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most 14, by distinct partial sums before the last return. Let P consist of all 91 primitives, generated in increasing length. A partition can be refined into primitives. The LP maximizes the sum of primitive multiplicities subject to nonnegative real coefficients and equality in each count coordinate. It is feasible and bounded.

The verifier checks all 123 price rows (common denominator 56) for dual feasibility. Define F(x)=floor(min_r r·x/56) for balanced x. For each nonzero balanced vector with length at most 72, it checks that a fitting primitive p exists with F(x−p)≥F(x)−1. By induction on length, an integer partition attains at least F(x) groups, while weak duality bounds the integer maximum by floor LP≤F(x). Thus equality holds on the finite region.

For arbitrary counts choose an optimal basic LP solution with independent positive columns. Only residues 1,9,11 have length-14 primitives, all pure. Two different pure columns cannot both be positive in any optimal solution: complementary slackness would force their dual prices to 1/14, contradicting respectively the mixed primitive consisting of five 1s and one 9, three 1s and one 11, or five 9s and one 11. The rank of columns of length≥j bounds the number of independent positive columns of length≥j. The sum of these ranks is computed exactly: 70 with no pure column, 72 with pure 1 alone allowed, 72 with pure 9, 73 with pure 11. Hence an optimal independent basis has total column length at most 73. Floor all positive coefficients; the remaining integral count vector is balanced and its length is strictly below 73 unless it is zero. Its fractional coefficients give an optimal LP for that remainder, or improving them would improve the original optimum. Apply finite-region equality and restore the floored groups. The resulting integer partition attains the floor of the original LP. This proves the theorem at all lengths.

**Exact census.** 18,347,183 nonempty balanced vectors: lengths 1–30,139,180; 31–40,530,007; 41–50,1,650,220; 51–60,4,170,903; 61–66,4,670,116; 67–72,7,186,757. The research lane and independent root replay checked all subranges after adding feasible repair rows, with zero remaining misses. This theorem does not cover residue 7 or other support classes.

**Standalone verifier (JavaScript, exact bounded integer arithmetic and BigInt rank elimination):**

```javascript
const R=[1,2,4,6,9,11],rows=[[4,8,16,24,36,44],[12,24,48,16,52,20],[20,40,24,8,12,52],[36,16,32,48,44,4],[44,32,8,40,4,36],[52,48,40,32,20,12],[56,8,56,24,8,16],[20,56,24,8,56,24],[5,56,56,23,31,41],[5,56,16,56,56,41],[56,56,24,8,12,24],[20,56,56,8,12,24],[31,56,26,56,56,5],[9,56,56,56,16,29],[5,10,56,23,31,56],[56,56,8,56,56,8],[31,56,26,56,41,5],[41,26,10,36,5,31],[56,8,16,24,56,16],[32,8,16,56,8,16],[5,56,16,24,35,41],[5,10,17,23,56,41],[5,10,56,23,31,41],[20,56,24,8,12,24],[16,56,8,40,56,8],[16,56,56,38,29,9],[9,18,56,19,16,29],[9,56,31,56,16,29],[5,10,20,23,31,56],[32,8,16,24,8,16],[16,31,9,38,56,9],[5,10,16,24,35,41],[56,40,24,8,12,24],[14,27,56,26,14,15],[16,56,11,38,29,9],[9,18,31,19,16,29],[20,40,56,8,56,24],[20,40,24,8,56,24],[19,38,24,9,56,24],[16,31,9,38,31,9],[20,40,56,8,12,24],[20,40,24,8,12,24],[18,36,56,10,13,23],[14,27,28,26,14,15],[18,36,23,10,56,23],[19,38,24,9,13,24],[15,30,22,13,56,22],[18,36,25,10,13,23],[14,28,56,14,14,21],[6,12,17,22,33,38],[15,30,22,13,19,22],[13,26,17,22,56,17],[14,28,28,14,14,21],[23,16,56,22,11,17],[11,56,56,17,15,23],[11,22,56,17,15,23],[14,28,21,14,56,21],[13,26,17,22,26,17],[23,16,22,22,11,17],[12,56,56,16,15,20],[11,56,30,17,15,23],[13,25,56,20,15,18],[11,22,30,17,15,23],[12,24,56,16,15,20],[12,56,29,16,15,20],[13,25,28,20,15,18],[14,28,21,14,21,21],[27,12,17,22,56,17],[12,24,29,16,15,20],[29,9,56,24,9,56],[7,14,56,21,21,56],[5,9,18,24,33,42],[13,26,21,15,56,21],[29,9,18,24,9,56],[29,9,56,24,9,18],[7,14,28,21,21,56],[7,14,56,21,21,35],[13,26,21,15,22,21],[14,14,56,21,14,56],[5,10,20,23,31,41],[29,9,18,24,9,18],[8,16,56,20,16,56],[7,14,28,21,21,35],[10,20,19,18,56,26],[12,24,20,16,24,20],[14,14,28,21,14,56],[14,14,28,21,14,28],[8,16,32,20,16,56],[8,16,56,20,16,32],[16,31,56,56,29,9],[15,56,56,56,17,13],[16,31,56,38,29,9],[16,31,11,56,29,9],[8,16,32,20,16,32],[15,56,56,30,17,13],[15,56,24,56,17,13],[15,28,56,56,17,13],[16,31,11,38,29,9],[15,56,24,30,17,13],[15,28,56,30,17,13],[15,28,24,56,17,13],[14,56,56,56,14,14],[15,28,24,30,17,13],[14,56,56,28,14,14],[14,56,28,56,14,14],[14,28,56,56,14,14],[14,56,28,28,14,14],[14,28,56,28,14,14],[14,28,28,56,14,14],[14,28,28,28,14,14],[56,56,14,56,35,7],[56,56,8,56,32,8],[56,20,26,56,41,5],[56,28,14,56,35,7],[56,32,8,56,32,8],[21,56,14,56,35,7],[16,56,8,56,32,8],[31,20,26,56,56,5],[21,28,14,56,56,7],[16,32,8,56,56,8],[31,20,26,46,41,5],[21,28,14,42,35,7],[16,32,8,40,32,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==91||rows.length!==123||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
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
if(n!==18347183)throw Error("wrong core census "+n);
console.log({primitive:P.length,rows:rows.length,verified:n});



```
