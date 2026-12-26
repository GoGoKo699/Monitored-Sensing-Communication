# Reading the result

The records arrive at different locations, while the probes end up at one receiver. This separation makes the cost of computing a summary a physical resource.

| Read | Question | Main step |
|---|---|---|
| [Model and benchmark](model.md) | What does the receiver gain from knowing every path? | Replace each path by its signed duration and final flip parity. |
| [Classical converse](converse.md) | Could interaction, a different probe or an auxiliary memory beat the cost? | Bound the number of narrowly resolved exposures at each leaf, then average a purification bound for the same input across leaves. |
| [Protocols](protocols.md) | How is each rate achieved? | Compare a sign bit, conditional phase reconstruction and a second GHZ array. The last section proves the assisted lower bound by no-signalling. |
| [Other budgets](budgets.md) | What if the budget is small or only bounded in expectation? | Use the side probabilities at different scales, then compare worst-case length with a public lottery. |

## A guide to the proof

One sensor can have deterministic signed duration if it never flips. The converse first discloses this event, even though a real protocol may have to pay for it. The extra information helps the receiver and isolates the continuous part of the law. The argument estimates how many continuous sites the public transcript can resolve. A centered sum then controls the apparently free coherent contribution from all deterministic sites.

The [central bit](protocols.md#a-single-central-bit) and the [assisted parity](protocols.md#one-additional-ghz-state) show precisely where this argument stops. The records compatible with a single report can be correlated across sites in both arrangements. For the assisted converse the relevant restriction is which monitors actually speak.

For a numerical example, [the three-site tree](../verification/README.md#interactive-tree) revisits the first speaker after another monitor responds. The unobserved flags, their disclosure for the upper bound and the unobserved purification are three distinct levels of information.

[Project overview](../README.md) · [Attribution](../references/RELATED_WORK.md) · [Learning route](../learning/README.md)
