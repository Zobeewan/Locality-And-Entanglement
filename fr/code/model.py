"""Classical fields and explicitly collective statistics for the v8 manuscript.

No routine in this module implements two separated Bell-local detectors.
Axes of kets/tables are ordered A, B, ...; basis vectors are matrix columns.
"""
import itertools
import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)
PAULIS = (I, X, Y, Z)
SINGLET = np.array([0, 1, -1, 0], dtype=complex)/np.sqrt(2)
BELL = np.array([[0, 1, -1, 0], [0, 1, 1, 0],
                 [1, 0, 0, -1], [1, 0, 0, 1]], dtype=complex).T/np.sqrt(2)


def unit_interval(value, name):
    value = float(value)
    if not 0 <= value <= 1:
        raise ValueError(f'{name} must be in [0,1]')
    return value


def projector(ket):
    return np.outer(ket, ket.conj())


def kron_all(items):
    result = np.array([1.], dtype=complex)
    for item in items:
        result = np.kron(result, item)
    return result


def linear_basis(angle):
    return np.array([[np.cos(angle), -np.sin(angle)],
                     [np.sin(angle), np.cos(angle)]], dtype=complex)


def random_basis(rng):
    matrix = rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2))
    return np.linalg.qr(matrix)[0]


def phase_state(delta):
    return np.array([0, np.exp(-.5j*delta), -np.exp(.5j*delta), 0])/np.sqrt(2)


def rho_phase(c):
    c = unit_interval(c, 'c')
    return (BELL * np.array([(1+c)/2, (1-c)/4, (1-c)/4, 0])) @ BELL.conj().T


def rho_werner(w):
    w = unit_interval(w, 'w')
    return w*projector(SINGLET) + (1-w)*np.eye(4)/4


def isotropic_weight(c):
    return (1 + 2*unit_interval(c, 'c'))/3


def born_table(rho, bases):
    transform = kron_all([u.conj().T for u in bases])
    diagonal = np.diag(transform @ rho @ transform.conj().T).real
    return diagonal.reshape((2,)*len(bases))


def correlation_tensor(rho):
    return np.array([[np.trace(rho @ np.kron(a, b)).real
                      for b in (X, Y, Z)] for a in (X, Y, Z)])


def chsh_max(rho):
    tensor = correlation_tensor(rho)
    eig = np.linalg.eigvalsh(tensor.T @ tensor)
    return 2*np.sqrt(max(0., eig[-1]+eig[-2]))


def pauli_noise(rho, epsilon):
    epsilon = unit_interval(epsilon, 'epsilon')
    probabilities = [1-3*epsilon/4] + [epsilon/4]*3
    result = np.zeros_like(rho, dtype=complex)
    for p, op in zip(probabilities, PAULIS):
        unitary = np.kron(I, op)
        result += p * unitary @ rho @ unitary.conj().T
    return result


def clifford_rotations():
    """The 24 single-qubit Clifford elements, up to global phase.

    Their collective conjugation is an exact two-qubit U x U twirl.
    This finite set suffices here; it is not Haar for arbitrary higher moments.
    """
    h = (X+Z)/np.sqrt(2)
    s = np.diag([1, 1j])
    def canonical(u):
        first = u.flat[np.flatnonzero(abs(u).ravel() > 1e-8)[0]]
        return u/(first/abs(first))
    def key(u):
        return tuple(np.round(u.real, 9).ravel()) + tuple(np.round(u.imag, 9).ravel())
    matrices = [I.copy()]
    seen = {key(I)}
    for u in matrices:
        for generator in (h, s):
            v = canonical(generator @ u)
            k = key(v)
            if k not in seen:
                seen.add(k)
                matrices.append(v)
    if len(matrices) != 24:
        raise RuntimeError(f'Expected 24 Clifford rotations, got {len(matrices)}')
    # Select representatives of determinant one.
    return [u/np.sqrt(np.linalg.det(u)) for u in matrices]


def collective_twirl(rho):
    result = np.zeros((4, 4), dtype=complex)
    rotations = clifford_rotations()
    for u in rotations:
        joint = np.kron(u, u)
        result += joint @ rho @ joint.conj().T
    return result/len(rotations)


