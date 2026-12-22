# Exact LP-floor rounding on residues {1,3,4,5,8,12} modulo 14

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed or novelty-certified. Part V of the [Group 13 Mathematical Research Collection](README.md).

**Theorem.** Every nonnegative integral count vector on R=(1,3,4,5,8,12) whose weighted sum is zero modulo14 has maximum number of nonempty zero-sum groups equal to the floor of the primitive-configuration LP optimum.

A primitive zero-sum multiset has length at most14 by distinct partial sums before the last return. Let P be all81 primitives, generated in increasing length. A partition can be refined into primitives. The LP maximizes the sum of primitive multiplicities, subject to their nonnegativity and equality in each count coordinate. It is feasible and bounded.

The verifier checks all51 price rows (denominator56) for dual feasibility. With F(x)=floor(min_r r·x/56) on balanced counts, every nonzero balanced vector of length at most67 has a fitting primitive p with F(x−p)≥F(x)−1. Induction on length produces an integer partition achieving at least F(x), and dual feasibility bounds the integer maximum by floor LP≤F(x). This establishes equality in the finite region.

For arbitrary counts choose an optimal basic LP solution with independent positive columns. Only residues1,3,5 have length-14 primitives, all pure. Two cannot be simultaneously positive because complementary slackness would set their dual prices to1/14, contradicting respectively the mixed primitives eleven1s and one3, nine1s and one5, or three3s and one5. The rank of all columns of length≥j bounds the number of independent positive columns of length≥j. Sum these exact threshold ranks: without pure columns it is64; allowing any one of pure1,3,5 separately gives68. Hence an optimal independent basis has total column length at most68. Floor all positive coefficients; the remaining balanced integer vector is zero or has length strictly less than68. Its fractional coefficients are optimal for that remainder, or improving them improves the original solution. Apply finite-region equality and restore floored groups. This proves equality for all lengths.

**Exact census.** 12,159,827 balanced nonempty vectors through67: 1–30 139,180;31–40 530,001;41–50 1,650,226;51–60 4,170,894;61–67 5,669,526. The research lane and root independent replay verified every range and the repaired dual catalogue. Zero unresolved. No singleton7 claim.

**Standalone verifier (JavaScript, exact bounded integer arithmetic and BigInt row elimination):**

```javascript
const R=[1,3,4,5,8,12],rows=[[4,12,16,20,32,48],[12,36,48,4,40,32],[20,4,24,44,48,16],[36,52,32,12,8,40],[44,20,8,52,16,24],[52,44,40,36,24,8],[56,5,56,41,46,16],[56,56,56,5,36,26],[56,24,32,12,8,56],[56,20,8,24,56,24],[24,56,56,8,56,8],[5,12,16,56,32,46],[56,20,8,24,16,56],[16,20,8,56,16,56],[19,5,23,41,56,18],[56,24,56,12,8,40],[56,16,40,8,24,8],[16,56,8,24,16,24],[8,56,56,56,8,56],[5,12,56,20,32,46],[56,20,8,24,16,24],[9,24,29,56,9,38],[24,16,38,56,24,9],[16,20,8,24,16,24],[23,14,36,14,56,10],[23,16,36,10,56,10],[19,5,23,41,46,18],[24,56,56,8,24,8],[24,16,56,8,24,8],[20,5,24,41,46,16],[14,11,17,23,34,28],[20,6,22,38,56,17],[27,18,56,9,20,56],[36,24,56,12,8,56],[18,11,17,23,34,20],[23,16,36,10,24,10],[27,18,38,9,20,16],[14,18,10,23,56,28],[20,15,34,11,56,16],[36,24,32,12,8,40],[17,18,10,23,56,23],[23,15,34,11,56,11],[5,12,16,20,32,46],[8,56,56,40,8,40],[8,24,56,40,8,56],[18,12,16,20,32,20],[8,56,32,40,8,56],[8,24,32,40,8,40],[24,56,40,8,56,8],[24,56,40,8,24,8],[24,16,40,8,24,8]];
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0),len=a=>a.reduce((s,v)=>s+v,0);
let x=Array(6).fill(0),P=[];
function enums(i,left,s,fn){
 if(i===5){x[i]=left;if((s+left*R[5])%14===0)fn();return}
 for(let k=0;k<=left;k++){x[i]=k;enums(i+1,left-k,s+k*R[i],fn)}
}
for(let l=1;l<=14;l++)enums(0,l,0,()=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==81||rows.length!==51||!rows.every(r=>P.every(p=>dot(r,p)>=56)))throw Error("primitive or dual census");
const pure=P.filter(p=>len(p)===14),non=P.filter(p=>len(p)<14);
if(pure.map(p=>p.join(",")).sort().join(";")!==["14,0,0,0,0,0","0,14,0,0,0,0","0,0,0,14,0,0"].sort().join(";"))throw Error("pure census");
for(const w of [[11,1,0,0,0,0],[9,0,0,1,0,0],[0,3,0,1,0,0]])if(!P.some(p=>String(p)===String(w)))throw Error("pure conflict");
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
