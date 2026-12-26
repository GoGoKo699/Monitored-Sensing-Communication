# Communication costs of monitored quantum sensing

**How much must detectors tell a quantum sensor's receiver?** A single bit can preserve quadratic sensitivity if one processor already knows every flip time. When the same times sit at separate detectors, even an interactive classical network needs order $`n\log n`$ bits. Giving the detectors their own entangled state brings the cost down to one bit per detector.

The task is local frequency estimation with $`n`$ Ramsey sensing qubits, fixed duration $`T`$, independent transverse flips of rate $`\gamma`$ and a fixed nonzero operating frequency. Each flip reverses the direction of phase accumulation. The flip times themselves say nothing about the frequency. They reveal which way the interference fringe is moving.

## What changes with the detector arrangement?

The table gives the cost of retaining a positive fraction of the information available with all time stamps. All three arrangements allow entangled sensing probes, noiseless references and a joint terminal measurement.

| Access to the records | Bits per run | A protocol and its guarantee |
|---|---:|---|
| [One processor with all times](science/protocols.md#a-single-central-bit) | 1 output bit | Send the sign of a cosine. Retain at least 40.5% of the leading information. |
| [Separate classical monitors](science/converse.md) | Θ(n log n) | Report which sensors flipped and quantize only their signed exposure. The limiting information fraction is sharp. |
| [Separate monitors sharing another GHZ state](science/protocols.md#one-additional-ghz-state) | Θ(n) | Multiply their reported signs and the sensor parity. One bit each attains 25% asymptotically. |

The percentages are achievable guarantees. The central processor gets aggregation for free. In the other arrangements every exchanged or outgoing bit counts. The monitors cannot operate on the sensors or select local sensor readouts using private time stamps. The [model](science/model.md) spells out what is supplied.

## The price of keeping half the information

Let $`q=1-e^{-\gamma T}`$ be the probability that a sensor flips at least once, and suppose $`B/(n\log_2 n)\to b`$. With a hard cap of $`B`$ bits, the optimum classical fraction satisfies

```math
\frac{F_{\rm cl}}{F_{\rm full}}
\longrightarrow \min\{1,2b/q\}^2.
```

For example, if half the sensors flip on average, the leading bit budget for half the information is $`n\log_2 n/(4\sqrt{2})`$. Permitting the same cost **on average** changes the fraction to $`\min\{1,2b/q\}`$. Now half the information costs only $`n\log_2 n/8`$ to leading order. A public coin can select which runs get a detailed report.

Why does the hard cap produce a square? The useful number of accurately reported exposures grows linearly with the budget. A GHZ probe on a predetermined group converts its size into a squared phase slope. The difficult step is [ruling out a better probe](science/converse.md#keep-the-same-input-across-leaves), including one whose readout exploits whichever sites happened to avoid flips.

## Read and reproduce

- [Scientific account](science/README.md) links the model, proof, protocols and [budget comparisons](science/budgets.md).
- [Learning route](learning/README.md) connects a tutorial on continuous monitoring to this experiment with a [worked bridge](learning/BRIDGE.md) and [30 milestones](learning/MILESTONES.md).
- [Related work](references/RELATED_WORK.md) distinguishes full monitoring, terminal compression and distributed phase computations. [BibTeX](references/references.bib) gives the sources.
- [Numerical checks](verification/README.md) compare time-ordered evolutions, an interactive tree, purification bounds and parity readouts. The statements about scaling follow from the proofs.
- [Reading guide](llms.txt) maps questions to source files.

Run from the repository root with Python 3.12 in a fresh environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r verification/requirements.txt
python verification/run_checks.py
```

The results concern local Fisher information. They do not establish global frequency accuracy, tolerance to missed detections or the cost of preparing an auxiliary GHZ state. At zero nominal frequency the communication threshold disappears.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
