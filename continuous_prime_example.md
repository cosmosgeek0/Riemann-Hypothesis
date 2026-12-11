# A normalized continuous prime system with an explicit real zero

11 December 2026  
Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in

AI assistance was used for source recovery, mathematical checking and drafting.

**Status.** An explicit worked example in classical continuous generalized-prime theory, recovered from an existing notebook. No novelty or priority claim is made. The example has a positive primitive-prime density, unit mass at the identity, integer-count leading coefficient exactly one and bounded counting error. Its zeta function nevertheless has the real zero \(3/4\). It is a continuous measure system, not a sequence of discrete generalized primes or a counterexample concerning ordinary primes.

## 1. Definitions and result

For locally finite measures on \([1,\infty)\), use multiplicative convolution, characterized by
\[
\int h\,d(\mu*\nu)=\iint h(xy)\,d\mu(x)d\nu(y).
\]
Its identity is \(\delta_1\). The Mellin transform is
\[
\widehat\mu(s)=\int_{1^-}^{\infty}x^{-s}\,d\mu(x).
\]
A continuous prime system here means nonnegative measures \(d\pi,d\Pi,dN\), with no atom of \(d\pi,d\Pi\) at 1, satisfying
\[
\Pi(x)=\sum_{k\ge1}\frac{\pi(x^{1/k})}{k},
\qquad
dN=\exp_*(d\Pi):=\sum_{j\ge0}\frac{(d\Pi)^{*j}}{j!}.
\tag{1}
\]
This is Hilberdink's genuine generalized-prime condition, including positivity of the primitive measure \(d\pi\); positivity of \(d\Pi\) alone would only give his outer system.

**Proposition.** The measure
\[
dN=\delta_1+\left(1+\frac{21}{4}x^{-2}\right)1_{x>1}\,dx
\tag{2}
\]
belongs to a continuous prime system. For \(x\ge1\),
\[
N(x)=x+\frac{21}{4}(1-x^{-1}),
\qquad
Z(s):=\widehat N(s)
=\frac{(s-\frac34)(s+7)}{(s-1)(s+1)}.
\tag{3}
\]
The Mellin transform initially converges for \(\Re s>1\); its rational continuation has a simple zero at \(s=3/4\). The primitive density is strictly positive for every \(x>1\).

## 2. The logarithmic measure and exact primitive inversion

Integration of (2) proves (3). Define
\[
d\Pi(x)=\frac{1+x^{-2}-x^{-1/4}-x^{-8}}{\log x}\,dx
\quad(x>1).
\tag{4}
\]
Its numerator is the sum of the two positive differences
\((1-x^{-1/4})+(x^{-2}-x^{-8})\). Its density has the finite positive limit \(25/4\) at 1.

Frullani's integral gives, for real \(s>1\), and hence on that half-plane with the branch tending to zero at \(+\infty\),
\[
\widehat\Pi(s)
=\log\frac{s-\frac34}{s-1}
 +\log\frac{s+7}{s+1}
=\log Z(s).
\]
The convolution exponential converges locally, since \(d\Pi\) is locally finite and has finite positive Laplace mass after the logarithmic change of variable. Equality of its Mellin transform with \(Z\), followed by uniqueness, proves the second identity of (1).

To prove the stronger primitive-prime assertion, introduce the classical entire function
\[
f(v)=\sum_{j\ge1}\frac{v^j}{j!\zeta(j+1)}
    =\sum_{n\ge1}\frac{\mu(n)}n(e^{v/n}-1),
\qquad
g(v)=f(v)+f(-v)-f(3v/4)-f(-7v).
\tag{5}
\]
The equality follows by absolute summation on compact sets. Set
\[
d\pi(x)=\frac{g(\log x)}{x\log x}\,dx,\qquad x>1.
\tag{6}
\]
To check inversion explicitly, let
\[
L(v)=e^v+e^{-v}-e^{3v/4}-e^{-7v}.
\]
Then \(d\Pi(e^v)=L(v)\,dv/v\) and
\[
g(v)=\sum_{n\ge1}\frac{\mu(n)}n L(v/n),\qquad
L(v)=\sum_{k\ge1}\frac1k g(v/k).
\]
Both series and the double series used to combine them converge locally absolutely, since \(L(v)=O(v)\) near zero and
\(\sum_{m\ge1}d(m)m^{-2}<\infty\).
Integrating the second identity against \(dv/v\) proves the first identity of (1). Moreover \(g(v)=25v/(4\zeta(2))+O(v^2)\), so (6) is locally finite at 1. It remains to show \(g(v)>0\) for \(v>0\).

