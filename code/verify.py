"""All numerical review suites, grouped without changing their calculations.

Run: python code/verify.py. Results are collected in reports/verification.json.
NumPy is sufficient. No external files or experimental data are required.
"""
from pathlib import Path
from types import SimpleNamespace
import contextlib, io, json, platform
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
REPORTS = ROOT/'reports'
REPORTS.mkdir(exist_ok=True)


def core_suite():
    """Check v7 field identities independently of the event-sampling postulate.

    Run from the end folder: python code/verify_v7_core.py
    The Gaussian quadrature is exact for the fourth-order intensity moments.
    Only the separate final check calls the optional cyclic sampler.
    """
    from pathlib import Path
    import itertools
    import json
    import math
    import sys

    import numpy as np
    from simulation import assemble_fields, intensities, cyclic_pair

    ROOT = Path(__file__).resolve().parents[1]
    OUT = ROOT / 'reports/v7_core_verification.json'


    def rotation(theta):
        c, s = np.cos(theta), np.sin(theta)
        return np.array([[c, -s], [s, c]])


    def quantum_state(delta, phi):
        ket = np.array([0, np.exp(-.5j * delta), -np.exp(.5j * delta), 0]) / np.sqrt(2)
        return np.kron(rotation(phi), rotation(phi)) @ ket


    def main():
        nodes, weights_1d = np.polynomial.hermite.hermgauss(3)
        indices = np.array(list(itertools.product(range(3), repeat=4)))
        coordinates = nodes[indices]
        weights = np.prod(weights_1d[indices], axis=1) / np.pi**2
        z = np.column_stack((coordinates[:, 0] + 1j * coordinates[:, 1],
                             coordinates[:, 2] + 1j * coordinates[:, 3]))
        rng = np.random.default_rng(20261224)
        real_angles = list(itertools.product([0, .2, np.pi/4], [-np.pi/8, .37, np.pi/2]))
        bases = [(rotation(a), rotation(b)) for a, b in real_angles]
        bases += [tuple(np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))[0]
                        for _ in range(2)) for _ in range(24)]
        bell = np.array([[0, 1, -1, 0], [0, 1, 1, 0], [1, 0, 0, -1], [1, 0, 0, 1]],
                        dtype=complex).T / np.sqrt(2)
        products = np.outer([1, -1], [1, -1])
        errors = {name: 0. for name in (
            'pair_amplitude', 'normal_cross_moment', 'gaussian_covariance', 'conditional_born',
            'mixed_born', 'linear_table', 'sum_covariances', 'mean_intensity', 'balanced_marginals',
            'bell_basis_weights', 'power_conservation', 'relaxation', 'cyclic_table', 'chsh',
        )}

        def update(name, value):
            errors[name] = max(errors[name], float(np.max(np.abs(value))))

        checked = 0
        coherence_values = [0., .25, .6, .9, 1.]
        chsh_scores = []
        for coherence in coherence_values:
            phases = [-np.arccos(coherence), np.arccos(coherence)]
            orientations = (np.arange(8) + .5) * np.pi / 8
            contexts = list(itertools.product(phases, orientations))
            kets = [quantum_state(d, phi) for d, phi in contexts]
            rho = sum(np.outer(ket, ket.conj()) for ket in kets) / len(kets)
            desired_weights = np.array([(1+coherence)/2, (1-coherence)/4, (1-coherence)/4, 0])
            update('bell_basis_weights', bell.conj().T @ rho @ bell - np.diag(desired_weights))
            for basis_index, (ua, ub) in enumerate(bases):
                covariance_list = []
                for (delta, phi), ket in zip(contexts, kets):
                    ea, eb = assemble_fields(z, np.full(len(z), delta), np.full(len(z), phi))
                    before_a, before_b = ea.copy(), eb.copy()
                    fa, gb = ea @ ua.conj(), eb @ ub.conj()
                    ia, ib = abs(fa)**2, abs(gb)**2
                    ma, mb = weights @ ia, weights @ ib
                    contraction = np.einsum('n,ns,nt->st', weights, fa, gb)
                    normal = np.einsum('n,ns,nt->st', weights, fa, gb.conj())
                    covariance = np.einsum('n,ns,nt->st', weights, ia, ib) - np.outer(ma, mb)
                    amplitude = (np.kron(ua.conj().T, ub.conj().T) @ ket).reshape(2, 2)
                    update('pair_amplitude', contraction + np.sqrt(2)*amplitude)
                    update('normal_cross_moment', normal)
                    update('gaussian_covariance', covariance - abs(contraction)**2 - abs(normal)**2)
                    update('conditional_born', covariance/2 - abs(amplitude)**2)
                    update('sum_covariances', covariance.sum() - 2)
                    update('mean_intensity', np.concatenate((ma-1, mb-1)))
                    update('power_conservation', ia.sum(axis=1)-ib.sum(axis=1))
                    covariance_list.append(covariance)
                    # Exercise local projections without changing either source field.
                    if basis_index == 0:
                        alice_original = intensities(ea, .37)
                        for distant_angle in [0, .2, .8, 1.3]:
                            intensities(eb, distant_angle)
                            np.testing.assert_array_equal(intensities(ea, .37), alice_original)
                        bob_original = intensities(eb, -.21)
                        for distant_angle in [0, .2, .8, 1.3]:
                            intensities(ea, distant_angle)
                            np.testing.assert_array_equal(intensities(eb, -.21), bob_original)
                    np.testing.assert_array_equal(ea, before_a)
                    np.testing.assert_array_equal(eb, before_b)
                    checked += 1
                measured = np.mean(covariance_list, axis=0)/2
                transform = np.kron(ua.conj().T, ub.conj().T)
                born = np.diag(transform @ rho @ transform.conj().T).real.reshape(2, 2)
                update('mixed_born', measured-born)
                update('balanced_marginals', np.concatenate((measured.sum(axis=0)-.5,
                                                            measured.sum(axis=1)-.5)))
                if basis_index < len(real_angles):
                    a, b = real_angles[basis_index]
                    target = (1-products*(1+coherence)/2*np.cos(2*(a-b)))/4
                    update('linear_table', measured-target)
            correlations = []
            for a, b in [(0, np.pi/8), (0, -np.pi/8), (np.pi/4, np.pi/8), (np.pi/4, -np.pi/8)]:
                transform = np.kron(rotation(a).T, rotation(b).T)
                born = np.diag(transform @ rho @ transform.T).real.reshape(2, 2)
                correlations.append(float((products*born).sum()))
            score = abs(correlations[0]+correlations[1]+correlations[2]-correlations[3])
            update('chsh', score-np.sqrt(2)*(1+coherence))
            chsh_scores.append({'coherence': coherence, 'S_C': score})

        phase_initial = -np.pi + (np.arange(65536)+.5)*2*np.pi/65536
        for duration in [0, .2, .7, 1.4, 3, 6]:
            delta = 2*np.arctan2(np.exp(-duration)*np.sin(phase_initial/2), np.cos(phase_initial/2))
            update('relaxation', np.mean(np.cos(delta))-np.tanh(duration/2))

        sampler_contexts = 0
        for coherence, a, b in itertools.product(coherence_values, np.linspace(0, np.pi, 7),
                                                np.linspace(-.31, np.pi, 8)):
            visibility = (1+coherence)/2
            d = np.pi/4*(1-visibility*np.cos(2*(a-b)))
            boundaries = np.unique(np.concatenate(([0., np.pi],
                np.remainder(np.array([np.pi/2-d, 3*np.pi/2-d, np.pi/2+d, 3*np.pi/2+d])/2, np.pi))))
            midpoint = (boundaries[:-1]+boundaries[1:])/2
            weight = np.diff(boundaries)/np.pi
            alice, bob = cyclic_pair(a, b, midpoint, coherence)
            measured = np.zeros((2, 2))
            for s, t, w in zip(alice, bob, weight):
                measured[int(s == -1), int(t == -1)] += w
            target = (1-products*visibility*np.cos(2*(a-b)))/4
            update('cyclic_table', measured-target)
            sampler_contexts += 1

        assert max(errors.values()) < 2e-12, errors
        report = {
            'status': 'PASS', 'scope': 'Field covariance identities; optional sampler checked separately.',
            'gaussian_quadrature_nodes': len(weights), 'basis_pairs_real_and_complex': len(bases),
            'conditional_field_contexts': checked, 'cyclic_contexts': sampler_contexts,
            'local_field_invariance': 'PASS', 'maximum_absolute_error': max(errors.values()),
            'errors': errors, 'CHSH_of_covariance_tables': chsh_scores,
            'source': 'code/simulation.py, historical core version 50.1',
        }
        return report
    return main()


