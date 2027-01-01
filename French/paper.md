# Localité et intrication

## Cohérence de paire et invariance des champs établis

Christian Revoire · Version 8.3 · Révision du 31 décembre 2026 · Recherche indépendante, non publiée

### Abstract

Nous proposons de caractériser la localité physique des champs d'un modèle par leur invariance sous changement d'un réglage distant, à réalisation de source fixée. Ce critère porte sur les variables physiques décrites ; il se distingue de la factorisabilité des probabilités de résultats au sens de Bell. Le modèle sépare une préparation de champs corrélés, leur évolution autonome après séparation et un postulat de projection sur les modes conjoints. La lecture ne réinjecte aucun résultat dans la dynamique des champs.

Une source classique dans l'espace 3D, fournit un tableau de covariances d'intensité normalisées \(T_C\). Au verrouillage parfait, \(T_C\) reproduit exactement le singulet dans toutes les bases de polarisation. Le postulat \(P=T_C\) conserve les marginales à 50 % et atteint \(S=2\sqrt{2}\). La mise à jour du pronostic après réception d'un résultat éloigné est un conditionnement bayésien ; la non-factorisabilité appartient à la loi conjointe elle-même.

Nous défendons une lecture de l'intuition de localité discutée par Einstein : le critère pertinent pour les champs physiques est leur indépendance vis-à-vis des opérations distantes. Nous formalisons ce choix et montrons, dans un modèle explicite, qu'il est compatible avec une loi de résultats non factorisable. L'interprétation de la localité et le résultat mathématique sont ainsi énoncés séparément.

La famille de relaxation est caractérisée, ainsi que son isotropisation de Werner et un bruit local produisant le mélange blanc. Une extension à \(N\) branches représente tout état pur donné par une source et un moment collectif explicites ; elle établit une représentation, sans déduire une dynamique générale de préparation de ces états. Une ouverture résume le transport de l'état représenté par des équations locales et sa réalisation dans des champs de Maxwell ; les calculs spatiaux et relativistes sont conservés dans le compagnon. L'ensemble met en évidence la compatibilité entre invariance des champs, absence de signalisation opérationnelle et non-factorisabilité de la lecture, tout en précisant la portée physique de chacune de ces propriétés.

## 1. Introduction : quelle localité décrit-on ?

Depuis Einstein, Podolsky et Rosen [1], puis Bell [2], le débat sur l'intrication porte à la fois sur les prédictions, la réalité attribuée aux sous-systèmes et le sens physique de la localité. La causalité locale de Bell impose qu'une description adéquate du passé commun rende les réponses des deux ailes indépendantes, une fois fixés leurs réglages locaux. Avec une distribution de source indépendante des réglages, elle implique notamment les contraintes CHSH [3,4], violées par certaines prédictions quantiques et par les expériences correspondantes.

Le présent travail défend un autre critère pour la localité des champs décrits : **changer le réglage distant ne doit modifier aucune grandeur locale du champ, réalisation par réalisation**. La question n'est pas de rebaptiser la factorisabilité, mais de préciser ce que l'on attribue à la dynamique physique et ce que l'on attribue à une loi de lecture conjointe. L'absence de signalisation dans les marginales est une troisième propriété, à établir sur cette loi. Les discussions de Wiseman, de Cavalcanti et de Norsen [5-7,20] éclairent les différences entre ces notions dans le débat EPR, sans constituer un consensus sur leur équivalence ; l'annexe G situe notre choix dans ce débat.

Nous examinons une question constructive : des champs classiques préparés ensemble, à deux composantes complexes par branche, peuvent-ils rester invariants sous changement du réglage distant tout en portant une statistique collective identique à celle du singulet ? La réponse est affirmative pour le tableau de covariances construit ici. Pour décrire les résultats binaires, le modèle adopte cette table comme postulat de projection et de sélection dans l'espace des modes conjoints. Une dynamique microscopique de détecteur n'est pas requise pour définir ce postulat.

La structure de la source fixe l'état statistique des champs ; la règle de mesure associe une loi de résultats à cet état ; le conditionnement utilise ensuite les informations reçues. Cette séparation n'assimile pas une dépendance prédictive à deux réglages à une force entre les branches. Elle ne réduit pas non plus la loi conjointe à une simple opération de connaissance. Nous soutenons que, pour juger l'invariance de l'ontologie de champs proposée, la factorisation de la loi de résultats impose une exigence supplémentaire qui n'est pas notre définition de la localité physique.

Les variables de mode peuvent être associées à des champs de l'espace ordinaire. Le calcul principal porte toutefois sur leurs amplitudes et leurs statistiques ; une propagation spatiotemporelle doit être spécifiée séparément. Il faut également distinguer les \(3N\) coordonnées de configuration de \(N\) particules sans spin, les \(2^N\) amplitudes d'un état de \(N\) qubits et les \(2N\) composantes complexes de champs par réalisation dans notre représentation. Ces décomptes n'expriment pas la même ressource.

Les sections 2 à 5 présentent le critère, la préparation, la lecture et les identités avec Born. La section 6 conclut sur les résultats établis ; les sections 7 et 8 discutent leur portée et leurs prolongements. Les annexes donnent les tableaux bruts, les calculs, le bruit, la phase cachée de l'échantillonneur et la reproductibilité. Sauf indication contraire, « état quantique représenté » et « intrication » désignent la structure de la loi de Born reconstruite.

## 2. Invariance des champs établis et critères de localité

### 2.1. Une propriété réalisation par réalisation

Notons λ_ch une réalisation de source. L_A regroupe le champ local d'Alice, ses amplitudes projetées et ses intensités ; L_B désigne les quantités correspondantes chez Bob. Les réglages α et β sont choisis indépendamment de la source. L'invariance demandée est :

