# A fixed bounded-coefficient control for small harmonic crossings

11 December 2026

Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in.

AI assistance: OpenAI ChatGPT assisted with recovery, proof checking and drafting. This note reconstructs an existing exact example; it reports no new experiment.

**Status.** Explicit elementary negative control, with no novelty assertion. Small harmonic sums at strict adjacent crossings, together with ordinary partial sums \(o(N)\), do not force small local critical-line Dirichlet-polynomial energy for general bounded coefficients.

## Exact construction and result

Fix \(1/2<\beta<1\), and put
\[
\gamma=\frac{\pi}{\log(3/2)},\qquad r=\beta-\frac12,\qquad
0<c\le\frac1{2(1-\beta+\gamma)}.
\]
Define \(m_0=0\), \(m_n=c n^{\beta-1}\sin(\gamma\log n)\) for \(n\ge1\), and
\[
a_n=n(m_n-m_{n-1}),\quad
A_N(t)=\sum_{n\le N}a_n n^{-1/2-it},\quad
U_j=\left\lceil(3/2)^j\right\rceil,\quad N_j=U_j^2.
\]
Then this single fixed real sequence satisfies:

1. \(|a_n|\le1\) for every \(n\).
2. \(\sum_{n\le N}a_n=O(N^\beta)=o(N)\) and \(\sum_{n\le N}a_n/n=m_N\to0\).
3. For every sufficiently large \(j\), \(m_{U_j-1}m_{U_j}<0\), and \(|m_{U_j}|=O(U_j^{\beta-2})=o(1/U_j)\).
4. For every fixed \(h>0\),
\[
\int_{-h}^h|A_{N_j}(t)|^2dt
\gg_{\beta,c,h}\frac{N_j^{2\beta-1}}{\log N_j}.
\tag{1}
\]

## Proof of the scalar properties

For \(x\ge1\), differentiate \(m(x)=cx^{\beta-1}\sin(\gamma\log x)\):
\[
|m'(x)|\le c(1-\beta+\gamma)x^{\beta-2}.
\]
For \(n\ge2\), the mean-value theorem gives
\[
|a_n|\le cn(1-\beta+\gamma)(n-1)^{\beta-2}
\le2c(1-\beta+\gamma)\le1.
\]
Also \(a_1=m_1=0\). Telescoping proves the harmonic identity, and discrete summation by parts gives
\[
\sum_{n\le N}a_n=Nm_N-\sum_{n<N}m_n=O(N^\beta).
\]

The positive roots of the sine factor are \(x_j=(3/2)^j\), none of which is an integer for \(j\ge1\). Successive roots eventually have distance greater than one. Thus \(U_j-1<x_j<U_j\) straddles exactly one root for every sufficiently large \(j\), proving a strict adjacent sign change. Applying the derivative bound between \(x_j\) and \(U_j\) proves the displayed smallness.

## Critical sum at the squared crossings

Discrete Abel summation gives
\[
A_N(0)=\sqrt N\,m_N-\sum_{n<N}m_n(\sqrt{n+1}-\sqrt n).
\]
The replacement
\(\sqrt{n+1}-\sqrt n=(2\sqrt n)^{-1}+O(n^{-3/2})\)
has a summable error after multiplication by \(m_n\).
Replacing \(\sum n^{r-1}\sin(\gamma\log n)\) by its integral also has a bounded error, since the derivative of its summand has absolute value \(O(n^{r-2})\), a summable function. Integration therefore yields
\[
A_N(0)=cN^r\left[
\sin\theta-\frac{r\sin\theta-\gamma\cos\theta}
{2(r^2+\gamma^2)}\right]+O(1),
\qquad \theta=\gamma\log N.
\tag{2}
\]
At \(N=N_j\), \(\theta=2j\pi+O(1/U_j)\), and
\(N_j^r/U_j=U_j^{2\beta-2}\to0\). Hence
\[
A_{N_j}(0)\sim
\frac{c\gamma}{2(r^2+\gamma^2)}N_j^r.
\tag{3}
\]

## Local point extraction, with its constants controlled

For completeness, the general inequality used to pass from (3) to (1) is
\[
|A_N(0)|\le C_{A,h}\sqrt{\log(2N)}
\left(\int_{-h}^h|A_N(t)|^2dt\right)^{1/2}
+O_{A,h}(N^{-A}),
\tag{4}
\]
valid for every fixed \(A,h>0\) and all coefficient sequences with \(|a_n|\le1\).

Here is its elementary proof. Choose \(K=\lceil C\log(2N)\rceil\), with
\(C\ge\max(4eh,(A+3)/\log2,1)\), and let \(Q\) be the Taylor polynomial of \(A_N\) of degree less than \(K\) at zero. Real-variable Taylor remainder gives
\[
E:=\sup_{|t|\le h}|A_N(t)-Q(t)|
\le2\sqrt N\,\frac{(h\log N)^K}{K!}
\le2\sqrt N\,2^{-K}.
\]
There is no additional exponential factor: derivatives of the real-axis exponentials have modulus \((\log n)^K\).

