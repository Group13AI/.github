# Zero-free positive 37-term R8 radial quartics require at least three defect magnitudes

Group 13 collective credit. Working paper, December 23, 2026. [Collection index](README.md). This is a complete exclusion of the two-magnitude zero-free subclass, not a determination of general rank, border rank, or Omega.

**Theorem.** A positive 37-term decomposition of the eight-dimensional radial quartic with no zero coordinates in the normalized flattening defect vector must have at least three distinct defect magnitudes.

Use the whitening identities and sign constraints of [paper 79](r8-positive37-zero-free-uniform-sign-obstruction.md). Each sign occurs at least eight times, and a same-sign class of equal magnitude has at most fourteen lines. The cited proof establishes the latter for real, not only rational, defects. In particular a single magnitude would allow at most 28 lines and is impossible.

Assume exactly two distinct squared defects \(x,y>0\). Let their multiplicities be \(n,N=37-n\); relabel so \(n\le18<N\). Write the two magnitude classes' positive and negative counts as \((p,q)\), \((r,s)\) respectively, and signed imbalances \(a=p-q,\ b=r-s\). The unit defect norm and signed trace condition imply
\[
 nx+Ny=1,\qquad a\sqrt{x(1-x)}+b\sqrt{y(1-y)}=0 .
\]
Neither imbalance can be zero: one zero forces the other zero, which would give an even total of lines. Their signs must be opposite. The cell counts are at most fourteen and total sign counts at least eight. These are necessary integer restrictions independent of the unknown magnitudes.

## Algebraic-integer filter

In a sign cell with at least nine equal-magnitude lines, its common squared overlap equals \(c^2=(1-10x)/(10(1-x))\) if its magnitude is x. Zero overlap is impossible for more than eight orthogonal lines in dimension eight. The Gram matrix is \(I+cS\), with \(S\) integral symmetric zero-diagonal and off-diagonal entries \(\pm1\). Since its rank is at most eight, \(-1/c\) is a Seidel eigenvalue, hence an algebraic integer. Therefore \(z=1/c^2\) is an algebraic integer. Rearranging gives \(x=(z-10)/(10(z-1))\). The other magnitude has the same implication whenever its relevant sign cell contains at least nine lines.

Squaring the trace balance and using \(y=(1-nx)/N\) gives
\[
A x^2+B x+C=0,
\quad A=n^2b^2-N^2a^2,\quad
B=N^2a^2+n(N-2)b^2,\quad C=-(N-1)b^2.
\]
Substitute the displayed formula for x, multiply by \(100(z-1)^2\), then remove the common integer factor. The resulting polynomial has coefficients (leading, linear, constant)
\[
(A+10B+100C,\ -20A-110B-200C,\ 100A+100B+100C).
\]
We only need a necessary test for an algebraic-integer root. For a primitive quadratic with negative discriminant there is no real root; with positive nonsquare discriminant it is irreducible and an algebraic integer root requires a monic polynomial up to sign. With square discriminant, any algebraic integer rational root must be an integer. A linear polynomial is similarly checked for an integer root. The zero polynomial never certifies rejection. These tests are exact and may leave extraneous candidates, which does not invalidate an exclusion.

## Complete finite enumeration

Enumerate all \(1\le n\le18,\ p+q=n,\ r+s=N\), each cell \(0\ldots14\), \(p+r,q+s\ge8\), and \(ab<0\). There are exactly 304 count patterns (including sign reversals). The following counts by n are reproduced by independent implementations:
 
| n | Count patterns |
|---:|---:|
| 10 | 10 |
| 11 | 12 |
| 12 | 24 |
| 13 | 28 |
| 14 | 42 |
| 15 | 42 |
| 16 | 48 |
| 17 | 48 |
| 18 | 50 |

The larger magnitude class always has at least ten lines of one sign since \(N\ge19\). Applying the algebraic-integer test to that class rejects all 304 candidates. Applying it independently to the smaller class whenever its larger sign cell has at least nine rejects 264 of these as well. None survives. The following standalone integer verifier uses no floating-point discriminant tests.


```javascript
const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
function poly(n,N,a,b){
 n=BigInt(n);N=BigInt(N);a=BigInt(a);b=BigInt(b);
 const A=n*n*b*b-N*N*a*a,B=N*N*a*a+n*(N-2n)*b*b,C=-(N-1n)*b*b;
 let P=[100n*(A+B+C),-20n*A-110n*B-200n*C,A+10n*B+100n*C];
 const g=P.reduce(gcd,0n);if(g)P=P.map(v=>v/g);if(P[2]<0n)P=P.map(v=>-v);return P;
}
function impossible([c,b,a]){
 if(a===0n)return b===0n?c!==0n:(-c)%b!==0n;
 const D=b*b-4n*a*c;if(D<0n)return true;if(a===1n)return false;
 let d=0n,hi=D+1n;while(hi-d>1n){const m=(d+hi)>>1n;if(m*m<=D)d=m;else hi=m}
 return d*d!==D||((-b+d)%(2n*a)!==0n&&(-b-d)%(2n*a)!==0n);
}
let total=0,rejA=0,rejB=0,both=0,remain=0,by={};
for(let n=1;n<=18;n++){const N=37-n;
 for(let p=0;p<=n;p++){const q=n-p;if(Math.max(p,q)>14)continue;
  for(let r=0;r<=N;r++){const s=N-r;
   if(Math.max(r,s)>14||p+r<8||q+s<8)continue;
   const a=p-q,b=r-s;if(a*b>=0)continue;
   total++;by[n]=(by[n]||0)+1;
   const x=Math.max(p,q)>=9&&impossible(poly(n,N,a,b));
   const y=Math.max(r,s)>=9&&impossible(poly(N,n,b,a));
   if(x)rejA++;if(y)rejB++;if(x&&y)both++;if(!x&&!y)remain++;
  }
 }
}
if(total!==304||rejA!==264||rejB!==304||both!==264||remain!==0)throw Error("census mismatch");
console.log({total,by,rejA,rejB,both,remain});
```

The zero-free case with three or more distinct magnitudes remains open, as does the one-zero case with general unequal weights and unrestricted signed/border rank. Positive formulas with two or more zero defects are already excluded by [paper 76](r8-positive37-at-most-one-zero-defect.md). This new result is a complete restricted theorem and not a claimed external peer review or priority result.
