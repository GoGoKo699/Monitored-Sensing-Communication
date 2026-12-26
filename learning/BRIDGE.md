# A click changes the clock

Start with Francesco Albarelli and Marco G. Genoni, [*A pedagogical introduction to continuously monitored quantum systems and measurement-based feedback*](https://arxiv.org/abs/2312.13214), arXiv:2312.13214v1, 20 December 2023. Read Sections II and III through the photon-counting update. Use Section IV to recognize where an experiment with feedback would depart from this one.

## Turn the counting filter into a spin trajectory

In [Eq. (44), page 6](https://arxiv.org/pdf/2312.13214#page=6) set the jump operator c to the Pauli matrix X and the coupling κ to the flip rate γ. Since X†X is the identity, the count intensity is γ in every state. The unknown frequency enters only in the Hamiltonian ωZ/2. The clicks form a Poisson process even for a spin entangled with a reference.

In [Eq. (46), page 7](https://arxiv.org/pdf/2312.13214#page=7) a count applies X on both sides of the density matrix. Between counts, normalization cancels the scalar loss term. Only the Hamiltonian rotates the spin. Averaging as in Eq. (48) gives the noise term γ(XρX − ρ). Keep the individual trajectories to study communication. We forbid applying feedback to a sensor from its private record, including after the exposure.

## Do the one-click experiment twice

Use one second of interrogation. Start the spin on the positive X axis and consider one click after a quarter of a second. Move the flip to the end using XZX = −Z. The effective signed duration is 0.25 − 0.75 = −0.5 seconds. A click after three quarters gives +0.5 seconds. Both outputs have a final X flip.

Suppose these two records were equally likely. If a protected reference lets us read the sine of the accumulated phase, the two conditional means are opposite. Ignoring the record gives a fair sign for every frequency. Multiplying the sign by the sign of the duration restores a mean of sin(ω/2). At a nominal frequency of π/2 radians per second its derivative is √2/4 and its variance is 1/2. The binary Fisher information is the derivative squared divided by the variance, or 1/4 second squared. This two-point example illustrates the readout. The [actual path law](../science/model.md#signed-exposure) has a continuum of one-click times.

## Move from one clock to many

Put the sensors and one protected reference in a balanced superposition of all zeroes and all ones. The two branches rotate in opposite directions, so their relative phase is ωS where S is the sum of signed durations. The product of X measurements swaps the branches. Turning the reference measurement axis by a quarter turn reads a sine instead of a cosine. A final sensor flip commutes with X and disappears from this statistic.

To maximize the local slope, subtract the nominal angle ω₀S on the reference. Hold it fixed when varying the true frequency. If you know only the sign of the cosine at the nominal point, you can still align many slopes by a sign change. This explains the [central bit](../science/protocols.md#a-single-central-bit). The puzzle begins when no one has S.

## See how the logarithm enters

A hundred independent bin errors with zero conditional means and rms size 0.01 seconds give a sum with rms size 0.1 seconds. A hundred errors each biased upward by 0.01 seconds give a full second of bias. This is why the receiver adds conditional means. To make the total uncertainty vanish for n independent sites, a bin width slightly finer than one over the square root of n suffices. Its index costs about half a logarithm per continuous exposure. Only the fraction q that experienced a flip needs an index.

Could the receiver infer the phase directly from the probes and avoid estimating individual exposures? Here are the two steps that make the [upper bound](../science/converse.md) apply to that possibility.

1. Freeze a public conversation. Each speaker has restricted its own record to a set. The product of their probabilities gives the probability of that conversation. Narrow residual phase at a flipped site requires a small set of possible records. Counting the leaves limits how often this can happen at many sites.
2. Represent a random phase by two environment vectors, one for each spin direction. Their overlap multiplies the spin coherence. Changing the environment basis leaves that overlap intact. A basis that varies with frequency can absorb some of the derivative along each vector. The cost grows as the vectors become nearly parallel. At a deterministic site the vectors coincide up to phase and this method cannot remove the slope.

There is a subtlety about the sites with no clicks. The probe has already been prepared when their locations become known. In the proof, subtract μ/q on each continuous site where the change of basis is affordable. Before excluding the expensive sites, the mean subtraction per sensor is q × μ/q = μ. For any fixed pattern of computational signs, only fluctuations remain. Choosing the signs anew after seeing the flags would invalidate this argument.

## Spend a quarter of the full leading rate

The leading bit cost of full information is (q/2)n log₂ n. At one quarter of that rate, b = q/8. Under a hard cap, a predetermined quarter of the sensors can contribute coherently to leading order. A quarter of the slope yields **one sixteenth** of the information. Under a mean cap, detailed reports can cover the whole array on a quarter of the runs. The public coin tells the receiver which runs these were, so information averages to **one quarter**. These are limiting fractions, with small cost margins handled in the [budget proof](../science/budgets.md#when-only-the-mean-length-is-charged).

The tutorial teaches the conditional dynamics. The public discussion rule, information bounds and comparison with [entangled monitors](../science/protocols.md#one-additional-ghz-state) enter in this project. To distinguish earlier metrology results from these claims, see the [source notes](../references/RELATED_WORK.md).

[Learning guide](README.md) · [Milestones](MILESTONES.md) · [Project overview](../README.md)
