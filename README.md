# Locality and entanglement — review package, v8.3

Christian Revoire. Independent, unpublished research. Distribution prepared 1 January 2027 from the author's latest French v8.3; the manuscript's revision date remains 31 December 2026. [![DOI](https://zenodo.org/badge/github/1511734374.svg)](https://doi.org/10.5281/zenodo.25867891)

Start with [the paper](paper.pdf), its editable [Markdown source](paper.md), and the [supplementary scientific notes](NOTES.md). This edition is autonomous: copy this folder alone to share it or place it in a Git repository. The archive contains calculations and simulations, not experimental data.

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

Writing, translation and verification were AI-assisted and remain subject to author review. No new license is assigned by packaging this work.