def extension_suite():
    """Independent moment quadratures and consistency checks; no external data.

    Run: python code/verify_v8.py. Assertions are scientific regression checks,
    not evidence that the collective sampling postulate is a detector mechanism.
    """
    from pathlib import Path
    import itertools
    import json
    import platform
    import numpy as np
    import model as m

    ROOT = Path(__file__).resolve().parents[1]


    def main():
        rng = np.random.default_rng(20261225)
        errors = {}
        counts = {}
        def check(name, actual, expected, tolerance=2e-11):
            error = float(np.max(np.abs(np.asarray(actual)-np.asarray(expected))))
            errors[name] = max(error, errors.get(name, 0.))
            counts[name] = counts.get(name, 0)+1
            if error > tolerance:
                raise AssertionError(f'{name}: error {error}, tolerance {tolerance}')

        rotations = m.clifford_rotations()
        check('clifford_size', len(rotations), 24)
        z1, weights = m.gaussian_quadrature(1, order=3)
        z = z1[:, 0, :]
        bases = [(m.random_basis(rng), m.random_basis(rng)) for _ in range(5)]
        summaries = []
        for c in [0., .25, .5, .8, 1.]:
            phases = [-np.arccos(c), np.arccos(c)]
            phase_density = sum(m.projector(m.phase_state(d)) for d in phases)/2
            twirled = m.collective_twirl(phase_density)
            w = m.isotropic_weight(c)
            check('werner_twirl', twirled, m.rho_werner(w))
            check('phase_tensor', m.correlation_tensor(m.rho_phase(c)),
                  np.diag([-(1+c)/2, -c, -(1+c)/2]))
            check('isotropic_tensor', m.correlation_tensor(twirled), -w*np.eye(3))
            check('chsh_phase', m.chsh_max(m.rho_phase(c)), np.sqrt(2)*(1+c))
            check('chsh_werner', m.chsh_max(twirled), 2*np.sqrt(2)*w)
            for epsilon in [0., .3, 1.]:
                noisy = m.pauli_noise(twirled, epsilon)
                check('pauli_white_noise', noisy, (1-epsilon)*twirled + epsilon*np.eye(4)/4)
                for ua, ub in bases[:2]:
                    covariances, raw_moments = [], []
                    noise_prob = [1-3*epsilon/4] + [epsilon/4]*3
                    for d, u in itertools.product(phases, rotations):
                        cov = np.zeros((2, 2)); raw = cov.copy()
                        for p, noise in zip(noise_prob, m.PAULIS):
                            a, b = m.pair_fields(z, d, u, noise)
                            g, cc = m.pair_statistics(a, b, ua, ub, weights)
                            raw += p*g; cov += p*cc
                            check('noise_power_conservation', np.sum(abs(a)**2, axis=1),
                                  np.sum(abs(b)**2, axis=1))
                        covariances.append(cov); raw_moments.append(raw)
                    covariance = np.mean(covariances, axis=0)
                    raw = np.mean(raw_moments, axis=0)
                    table = m.born_table(noisy, [ua, ub])
                    check('noisy_field_born', covariance/2, table)
                    check('raw_centered_relation', raw/6, table/3+np.ones((2, 2))/6)
                    check('pair_uniform_marginals', np.r_[table.sum(0), table.sum(1)], .5)
            summaries.append({'c': c, 'V_phase': (1+c)/2, 'w_isotropic': w,
                              'S_phase': m.chsh_max(m.rho_phase(c)),
                              'S_isotropic': m.chsh_max(twirled)})

        # Compare circular and linear contexts: the original family is not Werner.
        circular = np.linalg.eigh(m.Y)[1]
        c = .5
        original_y = m.born_table(m.rho_phase(c), [circular, circular])
        apparent_werner_y = m.born_table(m.rho_werner((1+c)/2), [circular, circular])
        check('circular_basis_counterexample', np.max(abs(original_y-apparent_werner_y)), .0625)
        ua, ub = m.linear_basis(.31), m.linear_basis(-.19)
        check('linear_bases_match_apparent_werner', m.born_table(m.rho_phase(c), [ua, ub]),
              m.born_table(m.rho_werner((1+c)/2), [ua, ub]))

        n_results = []
        for n in [2, 3, 4, 5]:
            z, weights = m.gaussian_quadrature(n-1, order=2)
            states = [m.ghz(n), m.w_state(n)]
            random_state = rng.normal(size=2**n)+1j*rng.normal(size=2**n)
            states.append(random_state/np.linalg.norm(random_state))
            for psi in states:
                fields = m.source_n(psi, z)
                bases_n = [m.random_basis(rng) for _ in range(n)]
                moment = m.collective_moment(fields, bases_n, weights)
                amplitude = m.kron_all([u.conj().T for u in bases_n]) @ psi
                check('N_moment_born_amplitude', moment.ravel(), -np.sqrt(2)*amplitude)
                table = abs(moment)**2/2
                check('N_table_normalization', table.sum(), 1)
                check('N_mean_power', weights @ np.sum(abs(fields)**2, axis=2), 2.)
                for branch in range(n):
                    changed = list(bases_n)
                    changed[(branch+1)%n] = m.random_basis(rng)
                    changed_table = abs(m.collective_moment(fields, changed, weights))**2/2
                    check('N_no_signalling', m.marginal(table, branch),
                          m.marginal(changed_table, branch))
            n_results.append({'N': n, 'quadrature_points': len(weights), 'states': len(states)})
        z, weights = m.gaussian_quadrature(1, order=2)
        for d in [.0, .7, 2.]:
            fields = m.source_n(m.phase_state(d), z)
            a, b = m.pair_fields(z[:, 0, :], d)
            check('N2_recovers_original_fields', fields, np.stack((a, b), axis=1))

        z, weights = m.gaussian_quadrature(2, order=2)
        ghz_fields = m.source_n(m.ghz(3), z)
        eigenbases = {key: np.linalg.eigh(op)[1][:, ::-1] for key, op in [('X', m.X), ('Y', m.Y)]}
        products = np.einsum('a,b,c->abc', [1., -1.], [1., -1.], [1., -1.])
        correlators = []
        for context in ['XXX', 'XYY', 'YXY', 'YYX']:
            table = abs(m.collective_moment(ghz_fields, [eigenbases[x] for x in context], weights))**2/2
            correlators.append(float(np.sum(table*products)))
        mermin = correlators[0]-sum(correlators[1:])
        check('GHZ_Mermin', mermin, 4.)
        wz = abs(m.collective_moment(m.source_n(m.w_state(3), z), [m.I]*3, weights))**2/2
        check('W_not_balanced', m.marginal(wz, 0), [2/3, 1/3])
        # Mixtures must average squared conditional moments, not the moments first.
        ghz_minus = m.ghz(3); ghz_minus[-1] *= -1
        mixed_bases = [m.I]*3
        m_plus = m.collective_moment(ghz_fields, mixed_bases, weights)
        m_minus = m.collective_moment(m.source_n(ghz_minus, z), mixed_bases, weights)
        correct_mixed = (abs(m_plus)**2+abs(m_minus)**2)/4
        check('mixed_conditional_rule', correct_mixed,
              m.born_table((m.projector(m.ghz(3))+m.projector(ghz_minus))/2, mixed_bases))
        check('wrong_square_of_average_loses_normalization', (abs((m_plus+m_minus)/2)**2/2).sum(), .5)

        sample_table = m.born_table(m.rho_werner(.7), [m.linear_basis(.2), m.linear_basis(.6)])
        samples = m.collective_sample(sample_table, (np.arange(100000)+.5)/100000)
        frequencies = np.bincount(np.ravel_multi_index(samples.T, (2, 2)), minlength=4).reshape(2, 2)/len(samples)
        check('collective_sampler', frequencies, sample_table, 1.1e-5)

        # Monte Carlo uses the original relaxed phase distribution, not two fixed phases.
        sample_count = 160000
        zz = (rng.normal(size=(sample_count, 2))+1j*rng.normal(size=(sample_count, 2)))/np.sqrt(2)
        delta0 = rng.uniform(-np.pi, np.pi, sample_count)
        coherence = .5
        delta = 2*np.arctan((1-coherence)/(1+coherence)*np.tan(delta0/2))
        choice = rng.integers(24, size=sample_count)
        aa = np.empty_like(zz); bb = np.empty_like(zz)
        for k, unitary in enumerate(rotations):
            select = choice == k
            aa[select], bb[select] = m.pair_fields(zz[select], delta[select], unitary)
        raw, cov = m.pair_statistics(aa, bb, m.I, m.I)
        target = m.born_table(m.rho_werner(m.isotropic_weight(coherence)), [m.I, m.I])
        mc_error = float(np.max(abs(cov/2-target)))
        check('monte_carlo_covariance', cov/2, target, .025)
        report = {'status': 'PASS', 'seed': 20261225, 'python': platform.python_version(),
                  'numpy': np.__version__, 'errors': errors, 'check_counts': counts,
                  'pair_results': summaries, 'N_results': n_results,
                  'GHZ_correlators': correlators, 'Mermin': mermin,
                  'circular_counterexample_c_half': {'original': original_y.tolist(),
                      'apparent_werner': apparent_werner_y.tolist()},
                  'monte_carlo': {'samples': sample_count, 'c': coherence,
                                 'observed_c': float(np.mean(np.cos(delta))),
                                 'covariance_table': (cov/2).tolist(), 'target': target.tolist(),
                                 'max_absolute_error': mc_error},
                  'scope': 'Mathematical identities and collective statistics; no detector dynamics tested.'}
        return report

    return main()


