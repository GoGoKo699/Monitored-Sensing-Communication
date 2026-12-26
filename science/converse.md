# Why interaction cannot remove the logarithm

Consider the [passive experiment](model.md) with fixed positive time and rate and fixed nonzero nominal frequency. Let $`F_{\rm cl}(n,B)`$ be the best local Fisher information from a classical discussion of depth at most $`B`$. All logarithms used for bit counts are base two.

**Theorem.** If $`B/(n\log_2 n)\to b\ge0`$, then

```math
\lim_{n\to\infty}\frac{F_{\rm cl}(n,B)}{F_{\rm full}}
=\min\{1,2b/q\}^2,
\qquad q=1-e^{-\gamma T}.
```

The [protocol](protocols.md) proves attainability. We prove the upper bound without specifying an input, which statistic the receiver should recover, or a separate alphabet for each monitor. The argument also covers unlimited finite reference dimension.

## Why the no-flip records are delicate

Suppose every monitor announces whether it saw a flip. A constant fraction of all sites are now known to have evolved without error. Choosing the probe *after* these announcements would let us put a GHZ state on a macroscopic clean set. That order of operations is impossible. We will retain the input weights through the average over announcements. In fact these flags alone give at most linear information.

## How much a leaf can resolve

Fix all classical random seeds. If necessary reveal them to the receiver. Every resulting deterministic protocol obeys the same bound, including when the seed selects the input. For an upper bound also reveal to the receiver the occurrence flags $`C_i`$ and terminal flip parities, which allow the flips to be undone. All revelations are after preparation. Call a site continuous if $`C_i=1`$.

Condition first on these local flags. The prior over records is still a product. For each transcript, the bits sent by site $`i`$ impose constraints on its record alone, since the earlier public bits on that path are fixed. Intersect them, including constraints from repeated turns. Thus the leaf is a product of sets, its conditional probability is $`\prod_i p_i`$ for the individual side probabilities $`p_i`$, and its posterior is a product. Ignore null leaves. Denote the complete refined label by $`L`$.

Write

```math
m_i=\mathbb E[A_i\mid L],\qquad
v_i=1-\left|\mathbb E[e^{i\omega_0 A_i}\mid L]\right|^2.
```

At every continuous site there is a constant $`D`$, independent of the tree and of $`n`$, such that

```math
p_i\le D\sqrt{v_i}.
```

To see this, condition temporarily on exactly $`k\ge1`$ flips. Their ordered times have constant density $`k!/T^k`$ on the ordered simplex. Holding all times after the first fixed, the exposure is affine in the first with slope two. Integrating over the remaining simplex bounds its density by $`k/(2T)`$. The count has finite mean under either parity conditioned on at least one flip. Mixing over that count therefore gives a bounded density. Wrapping the nominal phase onto the circle preserves bounded density since $`\omega_0\ne0`$ and $`|A_i|\le T`$.

For a posterior unit phasor with mean $`z`$, the expected squared chord distance to its mean direction is $`2(1-|z|)\le2v_i`$. Use any direction when the mean is zero. At least half the posterior mass lies within chord radius $`2\sqrt{v_i}`$. This arc has length at most $`2\pi\sqrt{v_i}`$. The prior mass of the arc bounds $`p_i/2`$ even if the selected set depends on other details of the path. This proves the inequality.

Let $`K_r`$ count continuous sites with $`p_i\lt r`$ for $`0\lt r\lt1`$. A leaf with at least $`k`$ such sites has conditional probability at most $`r^k`$. For every fixed flag vector there are at most $`2^B`$ leaves. Consequently

```math
\Pr(K_r\ge k)\le\min\{1,2^B r^k\},
\qquad K_r\le\sum_i C_i.
```

The flags cost no extra factor in this bound because the same estimate holds before averaging over them.

## A purification with a tunable mean

A residual phase can be represented in an unobserved environment. We use the [purification method](../references/RELATED_WORK.md) to trade uncertainty in that environment against coherent accumulation on the probes. This is a mathematical upper bound and does not equip the receiver with a quantum record.

At one site, omit the index. In the space of square-integrable functions of its posterior record, the unit vectors for computational signs $`s=\pm1`$ are

