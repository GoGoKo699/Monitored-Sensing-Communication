# What the monitors must communicate

[Overview](../README.md) · [Model and proofs](../science/README.md) · [BibTeX](references.bib)

A central monitor can use one bit to tell the receiver which sign to apply to a parity outcome. When each monitor sees only its own time stamps, retaining some fixed positive fraction of the full local Fisher information costs order n log n classical bits. An independent GHZ state shared by the monitors reduces the cost to order n bits. These bounds allow any probe and joint readout, including strategies that never compute a prescribed sign.

## What the full record buys

[Albarelli, Rossi, Tamascelli and Genoni, Sec. 3.2, Eq. (19)](https://arxiv.org/pdf/1803.05891#page=6) give the ultimate information for a GHZ probe under transverse noise. With κ = 2γ, their expression is n²μ² + n Var(A), where A is one sensor’s integrated sign and μ = E[A]. They checked saturation by ideal photodetection numerically through 14 sensors. The [exact zero-action benchmark](https://github.com/GoGoKo699/Quantum-Feedback-Budget-Metrology/blob/d624d1522eb742b364f7ce6e3ac2abffb918dd1e/science/fisher-bound.md#exact-zero-action-benchmark) proves optimality over inputs with all marks available. Its homogeneous, unit-weight case supplies the denominator here. Zero physical control there still allows the receiver to see every time stamp. Zero communication here hides them all.

[Ma, Pang, Chen and Yang, Eq. (9)](https://arxiv.org/pdf/1807.09543#page=4) separate information in the trajectory probabilities from the average information in the conditional states. Here the Poisson probabilities are independent of the frequency. The marks help by identifying how much phase the probes accumulated. For an introduction to jumps, conditional dynamics and feedback, see [Albarelli and Genoni, arXiv:2312.13214v1](https://arxiv.org/abs/2312.13214v1).

## Compression after collection

[Sheng, Supplement S3.A, Theorem S5, Eq. (S86)](https://arxiv.org/pdf/2608.02333v2#page=14) finds the optimum [M sin(π/M) / π]² for M labels in a uniform planar-axis model. Two labels give 4/π². The same constant appears here as a lower bound on the information from one central bit, in units of n²μ². Averaging over a reference angle gives this guarantee even when the exposure distribution has an atom. It does not establish one-bit optimality for Poisson sensing. Counting labels after collection leaves the cost of gathering local records unspecified.

## Distributed phase sums

- [Buhrman, van Dam, Høyer and Tapp](https://arxiv.org/abs/quant-ph/9710054) already separate order n log n classical bits from n bits with shared entanglement for a discrete sum with a promise on its inputs. Local rotations on a shared GHZ state add the phases. Here a second GHZ state belongs to the monitors alone.
- [Trojek et al., problem B](https://arxiv.org/pdf/quant-ph/0502066#page=1) ask for the sign of the cosine of a sum under a specially weighted input law. Their protocol transmits a qubit. The monitors here may send only classical bits.
- [Buhrman, Høyer, Röhrig and Massar](https://arxiv.org/abs/quant-ph/0410139) obtain an Ω(n log n) classical simulation bound at unit detection efficiency for specific GHZ correlations, allowing error. [Brassard, Devroye and Gravel](https://doi.org/10.4230/LIPIcs.TQC.2014.7) give an exact equatorial simulation with O(n log n) expected communication. A simulation bound alone cannot rule out another probe or observable that retains sensitivity within a smaller worst-case budget.

## Why the converse needs a common probe

The [purification bound of Escher et al.](https://arxiv.org/pdf/1207.3307#page=2) allows a parameter-dependent change of environment basis. [Demkowicz-Dobrzański, Kołodyński and Guţă, Eqs. (8)–(13)](https://arxiv.org/pdf/1201.3940#page=4) use this freedom to bound information with a noiseless reference.

With random coins fixed, each classical transcript restricts the independent histories to a product set. The proof chooses an environment rotation for each conditional distribution, then averages the bound **before** maximizing over inputs. Otherwise the probe could be chosen after learning which sensors never flipped. Centering the residual phase and counting unusually small sets yield the limiting fraction min(1, 2b/q)² when the worst-case bit budget satisfies B/(n log₂ n) → b. Here q = 1 − exp(−γT) is the probability that one sensor flips at least once. This statement assumes fixed nonzero nominal frequency and passive interrogation. With entangled monitors the product argument can fail. No-signalling instead limits which records can affect a transcript.
