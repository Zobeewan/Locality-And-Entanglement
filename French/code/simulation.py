"""Bell 50 : compagnon du papier v6, phase fixée ou moyennée dans les cartes.

Lire d'abord README.md. Exemples depuis la racine du dossier :
  python code/simulation.py --explore-only
  python code/simulation.py --pairs 100000 --coherence 1 --no-show

La figure 4 ajoute « η uniforme (moyenne) » dans la vue « A sachant η »,
et « B uniforme (moyenne) » dans « A sachant B = −1 » (v50.1).
Ces deux marginalisations donnent analytiquement P(A=+1)=1/2 partout.
Elles changent l'information affichée, pas la préparation ni les journaux.

Trois niveaux de calcul, dans l'ordre du papier :
  1. prepare / assemble_fields / intensities : champs et projections locales ;
  2. covariance_table / target_table : statistiques d'ensemble, empiriques ou
     analytiques ; une intensité isolée n'est pas une covariance ;
  3. cyclic_pair : signes attribués par le principe de mesure P_det = T_C.

La troisième étape emploie les DEUX réglages. Elle ne modifie aucun champ.
À eta connue, son pronostic déterministe est le signe écrit dans le journal ;
ce calcul ne décrit pas une évolution temporelle d'un détecteur.
eta = arg(z_H) modulo pi réutilise une variable de la préparation.

Conventions : radians dans les fonctions, degrés dans l'interface ; angles
physiques de polariseurs (le cosinus porte sur deux fois leur différence).
Matrices 2 x 2 : lignes Alice (+,-), colonnes Bob (+,-).
Tous les essais sont comptés. Dépendances : numpy, matplotlib.
"""
from dataclasses import dataclass
from pathlib import Path
import argparse
import csv
import json
import platform
import sys

import numpy as np

VERSION = "50.1"  # Moyennes sur eta ou B ; lois et tirages de la v49 conservés.
ROOT = Path(__file__).resolve().parents[1]
CONTEXTS = ((0., 22.5), (0., -22.5), (45., 22.5), (45., -22.5))
SIGNS = np.outer([1, -1], [1, -1])  # Produit A*B dans chaque case du tableau.
COLORS = {"target": "#252525", "covariance": "#ae641a", "cyclic": "#2364aa", "iq": "#248566"}


def validate_coherence(c):
    """c = moyenne de cos(delta), dans la famille étudiée 0 <= c <= 1."""
    if not np.isfinite(c) or not 0 <= c <= 1:
        raise ValueError("La coherence doit appartenir a [0,1].")
    return float(c)


