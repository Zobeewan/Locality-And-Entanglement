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
from Bell_test_50 import assemble_fields, intensities, cyclic_pair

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
        'source': 'code/Bell_test_50.py, version 50.1',
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(report, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
