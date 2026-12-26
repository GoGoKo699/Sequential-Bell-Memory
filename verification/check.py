"""Deterministic checks for the sequential CHSH constructions and converse."""

from math import sqrt

import numpy as np
from mpmath import mp

I = np.eye(2)
Z = np.diag([1., -1.])
X = np.fliplr(I)
S = sqrt(0.5)
BELL = np.outer(I.flatten(), I.flatten()) / 2
TOL = 2e-12
SIGNS = (1, -1)


def require(ok, message):
    if not ok:
        raise AssertionError(message)


def adj(a):
    return a.conj().T


def root(a, inverse=False):
    values, vectors = np.linalg.eigh(a)
    require(min(values) >= 0 and (not inverse or min(values) > 0),
            f"Invalid spectrum {values}")
    return (vectors * values ** (-0.5 if inverse else 0.5)) @ adj(vectors)


class Checks:
    """Track the worst absolute error for each finite matrix check."""

    def __init__(self):
        self.errors = {}

    def small(self, name, error):
        value = float(np.max(np.abs(error)))
        require(value < TOL, f"{name} failed with error {value}")
        self.errors[name] = max(self.errors.get(name, 0.), value)

    def state(self, rho):
        self.small("trace", rho.trace() - 1)
        self.small("Hermiticity", rho - adj(rho))
        self.small("positivity", min(0., np.linalg.eigvalsh(rho).min()))
        # Tracing Bob must recover the Bell marginal, even after filtering.
        n = len(rho) // 2
        self.small("marginal", rho.reshape(2, n, 2, n).trace(axis1=1, axis2=3) - I/2)
        if n == 6:
            trits = np.tile(np.repeat(np.arange(3), 2), 2)
            self.small("trit coherence", rho[trits[:, None] != trits])

    def tp(self, operators):
        self.small("TP", sum(adj(k) @ k for k in operators)
                   - np.eye(operators[0].shape[1]))


def propagate(rho, operators):
    lifted = [np.kron(I, k) for k in operators]
    return sum(m @ rho @ adj(m) for m in lifted)


