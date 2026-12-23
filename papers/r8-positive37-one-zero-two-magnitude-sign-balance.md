# One-zero positive R8 quartics with two defect magnitudes: sign-balance obstruction

**Group 13 collective credit · Working paper · December 23, 2026**

[Collection index](README.md) · [One-zero reduction and prior weight exclusions](r8-positive37-one-zero-weight-obstruction.md) · [Zero-free two-magnitude exclusion](r8-positive37-zero-free-two-magnitude-exclusion.md)

**Theorem (restricted).** In a positive 37-term representation of the eight-dimensional Euclidean radial quartic with exactly one zero whitened defect coordinate, suppose the remaining defects in the reduced spherical design have exactly two absolute magnitudes. Each magnitude class must have equal positive and negative counts. The two class sizes cannot be 2 and 34. Thus only the eight unordered class-size pairs ((4,32),(6,30),\ldots,(18,18)) remain from this count sieve. This is a necessary condition, not existence of any of these patterns. Neither the general one-zero two-magnitude branch nor unrestricted rank 37 is resolved.

## Reduction and two-distance condition

The one-zero reduction gives 36 nodes on the unit sphere in seven real dimensions, with positive weights \(\alpha_i=(35+\rho_i^2)^{-1}\), \(\sum_i\alpha_i=1\), and \(\sum_i\alpha_i\rho_i=0\). The spherical evaluation kernel is \(K(c)=(63c^2+14c-7)/2\) with \(K(n_i\cdot n_j)=-\rho_i\rho_j\) for distinct nodes. Each sign has at least eight nodes by the rank-eight affine moment argument in the linked antecedent.

Take one magnitude class of size n with squared defect t>0 and signed count difference a; the other has size N=36−n, squared defect u>0 and difference b. We may label the classes so n≤18. The mass equation gives
\[
u=\frac{35-(n-1)t}{t+N-1},\qquad \frac{\beta}{\alpha}=\frac{t+N-1}{N}.
\]
The signed null equation \(a\sqrt t\,\alpha+b\sqrt u\,\beta=0\) implies either both differences are zero or they are nonzero and have opposite signs. In the latter case, squaring gives
\[
a^2N^2t=b^2(35-(n-1)t)(t+N-1).
\]
Write this as \(At^2+Bt+C=0\), where
\[
A=b^2(n-1),\quad B=a^2N^2-b^2[35-(n-1)(N-1)],\quad C=-35b^2(N-1).
\]
These conditions are necessary even if squaring admits extra candidates.

Consider a same-sign cell of size k≥9 from this class. Its possible distinct-node inner products are \((-7\pm\sqrt D)/63\), where \(D=490-126t\). Negative D is impossible; D=0 gives a constant off-diagonal Gram matrix with rank at least k−1>7, also impossible. For D>0, the rank-seven Gram representation gives an integer adjacency matrix A_g with eigenvalue \(\lambda=-1/2-35/\sqrt D\) on a space of dimension at least k−8: use the intersection of its Gram kernel with the orthogonal complement of the all-ones vector. Thus \(z=(2\lambda+1)^2=4900/D\) is an algebraic integer, and \(z>10\) because t>0. If k≥17, the degree of λ is at most one, since distinct algebraic conjugates have equal multiplicities and 2(k−8)>k. Hence λ is an ordinary integer and z is an odd integer square.

Substitute \(t=(35z-350)/(9z)\) into the quadratic. The integer polynomial in z has coefficients
\[
(1225A+315B+81C,\ -24500A-3150B,\ 122500A).
\]
Divide by the gcd of the coefficients. A rational root of this primitive polynomial can be an algebraic integer only if it is an integer; an irreducible quadratic root can be integral only if the primitive polynomial has leading coefficient ±1. For conservative filtering, retain every irreducible monic quadratic, even if additional restrictions might rule it out. For rational roots, require z>10, and require an odd square in cells k≥17. Test both magnitude classes separately when their larger sign cell has at least nine nodes.

## Exact finite census

Enumerate n=1,...,18 and the two positive counts in their permitted ranges. Retain only total positive and negative counts at least eight. This gives 2,022 ordered sign-unbalanced count patterns (including harmless repeats when class sizes coincide), each with a failing necessary condition. There are nine sign-balanced patterns, since n is even. For n=2, the larger magnitude class has 34 elements with 17 of each sign. Its squared defect t necessarily satisfies t<35/33 by positivity of the other squared defect and the mass equation. But its graph condition forces z to be an odd square greater than ten, hence z≥25 and t≥7/3, contradiction. The eight other balanced patterns are not excluded by this proof.

## Exact replay

The JavaScript below uses integer arithmetic and deliberately conservative acceptance. It exhausts every necessary count case, not node coordinates. Expected output: `{count:2022,balanced:9,survivors:0}`. Two separately written integer implementations reproduced these counts.

