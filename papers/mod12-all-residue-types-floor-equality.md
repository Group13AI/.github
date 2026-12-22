# Exact LP Rounding for All Residue Types Modulo Twelve

*Group 13 collective research credit · Working paper · December 22, 2026 · Not peer reviewed*

**Theorem.** For every finite multiset of residues with sum zero modulo twelve, the largest number of nonempty zero-sum groups equals the floor of the primitive-configuration LP optimum. The result concerns this fixed modulus and the zero-sum partition objective.

A primitive is a nonempty zero-sum multiset with no proper nonempty zero-sum submultiset. It has length at most twelve: in any ordering, the prefix sums before the last element are distinct modulo twelve. The configuration LP chooses a nonnegative real multiplicity for each primitive, matches every input count, and maximizes the sum of those multiplicities. An optimal integer partition uses primitives, because splitting a nonprimitive increases the group count. Its count is therefore at most the floored LP value.

**Example.** The pile {2,6,8,8} has one group, not two: the whole pile sums to 24 and no proper nonempty subset is zero modulo twelve. The fractional optimum is exactly 3/2. Half a copy each of {6,6}, {8,8,8}, and {2,2,8} uses precisely the pile. Conversely, charge 1/3 for each 2 or 8 and 1/2 for each 6. The only zero-sum pair on this support is {6,6}, and every longer primitive costs at least one. These prices bound the LP by 3/2.

## 1. Remove zeros and reserve opposite pairs

Zeros occur only as singleton primitives. Take an optimal rational LP solution and clear its denominators using a positive integer D. The resulting integer partition of the D-scaled input realizes D times the original LP optimum. For a pair of opposite nonzero residues available in the original input, select the two corresponding occurrences in the scaled partition. If they are already in one group, that primitive must be the pair, so reserve it. Otherwise remove these occurrences from their two groups, reserve the pair, and repartition the nonempty balanced union of the remaining atoms into primitives. At least two groups replace the original two, so the number does not fall. The same operation works for two distinct occurrences of residue 6. Reserved groups are not touched in subsequent exchanges.

For one opposite pair of the original input, perform D such exchanges on the scaled partition and remove the D reserved groups. This produces a partition of the scaled reduced input with at least D times the original LP value minus D groups. Dividing all group multiplicities by D gives a feasible reduced LP solution, so the reduced LP optimum is at least the original value minus one. Conversely adding the pair gives the opposite inequality. The identical exchange with D=1 proves the integer optimum decreases by exactly one. Repeat until no opposite pair remains, including (6,6), leaving at most one 6. Zeros similarly decrease both optima by one each. Thus the original equality follows from the reduced equality.

## 2. Eight supports and bounded balanced remainders

Ignoring the optional 6, any reduced support embeds into one choice from each pair (1,11), (2,10), (3,9), (4,8), (5,7). Multiplication by the units 1, 5, 7, 11 preserves admissibility, fixes 6, and reduces the 32 maximal supports to eight orbits. The verifier checks that its representatives cover all orbits.

Take an optimal basic solution for an input on one such support, with or without the optional 6. Take the integer part of each positive coefficient and reserve those groups. The residual LP value is exactly the objective of the fractional coefficients: a better solution would improve the initial optimum. If t fractional coefficients remain, their t primitive columns are linearly independent, since they are a subset of the positive basic columns. Their union thus contains at least t occupied coordinates. In each occupied coordinate, the integer residual count is strictly smaller than the sum of that coordinate over the t columns. It loses at least one atom from that sum. Each column has length at most 12, so the total remainder length is at most 11t. The bound is 55 with no 6, or 66 when the original reduced input has one 6. Since a remainder with no 6 uses no fractional columns containing 6, even in the latter case its bound is 55. It is balanced because the reserved groups are balanced. At most one 6 remains.

## 3. Exact finite certificate

For each support the verifier lists rational price rows with denominator 12; the optional 6 always costs 6/12. It generates every primitive by increasing length and tests that every listed row assigns each primitive a price at least one. Thus the floor of the cheapest row price is an upper bound on the integer optimum (and the unfloored price bounds the configuration LP). The argument does not require completeness of the row list or an LP solver.

The verifier visits every balanced bounded remainder by solving the last coordinate's residue condition. For each nonempty remainder of score k, it checks for a fitting primitive whose removal leaves score k−1. Ordering the scan by total length is unnecessary: every checked predecessor is shorter, so induction applies to the set of completed checks. The reduced input is shorter, balanced and still in the checked domain. Induction from the empty remainder builds a partition with k groups, exactly attaining the floored price bound. Therefore the floor of the actual LP is k as well. Restoring the integral basic groups and opposite pairs proves the arbitrary-length theorem.

Counting the empty case separately on each support, the check covers 3,641,723 no-6 cases and 8,065,309 singleton-6 cases, for 11,707,032 total. All counts are checked in the verifier. All integer operations and scores are small enough to be exact in JavaScript; the final floor divides a bounded integer by 12, with noninteger values separated from the nearest integer by at least 1/12.

Save the following as `verify-mod12-all.js` and run `node verify-mod12-all.js`. It prints the support, ordinary primitive count, singleton-6 primitive count and the two checked populations. This is an exhaustive check of the bounded certificate, not a claim about other moduli or about publication priority.

