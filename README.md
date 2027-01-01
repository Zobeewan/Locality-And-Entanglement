# Locality and Entanglement: Pair Coherence and Invariance of Established Fields

**Christian Revoire** · Independent Research (v8.3)  
[![DOI](https://zenodo.org/badge/github/1511734374.svg)](https://doi.org/10.5281/zenodo.25867891) · [ORCID](https://orcid.org/0009-0004-8424-9053)

> **Read the manuscript:** [PDF](Locality%20and%20entanglement.pdf) · [Markdown](paper.md) · [Dynamical & Relativistic Notes](NOTES.md) · [Version française](French/)

## Overview

Can classical fields remain strictly invariant under distant measurement settings while reproducing quantum entanglement statistics? This repository contains the theoretical manuscript, mathematical derivations, and reproducible verification suites exploring that question.

* **Core thesis:** Physical field locality is defined realization-by-realization as the invariance of local fields under changes in distant settings, it is mathematically compatible with non-factorizable joint readout probabilities (\(P = T_C\)) that reach the Tsirelson bound (\(S = 2\sqrt{2}\)).
* **Clarifying Bell's framework:** The model separates field dynamics, the joint projection/readout law, and Bayesian conditioning without claiming a refutation of Bell's theorem.
* **Extensions & falsifiability:** Covers partial phase relaxation, Werner isotropization, local depolarizing noise, \(N\)-qubit pure states (GHZ, W), and distinct predictions in circular vs. linear polarization bases.

Christian Revoire. Independent, unpublished research. 

## Files and scope

| File | Purpose |
|---|---|
| paper.md / paper.pdf | Complete article, nine appendices and 26 references |
| NOTES.md | Consolidated dynamical and relativistic supplements |
| code/simulation.py | Historical Bell v50.1 fields, cyclic readout, information maps; additional pair/GHZ Monte Carlo modes |
| code/model.py | Pair and N-field sources, independent Born references, isotropization and noise |
| code/verify.py | All six verification suites in one command |
| code/build.py | Regenerate both figures and PDF; check local links |
| figures/ | Two manuscript figures, with English labels |
| reports/verification.json | Reproducible numerical results |
| references.bib | Bibliographic metadata |
| requirements.txt | Python dependencies |

The compact layout replaces historical module paths in the paper with their current equivalents. Editorial-history filenames mentioned in Appendix I document earlier versions; those archives are not runtime dependencies and are not included. Section numbers retained in historical simulator docstrings refer to the earlier paper. The scientific equations and their numbering are preserved.

## Install and verify

Python 3.10 or later. NumPy alone suffices for numerical verification; Matplotlib is needed for plotting, the interactive explorer and PDF rebuilding.

~~~text
python -m pip install -r requirements.txt
python code/verify.py
python code/build.py --check
~~~

Run these commands from this edition's root. The first verification command overwrites only reports/verification.json. It runs:

1. Core field identities: 2,640 conditional field contexts and 280 cyclic-sampler contexts.
2. Multipartite and noise extensions: 5,980 assertions, including complex bases, N = 2–5, GHZ, W, mixtures and separate Monte Carlo checks.
3. Passive Lorentz transformations of plane-fronted Maxwell pulses.
4. Proper-time relaxation and incomplete-coherence readout.
5. Local Schrödinger transport, physically moving detectors and radial non-Gaussian sources.
6. The 199 clarification checks: c=0, local intensity moments, Malus/IQ, coherence/noise reconstruction and fixed/dispersed phases.

Assertion counts and context counts are different units. Exact-quadrature errors, finite-difference errors and Monte Carlo errors are reported separately. Passing checks establish consistency of the specified calculations, not experimental validation or priority.

## Run the simulations

~~~text
python code/simulation.py --explore-only --c 0.5
python code/simulation.py --pairs 100000 --c 1 --quick --no-show --no-full-journal --output-dir reports/demo_historical
python code/simulation.py --mode pair --samples 300000 --c 0.5 --epsilon 0.2 --seed 20261225 --output reports/demo_pair.json
python code/simulation.py --mode ghz --n 3 --samples 300000 --seed 20261225 --output reports/demo_ghz.json
~~~

The first command opens a Matplotlib window. The historical default interface uses linear analyzers; the covariance verification also covers complex bases. The three information views distinguish a marginal, conditioning on Bob's outcome, and a deterministic prediction given η and both settings. A missing β is integrated with the displayed uniform prior. Averaging information does not change the prepared fields or event log.

The historical code constructs the waves and their intensities before sampling outcomes. Its cyclic sampler uses the analytical table and both settings; the empirical covariance estimate does not drive that sampler. The I/Q comparison is a different, factorizable readout. At c=0, the source is still correlated; vanishing phase order does not mean vanishing covariance.

The pair and GHZ modes estimate field statistics, not click logs. Finite-sample covariance estimates may have negative entries and are not clipped. Squaring an estimated GHZ moment introduces finite-sample bias. c and epsilon apply only to pair mode. A fresh output directory avoids confusing old and new event logs.

## Rebuild the PDF

The supplied PDF is ready to read. Rebuilding additionally requires [Tectonic](https://tectonic-typesetting.github.io/book/latest/getting-started/first-document.html) on PATH:

~~~text
python code/build.py
~~~

The script uses fonts supplied by Matplotlib, regenerates figures from the stated formulas, compiles vector equations, and writes paper.pdf. Tectonic downloads standard TeX resources on first use; set TECTONIC_CACHE_DIR to reuse a cache. Temporary files stay in _build, which is ignored by Git. To regenerate only the plots, use --figures-only. Neither numerical verification nor reading the PDF requires Tectonic or network access.

## Translation and provenance

The English edition translates all manuscript paragraphs, appendices, tables, figure labels, supplementary notes, simulator comments, docstrings, messages and interface controls. Bibliographic titles and author names retain their published spelling. Descriptive notation is localized consistently: T_brut becomes T_raw, P_bruite becomes P_noisy, and c_lum becomes c_light. Decimal commas become decimal points; values and equation numbers are unchanged.

Established fields means the same prepared realization is held fixed; it does not mean static fields. Readout denotes the stipulated observation law. Outcome independence, parameter independence, field invariance and no-signaling remain distinct. Representation is not translated as a dynamical derivation. Conjectures and limitations retain their original scope.

The historical algorithms, tolerances, seeds and source construction are retained. The wrapper layout, documentation, display labels and output routing have changed. The six suites are run in both language editions and compared. The distribution contains no credentials, machine-specific runtime paths or dependency on the author's older drafts.

Writing, translation and verification were AI-assisted and remain subject to author review.
