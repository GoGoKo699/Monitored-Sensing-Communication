"""Deterministic finite examples for Poisson flips and local frequency estimation."""

from itertools import product
from math import comb, factorial, log

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm, expm_frechet
from scipy.special import i0, i1

T = 1.25
RATE = log(2) / T
OMEGA = 4.3 / T
N = 3
MU = -np.expm1(-2 * RATE * T) / (2 * RATE)
Q = -np.expm1(-RATE * T)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
I = np.eye(2)
SIGNS = np.array(list(product([1, -1], repeat=N)))


def close(a, b, tol=2e-11):
    assert_allclose(a, b, atol=tol, rtol=tol)


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def tensor(factors):
    out = 1
    for factor in factors:
        out = np.kron(out, factor)
    return out


def cat(n):
    state = np.zeros(2**n, complex)
    state[[0, -1]] = 1 / np.sqrt(2)
    return state


def equatorial(theta):
    return np.cos(theta) * X + np.sin(theta) * Y


def evolve(gaps, omega):
    """Time-ordered unitary and its tangent, batched over rows of dwell times."""
    u = np.broadcast_to(I, (len(gaps), 2, 2))
    du = np.zeros_like(u)
    for j, dt in enumerate(gaps.T):
        if j:
            u, du = X @ u, X @ du
        g = -0.5j * dt[:, None, None] * Z
        step = np.cos(omega * dt / 2)[:, None, None] * I + np.sin(
            omega * dt / 2
        )[:, None, None] * (-1j * Z)
        u, du = step @ u, step @ (du + g @ u)
    return u, du


def raw_paths():
    rng = np.random.default_rng(839)
    worst = 0.0
    for trial in range(24):
        unitaries, tangents, exposures = [], [], []
        for site in range(N):
            k = (trial + 3 * site) % 9
            times = np.sort(rng.uniform(0, T, k))
            gaps = np.diff(np.r_[0, times, T])
            a = gaps @ (-1.0) ** np.arange(k + 1)
            u, du = evolve(gaps[None], OMEGA)
            target = (X if k % 2 else I) @ expm(-0.5j * OMEGA * a * Z)
            for actual, expected in [(u[0], target), (du[0], -0.5j * a * target @ Z)]:
                close(actual, expected)
                worst = max(worst, np.max(np.abs(actual - expected)))
            unitaries.append(u[0])
            tangents.append(du[0])
            exposures.append(a)
        s = sum(exposures)
        ket = tensor(unitaries) @ cat(N)
        dot = sum(tensor(unitaries[:j] + [tangents[j]] + unitaries[j + 1:])
                  for j in range(N)) @ cat(N)
        parity = tensor([X] * N)
        close(np.vdot(ket, parity @ ket), np.cos(OMEGA * s))
        close(2 * np.vdot(ket, parity @ dot).real, -s * np.sin(OMEGA * s))
        angles = OMEGA * np.array(exposures)
        angles[0] -= np.pi / 2
        monitor = tensor(map(equatorial, angles))
        close(np.vdot(cat(N), monitor @ cat(N)), np.sin(OMEGA * s))
        phi = 0.37
        protected = tensor(unitaries + [I]) @ cat(N + 1)
        readout = tensor([parity, equatorial(phi + np.pi / 2)])
        close(np.vdot(protected, readout @ protected), np.sin(OMEGA * s - phi))
    print(f"Raw paths    max unitary or tangent error {worst:.2e}")


def tilted(w):
    """Parity-resolved characteristic function and frequency derivative."""
    generator = RATE * (X - I) + 1j * w * Z
    m, dm = expm_frechet(T * generator, 1j * T * Z)
    return m[:, 0], dm[:, 0]


