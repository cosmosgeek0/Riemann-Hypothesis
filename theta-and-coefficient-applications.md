# Three worked applications from the Riemann project

11 December 2026

Personal credits: **admin@cosmosgeek.org**; **b321014@iiit-bh.ac.in**

AI assistance: OpenAI ChatGPT assisted with recovery, reconstruction, drafting, source comparison, proof review and exact finite replay. No human specialist refereeing or formal proof-assistant certification is represented.

These are worked deductions and specific applications of published results. No independent novelty or priority is asserted. Each part is mathematically independent, resets its notation and equation numbering, and includes its cited inputs, proof, exact scope and private derivation locator. The public localized Möbius energy paper is excluded.

Contents:

- Part A: normalized sextic GL(5) identity at good places.
- Part B: shared-coefficient diagonal obstruction and exact exponent comparisons.
- Part C: theta derivative closure through a classical convex approximation theorem.

See sources_and_corrections.md for the snapshot hashes and consolidated correction record, and README.md for the offline replay commands.

## A. Normalized sextic GL(5) identity

**Preservation audit: 11 December 2026.** Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in. AI assistance: the reconstruction, source comparison and finite replay were assisted by OpenAI ChatGPT.

### 1. Disposition and repairs

**Retain as a worked deduction from published formulas, with no novelty or priority claim.** The result is an exact identity between normalized spherical coefficients at good places, Jacobi prime weights, and an imprimitive quadratic Gauss sum. It is independent of RH. It is not a formula for a complete global Fourier coefficient with its other factors omitted.

This section supersedes the sextic section of the 2 December private appendix in three respects:

1. The spherical compact-group splitting must agree with the specified torus section on units. This condition is now explicit and can be arranged in the tame model, as explained below.
2. Arithmetic Gauss sums use the local components of **one fixed global additive character**. Unrelated choices of local characters cannot be substituted without tracking their changes.
3. The previously unconditional statement transporting the answer to Cai's literal section was too strong. The displayed torus cochain calculation is correct, but does not alone identify the full pinned models and Whittaker normalizations. That transport is now explicitly conditional. The retained identity stays in the specified Gao model.

The metaplectic representation-theoretic formula is a **cited theorem**, not a construction reproved here. The specialization, all resulting signs, the finite Gauss--Jacobi algebra and CRT argument are proved below. The separate global Hecke-character interpretation is optional and is not a premise of the identity.

### 2. Exact setting and cited input

Put \(F=\mathbb Q(\zeta_6)=\mathbb Q(\omega)\), where \(\omega^2+\omega+1=0\), \(\zeta_6=1+\omega\), and \(\mathcal O=\mathbb Z[\omega]\). Let \(S\) consist of the archimedean place and the finite places above 2 and 3. A good ideal is coprime to \(6\). Its unique primary generator is the element \(m\equiv1\pmod{3\mathcal O}\). To justify this convention, the Minkowski bound is \(2\sqrt3/\pi<2\), so the class number is one; the six units map bijectively to \((\mathcal O/3\mathcal O)^\times\). Primary generators multiply.

At a good place write \(q=N\mathfrak p\), \(|\varpi|=q^{-1}\). Fix the degree-six Brylinski--Deligne cover of GL(5) in Gao's section with \(\eta=1\) and bisector

\[
D(e_i,e_j)=\begin{cases}2&i=j,\\5&i>j,\\0&i<j.\end{cases}
\]

Its quadratic form and central lattice are

\[
Q(y)=2\sum_i y_i^2+5\sum_{i<j}y_i y_j,\quad Q(\alpha_i^\vee)=-1,
\qquad Y_{Q,6}=\mathbb Z(1,1,1,1,1)+6\mathbb Z^5.
\]

Indeed \(B_Q(y,e_i)=5\sum_jy_j-y_i\), whose divisibility by six is equivalent to equality of the five coordinates modulo six. Fix the **scalar-trivial genuine exceptional character**

\[
\chi\bigl(\epsilon s(zI_5t^6)\bigr)=\epsilon\,\delta_B(t^6)^{1/12}.
\tag{1}
\]

Here the fixed embedding of \(\mu_6\) in \(\mathbb C^\times\) is understood. This is well-defined: the section is multiplicative on scalar matrices times sixth powers, since its scalar cocycle exponent is \(Q(1,1,1,1,1)=60\); the scalar commutator exponents are divisible by six; and changing a decomposition only changes a scalar factor of modular character one. On a simple coroot it satisfies \(\chi(h_\alpha(a^6))=|a|\), so it is exceptional. Prescribing only its values on sixth powers would leave an unspecified scalar character and would not determine the following answer.

Use a splitting of \(K=\mathrm{GL}_5(\mathcal O_v)\) satisfying

\[
s_K(u)=s(u)\quad(u\in T(\mathcal O_v)).
\tag{2}
\]

This compatibility is available in the tame setting. Gao §2.5 gives a splitting; equations (5) and (11), with \(\eta=1\), imply agreement on coroot units. On \(T(\mathcal O_v)\) the ratio of this splitting and the torus section is a character, because tame Hilbert symbols of two units are one. The ratio is trivial on the coroot units, so factors through the determinant; twisting the splitting of \(K\) by its inverse determinant character gives (2). This argument concerns the specified model and does not require the unverified Cai transport discussed below.

Let \(\rho_0=(2,1,0,-1,-2)\), \(w[y]=w(y-\rho_0)+\rho_0\), and take the spherical Whittaker function attached by Gao to the free orbit of \(0\) in the exceptional quotient for (1). That orbit has 120 distinct images modulo \(Y_{Q,6}\): its five shifted residues are distinct modulo six, and translating the five-element residue set can preserve it only by the zero translation. Thus Gao's construction applies. Its value at 1 is nonzero; the factor \(c_{\mathrm{gk}}(w_0,\chi)\) in his formula is a product of nonzero factors with positive root heights. Normalize by that value.

For \(\lambda=(1,1,0,0,0)\), define

\[
\tau_v(a)=\delta_B(\lambda(\varpi^a))^{-1/2}
\frac{W_v(s(\lambda(\varpi^a)))}{W_v(1)},
\qquad \delta_B(\lambda(\varpi^a))^{1/2}=q^{-3a}.
\tag{3}
\]

**Cited theorem.** Gao 2021, Proposition 3.6 and its preceding recurrence, give the spherical value in terms of the orbit function \(c\), with \(c(s_0)=1\),

\[
\frac{c(s_{s_i[y]})}{c(s_y)}
=\xi^{\langle y-\rho_0,\alpha_i\rangle D(y,\alpha_i^\vee)}
\frac{q^{\lceil\langle y,\alpha_i\rangle/6\rceil}}
 {G_{-\langle y-\rho_0,\alpha_i\rangle}}.
\tag{4}
\]

The Gauss sums and \(\xi\) are specified next. Proposition 3.6's **first** formula is valid over a field containing \(\mu_6\). Its simplified lattice formula additionally assumes \(\mu_{12}\). That extra hypothesis fails for \(F\), so the conjugation sign must be checked explicitly, as it is in §3.

### 3. Prime coefficient and complete sign calculation

Fix the Hilbert-symbol orientation \((u,\varpi)_6=\chi_6(u)\), the sixth-power residue character determined by the fixed embedding. Let \(\psi_v\) be the good local component of the canonical global trace additive character, hence of conductor \(\mathcal O_v\). Use self-dual measure of volume one on \(\mathcal O_v\). Define the **raw** sums

\[
G_j=\sum_{x\in k_v^\times}\chi_6(x)^j\psi_v^{-1}(x/\varpi),
\qquad \epsilon_j=G_j/\sqrt q,
\qquad \xi=\chi_6(-1)\in\{1,-1\}.
\tag{5}
\]

