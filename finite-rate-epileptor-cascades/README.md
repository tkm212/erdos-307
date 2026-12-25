# Finite-rate seizure cascades in heterogeneous Epileptor networks

**Status:** Research draft dated 29 November 2026; not independently refereed. Priority is not established. No patient data used.

## Statement and proposed results

For the two-dimensional permittivity-coupled Epileptor with progressive guard-triggered plateau outputs, the manuscript develops a finite-rate reachability theory. In displacement coordinates the resting equations are εu′ = w − W(u), w′ = −w − Du + Bv, with W_i(u) = (3r_i² + 4r_i)u + (3r_i + 2)u² + u³ and D_i = 4 + total incoming weight.

- Theorems 3.4 and 6.2: the algebraic closure is the complement of the largest protected coalition and equals finite-rate guard reachability under the stated order-cone conditions. A clipped inverse contraction computes the closure in at most n nonempty activation rounds.
- Theorem 4.2: a shear of the slow coordinate gives a protective barrier when W_i′(q_i) ≥ ε + 2√(εD_i).
- Theorems 5.2–5.3 and 6.1: the identity (w_i + εu_i)′ = R_i(u) and a convex dual separator certify forced contact, including at and beyond the fold. The algebraic closure is a lower bound on the eventual active set for every positive ε.
- Corollary 6.3: adaptive pre-fold and fold closures enclose the finite-rate fold cascade.
- Theorem 6.5: a scalar counterexample establishes finite-rate fold overshoot even for some drives admitting a strictly subfold equilibrium.
- Theorems 7.1–7.2: robust containment under interval coupling uncertainty and forced contact under cumulative-drive envelopes.
- Proposition 8.1: cascade size need not be submodular in the selected seeds.

## Evidence and reproduction

The manuscript reports scalar, six-recipient and 160-recipient synthetic examples and 36 random-network stress tests. It reports agreement with the exact adaptive pre-fold closure and the predicted fold/post-fold inclusions in all 36 stress tests. These are reported floating-point checks, not independently verified proofs or validated interval computations.

The reported simulations use SciPy BDF with sparse analytic Jacobian, relative tolerance 2e-8, absolute tolerance 2e-10, maximum step 0.15 slow units, and first-contact events; the scalar example uses Radau and tighter tolerance. Reproduction requires the original code bundle and deterministic seeds. Neither the code bundle nor the original PDF is included in this commit; no checks have been rerun.

## References and scope

Source manuscript: `Finite_Rate_Epileptor_Cascades.pdf`, 29 November 2026, extending *Computational Modelling of Seizure Dynamics: The Epileptor and Whole Brain Modelling of Epilepsy* (Trinity Term 2024) and a preceding finite-amplitude recruitment study. See the manuscript for its complete bibliography and proofs, including references to Jirsa et al. and Proix et al.

The results concern guard reachability and conditional recruitment in a specified progressive model, not observed ictal activity, seizure termination, or clinical efficacy. The manuscript's proofs and numerical claims await independent review.
