# A quantitative Möbius dilation of the centered product kernel

11 December 2026

Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in.

AI assistance: OpenAI ChatGPT assisted with source recovery, proof checking and drafting. No new experiment or numerical replay was performed for this recovery.

**Status.** A self-contained worked consequence of classical Fourier covariance and the Davenport identity, applied to the particular product kernel studied by Watt. No independent priority claim is made. The statements below do not depend on a hypothesis about zeta zeros.

## 1. Definitions and statement

Let \(\mu\) be the ordinary Möbius function, let \(\psi(t)=\{t\}-1/2\), and use Lebesgue measure throughout. Values at integer arguments do not affect any \(L^2\) statement. On \(\mathcal H=L^2(0,1)\), define
\[
(Tf)(x)=\int_0^1\left(\frac12-\left\{\frac1{xy}\right\}\right)f(y)\,dy,
\quad
(Sf)(x)=\frac1\pi\int_0^1\sin\left(\frac{2\pi}{xy}\right)f(y)\,dy,
\]
\[
(D_Ng)(x)=\sum_{n\le N}\frac{\mu(n)}n g(x/n).
\]
These are well-defined bounded operators for each integer \(N\ge1\). In particular,
\[
\|g(\,\cdot/n)\|_2^2
=n\int_0^{1/n}|g(u)|^2du\le n\|g\|_2^2,
\qquad \|D_N\|\le\sum_{n\le N}n^{-1/2}\le2\sqrt N.
\]
The kernels of \(T,S\) are bounded, so both are Hilbert–Schmidt.

**Proposition.** There are absolute \(c,C>0\) such that, for all sufficiently large integers \(N\),
\[
\frac{c}{N\log N}\le \|D_NT-S\|_{\rm HS}^2\le\frac CN.
\tag{1}
\]
Consequently
\[
\lim_{N\to\infty}\frac{\log\|D_NT-S\|_{\rm HS}}{\log N}=-\frac12.
\tag{2}
\]
Moreover \(S\) and \(T\) are injective. Hence \(T\), which is compact and self-adjoint, has dense range and its nonzero-eigenvalue eigenfunctions span a dense subspace of \(L^2(0,1)\).

The logarithmic gap in (1) is retained. This proposition gives no lower bound for the operator norm of \(D_NT-S\), no rate on an individually chosen vector stronger than the displayed norm bound, and no bounded inverse for \(T\).

## 2. Periodic covariance and an explicit error estimate

The sine series
\[
\psi(t)=-\frac1\pi\sum_{k\ge1}\frac{\sin(2\pi kt)}k
\]
converges in \(L^2(0,1)\). If \(n=da,m=db\), where \((a,b)=1\), orthogonality shows that only frequencies with indices \(bj,aj\) match. Thus
\[
\int_0^1\psi(nt)\psi(mt)\,dt
=\frac{\gcd(n,m)^2}{12nm}.
\tag{3}
\]