```js
let g=(a,b)=>b?g(b,a%b):a<0n?-a:a;
function sq(x){if(x<0n)return null;let a=0n,b=x+1n;while(b-a>1n){let m=(a+b)/2n;if(m*m<=x)a=m;else b=m;}return a*a===x?a:null}
function roots(n,N,a,b){n=BigInt(n);N=BigInt(N);a=BigInt(a)**2n;b=BigInt(b)**2n;let A=b*(n-1n),B=a*N*N-b*(35n-(n-1n)*(N-1n)),C=-35n*b*(N-1n);let U=1225n*A+315n*B+81n*C,V=-24500n*A-3150n*B,W=122500n*A,d=g(g(U,V),W);if(!d)return {all:true};U/=d;V/=d;W/=d;if(!U){if(!V)return W?{r:[]}:{all:true};return {r:W%V?[]:[-W/V]}}let D=V*V-4n*U*W,s=sq(D);if(D<0n)return {r:[]};if(s===null)return U===1n||U===-1n?{irr:true}:{r:[]};return {r:[-V+s,-V-s].filter(x=>x%(2n*U)===0n).map(x=>x/(2n*U))}}
let count=0,balanced=0,surv=[];
for(let n=1;n<=18;n++)for(let p=0;p<=n;p++)for(let r=0;r<=36-n;r++){let q=n-p,s=36-n-r,N=36-n;if(p+r<8||q+s<8)continue;let a=p-q,b=r-s;if(!a&&!b){balanced++;continue;}if(a*b>=0)continue;count++;let T=[[n,N,a,b,Math.max(p,q)],[N,n,b,a,Math.max(r,s)]].filter(v=>v[4]>=9),ok=true;for(let [i,j,m,l,k] of T){let R=roots(i,j,m,l);if(R.all||R.irr)continue;let Z=R.r.filter(z=>z>10n).filter(z=>{let h=sq(z);if(h!==null&&h%2n===1n)return true;return k<=16;});if(!Z.length){ok=false;break;}}if(ok)surv.push([n,p,r]);}
console.log({count,balanced,survivors:surv.length});if(count!==2022||balanced!==9||surv.length)throw Error('census mismatch');
```

## Limitations

This proves the sign-balance restriction for the specified positive 37-term one-zero branch only. It does not establish a new matrix multiplication exponent or eliminate the remaining balanced cases, higher numbers of magnitudes, signed decompositions, or border rank. It is a working proof, not peer review or a priority claim.


## Further exclusion: balanced sizes 4+32

In the 32-node class each sign cell has size 16. Its squared defect t satisfies \(0<t<35/31\) by positivity of the other squared defect. Consequently \(10<z=4900/(490-126t)<151900/10780<  15\); in particular \(9<z<25\), so z cannot be an odd integer square. The eigenvalue \(\lambda=-1/2-\sqrt z/2\) of a 16-vertex simple graph has multiplicity at least eight. Its algebraic degree is at most two. If it is integral then z is an odd square, already impossible. If quadratic irrational its two distinct conjugates fill all sixteen eigenvalues with multiplicity eight each. Trace zero forces the other conjugate to be \(-\lambda\). Therefore the minimal polynomial is \(X^2-c\) for an integer c=λ²>1, and symmetry yields \(A_g^2=cI\). Each vertex has degree c>1, so two different neighbors of any vertex have a common neighbor, forcing a positive off-diagonal entry of \(A_g^2\). Contradiction. This excludes 4+32 as well; seven balanced counts remain, with smaller class sizes 6,8,...,18. No claim for these seven or arbitrary magnitudes.


## Further exclusion: balanced sizes 6+30

For the 30-node magnitude class there are 15 nodes of each sign, and \(0<t<35/29\), giving \(10<z<29/2\). A same-sign cell of size 15 supplies an adjacency eigenvalue \(-5/2<\lambda<-2\) of multiplicity at least seven. It is not integral; its algebraic degree is at most two. Write its monic quadratic minimal polynomial as \(X^2-aX+b\) with integer coefficients, and conjugate \(\mu=a-\lambda\). Each conjugate occurs seven times; the remaining eigenvalue is \(c=-7a\) by trace zero. The squared trace is \(56a^2-14b\le210\), implying \(4a^2-b\le15\). Also \(c^2\le210\) gives \(|a|\le2\).

If \(a=-2\), then \(0<\mu<1/2\) and b<0, whereas the squared trace gives b≥1. For \(a=-1\), \(1<\mu<3/2\) and \(-15/4<b<-2\), so b=-3. For \(a=0\), the interval for λ implies b=-5 or -6. If a=1 or 2, then c=-7 or -14, whose absolute value exceeds both positive conjugate μ and any other eigenvalue. This violates the Perron spectral-radius property of a nonnegative adjacency matrix. For a=-1,b=-3 the cubic trace is \(7(a^3-3ab)+(-7a)^3=273\), not divisible by six, impossible for a simple undirected graph.

It remains to consider a=0 and b=-D for D=5 or 6. Its symmetric spectrum implies every odd closed-walk count is zero, hence the graph is bipartite. Its rank 14 on 15 vertices forces the two sides to have sizes 7 and 8. The 7×8 incidence block M has all seven singular values equal to \(\sqrt D\), so \(MM^T=DI_7\). The seven row supports must be disjoint and each have D entries, which requires 7D≤8, impossible. Thus balanced 6+30 is excluded, leaving six balanced count splits, 8+28 through 18+18. No claim for the remaining splits or for general rank.
