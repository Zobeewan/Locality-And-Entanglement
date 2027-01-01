# Dynamical and relativistic outlook — supplement to v8.3

Version 8.3 refocuses the article on entanglement. The developments below are retained as supplementary exploration; they are not missing conditions of the stipulated readout law.

They reproduce Section 8 of the author's v8.2 without changing its calculations. The [detailed v8.2 note](NOTES.md) sets out the assumptions and check results. References [22]-[24] are those of the [current manuscript](paper.md).

The difference between local guidance and Bohmian guidance calculated from the represented moment concerns their identification as trajectory dynamics. It is neither an objection to the construction of invariant fields nor an additional condition of its locality criterion. A more general theory of interactions remains a research objective.

## Retained development: outlook on spatial dynamics, guidance and relativity

### 8.1. Transporting the represented state through local equations

A first spatial extension consists in preparing two random fields \(\chi_A(\mathbf x,t;\lambda)\), \(\chi_B(\mathbf y,t;\lambda)\), then evolving them according to two local linear equations:

$$
i\hbar\partial_t\chi_A=H_A\chi_A,\qquad
i\hbar\partial_t\chi_B=H_B\chi_B,\qquad
\Psi(\mathbf x,\mathbf y,t)
=-\frac{1}{\sqrt2}\langle\chi_A(\mathbf x,t)\chi_B(\mathbf y,t)\rangle.
$$

The self-adjoint Hamiltonians \(H_A,H_B\) act on their branch's variables and do not depend on the random realization. Under regularity conditions allowing differentiation of the average, the product rule gives:

$$
i\hbar\partial_t\Psi=(H_A\otimes I+I\otimes H_B)\Psi.
$$

The joint moment thus follows exactly the corresponding bipartite equation, even though the fields in each realization remain autonomous. This identity concerns a Hamiltonian without an interbranch interaction term after separation. It represents state dynamics beyond a single static table, without by itself providing all quantum-mechanical interactions.

An explicit realization takes two orthonormal modes per branch and sets \(\chi_A=z_Hf_{A,0}+z_Vf_{A,1}\), \(\chi_B=z_V^*f_{B,0}-z_H^*f_{B,1}\). Contraction reconstructs \(\Psi=(f_{A,0}f_{B,1}-f_{A,1}f_{B,0})/\sqrt2\). For the Gaussian source, the intensity covariance is \(2|\Psi|^2\). The modes may contain different momenta; conjugation concerns the preparation coefficients, while each mode subsequently evolves forward according to its local equation.

The companion checks this identity with three-dimensional free modes in a periodic box. It also checks superpositions of free Gaussian packets with different group velocities. If \(\chi_j=E_jg_j\), with \(E_j\) independent of position, the current velocity depends on the envelope \(g_j\), even when that envelope is a superposition. Its shape and relative phases affect this velocity; the common internal factor still cancels. If components have different envelopes, their weights and any interference terms contribute. Factor separation is therefore an identifiable assumption, not a property of all waves.

This Schrödinger construction is nonrelativistic: a local equation alone does not guarantee a propagation domain bounded by the speed of light. The following electromagnetic completion addresses that second requirement.

### 8.2. A completion compatible with field autonomy

Preparation correlations need not change wave velocities to be preserved during propagation. Bounded front velocity and statistical synchronization are compatible. The relevant programme is to associate the already constructed amplitudes with spatiotemporal modes, specify their local equation, then check transformations of the fields, apparatuses and readout law.

For an electromagnetic interpretation, one possibility is to write a field tensor per branch after emission as

$$
\mathcal F_j^{\mu\nu}(x;\lambda_{\rm ch})
=\sum_{a=H,V}E_{j,a}(\lambda_{\rm ch})f_{j,a}^{\mu\nu}(x),
\qquad
\partial_\mu\mathcal F_j^{\mu\nu}=0,\quad
\partial_{[\rho}\mathcal F_{j,\mu\nu]}=0.
$$

The modes \(f_{j,a}\) are Maxwell solutions in the free-propagation region; coefficient correlations are fixed at the source. A branch's field then receives no setting from the other branch. Maxwell provides causal propagation; this property is added to the amplitude model, not deduced from uniform marginals alone.

Preparation itself can also be given a covariant formulation. In units where the speed of light \(c_{\rm light}=1\), let \(U^\mu\) be a source element's four-velocity and \(\tau_{\rm src}\) its proper time. If \(\delta\) and \(\kappa\) are scalars attached to that preparation, one possible extension of (12) is

