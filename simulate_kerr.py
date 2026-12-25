#!/usr/bin/env python3
"""
ERGO-ENGINE: Exact Kerr Black Hole Irreducible Mass & Penrose Efficiency Verifier
Stdlib-only (no NumPy required).

Computes event horizon radius r_+, equatorial ergosphere r_E, and maximum
extractable rotational energy fraction η = 1 - sqrt((1 + sqrt(1 - a*^2)) / 2).
"""

import math


def kerr_metrics(a_star):
    s = math.sqrt(max(0.0, 1.0 - a_star * a_star))
    r_plus = 1.0 + s                  # in units of M
    r_ergo = 2.0                      # equatorial static limit
    m_irr = math.sqrt(0.5 * r_plus)   # irreducible mass fraction
    eta_pct = (1.0 - m_irr) * 100.0   # max rotational energy fraction
    isco_prograde = None
    z1 = 1.0 + ((1.0 - a_star * a_star) ** (1.0 / 3.0)) * (
        ((1.0 + a_star) ** (1.0 / 3.0)) + ((1.0 - a_star) ** (1.0 / 3.0))
    )
    z2 = math.sqrt(3.0 * a_star * a_star + z1 * z1)
    isco_prograde = 3.0 + z2 - math.sqrt((3.0 - z1) * (3.0 + z1 + 2.0 * z2))
    return r_plus, r_ergo, eta_pct, isco_prograde


def main():
    print("ERGO-ENGINE Kerr Black Hole Penrose Extraction Table")
    print("=" * 68)
    print(f"{'a*':>6s} | {'r+ (M)':>8s} | {'rE (M)':>8s} | {'ISCO (M)':>9s} | {'Max η (%)':>10s} | {'vs Fusion':>10s}")
    print("-" * 68)
    for a in (0.0, 0.5, 0.75, 0.90, 0.95, 0.998, 1.0):
        rp, re, eta, isco = kerr_metrics(a)
        ratio = eta / 0.7  # D-T fusion ~0.7% mass-energy conversion
        print(f"{a:6.3f} | {rp:8.4f} | {re:8.4f} | {isco:9.4f} | {eta:9.2f}% | {ratio:8.1f}x")


if __name__ == "__main__":
    main()