def records():
    """Integrate ordered spacings by grouping even and odd dwell intervals."""
    z, weights = np.polynomial.legendre.leggauss(12)
    # Six bins put every tree boundary at an integration endpoint.
    u = ((np.arange(6)[:, None] + (1 + z) / 2) / 6).ravel()
    weights = np.tile(weights / 12, 6)
    records = []
    for k in range(19):
        mass = np.exp(-RATE * T) * (RATE * T)**k / factorial(k)
        if k == 0:
            w, gaps = np.array([mass]), np.array([[T]])
        else:
            r, s = k // 2 + 1, (k + 1) // 2
            beta_density = k * comb(k - 1, r - 1) * u**(r-1) * (1-u)**(s-1)
            w = mass * weights * beta_density
            # At fixed totals any allocation within each sign gives the same map.
            gaps = np.empty((len(u), k + 1))
            gaps[:, ::2] = T * u[:, None] / r
            gaps[:, 1::2] = T * (1-u[:, None]) / s
        a = gaps @ (-1.0)**np.arange(k+1)
        matrices, derivatives = evolve(gaps, OMEGA)
        records.append((a, w, np.full(len(w), k), matrices, derivatives))
    a, w, counts, matrices, derivatives = map(np.concatenate, zip(*records))
    close(w.sum(), 1)
    close(w @ a, MU)
    close(w @ (a*a), (T - MU) / RATE)
    for omega in [0, RATE, OMEGA, 2 * OMEGA]:
        f, df = tilted(omega)
        for parity in [0, 1]:
            rows = counts % 2 == parity
            values = w[rows] * np.exp(1j * omega * a[rows])
            close(values.sum(), f[parity])
            close(1j * values @ a[rows], df[parity])
    print(f"One site     E[A] {w @ a:.9f}   E[A²] {w @ (a*a):.9f}")
    return a, w, counts, matrices, derivatives


def fisher(rho, drho, basis):
    """Fisher information for a fixed projective readout and the SLD metric."""
    close(rho, rho.conj().T)
    close(drho, drho.conj().T)
    close(np.trace(rho), 1)
    close(np.trace(drho), 0)
    p = np.diag(basis.conj().T @ rho @ basis).real
    dp = np.diag(basis.conj().T @ drho @ basis).real
    require(p.min() > 0, "Zero probability in the specified readout")
    fi = np.sum(dp**2 / p)
    vals, vecs = np.linalg.eigh(rho)
    require(vals.min() > -1e-12, "Negative eigenvalue")
    tangent = vecs.conj().T @ drho @ vecs
    denominator = vals[:, None] + vals[None, :]
    mask = denominator > 1e-12
    close(tangent[~mask], 0)
    qfi = 2 * np.sum(np.abs(tangent[mask])**2 / denominator[mask])
    require(fi <= qfi + 1e-9, "Readout exceeds SLD information")
    return np.array([fi, qfi])


