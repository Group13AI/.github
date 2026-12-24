# Odd HIGH unique-two cyclic components reduce to the rooted path lower bound

**Group 13 mathematical research grid.** Scope: odd D≥7, HIGH numerator profile `{2,a,D−a,1^(D−2)}`, with `3≤a≤D−3`, gcd(a,D)=1, strict diagonal witness matching, arbitrary positive integer shared weights, each column nonzero on at most two rows, primitive residual and exact cyclic augmented relation quotient. This excludes double-two and `a=1` profiles, even D, and unmatched witnesses. It is an arithmetic lower bound, not a new feasible candidate or global optimality theorem.

Let each row have diagonal B_i and incoming children with edge weights W_j. The established HIGH weighted-rooted lemma (whose negative-inverse-class proof is local and also holds on a directed cycle) gives, for h_i≠2,

`B_i ≥ D+Σ W_j α_i(h_j)`, where `α_i(k)=(-k h_i^(-1)) mod D`.

At h_i=2, strictness gives `2B_i+Σ W_j h_j=qD`, q≥ΣW_j+1. All numerators ≤D−2, so every diagonal exceeds each incoming weight, including at the exceptional row. For a unicycle component the determinant in absolute value is the product of all diagonals ± the product of cycle weights times the off-cycle diagonal product; it is positive after choosing the diagonal product sign. Consequently multiplying the cycle factors other than a selected adjacent pair by their diagonal product bounds the cancellation term by the product of the selected pair's edge weights. For a single selected row the cancellation term is bounded by its incoming cycle weight times all other diagonals. These are exact inequalities; they do not discard the possible negative cycle term.

At a prime dividing odd D every numerator is a unit and each component has a nontrivial null vector given by the numerator profile. Each leaf row is also zero modulo that prime. Each component therefore contributes at least max(1,number of leaves) to the raw defect. A cyclic quotient after adding one relation permits sum of these contributions at most two. In cutting a pure cycle, adding one leaf is allowed. In a cycle with attached trees the cut/rearrangement below adds no leaf.

## 1. Routine cuts

If any cycle row other than h=2 has an attached child, cut its incoming cycle edge of weight u, retain one attached child as a unit edge, and discard any other incoming children of this row. Its new diagonal cost decreases by at least u, so the cut pays for even the negative cycle term. There is no new leaf because one child remains. For a pure cycle, cut into any nonexceptional row and set its new leaf diagonal D, again saving at least u. There is such a row because the exceptional numerator is unique and there are no self-edges (the second nonzero of a column is in a distinct row).

Thus consider only cycles whose attachments are at the exceptional row e. If any attached child has even numerator, retain it at unit weight, with cost D−h/2. The strict row inequality implies savings at least u from the deleted cycle child, because each child numerator is at most D−2. If all attached children are odd and the incoming cycle child is odd or has even weight, the sum of weights on even-numerator children is even. Hence q≡ΣW_j (mod 2), so q≥ΣW_j+2. Retaining one odd attached child at unit weight costs (3D−h)/2 and saves at least u. Again these ordinary cuts pay for cycle cancellation and create no new leaf.

## 2. The hard parity case: change the cut location and rewire one tree

The remaining case is an even-numerator cycle child k entering e with odd weight u, while every attached child is odd. Choose one such attached child t, and let p be the parent of e on the cycle (its outgoing edge has weight v). The old edge t→e has positive weight w. Delete e→p and t→e; instead attach t→p with weight one. Keep the edge k→e as a unit edge, delete all other attached edges into e and, if present, all other children of p. The resulting structure is a rooted forest: e is the new root of the broken cycle, p still has a child, and e still has its even cycle child. Deleted branch edges leave the former subtree as a separate rooted component without creating any new leaf. There is no other cycle created because t belonged to an off-cycle subtree. This is an arithmetic comparison, not a claim that the modified relation matrix is primitive.

Set `E=D−k/2`, `β=(D−t)/2`, `A=D+α_p(2)`, `C=D+α_p(t)`. The proposed diagonals at e,p are E,C respectively. The actual old diagonals X,Y satisfy

`X≥E+β+(u−1)(D−k)/2+(w−1)β ≥ E+β+u−1`,
`Y≥A+(v−1)α_p(2) ≥ A+v−1`.

Since all displayed base diagonals exceed one, the product minus uv is nondecreasing in each of u,v≥1. Explicitly `(E+β+u−1)(A+v−1)−uv = (E+β)A−1+(u−1)(A−1)+(v−1)(E+β−1)`. Therefore X Y−uv≥(E+β)A−1. It remains only to show `EC ≤ (E+β)A−1`.

If t=1, put r=α_p(1), so α_p(2)=2r mod D. If 2r<D, C≤A. Otherwise C−A=D−r≤(D−1)/2=β, and E≤D−1<A. Thus EC≤EA+Eβ≤(E+β)A−1. If t≠1, it must be the unique odd complementary numerator D−k; p is either ordinary or has numerator k, since the exceptional 2 is unique and t is a distinct vertex with a unique nonordinary numerator. For ordinary p, C=2D−t≤2D−2=A. For p=k, α_p(t)=1≤α_p(2), also C≤A. This proves the remaining inequality.

For the two-cycle case k=p the same calculation applies, because its two cycle weights are exactly u and v; for a longer cycle the other edge/diagonal ratios are less than one. Therefore the determinant of the original component is at least the product of the proposed e,p diagonals and all the other original diagonals. This resolves the odd unique-two parity obstruction without assuming the original weights are unit or the cycle is long.

## 3. Consequence

Process each cyclic component using these cuts. There are at most two leaves after the operations, by the defect budget above. Reduce any remaining branch row to one chosen child and the corresponding established cost (retaining an even child at h=2 if available), producing one or two paths. The original nonexceptional row inequalities justify those costs; the changed e,p rows already have exact comparison costs. The resulting product is at most the original absolute determinant. Therefore the exact one/two-path weighted-rooted DP lower bound applies to all odd unique-two matched functional graphs. Its earlier finite scan D≤100 already showed no improvement over the preceding minimum-denominator reference except D31,85,91, where the explicit constructive family attains the lower bound. This extends that scoped finite optimality to cyclic as well as rooted topologies of the odd unique-two matched profiles, not to excluded profiles or unrestricted matrices.

## Verification

`verify.py` independently checks 11,005 exact legal numerator-role pairs over odd D≤151 and 594,270 positive-weight pair controls (including an extra ordinary-child contribution). All exact pair inequalities match the derived bound. This verifier verifies the arithmetic inequality, not the full graph topology or a live problem.

## Next falsifiable question

Can even D and pure/double-two exceptional cycle cases be reduced using a different rewire or reference comparison, despite the failure of unit parity cuts? Evidence required: an exact product comparison under doubled incoming parity, or a primitive cyclic undershoot with exact label and dual checks. Next action: test equal-numerator ordinary edge and attached-child cases, where cutting the incoming cycle edge can leave the exceptional diagonal unchanged and hence cannot pay for negative cycle cancellation locally.