## 3. Positivity for \(v\ge2\)

All coefficients of \(f(v)-f(3v/4)\) are positive. The elementary strict bounds
\[
\zeta(2)<5/3,\quad \zeta(3)<5/4,\quad
\zeta(4)<10/9,\quad \zeta(5)<21/20,\quad \zeta(6)<33/32
\]
follow from partial sums and the integral test. Its first five terms at \(v=2\) therefore give
\[
f(v)-f(3v/4)>
\frac3{10}+\frac7{10}+\frac{111}{160}
 +\frac{125}{288}+\frac{71}{360}
=\frac{93}{40}\qquad(v\ge2).
\tag{7}
\]
On the other hand,
\[
|f'(-t)|\le\sum_{n\ge1}n^{-2}e^{-t/n}
\le\frac1t+\frac4{e^2t^2}.
\]
The last step uses the integral-plus-maximum bound for the nonnegative unimodal function \(u^{-2}e^{-t/u}\) on \(u>0\). Its integral is \(1/t\) and its maximum is \(4/(e^2t^2)\). Consequently
\[
|f(-v)-f(-7v)|
\le\log7+\frac4{e^2}\frac6{7v}
<2+\frac{12}{49}\qquad(v\ge2).
\]
Together with (7), this gives the uniform lower bound
\[
g(v)>\frac{157}{1960}>0\qquad(v\ge2).
\tag{8}
\]

## 4. Exact certificate for \(0<v\le2\)

The existing notebook contains the complete rational certificate for this remaining interval. It uses \(J=80\), not samples of \(g\). For \(1\le j\le J\), put
\[
a_j=1+(-1)^j-(3/4)^j-(-7)^j,\qquad k=j+1,
\]
\[
\ell_k=\sum_{n=1}^{20}n^{-k}
 +\frac{1}{(k-1)21^{k-1}},
\quad
u_k=\sum_{n=1}^{20}n^{-k}
 +\frac{1}{(k-1)20^{k-1}}.
\]
The integral test gives \(\ell_k<\zeta(k)<u_k\). Define a coefficientwise lower polynomial
\[
P(v)=\sum_{j=1}^{80}
\frac{a_j v^{j-1}}{j!\,q_j},
\qquad
q_j=\begin{cases}u_{j+1},&a_j\ge0,\\
\ell_{j+1},&a_j<0.\end{cases}
\]
Writing \(P(2t)=\sum_{i=0}^{79}c_i t^i\), its degree-79 Bernstein coefficients are exactly
\[
b_k=\sum_{i=0}^k c_i\frac{\binom{k}{i}}{\binom{79}{i}},
\qquad0\le k\le79.
\tag{9}
\]
The retained certificate checks \(b_k>1/10\) for all 80 values. Since Bernstein basis functions are nonnegative and sum to one on \([0,1]\), this proves \(P(v)>1/10\) for \(0\le v\le2\).

For the omitted tail of \(g(v)/v\), use \(|a_j|\le4\cdot7^j\) and \(1/\zeta(j+1)\le1\):
\[
\left|\sum_{j=81}^{\infty}
\frac{a_jv^{j-1}}{j!\zeta(j+1)}\right|
\le \frac{2\cdot14^{81}}{81!}\frac{82}{82-14}
<10^{-27}.
\tag{10}
\]
Thus (9)–(10) yield \(g(v)/v>1/10-10^{-27}\) on \(0<v\le2\), completing positivity.

