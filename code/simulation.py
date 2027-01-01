"""Bell 50: historical companion, packaged for manuscript v8.3.

Read README.md first. Examples from the edition root:
  python code/simulation.py --explore-only
  python code/simulation.py --pairs 100000 --coherence 1 --no-show

Figure 4 adds 'uniform eta (average)' to 'A given eta', and
'uniform B (average)' to 'A given B = -1' (v50.1).
Both marginalizations analytically give P(A=+1)=1/2 everywhere.
They change the displayed information, not preparation or event logs.

Three computational levels, in the order of the paper:
  1. prepare / assemble_fields / intensities: fields and local projections;
  2. covariance_table / target_table: empirical or analytical ensemble
     statistics; an individual intensity is not a covariance;
  3. cyclic_pair: signs assigned by the measurement principle P_det = T_C.

The third stage uses BOTH settings. It modifies no field.
Given eta, its deterministic prediction is the sign recorded in the log;
this calculation does not describe a detector's temporal evolution.
eta = arg(z_H) modulo pi reuses a preparation variable.

Conventions: radians in functions, degrees in the interface; physical
polarizer angles (the cosine uses twice their difference).
2 x 2 matrices: Alice rows (+,-), Bob columns (+,-).
All trials are counted. Dependencies: numpy, matplotlib.
Section numbers in historical function documentation refer to the earlier paper.
"""
from dataclasses import dataclass
from pathlib import Path
import argparse
import csv
import json
import platform
import sys

import numpy as np

VERSION = "50.1"  # Averages over eta or B; v49 laws and sampling preserved.
ROOT = Path(__file__).resolve().parents[1]
CONTEXTS = ((0., 22.5), (0., -22.5), (45., 22.5), (45., -22.5))
SIGNS = np.outer([1, -1], [1, -1])  # Product A*B in each table entry.
COLORS = {"target": "#252525", "covariance": "#ae641a", "cyclic": "#2364aa", "iq": "#248566"}


def validate_coherence(c):
    """c = mean cos(delta); the studied family has 0 <= c <= 1."""
    if not np.isfinite(c) or not 0 <= c <= 1:
        raise ValueError("Coherence must be in [0,1].")
    return float(c)


@dataclass
class Preparation:
    """A batch of N pairs prepared before analyzer choices (historical §§4,8).

    z, ea, eb: complex (N,2) arrays, H,V field components.
    delta: internal pair phase; phi: common rotation Phi (radians).
    eta: uniform readout phase on [0,pi), extracted from z_H.
    ua, ub: independent uniform variables for the I/Q reference only.
    These variables are not analyzer settings.
    """
    z: np.ndarray
    delta: np.ndarray
    phi: np.ndarray
    ea: np.ndarray
    eb: np.ndarray
    eta: np.ndarray
    ua: np.ndarray
    ub: np.ndarray

    def prefix(self, n):
        """Subset of the first n pairs, used for convergence."""
        return Preparation(*(getattr(self, name)[:n] for name in self.__dataclass_fields__))


def assemble_fields(z, delta, phi):
    """Construct the correlated fields, then rotate them together (historical §4).

    No analyzer angle enters this function. Conjugation and relative sign
    encode the source relation; delta controls coherence.
    """
    eb0 = np.column_stack((np.exp(.5j*delta)*z[:, 1].conj(),
                          -np.exp(-.5j*delta)*z[:, 0].conj()))
    cp, sp = np.cos(phi), np.sin(phi)
    def rotate(field):
        return np.column_stack((cp*field[:, 0]-sp*field[:, 1], sp*field[:, 0]+cp*field[:, 1]))
    return rotate(z), rotate(eb0)


def prepare(n, rng, coherence=1.):
    """Sample N independent realizations of the same preparation.

    Re/Im of each component have variance 1/2, hence <|z_j|²> = 1.
    r = (1-c)/(1+c) applies Appendix B relaxation to a uniform initial
    phase. eta is extracted after construction, with no additional draw.
    Sampling order is preserved to reproduce the 49.0 logs.
    """
    c = validate_coherence(coherence)
    if not isinstance(n, (int, np.integer)) or n < 1:
        raise ValueError("The number of pairs must be a positive integer.")
    z = (rng.normal(size=(n, 2))+1j*rng.normal(size=(n, 2)))/np.sqrt(2)
    delta0 = rng.uniform(-np.pi, np.pi, n)
    r = (1-c)/(1+c)
    delta = 2*np.arctan2(r*np.sin(delta0/2), np.cos(delta0/2))
    phi = rng.uniform(0, np.pi, n)
    ea, eb = assemble_fields(z, delta, phi)
    eta = np.remainder(np.angle(z[:, 0]), np.pi)
    return Preparation(z, delta, phi, ea, eb, eta, rng.random(n), rng.random(n))