def observe(rho, alice, instruments, checks):
    """Evaluate every Alice/Bob joint distribution and pass the averaged state."""
    score = 0.
    future = np.zeros_like(rho)
    ib = np.eye(len(rho) // 2)
    for y, branches in enumerate(instruments):
        checks.tp([k for _, k in branches])
        outputs = {b: propagate(rho, [k for sign, k in branches if sign == b])
                   for b in SIGNS}
        next_state = sum(outputs.values())
        checks.state(next_state)
        future += next_state / 2
        for x, observable in enumerate(alice):
            total = 0.
            for a in SIGNS:
                effect = np.kron((I + a * observable) / 2, ib)
                for b in SIGNS:
                    p = (effect @ outputs[b]).trace()
                    checks.small("probability", [p.imag, min(0., p.real)])
                    total += p.real
                    score += (-1)**(x*y) * a * b * p.real
            checks.small("normalization", total - 1)
    checks.state(future)
    return score - 2, future


# Bob's basis is |trit> tensor |qubit>. Trit 0 is live. Trit 1 or 2 stores
# the second response, and the computational qubit stores the first.
LIVE = np.eye(6)[:, :2]


def label(u, v):
    return np.eye(6)[:, 2 + 2 * (v == -1) + (u == -1)]


def mixed(r):
    return (I + r * X) / 2


def close(inv, prob, u, v, x):
    """Rank-one steering Kraus operator, with output in a classical basis state."""
    z = u * sqrt(1 - x*x)
    # Real spinor with Bloch coordinates (x,0,z).
    ket = np.array([sqrt((1 + z)/2), np.copysign(sqrt((1 - z)/2), x)])
    return sqrt(prob) * np.outer(label(u, v), ket) @ inv


def memory_physical(depth, checks):
    """No path weights or score recursions enter the density-matrix evolution."""
    inv = root(I/2, inverse=True)
    initial = [LIVE @ root(mixed(S)/2) @ inv]
    initial += [close(inv, 0.25, u, -1, -S) for u in SIGNS]
    checks.tp(initial)
    rho = propagate(BELL, initial)
    checks.state(rho)
    alice = (S * (Z + X), S * (Z - X))
    gaps = []
    r = S
    for j in range(1, depth + 1):
        q = 2.**(j-depth) / 32
        next_r = (r + q*S) / (1-q)
        inv = root(mixed(r).T, inverse=True) @ LIVE.T
        y0 = [(u, close(inv, 0.5, u, 1, r)) for u in SIGNS]
        y1 = [(-1, close(inv, q/2, u, -1, -S)) for u in SIGNS]
        y1.append((1, LIVE @ root((1-q)*mixed(next_r).T) @ inv))
        for u in SIGNS:
            for v in SIGNS:
                projector = np.outer(label(u, v), label(u, v))
                y0.append((u, projector))
                y1.append((v, projector))
        gap, rho = observe(rho, alice, (y0, y1), checks)
        gaps.append(gap)
        r = next_r
    return np.array(gaps)


def memory_formula(depth):
    """Independent high-precision scalar prediction including old closed states."""
    with mp.workdps(80):
        s = mp.sqrt(mp.mpf("0.5"))
        product, loss = mp.mpf(1), mp.mpf(0)
        gaps = []
        for j in range(1, depth + 1):
            q = mp.power(2, j-depth) / 32
            require(product >= 1-q, f"Prefix product at {depth=}, {j=}")
            live = product / 2**j
            r = s * (2/product - 1)
            d = 1 - s*mp.sqrt(1-r*r) - s*r
            require(-mp.eps <= d <= 3*q*q, f"Cost at {depth=}, {j=}")
            gap = 2*(live*(q-d) - loss)
            require(gap*2**depth >= mp.mpf(53)/1024, f"Margin at {depth=}, {j=}")
            gaps.append(float(gap))
            loss += live*d/2
            product *= 1-q
        require(product > mp.mpf(15)/16, f"Invalid final product at {depth=}")
        return np.array(gaps)


def luders(observable):
    return [(b, root((I + b * observable)/2)) for b in SIGNS]


def brown_physical(gs, checks):
    s = 1/gs[-1]
    c = sqrt(1 - s*s)
    rho = BELL
    gaps = []
    for g in gs:
        gap, rho = observe(rho, (c*Z+s*X, c*Z-s*X),
                           (luders(Z), luders((g/gs[-1])*X)), checks)
        gaps.append(gap)
    return np.array(gaps)


def brown_formula(gs):
    """Use enough bits to subtract the classical score without losing the gap."""
    depth = len(gs)
    require(gs[-1]**2 <= 1 << (3 * 2**depth), f"Growth at {depth=}")
    bits = 2 * gs[-1].bit_length() + 180
    with mp.workprec(bits):
        s = 1/mp.mpf(gs[-1])
        c = mp.sqrt(1-s*s)
        z = mp.mpf(1)
        gaps = []
        for j, g in enumerate(gs, start=1):
            gamma = mp.mpf(g)/gs[-1]
            gap = 2*(c*z + s*gamma*mp.power(2, 1-j) - 1)
            require(gap >= 2*s*s, f"Brown-Colbeck margin at {depth=}, {j=}")
            gaps.append(gap)
            z *= (1 + mp.sqrt(1 - gamma*gamma))/2
        return gaps, bits, mp.nstr(mp.log10(min(gaps)), 12)


def tilted_control(checks):
    # Phase damping preserves Z. Put the two bisectors at 45 degrees to Z.
    ell = 1/1000
    channel = [sqrt((1+ell)/2)*I, sqrt((1-ell)/2)*Z]
    checks.tp(channel)
    rho = propagate(BELL, channel)
    checks.state(rho)
    tz = S * np.array([1., ell])
    tx = S * np.array([1., -ell])
    b0, b1 = (v/np.linalg.norm(v) for v in (tz, tx))
    obs = [v[0]*Z + v[1]*X for v in (b0, b1)]
    projective = [[(b, (I + b*a)/2) for b in SIGNS] for a in obs]
    gap, _ = observe(rho, (Z, X), projective, checks)
    checks.small("tilt score", gap - 2*(sqrt(1+ell**2) - 1))
    p = np.linalg.norm(tz)
    e = 1 - p*p
    transverse = np.linalg.norm(b1 - (b1 @ b0)*b0)
    threshold = p*e / (8*S*ell)
    require(gap > 0 and e < 4*S*S and transverse < threshold, "Tilt guard")
    print(f"Tilt control   gap={gap:.12g}  e={e:.10g}  "
          f"transverse={transverse:.10g}  threshold={threshold:.10g}")


def constants():
    with mp.workdps(80):
        ell = mp.mpf(1)/250
        p = mp.sqrt(2)-1
        rho = (1 + 1/mp.sqrt(2))/2
        cutoff = mp.sqrt(2)*rho**38
        growth = p**4/(128*ell**2)
        require(cutoff < ell and growth > 1, "Area or growth")
        require(4*ell*mp.sqrt(32) < mp.mpf(1)/8, "Small tilt")
        first = 64*40**2
        second = 64*40*first
        require((first, second) == (102400, 262144000), "Iteration constants")
        escape = (1/(second*ell**6))**mp.mpf("1.5")/(64*mp.sqrt(40))
        require(escape > mp.sqrt(32), "Third iterate")
        # For j <= K, P_j >= 31/32. The final survival product can be smaller.
        s = 1/mp.sqrt(2)
        r_max = s * 33/31
        denominator = 1 - s*r_max + s*mp.sqrt(1-r_max*r_max)
        cost = (2*s*32/31)**2/denominator
        require(cost < 3 and 2*31 - 2*3 - 3 == 53, "Trit constants")
        print(f"Trit           upper bound on cost coefficient={mp.nstr(cost, 12)}")
        print("Converse       cutoff=%s  growth=%s  escape=%s" %
              tuple(mp.nstr(x, 12) for x in (cutoff, growth, escape)))


def main():
    checks = Checks()
    for depth in range(1, 21):
        gaps = memory_physical(depth, checks)
        checks.small("trit score", gaps - memory_formula(depth))
        checks.small("first link", gaps[0] - 2.**(-depth)/16)
        if depth == 2:
            expected = 63/128 * (1/32 - (61-sqrt(3713))/126)
            checks.small("second link", gaps[1] - expected)
        require(min(gaps)*2**depth >= 53/1024, f"Trit bound at {depth=}")
        if depth in (1, 2, 3, 4, 8, 12, 16, 20):
            print(f"Trit     K={depth:2d}   min gap={min(gaps):.12g}  "
                  f"scaled={min(gaps)*2**depth:.12g}")

    gs = []
    for depth in range(1, 13):
        g = 2**(depth-1) * (2 + sum(v*v for v in gs)//2)
        if gs:
            require(g <= 2**(depth-1)*gs[-1]**2, "Recurrence estimate")
        gs.append(g)
        gaps, bits, exponent = brown_formula(gs)
        if depth <= 4:
            measured = brown_physical(gs, checks)
            checks.small("qubit score", measured - np.array(list(map(float, gaps))))
            require(min(measured) >= 2/gs[-1]**2, "Qubit bound")
            if depth == 1:
                checks.small("qubit first", measured[0] - (sqrt(3)-1))
        if depth in (1, 2, 3, 4, 8, 12):
            print(f"Qubit    K={depth:2d}   log10(min gap)={exponent}  bits={bits}")
    require(gs[:3] == [2, 8, 144], "Initial sequence")
    tilted_control(checks)
    constants()
    print("Maximum absolute errors")
    for name, error in sorted(checks.errors.items()):
        print(f"  {name:18} {error:.3e}")
    print("PASS")


if __name__ == "__main__":
    main()
