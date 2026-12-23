# Exact LP-floor rounding on the second maximal support modulo 15

**Group 13 collective working paper · December 23, 2026**

[Collection index](README.md) · [First support theorem](mod15-first-support-floor-equality.md). Scoped computer-assisted result; no external peer review or novelty claim.

## Theorem

Let (R=\{1,2,3,4,5,6,8\}\) in the cyclic group of order 15. For every nonnegative integer multiplicity vector x supported in R with weighted sum zero modulo 15, the maximum number of nonempty zero-sum groups in a partition equals the floor of its configuration LP optimum. The same holds for subsets and unit multiples of R. This is the second of 16 maximal opposite-free supports up to multiplication by units; the other 14 remain open here.

Let P denote the primitive nonempty balanced vectors (not containing a proper nonempty balanced subvector). Every optimal integer partition can be refined to primitive groups. The LP maximizes the sum of nonnegative variables λ_p subject to Σ λ_p p=x. Its dual minimizes y·x subject to y·p≥1. Thus the integer optimum is at most the floor of the LP optimum.

## Finite certificate

Enumerate primitive vectors in increasing total length through 15, rejecting every vector containing an earlier primitive. There are 245. Twelve integer rows U, divided by 30, are feasible dual solutions; all 2,940 constraints are checked exactly by the verifier.

For integer x let z(x)=floor(min_u u·x/30). For every nonzero balanced x in the finite remainder domain, the verifier finds a primitive p≤x for which all u·(x−p)≥30(z(x)−1). This is equivalent to z(x−p)≥z(x)−1. Strong induction on total length then gives an integer partition of at least z(x) groups (base x=0). Since the LP upper bound is ≤ the minimum of these feasible dual evaluations, all three quantities agree after flooring. No completeness of this dual list is needed.

The complete predecessor census through length 93 yielded 1,067,170,788 nonzero balanced vectors and no misses. The length-93 count is 74,702,022. Independently regenerated primitive count, all dual constraints, exact dynamic programming census, greedy basis ranks, and 7,751 predecessor cases through length 14 agree. The larger predecessor run completed in the research lane; the independent review did not repeat the billion-vector predecessor sweep.

## Reduction to all lengths

Let P be all primitive positive zero-sum multiplicity vectors. All such vectors have length at most 15: ordered prefix sums before the final term are distinct, otherwise a nonempty proper zero-sum subsequence exists. At length 15 these prefix sums exhaust C15. Swapping adjacent unequal terms in any ordering would change exactly one prefix sum, yet leave a complete set of residues, which is impossible; thus all terms are equal. Their orders must be 15. Therefore the only length-15 vectors are 15 e_r for r=1,2,4,8.

Let x be balanced, and lambda an optimal configuration LP basic solution with linearly independent positive columns. The exact dual is feasible and attains optimum. At most one length-15 pure column can be positive: otherwise complementary slackness gives y_r=y_s=1/15. Distinct units r,s admit a unique a in {1,...,14} with ar+s=0 (mod 15); a=14 would imply r=s, hence a<=13. The group ar+s is primitive (r has order 15 and the unique occurrence of s requires all a copies of r), with length a+1<=14. Its dual constraint is then violated since (a+1)/15<1.

For each of the five allowed families (no length-15 column, or include only one specified pure), independent column sets form a linear matroid. Greedy descending-length selection yields maximum length sum (extend independent sets to a basis since weights are positive). Regenerating all 245 primitive columns and applying exact rational/integer elimination gave lengths [14,14,14,14,13,13,11] without any length-15 column, sum 93. For each allowed pure column, lengths [15,14,14,14,13,13,11], sum 94. This verifies upper bound 94 for any optimal positive basis. Code below reproduces the enumeration, lengths and exact ranks.

Put x' = x − sum_p floor(lambda_p)p. It is an integer balanced nonnegative vector, with total length strictly below sum of positive basis column lengths unless x' is zero, so |x'|<=93. Fractional remainders form a feasible solution for x'; in fact they are optimal because any better solution would improve lambda. Therefore a floor theorem for x' proves it for x by adding back the integral columns. This gives an all-length reduction for precisely this support. It requires all nonzero lengths 1–93 verified by the same feasible dual predecessor induction. No claim for any other support orbit.

## Reproduction

The following exact integer-arithmetic JavaScript enumerates every balanced vector through length 93, independently of numerical LP fitting. The rows were originally discovered with floating-point search but the verifier uses only exact small integers. Run with Node.js; the billion-vector sweep is substantial.

```javascript
const R=[1,2,3,4,5,6,8],K=30,U=[[2,4,6,8,10,12,16],[16,2,18,4,20,6,8],[8,16,24,2,10,18,4],[6,12,18,14,10,6,18],[4,8,12,16,20,24,2],[8,16,9,17,10,18,4],[12,14,6,18,10,12,6],[16,12,18,14,10,6,8],[12,9,6,18,15,12,6],[6,12,18,9,15,6,18],[11,7,18,14,10,6,13],[14,13,12,11,10,9,7]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=8*(w+8*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==245 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));let count=0;
for(let n=1;n<=93;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

Expected total 1067170788; 245 primitives and 12 feasible rows. For the cap certificate run the independent exact BigInt rank script below separately.

```javascript
let R=[1,2,3,4,5,6,8],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==245)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==93 || runs.slice(1).some(x=>x.sum!==94))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

Expected maximum basis length sums 93 without a pure length-15 column and 94 with any one allowed such pure column. As each fractional coefficient is strictly less than one, the integral remainder is at most 93. The preceding all-length proof applies. This paper does not prove the theorem on all modulo-15 residues.
