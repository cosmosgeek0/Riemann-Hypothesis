# Original N = 3 interval certificate: exact recovery and dependencies

Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in.

AI assistance was used for source recovery, mathematical review and this description. No new numerical experiment or execution of the verifier was performed in this preservation pass.

## What has been recovered

The adjacent n3_original_verifier.py is the **byte-for-byte program body** between BEGIN_FIXED_N3_VERIFIER_PYTHON and END_FIXED_N3_VERIFIER_PYTHON in the complete updated notebook U, lines 13893–14186.

- Program: 11,435 bytes.
- SHA-256: 0af01e737ae8d286cf60432c7078c23fdf43439a8767041f305f35578c42e0b5.
- U: 30,601 lines, SHA-256 b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52.
- The program uses only decimal and fractions from the Python standard library.
- It contains its own directed interval operations, elementary-function enclosures, all matrix inputs, exact rational LDL calculation and tail comparisons. No external table, matrix file, numerical library, seed or network access is required.

An independent reader may run it with:

~~~sh
python3 n3_original_verifier.py
~~~

The notebook records successful execution and independent reruns at U14189–14197. That historical record is not presented as a new successful run.

## Exact finite object

The code takes

\[
R=21/20,\quad L=21/10,\quad m=48,\quad
h'=3/10,\quad \epsilon=3/5,\quad \eta=1/500,
\]

and the prime shifts \(\pm\log2,\pm\log3\), with coefficients
\(c_n=\log n/\sqrt n\). It uses 1,024 positive log-linear integration cells on \([0,R]\), 80-digit directed arithmetic, and exact rational inertia on two parity blocks.

Define
\[
\Phi(x)=2\sum_{n\ge1}(2\pi^2n^4e^{9x/2}-3\pi n^2e^{5x/2})
e^{-\pi n^2e^{2x}}\quad(x\ge0),
\qquad \Phi(-x)=\Phi(x),
\]
\[
M=\tfrac12,\quad
a(x)^2=\frac{M\Phi(x)}{\cosh(x/2)},\quad
c_0=-\gamma_{\!E}-\frac{\pi}{2}-3\log2-\log\pi,
\]
\[
q_k=2k+\tfrac12,\qquad
\psi(v)=2\sum_{k\ge0}\frac{v}{q_k(q_k^2+v)}.
\]

On \(I=(0,L)\), take the normalized cosine basis \(e_0=L^{-1/2}\), \(e_j=(2/L)^{1/2}\cos(j\pi x/L)\), \(j\ge1\), and evaluate \(a\) at \(x-R\). Let \(J\) be the compression of the four prime shifts to \(I\), \(P_m\) the first 48 cosine modes, and

