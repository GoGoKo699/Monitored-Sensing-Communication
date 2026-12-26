# Finite checks for Poisson flip sensing

[Project overview](../README.md)

Use Python 3.12 in this directory. A failed check raises an exception.

```sh
python -m pip install -r requirements.txt
python run_checks.py
```

## Model

The example uses three sensors, T = 1.25, γT = ln 2 and ω₀T = 4.3. Information about angular frequency has units of time squared. Each dwell of length d applies exp(−iωdZ/2), followed by X at a jump. State 0 has Z eigenvalue +1. The noiseless reference sees no signal.

The path check multiplies matrices and differentiates the product for 72 lists of ordered jump times, including empty lists. It compares both results with signed exposure A and terminal X parity acting after the phase. Seeds 839 and 127 fix the path examples and the input and measurement basis respectively.

Given k positive jumps, the normalized dwell times are uniform on a simplex. The positive dwell fraction u has a beta distribution with parameters ⌊k/2⌋ + 1 and ⌈k/2⌉. The exposure is T(2u − 1). The integration retains the zero-jump atom and counts through 18, leaving probability below 5 × 10⁻²¹. Twelve Gauss–Legendre nodes per bin integrate each of six bins. The matrix exponential of the generator γ(X − I) + iωZ provides a separate check of each parity characteristic function and its derivative at 0, γ, ω₀ and 2ω₀.

## Interactive tree

Site 0 reports whether A ≥ 0. Its reply b selects site 1 + b to compare its exposure with (2b − 1)T/3. That reply c sets the final threshold T(b − 1 + (1 + c)/3) at site 0. The input is entangled with one reference qubit. A fixed orthonormal measurement gives classical Fisher information (FI). The symmetric logarithmic derivative gives quantum Fisher information (QFI).

Summing unobserved flags before computing FI gives the public result. Revealing jump occurrence and parity refines the eight public leaves into 135 positive-probability leaves. The environment calculation applies the two rank-one projectors to weighted phase vectors. It subtracts μ/q for continuous cells with conditional mass at least 0.16 and zero elsewhere. Here μ = E[A] and q is the probability of a jump. The script checks the gauge moments, centering and small-cell counts. The input remains fixed across leaves. Maximization over strings follows averaging.

| Observation or bound | FI | QFI or upper bound |
| --- | ---: | ---: |
| Public transcript and output | 0.12894745 | 1.13930722 |
| Additional flags and output | 0.68804563 | 2.05373543 |
| Purification for fixed input | | 7.35306986 |
| Maximum over strings | | 7.43797922 |
| Triangle inequality bound | | 20.40737623 |

## GHZ readouts

The full-record benchmark E[S²] is 5.84796890 for total exposure S.

- **Local reports.** Three jump flags leave four bits in a seven-bit budget. Each active site uses two bits to identify one of three equal exposure bins. Three active sites cause an abort of probability 0.125. All runs count. Conditional mean reference phases give FI 3.31829902 for the joint transcript and readout. Replacing aborts by fair signs and retaining only the binary outcome gives FI 1.98539879.
- **Central bit.** The reference angle is φ + π/2 with φ = ω₀NT. Multiplying parity by the sign of cos(ω₀S − φ) gives FI 2.10997758, above the phase-averaging guarantee 1.66814729.
- **Entangled monitors.** The angles are ω₀A with one −π/2 offset. Multiplying monitor and sensor parities gives FI 0.65409202. The tilted generator gives FI divided by (kμ)² of 0.248238169 for k = 8 and 0.250000000 to nine decimals for k = 64.

For the last two examples the code sums positive jump counts using modified Bessel functions, splits integrals at bit switches and compares quadrature orders 10 and 14. A centered frequency difference checks both slopes with encoder and angles held fixed. The default absolute and relative tolerances are 2 × 10⁻¹¹, relaxed to 2 × 10⁻⁹ for finite differences and the order comparison. These finite examples do not establish asymptotic limits.