$$
U^\mu\partial_\mu\delta=-\kappa\sin\delta,
\qquad U^\mu U_\mu=-1,
\qquad
\frac{d\delta}{d\tau_{\rm src}}=-\kappa\sin\delta.
$$

The coupling acts only in the contact region and then ceases. This is the **source's** proper time, not a light wave's proper clock. Choosing a scalar phase and a material clock is a completion assumption. For an inertial source observed with Lorentz factor \(\Gamma\), the same relaxation is written \(d\delta/dt=-(\kappa/\Gamma)\sin\delta\), and \(c(t)=\tanh[\kappa t/(2\Gamma)]\). A physical preparation time therefore cannot be treated as the same coordinate duration in every frame.

### 8.3. Changing reference frame and moving the apparatuses

For a detector with four-velocity \(u_j\), a polarization amplitude can be defined by the scalar contraction

$$
a_{j,s}=e_{j,s,\mu}^{*}\mathcal F_j^{\mu\nu}u_{j,\nu},
\qquad I_{j,s}=|a_{j,s}|^2,
$$

where the analysis axes \(e_{j,s}\) are defined in the detector frame. Transforming the field, events, \(u_j\) and axes together leaves this amplitude, and hence the readout covariances, unchanged for the same experiment. A physical change in apparatus motion is a different experiment. It can be calculated by keeping the source fields fixed and changing detector four-velocities and axes.

In the ideal case of one ray per branch and an apparatus fully analyzing the transverse plane, the two-component transfer has the form \(M_j=D_jR_j\), where \(D_j=\Gamma_j(1-\mathbf v_j\cdot\mathbf n_j)\) is the Doppler factor in units \(c_{\rm light}=1\), and \(R_j\) a rotation between transverse bases. Gains \(D_A^2D_B^2\) cancel in the normalized covariance. The effective axes change, but compensating for them recovers \(S=2\sqrt2\). The companion checks this property for seven motion configurations.

For multiple directions, Doppler factors and rotations differ by mode. Discarding direction after readout can then produce a polarization mixture and reduce visibility. A three-direction example, with Alice stationary and ideal transverse channels, gives \(S_{\max}\simeq2.7782\); its table coincides with the Born law of a mixed state. This result depends on the mode-acceptance and weighting protocol and is not a universal prediction for every moving apparatus. The joint roles of polarization, momentum and observables are discussed in [22].

The companion contains a limited realization of this programme using plane-fronted Maxwell pulses, with checks of the field equations, transformations and tables. These pulses are transversely extended; they are not yet localized finite-energy packets. The v8.1 supplement examines the preparation clock and incomplete-coherence family. Assumptions and results are detailed in the exploration note, separately from the paper's main identities.

### 8.4. Local guidance and correspondence with pilot waves

Field invariance can guarantee invariance of a local guidance law. If \(\chi_A\) is unchanged in a neighborhood under distant intervention, its spatial derivative is also unchanged. The current law

$$
\mathbf v_A^\lambda=
\frac{\hbar}{m_A}
\frac{\operatorname{Im}(\chi_A^\dagger\nabla_A\chi_A)}
{\chi_A^\dagger\chi_A}
$$

therefore remains invariant wherever density is nonzero. There is no inconsistency in constructing such local dynamics from the model's fields. The next question is its correspondence with a specific theory of trajectories and measurements.

The representation in Section 8.1 retains the dependence of \(\Psi(\mathbf x,\mathbf y)\) on both arguments without introducing Bob's current position into the equation for \(\chi_A\). It thus distinguishes dependence in the joint representation from dynamical dependence of the individual field. In contrast, the standard Bohmian velocity calculated from \(\Psi\) is a nonlinear ratio. The moment identity does not allow an average and that ratio to be interchanged.

For a singlet of internal modes multiplied by a factorized spatial envelope, autonomy of free motion is already expected. Different envelopes or couplings between internal modes and position enrich the comparison. The companion gives an example in which the represented state follows Schrödinger evolution exactly, but its Bohmian velocity at fixed Alice position varies with Bob's position. This example identifies what remains to be established for trajectory equivalence; it does not challenge the invariance of the random fields themselves.

The conditional fields studied by Norsen, Marian and Oriols [23] and relativistic Bohmian completions [24] provide comparisons. The programme is to compare equations, currents and position distributions, rather than infer equivalence or impossibility solely from the names of variables.

Exploring gravitation would then require identifying the physical fields and their stress-energy, including the degrees of freedom involved in dissipative relaxation. Propagation on a given geometry and the readout law could then be studied together. The identities obtained here are verifiable correspondences; they do not yet derive gravitational dynamics.