Put \(F_N(t)=\sum_{n\le N}\mu(n)\psi(nt)/n\). For \(M>N\), (3) gives
\[
\begin{aligned}
\|F_M-F_N\|_2^2
&\le\frac1{12}\sum_{n,m>N}\frac{\gcd(n,m)^2}{n^2m^2}\\
&\le\frac C N\sum_{a,b\ge1}\frac{\min(a,b)}{a^2b^2}
\le\frac{C'}N.
\end{aligned}
\tag{4}
\]
In the middle inequality write \(n=da,m=db\) and use
\(\sum_{d>N/\min(a,b)}d^{-2}\le C\min(a,b)/N\), which also holds when that threshold is less than one. The last double sum converges: on \(a\le b\), it is bounded by
\(\sum_a a^{-1}\sum_{b\ge a}b^{-2}\ll\sum_a a^{-2}\).

The sine coefficient of \(F_N\) at positive integer frequency \(k\) is
\[
-\frac1{\pi k}\sum_{\substack{n\mid k\\n\le N}}\mu(n).
\]
For \(N\ge k\) this is \(-1/\pi\) if \(k=1\), and zero otherwise. Its mean and cosine coefficients vanish. Completeness of the trigonometric basis identifies the \(L^2\) limit in (4), so
\[
\left\|F_N+\frac{\sin(2\pi\,\cdot)}\pi\right\|_2^2\le\frac CN.
\tag{5}
\]
This proof of the upper bound requires neither the prime number theorem nor any assertion about zeta zeros.

For a prime \(p\in(N,2N]\), only the divisor 1 occurs in the coefficient sum. Thus the error in (5) has sine coefficient \(-1/(\pi p)\). Parseval and the ordinary prime number theorem give
\[
\left\|F_N+\frac{\sin(2\pi\,\cdot)}\pi\right\|_2^2
\ge\frac1{2\pi^2}\sum_{N<p\le2N}p^{-2}
\gg\frac1{N\log N}.
\tag{6}
\]
This is the only prime-counting input to (1): the prime number theorem in the form \(\pi(x)\sim x/\log x\), hence \(\pi(2N)-\pi(N)\sim N/\log N\), and the elementary inequality \(p^{-2}\ge(2N)^{-2}\) on this interval. A precise primary proof reference is given below.

## 3. Exact transfer to the product kernel

The kernel of \(D_NT-S\) is
\[
E_N(1/(xy)),\qquad
E_N(t)=-F_N(t)-\frac{\sin(2\pi t)}\pi.
\]
For any measurable periodic \(Q\in L^2(0,1)\), a change of variables gives
\[
\begin{aligned}
\int_0^1\!\int_0^1 |Q(1/(xy))|^2\,dx\,dy
&=\int_1^\infty |Q(t)|^2\frac{\log t}{t^2}\,dt\\
&=\int_0^1 |Q(u)|^2w(u)\,du,
\end{aligned}
\tag{7}
\]
\[
w(u)=\sum_{j\ge1}\frac{\log(j+u)}{(j+u)^2}.
\]
The first equality can be obtained by \(x=e^{-a},y=e^{-b}\), then integrating over \(a+b\). Tonelli justifies both equalities for nonnegative integrands. For \(0\le u\le1\),
\[
\frac{\log2}{9}\le w(u)\le
\sum_{j\ge1}\frac{\log(j+1)}{j^2}<\infty;
\tag{8}
\]
the lower bound is the \(j=2\) term. Combining (5)–(8) proves (1), and taking logarithms proves (2).

## 4. Injectivity from a support gap

Suppose \(Sf=0\). Put \(g(v)=f(1/v)/v^2\) for \(v\ge1\), and \(g(v)=0\) for \(0<v<1\). Then
\[
\int_1^\infty|g(v)|dv=\int_0^1|f(y)|dy<\infty,\qquad
\int_1^\infty|g(v)|^2dv=\int_0^1y^2|f(y)|^2dy<\infty.
\]
Let \(A(\omega)=\int_1^\infty g(v)\sin(2\pi\omega v)\,dv\). It is continuous, and \(Sf(x)=A(1/x)/\pi\). Hence \(A(\omega)=0\) for every \(\omega\ge1\); continuity upgrades the almost-everywhere assertion after the change of variables. Oddness gives the same conclusion for \(\omega\le-1\).

Let \(G\) be the odd extension of \(g\) to \(\mathbb R\). Its Fourier transform with convention \(e^{-2\pi i\omega v}\) is \(-2iA(\omega)\), and is supported in \([-1,1]\). It is in \(L^2\), therefore also \(L^1\) on that compact interval. Fourier inversion defines an entire function
\[
G_{\rm ent}(z)=\int_{-1}^1\widehat G(\omega)e^{2\pi i\omega z}\,d\omega
\]
equal to \(G\) almost everywhere on the real line. Since \(G=0\) on \((-1,1)\), continuity makes \(G_{\rm ent}\) zero on that entire interval. The identity theorem gives \(G=0\), hence \(f=0\).

If \(Tf=0\), the upper bound in (1) implies \(Sf=\lim_ND_NTf=0\); injectivity of \(S\) gives \(f=0\). The spectral consequences follow from compact self-adjoint spectral theory.

## 5. Published comparison and exact limits

The periodic identity underlying (5) is Davenport's classical identity. The exact covariance (3) is printed in:

P. Codecà and N. Taddia, *\(L^2\) expansions in series of fractional parts*, Rendiconti del Seminario Matematico, Università e Politecnico di Torino **60** (2002), no. 1, 17–32. The introduction, printed pp.17–18, records the Davenport identity and an \(O(\log N/N)\) squared \(L^2\) error; formula (11), printed p.21, records precisely (3). Primary PDF: <https://emis.de/ft/46932>. These passages were read during this recovery. The \(O(1/N)\) estimate here is the elementary tail summation (4) applied to that published covariance. No assertion that it is a new best-known estimate is made.

The precise product kernel is equation (1.1) of:

N. Watt, *On eigenfunctions of the kernel \(1/2+\lfloor1/(xy)\rfloor-1/(xy)\)*, arXiv:1912.01716v1, 3 December 2019, <https://arxiv.org/pdf/1912.01716v1>. Equation (1.4), printed pp.2–3, chooses a maximal orthonormal system **among nonzero-eigenvalue eigenfunctions**. It does not establish completeness in the whole ambient \(L^2\) space. Theorem 4.16, printed p.42, expands the particular range element \(P=-\lambda TQ\), defined in (4.34); such range expansions also hold for a compact self-adjoint operator with nontrivial nullspace.

The sharper comparison is N. Watt, *On eigenvalues of the same kernel, II*, arXiv:1812.01039v2, 24 August 2023, <https://arxiv.org/pdf/1812.01039v2>, **Corollary 4.5, printed p.19**. For Watt's operator \(B_K=T\), it proves noninvertibility and the dichotomy \(\dim\ker T\in\{0,\infty\}\); it does not select the zero-dimensional alternative. This follows there from the compact Hankel criterion in Theorem 4.3, attributed to Megretskii–Peller–Treil. Thus injectivity here is not merely a restatement of that corollary. Once injectivity is supplied, completeness follows by compact self-adjoint spectral theory; it is not a separate new spectral method.

Both complete PDF texts were searched for injectivity, nullspace/`ker`, completeness, orthonormality, Davenport, Möbius, dilation and sine-transform terminology, and the neighboring relevant statements were read. The older arXiv:1812.01039v1 text was also checked for these terms. No Möbius-to-sine reduction or assertion of injectivity was located in these sources. Targeted literature searches did not identify an earlier instance of this exact product-kernel reduction. This establishes the specific comparisons just given, not an exhaustive claim of originality. The approximation comes from the classical periodic identity through (7); the injectivity argument is the classical Fourier support-gap argument written out in Section 4.

For the sole prime-counting input in (6), a precise primary reference is D. J. Newman, *Simple analytic proof of the prime number theorem*, The American Mathematical Monthly **87** (1980), no. 9, 693–696, DOI: <https://doi.org/10.1080/00029890.1980.11995126>, JSTOR 2321853. The introduction on p.693 states the standard form \(\pi(N)\sim N/\log N\) and distinguishes the two proofs; the concluding page is p.696. The scanned primary article was accessible through the university mirror <https://www.math.stonybrook.edu/~moira/mat331-spr10/papers/1980%20NewmanSimple%20Analytic%20Proof%20of%20the.pdf>; these pages were inspected. Direct access to the publisher's landing page failed during this recovery. This access limitation affects no unproved input beyond the explicitly cited classical theorem.

The concrete application retained here is the Möbius-dilation approximation to this particular product kernel, with its exact pullback measure and its exact limiting power exponent (2). No optimal logarithmic factor or asymptotic equivalent in (1) is asserted. It is distinct from the already public local Dirichlet-polynomial energy theorem and from the three already public worked applications.

The ratio kernel \(\{\theta/y\}\) is a different operator. No assertion about its nullspace is deduced here. Even though \(T\) has dense range, the bound for \(D_NT\) controls a preimage norm; it does not imply that \(D_N\) is uniformly bounded. The notebook records further quantitative limitations in SQ101 and SQ105–SQ114, which remain compatible with this proposition.

## 6. Private derivation locator

Exact snapshot U: research-state-updated.txt, 30,601 lines, SHA-256
b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52.

- U24622–24798: SQ98–SQ103, including covariance, composition, injectivity, operator-norm caveat and eigenfunction context.
- U24799–24935: SQ104–SQ109, including the prime-coefficient lower bound, clipping limitations and distinction from the ratio kernel.
- U24936–25058: SQ110–SQ114, retaining the ratio operator's arithmetic rank-one term and the adjoint orientation.
- U298–302 and U482–497: navigation/current-position summaries.

The complete U snapshot was searched for SQ92–SQ114, the Davenport source, product-kernel injectivity and related correction terms. No later mathematical retraction of the retained argument was found. Later ratio-kernel and cutoff statements preserve the distinctions above. The final MJ104 external-claim section contributes no input to this deduction.