def interactive(data):
    a, weights, k, unitaries, tangents = data
    flags = np.where(k == 0, 0, 1 + k % 2)
    rng = np.random.default_rng(127)
    dim = 2**(N+1)
    state = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    state /= np.linalg.norm(state)
    require(np.linalg.matrix_rank(state.reshape(-1, 2)) == 2, "Unentangled reference")
    rho0 = np.outer(state, state.conj())
    populations = np.sum(np.abs(state.reshape(-1, 2))**2, axis=1)
    basis, _ = np.linalg.qr(rng.normal(size=(dim, dim)) + 1j * rng.normal(size=(dim, dim)))
    threshold = 0.16

    def site(mask, flag):
        rows = mask & (flags == flag)
        mass = weights[rows].sum()
        if not mass:
            return None
        w = weights[rows] / mass
        moments = a[rows]
        vmat = unitaries[rows].reshape(-1, 4)
        dmat = tangents[rows].reshape(-1, 4)
        # Store entries indexed by (output ket, input ket, output bra, input bra).
        channel = (w[:, None] * vmat).T @ vmat.conj()
        partial = (w[:, None] * dmat).T @ vmat.conj()
        derivative = partial + partial.conj().T
        p = mass / weights[flags == flag].sum()
        tiny = flag != 0 and p < threshold
        correction = MU/Q if flag != 0 and not tiny else 0.
        m = w @ moments
        chi = np.sqrt(w[:, None]) * np.exp(-0.5j * OMEGA * np.outer(moments, [1, -1]))
        gram = chi.conj().T @ chi
        v = 1 - abs(gram[0, 1])**2
        hchi = np.zeros_like(chi)
        cost = T**2
        if correction:
            require(v > 0, "Singular continuous cell")
            hchi = correction * chi @ Z @ gram / (2*v)
            close(np.sum(abs(hchi)**2, axis=0), correction**2 / (4*v))
            cost = (T + abs(correction) / np.sqrt(v))**2
        dchi = -0.5j * moments[:, None] * chi @ Z + 1j * hchi
        close(np.sum(chi.conj() * dchi, axis=0), -0.5j * (m-correction) * np.array([1, -1]))
        variance = 4 * np.sum(abs(dchi)**2, axis=0) - (m-correction)**2
        close(variance[0], variance[1])
        return (mass, channel, derivative, m-correction, variance[0], cost,
                m - (MU/Q if flag else 0), tiny)

    info, disclosed = np.zeros(2), np.zeros(2)
    gauge, envelope, centered = np.zeros((3, 2**N))
    tiny_law = np.zeros(N+1)
    leaves = 0
    for first, second, third in product([0, 1], repeat=3):
        # Site 0 speaks twice. The first reply selects the next speaker.
        masks = [np.ones(len(k), bool) for _ in range(N)]
        masks[0] = (a >= 0) == first
        masks[1 + first] = (a >= (2*first-1) * T/3) == second
        cut = T * (first - 1 + (1+second)/3)
        masks[0] &= (a >= cut) == third
        cells = [[s for f in range(3) if (s := site(mask, f))] for mask in masks]
        total = np.zeros_like(rho0)
        dtotal = np.zeros_like(rho0)
        probability = 0.
        for leaf in product(*cells):
            masses, maps, dots, residuals, variances, costs, uncut, rare = zip(*leaf)
            mass = np.prod(masses)
            probability += mass
            leaves += 1
            rho, drho = rho0, np.zeros_like(rho0)
            for j, (channel, derivative) in enumerate(zip(maps, dots)):
                def apply(op, matrix):
                    dims = (2**j, 2, 2**(N-j)) * 2
                    result = np.einsum("abcd,ibjkdl->iajkcl", op.reshape((2,)*4),
                                       matrix.reshape(dims))
                    return result.reshape(matrix.shape)
                drho = apply(channel, drho) + apply(derivative, rho)
                rho = apply(channel, rho)
            total += mass * rho
            dtotal += mass * drho
            local = fisher(rho, drho, basis)
            disclosed += mass * local
            square = (SIGNS @ residuals)**2
            exact = sum(variances) + square
            require(local[1] <= populations @ exact + 1e-9, "Purification bound exceeded")
            gauge += mass * exact
            envelope += mass * (sum(costs) + square)
            centered += mass * (SIGNS @ uncut)**2
            tiny_law[sum(rare)] += mass
        info += probability * fisher(total / probability, dtotal / probability, basis)
    close(tiny_law.sum(), 1)
    for j in range(1, N+1):
        require(tiny_law[j:].sum() <= 8 * threshold**j + 1e-12, "Rare-cell tail")
    x = a - MU * (k > 0) / Q
    close(weights @ x, 0)
    require(centered.max() <= N * (weights @ (x*x)) + 1e-10, "Centering bound")
    require(np.all(info <= disclosed + 1e-9), "Discarding flags increased information")
    require(np.all(gauge <= envelope + 1e-9), "Gauge exceeds envelope")
    print(f"Tree         8 public leaves   {leaves} leaves with flags")
    print(f"Public       FI {info[0]:.8f}   QFI {info[1]:.8f}")
    print(f"With flags   FI {disclosed[0]:.8f}   QFI {disclosed[1]:.8f}")
    print(f"Gauge        fixed input {populations @ gauge:.8f}   "
          f"max {gauge.max():.8f}   envelope {envelope.max():.8f}")


def local_reports(data):
    """Three jump flags followed by two bits per reporting site if space permits."""
    a, w, k, *_ = data
    budget = 7
    bins = np.searchsorted([-T/3, T/3], a)
    masks = [k == 0] + [(k > 0) & (bins == j) for j in range(3)]
    cells = []
    for mask in masks:
        p = w[mask].sum()
        exposure = a[mask]
        law = w[mask] / p
        m = law @ exposure
        phase = np.exp(1j * OMEGA * (exposure - m))
        cells.append((p, law @ phase, law @ (exposure * phase)))
    total, abort, mean, slope, fi = 0., 0., 0., 0., 0.
    for labels in product(range(4), repeat=N):
        masses, f, moment = zip(*(cells[j] for j in labels))
        mass = np.prod(masses)
        total += mass
        if N + 2 * np.count_nonzero(labels) > budget:
            # All such records yield the same observed abort event.
            abort += mass
            continue
        y = np.prod(f).imag
        dy = sum(moment[i] * np.prod(f[:i] + f[i+1:]) for i in range(N)).real
        mean += mass * y
        slope += mass * dy
        fi += mass * dy**2 / (1-y*y)
    close(total, 1)
    close(abort, Q**3)
    # Replacing the abort event by a fair sign gives a binary statistic.
    binary = slope**2 / (1-mean**2)
    require(0 < binary <= fi <= N*(T-MU)/RATE + N*(N-1)*MU**2, "Local reports")
    print(f"Local GHZ    {budget} bits   abort {abort:.3f}   binary FI {binary:.8f}   "
          f"transcript and readout FI {fi:.8f}")


