# Which mixed inputs pay for the measurement?

[Overview](../README.md) · [Starting result](extension.md) · [Finite check](../verification/check_mixed_input.py)

## Entropy created on an already noisy register

Keep the [exact detector assumptions](model.md) with 2g ≤ m. Allow an arbitrary mixed active state ρ and a vacuum background. Here we charge the **increase** in retained entropy, in bits, minimizing over admissible detectors. Denote the infimum by B. On pure inputs this agrees with the original cost. An additional untouched reference may be included in the retained state throughout. All projectors then act trivially on it.

Let Pₛ pinch into charge bins indexed by floor((q+s)/g), and let Eₛ pinch only into the two parities of this index, for integer 0 ≤ s < g. Pinching deletes just the matrix blocks between different labels. With Π denoting individual charge projections, define

```math
L=\max_s [S(P_s\rho)-S(E_s\rho)],
```

```math
c=\sum_{q,r}\min(1,|q-r|^2/g^2)\|\Pi_q\sqrt{\rho}\,\Pi_r\|_2^2.
```

The norm is Hilbert–Schmidt. For every shift, B differs from S(Pₛρ)−S(ρ) by at most a universal constant. More sharply, along any sequence,

```math
B\to 0\quad\Longleftrightarrow\quad L\to 0\ \text{ and }\ c\to 0.
```

In particular a wide distribution of perfectly classical charges is free. A pure equal superposition over two adjacent charges straddling a bin boundary can pay one bit under that pinching even as B tends to zero with growing g. The parity subtraction avoids this boundary artifact.

## Lower bounds

An admissible retained channel C multiplies each charge block by u(q−r), with unit diagonal. It is unital on the active space. The [finite pointer chain](extension.md) gives 1−|u(d)|² ≥ min(1,d²/g²)/4. Also Eₛ Cρ = Pₛρ, since distinct bins of equal parity are separated by at least g. Relative entropy decreases under C, so

```math
S(P_s\rho)-S(C\rho)=D(C\rho\Vert E_s C\rho)\le D(\rho\Vert E_s\rho).
```

This proves B ≥ L, and the two-outcome pinching costs at most one bit.

For eigenvalues pᵢ of ρ and tⱼ of Cρ let Mⱼᵢ be the probability of the jth output eigenvector on the channel image of the ith input eigenvector. This matrix is doubly stochastic. In nats the gain equals the classical relative entropy between laws Mⱼᵢ pᵢ and Mⱼᵢ tⱼ. Their root affinity is Tr(√(Cρ) C(√ρ)). Jensen's inequality for minus log bounds the gain below by minus twice the log of this affinity. Cauchy–Schwarz thus bounds it below by

```math
-\ln(\|C(\sqrt{\rho})\|_2^2)\ge 1-\|C(\sqrt{\rho})\|_2^2\ge c/4.
```

This uses the square root of the input even when the eigenvectors mix charges.

## Approximating with narrow bins

Use the sine pointer of the [local entropy estimate](extension.md). Pinching its output into width-g bins can only increase entropy. Inside each bin, purify the normalized input and apply the pointer isometry. Subadditivity bounds the retained entropy increase by the meter entropy, bounded by a universal constant by that estimate. Averaging proves the additive upper bound.

Fix an integer k ≥ 2. Subdivide each bin into at most k consecutive parts of sizes differing by at most one, translating the whole partition by s. Empty parts are harmless. Let Rₛ retain only parity and part number, at most 2k outcomes. The full refined pinching gains at most

```math
L+S(R_s\rho)-S(\rho).
```

Indeed first pinch by parity, then by part, then by bin. The last increase is at most S(Pₛρ)−S(Eₛρ) by relative entropy contraction under the part pinching. The sine meter inside each part costs at most C φ(1/k²), since the diameter is at most g/k, with φ(x)=x log₂(e/x).

For a uniform shift the probability that charges q,r receive distinct R labels is at most min(1,k|q−r|/g) by counting boundaries. Hence some shift has

```math
\|\sqrt{\rho}-R_s(\sqrt{\rho})\|_2^2\le k\sqrt{c}.
```

Write X = Rₛ(√ρ). By Schatten Hölder, ρ is within 2√(k√c) in trace norm of X². Normalizing X² changes this distance by at most another such term. This nearby state is invariant under Rₛ. For fixed k the entropy increase under Rₛ is uniformly continuous independent of the spin dimension. To see this, copy its label coherently into a 2k-dimensional register. The gain is minus the conditional entropy of that register given the spins. The [conditional entropy continuity bound](https://arxiv.org/abs/1507.07775) depends only on the register dimension and trace distance. Thus this increase vanishes as c tends to zero. First hold k fixed, then send it to infinity. The upper and lower tests now agree.
