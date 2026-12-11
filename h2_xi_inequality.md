# A strict size-two Hankel inequality for a logarithmic derivative of xi

Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in.

Recovered 11 December 2026. AI assistance was used for source recovery, proof review and drafting. This note reconstructs the existing derivation in U15610–15726; it contains no new experiment or RH proof search. No novelty or external refereeing is claimed.

## 1. Statement, normalization and inputs

Use the standard entire completion
\[
\xi(w)=\tfrac12w(w-1)\pi^{-w/2}\Gamma(w/2)\zeta(w),
\qquad F(s)=\frac{\xi(1/2+\sqrt{s})}{\xi(1/2)},\qquad g(s)=F'(s)/F(s).
\]
Evenness about \(1/2\) makes \(F\) entire and independent of the square-root choice. It is **not** the function \(\Xi(\sqrt{s})\) under the usual convention \(\Xi(t)=\xi(1/2+it)\).

**Recovered theorem.** For every \(s\ge0\), \(g(s)>0\) and
\[
D(s):=g(s)g''(s)-2g'(s)^2>0.
\tag{1}
\]
Consequently \(1/g\) is strictly concave and
\[
\begin{pmatrix}g&-g'\\-g'&g''/2\end{pmatrix}\succ0.
\]
The proof gives \(D(s)>3.95\cdot10^{-30}\) for \(0\le s\le10^6\), and
\[
D(s)>\frac{(\log s)^2}{13\,600\,000s^3}\quad(s\ge10^6).
\tag{2}
\]
This is a deduction from two published unconditional inputs, not from global RH:

* Platt–Trudgian [1, Theorem 1]: every nontrivial zero with \(0<\gamma\le H:=3\cdot10^{12}\) is critical. Their actual verified height is \(3\,000\,175\,332\,800\).
* Trudgian [2, Corollary 1]: with \(N(T)=\#\{\rho:\ 0<\Im\rho<T\}\), multiplicities included,
\[
|N(T)-A(T)|\le E(T),\quad
A(T)=\frac{T}{2\pi}\log\frac{T}{2\pi e}+\frac78,
\quad E(T)=\frac15\log T+\frac3{10}\log\log T+3,
\quad T\ge e.
\tag{3}
\]
This deliberately weak envelope follows from the sharper coefficients \(0.111,0.275,2.450+0.2/T_0\) in [2], taking \(T_0=e\). Bounds for either endpoint convention follow by one-sided limits. The original verification computations are cited, not rerun here.

We also use the classical xi functional equation, its Hadamard product and Riemann's theta integral. Their exact forms needed below are displayed, so no numerical zero table is required.

## 2. Low ordinates, counting and the product

Write \(\psi(x)=\sum_{n\ge1}e^{-\pi n^2x}\). Riemann's integral gives
\[
\xi(1/2+it)=\frac12-(t^2+\tfrac14)
\int_1^\infty\psi(x)x^{-3/4}\cos\bigl((t/2)\log x\bigr)\,dx.
\tag{4}
\]
For \(|t|\le1\), the absolute integral is less than
\[
\sum_{n\ge1}\frac{e^{-\pi n^2}}{\pi n^2}
<\frac{1/60}{1-1/1000}=\frac{50}{2997}<\frac1{50}.
\]
Indeed \(n^2\ge1+3(n-1)\), \(\pi>3\), \(e^3>20\), \(e^9>1000\). Hence \(\xi(1/2+it)>19/40\). Finite verification through \(H\) now excludes **all** nontrivial zeros with \(0<\gamma\le1\), including off-line zeros. This supplies the low-ordinate bound used later; it is not inferred from an unreported table.

Equation (3) gives a zero with \(0<\gamma_a<40\): for example \(A(40)>39/8\), using \(2\pi<20/3\), \(e<3\), \(\log2>2/3\), whereas \(E(40)<17/4\), using \(\log40<4\) and \(\log4<3/2\). Thus \(N(40)>5/8>0\). These elementary bounds unpack the source's positive lower count; no new zero computation is involved. Also \(A'(T)>2/7\) on \([61,100]\) and \(E(100)<23/5\), so
\[
N(100)-N(61)>39\frac27-2\frac{23}5=\frac{68}{35}>0.
\tag{5}
\]
Thus a second ordinate satisfies \(60<\gamma_b<100\); both selected zeros are critical by [1]. For the derivative estimate, use \(2\pi<7\), \(61/(2\pi)>8>e^2\); for the error use \(\log100<5\), \(\log\log100<2\).