def maxwell_namespace():
    """Limited relativistic embedding of the ideal pair; not a gravity model.

    Run with Python + NumPy. Writes results_lorentz.json next to this file.
    Units: c_light = 1. Metric: diag(-1, 1, 1, 1).

    The two outgoing modes are plane-fronted pulses: bounded longitudinally,
    infinite transversely. They are NOT finite-energy, localized 3D packets.
    The joint readout remains the stipulated normalized intensity covariance.
    Every boost is a passive coordinate change of the SAME experiment: fields,
    events, detector velocities and analyzer axes are transformed together.
    """


    import itertools
    import json
    from pathlib import Path

    import numpy as np


    METRIC = np.diag([-1.0, 1.0, 1.0, 1.0])
    TOL = 2e-10
    SEED = 20261229


    def boost(velocity):
        velocity = np.asarray(velocity, dtype=float)
        speed2 = velocity @ velocity
        if speed2 >= 1:
            raise ValueError("A Lorentz boost must have speed below c_light.")
        if speed2 == 0:
            return np.eye(4)
        gamma = 1 / np.sqrt(1 - speed2)
        matrix = np.eye(4)
        matrix[0, 0] = gamma
        matrix[0, 1:] = matrix[1:, 0] = -gamma * velocity
        matrix[1:, 1:] += (gamma - 1) * np.outer(velocity, velocity) / speed2
        return matrix


    def gaussian_source(order=3):
        """Product Gauss-Hermite integration for two independent CN(0,1) modes.

        Three nodes per real variable integrate all fourth-order moments here.
        These are deterministic integration nodes, not 81 detection events.
        """
        nodes, weights_1d = np.polynomial.hermite.hermgauss(order)
        indices = np.array(list(itertools.product(range(order), repeat=4)))
        coordinates = nodes[indices]
        z = coordinates[:, [0, 2]] + 1j * coordinates[:, [1, 3]]
        weights = np.prod(weights_1d[indices] / np.sqrt(np.pi), axis=1)
        return z, weights


    def electromagnetic_tensor(electric, direction):
        """F^{0i}=E_i; F^{ij}=epsilon^{ijk} B_k; B=n cross E."""
        magnetic = np.cross(direction, electric)
        tensor = np.zeros((len(electric), 4, 4), dtype=complex)
        tensor[:, 0, 1:] = electric
        tensor[:, 1:, 0] = -electric
        tensor[:, 1, 2] = magnetic[:, 2]
        tensor[:, 1, 3] = -magnetic[:, 1]
        tensor[:, 2, 3] = magnetic[:, 0]
        tensor[:, 2, 1] = -magnetic[:, 2]
        tensor[:, 3, 1] = magnetic[:, 1]
        tensor[:, 3, 2] = -magnetic[:, 0]
        return tensor


    def pulse(null_coordinate, width=0.8, carrier=30.0):
        """Smooth compact profile in one null coordinate, not a 3D envelope.

        Complex notation denotes two real Maxwell solutions (quadratures).
        No strictly positive-frequency/compact-support claim is made.
        """
        argument = float(null_coordinate) / width
        if abs(argument) >= 1:
            return 0j
        return np.exp(1 - 1 / (1 - argument**2) + 1j * carrier * null_coordinate)


    def transform_tensor(matrix, tensor):
        return np.einsum("ai,nij,bj->nab", matrix, tensor, matrix)


    def analyzer_axes(angle):
        return np.array([[0, np.cos(angle), np.sin(angle), 0],
                         [0, -np.sin(angle), np.cos(angle), 0]])


    def projected_amplitudes(tensor, observer, axes):
        # Scalar a_s = e_{s,mu} F^{mu nu} u_nu, with real linear analyzers.
        return np.einsum("si,nij,j->ns", axes @ METRIC, tensor, METRIC @ observer)


    def covariance_table(amplitudes_a, amplitudes_b, weights):
        intensities_a = np.abs(amplitudes_a)**2
        intensities_b = np.abs(amplitudes_b)**2
        raw = np.einsum("n,ns,nt->st", weights, intensities_a, intensities_b)
        cov = raw - np.outer(weights @ intensities_a, weights @ intensities_b)
        if cov.sum() <= 0:
            raise AssertionError("Nonpositive covariance normalization.")
        return cov / cov.sum()


    def singlet_table(alpha, beta):
        signs = np.array([1.0, -1.0])
        return (1 - np.outer(signs, signs) * np.cos(2 * (alpha - beta))) / 4


    def correlation(table):
        return float(table[0, 0] + table[1, 1] - table[0, 1] - table[1, 0])


    def maxwell_residuals(k, tensor):
        """Algebraic coefficients of the source-free PDEs for F=F0*f(k.x).

        The PDEs are linear in f', so these checks apply to the entire pulse.
        """
        k_cov = METRIC @ k
        divergence = np.einsum("i,nij->nj", k_cov, tensor)
        lower = np.einsum("ai,nij,jb->nab", METRIC, tensor, METRIC)
        bianchi = []
        for i, j, h in itertools.combinations(range(4), 3):
            bianchi.append(k_cov[i]*lower[:, j, h]
                           + k_cov[j]*lower[:, h, i]
                           + k_cov[h]*lower[:, i, j])
        return float(np.max(np.abs(divergence))), float(np.max(np.abs(bianchi)))


    def verify():
        rng = np.random.default_rng(SEED)
        z, weights = gaussian_source()
        electric_a = np.column_stack((z, np.zeros(len(z))))
        electric_b = np.column_stack((z[:, 1].conj(), -z[:, 0].conj(), np.zeros(len(z))))
        directions = [np.array([0., 0., 1.]), np.array([0., 0., -1.])]
        wavevectors = [np.r_[1., direction] for direction in directions]
        tensors = [electromagnetic_tensor(e, n)
                   for e, n in zip((electric_a, electric_b), directions)]
        events = [np.array([4., 0., 0., 4.]), np.array([4., 0., 0., -4.])]
        observer = np.array([1., 0., 0., 0.])
        # Four CHSH settings, plus generic settings, including perfect anticorrelation.
        contexts = [(0., np.pi/8), (0., -np.pi/8),
                    (np.pi/4, np.pi/8), (np.pi/4, -np.pi/8), (0.27, 0.27)]
        contexts += [tuple(pair) for pair in rng.uniform(-np.pi, np.pi, (12, 2))]
        velocities = [np.zeros(3), np.array([0., 0., .6]), np.array([0., 0., -.6]),
                      np.array([.8, 0., 0.]), np.array([0., .8, 0.]),
                      np.array([.3, -.4, .5]), np.array([0., 0., .99])]
        for _ in range(20):
            direction = rng.normal(size=3)
            velocities.append(direction / np.linalg.norm(direction) * rng.uniform(.05, .95))

        errors = {}
        def record(name, value):
            errors[name] = max(errors.get(name, 0.), float(np.max(np.abs(value))))

        record("source_weight_normalization", weights.sum() - 1)
        record("source_second_moments", np.einsum("n,ni,nj->ij", weights, z, z.conj()) - np.eye(2))
        record("source_fourth_moments", weights @ (np.abs(z)**4) - 2)
        records = []
        reference_tables = None
        sample_points = rng.normal(size=(24, 4))
        # Include the profile interior, boundary and exterior along each null coordinate.
        sample_points = np.vstack((sample_points, [[t, 0., 0., 0.]
                                                  for t in (0., .15, -.4, .79, .8, 1.2)]))
        for velocity in velocities:
            matrix = boost(velocity)
            record("lorentz_metric", matrix.T @ METRIC @ matrix - METRIC)
            observer_prime = matrix @ observer
            record("observer_norm", observer_prime @ METRIC @ observer_prime + 1)
            transformed = []
            for tensor, k, event, direction in zip(tensors, wavevectors, events, directions):
                k_prime, event_prime = matrix @ k, matrix @ event
                tensor_prime = transform_tensor(matrix, tensor)
                record("null_wavevector", k_prime @ METRIC @ k_prime)
                record("front_speed_minus_c", np.linalg.norm(k_prime[1:] / k_prime[0]) - 1)
                divergence, bianchi = maxwell_residuals(k_prime, tensor_prime)
                record("maxwell_divergence", divergence)
                record("maxwell_bianchi", bianchi)
                phase = k @ METRIC @ event
                phase_prime = k_prime @ METRIC @ event_prime
                record("event_phase", phase_prime - phase)
                transformed.append(tensor_prime * pulse(phase_prime))
                for point in sample_points:
                    xi = k @ METRIC @ point
                    xi_prime = k_prime @ METRIC @ (matrix @ point)
                    record("profile_phase", xi_prime - xi)
                    record("profile_value", pulse(xi_prime) - pulse(xi))
                # Independent E/B boost formula verifies the tensor sign convention.
                electric = tensor[:, 0, 1:]
                magnetic = np.cross(direction, electric)
                gamma = matrix[0, 0]
                expected_e = gamma*(electric + np.cross(velocity, magnetic))
                expected_e -= gamma**2/(gamma+1)*np.outer(electric @ velocity, velocity)
                expected_b = gamma*(magnetic - np.cross(velocity, electric))
                expected_b -= gamma**2/(gamma+1)*np.outer(magnetic @ velocity, velocity)
                magnetic_prime = np.column_stack((tensor_prime[:, 2, 3],
                                                   tensor_prime[:, 3, 1], tensor_prime[:, 1, 2]))
                record("electric_boost_formula", tensor_prime[:, 0, 1:] - expected_e)
                record("magnetic_boost_formula", magnetic_prime - expected_b)

            tables = []
            for alpha, beta in contexts:
                amplitudes = []
                for tensor, tensor_prime, angle in zip(tensors, transformed, (alpha, beta)):
                    axes = analyzer_axes(angle)
                    axes_prime = axes @ matrix.T
                    record("axes_orthonormality", axes_prime @ METRIC @ axes_prime.T - np.eye(2))
                    record("axes_observer_orthogonality", axes_prime @ METRIC @ observer_prime)
                    local = projected_amplitudes(tensor_prime, observer_prime, axes_prime)
                    reference = projected_amplitudes(tensor, observer, axes)
                    record("projected_amplitudes", local - reference)
                    amplitudes.append(local)
                table = covariance_table(*amplitudes, weights)
                tables.append(table)
                record("singlet_table", table - singlet_table(alpha, beta))
                record("marginals", np.r_[table.sum(axis=0), table.sum(axis=1)] - .5)
                record("probability_normalization", table.sum() - 1)
                if table.min() < -TOL:
                    raise AssertionError("Negative normalized covariance in the ideal-pair test.")
            tables = np.array(tables)
            if reference_tables is None:
                reference_tables = tables.copy()
            record("tables_between_frames", tables - reference_tables)
            correlations = [correlation(table) for table in tables[:4]]
            chsh = abs(correlations[0] + correlations[1] + correlations[2] - correlations[3])
            record("chsh_minus_tsirelson", chsh - 2*np.sqrt(2))
            event_a, event_b = [matrix @ event for event in events]
            separation = event_b - event_a
            record("spacelike_interval", separation @ METRIC @ separation - 64)
            records.append({"boost_velocity_over_c": velocity.tolist(),
                            "speed_over_c": float(np.linalg.norm(velocity)),
                            "chsh": float(chsh),
                            "event_times": {"A": float(event_a[0]), "B": float(event_b[0])}})

        # Independent quadrature order: degree-four moments must already be exact at order 3.
        z4, weights4 = gaussian_source(4)
        a4 = np.column_stack((z4, np.zeros(len(z4))))
        b4 = np.column_stack((z4[:, 1].conj(), -z4[:, 0].conj(), np.zeros(len(z4))))
        f4 = [electromagnetic_tensor(e, n) for e, n in zip((a4, b4), directions)]
        for index, (alpha, beta) in enumerate(contexts):
            a = projected_amplitudes(f4[0], observer, analyzer_axes(alpha))
            b = projected_amplitudes(f4[1], observer, analyzer_axes(beta))
            record("quadrature_order_3_vs_4", covariance_table(a, b, weights4) - reference_tables[index])

        failures = {name: value for name, value in errors.items() if not value < TOL}
        if failures:
            raise AssertionError(f"Relativistic consistency checks failed: {failures}")
        if not (records[1]["event_times"]["A"] < records[1]["event_times"]["B"]
                and records[2]["event_times"]["A"] > records[2]["event_times"]["B"]):
            raise AssertionError("Expected reversal of spacelike event ordering.")

        return {"scope": "Ideal pair embedded in free Maxwell plane-fronted pulses; passive Lorentz changes only",
                "units": "c_light=1, metric=(-,+,+,+)",
                "numpy_version": np.__version__, "seed": SEED, "passed": True,
                "absolute_tolerance": TOL, "frames": len(velocities),
                "setting_pairs_per_frame": len(contexts), "tables_tested": len(velocities)*len(contexts),
                "quadrature_nodes": len(weights), "cross_check_quadrature_nodes": len(weights4),
                "max_absolute_errors": errors,
                "chsh_min": min(r["chsh"] for r in records),
                "chsh_max": max(r["chsh"] for r in records),
                "frames_detail": records,
                "limitations": ["No localized finite-energy 3D packet or source-preparation dynamics",
                                "No dynamical detection mechanism; readout is a stipulated joint covariance law",
                                "No prediction for a physically changed detector/source velocity",
                                "No gravity, massive particles, general quantum dynamics or sequential measurement test",
                                "Not an experimental Bell test; integration nodes are not detection events"]}
    return SimpleNamespace(**locals())


