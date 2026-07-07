# Draft MathOverflow question

*Post this to https://mathoverflow.net after (a) reading it critically once more, and
(b) optionally posting the Zenodo DOI / repo link so people can see the full note.
Tags suggestion: `nt.number-theory`, `riemann-hypothesis`, `riemann-zeta-function`,
`entire-functions`, `polynomials`.*

---

## Title

Is RH known to be equivalent to hyperbolicity of the shift-0 Jensen polynomials for *infinitely many* degrees (not all)?

---

## Body

**Setup (standard).** Let
$$\xi(s)=\tfrac12 s(s-1)\pi^{-s/2}\Gamma(s/2)\zeta(s),$$
so $z\mapsto\xi(\tfrac12+z)$ is even and there is an entire $F$ with $\xi(\tfrac12+z)=F(z^2)$, $F(x)=\sum_{m\ge0}a_m x^m$, $a_m=\xi^{(2m)}(\tfrac12)/(2m)!$. Put $\gamma_j=j!\,a_j$ and let
$$J_d(X)=\sum_{j=0}^d\binom{d}{j}\gamma_j X^j$$
be the degree-$d$ Jensen polynomial at shift $0$. Call $J_d$ *hyperbolic* if all its roots are real.

By a classical theorem of Pólya (1927), RH is equivalent to:

> **(2)** $J_d$ is hyperbolic for **every** $d\ge1$.

My question is about a formally weaker condition:

> **(3)** $J_d$ is hyperbolic for **infinitely many** $d$.

**Claim.** (3) already implies RH, so RH $\iff$ (3).

**Question.** Is this implication (3) $\Rightarrow$ RH known, folklore, or does it appear somewhere in the literature? I could not find it stated, and would appreciate a reference or a correction to the argument below.

---

**Proof sketch of (3) $\Rightarrow$ RH.** Two standard facts:

- *(Positivity.)* From the classical Fourier representation of $\Xi$, $a_m=\frac{4}{(2m)!}\int_0^\infty \Phi(u)u^{2m}\,du>0$ with $\Phi>0$; hence $F(x)>0$ for $x\ge0$ and $F(0)=\xi(\tfrac12)\neq0$.
- *(Genus $0$.)* $\xi(\tfrac12+z)$ has order $1$ in $z$, so $F$ has order $\tfrac12$; by Hadamard, $F(x)=F(0)\prod_k(1-x/x_k)$ with $\sum_k|x_k|^{-1}<\infty$. Since the zeros of $\xi(\tfrac12+z)$ are $z=\pm\sqrt{x_k}$, **RH $\iff$ every $x_k$ is real negative.**

Now the rescaling. Since $\binom{d}{j}j!/d^j=\prod_{i<j}(1-i/d)\to1$,
$$J_d(x/d)=\sum_{j=0}^d\Big(\textstyle\prod_{i<j}(1-\tfrac{i}{d})\Big)a_j x^j \longrightarrow F(x)\quad\text{locally uniformly.}$$
Take an infinite subsequence $(d_k)$ with $J_{d_k}$ hyperbolic. Then $P_k(x):=J_{d_k}(x/d_k)$ is hyperbolic (real dilation of a hyperbolic polynomial) and $P_k\to F$ locally uniformly. If $F$ had a non-real zero $x_0$, pick a small disc $\overline{D(x_0,\rho)}$ disjoint from $\mathbb R$ with $F\neq0$ on its boundary; by **Hurwitz's theorem** $P_k$ has a zero in $D(x_0,\rho)$ for large $k$ — impossible, since $P_k$ is hyperbolic and the disc avoids $\mathbb R$. So all zeros of $F$ are real, and by positivity they are negative; by the genus-0 remark this is RH. $\qquad\blacksquare$

The converse RH $\Rightarrow$ (2) $\Rightarrow$ (3) is Pólya's direction (also immediate from Pólya–Schur multiplier sequences), so all three are equivalent.

---

**Why I think this might be worth recording (but please tell me if it's already known).** It is the exact complement of the unconditional results: the shift-0 polynomials are known hyperbolic for $d\le 2\cdot10^{17}$ (finite), and Griffin–Ono–Rolen–Zagier prove per-degree density-1 / large-shift hyperbolicity — but none of these gives an *infinite* family of hyperbolic shift-0 degrees, and by the above that infinite family is exactly RH. So there is no "almost-RH" reachable by extending the finite range or shrinking the exceptional shift set along this route.

I make **no claim of progress toward RH** — this is only a reformulation. Full note with details and reproducible numerics: DOI [10.5281/zenodo.21242286](https://doi.org/10.5281/zenodo.21242286) (GitHub: <https://github.com/jeremytorregrosa-sketch/riemann-jensen-shift0>).

Thanks in advance for any pointer to prior appearances of (3) $\Rightarrow$ RH.
