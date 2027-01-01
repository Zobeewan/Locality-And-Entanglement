# Ouvertures dynamiques et relativistes — complément de la v8.3

La v8.3 recentre l'article sur l'intrication. Les développements ci-dessous sont conservés comme exploration complémentaire ; ils ne sont pas des conditions manquantes de la loi de lecture postulée.

Ils reprennent la section 8 de la v8.2 de l'auteur, sans modifier ses calculs. La [note détaillée de la v8.2](NOTES.md) expose les hypothèses et les résultats des contrôles. Les références [22]-[24] sont celles du [manuscrit actuel](paper.md).

La différence entre un guidage local et le guidage bohmien calculé à partir du moment représenté concerne leur identification en tant que dynamiques de trajectoires. Elle n'est ni une objection à la construction de champs invariants ni une condition supplémentaire de son critère de localité. Une théorie plus générale des interactions reste un objectif de recherche.

## Développement conservé : Ouverture : dynamique spatiale, guidage et relativité

### 8.1. Transport de l'état représenté par des équations locales

Un premier prolongement spatial consiste à préparer deux champs aléatoires \(\chi_A(\mathbf x,t;\lambda)\), \(\chi_B(\mathbf y,t;\lambda)\), puis à les faire évoluer selon deux équations linéaires locales :

$$
i\hbar\partial_t\chi_A=H_A\chi_A,\qquad
i\hbar\partial_t\chi_B=H_B\chi_B,\qquad
\Psi(\mathbf x,\mathbf y,t)
=-\frac{1}{\sqrt2}\langle\chi_A(\mathbf x,t)\chi_B(\mathbf y,t)\rangle.
$$

Les Hamiltoniens auto-adjoints \(H_A,H_B\) agissent sur les variables de leur branche et ne dépendent pas de la réalisation aléatoire. Sous les conditions de régularité permettant de dériver la moyenne, la règle du produit donne :

$$
i\hbar\partial_t\Psi=(H_A\otimes I+I\otimes H_B)\Psi.
$$

Le moment conjoint suit donc exactement l'équation bipartite correspondante, même si les champs de chaque réalisation restent autonomes. Cette identité concerne un Hamiltonien sans terme d'interaction entre branches après séparation. Elle représente une dynamique de l'état, au-delà d'une seule table statique, sans fournir à elle seule toutes les interactions de la mécanique quantique.

Une réalisation explicite prend deux modes orthonormés par branche et pose \(\chi_A=z_Hf_{A,0}+z_Vf_{A,1}\), \(\chi_B=z_V^*f_{B,0}-z_H^*f_{B,1}\). La contraction reconstruit \(\Psi=(f_{A,0}f_{B,1}-f_{A,1}f_{B,0})/\sqrt2\). Pour la source gaussienne, la covariance des intensités vaut \(2|\Psi|^2\). Les modes peuvent contenir des impulsions différentes ; la conjugaison porte sur les coefficients de préparation, tandis que chaque mode évolue ensuite vers l'avant selon son équation locale.

Le compagnon vérifie cette identité avec des modes libres tridimensionnels dans une boîte périodique. Il vérifie aussi des superpositions de paquets gaussiens libres de vitesses de groupe différentes. Si \(\chi_j=E_jg_j\), avec \(E_j\) indépendant de la position, la vitesse de courant dépend de l'enveloppe \(g_j\), même lorsque celle-ci est une superposition. Sa forme et ses phases relatives influencent cette vitesse ; le facteur interne commun continue de se simplifier. Si les composantes ont des enveloppes différentes, leurs poids et leurs éventuels termes d'interférence interviennent. La séparation des facteurs est donc une hypothèse identifiable, et non une propriété de toutes les ondes.

Cette construction de Schrödinger est non relativiste : une équation locale ne garantit pas à elle seule un domaine de propagation borné par la vitesse de la lumière. La complétion électromagnétique suivante répond à cette seconde exigence.

### 8.2. Une complétion compatible avec l'autonomie des champs