We will use the consequences
\[
N(y)\le y\log y\ (y\ge100),\qquad
N(y)\le4+y\log(2+y)\ (y>0).
\tag{6}
\]
For \(y\ge e\), (3) gives \(N(y)\le(y/6+1/2)\log y+31/8\), which implies both stated estimates in their ranges. For \(y<e\), (3) at \(e\) gives \(N(e)<4.075\), hence \(N(y)\le4\) by integrality. In particular \(N(100)<10^4\).

Index all upper-half-plane nontrivial zeros with multiplicity by
\(\rho_j=1/2+\delta_j+i\gamma_j\), \(|\delta_j|<1/2\), and put
\[
\lambda_j=(\gamma_j-i\delta_j)^2.
\]
The even centered xi function gives the genus-zero product
\[
F(s)=\prod_j(1+s/\lambda_j),\qquad
g^{(k)}(s)=(-1)^kk!\sum_j(s+\lambda_j)^{-k-1}.
\tag{7}
\]
The order of \(F\) is \(1/2\); alternatively (6) directly proves \(\sum_j|\lambda_j|^{-1}<\infty\). These facts justify the product and locally uniform differentiated sums. Because \(\gamma_j>1\), \(\Re\lambda_j>0\). Conjugate pairs make (7) real and each paired contribution to \(g\) positive. Thus \(g(s)>0\) on \(s\ge0\).

## 3. Paired perturbation from the real-ordinate model

Set
\[
g_0(s)=\sum_j(s+\gamma_j^2)^{-1}.
\]
All actual ordinate multiplicities remain present, including both members of an off-line pair. For \(m=1,2,3\), write
\[
f_m(d)=[s+(\gamma-id)^2]^{-m},\qquad
f_m''(d)=\frac{2m[s-(2m+1)(\gamma-id)^2]}
{[s+(\gamma-id)^2]^{m+2}}.
\]
For \(\gamma>H\), \(|d|\le1/2\), \(\theta=(4H^2)^{-1}\),
\[
|s+(\gamma-id)^2|\ge(1-\theta)(s+\gamma^2),
\quad |s-(2m+1)(\gamma-id)^2|
\le(2m+1)(1+\theta)(s+\gamma^2).
\]
The symmetric Taylor remainder cancels the first derivative and gives
\[
\left|\frac{f_m(\delta)+f_m(-\delta)}2-f_m(0)\right|
\le \frac{m(2m+1)(1+\theta)}{4(1-\theta)^{m+2}}
(s+\gamma^2)^{-m-1}.
\tag{8}
\]
For \(H\ge10\) its coefficients are less than \(1,3,6\), respectively. The average in (8) is the real part of each summand. Summing over both members already counts their multiplicities, so there is no extra factor two.