Gao's integral Gauss sum is \(G_j/q\); no prefixed minus sign is used here. Orthogonality gives

\[
|\epsilon_j|=1\ (1\le j\le5),\qquad
\epsilon_j\epsilon_{6-j}=\chi_6(-1)^j,
\quad \epsilon_2\epsilon_4=1,\quad \epsilon_3^2=\xi.
\tag{6}
\]

For example, expansion of \(|G_j|^2\), followed by \(x=uy\), uses the inner additive sum \(q-1\) at \(u=1\) and \(-1\) otherwise, giving \(q\). Conjugating the sum and replacing \(x\) by \(-x\) yields the product identity in (6).

Apply reflections \((2,1,3,2,4,3)\), in that order, to \(0\). Formula (4) gives the following full record.

| Reflection | Vector before reflection | Gauss index | Ceiling | Exponent of \(\xi\) |
|---|---|---:|---:|---:|
| 2 | \((0,0,0,0,0)\) | 1 | 0 | 0 |
| 1 | \((0,1,-1,0,0)\) | 2 | 0 | −6 |
| 3 | \((2,-1,-1,0,0)\) | 2 | 0 | 4 |
| 2 | \((2,-1,1,-2,0)\) | 3 | 0 | −3 |
| 4 | \((2,2,-2,-2,0)\) | 3 | 0 | 12 |
| 3 | \((2,2,-2,1,-3)\) | 4 | 0 | 4 |

The endpoint is \(y=(2,2,2,-3,-3)\). For \(z=(-2,-2,-2,4,4)\), one has \(y+z=w_0\lambda\), \(D(y,z)=-12\), and \(\chi(s_z)=q^3\). The sign exponents sum to 11. Gao's equation (6), applied to the long-Weyl word \((1,2,3,4,1,2,3,1,2,1)\), gives the conjugation exponents

\[
(0,-2,-2,-2,-2,-2,-2,0,0,0).
\]

Their sum is \(-12\), hence their phase is one, including when \(\xi=-1\). The first formula of Proposition 3.6 and (6) therefore give

\[
\boxed{\tau_v(1)=\frac{\xi q^3}{G_1G_2^2G_3^2G_4}
=\frac1{\epsilon_1\epsilon_2}.}
\tag{7}
\]

A reusable subsidiary consequence is the support and period:

\[
\tau_v(6b)=q^{3b},\qquad
\tau_v(6b+1)=q^{3b}(\epsilon_1\epsilon_2)^{-1},\quad b\ge0,
\tag{8}
\]

with the other four residue classes zero. Indeed the shifted residues of \(w_0(a\lambda)\) are \((-2,-1,0,a+1,a+2)\), distinct precisely for \(a\equiv0,1\pmod6\). Every ordered set of five distinct residues belongs to the same orbit modulo simultaneous translation. Translation by \(6w_0\lambda\) contributes \(q^3\). The Weyl-conjugation total at \(a\lambda\) is \(-12a^2\), so introduces no extra sign. Restoring (3), raw spherical values have sixth-step multiplier \(q^{-15}\).

### 4. Jacobi cancellation and arithmetic identity

Define

\[
J=\sum_{x\in k_v}\chi_6(x)\chi_6^2(1-x),\qquad
\Omega_F(\mathfrak p)=-\xi J/\sqrt q,
\tag{9}
\]

extending the characters by zero at zero and extending \(\Omega_F\) multiplicatively to good ideals. The elementary Gauss--Jacobi identity is

\[
G_1G_2=JG_3.
\tag{10}
\]

To prove it, group the double sum by \(t=x+y\). The \(t=0\) sum vanishes because \(\chi_6^3\) is nontrivial. For \(t\ne0\), substitute \(x=tu,y=t(1-u)\); the remaining two factors are exactly \(J\) and \(G_3\). This proof also shows the additive-character independence of \(J\). Consequently

\[
\Omega_F(\mathfrak p)=-\xi\epsilon_1\epsilon_2/\epsilon_3,
\qquad
\Omega_F(\mathfrak p)\tau_v(1)\overline{\epsilon_3}=-1.
\tag{11}
\]

Now fix the canonical global additive character \(\Psi=\Psi_{\mathbb Q}\circ\operatorname{Tr}_{F/\mathbb Q}\), trivial on \(F\), with archimedean component \(e^{2\pi i\operatorname{Tr}(z)}\). Write \(\Psi_S=\prod_{v\in S}\Psi_v\), and for a good primary generator define

\[
g_3(1,m)=\sum_{x\bmod m}\left(\frac{x}{m}\right)_6^3\Psi_S(x/m),
\tag{12}
\]

with zero character on nonunits. At the unit modulus set \(g_3(1,1)=1\), and normalize all multiplicative empty products to one. Here the denominator symbol is the multiplicative ideal symbol, including prime-power multiplicities. At a prime, global triviality identifies the additive factor with \(\psi_v^{-1}(x/m)\), so (12) is the \(G_3\) of (5) when \(\varpi=m\).

Let \(\tau_\lambda^S(m)\) be the product over \(v\notin S\) of the normalized expression (3) evaluated at the **same field element** \(m\), not at an arbitrary tuple of local uniformizers. Factors away from \(m\) equal one by (2). For coprime good \(m,n\), put

\[
C_6(m,n)=\left(\frac mn\right)_6\left(\frac nm\right)_6.
\]

The parametrization \(x=nx_m+mx_n\) in CRT gives

\[
g_3(1,mn)=C_6(m,n)^3g_3(1,m)g_3(1,n).
\tag{13}
\]

Both the additive splitting and the character factors follow directly from this parametrization. The theta factors satisfy the same covariance:

\[
\tau_\lambda^S(mn)=C_6(m,n)^3\tau_\lambda^S(m)\tau_\lambda^S(n).
\tag{14}
\]

Indeed \(Q(\lambda)=9\). At \(v\mid m\), the torus law and right invariance under \(s(\lambda(n))\in s_K(K)\) give a multiplier \((m,n)_{v,6}^{-9}=(n/m)_{v,6}^9\); the analogous factor at \(v\mid n\) is \((m/n)_{v,6}^9\). Their product is \(C_6^9=C_6^3\). This calculation is why (2) and the rational-generator convention are necessary.

Equations (13) and (14) cancel in the pairing containing the **complex conjugate** of (12). Hence (11) proves the identity for squarefree moduli. For a prime power \(\mathfrak p^a\), \(a\ge2\), the multiplicative character in (12) factors through \(\mathcal O/\mathfrak p\), while the additive character is primitive modulo \(\mathfrak p^a\). Summing over lifts of each residue modulo \(\mathfrak p\) is zero by additive orthogonality. This remains true when that induced multiplicative character is principal. CRT then gives zero for every nonsquarefree modulus. We have proved