Les corrélations de préparation n'ont pas à modifier la vitesse des ondes pour être conservées durant leur propagation. Une vitesse de front bornée et une synchronisation statistique sont compatibles. Le programme pertinent consiste à associer les amplitudes déjà construites à des modes spatiotemporels, à spécifier leur équation locale, puis à vérifier les transformations des champs, des appareils et de la loi de lecture.

Pour une interprétation électromagnétique, une possibilité consiste à écrire, après émission, un tenseur de champ par branche sous la forme

$$
\mathcal F_j^{\mu\nu}(x;\lambda_{\rm ch})
=\sum_{a=H,V}E_{j,a}(\lambda_{\rm ch})f_{j,a}^{\mu\nu}(x),
\qquad
\partial_\mu\mathcal F_j^{\mu\nu}=0,\quad
\partial_{[\rho}\mathcal F_{j,\mu\nu]}=0.
$$

Les modes \(f_{j,a}\) sont des solutions de Maxwell dans la région de propagation libre ; les corrélations des coefficients sont fixées à la source. Le champ d'une branche ne reçoit alors aucun réglage de l'autre. Maxwell apporte une propagation causale ; cette propriété est ajoutée au modèle d'amplitudes, et non déduite des seules marginales uniformes.

La préparation peut, elle aussi, recevoir une formulation covariante. En unités où la vitesse de la lumière \(c_{\rm lum}=1\), soit \(U^\mu\) la quadrivitesse d'un élément de source et \(\tau_{\rm src}\) son temps propre. Si \(\delta\) et \(\kappa\) sont des scalaires attachés à cette préparation, une extension possible de (12) est

$$
U^\mu\partial_\mu\delta=-\kappa\sin\delta,
\qquad U^\mu U_\mu=-1,
\qquad
\frac{d\delta}{d\tau_{\rm src}}=-\kappa\sin\delta.
$$

Le couplage n'agit que dans la région de contact, puis cesse. Il s'agit du temps propre de la **source**, pas d'une horloge propre d'une onde lumineuse. Le choix d'une phase scalaire et d'une horloge matérielle est une hypothèse de complétion. Pour une source inertielle vue avec un facteur de Lorentz \(\Gamma\), la même relaxation s'écrit \(d\delta/dt=-(\kappa/\Gamma)\sin\delta\), et \(c(t)=\tanh[\kappa t/(2\Gamma)]\). Un temps de préparation physique ne peut donc pas être traité comme une même durée coordonnée dans tous les référentiels.

### 8.3. Changement de référentiel et mouvement des appareils

Pour un détecteur de quadrivitesse \(u_j\), une amplitude de polarisation peut être définie par la contraction scalaire

$$
a_{j,s}=e_{j,s,\mu}^{*}\mathcal F_j^{\mu\nu}u_{j,\nu},
\qquad I_{j,s}=|a_{j,s}|^2,
$$

où les axes d'analyse \(e_{j,s}\) sont définis dans le repère du détecteur. Transformer ensemble le champ, les événements, \(u_j\) et les axes laisse cette amplitude, puis les covariances de lecture, inchangées pour une même expérience. Une modification physique du mouvement des appareils est une autre expérience. Elle peut être calculée en gardant les champs de source fixés et en changeant les quadrivitesses et les axes des détecteurs.

Dans le cas idéal d'un rayon par branche et d'un appareil analysant complètement le plan transverse, le transfert des deux composantes prend la forme \(M_j=D_jR_j\), où \(D_j=\Gamma_j(1-\mathbf v_j\cdot\mathbf n_j)\) est le facteur Doppler en unités \(c_{\rm lum}=1\), et \(R_j\) une rotation entre bases transverses. Les gains \(D_A^2D_B^2\) se simplifient dans la covariance normalisée. Les axes effectifs changent, mais leur compensation permet de retrouver \(S=2\sqrt2\). Le compagnon vérifie cette propriété pour sept configurations de mouvement.

