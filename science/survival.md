# How much entropy survives imperfect preservation?

A detector can correctly report the threshold and then reset every spin.
Its output has zero entropy, at the price of destroying the input. What if
each definite-charge preparation must survive with probability at least
$`s`$? The optimal entropy cost, averaged over known preparation phases,
is the fraction $`s`$ of the coarse-charge entropy up to a bounded number
of bits. Even a small fixed survival requirement forces an unbounded
cost as the coarse-charge entropy grows.

## The experiment and the bound

Use the [general instrument model](robustness.md#1-operational-assumptions)
with **exact calibration and exact nonsignalling from B to A**. The ordered
threshold is low for total charge at most $`a`$ and high from $`a+g`$ on.
Here $`g\ge 1`$, $`a+g\le N`$ and $`0\le m\le\min(a,N-a)`$. Choose a unit vector
$`|a_q\rangle`$ in each active charge sector and set
$`|\chi_q\rangle=|a_q\rangle_A|0\rangle_B`$. The nonselective channel
$`\mathcal E`$ satisfies

```math
f_q=\langle\chi_q|\mathcal E(|\chi_q\rangle\langle\chi_q|)|\chi_q\rangle
\ge s,\qquad 0\le q\le m,\quad 0\le s\le1.
```

This tests the survival of selected vectors only. For any prior $`p`$ on
these charges let $`J=\lfloor Q/g\rfloor`$, $`P_j=\Pr(J=j)`$ and
$`d=m+1`$. Prepare the following states with uniform, recorded index
$`0\le k\lt d`$.

```math
|\psi_k\rangle=\sum_{q=0}^m\sqrt{p_q}\,
e^{2\pi i kq/d}|\chi_q\rangle.
```

Each answer is certainly low by positivity of the high effect. Let $`D_s`$
be the infimum over admissible detectors of the mean of the $`d`$ retained
output entropies in bits. Write $`h_2`$ for binary entropy. Then

```math
\begin{aligned}
D_s &\ge s H(J)-(1+2/e)/\ln 2,\\
D_s &\le s H(J)+2.220s+h_2(s).
\end{aligned}
```

Zero is always another lower bound. Both inequalities continue to hold if
one instead requires half trace distance at most $`1-s`$ from the input
for **every** state in each definite total-charge sector. Indeed that
requirement implies the survival test, and the upper construction meets it.
The constants are uniform in the prior, gap, cut size and survival level.

For example, on $`M`$ equiprobable charges spaced by $`g`$, each occupied
bin is distinct. Surviving with probability one quarter costs
$`\tfrac14\log_2 M+O(1)`$ bits. The
[separate pointer and phase estimates](robustness.md#94-exact-readout-output-bound)
give no growing lower bound at that survival level. We can avoid paying
twice for a failed survival test by working directly with amplitudes in
the actual environment.

## Separated bins bound a sum of projectors

Fix an isometric dilation $`V`$ with the outcome stored in the environment
$`E`$. Define the unnormalized vectors

```math
\begin{aligned}
u_q&=(\langle a_q|_A\otimes I_{BE})V|\chi_q\rangle,\\
v_q&=(\langle 0|_B\otimes I_E)u_q .
\end{aligned}
```

Thus $`\|u_q\|\le1`$ and $`\|v_q\|^2=f_q`$. For $`r\ge q+g`$,
replace the background by charge $`a-q`$. Both active inputs then have
certain, opposite answers. The
[common dilation argument](robustness.md#3-semicausality-gives-common-stinespring-intertwiners)
implements this change by the same unitary on $`BE`$ for both inputs.
It commutes with taking the active bra. The two resulting vectors lie in
orthogonal outcome subspaces, so $`u_q\perp u_r`$. This reasoning also
allows zero vectors. Projection onto the vacuum of B need not preserve
their orthogonality.

Omit zero prior entries. Write $`j(q)=\lfloor q/g\rfloor`$ and
$`w_q=p_q/P_{j(q)}`$. Within one bin the sum of the outer products of
the $`u_q`$ with weights $`w_q`$ is positive with trace at most one.
Different bins of the same parity occupy orthogonal subspaces, since
even their nearest charges differ by at least $`g`$. Sum first within
each parity, then compress both sums to the vacuum of B. This yields

```math
\sum_q w_q |v_q\rangle\langle v_q|\le 2I_E .
```

This is where the prior inside a bin matters. Counting each of its
charges with unit weight would introduce an unwanted dependence on $`g`$.

## A spectral bound on the actual output

Let $`\rho_k`$ be the environment state of $`V|\psi_k\rangle`$. Its
entropy equals that of the retained spins because the dilation output
is pure. Extract the row indexed by the original physical state and
remove its input phase,

```math
x_q(k)=e^{-2\pi i kq/d}(\langle\chi_q|\otimes I_E)V|\psi_k\rangle ,
\qquad y_q=\sqrt{p_q}\,v_q .
```

The rows come from orthogonal system states, and the phase sum selects
exactly one input charge. Hence

```math
\sum_q |x_q(k)\rangle\langle x_q(k)|\le \rho_k,
\qquad \frac1d\sum_k x_q(k)=y_q .
```

Use natural logarithms temporarily. For a positive eigenvalue $`\lambda`$
of $`\rho_k`$, take the components $`x,y`$ of $`x_q(k),y_q`$ in the
corresponding unit eigenvector. Put $`t=1+\ln(1/\lambda)`$ and
$`L=\ln(1/P_{j(q)})`$. Completing the square gives

```math
t|x|^2\ge 2L\,\mathrm{Re}(\bar x y)-L|y|^2
-\left[\frac{L(L-t)}{t}\right]_+ |y|^2 .
```

Here $`[z]_+=\max(z,0)`$. In a null eigenvector $`x=0`$, so the inequality
holds with left side and last penalty both set to zero. For $`z=L-t\gt0`$,

```math
P_{j(q)}\frac{L(L-t)}{t}
=\frac{\lambda}{e}e^{-z}z(1+z/t)\le\frac{\lambda}{e}.
```

Indeed $`t\ge1`$ and the maximum of $`e^{-z}z(1+z)`$ on the positive axis
occurs at $`(1+\sqrt5)/2`$ and is below one. Since
$`|y|^2=P_{j(q)} w_q|\langle\lambda|v_q\rangle|^2`$, the projector bound
limits the summed penalty to $`2\lambda/e`$ in this eigenvector. Sum over
all eigenvectors, counting multiplicities. The total penalty is at most
$`2/e`$. The row inequality bounds the left side from above by
$`1+S_{\mathrm{nat}}(\rho_k)`$.

Reassemble the inner products **before** averaging over $`k`$. The
eigenbasis may change with the preparation. The mean of
$`2\,\mathrm{Re}\langle x_q(k),y_q\rangle-\|y_q\|^2`$ is exactly
$`\|y_q\|^2=p_q f_q`$. Converting to bits gives the more precise bound

```math
\frac1d\sum_k S(\rho_k)
\ge\sum_q p_q f_q\log_2\frac{1}{P_{j(q)}}-\frac{1+2/e}{\ln 2}.
```

Using $`f_q\ge s`$ proves the lower inequality.

## A detector attaining the coefficient

Use a shared independent coin. With probability $`s`$ implement the
[distributed window](distributed_apparatus.md) at its stated probe and
communication cost. Otherwise measure occupation locally, save the
classical bits for thresholding in the common future, and reset each
retained spin to zero. Both branches are calibrated and their retained
channels are nonsignalling. The window preserves each sector state, so
the mixture moves it by at most $`1-s`$ in half trace distance. The reset
branch needs local preparation of zero, and its retained entropy vanishes.
It still leaves a classical record.

The entropy of mixing is at most the coin entropy plus the weighted
branch entropies. The [window bound](entropy_law.md) gives the upper
inequality for each preparation. The optimization charges entropy of
the retained spins. Discarding the classical records or paying the work
of reset would raise different questions.

## Why a predetermined phase can fail

For selected-vector survival, choose $`m=J_0g`$, $`a=m`$ and $`N=2m`$.
Put equal prior on $`0,\ldots,m-1`$. Measure the active bin and background
charge separately. Their values specify an interval of at most $`g`$
consecutive total charges. It cannot include both a required low and a
required high. Choose a compatible answer for each interval.

For each full bin $`j`$, let $`|b_j\rangle`$ be the uniform superposition
of its $`g`$ selected active vectors. Conditional on that bin, swap
$`|b_j\rangle`$ with $`|a_m\rangle`$ and act identically on their orthogonal
complement. Leave the singleton bin at $`m`$ fixed and reset B. The
active transformation ignores the background, as required. For each
selected charge in a full bin the return amplitude is $`1-1/g`$.
The singleton survives certainly.

At phase zero every populated bin now produces the same pure retained
state $`|a_m\rangle|0\rangle_B`$. Its entropy is zero although
$`H(J)=\log_2 J_0`$. For any fixed $`s\lt1`$, take $`g`$ large enough
that $`(1-1/g)^2\ge s`$, then let $`J_0`$ grow. The example concerns
selected-vector survival. It makes no claim of uniform protection of
superpositions within a degenerate total-charge sector.

[Finite checks](../verification/README.md) · [General error bounds](robustness.md) · [Proof map](proof_map.md)