With \(C_0=1,C_1=3,C_2=6\), finite verification and (8) imply
\[
|g^{(k)}-g_0^{(k)}|
\le k!C_k\sum_{\gamma_j>H}(s+\gamma_j^2)^{-k-2}
\le\frac{C_k}{H^2}|g_0^{(k)}|\quad(k=0,1,2).
\tag{9}
\]
From (6), Stieltjes integration, with its negative endpoint term discarded, gives for \(Y\ge100, p>1\),
\[
\sum_{\gamma_j>Y}\gamma_j^{-p}
\le p\int_Y^\infty y^{-p}\log y\,dy
=pY^{1-p}\left(\frac{\log Y}{p-1}+\frac1{(p-1)^2}\right).
\tag{10}
\]
Using \(Y=H\), \(p=4,6,8\), \(\log H<30\), and the factors \(1,3,12\) from (9), we obtain uniformly on \(s\ge0\)
\[
|g-g_0|<2\cdot10^{-36},\quad
|g'-g_0'|<5\cdot10^{-61},\quad
|g''-g_0''|<2\cdot10^{-85}.
\tag{11}
\]
Let \(D_0=g_0g_0''-2(g_0')^2\). If the three absolute errors are bounded by \(\varepsilon_0,\varepsilon_1,\varepsilon_2\), then
\[
|D-D_0|\le\varepsilon_0g_0''+\varepsilon_2g_0+
\varepsilon_0\varepsilon_2+4\varepsilon_1|g_0'|+2\varepsilon_1^2.
\tag{12}
\]
Cauchy–Schwarz gives \((g_0')^2\le g_0g_0''/2\). Inserting the relative errors (9) into (12) therefore yields
\[
|D-D_0|\le(13/H^2+15/H^4)g_0g_0''
<2\cdot10^{-24}g_0g_0''.
\tag{13}
\]

## 4. Compact interval, including zero

Symmetrizing the absolutely convergent sums gives
\[
D_0(s)=\sum_{i,j}\frac{(\gamma_i^2-\gamma_j^2)^2}
{(s+\gamma_i^2)^3(s+\gamma_j^2)^3}.
\tag{14}
\]
The two ordered cross terms from (5) and \(\gamma_a<40\) imply
\[
D_0(s)\ge\frac{8\cdot10^6}{(s+1600)^3(s+10000)^3}
>4\cdot10^{-30}\quad(0\le s\le10^6).
\tag{15}
\]
For the last inequality both denominator bases are less than \(1.1\cdot10^6\), whose sixth power is less than \(2\cdot10^{36}\).

There are fewer than \(10^4\) zeros through 100, each with \(\gamma>1\). Equation (10), now with \(Y=100\) and \(p=2,4,6\), bounds the remaining sums. Consequently
\[
g_0<10001,\quad |g_0'|<10001,\quad g_0''<20001.
\]
Equations (11)–(12) give \(|D-D_0|<5\cdot10^{-32}\), proving \(D>3.95\cdot10^{-30}\) throughout this interval, including \(s=0\).

## 5. All larger shifts

Let \(X=\sqrt{s}\ge1000\), \(L=\log X>6\). Each band \([X,2X)\), \([3X,4X)\) contains at least \(XL/20\) ordinates. Indeed, \(A'(y)>L/16\) for \(y\ge X\), since \(2\pi<7\), \(\log(2\pi)<2\). The two endpoint errors are below \(3L\): use \(E(4X)\le(L+2)/5+3L/10+3\). Thus
\[
N(2X)-N(X),\ N(4X)-N(3X)
>XL/16-3L\ge XL/20
\]
because \(X\ge240\). The half-open convention includes exactly the intended ordinates.

For \(a=(s+\gamma_i^2)^{-1}\) in the first band and \(b=(s+\gamma_j^2)^{-1}\) in the second,
\[
a\ge(5s)^{-1},\quad b\ge(17s)^{-1},\quad a-b\ge(10s)^{-1}.
\]
Their two ordered terms in (14) sum to \(2ab(a-b)^2\ge(4250s^4)^{-1}\). At least \(X^2L^2/400\) cross pairs give
\[
D_0(s)\ge\frac{L^2}{1\,700\,000s^3}.
\tag{16}
\]

For comparison with the relative error, integration by parts and (6) give
\[
g_0=2\int_0^\infty\frac{yN(y)}{(s+y^2)^2}\,dy,
\qquad g_0''=12\int_0^\infty\frac{yN(y)}{(s+y^2)^4}\,dy.
\]
After \(y=Xu\), use \(\log(2+Xu)\le\log(X+2)+\log(1+u)\), \(\log(X+2)\le L+2/X\), and \(\log(1+u)\le\sqrt{u}\). The last inequality follows by differentiating \(v-\log(1+v^2)\). The four needed integrals are
\[
\int_0^\infty\frac{u^2}{(1+u^2)^2}du=\frac\pi4,
\quad\int_0^\infty\frac{u^2}{(1+u^2)^4}du=\frac\pi{32},
\]
\[
\int_0^\infty\frac{u^{5/2}}{(1+u^2)^2}du\le\frac{16}7,
\quad\int_0^\infty\frac{u^{5/2}}{(1+u^2)^4}du\le\frac{32}{63}.
\]
The latter estimates split at 1; the former follow from the beta integral. Thus
\[
g_0\le\frac4{X^2}+\frac2X\left[\frac\pi4(L+2/X)+\frac{16}7\right]<\frac{3L}X,
\]
\[
g_0''\le\frac8{X^6}+\frac{12}{X^5}
\left[\frac\pi{32}(L+2/X)+\frac{32}{63}\right]<\frac{3L}{X^5}.
\tag{17}
\]
Both final inequalities follow already from \(X\ge1000,L>6,\pi<22/7\). Equations (16)–(17) yield \(D_0>g_0g_0''/15\,300\,000\). Therefore (13) is less than \(D_0/2\), proving (1) and the large-\(s\) bound (2). Finally \((1/g)''=-D/g^3<0\), and the displayed Hankel determinant is \(D/2>0\). This completes the recovered proof.

## 6. Prior comparison and exact limits

A targeted comparison found a direct overlapping **unrefereed primary claim** in the GettysburgResearch/riemann repository [3]. Its L-92103 defines
\(p(t)=[\xi'/\xi](1/2+\sqrt{t})/\sqrt{t}=2g(t)\)
and asserts \(pp''-2(p')^2\ge0\) on \(t>1/4\). This is exactly the non-strict form of (1) there, since its left side is \(4D(t)\). Its proof assembles positive reciprocal-concave blocks by assigning parts of a verified low-zero contribution to high off-line pairs. The original file explicitly labels completion as proposed, requiring review. The later correction [4, §3] repairs multiplicity/exhaustion issues and retains a conditional source theorem, with the actual-xi source inputs still to attach. These files were read; their underlying absorption/budget lemmas were not independently certified in this audit. They are evidence of overlap, not imported proof authority. Our proof above is independent of them and preserves its strict quantitative statement for every \(s\ge0\). **No novelty or priority claim is made.**

Sra [5, Theorem 1.2] concerns logarithmic concavity/Pólya-frequency properties of densities whose Laplace transforms are \(1/F\). Its matrix objects differ from the factorial-divided derivatives of \(F'/F\) here; this recovery did not establish a deduction of (1) from that theorem. Zhang [6, Lemmas 2–3 and Theorem 1] supplies an all-order heat-kernel/root-location framework, not this specific verified-height calculation. These comparisons do not constitute an exhaustive priority search.

The result proves only the unweighted size-two Hankel inequality. It supplies no higher-order moment positivity, Stieltjes representation or zero-location conclusion. The companion exact P2 quartic has the same size-two positivity at every shift but nonreal zeros, which concretely prevents that substitution.

## References and private derivation locator

[1] D. Platt and T. Trudgian, *The Riemann hypothesis is true up to 3·10^12*, arXiv:2004.09765v1, Theorem 1. https://arxiv.org/pdf/2004.09765

[2] T. Trudgian, *An improved upper bound for the argument of the Riemann zeta-function on the critical line II*, arXiv:1208.5846v2, Corollary 1. https://arxiv.org/pdf/1208.5846

[3] GettysburgResearch/riemann, L-92103, *The actual-Xi reciprocal Clark coordinate is concave through order three*, created 13 August 2026, commit `880d14cb4bcb`, blob `c9e68507e9d2e7e1e7b156eaab70ce7dc1d6d521`. https://github.com/GettysburgResearch/riemann/blob/880d14cb4bcb/claims/lemmas/L-92103-the-actual-xi-reciprocal-clark-coordinate-is-concave-through-order-three.md

[4] Same repository, *Corrected mathematical state*, `research/integrated/2026-09-06/MATHEMATICS.md`, §3, accessed 11 December 2026. https://github.com/GettysburgResearch/riemann/blob/main/research/integrated/2026-09-06/MATHEMATICS.md

[5] S. Sra, *On some positivity properties of the Riemann Xi function*, v3, 2 November 2026, Theorem 1.2. https://suvrit.github.io/papers/riem-xi/riem-xi-v3.pdf

[6] R. Zhang, *On certain genus 0 entire functions*, arXiv:2206.05104v8, 24 December 2023. https://arxiv.org/pdf/2206.05104

Primary PDFs [1], [2], [5], [6] were accessible and relevant statements read; the notebook's arXiv HTML endpoints were inaccessible. [3] was recovered through the GitHub file connector after ordinary web retrieval failed; [4] was readable directly. No unavailable dependency is silently counted as a checked proof.

Private source U: 30,601 lines, SHA-256 `b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52`. Definition/product/count antecedents: U15305–15333. Complete H2 argument: **U15610–15726**. The adjacent limitation/control is U15728–15763. No later retraction was found in the source-index/correction audit. The current public Möbius manuscript and three applications at commit `8498eec2d3d631b1c55019608547f8eda66d773f` do not contain H2.