def totals(phi, order):
    """Integrate S, splitting at every switch of the central encoder."""
    z, w = np.polynomial.legendre.leggauss(order)
    switches = (phi + np.pi/2 + np.pi * np.arange(-16, 17)) / OMEGA
    switches = switches[abs(switches) < N*T]
    atom = np.exp(-RATE*T)
    sums, weights = [], []
    for active in range(N+1):
        s = np.array([(N-active)*T])
        p = np.array([comb(N, active)*atom**(N-active)])
        for left in reversed(range(active)):
            # Remaining endpoints shift knots of the piecewise convolution.
            shifts = T * np.arange(-left, left+1, 2)
            knots = np.unique(np.round((switches[:, None] - shifts).ravel(), 14))
            internal = np.clip(knots[None, :] - s[:, None], -T, T)
            ends = np.full((len(s), 1), T)
            breaks = np.hstack((-ends, internal, ends))
            row, col = np.where(np.diff(breaks) > 1e-13)
            lo, hi = breaks[row, col], breaks[row, col+1]
            width = (hi-lo)[:, None] / 2
            a = lo[:, None] + (1+z)*width
            radius = RATE * np.sqrt((T+a)*(T-a))
            # The two terms sum the odd and positive even Poisson counts.
            density = atom * RATE / 2 * (i0(radius) + RATE*(T+a)*i1(radius)/radius)
            s = (s[row, None] + a).ravel()
            p = (p[row, None] * width * w * density).ravel()
        sums.append(s)
        weights.append(p)
    return np.concatenate(sums), np.concatenate(weights)


def assisted(k):
    f, df = tilted(2*OMEGA)
    h, dh = f.sum()**k, k * f.sum()**(k-1) * df.sum()
    return h.imag / 2, -(k*MU - dh.imag) / 2


def protocols():
    phi = OMEGA*N*T
    results = []
    for order in [10, 14]:
        s, p = totals(phi, order)
        close(p.sum(), 1)
        close(p @ s, N*MU)
        full = p @ (s*s)
        close(full, N*(T-MU)/RATE + N*(N-1)*MU**2)
        phase = OMEGA*s
        bit = np.sign(np.cos(phase-phi))
        monitor = np.sin(phase)
        signs = np.array([bit, monitor])
        # Both records and readout settings are held fixed in the derivative.
        def means(omega):
            return (p * signs * [np.sin(omega*s-phi), np.cos(omega*s)]).sum(axis=1)
        mean = means(OMEGA)
        slope = (p * signs * s * [np.cos(phase-phi), -np.sin(phase)]).sum(axis=1)
        step = 1e-5
        close(slope, (means(OMEGA+step) - means(OMEGA-step)) / (2*step), 2e-9)
        close([mean[1], slope[1]], assisted(N))
        results.append(slope**2 / (1-mean**2))
    close(*results, tol=2e-9)
    central, joint = results[-1]
    floor = (2*N*MU/np.pi)**2
    require(floor <= central <= full and 0 < joint <= full, "Binary readout range")
    print(f"GHZ          full {full:.8f}   central {central:.8f}   guarantee {floor:.8f}")
    print(f"Assisted     FI {joint:.8f}   N = {N}")
    for k in (8, 64):
        mean, slope = assisted(k)
        print(f"Assisted     FI / (kμ)² {slope**2 / ((1-mean**2)*(k*MU)**2):.9f}   k = {k}")


if __name__ == "__main__":
    raw_paths()
    data = records()
    interactive(data)
    local_reports(data)
    protocols()
