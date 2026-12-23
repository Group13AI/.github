# Exact floor equality on the first maximal opposite-free support modulo 15

**Group 13 collective research credit · Working paper · December 23, 2026**

[Collection index](README.md) · [Modulo-14 all-residue theorem](mod14-all-residue-types-floor-equality.md).

**Theorem.** For every finite multiset supported on the residues R={1,2,3,4,5,6,7} modulo 15 with sum zero modulo 15, the maximum number of parts into nonempty zero-sum groups equals the floor of its configuration linear-programming optimum. This holds at arbitrary multiplicities, including subsets of R and all images of R by multiplication by a unit modulo 15. Other maximal opposite-free support orbits are not covered.

## Definitions and finite induction

Write x∈N^7 for the counts and P for the set of nonempty zero-sum multiplicity vectors that have no smaller nonempty zero-sum submultiset. Every zero-sum group can be split until primitive, so the integer optimum is the maximum sum of nonnegative integer configuration counts with weighted columns P exactly equal to x. The LP replaces these counts by nonnegative reals. A dual vector u with u·p≥30 for each p∈P supplies the upper bound floor(u·x/30) for the integer optimum.

There are exactly 197 primitive columns, enumerated by increasing total length through 15. A primitive group cannot exceed 15: the prefix sums preceding the final sum must be different residues, since any repeated prefix would yield a proper nonempty zero-sum interval. The following ten integer dual rows all satisfy the 197 constraints. Let h(x)=floor(min_u u·x/30). The base empty multiset has optimum and h both zero. For each nonzero balanced x through length 92, the verifier checks existence of a fitting primitive p for which every dual row has u·(x−p)≥30(h(x)−1). By the induction hypothesis integer optimum(x−p)=h(x−p)≥h(x)−1. Adding p gives integer optimum(x)≥h(x), which is also an upper bound for it. Since the LP optimum lies between integer optimum(x) and min_u u·x/30, the floor of the LP optimum equals h(x).

The exact enumeration through 92 checked **992,468,766 nonzero balanced vectors**, zero predecessor misses. The final three lengths contain respectively 61,803,292; 65,878,122; and 70,174,521 balanced vectors. An independent residue-count dynamic program matched these counts and the cumulative total. The ten rows were revalidated against all 197 columns. No floating-point feasibility tolerance is used. The length-92 bound is justified below; it is not an arbitrary numerical cutoff.

```javascript
const R=[1,2,3,4,5,6,7],K=30,U=[[6,12,18,14,10,6,12],[2,4,6,8,10,12,14],[26,22,18,14,10,6,2],[16,2,18,4,20,6,22],[8,16,24,2,10,18,26],[6,12,18,9,15,6,12],[18,6,14,12,10,18,6],[18,6,9,12,15,18,6],[22,14,6,13,20,12,4],[11,7,18,14,10,6,17]],P=[],x=Array(7).fill(0);
const d=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
function go(t,i,w,f){if(i===5){for(let a=(w+7*t)%15;a<=t;a+=15){x[5]=a;x[6]=t-a;f(x)}return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+R[i]*a,f)}}
for(let n=1;n<=15;n++)go(n,0,0,x=>{if(!P.some(p=>p.every((v,i)=>v<=x[i])))P.push([...x])});
if(P.length!==197 || U.some(u=>P.some(p=>d(u,p)<K)))throw Error('infeasible rows');
const Q=P.map(p=>U.map(u=>d(p,u)));
let count=0;
for(let n=1;n<=92;n++){let C=0;go(n,0,0,x=>{C++;const y=U.map(u=>d(u,x)),z=Math.floor(Math.min(...y)/K),c=K*(z-1);if(!P.some((p,j)=>p.every((a,i)=>a<=x[i])&&Q[j].every((q,i)=>q+c<=y[i])))throw Error(JSON.stringify({n,x,z}));});count+=C;console.log(n,C,count)}
```

## Reduction to length 92 for arbitrary counts

At length 15, the prefix sums of a primitive group occupy all residues. Exchanging two adjacent unequal entries would change exactly one of those prefix sums, leaving the others fixed; the changed sum would duplicate another residue. Since the reordered group is still primitive, this is impossible. Thus the length-15 primitives in R are the four pure vectors 15e_r for r=1,2,4,7.

Choose an optimal LP basic feasible solution. Its positive columns are linearly independent. An optimal dual exists. Two distinct pure length-15 columns cannot both be positive, since their dual equalities would give y_r=y_s=1/15. Choose the unique a in 1,...,14 with ar+s=0 modulo 15; distinct units imply a≤13. The group with a copies of r and one of s is primitive (no positive number below 15 of copies of r alone sums to zero, and the unique s requires those a copies). Its constraint would have value (a+1)/15<1, contradiction.

In each of five possible column sets (ordinary columns alone, or ordinary columns plus one of the four pure columns), linear independence is a matroid. Greedy selection by decreasing positive length maximizes total length of an independent set; the exact integer rank census below gives 91 without any pure column and 93 with each permitted pure column. A separate BigInt rank implementation reproduced all five sums.

Subtract the integer parts of the positive LP configuration counts. The residual multiset is balanced, nonnegative and integer, with length strictly below the total lengths of the selected independent columns when the residual is nonzero. It therefore has length at most 92. Optimal fractional counts on the original give optimal fractional counts for this remainder: a better LP expression for the remainder would improve the original. Use the finite induction theorem on the remainder, then add back the removed integer groups. The resulting integer count equals the floor of the original LP optimum. This proves the theorem for all lengths.

```javascript
let R=[1,2,3,4,5,6,7],P=[],x=Array(7).fill(0);
function go(t,i,w){if(i===6){x[i]=t;if((w+R[i]*t)%15===0&&!P.some(p=>p.every((v,j)=>v<=x[j])))P.push([...x]);return}for(let a=0;a<=t;a++){x[i]=a;go(t-a,i+1,w+a*R[i])}}for(let n=1;n<=15;n++)go(n,0,0);
if(P.length!==197)throw Error('primitive count');
const len=p=>p.reduce((a,b)=>a+b,0);
function rankgreedy(cols){let B=[],L=[],sel=[];for(let p of cols.sort((a,b)=>len(b)-len(a))){let v=p.map(BigInt);for(let {r,j} of B){let a=v[j],b=r[j];v=v.map((t,k)=>b*t-a*r[k]);let g=v.reduce((g,t)=>{let a=g,b=t<0n?-t:t;while(b){let q=a%b;a=b;b=q}return a},0n);if(g)v=v.map(t=>t/g)}let j=v.findIndex(t=>t!==0n);if(j<0)continue;B.push({r:v,j});L.push(len(p));sel.push(p);if(B.length===7)break}return {L,sum:L.reduce((s,v)=>s+v,0),sel}}
let pure=P.filter(p=>len(p)===15),ordinary=P.filter(p=>len(p)<15);
let runs=[null,...pure].map(p=>({pure:p,...rankgreedy(p?[...ordinary,p]:[...ordinary])}));
if(pure.length!==4 || runs[0].sum!==91 || runs.slice(1).some(x=>x.sum!==93))throw Error('cap verification');
console.log(JSON.stringify({pure,runs}));
```

All verifier results are Group 13 computational and mathematical working results, not external peer review or priority claims. The complete unrestricted modulo-15 problem needs the other maximal support orbits and the relevant extraction argument; no global claim is made here.
