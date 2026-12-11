# An exact polynomial control for low-order Hankel tests

Personal credits: admin@cosmosgeek.org; b321014@iiit-bh.ac.in.

Recovered 11 December 2026. AI assistance was used for recovery, proof checking and drafting. This note preserves an existing exact example; no new parameter search or numerical experiment was performed.

## Result and purpose

Put
\[
P(s)=(s+1)(s+10)((s+5)^2+1)
=s^4+21s^3+146s^2+386s+260,\qquad
q(s)=P'(s)/P(s).
\]
For \(s\ge0\), set
\[
m_n(s)=\frac{(-1)^n q^{(n)}(s)}{n!},\qquad
H_r(s)=(m_{i+j}(s))_{0\le i,j<r}.
\]

This explicit polynomial has all the following properties:

1. \(P(s)/260\) has positive coefficients and equals one at zero.
2. Its logarithm is a Bernstein function: it is nonnegative and its derivative is completely monotone.
3. Every factorial-weighted Hankel matrix \(((i+j)!\,m_{i+j}(s))\) is positive definite, for every size and every \(s\ge0\).
4. \(H_2(s)\) is positive definite for every \(s\ge0\).
5. \(H_4(s)\) has negative determinant for every \(s\ge0\).

Thus positive coefficients, a Bernstein logarithm, all factorial-weighted moment tests, and even the unweighted size-two test at every nonnegative shift do not imply real negative zeros or all unweighted Hankel inequalities. The explicitly visible nonreal zeros are \(-5\pm i\).

This is a reusable falsifying control, not a new general moment theorem and not a counterexample to any statement about the actual xi function.

## Positive Laplace density and weighted Hankel matrices

Direct partial fractions give
\[
q(s)=\frac1{s+1}+\frac1{s+10}
+\frac{2(s+5)}{(s+5)^2+1}
=\int_0^\infty e^{-st}K(t)\,dt,
\]
\[
K(t)=e^{-t}+e^{-10t}+2e^{-5t}\cos t.
\]

For \(0\le t\le(\log2)/4\), \(\cos t>0\). For \(t\ge(\log2)/4\), \(e^{-t}\ge2e^{-5t}\), so \(K(t)\ge e^{-10t}>0\). Thus \(K\) is strictly positive for all \(t\ge0\). Its exponential decay justifies every differentiation below, and gives
\[
(-1)^nq^{(n)}(s)=\int_0^\infty t^n e^{-st}K(t)\,dt>0.
\]

Since \(P/260\) is increasing on the nonnegative axis and equals one at zero, \(\log(P/260)\ge0\); the preceding formula proves the Bernstein property directly from its definition.

For a nonzero polynomial \(p(t)=\sum_{j=0}^{r-1}c_jt^j\),
\[
\sum_{i,j=0}^{r-1}c_i\overline{c_j}(i+j)!\,m_{i+j}(s)
=\int_0^\infty |p(t)|^2e^{-st}K(t)\,dt>0.
\]
This proves every weighted assertion, without treating factorial removal as a valid operation.

## Exact all-shift size-two certificate

