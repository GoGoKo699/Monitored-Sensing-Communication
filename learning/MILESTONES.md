# From a single flip to the communication law

[Learning guide](README.md) · [Tutorial bridge](BRIDGE.md)

The first 12 milestones build the full-record benchmark from the motion of one spin. The next 18 follow what survives when monitors must report their data. This second phase takes more space because designing a successful readout and ruling out every cheaper strategy require different arguments. Each phase ends by assembling the preceding ideas into a prediction.

The equation numbers below refer to [Albarelli and Genoni, Sections II–IV](https://arxiv.org/pdf/2312.13214). The [bridge](BRIDGE.md) explains the rate conventions. Each question is a task to try before opening the linked derivation.

## Phase one · Background

### M01 · What does a Ramsey sensor measure?

Start with a balanced superposition of the two Z eigenstates. Show that evolution for time t changes their relative phase by ωt. This identifies the clock that a flip will interrupt.

*Starting point* · [Experiment](../science/model.md#experiment)

### M02 · Can the time of a click reveal the frequency?

Put the jump operator c = X and the tutorial rate κ = γ in Eq. (44). Since X†X = I, the click probability to first order is γ dt for every input. The record can help even though its own frequency score vanishes.

*Uses M01* · [Tutorial bridge](BRIDGE.md) · [Eq. (44)](https://arxiv.org/pdf/2312.13214#page=6)

### M03 · What happens between clicks?

Specialize Eq. (46) to X. Check that normalization cancels the extra drift, leaving Hamiltonian motion between clicks and ρ → XρX at a click. This gives a recipe for reconstructing one trajectory.

*Uses M01, M02* · [Tutorial bridge](BRIDGE.md) · [Eq. (46)](https://arxiv.org/pdf/2312.13214#page=7)

### M04 · What does averaging erase?

Average the click and no-click updates to obtain the noise term γ(XρX − ρ) in Eq. (48). Explain why a master equation alone leaves open which environmental measurements supply the receiver with a record.

*Uses M02, M03* · [Eq. (48)](https://arxiv.org/pdf/2312.13214#page=7) · [Experiment](../science/model.md#experiment)

### M05 · How can two identical flip counts give opposite phases?

Move a single X to the output using XZX = −Z. For flips at T/4 and 3T/4, find signed exposures −T/2 and T/2. This isolates the information lost by sending only the final parity.

*Uses M01, M03* · [Signed exposure](../science/model.md#signed-exposure)

### M06 · Which two numbers determine the final unitary?

Alternate the signs of successive dwell times and sum them to get A. Multiply the original time-ordered matrices for two or three jumps to check that the final X parity acts after the phase rotation. This reduces a time series to a tractable channel.

*Uses M05* · [Path identity](../science/model.md#signed-exposure) · [Matrix checks](../verification/README.md#model)

### M07 · Which exposures need no further precision?

Calculate the no-flip mass exp(−γT) at A = T. Condition on one flip and show that A is uniform on [−T,T]. The probability q = 1 − exp(−γT) of any flip will set the fraction of sites needing finer reports.

*Uses M02, M06* · [Exposure law](../science/model.md#signed-exposure) · [Dwell intervals](../verification/README.md#model)

### M08 · Why does the average clock still run forward?

Compute the parity mean exp(−2γt) and integrate it to get μ = E[A] > 0. Use independent increments between two times to recover E[A²]. The mean and variance will contribute different powers of the array size.

*Uses M02, M06* · [Exposure moments](../science/model.md#signed-exposure)

### M09 · How much information can one sign carry?

For a binary outcome of mean m, derive the local Fisher information m′²/(1 − m²) when both signs occur. At m = 0 only the slope matters. Keep the apparatus fixed while differentiating so its settings cannot supply a fictitious signal.

*Uses M01, M04* · [Local criterion](../science/model.md#experiment) · [Slope bound](../science/model.md#full-record-benchmark)

### M10 · How can many phases appear in a single parity?

Apply the rotations to the two branches of a GHZ state. Show that sensor X measurements ignore terminal flips and an equatorial reference measurement gives parity mean sin(ωS − φ), with S the sum of exposures. A single adjustable angle now sets the slope.

*Uses M06, M09* · [Reference readout](../science/model.md#full-record-benchmark)

### M11 · Could a different probe use the full record better?

Bound the conditional generator variance by its second moment. Average with a fixed input and use E[AᵢAⱼ] = μ² for distinct sites. A GHZ state simultaneously saturates every pair bound, giving a common benchmark for all probes.

*Uses M08, M10* · [Optimality argument](../science/model.md#full-record-benchmark)

### M12 · What is the value of perfect monitoring?

Combine the zero score of the marks with the conditional slope S at φ = ω₀S. Derive F_full = E[S²] = n²μ² + n Var(A). Explain why the same clock has a linear fluctuation term and a quadratic coherent term. The reporting problem is to preserve a positive fraction of the latter.

*Uses M02, M07–M11* · [Full-record benchmark](../science/model.md#full-record-benchmark) · [Prior results](../references/RELATED_WORK.md#what-the-full-record-buys)

## Phase two · Narrative

### M13 · What can a single site recover without a message?

Pair one sensor with a protected qubit and separate the even and odd subspaces. Check that when the real derivative of the even coherence vanishes at nonzero frequency, its imaginary derivative survives. Independent pairs therefore supply a linear baseline.

*Uses M06, M09, M12* · [Zero-report readout](../science/budgets.md#linear-information-without-reports)

### M14 · Why is one bit useful after central collection?

Multiply the parity by the sign of cos(ω₀S − φ). Average its slope over φ to obtain 2nμ/π, keeping the sign of S in the calculation. This guarantees at least 4/π² of the leading term and exposes the resource supplied for free by central collection.

*Uses M09, M10, M12* · [Central bit](../science/protocols.md#a-single-central-bit) · [Numerical example](../verification/README.md#ghz-readouts)

### M15 · How does a local monitor decide whether to send a bin?

Select a fraction f of sites before exposure and have each report whether it flipped. Calculate a public stopping threshold from the remaining bits. In the three-site example, explain why all three flipping forces an abort with probability 1/8. This enforces the cap on every run.

*Uses M07, M12* · [Classical protocol](../science/protocols.md#classical-collection-at-the-sharp-rate) · [Seven-bit example](../verification/README.md#ghz-readouts)

### M16 · Why can the receiver add estimates without accumulating a large bias?

Replace each reported bin by its conditional mean exposure. Prove that for k selected sites and M equal bins the conditional variance of the sum is at most kT²/M². Conditional independence turns a bound on individual errors into control of the total phase.

*Uses M06, M15* · [Bin estimates](../science/protocols.md#classical-collection-at-the-sharp-rate)

### M17 · How much information does the selected block retain?

Take M near √n log₂ n. Show that the mean squared phase error and the abort probability vanish. With fair signs on aborts, the slope approaches fnμ to leading order. The block earns fraction f² at a leading cost of fq n log₂ n / 2 bits.

*Uses M09, M12, M15, M16* · [Attainability](../science/protocols.md#classical-collection-at-the-sharp-rate)

### M18 · Can interaction couple the hidden records at a fixed transcript?

Fix the random coins, occurrence flags and terminal parities. Follow one path through a tree that asks the same monitor twice. Intersect that monitor’s two constraints to show the leaf is a product of local sets. Its conditional probability factors into side probabilities pᵢ.

*Uses M04, M07, M15* · [Leaf geometry](../science/converse.md#how-much-a-leaf-can-resolve) · [Interactive example](../verification/README.md#interactive-tree)

### M19 · What does a sharply known phase cost at one site?

On a site with a flip, vary the first jump time to bound the exposure density. Wrap the phase at fixed ω₀ ≠ 0. For v = 1 − |E[exp(iω₀A) given the leaf]|², put half the conditional mass in a short arc to obtain p ≤ D√v. High phase precision forces a small set.

*Uses M05, M07, M18* · [Density and arc argument](../science/converse.md#how-much-a-leaf-can-resolve)

### M20 · How many sites can have tiny conditional sets?

Let K count sites with at least one flip and pᵢ < r. Multiply side probabilities and count at most 2ᴮ leaves to get Pr(K ≥ k) ≤ 2ᴮ rᵏ. Explain why conditioning on the flags first avoids paying for every possible flag vector. This bounds frequent high-resolution outcomes.

*Uses M18, M19* · [Leaf count](../science/converse.md#how-much-a-leaf-can-resolve)

### M21 · How do unresolved phases affect an arbitrary input?

Attach one environment vector to each Z eigenvalue and compute the overlap. Tracing out the environment reproduces the conditional phase channel. Giving access to a purification can only raise the available information, so this construction bounds even probes unlike GHZ states.

*Uses M06, M11, M19* · [Conditional purification](../science/converse.md#a-purification-with-a-tunable-mean)

### M22 · What can a change of environment basis accomplish?

Use the difference of the two environment projectors to replace m by m − δ in the parallel derivative. Check the second moment δ²/(4v) for v > 0 and set δ = 0 for deterministic sites. A large cost for a fixed nonzero offset requires a small set, though a small set may still contain widely separated phases.

*Uses M19–M21* · [Environment rotation](../science/converse.md#a-purification-with-a-tunable-mean)

### M23 · Why must averaging precede maximization?

Separate the parallel and orthogonal parts of the derivative for each sign string. Keep its input weight fixed across leaves, even with a reference. Moving the maximum inside the average would let a probe target the clean sites after seeing their flags.

*Uses M11, M18, M22* · [Common input](../science/converse.md#keep-the-same-input-across-leaves) · [Finite bounds](../verification/README.md#interactive-tree)

### M24 · Why subtract μ/q rather than μ on flipped sites?

Let C indicate any flip. Verify that A − μC/q is centered before conditioning, while A − μC has mean μ(1 − q). Use contraction of the quadratic mean, then turn off the offset on the K tiny sets. Only those exceptions can contribute a macroscopic residual.

*Uses M07, M08, M20, M23* · [Centering](../science/converse.md#centering-and-the-sharp-constant)

### M25 · Where does the sharp classical curve come from?

Choose r = (log₂ n)/√n. Show that the environment cost is subquadratic and K/n has limiting quadratic mean at most min(q, 2b) for B/(n log₂ n) → b. Match the resulting upper fraction min(1, 2b/q)² to the selected-block protocol, including saturation.

*Uses M12, M17, M20, M24* · [Sharp bound](../science/converse.md#centering-and-the-sharp-constant) · [Matching construction](../science/protocols.md#classical-collection-at-the-sharp-rate)

### M26 · What remains below the quadratic threshold?

Use a cutoff depending on B and separate moderate from tiny sets. Match the upper order with a block of size proportional to min(n, B/log₂(B + 2)) or the product baseline. This explains why a vanishing full-record fraction can still beat linear information.

*Uses M13, M17, M24, M25* · [All hard budgets](../science/budgets.md#every-hard-budget)

### M27 · What changes when only the average length matters?

Bound the expected number of tiny sets by the entropy of a prefix code. Compare with a public coin that sometimes funds the whole array. Retaining the coin makes information average over trials, changing the fraction to min(1, 2b/q) without discarding failures.

*Uses M18, M20, M24, M25* · [Mean length](../science/budgets.md#when-only-the-mean-length-is-charged)

### M28 · Can separated monitors sum phases without exchanging angles?

Give the monitors their own GHZ state and shift one measurement angle by −π/2. Show that their parity and the sensor parity are independent given the exposures, then multiply them. Use the decaying second harmonic to derive slope −nμ/2 + o(n). One report per site achieves a quarter of the leading information.

*Uses M07, M09, M10, M14* · [Two GHZ arrays](../science/protocols.md#one-additional-ghz-state) · [Finite ratios](../verification/README.md#ghz-readouts)

### M29 · Can silent entangled monitors help the receiver?

Fix a public transcript and sum each silent monitor’s private outcomes. Its effect is the identity. Reveal the speakers’ histories and cancel the remaining mean generators using the parity-conditioned channels. At most B speakers give an O(n + B²) bound, so quadratic information requires linear communication.

*Uses M13, M18, M22, M23, M28* · [No-signalling argument](../science/protocols.md#why-even-entangled-monitors-must-speak)

### M30 · Which resource explains the advantage?

Set q = 1/2 and b = 1/8. Predict the limiting fractions of full information under classical reporting. Check that the hard cap gives a quarter and the mean cap gives half. Explain why n hard bits give a vanishing classical fraction yet suffice for a quarter with entangled monitors. Identify the free collection behind the central bit and show how zero detuning or a local correction gate changes the experiment.

*Uses M12–M14, M25–M29* · [Access rules](../science/model.md#experiment) · [Physical limits](../science/budgets.md#what-would-break-the-comparison) · [Finite checks](../verification/README.md#ghz-readouts)