**Certificate provenance.** The accompanying continuous_prime_certificate.py is the existing code at U7827–7843, extracted without changing its arithmetic. U7821–7825 and U7869–7872 record successful exact runs by the earlier worker and coordinator. In this final preservation pass the formulas, zeta enclosures, conversion to Bernstein coefficients and analytic tail justification were checked by inspection; the 80 rational comparisons were not re-executed, in keeping with the instruction against new experiments. The code is provided so an independent researcher can replay the existing certificate. Its only dependencies are Python's standard-library Fraction, factorial and comb. It uses no floating point or special-function evaluator.

## 5. An exact inverse and the limit of the example

Partial fractions give
\[
\frac1{Z(s)}
=1-\frac{7/124}{s-\frac34}-\frac{192/31}{s+7}.
\]
Therefore the convolution inverse is
\[
dM=\delta_1-\frac7{124}x^{-1/4}\,dx-\frac{192}{31}x^{-8}\,dx.
\tag{11}
\]
For any nonzero nonnegative continuous compactly supported \(W\) on \((0,\infty)\), define
\(\widehat W(s)=\int_0^\infty W(u)u^{s-1}du\).
For all sufficiently large \(X\), direct substitution in (11) gives
\[
\int W(x/X)\,dM(x)
=-\frac7{124}\widehat W(3/4)X^{3/4}
 -\frac{192}{31}\widehat W(-7)X^{-7}.
\]
The identity atom contributes zero once \(1/X\) is below the support of \(W\). Consequently its squared critical integral against \(dX/X^2\), over any fixed lower cutoff to \(D\), has leading term
\[
2\left(\frac7{124}\widehat W(3/4)\right)^2D^{1/2}.
\]
This is an exact control demonstrating that positive primitive primes and \(N(x)=x+O(1)\) do not force square-root inverse cancellation for continuous systems. It supplies no conclusion for ordinary discrete primes or for the ordinary Riemann zeta function.

## 6. Primary comparison and private derivation locator

The classical framework and the entire function in (5) are already explicit in:

1. T. Hilberdink, *Generalised prime systems with periodic integer counting function*, Acta Arithmetica **152** (2012), 217–241, DOI 10.4064/aa152-3-1. Section 1.3, Definitions 1.2–1.3 distinguish outer systems from genuine primitive-prime systems; the appendix on printed pp.238–240 uses \(f(v)\) and the positivity condition for \(N(x)=c(x-1)+1\). Primary publisher PDF: https://www.impan.pl/shop/en/publication/transaction/download/product/83080.
2. J.-C. Schlage-Puchta, *Continuous prime systems satisfying \(N(x)=c(x-1)+1\)*, arXiv:2110.00995v1 (3 October 2021), §1 and Theorem 1. Primary author PDF: https://arxiv.org/pdf/2110.00995. This restates the same inversion and positivity criterion for the exact-linear-count family.

Both primary PDFs were accessed at those passages. The arXiv HTML pages were inaccessible in this pass; the PDFs supplied the needed text. No inaccessible reference is a premise.

The published family already gives \(\widehat N(s)=(s-1+c)/(s-1)\), with a zero at \(1-c>1/2\) when \(0<c<1/2\). Thus the broad phenomenon is classical. The distinct reusable feature of the present explicit example is simultaneous normalization \(N(1)=1\) and \(N(x)=x+O(1)\), with the exact rational transform and the compact positivity certificate. The cited family does not directly provide this particular normalized example. No exhaustive priority search or claim of novelty is made.

**Private source:** U = research-state-updated.txt, 30,601 lines; SHA-256 b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52. The full example and certificate are U7790–7863, with its recorded disposition at U7864–7887. U702–705 summarizes the same example. Literal searches across U1–30601 found no subsequent correction to these formulas. The later counting controls at U19497–19663 and U19868–20064 use different models and do not replace this continuous primitive-prime example.

The public repository was compared at commit 8498eec2d3d631b1c55019608547f8eda66d773f. Neither the localized Möbius energy paper nor theta-and-coefficient-applications.md contains this example.
