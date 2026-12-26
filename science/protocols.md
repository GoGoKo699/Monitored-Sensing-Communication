# Three ways to use a record

In the [Ramsey model](model.md), the record carries zero information about frequency by itself. It tells the receiver which part of a rapidly oscillating interference fringe has a useful slope. This distinction allows very short reports.

## A single central bit

Use the reference-assisted GHZ readout with conditional mean $`\sin(\omega S-\phi)`$. The processor already has the whole record. It sends

```math
Y=\mathrm{sign}\cos(\omega_0 S-\phi).
```

Take the sign of zero to be one. Multiply the measured parity by this sign. Holding the encoding fixed, the slope of the mean at the operating point is

```math
d(\phi)=\mathbb E[S\,|\cos(\omega_0 S-\phi)|].
```

Averaging the angle over one turn gives $`2n\mu/\pi`$. A fixed angle with at least this slope exists. Equivalently one can use an independent shared uniform angle each trial and discard the angle after multiplying. Thus the information from one bit obeys

```math
F_{\rm central}(n,1)\ge 4 n^2\mu^2/\pi^2 .
```

This finite guarantee holds even when the distribution includes paths with negative exposure. It gives at least 40.5% of the leading full-record term. We do not determine the optimal one-bit coefficient. With zero bits only linear information is possible, as shown below.

## Classical collection at the sharp rate

Let $`B/(n\log_2 n)\to b\gt0`$. Select a fraction $`0\lt f\lt\min\{1,2b/q\}`$ in advance. Prepare a GHZ superposition on $`k=\lfloor fn\rfloor`$ designated sensors and one noiseless reference. Write $`S_k`$ for the sum of their exposures.

1. Send one occurrence bit per selected site. Choose a small fixed $`\epsilon\gt0`$ with $`f(q+\epsilon)/2\lt b`$. If the count exceeds $`(q+\epsilon)k`$, stop and return an independent fair sign. Everyone can infer this branch from the prefix.
2. Each selected monitor with a flip reports the index of the equal-width bin containing its exposure in $`[-T,T]`$. Use $`M=\lceil\sqrt n\log_2 n\rceil`$ bins. The others have known exposure $`T`$. No parity reports are needed.
3. Sum the conditional means of the selected exposures to obtain $`\widehat S_k`$. Use the [reference quadrature](model.md#full-record-benchmark) with $`\phi=\omega_0\widehat S_k`$.

The hard cost is at most $`k+(q+\epsilon)k\lceil\log_2 M\rceil`$, within budget for all large $`n`$. Each mean can be evaluated from the known Poisson law. At fixed positive count $`j`$ the normalized intervals between ordered flips are uniform on a simplex. Summing alternating intervals gives the positive dwell fraction a beta law with parameters $`\lfloor j/2\rfloor+1`$ and $`\lceil j/2\rceil`$. Mix over the nonzero counts and restrict to the reported bin. The [finite checks](../verification/README.md) give a numerical example.

Let $`G`$ denote the branch that sends the bins. Its probability tends to one by the law of large numbers. On each successful transcript the remaining exposures are independent. Their conditional variances add, giving

```math
\mathbb E[(S_k-\widehat S_k)^2\mid L]
\le kT^2/M^2=o(1).
```

The conditional mean matters here. A deterministic sum of worst-case bin errors could grow with the array. Differentiation of the signed output mean gives

```math
\mathbb E[\mathrm{1}_G S_k\cos(\omega_0(S_k-\widehat S_k))]
=k\mu+o(n).
```

Indeed the difference from $`k\mu`$ in absolute value is at most $`kT`$ times the abort probability plus $`kT\omega_0^2/2`$ times the mean squared error on successful trials weighted by their probability. Squaring the slope gives a limiting fraction at least $`f^2`$. Taking the supremum over the fixed fractions proves the lower half of the [classical theorem](converse.md), including at the saturation boundary. At zero normalized budget the upper bound alone settles the fraction. Supercritical budgets may ignore any extra bits.

## One additional GHZ state

Prepare an ordinary GHZ on $`k`$ sensors and a separate GHZ on $`k`$ monitor qubits. There is no entanglement between the two arrays. Measure sensor $`X`$ parity, called $`X_{\rm out}`$. Each monitor measures its own equatorial observable at angle $`\omega_0 A_i`$, with one designated monitor subtracting $`\pi/2`$. Each sends one sign. Write $`Y`$ for their product.

On a balanced GHZ state, the product of equatorial observables exchanges the two branches with phases of opposite sign, giving the cosine of the sum of angles. Thus for a given set of exposures

```math
\mathbb E[X_{\rm out}\mid A]=\cos(\omega S_k),
\qquad
\mathbb E[Y\mid A]=\sin(\omega_0 S_k).
```

The two parities are conditionally independent. The receiver multiplies them. The derivative of the mean is

```math
-\mathbb E[S_k\sin^2(\omega_0 S_k)]
=-k\mu/2+o(k).
```

To verify the remainder, let $`z=\mathbb E e^{2i\omega_0 A_1}`$. Its modulus is strictly below one because single-flip records have positive probability and continuous exposure. Independence gives

```math
\mathbb E[S_k e^{2i\omega_0 S_k}]
=k\,\mathbb E[A_1 e^{2i\omega_0 A_1}]z^{k-1}.
```

The output mean itself tends to zero by the same calculation without the exposure weight. The Fisher information of this binary statistic is asymptotic to $`k^2\mu^2/4`$. Taking $`k=n`$ uses one additional entangled qubit and one classical report bit per site and retains one quarter of the full information asymptotically. This is an achieved coefficient. No optimality is claimed for that coefficient.

## Why even entangled monitors must speak

**Theorem.** With arbitrary prior entanglement confined to the monitors and a hard cap of $`B`$ public bits, the optimum obeys

```math
F_{\rm assist}(n,B)=\Theta(n+\min\{B,n\}^2).
```

For the upper bound consider a fixed transcript and the set of monitors that spoke along that path. Its size is at most $`B`$. A silent monitor may have acted locally, even in response to every prefix. Summing its unreported outcomes leaves a trace-preserving map. With the transcript fixed the local instruments at different sites commute as maps on different factors. Composing each site's maps in chronological order, the trace of the joint branch equals the expectation of a tensor product of local effects in the initial monitor state. At a silent site that effect is the identity. This argument uses a public next-speaker rule, so failure to speak has no private meaning.

Consequently the likelihood of this transcript depends only on the histories of speakers. Reveal those histories to the receiver for an upper bound. Silent histories remain independent with their original distributions and are independent of the revealed histories at this leaf. Reveal just the final parity at each silent site as well. Conditional on either parity, a silent exposure contains a continuous component, from one or two flips. The two values of $`v`$ in the [purification bound](converse.md#a-purification-with-a-tunable-mean) are therefore strictly positive constants.

Undo final flips, set $`\delta_i=m_i`$ at silent sites, and use zero offsets for the now deterministic speaking sites. The squared derivative costs sum to $`O(n)`$ and the parallel sum has absolute value at most $`BT`$. This gives $`O(n+B^2)`$, also capped by the full-record bound. The zero-bit case applies to an uncommunicative central processor too.

For the lower bound use the two GHZ arrays on $`\min\{B,n\}`$ sites when this number grows and the [product baseline](budgets.md#linear-information-without-reports) otherwise. Taking the better strategy suffices since the maximum is at least half the sum.

[Scientific route](README.md) · [Other budgets and physical boundaries](budgets.md)
