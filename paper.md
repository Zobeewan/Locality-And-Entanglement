# Locality and entanglement

## Pair coherence and invariance of established fields

Christian Revoire · Version 8.3 · Revised 31 December 2026 · Independent, unpublished research

### Abstract

We propose to characterize the physical locality of the fields in a model by their invariance under a change in a distant setting, with the source realization held fixed. This criterion concerns the physical variables described; it is distinct from the factorizability of outcome probabilities in Bell's sense. The model separates the preparation of correlated fields, their autonomous evolution after separation, and a postulate of projection onto joint modes. The readout feeds no outcome back into the field dynamics.

A classical source in 3D space yields a normalized intensity-covariance table \(T_C\). At perfect locking, \(T_C\) reproduces the singlet exactly in every polarization basis. The postulate \(P=T_C\) preserves the 50% marginals and reaches \(S=2\sqrt{2}\). Updating the prediction upon receipt of a distant outcome is Bayesian conditioning; non-factorizability belongs to the joint probability law itself.

We defend a reading of the intuition of locality discussed by Einstein: the relevant criterion for the physical fields is their independence from distant operations. We formalize this choice and show, in an explicit model, that it is compatible with a non-factorizable outcome law. The interpretation of locality and the mathematical result are thus stated separately.

We characterize the relaxation family, its Werner isotropization, and local noise producing white mixing. An extension to \(N\) branches represents any given pure state through an explicit source and collective moment; it establishes a representation without deriving general dynamics for preparing these states. An outlook summarizes transport of the represented state by local equations and its realization in Maxwell fields; the spatial and relativistic calculations are retained in the companion materials. Together, these results demonstrate the compatibility of field invariance, operational no-signaling, and non-factorizability of the readout, while specifying the physical scope of each property.

## 1. Introduction: which locality is being described?

Since Einstein, Podolsky and Rosen [1], and then Bell [2], the debate on entanglement has concerned predictions, the reality attributed to subsystems, and the physical meaning of locality. Bell's local causality requires an adequate description of the common past to make the responses of the two wings independent once their local settings are fixed. With a setting-independent source distribution, it implies, in particular, the CHSH constraints [3,4], which are violated by some quantum predictions and the corresponding experiments.

The present work defends a different criterion for the locality of the fields described: **changing the distant setting must leave every local field quantity unchanged, realization by realization**. The issue is not to rename factorizability, but to specify what is attributed to physical dynamics and what is attributed to a joint readout law. No-signaling in the marginals is a third property, to be established for that law. Discussions by Wiseman, Cavalcanti and Norsen [5-7,20] clarify the differences between these notions in the EPR debate, without constituting a consensus on their equivalence; Appendix G situates our choice within that debate.

We examine a constructive question: can classical fields prepared together, with two complex components per branch, remain invariant under a change in the distant setting while carrying a collective statistic identical to that of the singlet? The answer is affirmative for the covariance table constructed here. To describe binary outcomes, the model adopts this table as a postulate of projection and selection in the joint-mode space. Microscopic detector dynamics are not required to define this postulate.

The source structure determines the statistical state of the fields; the measurement rule associates an outcome law with that state; conditioning then uses the information received. This separation does not equate predictive dependence on two settings with a force between branches. Nor does it reduce the joint law to a mere operation of knowledge. We argue that, when assessing the invariance of the proposed field ontology, factorization of the outcome law imposes an additional requirement that is not our definition of physical locality.

The mode variables can be associated with fields in ordinary space. The main calculation nevertheless concerns their amplitudes and statistics; spatiotemporal propagation must be specified separately. One must also distinguish the \(3N\) configuration coordinates of \(N\) spinless particles, the \(2^N\) amplitudes of an \(N\)-qubit state, and the \(2N\) complex field components per realization in our representation. These counts do not measure the same resource.

Sections 2 to 5 present the criterion, preparation, readout, and identities with Born's rule. Section 6 concludes on the established results; Sections 7 and 8 discuss their scope and extensions. The appendices provide the raw tables, calculations, noise, the sampler's hidden phase, and reproducibility information. Unless otherwise stated, “represented quantum state” and “entanglement” refer to the structure of the reconstructed Born probability law.

## 2. Invariance of established fields and locality criteria

### 2.1. A realization-by-realization property

Let λ_ch denote a source realization. L_A collects Alice's local field, its projected amplitudes and its intensities; L_B denotes Bob's corresponding quantities. Settings α and β are chosen independently of the source. The required invariance is:

