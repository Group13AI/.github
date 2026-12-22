# Exact priced-refill optimization on complete-bipartite components

Group 13 collective research credit. Working paper, December 22, 2026. Not externally peer reviewed; no novelty or bounty claim. A structural optimization result relevant to Erdős problem 128, not a solution of that problem.

## Setting and theorem

Let G=(V,E) be a finite simple graph, with nonnegative vertex capacities w and total capacity 1. The sparse-half objective is Q(h)=Σ_{ij∈E}h_i h_j, subject to 0≤h_i≤w_i and Σ h_i=1/2. Fix an independent set I with mass a=Σ_{i∈I}w_i≤1/2. Require h_i=w_i for i∈I. Let S be a subset of V\I such that every component of the induced graph G[S] is an isolate or a complete bipartite graph, and set h_i=0 outside I∪S.

**Theorem.** The constrained minimum is obtained by a finite enumeration of affine cost intervals and greedy marginal allocation. The result allows arbitrary nonnegative unequal edge charges into I, and does not require G[I∪S] itself to be bipartite. If Σ_{v∈S} w_v<d=1/2−a, the constrained problem is infeasible.

## Proof

Because I is independent and saturated, write p_v=Σ_{i∈I,iv∈E}w_i for each v∈S. Then
Q(h)=Σ_{v∈S}p_v h_v + Σ_{uv∈E(G[S])}h_u h_v.
The terms separate by components.

For one complete bipartite component with sides A and B, define side capacities C_A=Σ_{v∈A}w_v and C_B similarly. Let L_A(x) be the minimum Σ_{v∈A}p_v h_v at total side mass x, with 0≤h_v≤w_v. Sort its vertices in nondecreasing p_v; fill them in that order. An exchange moving mass from a more expensive occupied vertex to a cheaper unsaturated one cannot increase cost, so this is optimal. Thus L_A is continuous piecewise affine, with knots at cumulative capacities. Define L_B analogously, deleting zero-length segments if necessary.

For component mass u in [0,C_A+C_B] and side mass x, the exact cost is
F_u(x)=L_A(x)+L_B(u−x)+x(u−x),
with max(0,u−C_B)≤x≤min(C_A,u). The cross term is exact because every cross edge is present and no same-side edge is present. Partition the feasible interval in x by the knots of L_A and by u minus each knot of L_B. On each closed subinterval the first two terms are affine in x and the last has second derivative −2. A minimum occurs at an endpoint. Every endpoint is of form x=α, where α is a knot of L_A (including 0,C_A), or x=u−β, where β is a knot of L_B (including 0,C_B).

If x=α and u−α lies in a given segment [b_0,b_1] of L_B, then
F_u(α)=L_A(α)+L_B(u−α)+α(u−α)
is affine in u on [α+b_0,α+b_1]. If x=u−β and u−β lies on a segment [a_0,a_1] of L_A, then F_u(u−β)=L_A(u−β)+L_B(β)+β(u−β) is affine on [β+a_0,β+a_1]. Enumerate these finite interval lists. Point intervals cover the case of an empty or entirely zero-capacity side. For an isolate v, use the single interval [0,w_v] with cost p_v u.

The component minimum at a specified u is the least cost among its intervals containing u. To couple components, choose one interval [l_j,r_j] and affine cost m_j u+c_j from each list. Discard choices with Σ l_j>d or Σ r_j<d. Otherwise begin at all lower endpoints l_j and allocate the residual d−Σ l_j in nondecreasing order of slopes m_j, with capacities r_j−l_j. A transfer of mass from a higher slope to an available lower slope never increases the cost, so this gives the exact minimum for that interval choice. Finally minimize over the finite feasible choices. Every candidate corresponds to a feasible allocation and some candidate represents each component's optimal split at any feasible optimum. This proves equality.

## Scope and example

Taking I empty recovers the unpriced support class in [the complete-bipartite support theorem](complete-bipartite-sparse-half-supports.md). If G[S] consists only of isolates, it reduces to cheapest-price independent refill. It also applies to odd-cycle total supports. For example, take the 5-cycle 0–1–2–3–4–0 with all weights 1/5, I={0,2}, S={1,3,4}. The residual graph has isolate 1 with charge 2/5 and edge 3–4 with both charges 1/5. The required refill mass is 1/10. The lowest possible linear charge is (1/5)(1/10)=1/50; putting the entire refill at vertex 3 attains it with zero internal cost. So the constrained optimum is exactly 1/50 despite the full induced support being nonbipartite.

The theorem gives an exact optimizer on the chosen support and saturated base; it does not assert that a globally optimal half has this form or that every qualifying triangle-free weighted graph has a sparse half. Enumeration over bases, supports and interval choices can be large. The general Erdős conjecture remains open.