def preparation_suite():
    """Proper-time relaxation and incomplete-coherence Maxwell readout.

    New, limited completion of the amplitude model; not a derivation of the
    source coupling from electromagnetism. Units c_light=1, metric (-+++).
    Passive boosts transform the same source, fields and detector tetrads.
    Run with Python + NumPy; the existing Maxwell companion is imported.
    """
    from pathlib import Path
    import importlib.util
    import json
    import numpy as np

    ROOT = Path(__file__).resolve().parents[1]
    mx = maxwell_namespace()


    def relax(delta0, tau, kappa=1.):
        return 2 * np.arctan(np.exp(-kappa * tau) * np.tan(delta0 / 2))


    def run():
        errors = {}
        checks = {}

        def check(name, actual, expected, tolerance=2e-10):
            value = float(np.max(np.abs(np.asarray(actual) - expected)))
            errors[name] = max(value, errors.get(name, 0.))
            checks[name] = checks.get(name, 0) + 1
            if not np.isfinite(value) or value > tolerance:
                raise AssertionError((name, value, tolerance))

        # Independent quadrature over the actual initially uniform phase law.
        n_phase = 65536
        delta0 = -np.pi + (np.arange(n_phase) + .5) * 2*np.pi/n_phase
        durations = [0., .3, 1., 2., 4., 8.]
        velocities = [np.zeros(3), np.array([.6, 0., 0.]), np.array([0., 0., .8]),
                      np.array([.2, .3, .4]), np.array([0., .99, 0.]),
                      np.array([.7, -.4, .3])]
        source_u = np.array([1., 0., 0., 0.])
        detector_u = source_u.copy()
        contexts = [(0., np.pi/8), (0., -np.pi/8),
                    (np.pi/4, np.pi/8), (np.pi/4, -np.pi/8), (.23, .79)]
        z, gaussian_weights = mx.gaussian_source(order=3)
        signs = np.outer([1., -1.], [1., -1.])
        rows = []

        for tau in durations:
            delta = relax(delta0, tau)
            coherence = float(np.mean(np.cos(delta)))
            check('relaxation_integral', coherence, np.tanh(tau/2), 1e-12)
            check('phase_sine_symmetry', np.mean(np.sin(delta)), 0.)
            # A two-phase distribution has the same cosine and zero sine moment.
            # For this family of intensity covariances it is an EXACT moment
            # reduction, not a claim that the full phase distributions coincide.
            phase = np.arccos(coherence)
            fields_a, fields_b, weights = [], [], []
            for d in [-phase, phase]:
                a0 = z
                b0 = np.column_stack((np.exp(1j*d/2)*z[:, 1].conj(),
                                      -np.exp(-1j*d/2)*z[:, 0].conj()))
                for phi in np.arange(4)*np.pi/4:
                    rot = np.array([[np.cos(phi), -np.sin(phi)],
                                    [np.sin(phi), np.cos(phi)]])
                    fields_a.append(np.column_stack((a0 @ rot.T, np.zeros(len(z)))))
                    fields_b.append(np.column_stack((b0 @ rot.T, np.zeros(len(z)))))
                    weights.append(gaussian_weights/8)
            weights = np.concatenate(weights)
            tensors = [mx.electromagnetic_tensor(np.concatenate(a), n)
                       for a, n in zip((fields_a, fields_b),
                                       (np.array([0., 0., 1.]), np.array([0., 0., -1.])))]
            visibility = (1+coherence)/2
            for velocity in velocities:
                boost = mx.boost(velocity)
                u_prime = boost @ source_u
                endpoint = boost @ (tau*source_u)
                tau_prime = -u_prime @ mx.METRIC @ endpoint
                check('proper_clock_invariant', tau_prime, tau)
                if tau > 0:
                    check('minkowski_interval', endpoint @ mx.METRIC @ endpoint, -tau**2)
                gamma = u_prime[0]
                check('coordinate_time_dilation', endpoint[0], gamma*tau)
                check('relaxed_phase_same_event', relax(delta0, tau_prime), delta)
                check('coordinate_time_solution', relax(delta0, endpoint[0]/gamma), delta)

                # Independent tensor check of the proposed scalar transport law.
                phase_value = relax(.83, tau)
                grad = np.sin(phase_value) * (mx.METRIC @ source_u)
                grad_prime = np.linalg.inv(boost).T @ grad
                check('scalar_transport_equation', u_prime @ grad_prime, -np.sin(phase_value))
                # Numerical derivative of the transformed coordinate-time solution.
                h = 1e-5
                t = endpoint[0]
                derivative = (relax(.83, (t+h)/gamma) - relax(.83, (t-h)/gamma))/(2*h)
                check('time_dilated_ode', derivative, -np.sin(phase_value)/gamma, 1e-9)

                transformed = [mx.transform_tensor(boost, tensor) for tensor in tensors]
                tables = []
                for alpha, beta in contexts:
                    projections = []
                    for tensor, tensor_prime, angle in zip(tensors, transformed, (alpha, beta)):
                        axes = mx.analyzer_axes(angle)
                        amp = mx.projected_amplitudes(tensor_prime, boost @ detector_u,
                                                     axes @ boost.T)
                        reference = mx.projected_amplitudes(tensor, detector_u, axes)
                        check('projected_amplitudes_invariant', amp, reference)
                        projections.append(amp)
                    table = mx.covariance_table(*projections, weights)
                    target = (1-signs*visibility*np.cos(2*(alpha-beta)))/4
                    check('incomplete_coherence_table', table, target)
                    check('uniform_marginals', np.r_[table.sum(0), table.sum(1)], .5)
                    check('table_normalization', table.sum(), 1.)
                    tables.append(table)
                correlations = [mx.correlation(table) for table in tables[:4]]
                chsh = abs(correlations[0]+correlations[1]+correlations[2]-correlations[3])
                check('chsh_invariant', chsh, 2*np.sqrt(2)*visibility)
                rows.append({'source_proper_duration': tau, 'source_coordinate_duration': float(endpoint[0]),
                             'boost_velocity_over_c': velocity.tolist(),
                             'phase_coherence': coherence, 'linear_visibility': visibility,
                             'chsh': chsh})

        # Show that failing to dilate the source clock changes the experiment.
        tau = 1.
        gamma = 1/np.sqrt(1-.8**2)
        correct = np.tanh(tau/2)
        wrong = np.tanh(gamma*tau/2)
        if abs(correct-wrong) < .1:
            raise AssertionError('The negative control did not expose a clock error.')
        return {'passed': True, 'numpy_version': np.__version__,
                'scope': 'Proper-time scalar preparation and passive Maxwell readout of the phase family',
                'phase_quadrature_nodes': n_phase, 'field_quadrature_nodes': len(weights),
                'proper_durations': durations, 'frames': len(velocities),
                'tables_tested': len(rows)*len(contexts), 'checks': checks,
                'max_absolute_errors': errors,
                'negative_control_same_event_wrong_coordinate_clock': {
                    'proper_duration': tau, 'speed_over_c': .8, 'gamma': gamma,
                    'correct_coherence': float(correct), 'wrong_coherence': float(wrong),
                    'absolute_difference': float(abs(correct-wrong))},
                'rows': rows,
                'limits': ['Scalar phase and source proper clock are added hypotheses.',
                           'The contact interaction is not derived from Maxwell equations.',
                           'The underlying modes are transversely infinite plane-fronted pulses.',
                           'Only passive frame changes of the same experiment are tested.',
                           'No general quantum dynamics, gravitation or measurement-update dynamics is derived.']}
    return run()