Pour plusieurs directions, les facteurs Doppler et les rotations diffèrent selon les modes. Oublier la direction après lecture peut alors produire un mélange de polarisations et réduire la visibilité. Un exemple à trois directions, avec Alice immobile et des canaux transverses idéaux, donne \(S_{\max}\simeq2{,}7782\) ; sa table coïncide avec la loi de Born d'un état mélangé. Ce résultat dépend du protocole d'acceptance et de pondération des modes, et n'est pas une prédiction universelle pour tout appareil mobile. Le rôle conjoint de la polarisation, de l'impulsion et des observables est discuté dans [22].

Le compagnon contient une réalisation limitée de ce programme par des impulsions de Maxwell à fronts plans, avec contrôles des équations de champ, des transformations et des tables. Ces impulsions sont étendues transversalement ; elles ne constituent pas encore des paquets localisés d'énergie finie. Le complément de la v8.1 examine l'horloge de préparation et la famille à cohérence incomplète. Les hypothèses et résultats sont détaillés dans la note d'exploration, séparément des identités principales du papier.

### 8.4. Guidage local et correspondance avec les ondes pilotes

L'invariance des champs peut garantir celle d'une loi de guidage locale. Si le champ \(\chi_A\) est inchangé dans un voisinage sous intervention distante, sa dérivée spatiale l'est aussi. La loi de courant

$$
\mathbf v_A^\lambda=
\frac{\hbar}{m_A}
\frac{\operatorname{Im}(\chi_A^\dagger\nabla_A\chi_A)}
{\chi_A^\dagger\chi_A}
$$

reste donc invariante partout où la densité est non nulle. Il n'y a aucune incohérence à construire une telle dynamique locale à partir des champs du modèle. La question suivante est celle de sa correspondance avec une théorie précise de trajectoires et de mesures.

La représentation de la section 8.1 conserve la dépendance de \(\Psi(\mathbf x,\mathbf y)\) à ses deux arguments, sans introduire la position actuelle de Bob dans l'équation de \(\chi_A\). Elle distingue ainsi une dépendance de la représentation conjointe et une dépendance dynamique du champ individuel. En revanche, la vitesse bohmienne usuelle calculée à partir de \(\Psi\) est un rapport non linéaire. L'identité du moment ne permet pas de permuter une moyenne et ce rapport.

Pour un singulet de modes internes multiplié par une enveloppe spatiale factorisée, l'autonomie du mouvement libre est déjà attendue. Des enveloppes différenciées ou des couplages entre modes internes et position rendent la comparaison plus riche. Le compagnon donne un exemple où l'état représenté suit exactement Schrödinger, mais où sa vitesse bohmienne à position d'Alice fixée varie avec la position de Bob. Cet exemple situe ce qu'il faut encore identifier pour établir une équivalence de trajectoires ; il ne remet pas en cause l'invariance des champs aléatoires eux-mêmes.

Les champs conditionnels étudiés par Norsen, Marian et Oriols [23] et les complétions relativistes bohmiennes [24] fournissent des points de comparaison. Le programme consiste à confronter les équations, les courants et la distribution des positions, plutôt qu'à déduire une équivalence ou une impossibilité du seul nom des variables.

Pour explorer la gravitation, il faudrait ensuite identifier les champs physiques et leur énergie-impulsion, y compris les degrés de liberté impliqués dans la relaxation dissipative. La propagation sur une géométrie donnée et la loi de lecture pourraient alors être étudiées ensemble. Les identités obtenues ici constituent des correspondances vérifiables ; elles ne dérivent pas encore une dynamique gravitationnelle.



## Interpréter la portée des calculs

L'absence d'une dépendance au réglage distant est compatible avec une propagation bornée. Cette absence ne fixe cependant pas la dispersion ni les caractéristiques de l'équation de propagation : pour Schrödinger libre, la vitesse de groupe dépend de l'impulsion, et la dispersion n'est pas celle de Maxwell. On peut conserver les statistiques de modes dans un transport causal défini ; conserver toutes les prédictions spatiales de la dynamique initiale demande une correspondance supplémentaire.

