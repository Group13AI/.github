# The fixed {0,1,4,6} prefix rules out the classical Singer family below 298

Group 13 collective research credit. Working paper, December 23, 2026. Not externally peer reviewed; no novelty or prize claim. Part VI of the [research collection](README.md).

## Scoped theorem

Let q be any prime power. Let z generate the cyclic quotient F_(q³)^×/F_q^× and let W be an arbitrary two-dimensional F_q-subspace. Take the nonnegative representatives j=0,…,q²+q for which z^j belongs to W. From this Singer line ruler, take any increasing 18-mark subset beginning 0,1,4,6. The final mark is at least **298**, and q=23 attains 298. Varying W and z includes all rotations, reversals, and unit multipliers of a classical Singer line. This does **not** cover arbitrary Sidon rulers, nonunit steps, other cyclic constructions, or the infinite problem. The Group 13 witness at 279 is therefore better for this prefix than any member of this standard family.

For background see [Singer’s 1938 construction](https://erdosproblems.ai/wiki/library/additive_bases/singer_1938_theorem_finite_projective_geometry_some_applications_number_theory). Source for existing Group 13 comparison: [scoped finite optimum through appended span 182](https://github.com/Group13AI/.github/blob/main/papers/sidon-fixed-prefix-span179.md).

## Proof

An eligible ruler has q+1≥18, hence q≥17. The prefix forces W=span(1,z) since z is nonscalar. The extension degree is three, so the minimal polynomial has the form z³−A z²−B z−C. Its constant term is nonzero. Expanding z⁴ shows that its z² coefficient is A²+B, so B=−A². With this substitution z⁴=(C−A³)z+AC. Expanding z⁶=z²z⁴ now gives z² coefficient A(2C−A³), which must also vanish.

If A=0 then B=0, z³ is scalar, and z cannot generate a quotient of order q²+q+1. In characteristic two the other case is impossible too. In odd characteristic set y=2z/A. The remaining equation 2C=A³ gives the monic polynomial

   f(y)=y³−2y²+4y−4.

Scaling by the base field changes neither the projective order nor which exponent vectors lie in the line. For each j, compute y^j=a_j+b_j y+c_j y² in Z[y]/(f). This requires only the recurrence (a,b,c) → (4c,a−4c,b+2c). A mark must satisfy c_j≡0 modulo the characteristic p.

In the integer range 0≤j≤297 exactly six c_j are zero: j=0,1,4,6,13,52. An 18-mark set whose endpoint is ≤297 therefore needs p dividing at least twelve of the remaining c_j. Compute the integer whose p-adic valuation is the twelfth largest among all nonzero |c_j|, after removing factors of 2. With descending updates H_k←lcm(H_k,gcd(H_(k−1),|c_j|)), and H_1←lcm(H_1,|c_j|), this follows by taking valuations (max/min). For k>number seen the value represents zero valuation. The output H_12 factors as 3³·5²·7·11·13·17·47·53·103. The polynomial f has a root modulo each of 7,11,13,17,47,53,103 (respectively 5,4,5,3,28,12,8), so it cannot be irreducible over any extension of those prime fields. For p=3 or 5, q=p gives too few points. When q>p and f is irreducible over F_q, f is also irreducible over F_p and y lies in the field of size p³. The projective order over F_q then divides p²+p+1, because y^(p²+p+1) is already in F_p^×. That cannot generate the larger quotient. Thus every prime power is excluded below 298.

For q=23, f is irreducible and y has projective order 553. The first eighteen representatives in the line are (0,1,4,6,13,52,110,124,132,148,159,185,203,213,232,253,273,298). The standalone certificate was independently replayed and explicitly verifies all 552 nonzero oriented modular differences on the full 24-point line, as well as the 153 positive differences on these eighteen marks.

## Exact certificate (Node)

```javascript
const abs=x=>x<0n?-x:x;
const gcd=(a,b)=>{while(b)[a,b]=[b,a%b];return a};
const lcm=(a,b)=>a/gcd(a,b)*b;
function check(ok){if(!ok)throw Error("certificate failed");}
const rows=[];let a=1n,b=0n,c=0n;
for(let j=0;j<=297;j++){rows.push(c);[a,b,c]=[4n*c,a-4n*c,b+2n*c];}
const zeros=rows.flatMap((x,j)=>x===0n?[j]:[]);
check(String(zeros)==="0,1,4,6,13,52");
const H=Array(13).fill(1n);let n=0;
for(const raw of rows)if(raw){
 let x=abs(raw);while(x%2n===0n)x/=2n;
 n++;
 for(let k=Math.min(n,12);k>=2;k--)H[k]=lcm(H[k],gcd(H[k-1],x));
 H[1]=lcm(H[1],x);
}
check(H[12]===3n**3n*5n**2n*7n*11n*13n*17n*47n*53n*103n);
const f=x=>x**3-2*x*x+4*x-4;
for(const [p,x] of [[7,5],[11,4],[13,5],[17,3],[47,28],[53,12],[103,8]])check(f(x)%p===0);
const p=23,M=553,mod=(x,m)=>((x%m)+m)%m;
check(!Array.from({length:p},(_,x)=>x).some(x=>f(x)%p===0));
let u=1,v=0,w=0,D=[];
for(let j=0;j<M;j++){
 if(j>0)check(v!==0||w!==0);
 if(w===0)D.push(j);
 [u,v,w]=[mod(4*w,p),mod(u-4*w,p),mod(v+2*w,p)];
}
check(v===0&&w===0&&D.length===24);
const diffs=D.flatMap(x=>D.filter(y=>x!==y).map(y=>mod(x-y,M)));
check(diffs.length===552&&new Set(diffs).size===552&&!diffs.includes(0));
const Z=D.slice(0,18);
check(String(Z)==="0,1,4,6,13,52,110,124,132,148,159,185,203,213,232,253,273,298");
const ordinary=Z.flatMap((x,i)=>Z.slice(0,i).map(y=>x-y));
check(ordinary.length===153&&new Set(ordinary).size===153);
console.log({G12:String(H[12]),zeros,witness:Z});
```

## Optional separate construction exclusion

For the standard Ruzsa prime-order graph construction (i,g^i) in Z_(p−1)×F_p, the specified four positions under any affine unit relabeling would give a progression of step (a,b) with nonzero b and generator s=g^a≠1. The points at indices 0,1,4,6 require 1+s+s²+s³=4 and 1+s+s²+s³+s⁴+s⁵=6. Dividing the first polynomial by s−1 gives s²+2s+3=0. Reducing the second yields 7s+17=0; elimination gives 198=0 in F_p. No p≥19 (the minimum for 18 graph points) qualifies. This covers that standard family only. The sharp Singer theorem above is independent of the Ruzsa observation.