## Interpreting the scope of the calculations

Absence of dependence on the distant setting is compatible with bounded propagation. That absence does not, however, determine the dispersion or characteristics of the propagation equation: for free Schrödinger evolution, group velocity depends on momentum, and its dispersion differs from Maxwell's. Mode statistics can be preserved in a specified causal transport; preserving every spatial prediction of the initial dynamics requires an additional correspondence.

The moving-apparatus calculation applies a common covariant law to specified configurations. Screen rotations, received directions and their weights remain experimental inputs even without noise. Generalizing the method is therefore possible; the same visibility value or compensation is not universal.

The existing tests are retained: [Maxwell and reference-frame changes](code/verify.py), [proper-time clock and preparation](code/verify.py), [Schrödinger evolution, apparatus motion and robustness](code/verify.py). No additional gravitational calculation is introduced in v8.3.

---

# Exploration accompanying v8.2

30 December 2026. Supplementary calculations, distinct from the previously verified v8 results. The equations below establish correspondences under explicit assumptions; the numerical calculations check them on examples. They are neither a physical experiment nor proof of historical originality.

## 1. Two local Schrödinger equations transport a represented entangled state

Take two orthonormal modes per branch, evolving under a local linear, self-adjoint and deterministic Hamiltonian. With the perfectly synchronized source coefficients:

$$
\chi_A(\mathbf x,t)=z_H f_{A,0}(\mathbf x,t)+z_V f_{A,1}(\mathbf x,t),
\qquad
\chi_B(\mathbf y,t)=z_V^* f_{B,0}(\mathbf y,t)-z_H^* f_{B,1}(\mathbf y,t).
$$

The centered complex variables satisfy \(\langle z_i z_j^*\rangle=\delta_{ij}\) and \(\langle z_i z_j\rangle=0\). Their contraction gives

$$
\Psi(\mathbf x,\mathbf y,t)
=-\frac{\langle\chi_A(\mathbf x,t)\chi_B(\mathbf y,t)\rangle}{\sqrt2}
=\frac{f_{A,0}f_{B,1}-f_{A,1}f_{B,0}}{\sqrt2}.
$$

Orthonormality makes this state normalized. If

$$
i\hbar\partial_t\chi_A=H_A\chi_A,\qquad
i\hbar\partial_t\chi_B=H_B\chi_B,
$$

differentiation under the average, when permitted by regularity, gives exactly

$$
i\hbar\partial_t\Psi
=(H_A\otimes I+I\otimes H_B)\Psi.
$$

The constructive conclusion is precise: **autonomous random fields in physical space can transport, through their joint moment, an entangled wave function following a bipartite Schrödinger equation without interaction between branches**. The result does not require the two modes to have the same momentum. Local potentials can depend on time, under the usual conditions for defining the evolution.

For the Gaussian source, the normal cross-moment \(\langle\chi_A^*\chi_B\rangle\) vanishes. Fourth-order contraction then gives

$$
\operatorname{Cov}(|\chi_A(\mathbf x)|^2,|\chi_B(\mathbf y)|^2)
=|\langle\chi_A(\mathbf x)\chi_B(\mathbf y)\rangle|^2
=2|\Psi(\mathbf x,\mathbf y)|^2.
$$

Its double integral is 2. Normalization therefore reproduces the spatial Born density. This identification remains an application of the model's readout law.

Conjugation of the coefficients is a preparation relation. Requiring in addition that Bob's entire field be the conjugate of Alice's field at every instant would impose a different constraint: conjugating a Schrödinger solution with real potential changes the sign of \(i\). Here, the modes of both branches evolve forward in time according to their respective equations.

