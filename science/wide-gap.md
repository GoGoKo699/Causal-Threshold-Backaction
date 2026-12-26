# How little disturbance can a wide threshold cause?

A rectangular pointer loses a strip of probability whenever it shifts. A
pointer that tapers to zero at both ends can change much less. Can another
causal instrument improve even the leading cost of that smoother shift?

## Sharp product law

Use the exact [model](model.md) with $`m\le\min(a,N-a)`$, $`a+g\le N`$ and
input $`|+\rangle^{\otimes m}|0\rangle^{\otimes(N-m)}`$. Let
$`\mathsf B(m,g)`$ be the infimum of retained spin entropy in bits at
those ambient parameters. Along every sequence with
$`\sqrt m/g\to0`$ and $`g/m\to0`$, put $`x=m/g^2`$. Then

```math
\boxed{\displaystyle
\mathsf B(m,g)\sim \frac{\pi^2}{4}\,x\log_2(1/x).}
```

The converse uses one direction of nonsignalling on the specified cut.
The attaining instrument works across every cut. A certain low answer
still has an unavoidable cost even when the fluctuations fit well inside
the gap. The [rectangular window](fluctuation_regimes.md) already proves
vanishing under the first limit. The second lets us identify the coefficient.

## The coherence constraint is finite

By the [causal converse](causal_converse.md) the retained spins share
their nonzero spectrum with the meter mixture
$`\sigma=\sum_q p_q|e_q\rangle\langle e_q|`$ for $`p=\mathrm{Bin}(m,1/2)`$.
The overlap at $`q,q+d`$ stays constant under all simultaneous shifts by
background charges zero through $`N-m`$. These intervals overlap for
successive active charges. Thus the active Gram matrix is positive
semidefinite and Toeplitz with diagonals $`c_d`$, $`c_0=1`$ and
$`c_d=0`$ for $`g\le d\le m`$. We need no hypothesis on longer lags.

For $`1\le d\lt g\le m`$ put $`L=1+\lfloor m/d\rfloor`$ and
$`k=\lceil g/d\rceil`$. We claim

```math
|c_d|\cos\frac{\pi}{L+1}\le\cos\frac{\pi}{k+1}.
```

Test the principal matrix on $`0,d,\ldots,(L-1)d`$ against
$`(u_j e^{ij\theta})_{j=0}^{L-1}`$, where

```math
u_j=\sqrt{\frac{2}{L+1}}\sin\frac{(j+1)\pi}{L+1}.
```

The nonnegative trigonometric polynomial has constant term one and degree
at most $`k-1`$. Its first coefficient has modulus
$`|c_d|\sum_{j=0}^{L-2}u_ju_{j+1}`$. The sum is the top eigenvalue of the
path matrix with edge weights one half, namely $`\cos(\pi/(L+1))`$.
Substitution gives the sine eigenvectors with zeros outside the path.
The higher modes give smaller cosines.