@dataclass
class Preparation:
    """Un lot de N paires préparé avant le choix des analyseurs (§4 et §8).

    z, ea, eb : tableaux complexes (N,2), composantes H,V des champs.
    delta : phase interne de paire ; phi : rotation commune Phi (radians).
    eta : phase de lecture uniforme dans [0,pi), extraite de z_H.
    ua, ub : uniformes indépendantes pour la lecture témoin I/Q uniquement.
    Ces variables ne sont pas des réglages d'analyseurs.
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
        """Sous-lot des n premières paires, utilisé pour la convergence."""
        return Preparation(*(getattr(self, name)[:n] for name in self.__dataclass_fields__))


def assemble_fields(z, delta, phi):
    """Construire les champs corrélés puis les tourner ensemble (§4).

    Aucun angle d'analyseur n'entre dans cette fonction. La conjugaison et
    le signe relatif encodent la relation de source ; delta règle la cohérence.
    """
    eb0 = np.column_stack((np.exp(.5j*delta)*z[:, 1].conj(),
                          -np.exp(-.5j*delta)*z[:, 0].conj()))
    cp, sp = np.cos(phi), np.sin(phi)
    def rotate(field):
        return np.column_stack((cp*field[:, 0]-sp*field[:, 1], sp*field[:, 0]+cp*field[:, 1]))
    return rotate(z), rotate(eb0)


def prepare(n, rng, coherence=1.):
    """Tirer N réalisations indépendantes de la même préparation.

    Re/Im de chaque composante ont une variance 1/2, donc <|z_j|²> = 1.
    r = (1-c)/(1+c) applique la relaxation de l'annexe B à une phase initiale
    uniforme. eta est extraite après construction, sans tirage supplémentaire.
    L'ordre des tirages est conservé pour reproduire les journaux 49.0.
    """
    c = validate_coherence(coherence)
    if not isinstance(n, (int, np.integer)) or n < 1:
        raise ValueError("Le nombre de paires doit etre un entier positif.")
    z = (rng.normal(size=(n, 2))+1j*rng.normal(size=(n, 2)))/np.sqrt(2)
    delta0 = rng.uniform(-np.pi, np.pi, n)
    r = (1-c)/(1+c)
    delta = 2*np.arctan2(r*np.sin(delta0/2), np.cos(delta0/2))
    phi = rng.uniform(0, np.pi, n)
    ea, eb = assemble_fields(z, delta, phi)
    eta = np.remainder(np.angle(z[:, 0]), np.pi)
    return Preparation(z, delta, phi, ea, eb, eta, rng.random(n), rng.random(n))


def intensities(field, theta):
    """Intensités des ports (+,-) d'un bras, shape (N,2), angle en radians.

    Une projection réelle de polarisation suivie du module carré. La somme
    des deux colonnes est la puissance Q de chaque réalisation. Aucun réglage
    distant ni signe de détection n'est utilisé.
    """
    cp, sp = np.cos(theta), np.sin(theta)
    return np.column_stack((abs(cp*field[:, 0]+sp*field[:, 1])**2,
                            abs(-sp*field[:, 0]+cp*field[:, 1])**2))


def target_table(alpha, beta, c=1.):
    """T_C analytique (§5), normalisée, de marginales 1/2.

    Forme finale (...,2,2) pour des angles scalaires ou des grilles compatibles.
    À c=1, c'est la loi du singulet dans les bases linéaires étudiées.
    """
    e = -(1+validate_coherence(c))/2*np.cos(2*(np.asarray(alpha)-beta))
    return (1+np.asarray(e)[..., None, None]*SIGNS)/4


def phase_offset(alpha, beta, c=1.):
    """Décalage d = pi/2 P(A=B) issu de T_C (§8).

    d dépend du contexte (alpha,beta) ; ce n'est ni eta ni delta. Il utilise
    l'expression analytique de covariance, pas une estimation du même lot.
    """
    v = (1+validate_coherence(c))/2
    return np.pi/4*(1-v*np.cos(2*(np.asarray(alpha)-beta)))


def square_cos(x):
    """Créneau sigma : +1 sur [-pi/2,pi/2), -1 ailleurs, période 2*pi.

    Convention explicite aux frontières de mesure nulle ; aucune paire rejetée.
    """
    x = np.asarray(x)
    wrapped = np.remainder(x+np.pi/2, 2*np.pi)
    # Stabiliser les frontières exactes lors des réductions flottantes modulo.
    wrapped = np.where(np.abs(wrapped-2*np.pi) < 8e-15, 0., wrapped)
    wrapped = np.where(np.abs(wrapped-np.pi) < 8e-15, np.pi, wrapped)
    return np.where(wrapped < np.pi, 1, -1).astype(np.int8)


def cyclic_alice(alpha, beta, eta, c=1.):
    """Pronostic déterministe F, également signe simulé A. Utilise alpha ET beta."""
    return square_cos(2*np.asarray(eta)+phase_offset(alpha, beta, c))


def cyclic_bob(alpha, beta, eta, c=1.):
    """Pronostic G / signe simulé B. Utilise les deux angles, sans recevoir A."""
    return -square_cos(2*np.asarray(eta)-phase_offset(alpha, beta, c))


def cyclic_pair(alpha, beta, eta, c=1.):
    """Lire la paire pour le contexte fourni ; ne transforme pas les champs.

    L'intégration sur eta uniforme restitue exactement target_table (annexe C).
    Fournir eta dans ce calcul n'implique pas qu'on puisse la contrôler.
    """
    return cyclic_alice(alpha, beta, eta, c), cyclic_bob(alpha, beta, eta, c)


def conditional_alice(alpha, beta, c=1., bob=-1):
    """P(A=+1 | B=bob, alpha,beta;c), phase moyennée sur le support compatible.

    Ce n'est pas le poids conjoint P(A=+1,B=bob), qui vaut la moitié.
    Ce n'est pas non plus une carte à eta connue (§7 et §10).
    """
    if bob not in (-1, 1):
        raise ValueError("B doit valoir +1 ou -1.")
    return (1-bob*(1+validate_coherence(c))/2*np.cos(2*(np.asarray(alpha)-beta)))/2


def summarize(a, b):
    """Comptages, corrélation et conditionnelles d'un lot de signes ±1.

    stderr_E est l'erreur standard Monte-Carlo de la moyenne de A*B, sous
    l'hypothèse de paires indépendantes. Les colonnes vides donnent None.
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
    """Estimer C puis C/somme(C) à partir des intensités d'ensemble (§5).

    Estimateur avec dénominateur N, cohérent avec les moyennes du papier.
    Pas d'écrêtage : un petit lot peut donner certaines cases négatives.
    Cette statistique ne pilote pas le tirage des signes cycliques.
    """
    ma, mb = ia.mean(axis=0), ib.mean(axis=0)
    cov = ia.T@ib/len(ia)-np.outer(ma, mb)
    total = cov.sum()
    if total <= 0:
        raise ValueError("Somme des covariances non positive sur cet echantillon.")
    table = cov/total
    return dict(C=cov.tolist(), C_sum=float(total), T_C=table.tolist(),
                E=float(np.sum(SIGNS*table)), minimum_C=float(cov.min()))