def guidance_namespace():
    def free_gaussian(points, time, momentum, width=1.3):
        """Free Schrodinger packet and spatial gradient, hbar=m=1.

        Initial envelope exp(-r^2/(2 width^2) + i momentum.r).
        An irrelevant constant normalization is omitted.
        """
        center_coordinates = points - time * momentum
        complex_width = width**2 + 1j*time
        value = (1 + 1j*time/width**2)**(-1.5) * np.exp(
            -np.sum(center_coordinates**2, axis=1)/(2*complex_width)
            + 1j*(points @ momentum - .5*np.dot(momentum, momentum)*time))
        gradient = value[:, None] * (-center_coordinates/complex_width + 1j*momentum)
        expected_velocity = momentum + time*center_coordinates/(width**4 + time**2)
        return value, gradient, expected_velocity


    def guidance_velocity(internal_amplitude, envelope, gradient):
        # chi_s(r,t)=E_s*g(r,t), with two uncoupled internal modes.
        chi = internal_amplitude * envelope[:, None]
        grad_chi = internal_amplitude[:, :, None] * gradient[:, None, :]
        density = np.sum(np.abs(chi)**2, axis=1)
        current = np.imag(np.sum(chi.conj()[:, :, None]*grad_chi, axis=1))
        if np.any(density <= 0):
            raise AssertionError("Guidance tested only away from zero-density points.")
        return current / density[:, None]



    return SimpleNamespace(**locals())