$$
L_A(\alpha,\beta;\lambda_{\rm ch})=L_A(\alpha,\beta';\lambda_{\rm ch}),
\tag{1}
$$

$$
L_B(\alpha,\beta;\lambda_{\rm ch})=L_B(\alpha',\beta;\lambda_{\rm ch}).
\tag{2}
$$

La condition sur la préparation s'écrit séparément :

$$
\rho(\lambda_{\rm ch}\mid\alpha,\beta)=\rho(\lambda_{\rm ch}).
\tag{3}
$$

Le mot « établis » signifie que l'on compare la même réalisation préparée. Il n'interdit ni une évolution locale, ni la modification d'une projection lorsque le réglage de cette branche change. Les calculs ci-dessous utilisent des modes conservés, ou transportés dans un repère local connu. Une évolution après séparation peut dépendre des seules données de la branche. Une vitesse maximale de propagation et une loi de transformation entre référentiels sont des conditions supplémentaires, abordées en section 8 ; elles ne découlent pas des seules égalités (1)-(2).

Si ces champs sont pris comme variables physiques, (1)-(2) sont un critère ontologique **restreint à ces variables**. L'énoncé est plus fin qu'une simple égalité de moyennes des champs : il vaut pour chaque réalisation. Il ne suffit cependant pas, à lui seul, à garantir le no-signaling d'une règle de lecture arbitraire, ni la factorisabilité de ses probabilités de résultats au sens de (6). Ces deux propriétés doivent être étudiées séparément.

### 2.2. PI, OI et causalité locale de Bell

Pour les résultats binaires s,t, et une description λ précisée, l'indépendance des paramètres, ou PI, est :

$$
P(s\mid\alpha,\beta,\lambda)=P(s\mid\alpha,\lambda),\qquad
P(t\mid\alpha,\beta,\lambda)=P(t\mid\beta,\lambda).
\tag{4}
$$

L'indépendance des résultats, ou OI, est l'indépendance conditionnelle :

$$
P(s,t\mid\alpha,\beta,\lambda)
=P(s\mid\alpha,\beta,\lambda)P(t\mid\alpha,\beta,\lambda).
\tag{5}
$$

Les deux réunies donnent la factorisation :

$$
P(s,t\mid\alpha,\beta,\lambda)
=P_A(s\mid\alpha,\lambda)P_B(t\mid\beta,\lambda).
\tag{6}
$$

Le no-signaling est, pour sa part, une propriété de la loi après moyenne sur les variables non observées :

$$
\sum_t P(s,t\mid\alpha,\beta)=P_A(s\mid\alpha),\qquad
\sum_s P(s,t\mid\alpha,\beta)=P_B(t\mid\beta).
\tag{7}
$$

L'invariance des champs ne doit donc pas être rebaptisée PI sans spécifier que l'on parle des champs. La PI usuelle de (4) porte sur les probabilités des résultats. L'annexe D donne un exemple central : les champs satisfont (1)-(2), mais l'échantillonneur déterministe du même tableau viole PI à sa phase cachée fixée.

On peut résumer les objets comparés sans les confondre :

| Propriété | Objet contraint | Conditionnement ou comparaison |
|---|---|---|
| Invariance des champs établis | Champs, projections et intensités locaux | Même réalisation de source, même réglage local, réglage distant changé |
| PI/OI et factorisabilité de Bell | Loi des résultats | Description \(\lambda\) explicitement choisie |
| No-signaling opérationnel | Marginales de résultats | Moyenne sur les variables non observées |

Dans ce travail, la première ligne définit la localité physique des champs. Les deux autres servent à comparer les prédictions et les descriptions de résultats. L'annexe G développe le rapprochement avec l'intuition d'indépendance de la situation réelle discutée par Einstein, ainsi que les limites d'une identification historique.

### 2.3. Famille de réglages

Bell autorise une préparation commune, des synchronisations et l'amélioration d'un pronostic après réception d'un résultat éloigné. C'est dans une représentation satisfaisant (6) que les résultats factorisent conditionnellement à \(\lambda\) ; ce n'est pas une propriété de toutes les descriptions conjointes.

Dans notre modèle, l'obstruction à (6) est établie par les corrélateurs calculés pour une même source et plusieurs réglages : \(S_C=2\sqrt{2}V>2\) dans le régime indiqué en section 5.1. L'échantillonneur à phase \(\eta\) de l'annexe D reproduit précisément cette famille.

Les marginales isolées ne déterminent pas la table de la paire. La règle retenue est conjointe et, dans le régime de violation, n'admet pas la représentation (6) avec une même source indépendante des réglages. Le choix de juger la localité physique par (1)-(2) conserve cette conclusion mathématique et situe autrement son interprétation.

## 3. Dynamique locale et préparation de la paire

### 3.1. Structure de source et projections

H et V désignent deux modes orthogonaux. Deux gaussiennes complexes circulaires indépendantes, de puissance moyenne unité, sont préparées :

$$
z_j=\frac{X_j+iY_j}{\sqrt{2}},\qquad X_j,Y_j\sim\mathcal N(0,1),\qquad j\in\{H,V\}.
\tag{8}
$$

Les quatre variables réelles sont indépendantes. Ainsi, la moyenne de z_i z_j* est δ_ij et celle de z_i z_j est nulle. Dans le repère de préparation, on pose :

$$
E_A=(z_H,z_V),\qquad E_B=(e^{i\delta/2}z_V^*,-e^{-i\delta/2}z_H^*).
\tag{9}
$$

La conjugaison, l'échange des composantes et le signe relatif font partie de la préparation. Ils ne sont pas déduits de la seule synchronisation. Une rotation réelle commune, indépendante de z et δ, complète la source originale :

$$
E_A^{\rm lab}=R(\Phi)E_A,\qquad E_B^{\rm lab}=R(\Phi)E_B,
\qquad \Phi\sim\mathcal U[0,\pi).
\tag{10}
$$

Pour un analyseur linéaire, les colonnes de R(θ) sont u_+(θ) = (cos θ, sin θ) et u_−(θ) = (−sin θ, cos θ). Les amplitudes et intensités sont :

$$
F_s=u_s(\alpha)^\dagger E_A^{\rm lab},\quad G_t=u_t(\beta)^\dagger E_B^{\rm lab},
\quad I_{A,s}=|F_s|^2,\quad I_{B,t}=|G_t|^2.
\tag{11}
$$

La source complète est λ_ch = (z_H,z_V,δ,Φ). Chaque projection utilise seulement son réglage local et la source. Les relations (1)-(2) sont donc vérifiées directement, avant toute moyenne. Chaque bras possède la même puissance Q = |z_H|² + |z_V|² et chaque port a une intensité moyenne égale à 1. Ces propriétés persistent pour une rotation commune unitaire complexe, utilisée dans l'annexe C.

### 3.2. Relaxation pendant le contact préparatoire

Le mécanisme phénoménologique choisi pour la phase est :

$$
\dot\delta=-\kappa\sin\delta,\qquad \kappa>0.
\tag{12}
$$

Le couplage agit pendant une durée T lorsque les systèmes sont réunis à la source. Il cesse à leur séparation. Avec une phase initiale uniforme sur [−π,π), l'intégration donne :

$$
c(T)=\langle\cos\delta(T)\rangle=\tanh\!\left(\frac{\kappa T}{2}\right),
\qquad V=\frac{1+c}{2}.
\tag{13}
$$

L'annexe B fournit l'intégrale. Après séparation, la phase préparée est conservée dans le cas idéal. Des perturbations locales peuvent être ajoutées, mais leur loi doit alors être indiquée. La valeur c = 1 correspond à un verrouillage imposé exactement, ou à la limite de durée infinie de (12).

Le paramètre \(c=\langle\cos\delta\rangle\) mesure d'abord la cohérence de phase de la préparation symétrique considérée. Il a aussi un sens quantitatif d'intrication : pour la famille originale et sa variante isotrope, avant bruit supplémentaire, la concurrence de l'état représenté vaut exactement \(c\). On peut donc parler de **degré d'intrication représentée dans ces familles**. L'annexe C.6 donne l'interpolation exacte entre leur état séparable à \(c=0\) et le singulet à \(c=1\).

Une rencontre de deux systèmes ondulatoires, leur superposition et une interaction préparatoire établissant un accord de phase avant séparation fournissent une image physique possible. La simple addition de deux ondes ne fixe toutefois pas à elle seule la relation de conjugaison, d'échange et de signe de (9) ; cette structure reste une propriété précise de la préparation. Le présent modèle ne dérive toutefois ni la relation de conjugaison (9), ni le coefficient κ, ni une trajectoire de particule à partir d'une équation microscopique. La dynamique (12) est une hypothèse explicite et testable comme loi de préparation. 

Les analogies onde-particule et les mécanismes de synchronisation constituent des pistes pour donner une réalisation à cette préparation. Le travail de López et collaborateurs [25] explore des violations de type Bell dans un modèle de marcheurs hydrodynamiques. Nous le citons comme piste de réalisation possible : l'identité de son protocole avec les hypothèses (1)-(3) et (9) n'est pas établie ici.

### 3.3. Fluctuations et covariances

On définit le tableau centré :

$$
C_{st}=\langle I_{A,s}I_{B,t}\rangle
-\langle I_{A,s}\rangle\langle I_{B,t}\rangle.
\tag{14}
$$

À δ et Φ fixés, les amplitudes sont gaussiennes centrées. L'identité de moments d'ordre quatre, apparentée aux relations de cohérence optique [8], donne :

$$
\operatorname{Cov}_{z}(|F_s|^2,|G_t|^2)
=|\langle F_sG_t^*\rangle_z|^2+|\langle F_sG_t\rangle_z|^2.
\tag{15}
$$

Le premier terme est nul. Les moyennes conditionnelles des intensités sont constantes, égales à 1 ; aucun terme de covariance de ces moyennes ne s'ajoute lors du mélange des préparations. Les calculs de l'annexe B donnent, pour les analyseurs linéaires :

$$
C_{st}=\frac{1}{2}\left[1-stV\cos2(\alpha-\beta)\right],\qquad
\sum_{s,t}C_{st}=2.
\tag{16}
$$

Ces covariances sont non négatives dans la famille considérée. Leur normalisation définit :

$$
T_C(s,t\mid\alpha,\beta;c)=\frac{C_{st}}{2}
=\frac{1}{4}\left[1-stV\cos2(\alpha-\beta)\right].
\tag{17}
$$

Une covariance générale peut être négative : sa lecture comme table de probabilités n'est donc pas une recette universelle. Ici, sa positivité et sa normalisation sont démontrées. À c = 0, la visibilité vaut encore 1/2. Les champs gardent une puissance commune et une relation de composantes ; ce régime ne représente pas deux sources indépendantes. La présence occasionnelle de couples ++ ou −− dans des systèmes indépendants serait une autre question : une coïncidence isolée n'est pas une covariance non nulle. L'annexe A quantifie une autre distinction : celle du tableau brut des produits d'intensités et du tableau centré des covariances.

![Relaxation de phase et effet de l'isotropisation.](figures/relaxation.png)

*Figure 1. La même cohérence c règle deux familles distinctes. La préparation originale a une visibilité linéaire V = (1+c)/2. Après isotropisation commune, le poids de Werner vaut w = (1+2c)/3. À droite, leurs valeurs CHSH maximales franchissent 2 à des durées différentes. Les courbes sont théoriques ; κ n'est pas calibré expérimentalement.*

## 4. Règle de mesure conjointe, autonomie et information

### 4.1. État de champs et postulat de lecture

La préparation définit des amplitudes et des intensités par réalisation, puis un état statistique par leur distribution conjointe. Le tableau \(T_C\) est une fonction de cet état et des bases d'analyse. Pour passer de cette statistique de champs à une loi de résultats, nous adoptons le postulat :

$$
P_{\rm det}(s,t\mid\alpha,\beta;c)=T_C(s,t\mid\alpha,\beta;c).
\tag{18}
$$

Il définit une **projection sur les modes conjoints suivie de la sélection probabiliste d'une issue**. Il ne prescrit aucune modification dynamique de \(L_A\) ou \(L_B\) au moment de la lecture. L'état et la mesure sont donc deux éléments distincts du modèle : la source porte ses corrélations, et la règle traduit ces corrélations en probabilités. « Sélection » désigne le choix d'un couple selon cette loi, sans rejet d'essais dépendant des réglages ou des résultats. L'annexe D en fournit un échantillonneur explicite. Un essai idéal produit un couple de signes ; aux réglages fixés, les fréquences des quatre couples estiment (18), et la corrélation est la moyenne des produits des signes enregistrés. Pour des essais indépendants, les comptes suivent la loi multinomiale de paramètres \(n,P\) : l'accord porte aussi sur leurs fluctuations à taille finie. L'estimation des covariances d'intensité est une autre statistique, avec ses propres fluctuations.

Le postulat suffit à définir la loi d'une lecture et ses marginales. Une description d'interactions successives avec un appareil demanderait en outre des hypothèses sur les transformations d'état associées ; elles ne sont pas nécessaires au scénario de lecture unique étudié ici.

### 4.2. Modèle de processus, modèle d'observation

La représentation d'état en théorie des systèmes, illustrée par Kalman [21], distingue équation d'évolution, équation de sortie et estimation de l'état à partir des données. Dans un modèle sans rétroaction de l'observation, une information reçue corrige l'estimation sans entrer pour autant comme force dans l'équation du système. Si un contrôle ou une interaction de mesure agit sur celui-ci, il faut au contraire le représenter dans cette équation.

Nous utilisons cette séparation comme principe de construction. Après la préparation, les champs évoluent selon leurs seules équations locales. La règle (18) leur associe une loi de résultats sans leur réinjecter l'issue choisie ni le réglage distant. L'autonomie ainsi posée se vérifie directement sur les dépendances des équations : le modèle d'observation ne modifie pas le modèle de processus. Ce choix suffit à conserver l'invariance des champs lors de cette lecture idéale.

La construction suit le sens de dépendance

$$
\lambda_{\rm ch}\longrightarrow(E_A,E_B)
\xrightarrow{\text{projections locales}}(I_A,I_B)
\xrightarrow{\text{moments}}T_C
\xrightarrow{\text{postulat}}P.
$$

Aucune probabilité ni issue de lecture n'entre dans les équations de source ou d'évolution des champs. Le calcul de \(T_C\) précède logiquement l'identification \(P=T_C\). L'invariance résulte de ces dépendances explicites et de l'absence de rétroaction ; elle ne demande pas une description microscopique supplémentaire de l'appareil.

L'analogie avec Kalman explicite cette autonomie ; elle ne dérive ni le postulat (18) ni ses corrélations. Il reste trois niveaux : **dynamique des champs, loi conjointe des résultats, conditionnement du pronostic**. La violation CHSH appartient au deuxième. La mise à jour bayésienne appartient au troisième. Une règle de mesure conjointe peut donc violer CHSH tout en laissant les champs invariants ; recevoir une donnée éloignée modifie ensuite l'information disponible sur cette loi.

### 4.3. Marginales et trace partielle

La construction correspond à un opérateur de densité ρ obtenu en mélangeant les états de préparation conditionnels. La projection porte sur l'espace conjoint ; pour le scénario de Bell, les projecteurs utilisés sont des produits de projecteurs locaux Π. La globalité statistique vient de l'état et de la règle conjointe, sans exiger une mesure physique collective entremêlant les deux appareils. La table s'écrit :

$$
P(s,t\mid\alpha,\beta)=\operatorname{Tr}\!\left[\rho\,
\Pi_s^\alpha\otimes\Pi_t^\beta\right].
\tag{19}
$$

Comme les projecteurs de Bob se somment en l'identité, et que l'état réduit de chaque branche de cette paire vaut I_2/2 :

$$
\sum_tP(s,t\mid\alpha,\beta)
=\operatorname{Tr}\!\left[\rho_A\Pi_s^\alpha\right]=\frac{1}{2},
\qquad \rho_A=\operatorname{Tr}_B\rho=\frac{I_2}{2}.
\tag{20}
$$

La même démonstration vaut chez Bob. Elle couvre toutes les bases complexes, la préparation originale, sa variante isotrope et le bruit étudié plus loin. Elle prouve qu'aucun message ne peut être encodé dans le choix d'un réglage distant puis lu dans les statistiques locales. Aucune transmission entre détecteurs n'est introduite par les équations du modèle. Il faut distinguer ces deux énoncés : l'absence de signalisation opérationnelle est démontrée par les marginales ; l'absence de rétroaction sur les champs relève du postulat de lecture et de (1)-(2). Le seul no-signaling ne démontrerait pas l'absence de toute influence cachée dans n'importe quelle théorie, ni la factorisation de Bell.

### 4.4. Mise à jour bayésienne et influence physique

Sans connaître le résultat éloigné, le pronostic d'Alice est 1/2. Apprendre seulement β laisse ce pronostic inchangé. Si l'on reçoit le couple d'informations (t,β), la probabilité conditionnelle devient, pour les analyseurs linéaires :

$$
P(s\mid\alpha,\beta,t)
=\frac{P(s,t\mid\alpha,\beta)}{P(t\mid\beta)}
=\frac{1}{2}\left[1-stV\cos2(\alpha-\beta)\right].
\tag{21}
$$

Une actualisation non triviale manifeste directement la non-factorisabilité de la table au niveau de description considéré. Pour un contexte \(x=(\alpha,\beta)\) fixé et un résultat \(t\) de probabilité non nulle,

$$
P(s\mid t,x)-P(s\mid x)
=\frac{P(s,t\mid x)-P(s\mid x)P(t\mid x)}{P(t\mid x)}.
$$

Le membre de gauche est non nul exactement lorsque le numérateur l'est. Ainsi, l'information sur le résultat distant affine le pronostic précisément parce que la table ne se réduit pas au produit de ses marginales. 

La même identité vaut après conditionnement supplémentaire sur une variable \(\lambda\). À ce niveau, une dépendance résiduelle au résultat distant viole OI, et donc la factorisation de Bell. En revanche, une dépendance observée après moyenne sur \(\lambda\) ne démontre pas à elle seule cette dépendance conditionnelle. 

Dans la description statistique de préparation, les marginales uniformes donnent PI et les conditionnelles non triviales manifestent l'échec d'OI. 
Dans l'extension déterministe en \(\eta\), les deux signes sont fixés par \(\eta,\alpha,\beta\), donc OI vaut. Il vaut par déterminisme, car les Output peuvent se construire ou se décomposé en Paramètres + variables caché commune. Tandis que PI échoue car la regles de tirage conjointes reste identique, la même table est représentée et ca dépendance aux information lointaine ne disparait pas (la synchronisation des deux résultats entre eux), La dépendance ce déplace juste vers le niveau de description suivant, dans les parametres qui conditionne ces résultats.
La dépendance conjointe apparaît cette fois dans les fonctions de réponse : \(d(\alpha,\beta)\) dépend des deux réglages, et peut changer le signe attribué lorsque seul le réglage distant change, un exemple à \(\eta\) fixé ou PI échoue est donné en annexe D. Cette correspondance est démontrée pour l'échantillonneur choisi. La violation CHSH établit l'obstruction à la factorisation pour la famille de réglages, indépendamment de ce choix de représentation.

Cette probabilité n'est généralement ni 0 ni 1. Au singulet et pour des orientations identiques, elle donne l'anticorrélation certaine ; à un écart de 45°, elle reste 1/2. L'information supplémentaire permet donc un pronostic plus précis lorsque le contexte est corrélé, pas la connaissance universelle d'un résultat individuel.

Le changement entre (20) et (21) est une opération de conditionnement. Il ne constitue pas, en lui-même, la preuve d'une intervention de Bob sur le champ d'Alice. Dans le modèle, l'absence de modification du champ est vérifiée séparément par (1). La table conjointe et sa valeur CHSH sont définies avant cette réception : le conditionnement ne crée ni la corrélation ni sa violation de l'inégalité.

Les marginales seules effacent l'information portée par les corrélations. Il faut comparer des données des deux branches pour retrouver cette information. La relation n'est donc pas détectable dans la seule fréquence locale des signes de cette famille, mais elle est accessible aux statistiques conjointes. La table complète se calcule à partir du modèle et des deux réglages ; un seul résultat lointain sert à conditionner un pronostic, pas à estimer empiriquement toute la table. Le programme v50 illustre ce changement d'information accessible. Retirer le résultat ou parametre distant conduit à la marginale par sommation. Pour cela, dans l'audit numérique correspondant, on remplace simplement l'information par une hypothese de distribution uniforme qui représentant notre ignorance.

Cette distinction entre état de connaissance et changement physique rencontre des préoccupations présentes dans le QBism de Fuchs, Mermin et Schack [9] et dans la mécanique quantique relationnelle de Rovelli [10]. Ces approches sont différentes : le QBism insiste sur les probabilités personnelles d'un agent ; l'approche relationnelle situe les états et les faits relativement à des systèmes physiques. La règle de Bayes utilisée ici est ordinaire, ne dépend pas de l'adhésion à l'une de ces interprétations et ne suffit pas à identifier notre modèle à celles-ci.

Une analogie météorologique rend ce dernier point intuitif. Un observateur cherche à prévoir le temps local. Il reçoit d'un ami la pression atmosphérique d'une ville voisine, puis révise sa prévision. L'information éloignée entre dans le calcul ; elle n'agit pas sur le ciel au moment où le message est reçu. Cette analogie permet de marquer la distinction entre inférence et intervention. Elle ne reproduit pas à elle seule une famille de corrélations violant CHSH, et Bell n'affirme pas qu'un calcul de prévision agit sur le phénomène. Ici, l'absence de rétroaction repose sur les équations des champs, tandis que la structure de corrélation se calcule dans la loi (18).

## 5. Validation idéale et extension à N branches

### 5.1. Singulet et borne de Tsirelson

L'état de référence est :

$$
|\Psi^-\rangle=\frac{|HV\rangle-|VH\rangle}{\sqrt{2}}.
\tag{22}
$$

À δ = 0, dans toute paire de bases orthonormées réelles ou complexes, l'amplitude quantique A_st satisfait :

$$
\langle F_sG_t\rangle_z=-\sqrt{2}\,\mathcal A_{st},\qquad
C_{st}=2|\mathcal A_{st}|^2,\qquad T_C=P_{\Psi^-}.
\tag{23}
$$

Le singulet est invariant sous rotation commune SU(2). Sa reproduction n'est donc pas limitée aux analyseurs linéaires. Pour ces derniers, avec Δ = α − β, le tableau explicite est :

| T_C = P du singulet | Bob + | Bob − |
|---|---|---|
| Alice + | sin²Δ / 2 | cos²Δ / 2 |
| Alice − | cos²Δ / 2 | sin²Δ / 2 |

Le corrélateur et la combinaison CHSH sont :

$$
E_C(\alpha,\beta)=\sum_{s,t}st\,T_C(s,t\mid\alpha,\beta)
=-V\cos2(\alpha-\beta),
\tag{24}
$$

$$
S_C=|E_{00}+E_{01}+E_{10}-E_{11}|=2\sqrt{2}\,V.
\tag{25}
$$

Les angles d'Alice 0° et 45°, et ceux de Bob 22,5° et −22,5°, atteignent ce maximum. À c = 1, il vaut 2√2, la borne de Tsirelson pour CHSH [11]. Dans la famille originale, la violation commence à c > √2 − 1. Il s'agit du CHSH de la table reconstruite ; sous (18), il devient celui de la loi postulée de résultats. Un test de détection réel n'est pas fourni par ce calcul.

### 5.2. Construction explicite pour N systèmes à deux modes

Une extension tensorielle est possible, mais la covariance de deux intensités ne devient pas automatiquement une statistique multipartite. Nous donnons une construction valable pour tout N ≥ 2 et tout état pur normalisé de N qubits :

$$
|\psi\rangle=\sum_{i_1,\ldots,i_N=0}^{1}
\psi_{i_1\cdots i_N}|i_1\cdots i_N\rangle,\qquad
\sum_{i_1,\ldots,i_N}|\psi_{i_1\cdots i_N}|^2=1.
\tag{26}
$$

Préparons N−1 vecteurs gaussiens complexes indépendants z^(j), chacun à deux composantes de covariance identité. Les N champs sont définis à la source par :

$$
E_j=z^{(j)}\ (j<N),\qquad
E_{N,k}=-\sqrt{2}\sum_{i_1,\ldots,i_{N-1}}
\psi_{i_1\cdots i_{N-1}k}\prod_{j=1}^{N-1}z_{i_j}^{(j)*}.
\tag{27}
$$

Chaque branche est ensuite projetée dans sa base locale, F_j,s = u_j,s† E_j. Tous les coefficients de ψ sont fixés avant le choix des bases. Chaque champ satisfait donc l'analogue de (1)-(3). La dernière branche est distinguée pour construire la source, mais la table cible ne dépend pas de cette convention de construction.

Définissons le moment collectif d'amplitudes :

$$
M_{s_1\cdots s_N}=\left\langle\prod_{j=1}^{N}F_{j,s_j}\right\rangle_z
=-\sqrt{2}\,\langle u_{1,s_1}\otimes\cdots\otimes u_{N,s_N}|\psi\rangle.
\tag{28}
$$

L'identité vient de l'indépendance des z^(j) et de la contraction moyenne de z_i z_k* en δ_ik, une fois par branche. L'annexe F la développe. La nouvelle table de lecture est :

$$
T_N(s_1,\ldots,s_N)=\frac{|M_{s_1\cdots s_N}|^2}{2}
=|\langle u_{1,s_1}\otimes\cdots\otimes u_{N,s_N}|\psi\rangle|^2.
\tag{29}
$$

La somme vaut 1 par complétude des bases. Pour N = 2 et ψ égal à l'état de phase de la paire, (27) redonne exactement (9). Pour cette paire gaussienne, (15) relie le carré du moment à la covariance d'intensité. Pour N > 2, le dernier champ est généralement polynomial et non gaussien ; **T_N est une nouvelle statistique collective**, et non la covariance initiale renommée. Sa mesure suppose l'accès aux phases et à un moment d'ordre N, avec des références de phase compatibles.

Pour un mélange de préparations p_r, ψ_r, il faut conserver le conditionnement sur r et poser :

$$
\rho=\sum_r p_r|\psi_r\rangle\langle\psi_r|,\qquad
T_N=\sum_r p_r\frac{|M^{(r)}|^2}{2}.
\tag{30}
$$

Le carré de la moyenne des M^(r) donnerait en général une autre loi, parfois même non normalisée. L'étiquette de préparation, ou l'accès aux statistiques conditionnelles équivalentes, est une ressource supplémentaire de cette représentation. Les champs ne sont pas nécessairement de même puissance réalisation par réalisation ; seule leur puissance moyenne vaut 2 dans la construction générale.

Cette construction représente tout état \(\psi\) donné par une source de champs et une même forme de règle de lecture. Construire une variable cachée portant la préparation est précisément son rôle. Pour \(N=2\), elle contient la paire (9) ; pour \(N>2\), les coefficients généraux de (26) entrent explicitement dans (27). La relaxation (12), qui ne fait évoluer qu'une phase de la paire, n'établit pas à elle seule une dynamique produisant tous ces tenseurs. Le résultat démontré est l'identité (28)-(29), indépendamment du chemin de découverte de la construction.

### 5.3. Marginalisation multipartite et exemple GHZ

Le no-signaling suit de la même complétude qu'en (20) :

$$
\sum_{s_k,\ k\ne j}T_N(s_1,\ldots,s_N)
=\operatorname{Tr}(\rho_j\Pi_{s_j}^{x_j}).
\tag{31}
$$

Cette marginale ne dépend pas des bases distantes. Elle vaut 1/2 pour toute base locale seulement si ρ_j = I_2/2. Cette condition vaut pour le singulet et pour chaque branche de l'état GHZ :

$$
|\mathrm{GHZ}_N\rangle=\frac{|0\rangle^{\otimes N}+|1\rangle^{\otimes N}}{\sqrt{2}}.
\tag{32}
$$

Elle ne vaut pas pour tous les états à N branches. Dans l'état W à trois branches, la mesure dans la base 0/1 donne les probabilités locales 2/3 et 1/3, tout en restant sans signalisation. L'uniformité locale et le no-signaling ne doivent donc pas être confondus.

Pour GHZ à trois branches, les moments reconstruisent les corrélateurs XXX = 1 et XYY = YXY = YYX = −1, d'où :

$$
\mathcal M=\langle XXX\rangle-\langle XYY\rangle
-\langle YXY\rangle-\langle YYX\rangle=4.
\tag{33}
$$

La borne des réponses locales de ce test de Mermin est 2 [12]. Ce résultat valide la lecture multipartite sur une cible différente du singulet. La valeur 2√2 est une borne de CHSH bipartite, pas une borne universelle des expressions de Bell à N parties.

## 6. Conclusion

Le résultat central est l'existence explicite d'un modèle de champs dont chaque branche reste invariante sous changement du réglage distant, alors que sa loi de lecture reproduit exactement le singulet et atteint \(S=2\sqrt2\). **L'invariance des champs établis et la non-factorisabilité de la loi conjointe sont mathématiquement compatibles.** La violation CHSH n'exige, dans cette construction, aucune modification à distance des champs décrits.

La proposition interprétative est de juger la localité physique de ces champs par leur invariance. Dans cette acception explicite, **le modèle est local : aucun réglage distant ni aucune issue de lecture n'agit sur les champs de l'autre branche.** La source porte la cohérence de paire, la règle conjointe lui associe les probabilités des résultats et Bayes exprime l'information supplémentaire apportée par une donnée éloignée. Cette lecture ne postule aucun effondrement dynamique des champs.

La construction fournit une famille d'intrication partielle dont la concurrence vaut \(c\), une réalisation isotrope des états de Werner, un bruit local de mélange blanc et une représentation exacte des états de \(N\) systèmes à deux modes. La caractérisation des fluctuations de puissance identifie aussi des sources non gaussiennes reproduisant le singulet.

Ces résultats relient une préparation ondulatoire explicite, ses covariances et une loi de mesure complète pour les scénarios étudiés. Ils soutiennent une lecture de l'intrication où l'autonomie des champs et l'irréductibilité statistique de la paire sont décrites ensemble. La discussion précise cette portée ; l'ouverture situe les prolongements dynamiques sans les faire intervenir dans la démonstration principale.

<!-- page -->

## 7. Discussion : portée physique et contribution

### 7.1. Une loi conjointe irréductible sous les hypothèses de Bell

Le terme « non-localité de mesure » désigne ici la non-factorisabilité de la loi, sans ajouter une transmission à la dynamique des champs. Le postulat de lecture est complet pour assigner les probabilités étudiées. Sa simulation à l'aide des deux réglages ne signifie pas que les appareils physiques doivent se les transmettre.

Dans le régime de violation CHSH, le théorème de Bell exclut une réduction de cette famille à deux réponses utilisant chacune seulement son réglage et une variable commune de source distribuée indépendamment des réglages, avec le même comptage des essais [2-4]. C'est en ce sens précis que la lecture est irréductiblement conjointe. Le théorème n'interdit pas toute description dynamique imaginable de la mesure : il interdit celles qui conservent simultanément ces conditions. Le présent modèle retient directement la loi conjointe et l'invariance de ses champs.

L'invariance seule n'impose pas la borne de Tsirelson à toutes les règles imaginables. Ici, cette borne provient de la structure de Born reconstruite. La définition de la localité des champs et la forme de la loi de lecture sont deux éléments explicites de la proposition.

### 7.2. Où se situe l'information de l'état ?

Le nombre \(2N\) compte les composantes complexes des champs dans une réalisation. Il ne compte ni les paramètres de leur distribution conjointe, ni les ressources nécessaires à sa préparation. Dans (27), la source porte le tenseur \(\psi\), généralement décrit par \(2^N\) coefficients complexes avant les contraintes de normalisation et de phase globale. La règle de lecture exploite cette structure ; elle n'est pas le seul lieu où elle réside.

La distinction entre structure et observation est ainsi conservée : un nombre linéaire de composantes par réalisation peut porter, par sa loi jointe, une famille beaucoup plus riche de corrélations. Cela ne démontre ni une préparation générale de coût linéaire, ni un algorithme classique efficace de simulation quantique. Les questions relatives à BPP et BQP nécessiteraient une spécification des opérations, de leur précision et de leur coût. Le présent calcul ne les tranche pas et ne déduit pas le fonctionnement général d'un processeur quantique de la seule synchronisation de la paire.

### 7.3. Optique stochastique et portée de l'étude du bruit

Le recours à des amplitudes complexes gaussiennes, aux projections de modes et aux relations entre cohérence de champ et cohérence d'intensité établit une parenté mathématique directe avec l'optique statistique [8,13-15]. La reproduction du singulet dans toutes les bases et les lois exactes sous perturbations définies sont des résultats substantiels de cette construction. Leur intérêt ne dépend pas du fait qu'ils aient été recherchés ou découverts lors de son exploration.

Il faut préciser ce que chaque perturbation établit. La relaxation originale donne le tenseur anisotrope \(\operatorname{diag}(-V,-c,-V)\). Une isotropisation commune de la source donne Werner, avec \(w=(1+2c)/3\). Un bruit local isotrope de Pauli produit le mélange blanc sur toute la plage. L'annexe C établit ces trois résultats à partir des champs ; elle ne les confond pas avec l'effet de n'importe quel bruit de phase.

Des amplitudes gaussiennes de deux modes ne définissent pas, à elles seules, un bruit blanc spatiotemporel, le spectre du vide de l'électrodynamique stochastique ou une représentation de Wigner de l'ensemble des états et observables. Il faudrait identifier le champ physique, son spectre, sa normalisation et sa relation aux observables concernées. L'extension (27) produit d'ailleurs généralement un dernier champ non gaussien. La parenté avec l'optique stochastique est donc précise au niveau des outils et des identités utilisées ; une identification physique plus complète reste une piste.

### 7.4. Antécédents et contribution candidate

La reconstruction de corrélations quantiques à partir de champs classiques possède des antécédents importants. Lee et Thomas [13] réalisent une simulation optique de corrélations de type Bell par traitement de champs classiques. Khrennikov [14] établit des représentations de corrélations quantiques par des covariances de formes quadratiques de champs aléatoires ; sa proposition 2 et son équation (36) constituent un voisinage mathématique direct du présent calcul gaussien. La possibilité générale d'un tel lien n'est donc pas revendiquée comme nouvelle. 

L'apport candidat de cette construction réside dans sa combinaison explicite : source à conjugaison et échange de deux composantes ; paramètre de phase relié à une relaxation intégrable ; caractérisation complète de la famille anisotrope ; comparaison avec son isotropisation de Werner et son bruit local ; distinction calculée entre produits bruts et covariances ; analyse au même endroit des champs, de la lecture conjointe et du niveau caché de l'échantillonneur. La construction polynomiale multipartite précise en outre ce qu'il faut changer pour dépasser la paire. La caractérisation des moments radiaux de l'annexe H identifie une condition suffisante de reproduction du singulet au-delà des sources gaussiennes. Cette combinaison est un résultat à comparer techniquement aux antécédents, pas une priorité historique établie.

Les discussions de Shapiro sur la simulation de Bell avec de la lumière thermique [15] rendent particulièrement importante l'identification des observables réellement traitées. Un contraste amplifié par soustraction d'un fond n'est pas automatiquement celui d'une table de coïncidences directement enregistrées. L'annexe A rend cette distinction quantitative plutôt que verbale.

### 7.5. Intensités, fluctuations et postulat d'observation

Les intensités locales varient d'une réalisation à l'autre. Leurs covariances décrivent comment ces fluctuations se répondent entre les branches ; elles ne sont pas des causes supplémentaires qui modifieraient les intensités. Dans la source gaussienne, toute la distribution d'un bras reste la même lorsque \(c\) varie : les deux intensités de port sont exponentielles indépendantes, de moyenne 1. La préparation change leur relation avec l'autre bras.

L'hypothèse physique de lecture est précisément que les fréquences des couples de sorties suivent \(P=T_C\). Elle complète le modèle d'observation déjà défini en section 4, sans rétroaction sur le modèle de structure. Une dynamique microscopique du détecteur n'est pas une condition manquante de ce postulat. Les calculs distinguent simplement les grandeurs qu'il relie : intensités, covariances et résultats binaires. L'annexe A détaille cette distinction, notamment le fait que \(c=0\) désigne un état représenté séparable mais encore corrélé.

Le protocole idéal est fixé : préparation indépendante des réglages, deux analyseurs locaux, une issue par branche et tous les couples comptés. Un protocole expérimental incluant des pertes ou d'autres issues peut recevoir une règle d'observation étendue ; les tests tels que [26] précisent ces catégories. Cette extension éventuelle ne change pas la définition du scénario idéal étudié.

### 7.6. Distinguer les préparations par une mesure supplémentaire

Deux préparations peuvent donner la même courbe dans le plan des analyseurs linéaires tout en prédisant des corrélations circulaires différentes. À \(c=1/2\), la famille originale a pour tenseur \((-3/4,-1/2,-3/4)\). Un état de Werner ajusté à sa visibilité linéaire a le tenseur \((-3/4,-3/4,-3/4)\). Les cases de même signe dans la base circulaire commune valent respectivement \(1/8\) et \(1/16\).

La discrimination consiste à mesurer cette base supplémentaire : une seule courbe linéaire ne permet pas de choisir entre les deux préparations, alors que leurs prédictions circulaires diffèrent. On distingue ainsi une perte de cohérence anisotrope d'une préparation isotrope. L'annexe C.7 donne une reconstruction séparée du paramètre de cohérence et d'un bruit blanc ajouté. Calibrer la perturbation indépendamment des corrélations à expliquer rend le test plus contraignant.

Ces prédictions sont celles de Born pour les états respectifs ; il en va de même des tables de Werner et de GHZ représentées ici. Elles identifient des préparations et des lois de bruit, sans annoncer un écart observé à la mécanique quantique. L'annexe H fournit une autre dépendance testable, celle des covariances normalisées aux fluctuations de puissance.

## 8. Ouverture : propagation et mécaniques à guidage local

L'information de synchronisation reste portée par la distribution conjointe des champs. Après préparation, préserver cette relation ne demande pas d'échange permanent entre les branches. Des amplitudes locales peuvent ainsi être transportées par des champs tridimensionnels à propagation causale. Si le transport multiplie les deux ports d'une branche par un même facteur déterministe non nul, son gain se simplifie dans les covariances normalisées ; des transformations des modes se traitent en transformant aussi les bases d'analyse.

Un premier prolongement vérifié prend deux champs aléatoires satisfaisant des équations locales linéaires de Schrödinger. Leur moment \(\Psi=-\langle\chi_A\chi_B\rangle/\sqrt2\) suit exactement l'équation bipartite de Hamiltonien \(H_A\otimes I+I\otimes H_B\), sans interaction entre branches après séparation. Les modes peuvent avoir des impulsions différentes. Une seconde complétion transporte les amplitudes par des champs de Maxwell et formule la relaxation dans le temps propre de la source. Elle fournit une propagation causale explicite.

L'invariance sous réglage distant et la vitesse de propagation concernent deux dépendances différentes : la première porte sur les entrées de la branche, la seconde sur son évolution dans l'espace et le temps. Les constructions montrent leur compatibilité. Remplacer arbitrairement la dispersion de Schrödinger par une propagation à vitesse bornée ne conserve pas, par cette seule opération, toute sa dynamique spatiale.

Les calculs relativistes transforment ensemble champs, appareils et bases de lecture [22]. Ils examinent aussi le mouvement physique d'appareils idéaux : certains gains se compensent dans la table, tandis que des modes non résolus peuvent produire un mélange. Leur formulation se généralise en précisant les modes et l'observable ; une même correction numérique ne s'applique pas à toutes les configurations.

Une mécanique à particules guidées par les champs locaux est également un programme naturel. Toute loi de guidage construite à partir d'un champ local invariant et de ses dérivées hérite de cette invariance là où elle est définie. On peut donc rechercher une mécanique de type bohmien locale **au sens de ce critère**, avec une lecture conjointe. Les travaux sur les champs conditionnels et les complétions relativistes [23,24] fournissent des comparaisons. L'ambition d'étendre ce cadre à des interactions quantiques plus générales est une hypothèse de recherche ; le transport séparé établi ici en constitue une première étape.

Les équations détaillées, les tests et les questions de trajectoires sont regroupés dans la [note d'ouverture du compagnon](NOTES.md). Leur approfondissement constitue un programme distinct. Le présent article se conclut sur la préparation de paire, l'invariance des champs et la loi d'intrication démontrée.

<!-- annexes -->

## Annexe A. Tableau brut, tableau centré et visibilité

### A.1. Calcul des deux normalisations

Le tableau brut des produits d'intensités est G_st. Les moyennes de chaque port valant 1, il vérifie :

$$
G_{st}=\langle I_{A,s}I_{B,t}\rangle=1+C_{st},\qquad
\sum_{s,t}G_{st}=6.
\tag{34}
$$

Cette somme est aussi la moyenne de Q² : Q a une moyenne 2 et une variance 2. La normalisation brute donne donc :

$$
T_{\rm brut}(s,t)=\frac{G_{st}}{6}
=\frac{1}{4}\left[1-st\frac{V}{3}\cos2(\alpha-\beta)\right].
\tag{35}
$$

Sa visibilité est V/3, son CHSH maximal vaut 2√2 V/3. Pour le singulet, ce maximum vaut environ 0,943, tandis que celui de T_C vaut environ 2,828. Ce sont les valeurs de deux observables statistiques différentes. Leur différence provient du centrage et de la normalisation, pas d'un conditionnement bayésien sur un résultat distant.

| Objet, à c = 1 et α = β | ++ | +− | −+ | −− |
|---|---|---|---|---|
| Produits moyens G | 1 | 2 | 2 | 1 |
| Covariances C | 0 | 1 | 1 | 0 |
| Table brute G / 6 | 1/6 | 1/3 | 1/3 | 1/6 |
| Table centrée C / 2 | 0 | 1/2 | 1/2 | 0 |

Pour U, la table uniforme à quatre cases, la relation exacte est :

$$
T_{\rm brut}=\frac{1}{3}T_C+\frac{2}{3}U,\qquad
T_C=3T_{\rm brut}-2U,\qquad U_{st}=\frac{1}{4}.
\tag{36}
$$

Le passage inverse soustrait un fond. Ce n'est pas une transformation stochastique à coefficients tous positifs de résultats binaires. On ne peut donc invoquer la violation de T_C comme celle des comptes bruts sans préciser le protocole de mesure. T_brut est lui-même une table d'intensités normalisées ; son identification à des probabilités de clics dépendrait encore d'un modèle de photodétection.

### A.2. Pourquoi le fond est important

Le fond unité dans chaque case provient du produit des moyennes locales. Il demeure lorsque la covariance d'une case s'annule. Pour α = β au singulet, les intensités des ports opposés sont égales réalisation par réalisation, mais les intensités des ports de même signe peuvent toutes deux être positives. La table centrée isole les fluctuations communes ; elle n'affirme pas que les produits bruts des ports de même signe soient identiquement nuls.

À c = 0 et α = β, T_C vaut 1/8 dans les cases de même signe et 3/8 dans celles de signes opposés. La source conserve donc des relations sans verrouillage de phase. Pour deux sources réellement indépendantes, toutes les covariances croisées s'annuleraient et la normalisation C / somme(C) serait indéfinie. L'état représenté uniforme peut être obtenu par une autre préparation, notamment le bruit de l'annexe C, sans rendre les champs eux-mêmes indépendants.

### A.3. Ce que mesure une covariance de fluctuations

Pour une amplitude complexe \(F\), avec \(\mu=\langle F\rangle\),

$$
\langle|F|^2\rangle
=|\mu|^2+\operatorname{Var}_{\mathbb C}(F).
$$

Dans notre source centrée, l'intensité moyenne égale donc la variance complexe de l'amplitude. Cette variance locale diffère de la covariance de deux intensités, qui est un moment d'ordre quatre des amplitudes :

$$
C_{st}=\left\langle
(I_{A,s}-\langle I_{A,s}\rangle)
(I_{B,t}-\langle I_{B,t}\rangle)\right\rangle.
$$

La moyenne conserve les contributions corrélées des fluctuations. Elle n'agit pas sur les réalisations et ne crée pas leur synchronisation. Deux listes peuvent avoir les mêmes distributions individuelles et des appariements différents ; leurs covariances changent alors sans changement de ces distributions.

À \(c=0\) et \(\alpha=\beta\), les covariances valent \((1/4,3/4,3/4,1/4)\) et la table normalisée \((1/8,3/8,3/8,1/8)\), dans l'ordre \(++,+-,-+,--\). La puissance commune continue de donner \(\sum C_{st}=\operatorname{Var}(Q)=2\). La perte de verrouillage n'est donc pas l'indépendance des champs. Si toutes les covariances croisées s'annulaient dans une autre préparation, ce quotient ne définirait plus de loi.

### A.4. Deux références classiques distinctes

La demi-amplitude initiale s'obtient avec des polarisations linéaires opposées d'orientation commune uniforme et des réponses de Malus indépendantes à source fixée :

$$
E_{\rm M}(\alpha,\beta)
=-\frac1\pi\int_0^\pi
\cos2(\alpha-\phi)\cos2(\beta-\phi)\,d\phi
=-\frac12\cos2(\alpha-\beta).
$$

Cette table est égale à \(T_C\) pour \(c=0\). Il s'agit d'une égalité de lois pour deux constructions différentes, pas d'une disparition des covariances de notre source.

Sur la source complexe parfaitement synchronisée, une autre lecture locale consiste à tirer chaque signe avec les probabilités \(I_{A,s}/Q\) et \(I_{B,t}/Q\), avec aléas indépendants conditionnellement aux champs. Elle donne

$$
P_{I/Q}(s,t)=\frac14\left[1-\frac{st}{3}\cos2(\alpha-\beta)\right].
$$

Le facteur \(1/3\) vient de l'isotropie des polarisations complexes, qui incluent les polarisations elliptiques. Le facteur \(1/2\) précédent vient d'une moyenne sur les seules orientations linéaires. À \(c=1\), \(P_{I/Q}\) coïncide avec la table brute de (35), tandis que la lecture postulée \(P=T_C\) a le contraste unité. Cette comparaison explique les courbes du simulateur historique ; elle ne substitue pas la lecture \(I/Q\) au postulat retenu.

## Annexe B. Calcul gaussien, relaxation et bases complexes

### B.1. Contraction à préparation fixée

Posons a = α − Φ et b = β − Φ. La contraction des ports + vaut :

$$
\langle F_+G_+\rangle_z
=\sin a\cos b\,e^{i\delta/2}-\cos a\sin b\,e^{-i\delta/2}.
\tag{37}
$$

Le moment avec G_+* est nul par circularité. Le module carré de (37), et les changements de ports, donnent :

$$
C_{st}^{(\delta,\Phi)}=\frac{1}{2}\left[1-st\left(
\cos2a\cos2b+\cos\delta\sin2a\sin2b\right)\right].
\tag{38}
$$

La moyenne sur Φ des deux produits trigonométriques vaut dans chaque cas cos 2(α−β)/2. L'indépendance de δ et Φ remplace ensuite cos δ par c. Les moyennes conditionnelles des intensités restant 1, la formule de covariance totale donne exactement (16), sans terme additionnel. La somme des covariances est aussi la variance de Q, égale à 2.

### B.2. Intégration de la relaxation

En dehors du point instable de mesure nulle δ(0) = π, la substitution x = tan(δ/2) transforme (12) en une décroissance exponentielle :

$$
\tan\frac{\delta(T)}{2}=e^{-\kappa T}\tan\frac{\delta(0)}{2}.
\tag{39}
$$

Pour une phase initiale uniforme, x(0) a la densité de Cauchy 1/[π(1+x²)]. En posant r = exp(−κT), on obtient :

$$
c(T)=\frac{1}{\pi}\int_{-\infty}^{\infty}
\frac{1-r^2x^2}{(1+r^2x^2)(1+x^2)}\,dx
=\frac{1-r}{1+r}=\tanh\frac{\kappa T}{2}.
\tag{40}
$$

La distribution est symétrique, donc la moyenne de sin δ est nulle. D'autres distributions de phase possédant le même c donnent la même table pour les analyseurs linéaires sous les hypothèses maintenues. La loi temporelle particulière (40), en revanche, dépend de l'initialisation uniforme et de la dynamique choisie.

### B.3. État associé dans toutes les bases

À δ et Φ fixés, définissons :

$$
|\psi_{\delta,\Phi}\rangle=[R(\Phi)\otimes R(\Phi)]
\frac{e^{-i\delta/2}|HV\rangle-e^{i\delta/2}|VH\rangle}{\sqrt{2}}.
\tag{41}
$$

Pour toute paire de bases complexes, l'amplitude de cet état est −⟨F_s G_t⟩_z/√2. T_C est donc la moyenne des carrés de ces amplitudes conditionnelles. Avec la préparation symétrique considérée, l'état moyen ρ_c est diagonal dans la base de Bell :

| État de Bell | Ψ− | Ψ+ | Φ− | Φ+ |
|---|---|---|---|---|
| Poids de ρ_c | (1+c)/2 | (1−c)/4 | (1−c)/4 | 0 |

Ici Ψ± = (HV ± VH)/√2 et Φ± = (HH ± VV)/√2. Les états réduits sont I_2/2. Le tenseur de corrélation, dans l'ordre des matrices de Pauli X,Y,Z, vaut :

$$
\mathsf{T}_{ij}=\operatorname{Tr}(\rho_c\,\sigma_i\otimes\sigma_j),\qquad
\mathsf{T}=\operatorname{diag}(-V,-c,-V).
\tag{42}
$$

Les mesures linéaires explorent le plan XZ ; les polarisations circulaires donnent accès à Y. La concurrence et le maximum CHSH sur toutes les bases sont, d'après les critères usuels [16,17] :

$$
\mathcal C(\rho_c)=c,\qquad S_{\max}(\rho_c)=2\sqrt{2}\,V.
\tag{43}
$$

La première égalité vient du plus grand poids de Bell, (1+c)/2. La seconde vient des deux plus grandes valeurs propres de T transposé T, toutes deux égales à V² puisque V ≥ c. À c = 0, l'état représenté est séparable, mais les corrélations XX et ZZ valent encore −1/2. Séparabilité n'est pas indépendance statistique.

## Annexe C. Relaxation incomplète, Werner et bruit blanc

### C.1. La famille de Werner et ses propriétés

Pour deux qubits, nous utilisons la convention :

$$
\rho_W(w)=w|\Psi^-\rangle\langle\Psi^-|+(1-w)\frac{I_4}{4},
\qquad 0\leq w\leq1.
\tag{44}
$$

Cette sous-famille des états de Werner [18] possède un tenseur −w I_3, des marginales uniformes et une covariance de rotation commune complète. Son bruit blanc ε est défini par w = 1−ε. L'appellation « Werner » concerne l'état dans toutes les bases, pas seulement une courbe de corrélation dans un plan.

La préparation originale n'est généralement pas de Werner : (42) donne −c sur Y, contre −V sur X et Z. Pour c = 1/2, elle a le tenseur (−3/4,−1/2,−3/4), tandis que l'état de Werner qui imite ses mesures linéaires a les trois composantes −3/4. Dans la base circulaire commune, les probabilités de même signe sont respectivement 1/8 et 1/16. Cette différence est contrôlée par le compagnon numérique. Les deux états coïncident au singulet, c = 1.

### C.2. Obtenir Werner par une préparation isotrope

Une modification précise suffit : remplacer la rotation réelle commune R(Φ) par une rotation commune U tirée uniformément dans SU(2), à la source et indépendamment des réglages. Le mélange collectif est :

$$
\mathcal W(\rho)=\int dU\,(U\otimes U)\rho(U^\dagger\otimes U^\dagger)
=F P_-+\frac{1-F}{3}(I_4-P_-).
\tag{45}
$$

P_- est le projecteur singulet et F sa population initiale. La rotation collective conserve ce sous-espace et répartit uniformément la population dans le sous-espace triplet. Pour l'état de phase, F = moyenne de cos²(δ/2) = (1+c)/2. L'identification avec (44) donne :

$$
w_{\rm rel}(c)=\frac{4F-1}{3}=\frac{1+2c}{3},\qquad
\epsilon_{\rm rel}(c)=\frac{2(1-c)}{3}.
\tag{46}
$$

Le même mélange est obtenu, pour ces moments, par la moyenne finie sur les 24 rotations du groupe de Clifford à un qubit, utilisée dans le vérificateur. Cette discrétisation est exacte pour l'opération (45) ; elle n'est pas une substitution universelle à toute intégrale de Haar d'ordre supérieur.

La propriété de covariance reste valable : à préparation U,δ fixée, la source est gaussienne, chaque moyenne de port vaut 1 et la covariance est le carré de l'amplitude conditionnelle. Moyenner les covariances donne donc la loi de Born du mélange (45). Il s'agit d'une modification de la distribution de source, pas d'un remplacement arbitraire des probabilités après calcul.

Un résultat précis en découle : **la relaxation avec isotropisation produit naturellement une loi de Werner sur l'intervalle w allant de 1/3 à 1**. Mais elle ne produit pas tout l'intervalle de bruit ε allant de 0 à 1. À T = 0, c = 0, w = 1/3 et ε = 2/3. La table n'est pas uniforme. Le terme uniforme apparaît dans la décomposition de Werner ; la préparation sans relaxation n'est pas elle-même un état complètement blanc.

### C.3. Un bruit de source réalisant toute la plage ε

Pour produire le mélange blanc complet, on ajoute une perturbation locale définie sur Bob. À chaque préparation, on applique au champ de Bob l'une des matrices I,X,Y,Z, avec les probabilités :

$$
p_I=1-\frac{3\epsilon}{4},\qquad
p_X=p_Y=p_Z=\frac{\epsilon}{4}.
\tag{47}
$$

Les opérations sont unitaires, préservent la puissance de chaque réalisation et ne dépendent d'aucun réglage de mesure. Leur action moyenne sur un opérateur de qubit est le canal dépolarisant :

$$
\mathcal D_\epsilon(\tau)
=\sum_{\mu=0}^{3}p_\mu\sigma_\mu\tau\sigma_\mu
=(1-\epsilon)\tau+\epsilon\operatorname{Tr}(\tau)\frac{I_2}{2}.
\tag{48}
$$

Pour un état de paire dont la marginale d'Alice est I_2/2, l'action sur Bob donne (1−ε)ρ + ε I_4/4. En partant du singulet, la règle de mesure est exactement :

$$
P_{\rm bruite}(s,t\mid\alpha,\beta)
=(1-\epsilon)P_{\rm ideal}(s,t\mid\alpha,\beta)+\frac{\epsilon}{4}.
\tag{49}
$$

Cette formule vaut pour toutes les bases locales. Dans les champs, on moyenne les covariances conditionnelles aux quatre opérations ; les moyennes d'intensité restant 1, le même mélange linéaire suit sans terme parasite. Le bruit peut agir à la source avant séparation, ou comme perturbation locale de Bob après séparation. Dans ce dernier cas, il change son champ local, mais ne rend pas le champ d'Alice dépendant du réglage de Bob.

Si l'on combine relaxation isotrope et bruit supplémentaire, il faut distinguer ε du bruit déjà représenté par ε_rel. Le poids final est :

$$
w_{\rm eff}(T,\epsilon)=(1-\epsilon)\frac{1+2\tanh(\kappa T/2)}{3},
\qquad \epsilon_{\rm total}=1-w_{\rm eff}.
\tag{50}
$$

À ε = 1, l'état représenté est I_4/4 et toutes les cases valent 1/4. Les champs peuvent néanmoins conserver leur puissance commune Q : l'indépendance de la table binaire représentée n'implique pas l'indépendance de toutes les variables classiques de source.

### C.4. Une loi temporelle de bruit, sous hypothèse explicite

On peut donner au bruit une dynamique stochastique : des sauts X,Y,Z indépendants surviennent chacun au taux γ/4 sur Bob. Le générateur du canal local est :

$$
\frac{d\tau}{dt}=\frac{\gamma}{4}\sum_{k=1}^{3}(\sigma_k\tau\sigma_k-\tau).
\tag{51}
$$

Pour un état de trace 1, la partie sans trace décroît au taux γ. Après une durée τ de bruit, l'atténuation vaut exp(−γτ), et :

$$
w(T,\tau)=\frac{1+2\tanh(\kappa T/2)}{3}\,e^{-\gamma\tau},
\qquad \epsilon(\tau)=1-e^{-\gamma\tau}.
\tag{52}
$$

T décrit ici la préparation, τ une étape ultérieure de bruit ; ces temps ne doivent pas être confondus. L'équation (52) ne décrit pas sans modification une compétition simultanée entre les deux processus. Le modèle temporel relie deux étapes définies sous une même loi de lecture. L'identification de κ et γ à des paramètres physiques mesurés permettrait de confronter ces durées aux temps de création et de décohérence d'un dispositif précis.

Un simple bruit de phase autour d'un axe n'est d'ailleurs pas équivalent au bruit isotrope (48). Il conserve généralement des corrélations privilégiées sur cet axe. La forme du bruit, et pas seulement sa quantité, détermine si la famille reste de Werner.

### C.5. Seuils et sens de « moitié de relaxation »

Pour la famille (44), les expressions exactes sont :

$$
S_{\max}=2\sqrt{2}\,w,\qquad
\mathcal C=\max\!\left(0,\frac{3w-1}{2}\right).
\tag{53}
$$

La séparabilité se produit pour w ≤ 1/3. L'absence de violation CHSH se produit pour w ≤ 1/√2. Entre ces seuils, l'état représenté est intriqué sans violer CHSH. L'expression « régime classique S ≤ 2 » doit donc être entendue seulement comme « régime sans violation CHSH dans ce test » ; elle ne prouve pas une représentation locale pour toutes les mesures ou tous les scénarios.

Pour la relaxation isotrope sans bruit ajouté, la concurrence vaut c, et le seuil CHSH est :

$$
c>c_* =\frac{3/\sqrt{2}-1}{2},\qquad
\kappa T>2\operatorname{artanh}(c_*).
\tag{54}
$$

Numériquement, c_* vaut environ 0,561. Pour la préparation originale, le seuil est environ 0,414. Le tableau suivant montre l'effet du choix de préparation à cohérence identique :

| c | κT | V original | w isotrope | S original | S isotrope |
|---|---|---|---|---|---|
| 0 | 0 | 1/2 | 1/3 | 1,414 | 0,943 |
| 1/2 | ln 3 | 3/4 | 2/3 | 2,121 | 1,886 |
| 1 | limite infinie | 1 | 1 | 2,828 | 2,828 |

L'expression « 50 % d'intrication représentée » peut désigner précisément \(c=1/2\) dans les familles sans bruit ajouté, puisque leur concurrence vaut \(c\). Elle ne désigne pas la moitié du temps nécessaire au verrouillage parfait, qui est asymptotique. Si l'on entend c = 1/2, alors κT = ln 3. Cela donne ε_rel = 1/3 dans la variante isotrope, et non ε = 1/2. Si l'on entend ε_rel = 1/2, alors c = 1/4. Ces conventions doivent être annoncées avant d'interpréter une interruption de préparation.

![Bruit de Werner et conditionnement.](figures/werner_bayes.png)

*Figure 2. À gauche, bruit blanc ajouté au singulet : la limite CHSH est franchie à ε = 1−1/√2 ; la séparabilité commence seulement à ε = 2/3. Les plages colorées distinguent violation CHSH, intrication sans violation CHSH, puis séparabilité. À droite, recevoir B = − affine le pronostic d'Alice selon l'écart angulaire et le poids w. Sans ce résultat distant, la marginale reste 1/2 sur toutes les courbes.*

### C.6. Le paramètre c comme degré d'intrication représentée

Le paramètre \(c=\langle\cos\delta\rangle\) est un paramètre d'ordre de phase de la préparation symétrique. Pour \(0\le c\le1\), il est aussi le poids d'une interpolation exacte entre deux états fixes :

$$
\rho_c=cP_-+(1-c)\rho_0,\qquad
\rho_{\rm iso}(c)=cP_-+(1-c)\rho_W(1/3).
$$

Ici \(\rho_0\) est l'état de la préparation originale à \(c=0\), de poids de Bell \((1/2,1/4,1/4,0)\). Les deux états de départ sont séparables mais corrélés. Leurs plus grands poids de Bell donnent, avec la concurrence [16],

$$
\mathcal C(\rho_c)=\mathcal C(\rho_{\rm iso}(c))=c.
$$

Dans ces familles, appeler \(c\) un degré d'intrication est donc exact à condition de nommer la mesure utilisée. La décomposition convexe ne signifie pas que chaque réalisation serait intrinsèquement étiquetée « intriquée » avec probabilité \(c\). L'intrication est ici une propriété de l'état représenté par l'ensemble et sa loi de lecture.

Cette identification dépend de la préparation. Après le bruit isotrope supplémentaire de poids \(\epsilon\), la concurrence de la variante isotrope devient

$$
\mathcal C_{\rm eff}
=\max\!\left(0,\frac{(1-\epsilon)(1+2c)-1}{2}\right).
$$

L'annexe H donne une autre raison de préciser le domaine : des fluctuations radiales modifiées peuvent réduire l'intrication représentée alors même que la phase est parfaitement verrouillée. Le lien envisagé entre \(c\) et la synchronisation de rebonds constitue une interprétation physique possible de la phase interne ; la dynamique mécanique des rebonds n'est pas dérivée par les identités de tables.

### C.7. Séparer cohérence et bruit isotrope

Considérons la famille originale, avant isotropisation commune, à laquelle on ajoute un bruit blanc de poids \(1-r\) :

$$
\rho_{r,c}=r\rho_c+(1-r)I_4/4,\qquad 0\le r,c\le1.
$$

La visibilité linéaire observée est \(V_{\rm obs}=r(1+c)/2\), tandis que le corrélateur circulaire vaut \(Y=\langle\sigma_y\otimes\sigma_y\rangle=-rc\). Si \(r>0\), les deux mesures donnent

$$
r=2V_{\rm obs}+Y,\qquad c=-Y/r.
$$

Pour \(r=0\), l'état est blanc et \(c\) n'est plus identifiable. Des valeurs incompatibles avec les intervalles annoncés, ou avec les autres composantes du tenseur, réfutent cette famille restreinte. Cette reconstruction distingue deux paramètres que la seule courbe linéaire confond ; une calibration indépendante de la phase ou du bruit permet ensuite de tester leur interprétation physique.

### C.8. Déphasage connu et dispersion de phase

Le choix symétrique \(c=\langle\cos\delta\rangle\) ne doit pas faire confondre une phase déterministe et sa dispersion. Avant la moyenne d'orientation, posons \(q=\langle e^{i\delta}\rangle\). Une phase fixe donne \(|q|=1\), même si \(\operatorname{Re}q=0\) ; une dispersion peut réduire \(|q|\). Pour une phase gaussienne centrée de variance \(\sigma_\delta^2\), \(q=e^{-\sigma_\delta^2/2}\).

À axe de préparation fixé, la concurrence de l'état de phase moyen vaut \(|q|\). Après la rotation commune uniforme du modèle, la partie imaginaire est effacée ; pour \(0\le\operatorname{Re}q\le1\), on retrouve la famille de concurrence \(c=\operatorname{Re}q\). Une phase fixe, une phase dispersée et un repère de préparation oublié sont donc des opérations distinctes. Les égalités \(\mathcal C=c\) de C.6 concernent la préparation et les moyennes qui y sont spécifiées.

## Annexe D. Variables cachées, PI, OI et phase η

### D.1. Échantillonnage cyclique du tableau linéaire

Par circularité, η = Arg(z_H) modulo π est uniforme sur [0,π), indépendante des réglages. Le point z_H = 0 est de probabilité nulle. Pour la famille originale, posons :

$$
q=\frac{1-V\cos2(\alpha-\beta)}{2},\qquad d=\frac{\pi q}{2}.
\tag{55}
$$

La fonction σ vaut +1 sur l'intervalle [−π/2,π/2) modulo 2π et −1 ailleurs. Les signes simulés sont :

$$
A_{\rm sim}=\sigma(2\eta+d),\qquad
B_{\rm sim}=-\sigma(2\eta-d).
\tag{56}
$$

Les longueurs des arcs donnent q/2 pour ++ et −−, et (1−q)/2 pour +− et −+. La moyenne sur η reproduit donc exactement (17). L'échantillonneur cyclique est limité ici aux analyseurs linéaires ; pour une table générale complexe ou multipartite, le compagnon utilise séparément un tirage conjoint par cumul des probabilités.

Pour la famille de Werner linéaire, on remplace V par w dans (55). La démonstration des arcs est inchangée. Aucun de ces calculs ne modifie les champs préparés.

### D.2. À phase fixée : OI satisfaite, PI violée

Prenons une description cachée incluant η et le paramètre de préparation. Les deux sorties de (56) sont alors déterministes :

$$
P(s,t\mid\alpha,\beta,\eta)
=\mathbf{1}_{s=A_{\rm sim}(\alpha,\beta,\eta)}
\mathbf{1}_{t=B_{\rm sim}(\alpha,\beta,\eta)}.
\tag{57}
$$

Le produit de leurs marginales conditionnelles est identique à (57) : OI est satisfaite. Mais chaque sortie utilise d, donc les deux réglages : PI est violée. Par exemple, au singulet, prenons α = 0 et η = π/6. Si β = 0, d = 0 et Alice vaut +1. Si β = π/2, d = π/2 et Alice vaut −1, alors que le champ d'Alice et son réglage n'ont pas changé. Ce contre-exemple exhibe directement la différence entre invariance des champs et indépendance des paramètres des sorties.

Le calcul déterministe factorise à réglages complets fixés, mais pas selon les seules données locales :

$$
P(s,t\mid\alpha,\beta,\eta)
=P(s\mid\alpha,\beta,\eta)P(t\mid\alpha,\beta,\eta).
\tag{58}
$$

Il ne faut pas confondre (58) et (6). À λ_ch complet, η est déjà déterminé par z_H ; la même conclusion vaut. L'uniformité de η après moyenne garantit les marginales, sans supprimer la dépendance de la réalisation individuelle au réglage distant. Comparer les signes simulés pour deux contextes est un calcul sur deux lectures possibles ; cela ne réécrit pas un résultat déjà enregistré. De même, recevoir une information éloignée actualise un pronostic, sans modifier le journal des événements.

### D.3. Description moins fine : PI satisfaite, OI généralement violée

Si la description retenue est seulement l'état statistique de préparation et que l'on adopte directement P = T_C comme noyau probabiliste, les marginales valent 1/2 pour tous les réglages : PI vaut à ce niveau de description. La table conjointe n'est généralement pas le produit 1/4 : OI échoue dans les contextes corrélés.

Ce constat ne fournit pas deux diagnostics contradictoires. On n'a pas conditionné sur la même information. Une description complète et une description moyenne n'ont pas les mêmes propriétés d'indépendance conditionnelle. En particulier, il serait incorrect d'attribuer simultanément à l'échantillonneur déterministe complet la PI du noyau moyen et l'OI de ses sorties déterministes.

L'échantillonnage prouve l'existence d'un générateur conjoint de la table. Il ne transforme pas une règle utilisant les deux réglages en deux réponses locales. Le diagnostic à η fixé concerne cette extension déterministe ; il ne signifie pas que le postulat primitif transmet physiquement les réglages entre détecteurs. Les deux descriptions restent distinctes, et aucune ne fournit une réfutation de Bell.

## Annexe E. Familles de tables et information perdue

Dans une famille de lois binaires à marginales équilibrées, chaque contexte est décrit par un nombre p compris entre 0 et 1 :

$$
P(+,+)=P(-,-)=\frac{1-p}{2},\qquad
P(+,-)=P(-,+)=\frac{p}{2}.
\tag{59}
$$

La fonction p peut dépendre des deux réglages. Pour la table (17), p = [1+V cos 2(α−β)]/2. Notons C_½ l'ensemble de ces familles sur un ensemble de réglages fixé. Sa sous-famille L_½ admet une même source et des réponses locales pour tous ces réglages :

$$
P(s,t\mid\alpha,\beta)=\int d\lambda\,\rho(\lambda)
P_A(s\mid\alpha,\lambda)P_B(t\mid\beta,\lambda).
\tag{60}
$$

L'inclusion est stricte dès que les réglages permettent une violation de Bell :

$$
\mathcal L_{1/2}\subsetneq\mathcal C_{1/2}.
\tag{61}
$$

Dans le scénario à deux réglages et deux résultats par branche, la compatibilité des marginales et l'ensemble des inégalités CHSH caractérisent cette représentation [19]. Un contexte isolé peut toujours être encodé dans une variable commune ; la contrainte porte sur la compatibilité entre contextes.

Les deux probabilités conditionnelles d'Alice valent p et 1−p, tandis que leur moyenne vaut :

$$
P(A=+1\mid\alpha,\beta)=\frac{p}{2}+\frac{1-p}{2}=\frac{1}{2}.
\tag{62}
$$

Les familles locales et certaines familles non locales ont donc la même image marginale. La marginalisation perd de l'information sur la relation, mais Bell ne se limite pas à cette image : son inégalité porte précisément sur les corrélations conjointes. Les tables générales de C_½ peuvent aussi dépasser les corrélations quantiques ; leur seule uniformité locale n'explique pas la borne 2√2.

## Annexe F. Preuve et portée de l'extension multipartite

### F.1. Contraction du moment

En développant les N projections de (27), chaque terme du produit moyen contient, pour j < N, une variable z de F_j et sa conjuguée dans E_N. L'indépendance entre les branches préparatoires donne :

$$
\left\langle\prod_{j=1}^{N-1}z_{\ell_j}^{(j)}z_{i_j}^{(j)*}\right\rangle
=\prod_{j=1}^{N-1}\delta_{\ell_j i_j}.
\tag{63}
$$

Les sommes sur les indices ℓ_j se contractent. Il reste −√2 fois la contraction de ψ avec les N vecteurs locaux conjugués, soit (28). Cette preuve vaut pour des bases arbitraires complexes et ne repose pas sur une approximation numérique. Les variances finies suffisent à cette contraction ; la gaussianité des z est un choix de source compatible avec la paire initiale.

L'orthogonalité des produits gaussiens donne également :

$$
\left\langle\|E_N\|^2\right\rangle
=2\sum_{i_1,\ldots,i_N}|\psi_{i_1\cdots i_N}|^2=2.
\tag{64}
$$

Les N−1 premières branches ont la même puissance moyenne. Cela ne prouve pas l'égalité instantanée des puissances, qui est une particularité de la paire de départ. Le modèle général doit être évalué comme une source différente, construite pour porter un tenseur donné.

### F.2. Ce que la preuve ajoute et ce qu'elle ne conserve pas

La construction conserve l'indépendance de la source vis-à-vis des réglages, les projections locales et une identité exacte avec Born après traitement collectif. Elle ajoute un champ polynomial d'ordre N−1, un moment d'amplitude d'ordre N et, pour les mélanges, une lecture conditionnée par la préparation. Un simple produit de N champs conjointement gaussiens centrés serait notamment nul en moyenne pour N impair ; le mécanisme de la paire ne pouvait donc pas être extrapolé sans préciser ces changements.

La loi générale T_N est indépendante de la décomposition d'un même opérateur ρ, puisque (30) restitue sa loi de Born. La procédure classique proposée utilise toutefois une décomposition et ses moments conditionnels pour la calculer. Elle n'établit pas qu'une mesure non conditionnée sur les seuls champs mélangés réalise automatiquement la même opération.

Enfin, les sorties des tables peuvent être simulées sur un calculateur disposant de toutes les bases. Cette possibilité vaut pour toute distribution finie connue. L'intérêt spécifique de (27)-(29) est la représentation de l'amplitude par une source et un moment de champs explicites ; le tirage conjoint n'en est pas une preuve indépendante d'invariance des champs. Cette invariance se vérifie sur les dépendances de (27) et des projections locales.

## Annexe G. Situer le critère dans le débat historique

L'article EPR de 1935 [1] interroge la complétude de la description quantique. La formulation souvent citée sur l'indépendance de la situation réelle d'un système vis-à-vis de ce qui est fait à un système spatialement séparé provient des *Autobiographical Notes* d'Einstein de 1949, discutées notamment dans [5-7,20]. Nous nous en servons comme point de comparaison conceptuel, sans lui attribuer une définition technique unique de PI, d'OI ou de la factorisabilité.

Wiseman [5] et Wiseman–Cavalcanti [6] distinguent plusieurs formulations et lectures des théorèmes de Bell. Norsen [7,20] conteste certaines de ces lectures et défend le rôle de la causalité locale de Bell. Ces références documentent un désaccord sur la traduction des principes physiques, et non une classification unanimement acceptée dont notre critère serait un cas déjà identifié.

Notre formulation est la suivante : **si les champs \(L_A,L_B\) sont les grandeurs physiques retenues, leur invariance exprime directement, pour ces grandeurs, l'intuition selon laquelle une opération distante ne modifie pas leur situation réelle**. Cette proximité motive le choix du critère. Une équivalence générale avec toute la position d'Einstein demanderait de préciser l'ontologie complète et ce que recouvre une opération à distance. Elle ne découle pas de la seule ressemblance des formulations.

De même, l'« indépendance des paramètres des champs » serait un raccourci descriptif pour (1)-(2), et non la PI usuelle (4) portant sur les probabilités des résultats. La séparation d'avec la factorisabilité est justifiée ici par les objets mathématiques comparés et par l'exemple de l'annexe D, plutôt que par une identification terminologique. Le vocabulaire « modèle local » doit donc être accompagné du critère retenu : localité des champs au sens de l'invariance, avec lecture conjointe non factorisable.

## Annexe H. Fluctuations de puissance et sources non gaussiennes

### H.1. Une famille isotrope à synchronisation parfaite

Conservons \(E_B=J E_A^*\), avec \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), et posons \(E_A=\sqrt Q\,u\). Le vecteur complexe \(u\) est uniforme sur la sphère unité de \(\mathbb C^2\), indépendant de \(Q\ge0\). Fixons \(\langle Q\rangle=2\) et notons \(m_2=\langle Q^2\rangle\), supposé fini. L'isotropie donne :

$$
\langle z_i z_j^*\rangle=\delta_{ij},\qquad
\langle z_i z_j^*z_k z_l^*\rangle
=a(\delta_{ij}\delta_{kl}+\delta_{il}\delta_{kj}),
\qquad a=\frac{m_2}{6}.
\tag{65}
$$

Pour toute paire de bases complexes orthonormées, la covariance devient

$$
C_{st}=(a-1)+2aP_{\Psi^-}(s,t),\qquad
\sum_{s,t}C_{st}=m_2-4=\operatorname{Var}(Q).
\tag{66}
$$

Le terme supplémentaire provient des fluctuations radiales de la source. Le cas gaussien initial a \(m_2=6\), donc \(a=1\), et retrouve \(C_{st}=2P_{\Psi^-}(s,t)\).

### H.2. Positivité et famille de tables

La variance impose \(m_2\ge4\). À \(m_2=4\), la puissance est constante, la somme des covariances s'annule et leur normalisation est indéfinie. Pour \(4<m_2<6\), certaines covariances sont négatives : les cases de même signe à bases identiques valent \(a-1<0\). La prescription \(P=T_C\) ne définit alors pas une probabilité pour toutes les bases.

Pour \(m_2\ge6\), toutes les covariances sont non négatives et :

$$
T_C=P_{\rho_W(w_R)},\qquad
w_R=\frac{m_2}{3(m_2-4)},\qquad
S_{\max}=2\sqrt2\,w_R.
\tag{67}
$$

La table est de Werner dans toutes les bases. Pour \(m_2=6,8,12\), les visibilités sont respectivement \(1,2/3,1/2\), malgré une synchronisation de phase parfaite dans les trois cas. Les valeurs obtenues en prolongeant formellement la formule dans la région de covariances négatives ne sont pas des prédictions de corrélations physiques supplémentaires.

### H.3. La gaussianité est suffisante, mais non nécessaire

Prenons \(Q=1\) avec probabilité \(2/3\), et \(Q=4\) avec probabilité \(1/3\), toujours indépendant de la direction isotrope \(u\). Alors \(\langle Q\rangle=2\), \(m_2=6\), et la distribution de champ est non gaussienne. Elle reproduit néanmoins exactement le singulet par les mêmes covariances. Toute autre loi radiale indépendante ayant ces deux moments fait de même.

Ce résultat sépare le rôle de l'isotropie, celui du couplage des composantes et celui des fluctuations d'intensité. Une source aléatoire peut satisfaire les conditions sans être gaussienne ; une source parfaitement synchronisée peut les manquer. Le compagnon vérifie (65)-(67) par quadrature, avec des bases complexes et plusieurs lois de puissance.

## Annexe I. Contrôles numériques et reproductibilité

Le compagnon désigne l'ensemble du dossier end, pas seulement Bell_test_50.py. Le [guide d'entrée](README.md) indique les commandes et leur périmètre. Le simulateur historique couvre la paire, ses covariances et sa lecture cyclique ; les extensions multipartites, le bruit et les contrôles spatiaux utilisent les modules complémentaires indiqués ci-dessous. `code/model.py` définit les champs, les états de comparaison, l'isotropisation, le bruit de Pauli et la construction N. `code/verify.py` compare des moments de champs calculés par quadrature à des calculs de Born indépendants. Les nœuds gaussiens intègrent exactement les polynômes concernés ; les écarts restants viennent de l'arithmétique numérique. La référence à Born sert de cible, tandis que le chemin de calcul des champs passe par les variables gaussiennes et leurs projections.

Le rapport `reports/verification.json` enregistre 5 980 assertions, des bases complexes, les états GHZ, W et des états purs aléatoires pour N = 2, 3, 4 et 5. Le plus grand écart des contrôles exacts vaut environ 1,2 × 10⁻¹². Il inclut des contre-exemples : différence entre la famille originale et Werner dans la base circulaire ; marginale non équilibrée de W ; erreur du carré de la moyenne pour un mélange. Une vérification Monte-Carlo distincte à 160 000 réalisations trouve un écart maximal d'environ 0,009 sur les covariances normalisées théoriquement par 2.

Le noyau historique est conservé dans `code/simulation.py`, version interne 50.1. `code/verify.py` contrôle 2 640 configurations conditionnelles de champs et 280 contextes de l'échantillonneur cyclique ; son écart maximal est environ 1,2 × 10⁻¹⁴. Ces vérifications couvrent les bases réelles et complexes pour les covariances, et les seuls analyseurs linéaires pour l'échantillonneur historique.

`code/simulation.py` fournit deux démonstrations Monte-Carlo avec graines enregistrées. Avec 300 000 réalisations, c = 0,5 et ε = 0,2, la paire isotrope donne S estimé = 1,5074 pour une cible 1,5085. Le même nombre de réalisations pour GHZ à trois branches donne un écart maximal de table d'environ 0,00195. Ces valeurs sont des contrôles de calcul, pas des données expérimentales ni des intervalles de confiance d'une expérience. Les estimations de covariance peuvent être légèrement négatives à taille finie ; les simulations ne les tronquent pas.

Les commandes, dépendances et antécédents éditoriaux de la v8 figurent dans `README.md`, `ROADMAP.md` et `RELECTURE.md`. Les équations numérotées (1)-(64) sont conservées dans la v8.1. `revision_v8_1/REVISION.md` décrit les modifications de cette version et les rectifications de la review ; `ROADMAP_v8_1.md` en suit la réalisation. Les contrôles relativistes sont distincts : `code/verify.py` et `code/verify.py`, avec leurs rapports et la note `revision_v8_1/EXPLORATION_RELATIVISTE.md`. Les anciennes versions ne sont pas modifiées. Rédaction, extensions et vérifications assistées par IA ; les choix d'interprétation et les ajouts scientifiques sont soumis à la relecture de l'auteur.


Les compléments de la v8.2 sont reproductibles avec [code/verify.py](code/verify.py), qui produit [extension_results.json](reports/verification.json). Ils contrôlent le transport spatial du moment sous Schrödinger, des enveloppes d'impulsions différentes, 35 tables pour des détecteurs physiquement mobiles, un mélange à trois directions et 45 comparaisons de covariances pour des sources radiales non gaussiennes. Les hypothèses et résultats sont exposés dans [EXPLORATION.md](NOTES.md). RETOUR.md décrit les changements éditoriaux ; ROADMAP_v8_2.md en suit l'avancement. Les équations (1)-(64) et les deux fichiers v8.1 d'entrée sont conservés dans cette révision antérieure.


Les ajouts explicatifs de la v8.3 sont contrôlés par [test_clarifications.py](code/verify.py) : intensités locales et covariances à \(c=0\), références de Malus et \(I/Q\), reconstruction de \(r,c\), phase fixée ou moyennée. RETOUR.md commente les modifications ; AUDIT_ANCIENNES.md documente la sélection de douze textes ; ROADMAP_v8_3.md suit la finalisation. Les 67 équations numérotées de la v8.2 sont conservées.

## Références

[1] A. Einstein, B. Podolsky et N. Rosen. *Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?* Physical Review 47, 777-780 (1935). [Article](https://doi.org/10.1103/PhysRev.47.777).

[2] J. S. Bell. *On the Einstein Podolsky Rosen paradox.* Physics Physique Fizika 1, 195-200 (1964). [Article](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195).

[3] J. F. Clauser, M. A. Horne, A. Shimony et R. A. Holt. *Proposed Experiment to Test Local Hidden-Variable Theories.* Physical Review Letters 23, 880-884 (1969). [Article](https://doi.org/10.1103/PhysRevLett.23.880).

[4] J. S. Bell. *La nouvelle cuisine* (1990), repris dans *Speakable and Unspeakable in Quantum Mechanics*, 2e édition, 232-248 (2004). [Texte](https://cqi.inf.usi.ch/qic/Bell1990.pdf).

[5] H. M. Wiseman. *The Two Bell's Theorems of John Bell.* Journal of Physics A 47, 424001 (2014). [Prépublication](https://arxiv.org/abs/1402.0351).

[6] H. M. Wiseman et E. G. Cavalcanti. *Causarum Investigatio and the Two Bell's Theorems of John Bell.* Dans *Quantum [Un]Speakables II*, 119-142 (2017), prépublication de 2015. [Texte](https://arxiv.org/abs/1503.06413).

[7] T. Norsen. *Bell Locality and the Nonlocal Character of Nature.* Foundations of Physics Letters 19, 633-655 (2006). [Prépublication](https://arxiv.org/abs/quant-ph/0601205).

[8] D. Ferreira, R. Bachelard, W. Guerin, R. Kaiser et M. Fouché. *Connecting field and intensity correlations: the Siegert relation and how to test it.* American Journal of Physics 88, 831-837 (2020). [Prépublication](https://arxiv.org/abs/2002.05425).

[9] C. A. Fuchs, N. D. Mermin et R. Schack. *An Introduction to QBism with an Application to the Locality of Quantum Mechanics.* American Journal of Physics 82, 749-754 (2014). [Prépublication](https://arxiv.org/abs/1311.5253).

[10] C. Rovelli. *Relational Quantum Mechanics.* International Journal of Theoretical Physics 35, 1637-1678 (1996). [Prépublication](https://arxiv.org/abs/quant-ph/9609002).

[11] B. S. Cirel'son. *Quantum generalizations of Bell's inequality.* Letters in Mathematical Physics 4, 93-100 (1980). [Article](https://doi.org/10.1007/BF00417500).

[12] N. D. Mermin. *Extreme quantum entanglement in a superposition of macroscopically distinct states.* Physical Review Letters 65, 1838-1840 (1990). [Article](https://doi.org/10.1103/PhysRevLett.65.1838).

[13] K. F. Lee et J. E. Thomas. *Experimental Simulation of Two-Particle Quantum Entanglement using Classical Fields.* Physical Review Letters 88, 097902 (2002). [Article](https://doi.org/10.1103/PhysRevLett.88.097902).

[14] A. Khrennikov. *Quantum correlations and dynamics from classical random fields valued in complex Hilbert spaces.* arXiv:0905.4791v3 (2010), notamment section 5.2, proposition 2, équation (36). [Version consultée](https://arxiv.org/pdf/0905.4791v3).

[15] J. H. Shapiro. *Comment on 'Simulation of Bell states with incoherent thermal light'.* New Journal of Physics 14, 058003 (2012). [Article](https://doi.org/10.1088/1367-2630/14/5/058003).

[16] W. K. Wootters. *Entanglement of Formation of an Arbitrary State of Two Qubits.* Physical Review Letters 80, 2245-2248 (1998). [Prépublication](https://arxiv.org/abs/quant-ph/9709029).

[17] R. Horodecki, P. Horodecki et M. Horodecki. *Violating Bell inequality by mixed spin-1/2 states: necessary and sufficient condition.* Physics Letters A 200, 340-344 (1995). [Article](https://doi.org/10.1016/0375-9601%2895%2900214-N).

[18] R. F. Werner. *Quantum states with Einstein-Podolsky-Rosen correlations admitting a hidden-variable model.* Physical Review A 40, 4277-4281 (1989). [Article](https://doi.org/10.1103/PhysRevA.40.4277).

[19] A. Fine. *Hidden Variables, Joint Probability, and the Bell Inequalities.* Physical Review Letters 48, 291-295 (1982). [Texte](https://faculty.washington.edu/afine/PRL1982.pdf).

[20] T. Norsen. *Are there really two different Bell's theorems?* International Journal of Quantum Foundations 1, 65-84 (2015). [Prépublication consultée](https://ijqf.org/wp-content/uploads/2014/12/Norsen-on-Wiseman.pdf).

[21] R. E. Kalman. *On the General Theory of Control Systems.* Premier congrès IFAC, Moscou, 1960 ; dans *Automatic and Remote Control*, vol. 1, Butterworths, 481-492 (1961). Voir en particulier l'équation (10), p. 482, la section « Observability », p. 487, et la figure 3, p. 488. [Texte](https://www.control.utoronto.ca/~broucke/ece557f/kalman.pdf).

[22] A. Peres et D. R. Terno. *Quantum Information and Relativity Theory.* Reviews of Modern Physics 76, 93-123 (2004). [Prépublication](https://arxiv.org/abs/quant-ph/0212023).

[23] T. Norsen, D. Marian et X. Oriols. *Can the wave function in configuration space be replaced by single-particle wave functions in physical space?* Synthese 192, 3125-3151 (2015). [Prépublication](https://arxiv.org/abs/1410.3676).

[24] D. Dürr, S. Goldstein, T. Norsen, W. Struyve et N. Zanghì. *Can Bohmian mechanics be made relativistic?* Proceedings of the Royal Society A 470, 20130699 (2014). [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3896068/).

[25] Á. G. López, R. N. Valani, Y. Li et J. W. M. Bush. *Synchronization induces Bell violations in a model of walking droplets.* arXiv:2608.21915 (2026), prépublication. [Notice et résumé](https://arxiv.org/abs/2608.21915). Le rapprochement mentionné en section 3.2 s'appuie sur le résumé ; le protocole détaillé n'est pas analysé ici.

[26] M. Giustina et collaborateurs. *Significant-loophole-free test of Bell's theorem with entangled photons.* Physical Review Letters 115, 250401 (2015). [Article et protocole](https://arxiv.org/abs/1511.03190).