By [Fejér–Riesz factorization](../references/RELATED_WORK.md#finite-coherence-and-sine-probes)
the polynomial equals $`|\sum_{j=0}^{k-1}v_j e^{ij\theta}|^2`$ with
$`\sum_j|v_j|^2=1`$. The first coefficient has modulus at most
$`\sum_{j=0}^{k-2}|v_j||v_{j+1}|`$. Apply the path bound on $`k`$ vertices.

**Why the finite factor matters.** Set $`N=4`$, $`m=a=g=2`$.
Choose a global five-by-five Gram matrix with diagonal one,
first off-diagonals $`1/\sqrt3`$ and all others zero. The smallest
eigenvalue is $`1-2\cos(\pi/6)/\sqrt3=0`$. Append meter vectors with
this Gram matrix according to total charge. Project onto the span of the
first three vectors for low. The last vector is orthogonal to this span
and charge three is unconstrained. The channel is nonsignalling since
tracing the background kills terms between distinct background basis
vectors and leaves only active lag multipliers. Yet
$`1/\sqrt3\gt\cos(\pi/3)`$. Dropping the finite factor would exclude
this admissible detector.

## From coherence to a lower bound in bits

For $`1\le d\le g/2`$, put $`u=\pi/(k+1)`$ and $`v=\pi/(L+1)`$.
We have $`v\le u`$, $`v\le\pi d/m`$ and $`u\ge\pi d/(g+2d)`$.
The cosine bound implies

```math
\begin{aligned}
1-|c_d|^2
&\ge \frac{\sin^2 u-\sin^2 v}{\cos^2 v}\\
&\ge \pi^2 d^2/g^2-Cd^3/g^3-\pi^2 d^2/m^2 .
\end{aligned}
```

Here $`\sin^2 u\ge u^2-u^4/3`$ and $`u\le\pi d/g`$.
Enlarging the universal constant $`C`$ makes the second line nonpositive
for $`d\gt g/2`$. The last bound also holds at zero by equality.

For independent binomial charges $`Q,Q'`$, set $`D=|Q-Q'|`$.
Their difference is a sum of independent centered variables with second
and fourth moments both $`1/2`$. Consequently
$`\mathbb E D^2=m/2`$ and $`\mathbb E D^4=(3m^2-m)/4`$.
Cauchy–Schwarz gives $`\mathbb E D^3=O(m^{3/2})`$. Averaging yields

```math
1-\mathrm{Tr}(\sigma^2)
=\mathbb E(1-|c_D|^2)
\ge\frac{\pi^2}{2}x-O(x^{3/2}+1/m).
```

Write $`\eta=1-\lambda_{\max}(\sigma)`$. Purity is at least
$`(1-\eta)^2`$. Hence $`\eta`$ is at least half the displayed deficit.
Since $`1/(mx)=(g/m)^2\to0`$, this gives
$`\eta\ge(\pi^2/4-o(1))x`$. For $`\eta\le1/2`$, grouping all smaller
eigenvalues gives the lower bound $`h_2(\eta)`$, increasing on this range.
Otherwise the entropy is at least $`-\log_2\lambda_{\max}\ge1`$.
The expansion $`h_2(s)=s\log_2(1/s)+O(s)`$ proves the desired lower bound.

## A sine probe with the same communication pattern

In the [distributed apparatus](distributed_apparatus.md), change only
the initial window amplitudes, setting them to zero outside the indicated range.

```math
w_z=\sqrt{\frac{2}{g+1}}\sin\frac{(z+1)\pi}{g+1},
\qquad 0\le z\lt g .
```

Use the same Fourier transform, coherent distribution, local controlled
phases and inverse transforms. The Fourier sum for the joint record is
linear in the amplitudes. For a total readout $`s`$ modulo
$`2^{\lceil\log_2(N+g)\rceil}`$, after grouping the $`D^{N-1}`$ records with this sum, where $`D`$ is the modulus, the effective Kraus operator is
$`\sum_q w_{s-q}\Pi_q`$ with no wraparound. Each charge sector is preserved,
the readout equals charge plus an offset with probabilities $`|w_z|^2`$,
and the same high cutoff $`a+g`$ calibrates exactly. Local operations with
preshared probes and no feedback give nonsignalling. Classical collection
supplies the binary answer later.

For explicit preparation, split the probability tree by successive binary
prefixes. At each occupied prefix rotate the next zero qubit with squared
amplitudes equal to the two conditional masses. This uses at most
$`g\lceil\log_2(N+g)\rceil`$ prefix-controlled rotations, each with at
most $`\lceil\log_2(N+g)\rceil-1`$ controls, before the Fourier transform.
Probe width, phase gates and classical records are unchanged. Fourier
weights and hence probe entanglement generally change. Exact rotations
are assumed.

Let $`T`$ translate the zero-padded vector on the integer line. The meter
vectors are $`T^q w`$. The path identity and triangle inequality give

```math
\begin{aligned}
\|Tw-w\|^2&=2-2\cos(\pi/(g+1)),\\
\|T^dw-w\|^2&\le \pi^2 d^2/(g+1)^2 .
\end{aligned}
```

Projection onto the translate nearest the mean $`m/2`$ leaves residual
weight at most the expected squared distance to that vector. Thus
$`\eta\le\pi^2(m+1)/(4(g+1)^2)\le\pi^2 x/4`$ for $`g\le m`$.

## Why the rest of the spectrum stays inexpensive

Small weight spread over many levels can still carry substantial entropy.
Order the eigenvalues from largest to smallest. For every integer $`K\ge1`$
we show $`\sum_{j\gt K}\lambda_j\le Cx/K`$.

For $`3\le K\le m`$ take $`K-1`$ equally spaced positions in the interval
of radius $`\sqrt{Km}`$ about the mean. Round to integers and include
the integer nearest the mean. Clip all positions to the charge range.
Inside the interval the nearest squared distance is $`O(m/K)`$ since the
spacing is $`2\sqrt{Km}/(K-2)`$ and $`m/K\ge1`$. Outside, use the central
position. Its expected squared distance on that event is at most

```math
2\,\mathbb E[(Q-m/2)^4]/(Km)+1=O(m/K),
```

by the binomial fourth moment $`(3m^2-2m)/16`$. Projecting onto the span
of these translates loses at most $`Cx/K`$ by the shift bound. The first
$`K`$ eigenvectors capture at least as much mass as any such span. For
$`K=1,2`$ use the one-vector estimate and adjust the constant. For
$`K\ge m+1`$ the tail vanishes.

Split off $`h_2(\eta)`$ and condition on the remaining eigenvalues when
$`\eta\gt0`$. Compare their conditional distribution with one assigning
mass $`2^{-r-1}`$ uniformly within $`2^r\lt j\le2^{r+1}`$, for
$`r=0,1,\ldots`$. Nonnegativity of relative entropy bounds the conditional
entropy by the cross entropy. After multiplying back by $`\eta`$ this is
at most $`\sum_{r\ge0}(2r+1)Cx2^{-r}=O(x)`$. We obtain

```math
S(\sigma)\le h_2(\pi^2 x/4)+O(x)
```

for sufficiently small $`x`$. This matches the leading coefficient even
for arbitrarily slow divergence of $`g/\sqrt m`$.

[Finite checks](../verification/README.md) · [Worked example](../learning/WORKED_EXAMPLES.md) · [Proof map](proof_map.md)