Differentiating \(q=P'/P\) and simplifying gives
\[
q q''-2(q')^2=\frac{R(s)}{P(s)^3},
\]
\[
R=P(P'P'''-2(P'')^2)+P''(P')^2,
\]
where
\[
\begin{aligned}
R(s)={}&11814912+11257872s+4450992s^2+953752s^3\\
&+121212s^4+9000s^5+310s^6.
\end{aligned}
\]
Every coefficient is strictly positive. Hence \(q>0\) and
\[
\det H_2(s)=\frac12 q(s)q''(s)-(q'(s))^2
=\frac{R(s)}{2P(s)^3}>0.
\]
This proves positive definiteness of \(H_2(s)\) at every nonnegative shift. It also proves strict concavity of \(1/q\), since
\[
(1/q)''=-\frac{q q''-2(q')^2}{q^3}<0.
\]

## Exact all-shift size-four obstruction

Let
\[
x_1=\frac1{s+1},\quad x_2=\frac1{s+10},\quad
x_3=\frac1{s+5+i},\quad x_4=\frac1{s+5-i}.
\]
Then \(m_n(s)=\sum_{j=1}^4x_j^{n+1}\). With \(V_{ij}=x_j^i\), \(0\le i\le3\), this gives
\[
H_4=V\operatorname{diag}(x_1,x_2,x_3,x_4)V^{\mathsf T},
\qquad
\det H_4=\left(\prod_jx_j\right)\prod_{i<j}(x_i-x_j)^2.
\]

The product of the \(x_j\) is positive, and \(x_1,x_2\) are distinct positive real numbers. For \(a=1,2\), the two factors involving \(x_a\) and the conjugate pair combine into \(|x_a-x_3|^4>0\). The remaining factor is
\((x_3-x_4)^2=-4(\operatorname{Im}x_3)^2<0\). Therefore \(\det H_4(s)<0\) for every \(s\ge0\).

At \(s=0\), the exact determinant values recorded in the original example are
\[
\det H_2(0)=\frac{92304}{274625},\qquad
\det H_3(0)=\frac{49247}{1485172000},\qquad
\det H_4(0)=-\frac{23409}{29703440000000}.
\]
They are reproducible by rational arithmetic from
\[
m_n(0)=1+10^{-n-1}+2\operatorname{Re}(5+i)^{-n-1}.
\]
For example the last determinant factors exactly as
\[
-\frac1{260}\frac{81}{100}\frac{289}{676}
\frac1{10000}\frac1{169}.
\]
The size-three value follows from the same Vandermonde formula summed over the four three-element subsets. The three contributions, combining the two conjugate subsets, have common denominator \(74258600000\) and numerators \(9687519,-7225000,-169\).

These formulas supply all inputs needed for an independent replay; no decimal approximation or zero table is needed.

## Primary comparison and scope

Ruiming Zhang, *On certain genus 0 entire functions*, arXiv:2206.05104v8, 24 December 2023, [primary PDF](https://arxiv.org/pdf/2206.05104), Lemmas 2–3 and Theorem 1, supplies the relevant classical distinction: the logarithmic derivative has a heat-kernel representation, while negative-real root location is characterized by the appropriate **all-order** complete-monotonicity conditions. In particular Lemma 3 concerns complete monotonicity of the heat kernel itself, not merely its positivity.

The primary PDF and those precise statements were accessible and reread in this recovery. The HTML URL recorded in the notebook was inaccessible. This quartic does not contradict Zhang's all-order theorem: it has a positive heat kernel, but its logarithmic derivative has nonreal poles and its size-four unweighted moment matrix fails. The Gram and Vandermonde arguments here are elementary moment algebra. No claim that this particular quartic is historically new is made.

The unweighted matrices must not be confused with the factorial-weighted matrices, nor with unrelated Jensen polynomials. The note gives a concrete test fixture for checking such distinctions; it establishes no new zero-location statement for zeta.

## Private derivation locator

The source is the complete updated snapshot U, 30,601 lines, SHA-256
b276b86b8efb0802eb2b87fe3de9f41584c101690ca7fa5f23975da035d97c52:

- U15428–15471: the earlier quartic control for factorial removal and its scope.
- U15610–15726: the actual xi all-shift size-two inequality which motivated this stronger control.
- **U15728–15763: the exact polynomial, numerator, determinant values, heat positivity and scope used here.**
- U15819–15829: the following correction checkpoint retains the distinction between the low-order test and the missing all-order assertion.

The whole snapshot was searched for later references to this example, its displayed coefficients and its named test. No later retraction was found. Subsequent Gaussian-prime and Mellin discussions do not replace this exact finite calculation. The public Möbius manuscript and the three worked applications at repository commit 8498eec2d3d631b1c55019608547f8eda66d773f do not contain this control.