def intensities(field, theta):
    """Port intensities (+,-) of one arm, shape (N,2), angle in radians.

    Real polarization projection followed by squared modulus. The sum of
    both columns is power Q in each realization. No distant setting or
    detection sign is used.
    """
    cp, sp = np.cos(theta), np.sin(theta)
    return np.column_stack((abs(cp*field[:, 0]+sp*field[:, 1])**2,
                            abs(-sp*field[:, 0]+cp*field[:, 1])**2))


def target_table(alpha, beta, c=1.):
    """Analytical T_C (historical §5), normalized, with marginals 1/2.

    Output shape (...,2,2) for scalar angles or broadcast-compatible grids.
    At c=1, this is the singlet law in the studied linear bases.
    """
    e = -(1+validate_coherence(c))/2*np.cos(2*(np.asarray(alpha)-beta))
    return (1+np.asarray(e)[..., None, None]*SIGNS)/4


def phase_offset(alpha, beta, c=1.):
    """Offset d = pi/2 P(A=B) from T_C (historical §8).

    d depends on context (alpha,beta); it is neither eta nor delta.
    It uses analytical covariance, not an estimate from the same batch.
    """
    v = (1+validate_coherence(c))/2
    return np.pi/4*(1-v*np.cos(2*(np.asarray(alpha)-beta)))


def square_cos(x):
    """Square wave sigma: +1 on [-pi/2,pi/2), -1 elsewhere, period 2*pi.

    Explicit convention at measure-zero boundaries; no pairs discarded.
    """
    x = np.asarray(x)
    wrapped = np.remainder(x+np.pi/2, 2*np.pi)
    # Stabilize exact boundaries under floating-point modulo reduction.
    wrapped = np.where(np.abs(wrapped-2*np.pi) < 8e-15, 0., wrapped)
    wrapped = np.where(np.abs(wrapped-np.pi) < 8e-15, np.pi, wrapped)
    return np.where(wrapped < np.pi, 1, -1).astype(np.int8)


def cyclic_alice(alpha, beta, eta, c=1.):
    """Deterministic prediction F, also simulated sign A. Uses alpha AND beta."""
    return square_cos(2*np.asarray(eta)+phase_offset(alpha, beta, c))


def cyclic_bob(alpha, beta, eta, c=1.):
    """Prediction G / simulated sign B. Uses both angles without receiving A."""
    return -square_cos(2*np.asarray(eta)-phase_offset(alpha, beta, c))


def cyclic_pair(alpha, beta, eta, c=1.):
    """Read the pair for the supplied context; does not transform the fields.

    Integration over uniform eta exactly recovers target_table.
    Providing eta to this calculation does not imply it can be controlled.
    """
    return cyclic_alice(alpha, beta, eta, c), cyclic_bob(alpha, beta, eta, c)


def conditional_alice(alpha, beta, c=1., bob=-1):
    """P(A=+1 | B=bob, alpha,beta;c), phase averaged over compatible support.

    Not the joint weight P(A=+1,B=bob), which is half as large.
    Nor is this a map with known eta (historical §§7,10).
    """
    if bob not in (-1, 1):
        raise ValueError("B must be +1 or -1.")
    return (1-bob*(1+validate_coherence(c))/2*np.cos(2*(np.asarray(alpha)-beta)))/2


def summarize(a, b):
    """Counts, correlation and conditionals of a batch of signs ±1.

    stderr_E is the Monte Carlo standard error of mean A*B, assuming
    independent pairs. Empty columns give None.
    """
    a, b = np.asarray(a), np.asarray(b)
    counts = np.array([[np.count_nonzero((a == s)&(b == t)) for t in (1, -1)] for s in (1, -1)])
    n = len(a); p = counts/n; e = float(np.mean(a*b))
    columns = counts.sum(axis=0)
    return dict(N=n, counts=counts.tolist(), P=p.tolist(), E=e,
                stderr_E=float(np.sqrt(max(0, 1-e*e)/n)),
                P_A_plus=float(np.mean(a == 1)), P_B_plus=float(np.mean(b == 1)),
                P_A_plus_given_B=[float(counts[0, j]/columns[j]) if columns[j] else None for j in range(2)])