Representations of quantum correlations and dynamics through random fields have precedents, notably [Khrennikov, 2010 version](https://arxiv.org/pdf/0905.4791v3). This extension makes the studied source's possibilities explicit; it is not presented as a discovery of the general principle.

### Numerical check

The calculation uses free modes on a three-dimensional periodic box, with \(\hbar=m=1\) and normalized measure \(d^3x/(2\pi)^3\). In each branch, the first mode is a plane wave and the second a superposition of two plane waves with different momenta.

| Check | Maximum discrepancy |
|---|---:|
| Field moment against the explicit wave function, 667 position pairs at three times | \(2.37\times10^{-15}\) |
| Covariance against \(2|\Psi|^2\) | \(2.23\times10^{-14}\) |
| Schrödinger equation, time derivative by centered finite difference | \(1.60\times10^{-9}\) |
| Spatial normalization, 512-point grid per branch | \(4.45\times10^{-16}\) |

The time-derivative error includes discretization error. The periodic box checks the dynamical identity; it does not describe a localized relativistic packet.

## 2. Different velocities, interference and guidance

For a factorized vector field \(\chi=E g(\mathbf x,t)\), with \(E\) independent of position,

$$
\mathbf v^\lambda
=\frac{\hbar}{m}
\frac{\operatorname{Im}(\chi^\dagger\nabla\chi)}{\chi^\dagger\chi}
=\frac{\hbar}{m}\frac{\operatorname{Im}(g^*\nabla g)}{|g|^2}.
$$

Cancellation of \(E^\dagger E\) still holds if \(g=g_1+r e^{i\theta}g_2\), with two packets of different velocities. That velocity then depends on the shape of the superposition and its relative phase. Cancellation of the internal factor therefore does not mean that every preparation phase has no effect on every motion.

For two orthogonal internal components with different envelopes, \(\chi=(E_1g_1,E_2g_2)\),

$$
\mathbf v^\lambda
=\frac{|E_1g_1|^2\mathbf v_1+|E_2g_2|^2\mathbf v_2}
{|E_1g_1|^2+|E_2g_2|^2}.
$$

There is no interference term between orthogonal components in this current. Coherent modes superposed within the same component can interfere. If \(E\) varies spatially, its gradients must also be retained.

A test with two free Gaussian packets, with momenta \((0.8,0.2,-0.1)\) and \((-0.3,0.7,0.4)\), checks the cancellation to \(1.34\times10^{-15}\). Changing the local relative phase from 0 to 0.9 radians does change the velocity field. This superposition phase is not automatically the paper's relaxation phase \(\delta\); identifying them would require a spatial preparation linking them.

### What field invariance guarantees

If a distant intervention leaves \(\chi_A\) unchanged in a neighborhood, it leaves its gradient unchanged. The local guidance law above is therefore invariant, away from nodes where the density vanishes. On this point, the author's proposed argument is correct.

One must then choose what is being compared with standard Bohmian mechanics. Its velocity constructed from the represented state is

$$
\mathbf v_A^\Psi(\mathbf x,\mathbf y)
=\frac{\hbar}{m_A}
\frac{\operatorname{Im}(\Psi^*\nabla_A\Psi)}{|\Psi|^2}.
$$

This nonlinear ratio of moments is not generally the velocity of each random field. In the tested spatial example, at \(\mathbf x=(0.2,0.3,0.4)\) and \(t=0.7\), two Bob positions give, respectively,

$$
(0.21098,\ 1.07749,\ -0.25027),\qquad
(0.61753,\ 0.65729,\ -0.05382).
$$

This establishes a difference between two velocity constructions, not an inconsistency of the local fields. Equivalence of trajectories would also require a position distribution and proof that guidance preserves it. The rule \(P=T_C\) already gives a readout law; it does not prove this additional property of particle dynamics.

For a singlet of internal modes multiplied by a factorized spatial envelope, autonomy of free motion is expected. The interesting case to pursue involves differentiated spatial modes and local couplings between internal modes and position. The conditional representations of [Norsen, Marian and Oriols](https://arxiv.org/abs/1410.3676) provide a point of comparison involving auxiliary fields; they are not automatically identified with the present construction.

## 3. Physically moving apparatuses in fixed fields

A passive coordinate change transforms the same experiment. Physical detector motion changes the experiment. The new test performs the second calculation: fixed fields and source distribution, with the apparatus four-velocity and axes changed.

The assumptions are free Maxwell propagation, one direction per branch in the first test, two fully analyzed transverse modes, ideal response without spectral filtering, and comparison at the same pulse profile. Intensities are those of the readout postulate. The calculation does not add a law converting intensity into a click rate.

With \(c_{\rm light}=1\), the transverse electric field in the detector frame undergoes a transfer

$$
M_j=D_jR_j,\qquad
D_j=\Gamma_j(1-\mathbf v_j\cdot\mathbf n_j).
$$

Here \(R_j\) is a real rotation between the chosen transverse bases. Intensities receive gain \(D_j^2\). For a fixed ray, all four covariances have the same factor \(D_A^2D_B^2\), which cancels in their normalization. Motion can change the effective axes; compensating for them recovers the singlet.

| Bob's velocity, Alice stationary | CHSH at fixed screen angles | CHSH after compensation |
|---|---:|---:|
| \((0,0,0.7)c_{\rm light}\) | 2.828427 | 2.828427 |
| \((0.3,0.4,0.5)c_{\rm light}\) | 2.815114 | 2.828427 |
| \((0.4,-0.5,0.6)c_{\rm light}\) | 2.782365 | 2.828427 |

Seven configurations and five contexts per configuration are checked, before and after compensation. The maximum discrepancy between the field table and Born in the effective bases is below \(9\times10^{-16}\).

### Three directions, then discarding the direction

The next example prepares three directions \(q\), with probabilities \((1/4,1/2,1/4)\). Ideal channels analyze each transverse plane; the data are then combined without retaining the direction label. Alice is stationary, making her conditional mean intensity independent of \(q\). The normalized-covariance weights are then

$$
w_q=\frac{p_q D_A(q)^2D_B(q)^2}
{\sum_r p_rD_A(r)^2D_B(r)^2}.
$$

With Bob at \((0.4,-0.5,0.6)c_{\rm light}\), they are approximately \((0.250378,\ 0.483954,\ 0.265668)\). The table corresponds to the state

$$
\rho_{\rm mix}
=\sum_q w_q(R_A(q)\otimes R_B(q))P_-
(R_A(q)\otimes R_B(q))^\dagger.
$$

The resulting purity is 0.964800 and \(S_{\max}=2.778201\). Direct comparison with Born differs by less than \(2.3\times10^{-15}\).

The weight formula is not universal: if the means of both branches vary with direction, the law of total covariance adds a covariance of those means. Angular acceptance, spectral response or a different treatment of pulses can also change the table.

The purpose is to determine what cancels and what becomes a mixture when modes are ignored. This example does not predict a departure from quantum mechanics. The roles of polarization, momentum and relativistic observables are discussed by [Peres and Terno](https://arxiv.org/abs/quant-ph/0212023).

## 4. Power fluctuations: beyond Gaussianity

At perfect synchronization, retain the coupling \(E_B=J E_A^*\), but write \(E_A=\sqrt Q\,u\), where \(u\) is isotropic on the complex two-component unit sphere and independent of \(Q\). With \(\langle Q\rangle=2\), \(m_2=\langle Q^2\rangle\), isotropy gives the moments in equation (65) of the paper. Their contraction yields

$$
C_{st}=(m_2/6-1)+(m_2/3)P_{\Psi^-}(s,t),\qquad
\sum_{s,t}C_{st}=m_2-4.
$$

| \(m_2\) | Status | Visibility |
|---|---|---:|
| 4 | Constant power, undefined normalization | — |
| Between 4 and 6 | Negative covariances in some bases | No general probability law |
| 6 | Exact singlet | 1 |
| 8 | Werner | 2/3 |
| 12 | Werner | 1/2 |

For \(m_2\ge6\), the general formula is \(w_R=m_2/[3(m_2-4)]\). Formal values above 1 when \(4<m_2<6\) are not predictions of additional physical violations: the corresponding “probabilities” can be negative.

A non-Gaussian source suffices: \(Q=1\) with probability \(2/3\), \(Q=4\) with probability \(1/3\), independently of \(u\). It has the same relevant moments as the Gaussian source and reproduces the singlet. This result precisely characterizes robustness, without assuming that any randomness or superposition would produce the same state.

The test uses exact quadrature for the relevant angular moments, five radial laws and nine pairs of complex bases. The 45 covariance comparisons differ from their formula by less than \(6.3\times10^{-15}\).

## 5. What merits further investigation

The first extension is now calculated: free transport of a represented state by local equations. The second concerns actual changes in apparatus motion within a limited Maxwell completion. This goes beyond a mere declaration of compatibility, without constituting a unified theory.

Each next step has a distinct objective:

1. Construct finite-energy Maxwell packets and a specified detection acceptance, to go beyond plane-fronted pulses.
2. Introduce local couplings between internal modes and position, to follow a spatial measurement and compare currents.
3. If guided particles are adopted, specify their initial distribution and check its preservation; equality of tables alone does not settle this question.
4. Identify the degrees of freedom and energy balance of relaxation. A gravitational extension would then require a stress-energy tensor and geometric dynamics.

Schrödinger and Maxwell provide two different extensions here. The nonrelativistic Schrödinger equation does not guarantee a bounded front velocity. Maxwell alone does not provide a theory of all quantum matter.

## 6. Reproduction

From this edition root, with Python and NumPy:

~~~powershell
python code/verify.py
python code/build.py --check
~~~

[Calculation script](code/verify.py) · [Numerical report](reports/verification.json) · Historical editorial checks · [v8.2 manuscript](paper.md).

The script reuses the Maxwell-field, Born and Gaussian-packet functions already present in the end folder. Input files and historical simulations are not modified.