def evaluate(p, alpha, beta, c):
    """Comparer trois calculs sur le même lot, sans modifier la préparation.

    covariance : produits centrés des intensités locales ;
    cyclic : réalisation de P_det=T_C via eta et les deux angles ;
    iq : deux tirages séparés de probabilités I_+/Q, témoin factorisable.
    La lecture I/Q de cette source complexe diffère du Malus linéaire initial.
    """
    ia, ib = intensities(p.ea, alpha), intensities(p.eb, beta)
    aa, bb = cyclic_pair(alpha, beta, p.eta, c)
    iq_a = np.where(p.ua < ia[:, 0]/ia.sum(axis=1), 1, -1).astype(np.int8)
    iq_b = np.where(p.ub < ib[:, 0]/ib.sum(axis=1), 1, -1).astype(np.int8)
    report = dict(target=target_table(alpha, beta, c).tolist(), covariance=covariance_table(ia, ib),
                  cyclic=summarize(aa, bb), iq=summarize(iq_a, iq_b))
    return report, (ia, ib, aa, bb, iq_a, iq_b)


def information_audit(c=1.):
    """Moyennes avec beta manquant et prior uniforme explicitement choisi."""
    beta = (np.arange(36000)+.5)*np.pi/36000
    alpha = np.pi/4
    return dict(beta_prior="uniforme sur [0, pi)",
                conditional_B_minus_mean=float(conditional_alice(alpha, beta, c).mean()),
                marginal_A_plus=.5,
                fixed_eta=[dict(eta_deg=deg, A_plus_without_beta=float(np.mean(cyclic_alice(alpha, beta, np.deg2rad(deg), c) == 1)))
                           for deg in (0, 10, 22.5, 45, 90)])