def covariance_table(ia, ib):
    """Estimate C then C/sum(C) from ensemble intensities (historical §5).

    Denominator-N estimator, consistent with the paper's averages.
    No clipping: a small batch can give negative entries.
    This statistic does not drive the cyclic-sign sampling.
    """
    ma, mb = ia.mean(axis=0), ib.mean(axis=0)
    cov = ia.T@ib/len(ia)-np.outer(ma, mb)
    total = cov.sum()
    if total <= 0:
        raise ValueError("The covariance sum is nonpositive in this sample.")
    table = cov/total
    return dict(C=cov.tolist(), C_sum=float(total), T_C=table.tolist(),
                E=float(np.sum(SIGNS*table)), minimum_C=float(cov.min()))


def evaluate(p, alpha, beta, c):
    """Compare three calculations on the same batch without changing preparation.

    covariance: centered products of local intensities;
    cyclic: realization of P_det=T_C via eta and both angles;
    iq: two separate draws with probabilities I_+/Q, a factorizable reference.
    I/Q readout of this complex source differs from the initial linear Malus case.
    """
    ia, ib = intensities(p.ea, alpha), intensities(p.eb, beta)
    aa, bb = cyclic_pair(alpha, beta, p.eta, c)
    iq_a = np.where(p.ua < ia[:, 0]/ia.sum(axis=1), 1, -1).astype(np.int8)
    iq_b = np.where(p.ub < ib[:, 0]/ib.sum(axis=1), 1, -1).astype(np.int8)
    report = dict(target=target_table(alpha, beta, c).tolist(), covariance=covariance_table(ia, ib),
                  cyclic=summarize(aa, bb), iq=summarize(iq_a, iq_b))
    return report, (ia, ib, aa, bb, iq_a, iq_b)


def information_audit(c=1.):
    """Averages with missing beta and an explicitly chosen uniform prior."""
    beta = (np.arange(36000)+.5)*np.pi/36000
    alpha = np.pi/4
    return dict(beta_prior="uniform on [0, pi)",
                conditional_B_minus_mean=float(conditional_alice(alpha, beta, c).mean()),
                marginal_A_plus=.5,
                fixed_eta=[dict(eta_deg=deg, A_plus_without_beta=float(np.mean(cyclic_alice(alpha, beta, np.deg2rad(deg), c) == 1)))
                           for deg in (0, 10, 22.5, 45, 90)])


def replay_audit(p, c):
    """Compare responses assigned to one batch across several contexts.

    Fields remain those of p. Replay compares functions; it does not
    simulate physical action on a detector or control of eta.
    Old key names are retained for compatibility with 49.0 reports.
    """
    alpha, beta = 0., np.pi/8
    a0, b0 = cyclic_pair(alpha, beta, p.eta, c)
    a1, _ = cyclic_pair(alpha, beta+np.pi/4, p.eta, c)
    _, b1 = cyclic_pair(alpha+np.pi/2, beta, p.eta, c)
    af, bf = cyclic_pair(alpha, beta, p.eta+np.pi/2, c)
    return dict(scope="Comparison of assigned signs across contexts; no detector dynamics",
                fixed_preparation=True, initial_angles_deg=[0.,22.5],
                Alice_intervention_beta_deg=67.5, Bob_intervention_alpha_deg=90.,
                fraction_A_changed_when_beta_changes=float(np.mean(a0 != a1)),
                fraction_B_changed_when_alpha_changes=float(np.mean(b0 != b1)),
                common_half_turn_flips_both=bool(np.all(af == -a0) and np.all(bf == -b0)),
                P_A_before=float(np.mean(a0 == 1)), P_A_after=float(np.mean(a1 == 1)),
                P_B_before=float(np.mean(b0 == 1)), P_B_after=float(np.mean(b1 == 1)))


def write_journal(out, tag, p, a, b, values, full=True):
    """Write replay data and a readable CSV excerpt.

    NPZ: all pairs if full=True; CSV: at most the first 1000.
    The excerpt is for human reading, not the full statistical batch.
    """
    ia, ib, aa, bb, iq_a, iq_b = values
    data = dict(z=p.z, delta=p.delta, phi=p.phi, eta=p.eta, u_A=p.ua, u_B=p.ub,
                alpha=a, beta=b, I_A=ia, I_B=ib, A=aa, B=bb, IQ_A=iq_a, IQ_B=iq_b)
    if full:
        np.savez_compressed(out/f"journal_{tag}.npz", **data)
    with (out/f"excerpt_{tag}.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["essai", "alpha_deg", "beta_deg", "eta_deg", "delta_rad", "Phi_rad",
                         "zH_re", "zH_im", "zV_re", "zV_im", "I_A_plus", "I_A_minus",
                         "I_B_plus", "I_B_minus", "A", "B", "AB", "IQ_A", "IQ_B"])
        for j in range(min(1000, len(aa))):
            writer.writerow([j, np.rad2deg(a), np.rad2deg(b), np.rad2deg(p.eta[j]), p.delta[j], p.phi[j],
                             p.z[j, 0].real, p.z[j, 0].imag, p.z[j, 1].real, p.z[j, 1].imag,
                             *ia[j], *ib[j], int(aa[j]), int(bb[j]), int(aa[j]*bb[j]), int(iq_a[j]), int(iq_b[j])])


