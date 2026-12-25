"""Seeded Monte Carlo demonstrations of pair covariances or N-field moments."""
from pathlib import Path
import argparse
import json
import numpy as np
import model_v8 as m


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--mode', choices=['pair', 'ghz'], default='pair')
    parser.add_argument('--samples', type=int, default=300000)
    parser.add_argument('--seed', type=int, default=20261225)
    parser.add_argument('--c', type=float, default=.5)
    parser.add_argument('--epsilon', type=float, default=.2)
    parser.add_argument('--n', type=int, default=3)
    parser.add_argument('--output', type=Path, default=None)
    args = parser.parse_args()
    if args.samples < 100 or args.n < 2 or args.n > 8:
        parser.error('samples >= 100 and 2 <= n <= 8 required for this demonstration')
    m.unit_interval(args.c, 'c'); m.unit_interval(args.epsilon, 'epsilon')
    rng = np.random.default_rng(args.seed)
    report = {key: value for key, value in vars(args).items() if key != 'output'}
    if args.mode == 'pair':
        z = (rng.normal(size=(args.samples, 2))+1j*rng.normal(size=(args.samples, 2)))/np.sqrt(2)
        delta0 = rng.uniform(-np.pi, np.pi, args.samples)
        delta = 2*np.arctan((1-args.c)/(1+args.c)*np.tan(delta0/2))
        rotations = m.clifford_rotations()
        labels = rng.integers(24, size=args.samples)
        noises = rng.choice(4, size=args.samples, p=[1-3*args.epsilon/4]+[args.epsilon/4]*3)
        a = np.empty_like(z); b = np.empty_like(z)
        for k, unitary in enumerate(rotations):
            for l, noise in enumerate(m.PAULIS):
                selected = (labels == k) & (noises == l)
                a[selected], b[selected] = m.pair_fields(z[selected], delta[selected], unitary, noise)
        w = (1-args.epsilon)*m.isotropic_weight(args.c)
        values, targets, tables = [], [], []
        signs = np.outer([1, -1], [1, -1])
        for alpha, beta in [(0, np.pi/8), (0, -np.pi/8), (np.pi/4, np.pi/8), (np.pi/4, -np.pi/8)]:
            ua, ub = m.linear_basis(alpha), m.linear_basis(beta)
            raw, cov = m.pair_statistics(a, b, ua, ub)
            table = cov/cov.sum()
            target = m.born_table(m.rho_werner(w), [ua, ub])
            values.append(float(np.sum(signs*table)))
            targets.append(float(np.sum(signs*target)))
            tables.append({'alpha': alpha, 'beta': beta, 'T_covariance': table.tolist(),
                           'target': target.tolist(), 'T_raw': (raw/raw.sum()).tolist()})
        report.update(w=w, estimated_c=float(np.mean(np.cos(delta))), tables=tables,
                      S_covariance=abs(values[0]+values[1]+values[2]-values[3]),
                      S_target=2*np.sqrt(2)*w,
                      note='Centered estimates can be slightly negative at finite sample size; no clipping is applied.')
    else:
        z = (rng.normal(size=(args.samples, args.n-1, 2))
             +1j*rng.normal(size=(args.samples, args.n-1, 2)))/np.sqrt(2)
        fields = m.source_n(m.ghz(args.n), z)
        basis = np.linalg.eigh(m.X)[1][:, ::-1]
        moment = m.collective_moment(fields, [basis]*args.n)
        table_unscaled = abs(moment)**2/2
        table = table_unscaled/table_unscaled.sum()
        target = m.born_table(m.projector(m.ghz(args.n)), [basis]*args.n)
        report.update(table=table.tolist(), target=target.tolist(),
                      normalization_before_rescaling=float(table_unscaled.sum()),
                      max_absolute_error=float(np.max(abs(table-target))),
                      note='Collective amplitude estimator; finite-sample squared moments have sampling bias. c and epsilon apply only to pair mode.')
    out = args.output or Path(__file__).resolve().parents[1]/f'reports/simulation_{args.mode}.json'
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps({'report': str(out), **{key: value for key, value in report.items()
                      if key.startswith('S_') or key == 'max_absolute_error'}}))


if __name__ == '__main__':
    main()