Le calcul des appareils mobiles applique une loi covariante commune à des configurations définies. Les rotations des écrans, les directions reçues et leurs poids restent des données de l'expérience, même sans bruit. Une généralisation de la méthode est donc possible ; la même valeur de visibilité ou la même compensation n'est pas universelle.

Les tests existants sont conservés : [Maxwell et changements de référentiel](code/verify.py), [horloge propre et préparation](code/verify.py), [Schrödinger, mouvement des appareils et robustesse](code/verify.py). Aucun calcul gravitationnel supplémentaire n'est ajouté à la v8.3.


---

# Exploration accompagnant la v8.2

30 décembre 2026. Calculs complémentaires, distincts des résultats déjà vérifiés de la v8. Les équations ci-dessous démontrent des correspondances sous des hypothèses explicites ; les calculs numériques les contrôlent sur des exemples. Ils ne constituent pas une expérience physique ni une preuve d'originalité historique.

## 1. Deux équations de Schrödinger locales transportent un état intriqué représenté

Prenons deux modes orthonormés par branche, évoluant sous un Hamiltonien local linéaire, auto-adjoint et déterministe. Avec les coefficients de la source parfaitement synchronisée :

$$
\chi_A(\mathbf x,t)=z_H f_{A,0}(\mathbf x,t)+z_V f_{A,1}(\mathbf x,t),
\qquad
\chi_B(\mathbf y,t)=z_V^* f_{B,0}(\mathbf y,t)-z_H^* f_{B,1}(\mathbf y,t).
$$

Les variables complexes centrées vérifient \(\langle z_i z_j^*\rangle=\delta_{ij}\) et \(\langle z_i z_j\rangle=0\). Leur contraction donne

$$
\Psi(\mathbf x,\mathbf y,t)
=-\frac{\langle\chi_A(\mathbf x,t)\chi_B(\mathbf y,t)\rangle}{\sqrt2}
=\frac{f_{A,0}f_{B,1}-f_{A,1}f_{B,0}}{\sqrt2}.
$$

L'orthonormalité rend cet état normalisé. Si

$$
i\hbar\partial_t\chi_A=H_A\chi_A,\qquad
i\hbar\partial_t\chi_B=H_B\chi_B,
$$

la dérivation sous la moyenne, lorsque la régularité le permet, donne exactement

$$
i\hbar\partial_t\Psi
=(H_A\otimes I+I\otimes H_B)\Psi.
$$

La conclusion constructive est précise : **des champs aléatoires autonomes en espace ordinaire peuvent transporter, par leur moment conjoint, une fonction d'onde intriquée suivant une équation bipartite de Schrödinger sans interaction entre les branches**. Le résultat ne demande pas que les deux modes aient la même impulsion. Les potentiels locaux peuvent dépendre du temps, sous les conditions habituelles de définition de l'évolution.

Pour la source gaussienne, le moment normal croisé \(\langle\chi_A^*\chi_B\rangle\) est nul. La contraction d'ordre quatre fournit alors

$$
\operatorname{Cov}(|\chi_A(\mathbf x)|^2,|\chi_B(\mathbf y)|^2)
=|\langle\chi_A(\mathbf x)\chi_B(\mathbf y)\rangle|^2
=2|\Psi(\mathbf x,\mathbf y)|^2.
$$

Son intégrale double vaut 2. Sa normalisation reproduit donc la densité de Born spatiale. Cette identification demeure un usage de la loi de lecture du modèle.

La conjugaison des coefficients est une relation de préparation. Imposer en plus que tout le champ de Bob soit à chaque instant le conjugué du champ d'Alice serait une autre contrainte : la conjugaison d'une solution de Schrödinger à potentiel réel change le signe de \(i\). Ici, les modes des deux branches évoluent vers l'avant dans le temps selon leurs équations respectives.