def spatial_suite():
    """Restricted physical extensions of the Bell field model, NumPy only.

    Independent checks: local free Schrodinger modes and their joint moment;
    active detector motion in fixed Maxwell fields; isotropic non-Gaussian
    radial source statistics. All added physical assumptions are explicit.
    """
    from pathlib import Path
    import importlib.util
    import itertools
    import json
    import numpy as np

    ROOT = Path(__file__).resolve().parents[1]


    mx = maxwell_namespace()
    import model
    previous = guidance_namespace()
    errors, counts = {}, {}


    def check(name, actual, expected, tolerance=2e-10):
        err = float(np.max(np.abs(np.asarray(actual)-np.asarray(expected))))
        errors[name] = max(err, errors.get(name, 0.))
        counts[name] = counts.get(name, 0)+1
        if not np.isfinite(err) or err > tolerance:
            raise AssertionError((name, err, tolerance))


    def modes(points, time, branch):
        """Two orthonormal modes on a 3D periodic box with normalized volume.

        f0 is one plane wave; f1 is a superposition of two different momenta.
        All three Fourier wavevectors differ. hbar=m=1.
        """
        k = (np.array([[1., 0., 0.], [0., 2., 0.], [0., 0., -1.]]) if branch == 'A'
             else np.array([[0., 1., 0.], [-2., 0., 0.], [0., 0., 1.]]))
        energy = np.sum(k*k, axis=1)/2
        plane = np.exp(1j*(points @ k.T - time*energy))
        coefficients = np.array([[1., 0.], [0., 1/np.sqrt(2)], [0., 1j/np.sqrt(2)]])
        values = plane @ coefficients
        gradient = np.einsum('np,pd,pk->nkd', plane, 1j*k, coefficients)
        laplacian = (-2*plane*energy) @ coefficients
        return values, gradient, laplacian


    def schrodinger():
        rng = np.random.default_rng(20261230)
        points = rng.normal(size=(500, 3))
        e = rng.normal(size=(len(points), 2))+1j*rng.normal(size=(len(points), 2))
        velocities = []
        for theta in [0., .9]:
            g1, grad1, _ = previous.free_gaussian(points, .7, np.array([.8, .2, -.1]))
            g2, grad2, _ = previous.free_gaussian(points, .7, np.array([-.3, .7, .4]))
            g = g1+.65*np.exp(1j*theta)*g2
            grad = grad1+.65*np.exp(1j*theta)*grad2
            scalar_velocity = np.imag(g.conj()[:, None]*grad)/abs(g[:, None])**2
            actual = previous.guidance_velocity(e, g, grad)
            check('common_envelope_cancellation_with_two_momenta', actual, scalar_velocity)
            velocities.append(scalar_velocity)
        phase_effect = float(np.max(np.linalg.norm(velocities[1]-velocities[0], axis=1)))
        assert phase_effect > .1

        # Component-dependent envelopes: phase cancels for orthogonal internal
        # components, but their separate intensities now weight separate currents.
        chi = np.column_stack((e[:, 0]*g1, e[:, 1]*g2))
        grad_chi = np.stack((e[:, 0, None]*grad1, e[:, 1, None]*grad2), axis=1)
        density = np.sum(abs(chi)**2, axis=1)
        current = np.imag(np.sum(chi.conj()[:, :, None]*grad_chi, axis=1))
        v1 = np.imag(g1.conj()[:, None]*grad1)/abs(g1[:, None])**2
        v2 = np.imag(g2.conj()[:, None]*grad2)/abs(g2[:, None])**2
        weighted = (abs(chi[:, 0, None])**2*v1+abs(chi[:, 1, None])**2*v2)/density[:, None]
        check('orthogonal_modes_weighted_velocity', current/density[:, None], weighted)

        z, weights = mx.gaussian_source()
        eb = np.column_stack((z[:, 1].conj(), -z[:, 0].conj()))
        x = rng.uniform(-np.pi, np.pi, (23, 3))
        y = rng.uniform(-np.pi, np.pi, (29, 3))
        for time in [0., .4, 1.3]:
            a, ga, la = modes(x, time, 'A')
            b, gb, lb = modes(y, time, 'B')
            fa, fb = z @ a.T, eb @ b.T
            moment = np.einsum('n,nx,ny->xy', weights, fa, fb)
            psi = (a[:, 0, None]*b[None, :, 1]-a[:, 1, None]*b[None, :, 0])/np.sqrt(2)
            check('spatial_moment_represents_entangled_wave', moment, -np.sqrt(2)*psi)
            raw = np.einsum('n,nx,ny->xy', weights, abs(fa)**2, abs(fb)**2)
            covariance = raw - np.outer(weights @ abs(fa)**2, weights @ abs(fb)**2)
            check('spatial_covariance_equals_twice_born_density', covariance, 2*abs(psi)**2)
            h = 2e-5
            shifted = []
            for shifted_time in [time-h, time+h]:
                ap = modes(x, shifted_time, 'A')[0]
                bp = modes(y, shifted_time, 'B')[0]
                shifted.append(np.einsum('n,nx,ny->xy', weights, z @ ap.T, eb @ bp.T))
            finite_derivative = (shifted[1]-shifted[0])/(2*h)
            rhs = -.5*np.einsum('n,nx,ny->xy', weights, z @ la.T, fb)
            rhs -= .5*np.einsum('n,nx,ny->xy', weights, fa, eb @ lb.T)
            check('joint_schrodinger_finite_time_derivative', 1j*finite_derivative, rhs, 3e-8)

        grid = np.array(list(itertools.product(np.arange(8)*2*np.pi/8, repeat=3)))
        a = modes(grid, .7, 'A')[0]
        b = modes(grid, .7, 'B')[0]
        check('spatial_mode_orthonormality_A', a.conj().T @ a/len(grid), np.eye(2))
        check('spatial_mode_orthonormality_B', b.conj().T @ b/len(grid), np.eye(2))
        psi = (a[:, 0, None]*b[None, :, 1]-a[:, 1, None]*b[None, :, 0])/np.sqrt(2)
        check('spatial_born_density_normalization', np.mean(abs(psi)**2), 1.)

        # Compare the represented state's logarithmic derivative at fixed x,
        # for two remote positions. This is not the local field's guide law.
        x0 = np.array([[.2, .3, .4]])
        y0 = np.array([[.5, .9, .1], [1.2, .6, 1.4]])
        a, ga, _ = modes(x0, .7, 'A')
        b = modes(y0, .7, 'B')[0]
        psi = (a[0, 0]*b[:, 1]-a[0, 1]*b[:, 0])/np.sqrt(2)
        grad_psi = (ga[0, 0]*b[:, 1, None]-ga[0, 1]*b[:, 0, None])/np.sqrt(2)
        represented_velocity = np.imag(psi.conj()[:, None]*grad_psi)/abs(psi[:, None])**2
        difference = float(np.linalg.norm(represented_velocity[0]-represented_velocity[1]))
        assert difference > .01
        return {'scope': 'Local 3D nonrelativistic free equations; normalized periodic modes for joint moment',
                'common_envelope_points': len(points),
                'velocity_change_when_local_superposition_phase_changes': phase_effect,
                'joint_moment_times': [0., .4, 1.3],
                'joint_points_per_time': len(x)*len(y),
                'normalization_grid_points_per_branch': len(grid),
                'represented_bohm_velocity_at_same_x_two_y': represented_velocity.tolist(),
                'represented_velocity_difference': difference,
                'interpretation': 'State-moment evolution matches; identifying this with per-realization local trajectories is an additional claim.'}


    def transverse_axes(direction, orientation):
        first = np.array([1., 0., 0.])-direction[0]*direction
        first /= np.linalg.norm(first)
        second = orientation*np.cross(direction, first)
        return np.array([first, second])


    def beam_fields(coefficients, direction, orientation):
        axes = transverse_axes(direction, orientation)
        return mx.electromagnetic_tensor(coefficients @ axes, direction)


    def detector_axes(velocity, direction, orientation):
        boost = mx.boost(velocity)
        rest_k = boost @ np.r_[1., direction]
        n_rest = rest_k[1:]/rest_k[0]
        rest_axes = np.column_stack((np.zeros(2), transverse_axes(n_rest, orientation)))
        inverse = mx.boost(-np.asarray(velocity))
        return inverse @ np.array([1., 0., 0., 0.]), rest_axes @ inverse.T, float(rest_k[0])


    def active_detectors():
        z, weights = mx.gaussian_source()
        eb = np.column_stack((z[:, 1].conj(), -z[:, 0].conj()))
        contexts = [(0., np.pi/8), (0., -np.pi/8),
                    (np.pi/4, np.pi/8), (np.pi/4, -np.pi/8), (.23, .79)]
        configs = [(np.zeros(3), np.array(v)) for v in
                   ([0., 0., 0.], [0., 0., .7], [0., 0., -.7],
                    [.3, .4, .5], [.9, 0., 0.], [.4, -.5, .6])]
        configs.append((np.array([.2, -.4, .1]), np.array([-.3, .25, .5])))
        rows = []
        for va, vb in configs:
            maps, dopplers, screens = [], [], []
            for v, n, orientation, coefficients in [
                    (va, np.array([0., 0., 1.]), 1, z),
                    (vb, np.array([0., 0., -1.]), -1, eb)]:
                u, axes, d = detector_axes(v, n, orientation)
                unit_fields = beam_fields(np.eye(2), n, orientation)
                mapping = mx.projected_amplitudes(unit_fields, u, axes).T
                check('active_single_ray_isotropic_doppler_gain', mapping.conj().T @ mapping, d*d*np.eye(2))
                rotation = mapping.real/d
                check('active_screen_rotation_unitary', rotation.T @ rotation, np.eye(2))
                maps.append(rotation)
                dopplers.append(d)
                screens.append(mx.projected_amplitudes(beam_fields(coefficients, n, orientation), u, axes))
            fixed, compensated = [], []
            for alpha, beta in contexts:
                bases = [model.linear_basis(alpha).real, model.linear_basis(beta).real]
                amplitudes = [screen @ base for screen, base in zip(screens, bases)]
                table = mx.covariance_table(*amplitudes, weights)
                effective = [r.T @ base for r, base in zip(maps, bases)]
                target = model.born_table(model.projector(model.SINGLET), effective)
                check('active_detector_table_vs_effective_quantum_bases', table, target)
                fixed.append(mx.correlation(table))
                amps_corrected = [screen @ r @ base for screen, r, base in zip(screens, maps, bases)]
                corrected = mx.covariance_table(*amps_corrected, weights)
                check('active_detector_compensated_singlet', corrected, mx.singlet_table(alpha, beta))
                compensated.append(mx.correlation(corrected))
            signs = np.array([1., 1., 1., -1.])
            s_compensated = abs(float(signs @ compensated[:4]))
            check('active_compensated_chsh', s_compensated, 2*np.sqrt(2))
            rows.append({'velocity_A': va.tolist(), 'velocity_B': vb.tolist(),
                         'D_A': dopplers[0], 'D_B': dopplers[1],
                         'screen_rotations': [r.tolist() for r in maps],
                         'fixed_screen_angle_CHSH': abs(float(signs @ fixed[:4])),
                         'compensated_CHSH': s_compensated})

        # A finite angular mixture. Alice stays at rest, so its conditional
        # mean intensity is constant and no extra covariance-of-means appears.
        vb = np.array([.4, -.5, .6])
        directions_b = []
        for theta, phi in [(-.6, .3), (0., 0.), (.6, 1.2)]:
            directions_b.append(np.array([np.sin(theta)*np.cos(phi),
                                          np.sin(theta)*np.sin(phi), -np.cos(theta)]))
        prior = np.array([.25, .5, .25])
        all_a, all_b, all_weights, states, state_weights = [], [], [], [], []
        for p, nb in zip(prior, directions_b):
            screen, rotations, dopplers = [], [], []
            for v, n, orientation, coefficients in [
                    (np.zeros(3), -nb, 1, z), (vb, nb, -1, eb)]:
                u, axes, d = detector_axes(v, n, orientation)
                matrix = mx.projected_amplitudes(beam_fields(np.eye(2), n, orientation), u, axes).T/d
                check('angular_channel_unitary', matrix.conj().T @ matrix, np.eye(2))
                rotations.append(matrix)
                dopplers.append(d)
                screen.append(mx.projected_amplitudes(beam_fields(coefficients, n, orientation), u, axes))
            all_a.append(screen[0]); all_b.append(screen[1]); all_weights.append(p*weights)
            states.append(np.kron(*rotations) @ model.SINGLET)
            state_weights.append(p*dopplers[0]**2*dopplers[1]**2)
        state_weights = np.asarray(state_weights)/sum(state_weights)
        rho = sum(p*model.projector(ket) for p, ket in zip(state_weights, states))
        a, b, w = np.concatenate(all_a), np.concatenate(all_b), np.concatenate(all_weights)
        for alpha, beta in contexts:
            ua, ub = model.linear_basis(alpha), model.linear_basis(beta)
            table = mx.covariance_table(a @ ua.conj(), b @ ub.conj(), w)
            check('angular_mixture_matches_quantum_density', table, model.born_table(rho, [ua, ub]))
            check('angular_mixture_no_signalling', np.r_[table.sum(0), table.sum(1)], .5)
        return {'scope': 'Physically moving ideal broadband detector in fixed Maxwell fields; complete transverse screens',
                'single_ray_configurations': rows,
                'single_ray_tables': len(rows)*len(contexts),
                'angular_mixture': {'source_direction_probabilities': prior.tolist(),
                                    'covariance_normalized_direction_weights': state_weights.tolist(),
                                    'CHSH_max_all_bases': float(model.chsh_max(rho)),
                                    'purity': float(np.trace(rho@rho).real),
                                    'assumption': 'Direction-resolving transverse channels are combined without retaining the direction label; Alice stationary; amplitudes measured at equal pulse profile.'}}


    def isotropic_source(q2):
        """Q=norm(z)^2; mean Q=2, mean Q^2=q2. U(2)-isotropic angular moments."""
        nodes, p_weights = np.polynomial.legendre.leggauss(3)
        p_values = (nodes+1)/2
        p_weights = p_weights/2
        if q2 == 4:
            powers, probabilities = [2.], [1.]
        else:
            powers = [1., q2-2.]
            upper_prob = 1/(q2-3.)
            probabilities = [1-upper_prob, upper_prob]
        fields, weights = [], []
        phases = np.arange(5)*2*np.pi/5
        for q, pq in zip(powers, probabilities):
            for p, pp in zip(p_values, p_weights):
                for theta, phi in itertools.product(phases, repeat=2):
                    fields.append(np.sqrt(q)*np.array([np.sqrt(p)*np.exp(1j*theta),
                                                      np.sqrt(1-p)*np.exp(1j*phi)]))
                    weights.append(pq*pp/25)
        return np.array(fields), np.array(weights)


    def radial_robustness():
        rng = np.random.default_rng(48)
        bases = [(np.eye(2), np.eye(2))] + [(model.random_basis(rng), model.random_basis(rng)) for _ in range(8)]
        rows = []
        for q2 in [4., 5., 6., 8., 12.]:
            z, weights = isotropic_source(q2)
            eb = np.column_stack((z[:, 1].conj(), -z[:, 0].conj()))
            q = np.sum(abs(z)**2, axis=1)
            check('radial_mean_power', weights @ q, 2.)
            check('radial_second_power_moment', weights @ q**2, q2)
            minimum = np.inf
            for ua, ub in bases:
                a, b = z @ ua.conj(), eb @ ub.conj()
                ia, ib = abs(a)**2, abs(b)**2
                raw = np.einsum('n,ns,nt->st', weights, ia, ib)
                cov = raw-np.outer(weights @ ia, weights @ ib)
                target_born = model.born_table(model.projector(model.SINGLET), [ua, ub])
                h = q2/6
                target_cov = (h-1)*np.ones((2, 2))+2*h*target_born
                check('non_gaussian_radial_covariance', cov, target_cov)
                check('radial_covariance_normalization', cov.sum(), q2-4)
                minimum = min(minimum, float(cov.min()))
                if q2 >= 6:
                    w = q2/(3*(q2-4))
                    check('radial_normalized_table_werner', cov/cov.sum(),
                          model.born_table(model.rho_werner(w), [ua, ub]))
            rows.append({'mean_Q_squared': q2, 'minimum_covariance_including_aligned_bases': minimum,
                         'covariance_sum': q2-4,
                         'valid_table_all_bases': q2 >= 6,
                         'visibility_if_defined': q2/(3*(q2-4)) if q2 > 4 else None,
                         'power_law': 'Q=2' if q2 == 4 else f'Q=1 or {q2-2:g}',
                         'non_gaussian': True})
        return {'scope': 'Perfect phase lock; independent radial power and U(2)-isotropic direction; moments exact through fourth order',
                'complex_basis_pairs_per_power_law': len(bases), 'rows': rows}
    return {'schrodinger': schrodinger(), 'active_detectors': active_detectors(), 'radial_robustness': radial_robustness(), 'max_absolute_errors': errors, 'check_counts': counts, 'passed': True, 'numpy_version': np.__version__}