\[
\boxed{\Omega_F((m))\tau_\lambda^S(m)
\overline{\frac{g_3(1,m)}{\sqrt{N(m)}}}=\mu_F((m))\quad(m\text{ good and primary}).
\tag{15}
\]

The prime-power vanishing is essential: extending only the prime Gauss phases completely multiplicatively would give a different, false statement.

### 5. Optional interpretations and the exact remaining restrictions

**Jacobi Hecke character: cited additional interpretation.** Watkins §2.1 records Weil's convention

\[
J_{(1,2)}(\mathfrak p)=-\sum_{x+y=-1}\chi_6(x)\chi_6^2(y)=-\xi J.
\]

Thus (9) is its unitary normalization. The cited theorem gives a Hecke character with \((36)\) a sufficient defining ideal, not necessarily the conductor. The direct Jacobi definition fixes the sign; Watkins's minus-normalized Gauss formula is not silently substituted for (5). Weil's original proof was inaccessible in the earlier audit; this additional interpretation was checked in Watkins's explicit statement. Equation (15) only needs the multiplicative ideal weight (9).

**Cai-section transport: conditional, not an input.** Cai §2.2 has torus bisector with diagonal 2, upper entries 3 and lower entries 2. At the torus-cocycle level,

\[
\beta(t)=\prod_{i<j}(t_i,t_j)_6^3,\qquad
\sigma_G=\sigma_C\,\delta\beta,\qquad
\beta(\lambda(\varpi))=\xi.
\]

The coboundary convention is \(\delta\beta(t,t')=\beta(t)\beta(t')/\beta(tt')\). This cochain is trivial on scalar matrices times sixth powers. **If** a full identification of the covers, their pinning, exceptional characters, compact splittings and spherical Whittaker functions transports the sections by precisely this cochain, then \(\tau_C(1)=\xi\tau_G(1)\), and the compensating prime weight is \(\xi\Omega_F(\mathfrak p)\). The torus computation alone does not prove that full identification. In particular \(\beta\) need not be trivial on all simple-coroot lifts; their pinning data must also be tracked. The old appendix omitted this qualification. No unconditional transported formula is preserved here.

**Global Fourier coefficients: not proved by (15).** Cai Proposition 3.3 gives local uniqueness for \(n=6,r=5,c=2\); Remark 3.4 extends the indicated uniqueness assertion to wild places. His §4.1 describes the generic residual representation in this range. These structural statements do not normalize every global factor. Equation (15) omits no factors by fiat: it is defined only for the normalized product outside \(S\). Restoring the good modular factors gives \(N(m)^{-3}\); a full global coefficient also retains the bad-place and archimedean factors and one compatible global scalar normalization. No estimate for these factors, fixed-vector period identity, Kemarsky realization, or root-number formula is claimed here. Also \(\det\lambda(m)=m^2\), so twisting by \(\Omega_F\circ\det\) would insert the square of the desired ideal weight; no unproved character square root is used.

### 6. Exact replay

Run `python3 sextic_replay.py --out sextic_replay_results.json` from this directory. The script uses only the Python standard library and exact integer/rational arithmetic. Finite sums are represented as reduced polynomials in \(\mathbb Z[X]/\Phi_n(X)\); no numerical tolerance, floating-point approximation or network is involved. The saved run returned **PASS**.

| Check | Exact inputs | Checked output |
|---|---|---|
| Lattice recurrence | The six reflections and ten-reflection Weyl word in §3 | Indices \(1,2,2,3,3,4\); sign sum 11; conjugation total −12; central factor \(q^3\); \(Q(\lambda)=9\) |
| Central lattice and orbit | All \(6^5\) residue vectors and all 120 permutations | Six scalar residue classes; orbit size 120; support classes 0 and 1; normalized/raw period exponents 3/−15 |
| Finite Gauss--Jacobi algebra | \(\mathbb F_7,\mathbb F_{13},\mathbb F_{19},\mathbb F_{31},\mathbb F_{25},\mathbb F_{121}\); a primitive multiplicative generator; additive trace character | All Gauss norms, (6), (10), direct Weil sign, and (11) with denominators cleared |
| Actual Eisenstein CRT, negative phase | \(m=1+3\omega,n=4+3\omega\), norms 7 and 13 | \(C_6=\zeta_6^5\), \(C_6^3=-1\), and (13) exactly |
| Actual Eisenstein CRT, positive phase | \(m=1+3\omega,n=-5-3\omega\), norms 7 and 19 | \(C_6=\zeta_6^2\), \(C_6^3=1\), and (13) exactly |
| Imprimitive projection | \((1+3\omega)^2,(1+3\omega)^3,(4+3\omega)^2\) | Gauss sums exactly zero, including the even-exponent principal-character case |

For the Eisenstein fixtures \(m=a+b\omega\) with \(\gcd(b,N(m))=1\), the script identifies \(\mathcal O/(m)\) with \(\mathbb Z/N(m)\) by \(\omega\mapsto-a/b\), and uses \(\operatorname{Tr}(x/m)=(2a-b)x/N(m)\). The sixth-power residue character uses the fixed global root \(\zeta_6=1+\omega\). These are arithmetic checks in the stated number field, not merely rational CRT analogies. The generic finite-field fixtures may use the conjugate primitive sextic character; the proved identities hold for either orientation. The replay verifies finite algebra, not the cited representation-theoretic theorem or global automorphy.

### 7. Private source locator and primary-result mapping

The original project source is `project_sources/01-research-state.txt` (27,829 lines; SHA-256 `03d3f34c95b8b43c22dcb74de2ac094d719602d0c1a86b28d7cc44f65658b3af`). The 30,490-line continuation `research-state.txt` has SHA-256 `3470ae28bd89f8e0fce2618155ab59922a65ea2f3ce6aacea47ff9738a299cea`. In the prior audit these blocks were compared and found identical with an offset of 417 lines:

| Subject | Original | Continuation |
|---|---:|---:|
| Earlier quartic claim and normalization correction | 1463–1688 | 1880–2105 |
| Sextic derivation, descent, section issue, projection cost | 2415–2531 | 2832–2948 |
| Global scalar normalization and Gauss-sign caution | 2728–2745 | 3145–3162 |

The sextic audit explicitly read original 2415–2498 and continuation 1880–2105, 2830–2948, 3140–3163, and 4020–4170. A partly truncated larger extraction is not counted as a complete reading. The current preservation check reread the earlier sextic appendix and the relevant saved primary-source passages; it does not claim fresh access to every historical chat or source file. The later MJ104 external RH claim is excluded.

| Statement retained | Closest primary result and precise comparison | Access limitation |
|---|---|---|
| (4), (7), (8): coefficient, support, period | F. Gao, *Hecke L-functions and Fourier coefficients of covering Eisenstein series*, Documenta Math. 26 (2021), 465–522, equations (4)–(6), (10)–(11), (19), (21), recurrence preceding Proposition 3.6 and Proposition 3.6 | Publisher PDF/local text read at these passages; theorem cited rather than reproved. The \(\mu_{12}\) restriction of the simplified formula is handled explicitly. |
| Earlier recurrence formulation | F. Gao, *Distinguished theta representations for certain covering groups*, arXiv:1602.01880v3, Corollary 3.7, equation (8) | Saved author PDF/text read at cited result. |
| Literal alternative section and structural uniqueness | Y. Cai, *Fourier coefficients for theta representations on covers of general linear groups*, arXiv:1602.06614v2, §2.2, Proposition 3.3, Remark 3.4, §4.1 | Saved author PDF/text read; full pinned-model transport not verified. |
| (9) and optional Hecke interpretation | M. Watkins, *Jacobi sums and Grössencharacters*, Publications mathématiques de Besançon (2018), 111–122, §2.1 | Author and published versions accessed in prior audit; direct Jacobi definition used. Weil's 1952 original proof inaccessible. |
| Broad reciprocal-L precedent, not the same coefficient | Gao 2021, Theorem 5.11 / Theorem 1.2 | Read in prior audit; concerns a different induced-Eisenstein construction, not identified with (15). |

Primary source URLs: [Gao 2021](https://ems.press/content/serial-article-files/26599); [Gao preprint](https://arxiv.org/pdf/1602.01880); [Cai](https://arxiv.org/pdf/1602.06614); [Watkins published](https://www.numdam.org/article/PMB_2018____111_0.pdf); [Watkins author version](https://magma.maths.usyd.edu.au/~watkins/papers/JacSumMot.pdf). [Weil 1952](https://doi.org/10.1090/S0002-9947-1952-0051263-0) was inaccessible through the attempted original hosts. [Kazhdan--Patterson 1984](https://www.numdam.org/article/PMIHES_1984__59__35_0.pdf) was downloaded but not read in depth; no independent full audit is claimed. [Suzuki 1997](https://doi.org/10.1215/S0012-7094-97-09016-5), §7.6, was inaccessible and compared only through Gao's attribution; it is not a proof premise here.

The preservation value is the explicit, reusable normalization and correction record. The work does not establish a new theorem beyond a specialization of published metaplectic formulas plus the finite algebra proved here, and it is not being repackaged as a separate research manuscript.

---

## B. Shared-coefficient diagonal obstruction

11 December 2026. Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in.

AI assistance was used for reconstruction, primary-source comparison and the exact arithmetic replay. This section is private. It makes no novelty, priority, or RH claim.

**Conclusion.** MJ93 is a valid elementary diagonal obstruction to a coefficient-uniform positive estimate. It does not refute a newly identified natural published claim. MJ80 is an exact comparison of displayed upper-bound expressions. Neither warrants a separate new large-sieve theorem.

### 1. The finite statement

**Lemma 1 (shared coefficients).** Let \(R,I,J\) be finite sets, let \(T,P>0\), and let \(a_{\nu i},b_{\nu j}\) be complex numbers. Some two sign vectors \(g\in\{-1,1\}^{I}\) and \(f\in\{-1,1\}^{J}\), each used unchanged in every row, satisfy

\[
\sum_{\nu\in R}
\left|T^{-1/2}\sum_{i\in I}g_i a_{\nu i}\right|^2
\left|P^{-1/2}\sum_{j\in J}f_j b_{\nu j}\right|^2
\ge \frac1{TP}\sum_{\nu\in R}
\left(\sum_i|a_{\nu i}|^2\right)
\left(\sum_j|b_{\nu j}|^2\right).
\tag{1}
\]

**Proof.** Choose all coordinates of \(g,f\) independently with mean zero and square one. For a fixed row,
\(\mathbb E|\sum_i g_i a_{\nu i}|^2=\sum_i|a_{\nu i}|^2\).
The two sign vectors are independent, so the expectation of the product of the two squared polynomials is the product of their expectations. Summing proves that the expectation of the left side equals the right side. A finite average has an outcome at least as large as its average. Rows need not be independent. The two coefficient vectors are selected once, not separately for each row. \(\square\)

Literal zero entries and fixed profiles are already covered by the row-dependent diagonal masses in (1). For unit-modulus arrays the lower bound is \(|R||I||J|/(TP)\). This is the ordinary diagonal/randomization argument.

### 2. Application to the notebook's actual family

Let \(\mathcal O=\mathbb Z[\omega]\), \(\omega=e^{2\pi i/3}\). An integral ideal is good if it is prime to the primes above \(2,3\). Use ideal norms, the fixed primary generator congruent to \(1\pmod3\) for every good ideal, and the literal zero extension of residue symbols. Write

\[
\rho_x(n)=(n/x)_3,\qquad
\alpha_{x,y}(n)=\rho_x(n)\overline{\rho_y(n)},\qquad
\eta_\kappa(n)=(n/\kappa)_2.
\]

Here ideal arguments are evaluated using those primary representatives. For \(N\mathfrak a\sim X\), meaning \(X<N\mathfrak a\le2X\), set

\[
\begin{aligned}
F(D,T,P,K;g,f)
={}&\sum_{\substack{Nx,Ny\sim D\\x,y\ {\rm good,\ squarefree}\\(x,y)=1}}
\sum_{\substack{N\kappa\sim K\\\kappa\ {\rm good,\ squarefree}}}
\left|T^{-1/2}\sum_{\substack{Nt\sim T\\t\ {\rm good}}}
g_t\alpha_{x,y}(t)\right|^2\\
&\hspace{22mm}\cdot
\left|P^{-1/2}\sum_{\substack{Nr\sim P\\r\ {\rm good}}}
f_r\alpha_{x,y}(r)\eta_\kappa(r)\right|^2 .
\end{aligned}
\tag{2}
\]

The allowed class is common divisor-bounded sequences, independent of \(x,y,\kappa\); in particular it includes all \(|g_t|,|f_r|\le1\) with zeros permitted. The ordinary inner indices need not be squarefree. The central polynomial does not depend on \(\kappa\).

**Proposition 2 (diagonal-scale lower example).** Fix \(\tau,p,k>0\), and put \(T=D^\tau,P=D^p,K=D^k\). For all sufficiently large \(D\),

\[
\sup_{|g_t|,|f_r|\le1}F(D,T,P,K;g,f)
\gg_{\tau,p,k}
\frac{D^2K}{(\log D)^2\log K\log T\log P}
=D^{2+k-o(1)}.
\tag{3}
\]

**Proof.** Assign the five roles \(x,y,\kappa,t,r\) to rational primes in the respective reduced classes
\(1,4,7,10,13\pmod{33}\). Each class is \(1\pmod3\), so its primes split in \(\mathcal O\). Choose one prime ideal above each rational prime. In a fixed positive relative interval of length comparable to \(X\), each class supplies \(\gg X/\log X\) such ideals. This is the prime number theorem for the fixed modulus \(33\), supplied, for example, by [BMOR, Theorem 1.3].

Use the corresponding dyadic packet for each role. Distinct rational residue classes make all five packets disjoint even when their norm ranges overlap. Every chosen outer ideal is squarefree. Every selected column is coprime to every selected row modulus, so no character entry in these arrays is zero. All entries have absolute value one.

There are
\[
|R|\gg\frac{D^2K}{(\log D)^2\log K},\qquad
|I|\gg\frac{T}{\log T},\qquad |J|\gg\frac{P}{\log P}
\]
retained rows and columns. Distinct endpoint pairs give distinct cubic characters: the good prime conductors and their nontrivial local exponents \(1,2\) recover the ordered pair. Restrict the nonnegative outer sum to these rows; support \(g,f\) on these two column packets. Lemma 1 gives (3).

The chosen coefficients are one actual common pair for each \(D\), with all other entries zero. They are bounded by one and therefore belong to the stated coefficient class. Prime support introduces no squarepart or cube-part issue. Although (2) imposes no \((t,\kappa)=1\) condition, this example satisfies it. \(\square\)

Fixed common unit phases do not change the argument. A fixed nonzero smooth profile can be included by restricting to a relative subinterval on which its absolute value is bounded below and using the diagonal masses in (1). A fixed finite excluded set of primes can be removed. An additional prescribed ray-class restriction, a growing deletion, or a varying profile with no lower mass bound is **not** automatically covered; the surviving packet masses must then be established separately. None of those extra claims is needed for (3).

### 3. The exact certificate threshold

The notebook's recorded crossing is
\[
|Z_k|\le D K^{1/4}P^{-1/2}F^{1/2},
\qquad T=P/\sqrt K.
\tag{4}
\]
This section uses (4) only to audit the proposed positive certificate; it does not reprove the complete original source join.

Put \(P=D^p,K=D^k\), with \(p-k/2>0\). To certify a target \(D^{p+7/6-\delta}\), \(\delta>0\), by (4), a coefficient-uniform power bound for \(F\) would need exponent at most
\[
b=3p+\frac13-\frac k2-2\delta.
\tag{5}
\]
Proposition 2 excludes such a bound when \(b<2+k\). Bounds with arbitrarily small \(D^\epsilon\) losses are also excluded by choosing \(\epsilon\) smaller than this fixed gap. Thus a necessary condition for this method to obtain some fixed positive saving is
\[
k<2p-\frac{10}{9}.
\tag{6}
\]
It is not sufficient, and equality does not allow a positive saving.

At \(p=15/16\), the threshold is \(55/72\); the block \(k=3/4\) is below it by \(1/72\). At the admissible example \(k=4/5\),
\[
\tau=\frac{43}{80},\qquad
b\big|_{\delta=0}=\frac{659}{240},\qquad
2+k=\frac{14}{5}=\frac{672}{240}.
\]
The mean gap is \(13/240\). The constructed example makes the positive expression on the right of (4) at least \(D^{341/160-o(1)}\), whose exponent exceeds the target \(101/48\) by \(13/480\).

This is **not** a lower bound for \(|Z_k|\). The signs have not been shown to arise from the original arithmetic source, and a large upper-bound expression does not make its left side large.

### 4. What MJ80 actually compares

The five terms of MJ13, in order, are
\[
\begin{split}
&C^{4/3}KTP^{1/3},\quad
C^2K^{7/8}T^{3/8}P^{1/8},\quad
C^{19/8}K^{7/8},\\
&C^{15/8}K^{7/8}T^{5/8}P^{1/8},\quad
C^{9/4}K^{7/8}T^{1/4}.
\end{split}
\]
At \(T=C^{9/16},P=C^{15/16},K=C^{3/4}\), their exponents are
\[
\frac{71}{24},\ \frac{191}{64},\ \frac{97}{32},\ 3,\ \frac{195}{64}.
\]
The maximum exceeds \(133/48\) by \(53/192\). The separately recorded expression
\(C^2\sqrt{KP}+C^{3/2}P^{3/2}\) has maximum exponent \(93/32\): better by \(9/64\), but still above the budget by \(13/96\). After the scalar \(C^{23/32}\) and a square root, its exponent is \(139/64=101/48+13/192\).

At the different point \(T=C^{5/8},P=C,K=C^{3/8}\), the five exponents are
\[
\frac83,\ \frac{43}{16},\ \frac{173}{64},\ \frac{87}{32},\ \frac{175}{64}.
\]
The fixed-\(j\) family in [P90, Theorem 1.1] has minimum \(11/4\) there, so the five-term expression is better by \(1/64\). For \(j=2,3,4\), [P90] gives \(29/10,11/4,11/4\); for \(j\ge5\), its diagonal exponent \(3-1/j\) is already larger. These are comparisons of displayed formulas, not an optimality or cancellation result. The full proof of the older P74 estimate is not an input certified by this section.

### 5. Exact comparison with primary work and current access

**[DF] Alexandre de Faveri,** *Optimal large sieve for fixed order characters*, arXiv:2610.04045v1, Proposition 8.1, printed p.20; diagonal calculation immediately below (8.2), and Remark 8.2, p.22. In its fixed cubic Hecke-character setup, for \(A,B,Q\ge1\) and every \(\epsilon>0\), its literal statement bounds
\[
\sup_{\|\lambda\|_2=1}
\sum_{\substack{a\in I(S)\\Na\sim A}}
\sum_{\substack{b\in I(S)\\Nb\sim B}}
\left|\sum_{Nq\sim Q}^{*}\lambda_q\chi_q(ab^2)\right|^2
\ll_\epsilon (ABQ)^\epsilon
\left(AB+M^{2/3}N^{1/3}Q+M^{1/3}N^{2/3}Q^{2/3}\right),
\]
where \(M=\min(A,B),N=\max(A,B)\), and the star restricts \(q\) to squarefree ideals. The endpoints in this displayed proposition are ordinary ideals; they are not restricted to coprime squarefree pairs. Its proof explicitly includes the \(AB\) diagonal term. Proposition 2 neither improves nor contradicts it.

On 11 December 2026, the canonical metadata <https://arxiv.org/abs/2610.04045v1> and the full-text mirror <https://arxiv.cnoctave.top/pdf/2610.04045> were accessible and the specified statement and diagonal passage were reread. The direct versioned PDF was inaccessible. This is a preprint comparison, not a claim of peer-reviewed status or an audit of its entire proof.

**[DR] Alexander Dunn and Maksym Radziwiłł,** *Bias in cubic Gauss sums: Patterson's conjecture*, Annals of Mathematics **200** (2024), 967–1057, DOI <https://doi.org/10.4007/annals.2024.200.3.3>. Theorem 1.4 concerns the \(\ell^2\)-normalized squared operator norm \(\mathcal B(A,B)\) of the squarefree cubic-symbol matrix over \(\mathbb Z[\omega]\). For \(A,B\ge10\) and every \(\epsilon>0\), under GRH for Hecke \(L\)-functions over \(\mathbb Q(\omega)\), it gives
\[
\mathcal B(A,B)\gg_\epsilon
\begin{cases}
(AB)^{2/3},
&A\in[\sqrt B,B^2]\setminus[B^{1-\epsilon},B^{1+2\epsilon}],\\
(AB)^{2/3-3\epsilon},
&A\in[B^{1-\epsilon},B^{1+2\epsilon}].
\end{cases}
\]
In particular its balanced bound exceeds the elementary diagonal scale. The proof uses normalized cubic Gauss coefficients, not random signs recovering the diagonal. Both settings use the Eisenstein field, but the operators differ. This is the stated historical theorem, not a claim about the latest possible lower bounds.

The unversioned primary PDF <https://arxiv.org/pdf/2109.07463> currently serves version 3, dated 14 May 2024. Theorem 1.4, Remark 1.1, printed p.7, and its proof opening on p.50 were reread. The versioned URL failed; the unversioned PDF and publisher metadata <https://annals.math.princeton.edu/2024/200-3/p03> were accessible.

**[BMOR] M. A. Bennett, G. Martin, K. O'Bryant and A. Rechnitzer,** *Explicit bounds for primes in arithmetic progressions*, Illinois Journal of Mathematics **62** (2018), 427–532, Theorem 1.3. It supplies
\(\pi(X;q,a)=\operatorname{Li}(X)/\varphi(q)+O_q(X/\log^2X)\).
Subtracting at fixed positive multiples of \(X\), with \(q=33\), proves the packet count used in Proposition 2. The primary PDF <https://arxiv.org/pdf/1802.00085>, version 3, was accessible, and the theorem on printed p.5 was reread. This is the only non-elementary analytic input to Proposition 2.

**[P90]** *Quadratic coefficient frames in cubic conductor-pair means*, v1, 1 November 2026, equations (1.1)–(1.3) and Theorem 1.1:
<https://rstation.ai/problems/riemann_hypothesis/papers/90>.
The actual definitions and theorem were accessible and reread. They establish what coefficient class the internal estimate proposed to cover. This project-stream source is not independent validation of its analytic claims.

No Xu–Sang theorem is used or newly checked. No new paper search was undertaken.

### 6. Exact offline replay

The accompanying coefficient_replay.py uses only Python's standard library and exact integers and fractions. It recomputes every exponent above and enumerates all \(64\) pairs of three-coordinate sign vectors for eight actual character rows.

For the finite example, \((D,K,T,P)=(1000,600,300,700)\). A pair \((a,b)\) denotes the primary generator \(a+b\omega\), with norm \(a^2-ab+b^2\).

| Role | Prime norms and chosen primary generators |
|---|---|
| \(x\) | \(1123:(1,-33)\), \(1321:(31,-9)\) |
| \(y\) | \(1093:(-29,-36)\), \(1291:(-41,-15)\) |
| \(\kappa\) | \(601:(1,-24)\), \(733:(19,-12)\) |
| \(t\) | \(307:(-17,-18)\), \(373:(-17,-21)\), \(439:(-23,-18)\) |
| \(r\) | \(739:(-23,-30)\), \(937:(-32,-3)\), \(1069:(25,-12)\) |

At a row prime ideal of norm \(q\) generated by \(a+b\omega\), the script uses the exact homomorphism
\(\omega\mapsto -a/b\pmod q\). Modular exponentiation computes the cubic and quadratic symbols, and arithmetic in \(\mathbb Z[\omega]\) computes squared complex absolute values. Every row uses the same two coefficient vectors.

The exact average is
\[
\frac{8\cdot3\cdot3}{300\cdot700}=\frac3{8750}.
\]
A maximizing shared choice is \(g=(1,-1,-1)\), \(f=(1,1,1)\), in the displayed column order. It gives \(29/52500\), or \(29/18\) times the diagonal expectation. All exact assertions passed when run. These small finite scales illustrate Lemma 1; they do not satisfy the crossing relation or prove the asymptotic packet count.

### 7. Derivation locators and final scope

The following snapshots were reread, and their hashes agree with the saved locator.

- **O:** project_sources/01-research-state.txt, SHA-256 03d3f34c95b8b43c22dcb74de2ac094d719602d0c1a86b28d7cc44f65658b3af. Read lines 24990–25110 (MJ10–MJ13 and their coefficient restrictions) and 25225–25280 (the exact mean and squarepart context).
- **U:** extraction_work/sources/chat_files/7319825b536c1441a8cee2d0f3e42ad7720c4fddb5b5bee7994afb373ea0d3a0/research-state-updated.txt, SHA-256 b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52. Read lines 28545–28577 (MJ80) and 29480–29556 (MJ93). These later sections do not occur in O.
- **Earlier reconstruction:** extraction_work/private_obstruction_section.md, coefficient sections A–C; and output/private_source_locator.md, lines 565–809. Both were reread. The latter has SHA-256 f6b21ef8df5242a193c96c814b2cd9023ac0816e9e038d079a98a54316dc3a93.

The full derivation is the finite expectation identity plus a fixed-modulus prime-counting input. It rules out a power saving below the row-count exponent for arbitrary bounded common coefficients. That necessary diagonal term is standard, not a newly discovered arithmetic bias. The exact fractions in (6) arise from this notebook's normalization. No natural published conjecture beyond the failed internal extension has been identified as refuted. The result remains useful as a precise boundary on what the positive estimate can certify; it supplies no lower bound on the signed source, no optimality theorem for \(F\), and no route from one auxiliary block to the full RH statement.

---

## C. Theta derivative closure in the original norm

admin@cosmosgeek.org  
b321014@iiit-bh.ac.in

Private companion, 11 December 2026. AI assistance was used for reconstruction, primary-source comparison, and proof checking. This document does not record human specialist refereeing or formal proof-assistant certification.

**Classification: PUBLISHED DEDUCTION / SPECIFIC APPLICATION.** The closure statement below is a useful application of B. A. Taylor's classical polynomial-density theorem, with the necessary theta-specific norm and growth estimates proved here. No independent priority assertion is made. The result imposes neither RH nor simplicity of the zeros, and proves neither.

### 1. Exact statement and normalization

Write
\[
\xi(s)=\tfrac12s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),
\qquad \Xi(z)=\xi(\tfrac12+z).
\]
For \(x\ge0\), set
\[
\Phi(x)=2\sum_{n\ge1}
 \bigl(2\pi^2n^4e^{9x/2}-3\pi n^2e^{5x/2}\bigr)
 e^{-\pi n^2e^{2x}},
\]
and extend evenly. Romik [R], equations (1.8)–(1.11), gives precisely this normalization, positivity, smoothness, evenness, and the transform
\[
\int_{\mathbb R}\Phi(x)e^{zx}\,dx=\Xi(z).                 \tag{T1}
\]
His Fourier variable is \(t=-iz\). For a direct normalization check, put
\(\omega(y)=\sum_{n\ge1}(2\pi^2n^4y^2-3\pi n^2y)e^{-\pi n^2y}\).
Then \(\Phi(x)=2e^{x/2}\omega(e^{2x})\). Termwise Mellin integration for \(\Re s>1\) gives
\[
\int_0^\infty\omega(y)y^{s/2-1}\,dy
 =[2\Gamma(s/2+2)-3\Gamma(s/2+1)]\pi^{-s/2}\zeta(s)
 =\xi(s).
\]
The substitution \(y=e^{2x}\) and the even theta identity give (T1), with analytic continuation justified by the theta tails.

Consequently,
\[
M:=\int_{\mathbb R}e^{x/2}\Phi(x)\,dx=\xi(1)=\tfrac12,
\quad
w(x):=\frac{\cosh(x/2)}{M\Phi(x)},\quad
\mathcal H:=L^2(\mathbb R,w(x)\,dx).
\]
Let
\[
G_k(z):=\int_{\mathbb R}k(x)e^{zx}\,dx,\qquad
\mathcal K:=\overline{\operatorname{span}\{\Phi^{(j)}:j\ge0\}}^{\,\mathcal H}.
\]
All integrals defining \(G_k\) and its derivatives converge for \(k\in\mathcal H\).

**Theta closure theorem (CJ1).** If \(m_\alpha\) denotes the multiplicity of a zero \(\alpha\) of \(\Xi\), then
\[
\boxed{\quad
\mathcal K=\{k\in\mathcal H:
 G_k^{(\ell)}(\alpha)=0
 \text{ for every zero }\alpha,\ 0\le\ell<m_\alpha\}.
\quad}                                                   \tag{CJ1}
\]
The full multiplicity conditions are part of the statement.

### 2. The continuous area norm

The first theta term, with the remaining terms exponentially smaller, gives
\[
\Phi(x)\sim4\pi^2e^{(9/2)|x|-\pi e^{2|x|}},\qquad
w(x)\sim(4\pi^2)^{-1}e^{\pi e^{2|x|}-4|x|}.              \tag{T2}
\]
For each \(j\), differentiation gives the upper bound
\(\lvert\Phi^{(j)}(x)\rvert\le C_j
e^{(9/2+2j)|x|-\pi e^{2|x|}}\) outside a compact interval; thus
\(\Phi^{(j)}\in\mathcal H\). Cauchy–Schwarz gives
\[
|G_k^{(\ell)}(z)|\le\|k\|_{\mathcal H}
\left(\int_{\mathbb R}|x|^{2\ell}e^{2\Re(z)x}w(x)^{-1}\,dx\right)^{1/2}.
                                                               \tag{T3}
\]
The right integral is locally uniformly finite. Hence \(G_k\) is entire and every jet evaluation is continuous. Integration by parts in (T1) gives
\(G_{\Phi^{(j)}}(z)=(-z)^j\Xi(z)\), proving the forward inclusion in (CJ1).

Define
\[
W(s):=\frac{\pi^{|s|+2}}{\Gamma(|s|+3)},\qquad
v(x):=\int_{\mathbb R}W(s)e^{2sx}\,ds.
\]
For \(x\ge0\), with \(\lambda=\pi e^{2x}\),
\[
\int_0^\infty W(s)e^{2sx}\,ds
=e^{-4x}\int_2^\infty\frac{\lambda^u}{\Gamma(u+1)}\,du
\sim e^{-4x+\lambda}.                                    \tag{T4}
\]
Here the leading constant is one. Indeed, Stirling's formula reduces the exponent to
\(f_\lambda(u)=u(1+\log(\lambda/u))\), maximized at \(u=\lambda\).
The integral outside \([\lambda/2,2\lambda]\) is
\(O(\lambda^A e^{c\lambda})\) for some \(c<1\): use monotonicity on the lower interval and \(f_\lambda'(u)\le-\log2\) on the upper tail. On the central interval put \(u=\lambda+y\sqrt\lambda\).
After division by \(e^\lambda\), the integrand times \(du\) tends to
\((2\pi)^{-1/2}e^{-y^2/2}\,dy\), dominated by \(Ce^{-y^2/4}\), since
\(f_\lambda''(u)=-1/u\). Dominated convergence proves (T4).
The negative-\(s\) part of \(v(x)\) is bounded for \(x\ge0\).
Evenness and compact-set positivity now imply
\[
v(x)\sim e^{\pi e^{2|x|}-4|x|},\qquad
v\asymp w,\qquad v(x)/w(x)\longrightarrow4\pi^2.
\]
For every real \(s\), \(k(x)e^{sx}\in L^1\cap L^2\).
Plancherel with Fourier convention \(e^{itx}\), followed by Tonelli, yields
\[
\frac1{2\pi}\int_{\mathbb C}W(\Re z)|G_k(z)|^2\,dA(z)
=\int_{\mathbb R}|k(x)|^2v(x)\,dx.                       \tag{CJ2}
\]
Here \(dA=ds\,dt\) is unnormalized Lebesgue area. This is equivalent to the original norm, not equal to it. No converse transform-range theorem is needed below.

### 3. Uniform exterior estimates and entire division

Let \(z=s+it\), \(s\ge1\), and \(\theta=\arg z\). The Euler product bounds
\(\zeta(s+1/2+it)\) uniformly above and away from zero. Apply the shifted sectorial Stirling formula [D] to
\[
\Xi(z)=\tfrac12(z^2-\tfrac14)\pi^{-z/2-1/4}
\Gamma(z/2+1/4)\zeta(z+1/2).
\]
Uniformly for \(s\ge1\), \(t\in\mathbb R\),
\[
|\Xi(z)|^2\asymp
 |z|^{s+7/2}(2\pi)^{-s}e^{-s-t\theta}.
\]
Compact subsets are absorbed into the constants. Real Stirling for \(W\) gives
\[
\rho(z):=W(\Re z)|\Xi(z)|^2
\asymp |z|^{7/2}s^{-5/2}e^{F(z)},\qquad
F(z)=s\log\frac{|z|}{2s}-t\arg z.                       \tag{CJ3}
\]
For \(u=t/s\),
\[
F(z)/s=-\log2+\tfrac12\log(1+u^2)-u\arctan u\le-\log2.
\]
The last two terms are even and have derivative \(-\arctan u\) for \(u\ge0\).
Since \(F(z/r)=F(z)/r\), and the displayed prefactor scales by \(r^{-1}\),
\[
\rho(z/r)\le Cr^{-1}\rho(z)
\quad(0<r\le1,\ |\Re z|\ge1).                           \tag{CJ4}
\]
The left exterior follows from evenness of \(\Xi,W\). This estimate is not asserted in the central zero strip.

Suppose \(k\) meets the conditions on the right of (CJ1). Then \(H=G_k/\Xi\) is entire. To justify sector Phragmén–Lindelöf, an order estimate must precede the exponential-type estimate.
From (T2)–(T3), both \(G_k\) and \(\Xi\) have
\(\log M(R)=O(R\log R)\). Jensen gives \(N_\Xi(R)=O(R\log R)\).
The even Hadamard product is therefore
\[
\Xi(z)=\Xi(0)\prod_{\alpha\ {\rm mod}\ \pm}
 (1-z^2/\alpha^2),                                      \tag{T5}
\]
with multiplicities. Pairing is legitimate because
\(\sum|\alpha|^{-2}<\infty\); evenness removes the possible linear exponential.

For each large integer \(n\), exclude intervals of radius
\(\delta_n=c/(n\log n)\) around the moduli of zeros with
\(|\alpha|\le2n+2\). A sufficiently small fixed \(c\) leaves
\(R_n\in[n,n+1]\). On \(|z|=R_n\), every inner factor
\(|\alpha|\le2R_n\) has magnitude at least
\(\delta_n^2/(2R_n)^2\). Their total logarithm is at least
\(-O(R_n\log^2R_n)\). For the tail, use
\(\log|1-z^2/\alpha^2|\ge-2R_n^2/|\alpha|^2\) and partial summation of the zero count; its cost is \(O(R_n\log R_n)\). Thus
\[
\min_{|z|=R_n}|\Xi(z)|\ge e^{-CR_n\log^2R_n}.
\]
The maximum principle for the entire quotient gives
\(\log M_H(R)=O(R\log^2R)\). In particular its order is at most one. No separation or simplicity assumption on the zeros has entered.

Also (T2), with \(y=\pi e^{2x}\), gives
\[
\int_{\mathbb R}w(x)^{-1}e^{2sx}\,dx
\le C\pi^{-s}\Gamma(s+2)\quad(s\ge1).
\]
Combining it with the exterior lower bound for \(\Xi\) proves
\[
|H(s+it)|\le C\|k\|_{\mathcal H}s^{3/4}|z|^{-7/4}
\exp\!\left(\frac s2\log\frac{2s}{|z|}
                  +\frac t2\arg z\right),\quad s\ge1.    \tag{CJ5}
\]
The analogous left bound uses evenness of \(w,\Xi\); \(H\) itself need not be even.

### 4. The quotient lens and the classical approximation input

Put
\[
K=\overline{\{u+iv:|v|<\pi/6,\
 |u|<\tfrac12\log(2\cos2v)\}},\qquad
h_K(z)=\sup_{\tau\in K}\Re(\tau z).
\]
The function \(\tfrac12\log(2\cos2v)\) has second derivative
\(-2\sec^2(2v)\), so \(K\) is compact and convex; \(0\) is interior.
In particular \(h_K(z)\ge c|z|\). Direct maximization gives
\[
h_K(e^{i\theta})=
b(\theta):=\tfrac12\cos\theta\log(2\cos\theta)
             +\tfrac12\theta\sin\theta
\quad(|\theta|\le\pi/3),
\]
attained at \(v=-\theta/2\), \(u=\tfrac12\log(2\cos\theta)\).
In the upper vertical sector it equals \((\pi/6)\sin\theta\); reflection gives the other sectors.

In the two horizontal sectors, (CJ5) bounds \(H\) by \(C_He^{h_K}\); the prefactor is \(O(|z|^{-1})\).
On the boundary of the upper vertical sector, multiplying by
\(e^{i\pi z/6}\) cancels the boundary rate. Phragmén–Lindelöf applies in this sector of opening \(\pi/3\): the earlier order bound permits a growth exponent strictly below \(3\).
The lower sector uses \(e^{-i\pi z/6}\). Absorbing compact sets yields
\[
|H(z)|\le C_He^{h_K(z)}\quad(z\in\mathbb C).             \tag{T6}
\]
This direct proof does not use a Borel continuation theorem.

For every \(0<a<1\),
\[
\rho(z)\le C_a e^{-2a h_K(z)}\quad(z\in\mathbb C).        \tag{T7}
\]
In the right exterior, (CJ3) has exponential part
\(e^{-2|z|b(\arg z)}\).
For \(\pi/3\le\theta<\pi/2\), the difference
\(b(\theta)-(\pi/6)\sin\theta\) vanishes at \(\pi/3\) and has derivative
\[
-\tfrac12\sin\theta\log(2\cos\theta)
+\tfrac12(\theta-\pi/3)\cos\theta\ge0.
\]
Thus \(b\ge h_K\) throughout the right exterior; the polynomial prefactor is absorbed by the slack \(1-a\). Reflection treats the left exterior.
In \(|s|\le1\), fixed-strip Stirling and polynomial growth of \(\zeta\) give
\(\rho(s+it)\le C(1+|t|)^A e^{-\pi|t|/2}\).
Together with
\(h_K(s+it)\le(\log2)|s|/2+\pi|t|/6\), this proves (T7) in the remaining strip.
The fixed-strip zeta bound is unconditional: Euler summation proves it uniformly on a right-hand fixed strip, and the functional equation covers the remaining strip. There is no central-strip lower bound for \(\Xi\).

Fix \(0<r<a<1\). Then (T6) implies
\[
H(r\,\cdot)\in
\mathcal A_{\psi_a}:=\{f\text{ entire}:
       \int_{\mathbb C}|f(z)|^2e^{-\psi_a(z)}\,dA(z)<\infty\},
\qquad \psi_a=2a h_K.
\]
This is precisely a space to which Taylor [T, Theorem 2(ii)] applies:
\(\psi_a\) is a finite convex real function, and its convex conjugate is the indicator function of \(2aK\), finite on a neighborhood of zero.
The complex-pairing convention causes no change because \(K\) is invariant under conjugation. Equivalently \(1\in\mathcal A_{\psi_a}\), and part (i) supplies the conjugate condition. Smoothness of the potential is not required.
Taylor therefore gives polynomials \(p_n\) with
\[
\int_{\mathbb C}|p_n-H(rz)|^2e^{-2ah_K}\,dA\to0.
\]
By (T7) the same convergence holds with weight \(\rho\).
Let \(k_{r,n}=p_n(-d/dx)\Phi\). Its transform is \(\Xi p_n\).
(CJ2) and \(v\asymp w\) make \(k_{r,n}\) Cauchy in \(\mathcal H\).
Its limit \(k_r\) lies in \(\mathcal K\). The entire weighted norm controls uniform convergence on compact sets by the submean inequality, while (T3) makes Laplace evaluation continuous in \(\mathcal H\). Consequently
\[
G_{k_r}(z)=\Xi(z)H(rz).                                 \tag{CJ6}
\]
This constructs actual Hilbert-space vectors; no unproved converse to (CJ2) is used.

### 5. Strong endpoint in the original norm

For \(|\Re z|\le2\) and \(0<r\le1\), (T6) gives
\(|H(rz)|\le C_He^{\pi|\Im z|/6}\).
Fixed-strip Stirling gives
\(|\Xi(z)|^2\le C(1+|\Im z|)^A e^{-\pi|\Im z|/2}\).
Since \(W\) is bounded on this strip, \(\rho(z)|H(rz)|^2\) has an integrable majorant of the form
\(C(1+|t|)^Ae^{-\pi|t|/6}\), uniformly in \(r\).
Dominated convergence handles the whole strip, including zeros of \(\Xi\).

In the exterior use \(r\ge3/4\). The substitution \(z'=rz\) sends
\(|\Re z|>2\) into \(|\Re z'|>3/2\), entirely inside the validity region of (CJ4). Hence
\[
\begin{split}
\int_{\substack{|\Re z|>2\\|z|>R}}
\rho(z)|H(rz)|^2\,dA(z)
&\le Cr^{-3}
\int_{\substack{|\Re z'|>1\\|z'|>3R/4}}
\rho(z')|H(z')|^2\,dA(z').
\end{split}                                             \tag{T8}
\]
The factor \(r^{-3}\) includes \(r^{-1}\) from the weight and \(r^{-2}\) from area. The right tail tends to zero uniformly in \(r\), because
\(\rho|H|^2=W|G_k|^2\) is integrable by (CJ2).
The uncontracted tail also tends to zero; on compact sets \(H(rz)\to H(z)\) uniformly. Thus
\[
\int_{\mathbb C}\rho(z)|H(rz)-H(z)|^2\,dA(z)\to0.
\]
Apply (CJ2) to the actual vectors \(k_r-k\) supplied by (CJ6):
\[
k_r\longrightarrow k\quad\text{in }\mathcal H.           \tag{CJ7}
\]
Closedness of \(\mathcal K\) proves the reverse inclusion in (CJ1).

### 6. Audit disposition and precise limits

**No mathematical gap was identified in this retained proof.** That judgment concerns (CJ1) in exactly the stated weighted Hilbert space, using the cited classical theorems. It does not certify the surrounding operator or positivity claims in the research notebook.

The preservation-critical points are:

- Keep the factor \(2\) in \(\Phi\), \(M=1/2\), \(dA=ds\,dt\), and \(1/(2\pi)\) in (CJ2). Its right weight is \(v\), with \(v/w\to4\pi^2\), not \(w\) itself.
- Entire division requires all zero jets through multiplicity minus one. The sparse-circle argument supplies the growth hypothesis before Phragmén–Lindelöf.
- Apply Taylor to the convex intermediate potential \(2ah_K\), not directly to \(-\log\rho\). The latter has zero singularities and has not been shown convex. No norm equivalence to a conjecturally convexified weight is used.
- The original CJ6 used theta translations and a Borel contour. The retained reconstruction replaces that step by Taylor's theorem and constructs \(k_r\) as a limit of actual derivative combinations. It needs neither that contour theorem nor the notebook's converse area-range assertion.
- In the dilation step, keep the split at \(|\Re z|=2\), \(r\ge3/4\), and the changed domain \(|\Re z'|>3/2\) before enlarging it to \(|\Re z'|>1\). A ratio estimate restricted to the original exterior cannot simply be reused after shrinking its boundary. Formula (T8) explicitly repairs that domain issue.

This is a useful exact description of a closed derivative-generated space, obtained as a specific application of Taylor. It supplies no effective approximation rate, no computable projection stopping criterion, no sign of a complementary form, and no zero-location or zero-simplicity conclusion. There is no separate novelty claim.

### 7. Private source locator and checked input list

The following local material was reopened in this audit:

| Source | Exact portions read or checked | Role |
|---|---|---|
| Original project source, 01-research-state.txt | Lines 9203–9249 and 20339–20544 | Original normalization and full CJ1–CJ7 derivation, including its older Borel construction and endpoint |
| Intermediate continuation, research-state.txt | Lines 9610–9655 and 20740–20985 | Normalization, full closure proof, limitations and immediate surrounding context |
| Latest exported research-state-updated.txt under extraction_work/sources/chat_files/7319825b536c1441a8cee2d0f3e42ad7720c4fddb5b5bee7994afb373ea0d3a0/ | W/U ranges 9620–9665 and 20740–20985 compared exactly; identical | Confirms that the supplied updated snapshot does not alter this deduction; it was not counted as a fresh independent proof reading |
| extraction_work/private_obstruction_section.md | Section D, lines 247–601 | Complete retained Taylor reconstruction audited |
| output/private_source_locator.md | Opening source map; section D, lines 811–1165, verified exactly identical to the preceding D | Existing classification, source provenance and scope |

**[T]** B. A. Taylor, *On weighted polynomial approximation of entire functions*, Pacific Journal of Mathematics **36** (1971), 523–539. Primary publisher PDF: <https://msp.org/pjm/1971/36-2/pjm-v36-n2-p22-s.pdf>. Theorem 2 on printed p.526 was reopened as both extracted text and page image. Its two-part hypothesis/conclusion, and the preceding definitions of the entire weighted space and convex conjugate, were checked. This is the principal published result used in the deduction.

**[R]** Dan Romik, *Orthogonal polynomial expansions for the Riemann xi function*, arXiv:1902.06330v3, 5 May 2019. Primary author PDF: <https://arxiv.org/pdf/1902.06330>. Section 1.1.1, printed pp.1–2, especially equations (1.8)–(1.11), was reopened as text and page image. It fixes the factor \(2\), evenness, and Fourier convention; the Mellin calculation above checks the change of variable independently.

**[D]** NIST Digital Library of Mathematical Functions, §5.11, equations 5.11.3, 5.11.7 and 5.11.9, <https://dlmf.nist.gov/5.11>. The actual shifted formula
\(\Gamma(az+b)\sim\sqrt{2\pi}e^{-az}(az)^{az+b-1/2}\), with fixed \(a>0,b\), and its sector condition \(|\arg z|\le\pi-\delta\), were checked. Set \(a=1/2,b=1/4\); this is uniform on the right exterior, whereas a fixed-strip formula alone would not justify (CJ3).

All three indispensable cited sources were accessible. Other standard analytic inputs are Plancherel, Tonelli, Jensen, Hadamard factorization, the maximum principle, sector Phragmén–Lindelöf, and the submean inequality. Their applications and the needed hypotheses are displayed above. The notebook's Shishkin, Odinokov, Eremenko–Ostrovskii and Chávez–Prado–Reyes comparisons were not re-audited in this preservation pass and are not used as proof inputs here. No inaccessible source is required by the retained deduction, and no exhaustive priority search is asserted.