Les représentations de corrélations et de dynamiques quantiques par des champs aléatoires ont des antécédents, notamment [Khrennikov, version 2010](https://arxiv.org/pdf/0905.4791v3). Cette extension explicite les possibilités de la source étudiée ; elle n'est pas présentée comme une découverte du principe général.

### Contrôle numérique

Le calcul utilise des modes libres sur une boîte tridimensionnelle périodique, avec \(\hbar=m=1\), et la mesure normalisée \(d^3x/(2\pi)^3\). Dans chaque branche, le premier mode est une onde plane et le second une superposition de deux ondes planes d'impulsions différentes.

| Vérification | Écart maximal |
|---|---:|
| Moment des champs contre la fonction d'onde explicite, 667 couples de positions à trois instants | \(2{,}37\times10^{-15}\) |
| Covariance contre \(2|\Psi|^2\) | \(2{,}23\times10^{-14}\) |
| Équation de Schrödinger, dérivée temporelle par différence centrée | \(1{,}60\times10^{-9}\) |
| Normalisation spatiale, grille de 512 points par branche | \(4{,}45\times10^{-16}\) |

L'erreur de la dérivée temporelle inclut l'erreur de discrétisation. La boîte périodique vérifie l'identité dynamique ; elle ne décrit pas un paquet relativiste localisé.

## 2. Vitesses différentes, interférence et guidage

Pour un champ vectoriel factorisé \(\chi=E g(\mathbf x,t)\), avec \(E\) indépendant de la position,

$$
\mathbf v^\lambda
=\frac{\hbar}{m}
\frac{\operatorname{Im}(\chi^\dagger\nabla\chi)}{\chi^\dagger\chi}
=\frac{\hbar}{m}\frac{\operatorname{Im}(g^*\nabla g)}{|g|^2}.
$$

L'annulation de \(E^\dagger E\) reste vraie si \(g=g_1+r e^{i\theta}g_2\), avec deux paquets de vitesses différentes. Mais cette vitesse dépend alors de la forme de la superposition et de sa phase relative. L'annulation du facteur interne ne signifie donc pas que toute phase de préparation est sans effet sur tout mouvement.

Pour deux composantes internes orthogonales ayant des enveloppes différentes, \(\chi=(E_1g_1,E_2g_2)\),

$$
\mathbf v^\lambda
=\frac{|E_1g_1|^2\mathbf v_1+|E_2g_2|^2\mathbf v_2}
{|E_1g_1|^2+|E_2g_2|^2}.
$$

Il n'y a pas de terme d'interférence entre composantes orthogonales dans ce courant. Des modes cohérents superposés dans une même composante peuvent, eux, interférer. Si \(E\) varie spatialement, ses gradients doivent aussi être conservés.

Un test avec deux paquets gaussiens libres, d'impulsions \((0{,}8,0{,}2,-0{,}1)\) et \((-0{,}3,0{,}7,0{,}4)\), vérifie l'annulation à \(1{,}34\times10^{-15}\). Modifier la phase relative locale de 0 à 0,9 radian change bien le champ de vitesse. Cette phase de superposition n'est pas automatiquement la phase de relaxation \(\delta\) du papier ; les identifier demanderait une préparation spatiale qui les relie.

### Ce que garantit l'invariance des champs

Si une intervention distante laisse \(\chi_A\) inchangé dans un voisinage, elle laisse son gradient inchangé. Le guidage local ci-dessus est donc invariant, hors des nœuds où la densité s'annule. Sur ce point, l'argument proposé par l'auteur est correct.

Il faut ensuite choisir ce que l'on compare à la mécanique bohmienne usuelle. Sa vitesse construite à partir de l'état représenté est

$$
\mathbf v_A^\Psi(\mathbf x,\mathbf y)
=\frac{\hbar}{m_A}
\frac{\operatorname{Im}(\Psi^*\nabla_A\Psi)}{|\Psi|^2}.
$$

Ce rapport non linéaire de moments n'est pas en général la vitesse de chaque champ aléatoire. Dans l'exemple spatial testé, à \(\mathbf x=(0{,}2,0{,}3,0{,}4)\) et \(t=0{,}7\), deux positions de Bob donnent respectivement

$$
(0{,}21098,\ 1{,}07749,\ -0{,}25027),\qquad
(0{,}61753,\ 0{,}65729,\ -0{,}05382).
$$

Cela établit la différence entre deux constructions de vitesse, pas une incohérence des champs locaux. Une équivalence de trajectoires demanderait aussi une distribution de positions et une démonstration de sa conservation par le guidage. La règle \(P=T_C\) donne déjà une loi de lecture ; elle ne prouve pas cette propriété supplémentaire d'une dynamique de particules.

Pour un singulet de modes internes multiplié par une enveloppe spatiale factorisée, l'autonomie du mouvement libre est attendue. Le cas intéressant pour poursuivre est celui des modes spatiaux différenciés et des couplages locaux entre les modes internes et la position. Les représentations conditionnelles de [Norsen, Marian et Oriols](https://arxiv.org/abs/1410.3676) fournissent un point de comparaison avec des champs auxiliaires ; elles ne sont pas identifiées automatiquement à la présente construction.

## 3. Appareils physiquement mobiles dans des champs fixés

Un changement passif de coordonnées transforme la même expérience. Un mouvement physique d'un détecteur change l'expérience. Le nouveau test réalise le second calcul : champs et distribution de source fixés, changement de la quadrivitesse et des axes de l'appareil.

Les hypothèses sont : propagation de Maxwell libre, une direction par branche pour le premier test, deux modes transverses complètement analysés, réponse idéale sans filtre spectral, comparaison à même profil d'impulsion. Les intensités sont celles du postulat de lecture. Le calcul n'ajoute pas une loi de conversion intensité-flux de clics.

Avec \(c_{\rm lum}=1\), le champ électrique transverse dans le repère du détecteur subit un transfert

$$
M_j=D_jR_j,\qquad
D_j=\Gamma_j(1-\mathbf v_j\cdot\mathbf n_j).
$$

\(R_j\) est ici une rotation réelle entre les bases transverses choisies. Les intensités reçoivent le gain \(D_j^2\). Pour un rayon fixe, les quatre covariances ont le même facteur \(D_A^2D_B^2\), qui disparaît dans leur normalisation. Le mouvement peut changer les axes effectifs ; les compenser retrouve le singulet.

| Vitesse de Bob, Alice immobile | CHSH aux angles d'écran fixés | CHSH après compensation |
|---|---:|---:|
| \((0,0,0{,}7)c_{\rm lum}\) | 2,828427 | 2,828427 |
| \((0{,}3,0{,}4,0{,}5)c_{\rm lum}\) | 2,815114 | 2,828427 |
| \((0{,}4,-0{,}5,0{,}6)c_{\rm lum}\) | 2,782365 | 2,828427 |

Sept configurations et cinq contextes par configuration sont contrôlés, avant et après compensation. L'écart maximal entre la table de champs et Born dans les bases effectives est inférieur à \(9\times10^{-16}\).

### Trois directions, puis oubli de la direction

L'exemple suivant prépare trois directions \(q\), avec probabilités \((1/4,1/2,1/4)\). Des canaux idéaux analysent chaque plan transverse ; on combine ensuite les données sans conserver l'étiquette de direction. Alice est immobile, ce qui rend sa moyenne d'intensité conditionnelle indépendante de \(q\). Les poids de covariance normalisée sont alors

$$
w_q=\frac{p_q D_A(q)^2D_B(q)^2}
{\sum_r p_rD_A(r)^2D_B(r)^2}.
$$

Avec Bob à \((0{,}4,-0{,}5,0{,}6)c_{\rm lum}\), ils valent environ \((0{,}250378,\ 0{,}483954,\ 0{,}265668)\). La table correspond à l'état

$$
\rho_{\rm mix}
=\sum_q w_q(R_A(q)\otimes R_B(q))P_-
(R_A(q)\otimes R_B(q))^\dagger.
$$

On obtient une pureté 0,964800 et \(S_{\max}=2{,}778201\). La comparaison directe avec Born diffère de moins de \(2{,}3\times10^{-15}\).

La formule des poids n'est pas universelle : si les moyennes des deux branches varient avec la direction, la loi de covariance totale ajoute une covariance de ces moyennes. Une acceptance angulaire, une réponse spectrale ou un autre traitement des impulsions peut également changer la table.

L'intérêt est de déterminer ce qui se compense et ce qui devient un mélange lorsque des modes sont ignorés. Cet exemple ne prédit pas un écart à la mécanique quantique. Le rôle de la polarisation, de l'impulsion et des observables relativistes est discuté par [Peres et Terno](https://arxiv.org/abs/quant-ph/0212023).

## 4. Fluctuations de puissance : au-delà de la gaussianité

À synchronisation parfaite, conservons le couplage \(E_B=J E_A^*\), mais écrivons \(E_A=\sqrt Q\,u\), où \(u\) est isotrope sur la sphère unité complexe à deux composantes et indépendant de \(Q\). Avec \(\langle Q\rangle=2\), \(m_2=\langle Q^2\rangle\), l'isotropie donne les moments de l'équation (65) du papier. Leur contraction fournit

$$
C_{st}=(m_2/6-1)+(m_2/3)P_{\Psi^-}(s,t),\qquad
\sum_{s,t}C_{st}=m_2-4.
$$

| \(m_2\) | Statut | Visibilité |
|---|---|---:|
| 4 | Puissance constante, normalisation indéfinie | — |
| Entre 4 et 6 | Covariances négatives dans certaines bases | Pas de loi de probabilités générale |
| 6 | Singlet exact | 1 |
| 8 | Werner | 2/3 |
| 12 | Werner | 1/2 |

Pour \(m_2\ge6\), la formule générale est \(w_R=m_2/[3(m_2-4)]\). Les valeurs formelles supérieures à 1 lorsque \(4<m_2<6\) ne sont pas des prédictions de violations physiques supplémentaires : les « probabilités » correspondantes peuvent être négatives.

Une source non gaussienne suffit : \(Q=1\) avec probabilité \(2/3\), \(Q=4\) avec probabilité \(1/3\), indépendamment de \(u\). Elle a les mêmes moments pertinents que la source gaussienne et reproduit le singulet. Ce résultat donne une caractérisation précise de la robustesse, sans supposer que tout hasard ou toute superposition produirait le même état.

Le test utilise une quadrature exacte pour les moments angulaires concernés, cinq lois radiales et neuf paires de bases complexes. Les 45 comparaisons de covariance diffèrent de leur formule de moins de \(6{,}3\times10^{-15}\).

## 5. Ce qui mérite d'être poursuivi

La première extension est désormais calculée : transport libre d'un état représenté par des équations locales. La seconde porte sur de vrais changements du mouvement des appareils dans une complétion de Maxwell limitée. Cela dépasse une simple déclaration de compatibilité, sans constituer une théorie unifiée.

Les étapes suivantes ont chacune un objectif distinct :

1. Construire des paquets de Maxwell d'énergie finie et une acceptance de détection spécifiée, pour dépasser les impulsions à fronts plans.
2. Introduire des couplages locaux entre modes internes et position, pour suivre une mesure spatiale et comparer les courants.
3. Si des particules guidées sont retenues, préciser leur distribution initiale et vérifier sa conservation ; l'égalité des tables seule ne règle pas cette question.
4. Identifier les degrés de liberté et le bilan énergétique de la relaxation. Pour une ouverture gravitationnelle, il faudrait ensuite un tenseur énergie-impulsion et une dynamique géométrique.

Schrödinger et Maxwell apportent ici deux prolongements différents. L'équation de Schrödinger non relativiste ne garantit pas une vitesse de front bornée. Maxwell ne fournit pas, à lui seul, une théorie de toute matière quantique.

## 6. Reproduction

Depuis la racine de cette édition, avec Python et NumPy :

~~~powershell
python code/verify.py
python code/build.py --check
~~~

[Script des calculs](code/verify.py) · [Rapport numérique](reports/verification.json) · Contrôles éditoriaux historiques · [Manuscrit v8.2](paper.md).

Le script réutilise les fonctions de champs de Maxwell, de Born et de paquets gaussiens déjà présentes dans le dossier end. Les fichiers d'entrée et les simulations historiques ne sont pas modifiés.