For Legendre polynomials \(P_j(x)=(2^j j!)^{-1}(d/dx)^j(x^2-1)^j\), normalized by \(P_j(1)=1\), orthogonality has the normalization \(\int_{-1}^1P_jP_k\,dx=2\delta_{jk}/(2j+1)\). These are the \(\alpha=\beta=0\) cases of Szegő's formulas (4.3.1) and (4.3.3), cited below. The kernel
\[
R_K(x)=\sum_{j<K}(2j+1)P_j(0)P_j(x)
\]
reproduces evaluation at zero under measure \(dx/2\) on \([-1,1]\).
Its squared norm is \(\sum_{j<K}(2j+1)P_j(0)^2\le K\).
Indeed odd terms vanish and
\[
P_{2m}(0)^2=\left(\frac{\binom{2m}{m}}{4^m}\right)^2
\le\frac1{2m+1}.
\]
The equality at zero follows immediately by taking the coefficient of \(x^{2m}\) in \((x^2-1)^{2m}\) in Rodrigues' formula. The inequality follows by induction, since
\((2m+1)(2m+3)<(2m+2)^2\).
Orthogonality, followed by Cauchy–Schwarz applied to \(Q(hx)\), yields
\[
|A_N(0)|=|Q(0)|
\le\sqrt{\frac K{2h}}\|A_N\|_{L^2[-h,h]}+\sqrt K\,E.
\]
The choice of \(C\) proves (4). Substituting (3) proves (1).

## Meaning, published overlap and limits

The operation in this example prescribes a slowly decaying oscillatory harmonic sum, then obtains bounded coefficients by a discrete derivative. Its energy lower bound is established for one fixed sequence and its actual crossings. It uses neither row-dependent coefficients nor a numerical experiment.

The already public local Möbius energy paper uses the arithmetic convolution identity of the actual Möbius function. This example does not satisfy that identity. It therefore does not contradict that theorem or any claim about Möbius coefficients. Its independent use is as an exact control for a proposed argument that assumes only the scalar properties numbered 1–3.

The already public common-coefficient obstruction instead concerns a positive mean of residue-character matrices. This construction has a different coefficient sequence, test object and mechanism; it is not that diagonal argument repackaged.

The proof uses elementary Abel summation and classical Legendre orthogonality. No independent novelty claim or claim to refute a published conjecture is made. Equation (4) is the source's previously recorded SQ75 extraction argument, specialized from frequency \(2t\) to \(t\); it is included above to make the example usable without the notebook. No result about zeta-zero location enters the proof.

### Exact classical references and access

- G. Szegő, *Orthogonal Polynomials*, fourth edition, American Mathematical Society Colloquium Publications **23**, Providence, 1975, §4.3, formulas **(4.3.1)** and **(4.3.3)**, printed pp.67–68. These give Rodrigues' formula and the squared Jacobi norm; setting \(\alpha=\beta=0\) gives precisely the Legendre normalization above. The scanned book at <https://people.math.osu.edu/nevai.1/AT/SZEGO/szego=szego1975=ops=OCR.pdf> was downloaded and these pages were read. Web rendering failed, but the PDF itself was accessible. The same norm convention is tabulated in NIST DLMF, Table 18.3.1, <https://dlmf.nist.gov/18.3#T1>.
- T. M. Apostol, *Introduction to Analytic Number Theory*, Undergraduate Texts in Mathematics, Springer, 1976, **Theorem 4.2 (Abel's identity)**, printed pp.77–78. Book DOI: <https://doi.org/10.1007/978-1-4757-5579-4>; the containing chapter's publisher record is <https://link.springer.com/chapter/10.1007/978-1-4757-5579-4_5>. The publisher exposed metadata/preview, not the full chapter, during this comparison. This is an exact background reference, not an inaccessible dependency: the finite identity used above follows by substituting \(a_n/n=m_n-m_{n-1}\) and shifting the two finite sums, and all subsequent estimates are supplied here.

## Private source locator and correction chain

Exact source U: research-state-updated.txt, 30,601 lines, SHA-256
b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52.

- U29831–29865: original construction, actual crossings, Abel asymptotic and energy consequence, labeled MJ97i.
- U23989–24021: SQ75, the general fixed-window Legendre extraction with explicit growing-degree constants.
- U29746–29830: preceding actual Möbius crossing argument, read to keep the sequence distinction and the cutoff convention.
- U29867–29902: MJ98's actual Möbius fractional-part signs; these do not strengthen the scalar model or remove its missing arithmetic structure.
- U133–141 and U30294–30299: later summaries retain the scalar-countermodel qualification.
- U30436–30482: embedded replay concerns the separate actual \(U=5,7\) Möbius examples and coefficient exponents; it is not a numerical replay of MJ97i.
- U30494–30601: MJ104's external-claim audit adds no correction or input to this example.

All mentions of the MJ97i label and the scalar-countermodel language in U were compared. No later correction invalidating this example was found. The proof above retains its exact limitations.