def clarification_suite():
    """Independent numerical checks of the explanations restored from old drafts."""
    from pathlib import Path
    import importlib.util
    import json
    import sys
    import numpy as np

    HERE = Path(__file__).resolve().parent
    ROOT = HERE.parent
    sys.path.insert(0, str(ROOT/'code'))
    import model as m
    import simulation as historical

    errors, counts = {}, {}

    def check(name, actual, expected, tolerance=2e-11):
        err = float(np.max(np.abs(np.asarray(actual)-np.asarray(expected))))
        assert np.isfinite(err) and err <= tolerance, (name, err)
        errors[name] = max(errors.get(name, 0.), err)
        counts[name] = counts.get(name, 0)+1

    def concurrence(rho):
        # Hermitian square-root form avoids spurious complex eigenvalues.
        vals, vecs = np.linalg.eigh(rho)
        root = (vecs*np.sqrt(np.maximum(vals, 0))) @ vecs.conj().T
        yy = np.kron(m.Y, m.Y)
        r = root @ yy @ rho.conj() @ yy @ root
        vals = np.maximum(np.linalg.eigvalsh((r+r.conj().T)/2), 0)
        roots = np.sqrt(vals)[::-1]
        return max(0., float(roots[0]-sum(roots[1:])))

    def run():
        z, wz = m.gaussian_quadrature(1, order=3)
        z = z[:, 0]
        angles = np.arange(12)*np.pi/12
        contexts = [(0., 0.), (.2, .7), (0., np.pi/8), (.23, 1.1)]
        c0_table = None
        for c in [0., .2, .5, .8, 1.]:
            fields_a, fields_b, weights = [], [], []
            for delta in [np.arccos(c), -np.arccos(c)]:
                for phi in angles:
                    a, b = m.pair_fields(z, delta, m.linear_basis(phi))
                    fields_a.append(a); fields_b.append(b); weights.append(wz/24)
            a, b, w = np.concatenate(fields_a), np.concatenate(fields_b), np.concatenate(weights)
            for alpha, beta in contexts:
                ua, ub = m.linear_basis(alpha), m.linear_basis(beta)
                fa, fb = a @ ua.conj(), b @ ub.conj()
                ia, ib = abs(fa)**2, abs(fb)**2
                check('local_mean_intensities', np.r_[w@ia, w@ib], np.ones(4))
                check('local_second_intensity_moments', np.r_[w@ia**2, w@ib**2], np.full(4, 2.))
                check('within_branch_port_product', [w@(ia[:, 0]*ia[:, 1]), w@(ib[:, 0]*ib[:, 1])], [1., 1.])
                raw, cov = m.pair_statistics(a, b, ua, ub, w)
                check('phase_family_covariance_table', cov/2, m.born_table(m.rho_phase(c), [ua, ub]))
                check('v50_analytical_table', historical.target_table(alpha, beta, c), cov/2)
                if c == 0 and alpha == beta == 0:
                    c0_table = (cov/2).tolist()
                    check('zero_coherence_nonzero_covariance', cov, [[.25, .75], [.75, .25]])

        # Different source measures: a circle of linear polarizations and a
        # complex isotropic direction, followed by separate I/Q readouts.
        phi = np.arange(32)*np.pi/32
        nodes, wn = np.polynomial.legendre.leggauss(4)
        direction, wd = [], []
        for p, wp in zip((nodes+1)/2, wn/2):
            for theta in np.arange(8)*2*np.pi/8:
                direction.append([np.sqrt(p), np.sqrt(1-p)*np.exp(1j*theta)])
                wd.append(wp/8)
        direction, wd = np.asarray(direction), np.asarray(wd)
        partner = np.column_stack((direction[:, 1].conj(), -direction[:, 0].conj()))
        for alpha in [0., .2, .8]:
            for beta in [0., -.4, .9]:
                expected = -np.cos(2*(alpha-beta))/2
                actual = -np.mean(np.cos(2*(alpha-phi))*np.cos(2*(beta-phi)))
                check('linear_malus_half_amplitude', actual, expected)
                ua, ub = m.linear_basis(alpha), m.linear_basis(beta)
                fractions_a, fractions_b = abs(direction@ua.conj())**2, abs(partner@ub.conj())**2
                table = np.einsum('n,ns,nt->st', wd, fractions_a, fractions_b)
                target = (1-np.outer([1,-1],[1,-1])*np.cos(2*(alpha-beta))/3)/4
                check('complex_source_I_over_Q_third_amplitude', table, target)

        circular = np.linalg.eigh(m.Y)[1][:, ::-1]
        for r in [0., .1, .3, .7, 1.]:
            for c in [0., .2, .5, .8, 1.]:
                rho = r*m.rho_phase(c)+(1-r)*np.eye(4)/4
                tensor = m.correlation_tensor(rho)
                v, y = -tensor[0, 0], tensor[1, 1]
                check('noise_coherence_tensor', tensor, np.diag([-r*(1+c)/2, -r*c, -r*(1+c)/2]))
                check('reconstruct_white_noise_weight', 2*v+y, r)
                if r > 0:
                    check('reconstruct_phase_coherence', -y/(2*v+y), c)
        check('circular_anisotropic_half', m.born_table(m.rho_phase(.5), [circular]*2)[0,0], 1/8)
        check('circular_werner_matching_linear_visibility', m.born_table(m.rho_werner(.75), [circular]*2)[0,0], 1/16)

        phase_rows = []
        for fixed, delta in [(True, np.pi/2), (True, np.pi/3), (False, np.pi/3), (False, np.pi/2)]:
            phases = [delta] if fixed else [delta, -delta]
            rho = sum(m.projector(m.phase_state(d)) for d in phases)/len(phases)
            q = np.mean(np.exp(1j*np.asarray(phases)))
            # Concurrence at rank-deficient states is sensitive to sqrt(roundoff).
            check('phase_modulus_concurrence_before_orientation_average', concurrence(rho), abs(q), 5e-8)
            averaged = np.zeros((4,4), complex)
            for angle in angles:
                u = np.kron(m.linear_basis(angle), m.linear_basis(angle))
                averaged += u@rho@u.conj().T/len(angles)
            check('phase_orientation_average', averaged, m.rho_phase(max(0., float(q.real))))
            phase_rows.append({'fixed_phase': fixed, 'delta': delta, 'q_real': float(q.real),
                               'q_modulus': float(abs(q)), 'before_concurrence': concurrence(rho)})

        result = {'passed': True, 'counts': counts, 'max_absolute_errors': errors,
                  'c0_equal_settings_table': c0_table, 'phase_examples': phase_rows,
                  'scope': 'Restored explanatory identities; not new detector dynamics.',
                  'numpy_version': np.__version__}
        return result

    return run()


def main():
    suites = {'core': core_suite, 'extensions': extension_suite,
              'maxwell': lambda: maxwell_namespace().verify(),
              'preparation': preparation_suite, 'spatial': spatial_suite,
              'clarifications': clarification_suite}
    results = {}
    for name, run in suites.items():
        results[name] = run()
        print(name + ': PASS', flush=True)
    report = {'status': 'PASS', 'python': platform.python_version(),
              'numpy': np.__version__, 'suites': results}
    (REPORTS/'verification.json').write_text(json.dumps(report, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')
    print('All suites passed; reports/verification.json')

if __name__ == '__main__':
    main()

