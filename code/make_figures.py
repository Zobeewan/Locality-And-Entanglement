"""Generate the manuscript's static scientific figures from explicit formulas."""
from pathlib import Path
import os
ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault('MPLCONFIGDIR', str(ROOT/'_build/mpl_cache'))
import numpy as np
import matplotlib
matplotlib.use('Agg')
from matplotlib import pyplot as plt


def main():
    out = ROOT/'figures'; out.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9,
                         'axes.spines.top': False, 'axes.spines.right': False})
    blue, orange, teal = '#23566e', '#ad6134', '#407e69'
    t = np.linspace(0, 6, 501); c = np.tanh(t/2)
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.7), layout='constrained')
    axes[0].plot(t, c, color=blue, label='Cohérence c')
    axes[0].plot(t, (1+c)/2, color=orange, ls='--', label='Visibilité originale V')
    axes[0].plot(t, (1+2*c)/3, color=teal, ls=':', label='Poids isotrope w')
    axes[0].set(xlabel='Durée de préparation κT', ylabel='Paramètres sans dimension', ylim=(-.02, 1.04))
    axes[0].legend(frameon=False, fontsize=8, loc='lower right')
    axes[1].plot(t, np.sqrt(2)*(1+c), color=orange, ls='--', label='Préparation originale')
    axes[1].plot(t, 2*np.sqrt(2)*(1+2*c)/3, color=teal, label='Préparation isotrope')
    axes[1].axhline(2, color='gray', ls=':', label='Seuil CHSH')
    axes[1].set(xlabel='Durée de préparation κT', ylabel='Maximum CHSH du tableau', ylim=(.85, 2.92))
    axes[1].legend(frameon=False, fontsize=8, loc='lower right')
    for ax in axes: ax.grid(alpha=.15)
    fig.savefig(out/'relaxation.png', dpi=300); plt.close(fig)

    epsilon = np.linspace(0, 1, 501); w = 1-epsilon
    fig, axes = plt.subplots(1, 2, figsize=(7.1, 2.7), layout='constrained')
    axes[0].axvspan(0, 1-1/np.sqrt(2), color='#dae9ef')
    axes[0].axvspan(1-1/np.sqrt(2), 2/3, color='#f3e5d7')
    axes[0].axvspan(2/3, 1, color='#e3ece5')
    axes[0].plot(epsilon, 2*np.sqrt(2)*w, color=blue, label='CHSH maximal')
    axes[0].plot(epsilon, np.maximum(0, (3*w-1)/2), color=orange, ls='--', label='Concurrence')
    axes[0].axhline(2, color='gray', ls=':')
    axes[0].set(xlabel='Bruit blanc ε', ylabel='CHSH et concurrence', xlim=(0, 1), ylim=(-.06, 2.95))
    axes[0].legend(frameon=False, fontsize=8)
    delta = np.linspace(0, np.pi/2, 501)
    for weight, color, label in [(1., blue, 'w = 1'), (2/3, orange, 'w = 2/3'), (0., teal, 'w = 0')]:
        axes[1].plot(np.rad2deg(delta), (1+weight*np.cos(2*delta))/2, color=color, label=label)
    axes[1].axhline(.5, color='gray', ls=':')
    axes[1].set(xlabel='Écart des analyseurs Δ (degrés)', ylabel='P(A = + | B = −)',
                xticks=[0, 22.5, 45, 67.5, 90], ylim=(-.03, 1.03))
    axes[1].legend(frameon=False, fontsize=8)
    for ax in axes: ax.grid(alpha=.12)
    fig.savefig(out/'werner_bayes.png', dpi=300); plt.close(fig)


if __name__ == '__main__':
    main()
