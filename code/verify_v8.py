"""Independent moment quadratures and consistency checks; no external data.

Run: python code/verify_v8.py. Assertions are scientific regression checks,
not evidence that the collective sampling postulate is a detector mechanism.
"""
from pathlib import Path
import itertools
import json
import platform
import numpy as np
import model_v8 as m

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
    out = ROOT/'reports/v8_verification.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({'status': 'PASS', 'checks': sum(counts.values()), 'report': str(out),
                      'max_exact_error': max(v for k, v in errors.items()
                                             if k not in ['collective_sampler', 'monte_carlo_covariance']),
                      'monte_carlo_error': mc_error}))


if __name__ == '__main__':
    main()