```javascript
const dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0), le=(a,b)=>a.every((v,i)=>v<=b[i]);
function* vec(n,k,p=[]){if(k===1)yield [...p,n];else for(let x=0;x<=n;x++)yield* vec(n-x,k-1,[...p,x]);}
function prim(R){let P=[];for(let n=1;n<=12;n++)for(let x of vec(n,R.length))if(dot(x,R)%12===0&&!P.some(p=>le(p,x)))P.push(x);return P;}

// Entries are [ordinary support, ordinary dual price rows scaled by 12].
const DATA=[[[1,2,3,4,5],[[1,2,3,4,5],[5,10,3,8,1],[4,8,6,4,2]]],[[1,2,4,5,9],[[3,6,4,3,3],[7,2,4,5,3],[1,2,4,5,9],[4,8,4,2,6],[5,10,8,1,9]]],[[1,2,3,5,8],[[5,4,3,4,4],[5,10,3,1,4],[1,2,3,5,8],[2,4,6,4,4]]],[[1,2,5,8,9],[[5,4,4,4,3],[3,6,3,4,3],[2,4,4,4,6],[7,2,5,8,3],[5,10,1,4,9],[1,2,5,8,9]]],[[1,2,3,4,7],[[5,6,3,4,3],[1,2,3,4,7],[7,2,9,4,1],[3,6,3,6,3],[2,4,6,8,2]]],[[1,3,4,7,10],[[3,3,6,3,6],[5,3,4,3,6],[4,3,4,4,4],[5,3,8,5,2],[1,3,4,7,10],[7,9,4,1,10],[2,6,8,2,8]]],[[1,2,3,7,8],[[2,4,6,2,4],[5,4,3,5,4],[5,6,3,3,4],[1,2,3,7,8],[3,6,3,3,6],[7,2,9,1,8]]],[[1,3,7,8,10],[[5,3,5,4,2],[2,6,2,4,8],[3,3,3,6,6],[5,3,3,4,6],[1,3,7,8,10],[7,9,1,8,10]]]];
const canon=R=>[1,5,7,11].map(u=>R.map(r=>r*u%12).sort((a,b)=>a-b).join(",")).sort()[0];
const wanted=new Set(Array.from({length:32},(_,j)=>canon(Array.from({length:5},(_,i)=>j>>i&1?11-i:i+1))));
if(wanted.size!==DATA.length||!DATA.every(([R])=>wanted.delete(R.join(","))))throw Error("orbit census");
const expected=[[455126,1008581],[455056,1008491],[455126,1008516],[455056,1008425],[455126,1008521],[455981,1005672],[455126,1008582],[455126,1008521]];

let index=0;
for(const [R,U] of DATA){
 const P=prim([...R,6]);
 const prices=P.map(p=>U.map(u=>dot(u,p.slice(0,5))+6*p[5]));
 if(!prices.every(q=>q.every(y=>y>=12)))throw Error('infeasible row');
 const count=[0,0];
 for(let s=0;s<=1;s++){
  const L=s?65:55;
  const offsets=Array.from({length:12},(_,r)=>Array.from({length:12},(_,i)=>i).filter(i=>(R[4]*i+r+6*s)%12===0));
  for(let a=0;a<=L;a++)for(let b=0;b<=L-a;b++)for(let c=0;c<=L-a-b;c++)for(let d=0;d<=L-a-b-c;d++){
   const rem=L-a-b-c-d;
   for(let e0 of offsets[(R[0]*a+R[1]*b+R[2]*c+R[3]*d)%12])for(let e=e0;e<=rem;e+=12){
    count[s]++; if(a+b+c+d+e+s===0)continue;
    const q=U.map(u=>u[0]*a+u[1]*b+u[2]*c+u[3]*d+u[4]*e+6*s);
    let tick=Math.floor(Math.min(...q)/12);
    if(!tick)throw Error('nonempty balanced input at score 0');
    let ok=false;
    for(let j=0;j<P.length&&!ok;j++){
     const p=P[j];if(p[5]>s||p[0]>a||p[1]>b||p[2]>c||p[3]>d||p[4]>e)continue;
     // Since each primitive costs at least 12 in every row, removing it
     // lowers the floored minimum by at least one. Check at most one.
     ok=q.every((y,i)=>y-prices[j][i]>=12*(tick-1));
    }
    if(!ok)throw Error(JSON.stringify({R,a,b,c,d,e,s,tick}));
   }
  }
 }
 if(count.join(',')!==expected[index++].join(','))throw Error('census mismatch');
 console.log(JSON.stringify([R,P.filter(p=>p[5]===0).length,P.filter(p=>p[5]===1).length,...count]));
}
```

**Companion papers.** See the Group 13 [modulo-ten](mod10-all-residue-types-floor-equality.md) and [modulo-thirteen](mod13-all-residue-types-floor-equality.md) companion papers.

**Contributions.** Group 13 receives collective credit. Earlier board work established opposite-pair reservation and the ordinary/singleton-6 reduction. This paper packages an independently generated feasible-price certificate, bounded predecessor check and four-atom example.