def pair_fields(z, delta, unitary=I, bob_noise=I):
    """Fields at fixed preparation variables; no measurement settings enter."""
    a = z @ unitary.T
    b0 = np.column_stack((np.exp(.5j*delta)*z[:, 1].conj(),
                          -np.exp(-.5j*delta)*z[:, 0].conj()))
    b = b0 @ unitary.T @ bob_noise.T
    return a, b


def pair_statistics(a, b, ua, ub, weights=None):
    fa, fb = a @ ua.conj(), b @ ub.conj()
    ia, ib = abs(fa)**2, abs(fb)**2
    if weights is None:
        weights = np.full(len(a), 1/len(a))
    raw = np.einsum('n,ns,nt->st', weights, ia, ib)
    mean_a, mean_b = weights @ ia, weights @ ib
    covariance = raw - np.outer(mean_a, mean_b)
    return raw, covariance


def gaussian_quadrature(branches, order=2):
    """CN(0,I_2) product quadrature. order=3 integrates pair intensities."""
    nodes, weights1 = np.polynomial.hermite.hermgauss(order)
    indices = np.array(list(itertools.product(range(order), repeat=4*branches)))
    coords = nodes[indices].reshape(-1, branches, 2, 2)
    z = coords[..., 0] + 1j*coords[..., 1]
    weights = np.prod(weights1[indices]/np.sqrt(np.pi), axis=1)
    return z, weights


def source_n(psi, z):
    """Explicit polynomial source, not a local preparation dynamics.

    psi: normalized coefficient tensor of N qubits (flat also accepted).
    z: shape (samples, N-1, 2), independent circular Gaussian vectors.
    Returns shape (samples, N, 2). The last field is generally non-Gaussian.
    """
    psi = np.asarray(psi, dtype=complex)
    n = z.shape[1]+1
    if n < 2 or psi.size != 2**n or z.shape[2] != 2:
        raise ValueError('Incompatible N-branch dimensions')
    if not np.isclose(np.vdot(psi.ravel(), psi.ravel()).real, 1):
        raise ValueError('psi must be normalized')
    tensor = psi.reshape((2,)*n)
    last = np.zeros((len(z), 2), dtype=complex)
    for indices in itertools.product(range(2), repeat=n-1):
        term = np.ones(len(z), dtype=complex)
        for j, index in enumerate(indices):
            term *= z[:, j, index].conj()
        last += term[:, None]*tensor[indices]
    return np.concatenate((z, (-np.sqrt(2)*last)[:, None, :]), axis=1)


def collective_moment(fields, bases, weights=None):
    """M_s = E product_j(u_js^dagger E_j), before modulus square."""
    n = fields.shape[1]
    if len(bases) != n:
        raise ValueError('One basis per branch is required')
    if weights is None:
        weights = np.full(len(fields), 1/len(fields))
    projections = [fields[:, j, :] @ bases[j].conj() for j in range(n)]
    result = np.zeros((2,)*n, dtype=complex)
    for outcomes in itertools.product(range(2), repeat=n):
        value = np.ones(len(fields), dtype=complex)
        for j, outcome in enumerate(outcomes):
            value *= projections[j][:, outcome]
        result[outcomes] = weights @ value
    return result


def marginal(table, branch):
    return table.sum(axis=tuple(j for j in range(table.ndim) if j != branch))


def collective_sample(table, uniform):
    """Inverse-CDF joint sampler. Requires the complete joint table."""
    p = np.asarray(table, dtype=float)
    if np.min(p) < -1e-12 or not np.isclose(p.sum(), 1):
        raise ValueError('table must be a probability distribution')
    uniform = np.asarray(uniform)
    if np.any((uniform < 0) | (uniform >= 1)):
        raise ValueError('uniform must be in [0,1)')
    cdf = np.cumsum(np.maximum(p.ravel(), 0))
    cdf[-1] = 1.
    return np.stack(np.unravel_index(np.searchsorted(cdf, uniform, side='right'), p.shape), axis=-1)


def ghz(n):
    psi = np.zeros(2**n, dtype=complex)
    psi[0] = psi[-1] = 1/np.sqrt(2)
    return psi


def w_state(n):
    psi = np.zeros(2**n, dtype=complex)
    for j in range(n):
        psi[2**j] = 1/np.sqrt(n)
    return psi