```math
\chi_s(a)=e^{-is\omega_0 a/2},\qquad
\rho_s=|\chi_s\rangle\langle\chi_s|.
```

Here $`a`$ is the exposure of the record. At frequency $`\omega`$ use the corresponding phase with $`\omega`$ replacing $`\omega_0`$. Attach this environment vector coherently to each sign. Tracing it out gives the conditional random phase channel by the overlap formula.

For a real offset $`\delta`$, apply to the environment the unitary $`e^{i(\omega-\omega_0)h}`$ with

```math
h=\frac{\delta}{2v}(\rho_+-\rho_-).
```

Use zero offset and the zero operator when $`v=0`$. The two projectors have squared overlap $`1-v`$, so their difference squared is $`v`$ times the projector onto their span when $`v\gt0`$. Thus

```math
\langle h\rangle_s=s\delta/2,\qquad
\langle h^2\rangle_s=\delta^2/(4v).
```

For zero offset all ratios involving that offset are defined to be zero, including at zero dispersion. With $`A`$ the multiplication operator by exposure, the gauged derivative is $`-i(sA/2-h)\chi_s`$. Its parallel component has coefficient $`-is(m-\delta)/2`$. The orthogonal component has norm at most $`(T+|\delta|/\sqrt v)/2`$ by the triangle inequality.

## Keep the same input across leaves

Write a pure probe with reference as a sum over sign strings $`s`$ of computational basis vectors tensored with unnormalized reference vectors. Denote their squared norms by $`w_s`$, which sum to one. The reference vectors need not be orthogonal. Each string retains its own orthogonal sensor label after undoing the flips.

For a fixed string and leaf, distinct one-site orthogonal derivative components are mutually orthogonal because the environment vectors form a product. The parallel components add as scalars. The pure-state information is at most four times the squared norm of the derivative. Discarding the environment cannot increase information, and the label probabilities have zero score. Define

```math
V=\sum_i (T+|\delta_i|/\sqrt{v_i})^2,\qquad
R_s=\sum_i s_i(m_i-\delta_i).
```

For any chosen leaf-dependent offsets the achievable information obeys

```math
F\le \mathbb E V+\sum_s w_s\mathbb E R_s^2
\le \mathbb E V+\max_s\mathbb E R_s^2.
```

The last maximum is **outside** the expectation. The distribution of the classical records is independent of the input and frequency. This placement of the maximum is what prevents a spurious choice of probe on the clean sites.

## Centering and the sharp constant

Use $`\delta_i=\mu C_i/q`$ except on the $`K_r`$ tiny sides, where the offset is zero. The density inequality gives $`V=O(n/r^2)`$. Before setting the tiny offsets to zero, the residual for each fixed string is the conditional mean of

```math
\sum_i s_i(A_i-\mu C_i/q).
```

The summands are independent, bounded and centered before the flags and transcript are revealed. Conditional expectation contracts the quadratic mean. Returning the tiny offsets to zero changes the residual by at most $`\mu K_r/q`$. Therefore uniformly over strings

```math
\sqrt{\mathbb E R_s^2}
\le O(\sqrt n)+(\mu/q)\sqrt{\mathbb E K_r^2}.
```

The factor $`1/q`$ is essential. Subtracting only $`\mu C_i`$ leaves drift $`\mu(1-q)`$ per site on the all-positive string. With occurrence and parity alone every side has probability one, so a constant cutoff gives $`F=O(n)`$.

Now take $`r=(\log_2 n)/\sqrt n`$ for large $`n`$. Then $`V=o(n^2)`$. For any $`\epsilon\gt0`$ the leaf bound makes the probability of more than $`(2b+\epsilon)n`$ tiny sites tend to zero. Indeed each such side costs at least half a logarithm minus a double logarithm in negative log probability. The fraction of continuous sites tends to $`q`$. Since both fractions are bounded by one,

```math
\limsup_{n\to\infty}\frac{\sqrt{\mathbb E K_r^2}}{n}
\le\min\{2b,q\}.
```

Substitute into the information bound and divide by the [full-record benchmark](model.md#full-record-benchmark). This proves the upper half of the theorem. The same calculations give the [other budget laws](budgets.md).

[Scientific route](README.md) · [Attainment and detector entanglement](protocols.md)
