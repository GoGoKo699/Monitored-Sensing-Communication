# What information crosses the detector boundary?

A flip in the first tenth of a Ramsey interrogation reverses the signal for most of the run. A flip in the last tenth has the same final syndrome and almost the opposite effect on the phase. How many bits must leave the monitors to make the phase useful?

## Experiment

There are $`n`$ sensing qubits. The unknown angular frequency is $`\omega`$. For a fixed time $`T\gt0`$ the Hamiltonian is $`H_\omega=(\omega/2)\sum_i Z_i`$. At each site an independent Poisson process of known rate $`\gamma\gt0`$ applies instantaneous Pauli $`X`$ flips. The noise term in the master equation is

```math
\gamma\sum_i (X_i\rho X_i-\rho).
```

The experiment supplies the **classical jump unraveling** of this equation. Each local monitor observes the exact times at its site. A different measurement of the environment can give a different statistical experiment.

1. Prepare any joint probe and any finite noiseless reference before the jumps. No sensor controls or measurements occur during exposure.
2. Process the records without touching the probes. In a distributed protocol one monitor owns each history. A binary public tree selects the next speaker or stops from the public prefix and prearranged randomness. Each written bit is available to all monitors and the receiver. Maximum depth is $`B`$. Private coins and shared randomness independent of the experiment are allowed. Timing, silence and speaker choice cannot carry uncharged data.
3. Measure the quantum outputs jointly with the reference using the transcript. The receiver gets no other record information. There is no reverse channel from any probe measurement to a monitor. Any record-dependent choice of sensor gate or readout must use only information conveyed through the transcript.

In the **central** comparison one processor is given all records together, and only its output is counted. In the **assisted** comparison local monitors may initially share a quantum state independent of the sensors and their reference. They may use local quantum instruments and the same public bits. All monitor quantum systems stay with the monitors. Neither quantum messages nor entanglement with the receiver are supplied.

The objective is the supremum of classical Fisher information at a fixed $`\omega_0\ne0`$, over protocols and terminal measurements. Design choices may depend on that nominal value and are held fixed when differentiating. We use ordinary local scores on positive-probability outcomes. The one-parameter SLD quantum Fisher information bounds every such readout. All trials count, including communication overflow. State preparation, local processing, time resolution, phase alignment and the quantum receiver are ideal resources.

## Signed exposure

Write $`N_i(t)`$ for the count by time $`t`$, and put

```math
A_i=\int_0^T(-1)^{N_i(t)}\,dt,
\qquad S=\sum_i A_i .
```

Moving each flip to the output reverses the sign of every subsequent rotation because $`XZX=-Z`$. The resulting unitary, with factors acting from right to left, is

```math
U_i=X_i^{N_i(T)}e^{-i\omega A_i Z_i/2}.
```

A single flip at time $`t`$ gives $`A_i=2t-T`$. A sensor with no flips gives exactly $`T`$. Let $`C_i`$ indicate at least one flip. Then

```math
q=\Pr(C_i=1)=1-e^{-\gamma T},
\qquad
\mu=\mathbb E A_i=\frac{1-e^{-2\gamma T}}{2\gamma}.
```

Indeed the Poisson parity has mean $`e^{-2\gamma t}`$. The product of the parities at two times has mean $`e^{-2\gamma|t-s|}`$ by independent increments. Integration gives

```math
\mathbb E A_i^2
=\frac{T}{\gamma}-\frac{1-e^{-2\gamma T}}{2\gamma^2}.
```

## Full-record benchmark

The exact optimum with the complete classical record is

```math
F_{\rm full}=\mathbb E S^2
=n^2\mu^2+n\,\mathrm{Var}(A_1).
```

This is the zero-control benchmark in [prior work](../references/RELATED_WORK.md). Purify the input, giving the extra system to the receiver. The record law is independent of frequency. For a fixed record the pure-state quantum Fisher information is the input variance of $`\sum_i A_i Z_i`$. Bound it by the second moment, then average. Every off-diagonal weight $`\mathbb E[A_i A_j]=\mu^2`$ is nonnegative and $`\langle Z_i Z_j\rangle\le1`$. The GHZ state, a balanced superposition of all zeroes and all ones, saturates all pair bounds and has zero mean generator for every path.

For an explicit readout include one protected qubit in this superposition. Measure $`X`$ on the sensors and an equatorial observable on the reference. The product of signs can have conditional mean $`\sin(\omega S-\phi)`$ for any chosen angle $`\phi`$. Indeed, $`X\cos\theta+Y\sin\theta`$ on the reference gives $`\cos(\omega S-\theta)`$, so choose $`\theta=\phi+\pi/2`$. Final flips commute with the sensor measurements. With $`\phi=\omega_0 S`$, the conditional mean vanishes and its derivative is $`S`$. The same receiver can use an estimate of the angle instead.

Throughout, a bounded statistic $`|W|\le1`$ with mean derivative $`d`$ gives information at least $`d^2`$. This follows from its covariance with the score and Cauchy–Schwarz, since its variance is at most one.

[Scientific route](README.md) · [Project overview](../README.md)
