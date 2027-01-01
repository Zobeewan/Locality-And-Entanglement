# Localité et intrication : cohérence de pair et invariances des champs établis

**Christian Revoire** · Recherche indépendante (v8.3)  
[![DOI](https://zenodo.org/badge/github/1511734374.svg)](https://doi.org/10.5281/zenodo.25867891) · [ORCID](https://orcid.org/0009-0004-8424-9053)

> **Lien:** [PDF](Locality%20and%20entanglement.pdf) · [Markdown](paper.md) · [Dynamical & Relativistic Notes](NOTES.md) · [Version française](French/)

## Aperçu

Les champs classiques peuvent-ils demeurer strictement invariants face à des configurations de mesure distantes, tout en reproduisant les statistiques de l’intrication quantique ? Ce dépôt contient le manuscrit théorique, les développements mathématiques ainsi que des outils de vérification reproductibles permettant d’explorer cette question.

* **Thèse centrale :** La localité des champs physiques est définie, pour chaque réalisation, comme l’invariance des champs locaux face à des changements de configurations distantes, c'est mathématiquement compatible avec des probabilités de mesure conjointe non factorisables \(P = T_C\) qui atteignent la borne de Tsirelson \(S = 2\sqrt{2}\).
* **Clarification du cadre théorique de Bell :** Le modèle distingue la dynamique des champs, la loi conjointe de projection/lecture et le conditionnement bayésien, sans pour autant prétendre réfuter le théorème de Bell.
* **Extensions et falsifiabilité :** Couvre la relaxation de phase partielle, l'isotropisation de Werner, le bruit dépolarisant local, les états purs à \(N\)-qubit (GHZ, W), ainsi que les prédictions distinctes selon que l'on utilise des bases de polarisation circulaire ou linéaire.

## Fichiers et périmètre

| Fichier | Fonction |
|---|---|
| paper.md / paper.pdf | Article complet, neuf annexes et 26 références |
| NOTES.md | Compléments dynamiques et relativistes regroupés |
| code/simulation.py | Champs Bell v50.1, lecture cyclique, cartes d'information ; modes Monte-Carlo paire/GHZ ajoutés |
| code/model.py | Sources paire et N, références de Born indépendantes, isotropisation et bruit |
| code/verify.py | Les six ensembles de vérification en une commande |
| code/build.py | Régénération des deux figures et du PDF ; contrôle des liens locaux |
| figures/ | Deux figures du manuscrit |
| reports/verification.json | Résultats numériques reproductibles |
| references.bib | Métadonnées bibliographiques |
| requirements.txt | Dépendances Python |

## Installer et vérifier

Python 3.10 ou plus récent. NumPy suffit aux vérifications numériques ; Matplotlib sert aux figures, à l'explorateur interactif et à la reconstruction du PDF.

~~~text
python -m pip install -r requirements.txt
python code/verify.py
python code/build.py --check
~~~

Exécuter depuis la racine de cette édition. La vérification réécrit uniquement reports/verification.json. Elle lance :

1. Le noyau : 2 640 contextes conditionnels de champs et 280 contextes de l'échantillonneur cyclique.
2. Les extensions multipartites et bruitées : 5 980 assertions, bases complexes, N = 2–5, GHZ, W, mélanges et contrôles Monte-Carlo séparés.
3. Les transformations de Lorentz passives d'impulsions de Maxwell à fronts plans.
4. La relaxation en temps propre et la lecture à cohérence incomplète.
5. Le transport local de Schrödinger, les détecteurs physiquement mobiles et les sources radiales non gaussiennes.
6. Les 199 clarifications : c=0, moments locaux d'intensité, Malus/IQ, reconstruction cohérence/bruit et phases fixes ou dispersées.

Les nombres d'assertions et de contextes sont des unités différentes. Les erreurs de quadrature exacte, de différence finie et de Monte-Carlo sont séparées dans le rapport. La réussite vérifie la cohérence des calculs spécifiés, pas une validation expérimentale ni une priorité historique.

## Lancer les simulations

~~~text
python code/simulation.py --explore-only --c 0.5
python code/simulation.py --pairs 100000 --c 1 --quick --no-show --no-full-journal --output-dir reports/demo_historical
python code/simulation.py --mode pair --samples 300000 --c 0.5 --epsilon 0.2 --seed 20261225 --output reports/demo_pair.json
python code/simulation.py --mode ghz --n 3 --samples 300000 --seed 20261225 --output reports/demo_ghz.json
~~~

La première commande ouvre une fenêtre Matplotlib. L'interface historique emploie des analyseurs linéaires ; la vérification des covariances couvre aussi des bases complexes. Les trois vues distinguent marginale, conditionnement sur le résultat de Bob et pronostic déterministe à η et réglages connus. Un β manquant est intégré avec le prior uniforme affiché. Moyenner l'information ne modifie ni les champs préparés ni le journal.

Le code construit les ondes et les intensités avant le tirage des résultats. Son échantillonneur cyclique utilise la table analytique et les deux réglages ; l'estimation empirique de covariance ne pilote pas ce tirage. La comparaison I/Q est une autre lecture, factorisable. À c=0, la source reste corrélée ; un paramètre d'ordre de phase nul ne signifie pas covariance nulle.

Les modes paire et GHZ estiment des statistiques de champs, pas des journaux de clics. Les estimations de covariance peuvent avoir des cases négatives à taille finie et ne sont pas tronquées. Le carré d'un moment GHZ estimé introduit un biais à taille finie. c et epsilon concernent uniquement le mode paire. Un dossier de sortie neuf évite de confondre anciens et nouveaux journaux.

## Reconstruire le PDF

Le PDF fourni est directement lisible. Sa reconstruction exige aussi [Tectonic](https://tectonic-typesetting.github.io/book/latest/getting-started/first-document.html) dans le PATH :

~~~text
python code/build.py
~~~

Le script utilise les polices de Matplotlib, régénère les figures à partir des formules, compose les équations vectorielles et écrit paper.pdf. Tectonic télécharge ses ressources TeX standard au premier lancement ; TECTONIC_CACHE_DIR permet de réutiliser un cache. Les fichiers temporaires restent dans _build, ignoré par Git. --figures-only régénère seulement les graphiques. Vérification numérique et lecture du PDF n'exigent ni Tectonic ni accès réseau.

## Traduction et provenance

L'édition anglaise traduit tous les paragraphes, annexes, tableaux, légendes, notes, commentaires, docstrings, messages et contrôles du simulateur. Les titres bibliographiques et noms d'auteurs gardent leur graphie publiée. La notation descriptive est adaptée systématiquement : T_brut devient T_raw, P_bruite devient P_noisy et c_lum devient c_light. Les virgules décimales deviennent des points ; valeurs et numéros d'équations restent inchangés.

« Champs établis » garde le sens de même réalisation préparée, et non de champs immobiles. « Lecture » désigne la loi d'observation postulée. Indépendance des résultats, indépendance des paramètres, invariance des champs et no-signaling restent distincts. « Représentation » ne devient pas « dérivation dynamique ». Hypothèses et limites conservent leur portée.

Les algorithmes historiques, tolérances, graines et construction de source sont conservés. Le regroupement, la documentation, les légendes et les sorties ont été adaptés. Les six ensembles sont exécutés dans les deux éditions et comparés. La distribution ne contient ni identifiants secrets, ni chemins propres à la machine, ni dépendance aux anciens brouillons.

Rédaction, traduction et vérifications assistées par IA, soumises à la relecture de l'auteur.
