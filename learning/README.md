# Learning to read the communication bound

A detector logs a jump at a precise time. Its time stamp is statistically independent of the unknown frequency. Why would throwing it away cost information? Start by comparing two Ramsey experiments that finish in the same flip sector but wind their phases in opposite directions.

Begin with the [worked bridge](BRIDGE.md) to Francesco Albarelli and Marco G. Genoni's [tutorial on continuous monitoring](https://arxiv.org/abs/2312.13214). The [30 milestones](MILESTONES.md) give a dependency order and source links for working from this example to the complete comparison.

| Part | What you should be able to explain | Detailed account |
|---|---|---|
| M01–M06 | How a count changes the sign of phase accumulation | [Experiment](../science/model.md#experiment) |
| M07–M12 | How the path law and GHZ parity give the exact full-information benchmark | [Benchmark](../science/model.md#full-record-benchmark) |
| M13–M17 | How one central decision or many coarse reports preserve a large slope | [Readouts](../science/protocols.md) |
| M18–M25 | Why even adaptive discussion and a joint readout cannot beat the hard-cap curve | [Converse](../science/converse.md) |
| M26–M27 | How the cost rule affects which trials get detailed reports | [Budgets](../science/budgets.md) |
| M28–M30 | Why a second entangled array changes the cost and what it cannot do | [Assisted protocol](../science/protocols.md#one-additional-ghz-state) |

The first 12 targets assemble the physical benchmark. The remaining 18 need both a construction and an upper bound, followed by a comparison of resource assumptions. The map covers the main argument. For constants, limiting steps and exceptions, follow the links into the proofs.

For a computational route, reproduce the [three-sensor experiment](../verification/README.md) after M12. Revisit its table after M23 and distinguish the two rows available to a receiver with different records from the three mathematical bounds below them.

[Project overview](../README.md) · [Sources and attribution](../references/RELATED_WORK.md)
