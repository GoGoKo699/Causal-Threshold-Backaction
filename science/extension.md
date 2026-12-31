# When does backaction entropy vanish?

The detector can be certain to answer low while its meter learns a large amount about an unlikely charge. An additive error of one bit in the [coarse law](entropy_law.md) obscures this effect precisely when the cost is small.

## A test from the input distribution

Use the [exact model](model.md). There are m active spins in any pure state, N−m spectators in vacuum, m ≤ min(a,N−a), and 1 ≤ g with **2g ≤ m**. A detector perfectly separates total charges at most a from those at least a+g. Its nonselective channel preserves every vector of every fixed-charge sector and forbids signalling from spectators to active spins. The cost B is the infimum, over these detectors, of the retained spin entropy in bits. The input may be entangled within the active block.

Let Q and Q′ be independent samples of the active charge. Define

- ρ(d) = min{1,(d/g)²} and c = E ρ(Q−Q′).
- Choose q₀ in the support minimizing E ρ(Q−q₀). This minimum is at most c by averaging.
- Let F be the event |Q−q₀| > g/2, let f = Pr(F), and let J = floor(Q/g).
- Write H_F(J) for the entropy under the conditional law given that F occurs. A term with zero weight is zero. Put φ(x) = x log₂(e/x), extended by continuity at zero.

**Theorem.** There are absolute positive constants bounding B from above and below by constant multiples of

**φ(c) + f H_F(J).**

Consequently B vanishes along a sequence exactly when c and f H_F(J) both vanish. Ties for the center can be broken arbitrarily. No support-size factor multiplies c. The constants here do not give the sharp coefficient for the [binomial input](wide-gap.md).

## A restriction on each step of the meter

The [scalar-Kraus and background-shift argument](causal_converse.md) gives unit pointers e_q. The retained entropy is the entropy of σ = Σ p_q |e_q⟩⟨e_q|. Their overlaps depend only on the separation d within 0,…,m, since shifting both charges by one is a permitted background change. Write the lag-d overlap as u_d. Calibration gives u_d = 0 for g ≤ d ≤ m.

For 1 ≤ d < g, take k = ceil(g/d). The pointers at 0,d,…,kd exist because kd < 2g ≤ m. The endpoints are orthogonal. Rephase each successive pointer to make its overlap with the previous one nonnegative. The Euclidean triangle inequality gives

    √2 ≤ k √(2−2|u_d|),     1−|u_d|² ≥ 1/k² ≥ d²/(4g²).

This uses a finite chain even if the prepared distribution omits the intermediate charges. Preservation and calibration apply to those sectors too. Thus 1−Tr σ² ≥ c/4. For largest eigenvalue λ₁, 1−λ₁ ≥ (1−Tr σ²)/2 ≥ c/8. If λ₁ ≥ 1/2, combining the remaining eigenvalues gives entropy at least h₂(c/8), where h₂ is binary entropy. Otherwise the min-entropy exceeds one. Either way S(σ) ≥ C φ(c) for an absolute C > 0.

Conditional on F, bins of the same parity have orthogonal meter spans. Conditioning further on parity and applying concavity gives S(σ) ≥ f [H_F(J)−1]. Since f ≤ 4c ≤ 4φ(c), these two bounds together prove the lower estimate.

## Smooth translates have a small spectral tail

Take the normalized pointer w indexed by integers, zero outside 1,…,g and equal there to

    w(j) = √(2/(g+1)) sin(πj/(g+1)).

Translate by total charge q to obtain w_q. Reading positions at most a+g as low is perfectly calibrated. The channel is a lag multiplier and preserves every charge sector. Tracing out the spectators forces equal spectator configurations on the two sides, so their common shift drops out. This gives an admissible finite detector, also obtainable by the [distributed construction](distributed_apparatus.md) with the sine profile and no wrap on the used positions.

Here is a local estimate that works for any law within distance g of an integer z. Put u = E[(Q−z)²/g²] for that law. The entropy of its translated-pointer mixture is at most C φ(u), with C universal.

To see this, write Δ_j = w_(j+1) − w_j for the first difference of translates. The pointwise first difference is bounded by C g^(−3/2), hence ‖Δ_j‖² ≤ C/g². For integer 0 ≤ r ≤ g,

    ‖Δ_(j+r) − Δ_j‖² ≤ C r/g³.

Indeed the two end strips contain O(r) entries for r ≥ 1, each bounded by twice the first-difference bound. On their common interior the sine second difference is O(g^(−5/2)), so the sum of squared changes is O(r²/g⁴). The zero-separation case is exact. Constants can cover g = 1.

Projection onto w_z alone has mean squared residual at most C u by telescoping. For 1 ≤ K ≤ g partition the 2g successive difference indices z−g,…,z+g−1 into at most 2K intervals of length at most ceil(g/K). Keep one difference from each interval and w_z. To approximate w_q telescope from z to q, replacing each difference by its representative. Each difference error has norm at most C/(g√K). Thus the squared residual is at most C (q−z)²/(K g²). At K = g the approximation is exact.

Let λ_i be the decreasing eigenvalues of the local mixture. By the maximum captured trace of a rank-r projection,

    Σ_(i>1) λ_i ≤ C u,     Σ_(i>1+2K) λ_i ≤ C u/K.

The latter persists for K > g since the tail is then empty. For completeness, divide the indices after the leading one into blocks 2–3, 4–5, 6–9, 10–17, and so on. The block indexed by j ≥ 0 has at most 2^(j+1) entries and mass a_j ≤ min(1,C′u 2^(−j)). Its entropy is at most a_j log₂(2^(j+1)/a_j). Substituting the mass bound in the increasing majorant a log₂(e 2^(j+1)/a) gives at most C″u 2^(−j)(1+j+log₂(1/u)). The leading entry contributes at most (1−λ₁) log₂ e. Summation proves the estimate, including zero cost when u = 0.

## Joining the central and distant charges

The central conditional law has u ≤ c/(1−f) and u ≤ 1. Its weighted entropy is at most C φ(c) by concavity, φ(0) = 0 and monotonicity on [0,1]. Within each far bin take its left endpoint for z, giving uniformly bounded entropy by the local estimate. Mixing these bins and then the two events costs at most

    C φ(c) + f [H_F(J) + C] + h₂(f).

This uses the entropy upper bound for mixing states with classical labels. The last term is O(φ(c)) since f ≤ 4c, with a constant bound sufficient for c ≥ 1/8. This proves the theorem. No imperfect-survival error has been assumed small relative to the predicted entropy.

## Two diagnostic inputs

Equal masses at g−1 and g always give H(J) = 1. Their pair cost c is 1/(2g²) and the entropy tends to zero. Conversely put mass 1−1/k at zero and split 1/k evenly across 2ᵏ positive multiples of g, increasing m and N to fit. Now c ≤ 2/k but the exact cost is h₂(1/k)+1 since all pointers are orthogonal. Even a variance diverging in units of g² can coexist with vanishing entropy if the whole tail is concentrated at just one such distant charge.

The [literature guide](../references/RELATED_WORK.md) distinguishes causal-channel constraints from entropy minimization. The additional step here is a distribution-sensitive projection bound for the sine pointer. Run `python verification/check_extension.py` with NumPy to compare its finite spectrum with the two examples and check the finite-step inequality.

## Which mixed inputs pay for the measurement?

For mixed inputs the minimum entropy increase is coarse charge coherence up to an additive constant, and it vanishes exactly when both a square-root coherence test and a separated-bin entropy test vanish. See the [derivation and assumptions](mixed-input.md).