def probability_cmap():
    """Map convention: red 0, green 1/2, blue 1."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("red_green_blue", ["#ce3937", "#289c64", "#287fd1"])


def information_figures(out, c=1., paper=False):
    """Analytical model maps and indicators, without Monte Carlo noise.

    Grid variables named A,B below are ANGLES, not log signs.
    paper adjusts only layout size.
    """
    import matplotlib.pyplot as plt
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    a = b = np.linspace(0, 180, 361)
    B, A = np.meshgrid(np.deg2rad(b), np.deg2rad(a))
    cmap = probability_cmap()
    size = (6.6, 3.2) if paper else (11, 4.7)
    fig, axes = plt.subplots(1, 2, figsize=size, layout="constrained")
    for ax, data, title in zip(axes, [conditional_alice(A, B, c), np.full_like(A, .5)],
                               ["A = +1 given B = −1", "A = +1, without conditioning on B"]):
        im = ax.imshow(data, extent=(0, 180, 0, 180), origin="lower", cmap=cmap, vmin=0, vmax=1, aspect="equal")
        ax.axhline(45, color="white", lw=1.5)
        ax.axhline(45, color="black", lw=.6, ls="--")
        ax.plot(67.5, 45, "o", ms=5, mfc="white", mec="black")
        ax.set(xlabel="β (degrees)", ylabel="α (degrees)", title=title, xticks=[0, 60, 120, 180], yticks=[0, 60, 120, 180])
    fig.colorbar(im, ax=axes, fraction=.035, pad=.025, ticks=[0, .5, 1], label="Probability of A = +1")
    fig.savefig(out/"information_maps.png", dpi=240); plt.close(fig)
    eta = np.deg2rad(10)
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.65) if paper else size, layout="constrained")
    data = (cyclic_alice(A, B, eta, c)+1)/2
    axes[0].imshow(data, extent=(0, 180, 0, 180), origin="lower", cmap=cmap, vmin=0, vmax=1, aspect="equal")
    axes[0].axhline(45, color="black", lw=.8, ls="--")
    axes[0].plot(67.5, 45, "o", ms=5, mfc="white", mec="black")
    axes[0].set(xlabel="β (degrees)", ylabel="α (degrees)", title="A's sign fixed by η = 10°", xticks=[0,60,120,180], yticks=[0,60,120,180])
    rows = (cyclic_alice(np.pi/4, np.deg2rad(b), eta, c)+1)/2
    fine = (np.arange(36000)+.5)*np.pi/36000
    mean = np.mean(cyclic_alice(np.pi/4, fine, eta, c) == 1)
    axes[1].step(b, rows, where="mid", color=COLORS["cyclic"], label="Sign along α = 45°")
    axes[1].axhline(mean, color="#289c64", ls="--", label=f"Average over β : {mean:.2%}")
    axes[1].axhline(.5, color=".5", lw=.7, ls=":", label="50 %")
    axes[1].set(xlabel="β (degrees)", ylabel="Indicator A = +1", title="Known η, assumed uniform β", ylim=(-.08,1.08), xticks=[0,60,120,180])
    axes[1].legend(fontsize=7.5 if paper else 9, loc="lower center")
    fig.savefig(out/"fixed_eta_map.png", dpi=240); plt.close(fig)
    eta_deg = np.linspace(0, 180, 3601, endpoint=False)
    aa, bb = cyclic_pair(0., np.pi/8, np.deg2rad(eta_deg), c)
    fig, ax = plt.subplots(figsize=(6.6, 2.25) if paper else (10, 3.7), layout="constrained")
    ax.step(eta_deg, aa, where="post", color=COLORS["cyclic"], label="A", lw=1.7)
    ax.step(eta_deg, bb*.88, where="post", color=COLORS["covariance"], label="B (vertically offset)", lw=1.4)
    ax.fill_between(eta_deg, -1.2, 1.2, where=aa == bb, color="#289c64", alpha=.13, label="Equal signs")
    ax.set(xlabel="Shared phase η (degrees)", ylabel="Signs", yticks=[-1, 1], ylim=(-1.25,1.25), xlim=(0,180), title="α = 0°, β = 22.5°: two responses to the same phase")
    ax.legend(loc="center", ncol=3, frameon=False, fontsize=7.5 if paper else 9)
    fig.savefig(out/"cyclic_phase.png", dpi=240); plt.close(fig)


def make_plots(report, out, show):
    """Result figures: distinguish estimators, frequencies and analytical target."""
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    curve = report["curve"]; x = [r["delta_deg"] for r in curve]
    fig, ax = plt.subplots(figsize=(10.5, 6), layout="constrained")
    v = (1+report["coherence"])/2
    ax.plot(x, -v*np.cos(2*np.deg2rad(x)), "k--", lw=1.5, label="Theoretical T_C")
    for key, label in [("covariance", "Estimated field covariances"), ("cyclic", "±1 logs: cyclic phase"), ("iq", "Independent I/Q readout")]:
        ax.plot(x, [r[key]["E"] for r in curve], color=COLORS[key], marker="." if key != "iq" else None, label=label)
    ax.set(xlabel="Physical difference α − β (degrees)", ylabel="Correlation", ylim=(-1.08,1.08), title="1 · Fields, pair law and events")
    ax.grid(alpha=.18); ax.legend(fontsize=9)
    fig.savefig(out/"fig1_correlations.png", dpi=200)
    fig, axes = plt.subplots(1, 2, figsize=(10.5,4.5), layout="constrained")
    keys = ["covariance", "cyclic", "iq"]
    axes[0].bar(["Covariances", "Cyclic phase", "I/Q readout"], [report["CHSH"][k] for k in keys], color=[COLORS[k] for k in keys])
    axes[0].axhline(2, color=".3", ls="--", label="CHSH bound: 2")
    axes[0].axhline(2*np.sqrt(2)*v, color=".3", ls=":", label="Family target")
    axes[0].set(ylabel="S", title="2 · Four independent contexts", ylim=(0,3.05)); axes[0].legend(fontsize=8)
    conv = report["convergence"]
    for key in ("cyclic", "covariance"):
        axes[1].loglog([r["N"] for r in conv], [max(r[key], 1e-12) for r in conv], "o-", color=COLORS[key], label=key)
    axes[1].set(xlabel="Number of pairs", ylabel="Maximum discrepancy in the four weights", title="Convergence at α = 0°, β = 22.5°")
    axes[1].legend(); axes[1].grid(alpha=.18)
    fig.savefig(out/"fig2_chsh_convergence.png", dpi=200)
    fig, axes = plt.subplots(2, 2, figsize=(9.5,6.4), layout="constrained")
    for ax, row in zip(axes.flat, report["contexts"]):
        predicted = np.array(row["target"]).ravel(); observed = np.array(row["cyclic"]["P"]).ravel()
        xx = np.arange(4)
        ax.bar(xx-.16, predicted, width=.32, color=".65", label="T_C")
        ax.bar(xx+.16, observed, width=.32, color=COLORS["cyclic"], label="±1 frequencies")
        ax.set(xticks=xx, xticklabels=["++", "+−", "−+", "−−"], ylim=(0,.53), ylabel="Probability",
               title=f"α={row['alpha_deg']:g}°, β={row['beta_deg']:g}°")
        ax.legend(fontsize=8)
    fig.savefig(out/"fig3_joint_tables.png", dpi=200)
    information_figures(out, report["coherence"])
    if not show:
        plt.close("all")


def uniform_phase_alice(alpha, beta, c=1.):
    """P(A=+1 | alpha,beta;c), integrating uniform eta over [0,pi).

    Shifting eta -> eta+pi/2 reverses A's sign except on measure-zero
    boundaries. Each sign therefore occupies half the circle.
    This exact result depends neither on grid resolution nor on random
    sampling per pixel. Angles follow NumPy broadcasting rules.
    """
    validate_coherence(c)
    shape = np.broadcast_arrays(np.asarray(alpha), np.asarray(beta))[0].shape
    return np.full(shape, .5)


def uniform_bob_alice(alpha, beta, c=1.):
    """Marginalize B with weights P(B=-1)=P(B=+1)=1/2 in this family.

    Combine both conditional ensembles, retaining their different laws
    for A. B is not replaced by a draw independent of A.
    This average is 1/2 even when A and B remain correlated.
    """
    return .5 * (conditional_alice(alpha, beta, c, bob=-1)
                 + conditional_alice(alpha, beta, c, bob=1))


def make_explorer(c=1., seed=20261220):
    """Explore the three information levels (historical §10).

    Sliders specify a calculation, not a physical-control protocol.
    The eta slider is active only in the fixed-phase view.
    Uniform eta averages that view over [0,pi), without fixing B.
    Uniform B combines both equiprobable conditionals for B.
    If beta is missing, average with the displayed uniform prior.
    """
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider, RadioButtons, CheckButtons, Button
    fig = plt.figure(figsize=(12, 8.6))
    fig.canvas.manager.set_window_title(f"Bell v{VERSION} — Figure 4 · Readout maps")
    ax = fig.add_axes([.07,.38,.47,.54]); row_ax = fig.add_axes([.64,.56,.33,.32])
    text = fig.text(.63,.43,"",fontsize=10, va="top")
    alpha = Slider(fig.add_axes([.12,.29,.78,.025]), "α (°)", 0,180,valinit=45,valstep=.5)
    beta = Slider(fig.add_axes([.12,.24,.78,.025]), "β (°)", 0,180,valinit=67.5,valstep=.5)
    eta = Slider(fig.add_axes([.12,.19,.78,.025]), "η (°)", 0,180,valinit=10,valstep=.5)
    choices = RadioButtons(fig.add_axes([.05,.025,.42,.13]), ["A given B = −1", "A given η", "A marginal"])
    uniform_bob = CheckButtons(fig.add_axes([.51,.115,.30,.038]), ["Uniform B (average)"], [False])
    uniform = CheckButtons(fig.add_axes([.51,.070,.30,.038]), ["Uniform η (average)"], [False])
    unknown = CheckButtons(fig.add_axes([.51,.025,.30,.038]), ["Unknown β (uniform prior)"], [False])
    button = Button(fig.add_axes([.83,.045,.14,.06]), "Sample η")
    rng = np.random.default_rng(seed)
    grid = np.linspace(0,180,361); BB,AA=np.meshgrid(np.deg2rad(grid),np.deg2rad(grid))
    image = ax.imshow(conditional_alice(AA,BB,c), origin="lower", extent=(0,180,0,180),
                      vmin=0,vmax=1,cmap=probability_cmap(),aspect="equal")
    ax.set(xlabel="β (degrees)",ylabel="α (degrees)",xticks=[0,45,90,135,180],yticks=[0,45,90,135,180])
    line = ax.axhline(45,color="black",ls="--",lw=.8)
    dot, = ax.plot(67.5,45,"o",mfc="white",mec="black",ms=6)
    row_curve, = row_ax.plot(grid,conditional_alice(np.pi/4,np.deg2rad(grid),c),color=COLORS["cyclic"])
    row_ax.set(xlim=(0,180),ylim=(-.05,1.05),xlabel="β (degrees)",ylabel="Probability / indicator A = +1",xticks=[0,60,120,180])
    row_mean = row_ax.axhline(.5,color="#289c64",ls="--",lw=1)
    fig.colorbar(image,ax=ax,fraction=.035,pad=.02,ticks=[0,.5,1])
    fine=(np.arange(36000)+.5)*np.pi/36000
    def update(_=None):
        a,b,e=np.deg2rad([alpha.val,beta.val,eta.val])
        mode=choices.value_selected
        missing=unknown.get_status()[0]
        bob_mode=mode=="A given B = −1"
        bob_averaged=bob_mode and uniform_bob.get_status()[0]
        phase_mode=mode=="A given η"
        phase_averaged=phase_mode and uniform.get_status()[0]
        # Each view has its own conditioning; do not juxtapose
        # a known-phase event incompatible with B=-1.
        if bob_averaged:
            data=uniform_bob_alice(AA,BB,c); values=uniform_bob_alice(a,np.deg2rad(grid),c)
            point=mean=float(uniform_bob_alice(a,b,c)); title="B = ±1: average of both conditionals"
        elif bob_mode:
            data=conditional_alice(AA,BB,c); values=conditional_alice(a,np.deg2rad(grid),c)
            point=float(conditional_alice(a,b,c)); mean=.5; title="B = −1: compatible phases averaged"
        elif phase_averaged:
            data=uniform_phase_alice(AA,BB,c); values=uniform_phase_alice(a,np.deg2rad(grid),c)
            point=mean=float(uniform_phase_alice(a,b,c)); title="Uniform η on [0°, 180°): exact average"
        elif phase_mode:
            data=(cyclic_alice(AA,BB,e,c)+1)/2; values=(cyclic_alice(a,np.deg2rad(grid),e,c)+1)/2
            point=float((cyclic_alice(a,b,e,c)+1)/2); mean=float(np.mean(cyclic_alice(a,fine,e,c)==1)); title="Known sampling phase η"
        else:
            data=np.full_like(AA,.5);values=np.full_like(grid,.5);point=mean=.5;title="Marginal: η averaged, B unconditioned"
        image.set_data(data); ax.set_title(title,fontsize=11)
        line.set_ydata([alpha.val]*2);dot.set_data([beta.val],[alpha.val]);dot.set_visible(not missing)
        beta.set_active(not missing);row_curve.set_ydata(values);row_mean.set_ydata([mean]*2)
        phase_known=phase_mode and not phase_averaged
        uniform.active=phase_mode
        uniform.labels[0].set_alpha(1. if phase_mode else .35)
        uniform_bob.active=bob_mode
        uniform_bob.labels[0].set_alpha(1. if bob_mode else .35)
        eta.set_active(phase_known);button.set_active(phase_known)
        eta.label.set_text("η (°)" if phase_known else "η averaged")
        eta.poly.set_alpha(1. if phase_known else .15)
        eta.label.set_alpha(1. if phase_known else .45)
        eta.valtext.set_alpha(1. if phase_known else .45)
        button.label.set_alpha(1. if phase_known else .35)
        row_ax.set_title(f"Row α = {alpha.val:g}° ; average {mean:.2%}",fontsize=10)
        if bob_averaged:
            explanation="B = −1 and B = +1: 50% weight each.\nA marginal: 50%; correlations retained."
        elif bob_mode:
            explanation="B fixed at −1; phase η not fixed.\nAverage over phases compatible with B."
        elif phase_averaged:
            explanation="Uniform η on [0°, 180°), B unconditioned.\nExact average: 50% for all angles."
        elif phase_known:
            explanation="Known phase η; β is missing to determine A and B."
        else:
            explanation="Phase η averaged; both B values combined.\n50% even when β is known."
        if missing:
            text.set_text(f"β assumed uniform\nP(A=+1 | displayed information) = {mean:.2%}\n{explanation}\nNo single pair selected.")
        elif phase_known:
            aa,bb=cyclic_pair(a,b,e,c)
            text.set_text(f"Point : α={alpha.val:g}°, β={beta.val:g}°\nIndicator A = +1 : {point:.0%}\nAt η={eta.val:g}° : (A,B)=({int(aa):+d},{int(bb):+d})\nBoth signs are determined.")
        else:
            text.set_text(f"Point : α={alpha.val:g}°, β={beta.val:g}°\nMap probability : {point:.2%}\n{explanation}")
        fig.canvas.draw_idle()
    for slider in (alpha,beta,eta): slider.on_changed(update)
    choices.on_clicked(update);unknown.on_clicked(update);uniform.on_clicked(update);uniform_bob.on_clicked(update)
    button.on_clicked(lambda _: eta.set_val(float(rng.uniform(0,180))) if button.active else None)
    fig._bell_controls=(alpha,beta,eta,choices,unknown,button,update)
    fig._bell_uniform_phase=uniform
    fig._bell_uniform_bob=uniform_bob
    update()
    return fig


def main(argv=None):
    """Run the reference protocol or open only the maps.

    The four CHSH batches are independent. The curve and convergence
    then reuse one batch: their points are not independent.
    """
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--coherence","--c",type=float,default=1.,help="coherence c in [0,1] (default: 1)")
    parser.add_argument("--pairs",type=int,default=100000,help="pairs per CHSH context (default: 100000)")
    parser.add_argument("--seed",type=int,default=20261220,help="pseudorandom generator seed")
    parser.add_argument("--quick",action="store_true",help="19 curve points instead of 73; same laws")
    parser.add_argument("--no-show",action="store_true",help="save without opening a window")
    parser.add_argument("--explore-only",action="store_true",help="open maps without simulating batches or writing a report")
    parser.add_argument("--no-full-journal",action="store_true",help="omit full NPZ files; retain CSV excerpts")
    parser.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parent/"results_bell50",
                        help="output folder; use a different folder for each experiment")
    args=parser.parse_args(argv)
    try:
        c=validate_coherence(args.coherence)
    except ValueError as exc:
        parser.error(str(exc))
    if args.pairs<100:
        parser.error("--pairs must be at least 100.")
    if args.explore_only:
        if args.no_show:
            parser.error("--explore-only opens a window and cannot be combined with --no-show.")
        import matplotlib.pyplot as plt
        make_explorer(c,args.seed)
        plt.show()
        return None
    if args.no_show:
        import matplotlib
        matplotlib.use("Agg")
    out=args.output_dir.resolve()
    # A report without logs must not appear accompanied by old NPZ logs.
    if args.no_full_journal and any(out.glob("journal_chsh_*.npz")):
        parser.error("This folder already contains CHSH logs. Choose a new --output-dir with --no-full-journal.")
    out.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(args.seed)
    report=dict(version=VERSION,seed=args.seed,pairs_per_context=args.pairs,coherence=c,visibility=(1+c)/2,
                eta_source="arg(z_H) modulo pi, before settings", all_trials_counted=True,
                law="P_det=T_C; cyclic rules use both current settings",numpy=np.__version__,python=platform.python_version(),
                journal_files=[] if args.no_full_journal else [f"journal_chsh_{k}.npz" for k in range(4)],
                interpretation="Assigned detection signs; local fields are not changed by cyclic readout")
    # A fresh batch per settings pair: CHSH variances can be added.
    contexts=[]
    for k,(a,b) in enumerate(CONTEXTS):
        p=prepare(args.pairs,rng,c)
        ar,br=np.deg2rad([a,b])
        row,values=evaluate(p,ar,br,c)
        row.update(alpha_deg=a,beta_deg=b)
        contexts.append(row)
        write_journal(out,f"chsh_{k}",p,ar,br,values,not args.no_full_journal)
    report["contexts"]=contexts
    report["CHSH"]={key:float(abs(sum(sign*r[key]["E"] for sign,r in zip((1,1,1,-1),contexts)))) for key in ("covariance","cyclic","iq")}
    report["CHSH"]["target"]=float(2*np.sqrt(2)*(1+c)/2)
    report["CHSH"]["cyclic_stderr"]=float(np.sqrt(sum(r["cyclic"]["stderr_E"]**2 for r in contexts)))
    # One batch visualizes the law as a function of angles; this does not
    # represent successive physical measurements of the same pairs.
    bank=prepare(args.pairs,rng,c)
    report["source"]=dict(measured_coherence=float(np.cos(bank.delta).mean()),
                           eta_first_circular_moment=float(abs(np.exp(2j*bank.eta).mean())),
                           max_Q_difference=float(np.max(abs(np.sum(abs(bank.ea)**2,axis=1)-np.sum(abs(bank.eb)**2,axis=1)))))
    report["curve"]=[]
    for deg in np.linspace(0,180,19 if args.quick else 73):
        row,_=evaluate(bank,np.deg2rad(deg),0.,c)
        row["delta_deg"]=float(deg)
        report["curve"].append(row)
    # Nested subsets: a convergence curve, not nine repetitions.
    report["convergence"]=[]
    for n in np.unique(np.geomspace(100,args.pairs,9).astype(int)):
        row,_=evaluate(bank.prefix(n),0.,np.pi/8,c)
        target=np.array(row["target"])
        report["convergence"].append(dict(N=int(n),cyclic=float(np.max(abs(np.array(row["cyclic"]["P"])-target))),
                                           covariance=float(np.max(abs(np.array(row["covariance"]["T_C"])-target)))))
    report["replay"]=replay_audit(bank,c)
    report["information"]=information_audit(c)
    with (out/"correlations.csv").open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.writer(f);writer.writerow(["delta_deg","E_target","E_covariance","E_cyclic","E_IQ"])
        for r in report["curve"]: writer.writerow([r["delta_deg"],float(np.sum(SIGNS*np.array(r["target"]))),r["covariance"]["E"],r["cyclic"]["E"],r["iq"]["E"]])
    make_plots(report,out,not args.no_show)
    (out/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(out),"CHSH":report["CHSH"],"information":report["information"]},ensure_ascii=False))
    if not args.no_show:
        import matplotlib.pyplot as plt
        make_explorer(c,args.seed);plt.show()
    return report


if __name__=="__main__":
    if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
    main()

# Additional pair and GHZ demonstrations.
"""Seeded Monte Carlo demonstrations of pair covariances or N-field moments."""
from pathlib import Path
import argparse
import json
import numpy as np
import model as m


def collective_demo():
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

if __name__ == "__main__":
    if "--mode" in sys.argv:
        collective_demo()
    else:
        main()
