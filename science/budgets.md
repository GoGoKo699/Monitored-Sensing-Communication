# How the cost rule changes precision

The [main theorem](converse.md) keeps the worst transcript within a hard bit budget. It determines the fraction of full information. This page resolves the order below that scale and shows why a mean budget has a different limiting curve. The fixed parameters and access assumptions are those of the [model](model.md).

## Linear information without reports

Prepare each sensor in a Bell pair with a protected reference. At the end, even and odd flip parities occupy orthogonal subspaces of the pair, so the receiver can learn parity without destroying the encoded phase. This uses quantum outputs already supplied in the experiment.

The unnormalized coherence factor of the even subspace is $`u(\omega)=\mathbb E[\mathrm{1}_{\rm even}e^{i\omega A}]`$. The two parity factors evolve from the vector $`(1,0)`$ under the matrix $`\gamma(X-I)+i\omega Z`$ by conditioning on the next infinitesimal step. Exponentiating its traceless part, whose square is $`(\gamma^2-\omega^2)I`$, gives

```math
u=e^{-\gamma T}[\cosh(\Delta T)+i\omega H],
\quad H=\frac{\sinh(\Delta T)}{\Delta},
\quad \Delta^2=\gamma^2-\omega^2.
```

Use analytic continuation, with $`H=T`$ at zero discriminant. The real derivative is $`-e^{-\gamma T}\omega T H`$. At nonzero frequency its only possible zeros require $`H=0`$. These are simple zeros of $`\sin(T\sqrt{\omega^2-\gamma^2})`$ away from zero argument, and the imaginary derivative there is $`e^{-\gamma T}\omega H'\ne0`$. Thus one can choose an even-sector quadrature with nonzero slope, assigning a fair sign to odd outcomes. Independent repetitions give at least a constant times $`n`$ information. The [silent-site bound](protocols.md#why-even-entangled-monitors-must-speak) proves the matching upper order.

## Every hard budget

With constants depending only on the fixed physical parameters,

```math
F_{\rm cl}(n,B)=
\Theta\left(n+\min\left\{n,\frac{B}{\log_2(B+2)}\right\}^2\right).
```

**Upper bound.** In the [leaf argument](converse.md) set $`r=(B+2)^{-1/4}/2`$. For every cutoff $`u\le1/2`$, the tail for $`K_u`$ beyond $`\lceil B/\log_2(1/u)\rceil`$ decreases at least geometrically with ratio one half in its upper envelope. Summing that tail gives

```math
\mathbb E K_{1/2}=O(B+1),\qquad
\mathbb E K_r^2=O(1+B^2/\log_2^2(B+2)).
```

Use the same truncated offsets. Continuous sides of probability at least one half have bounded cost per site. Those between $`r`$ and one half cost $`O(\sqrt{B+2})`$ each, and still smaller sides have zero offset. Thus $`\mathbb E V=O(n+(B+2)^{3/2})`$. This is absorbed in the displayed order before capping by full information, because $`\log^2(B+2)=O(\sqrt{B+2})`$. Centering bounds the parallel term by $`O(n+\mathbb E K_r^2)`$.

**Lower bound.** Use the [bin protocol](protocols.md#classical-collection-at-the-sharp-rate) on a predetermined block of size $`k`$, with the bin count computed at size $`k`$ instead of $`n`$. Allow every site in the block to send a bin, at worst $`O(k\log_2(k+2))`$ bits. A sufficiently small constant times the minimum in the theorem, rounded down, fits the budget. Growing blocks give order $`k^2`$. The product strategy covers bounded blocks and the linear term.

## When only the mean length is charged

Now allow a binary tree that stops almost surely, with expected depth at most $`B`$. This changes one resource. In particular, a public coin can allocate a long transcript to a small fraction of trials. Write $`F_{\rm mean}`$ for the classical optimum. If $`B/(n\log_2 n)\to b`$, then

```math
\lim_{n\to\infty}\frac{F_{\rm mean}}{F_{\rm full}}
=\min\{1,2b/q\}.
```

**Upper bound.** Conditional on the seeds and flags, terminal bit strings form a prefix code. The entropy of a leaf is at most the conditional expected length by Kraft's inequality. Its self-information is the sum of the negative log side probabilities, since records remain conditionally independent. Average over leaves, seeds and flags to obtain

```math
\mathbb E K_r\,\log_2(1/r)\le B.
```

Use $`r=(\log_2 n)/\sqrt n`$. Centering holds conditionally on each independent seed, even if it chooses the probe, with the same uniform bounds. Averaging over seeds uses the quadratic-mean triangle inequality. The cost term is still subquadratic. Let $`J=\sum_i C_i`$. Since $`K_r\le J\le n`$,

```math
\mathbb E K_r^2\le qn\,\mathbb E K_r+n\,\mathbb E|J-qn|.
```

The last term is $`O(n^{3/2})`$. Substitution into the residual bound gives at most $`2b/q`$ of full information, capped at one. The countable leaf sums are justified by nonnegative terms and the bounded offsets at fixed cutoff.

**Lower bound.** Prepare the whole GHZ array. Independently choose to run the classical bin protocol with probability $`\min(1,B/L_n)`$, where $`L_n`$ is its hard cost using an allowed count of $`\lceil qn+n^{2/3}\rceil`$. Then $`L_n/(n\log_2 n)\to q/2`$ and the abort probability tends to zero by the binomial variance bound. Retain the public coin as part of the data. The information averages over the coin, so the useful fraction tends to the claimed linear law. No unsuccessful run is deleted.

## What would break the comparison?

- **Zero nominal frequency.** At zero, uncorrected sine parity already has slope $`n\mu`$. The bounded density of the wrapped phase used in the converse fails. The constants need not be uniform for shrinking detuning.
- **Local access to sensors.** A monitor allowed to operate on its sensor after exposure could undo the final flip and remove the nominal phase using its raw history. The remaining rotations would be at zero nominal frequency. That extra interface destroys the communication lower bound.
- **Changing the estimation question.** A single narrow fringe can have large local slope and many aliases. There is no guarantee here of globally estimating an arbitrary frequency with one bit, or of robustness to missed marks, unknown rates or noisy preparation.
- **Charging acquisition.** The central processor begins with the complete record. Its one-bit output does not account for constructing a central timestamp stream. The assisted protocol spends independent entanglement and requires accurate local angle settings.

[Scientific route](README.md) · [Finite tests](../verification/README.md)
