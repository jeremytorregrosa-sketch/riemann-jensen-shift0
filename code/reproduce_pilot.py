#!/usr/bin/env python3
"""
reproduce_pilot.py
==================

Reproducible numerical sanity check for the note

    "The Riemann hypothesis and hyperbolicity of the shift-zero Jensen
     polynomials for infinitely many degrees"  (J. Torregrosa, 2026).

This script regenerates every number reported in Section "Numerical sanity
check" of the paper, from scratch, using mpmath arbitrary-precision arithmetic.

It performs TWO INDEPENDENT computations of the coefficients

    a_m = xi^{(2m)}(1/2) / (2m)!,      xi(1/2 + z) = sum_m a_m z^{2m},

and checks that they agree, then verifies hyperbolicity of the shift-zero
Jensen polynomials J_d for small d.

    (i)  Cauchy contour integral for the Taylor coefficients of xi(1/2+z);
    (ii) the classical integral representation
             a_m = (4/(2m)!) * int_0^infty Phi(u) u^{2m} du,
             Phi(u) = sum_{n>=1} (2 pi^2 n^4 e^{9u/2} - 3 pi n^2 e^{5u/2})
                                  * exp(-pi n^2 e^{2u}).

IMPORTANT (non-claims). Finite hyperbolicity is a SANITY CHECK, not evidence
for the Riemann hypothesis. The proposition proved in the paper is an
equivalence/boundary statement, not a route through finite computation.

Usage:
    python3 reproduce_pilot.py               # default: dps=60, dmax=40
    python3 reproduce_pilot.py --dps 80 --dmax 20 --rep-check-m 3

Requires: mpmath (pip install mpmath).
"""

from __future__ import annotations

import argparse

from mpmath import mp, mpf, mpc, pi, e, exp, gamma, zeta, factorial, quad, binomial


# --------------------------------------------------------------------------
# The xi-function and its even reduction F.
# --------------------------------------------------------------------------
def xi(s):
    """Completed Riemann xi-function: xi(s) = 1/2 s(s-1) pi^{-s/2} Gamma(s/2) zeta(s)."""
    return mpf("0.5") * s * (s - 1) * pi ** (-s / 2) * gamma(s / 2) * zeta(s)


# --------------------------------------------------------------------------
# (i) Coefficients a_m by a Cauchy contour around z = 0.
#
#     xi(1/2 + z) = sum_k c_k z^k,  c_k = (1/2pi i) oint xi(1/2+z)/z^{k+1} dz,
#     approximated by the trapezoidal rule on a circle |z| = r.  Only even k
#     survive (xi(1/2+z) is even); a_m = c_{2m}.  a_0, a_1 are additionally
#     anchored by direct evaluation / differentiation for robustness.
# --------------------------------------------------------------------------
def coefficients_contour(dmax: int, radius: mpf, N: int, m_extra: int = 20):
    M = dmax + m_extra
    thetas = [2 * pi * j / N for j in range(N)]
    roots = [e ** (1j * th) for th in thetas]
    vals = [xi(mpf("0.5") + radius * w) for w in roots]

    a = []
    for m in range(M + 1):
        k = 2 * m
        c = mpc(0)
        for j in range(N):
            c += vals[j] * roots[j] ** (-k)
        c = c / N / (radius ** k)
        a.append(mp.re(c))

    # Independent anchors for the two lowest coefficients.
    a[0] = xi(mpf("0.5"))
    a[1] = mp.diff(lambda z: xi(mpf("0.5") + z), 0, 2) / factorial(2)
    return a


# --------------------------------------------------------------------------
# (ii) Coefficients a_m by the classical integral representation.
# --------------------------------------------------------------------------
def Phi(u, nterms: int = 16):
    s = mpf(0)
    for n in range(1, nterms + 1):
        s += (2 * pi ** 2 * n ** 4 * e ** (mpf(9) * u / 2)
              - 3 * pi * n ** 2 * e ** (mpf(5) * u / 2)) * exp(-pi * n ** 2 * e ** (mpf(2) * u))
    return s