\[
C_J=P_mJ^2P_m-(P_mJP_m)^2,\qquad
C_h=P_m(h'+\eta a^{-2})^{-1}P_m.
\]

Every entry of \(J^2\) retains its two-step overlap with \(I\); the mixed 2/3 paths are included. A positive upper integration density gives \(C_{\rm up}\ge C_h\), and interval row-radius bounds give a rational lower matrix \(K_{\rm lo}\) for

\[
\operatorname{diag}(\psi((j\pi/L)^2)+c_0)
-P_mJP_m-\epsilon^{-1}C_J-h'I.
\]

The exact rational blocks tested are

\[
\begin{pmatrix}
-C_{\rm up}&I\\
I&K_{\rm lo}-10^{-3}I
\end{pmatrix}.
\]

The notebook's recorded negative/positive counts are \(25/23\) in the even block and \(24/24\) in the odd block. The first 24 directions in each block belong to \(-C_{\rm up}\). Removing them by block congruence leaves one negative and 47 positive directions for the shifted 48-mode lower matrix.

The program additionally checks the high-mode lower bound \(>9/10=h'+\epsilon\), the pointwise-density enclosure, matrix error allowances, the theta exterior envelope, the scalar exterior Schur inequality and the finite-prime norm-tail bound \(b_3<1/500\).

## What the program does not establish by itself

Passing its assertions certifies these finite enclosures and exact inertias. The interpretation as a whole-line spectral theorem also uses the following written arguments, all present in U:

| Dependency | Exact source | Role |
|---|---|---|
| Positive theta jump generator and its one-dimensional kernel | 9627–9820 | Defines the operator and the probability-space normalization |
| Exact diagonal cancellation and distinction between two finite-prime truncations | 10006–10057 | Identifies \(A_3\) as retaining the full diagonal and truncating only the off-diagonal prime sum |
| Original closed form and operator domain | 11653–11710 | Justifies the maximal logarithmic form description and compact smooth core |
| Complete Bernstein symbol and layer normalization | 12799–12864 | Identifies the multiplier \(\psi(t^2)\) |
| Zero-extension/Neumann boundary identity and common form domain | 12956–13045 | Supplies the bounded positive boundary correction; it is dropped in the lower certificate |
| Positive-potential Schur minimization | 13080–13106 | Converts the finite lower matrix into a lower bound for the actual interval operator |
| Analytic theta and exterior bounds underlying the original certificate | 13141–13262 | Supplies complex-disk tail estimates and the legitimate sharp core/exterior decomposition |
| N = 3 analytic refinements | 13667–13883 | Supplies all mixed-prime overlaps, log-density curvature, exact cell integration, and improved exterior constants |

In ordinary \(L^2(dx)\), with \(S_\ell f(x)=f(x-\ell)\), the finite-prime operator is the closed-form realization

\[
A_3=\tfrac12 I+
M_a\left[
\psi(-d^2/dx^2)+c_0I
-\sum_{n=2,3}\frac{\log n}{\sqrt n}(S_{\log n}+S_{-\log n})
\right]M_a.
\]

Its form domain is \(\{u\in L^2:au\in D(\psi(-d^2/dx^2)^{1/2})\}\).
The full \(A\) retains all von Mangoldt prime-power shifts. It is the positive theta jump generator under the unitary change of density described in U.

With the stated analytic dependencies, the recorded conclusions are

\[
\lambda_2(A_3^I)>\frac{249}{500},\qquad
\lambda_2(A_3)>\frac{497}{1000},\qquad
\operatorname{gap}(A)>\frac{99}{200}.
\]

The last step uses the full norm estimate \(\|A_3-A\|\le b_3<1/500\) and the known simple zero eigenvalue of \(A\). This is one fixed numerical cutoff. It asserts neither the endpoint gap \(1/2\) nor a theorem uniform in the prime cutoff.

## Later corrections checked

- U14387–14395 explicitly retains both fixed certificates while rejecting the proposed uniform scaling mechanism.
- U14784–14792 says the fixed verifier sources were unchanged.
- U15086–15140 corrects a subsequent cutoff argument: its min–max transfer must use two different subspaces, and a zero-extended constant has a first-order boundary term. It retains the \(99/200\) bound.
- U18310–18344 separates failure of sharp curvature from a spectral-gap upper bound, again retaining \(99/200\).
- Later locator matches at U18532, U18743, U19019 and U19171 also retain the certificate; those matches are not claimed as independent complete proof audits.

The later domain arguments concern the zero-extension logarithmic form, not an illicit substitution of a periodic or spectral-Neumann operator for the whole-line core. The actual N3 derivation uses the positive boundary correction in the correct direction.

## Classical method and distinct archived application

The verification method is classical. Directed rounding and repeated interval inclusion enclose the real matrix entries; exact rational linear algebra then determines the inertia of a rational comparison matrix. The accessed primary methods comparison is S. M. Rump, *Verification methods: Rigorous results using floating-point arithmetic*, **Acta Numerica 19** (2010), 287–449, DOI [10.1017/S096249291000005X](https://doi.org/10.1017/S096249291000005X). In the author's [corrected PDF](https://www.tuhh.de/ti3/rump/intlab/ActaNumerica2010.pdf), §4, equations (4.1)–(4.3), §5.3, equations (5.14)–(5.15), §5.5, equations (5.16)–(5.17), and §9, equation (9.3), were read on 11 December 2026. They supply the directed-rounding and inclusion principles, not a verification of this particular Python implementation.

The block-inertia step is the classical Schur-complement congruence, commonly called Haynsworth inertia additivity. Its original reference is E. V. Haynsworth, *Determination of the inertia of a partitioned Hermitian matrix*, **Linear Algebra and its Applications 1** (1968), 73–81, DOI [10.1016/0024-3795(68)90050-5](https://doi.org/10.1016/0024-3795(68)90050-5). The DOI and publisher full text were inaccessible in this pass; that paper is a historical reference, not an unchecked proof dependency. The exact finite reasoning needed here is as follows.

If a symmetric real matrix \(A\) has a symmetric rational approximation \(M\) and interval bounds prove
\(\max_i\sum_j|A_{ij}-M_{ij}|\le r\), then
\[
|v^T(A-M)v|
\le\frac12\sum_{i,j}|A_{ij}-M_{ij}|(v_i^2+v_j^2)
\le r\|v\|^2.
\]
Thus \(M-rI\le A\le M+rI\) in quadratic-form order. This is the justification for the row-radius allowances in the code. Finite decimals converted to Fraction are exact rationals. Provided each asserted pivot is nonzero, the displayed recursion in rational_ldl gives the exact identity \(H=LDL^T\), with \(L\) unit lower triangular and \(D\) its returned diagonal. The invertible change of variable \(w=L^Tv\) makes the quadratic form \(v^THv\) equal to \(w^TDw\), so the signs of those rational pivots count its positive and negative directions.

Finally, for symmetric invertible \(A\), direct multiplication gives
\[
\begin{pmatrix}I&0\\-B^TA^{-1}&I\end{pmatrix}
\begin{pmatrix}A&B\\B^T&D\end{pmatrix}
\begin{pmatrix}I&-A^{-1}B\\0&I\end{pmatrix}
=\begin{pmatrix}A&0\\0&D-B^TA^{-1}B\end{pmatrix}.
\]
This invertible congruence proves inertia additivity. In the archived block, \(A=-C_{\rm up}\), \(B=I\), and \(D=K_{\rm lo}-10^{-3}I\); its remaining block is \(K_{\rm lo}-10^{-3}I+C_{\rm up}^{-1}\). The first 24 negative pivots certify \(C_{\rm up}>0\) in each parity block. Subtracting these 24 negative directions from the recorded full-block inertias gives the stated finite count. This argument requires no inaccessible matrix theorem.

The distinct item being preserved is the fully specified N = 3 matrix and enclosure input, including the mixed 2/3 overlap paths, positive log-linear integration bound, rational comparison margins and original replay program. It is an archived application of these established methods, not a new inertia algorithm. The finite reasoning above does not establish the whole-line operator dependencies listed earlier, and no new run was made.

## Preservation judgment

The existing code is fully specified and independently replayable; it is not merely a table of uncertified eigenvalues. It deserves preservation if the auxiliary operator or numerical certification method is of interest. The short program alone must not be described as a self-contained proof of every operator-theoretic premise. Its primary reusable content is the exact finite certificate and its one-sided enclosure method. No novelty claim, fresh run, formal verification or human refereeing is asserted.
