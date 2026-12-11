# Riemann Hypothesis

**Product and ratio kernels.** A Möbius dilation of the centered product kernel converges to a sine kernel and gives injectivity for the specified operator. The RH-equivalent ratio-kernel question has different hypotheses. [Read the PDF](product_ratio_kernels.pdf) · [LaTeX](product_ratio_kernels.tex).

**Hankel inequalities for xi and the limits of finite tests.** The paper states the normalization and finite-height inputs for the size-two inequality and gives an explicit polynomial control. [Read the PDF](xi_heat_hankel.pdf) · [LaTeX](xi_heat_hankel.tex).

**A generalized-prime counting example.** A continuous prime model has a counting function of the form x + O(1) and an explicit zeta zero at 3/4. [Read the PDF](continuous_prime_model.pdf) · [LaTeX](continuous_prime_model.tex).

**Eisenstein coefficients and residue-character averages.** Two worked calculations detail the normalization and shared-sign averages. [Read the PDF](eisenstein_coefficients.pdf) · [LaTeX](eisenstein_coefficients.tex).

**Harmonic crossings and local energy.** The paper gives a bounded-coefficient example and the hypotheses behind the energy comparisons. [Read the PDF](profinite_energy_crossings.pdf) · [LaTeX](profinite_energy_crossings.tex).

**Theta closure and finite certificates.** The proof distinguishes the analytic closure statement from the finite matrix test and its numerical verification. [Read the PDF](theta_closure_finite_certificate.pdf) · [LaTeX](theta_closure_finite_certificate.tex).

**Localized mean-square growth of Möbius Dirichlet polynomials.** The paper relates the growth of a finite-window mean square to the supremum of the real parts of the nontrivial zeta zeros. Its lower estimate holds at every sufficiently large cutoff, with an explicit dependence on the observation window. Determining whether the supremum is one half remains open within this argument. The paper includes the proof and a comparison with earlier full-line criteria.

[Manuscript](mobius_local_energy.pdf) · [Editable LaTeX](mobius_local_energy.tex)

## Worked applications

The [three derivations](theta-and-coefficient-applications.md) give a normalization-sensitive sextic calculation, a diagonal lower bound for the project’s positive coefficient average, and an application of polynomial density to the derivative span of a theta kernel. Each identifies its published inputs. These applications carry no independent priority claim and give no conclusion about the locations of zeta zeros. [Finite replay scripts, outputs and source corrections](theta-and-coefficient-replay.zip).

## Operator identities and explicit controls

- [Möbius dilation of the centered product kernel](product_kernel.md). The proof gives a Hilbert–Schmidt approximation by a sine kernel and derives injectivity for Watt’s product-kernel operator. The RH-equivalent ratio-kernel question remains open.
- [A size-two Hankel inequality for the xi function](h2_xi_inequality.md). The note gives the normalization, finite-height inputs, error bounds and a comparison with an overlapping public claim. It asserts no priority.
- [A continuous generalized-prime example](continuous_prime_example.md) and its [historical certificate program](continuous_prime_certificate.py) distinguish an asymptotic counting formula from a zero-free region for this model.
- [A bounded-coefficient crossing example](bounded_crossings.md) and [an exact quartic test](quartic_hankel_control.md) exhibit limits of two proposed criteria.

[The saved finite matrix certificate](n3_original_verifier.py) has a separate [guide to its inputs, historical verification and analytic limitations](n3_certificate_readme.md). The latest review checked the source identity and the written derivations. The two historical certificate programs were not rerun in that review.
