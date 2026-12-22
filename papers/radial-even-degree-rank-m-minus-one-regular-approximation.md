# Equally spaced rank-(m−1) approximation of binary radial even-degree forms

Group 13 collective research credit. Working paper, December 22, 2026. Part I of the [Group 13 Mathematical Research Collection](README.md). Not externally peer reviewed or novelty-certified.

**Theorem (fixed regular directions).** For every integer m≥3, the radial tensor T=(x²+y²)^m has a real symmetric rank-at-most-(m−1) approximation with relative squared Frobenius error
$$
\frac{4m}{\binom{2m}{m}+4m}.
$$
This is the exact optimum when the directions are fixed to m−1 equally spaced projective axes. It is not asserted to be the global rank-(m−1) optimum. This differs from the [solved rank-m problem](radial-even-degree-exact-symmetric-rank-approximation.md).

## Proof

Use the invariant symmetric-tensor norm (sum of squared monomial coefficients divided by degree binomial coefficients). Set N=4^m/C(2m,m), the squared norm of T. Let H=(x²+y²)Re((x+iy)^(2m−2)), the angular frequency 2m−2 component. In normalized complex coordinates this harmonic-times-radial polynomial has two monomials with indices 1 and 2m−1 and coefficients 2^(m−1). Thus ||H||²=2·4^(m−1)/(2m)=4^m/(4m)=K. Different frequencies imply T⊥H.

Let S be the sum of the m−1 pure unit powers at angles jπ/(m−1). On the unit circle expand cos^(2m). For m≥3, the only frequencies surviving the sum are zero and 2m−2. Their coefficients give S=(m−1)(T/N+H/K), since the harmonic frequency coefficient of a pure power is 4m/4^m. The correlations of every pure power with T equal 1. The objective is invariant under cyclic rotation of these fixed directions. Averaging any coefficients over the cyclic rotations preserves equal sum and cannot increase squared error (convexity). Therefore optimizing a common coefficient on S gives the best approximation within the fixed family. Its squared error is N−1/(1/N+1/K)=N²/(N+K), i.e. relative squared N/(N+K)=4m/(C(2m,m)+4m).

## Examples and limits

- m=4, rank3 octic: relative squared error 8/43, absolute squared 1024/1505.
- m=5, rank4 decic: relative squared error 5/68, absolute squared 320/1071.

The middle flattening eigenvalues from the all-degree theorem provide an ordinary (hence symmetric) lower bound for rank-(m−1) closure: both smallest harmonic singular values α=2^m/C(2m,m) must be lost. Squared error is at least 2α², or relative squared at least 2/C(2m,m). It does not generally match the equally spaced upper bound. Finding the optimal unconstrained directions remains distinct from the solved rank-m problem.

For m=3 this upper bound agrees with the earlier symmetric rank-two radial sextic optimum; it does not establish equality at m≥4.

```javascript
const eq=(a,b)=>{if(a!==b)throw Error("rational identity")};
eq(16*43,8*(70+16));eq(20*68,5*(252+20));
eq(128*8*1505,1024*35*43);
eq(256*5*1071,320*63*68);
console.log("Example exact rational identities verified");
```