def a_representation(m: int):
    # Integrand is supported on u in [0, ~1.5] (double-exponential decay).
    integrand = lambda u: Phi(u) * u ** (2 * m)
    return (mpf(4) / factorial(2 * m)) * quad(integrand, [0, mpf("0.5"), 1, mpf("2")])


# --------------------------------------------------------------------------
# Jensen polynomials and hyperbolicity.
# --------------------------------------------------------------------------
def jensen_desc(a, d):
    """Descending coefficient list of J_d(X) = sum_{j=0}^d binom(d,j) j! a_j X^j."""
    asc = [binomial(d, j) * factorial(j) * a[j] for j in range(d + 1)]
    return list(reversed(asc))


def hyperbolic_report(a, d, maxsteps=800, extraprec=120):
    coeffs = jensen_desc(a, d)
    roots = mp.polyroots(coeffs, maxsteps=maxsteps, error=False, cleanup=True, extraprec=extraprec)
    max_abs_im = max(abs(mp.im(z)) for z in roots)
    max_re = max(mp.re(z) for z in roots)
    real_negative = bool(max_abs_im < mpf("1e-40") and max_re < 0)
    return real_negative, max_abs_im, max_re


# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dps", type=int, default=60)
    ap.add_argument("--dmax", type=int, default=40)
    ap.add_argument("--radius", default="5.0")
    ap.add_argument("--N", type=int, default=2048)
    ap.add_argument("--rep-check-m", type=int, default=3,
                    help="verify contour vs integral representation for m=0..this")
    args = ap.parse_args()

    mp.dps = args.dps
    print(f"[settings] dps={args.dps} dmax={args.dmax} radius={args.radius} N={args.N}")
    print()

    # --- coefficients by contour ---
    a = coefficients_contour(args.dmax, mpf(args.radius), args.N)

    print("a_0 = xi(1/2) =", mp.nstr(a[0], 30))
    print("a_1           =", mp.nstr(a[1], 30))
    print("a_2           =", mp.nstr(a[2], 30))

    # --- degree-2 Turan inequality:  gamma_1^2 - gamma_0 gamma_2 = a_1^2 - 2 a_0 a_2 ---
    turan = a[1] ** 2 - 2 * a[0] * a[2]
    print("Turan gamma_1^2 - gamma_0 gamma_2 =", mp.nstr(turan, 20), ">0" if turan > 0 else "<=0")
    print()

    # --- cross-check (i) vs (ii) ---
    print(f"[cross-check] contour a_m  vs  integral representation a_m, m=0..{args.rep_check_m}")
    ok = True
    for m in range(args.rep_check_m + 1):
        ar = a_representation(m)
        rel = abs(a[m] - ar) / abs(ar)
        flag = "OK" if rel < mpf("1e-15") else "MISMATCH"
        if rel >= mpf("1e-15"):
            ok = False
        print(f"   m={m}: contour={mp.nstr(a[m],18)}  rep={mp.nstr(ar,18)}  rel.diff={mp.nstr(rel,3)}  [{flag}]")
    print(f"[cross-check] {'PASS' if ok else 'FAIL'}")
    print()

    # --- hyperbolicity of J_d for small d ---
    print(f"[hyperbolicity] J_d for d=2..{args.dmax}")
    worst_abs_im = mpf("0")
    failures = []
    for d in range(2, args.dmax + 1):
        real_neg, abs_im, max_re = hyperbolic_report(a, d)
        worst_abs_im = max(worst_abs_im, abs_im)
        if not real_neg:
            failures.append(d)
    print(f"   worst max|Im(root)| over d=2..{args.dmax}: {mp.nstr(worst_abs_im, 6)}")
    print(f"   degrees with a non-real-negative root: {failures if failures else 'none'}")
    print()

    print("NON-CLAIM: finite hyperbolicity is a sanity check, not evidence for RH.")


if __name__ == "__main__":
    main()