def replay_audit(p, c):
    """Comparer les réponses attribuées à un lot dans plusieurs contextes.

    Les champs restent ceux de p. Ce rejeu compare des fonctions ; il ne
    simule pas une action physique sur un détecteur ni un contrôle de eta.
    Les anciens noms de clés sont conservés pour relire les rapports 49.0.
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
    """Écrire les données nécessaires au rejeu, et un extrait CSV lisible.

    NPZ : toutes les paires si full=True ; CSV : les 1000 premières au plus.
    L'extrait sert à la lecture humaine et n'est pas le lot statistique complet.
    """
    ia, ib, aa, bb, iq_a, iq_b = values
    data = dict(z=p.z, delta=p.delta, phi=p.phi, eta=p.eta, u_A=p.ua, u_B=p.ub,
                alpha=a, beta=b, I_A=ia, I_B=ib, A=aa, B=bb, IQ_A=iq_a, IQ_B=iq_b)
    if full:
        np.savez_compressed(out/f"journal_{tag}.npz", **data)
    with (out/f"extrait_{tag}.csv").open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["essai", "alpha_deg", "beta_deg", "eta_deg", "delta_rad", "Phi_rad",
                         "zH_re", "zH_im", "zV_re", "zV_im", "I_A_plus", "I_A_minus",
                         "I_B_plus", "I_B_minus", "A", "B", "AB", "IQ_A", "IQ_B"])
        for j in range(min(1000, len(aa))):
            writer.writerow([j, np.rad2deg(a), np.rad2deg(b), np.rad2deg(p.eta[j]), p.delta[j], p.phi[j],
                             p.z[j, 0].real, p.z[j, 0].imag, p.z[j, 1].real, p.z[j, 1].imag,
                             *ia[j], *ib[j], int(aa[j]), int(bb[j]), int(aa[j]*bb[j]), int(iq_a[j]), int(iq_b[j])])


def probability_cmap():
    """Convention des cartes : rouge 0, vert 1/2, bleu 1."""
    from matplotlib.colors import LinearSegmentedColormap
    return LinearSegmentedColormap.from_list("red_green_blue", ["#ce3937", "#289c64", "#287fd1"])


def information_figures(out, c=1., paper=False):
    """Cartes analytiques et indicateurs du modèle, sans bruit Monte-Carlo.

    Les variables de grille nommées A,B ci-dessous sont des ANGLES, pas les
    signes des journaux. paper ajuste seulement la taille de mise en page.
    """
    import matplotlib.pyplot as plt
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    a = b = np.linspace(0, 180, 361)
    B, A = np.meshgrid(np.deg2rad(b), np.deg2rad(a))
    cmap = probability_cmap()
    size = (6.6, 3.2) if paper else (11, 4.7)
    fig, axes = plt.subplots(1, 2, figsize=size, layout="constrained")
    for ax, data, title in zip(axes, [conditional_alice(A, B, c), np.full_like(A, .5)],
                               ["A = +1 sachant B = −1", "A = +1, sans condition sur B"]):
        im = ax.imshow(data, extent=(0, 180, 0, 180), origin="lower", cmap=cmap, vmin=0, vmax=1, aspect="equal")
        ax.axhline(45, color="white", lw=1.5)
        ax.axhline(45, color="black", lw=.6, ls="--")
        ax.plot(67.5, 45, "o", ms=5, mfc="white", mec="black")
        ax.set(xlabel="β (degrés)", ylabel="α (degrés)", title=title, xticks=[0, 60, 120, 180], yticks=[0, 60, 120, 180])
    fig.colorbar(im, ax=axes, fraction=.035, pad=.025, ticks=[0, .5, 1], label="Probabilité de A = +1")
    fig.savefig(out/"plans_information.png", dpi=240); plt.close(fig)
    eta = np.deg2rad(10)
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.65) if paper else size, layout="constrained")
    data = (cyclic_alice(A, B, eta, c)+1)/2
    axes[0].imshow(data, extent=(0, 180, 0, 180), origin="lower", cmap=cmap, vmin=0, vmax=1, aspect="equal")
    axes[0].axhline(45, color="black", lw=.8, ls="--")
    axes[0].plot(67.5, 45, "o", ms=5, mfc="white", mec="black")
    axes[0].set(xlabel="β (degrés)", ylabel="α (degrés)", title="Signe de A fixé par η = 10°", xticks=[0,60,120,180], yticks=[0,60,120,180])
    rows = (cyclic_alice(np.pi/4, np.deg2rad(b), eta, c)+1)/2
    fine = (np.arange(36000)+.5)*np.pi/36000
    mean = np.mean(cyclic_alice(np.pi/4, fine, eta, c) == 1)
    axes[1].step(b, rows, where="mid", color=COLORS["cyclic"], label="Signe sur la ligne α = 45°")
    axes[1].axhline(mean, color="#289c64", ls="--", label=f"Moyenne sur β : {mean:.2%}")
    axes[1].axhline(.5, color=".5", lw=.7, ls=":", label="50 %")
    axes[1].set(xlabel="β (degrés)", ylabel="Indicateur A = +1", title="η connu, β supposé uniforme", ylim=(-.08,1.08), xticks=[0,60,120,180])
    axes[1].legend(fontsize=7.5 if paper else 9, loc="lower center")
    fig.savefig(out/"plan_eta_fixe.png", dpi=240); plt.close(fig)
    eta_deg = np.linspace(0, 180, 3601, endpoint=False)
    aa, bb = cyclic_pair(0., np.pi/8, np.deg2rad(eta_deg), c)
    fig, ax = plt.subplots(figsize=(6.6, 2.25) if paper else (10, 3.7), layout="constrained")
    ax.step(eta_deg, aa, where="post", color=COLORS["cyclic"], label="A", lw=1.7)
    ax.step(eta_deg, bb*.88, where="post", color=COLORS["covariance"], label="B (décalé verticalement)", lw=1.4)
    ax.fill_between(eta_deg, -1.2, 1.2, where=aa == bb, color="#289c64", alpha=.13, label="Signes égaux")
    ax.set(xlabel="Phase commune η (degrés)", ylabel="Signes", yticks=[-1, 1], ylim=(-1.25,1.25), xlim=(0,180), title="α = 0°, β = 22,5° : deux réponses à la même phase")
    ax.legend(loc="center", ncol=3, frameon=False, fontsize=7.5 if paper else 9)
    fig.savefig(out/"phase_cyclique.png", dpi=240); plt.close(fig)


def make_plots(report, out, show):
    """Figures de résultats : séparer estimateurs, fréquences et cible analytique."""
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10,
                         "axes.spines.top": False, "axes.spines.right": False})
    curve = report["curve"]; x = [r["delta_deg"] for r in curve]
    fig, ax = plt.subplots(figsize=(10.5, 6), layout="constrained")
    v = (1+report["coherence"])/2
    ax.plot(x, -v*np.cos(2*np.deg2rad(x)), "k--", lw=1.5, label="T_C théorique")
    for key, label in [("covariance", "Covariances estimées des champs"), ("cyclic", "Journaux ±1 : phase cyclique"), ("iq", "Lecture I/Q indépendante")]:
        ax.plot(x, [r[key]["E"] for r in curve], color=COLORS[key], marker="." if key != "iq" else None, label=label)
    ax.set(xlabel="Écart physique α − β (degrés)", ylabel="Corrélation", ylim=(-1.08,1.08), title="1 · Champs, loi de paire et événements")
    ax.grid(alpha=.18); ax.legend(fontsize=9)
    fig.savefig(out/"fig1_correlations.png", dpi=200)
    fig, axes = plt.subplots(1, 2, figsize=(10.5,4.5), layout="constrained")
    keys = ["covariance", "cyclic", "iq"]
    axes[0].bar(["Covariances", "Phase cyclique", "Lecture I/Q"], [report["CHSH"][k] for k in keys], color=[COLORS[k] for k in keys])
    axes[0].axhline(2, color=".3", ls="--", label="Borne CHSH : 2")
    axes[0].axhline(2*np.sqrt(2)*v, color=".3", ls=":", label="Cible de la famille")
    axes[0].set(ylabel="S", title="2 · Quatre contextes indépendants", ylim=(0,3.05)); axes[0].legend(fontsize=8)
    conv = report["convergence"]
    for key in ("cyclic", "covariance"):
        axes[1].loglog([r["N"] for r in conv], [max(r[key], 1e-12) for r in conv], "o-", color=COLORS[key], label=key)
    axes[1].set(xlabel="Nombre de paires", ylabel="Écart maximal des quatre poids", title="Convergence à α = 0°, β = 22,5°")
    axes[1].legend(); axes[1].grid(alpha=.18)
    fig.savefig(out/"fig2_chsh_convergence.png", dpi=200)
    fig, axes = plt.subplots(2, 2, figsize=(9.5,6.4), layout="constrained")
    for ax, row in zip(axes.flat, report["contexts"]):
        predicted = np.array(row["target"]).ravel(); observed = np.array(row["cyclic"]["P"]).ravel()
        xx = np.arange(4)
        ax.bar(xx-.16, predicted, width=.32, color=".65", label="T_C")
        ax.bar(xx+.16, observed, width=.32, color=COLORS["cyclic"], label="Fréquences ±1")
        ax.set(xticks=xx, xticklabels=["++", "+−", "−+", "−−"], ylim=(0,.53), ylabel="Probabilité",
               title=f"α={row['alpha_deg']:g}°, β={row['beta_deg']:g}°")
        ax.legend(fontsize=8)
    fig.savefig(out/"fig3_tableaux_conjoints.png", dpi=200)
    information_figures(out, report["coherence"])
    if not show:
        plt.close("all")


def uniform_phase_alice(alpha, beta, c=1.):
    """P(A=+1 | alpha,beta;c), après intégration de eta uniforme sur [0,pi).

    Le décalage eta -> eta+pi/2 inverse le signe d'A, sauf sur des frontières
    de mesure nulle. Les deux signes occupent donc chacun la moitié du cercle.
    Ce résultat exact ne dépend ni de la résolution d'une grille ni d'un tirage
    aléatoire par pixel. Les angles suivent les règles de diffusion NumPy.
    """
    validate_coherence(c)
    shape = np.broadcast_arrays(np.asarray(alpha), np.asarray(beta))[0].shape
    return np.full(shape, .5)


def uniform_bob_alice(alpha, beta, c=1.):
    """Marginaliser B avec ses poids P(B=-1)=P(B=+1)=1/2 dans cette famille.

    On réunit les deux ensembles conditionnels, en conservant leurs lois
    distinctes pour A. On ne remplace pas B par un tirage indépendant d'A.
    Cette moyenne vaut 1/2, même lorsque A et B restent corrélés.
    """
    return .5 * (conditional_alice(alpha, beta, c, bob=-1)
                 + conditional_alice(alpha, beta, c, bob=1))


def make_explorer(c=1., seed=20261220):
    """Explorer les trois niveaux d'information du §10.

    Les curseurs spécifient un calcul, pas un protocole de contrôle physique.
    Le curseur eta est actif seulement dans la vue à phase fixée.
    L'option eta uniforme moyenne cette vue sur tout [0,pi), sans fixer B.
    L'option B uniforme réunit les deux conditionnelles équiprobables de B.
    Si beta manque, on moyenne avec le prior uniforme affiché.
    """
    import matplotlib.pyplot as plt
    from matplotlib.widgets import Slider, RadioButtons, CheckButtons, Button
    fig = plt.figure(figsize=(12, 8.6))
    fig.canvas.manager.set_window_title(f"Bell v{VERSION} — Figure 4 · Cartes de lecture")
    ax = fig.add_axes([.07,.38,.47,.54]); row_ax = fig.add_axes([.64,.56,.33,.32])
    text = fig.text(.63,.43,"",fontsize=10, va="top")
    alpha = Slider(fig.add_axes([.12,.29,.78,.025]), "α (°)", 0,180,valinit=45,valstep=.5)
    beta = Slider(fig.add_axes([.12,.24,.78,.025]), "β (°)", 0,180,valinit=67.5,valstep=.5)
    eta = Slider(fig.add_axes([.12,.19,.78,.025]), "η (°)", 0,180,valinit=10,valstep=.5)
    choices = RadioButtons(fig.add_axes([.05,.025,.42,.13]), ["A sachant B = −1", "A sachant η", "Marginale de A"])
    uniform_bob = CheckButtons(fig.add_axes([.51,.115,.30,.038]), ["B uniforme (moyenne)"], [False])
    uniform = CheckButtons(fig.add_axes([.51,.070,.30,.038]), ["η uniforme (moyenne)"], [False])
    unknown = CheckButtons(fig.add_axes([.51,.025,.30,.038]), ["β inconnu (prior uniforme)"], [False])
    button = Button(fig.add_axes([.83,.045,.14,.06]), "Tirer η")
    rng = np.random.default_rng(seed)
    grid = np.linspace(0,180,361); BB,AA=np.meshgrid(np.deg2rad(grid),np.deg2rad(grid))
    image = ax.imshow(conditional_alice(AA,BB,c), origin="lower", extent=(0,180,0,180),
                      vmin=0,vmax=1,cmap=probability_cmap(),aspect="equal")
    ax.set(xlabel="β (degrés)",ylabel="α (degrés)",xticks=[0,45,90,135,180],yticks=[0,45,90,135,180])
    line = ax.axhline(45,color="black",ls="--",lw=.8)
    dot, = ax.plot(67.5,45,"o",mfc="white",mec="black",ms=6)
    row_curve, = row_ax.plot(grid,conditional_alice(np.pi/4,np.deg2rad(grid),c),color=COLORS["cyclic"])
    row_ax.set(xlim=(0,180),ylim=(-.05,1.05),xlabel="β (degrés)",ylabel="Probabilité / indicateur A = +1",xticks=[0,60,120,180])
    row_mean = row_ax.axhline(.5,color="#289c64",ls="--",lw=1)
    fig.colorbar(image,ax=ax,fraction=.035,pad=.02,ticks=[0,.5,1])
    fine=(np.arange(36000)+.5)*np.pi/36000
    def update(_=None):
        a,b,e=np.deg2rad([alpha.val,beta.val,eta.val])
        mode=choices.value_selected
        missing=unknown.get_status()[0]
        bob_mode=mode=="A sachant B = −1"
        bob_averaged=bob_mode and uniform_bob.get_status()[0]
        phase_mode=mode=="A sachant η"
        phase_averaged=phase_mode and uniform.get_status()[0]
        # Chaque vue a son propre conditionnement ; ne pas lui juxtaposer
        # un événement à phase connue qui ne satisferait pas B=-1.
        if bob_averaged:
            data=uniform_bob_alice(AA,BB,c); values=uniform_bob_alice(a,np.deg2rad(grid),c)
            point=mean=float(uniform_bob_alice(a,b,c)); title="B = ±1 : moyenne des deux conditionnelles"
        elif bob_mode:
            data=conditional_alice(AA,BB,c); values=conditional_alice(a,np.deg2rad(grid),c)
            point=float(conditional_alice(a,b,c)); mean=.5; title="B = −1 : phases compatibles moyennées"
        elif phase_averaged:
            data=uniform_phase_alice(AA,BB,c); values=uniform_phase_alice(a,np.deg2rad(grid),c)
            point=mean=float(uniform_phase_alice(a,b,c)); title="η uniforme sur [0°, 180°) : moyenne exacte"
        elif phase_mode:
            data=(cyclic_alice(AA,BB,e,c)+1)/2; values=(cyclic_alice(a,np.deg2rad(grid),e,c)+1)/2
            point=float((cyclic_alice(a,b,e,c)+1)/2); mean=float(np.mean(cyclic_alice(a,fine,e,c)==1)); title="Phase d'échantillonnage η connue"
        else:
            data=np.full_like(AA,.5);values=np.full_like(grid,.5);point=mean=.5;title="Marginale : η moyenné, B non conditionné"
        image.set_data(data); ax.set_title(title,fontsize=11)
        line.set_ydata([alpha.val]*2);dot.set_data([beta.val],[alpha.val]);dot.set_visible(not missing)
        beta.set_active(not missing);row_curve.set_ydata(values);row_mean.set_ydata([mean]*2)
        phase_known=phase_mode and not phase_averaged
        uniform.active=phase_mode
        uniform.labels[0].set_alpha(1. if phase_mode else .35)
        uniform_bob.active=bob_mode
        uniform_bob.labels[0].set_alpha(1. if bob_mode else .35)
        eta.set_active(phase_known);button.set_active(phase_known)
        eta.label.set_text("η (°)" if phase_known else "η moyenné")
        eta.poly.set_alpha(1. if phase_known else .15)
        eta.label.set_alpha(1. if phase_known else .45)
        eta.valtext.set_alpha(1. if phase_known else .45)
        button.label.set_alpha(1. if phase_known else .35)
        row_ax.set_title(f"Ligne α = {alpha.val:g}° ; moyenne {mean:.2%}",fontsize=10)
        if bob_averaged:
            explanation="B = −1 et B = +1 : poids de 50 % chacun.\nMarginale de A : 50 % ; corrélations conservées."
        elif bob_mode:
            explanation="B fixé à −1 ; phase η non fixée.\nMoyenne sur les phases compatibles avec B."
        elif phase_averaged:
            explanation="η uniforme sur [0°, 180°), B non conditionné.\nMoyenne exacte : 50 % pour tous les angles."
        elif phase_known:
            explanation="Phase η connue ; β manque pour déterminer A et B."
        else:
            explanation="Phase η moyennée ; les deux valeurs de B réunies.\n50 % même lorsque β est connu."
        if missing:
            text.set_text(f"β supposé uniforme\nP(A=+1 | informations affichées) = {mean:.2%}\n{explanation}\nAucun couple unique sélectionné.")
        elif phase_known:
            aa,bb=cyclic_pair(a,b,e,c)
            text.set_text(f"Point : α={alpha.val:g}°, β={beta.val:g}°\nIndicateur A = +1 : {point:.0%}\nÀ η={eta.val:g}° : (A,B)=({int(aa):+d},{int(bb):+d})\nLes deux signes sont déterminés.")
        else:
            text.set_text(f"Point : α={alpha.val:g}°, β={beta.val:g}°\nProbabilité de la carte : {point:.2%}\n{explanation}")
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
    """Exécuter le protocole de référence ou ouvrir seulement les cartes.

    Les quatre lots CHSH sont indépendants. La courbe et la convergence
    réemploient ensuite un même lot : leurs points ne sont pas indépendants.
    """
    parser=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--coherence","--c",type=float,default=1.,help="cohérence c dans [0,1] (défaut : 1)")
    parser.add_argument("--pairs",type=int,default=100000,help="paires par contexte CHSH (défaut : 100000)")
    parser.add_argument("--seed",type=int,default=20261220,help="graine du générateur pseudo-aléatoire")
    parser.add_argument("--quick",action="store_true",help="19 points de courbe au lieu de 73 ; mêmes lois")
    parser.add_argument("--no-show",action="store_true",help="enregistrer sans ouvrir de fenêtre")
    parser.add_argument("--explore-only",action="store_true",help="ouvrir les cartes sans simuler les lots ni écrire de rapport")
    parser.add_argument("--no-full-journal",action="store_true",help="omettre les NPZ complets ; conserver les extraits CSV")
    parser.add_argument("--output-dir",type=Path,default=Path(__file__).resolve().parent/"resultats_bell50",
                        help="dossier des résultats ; utiliser un dossier distinct pour chaque expérience")
    args=parser.parse_args(argv)
    try:
        c=validate_coherence(args.coherence)
    except ValueError as exc:
        parser.error(str(exc))
    if args.pairs<100:
        parser.error("--pairs doit etre au moins 100.")
    if args.explore_only:
        if args.no_show:
            parser.error("--explore-only ouvre une fenêtre et ne s'emploie pas avec --no-show.")
        import matplotlib.pyplot as plt
        make_explorer(c,args.seed)
        plt.show()
        return None
    if args.no_show:
        import matplotlib
        matplotlib.use("Agg")
    out=args.output_dir.resolve()
    # Un rapport sans journaux ne doit pas sembler accompagné de NPZ anciens.
    if args.no_full_journal and any(out.glob("journal_chsh_*.npz")):
        parser.error("Ce dossier contient déjà des journaux CHSH. Choisir un nouveau --output-dir avec --no-full-journal.")
    out.mkdir(parents=True,exist_ok=True)
    rng=np.random.default_rng(args.seed)
    report=dict(version=VERSION,seed=args.seed,pairs_per_context=args.pairs,coherence=c,visibility=(1+c)/2,
                eta_source="arg(z_H) modulo pi, before settings", all_trials_counted=True,
                law="P_det=T_C; cyclic rules use both current settings",numpy=np.__version__,python=platform.python_version(),
                journal_files=[] if args.no_full_journal else [f"journal_chsh_{k}.npz" for k in range(4)],
                interpretation="Assigned detection signs; local fields are not changed by cyclic readout")
    # Un lot neuf par couple de réglages : addition des variances CHSH permise.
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
    # Un même lot pour visualiser la loi en fonction des angles ; ceci ne
    # représente pas des mesures successives physiques sur les mêmes paires.
    bank=prepare(args.pairs,rng,c)
    report["source"]=dict(measured_coherence=float(np.cos(bank.delta).mean()),
                           eta_first_circular_moment=float(abs(np.exp(2j*bank.eta).mean())),
                           max_Q_difference=float(np.max(abs(np.sum(abs(bank.ea)**2,axis=1)-np.sum(abs(bank.eb)**2,axis=1)))))
    report["curve"]=[]
    for deg in np.linspace(0,180,19 if args.quick else 73):
        row,_=evaluate(bank,np.deg2rad(deg),0.,c)
        row["delta_deg"]=float(deg)
        report["curve"].append(row)
    # Sous-lots emboîtés : une courbe de convergence, pas neuf répétitions.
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
    (out/"rapport.json").write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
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