$$
L_A(\alpha,\beta;\lambda_{\rm ch})=L_A(\alpha,\beta';\lambda_{\rm ch}),
\tag{1}
$$

$$
L_B(\alpha,\beta;\lambda_{\rm ch})=L_B(\alpha',\beta;\lambda_{\rm ch}).
\tag{2}
$$

The condition on preparation is written separately:

$$
\rho(\lambda_{\rm ch}\mid\alpha,\beta)=\rho(\lambda_{\rm ch}).
\tag{3}
$$

The word “established” means that the same prepared realization is being compared. It excludes neither local evolution nor a change in projection when that branch's setting changes. The calculations below use modes that are conserved or transported in a known local frame. Evolution after separation may depend solely on the branch's own data. A maximum propagation speed and a transformation law between reference frames are additional conditions, addressed in Section 8; they do not follow from equalities (1)-(2) alone.

If these fields are taken as physical variables, (1)-(2) constitute an ontological criterion **restricted to those variables**. The statement is finer than mere equality of field averages: it holds for every realization. By itself, however, it guarantees neither no-signaling for an arbitrary readout rule nor factorizability of its outcome probabilities in the sense of (6). These two properties must be examined separately.

### 2.2. PI, OI and Bell's local causality

For binary outcomes s,t and a specified description λ, parameter independence, or PI, is:

$$
P(s\mid\alpha,\beta,\lambda)=P(s\mid\alpha,\lambda),\qquad
P(t\mid\alpha,\beta,\lambda)=P(t\mid\beta,\lambda).
\tag{4}
$$

Outcome independence, or OI, is conditional independence:

$$
P(s,t\mid\alpha,\beta,\lambda)
=P(s\mid\alpha,\beta,\lambda)P(t\mid\alpha,\beta,\lambda).
\tag{5}
$$

Together, they yield factorization:

$$
P(s,t\mid\alpha,\beta,\lambda)
=P_A(s\mid\alpha,\lambda)P_B(t\mid\beta,\lambda).
\tag{6}
$$

No-signaling, in turn, is a property of the law after averaging over unobserved variables:

$$
\sum_t P(s,t\mid\alpha,\beta)=P_A(s\mid\alpha),\qquad
\sum_s P(s,t\mid\alpha,\beta)=P_B(t\mid\beta).
\tag{7}
$$

Field invariance must therefore not be renamed PI without specifying that the statement concerns fields. The usual PI in (4) concerns outcome probabilities. Appendix D provides a central example: the fields satisfy (1)-(2), but the deterministic sampler of the same table violates PI at a fixed value of its hidden phase.

The objects being compared can be summarized without conflating them:

| Property | Constrained object | Conditioning or comparison |
|---|---|---|
| Invariance of established fields | Local fields, projections and intensities | Same source realization, same local setting, changed distant setting |
| PI/OI and Bell factorizability | Outcome law | Explicitly chosen description \(\lambda\) |
| Operational no-signaling | Outcome marginals | Averaging over unobserved variables |

In this work, the first row defines the physical locality of the fields. The other two serve to compare outcome predictions and descriptions. Appendix G develops the connection with the intuition of independence of the real situation discussed by Einstein, as well as the limits of a historical identification.

### 2.3. A family of settings

Bell allows a common preparation, synchronization, and an improved prediction upon receipt of a distant outcome. Outcomes factorize conditionally on \(\lambda\) in a representation satisfying (6); this is not a property of all joint descriptions.

In our model, the obstruction to (6) is established by the correlators calculated for the same source and several settings: \(S_C=2\sqrt{2}V>2\) in the regime specified in Section 5.1. The sampler with phase \(\eta\) in Appendix D reproduces precisely this family.

The individual marginals do not determine the pair table. The adopted rule is joint and, in the violation regime, admits no representation (6) with a single setting-independent source. Choosing to assess physical locality by (1)-(2) preserves this mathematical conclusion while assigning it a different interpretation.

## 3. Local dynamics and pair preparation

### 3.1. Source structure and projections

H and V denote two orthogonal modes. Two independent circular complex Gaussian variables, each with unit mean power, are prepared:

$$
z_j=\frac{X_j+iY_j}{\sqrt{2}},\qquad X_j,Y_j\sim\mathcal N(0,1),\qquad j\in\{H,V\}.
\tag{8}
$$

The four real variables are independent. Thus, the mean of z_i z_j* is δ_ij and that of z_i z_j is zero. In the preparation frame, we set:

$$
E_A=(z_H,z_V),\qquad E_B=(e^{i\delta/2}z_V^*,-e^{-i\delta/2}z_H^*).
\tag{9}
$$

Conjugation, component exchange and the relative sign are part of the preparation. They are not derived from synchronization alone. A common real rotation, independent of z and δ, completes the original source:

$$
E_A^{\rm lab}=R(\Phi)E_A,\qquad E_B^{\rm lab}=R(\Phi)E_B,
\qquad \Phi\sim\mathcal U[0,\pi).
\tag{10}
$$

For a linear analyzer, the columns of R(θ) are u_+(θ) = (cos θ, sin θ) and u_−(θ) = (−sin θ, cos θ). The amplitudes and intensities are:

$$
F_s=u_s(\alpha)^\dagger E_A^{\rm lab},\quad G_t=u_t(\beta)^\dagger E_B^{\rm lab},
\quad I_{A,s}=|F_s|^2,\quad I_{B,t}=|G_t|^2.
\tag{11}
$$

The complete source is λ_ch = (z_H,z_V,δ,Φ). Each projection uses only its local setting and the source. Relations (1)-(2) therefore hold directly, before any averaging. Each arm has the same power Q = |z_H|² + |z_V|², and each port has mean intensity 1. These properties persist under a common complex unitary rotation, used in Appendix C.

### 3.2. Relaxation during preparatory contact

The phenomenological mechanism chosen for the phase is:

$$
\dot\delta=-\kappa\sin\delta,\qquad \kappa>0.
\tag{12}
$$

The coupling acts for a duration T while the systems are together at the source. It ceases upon separation. With an initial phase uniform on [−π,π), integration yields:

$$
c(T)=\langle\cos\delta(T)\rangle=\tanh\!\left(\frac{\kappa T}{2}\right),
\qquad V=\frac{1+c}{2}.
\tag{13}
$$

Appendix B provides the integral. After separation, the prepared phase is conserved in the ideal case. Local perturbations may be added, but their law must then be specified. The value c = 1 corresponds to exactly imposed locking, or to the infinite-duration limit of (12).

The parameter \(c=\langle\cos\delta\rangle\) first measures the phase coherence of the symmetric preparation considered here. It also has a quantitative entanglement interpretation: for the original family and its isotropic variant, before additional noise, the concurrence of the represented state equals \(c\) exactly. One may therefore speak of a **degree of represented entanglement within these families**. Appendix C.6 gives the exact interpolation between their separable state at \(c=0\) and the singlet at \(c=1\).

An encounter between two wave systems, their superposition, and a preparatory interaction establishing phase agreement before separation provide a possible physical picture. Simply adding two waves, however, does not by itself determine the conjugation, exchange and sign relation in (9); this structure remains a specific property of the preparation. The present model nevertheless derives neither the conjugation relation (9), nor the coefficient κ, nor a particle trajectory from a microscopic equation. Dynamics (12) are an explicit hypothesis, testable as a preparation law.

Wave-particle analogies and synchronization mechanisms offer possible routes to realizing this preparation. The work of López and colleagues [25] explores Bell-type violations in a model of hydrodynamic walkers. We cite it as a possible route to realization: equivalence of its protocol with assumptions (1)-(3) and (9) is not established here.

### 3.3. Fluctuations and covariances

We define the centered table:

$$
C_{st}=\langle I_{A,s}I_{B,t}\rangle
-\langle I_{A,s}\rangle\langle I_{B,t}\rangle.
\tag{14}
$$

At fixed δ and Φ, the amplitudes are zero-mean Gaussian variables. The fourth-order moment identity, related to optical coherence relations [8], gives:

$$
\operatorname{Cov}_{z}(|F_s|^2,|G_t|^2)
=|\langle F_sG_t^*\rangle_z|^2+|\langle F_sG_t\rangle_z|^2.
\tag{15}
$$

The first term vanishes. The conditional mean intensities are constant, equal to 1; mixing the preparations therefore adds no covariance term from those means. The calculations in Appendix B give, for linear analyzers:

$$
C_{st}=\frac{1}{2}\left[1-stV\cos2(\alpha-\beta)\right],\qquad
\sum_{s,t}C_{st}=2.
\tag{16}
$$

These covariances are nonnegative in the family considered. Normalizing them defines:

$$
T_C(s,t\mid\alpha,\beta;c)=\frac{C_{st}}{2}
=\frac{1}{4}\left[1-stV\cos2(\alpha-\beta)\right].
\tag{17}
$$

A general covariance can be negative: interpreting it as a probability table is therefore not a universal recipe. Here, positivity and normalization are proved. At c = 0, the visibility remains 1/2. The fields retain a common power and a relation between components; this regime does not represent two independent sources. The occasional occurrence of ++ or −− pairs in independent systems would be a different issue: an isolated coincidence is not a nonzero covariance. Appendix A quantifies another distinction: that between the raw intensity-product table and the centered covariance table.

![Phase relaxation and the effect of isotropization.](figures/relaxation.png)

*Figure 1. The same coherence c controls two distinct families. The original preparation has linear visibility V = (1+c)/2. After common isotropization, the Werner weight is w = (1+2c)/3. On the right, their maximum CHSH values cross 2 at different durations. The curves are theoretical; κ has not been experimentally calibrated.*

## 4. Joint measurement rule, autonomy and information

### 4.1. Field state and readout postulate

Preparation defines amplitudes and intensities for each realization, then a statistical state through their joint distribution. The table \(T_C\) is a function of that state and the analysis bases. To pass from these field statistics to an outcome law, we adopt the postulate:

$$
P_{\rm det}(s,t\mid\alpha,\beta;c)=T_C(s,t\mid\alpha,\beta;c).
\tag{18}
$$

It defines a **projection onto joint modes followed by probabilistic selection of an outcome**. It prescribes no dynamical modification of \(L_A\) or \(L_B\) at readout. State and measurement are therefore two distinct elements of the model: the source carries its correlations, and the rule translates those correlations into probabilities. “Selection” means choosing a pair according to this law, without rejecting trials on the basis of settings or outcomes. Appendix D provides an explicit sampler. An ideal trial produces a pair of signs; at fixed settings, the frequencies of the four pairs estimate (18), and the correlation is the mean of the products of recorded signs. For independent trials, the counts follow the multinomial law with parameters \(n,P\): agreement also extends to their finite-sample fluctuations. Estimating intensity covariances is a different statistic, with its own fluctuations.

The postulate suffices to define the law of a readout and its marginals. Describing successive interactions with an apparatus would additionally require assumptions about the associated state transformations; these are not needed for the single-readout scenario studied here.

### 4.2. Process model and observation model

The state-space representation in systems theory, illustrated by Kalman [21], distinguishes the evolution equation, the output equation, and estimation of the state from data. In a model with no observation feedback, received information corrects the estimate without thereby entering the system equation as a force. If a control action or measurement interaction acts on the system, it must instead be represented in that equation.

We use this separation as a construction principle. After preparation, the fields evolve solely according to their local equations. Rule (18) associates an outcome law with them without feeding back either the selected outcome or the distant setting. The autonomy thus stipulated can be checked directly from the dependencies in the equations: the observation model does not modify the process model. This choice suffices to preserve field invariance during this ideal readout.

The construction follows the dependency direction

$$
\lambda_{\rm ch}\longrightarrow(E_A,E_B)
\xrightarrow{\text{local projections}}(I_A,I_B)
\xrightarrow{\text{moments}}T_C
\xrightarrow{\text{postulate}}P.
$$

No probability or readout outcome enters the source equations or the field evolution equations. Calculating \(T_C\) logically precedes the identification \(P=T_C\). Invariance follows from these explicit dependencies and the absence of feedback; it does not require an additional microscopic description of the apparatus.

The analogy with Kalman makes this autonomy explicit; it derives neither postulate (18) nor its correlations. Three levels remain: **field dynamics, the joint outcome law, and conditioning of the prediction**. CHSH violation belongs to the second. Bayesian updating belongs to the third. A joint measurement rule can therefore violate CHSH while leaving the fields invariant; receiving a distant datum subsequently changes the information available about that law.

### 4.3. Marginals and the partial trace

The construction corresponds to a density operator ρ obtained by mixing conditional preparation states. Projection acts on the joint space; for the Bell scenario, the projectors used are products of local projectors Π. The joint statistical structure comes from the state and the joint rule, without requiring a collective physical measurement coupling the two apparatuses. The table is:

$$
P(s,t\mid\alpha,\beta)=\operatorname{Tr}\!\left[\rho\,
\Pi_s^\alpha\otimes\Pi_t^\beta\right].
\tag{19}
$$

Since Bob's projectors sum to the identity, and the reduced state of each branch of this pair is I_2/2:

$$
\sum_tP(s,t\mid\alpha,\beta)
=\operatorname{Tr}\!\left[\rho_A\Pi_s^\alpha\right]=\frac{1}{2},
\qquad \rho_A=\operatorname{Tr}_B\rho=\frac{I_2}{2}.
\tag{20}
$$

The same proof holds for Bob. It covers all complex bases, the original preparation, its isotropic variant, and the noise studied below. It proves that no message can be encoded in the choice of a distant setting and then read from local statistics. The model equations introduce no transmission between detectors. These two statements must be distinguished: operational no-signaling is proved by the marginals; absence of feedback on the fields follows from the readout postulate and (1)-(2). No-signaling alone would establish neither the absence of every hidden influence in any theory nor Bell factorization.

### 4.4. Bayesian updating and physical influence

Without knowing the distant outcome, Alice's prediction is 1/2. Learning only β leaves that prediction unchanged. If the information pair (t,β) is received, the conditional probability becomes, for linear analyzers:

$$
P(s\mid\alpha,\beta,t)
=\frac{P(s,t\mid\alpha,\beta)}{P(t\mid\beta)}
=\frac{1}{2}\left[1-stV\cos2(\alpha-\beta)\right].
\tag{21}
$$

A nontrivial update directly exhibits non-factorizability of the table at the level of description considered. For a fixed context \(x=(\alpha,\beta)\) and an outcome \(t\) of nonzero probability,

$$
P(s\mid t,x)-P(s\mid x)
=\frac{P(s,t\mid x)-P(s\mid x)P(t\mid x)}{P(t\mid x)}.
$$

The left-hand side is nonzero exactly when the numerator is. Thus, information about the distant outcome refines the prediction precisely because the table cannot be reduced to the product of its marginals.

The same identity holds after further conditioning on a variable \(\lambda\). At that level, residual dependence on the distant outcome violates OI, and hence Bell factorization. In contrast, a dependence observed after averaging over \(\lambda\) does not by itself establish this conditional dependence.

In the statistical description of preparation, the uniform marginals give PI, and the nontrivial conditional probabilities exhibit the failure of OI.
In the deterministic extension in \(\eta\), both signs are fixed by \(\eta,\alpha,\beta\), so OI holds. It holds by determinism, because the outcomes can be constructed from, or resolved into, parameters and shared hidden variables. PI fails, however, because the joint sampling rule remains the same: the same table is represented, and its dependence on distant information does not disappear (the synchronization between the two outcomes). The dependence simply moves to the next level of description, into the parameters on which those outcomes are conditioned.
The joint dependence now appears in the response functions: \(d(\alpha,\beta)\) depends on both settings and can change the assigned sign when only the distant setting changes. Appendix D gives an example of PI failing at fixed \(\eta\). This correspondence is established for the chosen sampler. The CHSH violation establishes the obstruction to factorization for the family of settings, independently of this choice of representation.

This probability is generally neither 0 nor 1. For the singlet and identical orientations, it gives certain anticorrelation; at a 45° difference, it remains 1/2. Additional information therefore permits a more precise prediction when the context is correlated, not universal knowledge of an individual outcome.

The change from (20) to (21) is a conditioning operation. It is not, in itself, evidence of an intervention by Bob on Alice's field. In the model, absence of field modification is verified separately by (1). The joint table and its CHSH value are defined before that information is received: conditioning creates neither the correlation nor its violation of the inequality.

The marginals alone erase the information carried by correlations. Data from both branches must be compared to recover that information. The relation is therefore undetectable in the local sign frequency alone for this family, but is accessible through joint statistics. The complete table is calculated from the model and both settings; a single distant outcome serves to condition a prediction, not to estimate the entire table empirically. Program v50 illustrates this change in accessible information. Removing the distant outcome or parameter leads to the marginal by summation. To do so, in the corresponding numerical audit, we simply replace that information with an assumed uniform distribution representing our ignorance.

This distinction between a state of knowledge and physical change connects with concerns found in the QBism of Fuchs, Mermin and Schack [9] and in Rovelli's relational quantum mechanics [10]. These approaches differ: QBism emphasizes an agent's personal probabilities; the relational approach situates states and facts relative to physical systems. The Bayes rule used here is ordinary, does not depend on adopting either interpretation, and does not suffice to identify our model with them.

A weather analogy makes this last point intuitive. An observer seeks to predict the local weather. They receive the atmospheric pressure in a neighboring city from a friend, then revise their forecast. Distant information enters the calculation; it does not act on the sky when the message is received. This analogy highlights the distinction between inference and intervention. By itself, it does not reproduce a family of CHSH-violating correlations, and Bell does not claim that a forecasting calculation acts on the phenomenon. Here, absence of feedback rests on the field equations, while the correlation structure is calculated within law (18).

## 5. Ideal validation and extension to N branches

### 5.1. The singlet and the Tsirelson bound

The reference state is:

$$
|\Psi^-\rangle=\frac{|HV\rangle-|VH\rangle}{\sqrt{2}}.
\tag{22}
$$

At δ = 0, in any pair of real or complex orthonormal bases, the quantum amplitude A_st satisfies:

$$
\langle F_sG_t\rangle_z=-\sqrt{2}\,\mathcal A_{st},\qquad
C_{st}=2|\mathcal A_{st}|^2,\qquad T_C=P_{\Psi^-}.
\tag{23}
$$

The singlet is invariant under a common SU(2) rotation. Its reproduction is therefore not limited to linear analyzers. For the latter, with Δ = α − β, the explicit table is:

| T_C = singlet P | Bob + | Bob − |
|---|---|---|
| Alice + | sin²Δ / 2 | cos²Δ / 2 |
| Alice − | cos²Δ / 2 | sin²Δ / 2 |

The correlator and CHSH combination are:

$$
E_C(\alpha,\beta)=\sum_{s,t}st\,T_C(s,t\mid\alpha,\beta)
=-V\cos2(\alpha-\beta),
\tag{24}
$$

$$
S_C=|E_{00}+E_{01}+E_{10}-E_{11}|=2\sqrt{2}\,V.
\tag{25}
$$

Alice's angles 0° and 45°, and Bob's 22.5° and −22.5°, attain this maximum. At c = 1, it is 2√2, the Tsirelson bound for CHSH [11]. In the original family, violation begins at c > √2 − 1. This is the CHSH value of the reconstructed table; under (18), it becomes that of the postulated outcome law. This calculation does not provide an actual detection experiment.

### 5.2. Explicit construction for N two-mode systems

A tensor extension is possible, but the covariance of two intensities does not automatically become a multipartite statistic. We give a construction valid for every N ≥ 2 and every normalized pure state of N qubits:

$$
|\psi\rangle=\sum_{i_1,\ldots,i_N=0}^{1}
\psi_{i_1\cdots i_N}|i_1\cdots i_N\rangle,\qquad
\sum_{i_1,\ldots,i_N}|\psi_{i_1\cdots i_N}|^2=1.
\tag{26}
$$

Prepare N−1 independent complex Gaussian vectors z^(j), each with two components and identity covariance. The N fields are defined at the source by:

$$
E_j=z^{(j)}\ (j<N),\qquad
E_{N,k}=-\sqrt{2}\sum_{i_1,\ldots,i_{N-1}}
\psi_{i_1\cdots i_{N-1}k}\prod_{j=1}^{N-1}z_{i_j}^{(j)*}.
\tag{27}
$$

Each branch is then projected onto its local basis, F_j,s = u_j,s† E_j. All coefficients of ψ are fixed before the bases are chosen. Each field therefore satisfies the analogue of (1)-(3). The last branch is singled out to construct the source, but the target table does not depend on this construction convention.

Define the collective amplitude moment:

$$
M_{s_1\cdots s_N}=\left\langle\prod_{j=1}^{N}F_{j,s_j}\right\rangle_z
=-\sqrt{2}\,\langle u_{1,s_1}\otimes\cdots\otimes u_{N,s_N}|\psi\rangle.
\tag{28}
$$

The identity follows from independence of the z^(j) and the average contraction of z_i z_k* to δ_ik, once per branch. Appendix F develops it. The new readout table is:

$$
T_N(s_1,\ldots,s_N)=\frac{|M_{s_1\cdots s_N}|^2}{2}
=|\langle u_{1,s_1}\otimes\cdots\otimes u_{N,s_N}|\psi\rangle|^2.
\tag{29}
$$

The sum equals 1 by completeness of the bases. For N = 2 and ψ equal to the pair's phase state, (27) recovers (9) exactly. For this Gaussian pair, (15) relates the squared moment to the intensity covariance. For N > 2, the last field is generally polynomial and non-Gaussian; **T_N is a new collective statistic**, not the original covariance renamed. Measuring it requires access to phases and an Nth-order moment, with compatible phase references.

For a mixture of preparations p_r, ψ_r, conditioning on r must be retained, and one must set:

$$
\rho=\sum_r p_r|\psi_r\rangle\langle\psi_r|,\qquad
T_N=\sum_r p_r\frac{|M^{(r)}|^2}{2}.
\tag{30}
$$

The square of the average of the M^(r) would generally give a different law, sometimes not even normalized. The preparation label, or access to equivalent conditional statistics, is an additional resource in this representation. The fields do not necessarily have equal power realization by realization; only their mean power equals 2 in the general construction.

This construction represents any given state \(\psi\) through a field source and the same form of readout rule. Constructing a hidden variable carrying the preparation is precisely its role. For \(N=2\), it contains pair (9); for \(N>2\), the general coefficients in (26) enter (27) explicitly. Relaxation (12), which evolves only one pair phase, does not by itself establish dynamics producing all these tensors. The proved result is identity (28)-(29), independently of how the construction was discovered.

### 5.3. Multipartite marginalization and the GHZ example

No-signaling follows from the same completeness as in (20):

$$
\sum_{s_k,\ k\ne j}T_N(s_1,\ldots,s_N)
=\operatorname{Tr}(\rho_j\Pi_{s_j}^{x_j}).
\tag{31}
$$

This marginal does not depend on distant bases. It equals 1/2 in every local basis only if ρ_j = I_2/2. This condition holds for the singlet and for every branch of the GHZ state:

$$
|\mathrm{GHZ}_N\rangle=\frac{|0\rangle^{\otimes N}+|1\rangle^{\otimes N}}{\sqrt{2}}.
\tag{32}
$$

It does not hold for all N-branch states. In the three-branch W state, measurement in the 0/1 basis gives local probabilities 2/3 and 1/3 while still satisfying no-signaling. Local uniformity and no-signaling must therefore not be conflated.

For three-branch GHZ, the moments reconstruct correlators XXX = 1 and XYY = YXY = YYX = −1, hence:

$$
\mathcal M=\langle XXX\rangle-\langle XYY\rangle
-\langle YXY\rangle-\langle YYX\rangle=4.
\tag{33}
$$

The bound for local responses in this Mermin test is 2 [12]. This result validates the multipartite readout on a target different from the singlet. The value 2√2 is a bipartite CHSH bound, not a universal bound on N-party Bell expressions.

## 6. Conclusion

The central result is the explicit existence of a field model whose every branch remains invariant under a change in the distant setting, while its readout law reproduces the singlet exactly and reaches \(S=2\sqrt2\). **Invariance of established fields and non-factorizability of the joint law are mathematically compatible.** In this construction, CHSH violation requires no distant modification of the fields described.

The interpretative proposal is to assess the physical locality of these fields by their invariance. In this explicit sense, **the model is local: no distant setting or readout outcome acts on the fields of the other branch.** The source carries pair coherence, the joint rule associates outcome probabilities with it, and Bayes expresses the additional information provided by a distant datum. This reading postulates no dynamical collapse of the fields.

The construction provides a family of partial entanglement whose concurrence equals \(c\), an isotropic realization of Werner states, local white-mixing noise, and an exact representation of states of \(N\) two-mode systems. Characterizing power fluctuations also identifies non-Gaussian sources reproducing the singlet.

These results connect an explicit wave preparation, its covariances, and a complete measurement law for the scenarios studied. They support a reading of entanglement in which field autonomy and the statistical irreducibility of the pair are described together. The discussion specifies this scope; the outlook situates dynamical extensions without making them part of the main proof.

<!-- page -->

## 7. Discussion: physical scope and contribution

### 7.1. A joint law irreducible under Bell's assumptions

The term “measurement nonlocality” here denotes non-factorizability of the law, without adding transmission to the field dynamics. The readout postulate is complete for assigning the probabilities studied. Simulating it using both settings does not mean that the physical apparatuses must transmit those settings to one another.

In the CHSH-violation regime, Bell's theorem rules out reducing this family to two responses, each using only its own setting and a shared source variable distributed independently of the settings, with the same trial counting [2-4]. This is the precise sense in which the readout is irreducibly joint. The theorem does not rule out every imaginable dynamical description of measurement: it excludes those preserving all these conditions simultaneously. The present model directly adopts the joint law and the invariance of its fields.

Invariance alone does not impose the Tsirelson bound on all conceivable rules. Here, that bound comes from the reconstructed Born structure. The definition of field locality and the form of the readout law are two explicit elements of the proposal.

### 7.2. Where is the state information located?

The number \(2N\) counts the complex field components in one realization. It counts neither the parameters of their joint distribution nor the resources required to prepare it. In (27), the source carries the tensor \(\psi\), generally described by \(2^N\) complex coefficients before normalization and global-phase constraints. The readout rule uses this structure; it is not the only place where that structure resides.

The distinction between structure and observation is thus preserved: through their joint law, a linear number of components per realization can carry a much richer family of correlations. This proves neither a general linear-cost preparation nor an efficient classical algorithm for quantum simulation. Questions concerning BPP and BQP would require specifying the operations, their precision and their cost. The present calculation does not settle them and does not derive the general operation of a quantum processor from pair synchronization alone.

### 7.3. Stochastic optics and the scope of the noise study

The use of complex Gaussian amplitudes, mode projections, and relations between field coherence and intensity coherence establishes a direct mathematical connection with statistical optics [8,13-15]. Reproduction of the singlet in all bases and exact laws under specified perturbations are substantive results of this construction. Their interest does not depend on whether they were sought in advance or discovered during its exploration.

One must specify what each perturbation establishes. The original relaxation gives the anisotropic tensor \(\operatorname{diag}(-V,-c,-V)\). Common isotropization of the source gives Werner, with \(w=(1+2c)/3\). Local isotropic Pauli noise produces white mixing over the full range. Appendix C establishes these three results from the fields; it does not conflate them with the effect of arbitrary phase noise.

Gaussian amplitudes of two modes do not by themselves define spatiotemporal white noise, the vacuum spectrum of stochastic electrodynamics, or a Wigner representation of all states and observables. The physical field, its spectrum, its normalization and its relation to the relevant observables would have to be identified. Moreover, extension (27) generally produces a non-Gaussian last field. The connection with stochastic optics is therefore precise at the level of the tools and identities used; a more complete physical identification remains a possible avenue.

### 7.4. Previous work and candidate contribution

The reconstruction of quantum correlations from classical fields has important precedents. Lee and Thomas [13] implement an optical simulation of Bell-type correlations by processing classical fields. Khrennikov [14] establishes representations of quantum correlations through covariances of quadratic forms of random fields; his Proposition 2 and equation (36) are mathematically close to the present Gaussian calculation. The general possibility of such a connection is therefore not claimed as new.

The candidate contribution of this construction lies in its explicit combination of elements: a source involving conjugation and exchange of two components; a phase parameter linked to integrable relaxation; a complete characterization of the anisotropic family; comparison with its Werner isotropization and local noise; a calculated distinction between raw products and covariances; and a unified analysis of the fields, the joint readout, and the sampler's hidden-variable level. The multipartite polynomial construction also specifies what must change to go beyond a pair. The characterization of radial moments in Appendix H identifies a sufficient condition for reproducing the singlet beyond Gaussian sources. This combination is a result to be compared technically with previous work, not an established claim to historical priority.

Shapiro's discussions of Bell simulation with thermal light [15] make it particularly important to identify the observables actually being processed. Contrast enhanced by background subtraction is not automatically the contrast of a directly recorded coincidence table. Appendix A makes this distinction quantitative rather than merely verbal.

### 7.5. Intensities, fluctuations and the observation postulate

Local intensities vary from realization to realization. Their covariances describe how these fluctuations are related across branches; they are not additional causes that modify the intensities. In the Gaussian source, the entire distribution of either arm remains the same as \(c\) varies: the two port intensities are independent exponential variables with mean 1. Preparation changes their relation to the other arm.

The physical readout hypothesis is precisely that the frequencies of outcome pairs follow \(P=T_C\). It completes the observation model already defined in Section 4, without feedback on the structural model. Microscopic detector dynamics are not a missing condition of this postulate. The calculations simply distinguish the quantities it connects: intensities, covariances and binary outcomes. Appendix A details this distinction, including the fact that \(c=0\) denotes a represented state that is separable but still correlated.

The ideal protocol is specified: preparation independent of the settings, two local analyzers, one outcome per branch, and all pairs counted. An experimental protocol including losses or additional outcomes may be assigned an extended observation rule; tests such as [26] specify those categories. Such an extension does not alter the definition of the ideal scenario studied here.

### 7.6. Distinguishing preparations with an additional measurement

Two preparations can give the same curve in the plane of linear analyzers while predicting different circular-polarization correlations. At \(c=1/2\), the original family has tensor \((-3/4,-1/2,-3/4)\). A Werner state matched to its linear visibility has tensor \((-3/4,-3/4,-3/4)\). The same-sign entries in the common circular basis are \(1/8\) and \(1/16\), respectively.

Discrimination consists in measuring this additional basis: a single linear correlation curve cannot select between the two preparations, whereas their circular-basis predictions differ. This distinguishes anisotropic loss of coherence from an isotropic preparation. Appendix C.7 gives a separate reconstruction of the coherence parameter and added white noise. Calibrating the perturbation independently of the correlations to be explained makes the test more restrictive.

These are Born predictions for the respective states, as are the Werner and GHZ tables represented here. They identify preparations and noise laws without claiming an observed departure from quantum mechanics. Appendix H provides another testable dependence: that of normalized covariances on power fluctuations.

## 8. Outlook: propagation and mechanics with local guidance

Synchronization information remains carried by the joint distribution of the fields. After preparation, preserving this relation does not require continuous exchange between branches. Local amplitudes can thus be transported by three-dimensional fields with causal propagation. If transport multiplies both ports of a branch by the same nonzero deterministic factor, its gain cancels in the normalized covariances; mode transformations can be handled by transforming the analysis bases as well.

A first verified extension takes two random fields satisfying local linear Schrödinger equations. Their moment \(\Psi=-\langle\chi_A\chi_B\rangle/\sqrt2\) obeys exactly the bipartite equation with Hamiltonian \(H_A\otimes I+I\otimes H_B\), without interaction between branches after separation. The modes may have different momenta. A second completion transports the amplitudes through Maxwell fields and formulates relaxation in the source's proper time. It provides explicit causal propagation.

Invariance under a distant setting and propagation speed concern different dependencies: the former concerns the inputs to a branch, the latter its evolution in space and time. The constructions demonstrate their compatibility. Arbitrarily replacing Schrödinger dispersion by bounded-speed propagation does not, by that operation alone, preserve its full spatial dynamics.

The relativistic calculations transform fields, apparatuses and readout bases together [22]. They also examine the physical motion of ideal apparatuses: some gains cancel in the table, whereas unresolved modes can produce a mixture. The formulation can be generalized by specifying the modes and observable; one numerical correction does not apply to every configuration.

A mechanics of particles guided by local fields is also a natural research programme. Any guidance law constructed from an invariant local field and its derivatives inherits that invariance wherever it is defined. One can therefore seek a Bohmian-type mechanics that is local **in the sense of this criterion**, with a joint readout. Work on conditional fields and relativistic completions [23,24] provides comparisons. Extending this framework to more general quantum interactions is a research hypothesis; the separate transport established here is a first step.

The detailed equations, tests and trajectory questions are collected in the [companion outlook note](NOTES.md). Their further development is a separate programme. This article concludes with pair preparation, field invariance and the established entanglement law.

<!-- annexes -->

## Appendix A. Raw table, centered table and visibility

### A.1. Calculating the two normalizations

The raw intensity-product table is G_st. Since each port has mean 1, it satisfies:

$$
G_{st}=\langle I_{A,s}I_{B,t}\rangle=1+C_{st},\qquad
\sum_{s,t}G_{st}=6.
\tag{34}
$$

This sum is also the mean of Q²: Q has mean 2 and variance 2. Raw normalization therefore gives:

$$
T_{\rm raw}(s,t)=\frac{G_{st}}{6}
=\frac{1}{4}\left[1-st\frac{V}{3}\cos2(\alpha-\beta)\right].
\tag{35}
$$

Its visibility is V/3, and its maximum CHSH value is 2√2 V/3. For the singlet, this maximum is approximately 0.943, whereas that of T_C is approximately 2.828. These are the values of two different statistical observables. Their difference comes from centering and normalization, not from Bayesian conditioning on a distant outcome.

| Quantity, at c = 1 and α = β | ++ | +− | −+ | −− |
|---|---|---|---|---|
| Mean products G | 1 | 2 | 2 | 1 |
| Covariances C | 0 | 1 | 1 | 0 |
| Raw table G / 6 | 1/6 | 1/3 | 1/3 | 1/6 |
| Centered table C / 2 | 0 | 1/2 | 1/2 | 0 |

For U, the uniform four-entry table, the exact relation is:

$$
T_{\rm raw}=\frac{1}{3}T_C+\frac{2}{3}U,\qquad
T_C=3T_{\rm raw}-2U,\qquad U_{st}=\frac{1}{4}.
\tag{36}
$$

The inverse transformation subtracts a background. It is not a stochastic transformation of binary outcomes with all coefficients positive. One therefore cannot invoke the violation in T_C as a violation in raw counts without specifying the measurement protocol. T_raw is itself a normalized intensity table; identifying it with click probabilities would still depend on a photodetection model.

### A.2. Why the background matters

The unit background in each entry comes from the product of the local means. It remains when an entry's covariance vanishes. For α = β at the singlet, opposite-port intensities are equal realization by realization, but the same-sign port intensities can both be positive. The centered table isolates shared fluctuations; it does not assert that same-sign raw port products vanish identically.

At c = 0 and α = β, T_C is 1/8 in same-sign entries and 3/8 in opposite-sign entries. The source therefore retains relations without phase locking. For two genuinely independent sources, all cross-covariances would vanish and normalization by C / sum(C) would be undefined. The uniform represented state can be obtained through another preparation, including the noise in Appendix C, without making the fields themselves independent.

### A.3. What a fluctuation covariance measures

For a complex amplitude \(F\), with \(\mu=\langle F\rangle\),

$$
\langle|F|^2\rangle
=|\mu|^2+\operatorname{Var}_{\mathbb C}(F).
$$

In our centered source, mean intensity therefore equals the amplitude's complex variance. This local variance differs from the covariance of two intensities, which is a fourth-order moment of the amplitudes:

$$
C_{st}=\left\langle
(I_{A,s}-\langle I_{A,s}\rangle)
(I_{B,t}-\langle I_{B,t}\rangle)\right\rangle.
$$

Averaging retains the correlated contributions of the fluctuations. It neither acts on the realizations nor creates their synchronization. Two lists can have the same individual distributions and different pairings; their covariances then change without any change in those distributions.

At \(c=0\) and \(\alpha=\beta\), the covariances are \((1/4,3/4,3/4,1/4)\) and the normalized table is \((1/8,3/8,3/8,1/8)\), in the order \(++,+-,-+,--\). The shared power still gives \(\sum C_{st}=\operatorname{Var}(Q)=2\). Loss of locking therefore does not mean independence of the fields. If all cross-covariances vanished in another preparation, this quotient would no longer define a probability law.

### A.4. Two distinct classical references

The initial half-amplitude is obtained with opposite linear polarizations of uniformly distributed common orientation and Malus responses that are independent at fixed source:

$$
E_{\rm M}(\alpha,\beta)
=-\frac1\pi\int_0^\pi
\cos2(\alpha-\phi)\cos2(\beta-\phi)\,d\phi
=-\frac12\cos2(\alpha-\beta).
$$

This table equals \(T_C\) at \(c=0\). This is an equality of probability laws for two different constructions, not a disappearance of our source's covariances.

On the perfectly synchronized complex source, another local readout consists in sampling each sign with probabilities \(I_{A,s}/Q\) and \(I_{B,t}/Q\), using random variables independent conditional on the fields. It gives

$$
P_{I/Q}(s,t)=\frac14\left[1-\frac{st}{3}\cos2(\alpha-\beta)\right].
$$

The factor \(1/3\) comes from isotropy over complex polarizations, which include elliptical polarizations. The preceding factor \(1/2\) comes from averaging only over linear orientations. At \(c=1\), \(P_{I/Q}\) coincides with the raw table in (35), whereas the stipulated readout \(P=T_C\) has unit contrast. This comparison explains the historical simulator's curves; it does not replace the adopted postulate with the \(I/Q\) readout.

## Appendix B. Gaussian calculation, relaxation and complex bases

### B.1. Contraction at fixed preparation

Set a = α − Φ and b = β − Φ. The contraction of the + ports is:

$$
\langle F_+G_+\rangle_z
=\sin a\cos b\,e^{i\delta/2}-\cos a\sin b\,e^{-i\delta/2}.
\tag{37}
$$

The moment with G_+* vanishes by circularity. The squared modulus of (37), together with port changes, gives:

$$
C_{st}^{(\delta,\Phi)}=\frac{1}{2}\left[1-st\left(
\cos2a\cos2b+\cos\delta\sin2a\sin2b\right)\right].
\tag{38}
$$

Averaging each of the two trigonometric products over Φ gives cos 2(α−β)/2. Independence of δ and Φ then replaces cos δ by c. Since the conditional mean intensities remain 1, the law of total covariance gives (16) exactly, with no additional term. The sum of covariances is also the variance of Q, equal to 2.

### B.2. Integrating the relaxation

Except at the unstable point δ(0) = π, which has measure zero, the substitution x = tan(δ/2) transforms (12) into exponential decay:

$$
\tan\frac{\delta(T)}{2}=e^{-\kappa T}\tan\frac{\delta(0)}{2}.
\tag{39}
$$

For a uniform initial phase, x(0) has the Cauchy density 1/[π(1+x²)]. Setting r = exp(−κT) gives:

$$
c(T)=\frac{1}{\pi}\int_{-\infty}^{\infty}
\frac{1-r^2x^2}{(1+r^2x^2)(1+x^2)}\,dx
=\frac{1-r}{1+r}=\tanh\frac{\kappa T}{2}.
\tag{40}
$$

The distribution is symmetric, so the mean of sin δ vanishes. Other phase distributions with the same c give the same table for linear analyzers under the retained assumptions. The particular time law (40), however, depends on uniform initialization and the chosen dynamics.

### B.3. Associated state in all bases

At fixed δ and Φ, define:

$$
|\psi_{\delta,\Phi}\rangle=[R(\Phi)\otimes R(\Phi)]
\frac{e^{-i\delta/2}|HV\rangle-e^{i\delta/2}|VH\rangle}{\sqrt{2}}.
\tag{41}
$$

For any pair of complex bases, the amplitude of this state is −⟨F_s G_t⟩_z/√2. T_C is therefore the average of the squared moduli of these conditional amplitudes. With the symmetric preparation considered, the mean state ρ_c is diagonal in the Bell basis:

| Bell state | Ψ− | Ψ+ | Φ− | Φ+ |
|---|---|---|---|---|
| Weight in ρ_c | (1+c)/2 | (1−c)/4 | (1−c)/4 | 0 |

Here Ψ± = (HV ± VH)/√2 and Φ± = (HH ± VV)/√2. The reduced states are I_2/2. The correlation tensor, in Pauli-matrix order X,Y,Z, is:

$$
\mathsf{T}_{ij}=\operatorname{Tr}(\rho_c\,\sigma_i\otimes\sigma_j),\qquad
\mathsf{T}=\operatorname{diag}(-V,-c,-V).
\tag{42}
$$

Linear measurements explore the XZ plane; circular polarizations provide access to Y. Concurrence and the maximum CHSH value over all bases are, by the usual criteria [16,17]:

$$
\mathcal C(\rho_c)=c,\qquad S_{\max}(\rho_c)=2\sqrt{2}\,V.
\tag{43}
$$

The first equality follows from the largest Bell weight, (1+c)/2. The second follows from the two largest eigenvalues of T transposed times T, both equal to V² since V ≥ c. At c = 0, the represented state is separable, but the XX and ZZ correlations are still −1/2. Separability is not statistical independence.

## Appendix C. Incomplete relaxation, Werner states and white noise

### C.1. The Werner family and its properties

For two qubits, we use the convention:

$$
\rho_W(w)=w|\Psi^-\rangle\langle\Psi^-|+(1-w)\frac{I_4}{4},
\qquad 0\leq w\leq1.
\tag{44}
$$

This subfamily of Werner states [18] has tensor −w I_3, uniform marginals and full covariance under common rotations. Its white-noise parameter ε is defined by w = 1−ε. The designation “Werner” concerns the state in every basis, not merely a correlation curve in one plane.

The original preparation is generally not Werner: (42) gives −c along Y, versus −V along X and Z. At c = 1/2, its tensor is (−3/4,−1/2,−3/4), whereas the Werner state mimicking its linear measurements has all three components equal to −3/4. In the common circular basis, the same-sign probabilities are 1/8 and 1/16, respectively. The numerical companion checks this difference. The two states coincide at the singlet, c = 1.

### C.2. Obtaining Werner states through isotropic preparation

One specific modification suffices: replace the common real rotation R(Φ) by a common rotation U sampled uniformly from SU(2), at the source and independently of the settings. The collective mixture is:

$$
\mathcal W(\rho)=\int dU\,(U\otimes U)\rho(U^\dagger\otimes U^\dagger)
=F P_-+\frac{1-F}{3}(I_4-P_-).
\tag{45}
$$

P_- is the singlet projector and F its initial population. The collective rotation preserves this subspace and distributes the population uniformly within the triplet subspace. For the phase state, F = mean of cos²(δ/2) = (1+c)/2. Identification with (44) gives:

$$
w_{\rm rel}(c)=\frac{4F-1}{3}=\frac{1+2c}{3},\qquad
\epsilon_{\rm rel}(c)=\frac{2(1-c)}{3}.
\tag{46}
$$

For these moments, the same mixture is obtained by the finite average over the 24 rotations of the single-qubit Clifford group used in the verifier. This discretization is exact for operation (45); it is not a universal substitute for every higher-order Haar integral.

The covariance property remains valid: at fixed preparation U,δ, the source is Gaussian, each port mean is 1, and the covariance is the squared modulus of the conditional amplitude. Averaging the covariances therefore gives the Born law of mixture (45). This changes the source distribution; it does not arbitrarily replace the probabilities after calculation.

A precise result follows: **relaxation with isotropization naturally produces a Werner law over the interval w from 1/3 to 1**. It does not, however, produce the entire noise interval ε from 0 to 1. At T = 0, c = 0, w = 1/3 and ε = 2/3. The table is not uniform. The uniform term appears in the Werner decomposition; preparation without relaxation is not itself a completely white state.

### C.3. Source noise realizing the entire ε range

To produce complete white mixing, we add a specified local perturbation on Bob's side. At each preparation, one of the matrices I,X,Y,Z is applied to Bob's field with probabilities:

$$
p_I=1-\frac{3\epsilon}{4},\qquad
p_X=p_Y=p_Z=\frac{\epsilon}{4}.
\tag{47}
$$

These operations are unitary, preserve power in each realization and depend on no measurement setting. Their average action on a qubit operator is the depolarizing channel:

$$
\mathcal D_\epsilon(\tau)
=\sum_{\mu=0}^{3}p_\mu\sigma_\mu\tau\sigma_\mu
=(1-\epsilon)\tau+\epsilon\operatorname{Tr}(\tau)\frac{I_2}{2}.
\tag{48}
$$

For a pair state whose Alice marginal is I_2/2, acting on Bob gives (1−ε)ρ + ε I_4/4. Starting from the singlet, the measurement rule is exactly:

$$
P_{\rm noisy}(s,t\mid\alpha,\beta)
=(1-\epsilon)P_{\rm ideal}(s,t\mid\alpha,\beta)+\frac{\epsilon}{4}.
\tag{49}
$$

This formula holds for all local bases. In the fields, we average the covariances conditional on the four operations; since the mean intensities remain 1, the same linear mixture follows without an unwanted additional term. Noise can act at the source before separation, or as a local perturbation on Bob after separation. In the latter case, it changes his local field but does not make Alice's field depend on Bob's setting.

If isotropic relaxation and additional noise are combined, ε must be distinguished from the noise already represented by ε_rel. The final weight is:

$$
w_{\rm eff}(T,\epsilon)=(1-\epsilon)\frac{1+2\tanh(\kappa T/2)}{3},
\qquad \epsilon_{\rm total}=1-w_{\rm eff}.
\tag{50}
$$

At ε = 1, the represented state is I_4/4 and every entry is 1/4. The fields may nevertheless retain their shared power Q: independence in the represented binary table does not imply independence of all classical source variables.

### C.4. A temporal noise law under an explicit assumption

Noise can be given stochastic dynamics: independent X,Y,Z jumps each occur at rate γ/4 on Bob. The local-channel generator is:

$$
\frac{d\tau}{dt}=\frac{\gamma}{4}\sum_{k=1}^{3}(\sigma_k\tau\sigma_k-\tau).
\tag{51}
$$

For a trace-1 state, the traceless part decays at rate γ. After a noise duration τ, the attenuation is exp(−γτ), and:

$$
w(T,\tau)=\frac{1+2\tanh(\kappa T/2)}{3}\,e^{-\gamma\tau},
\qquad \epsilon(\tau)=1-e^{-\gamma\tau}.
\tag{52}
$$

Here T describes preparation and τ a subsequent noise stage; these times must not be conflated. Equation (52) does not, without modification, describe simultaneous competition between the two processes. The temporal model links two specified stages under the same readout law. Identifying κ and γ with measured physical parameters would allow these durations to be compared with the entanglement-creation and decoherence times of a particular device.

Moreover, simple phase noise about one axis is not equivalent to isotropic noise (48). It generally preserves privileged correlations along that axis. The form of the noise, not just its amount, determines whether the family remains Werner.

### C.5. Thresholds and the meaning of “halfway through relaxation”

For family (44), the exact expressions are:

$$
S_{\max}=2\sqrt{2}\,w,\qquad
\mathcal C=\max\!\left(0,\frac{3w-1}{2}\right).
\tag{53}
$$

Separability occurs for w ≤ 1/3. Absence of CHSH violation occurs for w ≤ 1/√2. Between these thresholds, the represented state is entangled without violating CHSH. The expression “classical regime S ≤ 2” must therefore be understood only as “a regime without CHSH violation in this test”; it does not prove a local representation for all measurements or scenarios.

For isotropic relaxation without added noise, concurrence equals c and the CHSH threshold is:

$$
c>c_* =\frac{3/\sqrt{2}-1}{2},\qquad
\kappa T>2\operatorname{artanh}(c_*).
\tag{54}
$$

Numerically, c_* is approximately 0.561. For the original preparation, the threshold is approximately 0.414. The following table shows the effect of the preparation choice at equal coherence:

| c | κT | Original V | Isotropic w | Original S | Isotropic S |
|---|---|---|---|---|---|
| 0 | 0 | 1/2 | 1/3 | 1.414 | 0.943 |
| 1/2 | ln 3 | 3/4 | 2/3 | 2.121 | 1.886 |
| 1 | infinite limit | 1 | 1 | 2.828 | 2.828 |

The expression “50% represented entanglement” can mean precisely \(c=1/2\) in the families without added noise, since their concurrence equals \(c\). It does not mean half the time needed for perfect locking, which is asymptotic. If c = 1/2 is meant, then κT = ln 3. This gives ε_rel = 1/3 in the isotropic variant, not ε = 1/2. If ε_rel = 1/2 is meant, then c = 1/4. These conventions must be stated before interpreting an interruption of preparation.

![Werner noise and conditioning.](figures/werner_bayes.png)

*Figure 2. Left: white noise added to the singlet. The CHSH boundary is crossed at ε = 1−1/√2; separability begins only at ε = 2/3. The colored regions distinguish CHSH violation, entanglement without CHSH violation, and separability. Right: receiving B = − refines Alice's prediction according to the angular difference and weight w. Without that distant outcome, the marginal remains 1/2 on every curve.*

### C.6. The parameter c as a degree of represented entanglement

The parameter \(c=\langle\cos\delta\rangle\) is a phase order parameter of the symmetric preparation. For \(0\le c\le1\), it is also the weight of an exact interpolation between two fixed states:

$$
\rho_c=cP_-+(1-c)\rho_0,\qquad
\rho_{\rm iso}(c)=cP_-+(1-c)\rho_W(1/3).
$$

Here \(\rho_0\) is the state of the original preparation at \(c=0\), with Bell weights \((1/2,1/4,1/4,0)\). Both starting states are separable but correlated. Their largest Bell weights give, using concurrence [16],

$$
\mathcal C(\rho_c)=\mathcal C(\rho_{\rm iso}(c))=c.
$$

In these families, calling \(c\) a degree of entanglement is therefore exact provided the measure used is named. The convex decomposition does not mean that each realization is intrinsically labeled “entangled” with probability \(c\). Here entanglement is a property of the state represented by the ensemble and its readout law.

This identification depends on preparation. After additional isotropic noise of weight \(\epsilon\), the concurrence of the isotropic variant becomes

$$
\mathcal C_{\rm eff}
=\max\!\left(0,\frac{(1-\epsilon)(1+2c)-1}{2}\right).
$$

Appendix H gives another reason to specify the domain: modified radial fluctuations can reduce represented entanglement even when the phase is perfectly locked. The proposed link between \(c\) and synchronized bouncing is a possible physical interpretation of the internal phase; the mechanical dynamics of bouncing are not derived from the table identities.

### C.7. Separating coherence and isotropic noise

Consider the original family, before common isotropization, with added white noise of weight \(1-r\):

$$
\rho_{r,c}=r\rho_c+(1-r)I_4/4,\qquad 0\le r,c\le1.
$$

The observed linear visibility is \(V_{\rm obs}=r(1+c)/2\), whereas the circular correlator is \(Y=\langle\sigma_y\otimes\sigma_y\rangle=-rc\). If \(r>0\), the two measurements give

$$
r=2V_{\rm obs}+Y,\qquad c=-Y/r.
$$

For \(r=0\), the state is white and \(c\) is no longer identifiable. Values incompatible with the stated intervals, or with the other tensor components, falsify this restricted family. This reconstruction distinguishes two parameters that the linear curve alone conflates; independent calibration of phase or noise can then test their physical interpretation.

### C.8. Known phase shift and phase dispersion

The symmetric choice \(c=\langle\cos\delta\rangle\) must not lead to conflating a deterministic phase with its dispersion. Before the orientation average, set \(q=\langle e^{i\delta}\rangle\). A fixed phase gives \(|q|=1\), even if \(\operatorname{Re}q=0\); dispersion can reduce \(|q|\). For a centered Gaussian phase of variance \(\sigma_\delta^2\), \(q=e^{-\sigma_\delta^2/2}\).

At fixed preparation axis, the concurrence of the mean phase state is \(|q|\). After the model's uniform common rotation, the imaginary part is erased; for \(0\le\operatorname{Re}q\le1\), one recovers the family with concurrence \(c=\operatorname{Re}q\). A fixed phase, a dispersed phase and a forgotten preparation frame are therefore distinct operations. The equalities \(\mathcal C=c\) in C.6 concern the preparation and averages specified there.

## Appendix D. Hidden variables, PI, OI and phase η

### D.1. Cyclic sampling of the linear-basis table

By circularity, η = Arg(z_H) modulo π is uniform on [0,π), independently of the settings. The point z_H = 0 has probability zero. For the original family, set:

$$
q=\frac{1-V\cos2(\alpha-\beta)}{2},\qquad d=\frac{\pi q}{2}.
\tag{55}
$$

The function σ equals +1 on the interval [−π/2,π/2) modulo 2π and −1 elsewhere. The simulated signs are:

$$
A_{\rm sim}=\sigma(2\eta+d),\qquad
B_{\rm sim}=-\sigma(2\eta-d).
\tag{56}
$$

The arc lengths give q/2 for ++ and −−, and (1−q)/2 for +− and −+. Averaging over η therefore reproduces (17) exactly. Here the cyclic sampler is restricted to linear analyzers; for a general complex-basis or multipartite table, the companion separately uses joint sampling by cumulative probabilities.

For the linear-basis Werner family, V is replaced by w in (55). The arc proof is unchanged. None of these calculations modifies the prepared fields.

### D.2. At fixed phase: OI satisfied, PI violated

Take a hidden-variable description including η and the preparation parameter. Both outputs in (56) are then deterministic:

$$
P(s,t\mid\alpha,\beta,\eta)
=\mathbf{1}_{s=A_{\rm sim}(\alpha,\beta,\eta)}
\mathbf{1}_{t=B_{\rm sim}(\alpha,\beta,\eta)}.
\tag{57}
$$

The product of their conditional marginals is identical to (57): OI is satisfied. But each output uses d, hence both settings: PI is violated. For example, at the singlet, take α = 0 and η = π/6. If β = 0, d = 0 and Alice's outcome is +1. If β = π/2, d = π/2 and Alice's outcome is −1, although Alice's field and setting have not changed. This counterexample directly exhibits the distinction between field invariance and parameter independence of the outputs.

The deterministic calculation factorizes when the full settings are fixed, but not according to local data alone:

$$
P(s,t\mid\alpha,\beta,\eta)
=P(s\mid\alpha,\beta,\eta)P(t\mid\alpha,\beta,\eta).
\tag{58}
$$

Equations (58) and (6) must not be conflated. At complete λ_ch, η is already determined by z_H; the same conclusion holds. Uniformity of η after averaging guarantees the marginals without removing the individual realization's dependence on the distant setting. Comparing simulated signs for two contexts is a calculation of two possible readouts; it does not rewrite an already recorded outcome. Likewise, receiving distant information updates a prediction without modifying the event log.

### D.3. Coarser description: PI satisfied, OI generally violated

If the retained description is only the statistical preparation state and P = T_C is adopted directly as a probability kernel, the marginals are 1/2 for all settings: PI holds at this descriptive level. The joint table is generally not the product 1/4: OI fails in correlated contexts.

This does not give two contradictory diagnoses. The conditioning information is different. A complete description and an averaged description do not have the same conditional-independence properties. In particular, it would be incorrect to attribute simultaneously to the complete deterministic sampler both the PI of the averaged kernel and the OI of its deterministic outputs.

Sampling proves the existence of a joint generator of the table. It does not transform a rule using both settings into two local responses. The diagnosis at fixed η concerns this deterministic extension; it does not mean that the primitive postulate physically transmits settings between detectors. The two descriptions remain distinct, and neither provides a refutation of Bell.

## Appendix E. Families of tables and lost information

In a family of binary laws with balanced marginals, each context is described by a number p between 0 and 1:

$$
P(+,+)=P(-,-)=\frac{1-p}{2},\qquad
P(+,-)=P(-,+)=\frac{p}{2}.
\tag{59}
$$

The function p can depend on both settings. For table (17), p = [1+V cos 2(α−β)]/2. Let C_½ denote the set of these families on a fixed set of settings. Its subfamily L_½ admits the same source and local responses for all those settings:

$$
P(s,t\mid\alpha,\beta)=\int d\lambda\,\rho(\lambda)
P_A(s\mid\alpha,\lambda)P_B(t\mid\beta,\lambda).
\tag{60}
$$

The inclusion is strict whenever the settings allow a Bell violation:

$$
\mathcal L_{1/2}\subsetneq\mathcal C_{1/2}.
\tag{61}
$$

In the scenario with two settings and two outcomes per branch, compatibility of the marginals and the full set of CHSH inequalities characterize this representation [19]. An isolated context can always be encoded in a shared variable; the constraint concerns compatibility across contexts.

Alice's two conditional probabilities are p and 1−p, whereas their average is:

$$
P(A=+1\mid\alpha,\beta)=\frac{p}{2}+\frac{1-p}{2}=\frac{1}{2}.
\tag{62}
$$

Local families and some nonlocal families therefore have the same marginal image. Marginalization loses information about the relation, but Bell is not restricted to that image: his inequality concerns precisely the joint correlations. General tables in C_½ can also exceed quantum correlations; their local uniformity alone does not explain the bound 2√2.

## Appendix F. Proof and scope of the multipartite extension

### F.1. Moment contraction

Expanding the N projections in (27), each term in the mean product contains, for j < N, a variable z from F_j and its conjugate in E_N. Independence between preparatory branches gives:

$$
\left\langle\prod_{j=1}^{N-1}z_{\ell_j}^{(j)}z_{i_j}^{(j)*}\right\rangle
=\prod_{j=1}^{N-1}\delta_{\ell_j i_j}.
\tag{63}
$$

The sums over indices ℓ_j contract. What remains is −√2 times the contraction of ψ with the N conjugated local vectors, namely (28). This proof holds for arbitrary complex bases and does not rely on a numerical approximation. Finite variances suffice for this contraction; Gaussian z variables are a source choice consistent with the initial pair.

Orthogonality of Gaussian products also gives:

$$
\left\langle\|E_N\|^2\right\rangle
=2\sum_{i_1,\ldots,i_N}|\psi_{i_1\cdots i_N}|^2=2.
\tag{64}
$$

The first N−1 branches have the same mean power. This does not prove instantaneous equality of powers, which is a feature of the initial pair. The general model must be assessed as a different source constructed to carry a given tensor.

### F.2. What the proof adds and what it does not preserve

The construction preserves source independence from the settings, local projections and an exact identity with Born after collective processing. It adds a polynomial field of order N−1, an amplitude moment of order N and, for mixtures, a preparation-conditioned readout. In particular, a simple product of N jointly Gaussian centered fields would have zero mean for odd N; the pair mechanism therefore could not be extrapolated without specifying these changes.

The general law T_N is independent of the decomposition of a given operator ρ, since (30) recovers its Born law. The proposed classical procedure nevertheless uses a decomposition and its conditional moments to calculate it. It does not establish that an unconditioned measurement on the mixed fields alone automatically performs the same operation.

Finally, table outcomes can be simulated on a computer that has access to all the bases. This is possible for any known finite distribution. The specific interest of (27)-(29) is the representation of the amplitude through an explicit field source and moment; joint sampling is not an independent proof of field invariance. That invariance is checked from the dependencies in (27) and the local projections.

## Appendix G. Situating the criterion in the historical debate

The 1935 EPR article [1] questions the completeness of the quantum description. The often-quoted formulation about the independence of a system's real situation from what is done to a spatially separated system comes from Einstein's 1949 *Autobiographical Notes*, discussed notably in [5-7,20]. We use it as a conceptual point of comparison without attributing to it a unique technical definition of PI, OI or factorizability.

Wiseman [5] and Wiseman–Cavalcanti [6] distinguish several formulations and readings of Bell's theorems. Norsen [7,20] disputes some of these readings and defends the role of Bell local causality. These references document disagreement over the translation of physical principles, not a unanimously accepted classification in which our criterion is already an identified case.

Our formulation is as follows: **if the fields \(L_A,L_B\) are the chosen physical quantities, their invariance directly expresses, for those quantities, the intuition that a distant operation does not modify their real situation**. This proximity motivates the choice of criterion. General equivalence with Einstein's entire position would require specifying the complete ontology and what a distant operation encompasses. It does not follow from the similarity of the formulations alone.

Likewise, “parameter independence of the fields” would be a descriptive shorthand for (1)-(2), not the usual PI (4) concerning outcome probabilities. The distinction from factorizability is justified here by the mathematical objects compared and the example in Appendix D, rather than by a terminological identification. The term “local model” must therefore be accompanied by the chosen criterion: locality of the fields in the sense of invariance, with non-factorizable joint readout.

## Appendix H. Power fluctuations and non-Gaussian sources

### H.1. An isotropic family at perfect synchronization

Retain \(E_B=J E_A^*\), with \(J=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)\), and set \(E_A=\sqrt Q\,u\). The complex vector \(u\) is uniform on the unit sphere of \(\mathbb C^2\), independently of \(Q\ge0\). Fix \(\langle Q\rangle=2\) and denote the assumed finite second moment by \(m_2=\langle Q^2\rangle\). Isotropy gives:

$$
\langle z_i z_j^*\rangle=\delta_{ij},\qquad
\langle z_i z_j^*z_k z_l^*\rangle
=a(\delta_{ij}\delta_{kl}+\delta_{il}\delta_{kj}),
\qquad a=\frac{m_2}{6}.
\tag{65}
$$

For any pair of complex orthonormal bases, the covariance becomes

$$
C_{st}=(a-1)+2aP_{\Psi^-}(s,t),\qquad
\sum_{s,t}C_{st}=m_2-4=\operatorname{Var}(Q).
\tag{66}
$$

The additional term comes from the source's radial fluctuations. The initial Gaussian case has \(m_2=6\), hence \(a=1\), and recovers \(C_{st}=2P_{\Psi^-}(s,t)\).

### H.2. Positivity and the family of tables

Variance requires \(m_2\ge4\). At \(m_2=4\), power is constant, the sum of covariances vanishes and their normalization is undefined. For \(4<m_2<6\), some covariances are negative: same-sign entries in identical bases are \(a-1<0\). The prescription \(P=T_C\) then fails to define a probability law for all bases.

For \(m_2\ge6\), all covariances are nonnegative and:

$$
T_C=P_{\rho_W(w_R)},\qquad
w_R=\frac{m_2}{3(m_2-4)},\qquad
S_{\max}=2\sqrt2\,w_R.
\tag{67}
$$

The table is Werner in every basis. For \(m_2=6,8,12\), the visibilities are \(1,2/3,1/2\), respectively, despite perfect phase synchronization in all three cases. Values obtained by formally extending the formula into the region of negative covariances are not predictions of additional physical correlations.

### H.3. Gaussianity is sufficient but not necessary

Take \(Q=1\) with probability \(2/3\), and \(Q=4\) with probability \(1/3\), still independently of the isotropic direction \(u\). Then \(\langle Q\rangle=2\), \(m_2=6\), and the field distribution is non-Gaussian. It nevertheless reproduces the singlet exactly through the same covariances. Any other independent radial law with these two moments does so as well.

This result separates the roles of isotropy, component coupling and intensity fluctuations. A random source can satisfy the conditions without being Gaussian; a perfectly synchronized source can fail to satisfy them. The companion checks (65)-(67) by quadrature, using complex bases and several power distributions.

## Appendix I. Numerical checks and reproducibility

The companion comprises the entire end folder, not only Bell_test_50.py. The [entry guide](README.md) lists commands and their scope. The historical simulator covers the pair, its covariances and cyclic readout; multipartite extensions, noise and spatial checks use the supplementary modules listed below. code/model.py defines fields, comparison states, isotropization, Pauli noise and the N construction. code/verify.py compares field moments calculated by quadrature with independent Born calculations. Gaussian nodes integrate the relevant polynomials exactly; the remaining discrepancies come from numerical arithmetic. Born provides the reference target, whereas the field calculation proceeds through Gaussian variables and their projections.

The report reports/verification.json records 5,980 assertions, complex bases, GHZ and W states, and random pure states for N = 2, 3, 4 and 5. The largest discrepancy in the exact checks is approximately 1.2 × 10⁻¹². It includes counterexamples: the difference between the original family and Werner in the circular basis; the unbalanced W marginal; and the error caused by squaring the mean for a mixture. A separate Monte Carlo check with 160,000 realizations finds a maximum discrepancy of approximately 0.009 in covariances theoretically normalized by 2.

The historical core is retained in code/simulation.py, internal version 50.1. code/verify.py checks 2,640 conditional field configurations and 280 cyclic-sampler contexts; its maximum discrepancy is approximately 1.2 × 10⁻¹⁴. These checks cover real and complex bases for covariances, and linear analyzers only for the historical sampler.

code/simulation.py provides two Monte Carlo demonstrations with recorded seeds. With 300,000 realizations, c = 0.5 and ε = 0.2, the isotropic pair gives estimated S = 1.5074 for a target of 1.5085. The same number of realizations for three-branch GHZ gives a maximum table discrepancy of approximately 0.00195. These values are computational checks, not experimental data or confidence intervals from an experiment. Covariance estimates can be slightly negative at finite sample size; the simulations do not clip them.

Commands, dependencies and the editorial history of v8 are recorded in README.md, ROADMAP.md and RELECTURE.md. Numbered equations (1)-(64) are retained in v8.1. revision_v8_1/REVISION.md describes that version's changes and corrections to the review; ROADMAP_v8_1.md tracks their completion. The relativistic checks are separate: code/verify.py and code/verify.py, with their reports and the note revision_v8_1/EXPLORATION_RELATIVISTE.md. Earlier versions are not modified. Writing, extensions and verification were AI-assisted; interpretive choices and scientific additions are subject to the author's review.


The v8.2 additions are reproducible with [code/verify.py](code/verify.py), which produces [extension_results.json](reports/verification.json). They check spatial transport of the moment under Schrödinger evolution, envelopes with different momenta, 35 tables for physically moving detectors, a three-direction mixture and 45 covariance comparisons for non-Gaussian radial sources. Assumptions and results are presented in [EXPLORATION.md](NOTES.md). RETOUR.md describes editorial changes; ROADMAP_v8_2.md tracks progress. Equations (1)-(64) and both input v8.1 files were preserved in that earlier revision.


The explanatory additions in v8.3 are checked by [test_clarifications.py](code/verify.py): local intensities and covariances at \(c=0\), Malus and \(I/Q\) references, reconstruction of \(r,c\), and fixed or averaged phase. RETOUR.md comments on the changes; AUDIT_ANCIENNES.md documents the selection of twelve texts; ROADMAP_v8_3.md tracks finalization. The 67 numbered equations from v8.2 are retained.

## References

[1] A. Einstein, B. Podolsky and N. Rosen. *Can Quantum-Mechanical Description of Physical Reality Be Considered Complete?* Physical Review 47, 777-780 (1935). [Article](https://doi.org/10.1103/PhysRev.47.777).

[2] J. S. Bell. *On the Einstein Podolsky Rosen paradox.* Physics Physique Fizika 1, 195-200 (1964). [Article](https://doi.org/10.1103/PhysicsPhysiqueFizika.1.195).

[3] J. F. Clauser, M. A. Horne, A. Shimony and R. A. Holt. *Proposed Experiment to Test Local Hidden-Variable Theories.* Physical Review Letters 23, 880-884 (1969). [Article](https://doi.org/10.1103/PhysRevLett.23.880).

[4] J. S. Bell. *La nouvelle cuisine* (1990), reprinted in *Speakable and Unspeakable in Quantum Mechanics*, 2nd edition, 232-248 (2004). [Text](https://cqi.inf.usi.ch/qic/Bell1990.pdf).

[5] H. M. Wiseman. *The Two Bell's Theorems of John Bell.* Journal of Physics A 47, 424001 (2014). [Preprint](https://arxiv.org/abs/1402.0351).

[6] H. M. Wiseman and E. G. Cavalcanti. *Causarum Investigatio and the Two Bell's Theorems of John Bell.* In *Quantum [Un]Speakables II*, 119-142 (2017), 2015 preprint. [Text](https://arxiv.org/abs/1503.06413).

[7] T. Norsen. *Bell Locality and the Nonlocal Character of Nature.* Foundations of Physics Letters 19, 633-655 (2006). [Preprint](https://arxiv.org/abs/quant-ph/0601205).

[8] D. Ferreira, R. Bachelard, W. Guerin, R. Kaiser and M. Fouché. *Connecting field and intensity correlations: the Siegert relation and how to test it.* American Journal of Physics 88, 831-837 (2020). [Preprint](https://arxiv.org/abs/2002.05425).

[9] C. A. Fuchs, N. D. Mermin and R. Schack. *An Introduction to QBism with an Application to the Locality of Quantum Mechanics.* American Journal of Physics 82, 749-754 (2014). [Preprint](https://arxiv.org/abs/1311.5253).

[10] C. Rovelli. *Relational Quantum Mechanics.* International Journal of Theoretical Physics 35, 1637-1678 (1996). [Preprint](https://arxiv.org/abs/quant-ph/9609002).

[11] B. S. Cirel'son. *Quantum generalizations of Bell's inequality.* Letters in Mathematical Physics 4, 93-100 (1980). [Article](https://doi.org/10.1007/BF00417500).

[12] N. D. Mermin. *Extreme quantum entanglement in a superposition of macroscopically distinct states.* Physical Review Letters 65, 1838-1840 (1990). [Article](https://doi.org/10.1103/PhysRevLett.65.1838).

[13] K. F. Lee and J. E. Thomas. *Experimental Simulation of Two-Particle Quantum Entanglement using Classical Fields.* Physical Review Letters 88, 097902 (2002). [Article](https://doi.org/10.1103/PhysRevLett.88.097902).

[14] A. Khrennikov. *Quantum correlations and dynamics from classical random fields valued in complex Hilbert spaces.* arXiv:0905.4791v3 (2010), particularly Section 5.2, Proposition 2, equation (36). [Consulted version](https://arxiv.org/pdf/0905.4791v3).

[15] J. H. Shapiro. *Comment on 'Simulation of Bell states with incoherent thermal light'.* New Journal of Physics 14, 058003 (2012). [Article](https://doi.org/10.1088/1367-2630/14/5/058003).

[16] W. K. Wootters. *Entanglement of Formation of an Arbitrary State of Two Qubits.* Physical Review Letters 80, 2245-2248 (1998). [Preprint](https://arxiv.org/abs/quant-ph/9709029).

[17] R. Horodecki, P. Horodecki and M. Horodecki. *Violating Bell inequality by mixed spin-1/2 states: necessary and sufficient condition.* Physics Letters A 200, 340-344 (1995). [Article](https://doi.org/10.1016/0375-9601%2895%2900214-N).

[18] R. F. Werner. *Quantum states with Einstein-Podolsky-Rosen correlations admitting a hidden-variable model.* Physical Review A 40, 4277-4281 (1989). [Article](https://doi.org/10.1103/PhysRevA.40.4277).

[19] A. Fine. *Hidden Variables, Joint Probability, and the Bell Inequalities.* Physical Review Letters 48, 291-295 (1982). [Text](https://faculty.washington.edu/afine/PRL1982.pdf).

[20] T. Norsen. *Are there really two different Bell's theorems?* International Journal of Quantum Foundations 1, 65-84 (2015). [Consulted preprint](https://ijqf.org/wp-content/uploads/2014/12/Norsen-on-Wiseman.pdf).

[21] R. E. Kalman. *On the General Theory of Control Systems.* First IFAC Congress, Moscow, 1960; in *Automatic and Remote Control*, vol. 1, Butterworths, 481-492 (1961). See particularly equation (10), p. 482, the “Observability” section, p. 487, and Figure 3, p. 488. [Text](https://www.control.utoronto.ca/~broucke/ece557f/kalman.pdf).

[22] A. Peres and D. R. Terno. *Quantum Information and Relativity Theory.* Reviews of Modern Physics 76, 93-123 (2004). [Preprint](https://arxiv.org/abs/quant-ph/0212023).

[23] T. Norsen, D. Marian and X. Oriols. *Can the wave function in configuration space be replaced by single-particle wave functions in physical space?* Synthese 192, 3125-3151 (2015). [Preprint](https://arxiv.org/abs/1410.3676).

[24] D. Dürr, S. Goldstein, T. Norsen, W. Struyve and N. Zanghì. *Can Bohmian mechanics be made relativistic?* Proceedings of the Royal Society A 470, 20130699 (2014). [Article](https://pmc.ncbi.nlm.nih.gov/articles/PMC3896068/).

[25] Á. G. López, R. N. Valani, Y. Li and J. W. M. Bush. *Synchronization induces Bell violations in a model of walking droplets.* arXiv:2608.21915 (2026), preprint. [Record and abstract](https://arxiv.org/abs/2608.21915). The comparison mentioned in Section 3.2 is based on the abstract; the detailed protocol is not analyzed here.

[26] M. Giustina et al. *Significant-loophole-free test of Bell's theorem with entangled photons.* Physical Review Letters 115, 250401 (2015). [Article and protocol](https://arxiv.org/abs/1511.03190).
